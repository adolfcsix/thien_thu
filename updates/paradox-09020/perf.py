"""Sustained browser runtime smoke checks; not device temperature or GPU profiling."""
import argparse, functools, http.server, json, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--site',type=Path,required=True);p.add_argument('--engine',choices=['chromium','webkit'],required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--executable');p.add_argument('--filename',default='survival.html');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(a.site)));threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/{a.filename}?character=chip'
results=[]
with sync_playwright() as pw:
 browser=getattr(pw,a.engine).launch(**({'executable_path':a.executable} if a.executable else {}))
 for name,mobile,w,h in [('mobile',True,844,390),('desktop',False,1280,720)]:
  ctx=browser.new_context(viewport={'width':w,'height':h},is_mobile=mobile,has_touch=mobile,device_scale_factor=2 if mobile else 1)
  page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(url)
  page.wait_for_function("window.__survival&&__survival.lobby98().open",timeout=90000)
  page.locator('#lobbyPlay98').click()
  page.wait_for_function("window.__survival&&__survival.roster().id==='chip'&&__survival.roster().asset.drawn>0",timeout=90000)
  page.wait_for_timeout(5000)
  start=page.evaluate('__survival.metrics()');t=time.monotonic()
  for key in ['d','s','a','w']*4:
   page.keyboard.down(key);page.wait_for_timeout(1500);page.keyboard.up(key)
  elapsed=time.monotonic()-t;end=page.evaluate('__survival.metrics()')
  page.screenshot(path=a.out/f'{a.engine}-{name}-sustained.png')
  page.locator('#pause').click();before=page.evaluate('__survival.metrics()');page.wait_for_timeout(1500);after=page.evaluate('__survival.metrics()')
  result={'engine':a.engine,'platform_emulation':name,'seconds':round(elapsed,2),'draw_fps':round((end['drawSamples']-start['drawSamples'])/elapsed,2),'draw_p95_ms_rolling':end['drawP95'],'render_target':end['renderQuality'],'canvas_pixels':end['canvasPixels'],'backing_scale':end.get('backingScale',1),'dpr':end['dpr'],'discarded_sim_seconds':round(end.get('discardedWallSeconds',0)-start.get('discardedWallSeconds',0),3),'paused_frames':after['frames']-before['frames'],'paused_raf':after['raf'],'errors':errors,'static_scenery_blits':end.get('staticBlits90',0)-start.get('staticBlits90',0),'transformed_scenery_blits':end.get('transformedBlits90',0)-start.get('transformedBlits90',0),'atlas_resident':page.evaluate('__survival.roster().asset.resident')}
  results.append(result);print(json.dumps(result),flush=True)
  (a.out/'performance.json').write_text(json.dumps(results,indent=2))
  assert result['static_scenery_blits']>0, result
  assert not errors and result['paused_frames']==0 and not result['paused_raf'] and result['atlas_resident']<=2, result
  assert result['draw_fps']>=end['renderQuality']*.75 and result['draw_p95_ms_rolling']<=1000/end['renderQuality'] and result['discarded_sim_seconds']<=elapsed*.05, result
  # Isolated fixture derived from the game's own save (never player data).
  # Spawn within real melee reach, use actual key binding and verify real hit.
  for attempt in range(3):
   fixture=page.evaluate("""()=>{const v=__survival.snapshot(),w=__survival.wildlife().filter(m=>m.hp>0&&!m.bonded);
      w.sort((a,b)=>Math.hypot(a.x-v.x,a.y-v.y)-Math.hypot(b.x-v.x,b.y-v.y));const m=w[0];if(!m)return false;
      v.x=m.x;v.y=m.y;v.combatSkillUntil=0;v.combatDodgeUntil=0;v.san=100;v.food=100;
      if(v.wild[m.id]){v.wild[m.id].calmUntil=v.t+4;v.wild[m.id].windup=0}
      localStorage.setItem(__survival.roster().saveKey,JSON.stringify(v));return true}""")
   assert fixture,'No wildlife for real skill fixture'
   page.reload();page.wait_for_function("window.__survival&&__survival.lobby98().open",timeout=90000)
   page.locator('#lobbyPlay98').click();page.wait_for_function("window.__survival&&__survival.roster().asset.drawn>0",timeout=90000)
   page.keyboard.press('z')
   try:
    page.wait_for_function("(__survival.metrics().skillWindFxFrames||0)>0",timeout=3500)
    page.wait_for_function("(__survival.metrics().skillImpactFxFrames||0)>0&&(__survival.metrics().hitFxFrames||0)>0",timeout=4000)
    page.screenshot(path=a.out/f'{a.engine}-{name}-skill-impact.png')
    break
   except Exception:
    if attempt==2: raise
  result['skill_wind_frames']=page.evaluate('__survival.metrics().skillWindFxFrames')
  result['skill_impact_frames']=page.evaluate('__survival.metrics().skillImpactFxFrames')
  result['hit_frames']=page.evaluate('__survival.metrics().hitFxFrames')
  assert not errors,errors
  (a.out/'performance.json').write_text(json.dumps(results,indent=2))
  print('PASS',a.engine,name,'actual skill wind-up, impact and hit feedback',flush=True)
  ctx.close()
 browser.close()

