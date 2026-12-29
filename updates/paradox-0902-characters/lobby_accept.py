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
   # Satchel and batch crafting: use valid saved resources and the real UI.
   fixture=p.evaluate('__survival.snapshot()')
   fixture.update(t=60,hp=70,food=65,san=80,startSeason99=0,bagUpgrade100=0,seed=240901,inv={'grass':30,'rope':2,'board':2,'twig':20,'berry':5,'axe':1},stations=[{'x':2048,'y':2020}],x=2048,y=2048,equip=None,armor=None,clothing=None)
   fixture['endgame']=dict(year=0,day=0,seconds=0,settled=False,mask=0,years=0,claimed=0)
   fixture['tools']={k:[] for k in fixture['tools']};fixture['tools']['axe']=[12]
   fixture['freshness']={k:[] for k in fixture['freshness']};fixture['freshness']['berry']=[300,320,340,360,380]
   p.evaluate("([key,v])=>localStorage.setItem(key,JSON.stringify(v))",[key,fixture])
   p.reload();p.wait_for_function("window.__survival&&__survival.lobby98().open")
   assert p.evaluate('__survival.inventory().capacity')==16
   p.locator('#lobbyPlay98').click();p.wait_for_function("__survival.metrics().steps>0")
   p.locator('#bagCount').click();expect(p.locator('#bagPanel100')).to_be_visible()
   assert p.evaluate('__survival.workbench100().capacity')==16
   p.locator('#bagQuick100').click()
   assert p.locator('#inventory').evaluate("e=>e.classList.contains('expanded')")
   p.locator('#bagQuick100').click()
   assert not p.locator('#inventory').evaluate("e=>e.classList.contains('expanded')")
   p.locator('#bagFilter100').select_option('food')
   assert p.locator('#bagGrid100 [data-bag100]').count()==1
   p.locator('#bagGrid100 [data-bag100=berry]').click()
   expect(p.locator('#bagStats100')).to_contain_text('Còn')
   p.locator('#bagFilter100').select_option('gear')
   p.locator('#bagGrid100 [data-bag100=axe]').click()
   assert p.evaluate('__survival.snapshot().equip') is None
   p.locator('#bagUse100').click()
   assert p.evaluate('__survival.snapshot().equip')=='axe'
   p.screenshot(path=str(out/f'{args.engine}-{mode}-satchel.png'))
   p.locator('#bagUpgrade100').click();expect(p.locator('#bagSpace100')).to_contain_text('/24')
   p.wait_for_function('__survival.snapshot().bagUpgrade100===1')
   assert p.evaluate('__survival.snapshot().inv.grass')==24
   assert p.evaluate('__survival.snapshot().inv.rope')==0
   assert p.evaluate('__survival.snapshot().inv.board')==0
   p.locator('#bagFilter100').select_option('all')
   p.locator('#bagGrid100 [data-bag100=berry]').click();p.locator('#bagDropStack100').click()
   assert p.evaluate('__survival.snapshot().inv.berry')==0
   assert p.evaluate("__survival.snapshot().drops.find(d=>d.k==='berry').exp")==fixture['freshness']['berry']
   p.locator('#bagClose100').click();p.locator('#gather').click()
   assert p.evaluate('__survival.snapshot().inv.berry')==5
   assert p.evaluate('__survival.snapshot().freshness.berry')==fixture['freshness']['berry']
   p.locator('#bagCount').click();p.locator('#bagGrid100 [data-bag100=twig]').click()
   p.locator('#bagRecipes100').click();expect(p.locator('#craft')).to_be_visible()
   expect(p.locator('#craftMat100')).to_contain_text('Cành')
   expect(p.locator('[data-recipe=torch]')).to_be_visible()
   expect(p.locator('[data-recipe=coat]')).to_be_hidden()
   p.locator('#craftMat100').click();p.locator('#craftSearch100').fill('duoc')
   expect(p.locator('[data-recipe=torch]')).to_be_visible()
   expect(p.locator('[data-recipe=coat]')).to_be_hidden()
   p.locator('[data-pin100=torch]').click()
   p.locator('#craftPins100').click();expect(p.locator('[data-recipe=torch]')).to_be_visible()
   p.locator('[data-inspect95=torch]').click()
   p.locator('[data-batchqty100=torch]').select_option('3')
   p.screenshot(path=str(out/f'{args.engine}-{mode}-workbench.png'))
   p.locator('[data-batch100=torch]').click()
   assert p.evaluate('__survival.snapshot().inv.torch')==3
   assert p.evaluate('__survival.snapshot().inv.grass')==18
   assert p.evaluate('__survival.snapshot().inv.twig')==14
   p.locator('#craftClose95').click();p.locator('#pause').click()
   # The upgrade and favorites persist; no other character's save is changed.
   assert json.loads(p.evaluate(f'localStorage.getItem({json.dumps(key)})'))['bagUpgrade100']==1
   p.reload();p.wait_for_function("window.__survival&&__survival.lobby98().open")
   assert p.evaluate('__survival.workbench100().capacity')==24
   assert p.evaluate('__survival.workbench100().pins')==['torch']
   # Garden: genuine saved plot, explicit seeds, soil care, rotation and harvest.
   garden=p.evaluate('__survival.snapshot()')
   garden.update(t=60,hp=85,food=85,san=85,x=2048,y=2048,startSeason99=2,inv={'seed':2,'berryseed':2,'herbseed':2,'water':2,'compost':2,'herb':2},buildSeq=1,buildings=[dict(id=1,k='plot',x=2112,y=2048,hp=80,planted=False,growth=0,moisture=20,nutrients=20,pest=40,lastCrop='crop',repeatCrop=2)],equip=None,armor=None,clothing=None)
   garden['tools']={k:[] for k in garden['tools']};garden['freshness']={k:[] for k in garden['freshness']}
   if 'herb' in garden['freshness']:garden['freshness']['herb']=[600,600]
   garden['endgame']=dict(year=0,day=0,seconds=0,settled=False,mask=0,years=0,claimed=0)
   p.evaluate("([key,v])=>localStorage.setItem(key,JSON.stringify(v))",[key,garden])
   p.reload();p.wait_for_function("window.__survival&&__survival.lobby98().open")
   assert p.evaluate('__survival.snapshot().buildings[0].k')=='plot'
   p.locator('#lobbyPlay98').click();p.wait_for_function("__survival.metrics().steps>0")
   expect(p.locator('#plotJournal101')).to_be_visible();p.locator('#plotJournal101').click()
   expect(p.locator('#plotPanel101')).to_be_visible()
   expect(p.locator('[data-plot-action=berryseed] small')).to_contain_text('Hợp mùa')
   p.screenshot(path=str(out/f'{args.engine}-{mode}-garden-empty.png'))
   p.locator('[data-plot-action=water]').click()
   assert p.evaluate('__survival.snapshot().inv.water')==1
   assert p.evaluate('__survival.snapshot().buildings[0].moisture')>=74
   p.locator('[data-plot-action=compost]').click()
   assert p.evaluate('__survival.snapshot().inv.compost')==1
   p.locator('[data-plot-action=berryseed]').click()
   plot=p.evaluate('__survival.snapshot().buildings[0]')
   assert plot['planted'] and plot['cropKind']=='berry' and plot['pest']<16
   assert p.evaluate('__survival.snapshot().inv.berryseed')==1
   expect(p.locator('[data-plot-action=seed]')).to_be_disabled()
   p.screenshot(path=str(out/f'{args.engine}-{mode}-garden-growing.png'))
   p.keyboard.press('Escape');expect(p.locator('#plotPanel101')).to_be_hidden()
   p.locator('#pause').click()
   mature=p.evaluate('__survival.snapshot()');mature['buildings'][0].update(growth=100,moisture=70,nutrients=80,pest=10)
   p.evaluate("([key,v])=>localStorage.setItem(key,JSON.stringify(v))",[key,mature])
   p.reload();p.wait_for_function("window.__survival&&__survival.lobby98().open");p.locator('#lobbyPlay98').click()
   p.locator('#plotJournal101').click();p.screenshot(path=str(out/f'{args.engine}-{mode}-garden-harvest.png'))
   p.locator('[data-plot-action=harvest]').click()
   assert p.evaluate('__survival.snapshot().inv.berry')==3
   assert p.evaluate('__survival.snapshot().inv.berryseed')==2
   assert p.evaluate('__survival.snapshot().buildings[0].lastCrop')=='berry'
   assert not p.evaluate('__survival.snapshot().buildings[0].planted')
   expect(p.locator('[data-plot-action=harvest]')).to_be_disabled()
   p.locator('#plotClose101').click();p.locator('#pause').click()
   p.reload();p.wait_for_function("window.__survival&&__survival.lobby98().open")
   assert p.evaluate('__survival.snapshot().inv.berry')==3
   assert p.evaluate('__survival.snapshot().buildings[0].lastCrop')=='berry'
   assert not errors,errors
   print(f'PASS {args.engine} {mode}: lobby zero simulation, three branches, prerequisites, save, effects, character separation, gameplay return')
   ctx.close()
  browser.close()
finally:
 server.shutdown()
