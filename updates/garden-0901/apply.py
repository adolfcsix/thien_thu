"""F1.29: update Garden 0.90.1, retaining native save integrity and isolated Xi Sandbox."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile
root=Path(sys.argv[1]).resolve();site=root/'site';src=Path(__file__).resolve().parent
target=site/'games/garden-through-time/index.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={p:sha(p) for p in (site/'games').rglob('*') if p.is_file() and p!=target}
parts=sorted((src/'source').glob('*.part'))
assert len(parts)==6 and [p.name for p in parts]==[f'{i:02d}.part' for i in range(6)]
raw=b''.join(p.read_bytes() for p in parts)
assert len(raw)==908639 and hashlib.sha256(raw).hexdigest()=='98a5a9be758bbd2270ad8e20fa7fb74da167da9c8e5e033dd26fcb65240c1c6d'
s=raw.decode('utf-8')
def patch(a,b):
    global s
    assert s.count(a)==1,(a[:120],s.count(a))
    s=s.replace(a,b)
ns='xi:game:garden-through-time:'
normal=ns+'garden-time-v1';sandbox=ns+'sandbox-progress-v1';options=ns+'sandbox-options-v1'
flags=['stages','plants','ranks','resources','items','battle','unlimitedFood','costumes','effects']
# Keep all twelve native storage sites, including conflict and import readback,
# on the same selected key; never read the ordinary profile in sandbox mode.
assert s.count("'garden-time-v1'")>=10
s=s.replace("'garden-time-v1'",'XI_PROGRESS_KEY')
for key in ['garden-audio-v1','garden-graphics-v1']:
    assert s.count("'"+key+"'")==2
    s=s.replace("'"+key+"'",json.dumps(ns+key))
code='''const XI_SANDBOX=typeof location!=='undefined'&&new URLSearchParams(location.search).get('sandbox')==='1';
const XI_PROGRESS_KEY=XI_SANDBOX?%s:%s;
const XI_FLAGS=%s;
const XI_SANDBOX_OPTIONS=Object.fromEntries(XI_FLAGS.map(k=>[k,false]));
if(typeof localStorage!=='undefined'){
 try{
  const flag=%s;
  if(!XI_SANDBOX&&localStorage.getItem(flag)===null){
   for(const k of ['garden-time-v1','garden-audio-v1','garden-graphics-v1']){
    const dest=%s+k,old=localStorage.getItem(k);
    if(old!==null&&localStorage.getItem(dest)===null)localStorage.setItem(dest,old);
   }
   localStorage.setItem(flag,'1');
  }
  if(XI_SANDBOX){let saved=null;try{saved=JSON.parse(localStorage.getItem(%s))}catch{}for(const k of XI_FLAGS)XI_SANDBOX_OPTIONS[k]=saved?.[k]!==false;}
 }catch{}
}
'''%(json.dumps(sandbox),json.dumps(normal),json.dumps(flags),json.dumps(ns+'migration-0901'),json.dumps(ns),json.dumps(options))
patch('/* Original offline tower-defense simulation. No imported game assets. */','/* Original offline tower-defense simulation. No imported game assets. */\n'+code)
patch("const SAVE_FORMAT='garden-through-time', SAVE_LIMIT=256*1024;","const SAVE_FORMAT=XI_SANDBOX?'garden-through-time-sandbox':'garden-through-time', SAVE_LIMIT=256*1024;")
# Relax only seed unlock levels, not terrain or campaign restrictions.
a=s.index("this.available=['sun','pea','wall'");b=s.index('this.pool=[...this.available]',a)
pool=s[a:b];pool,n=re.subn(r'level>=([A-Za-z0-9]+)',r'(XI_SANDBOX_OPTIONS.plants||level>=\1)',pool);assert n>=15
assert pool.count('if(level===0)')==1;pool=pool.replace('if(level===0)','if(level===0&&!XI_SANDBOX_OPTIONS.plants)')
assert pool.count("this.world.style==='egypt'&&level>0")==1;pool=pool.replace("this.world.style==='egypt'&&level>0","this.world.style==='egypt'&&(XI_SANDBOX_OPTIONS.plants||level>0)")
s=s[:a]+pool+"if(XI_SANDBOX_OPTIONS.plants)this.available=Object.keys(PLANTS);"+s[b:]
patch('plants:Object.keys(PLANTS).map(id=>entry(plants,id))','plants:Object.keys(PLANTS).map(id=>{const x=entry(plants,id);if(XI_SANDBOX_OPTIONS.plants){x.unlocked=true;x.available=true};return x})')
seed='''function xiSandboxGrant(){if(!XI_SANDBOX||saveBlocked||saveConflict)return;for(const c of Object.keys(WORLDS)){
 if(XI_SANDBOX_OPTIONS.stages){save[c]=stageMax(c);save.completed[c]=stageMax(c)+1;save.hard[c]=stageMax(c);save.hard.completed[c]=stageMax(c)+1;}
 const w=economy[c];if(XI_SANDBOX_OPTIONS.resources)w.coins=Math.max(w.coins,10000000);
 if(XI_SANDBOX_OPTIONS.ranks||XI_SANDBOX_OPTIONS.resources||XI_SANDBOX_OPTIONS.costumes)for(const id of Object.keys(PLANTS)){const p=w.plants[id]||(w.plants[id]={level:1,packets:0});if(XI_SANDBOX_OPTIONS.ranks){p.level=UPGRADE_RULES[c].max;if(c==='intl'&&masteryEligible(id))p.mastery=MASTERY_MAX;}if(XI_SANDBOX_OPTIONS.resources)p.packets=Math.max(p.packets,10000);if(XI_SANDBOX_OPTIONS.costumes&&!p.costume)p.costume='gold';}
 if(XI_SANDBOX_OPTIONS.items)for(const id of Object.keys(SHOP_ITEMS))shop[c].items[id]=99;
 }if(Object.values(XI_SANDBOX_OPTIONS).some(Boolean))persist();}
'''
patch('function currentProgress(){return {...save,economy,shop,records};}','function currentProgress(){return {...save,economy,shop,records};}\n'+seed)
patch('g=nextGame;if(items.length','g=nextGame;if(XI_SANDBOX_OPTIONS.battle){g.sun=Math.max(g.sun,9999);g.food=Math.max(g.food,3);}if(items.length')
patch('width=device-width,initial-scale=1,viewport-fit=cover','width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover')
patch('<button id="home" class="hide">Bản đồ</button>','<button id="home" class="hide">Bản đồ</button> <span id="xi-sandbox-label" hidden style="color:#f4d777;font-size:12px">SANDBOX · Bản lưu riêng</span> <button id="xi-return" type="button">Về sảnh Xi</button>')
patch('</head>','<style>#xi-return{min-height:44px;white-space:nowrap}html{overscroll-behavior:none}</style><script>for(const t of ["gesturestart","gesturechange","gestureend"])document.addEventListener(t,e=>e.preventDefault(),{passive:false});document.addEventListener("touchmove",e=>{if(e.touches.length>1)e.preventDefault()},{passive:false});</script></head>')
# The source moves the header controls into a compact landscape drawer.
patch("$('drawerNav').append($('settingsToggle'),$('audioToggle'),$('home'));","$('drawerNav').append($('settingsToggle'),$('audioToggle'),$('home'),$('xi-return'));")
patch("headerNav.append($('settingsToggle'),$('audioToggle'),$('home'));","headerNav.append($('settingsToggle'),$('audioToggle'),$('home'),$('xi-return'));")
patch('menu();requestAnimationFrame(frame);', '''$('xi-return').onclick=()=>{const wasPaused=paused;paused=true;if((saveDirty||saveBlocked||saveConflict)&&!persist()&&!confirm('Tiến độ chưa được lưu. Vẫn về sảnh Xi?')){paused=wasPaused;return;}location.assign('../../');};
if(XI_SANDBOX){$('xi-sandbox-label').hidden=false;xiSandboxGrant();}
menu();requestAnimationFrame(frame);''')
# Independent assists retain the native cast, eligibility and placement logic.
patch('unlocked:level>=required','unlocked:XI_SANDBOX_OPTIONS.costumes||level>=required')
patch('this.sun=200;this.food=1;this.plants=[]','this.sun=200;this.food=XI_SANDBOX_OPTIONS.unlimitedFood?3:1;this.plants=[]')
patch('this.food--;if(tile?.kind', 'if(XI_SANDBOX_OPTIONS.unlimitedFood&&!this.challenge)this.food=3;else this.food--;if(tile?.kind')
patch('this.food<=0||this.status', '((!XI_SANDBOX_OPTIONS.unlimitedFood||this.challenge)&&this.food<=0)||this.status')
patch("g=nextGame;if(XI_SANDBOX_OPTIONS.battle)", "g=nextGame;if(XI_SANDBOX_OPTIONS.unlimitedFood)g.food=3;if(XI_SANDBOX_OPTIONS.battle)")
tick=chr(96)
patch("setText($('foodCount887'),"+tick+"${g.food}/3"+tick+");","setText($('foodCount887'),XI_SANDBOX_OPTIONS.unlimitedFood&&!g.challenge?'∞':"+tick+"${g.food}/3"+tick+");")
patch("const foodLabel887="+tick+"Đậu năng lượng: ${g.food} trên 3"+tick+";","const foodLabel887=XI_SANDBOX_OPTIONS.unlimitedFood&&!g.challenge?'Đậu năng lượng: không giới hạn':"+tick+"Đậu năng lượng: ${g.food} trên 3"+tick+";")
patch("function normalizeGraphics(raw){return {quality:","function normalizeGraphics(raw){if(XI_SANDBOX_OPTIONS.effects)return {quality:'high',reducedEffects:false};return {quality:")
patch("function changeGraphics(){graphics=", "function changeGraphics(){if(XI_SANDBOX_OPTIONS.effects){syncGraphics();return;}graphics=")
patch("$('graphicsQuality').value=graphics.quality;","$('graphicsQuality').disabled=XI_SANDBOX_OPTIONS.effects;$('reducedEffects').disabled=XI_SANDBOX_OPTIONS.effects;$('graphicsQuality').value=graphics.quality;")
# The old six-option saves remain importable; new flags default to enabled.
p=site/'index.html';h=p.read_text(encoding='utf-8')
marker='<p class="small-note">Bỏ chọn không thu hồi nội dung đã mở.'
assert h.count(marker)==1
h=h.replace('Mở khóa toàn bộ cây phù hợp địa hình','Mở đủ 173 cây ngay màn đầu (vẫn giữ điều kiện ô trồng)')
h=h.replace('Cấp cây tối đa, Mastery và trang phục','Cấp cây tối đa và Mastery')
newflags={'unlimitedFood':'Đậu kỹ năng vô hạn (màn thường và khó)','costumes':'Mở mọi ngoại trang, ưu tiên Hoàng kim','effects':'Hiệu ứng đầy đủ · đồ họa cao'}
controls=''.join(f'<label class="switch-row"><span><strong>{label}</strong></span><input type="checkbox" data-garden-option="{key}" checked></label>' for key,label in newflags.items())
p.write_text(h.replace(marker,controls+marker),encoding='utf-8')
p=site/'hub.js';h=p.read_text(encoding='utf-8')
a='const flags=["stages", "plants", "ranks", "resources", "items", "battle"];if(!x||typeof x!==\'object\'||Array.isArray(x)||Object.keys(x).length!==flags.length||flags.some(f=>typeof x[f]!==\'boolean\'))'
b='const flags=["stages","plants","ranks","resources","items","battle"],extra=["unlimitedFood","costumes","effects"];if(!x||typeof x!==\'object\'||Array.isArray(x)||flags.some(f=>typeof x[f]!==\'boolean\')||Object.keys(x).some(f=>![...flags,...extra].includes(f)||typeof x[f]!==\'boolean\'))'
assert h.count(a)==1
p.write_text(h.replace(a,b),encoding='utf-8')
# Preserve original embedded artwork/logic except the explicit adapter above.
target.write_text(s,encoding='utf-8')
for i,code in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
    p=root/f'garden901-syntax-{i}.js'
    try:p.write_text(code,encoding='utf-8');subprocess.run(['node','--check',str(p)],check=True)
    finally:p.unlink(missing_ok=True)
p=root/'integration/games.json';d=json.loads(p.read_text(encoding='utf-8'));assert d['hubVersion']=='1.28.0';d['hubVersion']='1.29.0'
g=next(g for g in d['games'] if g['id']=='garden-through-time');assert g['version']=='0.79.3'
assert set(g['save']['keys'])=={normal,sandbox,options,ns+'garden-audio-v1',ns+'garden-graphics-v1'}
g.update(version='0.90.1',subtitle='Final Stability Hotfix · Xi Sandbox',description='310 màn chiến dịch, 173 cây, thử thách, cửa hàng, sân thử kỹ năng và chế độ Sandbox.')
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
subprocess.run(['node','tools/catalog.mjs','--write'],cwd=root,check=True)
subprocess.run([sys.executable,str(src.parent/'shell-stability'/'guard.py'),str(site)],check=True)
kit=site/'xi-offline-kit.zip'
with zipfile.ZipFile(kit) as z:readme=z.read('README.txt')
with zipfile.ZipFile(kit,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(site.rglob('*')):
        if not p.is_file() or p==kit:continue
        name='site/'+p.relative_to(site).as_posix()
        if p.name=='sw.js':z.writestr(name,p.read_text().replace(",'xi-offline-kit.zip'",''))
        else:z.write(p,name)
    z.writestr('README.txt',readme)
assert all(sha(p)==h for p,h in protected.items())
print('PASS exact Garden 0.90.1 source, native integrity logic, independent Sandbox and seven protected modules')
