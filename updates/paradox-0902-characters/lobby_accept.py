"""Real browser checks for lobby, tree persistence, save separation and idle load."""
import argparse, functools, http.server, json, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
ap=argparse.ArgumentParser();ap.add_argument('--engine',required=True);ap.add_argument('--site',required=True)
args=ap.parse_args();out=Path('paradox-screenshots/lobby');out.mkdir(parents=True,exist_ok=True)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(Path(args.site).resolve())))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/games/paradox/survival.html?lobby=1'
try:
 with sync_playwright() as pw:
  browser=getattr(pw,args.engine).launch()
  for mode,w,h,touch in [('mobile',844,390,True),('desktop',1280,720,False)]:
   ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1)
   p=ctx.new_page();p.set_default_timeout(90000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('dialog',lambda d:d.accept())
   p.goto(url);p.wait_for_function("window.__survival&&__survival.lobby98().open")
   expect(p.locator('#lobby98')).to_be_visible()
   assert p.evaluate("document.querySelectorAll('#lobbyCharacters98 img').length===2")
   assert p.evaluate("async()=>{for(const i of document.querySelectorAll('#lobbyCharacters98 img')){await i.decode();if(!i.naturalWidth)return false}return true}")
   seed=p.evaluate('__survival.snapshot()');key=p.evaluate('__survival.roster().saveKey');before=p.evaluate('__survival.metrics()')
   p.wait_for_timeout(1100);after=p.evaluate('__survival.metrics()')
   assert before['steps']==after['steps']==0 and before['frames']==after['frames']==0 and not after['raf'],after
   assert p.evaluate(f'localStorage.getItem({json.dumps(key)})') is None
   p.screenshot(path=str(out/f'{args.engine}-{mode}-hall.png'))
   p.locator('#lobbyTreeTab98').click();expect(p.locator('#lobbyTree98')).to_be_visible()
   assert p.locator('.treeNode98:disabled').count()==6
   p.locator('#lobbyHomeTab98').click()
   p.locator('#lobbyGuide98').click();expect(p.locator('#guidePanel91')).to_be_visible()
   p.locator('#guideBack91').click();p.locator('#resume').click();expect(p.locator('#lobby98')).to_be_visible()
   assert p.evaluate('__survival.metrics().steps')==0
   # Valid historical save with all 12 journey goals, never expose this fixture to player.
   seed['journey']={'done':4095,'claimed':0};seed.pop('talents98',None)
   p.evaluate("([key,seed])=>localStorage.setItem(key,JSON.stringify(seed))",[key,seed])
   p.reload();p.wait_for_function("window.__survival&&__survival.lobby98().open")
   assert p.evaluate('__survival.lobby98().talents.available')==6
   base=p.evaluate('__survival.character92().profile')
   p.locator('#lobbyTreeTab98').click()
   assert p.locator('.treeNode98:not(:disabled)').count()==3
   p.screenshot(path=str(out/f'{args.engine}-{mode}-tree.png'))
   for k in ['ration','rest','strike','focus','harvest','stride']:
    p.locator(f'[data-talent={k}]').click();expect(p.locator(f'[data-talent={k}]')).to_have_attribute('data-state','owned')
   assert p.evaluate('__survival.lobby98().talents.available')==0
   assert p.evaluate('__survival.lobby98().effects')=={'restHP':11,'cooldown':21}
   boosted=p.evaluate('__survival.character92().profile')
   assert abs(boosted['speed']/base['speed']-1.05)<1e-6
   assert abs(boosted['hunger']/base['hunger']-.94)<1e-6
   assert abs(boosted['gather']/base['gather']-.92)<1e-6
   raw=p.evaluate(f'localStorage.getItem({json.dumps(key)})')
   assert len(json.loads(raw)['talents98'])==6
   p.reload();p.wait_for_function("window.__survival&&__survival.lobby98().open")
   assert p.evaluate('__survival.lobby98().talents.spent')==6
   p.locator('[data-character=chip]').click();p.wait_for_function("window.__survival&&__survival.roster().id==='chip'&&__survival.lobby98().open")
   assert p.evaluate('__survival.lobby98().talents.spent')==0
   assert p.evaluate(f'localStorage.getItem({json.dumps(key)})')==raw
   p.locator('[data-character=tut]').click();p.wait_for_function("window.__survival&&__survival.roster().id==='tut'&&__survival.lobby98().open")
   p.locator('#lobbyPlay98').click();p.wait_for_function("__survival.metrics().steps>0")
   p.locator('#pause').click();p.locator('#lobbyBack98').click();expect(p.locator('#lobby98')).to_be_visible()
   stable=p.evaluate('__survival.snapshot().t');p.wait_for_timeout(700);assert p.evaluate('__survival.snapshot().t')==stable
   # New world setup: invalid seed does not mutate; explicit creation saves while idle.
   p.locator('#lobbyWorldTab99').click();expect(p.locator('#worldPlan99')).to_be_visible()
   p.screenshot(path=str(out/f'{args.engine}-{mode}-world-plan.png'))
   old=p.evaluate('__survival.snapshot()');oldRaw=p.evaluate(f'localStorage.getItem({json.dumps(key)})')
   p.locator('#worldCreateTab99').click();p.locator('[data-season="1"]').click();p.locator('#worldSeed99').fill('4294967296')
   p.locator('#worldCreate99 button[type=submit]').click()
   expect(p.locator('#worldMessage99')).to_contain_text('không hợp lệ')
   assert p.evaluate('__survival.snapshot()')==old
   p.locator('#worldSeed99').fill('240901')
   p.screenshot(path=str(out/f'{args.engine}-{mode}-world-create.png'))
   p.locator('#worldCreate99 button[type=submit]').click()
   expect(p.locator('#lobbyHome98')).to_be_visible()
   w99=p.evaluate('__survival.world99()')
   assert w99['seed']==240901 and w99['start']==1 and w99['plan']['day']==1 and w99['climate']['idx']==1 and w99['boss']=='Bạch Giác Băng' and w99['event']['idx']==1,w99
   created=p.evaluate('__survival.snapshot()')
   assert created['t']==0 and created['talents98']==[]
   assert p.evaluate(f'localStorage.getItem({json.dumps(key+".backup")})')==oldRaw
   p.reload();p.wait_for_function("window.__survival&&__survival.lobby98().open")
   assert p.evaluate('__survival.world99()')==w99
   # Advance an imported fixture to day 8: elapsed time is unchanged, season/event/boss all follow the charter.
   created['t']=240*7;created['endgame']=dict(year=0,day=7,seconds=0,settled=False,mask=0,years=0,claimed=0)
   p.evaluate("([key,v])=>localStorage.setItem(key,JSON.stringify(v))",[key,created])
   p.reload();p.wait_for_function("window.__survival&&__survival.lobby98().open")
   spring=p.evaluate('__survival.world99()')
   assert spring['plan']['day']==8 and spring['climate']['idx']==2 and spring['event']['idx']==2 and spring['boss']=='Nữ Chúa Gai Hoa',spring
   assert p.evaluate('__survival.metrics().steps')==0
   assert not errors,errors
   print(f'PASS {args.engine} {mode}: lobby zero simulation, three branches, prerequisites, save, effects, character separation, gameplay return')
   ctx.close()
  browser.close()
finally:
 server.shutdown()
