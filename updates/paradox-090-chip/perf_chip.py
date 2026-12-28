"""Sustained browser runtime smoke checks; not device temperature or GPU profiling."""
import argparse, functools, http.server, json, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--site',type=Path,required=True);p.add_argument('--engine',choices=['chromium','webkit'],required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--executable');p.add_argument('--filename',default='PARADOX-S0.90-Chip-preview.html');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(a.site)));threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/{a.filename}?character=chip'
results=[]
with sync_playwright() as pw:
 browser=getattr(pw,a.engine).launch(**({'executable_path':a.executable} if a.executable else {}))
 for name,mobile,w,h in [('mobile',True,844,390),('desktop',False,1280,720)]:
  ctx=browser.new_context(viewport={'width':w,'height':h},is_mobile=mobile,has_touch=mobile,device_scale_factor=2 if mobile else 1)
  page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(url)
  page.wait_for_function("window.__survival&&__survival.roster().id==='chip'&&__survival.roster().asset.drawn>0",timeout=90000)
  page.wait_for_timeout(5000)
  start=page.evaluate('__survival.metrics()');t=time.monotonic()
  for key in ['d','s','a','w']*4:
   page.keyboard.down(key);page.wait_for_timeout(1500);page.keyboard.up(key)
  elapsed=time.monotonic()-t;end=page.evaluate('__survival.metrics()')
  page.screenshot(path=a.out/f'{a.engine}-{name}-sustained.png')
  page.locator('#pause').click();before=page.evaluate('__survival.metrics()');page.wait_for_timeout(1500);after=page.evaluate('__survival.metrics()')
  result={'engine':a.engine,'platform_emulation':name,'seconds':round(elapsed,2),'draw_fps':round((end['drawSamples']-start['drawSamples'])/elapsed,2),'draw_p95_ms_rolling':end['drawP95'],'render_target':end['renderQuality'],'canvas_pixels':end['canvasPixels'],'backing_scale':end.get('backingScale',1),'dpr':end['dpr'],'discarded_sim_seconds':round(end.get('discardedWallSeconds',0)-start.get('discardedWallSeconds',0),3),'paused_frames':after['frames']-before['frames'],'paused_raf':after['raf'],'errors':errors,'atlas_resident':page.evaluate('__survival.roster().asset.resident')}
  results.append(result);print(json.dumps(result),flush=True)
  (a.out/'performance.json').write_text(json.dumps(results,indent=2))
  assert not errors and result['paused_frames']==0 and not result['paused_raf'] and result['atlas_resident']<=2, result
  assert result['draw_fps']>=end['renderQuality']*.75 and result['draw_p95_ms_rolling']<=1000/end['renderQuality'] and result['discarded_sim_seconds']<=elapsed*.05, result
  ctx.close()
 browser.close()
