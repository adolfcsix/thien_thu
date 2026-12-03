"""Add a separately cached PARADOX Early Access preview without changing the approved game catalog."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile
root=Path(sys.argv[1]).resolve()
site=root/'site';src=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def once(s,a,b):
    assert s.count(a)==1,(a,s.count(a))
    return s.replace(a,b,1)
subprocess.run([sys.executable,'tools/verify-source.py','.'],cwd=root,check=True)
protected={p:sha(p) for p in (site/'games').rglob('*') if p.is_file()}
payload=(src/'prefix.txt').read_bytes()+b''.join((src.parent/'paradox-023'/f'atlas-{i:03}.txt').read_bytes() for i in range(24))+b'\n'+b''.join((src/f'suffix-{i:03}.txt').read_bytes() for i in range(9))
assert len(payload)==9298663
assert hashlib.sha256(payload).hexdigest()=='875622969f30cdb00040220ed307e6aabb0386c80cacea6ac189b9a89c3c5c60','PARADOX v0.38 payload hash mismatch'
s=payload.decode('utf-8')
registration="""<script>if('serviceWorker' in navigator&&location.protocol!=='file:'){navigator.serviceWorker.register('./sw.js',{scope:'./'}).catch(()=>{});}</script>"""
s=once(s,'</body>',registration+'</body>')
target=site/'preview/paradox';target.mkdir(parents=True,exist_ok=False)
app=target/'index.html';app.write_text(s,encoding='utf-8')
for js in re.findall(r'<script[^>]*>(.*?)</script>',s,re.S):
    subprocess.run(['node','--check','-'],input=js,text=True,check=True)
worker=target/'sw.js'
worker.write_text("""const scope=self.registration.scope,cache='xi:paradox-preview:'+scope+':0.38-ea1',entry=new URL('index.html',scope).href,expected='"""+sha(app)+"""';
async function digest(b){return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',b)),x=>x.toString(16).padStart(2,'0')).join('')}
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(cache);try{const r=await fetch(entry,{cache:'reload'});if(!r.ok||await digest(await r.clone().arrayBuffer())!==expected)throw Error('PARADOX integrity mismatch');await c.put(entry,r);await self.skipWaiting()}catch(err){await caches.delete(cache);throw err}})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('xi:paradox-preview:'+scope+':')&&k!==cache)await caches.delete(k);await self.clients.claim()})()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||e.request.mode!=='navigate'||!(u.origin+u.pathname===entry||u.origin+u.pathname===scope))return;e.respondWith((async()=>{const c=await caches.open(cache);return await c.match(entry)||fetch(e.request)})())});
""",encoding='utf-8')
subprocess.run(['node','--check',str(worker)],check=True)
cover=src/'cover.webp'
assert sha(cover)=='9c8baa97ba1b39e7ebad545e2bd815c2b04c7e44231dda51cf6565b6c81cd29e','PARADOX cover checksum mismatch'
(site/'assets/paradox-cover.webp').write_bytes(cover.read_bytes())
p=site/'index.html';s=p.read_text(encoding='utf-8')
card='<section class="xi-paradox-preview" aria-labelledby="paradoxPreviewTitle"><article class="panel"><img class="paradox-preview-cover" src="assets/paradox-cover.webp" width="1200" height="675" alt="" decoding="async"><div class="paradox-preview-copy"><span>EARLY ACCESS · V0.38</span><h4 id="paradoxPreviewTitle">PARADOX</h4><p>Nghịch lý thời gian · 27 thử thách, 6 bí ẩn ngoài trời</p></div><a href="preview/paradox/">Chơi thử PARADOX <span aria-hidden="true">→</span></a></article></section>'
p.write_text(once(s,'<div class="browse-tools">',card+'<div class="browse-tools">'),encoding='utf-8')
with (site/'hub.css').open('a',encoding='utf-8') as f:
    f.write("""
.xi-paradox-preview{margin:14px 0 20px;min-width:0}
.xi-paradox-preview article{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;align-items:center;padding:12px;border:1px solid var(--line);border-radius:20px;background:linear-gradient(125deg,var(--surface-raised),var(--surface));color:var(--ink)}
.paradox-preview-cover{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:contain;border-radius:14px;background:var(--surface)}
.paradox-preview-copy{min-width:0}.paradox-preview-copy>span{font:650 10px system-ui,sans-serif;letter-spacing:1px;color:var(--gold)}.paradox-preview-copy h4{font:650 23px/1.1 Georgia,serif;margin:5px 0;color:var(--ink)}.paradox-preview-copy p{font:500 12px/1.4 system-ui,sans-serif;margin:0;color:var(--muted)}
.xi-paradox-preview a{grid-column:1/-1;display:flex;align-items:center;justify-content:center;gap:12px;min-height:48px;padding:10px 14px;border-radius:14px;background:var(--gold);color:var(--accent-ink);font:750 15px system-ui,sans-serif;text-decoration:none}.xi-paradox-preview a:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
@media(min-width:700px){.xi-paradox-preview article{grid-template-columns:minmax(220px,1fr) minmax(0,1fr) auto}.xi-paradox-preview a{grid-column:auto;min-width:170px}}
""")
p=site/'sw.js';s=p.read_text(encoding='utf-8')
s=once(s,":learn-0161-theme3';",":learn-0161-theme3:paradox-038-ea2';")
s=once(s,"'assets/xi-learn-cover.png','xi-offline-kit.zip'","'assets/xi-learn-cover.png','assets/paradox-cover.webp','xi-offline-kit.zip'")
p.write_text(s,encoding='utf-8')
subprocess.run([sys.executable,str(src.parent/'shell-stability'/'guard.py'),str(site)],check=True)
p=root/'tests/browser.py';s=p.read_text(encoding='utf-8')
p.write_text(once(s,":learn-0161-theme3'}",":learn-0161-theme3:paradox-038-ea2'}"),encoding='utf-8')
assert all(sha(p)==v for p,v in protected.items()),'An approved game was changed'
lockpath=root/'source-lock.json';lock=json.loads(lockpath.read_text(encoding='utf-8'))
lock['files']={p.relative_to(root).as_posix():sha(p) for p in sorted(root.rglob('*')) if p.is_file() and p.name!='source-lock.json'}
lockpath.write_text(json.dumps(lock,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
subprocess.run([sys.executable,'tools/verify-source.py','.'],cwd=root,check=True)
with zipfile.ZipFile(root.parent/'release.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in sorted(root.rglob('*')):
        if p.is_file():z.write(p,p.relative_to(root).as_posix())
print('PASS PARADOX source checksum, separate preview card, pinned shell, unchanged approved games; browser acceptance required.')
