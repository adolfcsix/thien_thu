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
once('<title>PARADOX · Sinh tồn S0.89.29</title>','<title>PARADOX · S0.90 · Chip Early Access</title>')
once('<button id="adaptive">Tự thích ứng: Bật</button>','''<button id="adaptive">Tự thích ứng: Bật</button><section id="roster90"><b>Nhân vật · S0.90</b><div id="rosterLabel90"></div><button id="rosterSwap90" type="button"></button><small>Hai thế giới và bản lưu riêng. Chip dùng bộ chỉ số Sinh tồn chung; R đổi ngẫu nhiên hình thái, không lặp ngay.</small></section>''')
once('</style><body>','''#roster90{margin:10px 0;padding:9px;border:1px solid #b6a57a80;border-radius:10px;background:#30372d;display:grid;gap:5px}#roster90[hidden]{display:none}#roster90 small{color:#d5ccae;font-size:11px;line-height:1.4}#rosterSwap90{min-height:44px;margin:0}#rosterLabel90{font-size:12px;color:#e2c797}#character90{font-size:10px;color:#e2c797} </style><body>''')
once('LEGACY_KEY=\'paradox.survival.s001\', KEY=EMBEDDED?\'xi:game:paradox:survival\':LEGACY_KEY,','''CHIP_MODE=EMBEDDED?window.name.endsWith('-chip'):new URL(location.href).searchParams.get('character')==='chip', LEGACY_KEY=CHIP_MODE?'paradox.survival.chip.s090.preview':'paradox.survival.s001', KEY=EMBEDDED?(CHIP_MODE?'xi:game:paradox:survival-chip':'xi:game:paradox:survival'):LEGACY_KEY,''')
# The prototype runs separately, with zero change to old Tút saves.
once('return migrate({schema:1,worldGen:3,seed,','return migrate({schema:1,...(CHIP_MODE?{characterId:"chip",chipForm:"base"}:{}),worldGen:3,seed,')
once('function valid(v){return v&&v.schema===1&&','function valid(v){return v&&(CHIP_MODE?(v.characterId==="chip"&&["base","sun","rain","storm","dusk","chaos"].includes(v.chipForm)):(v.characterId===undefined||v.characterId==="tut"))&&v.schema===1&&')
# Place runtime module in the existing game closure, initialize before load.
js=r'''
const ChipPreview90=(()=>{
 const A=__ATLAS90__,forms=Object.keys(A.forms),labels={base:'Cơ bản',sun:'Noãn Quang',rain:'Vũ Lam',storm:'Lôi Vũ',dusk:'Mộng Đào',chaos:'Bão lệch mùa'},cache=new Map();
 let drawn=0,last=null;
 function prepare(form){
  if(cache.has(form)){const cached=cache.get(form);cache.delete(form);cache.set(form,cached);return cached;}
  while(cache.size>=2){const [k,old]=cache.entries().next().value;cache.delete(k);old.im.onload=old.im.onerror=null;old.im.removeAttribute('src')}
  const im=new Image(),entry={im,state:'loading'};cache.set(form,entry);
  const finish=(state)=>{if(cache.get(form)!==entry)return;entry.state=state;entry.done?.(state);entry.done=null};
  im.onload=()=>{if(typeof im.decode==='function')im.decode().then(()=>finish('ready'),()=>finish('error'));else finish('ready')};
  im.onerror=()=>finish('error');
  im.src='data:image/webp;base64,'+A.forms[form].image;return entry
 }
 function action(kind){if(kind==='walk'||kind==='run'||kind==='dodge'||kind==='hurt')return kind;
  if(['fall','down','getUp','jump','airFall','land'].includes(kind))return kind;if(kind==='sit')return 'rest';if(kind==='tired')return 'exhausted';if(kind==='settle')return 'stop';
  if(/counter/i.test(kind))return 'counter';if(/focusStrike|shadowStrike|skill/i.test(kind))return 'skill';
  if(/attack|strike/i.test(kind))return 'attack';if(/chop|mine|pickup|gather/i.test(kind))return 'gather';
  if(/craft|build|interact/i.test(kind))return 'craft';if(/eat/i.test(kind))return 'eatPeach';return 'idle'
 }
 function draw(ctx,form,p,x,y){
  const entry=prepare(form),f=A.forms[form];let act=action(p.kind),progress=p.progress;
  if(act==='fall'&&progress>.75){act='down';progress=1}
  const clip=f.actions[act]||f.actions.idle;
  if(entry.state!=='ready'){ctx.save();ctx.fillStyle='#e8dabf';ctx.font='10px system-ui';ctx.textAlign='center';ctx.fillText(entry.state==='error'?'Lỗi atlas Chip':'Đang nạp Chip…',x,y-30);ctx.restore();return false}
  const total=clip.durations.reduce((a,b)=>a+b,0);let at=act==='idle'||act==='rest'||act==='exhausted'?(Math.max(0,idleAge)*1000)%total:Math.min(total-.001,Math.max(0,Number(progress)||0)*total),i=0;
  while(i<clip.frames.length-1&&at>=clip.durations[i])at-=clip.durations[i++];
  const n=clip.frames[i],z=.57;ctx.save();ctx.translate(x,y);ctx.scale(p.face==='W'?-z:z,z);ctx.drawImage(entry.im,n%f.cols*A.tile,Math.floor(n/f.cols)*A.tile,A.tile,A.tile,-A.anchor[0],-A.anchor[1],A.tile,A.tile);ctx.restore();
  drawn++;last={form,action:act,index:n,face:p.face};return true
 }
 return {forms,labels,prepare,draw,status:()=>({source:A.source,forms:forms.slice(),resident:cache.size,ready:[...cache].filter(([,a])=>a.state==='ready').map(([k])=>k),drawn,last})}
})();
'''
once('function load(){let primary=null,backup=null;',js.replace('__ATLAS90__',json.dumps(data,separators=(',',':')))+'\nfunction load(){let primary=null,backup=null;')
once('let s=load();','let s=load(),pendingChip90=null,chipPace90=0;if(CHIP_MODE)ChipPreview90.prepare(s.chipForm);')
# Use the real actor pose and world coordinates, not the lab simulation.
once("function actorBody26(){ellipse(s.x,s.y,13,5,'#151a15aa');","function actorBody26(){ellipse(s.x,s.y,13,5,'#151a15aa');if(CHIP_MODE){const p=actorPose();lastPose=p;ChipPreview90.draw(g,s.chipForm,p,s.x,s.y);return;}")
# R is an explicitly visual-only form preview, no persona or skill stats changed.
once('function change(){if(combatBusy())return;', '''function change(){if(CHIP_MODE){if(paused||s.dead||job||placement||combatBusy()||pendingChip90)return;const choices=ChipPreview90.forms.filter(form=>form!==s.chipForm),next=choices[Math.floor(Math.random()*choices.length)];pendingChip90=next;const entry=ChipPreview90.prepare(next),finish=state=>{if(pendingChip90!==next)return;pendingChip90=null;if(leavingMode||pageSuspended||s.dead)return;if(state!=='ready'){notice('Không thể nạp hình thái Chip');hud();return}s.chipForm=next;notice('Chip · '+ChipPreview90.labels[next]);hud();save();if(paused&&!document.hidden)draw()};if(entry.state==='loading'){entry.done=finish;hud()}else finish(entry.state);return}if(combatBusy())return;''')
once("setHudText($('persona'),transition?", "setHudText($('persona'),CHIP_MODE?'Chip · '+ChipPreview90.labels[s.chipForm]:transition?")
once("$('persona').dataset.form=transition?transition.target:s.persona;setHudText($('switch'),transition?", "$('persona').dataset.form=CHIP_MODE?s.chipForm:transition?transition.target:s.persona;setHudText($('switch'),CHIP_MODE?'Hình thái ngẫu nhiên / R':transition?")
once("$('switch').disabled=!!transition||!!job||s.cooldown>0", "$('switch').disabled=CHIP_MODE?(!!job||!!placement||s.dead||!!combatBusy()||!!pendingChip90):!!transition||!!job||s.cooldown>0")
once("notice('Khảo sát quanh Tút: '+", "notice('Khảo sát quanh '+(CHIP_MODE?'Chip':'Tút')+': '+")
once("$('personaPerks').textContent=s.persona==='knowledge'?", "$('personaPerks').textContent=CHIP_MODE?'Chỉ số Sinh tồn chung':s.persona==='knowledge'?")
once("a.download='paradox-survival-save.json';","a.download=CHIP_MODE?'paradox-chip-s090-save.json':'paradox-survival-save.json';")
# Settings select separate worlds after saving; no mutation of the other slot.
once("window.__survival={echoHall:",'''$('roster90').hidden=false;
$('rosterLabel90').textContent=CHIP_MODE?'Đang chơi: Chip':'Đang chơi: Tút';
$('rosterSwap90').textContent=CHIP_MODE?'Chuyển sang Tút':'Chuyển sang Chip';
$('rosterSwap90').onclick=()=>{if(!paused||pageSuspended||leavingMode||pendingChip90)return;if(!save()){notice('Không thể lưu. Hãy xuất bản sao trước khi đổi nhân vật.');return}if(EMBEDDED){leavingMode=true;stop();WorldSound.release();notifyParent('paradox:survival:roster',{character:CHIP_MODE?'tut':'chip'});return}const url=new URL(location.href);if(CHIP_MODE)url.searchParams.delete('character');else url.searchParams.set('character','chip');location.assign(url.href)};
window.__survival={roster:()=>({id:CHIP_MODE?'chip':'tut',saveKey:KEY,form:CHIP_MODE?s.chipForm:null,pending:pendingChip90,asset:ChipPreview90.status()}),echoHall:''')
# Keep version visible; never pretend this is the official released S0.89.29.
once('Hướng dẫn & phiên bản S0.89.29','Hướng dẫn & phiên bản S0.90')
once("function notifyParent(type){if(EMBEDDED)parent.postMessage({type,version:\"S0.89.29\",session:window.name},parentTarget)}","function notifyParent(type,extra={}){if(EMBEDDED)parent.postMessage({type,version:\"S0.89.29\",session:window.name,...extra},parentTarget)}")
once("move=!transition&&!job&&n>.08;if(move)", "move=!transition&&!job&&n>.08;chipPace90=n;if(move)")
once("else if(move){kind=s.persona==='rogue'?'run':'walk';progress=gaitPhase896;}", "else if(move){kind=(CHIP_MODE?chipPace90>=.8:s.persona==='rogue')?'run':'walk';progress=gaitPhase896;}")
# Character-specific defeat message. Existing survival rules remain unchanged.
s=s.replace("g.fillText('Tút đã gục ngã',W/2,H/2)", "g.fillText(CHIP_MODE?'Chip đã gục ngã':'Tút đã gục ngã',W/2,H/2)")
# S0.90 release hardening: fast downshift on sustained overload, slower recovery.
once('let governorCount=0,governorCost=0,governorHot=0,governorCool=0,pendingQuality=null;',
     'let governorCount=0,governorCost=0,governorHot=0,governorCool=0,pendingQuality=null,governorOver=0;')
once('governorCount=governorCost=governorHot=governorCool=0;pendingQuality=null;',
     'governorCount=governorCost=governorHot=governorCool=governorOver=0;pendingQuality=null;')
once('function observeRender(cost){if(!adaptive||quality===24)return;governorCost+=cost;',
     'function observeRender(cost,wall){if(!adaptive||quality===24)return;const budget=1000/renderQuality;governorOver=(cost>budget*.94||wall>budget*1.65)?governorOver+1:0;if(governorOver>=3&&renderQuality>24){pendingQuality=renderQuality===60?30:24;return}governorCost+=cost;')
once('observeRender(work26);work26=0;', 'observeRender(work26,drawWall90);work26=0;')
once('let governorCount=0,', 'let lastDraw90=0,drawWall90=0;let governorCount=0,')
once('const begin=performance.now();draw(Math.min(1,acc*30));',
     'const begin=performance.now();drawWall90=lastDraw90?Math.max(0,t-lastDraw90):0;lastDraw90=t;draw(Math.min(1,acc*30));')
once('last=0;acc=0;lastRender=0;resetMotion26();', 'last=0;acc=0;lastRender=0;lastDraw90=drawWall90=0;resetMotion26();')
# Do not inflate the fast-overload counter on deliberate background pauses.
once('governorCool>=(renderQuality===24?6:18)', 'governorCool>=(renderQuality===24?12:24)')

# Bound compositing pixels separately from the update clock. Large displays
# at the minimum cadence can still overload WebKit even when JS draw cost is low.
once('const budgets={24:900000,30:1400000,60:3000000};',
     'const budgets={24:520000,30:1400000,60:3000000};')
once('let lastDraw90=0,drawWall90=0;let governorCount=0,',
     'let lastDraw90=0,drawWall90=0,backingScale90=1,pendingScale90=null;let governorCount=0,')
once('pendingQuality=null;work26=0;}','pendingQuality=null;pendingScale90=null;work26=0;}')
once('renderQuality=q;metrics.qualityChanges=', 'renderQuality=q;backingScale90=1;metrics.qualityChanges=')
once('if(!adaptive||quality===24)return;const budget=1000/renderQuality;',
     'if(!adaptive)return;const budget=1000/renderQuality;')
once('if(governorOver>=3&&renderQuality>24){pendingQuality=renderQuality===60?30:24;return}governorCost+=cost;',
     'if(governorOver>=3){if(renderQuality>24){pendingQuality=renderQuality===60?30:24;return}if(backingScale90>.65){pendingScale90=backingScale90>.85?.8:.64;return}}governorCost+=cost;')
once('governorCool=state===\'cool\'?governorCool+1:0;',
     'governorCool=state===\'cool\'&&governorOver===0?governorCool+1:0;')
once('else if(governorCool>=(renderQuality===24?12:24)&&renderQuality<quality)pendingQuality=Math.min(quality,renderQuality===24?30:60);',
     'else if(governorCool>=(renderQuality===24?12:24)&&renderQuality<quality&&backingScale90===1)pendingQuality=Math.min(quality,renderQuality===24?30:60);')
once('const p=PerfPolicy.backing(W,H,devicePixelRatio,renderQuality);dpr=p.dpr;',
     'const p=PerfPolicy.backing(W,H,devicePixelRatio,renderQuality);if(renderQuality===24&&adaptive&&backingScale90<1){p.dpr*=backingScale90;p.width=Math.max(1,Math.floor(W*p.dpr));p.height=Math.max(1,Math.floor(H*p.dpr))}dpr=p.dpr;')
once('if(pendingQuality!==null)applyRenderQuality(pendingQuality);const begin=performance.now();',
     'if(pendingQuality!==null)applyRenderQuality(pendingQuality);if(pendingScale90!==null){backingScale90=pendingScale90;resetGovernor();resize();metrics.backingChanges=(metrics.backingChanges||0)+1}const begin=performance.now();')
once("if(!adaptive)applyRenderQuality(quality);qualityLabel();", "if(!adaptive){backingScale90=1;applyRenderQuality(quality);resize()}qualityLabel();")
once('metrics:()=>({...metrics,quality,renderQuality,adaptive,dpr,',
     'metrics:()=>({...metrics,quality,renderQuality,adaptive,dpr,backingScale:backingScale90,')

# Desktop Survival layout is a distinct mouse/keyboard HUD. Touch and forced
# mobile layout remain unchanged, including the existing action handlers.
once('<div id="bag"><div id="context"', '<div id="bag"><div id="pcHints90" aria-label="Phím tắt PC"><span><kbd>W A S D</kbd> Di chuyển</span><span><kbd>1–9</kbd> Chọn đồ</span><span><kbd>Esc</kbd> Menu</span></div><div id="context"')
once('</style><body>', '''/* S0.90 desktop keyboard/mouse HUD, not an enlarged touch overlay. */
#pcHints90{display:none}
html[data-controls29="text"][data-touch29="false"] #pcHints90{display:flex;flex-wrap:wrap;align-items:center;gap:5px 12px;padding:6px 8px;background:#242b22e6;border:1px solid #8e926d80;border-radius:6px;color:#e9dfc5;font:11px system-ui}
#pcHints90 kbd{font:700 10px system-ui;background:#111914;border:1px solid #9b9872;border-radius:3px;padding:2px 4px;color:#e8d9a6;white-space:nowrap}
html[data-controls29="text"][data-touch29="false"] #bottom{justify-content:space-between;align-items:end;gap:12px;left:16px;right:16px}
html[data-controls29="text"][data-touch29="false"] #bag{align-items:flex-start;max-width:560px;min-width:0}
html[data-controls29="text"][data-touch29="false"] #inventory{justify-content:flex-start}
html[data-controls29="text"][data-touch29="false"] #actions[data-expanded29]{width:min(440px,48vw);max-width:none;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}
html[data-controls29="text"][data-touch29="false"] #actions[data-expanded29="false"] :is(#dodge88,#combatSkill88,#useItem,#switch){display:block}
html[data-controls29="text"][data-touch29="false"] #actions button{min-height:44px;border-radius:6px;padding:5px 4px;font:600 11px/1.2 system-ui;white-space:normal;background:#252d24e8;border-color:#8b9574a0}
html[data-controls29="text"][data-touch29="false"] #actions button:hover:not(:disabled){background:#3a4935;border-color:#d6c58c}
html[data-controls29="text"][data-touch29="false"] #actions #attack{border-color:#bd8b72}
html[data-controls29="text"][data-touch29="false"] #actions #craftBtn{border-color:#b6a16d}
html[data-controls29="text"][data-touch29="false"] #actions #switch{border-color:#a89ac5}
html[data-controls29="text"][data-touch29="false"] #hint{bottom:150px}
@media(max-width:800px){html[data-controls29="text"][data-touch29="false"] #bottom{left:8px;right:8px;gap:6px}html[data-controls29="text"][data-touch29="false"] #actions[data-expanded29]{width:min(320px,51vw);grid-template-columns:repeat(3,minmax(0,1fr))}html[data-controls29="text"][data-touch29="false"] #pcHints90{gap:4px 6px;font-size:10px}html[data-controls29="text"][data-touch29="false"] #hint{bottom:190px}}
</style><body>''')

s=s.replace('S0.89.29','S0.90') # version handshake, help and diagnostics
dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s)
print('PASS',dest,len(s),'original Tút branch preserved; CHIP art and separate save slot')
