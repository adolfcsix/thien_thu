"""Real browser ARCANA integration: all four wheel targets, touch landscape, battle, resume, corruption and conflict."""
import argparse,functools,http.server,threading,json
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
p=argparse.ArgumentParser();p.add_argument('--engine',required=True,choices=['chromium','webkit']);p.add_argument('--game',required=True);p.add_argument('--out',required=True);a=p.parse_args()
out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(Path(a.game).resolve())))
threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/'
key='xi:game:paradox:arcana:a1';results=[]
def measure(fr):
 return fr.evaluate("""()=>{const r=e=>{const b=e.getBoundingClientRect();return {x:b.x,y:b.y,w:b.width,h:b.height,right:b.right,bottom:b.bottom}};return {viewport:[innerWidth,innerHeight],scroll:document.documentElement.scrollWidth,buttons:[...document.querySelectorAll('.top button,.battlebar button,.endturn button,.intro .actions button,.hero,.difficulty-row button,.roster>button,.lobby-actions button')].filter(e=>e.getClientRects().length).map(e=>({action:e.dataset.action,...r(e)})),arena:document.querySelector('.arena')?r(document.querySelector('.arena')):null,combat:[...document.querySelectorAll('.combatant .names,.combatant .hp,.combatant .status,.combatant .intent')].map(r),images:[...document.images].map(e=>({ok:e.complete&&e.naturalWidth>0,src:e.getAttribute('src')}))}}""")
def verify(g):
 w,h=g['viewport'];assert g['scroll']<=w+1,g
 assert all(b['h']>=44 and b['w']>=44 and b['x']>=-1 and b['right']<=w+1 and b['bottom']<=h+2 for b in g['buttons']),g
 assert all(i['ok'] for i in g['images']),g
 if g['arena']:
  ar=g['arena'];assert all(b['y']>=ar['y']-1 and b['bottom']<=ar['bottom']+1 for b in g['combat']),g
def shot(pg,name):pg.screenshot(path=str(out/f'{a.engine}-{name}.png'))
try:
 with sync_playwright() as pw:
  browser=getattr(pw,a.engine).launch()
  for w,h,touch in [(844,390,True),(640,360,True),(1280,720,False)]:
   ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1)
   pg=ctx.new_page();errors=[];pg.on('pageerror',lambda e:(errors.append(str(e)),print('PAGEERROR',str(e),flush=True)));pg.set_default_timeout(25000)
   pg.goto(url,wait_until='domcontentloaded')
   pg.wait_for_function("typeof __integration8919==='function' && pages.every(i=>i.complete&&i.naturalWidth)")
   pg.get_by_role('button',name='Bắt đầu với Tút',exact=True).click()
   pg.evaluate("()=>localStorage.setItem('xi:game:paradox:paradox-amb34','off')")
   pg.locator('#menu').click()
   pg.wait_for_timeout(260)
   boxes=pg.locator('.modeSlot122:not([hidden]),#modeEnter122').evaluate_all('(els)=>els.map(e=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height}})')
   assert len(boxes)==5 and all(b['w']>=44 and b['h']>=44 for b in boxes),boxes
   for n,x in enumerate(boxes):
    for y in boxes[n+1:]:assert min(x['x']+x['w'],y['x']+y['w'])<=max(x['x'],y['x'])+.5 or min(x['y']+x['h'],y['y']+y['h'])<=max(x['y'],y['y'])+.5,boxes
   shot(pg,f'{w}x{h}-wheel')
   def open_arcana():
    pg.locator('#arcanaMode45').click()
    pg.locator('#modeEnter122').click()
    pg.wait_for_function('__arcanaHost45().ready',timeout=22000)
    state=pg.evaluate('__arcanaHost45()');assert state['childCount']==1 and not state['legacyRaf'],state
    fr=pg.locator('#arcanaHost45 iframe').element_handle().content_frame()
    fr.wait_for_function("window.__arcanaDebug&&__arcanaDebug().build==='A0.4.1'")
    fr.wait_for_function("Array.from(document.images).every(x=>x.complete&&x.naturalWidth)")
    return fr
   fr=open_arcana();verify(measure(fr));shot(pg,f'{w}x{h}-lobby')
   fr.locator('[data-action="hero:chip"]').click()
   fr.locator('[data-action="difficulty:normal"]').click()
   fr.locator('[data-action="career"]').click();expect(fr.locator('#modal')).to_be_visible();fr.locator('[data-action="close-modal"]').click()
   fr.locator('[data-action="collection"]').click();expect(fr.locator('#modal')).to_be_visible()
   fr.locator('[data-action="close-modal"]').click()
   fr.locator('[data-action="new"]').click();fr.locator('[data-action="route:0"]').click()
   fr.wait_for_function("Array.from(document.images).every(x=>x.complete&&x.naturalWidth)")
   verify(measure(fr));shot(pg,f'{w}x{h}-battle')
   before=fr.evaluate('__arcanaDebug().state')
   assert before['v']==4 and len(before['plan'])==14 and before['difficulty']=='normal'
   if fr.locator('[data-action="inspect"]').get_attribute('aria-pressed')!='true':
    fr.locator('[data-action="inspect"]').click()
   fr.locator('[data-action^="play:"]:not(:disabled)').first.click()
   assert fr.evaluate('__arcanaDebug().state')==before
   fr.locator('[data-action^="confirm-play:"]').click()
   after=fr.evaluate('__arcanaDebug().state');assert after['stats']['played']==before['stats']['played']+1,after
   if after['phase']=='combat':
    fr.locator('[data-action="turn"]').click()
   snapshot=fr.evaluate('__arcanaDebug().state');assert fr.evaluate('__arcanaDebug().saveOK')
   if touch:
    pg.set_viewport_size({'width':h,'height':w});pg.wait_for_function('__landscape29.blocked()')
    fr.evaluate("document.dispatchEvent(new KeyboardEvent('keydown',{key:'1',bubbles:true}))")
    assert fr.evaluate('__arcanaDebug().state')==snapshot
    pg.set_viewport_size({'width':w,'height':h});pg.wait_for_function('!__landscape29.blocked()')
   fr.locator('[data-action="exit"]').click();pg.wait_for_function('!__arcanaHost45().active')
   fr=open_arcana();fr.locator('[data-action="resume"]').click();assert fr.evaluate('__arcanaDebug().state')==snapshot
   # Independent tab edits storage; keyboard shortcuts cannot mutate stale battle, and exiting requires warning.
   other=ctx.new_page();other.goto(url+'arcana.html',wait_until='domcontentloaded')
   original=pg.evaluate('(k)=>localStorage.getItem(k)',key)
   other.evaluate("([k,v])=>{const x=JSON.parse(v);x.coins+=1;localStorage.setItem(k,JSON.stringify(x))}",[key,original])
   pg.bring_to_front();fr.wait_for_function("__arcanaDebug().saveIssue==='conflict'");fr.evaluate("document.dispatchEvent(new KeyboardEvent('keydown',{key:'1',bubbles:true}))");assert fr.evaluate('__arcanaDebug().state')==snapshot
   fr.locator('[data-action="reload-save"]').click();fr.locator('[data-action="reload-confirm"]').click();assert fr.evaluate('__arcanaDebug().state.coins')==snapshot['coins']+1
   fr.locator('[data-action="exit"]').click();pg.wait_for_function('!__arcanaHost45().active')
   other.evaluate("(k)=>localStorage.setItem(k,'broken-A0.1')",key);other.close()
   fr=open_arcana();assert fr.evaluate('__arcanaDebug().saveIssue')=='corrupt'
   fr.locator('[data-action="exit"]').click();pg.wait_for_function('!__arcanaHost45().active');assert pg.evaluate('(k)=>localStorage.getItem(k)',key)=='broken-A0.1'
   fr=open_arcana();fr.locator('[data-action="recover-confirm"]').click();expect(fr.locator('#modal')).to_be_visible()
   fr.locator('[data-action="recover-new"]').click();assert fr.evaluate('__arcanaDebug().saveOK');assert pg.evaluate('(k)=>localStorage.getItem(k+".recovery")',key)=='broken-A0.1'
   assert pg.evaluate("localStorage.getItem('xi:game:paradox:paradox-amb34')")=='off'
   assert not errors,errors
   results.append({'engine':a.engine,'viewport':[w,h],'touch':touch,'result':'pass','wheel':boxes,'finalState':fr.evaluate('__arcanaDebug().state.phase')})
   print('PASS',a.engine,w,h,'wheel, lobby, battle, resume, conflict, corrupt backup, portrait input',flush=True)
   ctx.close()
  browser.close()
finally:
 (out/f'{a.engine}-results.json').write_text(json.dumps(results,indent=2))
 server.shutdown()
