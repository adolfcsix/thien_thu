"""Integrate XI LEARN as a separate learning utility; preserve all eight game contracts."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile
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
for p in [target/'index.html',target/'app.html']:
    for s in re.findall(r'<script[^>]*>(.*?)</script>',p.read_text(encoding='utf-8'),re.S):
        subprocess.run(['node','--check','-'],input=s,text=True,check=True)
subprocess.run(['node','--check',str(target/'sw.js')],check=True)
# A separate utility card, not a ninth game; retain existing game catalog and saves.
p=site/'index.html';s=p.read_text(encoding='utf-8')
def once(s,a,b):
    assert s.count(a)==1,(a,s.count(a))
    return s.replace(a,b)
card='<article class="panel xi-learn-card" aria-label="XI LEARN"><div class="eyebrow">XI · HỌC TẬP</div><h3>XI LEARN</h3><p>6 ngôn ngữ · 1.160 bài học · Bản học thử v0.151.1. Lưu tiến độ và tải ngoại tuyến trong XI LEARN.</p><a href="learn/xi-learn/">Mở XI LEARN →</a></article>'
s=once(s,'<div class="section-rule browse-heading">',card+'<div class="section-rule browse-heading">')
p.write_text(s,encoding='utf-8')
css=site/'hub.css';css.write_text(css.read_text(encoding='utf-8')+'\n.xi-learn-card{margin:16px 0}.xi-learn-card a{display:inline-flex;align-items:center;min-height:44px;padding:0 12px;border:1px solid currentColor;border-radius:12px;color:inherit;text-decoration:none;font-weight:700}\n',encoding='utf-8')
# Isolate the new shell cache from an active old worker. Do not change game cache names.
p=site/'sw.js';s=p.read_text(encoding='utf-8');s=once(s,'shell=shellName(scope);',"shell=shellName(scope)+':learn-1511';");p.write_text(s,encoding='utf-8')
subprocess.run([sys.executable,str(src.parent/'shell-stability'/'guard.py'),str(site)],check=True)
# Keep the existing offline game kit unchanged: XI LEARN downloads in its own scope.
# Adjust only the exact shell-cache expectation in the existing acceptance test.
p=root/'tests/browser.py';s=p.read_text(encoding='utf-8')
s,n=re.subn(r"('shell':'xi:'\+url\+':shell:[^']+)(')",r'\1:learn-1511\2',s,count=1)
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
print('PASS XI LEARN payload, source lock, unchanged eight games; browser acceptance still required')
