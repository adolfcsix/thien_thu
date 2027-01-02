import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import vm from 'node:vm';
import {getGame,HUB_VERSION} from '../site/catalog.js';
const raw=readFileSync(new URL('../site/games/paradox/survival.html',import.meta.url));
const html=raw.toString('utf8');
const vitalsSource=html.slice(html.indexOf('const Vitals131=(()=>{'),html.indexOf('const profile=()=>'));
assert(vitalsSource.includes('function tick(v,dt'));
const medicineSource=html.slice(html.indexOf('const Medicine134=(()=>{'),html.indexOf('const COOK102=Object.freeze('));
const conditionSource=medicineSource+html.slice(html.indexOf('const Condition133=(()=>{'),html.indexOf('const Meal132=(()=>{'));
const mealSource=conditionSource+html.slice(html.indexOf('const Meal132=(()=>{'),html.indexOf('const recipeVisible126=k=>'));
test('S0.90.44 exact candidate, original host protocol and 37 syntactically valid scripts',()=>{
  const g=getGame('paradox');
  assert.equal(HUB_VERSION,'1.35.31');
  assert.equal(g.version,'0.90.47');
  assert.equal(createHash('sha256').update(raw).digest('hex'),'7114efb693495861bf23b5338341bef32df336185376a49c0640c3cb197ca32d');
  assert.equal(g.integrity['games/paradox/survival.html'],'7114efb693495861bf23b5338341bef32df336185376a49c0640c3cb197ca32d');
  assert(html.includes('version:"S0.90",session:window.name'));
  assert(html.includes("version:'S0.90.44'"));
  const scripts=[...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)];
  assert.equal(scripts.length,37);
  scripts.forEach((s,i)=>new vm.Script(s[1],{filename:'survival-script-'+i}));
  assert(!/<script\b[^>]*\bsrc\s*=/i.test(html));
});

test('recovery route expects the exact assembled catalog version',()=>{
  const recovery=readFileSync(new URL('../site/recover.html',import.meta.url),'utf8');
  assert(recovery.includes("const target='"+HUB_VERSION+"';"));
});
test('wildlife is initialized synchronously before first playable render',()=>{
  assert(html.includes('function initWildlife121(){if(underground())refreshCaveWild();else refreshWild()}'));
  assert(html.includes('delete document.documentElement.dataset.lobby98;initWildlife121();resize();hud();storageHUD();draw();start()'));
  assert(html.includes('lobbyInit98();if(!lobbyOpen98){if(!s.dead)initWildlife121();resize();draw();'));
});


test('wheel host exact bytes, stable wire protocol, syntax and retained world management',()=>{
 const host=readFileSync(new URL('../site/games/paradox/index.html',import.meta.url));
 assert.equal(createHash('sha256').update(host).digest('hex'),'6969da8d0397e80143d4cc603943cf2b140fe7e4ca68cd8f5b2c3c780416f86c');
 assert.equal(getGame('paradox').integrity['games/paradox/index.html'],'6969da8d0397e80143d4cc603943cf2b140fe7e4ca68cd8f5b2c3c780416f86c');
 const text=host.toString('utf8');assert(text.includes('function buildModeWheel122'));assert(text.includes('function open(character)'));
 [...text.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].forEach((s,i)=>new vm.Script(s[1],{filename:'host-script-'+i}));
 assert(html.includes('function lobbySwitch98(id)'));assert(html.includes('function lobbyReturn122()'));assert(html.includes('id="menuClose122"'));assert(html.includes('class="worldStorage122"'));assert(!html.includes('id="rosterSwap90"'));assert(html.includes('id="settingsTabs123"'));assert(html.includes('id="worldStorageTab123"'));
 assert(!html.includes("notifyParent('paradox:survival:roster'"));
});

test('wheel supports eight modes, wrap, swipe on slot and click suppression without entering',()=>{
 const host=readFileSync(new URL('../site/games/paradox/index.html',import.meta.url),'utf8');
 const a=host.indexOf('function buildModeWheel122(root,entries){'),b=host.indexOf('function arrangeMenu40(){',a);
 assert(a>=0&&b>a);
 class El{constructor(){this.children=[];this.attrs={};this.ev={};this.dataset={};this.style={setProperty:(k,v)=>this.style[k]=v};this.hidden=false}append(...n){this.children.push(...n)}setAttribute(k,v){this.attrs[k]=v}addEventListener(k,v){this.ev[k]=v}focus(){}setPointerCapture(){}}
 let clock=1000;const c=vm.createContext({document:{createElement:()=>new El()},button40:(n,fn)=>Object.assign(new El(),{textContent:n,onclick:fn}),text40:(tag,value)=>Object.assign(new El(),{textContent:value}),performance:{now:()=>clock}});
 vm.runInContext('let modeChoice122=0;'+host.slice(a,b)+';globalThis.build=buildModeWheel122;',c);
 const root=new El(),entered=[];c.build(root,Array.from({length:8},(_,i)=>({name:'Mode '+i,desc:'Details '+i,glyph:'✧',run:()=>entered.push(i)})));
 const [ring,controls]=root.children,slots=ring.children.slice(1,-1),center=ring.children.at(-1),[prev,info,next]=controls.children;
 assert.equal(slots.filter(x=>!x.hidden).length,3);next.onclick();assert.equal(slots[1].attrs['aria-pressed'],'true');assert.equal(entered.length,0);center.onclick();assert.deepEqual(entered,[1]);prev.onclick();prev.onclick();assert.equal(slots[7].attrs['aria-pressed'],'true');
 ring.ev.keydown({key:'Home',preventDefault(){}});assert.equal(slots[0].attrs['aria-pressed'],'true');
 ring.ev.pointerdown({target:slots[0],clientX:100,clientY:80,pointerId:2});ring.ev.pointermove({clientX:70,clientY:81,pointerId:2});ring.ev.pointerup({clientX:40,clientY:80,pointerId:2});
 assert.equal(slots[1].attrs['aria-pressed'],'true');slots[0].onclick();center.onclick();assert.equal(slots[1].attrs['aria-pressed'],'true');assert.deepEqual(entered,[1]);clock+=250;center.onclick();assert.deepEqual(entered,[1,1]);
 ring.ev.wheel({deltaX:0,deltaY:50,preventDefault(){}});assert.equal(slots[2].attrs['aria-pressed'],'true');assert.equal(slots.filter(x=>!x.hidden).length,3);
});

test('S0.90.44 live codex data: fuel, food, boss, profile and inventory without mutation',()=>{
 const a=html.indexOf('const CODEX_PAGE124='),b=html.indexOf('function codexRender124()',a);
 assert(a>=0&&b>a);
 const s={inv:{wood:2,crop:1,jerky:2},tools:{},freshness:{jerky:[700,800]},t:100,known:[],persona:'knowledge',chipForm:'base'};
 const ctx=vm.createContext({s,EXPERIMENT126:{},recipeVisible126:()=>true,DAY:100,recipes:{rootbroth:{crop:1},axe:{wood:3}},COOK102:{rootbroth:9},END_TECH:[],ANCIENT_TECH:[],TIER3:[],FORGE_TECH:[],POT_TECH:[],TECH:[],items:{wood:{max:20},crop:{max:10},jerky:{max:10},axe:{uses:20,max:1}},names:{wood:'Gỗ',crop:'Củ',rootbroth:'Súp',axe:'Rìu',jerky:'Thịt khô'},GEAR:{},BUILD:{},FOOD:{jerky:1000},FOOD_STATS:{jerky:[30,4,2]},REPAIR_COST:{},profile:()=>({research:[]}),BOSSES:[],EXTRA_BOSSES:[],CHIP_MODE:false,PROFILES:{knowledge:{name:'Tri thức',skill:'Khảo sát',cost:4,wait:20,speed:112,hunger:.065,gather:.8,damage:1,research:[]}},AdvancedCombat:{skill:{knowledge:{name:'Phân tích',cost:6,resource:'san',wait:12}}}});
 vm.runInContext(vitalsSource+mealSource+html.slice(a,b)+';globalThis.data=codexData124;globalThis.norm=codexNorm124;',ctx);
 const before=JSON.stringify(s),all=ctx.data('recipes');assert.equal(all.find(x=>x.key==='rootbroth').ready,true);assert.equal(all.find(x=>x.key==='axe').ready,false);assert.equal(all.find(x=>x.key==='rootbroth').requirements.find(x=>x.key==='wood').need,1);
 assert.equal(ctx.norm('ĐÁ LỬA'),'da lua');assert.match(ctx.data('food')[0].detail,/10 ngày/);assert.equal(ctx.data('character').length,1);assert.equal(ctx.data('inventory').length,3);assert.equal(JSON.stringify(s),before);
 assert(html.includes('const CODEX_PAGE124=12;'));assert(html.includes('id="lobbyCodexTab124"'));assert(html.includes('id="worldReport124"')||html.includes('class="worldReport124"'));
});

test('S0.90.44 global base reports count damaged buildings, storage, farms, animals and actual cooking jobs without touching state',()=>{
 const a=html.indexOf('function baseReport125(){'),b=html.indexOf('function journalBase125(){',a);assert(a>=0&&b>a);
 const s={t:100,buildings:[{k:'plot',hp:70,planted:true,growth:100},{k:'plot',hp:100,planted:true,growth:50},{k:'chest',hp:100,store:[{k:'berry',n:3,exp:[105,300,80]}]},{k:'pot',hp:100,cook102:{ready:120}},{k:'pot',hp:100,cook102:{ready:90}},{k:'pen',hp:100,animals:[{},{}]}]};
 const ctx=vm.createContext({s,BUILD:{plot:{hp:100},chest:{hp:100},pot:{hp:100},pen:{hp:100}},repairQuote23:b=>({material:'wood',units:Math.ceil((100-b.hp)/35)}),storageKind:k=>k==='chest',storageSummary23:()=>({soon:1,expired:1}),storageCap:()=>16});
 const before=JSON.stringify(s);vm.runInContext(html.slice(a,b)+';globalThis.report=baseReport125;',ctx);
 const r=ctx.report();assert.equal(r.buildings,6);assert.equal(r.damaged,1);assert.equal(r.wood,1);assert.equal(r.ready,1);assert.equal(r.planted,2);assert.equal(r.animals,2);assert.equal(r.slots,1);assert.equal(r.capacity,16);assert.equal(r.soon,1);assert.equal(r.expired,1);assert.equal(r.cooking,1);assert.equal(r.mealReady,1);assert.equal(JSON.stringify(s),before);
});
test('S0.90.44 talent detail is inspect-only; prior unlock validation and point rollback remain required',()=>{
 const a=html.indexOf('function treeInfo125(key){'),b=html.indexOf('function treeDetail125(){',a);assert(a>=0&&b>a);
 const branches=[{name:'Survival',nodes:[['one','One','Effect','berry',[],1],['two','Two','Effect 2','wood',['one'],1]]}],owned=[];
 const ctx=vm.createContext({Talents98:{branches,state:()=>({available:2-owned.length}),has:k=>owned.includes(k),can:k=>!owned.includes(k)&&(k==='one'||owned.includes('one'))},s:{dead:false},storageBlocked:false,storageConflict:false,saveError:false});
 vm.runInContext(html.slice(a,b)+';globalThis.info=treeInfo125;',ctx);
 assert.equal(ctx.info('one').can,true);assert.equal(ctx.info('two').can,false);assert.match(ctx.info('two').reason,/One/);assert.equal(owned.length,0);owned.push('one');assert.equal(ctx.info('two').can,true);assert.equal(ctx.info('one').owned,true);ctx.saveError=true;assert.equal(ctx.info('two').can,false);assert(html.includes('if(!save()){s.talents98=old;return false}'));assert(html.includes("treeChoice125=key;$('lobbyTreeMsg98').textContent='';treeDetail125()"));
});

test('character change resets codex navigation without replacing the session',()=>{assert(html.includes('s=load();resetRoleUI125();pendingChip90=null;'));assert(html.includes("codexCategory124='recipes';codexPage124=0;codexQuery124='';codexFilter124='all'"));assert(!html.includes("notifyParent('paradox:survival:roster'"));});

test('S0.90.44 branches are character-specific; costs and multiple prerequisites are validated',()=>{
 const a=html.indexOf('const Talents98=(()=>{'),b=html.indexOf('const lobbyRequested98',a);assert(a>=0&&b>a);
 const s={journey:{done:4095},ruins:Array.from({length:16},(_,i)=>i),cave:{claimed:true,deep:[{claimed:true},{claimed:true}]},archive:{claimed:true},circuit:{claimed:true},quest:{state:'done'},echoHall:{claimed:true},endgame:{years:2},talents98:[]};
 const c=vm.createContext({s,Field96:{hp:8,san:12},COOK102:{hearthMedley:14},paused:true,lobbyOpen98:true,save:()=>true});vm.runInContext(html.slice(a,b)+';globalThis.tree=Talents98;',c);
 const t=c.tree;assert.equal(t.branches.length,5);assert.equal(t.branches.flatMap(x=>x.nodes).length,20);assert.equal(t.state().earned,19);
 assert.equal(t.can('recovery'),false);assert.equal(t.unlock('ration'),true);assert.equal(t.unlock('rest'),true);assert.equal(t.unlock('herbalCare'),true);assert.equal(t.unlock('recovery'),true);assert.equal(t.state().spent,5);assert.equal(t.restSan(),18);assert.equal(t.salveHP(),22);
 assert.equal(t.valid({...s,talents98:['ration','recovery']}),false);assert.equal(t.valid({...s,talents98:['peachHeal']}),false);assert.equal(t.valid({...s,characterId:'chip',talents98:['dualStudy']}),false);
 s.characterId='chip';assert(t.branches.flatMap(x=>x.nodes).some(x=>x[0]==='peachHeal'));
});
test('experimental recipe lookup is deterministic, exact and discovery-gated',()=>{
 const a=html.indexOf('const EXPERIMENT126='),b=html.indexOf('let experimentOpen126=',a);assert(a>=0&&b>a);
 const s={known:[]},c=vm.createContext({s,items:Object.fromEntries(['crop','mushroom','berry','water','grass','shedfiber','rope','wood','stone','herb','jerky','earthtruffle','flint'].map(k=>[k,{max:20}])),names:{},recipes:{},TECH:[],GEAR:{},TOOLS:[],FOOD:{},FOOD_STATS:{},DAY:100});
 vm.runInContext(medicineSource+html.slice(a,b)+';globalThis.exp={match:experimentMatch126,visible:recipeVisible126,recipes:EXPERIMENT126};',c);
 assert.equal(Object.keys(c.exp.recipes).length,12);assert.equal(c.exp.match('pot',{water:1,berry:1,mushroom:1,crop:1}),'hearthMedley');assert.equal(c.exp.match('workbench',{water:1,berry:1,mushroom:1,crop:1}),null);assert.equal(c.exp.match('pot',{water:1,berry:1}),null);
 assert.equal(c.exp.match('workbench',{grass:2,shedfiber:1,rope:1}),'braidedMantle');assert.equal(c.exp.visible('hearthMedley'),false);s.known.push('hearthMedley');assert.equal(c.exp.visible('hearthMedley'),true);assert.equal(c.exp.visible('axe'),true);
});

test('S0.90.44 notes are bounded, migrate old saves, reduce costs only through actual talents and do not reveal locked recipes',()=>{
 const a=html.indexOf('const RESEARCH127='),b=html.indexOf('function researchDesk127()',a);assert(a>=0&&b>a);
 const c=vm.createContext({EXPERIMENT126:{hearthMedley:{station:'pot'},rootBerryCompote:{station:'pot'},stoneWeave:{station:'workbench'}},Talents98:{has:()=>false}});vm.runInContext(html.slice(a,b)+';globalThis.api={valid:researchValid127,level:researchLevel127,cost:researchCost127};',c);
 const x=c.api;assert.equal(x.valid({}),true);assert.equal(x.valid({research27:{hearthMedley:1,stoneWeave:2}}),true);assert.equal(x.valid({research27:{hearthMedley:3}}),false);assert.equal(x.valid({research27:{mystery:1}}),false);assert.equal(x.valid({research27:[]}),false);assert.equal(x.level({},'hearthMedley'),0);
 assert.equal(x.cost('rootBerryCompote',0).twig,1);assert.equal(x.cost('rootBerryCompote',0,k=>k==='dualStudy').grass,undefined);assert.equal(x.cost('rootBerryCompote',1).grass,2);assert.equal(x.cost('rootBerryCompote',1,k=>k==='kitchen').grass,1);assert.equal(x.cost('stoneWeave',1,k=>k==='repairPro').grass,1);
 assert(html.includes('v.research27=v.research27??{}'));assert(html.includes('&&researchValid127(v)&&'));assert(html.includes('if(!ok){gearUndo(before);s.research27=notes;'));assert(html.includes("if(e.research)return researchCommit127(e)"));
});
test('S0.90.44 talent path cost includes all distinct unmet prerequisites without spending points',()=>{
 const a=html.indexOf('function treePath127(key)'),b=html.indexOf('function treePathRender127',a);
 const nodes=[['root','Root','','',[],1],['left','Left','','',['root'],1],['right','Right','','',['root'],1],['end','End','','',['left','right'],2]],owned=[];
 const c=vm.createContext({Talents98:{branches:[{nodes}],has:k=>owned.includes(k),state:()=>({available:3})}});
 vm.runInContext(html.slice(a,b)+';globalThis.path=treePath127;',c);assert.equal(c.path('end').required,5);assert.equal(c.path('end').missing.length,4);assert.equal(c.path('end').after,-2);owned.push('root','left');assert.equal(c.path('end').required,3);assert.equal(c.path('end').missing.length,2);
});

test('S0.90.44 conservative touch governor, desktop unchanged, long recovery and fixed work ring',()=>{
 const a=html.indexOf('const Steady115={'),b=html.indexOf('let terrainPolicy=',a);
 const ctx=vm.createContext({Steady112:{reset:v=>{v.hard=v.hotMs=v.coolMs=0}}});
 vm.runInContext(html.slice(a,b)+';globalThis.g=Steady115;',ctx);
 const fresh=()=>({hard:0,hotMs:0,coolMs:0}),touch=fresh(),desktop=fresh();
 let mt=null,dt=null;
 for(let i=0;i<24;i++){mt=mt||ctx.g.sample(touch,22,1000/30,30,1,30,true);dt=dt||ctx.g.sample(desktop,22,1000/30,30,1,30,false)}
 assert.equal(mt.q,30);assert.equal(mt.scale,.84);assert.equal(dt,null);
 let cool=fresh();for(let i=0;i<870;i++)assert.equal(ctx.g.sample(cool,3,1000/30,30,.84,30,true),null);
 let recover=null;for(let i=0;i<50;i++)recover=recover||ctx.g.sample(cool,3,1000/30,30,.84,30,true);
 assert.equal(recover.scale,1);
 assert(html.includes('workCosts28=new Float32Array(120)'));assert(html.includes('observeRender(work26,drawWall90)'));
 assert(html.includes('workCostPos28=workCostCount28=wallPos116=wallCount116=0'));
});
test('S0.90.44 discovery recipe list, stable controls, and fresh live permission at action contact',()=>{
 assert(html.includes('craftCatalogKey28===key&&craftRows95.size'));
 assert(html.includes('select.dataset.options28!==optionKey'));
 assert(html.includes('list.dataset.slots28!==slotKey'));
 assert(html.includes('permittedNow=!e.busy&&permitted(k,e)'));
 assert(html.includes('function permitted(k,e=null){if(!e)return permittedLive28(k)'));
 assert(html.includes('function permittedLive28(k){'));
});

test('S0.90.44 lobby actions keep unique semantic targets and original art without a new frame loop',()=>{
 const a=html.indexOf('id="lobby98"'),b=html.indexOf('id="menu"',a),markup=html.slice(a,b);
 for(const id of ['lobbySettings98','lobbyPlay98','lobbyPrepare29','lobbyJourneyBtn98','lobbyGuide98','lobbyHeaderRole29','lobbyExit98','lobbyCurrent98','lobbySaveState29','lobbyHp124','lobbyFood124','lobbySan124','lobbyGear124','lobbyPoints98','lobbyJourney98','lobbySeason124']){
  assert.equal([...markup.matchAll(new RegExp('id="'+id+'"','g'))].length,1,id);
 }
 assert.equal([...markup.matchAll(/data-character="(?:tut|chip)"/g)].length,2);
 assert(markup.indexOf('id="lobbySettings98"')<markup.indexOf('id="lobbyHome98"'));
 assert(markup.includes('aria-controls="lobbyWorld99"'));
 assert(markup.includes('aria-describedby="lobbyGoal124 lobbyGoalHint124 lobbyJourney98 lobbyJourneyLabel124"'));
 const css=html.slice(html.indexOf('<style id="lobbyStyle29">'),html.indexOf('</style>',html.indexOf('<style id="lobbyStyle29">')));
 assert(css.includes('var(--lobbyScene122)'));assert(css.includes('min-height:44px'));assert(!/animation\s*:|backdrop-filter|url\(['"]?https?:/.test(css));
});

test('S0.90.44 read-only dashboard uses real selected role, saves, rewards, season and stats',()=>{
 const qa=new Map(),el=id=>{if(!qa.has(id))qa.set(id,{textContent:'',hidden:false,dataset:{},style:{},attributes:{},setAttribute(k,v){this.attributes[k]=v}});return qa.get(id)};
 const roleButtons=['tut','chip'].map(id=>({dataset:{character:id},small:{},setAttribute(k,v){this[k]=v},querySelector(){return this.small}}));
 el('lobbyCharacters98').querySelectorAll=()=>roleButtons;
 for(const id of ['lobbyHp124','lobbyFood124','lobbySan124','lobbyHp124Bar','lobbyFood124Bar','lobbySan124Bar','lobbyGear124'])el(id).parentElement=el(id+'parent');
 const s={t:6*240,hp:84,food:61,san:95,dead:false,buildings:[{},{}],equip:'axe',armor:null,clothing:null,persona:'knowledge',chipForm:'base',inv:{axe:1},tools:{axe:[12]},freshness:{},torch:0};
 const j={count:4,chapters:[{name:'Chương I',complete:true,claimed:false,goals:[{done:true,name:'Đã xong',hint:'x'}]},{name:'Chương II',complete:false,claimed:false,goals:[{done:false,name:'Thu gỗ',hint:'Gom cành cây'}]},{complete:false,claimed:false,goals:[]}]};
 const ctx=vm.createContext({$:el,s,CHIP_MODE:false,DAY:240,lastGood:{},storageBlocked:false,storageConflict:false,saveError:false,storageStatus:'Bản lưu lỗi',Talents98:{state:()=>({available:3})},World99:{ordinal:()=>0,season:['Thu','Đông','Xuân','Hè'].map(name=>({name}))},journeyCount:()=>j.count,journeyStatus:()=>j,underground:()=>false,phase:()=> 'day',profile:()=>({hunger:.065}),FOOD:{},FOOD_STATS:{},items:{axe:{uses:20}},slots:()=>7,bagCapacity100:()=>16,names:{axe:'Rìu'},PROFILES:{knowledge:{name:'Tri Thức'}},ChipPreview90:{labels:{base:'Cơ bản'}}});
 const a=html.indexOf('const Readiness132=(()=>{'),b=html.indexOf('function worldReport124(){',a),c=html.indexOf('function lobbySummary98(){'),d=html.indexOf('function lobbyTree98(){',c);
 vm.runInContext(vitalsSource+mealSource+html.slice(a,b)+html.slice(c,d)+';globalThis.render=lobbySummary98',ctx);
 const before=JSON.stringify(s);ctx.render();
 assert.equal(el('lobbyPlay98').textContent,'Tiếp tục thế giới');assert.equal(el('lobbySaveState29').textContent,'Có bản lưu');
 assert.equal(el('lobbyStatus98').hidden,true);assert.equal(el('lobbyHp124').textContent,'84/120');assert.equal(el('lobbyHp124Bar').parentElement.attributes['aria-valuenow'],'84');assert.equal(el('lobbyHp124Bar').style.width,'70%');assert.equal(el('lobbyHp124Bar').parentElement.attributes['aria-valuemax'],'120');assert.equal(el('lobbyFood124').textContent,'61/150');assert.equal(el('lobbySan124').textContent,'95/110');
 assert.equal(el('lobbySeason124').textContent,'Đông · còn 1 ngày');assert.equal(el('lobbyJourneyBtn98').dataset.reward29,'true');
 assert.equal(el('lobbyGoal124').textContent,'Phần thưởng đang chờ');
 assert.equal(el('lobbyHeaderRole29').textContent,'Tút');assert.equal(roleButtons[0]['aria-pressed'],'true');
 assert.equal(el('lobbyJourney98').textContent,'4/12 mốc');assert.equal(el('lobbyJourneyMeter141').style.width,(4/12*100)+'%');
 assert.equal(JSON.stringify(s),before);
 ctx.CHIP_MODE=true;s.characterId='chip';ctx.lastGood=null;j.chapters[0].claimed=true;ctx.render();assert.equal(el('lobbyHp124').textContent,'84/90');assert.equal(el('lobbyFood124').textContent,'61/125');assert.equal(el('lobbySan124').textContent,'95/140');
 assert.equal(el('lobbyHeaderRole29').textContent,'Chip');assert.equal(el('lobbyPlay98').textContent,'Bắt đầu hành trình');assert.equal(roleButtons[1]['aria-pressed'],'true');assert.equal(el('lobbyGoal124').textContent,'Thu gỗ');assert.equal(el('lobbyJourneyBtn98').dataset.reward29,'false');
 s.dead=true;ctx.render();assert.equal(el('lobbySaveState29').textContent,'Đã kết thúc');assert.equal(el('lobbyPlay98').textContent,'Quản lý thế giới');assert.equal(el('lobbyStatus98').hidden,false);
 ctx.storageBlocked=true;ctx.render();assert.equal(el('lobbyStatus98').textContent,'Bản lưu lỗi');assert.equal(el('lobby98').dataset.world29,'blocked');
});

test('S0.90.44 direct plan, keyboard navigation and modal return preserve active route, focus and scroll',()=>{
 const els=new Map(),calls=[];let focus='';
 const el=id=>{if(!els.has(id))els.set(id,{hidden:false,scrollTop:0,attributes:{},dataset:{},setAttribute(k,v){this.attributes[k]=v},focus(){focus=id}});return els.get(id)};
 const ctx=vm.createContext({$:el,lobbyPage98:'home',lobbyOpen98:true,prepare117:null,cancelPrepare117(){calls.push('cancel-preload')},document:{documentElement:{dataset:{}}},cancelImport(){calls.push('cancel')},lobbySummary98(){calls.push('home')},lobbyTree98(){calls.push('tree')},codexRender124(){calls.push('codex')},campRender138(){calls.push('base')},worldMode99(t){calls.push('world:'+t)},worldRefresh99(){calls.push('world:refresh')},storageHUD(){},journeyOpen(){},menuTitle122(){},menuTab123(){},guideOpen91(){}});
 const a=html.indexOf("function lobbySet98(page='home',worldRoute29='storage'){"),b=html.indexOf('function lobbySummary98(){',a),c=html.indexOf('let lobbyModalReturn29=null;'),d=html.indexOf('// Populate the current encounter',c),e=html.indexOf('function lobbyNavInit29(){'),f=html.indexOf('function lobbyInit98(){',e);
 assert(a>=0&&b>a&&c>=0&&d>c&&e>=0&&f>e);
 vm.runInContext(html.slice(a,b)+html.slice(c,d)+html.slice(e,f)+';globalThis.nav=lobbyNavInit29;globalThis.panel=lobbyPanel98;globalThis.close=menuClose122',ctx);
 ctx.nav();el('lobbyPrepare29').onclick();assert.equal(ctx.lobbyPage98,'world');assert.deepEqual(calls,['world:plan']);assert.equal(focus,'worldPlanTab99');assert.equal(el('lobbyWorld99').hidden,false);
 el('lobby98').scrollTop=63;ctx.panel('settings');assert.equal(el('lobby98').hidden,true);assert.equal(focus,'menuClose122');el('lobby98').scrollTop=0;
 ctx.close();assert.equal(ctx.lobbyPage98,'world');assert.equal(el('lobby98').scrollTop,63);assert.equal(focus,'lobbySettings98');assert.equal(calls.at(-1),'world:refresh');
 let prevented=false;el('lobbyWorldTab99').onkeydown({key:'ArrowRight',preventDefault(){prevented=true}});assert(prevented);assert.equal(ctx.lobbyPage98,'codex');assert.equal(focus,'lobbyCodexTab124');
 el('lobbyCodexTab124').onkeydown({key:'Home',preventDefault(){}});assert.equal(ctx.lobbyPage98,'home');assert.equal(focus,'lobbyHomeTab98');
 el('lobbyTreeTab98').onkeydown({key:'ArrowRight',preventDefault(){}});assert.equal(ctx.lobbyPage98,'base');assert.equal(focus,'lobbyBaseTab138');assert.equal(calls.at(-1),'base');
});

// Execute actual entry/preparation/storage functions with instrumented DOM and RAF, rather than a separate implementation.
function entryHarness(){
 const els=new Map(),calls=[],state={x:100,y:100,t:700,dead:false,boss:{}};
 const el=id=>{if(!els.has(id))els.set(id,{hidden:id==='menu'||id==='preload117',disabled:false,textContent:'',dataset:{},attrs:{},setAttribute(k,v){this.attrs[k]=v},removeAttribute(k){delete this.attrs[k]},focus(){calls.push('focus:'+id)}});return els.get(id)};
 let now=200;
 const ctx=vm.createContext({$:el,s:state,paused:true,lobbyOpen98:true,lobbyPage98:'home',entered98:false,pageSuspended:false,leavingMode:false,storageBlocked:false,storageConflict:false,saveError:false,KEY:'save',BACKUP_KEY:'backup',prepare117:null,prepareRaf117:0,metrics:{},W:320,H:200,SIZE:1000,CHIP_MODE:false,images:[],document:{hidden:false,documentElement:{dataset:{lobby98:'true'}}},window:{__landscape29:{blocked:()=>false}},performance:{now:()=>now},raf:0,checkStorage(){calls.push('check');return true},lobbySet98(page,route){calls.push(page+':'+route);ctx.lobbyPage98=page},storageHUD(){calls.push('storageHUD')},worldRefresh99(){calls.push('world:refresh')},lobbySummary98(){calls.push('summary')},initWildlife121(){calls.push('wildlife')},resize(){calls.push('resize')},hud(){calls.push('hud')},draw(){calls.push('draw')},start(){calls.push('start');ctx.raf=8},stop(){calls.push('stop');ctx.raf=0},cancelAnimationFrame(id){calls.push('cancel:'+id)},requestAnimationFrame(fn){calls.push('raf');return 7},prepareLabel117(){},clamp:(n,a,b)=>Math.min(b,Math.max(a,n)),zoneCells117:()=>[[0,0]],underground:()=>true,faunaPlan117:()=>[],cacheGround117(){calls.push('ground')},mobile115:()=>true});
 const extract=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i+1);assert(i>=0&&j>i,[a,b]);return html.slice(i,j)};
 vm.runInContext(extract('function lobbyMessage30','function lobbySwitch98')+extract('function cancelPrepare117','function draw(alpha=1)')+extract('function lobbyStorageChanged30','window.addEventListener(\'storage\',lobbyStorageChanged30)')+';globalThis.entry=lobbyStart98;globalThis.prepare=prepareLobby117;globalThis.tick=prepareTick117;globalThis.finish=finishPrepare117;globalThis.storageChanged=lobbyStorageChanged30;',ctx);
 return {ctx,el,calls,state,setNow:t=>now=t};
}
test('S0.90.44 blocks entry when modal, route, orientation, hidden page, or leave state forbids it',()=>{
 for(const block of [c=>c.lobbyPage98='tree',c=>c.document.hidden=true,c=>c.pageSuspended=true,c=>c.leavingMode=true,c=>c.window.__landscape29.blocked=()=>true,c=>c.paused=false,c=>c.lobbyOpen98=false]){
  const {ctx,calls}=entryHarness();block(ctx);ctx.prepare();ctx.entry();assert(!calls.includes('start'));assert(!calls.includes('raf'));assert(!calls.includes('check'));
 }
 const {ctx,el,calls}=entryHarness();el('menu').hidden=false;ctx.prepare();ctx.entry();assert(!calls.includes('start'));
});
test('S0.90.44 duplicate play, stale completion and state changes never start simulation',()=>{
 const {ctx,el,calls}=entryHarness();ctx.prepare();assert.equal(ctx.prepareRaf117,7);assert.equal(el('preload117').hidden,false);assert.equal(el('lobbyPlay98').attrs['aria-busy'],'true');
 ctx.prepare();assert.equal(calls.filter(x=>x==='raf').length,1);ctx.lobbyPage98='codex';ctx.tick(205);assert.equal(ctx.prepare117,null);assert(el('preload117').hidden);assert(!el('lobbyPlay98').disabled);assert(!('aria-busy'in el('lobbyPlay98').attrs));ctx.finish(true);assert(!calls.includes('start'));
 ctx.lobbyPage98='home';ctx.prepare();ctx.s={...ctx.s};ctx.finish(true);assert(!calls.includes('start'));assert.equal(ctx.prepare117,null);
});
test('S0.90.44 storage recheck blocks stale completion and directs ended worlds to creation only if storage is safe',()=>{
 const {ctx,calls,state}=entryHarness();const before=JSON.stringify(state);
 ctx.prepare();ctx.checkStorage=()=>{ctx.storageConflict=true;ctx.saveError=true;return false};ctx.finish(true);
 assert(calls.includes('world:storage'));assert(!calls.includes('start'));assert.equal(JSON.stringify(state),before);assert.equal(ctx.entered98,false);
 const b=entryHarness();b.state.dead=true;b.ctx.prepare();assert(b.calls.includes('world:create'));assert(!b.calls.includes('raf'));
 const c=entryHarness();c.state.dead=true;c.ctx.checkStorage=()=>{c.ctx.storageConflict=true;return false};c.ctx.prepare();assert(c.calls.includes('world:storage'));assert(!c.calls.includes('world:create'));
});
test('S0.90.44 storage events cancel only relevant pending preload; summary is refreshed without navigating or saving',()=>{
 const {ctx,el,calls}=entryHarness();ctx.prepare();ctx.checkStorage=()=>{ctx.storageConflict=true;return false};
 ctx.storageChanged({key:'unrelated'});assert(ctx.prepare117);ctx.storageChanged({key:'backup'});assert.equal(ctx.prepare117,null);assert(el('preload117').hidden);assert(calls.includes('summary'));assert.equal(ctx.lobbyPage98,'home');assert(!calls.includes('start'));
});
test('S0.90.44 recoverable warmup and first-render errors leave controls usable, and retry starts once',()=>{
 const {ctx,el,calls}=entryHarness();ctx.prepare();ctx.cacheGround117=()=>{throw Error('injected raster failure')};ctx.prepare117.stage=0;ctx.tick(205);
 assert.equal(ctx.prepare117,null);assert.equal(ctx.metrics.preloadFailures30,1);assert(el('preload117').hidden);assert(!el('lobbyPlay98').disabled);assert(!el('lobbyStatus98').hidden);assert(!calls.includes('start'));
 ctx.draw=()=>{throw Error('injected render failure')};ctx.entry();assert.equal(ctx.metrics.entryFailures30,1);assert(ctx.lobbyOpen98&&ctx.paused&&!ctx.entered98);assert.equal(ctx.raf,0);assert(!el('lobby98').hidden);assert.equal(ctx.document.documentElement.dataset.lobby98,'true');
 ctx.draw=()=>calls.push('draw');ctx.entry();assert(!ctx.lobbyOpen98&&!ctx.paused&&ctx.entered98);assert.equal(calls.filter(x=>x==='start').length,1);assert.equal(ctx.raf,8);
});
test('S0.90.44 zero-sized view cannot start; normal timeout still permits a safe entry',()=>{
 const {ctx,el,calls,setNow}=entryHarness();ctx.W=0;ctx.prepare();assert(!calls.includes('raf'));assert(!el('lobbyStatus98').hidden);assert(!calls.includes('start'));
 ctx.W=320;ctx.prepare();setNow(5000);ctx.tick(5000);assert.equal(ctx.metrics.preloadDone117,false);assert(calls.includes('start'));assert.equal(ctx.prepare117,null);
});

function vitalsHarness(){
 const c=vm.createContext({});vm.runInContext(vitalsSource+';globalThis.V=Vitals131',c);return c.V;
}
function closeEnough(a,b){assert(Math.abs(a-b)<1e-6, a+' != '+b)}
test('S0.90.44 real independent character capacities and old normalized save round trip',()=>{
 const V=vitalsHarness(),t={hp:100,food:100,san:100,persona:'knowledge',seed:42},ch={...t,characterId:'chip',chipForm:'base'};
 V.decode(t);V.decode(ch);
 assert.deepEqual([t.hp,t.food,t.san],[120,150,110]);assert.deepEqual([ch.hp,ch.food,ch.san],[90,125,140]);
 const old={hp:37,food:61.25,san:89,persona:'rogue',seed:42,inv:{wood:7}},raw=JSON.stringify(old);
 const runtime=V.decode({...old});assert.deepEqual([runtime.hp,runtime.food,runtime.san],[44.4,91.875,97.9]);assert.equal(JSON.stringify(old),raw);
 const encoded=V.encode(runtime);assert.equal(JSON.stringify(encoded),raw);assert.equal(runtime.hp,44.4);
 // Save/export snapshot remains identical schema, and decode/encode cycles do not refill.
 for(let i=0;i<100;i++)assert.equal(JSON.stringify(V.encode(V.decode({...encoded}))),raw);
 assert(html.includes('const raw=JSON.stringify(Vitals131.encode(s))'));assert(html.includes('new Blob([JSON.stringify(Vitals131.encode(s))]'));
 assert(html.includes('snapshot:()=>JSON.parse(JSON.stringify(Vitals131.encode(s)))'));assert(html.includes('v.hp<=100&&v.food<=100&&v.san<=100'));
});
test('S0.90.44 daytime hunger differs from health and sanity; activity increases only hunger',()=>{
 const V=vitalsHarness(),a=V.decode({hp:100,food:100,san:100,persona:'knowledge'}),b={...a},c={...a};
 V.tick(a,60,.065,'day',false,false,false,0);V.tick(b,60,.065,'day',false,true,false,0);V.tick(c,60,.065,'day',false,false,true,0);
 closeEnough(a.hp,120);closeEnough(a.san,110);closeEnough(a.food,142.2);
 assert(b.food<c.food&&c.food<a.food);assert.equal(b.hp,120);assert.equal(c.san,110);
 const rogue=V.decode({hp:100,food:100,san:100,persona:'rogue'});V.tick(rogue,60,.085,'day',false,false,false,0);assert(rogue.food<a.food);
});
test('S0.90.44 dusk, darkness, source of light, starvation and caps are distinct',()=>{
 const V=vitalsHarness(),a=V.decode({hp:100,food:100,san:100,persona:'knowledge'});V.tick(a,20,.065,'dusk',false,false,false,0);
 closeEnough(a.san,108.5);closeEnough(a.hp,120);
 V.tick(a,20,.065,'night',false,false,false,0);closeEnough(a.san,100.1);closeEnough(a.hp,98);
 V.tick(a,20,.065,'night',true,false,false,0);closeEnough(a.san,104.1);closeEnough(a.hp,98);
 V.tick(a,100,.065,'night',true,false,false,0);closeEnough(a.san,110);closeEnough(a.hp,98);
 a.food=0;V.tick(a,40,.065,'day',false,false,false,0);closeEnough(a.hp,78);assert.equal(a.food,0);assert.equal(a.san,110);
 const chip=V.decode({characterId:'chip',chipForm:'base',persona:'knowledge',hp:100,food:100,san:100});const max=JSON.stringify(V.caps(chip));chip.chipForm='chaos';V.tick(chip,10,.065,'night',false,false,false,0);closeEnough(chip.san,132.8);closeEnough(chip.hp,79);assert.equal(JSON.stringify(V.caps(chip)),max);
});
test('S0.90.44 actual food application obeys real caps and independent health/satiety/sanity effects',()=>{
 const V=vitalsHarness(),s={hp:115,food:140,san:98,persona:'knowledge',t:0,inv:{meal:2,bad:1},freshness:{meal:[100,100],bad:[100]}};
 const ctx=vm.createContext({s,Vitals131:V,FOOD:{meal:100,bad:100},FOOD_STATS:{meal:[18,9,7],bad:[8,-4,-6]},spoil(){},has:()=>true,consume(){},clamp:(v,a,b)=>Math.min(b,Math.max(a,v))});
 const a=html.indexOf('function eatNow105('),b=html.indexOf('function hasFood(',a);assert(a>=0&&b>a);
 vm.runInContext(mealSource+html.slice(a,b)+';globalThis.eat=eatNow105',ctx);
 assert(ctx.eat('meal'));assert.deepEqual([s.hp,s.food,s.san],[120,150,105]);assert(ctx.eat('meal'));assert.deepEqual([s.hp,s.food,s.san],[120,150,110]);assert(!ctx.eat('meal'));
 s.food=140;s.hp=118;s.san=100;assert(ctx.eat('bad'));assert.deepEqual([s.hp,s.food,s.san],[114,148,94]);
});

// S0.90.44: test the exact functions wired to eating, armor, and the lobby snapshot.
function mealHarness(v,foods={berry:[18,0,0],tea:[5,6,30],meal:[50,12,6],meat:[20,-3,-6]},shelf={berry:100,tea:100,meal:100,meat:100}){
 const ctx=vm.createContext({v,FOOD:shelf,FOOD_STATS:foods,Vitals131:vitalsHarness()});
 vm.runInContext(mealSource+';globalThis.M=Meal132',ctx);
 return ctx;
}
test('food age applies 100/80/60% positive nutrition with exact FIFO and no reduction in raw-meat penalties',()=>{
 const v={t:100,hp:60,food:70,san:55,inv:{meat:1,meal:2},freshness:{meat:[120],meal:[200,125]}};
 const {M}=mealHarness(v);
 assert.equal(M.quality(100,151,100),1);assert.equal(M.quality(100,150,100),.8);assert.equal(M.quality(100,125,100),.6);
 assert.equal(M.oldest(v,'meal'),125);assert.deepEqual([...M.stats(v,'meal')],[30,7,4]);assert.deepEqual([...M.stats(v,'meat')],[12,-3,-6]);assert.deepEqual([...M.stats(v,'meal',100)],[0,0,0]);
 assert.equal(M.quality(100,Infinity,100),0);
});
test('quick-eat chooses a safe useful serving by current needs and refuses raw meat or expired portions',()=>{
 const v={t:0,hp:120,food:150,san:32,inv:{berry:1,tea:1,meal:1,meat:1},freshness:{berry:[100],tea:[100],meal:[100],meat:[100]}};
 const {M}=mealHarness(v);assert.equal(M.choose(v),'tea');v.san=110;v.food=100;assert.equal(M.choose(v),'meal');
 v.food=135;assert.equal(M.choose(v),'berry');
 v.freshness.berry=[0];v.inv.tea=0;v.inv.meal=0;assert.equal(M.choose(v),null);
 v.food=150;assert.equal(M.choose(v),null);assert.equal(M.useful(v,[0,-3,-6]),false);
});
test('quick-eat breaks equivalent ties by expiry and does not sort/mutate saved inventory',()=>{
 const v={t:0,hp:120,food:130,san:110,inv:{a:1,b:1},freshness:{a:[90],b:[85]}};
 const before=JSON.stringify(v),{M}=mealHarness(v,{a:[20,0,0],b:[20,0,0]},{a:100,b:100});
 assert.equal(M.choose(v),'b');assert.equal(JSON.stringify(v),before);
});
test('actual meal contact rechecks quality at bite and shares nutrition with home-table transaction',()=>{
 const v={t:75,hp:90,food:75,san:50,inv:{meal:2},freshness:{meal:[100,200]}},V=vitalsHarness(),ctx=mealHarness(v,{meal:[50,12,6]},{meal:100});
 Object.assign(ctx,{s:v,spoil(){},has:k=>v.inv[k]>0,consume(k){v.inv[k]--;v.freshness[k].sort((a,b)=>a-b).shift()},clamp:(v,a,b)=>Math.min(b,Math.max(a,v)),tableMealQuote112:()=>'',inventoryTxn111(fn){fn();return true},notice(){}});
 const a=html.indexOf('function eatNow105('),b=html.indexOf('function hasFood(',a),c=html.indexOf('function tableCommit112('),d=html.indexOf('\nfunction ',c+10);
 vm.runInContext(html.slice(a,b)+html.slice(c,d)+';globalThis.bite=eatNow105;globalThis.table=tableCommit112',ctx);
 assert(ctx.bite('meal'));assert.deepEqual([v.food,v.hp,v.san],[105,97,54]);
 assert(ctx.table({key:'meal',table:{}}));assert.deepEqual([v.food,v.hp,v.san],[150,109,64]);
 assert.equal(v.inv.meal,0);
});
test('armor floors percentage damage, consumes exactly prevented points and cannot grant total immunity',()=>{
 const s={armor:'armor',tools:{armor:[10]},t:0,talentGuard92:0},ctx=vm.createContext({s,GEAR:{armor:{block:.55}},has:()=>s.tools.armor[0]>0,useTool(k,n){s.tools[k][0]-=n}});
 const a=html.indexOf('const Armor132='),b=html.indexOf('function weaponDetail29',a);
 vm.runInContext(html.slice(a,b)+';globalThis.hit=physicalDamage;globalThis.A=Armor132;',ctx);
 assert.equal(ctx.hit(0),0);assert.equal(ctx.hit(1),1);assert.equal(s.tools.armor[0],10);
 assert.equal(ctx.hit(10),5);assert.equal(s.tools.armor[0],5);assert.equal(ctx.hit(20),15);assert.equal(s.tools.armor[0],0);assert.equal(ctx.hit(10),10);
 for(let hit=1;hit<=100;hit++) for(const rate of [.48,.55,.6,.72,.8]){const block=ctx.A.blocked(hit,rate,50);assert(block<=hit-1&&block<=50&&block>=0&&block<=hit*rate)}
});
test('readiness snapshot uses only live portions, actual durability, carried light and compatible real capacities',()=>{
 const v={t:100,food:75,hp:100,san:110,inv:{berry:3,meat:1,cooked:1,torch:2,axe:1,armor:1},freshness:{berry:[110,190,80],meat:[190],cooked:[190]},tools:{axe:[4],armor:[60]},equip:'axe',armor:'armor',clothing:null,torch:0};
 const ctx=mealHarness(v,{berry:[18,0,0],meat:[20,-3,-6],cooked:[26,3,0]},{berry:100,meat:100,cooked:100});
 Object.assign(ctx,{items:{axe:{uses:20},armor:{uses:80}}});
 const a=html.indexOf('const Readiness132=(()=>{'),b=html.indexOf('function lobbyReadiness132()',a);
 vm.runInContext(html.slice(a,b)+';globalThis.R=Readiness132',ctx);
 const before=JSON.stringify(v),r=ctx.R.report(v,.065,240);
 assert.deepEqual([r.portions,r.safe,r.raw,r.near,r.nutrition,r.lights,r.activeLight,r.worn],[4,1,3,1,26,2,false,true]);
 assert.deepEqual(Array.from(r.gear,x=>x.pct),[20,75]);closeEnough(r.days,101/(.13*240));assert.equal(JSON.stringify(v),before);
});
test('readiness controls navigate to live codex and maintain separate home routes; no animation or background loop',()=>{
 const els=new Map(),calls=[],el=id=>{if(!els.has(id))els.set(id,{focus(){calls.push('focus:'+id)},scrollIntoView(){calls.push('scroll:'+id)}});return els.get(id)};
 const ctx=vm.createContext({$:el,lobbySet98:p=>calls.push(p),codexTab124:t=>calls.push(t),codexQuery124:'',codexRender124:()=>calls.push('search')});
 const a=html.indexOf('function lobbyReadyInit132'),b=html.indexOf('function lobbyDashboard124',a);
 vm.runInContext(html.slice(a,b)+';globalThis.init=lobbyReadyInit132',ctx);ctx.init();
 el('lobbyReadyJump132').onclick();assert.deepEqual(calls.slice(0,2),['focus:lobbyReady132','scroll:lobbyReady132']);
 el('readyFood132').onclick();assert(calls.includes('inventory'));el('readyLight132').onclick();assert(calls.includes('recipes'));assert.equal(el('codexSearch124').value,'Đuốc');el('readyGear132').onclick();assert(calls.includes('gear'));
 for(const id of ['lobbyReady132','lobbyReadyJump132','readyFood132','readyLight132','readyGear132','lobbyPhase132'])assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
 const css=html.slice(html.indexOf('<style id="lobbyStyle132">'),html.indexOf('</style>',html.indexOf('<style id="lobbyStyle132">')));
 assert(!/animation\s*:|backdrop-filter|url\(['"]?https?:/.test(css));
 assert(html.includes('lobbyDashboard124();lobbyReadiness132();'));
 assert(html.includes("base:{speed:112,hunger:.065,gather:.8,dmg:.88,"));
});

function conditionHarness(v,foods={berry:[18,0,0],cooked:[26,3,0],meat:[20,-3,-6],mushroom:[12,0,3],herbtonic:[14,7,18]},shelf={berry:100,cooked:100,meat:100,mushroom:100,herbtonic:100}){
 const ctx=vm.createContext({v,FOOD:shelf,FOOD_STATS:foods,Vitals131:vitalsHarness()});
 vm.runInContext(mealSource+';globalThis.C=Condition133;globalThis.M=Meal132;',ctx);return ctx;
}
const newBody=()=>({hp:120,food:100,san:110,t:0,persona:'knowledge',wet:0,bodyTemp:33,inv:{},freshness:{}});
test('legacy normalized world is healthy by default; new optional condition is bounded and persists without resetting vitals or form',()=>{
 const v=newBody(),{C}=conditionHarness(v),V=vitalsHarness();
 assert(C.valid(v));const before=JSON.stringify(v);C.normalize(v);assert.equal(JSON.stringify(v),before);
 C.afterMeal(v,'meat',1);assert(C.valid(v));const wire=V.encode(v);
 assert.equal(wire.hp,100);assert.equal(wire.food,66.6666667);assert.deepEqual(wire.gut133,v.gut133);
 const read=V.decode(JSON.parse(JSON.stringify(wire)));C.normalize(read);
 assert.equal(C.level(read),1);read.persona='rogue';assert.equal(C.left(read),55);
 const chip={...newBody(),characterId:'chip',chipForm:'base',hp:90,food:125,san:140};
 C.afterMeal(chip,'meat',1);chip.chipForm='storm';assert.equal(C.level(chip),1);
 assert(!C.valid({...v,gut133:{load:100,level:0,until:0,riskUntil:55}}));
 assert(!C.valid({...v,gut133:{load:0,level:3,until:100,riskUntil:0}}));
 assert(!C.valid({...v,gut133:{load:0,level:2,until:999999,riskUntil:0}}));
 assert(!C.valid({...v,gut133:{load:1,level:0,until:0,riskUntil:121}}));
 assert(html.includes('function valid(v){return v&&Condition133.valid(v)'));
 assert(html.includes('function migrate(v){Condition133.normalize(v)'));
});
test('raw meat and raw cave mushrooms cause illness immediately, cooked and preserved meals do not',()=>{
 const v=newBody(),{C}=conditionHarness(v);
 for(const k of ['roast','cooked','bakedcrop','stew','jerky','mushroomragout','rootbroth']){assert.equal(C.afterMeal(v,k,.6),'');assert(!v.gut133)}
 assert.match(C.afterMeal(v,'meat',1),/nhẹ/);assert.equal(C.level(v),1);assert.equal(C.left(v),55);
 assert.match(C.afterMeal(v,'mushroom',1),/nặng/);assert.equal(C.level(v),2);assert.equal(C.left(v),145);
 for(let i=0;i<10;i++)C.afterMeal(v,'meat',.6);
 assert.equal(C.left(v),180);assert(C.valid(v));assert.equal(C.effect('meat',0),'Đã hỏng · không ăn được');
});
test('raw fruit and roots accumulate deterministic exposure; aging raises dose and expiry clears risk',()=>{
 const v=newBody(),{C}=conditionHarness(v);
 C.afterMeal(v,'berry',1);assert.equal(C.risk(v),34);assert.equal(C.level(v),0);
 C.afterMeal(v,'crop',1);assert.equal(C.risk(v),68);assert.equal(C.level(v),0);
 C.afterMeal(v,'berry',1);assert.equal(C.risk(v),0);assert.equal(C.level(v),1);
 const b=newBody();C.afterMeal(b,'berry',.6);assert.equal(C.risk(b),74);C.afterMeal(b,'berry',.6);assert.equal(C.level(b),2);
 const x=newBody();C.afterMeal(x,'berry',1);x.t=121;C.tick(x,1,false);assert.equal(C.risk(x),0);assert(!x.gut133);
});
test('illness costs actual points only during active simulated time, with partial final step and no duplicate recovery',()=>{
 const v=newBody(),{C}=conditionHarness(v);C.afterMeal(v,'meat',1);
 const snap=JSON.stringify(v);for(let i=0;i<50;i++)C.view(v);assert.equal(JSON.stringify(v),snap);
 v.t=10;assert.equal(C.tick(v,10,false),false);closeEnough(v.food,99.1);closeEnough(v.san,109.5);assert.equal(v.hp,120);
 v.t=60;assert(C.tick(v,50,false));closeEnough(v.food,95.05);closeEnough(v.san,107.25);assert(!v.gut133);assert(!C.tick(v,1,false));
 const b=newBody();C.afterMeal(b,'meat',.6);b.t=10;C.tick(b,10,false);closeEnough(b.hp,118.8);closeEnough(b.food,98.2);closeEnough(b.san,108.8);
 b.t=20;C.tick(b,10,true);closeEnough(b.hp,118.8);closeEnough(b.food,96.4);closeEnough(b.san,107.6);
 assert(html.includes("function step(dt){if(paused||s.dead)return"));
 assert(html.includes("Condition133.tick(s,dt,!!resting&&!move)"));
});
test('disease drains and exhaustion never produce negative vitals; ordinary walking slows without affecting dodge',()=>{
 const v=newBody(),{C}=conditionHarness(v);v.hp=.1;v.food=.1;v.san=.1;C.afterMeal(v,'meat',.6);
 closeEnough(C.walkFactor(v),.828);v.t=4;C.tick(v,4,false);assert.deepEqual([v.hp,v.food,v.san],[0,0,0]);
 const b=newBody();b.food=22.5;assert.equal(C.walkFactor(b),.9);b.food=22.51;assert.equal(C.walkFactor(b),1);
 assert(html.includes("evading?combat88.dodge.speed:profile().speed*Condition133.walkFactor(s)"));
});
test('safe-auto choice will avoid any serving that would trigger disease and can select medicinal tea at full vitals',()=>{
 const v=newBody(),{C,M}=conditionHarness(v);
 v.inv={berry:4,meat:1};v.freshness={berry:[100,100,100,100],meat:[100]};
 assert.equal(M.choose(v),'berry');C.afterMeal(v,'berry',1);C.afterMeal(v,'berry',1);assert.equal(M.choose(v),null);
 v.inv.cooked=1;v.freshness.cooked=[100];assert.equal(M.choose(v),'cooked');
 C.afterMeal(v,'meat',1);v.hp=120;v.food=150;v.san=110;v.inv.herbtonic=1;v.freshness.herbtonic=[100];assert(M.canEat(v,'herbtonic'));assert.equal(M.choose(v),'herbtonic');assert(!M.canEat(v,'cooked'));
 const before=C.left(v);C.afterMeal(v,'herbtonic',.8);assert.equal(C.left(v),before-28);
});
test('actual raw bite is atomic, yields nutrition and durable disease, or rolls both back on a storage error',()=>{
 const v=newBody();v.inv={meat:2,herbtonic:1};v.freshness={meat:[100,100],herbtonic:[100]}
 const ctx=conditionHarness(v);let fail=false,commits=0,notices=[];
 Object.assign(ctx,{s:v,spoil(){},has:k=>v.inv[k]>0,consume(k){v.inv[k]--;v.freshness[k].shift()},clamp:(v,a,b)=>Math.min(b,Math.max(a,v)),notice:m=>notices.push(m),inventoryTxn111(edit,rollback){const inv={...v.inv},fresh=JSON.parse(JSON.stringify(v.freshness));edit();if(fail){v.inv=inv;v.freshness=fresh;rollback();return false}commits++;return true}});
 const a=html.indexOf('function eatNow105('),b=html.indexOf('function hasFood(',a);vm.runInContext(html.slice(a,b)+';globalThis.bite=eatNow105;',ctx);
 assert(ctx.bite('meat'));assert.deepEqual([v.hp,v.food,v.san],[117,120,104]);assert.equal(ctx.C.level(v),1);assert.equal(v.inv.meat,1);assert.equal(commits,1);assert.match(notices.at(-1),/Bệnh/);
 fail=true;const before=JSON.stringify(v);assert(!ctx.bite('meat'));assert.equal(JSON.stringify(v),before);
 fail=false;assert(ctx.bite('herbtonic'));assert.equal(ctx.C.left(v),20);assert.equal(v.inv.herbtonic,0);assert.equal(commits,2);
});
test('drinking water and resting shorten symptoms, do not accidentally heal HP or cool a cold character, and obey rollback',()=>{
 const v=newBody();v.inv={water:2};v.bodyTemp=20;const ctx=conditionHarness(v);ctx.C.afterMeal(v,'meat',1);
 let fail=false;Object.assign(ctx,{s:v,has:k=>v.inv[k]>0,consume:k=>v.inv[k]--,notice(){},inventoryTxn111(edit,rollback){const inv={...v.inv};edit();if(fail){v.inv=inv;rollback();return false}return true}});
 const a=html.indexOf('function useNow105('),b=html.indexOf('\n\nconst images=',a);vm.runInContext(html.slice(a,b)+';globalThis.use=useNow105;',ctx);
 assert(ctx.use('drink','water'));assert.equal(v.bodyTemp,20);assert.equal(ctx.C.left(v),45);assert.equal(v.hp,120);assert.equal(v.inv.water,1);
 fail=true;const before=JSON.stringify(v);assert(!ctx.use('drink','water'));assert.equal(JSON.stringify(v),before);
 ctx.C.relieve(v,18,25);assert.equal(ctx.C.left(v),27);ctx.C.relieve(v,32,35);assert(!v.gut133);
 assert(html.includes('Condition133.relieve(s,18,25)'));assert(html.includes('Condition133.relieve(s,32+Math.min(12,comfort*4),35)'));
});
test('condition UI reports actual active signs without mutating the save, has no extra animation or timer',()=>{
 const v=newBody(),{C}=conditionHarness(v);C.afterMeal(v,'meat',.6);v.food=10;v.wet=80;v.bodyTemp=4;const before=JSON.stringify(v),report=C.view(v);
 assert.equal(report.sick,2);assert(report.fatigue&&report.wet);assert.equal(report.temperature,'Lạnh nguy cấp');assert.match(report.detail,/Bệnh đường ruột nặng/);assert.match(report.detail,/Đói kiệt sức/);assert.equal(JSON.stringify(v),before);
 for(const id of ['conditionBadge133','conditionDetails133','readyCondition133','readyConditionTitle133','readyConditionDetail133'])assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
 const css=html.slice(html.indexOf('<style id="conditionStyle133">'),html.indexOf('</style>',html.indexOf('<style id="conditionStyle133">')));assert(!/animation\s*:|backdrop-filter|url\(['"]?https?:/.test(css));
 assert(!/setInterval|setTimeout|requestAnimationFrame/.test(conditionSource));
 assert(html.includes('conditions133:()=>Condition133.view(s)'));
});

function medicineContext(v){
 const ctx=vm.createContext({v,FOOD:{},FOOD_STATS:{},Vitals131:vitalsHarness()});
 vm.runInContext(mealSource+';globalThis.D=Medicine134;globalThis.C=Condition133;globalThis.M=Meal132;',ctx);
 for(const [k,f] of Object.entries(ctx.D.formula)){ctx.FOOD[k]=f.days*240;ctx.FOOD_STATS[k]=Array.from(f.stats)}
 return ctx;
}
test('apothecary is a closed registry with three original ingredients and eight distinct medicines',()=>{
 const v=newBody(),{D}=medicineContext(v);
 assert.equal(Object.keys(D.herbs).length,3);assert.equal(Object.keys(D.formula).length,8);
 for(const [k,f] of Object.entries(D.formula)){
  assert(f.field||f.materials.water>=1);assert(Object.keys(f.materials).some(x=>D.isHerb(x)));assert.equal(f.stats[0],0);assert(f.field||f.seconds>=8&&f.seconds<=16);assert(f.days>=2&&f.days<=5);assert(D.is(k));
 }
 assert.equal(D.formula.clearAntidote.research,true);
 assert.equal(D.formula.rootTonic.stats[1],22);assert.equal(D.formula.violetElixir.stats[2],28);
 assert.equal(D.is('fakePotion'),false);assert.equal(D.isHerb('herb'),false);
 assert(html.includes("const COOK102=Object.freeze({...Object.fromEntries(Object.entries(Medicine134.formula)"));
 assert(html.includes('FOOD[k]=DAY*f.days;FOOD_STATS[k]=f.stats'));
 assert(html.includes('Medicine134.herbs[j.k]?.renew'));
});
test('medicinal plants are deterministic, independently identified, bounded, nonoverlapping and available near spawn',()=>{
 const {D}=medicineContext(newBody());
 const hash=(x,y,n)=>((Math.imul(x+137,374761393)^Math.imul(y+263,668265263)^Math.imul(n+17,2246822519))>>>0)/4294967296;
 let n=0;const kinds=new Set();
 for(let cy=0;cy<16;cy++)for(let cx=0;cx<16;cx++){
  const orig={id:cx+','+cy+':0',x:cx*256+128,y:cy*256+100,k:'tree'};
  const arr=[orig],again=[{...orig}];const b=(x,y)=>(cx+cy)%6;
  D.patch(cx,cy,arr,hash,b);D.patch(cx,cy,again,hash,b);
  assert.equal(JSON.stringify(arr),JSON.stringify(again));assert.equal(arr[0],orig);assert(arr.length<=(cx===8&&cy===8?3:2));
  for(const a of arr.slice(1)){assert(a.id.startsWith('med134:'));assert(D.isHerb(a.k));assert(a.x>=0&&a.x<=4096&&a.y>=0&&a.y<=4096);assert(Math.hypot(a.x-orig.x,a.y-orig.y)>=22);kinds.add(a.k);n++}
 }
 assert(n>100&&n<=257);assert.equal(kinds.size,3);
 const start=[];D.patch(8,8,start,hash,()=>0);assert.equal(start.length,2);assert(start.every(x=>x.k==='silverleaf'));
});
test('antidote cures severe illness and exposure at full freshness; aged dose cannot reset longer illness',()=>{
 const v=newBody(),{C,D,M}=medicineContext(v);v.food=150;v.inv={clearAntidote:1};v.freshness={clearAntidote:[1200]};
 C.afterMeal(v,'meat',.6);C.afterMeal(v,'meat',1);C.afterMeal(v,'berry',1);assert.equal(C.left(v),180);assert.equal(C.risk(v),34);
 assert(M.canEat(v,'clearAntidote'));C.afterMeal(v,'clearAntidote',.6);assert.equal(C.left(v),72);assert.equal(C.risk(v),0);
 C.afterMeal(v,'clearAntidote',1);assert.equal(C.level(v),0);assert(!v.gut133);assert(!M.canEat(v,'clearAntidote'));
 C.afterMeal(v,'berry',1);assert(M.canEat(v,'clearAntidote'));assert.equal(M.choose(v),null);C.afterMeal(v,'clearAntidote',1);assert(!v.gut133);
 assert.equal(D.dose('clearAntidote',.8),144);assert.equal(D.exposure('clearAntidote',.6),60);
});
test('warming and cooling remedies apply only at the correct threshold and cannot overshoot',()=>{
 const v=newBody(),{C,D,M}=medicineContext(v);v.food=150;v.inv={warmBrew:1,coolDraft:1};v.freshness={warmBrew:[960],coolDraft:[960]};
 assert(!M.canEat(v,'warmBrew')&&!M.canEat(v,'coolDraft'));
 v.bodyTemp=13;assert(M.canEat(v,'warmBrew'));assert(!M.canEat(v,'coolDraft'));assert.equal(M.choose(v),'warmBrew');C.afterMeal(v,'warmBrew',.6);closeEnough(v.bodyTemp,17.8);
 C.afterMeal(v,'warmBrew',1);closeEnough(v.bodyTemp,25.8);assert(!M.canEat(v,'warmBrew'));
 v.bodyTemp=38;assert(!M.canEat(v,'warmBrew'));C.afterMeal(v,'coolDraft',1);assert.equal(v.bodyTemp,33);assert(!M.canEat(v,'coolDraft'));assert.equal(v.hp,120);assert.equal(v.san,110);assert.equal(v.food,150);
});
test('actual medicinal use is atomic for temperature, symptoms, HP and inventory on quota failure',()=>{
 const v=newBody(),ctx=medicineContext(v);v.bodyTemp=12;v.inv={warmBrew:1,clearAntidote:1,rootTonic:1};v.freshness={warmBrew:[960],clearAntidote:[1200],rootTonic:[960]};v.hp=80;
 let fail=true;Object.assign(ctx,{s:v,spoil(){},has:k=>v.inv[k]>0,consume(k){v.inv[k]--;v.freshness[k].shift()},clamp:(v,a,b)=>Math.min(b,Math.max(a,v)),notice(){},inventoryTxn111(edit,rollback){const inv={...v.inv},fresh=JSON.parse(JSON.stringify(v.freshness));edit();if(fail){v.inv=inv;v.freshness=fresh;rollback();return false}return true}});
 const a=html.indexOf('function eatNow105('),b=html.indexOf('function hasFood(',a);vm.runInContext(html.slice(a,b)+';globalThis.bite=eatNow105;',ctx);
 ctx.C.afterMeal(v,'meat',1);const before=JSON.stringify(v);assert(!ctx.bite('warmBrew'));assert.equal(JSON.stringify(v),before);assert(!ctx.bite('clearAntidote'));assert.equal(JSON.stringify(v),before);assert(!ctx.bite('rootTonic'));assert.equal(JSON.stringify(v),before);
 fail=false;assert(ctx.bite('warmBrew'));assert.equal(v.bodyTemp,20);assert(ctx.bite('clearAntidote'));assert.equal(ctx.C.level(v),0);assert(ctx.bite('rootTonic'));assert.equal(v.hp,102);assert.equal(v.inv.rootTonic,0);
});
test('prepared medicines remain separate from nutrition and distinguish gut remedy availability',()=>{
 const v=newBody(),ctx=medicineContext(v);v.t=10;v.inv={warmBrew:1,rootTonic:1,clearAntidote:2,silverleaf:3,berry:1};v.freshness={warmBrew:[900],rootTonic:[900],clearAntidote:[0,1200],berry:[200]};
 ctx.FOOD.berry=240;ctx.FOOD_STATS.berry=[18,0,0];ctx.items={};v.tools={};v.torch=0;
 const a=html.indexOf('const Readiness132=(()=>{'),b=html.indexOf('function lobbyReadiness132()',a);vm.runInContext(html.slice(a,b)+';globalThis.R=Readiness132',ctx);
 const report=ctx.R.report(v,.065,240);assert.equal(report.portions,1);assert.equal(report.raw,1);assert.equal(report.safe,0);assert.equal(report.nutrition,0);assert.equal(report.remedies,3);assert.equal(report.gutRemedies,1);
});
test('real kitchen batch consumes herbs and fuel exactly once, gates collection, and rolls back on failed persistence',()=>{
 const v=newBody(),ctx=medicineContext(v),pot={k:'pot',cook102:null};Object.assign(v,{inv:{silverleaf:3,water:2,wood:1},known:[],journey:{done:0,claimed:0}});const r=ctx.D.formula.silverTea;
 let fail=false,staged=null,reachable=true;
 Object.assign(ctx,{homesteadReach111:()=>reachable,beginInteraction105:(kind,e)=>{staged=e;return true},s:v,names:{silverTea:'Trà thanh sương'},recipes:{silverTea:r.materials},COOK102:{silverTea:r.seconds},TECH:[],selected:null,busy100:()=>false,kitchenPot102:()=>pot,permitted:()=>true,craftFits100:(k,n)=>n===2&&v.inv.silverleaf>=2&&v.inv.water>=2&&v.inv.wood>=1,consume:(k,n=1)=>v.inv[k]-=n,add(k){v.inv[k]=(v.inv[k]||0)+1;(v.freshness[k]??=[]).push(v.t+ctx.FOOD[k])},Talents98:{cookTime:(k,n)=>r.seconds+(n-1)*3,fresh:f=>f},DAY:240,clamp:(x,a,b)=>Math.min(b,Math.max(a,x)),save:()=>!fail,hud(){},notice(){},poseAction(){},slots:()=>1,bagCapacity100:()=>16});
 const a=html.indexOf('function kitchenValid102('),b=html.indexOf('function openKitchen102(',a);vm.runInContext(html.slice(a,b)+';globalThis.start=startCook102;globalThis.collect=collectCook102;globalThis.commit=collectCookCommit138;globalThis.valid=kitchenValid102;',ctx);
 fail=true;ctx.start('silverTea',2);assert.deepEqual({...v.inv},{silverleaf:3,water:2,wood:1});assert.equal(pot.cook102,null);
 fail=false;ctx.start('silverTea',2);assert.deepEqual({...v.inv},{silverleaf:1,water:0,wood:0});assert.equal(pot.cook102.n,2);assert(ctx.valid({t:v.t,buildings:[pot]}));ctx.collect(pot);assert.equal(v.inv.silverTea,undefined);
 v.t=pot.cook102.ready;assert(ctx.collect(pot));assert.equal(v.inv.silverTea,undefined);reachable=false;assert.equal(ctx.commit(staged),false);reachable=true;fail=true;assert.equal(ctx.commit(staged),false);assert.equal(v.inv.silverTea,undefined);assert.equal(pot.cook102.n,2);fail=false;assert(ctx.commit(staged));assert.equal(ctx.commit(staged),false);assert.equal(v.inv.silverTea,2);assert.equal(v.freshness.silverTea.length,2);assert.equal(pot.cook102,null);
});
test('character gallery has actual stats, unique portraits, and keyboard focus without selecting or reloading',()=>{
 const markup=html.slice(html.indexOf('id="lobbyCharacters98"'),html.indexOf('class="lobbyProfile124"'));
 assert(markup.includes('rolePortrait134')&&markup.includes('roleStats134'));assert.equal([...markup.matchAll(/data-character=/g)].length,2);
 for(const id of ['readyMedicine134','readyMedicineHint134'])assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
 const cards=Array.from({length:6},(_,i)=>({dataset:{character:'role'+i},focus(){calls.push('focus'+i)},scrollIntoView(){calls.push('scroll'+i)}})),calls=[];
 const ctx=vm.createContext({$:()=>({querySelectorAll:()=>cards}),lobbySwitch98:k=>calls.push(k)});
 const a=html.indexOf("const roster=$('lobbyCharacters98');"),b=html.indexOf("$('lobbyBack98').onclick=",a);
 vm.runInContext(html.slice(a,b),ctx);
 cards[0].onkeydown({key:'ArrowLeft',preventDefault(){}});assert.deepEqual(calls,['focus5','scroll5']);cards[5].onclick();assert.equal(calls.at(-1),'role5');
 cards[2].onkeydown({key:'Home',preventDefault(){}});assert.deepEqual(calls.slice(-2),['focus0','scroll0']);
 cards[0].onkeydown({key:'ArrowUp',preventDefault(){}});assert.deepEqual(calls.slice(-2),['focus5','scroll5']);
 cards[5].onkeydown({key:'ArrowDown',preventDefault(){}});assert.deepEqual(calls.slice(-2),['focus0','scroll0']);
 const css=html.slice(html.indexOf('<style id="lobbyGallery134">'),html.indexOf('</style>',html.indexOf('<style id="lobbyGallery134">')));
 assert(css.includes('scroll-snap-type:x')&&css.includes('grid-auto-columns')&&css.includes('max-height:500px'));assert(!/animation\s*:|backdrop-filter|https?:/.test(css));
});

function triageContext(v){
 const ctx=medicineContext(v);
 ctx.Talents98={salveHP:()=>18};
 vm.runInContext('globalThis.T=Triage135;',ctx);
 return ctx;
}
test('first-aid assessment is read-only, caps actual next dose and accounts for aging and legacy salve',()=>{
 const v=newBody();Object.assign(v,{hp:111.5,san:108,t:10,inv:{fieldCompress:1,rootTonic:1,salve:1,dewRemedy:1,clearAntidote:1},freshness:{fieldCompress:[100],rootTonic:[970],dewRemedy:[100],clearAntidote:[0]}});
 const {C,T}=triageContext(v);C.afterMeal(v,'meat',1);
 const old=JSON.stringify(v);let a=T.assess(v);
 assert.equal(a.entries.length,5);assert.equal(T.quote(v,'clearAntidote').usable,false);
 assert.equal(T.quote(v,'fieldCompress').q,.6);assert.equal(T.quote(v,'fieldCompress').hp,7);
 assert.equal(T.quote(v,'rootTonic').hp,8.5);assert.equal(T.quote(v,'salve').hp,8.5);
 assert.equal(T.quote(v,'dewRemedy').relief,23);assert.equal(T.quote(v,'dewRemedy').san,2);
 assert.equal(a.best.k,'dewRemedy');assert.equal(JSON.stringify(v),old);
 v.hp=120;v.san=110;C.relieve(v,180,100);assert.equal(T.assess(v).best,null);
});
test('quick eating does not consume medicine implicitly, explicit medication uses correct interaction action',()=>{
 const v=newBody();v.hp=70;v.inv={rootTonic:1,fieldCompress:1};v.freshness={rootTonic:[960],fieldCompress:[480]};
 const ctx=triageContext(v);assert(ctx.M.choose(v));assert.equal(ctx.M.choose(v,false),null);
 let action=null;Object.assign(ctx,{s:v,selected:'rootTonic',combatBusy:()=>false,spoil(){},has:k=>v.inv[k]>0,notice(){},beginInteraction105:(k,d)=>(action=[k,d.key],true),hud(){}});
 const i=html.indexOf('function eat(k=null){'),j=html.indexOf('function eatNow105(k){',i);
 vm.runInContext(html.slice(i,j)+';globalThis.eat=eat;',ctx);
 ctx.eat();assert.equal(action,null);
 ctx.eat('rootTonic');assert.deepEqual(action,['drink','rootTonic']);
 ctx.eat('fieldCompress');assert.deepEqual(action,['heal','fieldCompress']);
});
test('field compress can be crafted away from a pot, spends exact ingredients, and restores inventory on failure',()=>{
 const v=newBody(),ctx=triageContext(v);v.inv={silverleaf:2,grass:4};v.known=[];v.tools={};v.journey={done:0,claimed:0};
 let fail=true,notice=[];const f=ctx.D.formula.fieldCompress;
 Object.assign(ctx,{s:v,selected:null,items:{fieldCompress:{max:5}},recipes:{fieldCompress:f.materials},COOK102:{},BUILD:{},END_TECH:[],EXPERIMENT126:{},TECH:[],batchable100:()=>true,combatBusy:()=>false,spoil(){},permitted:()=>true,craftFits100:()=>true,slots:()=>2,bagCapacity100:()=>16,checkStorage:()=>true,storageBlocked:false,mealFresh102:(k,n)=>Array(n).fill(1),consume:(k,n)=>v.inv[k]-=n,
 add(k,n){v.inv[k]=(v.inv[k]||0)+n;(v.freshness[k]??=[]).push(...Array(n).fill(v.t+ctx.FOOD[k]));},save:()=>!fail,hud(){},notice:m=>notice.push(m),poseAction(){},action:0,names:{fieldCompress:f.name}});
 const i=html.indexOf('function gearTxn(){'),j=html.indexOf('function change(){',i);vm.runInContext(html.slice(i,j)+';globalThis.craft=craftCommit105;',ctx);
 const old=JSON.stringify(v);ctx.craft('fieldCompress',2);assert.equal(JSON.stringify(v),old);
 fail=false;assert(ctx.craft('fieldCompress',2));assert.equal(v.inv.silverleaf,0);assert.equal(v.inv.grass,0);assert.equal(v.inv.fieldCompress,2);assert.equal(v.freshness.fieldCompress.length,2);
});
test('salve and field compress are actual atomic treatments and reject wrong action',()=>{
 const v=newBody(),ctx=triageContext(v);v.hp=76;v.inv={fieldCompress:1,salve:1};v.freshness={fieldCompress:[480]};
 let fail=true;Object.assign(ctx,{s:v,spoil(){},has:k=>v.inv[k]>0,consume(k){v.inv[k]--;v.freshness[k]?.shift()},clamp:(v,a,b)=>Math.min(b,Math.max(a,v)),notice(){},inventoryTxn111(edit,rollback){const inv={...v.inv},fresh=JSON.parse(JSON.stringify(v.freshness));edit();if(fail){v.inv=inv;v.freshness=fresh;rollback();return false}return true}});
 const i=html.indexOf('function useNow105('),j=html.indexOf('\n\nconst images=',i);vm.runInContext(html.slice(i,j)+';globalThis.use=useNow105;',ctx);
 const a=html.indexOf('function eatNow105('),b=html.indexOf('function hasFood(',a);vm.runInContext(html.slice(a,b),ctx);
 let old=JSON.stringify(v);assert(!ctx.use('drink','fieldCompress'));assert(!ctx.use('heal','fieldCompress'));assert(!ctx.use('heal','salve'));assert.equal(JSON.stringify(v),old);
 fail=false;assert(ctx.use('heal','fieldCompress'));assert.equal(v.hp,88);assert(ctx.use('heal','salve'));assert.equal(v.hp,106);assert.equal(v.inv.salve,0);
});
test('pouch buttons only inspect a matching dose and remain within the existing inventory event loop',()=>{
 for(const id of ['bagCare135','bagCareSigns135','bagCarePick135','bagDose135','conditionCare135'])assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
 const i=html.indexOf('const Triage135=(()=>{'),j=html.indexOf('const recipeVisible126=k=>',i);
 assert(!/setInterval|setTimeout|requestAnimationFrame|save\(|consume\(/.test(html.slice(i,j)));
 assert(html.includes("bagFocus100=bagTriageBest135;bagRefresh100(true)"));
 assert(html.includes("dose&&!dose.usable"));
 assert(html.includes("Medicine134.is(k)||!TABLE_MEALS.includes(k)"));
 const css=html.slice(html.indexOf('<style id="triageStyle135">'),html.indexOf('</style>',html.indexOf('<style id="triageStyle135">')));
 assert(!/animation\s*:|backdrop-filter|https?:/.test(css));
});

function preserveContext(v){
 const ctx=triageContext(v);
 for(const [k,spec] of Object.entries({berry:{days:3,stats:[18,0,0]},crop:{days:4,stats:[24,3,0]},meat:{days:2,stats:[20,-3,-6]},jerky:{days:10,stats:[30,4,2]}})){ctx.FOOD[k]=spec.days*240;ctx.FOOD_STATS[k]=spec.stats}
 vm.runInContext('globalThis.P=Preserve136;',ctx);
 for(const [k,spec] of Object.entries(ctx.P.products)){ctx.FOOD[k]=spec.days*240;ctx.FOOD_STATS[k]=Array.from(spec.stats)}
 const a=html.indexOf('const Drying112=(()=>{'),b=html.indexOf('const DropArt112=',a);
 vm.runInContext(html.slice(a,b)+';globalThis.Dry=Drying112;',ctx);return ctx;
}
test('preservation registry has three original input types; old meat jobs and old saves remain valid',()=>{
 const ctx=preserveContext(newBody()),{P,Dry}=ctx;assert.equal(Object.keys(P.sources).length,3);assert.equal(Object.keys(P.products).length,4);
 assert(Dry.valid(null,0));assert(Dry.valid({exp:450,ready:45},0));assert(Dry.valid({exp:480,ready:50,portions:[480,490]},0));
 for(const raw of ['berry','crop','meat']){
  const a=[500,400,450];const q=Dry.plan(a,3,10,raw);assert.equal(q.ready,10+P.seconds(raw,3));assert.deepEqual(Array.from(q.portions),[400,450,500]);assert.deepEqual(a,[500,400,450]);assert(Dry.valid(q,10));assert.equal(P.from(q),raw);assert.equal(Dry.pickup(q,{},2,10,inv=>Object.keys(inv).length,ctx.FOOD[raw],ctx.FOOD[P.source(raw).out]).length,0);
 }
 for(const raw of ['faux',['berry'],null,{}])assert(!Dry.valid({raw,exp:450,ready:30,portions:[450]},0));
 assert(!Dry.valid({raw:'berry',exp:450,ready:35},0));assert(!Dry.valid({raw:'berry',exp:450,ready:100,portions:[450]},0));assert.equal(Dry.plan([10],1,10,'crop'),null);
});
test('drying holds the original freshness fraction, forbids unsafe batches, and produces expired rot rather than fresh food',()=>{
 const ctx=preserveContext(newBody()),{P,Dry,C,M}=ctx;const q=Dry.plan([620,690],2,100,'berry');assert.equal(q.ready,140);
 const a=Dry.outcome(q,620,140,720,2160);assert.equal(a.k,'driedBerry');closeEnough(a.exp,1580);
 assert.equal(Dry.outcome(q,620,1580,720,2160).k,'rot');
 const old=Dry.outcome({ready:45,exp:100},100,45,480,2400);assert.equal(old.k,'jerky');assert.equal(old.exp,2445);
 const v=newBody();v.t=100;v.inv={berry:3};v.freshness={berry:[135,820,820]};
 assert.equal(P.availability(v,'berry').old,true);assert.equal(P.availability(v,'berry').batch,false);
 v.inv={driedBerry:1,driedRoot:1};v.freshness={driedBerry:[1000],driedRoot:[1000]};C.afterMeal(v,'driedBerry',1);assert.equal(C.risk(v),0);assert(M.canEat(v,'driedRoot'));
});
test('rack interaction revalidates selected input, persists exact ingredients, rolls back, and preserves typed partial batch',()=>{
 const v=newBody(),ctx=preserveContext(v),b={k:'rack',batch:null};v.inv={berry:3};v.freshness={berry:[720,720,720]};
 const notices=[];let fail=true;
 Object.assign(ctx,{s:v,spoil(){},busy100:()=>false,homesteadReach111:o=>o===b,has:(k,n=1)=>(v.inv[k]||0)>=n,consume(k,n){v.inv[k]-=n;v.freshness[k].splice(0,n)},add(k){v.inv[k]=(v.inv[k]||0)+1;(v.freshness[k]??=[]).push(v.t+ctx.FOOD[k])},slots:(inv=v.inv)=>Object.values(inv).reduce((i,n)=>i+n,0),bagCapacity100:()=>1,names:{berry:'Quả',driedBerry:'Quả sấy'},hud(){},notice:n=>notices.push(n),inventoryTxn111(edit,rollback){const inv={...v.inv},fresh=JSON.parse(JSON.stringify(v.freshness));edit();if(fail){v.inv=inv;v.freshness=fresh;rollback();return false}return true}});
 const a=html.indexOf('function rackChoice136(){'),j=html.indexOf('function farmQuote112',a);vm.runInContext(html.slice(a,j)+';globalThis.commit=rackCommit112;',ctx);
 const event={target:b,raw:'berry',count:3,batch:null},old=JSON.stringify(v);assert(!ctx.commit(event));assert.equal(JSON.stringify(v),old);assert.equal(b.batch,null);
 fail=false;assert(ctx.commit(event));assert.equal(v.inv.berry,0);assert.equal(b.batch.raw,'berry');assert.equal(b.batch.portions.length,3);assert(!ctx.commit(event));
 assert(!ctx.commit({target:b,batch:b.batch}));v.t=b.batch.ready;
 fail=true;const q=b.batch;const saved=JSON.stringify(v);assert(!ctx.commit({target:b,batch:q}));assert.equal(b.batch,q);assert.equal(JSON.stringify(v),saved);
 fail=false;assert(ctx.commit({target:b,batch:q}));assert.equal(v.inv.driedBerry,1);assert.equal(b.batch.raw,'berry');assert.equal(b.batch.portions.length,2);assert(ctx.Dry.valid(b.batch,v.t));
 assert(!ctx.commit({target:b,batch:b.batch}));assert.equal(v.inv.driedBerry,1);
});
test('pantry filter prevents accidental deposit of medicine and takes earliest fitting serving',()=>{
 const v=newBody(),ctx=preserveContext(v);v.t=100;const {P}=ctx;
 const b={k:'pantry',store:[{k:'berry',n:1,exp:[130]},{k:'driedRoot',n:1,exp:[600]},{k:'rootTonic',n:1,exp:[120]}]};
 assert(P.pantryMatch('berry','food'));assert(!P.pantryMatch('rootTonic','food'));assert(P.pantryMatch('rootTonic','medicine'));assert(!P.pantryMatch('salve','all'));assert(!P.pantryMatch('driedRoot','invalid'));
 const q=P.pantryStock(b);assert.equal(q.food,2);assert.equal(q.medicine,1);
 Object.assign(ctx,{s:v});const a=html.indexOf('function pantryOldest111('),j=html.indexOf('function pantryTake111(',a);vm.runInContext(html.slice(a,j)+';globalThis.oldest=pantryOldest111;',ctx);
 assert.equal(ctx.oldest(b,'food').a.k,'berry');assert.equal(ctx.oldest(b,'medicine').a.k,'rootTonic');assert.equal(ctx.oldest(b,'food',k=>k!=='berry').a.k,'driedRoot');assert.equal(ctx.oldest(b,'all').a.k,'rootTonic');assert.equal(ctx.oldest(b,'all',()=>false),null);
});
test('actual selective pantry bulk transfer respects mode, storage rollback, and does not inflate freshness by cycling',()=>{
 const v=newBody(),ctx=preserveContext(v);v.t=100;v.inv={berry:2,rootTonic:1};v.freshness={berry:[500,600],rootTonic:[800]};const b={k:'pantry',store:[]};
 let mode='food',fail=true;
 Object.assign(ctx,{s:v,items:{berry:{max:10},rootTonic:{max:5}},chestRef:()=>b,busy100:()=>false,spoil(){},spoilChests(){},has:k=>v.inv[k]>0,depositCapacity23:()=>10,notice(){},$:()=>({value:mode}),consume(k){v.inv[k]--;v.freshness[k].sort((x,y)=>x-y).shift()},storageTxn8918(b,k,edit){const inv={...v.inv},f=JSON.parse(JSON.stringify(v.freshness)),store=JSON.parse(JSON.stringify(b.store));edit();if(fail){v.inv=inv;v.freshness=f;b.store=store;return false}return true}});
 let a=html.indexOf('function storageRate(b)'),j=html.indexOf('let placement=',a);vm.runInContext(html.slice(a,j)+';globalThis.expiry=storageExpiry;',ctx);
 a=html.indexOf('function pantryQuick102(){');j=html.indexOf('function deposit(){',a);vm.runInContext(html.slice(a,j)+';globalThis.deposit=pantryQuick102;',ctx);
 const old=JSON.stringify(v);ctx.deposit();assert.equal(JSON.stringify(v),old);assert.equal(b.store.length,0);
 fail=false;ctx.deposit();assert.equal(v.inv.berry,0);assert.equal(v.inv.rootTonic,1);assert.equal(b.store[0].n,2);assert.deepEqual(Array.from(b.store[0].exp),[900,1100]);
 assert.equal(ctx.expiry(b,ctx.expiry(b,500,true),false),500);v.t=200;assert.equal(ctx.expiry(b,900,false),550);
 mode='medicine';ctx.deposit();assert.equal(v.inv.rootTonic,0);assert.equal(b.store[1].k,'rootTonic');
});
test('expedition dashboard counts only safe long-lived rations and no medicines, even when stored food is fresh',()=>{
 const v=newBody(),ctx=preserveContext(v);v.t=100;v.inv={driedBerry:2,driedRoot:1,berry:1,rootTonic:1};v.freshness={driedBerry:[2000,300],driedRoot:[2900],berry:[800],rootTonic:[960]};v.tools={};v.torch=0;ctx.items={};
 const a=html.indexOf('const Readiness132=(()=>{'),b=html.indexOf('function lobbyReadiness132()',a);vm.runInContext(html.slice(a,b)+';globalThis.R=Readiness132;',ctx);
 const before=JSON.stringify(v),r=ctx.R.report(v,.065,240);assert.equal(r.longSafe,2);assert.equal(r.safe,3);assert.equal(r.raw,1);assert.equal(r.remedies,1);assert.equal(JSON.stringify(v),before);
});
test('preservation controls are unique, 44px, one interaction pipeline and no new RAF/interval',()=>{
 for(const id of ['rackChoice136','rackHint136','pantryMode136'])assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
 const a=html.indexOf('const Preserve136=(()=>{'),b=html.indexOf('const COOK102=Object.freeze(',a);assert(!/requestAnimationFrame|setTimeout|setInterval/.test(html.slice(a,b)));
 assert(html.includes("beginInteraction105('dry',{target:b,count:n,raw,batch:null}"));
 assert(html.includes("b.batch=rest},()=>b.batch=q)"));
 const css=html.slice(html.indexOf('<style id="preserveStyle136">'),html.indexOf('</style>',html.indexOf('<style id="preserveStyle136">')));assert(css.includes('min-height:44px'));assert(!/animation\s*:|backdrop-filter|https?:/.test(css));
});

function repairHarness137(){
 const axe={uses:20},armor={uses:80},coat={uses:60},s={characterId:'tut',x:100,y:100,inv:{axe:1,armor:1,coat:1,flint:3,wood:1,grass:2},tools:{axe:[5],armor:[20],coat:[60]},equip:'axe',armor:'armor',clothing:'coat',stations:[{x:133,y:100}],buildings:[]};
 const costs={axe:'flint',armor:'wood',coat:'grass'},defs={axe,armor,coat},basic=new Set(Object.keys(costs)),events=[],msg=[],ui=[];
 const ctx=vm.createContext({s,items:defs,REPAIR_COST:costs,BASIC_REPAIR103:basic,selected:'axe',Talents98:{repairRatio:b=>b?.6:.4},names:{axe:'Rìu',armor:'Giáp',coat:'Áo',flint:'Đá lửa',wood:'Gỗ',grass:'Cỏ'},has:k=>s.inv[k]>0,underground:()=>false,nearBuild:k=>s.buildings.find(x=>x.k===k)||null,homesteadReach111:(b,r)=>s.buildings.includes(b)&&Math.hypot(b.x-s.x,b.y-s.y)<=r,lineClear:()=>true,busy100:()=>false,resting:null,checkStorage:()=>true,storageBlocked:false,notice:v=>msg.push(v),beginInteraction105:(kind,data,target)=>{events.push({kind,...data,face:target});return true},benchStart114:()=>{ui.push('bench');return true},bagClose100:()=>ui.push('bag'),$:()=>({hidden:false}),hud:()=>ui.push('hud'),consume:(k,n)=>s.inv[k]-=n,gearTxn:()=>JSON.parse(JSON.stringify({inv:s.inv,tools:s.tools})),gearUndo:v=>{s.inv=v.inv;s.tools=v.tools},save:()=>true});
 const a=html.indexOf('const Repair137=(()=>{'),b=html.indexOf('function repairHUD(){',a);
 vm.runInContext(html.slice(a,b)+';globalThis.R=Repair137;globalThis.start=repairEquipment;globalThis.commit=repairCommit137;',ctx);
 return {ctx,s,events,msg,ui};
}
test('maintenance quote is the same for preview and actual repair, and rejects malformed durability',()=>{
 const {ctx}=repairHarness137(),R=ctx.R;
 const q=R.quote(20,5,.4,3);assert.equal(q.chunk,8);assert.equal(q.units,2);assert.equal(q.possible,2);assert.equal(q.amount,8);
 const b=R.quote(20,5,.6,1);assert.equal(b.chunk,12);assert.equal(b.units,2);assert.equal(b.possible,1);
 assert.equal(R.quote(20,20,.4,2).units,0);
 for(const dur of [0,-1,21,NaN,4.5])assert.equal(R.quote(20,dur,.4,3),null);
});
test('lobby repair planning aggregates shared material cost, includes empty slots and never writes the world',()=>{
 const {ctx,s}=repairHarness137();ctx.REPAIR_COST.armor='flint';
 const before=JSON.stringify(s);
 const plan=ctx.R.plan(s,ctx.items,ctx.REPAIR_COST,ctx.BASIC_REPAIR103,.6,.4);
 assert.equal(plan.rows.length,3);assert.equal(plan.rows[0].q.units,2);assert.equal(plan.rows[1].q.units,2);
 assert.equal(plan.rows[0].alternative.units,2);assert.equal(plan.rows[1].alternative.units,2);
 assert.equal(plan.materials.flint.need,4);assert.equal(plan.materials.flint.have,3);assert.equal(plan.rows[2].q.units,0);assert.equal(JSON.stringify(s),before);
 s.clothing=null;const empty=ctx.R.plan(s,ctx.items,ctx.REPAIR_COST,ctx.BASIC_REPAIR103,.6,.4);assert.equal(empty.rows[2].k,null);
});
test('research station repair stages a pose, consumes only at contact, and rolls back when storage fails',()=>{
 const {ctx,s,events,ui}=repairHarness137();
 const old=JSON.stringify(s);assert(ctx.start('axe',true));assert.equal(JSON.stringify(s),old);assert.equal(events.length,1);
 const e=events[0];assert.equal(e.kind,'repair137');assert.equal(e.stationKind,'science');assert.equal(e.count,2);assert.equal(e.prior,5);assert.equal(e.target,s.stations[0]);assert(ui.includes('bag'));
 ctx.save=()=>false;assert(!ctx.commit(e));assert.equal(JSON.stringify(s),old);
 ctx.save=()=>true;assert(ctx.commit(e));assert.equal(s.inv.flint,1);assert.equal(s.tools.axe[0],20);assert(!ctx.commit(e));assert.equal(s.inv.flint,1);
});
test('repair contact refuses moved, removed, obstructed or stale targets, and preserves workbench path',()=>{
 const {ctx,s,events,ui}=repairHarness137();assert(ctx.start('axe'));const e=events[0],original=JSON.stringify(s);
 ctx.lineClear=()=>false;assert(!ctx.commit(e));assert.equal(JSON.stringify(s),original);
 ctx.lineClear=()=>true;const target=s.stations.pop();assert(!ctx.commit(e));s.stations.push(target);
 s.tools.axe[0]=6;assert(!ctx.commit(e));s.tools.axe[0]=5;
 ctx.underground=()=>true;assert(!ctx.commit(e));ctx.underground=()=>false;
 ctx.BASIC_REPAIR103.delete('axe');assert(!ctx.commit(e));assert(!ctx.start('axe'));ctx.BASIC_REPAIR103.add('axe');
 s.buildings.push({k:'forge',x:142,y:100});assert(ctx.start('axe'));assert.equal(events.at(-1).stationKind,'forge');const f=events.at(-1);s.buildings=[];assert(!ctx.commit(f));
 s.buildings.push({k:'workbench',x:130,y:100});assert(ctx.start('axe'));assert(ui.includes('bench'));assert.equal(events.length,2);
});
test('new repair reuses one action flow and never commits twice before/after exact pose contact',()=>{
 const a=html.indexOf('const ActionFlow105=(()=>{'),b=html.indexOf('const PoseLink105=',a),ctx=vm.createContext({});
 vm.runInContext(html.slice(a,b)+';globalThis.F=ActionFlow105;',ctx);
 const F=ctx.F;const e=F.stage('repair137',{key:'axe'},0,'surface');assert(e);assert.equal(F.take(.30,'surface'),null);assert.equal(F.stage('repair137',{},.10,'surface'),null);
 assert.equal(F.take(.31,'surface'),e);let n=0;assert(F.commit(e,()=>{n++;return true}));assert(!F.commit(e,()=>{n++;return true}));assert.equal(n,1);
 F.reset();F.stage('repair137',{},1,'surface');assert.equal(F.take(1.6,'cave'),null);
 assert(html.includes("if(e.kind==='repair137')return repairCommit137(e);"));assert(html.includes("'bench114','repair137','structure139','cookCollect138','care114'"));
});
test('painted key art is embedded, compact and static; controls and gear section remain unique',()=>{
 const m=html.match(/--lobbyScene122:url\('data:image\/webp;base64,([A-Za-z0-9+/=]+)'\)/);assert(m);const art=Buffer.from(m[1],'base64');assert(art.length<80000&&art.length>18000);assert.equal(art.toString('ascii',0,4),'RIFF');assert.equal(art.toString('ascii',8,12),'WEBP');
 const css=html.slice(html.indexOf('<style id="lobbyStudio137">'),html.indexOf('</style>',html.indexOf('<style id="lobbyStudio137">')));
 assert(!/animation\s*:|backdrop-filter|https?:/.test(css));assert(css.includes('max-height:500px'));assert(css.includes('max-width:649px'));assert(css.includes('min-height:44px'));
 for(const id of ['lobbySeasonDay137','lobbySeasonMeterTrack137','lobbySeasonMeter137','gearWorkshop137','gearTitle137','gearSlots137','gearBudget137'])assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
 const a=html.indexOf('function gearWorkshop137(){'),b=html.indexOf('function codexRender124(){',a);assert(!/requestAnimationFrame|setTimeout|setInterval|save\(|consume\(/.test(html.slice(a,b)));assert(html.includes('panel.hidden=codexCategory124!==\'gear\''));
});

test('workshop rendering is category-gated, preserves selected world, handles recipe visibility, and does not rebuild unchanged cards',()=>{
 const {ctx,s}=repairHarness137(),els=new Map();
 const el=(tag,txt='',cls='')=>({tag,textContent:txt,className:cls,hidden:false,children:[],dataset:{},style:{},attr:{},replaceCount:0,append(...v){this.children.push(...v)},replaceChildren(){this.children=[];this.replaceCount++},setAttribute(k,v){this.attr[k]=v},focus(){this.focused=true}});
 const byId=id=>{if(!els.has(id))els.set(id,el('div'));return els.get(id)};
 Object.assign(ctx,{$:byId,el125:el,worldIcon99:k=>el('i',k),recipes:{axe:{flint:1},armor:{wood:1}},recipeVisible126:k=>k==='axe',codexCategory124:'inventory',codexQuery124:'',codexFilter124:'all',codexPage124:0,codexRender124:()=>{}});
 const a=html.indexOf("let workshopKey137='';"),b=html.indexOf('function codexRender124(){',a);
 vm.runInContext(html.slice(a,b)+';globalThis.workshop=gearWorkshop137;globalThis.init=initWorkshop137',ctx);
 ctx.workshop();assert(byId('gearWorkshop137').hidden);
 ctx.codexCategory124='gear';const before=JSON.stringify(s);ctx.workshop();assert(!byId('gearWorkshop137').hidden);const grid=byId('gearSlots137');
 assert.equal(grid.children.length,3);assert(grid.children[0].children.some(c=>c.tag==='button'));assert(!grid.children[1].children.some(c=>c.tag==='button'));assert(grid.children[0].dataset.wear==='critical');
 const count=grid.replaceCount;ctx.workshop();assert.equal(grid.replaceCount,count);ctx.init();grid.onclick({target:{closest:()=>({dataset:{gear137:'axe'}})}});assert.equal(ctx.codexQuery124,'Rìu');assert(byId('codexSearch124').focused);
 assert.equal(JSON.stringify(s),before);
 ctx.codexCategory124='character';ctx.workshop();assert(byId('gearWorkshop137').hidden);
});

test('settlement board counts independent readiness, activity, health and expiry without altering a world',()=>{
 const a=html.indexOf('const Camp138=(()=>{'),b=html.indexOf('let campTarget138=',a);assert(a>=0&&b>a);
 const c=vm.createContext({});vm.runInContext(html.slice(a,b)+';globalThis.C=Camp138',c);
 const build=Object.fromEntries(['plot','pot','rack','pen','chest','cistern','dew','trap','compostBin','wall'].map(k=>[k,{hp:100}]));
 const v={x:0,y:0,t:100,buildings:[
  {id:1,k:'plot',hp:90,planted:true,growth:100,moisture:10,nutrients:60,pest:40},
  {id:2,k:'pot',hp:100,cook102:{n:3,k:'soup',ready:90,exp:[90,120,130]}},
  {id:3,k:'rack',hp:100,batch:{ready:110}},
  {id:4,k:'pen',hp:100,animals:['deer','boar'],livestock:[{satiety:20,condition:60},{satiety:90,condition:90}],feedStock113:0,manure:1,forage113:{fiber:1,truffle:[99,150]}},
  {id:5,k:'chest',hp:100,store:[{n:3}]},{id:6,k:'cistern',hp:100,water:0},{id:7,k:'dew',hp:100,water:1},{id:8,k:'trap',hp:100,catchAt:60},{id:9,k:'compostBin',hp:100,compostBatch113:{n:2,ready:105}},{id:10,k:'wall',hp:0}
 ]};
 const api={build,name:{soup:'Soup',plot:'Garden'},repair:()=>({units:1,material:'wood'}),storage:k=>k==='chest',stock:()=>({total:3,expired:1,soon:1}),capacity:()=>12,yield:()=>2,dry:()=>({n:3,name:'Dried fruit',spoiled:0}),meatLife:30};
 const before=JSON.stringify(v),rep=c.C.report(v,api);assert.equal(JSON.stringify(v),before);assert.equal(rep.rows.length,9);
 assert.deepEqual({...rep.counts},{ready:5,working:3,care:6,storage:1});
 assert.match(rep.rows.find(r=>r.b.id===4).warnings.join(' '),/1 con đang đói/);
 assert.match(rep.rows.find(r=>r.b.id===2).warnings[0],/1 phần đã hỏng/);
 const page=c.C.page(rep.rows,'care',null,30,2);assert.equal(page.index,2);assert.equal(page.total,6);assert.equal(page.items.length,2);
 assert.equal(c.C.page(rep.rows,'all',r=>r.b.id===3,0).total,1);assert.equal(c.C.page(rep.rows,'all',()=>false,4).items.length,0);
});
test('camp compass and runtime-only target refuse stale or reused building IDs and cross-character worlds',()=>{
 const a=html.indexOf('const Camp138=(()=>{'),b=html.indexOf('let campTarget138=',a),c=vm.createContext({});
 vm.runInContext(html.slice(a,b)+';globalThis.C=Camp138',c);
 const b1={id:7,x:480,y:-480,hp:100},v={x:0,y:0};
 assert.equal(c.C.locate(v,b1).direction,'Đông Bắc');assert.equal(c.C.locate(v,b1).distance,14);assert.equal(c.C.locate(v,{x:30,y:20}).direction,'Gần công trình');
 const mark={world:v,b:b1};assert(c.C.valid(mark,v,()=>b1));assert(!c.C.valid(mark,{...v},()=>b1));assert(!c.C.valid(mark,v,()=>({...b1})));b1.hp=0;assert(!c.C.valid(mark,v,()=>b1));
 assert(html.includes('function resetRuntime(){campReset138();'));const source=html.slice(a,html.indexOf("function lobbySet98(page='home'",a));assert(!/requestAnimationFrame|setTimeout|setInterval|\bsave\(/.test(source));
 assert(html.includes("if(on){$('journalTabs125').querySelector('[data-journal=base]').hidden=lobbyOpen98"));
});
test('kitchen collection action stages once and cancels on scene change before contact',()=>{
 const a=html.indexOf('const ActionFlow105=(()=>{'),b=html.indexOf('const PoseLink105=',a),ctx=vm.createContext({});
 vm.runInContext(html.slice(a,b)+';globalThis.F=ActionFlow105;',ctx);
 const F=ctx.F,q=F.stage('cookCollect138',{target:{id:1}},1,'surface');assert(q);assert.equal(F.take(1.28,'surface'),null);assert.equal(F.stage('cookCollect138',{},1.28,'surface'),null);
 const e=F.take(1.29,'surface');let n=0;assert.equal(e,q);assert(F.commit(e,()=>{n++;return true}));assert(!F.commit(e,()=>{n++;return true}));assert.equal(n,1);
 F.reset();F.stage('cookCollect138',{},2,'surface');assert.equal(F.take(2.4,'cave'),null);
 assert(html.includes("if(e.kind==='cookCollect138')return collectCookCommit138(e)"));
 for(const id of ['campTracker138','campMap138','campList138','campFilter138','lobbyBaseTab138','lobbyBase138'])assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
});

test('settlement repair budget uses exact individual repair quotes and only the carried materials',()=>{
 const a=html.indexOf('const Shelter139=(()=>{'),b=html.indexOf('function shelterRender139(',a),c=vm.createContext({});vm.runInContext(html.slice(a,b)+';globalThis.S=Shelter139',c);
 const rows=[{b:{k:'wall',hp:30},damaged:true,health:30},{b:{k:'pot',hp:100},damaged:true,health:71},{b:{k:'chest',hp:100},damaged:false,health:100}];const inv={wood:1,stone:3};const baseline=JSON.stringify([rows,inv]);
 const rep=c.S.budget(rows,inv,b=>b.k==='pot'?{material:'stone',units:2}:{material:'wood',units:3});
 assert.equal(rep.damaged,2);assert.equal(rep.critical,1);assert.deepEqual(rep.materials.map(x=>[x.k,x.need,x.have,x.missing]).map(x=>Array.from(x)).map(x=>x.join(':')).join(','),'wood:3:1:2,stone:2:3:0');
 assert.equal(JSON.stringify([rows,inv]),baseline);assert.equal(c.S.budget([],{},()=>{}).damaged,0);
});
test('shelter readiness counts actual connected roofed rooms once, open doors and unroofed floor tiles',()=>{
 const a=html.indexOf('const Shelter139=(()=>{'),b=html.indexOf('function shelterRender139(',a),h=html.indexOf('const Housing=(()=>{'),j=html.indexOf('})();',h)+5,c=vm.createContext({});
 vm.runInContext(html.slice(h,j)+'\n'+html.slice(a,b)+';globalThis.S=Shelter139;globalThis.H=Housing;',c);
 const bs=[],add=(k,x,y,axis=null,open=false)=>bs.push({k,x,y,axis,open,hp:100});
 // Two connected 48-unit floor tiles, enclosed by real boundary edges.
 add('deck',96,96);add('stoneDeck',144,96);add('panel',72,96,'v');add('doorpanel',168,96,'v',true);
 add('panel',96,72,'h');add('panel',144,72,'h');add('panel',96,120,'h');add('panel',144,120,'h');
 add('deck',336,336);add('cabin',480,480);add('lodge',650,650,null,true);add('table',480,480);add('bed',480,490);add('hearth',480,500);add('shelter',700,700);
 const api={house:k=>['cabin','lodge','hall'].includes(k),floor:k=>['deck','stoneDeck'].includes(k),room:b=>c.H.at(bs,b.x,b.y),sealed:c.H.sealed};
 const before=JSON.stringify(bs),s=c.S.shelter(bs,api);assert.deepEqual({...s},{closed:1,open:2,unfinished:1,covered:2,shelters:1,beds:1,tables:1,heaters:1});assert.equal(JSON.stringify(bs),before);
 bs[3].open=false;const closed=c.S.shelter(bs,api);assert.equal(closed.closed,2);assert.equal(closed.open,1);
});
test('actual individual structure repair defers expense until contact, rolls back, rejects moved/removed/changed target',()=>{
 const a=html.indexOf('function repairBuilding(all=false){'),b=html.indexOf('function destroyBuilding(b,manual=false){',a),target={id:1,k:'wall',hp:30,x:50,y:20};
 const s={inv:{wood:3,stone:0},buildings:[target]};let reach=true,fail=false,staged=null,hud=0;
 const c=vm.createContext({s,resting:null,busy100:()=>false,nearBuild:()=>s.buildings[0],homesteadReach111:b=>reach&&s.buildings.includes(b),repairQuote23:b=>({material:b.k==='wall'?'wood':'stone',missing:100-b.hp,units:Math.ceil((100-b.hp)/25)}),names:{wood:'Gỗ',stone:'Đá'},beginInteraction105:(kind,data)=>{assert.equal(kind,'structure139');staged=data;return true},hud:()=>hud++,notice(){},buildingByKey:id=>s.buildings.find(b=>b.id===id),has:(k,n)=>s.inv[k]>=n,checkStorage:()=>true,storageBlocked:false,Talents98:{buildRepair:()=>25},consume:(k,n)=>s.inv[k]-=n,inventoryTxn111:(edit,rollback)=>{const inv={...s.inv};edit();if(fail){s.inv=inv;rollback();return false}return true}});
 vm.runInContext(html.slice(a,b)+';globalThis.start=repairBuilding;globalThis.commit=structureCommit139;',c);
 assert(c.start(true));assert.equal(staged.count,3);assert.equal(target.hp,30);assert.equal(s.inv.wood,3);assert.equal(hud,1);
 reach=false;assert(!c.commit(staged));reach=true;target.x=51;assert(!c.commit(staged));target.x=50;
 target.k='stonewall';assert(!c.commit(staged));target.k='wall';s.buildings=[{...target}];assert(!c.commit(staged));s.buildings=[target];
 fail=true;assert(!c.commit(staged));assert.equal(target.hp,30);assert.equal(s.inv.wood,3);
 fail=false;assert(c.commit(staged));assert.equal(target.hp,100);assert.equal(s.inv.wood,0);assert(!c.commit(staged));
});
test('bulk maintenance rejects duplicate IDs, overbudget, replaced or moved target and rolls back all partial repairs',()=>{
 const a=html.indexOf('function repairCommit111(e){'),b=html.indexOf('function herdStart111',a),b1={id:1,k:'wall',x:0,y:0,hp:50},b2={id:2,k:'wall',x:20,y:0,hp:75};
 const inv={wood:3},bs=[b1,b2];let fail=true;
 const c=vm.createContext({buildingByKey:id=>bs.find(x=>x.id===id),homesteadReach111:b=>bs.includes(b),repairQuote23:b=>({units:Math.ceil((100-b.hp)/25),material:'wood'}),cost:q=>q.wood<=inv.wood,inventoryTxn111:(edit,rollback)=>{const n=inv.wood;edit();if(fail){inv.wood=n;rollback();return false}return true},consume:(k,n)=>inv[k]-=n,BUILD:{wall:{hp:100}},Talents98:{buildRepair:()=>25},names:{wood:'Gỗ'},notice(){}});
 vm.runInContext(html.slice(a,b)+';globalThis.commit=repairCommit111;',c);
 const p=(b,n)=>({id:b.id,k:'wood',n,target:b,x:b.x,y:b.y,buildingKind:b.k}),plan=[p(b1,2),p(b2,1)];
 assert(!c.commit({plan:[plan[0],plan[0]]}));assert(!c.commit({plan:[p(b1,7)]}));b2.x++;assert(!c.commit({plan}));b2.x--;
 bs[1]={...b2};assert(!c.commit({plan}));bs[1]=b2;assert(!c.commit({plan}));assert.equal(b1.hp,50);assert.equal(b2.hp,75);assert.equal(inv.wood,3);
 fail=false;assert(c.commit({plan}));assert.equal(b1.hp,100);assert.equal(b2.hp,100);assert.equal(inv.wood,0);
});
test('placement render hint caches only unchanged preview for 0.1 seconds; submit still checks full placement',()=>{
 const a=html.indexOf('const PlacementHint139=(()=>{'),b=html.indexOf('function cancelBuild(){',a),c=vm.createContext({});vm.runInContext(html.slice(a,b)+';globalThis.P=PlacementHint139;',c);
 const p={k:'wall',x:10,y:10,axis:'h'},v={x:0,y:0,buildings:[]};let checks=0,ok=true;const f=()=>{checks++;return ok};
 assert(c.P.read(p,v,0,f));ok=false;assert(c.P.read(p,v,.05,f));assert.equal(checks,1);assert(!c.P.read(p,v,.101,f));assert.equal(checks,2);
 p.x++;assert(!c.P.read(p,v,.11,f));v.x++;c.P.read(p,v,.12,f);v.buildings.push({});c.P.read(p,v,.13,f);assert.equal(checks,5);
 c.P.reset();ok=true;assert(c.P.read(p,v,.14,f));assert.equal(checks,6);
 assert(html.includes("g.strokeStyle=PlacementHint139.read(placement,s,s.t,placementOK)"));
 const i=html.indexOf('function placeAt('),j=html.indexOf('function closeChest()',i);
 assert(html.slice(i,j).includes('if(!placementOK(k,x,y))'));assert(!html.slice(i,j).includes('PlacementHint139.read'));
});
test('structure repair uses exact contact and one resolution per staged action',()=>{
 const a=html.indexOf('const ActionFlow105=(()=>{'),b=html.indexOf('const PoseLink105=',a),c=vm.createContext({});
 vm.runInContext(html.slice(a,b)+';globalThis.F=ActionFlow105;',c);
 const F=c.F,e=F.stage('structure139',{target:{id:1}},0,'surface');assert(e);assert.equal(F.take(.29,'surface'),null);assert.equal(F.take(.3,'surface'),e);let n=0;assert(F.commit(e,()=>{n++;return true}));assert(!F.commit(e,()=>{n++;return true}));assert.equal(n,1);
 assert(html.includes("if(e.kind==='structure139')return structureCommit139(e)"));
 for(const id of ['campBudget139','campClosed139','campOpen139','campUnfinished139','campDamaged139','campShelterFilter139'])assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
});

test('S0.90.44 lobby owns final responsive layout, four readiness actions, and unique accessible controls',()=>{
 const start=html.indexOf('<style id="lobbyLayout140">'),end=html.indexOf('</style>',start),css=html.slice(start,end);
 assert(start>html.indexOf('<style id="campStyle138">'));assert(css.includes('grid-template-columns:repeat(5,minmax(44px,1fr))'));
 assert(css.includes('grid-template-columns:repeat(4,minmax(0,1fr))'));assert(css.includes('grid-auto-flow:row'));
 assert(css.includes('max-height:500px')&&css.includes('max-width:649px'));assert(css.includes('position:sticky'));
 assert(!/animation\s*:|backdrop-filter|https?:|url\(/.test(css));
 const a=html.indexOf('<div class="readyGrid132">'),b=html.indexOf('id="readyForecast132"',a),ready=html.slice(a,b);
 assert.equal([...ready.matchAll(/<button\b/g)].length,4);
 for(const id of ['readyFood132','readyLight132','readyGear132','readyMedicine134']){
  assert(ready.includes('id="'+id+'"'));assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
 }
 assert(ready.includes('class="readyTile132 ready134-med"'));
});

test('S0.90.44 modern layout keeps original artwork, moves form labels clear of portraits, and uses the real journey counter',()=>{
 const start=html.indexOf('<style id="lobbyLayout140">'),end=html.indexOf('</style>',start),css=html.slice(start,end);
 assert.equal([...html.matchAll(/id="lobbyLayout140"/g)].length,1);
 assert(css.includes('--hall-ink')&&css.includes('.roleIdentity141')&&css.includes('.journeyTrack141'));
 assert(!/animation\s*:|backdrop-filter|https?:|url\(/.test(css));
 const a=html.indexOf('id="lobbyCharacters98"'),b=html.indexOf('class="lobbyProfile124"',a),roster=html.slice(a,b);
 assert.equal([...roster.matchAll(/class="roleIdentity141"/g)].length,2);
 assert.equal([...roster.matchAll(/class="rolePortrait134"><img/g)].length,2);
 assert.equal([...html.matchAll(/id="lobbyJourneyMeter141"/g)].length,1);
 const c=vm.createContext({$:id=>el(id),journeyCount:()=>count}),nodes=new Map(),el=id=>{if(!nodes.has(id))nodes.set(id,{style:{}});return nodes.get(id)};
 let count=0;
 const x=html.indexOf('const count141='),y=html.indexOf("$('lobbyPoints98')",x);
 assert(x>=0&&y>x);
 const render=()=>vm.runInContext('{'+html.slice(x,y)+'}',c);
 for(const n of [0,1,6,12,15,-1]){count=n;render();const m=Math.max(0,Math.min(n,12));assert.equal(el('lobbyJourney98').textContent,m+'/12 mốc');assert.equal(el('lobbyJourneyMeter141').style.width,(m/12*100)+'%');}
});


test('S0.90.44 game-menu world routes are unique, focus the real existing storage and create tabs, and never create or write a save themselves',()=>{
 for(const [id,panel] of [['lobbyArchive142','worldStorage123'],['lobbyNewWorld142','worldCreate99']]){
  assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
  assert(html.includes('id="'+id+'" aria-controls="'+panel+'"'));
 }
 const a=html.indexOf('function lobbyNavInit29(){'),b=html.indexOf('function lobbyInit98(){',a);
 assert(a>=0&&b>a);
 const nodes=new Map(),calls=[];
 const get=id=>{if(!nodes.has(id))nodes.set(id,{focus:opt=>calls.push(['focus',id,opt.preventScroll])});return nodes.get(id)};
 const c=vm.createContext({$:get,lobbySet98:(...args)=>calls.push(args)});
 vm.runInContext(html.slice(a,b)+';lobbyNavInit29()',c);
 get('lobbyArchive142').onclick();get('lobbyNewWorld142').onclick();
 assert.deepEqual(calls,[['world','storage'],['focus','worldStorageTab123',true],['world','create'],['focus','worldCreateTab99',true]]);
});

test('S0.90.44 form comparison reads exact engine forms, combat costs and unmodified base values',()=>{
 const extract=(a,b)=>{const i=html.indexOf(a),j=html.indexOf(b,i);assert(i>=0&&j>i);return html.slice(i,j)};
 const profiles=extract('const PROFILES=','// S0.90.44: each character');
 const chip=extract('const CHIP92=','const talent92=');
 const cm=html.slice(html.indexOf('const AdvancedCombat='));
 const combatEnd=cm.indexOf('})();')+5;
 assert(combatEnd>5);
 const labels=html.match(/labels=(\{base:'Cơ bản'[^}]+\})/)[1];
 const guide=extract('const FormGuide143=','let formGuideChoice143');
 const c=vm.createContext({});
 vm.runInContext(profiles+vitalsSource+chip+cm.slice(0,combatEnd)+guide+';globalThis.api={FormGuide143,PROFILES,CHIP92,AdvancedCombat,Vitals131,tutTalent143,labels:'+labels+'};',c);
 const a=c.api, before=JSON.stringify([a.PROFILES,a.CHIP92]);
 for(const isChip of [false,true]){
  const rows=a.FormGuide143.rows(isChip,a.PROFILES,a.CHIP92,a.labels,a.AdvancedCombat,a.Vitals131.hunger,a.tutTalent143);
  assert.equal(rows.length,isChip?6:2);
  for(const r of rows){
   const p=isChip?a.CHIP92[r.key]:a.PROFILES[r.key],z=isChip?p:a.AdvancedCombat.skill[r.key],k=isChip?p:a.tutTalent143(r.key);
   assert.equal(r.name,isChip?a.labels[r.key]:p.name);assert.equal(r.speed,p.speed);assert.equal(r.hunger,p.hunger*120);assert.equal(r.gather,p.gather);
   assert.equal(r.damage,isChip?p.dmg:p.damage);assert.equal(r.z.name,isChip?z.skill:z.name);assert.equal(r.z.resource,z.resource);assert.equal(r.z.cost,z.cost);assert.equal(r.z.wait,z.wait);
   assert.equal(r.k.name,k.talent);assert.equal(r.k.cost,k.talentCost);assert.equal(r.k.resource,k.kind==='guard'?'san':'food');
   r.speed=0;r.z.cost=0;r.k.cost=0;
  }
 }
 assert.equal(JSON.stringify([a.PROFILES,a.CHIP92]),before);
 assert.deepEqual(JSON.parse(JSON.stringify(a.tutTalent143('knowledge'))),{talent:'Ấn hộ tri thức',kind:'guard',talentCost:8,tone:'#f5d88a'});
 assert.deepEqual(JSON.parse(JSON.stringify(a.tutTalent143('rogue'))),{talent:'Bước nguyệt',kind:'rush',talentCost:9,tone:'#c0a0f0'});
});
test('S0.90.44 form UI only renders while dossier visible, resets on role change, and adds no timer or storage write',()=>{
 const a=html.indexOf('const FormGuide143='),b=html.indexOf('function profileRender125()',a),guide=html.slice(a,b);
 assert(a>=0&&b>a);assert(!/localStorage|sessionStorage|requestAnimationFrame|setInterval|setTimeout|save\(|switchPersona\(|s\.[\w]+\s*=/.test(guide));
 for(const id of ['formTitle143','formTabs143','formView143','formCompare143'])assert.equal([...html.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
 assert(guide.includes("b.setAttribute('aria-pressed'")&&guide.includes('ArrowRight')&&guide.includes('Home:0'));
 assert(html.includes('function resetRoleUI125(){\n formGuideChoice143=null'));
 const render=html.slice(b,html.indexOf('function treeInfo125',b));assert(render.includes('if(pane.hidden)return;')&&render.includes('formGuideRender143();'));
});

test('S0.90.44 one scenic stage owns the world command, cast and shared status strip; old controls and original art stay intact',()=>{
 const a=html.indexOf('id="lobbyHome98"'),b=html.indexOf('<div class="lobbyLinks98"',a),stage=html.slice(a,b);
 assert(stage.startsWith('id="lobbyHome98"><div class="homeFold144"><div class="lobbyHomeGrid98"><div class="lobbyScene29"><section class="lobbyHero98"'));
 assert(stage.indexOf('class="lobbyAside98"')>stage.indexOf('id="lobbyPlay98"'));
 assert(stage.indexOf('class="lobbyReadout29"')>stage.indexOf('id="lobbyProfile124"'));
 for(const id of ['lobbyPlay98','lobbyArchive142','lobbyNewWorld142','lobbyCharacters98','lobbyProfile124','lobbyHp124','lobbyFood124','lobbySan124','lobbyPoints98'])assert.equal([...stage.matchAll(new RegExp('id="'+id+'"','g'))].length,1);
 const css=html.slice(html.indexOf('/* S0.90.44 — One immersive'),html.indexOf('</style>',html.indexOf('/* S0.90.44 — One immersive')));
 assert(css.includes('grid-template-areas:"command cast" "readout readout"'));assert(css.includes('var(--lobbyScene122) center 49%/cover no-repeat'));
 assert(css.includes('grid-template-columns:repeat(2,minmax(0,1fr))')&&css.includes('height:clamp(77px,23vh,112px)'));
 assert(!/animation\s*:|backdrop-filter|https?:|url\(/.test(css));
});

test('S0.90.44 repairs actual form-jump click handler without save or scene changes',()=>{
 const a=html.indexOf('function detailInit125(){'),b=html.indexOf('// Read-only view of the surface settlement',a);
 assert(a>=0&&b>a);const nodes=new Map(),calls=[];
 const chosen={scrollIntoView:o=>calls.push(['scroll',o.block,o.inline]),focus:o=>calls.push(['focus',o.preventScroll])};
 const get=id=>{if(!nodes.has(id))nodes.set(id,{querySelector:q=>{assert.equal(q,'[aria-pressed=true]');return chosen},querySelectorAll:()=>[]});return nodes.get(id)};
 const c=vm.createContext({$:get,treeUnlock125:()=>{}});vm.runInContext(html.slice(a,b)+';detailInit125();',c);
 assert.equal(typeof get('formJump143').onclick,'function');
 get('formJump143').onclick();assert.deepEqual(calls,[['scroll','center','nearest'],['focus',true]]);
});
