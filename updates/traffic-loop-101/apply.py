"""F1.28: integrate exact Traffic Loop 1.0.1 with independent offline save."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile
root=Path(sys.argv[1]).resolve();site=root/'site';src=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={p:sha(p) for p in (site/'games').rglob('*') if p.is_file()}
raw=src/'original.html'
assert sha(raw)=='b1ed246494bc8e5ed8a28941623d321ff71f26a9a9effdfc5088aaf31102765a'
s=raw.read_text(encoding='utf-8')
def replace(a,b):
    global s
    assert s.count(a)==1,(a[:100],s.count(a))
    s=s.replace(a,b)
ns='xi:game:traffic-loop:';key=ns+'traffic-loop'
replace("const SAVE_KEY='traffic-loop';","const SAVE_KEY='"+key+"';\ntry{const flag='"+ns+"migration-v1';if(localStorage.getItem(flag)===null){const old=localStorage.getItem('traffic-loop');if(old!==null&&localStorage.getItem(SAVE_KEY)===null)localStorage.setItem(SAVE_KEY,old);localStorage.setItem(flag,'1')}}catch{}")
replace('</head>','<style id="xi-traffic-layout">#xi-return{min-height:44px;width:100%;margin:8px 0 0;touch-action:manipulation}#game{max-width:calc(100vw - env(safe-area-inset-left) - env(safe-area-inset-right));max-height:calc(100dvh - env(safe-area-inset-top) - env(safe-area-inset-bottom))}</style><script>for(const t of ["gesturestart","gesturechange","gestureend"])document.addEventListener(t,e=>e.preventDefault(),{passive:false});document.addEventListener("touchmove",e=>{if(e.touches.length>1)e.preventDefault()},{passive:false});</script></head>')
replace('function openPanel(title,body,buttons){',"function xiExitButton(){const b=document.createElement('button');b.id='xi-return';b.type='button';b.className='secondary';b.textContent='Về sảnh Xi';b.onclick=()=>{paused=true;if(!persist()&&!confirm('Không lưu được tiến trình. Vẫn về sảnh Xi?'))return;location.assign('../../')};return b}\nfunction openPanel(title,body,buttons){")
replace('panel.append(el)});modal.hidden=false;panel.scrollTop=0}',"panel.append(el)});if(title==='TẠM DỪNG'||title==='TIẾP TỤC VÁN CHƠI'||title==='TIẾN ĐỘ ĐÃ THAY ĐỔI')panel.append(xiExitButton());modal.hidden=false;panel.scrollTop=0}")
replace('panel.append(actions);','panel.append(actions,xiExitButton());')
dest=site/'games/traffic-loop';dest.mkdir()
(dest/'index.html').write_text(s,encoding='utf-8')
(site/'assets/traffic-loop-cover.svg').write_bytes((src/'cover.svg').read_bytes())
for i,code in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
    p=root/('traffic-syntax-'+str(i)+'.js')
    try:p.write_text(code,encoding='utf-8');subprocess.run(['node','--check',str(p)],check=True)
    finally:p.unlink(missing_ok=True)
p=root/'integration/games.json';d=json.loads(p.read_text(encoding='utf-8'))
assert d['hubVersion']=='1.27.0' and len(d['games'])==7
d['hubVersion']='1.28.0'
d['games'].append({'id':'traffic-loop','title':'Traffic Loop','subtitle':'1.0.1 · Stable','genre':'Giải đố · Giao thông','description':'180 màn giải đố bãi xe, đón khách đúng màu, xe bí ẩn, hầm và xe cứu hỏa.','status':'released','version':'1.0.1','offline':True,'runtime':'static-web','contract':1,'entry':'games/traffic-loop/index.html','returnToHub':'../../','cover':'assets/traffic-loop-cover.svg','save':{'namespace':ns,'keys':[key]},'files':['games/traffic-loop/index.html']})
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Validate the native atomic profile and optional round envelope before hub imports.
p=site/'hub.js';s=p.read_text(encoding='utf-8')
anchor="if(k==='xi:game:huyen-anh:ha-soft66')"
extra="""if(k==='xi:game:traffic-loop:traffic-loop'){let x;try{x=JSON.parse(v)}catch{}if(!x||Array.isArray(x)||!Number.isInteger(x.level)||!Number.isInteger(x.unlocked)||x.level<1||x.unlocked<x.level||x.unlocked>180||!Number.isInteger(x.coins)||x.coins<0||['sound','haptics','eco','finalCleared'].some(f=>typeof x[f]!=='boolean'))throw Error('Bản lưu Traffic Loop không hợp lệ');if(x.round!==null){const r=x.round;let q;try{q=JSON.parse(r.payload)}catch{}if(!r||r.schema!==1||r.revision!=='0.14-layouts'||typeof r.payload!=='string'||r.payload.length>=400000||!q||q.level!==x.level||!['play','win','lose'].includes(q.phase))throw Error('Ván Traffic Loop không hợp lệ');let hash=2166136261;for(let i=0;i<r.payload.length;i++)hash=Math.imul(hash^r.payload.charCodeAt(i),16777619);if((hash>>>0).toString(16)!==r.hash)throw Error('Checksum Traffic Loop không hợp lệ')}continue}"""
assert s.count(anchor)==1;s=s.replace(anchor,extra+anchor);p.write_text(s,encoding='utf-8')
# F1.27's public catalog assertion is appended before freeze.
p=root/'tests/foundation.test.js';s=p.read_text(encoding='utf-8');assert s.count('assert.equal(games.length,7)')==1;s=s.replace('assert.equal(games.length,7)','assert.equal(games.length,8)').replace('only seven playable games','only eight playable games');p.write_text(s,encoding='utf-8')
subprocess.run(['node','tools/catalog.mjs','--write'],cwd=root,check=True)
subprocess.run(['node','--check','site/hub.js'],cwd=root,check=True)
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
print('PASS exact Traffic Loop 1.0.1 source, isolated profile, syntax, seven protected games, offline kit')
