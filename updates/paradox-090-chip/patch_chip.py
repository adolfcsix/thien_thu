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

# Visual-only skill feedback: one bounded utility effect, one missed strike,
# existing hit/dodge state. No new effects timers, random particles or RAF.
once('function personaSkill(){if(combatBusy())return;',
'''let utilityFx90=null,missFx90=null;
function fxTone90(persona){return CHIP_MODE?'#ffc69c':persona==='knowledge'?'#f5d88a':'#d1b3fa'}
function utilityCast90(kind,target=null){utilityFx90={kind,scene:sceneKey26(),start:s.t,x:s.x,y:s.y,target,end:s.t+(kind==='scan'?.85:5)};metrics.utilityFxCasts=(metrics.utilityFxCasts||0)+1}
function personaSkill(){if(combatBusy())return;''')
once("s.san-=p.cost;notice('Khảo sát quanh '", "s.san-=p.cost;utilityCast90('scan');notice('Khảo sát quanh '")
once("a.m.next=s.t+5;notice('Đánh lạc hướng ", "a.m.next=s.t+5;utilityCast90('lure',a.m);notice('Đánh lạc hướng ")
once("||transition||job||s.dead)return notice('Đòn đánh hụt.');const recovery=",
     "||transition||job||s.dead){missFx90={x:s.x,y:s.y,scene:sceneKey26(),start:s.t,end:s.t+.48};return notice('Đòn đánh hụt.')}const recovery=")
once("mode:c.mode,counter:c.counter,persona:c.persona};metrics.combatHits",
     "mode:c.mode,counter:c.counter,persona:c.persona,scene:sceneKey26()};metrics.combatHits")
once('function resetRuntime(){bossSteer29=null;', 'function resetRuntime(){utilityFx90=missFx90=null;bossSteer29=null;')
once('function drawCombat88(cx,cy){',
'''// Surface and caves share the same renderer. Each effect has a fixed primitive
// budget and draws only in its original scene; quality reduces decoration only.
function drawSkills90(cx,cy){
 const scene=sceneKey26(),visible=(x,y,p=170)=>CombatPresentation27.inView(x,y,cx,cy,W,H,p),tau=Math.PI*2;
 const u=utilityFx90;
 if(u&&(u.scene!==scene||s.t>=u.end||u.kind==='lure'&&(!(u.target?.hp>0)||!(u.target.calmUntil>s.t))))utilityFx90=null;
 if(utilityFx90){
  const a=utilityFx90,age=Math.max(0,s.t-a.start),q=clamp(age/.85,0,1),color=fxTone90(s.persona);
  if(a.kind==='scan'&&visible(a.x,a.y)){
   g.save();g.strokeStyle=color;g.fillStyle=color;g.lineWidth=2;g.globalAlpha=.9*(1-q);g.beginPath();g.arc(a.x,a.y,Math.max(3,160*Math.min(1,age/.68)),0,tau);g.stroke();
   g.globalAlpha=.32*(1-q);g.beginPath();g.arc(a.x,a.y,160,0,tau);g.stroke();
   if(renderQuality>24){g.globalAlpha=.68*(1-q);g.beginPath();for(let i=0;i<8;i++){const angle=i*tau/8,r=160*Math.min(1,age/.68);g.moveTo(a.x+Math.cos(angle)*(r-5),a.y+Math.sin(angle)*(r-5));g.lineTo(a.x+Math.cos(angle)*(r+5),a.y+Math.sin(angle)*(r+5))}g.stroke()}
   g.restore();metrics.scanFxFrames=(metrics.scanFxFrames||0)+1;
  }else if(a.kind==='lure'&&visible(a.target.x,a.target.y)){
   const m=a.target,left=clamp((a.end-s.t)/5,0,1);g.save();g.strokeStyle='#d5b7f3';g.fillStyle='#e3ceff';g.lineWidth=2;g.globalAlpha=.82;g.beginPath();g.ellipse(m.x,m.y,17,8,0,0,tau);g.stroke();g.beginPath();g.arc(m.x,m.y-44,11,-Math.PI/2,-Math.PI/2+left*tau);g.stroke();g.font='bold 10px system-ui';g.textAlign='center';g.fillText('Zz',m.x,m.y-41);
   if(age<.45){const t=clamp(age/.45,0,1);g.globalAlpha=1-t;g.fillStyle='#b76b86';g.beginPath();g.arc(a.x+(m.x-a.x)*t,a.y+(m.y-a.y)*t-18-Math.sin(t*Math.PI)*26,4,0,tau);g.fill()}
   g.restore();metrics.lureFxFrames=(metrics.lureFxFrames||0)+1;
  }
 }
 const miss=missFx90;
 if(miss&&(miss.scene!==scene||s.t>=miss.end))missFx90=null;
 if(missFx90&&visible(miss.x,miss.y)){const t=clamp((s.t-miss.start)/.48,0,1);g.save();g.globalAlpha=1-t;g.font='bold 12px system-ui';g.textAlign='center';g.fillStyle='#eadfcb';g.fillText('Hụt',miss.x,miss.y-35-t*18);g.restore();metrics.missFxFrames=(metrics.missFxFrames||0)+1}
 const c=combat88.pending;
 if(c&&c.obj.hp>0&&visible(c.obj.x,c.obj.y)&&c.persona===s.persona&&c.mode==='skill'){
  const t=clamp((s.t-c.started)/Math.max(.001,c.at-c.started),0,1),x=s.x,y=s.y-12,angle=Math.atan2(c.obj.y-s.y,c.obj.x-s.x),color=fxTone90(c.persona);
  g.save();g.strokeStyle=color;g.lineWidth=2.5;g.globalAlpha=.45+t*.48;g.beginPath();g.arc(x,y,16+t*8,angle-1.4,angle+1.4);g.stroke();
  if(renderQuality>24){g.beginPath();for(let i=0;i<4;i++){const a=angle-.9+i*.6,r=26+t*5;g.moveTo(x+Math.cos(a)*r,y+Math.sin(a)*r);g.lineTo(x+Math.cos(a)*(r+5),y+Math.sin(a)*(r+5))}g.stroke()}g.restore();metrics.skillWindFxFrames=(metrics.skillWindFxFrames||0)+1
 }
 const f=combat88.fx;
 if(f&&f.scene===scene&&s.t<f.end&&visible(f.x,f.y)&& (f.mode==='skill'||f.counter)){
  const age=s.t-f.start,t=clamp(age/.38,0,1),x=f.x,y=f.y-18,angle=Math.atan2(f.y-f.fromY,f.x-f.fromX),color=fxTone90(f.persona);
  if(t<1){g.save();g.strokeStyle=color;g.lineCap='round';g.globalAlpha=(1-t)*.9;g.lineWidth=f.mode==='skill'?4:2.8;
   // Focus: a precise cross; shadow: twin directional cuts. Chip uses peach
   // accents without changing the skill, damage, reach or cooldown.
   g.beginPath();if(f.persona==='knowledge'){const r=9+22*t;g.moveTo(x-r,y);g.lineTo(x+r,y);g.moveTo(x,y-r);g.lineTo(x,y+r)}else{for(let i=0;i<2;i++){g.moveTo(x+Math.cos(angle-1.2)*20,y+Math.sin(angle-1.2)*20+i*8);g.quadraticCurveTo(x,y-12+i*8,x+Math.cos(angle+1.2)*(14+18*t),y+Math.sin(angle+1.2)*(14+18*t)+i*8)}}g.stroke();
   if(renderQuality>24){g.lineWidth=1.4;g.beginPath();for(let i=0;i<6;i++){const a=angle+i*tau/6,r=12+t*26;g.moveTo(x+Math.cos(a)*r,y+Math.sin(a)*r);g.lineTo(x+Math.cos(a)*(r+6),y+Math.sin(a)*(r+6))}g.stroke()}g.restore();metrics.skillImpactFxFrames=(metrics.skillImpactFxFrames||0)+1
  }
 }
}
function drawCombat88(cx,cy){drawSkills90(cx,cy);''')
once("const color=s.persona==='knowledge'?'#f2d68d':'#c9a8fb';g.save();g.strokeStyle=color;", "const color=fxTone90(s.persona);g.save();g.strokeStyle=color;metrics.dodgeFxFrames=(metrics.dodgeFxFrames||0)+1;")
once("color=c.persona==='knowledge'?'#f2d68d':'#c9a8fb',x=c.obj.x", "color=fxTone90(c.persona),x=c.obj.x")
once("if(!f||s.t>=f.end||!seen(f.x,f.y))return;", "if(!f||f.scene!==sceneKey26()||s.t>=f.end||!seen(f.x,f.y))return;")
once("color=f.persona==='knowledge'?'#eed38e':'#c6a4f5',x=f.x", "color=fxTone90(f.persona),x=f.x")
once("const fade=clamp((f.end-s.t)/.20,0,1);", "metrics.hitFxFrames=(metrics.hitFxFrames||0)+1;const fade=clamp((f.end-s.t)/.20,0,1);")

# Desktop mouse navigation uses the same collision/movement clock as WASD.
# Plan only after obstruction, with a fixed local search budget; no timers.
once('function step(dt){if(paused||s.dead)return;',
'''let mouseMove90=null;
function cancelMouse90(){mouseMove90=null}
function mouseInput90(e){return e.pointerType==='mouse'&&(document.documentElement.dataset.touch29==='false'||matchMedia('(any-pointer:fine)').matches)}
function setMouseGoal90(x,y){if(paused||s.dead||job||transition||placement||combat88.pending||combat88.dodge?.end>s.t)return;resting=null;mouseMove90={x:clamp(x,12,SIZE-12),y:clamp(y,12,SIZE-12),scene:sceneKey26(),route:[],stuck:0,plans:0,lastPlan:-Infinity};metrics.mouseGoals90=(metrics.mouseGoals90||0)+1}
function planMouse90(m){
 const step90=16,radius=7,side=radius*2+1,origin=radius*side+radius,ox=s.x,oy=s.y;
 const parent=new Int16Array(side*side).fill(-2),queue=new Int16Array(side*side);parent[origin]=-1;queue[0]=origin;let count=1,at=0,best=origin,bestCost=Math.hypot(m.x-ox,m.y-oy),depth=new Uint8Array(side*side);
 const buildings=localBuildings(ox,oy,220),free=(x,y)=>x>=12&&y>=12&&x<=SIZE-12&&y<=SIZE-12&&(!underground()||caveFree(x,y))&&!resourceBlocked(x,y,16)&&buildings.every(b=>!blocks(b,x,y,10));
 const cells=new Uint8Array(side*side);cells[origin]=1;
 while(at<count&&at<120){
  const i=queue[at++],ix=i%side,iy=(i/side)|0,x=ox+(ix-radius)*step90,y=oy+(iy-radius)*step90;
  const cost=Math.hypot(m.x-x,m.y-y)+depth[i]*.65;if(cost<bestCost){best=i;bestCost=cost}
  if(Math.hypot(m.x-x,m.y-y)<10){best=i;break}
  for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){
   const nx=ix+dx,ny=iy+dy;if(nx<0||ny<0||nx>=side||ny>=side)continue;const j=ny*side+nx;if(parent[j]!==-2)continue;
   const px=x+dx*step90,py=y+dy*step90;
   if(cells[j]===0)cells[j]=free(px,py)?1:2;if(cells[j]!==1||!free((x+px)/2,(y+py)/2))continue;
   parent[j]=i;depth[j]=depth[i]+1;queue[count++]=j
  }
 }
 metrics.mousePlans90=(metrics.mousePlans90||0)+1;metrics.mousePlanMax90=Math.max(metrics.mousePlanMax90||0,at);
 if(best===origin)return [];
 const route=[];for(let i=best;i!==origin&&i>=0;i=parent[i])route.push({x:ox+((i%side)-radius)*step90,y:oy+(((i/side)|0)-radius)*step90});return route.reverse()
}
function mouseVector90(dt){
 const m=mouseMove90;if(!m)return [0,0];if(m.scene!==sceneKey26()||s.dead||job||transition||placement||paused){cancelMouse90();return [0,0]}
 if(Math.hypot(m.x-s.x,m.y-s.y)<=5){cancelMouse90();metrics.mouseArrivals90=(metrics.mouseArrivals90||0)+1;return [0,0]}
 while(m.route.length&&Math.hypot(m.route[0].x-s.x,m.route[0].y-s.y)<=5)m.route.shift();
 const aim=m.route[0]||m,d=Math.hypot(aim.x-s.x,aim.y-s.y);if(d<.001)return [0,0];
 const n=Math.min(1,d/Math.max(1,profile().speed*(caveWater(s.x,s.y)?.68:1)*dt));
 return [(aim.x-s.x)/d*n,(aim.y-s.y)/d*n]
}
function mouseAfterStep90(dt,ox,oy,traveled){
 const m=mouseMove90;if(!m)return;const aim=m.route[0]||m,advance=Math.hypot(aim.x-ox,aim.y-oy)-Math.hypot(aim.x-s.x,aim.y-s.y);
 m.stuck=traveled<.025||advance<.10?m.stuck+dt:Math.max(0,m.stuck-dt*2);
 if(m.stuck<.30||s.t-m.lastPlan<.45)return;m.stuck=0;m.lastPlan=s.t;
 if(++m.plans>6||Math.hypot(m.x-s.x,m.y-s.y)<20){cancelMouse90();return}
 m.route=planMouse90(m);if(!m.route.length)cancelMouse90()
}
function drawMouseGoal90(cx,cy){const m=mouseMove90;if(!m||m.scene!==sceneKey26()||!CombatPresentation27.inView(m.x,m.y,cx,cy,W,H,14))return;g.save();g.strokeStyle='#e9d4a0';g.fillStyle='#e9d4a0';g.globalAlpha=.72;g.lineWidth=1.5;g.beginPath();g.ellipse(m.x,m.y,10,6,0,0,Math.PI*2);g.stroke();g.beginPath();g.arc(m.x,m.y,2,0,Math.PI*2);g.fill();g.restore()}
function step(dt){if(paused||s.dead)return;''')
once("n=Math.hypot(dx,dy);if(combat88.dodge&&combat88.dodge.end<=s.t-dt+1e-8)",
     "n=Math.hypot(dx,dy);if(n>.08||job||transition||placement||combat88.pending||combat88.dodge?.end>s.t)cancelMouse90();else if(mouseMove90){[dx,dy]=mouseVector90(dt);n=Math.hypot(dx,dy)}if(combat88.dodge&&combat88.dodge.end<=s.t-dt+1e-8)")
once('const traveled=Math.hypot(s.x-ox,s.y-oy);move=traveled>.025;',
     'const traveled=Math.hypot(s.x-ox,s.y-oy);if(mouseMove90&&!evading)mouseAfterStep90(dt,ox,oy,traveled);move=traveled>.025;')
once('function clear(){keys.clear();releaseStick()}', 'function clear(){cancelMouse90();keys.clear();releaseStick()}')
once('function drawCombat88(cx,cy){drawSkills90(cx,cy);','function drawCombat88(cx,cy){drawMouseGoal90(cx,cy);drawSkills90(cx,cy);')
once("canvas.addEventListener('pointerdown',e=>{if(pageSuspended||document.hidden||leavingMode||paused||job||transition||s.dead)return;const b=canvas.getBoundingClientRect(),x=e.clientX-b.left+viewCamera26().x,y=e.clientY-b.top+viewCamera26().y;",
'''canvas.addEventListener('contextmenu',e=>{if(document.documentElement.dataset.touch29==='false'||matchMedia('(any-pointer:fine)').matches)e.preventDefault()});
canvas.addEventListener('pointerdown',e=>{if(pageSuspended||document.hidden||leavingMode||paused||job||transition||s.dead)return;const mouse=mouseInput90(e);if(e.button!==0&&!(mouse&&e.button===2))return;const b=canvas.getBoundingClientRect(),camera=viewCamera26(),x=(e.clientX-b.left)*W/Math.max(1,b.width)+camera.x,y=(e.clientY-b.top)*H/Math.max(1,b.height)+camera.y;cancelMouse90();if(mouse&&e.button===2){if(!placement){e.preventDefault();setMouseGoal90(x,y)}return}''')
once("if(best){focusId=best.id;gather()}});$('gather').onclick=gather;",
     "if(best){focusId=best.id;gather();return}if(mouse)setMouseGoal90(x,y)});$('gather').onclick=gather;")
once("window.__survival={roster:", "window.__survival={mouseNavigation:()=>mouseMove90?{x:mouseMove90.x,y:mouseMove90.y,waypoints:mouseMove90.route.length,plans:mouseMove90.plans}:null,roster:")
# A dedicated desktop explanation, kept out of mobile HUD.
once('<kbd>W A S D</kbd> Di chuyển</span>','<kbd>W A S D</kbd> / Chuột</span>')

once('</style><body>', '''/* Original illustrated desktop action tiles, separate from touch controls. */
html[data-controls29="text"][data-touch29="false"] #actions[data-expanded29]{width:min(348px,48vw);gap:6px}
html[data-controls29="text"][data-touch29="false"] #actions button{position:relative;height:66px;min-height:60px;padding:0;border-radius:9px;font-size:0;line-height:0;overflow:hidden;background:radial-gradient(ellipse at 50% 4%,var(--pcTint90,#57604a),#252d24 73%);box-shadow:inset 0 0 0 1px #e4d4a518}
html[data-controls29="text"][data-touch29="false"] #actions button::before{content:"";position:absolute;left:50%;top:5px;width:38px;height:38px;transform:translateX(-50%);background:var(--pcArt90,var(--control-icon29)) center/contain no-repeat;pointer-events:none}
html[data-controls29="text"][data-touch29="false"] #actions button::after{content:attr(data-pc-caption90);position:absolute;left:2px;right:2px;bottom:6px;color:#f4ebd3;font:600 10px/1.15 system-ui;text-align:center;pointer-events:none}
html[data-controls29="text"][data-touch29="false"] #actions button:disabled::before{opacity:.58}
html[data-controls29="text"][data-touch29="false"] #actions button[data-badge29]:not([data-badge29=""])::after{color:#f3cd85}
html[data-controls29="text"][data-touch29="false"] #actions #attack{--pcTint90:#704a3c}
html[data-controls29="text"][data-touch29="false"] #actions #dodge88{--pcTint90:#34635d}
html[data-controls29="text"][data-touch29="false"] #actions #combatSkill88[data-pc-role90="sun"],html[data-controls29="text"][data-touch29="false"] #actions #skill[data-pc-role90="sun"]{--pcTint90:#79613b}
html[data-controls29="text"][data-touch29="false"] #actions #combatSkill88[data-pc-role90="moon"],html[data-controls29="text"][data-touch29="false"] #actions #skill[data-pc-role90="moon"]{--pcTint90:#584568}
html[data-controls29="text"][data-touch29="false"] #actions #combatSkill88[data-pc-role90="chip"],html[data-controls29="text"][data-touch29="false"] #actions #skill[data-pc-role90="chip"]{--pcTint90:#76504a}
html[data-controls29="text"][data-touch29="false"] #actions #switch{--pcTint90:#665473}
html[data-controls29="text"][data-touch29="false"] #actions #craftBtn{--pcTint90:#665739}
html[data-controls29="text"][data-touch29="false"] #hint{bottom:174px}
@media(max-width:800px){html[data-controls29="text"][data-touch29="false"] #actions[data-expanded29]{width:min(300px,51vw)}html[data-controls29="text"][data-touch29="false"] #actions button{height:56px;min-height:52px}html[data-controls29="text"][data-touch29="false"] #actions button::before{width:30px;height:30px;top:3px}html[data-controls29="text"][data-touch29="false"] #actions button::after{bottom:5px;font-size:9px}}
@media(max-height:500px){html[data-controls29="text"][data-touch29="false"] #actions button{height:52px;min-height:48px}html[data-controls29="text"][data-touch29="false"] #actions button::before{width:28px;height:28px;top:3px}html[data-controls29="text"][data-touch29="false"] #actions button::after{bottom:4px}}
html[data-controls29="text"][data-touch29="false"] #actions #attack{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23f5dfac%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%239a9b9d%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22%23815c42%22%20d%3D%22m13%2051%207-15%208%207-11%2012z%22%2F%3E%3Cpath%20fill%3D%22url%28%23g%29%22%20d%3D%22m20%2038%2028-29%209-3-2%2012-29%2028z%22%2F%3E%3Cpath%20fill%3D%22%23c8af77%22%20d%3D%22m15%2031%2020%2017-5%205-20-16z%22%2F%3E%3Cpath%20stroke%3D%22%23fff0cb%22%20fill%3D%22none%22%20d%3D%22M28%2034%2050%2012%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #dodge88{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23bee9e1%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%233e908b%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22url%28%23g%29%22%20d%3D%22M9%2048Q24%2047%2032%2031L23%2027%2049%2010l3%2029-12-3Q28%2054%209%2048z%22%2F%3E%3Cpath%20fill%3D%22none%22%20stroke%3D%22%23a9eddf%22%20stroke-width%3D%223%22%20d%3D%22M8%2024q7-9%2017-10M7%2032l12-5%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #combatSkill88[data-pc-role90="sun"]{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23fff2ad%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%23b57631%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Ccircle%20cx%3D%2232%22%20cy%3D%2232%22%20r%3D%2222%22%20fill%3D%22%23685127%22%20stroke%3D%22%23f6d47f%22%2F%3E%3Ccircle%20cx%3D%2232%22%20cy%3D%2232%22%20r%3D%2213%22%20fill%3D%22url%28%23g%29%22%20stroke%3D%22%23fff0bd%22%2F%3E%3Cpath%20fill%3D%22%23fff1c4%22%20d%3D%22M32%206l5%2016%2014-9-9%2014%2016%205-16%205%209%2014-14-9-5%2016-5-16-14%209%209-14-16-5%2016-5-9-14%2014%209z%22%2F%3E%3Ccircle%20cx%3D%2232%22%20cy%3D%2232%22%20r%3D%226%22%20fill%3D%22%23b47c37%22%20stroke%3D%22%23ffebaf%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #combatSkill88[data-pc-role90="moon"]{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23dfc9ff%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%236f508f%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22url%28%23g%29%22%20d%3D%22M44%208Q15%208%2010%2033q0%2022%2022%2023%2017%200%2024-15Q29%2050%2028%2027%2029%2014%2044%208z%22%2F%3E%3Cpath%20fill%3D%22%23e3ccff%22%20d%3D%22m48%208%203%208%208%203-8%203-3%208-3-8-8-3%208-3z%22%2F%3E%3Cpath%20stroke%3D%22%23c1a4e9%22%20stroke-width%3D%223%22%20fill%3D%22none%22%20d%3D%22M12%2051%2046%2028M24%2057%2056%2035%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #combatSkill88[data-pc-role90="chip"]{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23fbd0aa%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%23c77988%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22%238db263%22%20d%3D%22M31%2017q0-12%2015-12-2%2011-15%2012z%22%2F%3E%3Cpath%20fill%3D%22url%28%23g%29%22%20d%3D%22M31%2020Q13%207%208%2029q-4%2018%2024%2029%2027-12%2024-31-5-20-25-7z%22%2F%3E%3Cpath%20fill%3D%22none%22%20stroke%3D%22%23fff3cc%22%20stroke-width%3D%223%22%20d%3D%22M32%2024v24M20%2036h24%22%2F%3E%3Cpath%20stroke%3D%22%23fce7ce%22%20fill%3D%22none%22%20d%3D%22M16%2028q-6%2010%204%2015%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #gather{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23e4d2ac%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%23798279%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22%238d6543%22%20d%3D%22m15%2050%2025-30%207%206-25%2030z%22%2F%3E%3Cpath%20fill%3D%22url%28%23g%29%22%20d%3D%22M34%2017%2047%207l12%207-6%2018-15-4-8-5z%22%2F%3E%3Cpath%20stroke%3D%22%23f6e3bd%22%20fill%3D%22none%22%20d%3D%22m44%2013%2010%204-4%2010%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #useItem{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23eed6a3%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%2397784f%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22%23c9ac79%22%20d%3D%22M14%2044V29q2-5%206%200v10-20q3-5%206%200v18-22q3-5%206%200v22-17q4-4%207%200v20l9-8q6-2%206%204L43%2054H23z%22%2F%3E%3Cpath%20fill%3D%22none%22%20stroke%3D%22%23fff0c9%22%20d%3D%22M22%2046q10-8%2020-2%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #craftBtn{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23dac7a1%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%23817160%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22%2392704c%22%20d%3D%22m16%2053%208-30%209%202-7%2032z%22%2F%3E%3Cpath%20fill%3D%22url%28%23g%29%22%20d%3D%22M13%2017q3-10%2018-10l25%207-2%2012-21-1-8%208-9-7z%22%2F%3E%3Cpath%20stroke%3D%22%23f5d9a1%22%20fill%3D%22none%22%20d%3D%22m28%2013%2023%205%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #skill[data-pc-role90="sun"]{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23f9dc86%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%23b48c46%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Ccircle%20cx%3D%2229%22%20cy%3D%2227%22%20r%3D%2220%22%20fill%3D%22%23584f2c%22%20stroke%3D%22%23e6c985%22%2F%3E%3Ccircle%20cx%3D%2229%22%20cy%3D%2227%22%20r%3D%2212%22%20fill%3D%22none%22%20stroke%3D%22%23f5db94%22%2F%3E%3Cpath%20stroke%3D%22%23f3da9c%22%20fill%3D%22none%22%20d%3D%22M29%207v40M9%2027h40%22%2F%3E%3Cpath%20fill%3D%22url%28%23g%29%22%20d%3D%22m43%2042%2015%2013-5%206-15-14z%22%2F%3E%3Cpath%20fill%3D%22%23feefb5%22%20d%3D%22m40%2015%204%208-9%205z%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #skill[data-pc-role90="moon"]{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23e9a0ac%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%239e547c%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22url%28%23g%29%22%20d%3D%22M18%2018Q4%2022%2010%2039t22%2015q22-8%2023-28-4-16-18-9-10-8-19%201z%22%2F%3E%3Cpath%20fill%3D%22%238ca767%22%20d%3D%22M31%2018q-4-14%2015-13-3%2010-15%2013z%22%2F%3E%3Cpath%20fill%3D%22none%22%20stroke%3D%22%23f9d6e7%22%20d%3D%22M18%2026q-6%2012%203%2018%22%2F%3E%3Cpath%20stroke%3D%22%23e5c2fa%22%20fill%3D%22none%22%20stroke-width%3D%223%22%20d%3D%22M44%208q13%204%2015%2017%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #skill[data-pc-role90="chip"]{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23f5be95%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%23bb6f85%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22%238cb66f%22%20d%3D%22M31%2015q3-12%2016-9-4%209-16%209z%22%2F%3E%3Cpath%20fill%3D%22url%28%23g%29%22%20d%3D%22M31%2020Q12%209%208%2029q-4%2017%2024%2028%2027-11%2024-30-7-18-25-7z%22%2F%3E%3Ccircle%20cx%3D%2232%22%20cy%3D%2233%22%20r%3D%2212%22%20fill%3D%22none%22%20stroke%3D%22%23fff2cb%22%2F%3E%3Cpath%20stroke%3D%22%23fff2cb%22%20fill%3D%22none%22%20d%3D%22M32%2018v30M17%2033h30%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #feedWild{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23e3a1b5%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%239c476a%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22%238cb36c%22%20d%3D%22M32%2020q-5-15%2014-13-3%2010-14%2013z%22%2F%3E%3Ccircle%20cx%3D%2223%22%20cy%3D%2229%22%20r%3D%2213%22%20fill%3D%22url%28%23g%29%22%2F%3E%3Ccircle%20cx%3D%2243%22%20cy%3D%2229%22%20r%3D%2213%22%20fill%3D%22url%28%23g%29%22%2F%3E%3Ccircle%20cx%3D%2233%22%20cy%3D%2246%22%20r%3D%2213%22%20fill%3D%22url%28%23g%29%22%2F%3E%3Cpath%20fill%3D%22none%22%20stroke%3D%22%23ffd0d5%22%20d%3D%22M18%2025l3-5M29%2042l3-5%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
html[data-controls29="text"][data-touch29="false"] #actions #eat{--pcArt90:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22g%22%20x1%3D%220%22%20y1%3D%220%22%20x2%3D%221%22%20y2%3D%221%22%3E%3Cstop%20stop-color%3D%22%23e5a568%22%2F%3E%3Cstop%20offset%3D%221%22%20stop-color%3D%22%23a45b45%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Cg%20stroke%3D%22%23201f1b%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22%23b98451%22%20d%3D%22M28%2039%2014%2052q-9%201-8-5l15-13z%22%2F%3E%3Cpath%20fill%3D%22url%28%23g%29%22%20d%3D%22M19%2035q-9-15%206-25%2022-12%2031%205%209%2018-13%2031-17%208-24-11z%22%2F%3E%3Cpath%20fill%3D%22none%22%20stroke%3D%22%23f9d3a1%22%20d%3D%22M30%2016q17-7%2022%207%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")}
</style><body>''')
once("toggle.textContent=open?'Gọn':'Thêm'}", "toggle.textContent=open?'Gọn':'Thêm';toggle.dataset.pcCaption90=open?'Thu gọn':'Thêm'}")
once("if(b.dataset.state29!==state)b.dataset.state29=state;", '''if(b.dataset.state29!==state)b.dataset.state29=state;
  const form=document.getElementById('persona').dataset.form,role=form==='knowledge'?'sun':form==='rogue'?'moon':'chip';if(b.dataset.pcRole90!==role)b.dataset.pcRole90=role;
  const labels={attack:state==='counter'?'Phản công · Space':'Đánh · Space',dodge88:'Né · Shift',combatSkill88:role==='moon'?'Ảnh kích · Z':'Phân tích · Z',gather:'Thu thập · E',useItem:'Dùng · Q',craftBtn:'Chế tạo · C',switch:state==='peach'?'Hình thái · R':state==='moon'?'Tra Nam · R':'Tri Thức · R',feedWild:'Cho ăn · H',eat:'Ăn · F',skill:role==='moon'?'Đánh lạc hướng · V':'Khảo sát · V'};
  const caption=badge?((labels[b.id]||text).split(' · ')[0]+' · '+badge):(labels[b.id]||text);if(b.dataset.pcCaption90!==caption)b.dataset.pcCaption90=caption;''')

s=s.replace('S0.89.29','S0.90') # version handshake, help and diagnostics
dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s)
print('PASS',dest,len(s),'original Tút branch preserved; CHIP art and separate save slot')
