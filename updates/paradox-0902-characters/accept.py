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
   tut_seed=p.evaluate('__survival.snapshot()');tut_key=p.evaluate('__survival.roster().saveKey')
   hold(p,'ArrowRight',450);wait(p,"__survival.character92().scholar.drawn>0")
   snap(p,mode+'-scholar')
   # All recipes have real art and explanations. Inspecting a locked/ready
   # recipe never spends anything; only the separate craft button may do so.
   expect(p.locator('#actions #attack')).to_have_attribute('data-caption95','Đánh')
   assert p.evaluate("()=>{let a=document.querySelector('#gather'),b=document.querySelector('#useItem');return (a.dataset.uiArt95==='gather'||a.dataset.uiArt95.startsWith('item:'))&&(b.dataset.uiArt95==='use'||b.dataset.uiArt95.startsWith('item:'))&&getComputedStyle(a,'::before').backgroundImage.includes('data:image/png;base64,')&&getComputedStyle(b,'::before').backgroundImage.includes('data:image/png;base64,')&&getComputedStyle(a,'::before').backgroundImage!==getComputedStyle(b,'::before').backgroundImage}")
   assert p.locator('#top .stat[data-label95]').count()==3
   assert p.locator('#craftList95 [data-recipe]').count()==0
   p.locator('#craftBtn').click();expect(p.locator('#craft')).to_be_visible()
   assert p.locator('#craftList95 [data-recipe]').count()==68
   assert p.locator('#craftList95 .recipeArt95 img').count()==68
   assert p.locator('#craftList95 .recipeText95 small').count()==68
   snap(p,mode+'-craft-catalog')
   inv=p.evaluate('__survival.snapshot().inv')
   p.locator('[data-inspect95="torch"]').click()
   row=p.locator('.recipe95').filter(has=p.locator('[data-inspect95="torch"]'))
   expect(row.locator('.recipeDetail95')).to_contain_text('45 giây')
   assert row.locator('.material95').count()==2
   assert p.evaluate('__survival.snapshot().inv')==inv
   snap(p,mode+'-craft-detail')
   p.locator('#recipeFilter').select_option('endtech')
   assert p.locator('.recipe95:visible').count()==2
   p.locator('[data-inspect95="glyphSpear"]').click()
   expect(p.locator('[data-recipe="glyphSpear"]')).to_be_disabled()
   expect(p.locator('.recipe95').filter(has=p.locator('[data-inspect95="glyphSpear"]')).locator('.recipeDetail95')).to_contain_text('Mạch Cổ')
   assert p.evaluate('__survival.snapshot().inv')==inv
   p.locator('#recipeFilter').select_option('all')
   p.locator('#craftReady95').click()
   assert p.evaluate("()=>[...document.querySelectorAll('.recipe95:not([hidden])')].every(e=>e.dataset.ready95==='true')")
   p.locator('#craftReady95').click()
   p.locator('#craftClose95').click();expect(p.locator('#craft')).to_be_hidden()
   # Contextual information must never trigger the held action.
   skill=p.locator('#combatSkill88')
   before=p.evaluate('__survival.snapshot().combatSkillUntil')
   skill.dispatch_event('pointerdown',{'pointerType':'touch','pointerId':7,'isPrimary':True,'clientX':1,'clientY':1})
   expect(p.locator('#actionHelp95')).to_be_visible(timeout=4000)
   expect(p.locator('#helpTitle95')).to_contain_text('Phân tích')
   skill.dispatch_event('pointerup',{'pointerType':'touch','pointerId':7,'isPrimary':True})
   skill.dispatch_event('click')
   assert p.evaluate('__survival.snapshot().combatSkillUntil')==before
   snap(p,mode+'-skill-help')
   p.locator('#helpClose95').click()
   if touch:
    p.set_viewport_size({'width':568,'height':320})
    p.locator('#craftBtn').click()
    rect=p.evaluate("()=>{const r=document.querySelector('#craft').getBoundingClientRect();return {x:r.x,y:r.y,right:r.right,bottom:r.bottom,height:r.height,w:innerWidth,h:innerHeight,maxHeight:getComputedStyle(document.querySelector('#craft')).maxHeight}}")
    assert rect["x"]>=0 and rect["y"]>=0 and rect["right"]<=rect["w"] and rect["bottom"]<=rect["h"] and rect["height"]>=180,rect
    snap(p,mode+'-compact-craft')
    p.locator('#craftClose95').click()
    p.set_viewport_size({'width':w,'height':h})

   # The day/night renderer is continuous across both dusk and midnight.
   curve=p.evaluate("""()=>{const a=Array.from({length:7201},(_,i)=>__survival.lighting93(i/30));return {maxDelta:Math.max(...a.slice(1).map((v,i)=>Math.abs(v.night-a[i].night))),mid:a[0],end:a.at(-1),day:__survival.lighting93(100),night:__survival.lighting93(210),dusk:__survival.lighting93(150)}}""")
   assert curve['maxDelta']<.002 and abs(curve['mid']['night']-curve['end']['night'])<1e-8,curve
   assert curve['day']['night']==0 and curve['night']['night']==1 and abs(curve['night']['maskAlpha']-224/255)<1e-8,curve
   assert 0<curve['dusk']['night']<1,curve

   stats=p.evaluate('__survival.character92()');assert stats['profile']['speed']==112
   p.keyboard.press('k');wait(p,"__survival.character92().talentRemaining>0&&(__survival.metrics().talentCasts92||0)>0")
   assert p.evaluate('__survival.snapshot().talentGuard92>__survival.snapshot().t')
   snap(p,mode+'-ward')
   # Touch and desktop both retain the 44px acceptance gate, including K.
   p.locator('#actionsExpand29').click()
   boxes=p.evaluate("""()=>[...document.querySelectorAll('#actions button')].map(b=>{const r=b.getBoundingClientRect();return {id:b.id,x:r.x,y:r.y,w:r.width,h:r.height,right:r.right,bottom:r.bottom}})""")
   assert len(boxes)==12 and all(b['w']>=44 and b['h']>=44 and b['x']>=0 and b['y']>=0 and b['right']<=w+1 and b['bottom']<=h+1 for b in boxes),boxes
   talent=next(b for b in boxes if b['id']=='talent92')
   assert all(b['id']=='talent92' or min(b['right'],talent['right'])<=max(b['x'],talent['x'])+1 or min(b['bottom'],talent['bottom'])<=max(b['y'],talent['y'])+1 for b in boxes),boxes
   snap(p,mode+'-expanded')
   p.locator('#actionsExpand29').click()
   assert not p.locator('#talent92').is_visible()
   p.locator('#pause').click();p.locator('#guideOpen91').click();p.locator('#guideTabs91 [data-guide=combat]').click()
   expect(p.locator('#liveSkills94')).to_contain_text('Ấn hộ tri thức')
   assert p.locator('#liveSkills94 .skillrow94').count()==4
   snap(p,mode+'-live-skills')

   p.goto(url+'?character=chip');wait(p,"window.__survival&&__survival.roster().id==='chip'&&__survival.roster().asset.drawn>0")
   seed=p.evaluate('__survival.snapshot()');base=p.evaluate('__survival.character92()');key=p.evaluate('__survival.roster().saveKey')
   ctx.close()
   for form in ('base','sun','rain','storm','dusk','chaos'):
    seed.update(chipForm=form,cooldown=0,talentUntil92=0,talentGuard92=0,talentRush92=0)
    ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1)
    ctx.add_init_script("localStorage.setItem("+json.dumps(key)+","+json.dumps(json.dumps(seed))+")")
    p=ctx.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(90000)
    p.goto(url+'?character=chip');wait(p,f"window.__survival&&__survival.roster().form==='{form}'&&__survival.roster().asset.last?.form==='{form}'")
    wait(p,f"document.querySelector('#combatSkill88').dataset.art94==='{form}'")
    assert p.evaluate("getComputedStyle(document.querySelector('#combatSkill88'),'::before').backgroundImage.includes('data:image/svg+xml')")
    if form!='base':
     stats=p.evaluate('__survival.character92()');assert stats['skill']['name']!=base['skill']['name']
     wait(p,"__survival.roster().asset.last.bodyHeight>0")
     assert abs(p.evaluate("__survival.roster().asset.last.bodyHeight")-94.5*.57)<.1
     for keymove in ['ArrowRight','ArrowLeft']:
      p.keyboard.down(keymove);p.wait_for_timeout(200);snap(p,mode+'-'+form+'-'+keymove);p.keyboard.up(keymove)
     assert p.evaluate('__survival.roster().asset.resident<=2')
    else:snap(p,mode+'-base')
    ctx.close()
   # Real canvas captures with the same seed, position and character.
   for label,time in [('daylight',100),('dusk',150),('night',210),('dawn',239)]:
    fixture=dict(seed,chipForm='base',t=time,torch=0,talentUntil92=0,talentGuard92=0,talentRush92=0)
    ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1)
    ctx.add_init_script("localStorage.setItem("+json.dumps(key)+","+json.dumps(json.dumps(fixture))+")")
    p=ctx.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(90000)
    p.goto(url+'?character=chip');wait(p,"window.__survival&&__survival.roster().asset.drawn>0")
    assert time<=p.evaluate('__survival.snapshot().t')<time+10
    snap(p,mode+'-lighting-'+label)
    if label=='dusk':
     expect(p.locator('#hudPhase90')).to_have_attribute('data-risk94','warn')
     p.locator('#worldDetail90 summary').click()
     expect(p.locator('#survivalAlert94')).to_contain_text('chuẩn bị đuốc')
     snap(p,mode+'-dusk-warning')

    ctx.close()
   # Actual new crafting, equipment, rest animation and recovery. Use a
   # deterministic, valid save with resources rather than manipulating the game.
   player='tut' if touch else 'chip'
   fixture=dict(tut_seed if touch else seed,seed=1,t=60,bodyTemp=32,wet=0,hp=60,san=55,food=92,restUntil=0,torch=14,inv={'grass':12,'twig':4,'rope':2,'board':1},stations=[{'x':2048,'y':2020}],x=2048,y=2048,equip=None,armor=None,clothing=None,known=[],talentUntil92=0,talentGuard92=0,talentRush92=0)
   if not touch: fixture['chipForm']='base'
   save_key=tut_key if touch else key
   ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1)
   ctx.add_init_script("localStorage.setItem("+json.dumps(save_key)+","+json.dumps(json.dumps(fixture))+")")
   p=ctx.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(90000)
   p.goto(url+('' if touch else '?character=chip'));wait(p,"window.__survival&&__survival.metrics().steps>0")
   assert p.evaluate('__survival.snapshot().seed')==1
   assert p.evaluate('__survival.expedition96().recipeCount')==68
   assert p.evaluate('__survival.expedition96().blocked')==''
   # Torch countdown must not recreate or detach an existing inventory slot.
   wait(p,"!!document.querySelector('#inventory [data-item=grass]')")
   p.evaluate("window.__qaSlot97=document.querySelector('#inventory [data-item=grass]')")
   oldticks=p.evaluate("__survival.metrics().inventoryTorchTicks97||0")
   wait(p,f"(__survival.metrics().inventoryTorchTicks97||0)>{oldticks}")
   assert p.evaluate("window.__qaSlot97===document.querySelector('#inventory [data-item=grass]')")
   assert p.evaluate("__survival.metrics().inventoryLiveSlots97") == 4
   p.locator('#craftBtn').click()
   for item in ('travelMat','trailCloak'):
    button=p.locator('[data-recipe="'+item+'"]')
    expect(button).to_be_enabled()
    row=p.locator('.recipe95').filter(has=p.locator('[data-inspect95="'+item+'"]'))
    row.scroll_into_view_if_needed()
    img=row.locator('.recipeArt95 img')
    assert img.evaluate("async i=>{await i.decode();return i.naturalWidth===112&&i.src.startsWith('data:image/png;base64,')}")
    p.locator('[data-inspect95="'+item+'"]').click()
    snap(p,mode+'-expedition-'+item)
    button.click();wait(p,"__survival.snapshot().inv."+item+"===1")
   p.locator('#craftClose95').click()
   # Original crafting auto-equips; a real inventory click toggles it off.
   assert p.locator('#inventory [data-item="trailCloak"]').evaluate("e=>e.classList.contains('equipped')")
   assert p.evaluate('__survival.snapshot().clothing')=='trailCloak'
   p.locator('#inventory [data-item="trailCloak"]').click()
   wait(p,"__survival.snapshot().clothing===null")
   p.locator('#inventory [data-item="trailCloak"]').click()
   wait(p,"__survival.snapshot().clothing==='trailCloak'")
   assert p.evaluate('__survival.snapshot().tools.trailCloak[0]')==70
   assert p.evaluate('__survival.expedition96().cloak')=={'warm':7,'dry':.5}
   p.locator('#inventory [data-item="travelMat"]').click()
   expect(p.locator('#useItem')).to_have_attribute('data-caption95','Nghỉ')
   before=p.evaluate('__survival.snapshot()')
   p.locator('#useItem').click();wait(p,"__survival.expedition96().resting")
   assert p.evaluate('__survival.snapshot().inv.travelMat')==0
   assert p.evaluate('__survival.snapshot().food')<=before['food']-10
   p.wait_for_timeout(600);snap(p,mode+'-expedition-rest')
   wait(p,"(__survival.metrics().fieldRestComplete96||0)===1")
   after=p.evaluate('__survival.snapshot()')
   assert after['hp']>=before['hp']+7.9 and after['san']>=before['san']+11.9,(before['hp'],after['hp'],before['san'],after['san'])
   assert 0<after['restUntil']-after['t']<90
   assert p.evaluate('__survival.expedition96().trail.resident')<=12
   ctx.close()
   # In darkness without light the item cannot be consumed.
   fixture.update(t=210,torch=0,inv={'travelMat':1},stations=[],restUntil=0)
   ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1)
   ctx.add_init_script("localStorage.setItem("+json.dumps(save_key)+","+json.dumps(json.dumps(fixture))+")")
   p=ctx.new_page();p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(90000)
   p.goto(url+('' if touch else '?character=chip'));wait(p,"window.__survival&&__survival.metrics().steps>0")
   assert 'nguồn sáng' in p.evaluate('__survival.expedition96().blocked') or 'đuốc' in p.evaluate('__survival.expedition96().blocked')
   p.locator('#inventory [data-item="travelMat"]').click();p.locator('#useItem').click()
   assert p.evaluate('__survival.snapshot().inv.travelMat')==1 and not p.evaluate('__survival.expedition96().resting')
   ctx.close()
   assert not errors,errors
   print('PASS',args.engine,mode,'scholar overlay, ward, six Chip forms, expedition crafting/rest and darkness gate')
  browser.close()
finally:server.shutdown()
