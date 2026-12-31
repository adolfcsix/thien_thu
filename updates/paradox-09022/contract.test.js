import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import vm from 'node:vm';
import {getGame,HUB_VERSION} from '../site/catalog.js';
const raw=readFileSync(new URL('../site/games/paradox/survival.html',import.meta.url));
const html=raw.toString('utf8');
test('S0.90.24 exact candidate, original host protocol and 37 syntactically valid scripts',()=>{
  const g=getGame('paradox');
  assert.equal(HUB_VERSION,'1.35.12');
  assert.equal(g.version,'0.90.24');
  assert.equal(createHash('sha256').update(raw).digest('hex'),'d79c1026513b505f8da386398eba3e0d61dd1cd4bb849ab1f0b8368a8a60ca52');
  assert.equal(g.integrity['games/paradox/survival.html'],'d79c1026513b505f8da386398eba3e0d61dd1cd4bb849ab1f0b8368a8a60ca52');
  assert(html.includes('version:"S0.90",session:window.name'));
  assert(html.includes("version:'S0.90.24'"));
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
 assert.equal(createHash('sha256').update(host).digest('hex'),'ea6f4bc4e9b8ce7be625ed743e8148057155ad2fbddfc7047fe24cdd0b4d0006');
 assert.equal(getGame('paradox').integrity['games/paradox/index.html'],'ea6f4bc4e9b8ce7be625ed743e8148057155ad2fbddfc7047fe24cdd0b4d0006');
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

test('S0.90.24 live codex data: fuel, food, boss, profile and inventory without mutation',()=>{
 const a=html.indexOf('const CODEX_PAGE124='),b=html.indexOf('function codexRender124()',a);
 assert(a>=0&&b>a);
 const s={inv:{wood:2,crop:1,jerky:2},tools:{},freshness:{jerky:[700,800]},t:100,known:[],persona:'knowledge',chipForm:'base'};
 const ctx=vm.createContext({s,DAY:100,recipes:{rootbroth:{crop:1},axe:{wood:3}},COOK102:{rootbroth:9},END_TECH:[],ANCIENT_TECH:[],TIER3:[],FORGE_TECH:[],POT_TECH:[],TECH:[],items:{wood:{max:20},crop:{max:10},jerky:{max:10},axe:{uses:20,max:1}},names:{wood:'Gỗ',crop:'Củ',rootbroth:'Súp',axe:'Rìu',jerky:'Thịt khô'},GEAR:{},BUILD:{},FOOD:{jerky:1000},FOOD_STATS:{jerky:[30,4,2]},REPAIR_COST:{},profile:()=>({research:[]}),BOSSES:[],EXTRA_BOSSES:[],CHIP_MODE:false,PROFILES:{knowledge:{name:'Tri thức',skill:'Khảo sát',cost:4,wait:20,speed:112,hunger:.065,gather:.8,damage:1,research:[]}},AdvancedCombat:{skill:{knowledge:{name:'Phân tích',cost:6,resource:'san',wait:12}}}});
 vm.runInContext(html.slice(a,b)+';globalThis.data=codexData124;globalThis.norm=codexNorm124;',ctx);
 const before=JSON.stringify(s),all=ctx.data('recipes');assert.equal(all.find(x=>x.key==='rootbroth').ready,true);assert.equal(all.find(x=>x.key==='axe').ready,false);assert.equal(all.find(x=>x.key==='rootbroth').requirements.find(x=>x.key==='wood').need,1);
 assert.equal(ctx.norm('ĐÁ LỬA'),'da lua');assert.match(ctx.data('food')[0].detail,/10 ngày/);assert.equal(ctx.data('character').length,1);assert.equal(ctx.data('inventory').length,3);assert.equal(JSON.stringify(s),before);
 assert(html.includes('const CODEX_PAGE124=12;'));assert(html.includes('id="lobbyCodexTab124"'));assert(html.includes('id="worldReport124"')||html.includes('class="worldReport124"'));
});
