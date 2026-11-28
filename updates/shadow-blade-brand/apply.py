"""F1.27: public catalog cleanup and Shadow Blade display name, no game-byte changes."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile
root=Path(sys.argv[1]).resolve();site=root/'site'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={p:digest(p) for p in (site/'games').rglob('*') if p.is_file()}
def patch(p,old,new):
    s=p.read_text(encoding='utf-8')
    assert s.count(old)==1,(p,old[:100])
    p.write_text(s.replace(old,new),encoding='utf-8')
p=root/'integration/games.json';d=json.loads(p.read_text(encoding='utf-8'))
assert d['hubVersion']=='1.26.0'
d['hubVersion']='1.27.0'
assert {g['id'] for g in d['games'] if g['status']=='planned'}=={'shadow-blade','mmorpg'}
d['games']=[g for g in d['games'] if g['status']=='released']
g=next(g for g in d['games'] if g['id']=='huyen-anh')
assert g['title']=='HUYỀN ẢNH' and g['save']['namespace']=='xi:game:huyen-anh:'
g['title']='SHADOW BLADE'
assert len(d['games'])==7 and len({g['title'] for g in d['games']})==7
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
patch(site/'index.html','<div class="section-rule"><h3>Đang phát triển</h3><span>Chưa phát hành</span></div><div id="planned" class="planned-grid"></div>','')
p=site/'hub.js';s=p.read_text(encoding='utf-8')
s,n=re.subn(r"^for\(const g of games\.filter\(g=>g\.status==='planned'\)\)\{[^\n]*\}\n",'',s,flags=re.M)
assert n==1
assert "import {games,released,HUB_VERSION,getGame}" in s
s=s.replace("import {games,released,HUB_VERSION,getGame}","import {released,HUB_VERSION,getGame}",1)
for a in ('Tùy chọn Huyền Ảnh','Âm thanh Huyền Ảnh','Bản lưu Huyền Ảnh'):
    assert s.count(a)==1
    s=s.replace(a,a.replace('Huyền Ảnh','SHADOW BLADE'))
p.write_text(s,encoding='utf-8')
# Keep the negative catalog test as a synthetic fixture instead of shipping placeholders.
patch(root/'tests/integration.test.js',"input.games.find(g=>g.id==='shadow-blade').entry='games/shadow-blade/index.html'","input.games.push({id:'planned-fixture',title:'Planned fixture',subtitle:'Test only',genre:'Test',description:'Synthetic fixture',status:'planned',entry:'games/planned-fixture/index.html'})")
with (root/'tests/foundation.test.js').open('a',encoding='utf-8') as f:
    f.write("\ntest('public catalog contains only seven playable games; Shadow Blade keeps its original storage namespace',()=>{assert.equal(games.length,7);assert(games.every(g=>g.status==='released'));const g=getGame('huyen-anh');assert.equal(g.title,'SHADOW BLADE');assert.equal(g.entry,'games/huyen-anh/index.html');assert.equal(g.save.namespace,'xi:game:huyen-anh:');assert.equal(g.version,'0.82.3')});\n")
subprocess.run(['node','tools/catalog.mjs','--write'],cwd=root,check=True)
subprocess.run(['node','--check','site/hub.js'],cwd=root,check=True)
subprocess.run([sys.executable,str(Path(__file__).resolve().parents[1]/'shell-stability'/'guard.py'),str(site)],check=True)
kit=site/'xi-offline-kit.zip'
with zipfile.ZipFile(kit) as z:readme=z.read('README.txt')
with zipfile.ZipFile(kit,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(site.rglob('*')):
        if not p.is_file() or p==kit:continue
        name='site/'+p.relative_to(site).as_posix()
        if p.name=='sw.js':z.writestr(name,p.read_text().replace(",'xi-offline-kit.zip'",''))
        else:z.write(p,name)
    z.writestr('README.txt',readme)
assert protected=={p:digest(p) for p in (site/'games').rglob('*') if p.is_file()}
print('PASS F1.27 Shadow Blade public name, seven released titles only, unchanged game files and save namespaces')
