import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import vm from 'node:vm';
import {getGame,HUB_VERSION} from '../site/catalog.js';
const raw=readFileSync(new URL('../site/games/paradox/survival.html',import.meta.url));
const html=raw.toString('utf8');
test('S0.90.22 exact candidate, original host protocol and 37 syntactically valid scripts',()=>{
  const g=getGame('paradox');
  assert.equal(HUB_VERSION,'1.35.12');
  assert.equal(g.version,'0.90.22');
  assert.equal(createHash('sha256').update(raw).digest('hex'),'01ebea786805f83b1f42407f7f7d8e1acc9651ee3ada640af2cf95cdac2bd4e8');
  assert.equal(g.integrity['games/paradox/survival.html'],'01ebea786805f83b1f42407f7f7d8e1acc9651ee3ada640af2cf95cdac2bd4e8');
  assert(html.includes('version:"S0.90",session:window.name'));
  assert(html.includes("version:'S0.90.22'"));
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
 assert.equal(createHash('sha256').update(host).digest('hex'),'1658269f9231ba5f1a98968dbfe6f43273104781a407e5699dbd138da4bacb95');
 assert.equal(getGame('paradox').integrity['games/paradox/index.html'],'1658269f9231ba5f1a98968dbfe6f43273104781a407e5699dbd138da4bacb95');
 const text=host.toString('utf8');assert(text.includes('function buildModeWheel122'));assert(text.includes('function open(character)'));
 [...text.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].forEach((s,i)=>new vm.Script(s[1],{filename:'host-script-'+i}));
 assert(html.includes('function lobbySwitch98(id)'));assert(html.includes('function lobbyReturn122()'));assert(html.includes('id="menuClose122"'));assert(html.includes('class="worldStorage122"'));
 assert(!html.includes("notifyParent('paradox:survival:roster'"));
});
