import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import vm from 'node:vm';
import {getGame,HUB_VERSION} from '../site/catalog.js';
const raw=readFileSync(new URL('../site/games/paradox/survival.html',import.meta.url));
const html=raw.toString('utf8');
test('S0.90.21 exact candidate, original host protocol and 37 syntactically valid scripts',()=>{
  const g=getGame('paradox');
  assert.equal(HUB_VERSION,'1.35.11');
  assert.equal(g.version,'0.90.21');
  assert.equal(createHash('sha256').update(raw).digest('hex'),'fd487b7a7b9eed4ef9631f44b4bb41405ce0e66589737d7bec0199c14696b513');
  assert.equal(g.integrity['games/paradox/survival.html'],'fd487b7a7b9eed4ef9631f44b4bb41405ce0e66589737d7bec0199c14696b513');
  assert(html.includes('version:"S0.90",session:window.name'));
  assert(html.includes("version:'S0.90.21'"));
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
