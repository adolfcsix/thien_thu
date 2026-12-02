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
base=app.read_bytes().decode('utf-8').splitlines(keepends=True)
edits=json.loads(gzip.decompress((src/'app-0161.patch.gz').read_bytes()))
parts=[]
cursor=0
for start,end,replacement in edits:
    assert cursor<=start<=end<=len(base)
    parts.extend(base[cursor:start])
    parts.extend(replacement)
    cursor=end
parts.extend(base[cursor:])
app.write_bytes(''.join(parts).encode('utf-8'))
assert sha(app)=='4c95d04c3757a85e01facdd90d8102794098fb7b92c9a901d11c2ed78e6b63b7'

landing=target/'index.html'
landing.write_text(landing.read_text(encoding='utf-8').replace('0.151.1','0.161').replace(
    'Học sáu ngôn ngữ với 1.160 bài chính và 154 bài Stories.',
    'Học sáu ngôn ngữ qua bài luyện, hội thoại và truyện ngắn.'
),encoding='utf-8')
worker=target/'sw.js'
hashes={name:sha(target/name) for name in sorted(names-{'sw.js'})}
worker_text=worker.read_text(encoding='utf-8').replace('0.151.1','0.161')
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
    '<div class="section-rule"><h4 id="xiLearningTitle">Học tập</h4></div>'
    '<article class="panel xi-learn-card" aria-label="XI LEARN">'
    '<img src="assets/xi-learn-cover.png" width="56" height="56" alt="">'
    '<div><h5>XI LEARN</h5><p>Học 6 ngôn ngữ · v0.161</p></div>'
    '<a href="learn/xi-learn/">Mở XI LEARN</a></article></section>'
)
s=once(s,'<div id="featured"></div>',card+'<div id="featured"></div>')
p.write_text(s,encoding='utf-8')
css=site/'hub.css'
with css.open('a',encoding='utf-8') as styles:
    styles.write("""
.xi-learning{margin:16px 0}
.xi-learning .section-rule h4{margin:0}
.xi-learn-card{display:flex;align-items:center;flex-wrap:wrap;gap:12px}
.xi-learn-card img{border-radius:14px;flex:none}
.xi-learn-card h5{font-size:1rem;margin:0}
.xi-learn-card p{margin:.25em 0 0}
.xi-learn-card a{display:inline-flex;align-items:center;min-height:44px;margin-inline-start:auto;padding:0 12px;border:1px solid currentColor;border-radius:12px;color:inherit;text-decoration:none;font-weight:700}
""")
# Isolate the new shell cache from an active old worker. Do not change game cache names.
p=site/'sw.js';s=p.read_text(encoding='utf-8')
s=once(s,'shell=shellName(scope);',"shell=shellName(scope)+':learn-0161';")
s=once(s,"'assets/legacy-cover.webp','xi-offline-kit.zip'","'assets/legacy-cover.webp','assets/xi-learn-cover.png','xi-offline-kit.zip'")
p.write_text(s,encoding='utf-8')
subprocess.run([sys.executable,str(src.parent/'shell-stability'/'guard.py'),str(site)],check=True)
# Keep the existing offline game kit unchanged: XI LEARN downloads in its own scope.
# Adjust only the exact shell-cache expectation in the existing acceptance test.
p=root/'tests/browser.py';s=p.read_text(encoding='utf-8')
s,n=re.subn(r"('shell':'xi:'\+url\+':shell:[^']+)(')",r'\1:learn-0161\2',s,count=1)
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
