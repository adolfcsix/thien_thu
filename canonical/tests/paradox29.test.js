import test from 'node:test';import assert from 'node:assert/strict';import fs from 'node:fs';import vm from 'node:vm';import {getGame} from '../site/catalog.js';
const g=getGame('paradox'),ns=g.save.namespace,html=fs.readFileSync(new URL('../site/'+g.entry,import.meta.url),'utf8'),hub=fs.readFileSync(new URL('../site/hub.js',import.meta.url),'utf8');
test('PARADOX candidate catalog stays managed and external Survival is in the offline inventory',()=>{
 assert.equal(g.version,'0.90.21');assert(g.files.includes('games/paradox/survival.html'));assert.equal(g.returnToHub,'../../');assert(g.save.keys.includes(ns+'survival'));assert(g.save.keys.includes(ns+'survival.backup'));assert(g.save.keys.includes(ns+'survival-chip'));assert(g.save.keys.includes(ns+'survival-chip.backup'));assert(g.save.keys.includes(ns+'paradox-trials41'));assert(g.save.keys.includes(ns+'paradox-trials41-recovery21'));
 const raw=Array.from(html.matchAll(/localStorage\.(?:getItem|setItem|removeItem)\(['"](paradox-[\w-]+)/g));assert.equal(raw.length,0);
});
test('legacy managed Devil progress reads without writes; new record takes priority',()=>{
 const a=html.indexOf('function readTrialProgress29('),b=html.indexOf('try{const z=readTrialProgress29',a),c=vm.createContext({});vm.runInContext(html.slice(a,b),c);
 let writes=0;const saved={[ns+'paradox-trials41']:JSON.stringify({unlocked:21,deaths:9,best:{20:{seconds:80,deaths:1}}})},st={getItem:k=>saved[k]??null,setItem:()=>writes++};
 let z=c.readTrialProgress29(st,30);assert.equal(z.unlocked,21);assert.equal(z.best[20].seconds,80);saved[ns+'paradox-trials41-recovery21']=JSON.stringify({unlocked:29,deaths:10,best:{28:{seconds:90,deaths:2}}});z=c.readTrialProgress29(st,30);assert.equal(z.unlocked,29);assert.equal(z.best[28].seconds,90);assert.equal(writes,0);
});
test('hub allows valid Survival and its backup but refuses invalid saves',()=>{
 const a=hub.indexOf('function validateSaves('),b=hub.indexOf("\n$('exportSaves')",a);const c=vm.createContext({allowedSaves:new Set(g.save.keys)});vm.runInContext(hub.slice(a,b),c);
 const v={schema:1,seed:1234,t:20,persona:'knowledge',hp:100,food:86,san:100,x:2048,y:2048};const s={format:'xi-game-saves-v1',saves:{[ns+'survival']:JSON.stringify(v),[ns+'survival.backup']:JSON.stringify(v)}};
 assert.equal(c.validateSaves(s).length,2);assert.equal(c.validateSaves({format:s.format,saves:{[ns+'survival-chip']:JSON.stringify({...v,characterId:'chip',chipForm:'rain'})}}).length,1);assert.throws(()=>c.validateSaves({format:s.format,saves:{[ns+'survival-chip']:JSON.stringify(v)}}));assert.throws(()=>c.validateSaves({format:s.format,saves:{[ns+'survival']:JSON.stringify({...v,hp:200})}}));assert.throws(()=>c.validateSaves({format:s.format,saves:{[ns+'unknown']:JSON.stringify(v)}}));
});

test('PARADOX guide retains the shared four-section lobby contract',()=>{
 const a=hub.indexOf('const GAME_GUIDES=')+'const GAME_GUIDES='.length,b=hub.indexOf(';\nfunction fillGameGuide',a);
 const guide=JSON.parse(hub.slice(a,b)).paradox;
 assert.equal(guide.length,4);assert.deepEqual(guide.slice(0,2).map(x=>x[0]),['Mục tiêu','Điều khiển']);assert.match(guide[0][1],/34/);assert.match(guide[2][1],/30/);assert.match(guide[3][0],/Sinh tồn/);
});

