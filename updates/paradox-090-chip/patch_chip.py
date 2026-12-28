"""S0.90 character integration prototype, applied to the unchanged S0.89.29 Survival file."""
from pathlib import Path
import sys,json
source=Path(sys.argv[1]); dest=Path(sys.argv[2]); atlas=Path(sys.argv[3] if len(sys.argv)>3 else Path(__file__).parent/'chip-atlas.json')
s=source.read_text()
def once(old,new):
 global s
 assert s.count(old)==1,(old[:120],s.count(old))
 s=s.replace(old,new,1)
data=json.loads(atlas.read_text());assert data['source']=='Chip C1.3.4' and len(data['forms'])==6
once('<title>PARADOX · Sinh tồn S0.89.29</title>','<title>PARADOX · S0.90 thử nghiệm nhân vật</title>')
once('<button id="adaptive">Tự thích ứng: Bật</button>','''<button id="adaptive">Tự thích ứng: Bật</button><section id="roster90"><b>Nhân vật · S0.90 thử nghiệm</b><div id="rosterLabel90"></div><button id="rosterSwap90" type="button"></button><small>Hai thế giới và bản lưu riêng. Chip dùng chỉ số Survival tạm thời; R đổi ngẫu nhiên hình thái hình ảnh, không lặp lại ngay.</small></section>''')
once('</style><body>','''#roster90{margin:10px 0;padding:9px;border:1px solid #b6a57a80;border-radius:10px;background:#30372d;display:grid;gap:5px}#roster90[hidden]{display:none}#roster90 small{color:#d5ccae;font-size:11px;line-height:1.4}#rosterSwap90{min-height:44px;margin:0}#rosterLabel90{font-size:12px;color:#e2c797}#character90{font-size:10px;color:#e2c797} </style><body>''')
once('LEGACY_KEY=\'paradox.survival.s001\', KEY=EMBEDDED?\'xi:game:paradox:survival\':LEGACY_KEY,','''CHIP_MODE=!EMBEDDED&&new URL(location.href).searchParams.get('character')==='chip', LEGACY_KEY=CHIP_MODE?'paradox.survival.chip.s090.preview':'paradox.survival.s001', KEY=EMBEDDED?'xi:game:paradox:survival':LEGACY_KEY,''')
# The prototype runs separately, with zero change to old Tút saves.
once('return migrate({schema:1,worldGen:3,seed,','return migrate({schema:1,...(CHIP_MODE?{characterId:"chip",chipForm:"base"}:{}),worldGen:3,seed,')
once('function valid(v){return v&&v.schema===1&&','function valid(v){return v&&(CHIP_MODE?(v.characterId==="chip"&&["base","sun","rain","storm","dusk","chaos"].includes(v.chipForm)):(v.characterId===undefined||v.characterId==="tut"))&&v.schema===1&&')
# Place runtime module in the existing game closure, initialize before load.
js=r'''
const ChipPreview90=(()=>{
 const A=__ATLAS90__,forms=Object.keys(A.forms),labels={base:'Cơ bản',sun:'Noãn Quang',rain:'Vũ Lam',storm:'Lôi Vũ',dusk:'Mộng Đào',chaos:'Bão lệch mùa'},cache=new Map();
 let drawn=0,last=null;
 function prepare(form){
  if(cache.has(form))return cache.get(form);
  while(cache.size>=2){const [k,old]=cache.entries().next().value;cache.delete(k);old.im.onload=old.im.onerror=null;old.im.removeAttribute('src')}
  const im=new Image(),entry={im,state:'loading'};cache.set(form,entry);
  im.onload=()=>{if(cache.get(form)===entry)entry.state='ready'};
  im.onerror=()=>{if(cache.get(form)===entry)entry.state='error'};
  im.src='data:image/webp;base64,'+A.forms[form].image;return entry
 }
 function action(kind){if(kind==='walk'||kind==='run'||kind==='dodge'||kind==='hurt')return kind;
  if(kind==='fall')return 'fall';if(kind==='sit')return 'rest';if(kind==='tired')return 'exhausted';if(kind==='settle')return 'stop';
  if(/counter/i.test(kind))return 'counter';if(/focusStrike|shadowStrike|skill/i.test(kind))return 'skill';
  if(/attack|strike/i.test(kind))return 'attack';if(/chop|mine|pickup|gather/i.test(kind))return 'gather';
  if(/craft|build|interact/i.test(kind))return 'craft';if(/eat/i.test(kind))return 'eatPeach';return 'idle'
 }
 function draw(ctx,form,p,x,y){
  const entry=prepare(form),f=A.forms[form];let act=action(p.kind),progress=p.progress;
  if(act==='fall'&&progress>.75){act='down';progress=1}
  const clip=f.actions[act]||f.actions.idle;
  if(entry.state!=='ready'){ctx.save();ctx.fillStyle='#e8dabf';ctx.font='10px system-ui';ctx.textAlign='center';ctx.fillText(entry.state==='error'?'Lỗi atlas Chip':'Đang nạp Chip…',x,y-30);ctx.restore();return false}
  const total=clip.durations.reduce((a,b)=>a+b,0);let at=Math.min(total-.001,Math.max(0,Number(progress)||0)*total),i=0;
  while(i<clip.frames.length-1&&at>=clip.durations[i])at-=clip.durations[i++];
  const n=clip.frames[i],z=.57;ctx.save();ctx.translate(x,y);ctx.scale(p.face==='W'?-z:z,z);ctx.drawImage(entry.im,n%f.cols*A.tile,Math.floor(n/f.cols)*A.tile,A.tile,A.tile,-A.anchor[0],-A.anchor[1],A.tile,A.tile);ctx.restore();
  drawn++;last={form,action:act,index:n,face:p.face};return true
 }
 return {forms,labels,prepare,draw,status:()=>({source:A.source,forms:forms.slice(),resident:cache.size,ready:[...cache].filter(([,a])=>a.state==='ready').map(([k])=>k),drawn,last})}
})();
'''
once('function load(){let primary=null,backup=null;',js.replace('__ATLAS90__',json.dumps(data,separators=(',',':')))+'\nfunction load(){let primary=null,backup=null;')
once('let s=load();','let s=load();if(CHIP_MODE)ChipPreview90.prepare(s.chipForm);')
# Use the real actor pose and world coordinates, not the lab simulation.
once("function actorBody26(){ellipse(s.x,s.y,13,5,'#151a15aa');","function actorBody26(){ellipse(s.x,s.y,13,5,'#151a15aa');if(CHIP_MODE){const p=actorPose();lastPose=p;ChipPreview90.draw(g,s.chipForm,p,s.x,s.y);return;}")
# R is an explicitly visual-only form preview, no persona or skill stats changed.
once('function change(){if(combatBusy())return;', '''function change(){if(CHIP_MODE){if(paused||s.dead||job||placement||combatBusy())return;const choices=ChipPreview90.forms.filter(form=>form!==s.chipForm),next=choices[Math.floor(Math.random()*choices.length)];s.chipForm=next;ChipPreview90.prepare(next);notice('Chip · '+ChipPreview90.labels[next]+' (chỉ hình ảnh)');hud();save();return}if(combatBusy())return;''')
once("setHudText($('persona'),transition?", "setHudText($('persona'),CHIP_MODE?'Chip · '+ChipPreview90.labels[s.chipForm]:transition?")
once("$('persona').dataset.form=transition?transition.target:s.persona;setHudText($('switch'),transition?", "$('persona').dataset.form=CHIP_MODE?s.chipForm:transition?transition.target:s.persona;setHudText($('switch'),CHIP_MODE?'Hình thái ngẫu nhiên / R':transition?")
once("$('switch').disabled=!!transition||!!job||s.cooldown>0", "$('switch').disabled=CHIP_MODE?(!!job||!!placement||s.dead||!!combatBusy()):!!transition||!!job||s.cooldown>0")
once("notice('Khảo sát quanh Tút: '+", "notice('Khảo sát quanh '+(CHIP_MODE?'Chip':'Tút')+': '+")
once("$('personaPerks').textContent=s.persona==='knowledge'?", "$('personaPerks').textContent=CHIP_MODE?'Thử nghiệm · chỉ số dùng chung':s.persona==='knowledge'?")
once("a.download='paradox-survival-save.json';","a.download=CHIP_MODE?'paradox-chip-s090-save.json':'paradox-survival-save.json';")
# Settings select separate worlds after saving; no mutation of the other slot.
once("window.__survival={echoHall:",'''$('roster90').hidden=EMBEDDED;
$('rosterLabel90').textContent=CHIP_MODE?'Đang chơi: Chip (thử nghiệm)':'Đang chơi: Tút';
$('rosterSwap90').textContent=CHIP_MODE?'Chuyển sang Tút':'Chuyển sang Chip';
$('rosterSwap90').onclick=()=>{if(EMBEDDED||!paused||pageSuspended||leavingMode)return;if(!save()){notice('Không thể lưu. Hãy xuất bản sao trước khi đổi nhân vật.');return}const url=new URL(location.href);if(CHIP_MODE)url.searchParams.delete('character');else url.searchParams.set('character','chip');location.assign(url.href)};
window.__survival={roster:()=>({id:CHIP_MODE?'chip':'tut',saveKey:KEY,form:CHIP_MODE?s.chipForm:null,asset:ChipPreview90.status()}),echoHall:''')
# Keep version visible; never pretend this is the official released S0.89.29.
once('Hướng dẫn & phiên bản S0.89.29','Hướng dẫn & phiên bản S0.90 thử nghiệm')
dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s)
print('PASS',dest,len(s),'original Tút branch preserved; CHIP art and separate save slot')
