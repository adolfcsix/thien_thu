"""Integrate the exact Garden Through Time 1.0.1 release into Xi's verified build."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,tempfile,zipfile
root=Path(sys.argv[1]).resolve();site=root/'site';src=Path(__file__).resolve().parent
target=site/'games/garden-through-time/index.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={p:sha(p) for p in (site/'games').rglob('*') if p.is_file() and p!=target}
parts=sorted((src/'source').glob('*.part'))
assert [p.name for p in parts]==[f'{i:02d}.part' for i in range(17)]
raw=b''.join(p.read_bytes() for p in parts)
assert len(raw)==1172180 and hashlib.sha256(raw).hexdigest()=='c8b9a6278c5a2c36477c4b5535aac1b1edd1262e0736b1e9ad400fcdc1cbf3f4'
with tempfile.TemporaryDirectory() as tmp:
    temp=Path(tmp);original=temp/'garden.html';original.write_bytes(raw)
    js="""import {readFileSync,writeFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
const [adapter,target,original]=process.argv.slice(1);
const {integrate}=await import(pathToFileURL(adapter).href);
const out=integrate(readFileSync(original,'utf8'),readFileSync(target,'utf8'));
writeFileSync(target,out,'utf8');"""
    subprocess.run(['node','--input-type=module','-e',js,str(src/'adapter.mjs'),str(target),str(original)],check=True)
    html=target.read_text(encoding='utf-8')
    for i,code in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',html,re.S)):
        p=temp/f'script-{i}.js';p.write_text(code,encoding='utf-8')
        subprocess.run(['node','--check',str(p)],check=True)
p=root/'integration/games.json';d=json.loads(p.read_text(encoding='utf-8'))
assert d['hubVersion']=='1.31.0';d['hubVersion']='1.32.0'
g=next(x for x in d['games'] if x['id']=='garden-through-time')
assert g['version']=='0.90.3'
ns='xi:game:garden-through-time:'
assert set(g['save']['keys'])=={ns+'garden-time-v1',ns+'sandbox-progress-v1',ns+'sandbox-options-v1',ns+'garden-audio-v1',ns+'garden-graphics-v1'}
g.update(version='1.0.1',subtitle='Offline Edition',description='310 màn Quốc tế và Trung Quốc, 173 cây, ba độ khó, thử thách, cửa hàng và sân thử kỹ năng.')
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
subprocess.run(['node','tools/catalog.mjs','--write'],cwd=root,check=True)
subprocess.run([sys.executable,str(src.parent/'shell-stability'/'guard.py'),str(site)],check=True)
kit=site/'xi-offline-kit.zip'
with zipfile.ZipFile(kit) as z:readme=z.read('README.txt')
with zipfile.ZipFile(kit,'w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(site.rglob('*')):
        if not f.is_file() or f==kit:continue
        name='site/'+f.relative_to(site).as_posix()
        if f.name=='sw.js':z.writestr(name,f.read_text().replace(",'xi-offline-kit.zip'",''))
        else:z.write(f,name)
    z.writestr('README.txt',readme)
assert all(sha(p)==v for p,v in protected.items())
print('PASS Garden 1.0.1 exact source, stable save keys, isolated Sandbox, catalog/offline kit and seven protected modules')
