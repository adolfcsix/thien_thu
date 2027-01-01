"""Fast real-browser visual regression for the exact PARADOX S0.90.44 host and child; no release/deploy."""
import argparse,functools,http.server,threading,json
from pathlib import Path
from playwright.sync_api import sync_playwright,expect

ap=argparse.ArgumentParser()
ap.add_argument('--engine',choices=['webkit','chromium'],required=True)
ap.add_argument('--game',required=True)
ap.add_argument('--out',default='lobby-visual')
args=ap.parse_args()
out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(Path(args.game).resolve())))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/index.html'
measure="""()=>{
 const root=document.querySelector('#lobby98'),q=s=>root.querySelector(s),r=e=>{const x=e.getBoundingClientRect();return {x:x.x,y:x.y,w:x.width,h:x.height,right:x.right,bottom:x.bottom}};
 return {vw:innerWidth,vh:innerHeight,scroll:root.scrollWidth,client:root.clientWidth,stage:r(q('.lobbyScene29')),hero:r(q('.lobbyHero98')),cast:r(q('.lobbyAside98')),readout:r(q('.lobbyReadout29')),
  cta:r(q('#lobbyPlay98')),routes:[...q('.worldRoutes142').children].map(r),quick:[...q('.lobbyLinks98').children].map(r),
  cards:[...q('#lobbyCharacters98').children].map(e=>({box:r(e),portrait:r(e.querySelector('.rolePortrait134')),img:r(e.querySelector('img')),identity:r(e.querySelector('.roleIdentity141')),status:r(e.querySelector('.roleBody134 small'))})),
  vitals:[...q('.lobbyStats124').children].map(e=>{let a=e.querySelector('strong'),b=e.querySelector('b');const textRect=e=>{const range=document.createRange();range.selectNodeContents(e);const x=range.getBoundingClientRect();return {x:x.x,y:x.y,w:x.width,h:x.height,right:x.right,bottom:x.bottom}};return {box:r(e),label:textRect(a),value:textRect(b)}}),
  ready:r(q('#lobbyReady132')),active:q('#lobbyCharacters98 [aria-pressed=true]').dataset.character};
}"""
def inside(outer,i,tol=2):
 return i['x']>=outer['x']-tol and i['right']<=outer['right']+tol and i['y']>=outer['y']-tol and i['bottom']<=outer['bottom']+tol
def separate(a,b):
 return a['right']<=b['x']+1 or b['right']<=a['x']+1 or a['bottom']<=b['y']+1 or b['bottom']<=a['y']+1
results=[]
failures=[]
try:
 with sync_playwright() as pw:
  browser=getattr(pw,args.engine).launch()
  for touch,viewports in [(True,[(667,375),(844,390),(932,430),(640,360)]),(False,[(1024,600),(1280,720),(1366,768),(844,390)])]:
   ctx=browser.new_context(viewport={'width':viewports[0][0],'height':viewports[0][1]},has_touch=touch,device_scale_factor=1)
   page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.set_default_timeout(45000)
   page.goto(url,wait_until='domcontentloaded')
   page.wait_for_function("typeof __integration8919==='function' && pages.every(i=>i.complete&&i.naturalWidth)")
   page.get_by_role('button',name='Bắt đầu với Tút',exact=True).click()
   page.locator('#menu').click()
   page.locator('#survivalMode12').click()
   page.locator('#modeEnter122').click()
   page.wait_for_function("__survivalHost12().ready")
   fr=page.locator('#survivalHost12 iframe').element_handle().content_frame()
   fr.wait_for_function("window.__survival&&__survival.version==='S0.90.44'&&__survival.lobby98().open")
   for role in ('tut','chip'):
    if role=='chip':
     fr.locator('#lobbyCharacters98 [data-character=chip]').click()
     fr.wait_for_function("__survival.roster().id==='chip'&&__survival.lobby98().open")
    snapshot=fr.evaluate('__survival.snapshot()')
    saves=fr.evaluate("()=>['xi:game:paradox:survival','xi:game:paradox:survival-chip'].map(k=>localStorage.getItem(k))")
    for w,h in viewports:
     page.set_viewport_size({'width':w,'height':h});fr.locator('#lobby98').evaluate('(e)=>e.scrollTop=0')
     page.wait_for_timeout(100)
     g=fr.evaluate(measure)
     name=f'{args.engine}-{"touch" if touch else "desktop"}-{role}-{w}x{h}'
     page.screenshot(path=str(out/f'{name}.png'))
     try:
      assert g['scroll']<=g['client']+1 and g['active']==role,g
      for box in [g['hero'],g['cast'],g['readout']]:assert inside(g['stage'],box),g
      assert separate(g['hero'],g['cast']) and separate(g['readout'],g['hero']) and separate(g['readout'],g['cast']),g
      for i in [g['cta'],*g['routes']]:assert i['h']>=44 and i['w']>=44 and i['bottom']<=h+1,g
      for c in g['cards']:
       assert inside(g['cast'],c['box']) and inside(c['portrait'],c['img']) and separate(c['identity'],c['status']),g
       assert c['img']['h']>=75 if h<=500 else c['img']['h']>=140,g
      assert separate(g['cards'][0]['box'],g['cards'][1]['box']),g
      for v in g['vitals']:assert inside(v['box'],v['label']) and inside(v['box'],v['value']) and separate(v['label'],v['value']),g
      assert g['ready']['y']>=h-3,g
      if w==640 and h==360:assert g['readout']['bottom']<=h+1,g
      if w==844 and h==390:assert all(q['bottom']<=h+1 and q['h']>=44 for q in g['quick']),g
      assert fr.evaluate('__survival.snapshot()')==snapshot and not fr.evaluate('__survival.metrics().raf'),g
      assert fr.evaluate("()=>['xi:game:paradox:survival','xi:game:paradox:survival-chip'].map(k=>localStorage.getItem(k))")==saves,g
      assert not errors,errors
      print('PASS',name,flush=True);results.append({'name':name,'pass':True,'geometry':g})
     except AssertionError as e:
      print('FAIL',name,str(e)[:1600],flush=True);results.append({'name':name,'pass':False,'geometry':g,'error':str(e)});failures.append(name)
    # Carry over the exact S0.90.43 regression that exposed the missing click handler.
    fr.locator('#lobbyProfile124').click()
    expect(fr.locator('#formTabs143 button')).to_have_count(6 if role=='chip' else 2)
    fr.locator('#formJump143').click()
    expect(fr.locator('#formTabs143 button[aria-pressed=true]')).to_be_focused()
    fr.locator('#formTabs143 button').first.focus()
    fr.locator('#formTabs143 button').first.press('End')
    expect(fr.locator('#formTabs143 button').last).to_have_attribute('aria-pressed','true')
    assert fr.evaluate('__survival.snapshot()')==snapshot and not fr.evaluate('__survival.metrics().raf')
    assert fr.evaluate("()=>['xi:game:paradox:survival','xi:game:paradox:survival-chip'].map(k=>localStorage.getItem(k))")==saves
    page.screenshot(path=str(out/f'{args.engine}-{"touch" if touch else "desktop"}-{role}-form-jump.png'))
    fr.locator('#lobbyHomeTab98').click()
   ctx.close()
  browser.close()
finally:
 (out/'geometry.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
 server.shutdown()
assert not failures,failures
