"""Integrate XI LEARN as a separate learning utility; preserve the game catalog."""
from pathlib import Path
import gzip,hashlib,json,re,subprocess,sys,zipfile
root=Path(sys.argv[1]).resolve();site=root/'site';src=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
payload=src/'XI-LEARN-v0.151.1-public.zip'
assert payload.is_file(),'Upload the verified XI LEARN public-preview payload before merging'
assert sha(payload)=='63485734f40f1f8f109c4200c2630cf31443a081aa07eb5f2491e142add4a0c3','Payload hash mismatch'
protected={p:sha(p) for p in (site/'games').rglob('*') if p.is_file()}
target=site/'learn/xi-learn';target.mkdir(parents=True,exist_ok=False)
names={'index.html','app.html','sw.js','manifest.webmanifest','icon-192.png','icon-512.png'}
with zipfile.ZipFile(payload) as z:
    assert set(z.namelist())==names and len(z.namelist())==len(names)
    assert z.testzip() is None
    for name in names:(target/name).write_bytes(z.read(name))
# Reconstruct the verified v0.161 HTML from the pinned previous public package.
(site/'assets/xi-learn-cover.png').write_bytes((target/'icon-192.png').read_bytes())
app=target/'app.html'
def apply_html_patch(source, patch):
    lines=source.decode('utf-8').splitlines(keepends=True)
    edits=json.loads(gzip.decompress(patch.read_bytes()))
    parts=[]
    cursor=0
    for start,end,replacement in edits:
        assert cursor<=start<=end<=len(lines)
        parts.extend(lines[cursor:start])
        parts.extend(replacement)
        cursor=end
    parts.extend(lines[cursor:])
    return ''.join(parts).encode('utf-8')

base=apply_html_patch(app.read_bytes(), src/'app-0161.patch.gz')
assert hashlib.sha256(base).hexdigest()=='4c95d04c3757a85e01facdd90d8102794098fb7b92c9a901d11c2ed78e6b63b7'
latest=apply_html_patch(base, src/'app-0185.patch.gz')
assert hashlib.sha256(latest).hexdigest()=='841528b171f2d990a94916586eb3353007c591f82ef6802781737ba4a545e7bc'
# Use the public utility navigation inside the standalone lesson source.
app_html=latest.decode('utf-8')
assert app_html.count('</script></body></html>')==1
hub_return="""
const renderHub185=render;
render=function(){
    renderHub185();
    if(tab!=='home'||run||guide!==null||extra48)return;
    const heading=app.querySelector('main .head');
    if(!heading||app.querySelector('.xi-release-return'))return;
    const link=document.createElement('a');
    link.className='xi-release-return';
    link.href='./';
    link.textContent='← Trung tâm XI LEARN';
    heading.before(link);
};
render();
"""
app_html=app_html.replace('</script></body></html>',hub_return+'</script></body></html>')
app_html=app_html.replace('</head>', '<style>.xi-release-return{display:inline-flex;align-items:center;min-height:44px;color:inherit;font-weight:700}</style></head>',1)
app.write_bytes(app_html.encode('utf-8'))

landing=target/'index.html'
# Keep the original offline registration/status logic; remove release copy from the visible entry.
old=landing.read_text(encoding='utf-8')
scripts=re.findall(r'<script[^>]*>(.*?)</script>',old,re.S)
assert len(scripts)==1
script=scripts[0].replace('0.151.1','0.185')
assert 'xi-learn-public-0.185:' in script
# The landing may be destroyed during navigation while ready is still pending.
# Consume the lifecycle rejection; report errors if the document remains active.
script=script.replace('navigator.serviceWorker.ready.then(update)', "navigator.serviceWorker.ready.then(update).catch(()=>{if(document.visibilityState==='visible')statusEl.textContent='Chưa xác minh được tài nguyên ngoại tuyến.'})")
landing.write_text("""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#eff8dc"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-192.png"><title>XI LEARN</title><style>
*{box-sizing:border-box}body{margin:0;font:16px system-ui,sans-serif;color:#203d24;background:#eff8dc;background:radial-gradient(ellipse at 100% 0%,#d4ef9d 0,transparent 55%),#eff8dc;min-height:100vh;min-height:100dvh}main{max-width:460px;margin:auto;padding:max(22px,env(safe-area-inset-top)) 20px max(28px,env(safe-area-inset-bottom));display:grid;gap:24px}.back{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;width:max-content;max-width:100%;padding:0 17px;color:#315b32;background:#fff;border:1px solid #d8e7c8;border-radius:15px;box-shadow:0 3px 0 #d8e7c8;font-size:14px;font-weight:750;text-decoration:none}.back svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}.panel{position:relative;overflow:hidden;border:1px solid #dce8c8;border-radius:30px;padding:34px 24px 28px;background:#fff;box-shadow:0 10px 30px #45632b13;text-align:center}.mascot{position:relative;isolation:isolate;display:grid;place-items:center;width:176px;height:176px;margin:0 auto 16px;border-radius:50%;background:#eaf7cb}.mascot:before,.mascot:after{content:'';position:absolute;z-index:-1;border-radius:50%;background:#d2ee91}.mascot:before{width:24px;height:24px;top:8px;right:2px}.mascot:after{width:15px;height:15px;bottom:14px;left:0}.mascot img{width:126px;height:126px;border-radius:32px;display:block;box-shadow:0 6px 0 #b4d85f}.version{margin:-18px 0 22px;color:#53674a;font-size:13px}h1{font-size:clamp(28px,9vw,38px);letter-spacing:-1px;margin:0 0 26px;font-weight:850;color:#23462a}.action{display:flex;justify-content:center;align-items:center;gap:12px;min-height:58px;padding:12px;border-radius:17px;background:#397b29;color:#fff;text-decoration:none;font-weight:800;font-size:18px;box-shadow:0 5px 0 #265b1c}.action:active,.back:active{transform:translateY(2px);box-shadow:none}.action:focus-visible,.back:focus-visible,summary:focus-visible{outline:3px solid #2365a1;outline-offset:4px}.offline-help{margin-top:22px;text-align:left;color:#53674a;font-size:13px;line-height:1.55}.offline-help summary{min-height:44px;display:flex;align-items:center;justify-content:center;cursor:pointer;color:#42613a;font-weight:650}.offline-help summary::after{content:'+';margin-left:8px}.offline-help[open] summary::after{content:'−'}.offline-help p{margin:8px 0}.offline-help small{font-size:12px}@media(max-width:340px){main{padding-inline:14px}.panel{padding-inline:18px}.mascot{width:148px;height:148px}.mascot img{width:110px;height:110px}}
</style></head><body><main><a class="back" href="../../"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14 6-6 6 6 6"/></svg>Về sảnh Xi Universe</a><section class="panel" aria-labelledby="learn-title"><div class="mascot"><img src="icon-192.png" alt="Linh vật XI LEARN" width="126" height="126"></div><h1 id="learn-title">XI LEARN</h1><p class="version">Bản 0.185</p><a class="action" href="app.html">Bắt đầu học</a><details class="offline-help"><summary>Hỗ trợ ngoại tuyến</summary><p id="status" role="status">Đang kiểm tra khả năng học ngoại tuyến…</p><small>Chỉ tắt mạng khi tài nguyên đã sẵn sàng. Xuất bản sao lưu trong XI LEARN trước khi đổi thiết bị.</small></details></section></main><script>"""+script+"</script></body></html>",encoding='utf-8')
worker=target/'sw.js'
hashes={name:sha(target/name) for name in sorted(names-{'sw.js'})}
worker_text=worker.read_text(encoding='utf-8').replace('0.151.1','0.185')
worker_text,count=re.subn(r'const HASHES=\{[^}]*\}',lambda _: 'const HASHES='+json.dumps(hashes),worker_text,count=1)
assert count==1
worker.write_text(worker_text,encoding='utf-8')

for p in [target/'index.html',target/'app.html']:
    for s in re.findall(r'<script[^>]*>(.*?)</script>',p.read_text(encoding='utf-8'),re.S):
        subprocess.run(['node','--check','-'],input=s,text=True,check=True)
subprocess.run(['node','--check',str(target/'sw.js')],check=True)
# A separate utility card, not a ninth game; retain existing game catalog and saves.
p=site/'index.html';s=p.read_text(encoding='utf-8')
def once(s,a,b):
    assert s.count(a)==1,(a,s.count(a))
    return s.replace(a,b)
card=(
    '<section class="xi-learning" aria-labelledby="xiLearningTitle">'
    '<article class="panel xi-learn-card" aria-label="XI LEARN">'
    '<div class="xi-learn-copy"><span class="xi-learn-kicker">HỌC TẬP</span>'
    '<h4 id="xiLearningTitle">XI LEARN</h4><p>Khám phá 6 ngôn ngữ</p></div>'
    '<div class="xi-learn-art"><img src="assets/xi-learn-cover.png" width="88" height="88" alt=""></div>'
    '<a href="learn/xi-learn/">Mở XI LEARN <span aria-hidden="true">→</span></a></article></section>'
)
s=once(s,'<div class="browse-tools">',card+'<div class="browse-tools">')
p.write_text(s,encoding='utf-8')
css=site/'hub.css'
with css.open('a',encoding='utf-8') as styles:
    styles.write("""
.xi-learning{margin:14px 0 20px;min-width:0}
.xi-learning .xi-learn-card{position:relative;isolation:isolate;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:14px 12px;padding:18px;border:1px solid var(--gold);border-radius:20px;overflow:hidden;background:linear-gradient(118deg,var(--surface-raised),var(--surface) 78%);color:var(--ink);box-shadow:0 8px 22px #0003;text-align:left}
.xi-learn-copy{min-width:0;z-index:1}
.xi-learn-kicker{font:650 10px system-ui,sans-serif;letter-spacing:1.6px;color:var(--gold)}
.xi-learning .xi-learn-card h4{font:650 clamp(24px,6vw,32px)/1.1 Georgia,serif;letter-spacing:-.5px;margin:7px 0;color:var(--ink)}
.xi-learning .xi-learn-card p{font:500 13px/1.4 system-ui,sans-serif;margin:0;color:var(--muted)}
.xi-learn-art{display:grid;place-items:center;width:100px;height:100px;border-radius:24px;background:var(--surface);border:1px solid var(--line);position:relative}
.xi-learn-art:before{content:none}
.xi-learning .xi-learn-card img{display:block;width:78px;height:78px;object-fit:contain;border-radius:19px;box-shadow:0 3px 10px #0003}
.xi-learning .xi-learn-card a{grid-column:1/-1;display:flex;align-items:center;justify-content:center;gap:12px;min-height:48px;padding:10px 14px;border:1px solid var(--gold);border-radius:14px;background:var(--gold);color:var(--accent-ink);text-decoration:none;font:750 15px system-ui,sans-serif;box-shadow:inset 0 1px 0 #fff3}
.xi-learning .xi-learn-card a:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.xi-learning .xi-learn-card a:active{transform:translateY(2px);box-shadow:none}
@media(min-width:700px){.xi-learning .xi-learn-card{grid-template-columns:minmax(0,1fr) auto auto;padding:20px 24px}.xi-learning .xi-learn-card a{grid-column:auto;min-width:160px}}
@media(max-width:360px){.xi-learning .xi-learn-card{padding:14px;gap:12px}.xi-learn-art{width:84px;height:84px}.xi-learning .xi-learn-card img{width:66px;height:66px}}
""")
# Isolate the new shell cache from an active old worker. Do not change game cache names.
p=site/'sw.js';s=p.read_text(encoding='utf-8')
s=once(s,'shell=shellName(scope);',"shell=shellName(scope)+':learn-0161-theme3';")
s=once(s,"'assets/legacy-cover.webp','xi-offline-kit.zip'","'assets/legacy-cover.webp','assets/xi-learn-cover.png','xi-offline-kit.zip'")
p.write_text(s,encoding='utf-8')
subprocess.run([sys.executable,str(src.parent/'shell-stability'/'guard.py'),str(site)],check=True)
# Keep the existing offline game kit unchanged: XI LEARN downloads in its own scope.
# Adjust only the exact shell-cache expectation in the existing acceptance test.
p=root/'tests/browser.py';s=p.read_text(encoding='utf-8')
s,n=re.subn(r"('shell':'xi:'\+url\+':shell:[^']+)(')",r'\1:learn-0161-theme3\2',s,count=1)
assert n==1,'Unknown shell test contract'
p.write_text(s,encoding='utf-8')
assert all(sha(p)==v for p,v in protected.items()),'Game bytes changed'
lockpath=root/'source-lock.json';lock=json.loads(lockpath.read_text(encoding='utf-8'))
lock['files']={p.relative_to(root).as_posix():sha(p) for p in sorted(root.rglob('*')) if p.is_file() and p.name!='source-lock.json'}
lockpath.write_text(json.dumps(lock,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
subprocess.run([sys.executable,'tools/verify-source.py','.'],cwd=root,check=True)
with zipfile.ZipFile(root.parent/'release.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in sorted(root.rglob('*')):
        if p.is_file():z.write(p,p.relative_to(root).as_posix())
print('PASS XI LEARN payload, source lock, unchanged game catalog; browser acceptance still required')
