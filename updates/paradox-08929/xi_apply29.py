"""Stage S0.89.29 onto the verified Xi 1.35.7 release directory; never deploy."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,shutil,zipfile
root=Path(sys.argv[1]).resolve()
src=Path(__file__).resolve().parent
site=root/'site'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def once(text,old,new):
 assert text.count(old)==1,(old,text.count(old))
 return text.replace(old,new,1)
def run(*cmd):subprocess.run(cmd,cwd=root,check=True)
run(sys.executable,'tools/verify-source.py','.')
catpath=root/'integration/games.json';cat=read(catpath)
assert cat['hubVersion']=='1.35.7'
g=next(g for g in cat['games'] if g['id']=='paradox')
assert g['version']=='0.39.1' and g['entry']=='games/paradox/index.html'
protected={p:h(p) for p in (site/'games').rglob('*') if p.is_file() and 'paradox' not in p.relative_to(site/'games').parts}
fragment=read(src/'xi-staging/catalog-fragment.json')
assert set(g['save']['keys'])<=set(fragment['save']['keys'])
assert fragment['save']['namespace']==g['save']['namespace']
for name in fragment['files']:
 p=src/'xi-staging'/name;assert h(p)==fragment['sha256'][name];shutil.copyfile(p,site/name)
# Keep approved audio and other assets in place; version must be numeric for existing catalog.
g['files']=sorted(set(g['files'])|set(fragment['files']))
g['version']='0.90.0'
g['description']='34 nhiệm vụ Khám phá, 30 thử thách Devil và thế giới Sinh tồn cùng Tút và Chip.'
g['save']=fragment['save']
cat['hubVersion']='1.35.8'
write(catpath,cat)
# Explicit additive save migration only: preserve the old baseline's versions and integrity.
basepath=root/'integration/release-baseline.json';base=read(basepath)
old=next(x for x in base if x['id']=='paradox')
assert old['version']=='0.39.1' and set(old['save']['keys'])<=set(g['save']['keys'])
old['save']=g['save'];write(basepath,base)
run('npm','run','catalog:build')
# After successful migration contract compilation, persist candidate baseline just like original Xi build.
baseline=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {released} from './site/catalog.js';console.log(JSON.stringify(released.map(({id,version,entry,save,integrity})=>({id,version,entry,save,integrity}))));"],cwd=root,text=True))
write(basepath,baseline)
p=site/'hub.js';s=p.read_text()
a=s.index('const GAME_GUIDES=')+len('const GAME_GUIDES=');b=s.index(';\nfunction fillGameGuide',a);guides=json.loads(s[a:b]);guides['paradox']=[
 ['Mục tiêu','34 nhiệm vụ Khám phá cùng Tút ở làng, rừng và bến phà. Dùng Quay ngược để phối hợp với bóng vọng giữ công tắc và mở lối.'],
 ['Điều khiển','Dùng cần ảo hoặc WASD / phím mũi tên để di chuyển; chạm nút tương tác khi đứng gần vật thể.'],
 ['Vượt màn','30 thử thách Devil. Di chuyển trái, phải và nhảy. Điểm hồi sinh chỉ có hiệu lực trong lượt chơi; tiến trình lưu khi chiến thắng.'],
 ['Sinh tồn & bản lưu','Thu thập, săn bắt, chế tạo, xây dựng và đối mặt boss. Space đánh, Shift né, Z chiêu, R chuyển nhân cách Tút hoặc hình thái Chip ngẫu nhiên; cũng có nút cảm ứng. Bản lưu cũ được đọc bằng khóa tương thích; xuất bản lưu từ Cài đặt trước khi đổi thiết bị.']]
s=s[:a]+json.dumps(guides,ensure_ascii=False,separators=(',',':'))+s[b:]
# Basic hub-level save validation: the full game still validates/migrates world data on load.
anchor="if(k==='xi:game:paradox:music')"
guard="""if(['xi:game:paradox:survival','xi:game:paradox:survival.backup','xi:game:paradox:survival-chip','xi:game:paradox:survival-chip.backup'].includes(k)){let x;try{x=JSON.parse(v)}catch{}if(!x||(k.includes('survival-chip')?(x.characterId!=='chip'||!['base','sun','rain','storm','dusk','chaos'].includes(x.chipForm)):x.characterId!==undefined&&x.characterId!=='tut')||x.schema!==1||!Number.isSafeInteger(x.seed)||x.seed<0||x.seed>4294967295||!Number.isFinite(x.t)||x.t<0||!['knowledge','rogue'].includes(x.persona)||!['x','y'].every(f=>Number.isFinite(x[f])&&x[f]>=0&&x[f]<=4096)||!['hp','food','san'].every(f=>Number.isFinite(x[f])&&x[f]>=0&&x[f]<=100))throw Error('Bản lưu Sinh tồn PARADOX không hợp lệ');continue}"""
s=once(s,anchor,guard+anchor)
p.write_text(s)
run('node','--check',str(p))
# Re-pin exactly the same shell integrity resources; worker logic remains unchanged.
p=site/'sw.js';s=p.read_text()
m=re.search(r'^const XI_SHELL_INTEGRITY=(.*?);$',s,re.M);assert m
pins=json.loads(m[1]);pins={name:h(site/name) for name in pins}
s=s[:m.start()]+'const XI_SHELL_INTEGRITY='+json.dumps(pins,separators=(',',':'))+';'+s[m.end():]
p.write_text(s);run('node','--check',str(p))
# Rebuild the downloadable offline kit, preserving its included README and excluding its own path.
kit=site/'xi-offline-kit.zip'
with zipfile.ZipFile(kit) as z:readme=z.read('README.txt')
tmp=kit.with_suffix('.tmp')
with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(site.rglob('*')):
  if p.is_file() and p not in (kit,tmp):
   name=p.relative_to(root).as_posix()
   if p==site/'sw.js':z.writestr(name,p.read_text().replace(",'xi-offline-kit.zip'",''))
   else:z.write(p,name)
 z.writestr('README.txt',readme)
tmp.replace(kit)
# Browser test version expectations and exact source snapshot version.
p=root/'tests/browser.py';p.write_text(p.read_text().replace('1.35.7','1.35.8'))
p=root/'tools/verify-source.py';p.write_text(p.read_text().replace("'1.35.7'","'1.35.8'").replace("'paradox':'0.39.1'","'paradox':'0.90.0'"))
# Add explicit test for the new catalog/save contract and previous Devil progress.
p=root/'tests/paradox29.test.js';shutil.copyfile(src/'xi_test29.mjs',p)
with (root/'tests/worker.test.js').open('a') as f:f.write('\n'+(src/'xi_worker29.js').read_text())
assert all(h(p)==digest for p,digest in protected.items())
run('npm','test')
lockpath=root/'source-lock.json';lock=read(lockpath);lock['hubVersion']=cat['hubVersion'];lock['games']['paradox']=g['version']
lock['files']={p.relative_to(root).as_posix():h(p) for p in sorted(root.rglob('*')) if p.is_file() and p!=lockpath}
write(lockpath,lock)
run(sys.executable,'tools/verify-source.py','.')
print('PASS local Xi Universe candidate; unrelated games unchanged; no deploy')

