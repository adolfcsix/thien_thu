"""Actual F1.34 site: eight titles, independent downloads and offline return."""
import argparse,functools,http.server,threading,tempfile,shutil,json,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--engine',required=True,choices=['chromium','webkit']);p.add_argument('--site',type=Path,required=True);a=p.parse_args()
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def end_headers(self):self.send_header('Cache-Control','no-store');super().end_headers()
def rpc(page,kind,gid=None):
 return page.evaluate("""([type,id])=>new Promise((resolve,reject)=>{let c=new MessageChannel(),t=setTimeout(()=>reject(Error('worker timeout')),90000);c.port1.onmessage=e=>{clearTimeout(t);c.port1.close();resolve(e.data)};navigator.serviceWorker.controller.postMessage({type,id},[c.port2])})""",[kind,gid])
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);shutil.copytree(a.site,root/'thien_thu')
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=tmp));threading.Thread(target=server.serve_forever,daemon=True).start()
 url=f'http://127.0.0.1:{server.server_port}/thien_thu/'
 try:
  with sync_playwright() as pw:
   b=getattr(pw,a.engine).launch()
   ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce')
   ctx.set_default_timeout(90000);errors=[]
   ctx.on('page',lambda pg:pg.on('pageerror',lambda e:errors.append(str(e))))
   # Fresh install: keep the original foreground client alive. Closing it
   # during claim can leave a replacement WebKit tab uncontrolled. Poll actual
   # VERSION replies, not a cached lifecycle-state snapshot.
   expected_hash=hashlib.sha256((a.site/'index.html').read_bytes()).hexdigest()
   expected_worker={'version':'1.35.1','scope':url,'shell':'xi:'+url+':shell:1.35.1:learn-0161-theme3:paradox-038-lobby3'}
   page=ctx.new_page();page.on('dialog',lambda d:d.accept());page.bring_to_front()
   response=page.goto(url+'index.html?xi-release=1.35.1',wait_until='domcontentloaded')
   assert response and response.ok
   assert hashlib.sha256(response.body()).hexdigest()==expected_hash,('online shell',page.title())
   import time
   deadline=time.monotonic()+120
   next_navigation=time.monotonic()+5
   last=None
   while time.monotonic()<deadline:
    last=page.evaluate('''async()=>{const r=await navigator.serviceWorker.getRegistration();const c=navigator.serviceWorker.controller;return {active:r?.active?.state,installing:r?.installing?.state,waiting:r?.waiting?.state,controller:c?.scriptURL,controllerState:c?.state}}''')
    if last.get('controller'):
     reply=page.evaluate('''()=>{const w=navigator.serviceWorker.controller;if(!w)return null;return new Promise(resolve=>{const c=new MessageChannel(),t=setTimeout(()=>{c.port1.close();resolve(null)},5000);c.port1.onmessage=e=>{clearTimeout(t);c.port1.close();resolve(e.data?.ok?e.data.value:null)};w.postMessage({type:'VERSION'},[c.port2])})}''')
     if reply==expected_worker:break
    if last.get('active')=='activated' and not last.get('installing') and not last.get('waiting') and time.monotonic()>=next_navigation:
     # Real navigation, no unregister, skipWaiting, cache injection or offline bypass.
     response=page.goto(url+'index.html?xi-release=1.35.1',wait_until='domcontentloaded')
     assert response and response.ok
     assert hashlib.sha256(response.body()).hexdigest()==expected_hash
     next_navigation=time.monotonic()+10
    page.wait_for_timeout(500)
   else:
    print('WORKER DIAGNOSTICS',last,page.evaluate('async()=>await caches.keys()'),errors,flush=True)
    raise AssertionError('Fresh client did not acquire exact release worker')
   print('PASS foreground fresh installation and exact controlling worker',flush=True)
   ctx.set_offline(True)
   try:
    response=page.goto(url,wait_until='domcontentloaded')
    assert response and response.ok and response.header_value('x-xi-shell-version')=='1.35.1',('offline shell',response.all_headers() if response else None)
    assert hashlib.sha256(response.body()).hexdigest()==expected_hash
    assert rpc(page,'VERSION')['value']==expected_worker
    page.wait_for_function("globalThis.XI_CATALOG?.HUB_VERSION==='1.35.1'")
   finally:
    ctx.set_offline(False)
   page.locator('#intro').wait_for(state='hidden')
   page.locator('#discover h2').wait_for()
   assert page.evaluate('XI_CATALOG.HUB_VERSION')=='1.35.1'
   ids=['legacy','cubiq','block-nova','feather-fury','ky-vien','garden-through-time','huyen-anh','traffic-loop','xivora-world']
   assert page.evaluate('XI_CATALOG.released.map(g=>g.id)')==ids
   assert page.evaluate("XI_CATALOG.games.length===9&&XI_CATALOG.games.every(g=>g.status==='released')")
   assert page.evaluate("XI_CATALOG.getGame('huyen-anh').title==='SHADOW BLADE'")
   assert page.locator('#planned').count()==0
   assert page.get_by_text('Đang phát triển',exact=True).count()==0
   assert page.get_by_text('Chưa phát hành',exact=True).count()==0
   page.wait_for_function("document.querySelectorAll('#featured article').length===10")
   assert page.locator('#featured article[data-game-id="huyen-anh"]').get_by_text('SHADOW BLADE',exact=True).count()==1
   print('PASS public catalog: Shadow Blade, no planned section and nine released titles',flush=True)
   # Local cover assets are versioned shell resources and remain readable offline.
   ctx.set_offline(True)
   try:
    for gid in ids:
     cover='assets/xivora-world-cover.jpg' if gid=='xivora-world' else 'assets/'+gid+'-cover.webp'
     dims=[1536,1024] if gid=='xivora-world' else [960,540]
     # The lobby refreshes cards asynchronously; poll the current live node
     # rather than scrolling a stale ElementHandle. Keep image and offline hash gates.
     page.wait_for_function('''([gid,cover,dims])=>{const el=document.querySelector('#featured article[data-game-id="'+gid+'"] img.cover-art');return el?.getAttribute('src')===cover&&el.complete&&el.naturalWidth===dims[0]&&el.naturalHeight===dims[1]&&el.getBoundingClientRect().width>0}''',arg=[gid,cover,dims],timeout=30000)
     actual=page.evaluate('''async p=>{const r=await fetch(p);if(!r.ok)throw Error('cover '+r.status);return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await r.arrayBuffer())),x=>x.toString(16).padStart(2,'0')).join('')}''',cover)
     assert actual==hashlib.sha256((a.site/cover).read_bytes()).hexdigest(),gid
   finally:ctx.set_offline(False)
   print('PASS nine versioned offline cover artworks',flush=True)
   for gid in ids: assert rpc(page,'INSTALL',gid)['ok'],gid
   state=rpc(page,'DETAILS')['value'];assert all(state[g]['ready'] for g in ids)
   assert state['feather-fury']['installedVersion']=='16.2'
   assert state['ky-vien']['installedVersion']=='1.0' and state['garden-through-time']['installedVersion']=='1.0.1' and state['huyen-anh']['installedVersion']=='0.265.16'
   page.evaluate("""()=>{localStorage.setItem('ky-vien-theme','light');localStorage.setItem('garden-audio-v1',JSON.stringify({music:0,effects:0,muted:true}))}""")
   ctx.set_offline(True)
   for gid in ('ky-vien','garden-through-time'):
    page.goto(url+'games/'+gid+'/index.html');page.locator('#xi-return').wait_for()
    if gid=='ky-vien':page.locator('#board').wait_for()
    else:page.locator('#continueAdventure').wait_for()
    assert page.locator('meta[name=viewport]').get_attribute('content').find('user-scalable=no')>=0
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),gid
    if gid=='ky-vien':
     assert page.evaluate("localStorage.getItem('xi:game:ky-vien:ky-vien-theme')")=='light'
     page.locator('#themeToggle').click()
    else:
     assert page.evaluate("!!localStorage.getItem('xi:game:garden-through-time:garden-audio-v1')")
     page.locator('#settingsToggle').click();page.locator('#settingsPanel').wait_for()
     page.locator('#settingsToggle').click();page.locator('#settingsPanel').wait_for(state='hidden')
     page.locator('#continueAdventure').click()
     page.locator('#levels button[aria-current=step]').click()
     page.locator('#prepare').wait_for()
     page.locator('#autoDeck').click()
     assert page.locator('#fight').is_enabled()
     page.locator('#fight').click()
     page.locator('#board').wait_for()
     assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),gid
    page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   assert page.evaluate("localStorage.getItem('ky-vien-theme')")=='light'
   assert page.evaluate("!!localStorage.getItem('xi:game:ky-vien:ky-vien-v1')")
   assert rpc(page,'DETAILS')['value']==state
   assert rpc(page,'REMOVE','garden-through-time')['ok']
   removed=rpc(page,'DETAILS')['value'];assert not removed['garden-through-time']['ready'] and all(removed[g]==state[g] for g in ids if g!='garden-through-time')
   assert not rpc(page,'INSTALL','garden-through-time')['ok']
   ctx.set_offline(False);assert rpc(page,'INSTALL','garden-through-time')['ok']
   assert all(rpc(page,'DETAILS')['value'][g]['ready'] for g in ids)
   # Every public detail panel exposes useful game-specific instructions offline.
   page.get_by_role('button',name='Khám phá',exact=True).click()
   ctx.set_offline(True)
   for gid in ids:
    page.locator(f'#featured article[data-game-id="{gid}"]').get_by_role('button',name='Chi tiết',exact=True).click()
    d=page.locator('#gameDetail');assert d.is_visible()
    assert page.locator('#gameDetailGuide .game-guide-section').count()==4
    assert page.locator('#gameDetailGuide h3').all_inner_texts()[0]=='Mục tiêu'
    assert page.locator('#gameDetailGuide h3').all_inner_texts()[1]=='Điều khiển'
    assert all(term not in d.inner_text().lower() for term in ['sandbox','hack','mã pin','đậu vô hạn','tùy chọn riêng'])
    for width,height in [(280,650),(844,320),(390,844),(1024,768)]:
     page.set_viewport_size({'width':width,'height':height});box=d.bounding_box()
     assert box['x']>=0 and box['y']>=0 and box['x']+box['width']<=width+1 and box['y']+box['height']<=height+1,(gid,width,height,box)
     assert d.evaluate('e=>e.scrollWidth<=e.clientWidth+1')
    page.locator('#gameDetailClose').click();d.wait_for(state='hidden')
   page.set_viewport_size({'width':390,'height':844});ctx.set_offline(False)
   print('PASS nine public manuals, no private terminology, offline and responsive dialogs',flush=True)
   assert page.locator('#gardenSandbox').count()==0 and page.locator('#xiSettingsAccess').count()==0
   def unlock_garden():
    page.locator('#settingsToggle').click()
    assert page.locator('#gardenSandbox').is_hidden()
    page.locator('#xiSettingsAccess').click()
    # Existing private PIN is supplied only to the fixture, never public manuals.
    page.locator('#xiSettingsPin').fill('000000');page.locator('#xiSettingsGate button[type=submit]').click()
    page.locator('#xiSettingsMessage').get_by_text('Mã không đúng hoặc không thể xác thực.',exact=True).wait_for()
    assert page.locator('#gardenSandbox').is_hidden()
    page.locator('#xiSettingsPin').fill('040804');page.locator('#xiSettingsGate button[type=submit]').click()
    page.locator('#gardenSandbox').wait_for()
   # Launch the game and unlock the private settings in-game, even offline.
   ns='xi:game:garden-through-time:'
   normal_key=ns+'garden-time-v1';sandbox_key=ns+'sandbox-progress-v1'
   normal_save=json.dumps({'intl':0,'china':0,'economy':{'intl':{'coins':123,'plants':{}},'china':{'coins':456,'plants':{}}}},separators=(',',':'))
   page.evaluate('([k,v])=>localStorage.setItem(k,v)',[normal_key,normal_save])
   ctx.set_offline(True)
   page.goto(url+'games/garden-through-time/index.html');page.locator('#continueAdventure').wait_for()
   unlock_garden()
   assert page.locator('[data-garden-option]').count()==9
   page.locator('#gardenSandboxLaunch').click()
   page.wait_for_url('**/games/garden-through-time/index.html?sandbox=1')
   page.locator('#xi-sandbox-label').wait_for()
   assert page.evaluate('''()=>Object.keys(WORLDS).every(c=>save.completed[c]===stageMax(c)+1&&save.hard.completed[c]===stageMax(c)+1&&save.hell.completed[c]===stageMax(c)+1&&economy[c].coins>=10000000&&Object.keys(PLANTS).every(id=>plantRank(economy[c],id)===UPGRADE_RULES[c].max&&economy[c].plants[id].packets>=10000)&&Object.keys(SHOP_ITEMS).every(id=>shop[c].items[id]===99))''')
   assert page.evaluate("masteryRank(economy.intl,'pea')===MASTERY_MAX")
   assert page.evaluate("Object.keys(PLANTS).length===173&&stageMax('intl')+1===135&&stageMax('china')+1===175")
   assert page.evaluate("!saveBlocked&&!saveConflict")
   assert page.evaluate("Object.keys(WORLDS).every(c=>new Game(c,0).pool.length===Object.keys(PLANTS).length)")
   assert page.evaluate("Object.keys(WORLDS).every(c=>almanac(c,{intl:0,china:0}).plants.every(p=>p.unlocked&&p.available)&&Object.keys(PLANTS).every(id=>costumeOptions(c,id,1).every(x=>x.unlocked)&&economy[c].plants[id].costume==='gold'))")
   assert page.evaluate("graphics.quality==='high'&&!graphics.reducedEffects")
   assert page.evaluate("""()=>{const t=new Game('intl',0,()=>.5);t.sun=9999;t.food=3;if(!t.plant('pea',0,0)||!t.plant('sun',1,0))return false;return t.boost(0,0)&&t.food===3&&t.boost(1,0)&&t.food===3}""")
   assert page.evaluate("SAVE_FORMAT==='garden-through-time-sandbox'")
   assert page.evaluate('(k)=>localStorage.getItem(k)',normal_key)==normal_save
   assert page.evaluate('(k)=>!!localStorage.getItem(k)',sandbox_key)
   page.locator('#levels button').first.click();page.locator('#autoDeck').click();page.locator('#fight').click();page.locator('#board').wait_for()
   assert page.evaluate('g.sun>=9999&&g.food>=3')
   assert page.locator('#foodCount887').inner_text()=='∞'
   # Switch back from native settings during a paused battle; keep both saves.
   sandbox_before=page.evaluate('(k)=>localStorage.getItem(k)',sandbox_key)
   unlock_garden();page.locator('#gardenNormalLaunch').click()
   page.wait_for_url('**/games/garden-through-time/index.html');page.locator('#continueAdventure').wait_for()
   assert page.evaluate('(k)=>localStorage.getItem(k)',normal_key)==normal_save
   assert page.evaluate('(k)=>localStorage.getItem(k)',sandbox_key)==sandbox_before
   page.goto(url+'games/garden-through-time/index.html?sandbox=1');page.locator('#continueAdventure').wait_for()
   assert page.evaluate("!XI_SANDBOX&&economy.intl.coins===123&&plantRank(economy.intl,'pea')===1&&save.intl===0")
   assert page.evaluate("new Game('intl',0).food===1&&!costumeOptions('intl','pea',1).find(x=>x.id==='gold').unlocked")
   assert page.locator('#xi-sandbox-label').is_hidden()
   unlock_garden()
   page.locator('#gardenSandboxReset').click()
   assert page.evaluate('(k)=>localStorage.getItem(k)',sandbox_key) is None
   for box in page.locator('[data-garden-option]').all():box.uncheck()
   page.locator('#gardenSandboxLaunch').click();page.wait_for_url('**/games/garden-through-time/index.html?sandbox=1')
   page.locator('#xi-sandbox-label').wait_for()
   assert page.evaluate("XI_SANDBOX&&save.intl===0&&economy.intl.coins===0&&plantRank(economy.intl,'pea')===1")
   assert page.evaluate("new Game('intl',0).pool.length<Object.keys(PLANTS).length&&!XI_SANDBOX_OPTIONS.unlimitedFood&&!XI_SANDBOX_OPTIONS.effects&&!costumeOptions('intl','pea',1).find(x=>x.id==='gold').unlocked")
   assert page.evaluate('(k)=>localStorage.getItem(k)',normal_key)==normal_save
   page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   ctx.set_offline(False)
   print('PASS Garden native PIN settings, 9 switches, 173 plants, 310 stages, in-game mode switching, separate saves, reset and offline launch',flush=True)
   # Preserve the native 0.90.1 optimistic save-conflict check in normal mode.
   ctx.set_offline(True)
   page.goto(url+'games/garden-through-time/index.html');page.locator('#continueAdventure').wait_for()
   assert page.evaluate("!saveBlocked&&economy.intl.coins===123")
   assert page.evaluate("()=>{economy.intl.coins=777;return persist()}")
   page.reload();page.locator('#continueAdventure').wait_for()
   assert page.evaluate("economy.intl.coins===777")
   external=page.evaluate("()=>{let x=JSON.parse(localStorage.getItem(XI_PROGRESS_KEY));x.economy.intl.coins=888;let v=JSON.stringify(x);localStorage.setItem(XI_PROGRESS_KEY,v);return v}")
   assert page.evaluate("()=>{economy.intl.coins=999;return persist()}") is False
   assert page.evaluate("saveConflict")
   assert page.evaluate('(k)=>localStorage.getItem(k)',normal_key)==external
   page.reload();page.locator('#continueAdventure').wait_for()
   assert page.evaluate("economy.intl.coins===888&&!saveConflict")
   page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   normal_save=external
   ctx.set_offline(False)
   print('PASS Garden native 1.0.1 save, reopen and concurrent-write protection offline',flush=True)
   # Huyen Anh: native saves, isolated namespace, backup rotation, offline journey and notices.
   ctx.set_offline(True)
   page.set_viewport_size({'width':926,'height':428})
   ha='xi:game:huyen-anh:'
   page.evaluate("()=>{localStorage.setItem('ha-control62','touch');localStorage.setItem('ha-soft66','true')}")
   page.goto(url+'games/huyen-anh/index.html');page.locator('#xi-return').wait_for(state='attached')
   assert page.evaluate('atlasMaps.length')==418
   assert page.evaluate('HuyenAnhGame.version')=='265'
   assert page.evaluate('key29')==ha+'ha-world-v35'
   assert page.evaluate("localStorage.getItem('ha-control62')==='touch'&&localStorage.getItem('xi:game:huyen-anh:ha-control62')==='touch'")
   assert 'user-scalable=no' in page.locator('meta[name=viewport]').get_attribute('content')
   page.locator('#launchStart83').click()
   assert page.evaluate('worldMode')
   assert page.evaluate("()=>{progress29.arsenal.gold=345;return save29()}")
   assert page.evaluate("()=>{progress29.arsenal.gold=567;return save29()}")
   assert page.evaluate("JSON.parse(localStorage.getItem(backupKey29)).arsenal.gold") ==345
   for filename in ('LICENSE-PixelFX.txt','NOTICE-PixelFX.md','LICENSE-Hollow-Crown.txt','SOURCE-AND-QA.md'):
    path='games/huyen-anh/'+filename
    actual=page.evaluate('''async name=>{const r=await fetch(name);if(!r.ok)throw Error(r.status);return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await r.arrayBuffer())),x=>x.toString(16).padStart(2,'0')).join('')}''',filename)
    assert actual==hashlib.sha256((a.site/path).read_bytes()).hexdigest(),filename
   page.locator('#fieldMenu83').click();page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   saved=page.evaluate('(k)=>localStorage.getItem(k)',ha+'ha-world-v35');assert json.loads(saved)['arsenal']['gold']==567
   page.goto(url+'games/huyen-anh/index.html');page.locator('#xi-return').wait_for(state='attached')
   assert page.evaluate('progress29.arsenal.gold')==567
   assert page.evaluate("JSON.parse(localStorage.getItem(key29)).arsenal.gold") ==567
   page.locator('#fieldMenu83').click();page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   assert page.evaluate('(k)=>localStorage.getItem(k)',normal_key)==normal_save
   latest=page.evaluate('(k)=>localStorage.getItem(k)',ha+'ha-world-v35')
   prior,current=json.loads(saved),json.loads(latest)
   # A fresh v265 save can omit these defaults until it is decoded once.
   prior.setdefault('developer265',False)
   prior.setdefault('profiles265',{})
   prior.setdefault('origin269',prior['race'])
   prior.setdefault('training269',{})
   assert {k:v for k,v in prior.items() if k!='world56'}=={k:v for k,v in current.items() if k!='world56'},'durable player progress changed on reopen'
   assert prior['world56']['id']==current['world56']['id']
   assert current['world56']['time']>=prior['world56']['time']
   assert prior['arsenal']['gold']==current['arsenal']['gold']==567
   assert prior['world56']['x']==current['world56']['x']
   saved=latest
   before_ha=rpc(page,'DETAILS')['value']
   assert rpc(page,'REMOVE','huyen-anh')['ok']
   after_ha=rpc(page,'DETAILS')['value'];assert not after_ha['huyen-anh']['ready'] and all(after_ha[g]==before_ha[g] for g in ids if g!='huyen-anh')
   assert page.evaluate('(k)=>localStorage.getItem(k)',ha+'ha-world-v35')==saved
   assert not rpc(page,'INSTALL','huyen-anh')['ok']
   ctx.set_offline(False);assert rpc(page,'INSTALL','huyen-anh')['ok']
   assert rpc(page,'DETAILS')['value']['huyen-anh']['installedVersion']=='0.265.16'
   page.set_viewport_size({'width':390,'height':844})
   print('PASS Huyen Anh native offline journey, save/backup/reopen, notices and independent remove/reinstall',flush=True)
   # Traffic Loop: prove independent install, native round persistence and offline return.
   ctx.set_offline(True)
   traffic_key='xi:game:traffic-loop:traffic-loop'
   page.evaluate("()=>localStorage.setItem('traffic-loop',JSON.stringify({level:1,unlocked:1,coins:321,sound:false,haptics:false,eco:false,finalCleared:false}))")
   page.goto(url+'games/traffic-loop/index.html');page.locator('#xi-return').wait_for()
   assert page.evaluate('MAX')==180
   assert page.evaluate('SAVE_KEY')==traffic_key and page.evaluate('save.coins')==321
   assert page.locator('#c').is_visible()
   page.locator('.home-actions .primary').click()
   page.evaluate("()=>{save.coins=432;return persist()}")
   assert page.evaluate("()=>trafficTest.validateRound(JSON.parse(localStorage.getItem(SAVE_KEY)).round).level===1")
   page.evaluate('menu()');page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   traffic_save=page.evaluate('(k)=>localStorage.getItem(k)',traffic_key)
   assert json.loads(traffic_save)['coins']==432
   assert json.loads(page.evaluate("localStorage.getItem('traffic-loop')"))['coins']==321
   page.goto(url+'games/traffic-loop/index.html');page.locator('#xi-return').wait_for()
   assert page.evaluate('save.coins')==432 and page.evaluate('trafficTest.state().level')==1
   page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   traffic_before=rpc(page,'DETAILS')['value'];assert traffic_before['traffic-loop']['installedVersion']=='1.0.1'
   assert rpc(page,'REMOVE','traffic-loop')['ok']
   traffic_after=rpc(page,'DETAILS')['value'];assert not traffic_after['traffic-loop']['ready'] and all(traffic_after[g]==traffic_before[g] for g in ids if g!='traffic-loop')
   assert json.loads(page.evaluate('(k)=>localStorage.getItem(k)',traffic_key))['coins']==432
   assert not rpc(page,'INSTALL','traffic-loop')['ok']
   ctx.set_offline(False);assert rpc(page,'INSTALL','traffic-loop')['ok']
   print('PASS Traffic Loop 180 stages, legacy copy, checkpoint reload, offline return and independent reinstall',flush=True)
   # XIVORA: first launch, save, offline reload, return and no duplicate grant.
   hub_viewport=page.viewport_size
   page.set_viewport_size({'width':844,'height':390})
   ctx.set_offline(True)
   page.goto(url+'games/xivora-world/index.html',wait_until='domcontentloaded')
   page.wait_for_function('typeof st!=="undefined" && st.coins===1000000000')
   page.evaluate('st.coins-=120;save();menu("settings")')
   page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   page.goto(url+'games/xivora-world/index.html',wait_until='domcontentloaded')
   assert page.evaluate('st.coins')==999999880
   page.evaluate('menu("settings")');page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   ctx.set_offline(False)
   page.set_viewport_size(hub_viewport)
   print('PASS XIVORA one-time balance, offline reload and return',flush=True)
   # Exercise real import UI and verify rejected data cannot replace saved values.
   page.get_by_role('button',name='Cài đặt',exact=True).click()
   theme='xi:game:ky-vien:ky-vien-theme';archive='xi:game:ky-vien:kv-archive-v1'
   def import_saves(values):
    payload=json.dumps({'format':'xi-game-saves-v1','saves':values}).encode('utf-8')
    page.locator('#importSaves').set_input_files({'name':'fixture.json','mimeType':'application/json','buffer':payload})
   import_saves({theme:'light',archive:'[]'})
   page.get_by_text('Đã nhập bản lưu. Mở lại trò chơi để sử dụng.',exact=True).wait_for()
   assert page.evaluate('([a,b])=>[localStorage.getItem(a),localStorage.getItem(b)]',[theme,archive])==['light','[]']
   import_saves({ha+'ha-world-v35':saved,ha+'ha-control62':'buttons',ha+'ha-soft66':'true'})
   page.get_by_text('Đã nhập bản lưu. Mở lại trò chơi để sử dụng.',exact=True).wait_for()
   assert page.evaluate('(k)=>localStorage.getItem(k)',ha+'ha-world-v35')==saved
   import_saves({ha+'ha-world-v35':'{"v":999}'})
   page.get_by_text('Không thể nhập bản lưu:',exact=False).wait_for()
   assert page.evaluate('(k)=>localStorage.getItem(k)',ha+'ha-world-v35')==saved
   import_saves({theme:'invalid'})
   page.get_by_text('Không thể nhập bản lưu:',exact=False).wait_for()
   assert page.evaluate('(k)=>localStorage.getItem(k)',theme)=='light'
   assert not errors,errors
   b.close()
  print('PASS nine-game discovery, actual SW install, offline launch/return, legacy preference copy, independent remove/reinstall',flush=True)
 finally:server.shutdown();server.server_close()
