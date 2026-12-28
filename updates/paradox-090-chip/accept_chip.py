"""Actual browser regression checks on the isolated playable Survival prototype."""
import argparse, functools, http.server, threading, json
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--site',type=Path,required=True);p.add_argument('--engine',choices=['chromium','webkit'],required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(a.site)));threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/PARADOX-S0.90-Chip-preview.html'
with sync_playwright() as pw:
 browser=getattr(pw,a.engine).launch()
 for name,mobile,w,h in [('desktop',False,1280,720),('mobile',True,844,390)]:
  ctx=browser.new_context(viewport={'width':w,'height':h},is_mobile=mobile,has_touch=mobile)
  page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(url)
  page.wait_for_function("window.__survival&&__survival.animation().ready&&__survival.metrics().steps>0",timeout=90000)
  assert page.evaluate("__survival.roster().id")=='tut'
  page.locator('#pause').click();page.locator('#save').click();tut=page.evaluate("localStorage.getItem('paradox.survival.s001')")
  assert tut and 'chipForm' not in json.loads(tut)
  page.locator('#rosterSwap90').click();page.wait_for_function("window.__survival&&__survival.roster().id==='chip'&&__survival.roster().asset.drawn>0",timeout=90000)
  assert page.evaluate("__survival.snapshot().characterId")=='chip'
  assert page.evaluate("__survival.snapshot().chipForm")=='base'
  page.screenshot(path=a.out/f'{a.engine}-{name}-chip-base.png')
  if mobile:
   page.set_viewport_size({'width':390,'height':844})
   page.wait_for_function("__landscape29.blocked()&&!__survival.metrics().raf")
   assert page.locator('#portrait').is_visible()
   before=page.evaluate("__survival.snapshot().t")
   page.keyboard.down('d');page.wait_for_timeout(300);page.keyboard.up('d')
   assert page.evaluate("__survival.snapshot().t")==before
   page.screenshot(path=a.out/f'{a.engine}-{name}-rotate-required.png')
   page.set_viewport_size({'width':w,'height':h})
   page.wait_for_function("!__landscape29.blocked()&&__survival.metrics().raf")

  initial=page.evaluate("__survival.snapshot()")
  if mobile:
   b=page.locator('#joy').bounding_box();x=b['x']+b['width']/2;y=b['y']+b['height']/2
   page.mouse.move(x,y);page.mouse.down();page.mouse.move(x+b['width']*.36,y,steps=4);page.wait_for_timeout(550);page.mouse.up()
  else:
   for key in ['d','s','a','w']:
    page.keyboard.down(key);page.wait_for_timeout(350);page.keyboard.up(key)
    state=page.evaluate("__survival.snapshot()")
    if abs(state['x']-initial['x'])+abs(state['y']-initial['y'])>1:break
  state=page.evaluate("__survival.snapshot()")
  assert abs(state['x']-initial['x'])+abs(state['y']-initial['y'])>1
  for form in ['sun','rain','storm','dusk','chaos']:
   if mobile:page.locator('#switch').tap()
   else:page.keyboard.press('r')
   page.wait_for_function("(form)=>__survival.roster().form===form&&__survival.roster().asset.last?.form===form",arg=form,timeout=15000)
   assert page.evaluate("__survival.roster().asset.resident")<=2
   if form in ['rain','chaos']:page.screenshot(path=a.out/f'{a.engine}-{name}-chip-{form}.png')
  page.locator('#pause').click();page.locator('#save').click()
  chip=page.evaluate("localStorage.getItem('paradox.survival.chip.s090.preview')")
  assert json.loads(chip)['chipForm']=='chaos'
  assert page.evaluate("localStorage.getItem('paradox.survival.s001')")==tut
  page.reload();page.wait_for_function("window.__survival&&__survival.roster().asset.drawn>0",timeout=90000)
  assert page.evaluate("__survival.snapshot().chipForm")=='chaos'
  assert page.evaluate("__survival.snapshot().seed")==json.loads(chip)['seed']
  page.locator('#pause').click();page.locator('#rosterSwap90').click()
  page.wait_for_function("window.__survival&&__survival.roster().id==='tut'&&__survival.animation().ready",timeout=90000)
  assert page.evaluate("__survival.snapshot().seed")==json.loads(tut)['seed']
  assert page.evaluate("localStorage.getItem('paradox.survival.chip.s090.preview')") is not None
  assert page.evaluate("__survival.roster().asset.resident")==0
  assert not errors,errors
  ctx.close();print('PASS',a.engine,name,'Tút → Chip, movement, six visual forms, capped atlas memory, reload and independent saves',flush=True)
 browser.close()
server.shutdown()
