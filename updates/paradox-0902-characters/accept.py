"""Actual game rendering, both engines; no synthetic screenshots."""
import argparse, functools, http.server, json, threading, statistics
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
ap=argparse.ArgumentParser();ap.add_argument('--engine',required=True);ap.add_argument('--site',required=True)
args=ap.parse_args();out=Path('paradox-screenshots/characters');out.mkdir(parents=True,exist_ok=True)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(Path(args.site).resolve())))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/games/paradox/survival.html'
def snap(p,n):p.screenshot(path=str(out/f'{args.engine}-{n}.png'))
def wait(p,expr):p.wait_for_function(expr,timeout=90000)
def hold(p,key,ms):p.keyboard.down(key);p.wait_for_timeout(ms);p.keyboard.up(key)
try:
 with sync_playwright() as pw:
  browser=getattr(pw,args.engine).launch()
  for mode,w,h,touch in [('mobile',844,390,True),('desktop',1280,720,False)]:
   ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1)
   p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(90000)
   p.goto(url);wait(p,"window.__survival&&__survival.metrics().steps>0")
   hold(p,'ArrowRight',450);wait(p,"__survival.character92().scholar.drawn>0")
   snap(p,mode+'-scholar')
   stats=p.evaluate('__survival.character92()');assert stats['profile']['speed']==112
   p.keyboard.press('k');wait(p,"__survival.character92().talentRemaining>0&&(__survival.metrics().talentCasts92||0)>0")
   assert p.evaluate('__survival.snapshot().talentGuard92>__survival.snapshot().t')
   snap(p,mode+'-ward')
   p.goto(url+'?character=chip');wait(p,"window.__survival&&__survival.roster().id==='chip'&&__survival.roster().asset.drawn>0")
   seed=p.evaluate('__survival.snapshot()');base=p.evaluate('__survival.character92()');key=p.evaluate('__survival.roster().saveKey')
   ctx.close()
   for form in ('base','sun','rain','storm','dusk','chaos'):
    seed.update(chipForm=form,cooldown=0,talentUntil92=0,talentGuard92=0,talentRush92=0)
    ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1)
    ctx.add_init_script("localStorage.setItem("+json.dumps(key)+","+json.dumps(json.dumps(seed))+")")
    p=ctx.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(90000)
    p.goto(url+'?character=chip');wait(p,f"window.__survival&&__survival.roster().form==='{form}'&&__survival.roster().asset.last?.form==='{form}'")
    if form!='base':
     stats=p.evaluate('__survival.character92()');assert stats['skill']['name']!=base['skill']['name']
     wait(p,"__survival.roster().asset.last.bodyHeight>0")
     for keymove in ['ArrowRight','ArrowLeft']:
      p.keyboard.down(keymove);p.wait_for_timeout(200);snap(p,mode+'-'+form+'-'+keymove);p.keyboard.up(keymove)
     assert p.evaluate('__survival.roster().asset.resident<=2')
    else:snap(p,mode+'-base')
    ctx.close()
   assert not errors,errors
   print('PASS',args.engine,mode,'scholar overlay, ward, six Chip forms')
  browser.close()
finally:server.shutdown()
