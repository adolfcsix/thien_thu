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
  assert page.locator('#switch').get_attribute('data-state29')=='sun'
  page.locator('#pause').click();page.locator('#save').click();tut=page.evaluate("localStorage.getItem('paradox.survival.s001')")
  assert tut and 'chipForm' not in json.loads(tut)
  page.locator('#rosterSwap90').click();page.wait_for_function("window.__survival&&__survival.roster().id==='chip'&&__survival.roster().asset.drawn>0",timeout=90000)
  assert page.evaluate("__survival.snapshot().characterId")=='chip'
  assert page.evaluate("__survival.snapshot().chipForm")=='base'
  assert page.locator('#switch').get_attribute('data-state29')=='peach'
  page.screenshot(path=a.out/f'{a.engine}-{name}-chip-base.png')
  if mobile:
   for width,height in [(568,320),(667,375),(844,390),(932,430)]:
    page.set_viewport_size({'width':width,'height':height})
    page.wait_for_timeout(150)
    for expanded in [False, True]:
     if expanded: page.locator('#actionsExpand29').tap()
     geom=page.evaluate("""() => {
       const nodes=[...document.querySelectorAll('#actions button'),document.querySelector('#joy'),document.querySelector('#bagCount'),document.querySelector('#inventory'),document.querySelector('#pause')].filter(e=>e.getBoundingClientRect().width>0);
       const boxes=nodes.map(e=>{let r=e.getBoundingClientRect(); return {id:e.id,x:r.x,y:r.y,w:r.width,h:r.height}});
       const bad=boxes.filter(b=>b.w<44||b.h<44||b.x<0||b.y<0||b.x+b.w>innerWidth+1||b.y+b.h>innerHeight+1);
       const overlaps=[];for(let i=0;i<boxes.length;i++)for(let j=i+1;j<boxes.length;j++){let a=boxes[i],b=boxes[j];if(Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x)>1&&Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y)>1)overlaps.push([a.id,b.id])}
       return {bad,overlaps,boxes};
     }""")
     assert not geom['bad'] and not geom['overlaps'],(width,height,expanded,geom)
     if expanded:
      if width==844: page.screenshot(path=a.out/f'{a.engine}-mobile-actions-expanded.png')
      page.locator('#actionsExpand29').tap()
    if width==844: page.screenshot(path=a.out/f'{a.engine}-mobile-chip-base.png')
   page.set_viewport_size({'width':w,'height':h})
   page.locator('#craftBtn').tap()
   assert page.locator('#craft').is_visible()
   page.locator('#craftBtn').tap()
   assert not page.locator('#craft').is_visible()
   page.locator('#bagCount').tap()
   assert 'expanded' in (page.locator('#inventory').get_attribute('class') or '')
   page.locator('#bagCount').tap()
   print('PASS',a.engine,'four mobile landscape dimensions, collapsed/expanded buttons and crafting/inventory',flush=True)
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
  if mobile:
   b=page.locator('#joy').bounding_box();x=b['x']+b['width']/2;y=b['y']+b['height']/2
   page.mouse.move(x,y);page.mouse.down();page.mouse.move(x-b['width']*.31,y,steps=3)
   page.wait_for_timeout(220);page.mouse.up()
   page.locator('#dodge88').tap()
  else:page.keyboard.press('Shift')
  page.wait_for_function("__survival.roster().asset.last?.action==='dodge'",timeout=6000)
  page.wait_for_function("!__survival.combat().evading&&!document.querySelector('#switch').disabled",timeout=6000)
  print('PASS',a.engine,name,'real dodge animation',flush=True)
  assert page.locator('#switch').get_attribute('data-state29')=='peach'
  for _ in range(6):
   previous=page.evaluate("__survival.roster().form")
   if mobile:page.locator('#switch').tap()
   else:page.keyboard.press('r')
   try:
    page.wait_for_function("(old)=>__survival.roster().form!==old&&__survival.roster().asset.last?.form===__survival.roster().form",arg=previous,timeout=15000)
   except Exception:
    print("FORM_DIAGNOSTIC",page.evaluate("({roster:__survival.roster(),combat:__survival.combat(),dead:__survival.snapshot().dead,disabled:document.querySelector('#switch').disabled})"),errors,flush=True);raise
   assert page.locator('#switch').get_attribute('data-state29')=='peach'
   assert page.evaluate("__survival.roster().pending===null")
  for form in ['base','sun','rain','storm','dusk','chaos']:
   if page.evaluate("__survival.roster().form")!=form:
    page.evaluate("""(form)=>{const choices=__survival.roster().asset.forms.filter(f=>f!==__survival.roster().form),idx=choices.indexOf(form),original=Math.random;try{Math.random=()=> (idx+.5)/choices.length;document.querySelector('#switch').click()}finally{Math.random=original}}""",form)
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
  assert page.locator('#switch').get_attribute('data-state29')=='sun'
  if mobile:page.screenshot(path=a.out/f'{a.engine}-mobile-tut-sun.png')
  if mobile:page.locator('#switch').tap()
  else:page.keyboard.press('r')
  page.wait_for_function("document.querySelector('#switch').dataset.state29==='moon'",timeout=30000)
  if mobile:page.screenshot(path=a.out/f'{a.engine}-mobile-tut-moon.png')
  print('PASS',a.engine,name,'Tút current sun/moon; Chip peach across six randomized forms',flush=True)
  assert not errors,errors
  ctx.close();print('PASS',a.engine,name,'Tút → Chip, movement, six visual forms, capped atlas memory, reload and independent saves',flush=True)
  host=browser.new_context(viewport={'width':w,'height':h},is_mobile=mobile,has_touch=mobile)
  page=host.new_page();err=[];page.on('pageerror',lambda e:err.append(str(e)))
  page.goto(f'http://127.0.0.1:{server.server_port}/games/paradox/index.html')
  page.wait_for_function("typeof __integration8919==='function'",timeout=90000)
  page.get_by_role('button',name='Bắt đầu với Tút',exact=True).click()
  page.locator('#menu').click();page.locator('#survivalMode12').click()
  page.wait_for_function("__survivalHost12().ready",timeout=90000)
  def child():
   return page.locator('#survivalHost12 iframe').element_handle().content_frame()
  frame=child();frame.wait_for_function("window.__survival&&__survival.roster().id==='tut'&&__survival.metrics().steps>0",timeout=90000)
  frame.locator('#pause').click();frame.locator('#save').click()
  tut_raw=page.evaluate("localStorage.getItem('xi:game:paradox:survival')")
  frame.locator('#rosterSwap90').click()
  page.wait_for_function("__survivalHost12().ready&&__survivalHost12().session.endsWith('-chip')",timeout=90000)
  frame=child();frame.wait_for_function("window.__survival&&__survival.roster().id==='chip'&&__survival.roster().asset.drawn>0",timeout=90000)
  assert page.evaluate("localStorage.getItem('xi:game:paradox:survival')")==tut_raw
  assert page.evaluate("__survivalHost12().childCount===1&&!__survivalHost12().legacyRaf")
  page.screenshot(path=a.out/f'{a.engine}-{name}-integrated-chip.png')
  frame.locator('#pause').click();frame.locator('#save').click()
  chip_raw=page.evaluate("localStorage.getItem('xi:game:paradox:survival-chip')")
  assert json.loads(chip_raw)['characterId']=='chip'
  frame.locator('#rosterSwap90').click()
  page.wait_for_function("__survivalHost12().ready&&__survivalHost12().session.endsWith('-tut')",timeout=90000)
  frame=child();frame.wait_for_function("window.__survival&&__survival.roster().id==='tut'",timeout=90000)
  assert json.loads(page.evaluate("localStorage.getItem('xi:game:paradox:survival-chip')"))['seed']==json.loads(chip_raw)['seed']
  frame.locator('#pause').click();frame.locator('#exitMode').click()
  page.wait_for_function("!__survivalHost12().active",timeout=90000)
  assert not err,err
  host.close();print('PASS',a.engine,name,'integrated host Tút/Chip, independent managed worlds and safe exit',flush=True)
  audit=browser.new_context(viewport={'width':w,'height':h},is_mobile=mobile,has_touch=mobile)
  qa=audit.new_page();qerr=[];qa.on('pageerror',lambda e:qerr.append(str(e)))
  payload=(a.site/'PARADOX-S0.90-Chip-preview.html').read_text()
  fixture="window.__qaRender90=(kind,progress,face)=>{const canvas=document.createElement('canvas');canvas.width=144;canvas.height=144;const g=canvas.getContext('2d');const ok=ChipPreview90.draw(g,s.chipForm,{kind,progress,face},72,126);return {ok,last:ChipPreview90.status().last,rgba:g.getImageData(0,0,144,144).data.some((v,i)=>i%4===3&&v>0)}};"
  payload=payload.replace('window.__survival={roster:',fixture+'window.__survival={roster:',1)
  qa.route('**/PARADOX-S0.90-Chip-preview.html*',lambda route:route.fulfill(status=200,content_type='text/html; charset=utf-8',body=payload))
  qa.goto(url+'?character=chip')
  qa.wait_for_function("window.__survival&&__survival.roster().asset.drawn>0",timeout=90000)
  actions={'idle':'idle','walk':'walk','run':'run','settle':'stop','combatStrike':'attack','focusStrike':'skill','counterStrike':'counter','dodge':'dodge','hurt':'hurt','fall':'fall','down':'down','getUp':'getUp','tired':'exhausted','pickup':'gather','craft':'craft','eat':'eatPeach','sit':'rest','jump':'jump','airFall':'airFall','land':'land'}
  for form in ['base','sun','rain','storm','dusk','chaos']:
   if qa.evaluate("__survival.roster().form")!=form:
    qa.evaluate("""(form)=>{const choices=__survival.roster().asset.forms.filter(f=>f!==__survival.roster().form),idx=choices.indexOf(form),original=Math.random;try{Math.random=()=> (idx+.5)/choices.length;document.querySelector('#switch').click()}finally{Math.random=original}}""",form)
   qa.wait_for_function("(f)=>__survival.roster().form===f&&__survival.roster().asset.last?.form===f",arg=form,timeout=15000)
   for kind,expected in actions.items():
    for face in ['E','W']:
     result=qa.evaluate("([kind,face])=>__qaRender90(kind,.35,face)",[kind,face])
     assert result['ok'] and result['rgba'] and result['last']['action']==expected,(form,kind,face,result)
  assert not qerr,qerr
  audit.close();print('PASS',a.engine,name,'120 form/action combinations, rendered on both facings without blank frames',flush=True)

 browser.close()
server.shutdown()
