"""F1.25 -> F1.34: real independent update, offline fallback and 14.1 save migration."""
import argparse,functools,http.server,threading,tempfile,shutil,zipfile,json
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from worker_acceptance import wait_for_worker
p=argparse.ArgumentParser();p.add_argument('--engine',choices=['chromium','webkit'],required=True);p.add_argument('--site',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);p.add_argument('--hub-version',default='1.35.7');p.add_argument('--paradox-version',default='0.39.1');args=p.parse_args()
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def end_headers(self):self.send_header('Cache-Control','no-store');super().end_headers()
def rpc(page,kind,id=None):
 return page.evaluate("""async ([type,id])=>{const r=await navigator.serviceWorker.ready,c=new MessageChannel();return new Promise((resolve,reject)=>{const t=setTimeout(()=>reject(Error('worker timeout')),90000);c.port1.onmessage=e=>{clearTimeout(t);c.port1.close();resolve(e.data)};(navigator.serviceWorker.controller||r.active).postMessage({type,id},[c.port2])})}""",[kind,id])
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);target=root/'thien_thu';target.mkdir()
 with zipfile.ZipFile(args.baseline) as z:
  for n in z.namelist():
   if n.startswith('site/') and not n.endswith('/'):
    f=target/n[5:];f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(z.read(n))
 (root/'probe.html').write_text('<!doctype html><title>Probe</title>')
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(root)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/thien_thu/'
 try:
  with sync_playwright() as pw:
   b=getattr(pw,args.engine).launch();ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce');ctx.set_default_timeout(90000)
   def acquire(page,version):
    import time
    expected={'version':version,'scope':url,'shell':'xi:'+url+':shell:'+version};deadline=time.monotonic()+120;next_nav=time.monotonic()+5
    while time.monotonic()<deadline:
     result=page.evaluate('''()=>{const w=navigator.serviceWorker.controller;if(!w)return null;return new Promise(resolve=>{const c=new MessageChannel(),t=setTimeout(()=>{c.port1.close();resolve(null)},5000);c.port1.onmessage=e=>{clearTimeout(t);c.port1.close();resolve(e.data?.ok?e.data.value:null)};w.postMessage({type:'VERSION'},[c.port2])})}''')
     if result==expected:return
     active=page.evaluate('''async()=>{const r=await navigator.serviceWorker.getRegistration();return r?.active?.state==='activated'&&!r.waiting&&!r.installing}''')
     if active and time.monotonic()>=next_nav:page.goto(url+'index.html?xi-release='+version,wait_until='domcontentloaded');next_nav=time.monotonic()+10
     page.wait_for_timeout(500)
    raise AssertionError(('no exact controlling worker',version,result))
   page=ctx.new_page();page.bring_to_front();page.goto(url,wait_until='domcontentloaded');acquire(page,'1.25.0');page.locator('#discover h2').wait_for()
   for gid in ['legacy','cubiq','block-nova','feather-fury','ky-vien','garden-through-time','huyen-anh']:assert rpc(page,'INSTALL',gid)['ok']
   gameurl=url+'games/feather-fury/index.html';oldkey='xi:game:feather-fury:ff14.1-progress';newkey='xi:game:feather-fury:ff16.2-progress'
   page.goto(gameurl);page.locator('#canvas').wait_for();page.locator('#menu').click();page.get_by_role('button',name='Về sảnh Xi',exact=True).click();page.get_by_role('button',name='Xác nhận về sảnh',exact=True).click();page.locator('#discover h2').wait_for()
   fixture=json.loads(page.evaluate('(k)=>localStorage.getItem(k)',oldkey));fixture.update(coins=12345,feathers=567);fixture['stars'][0]=3;fixture['best'][0]=777;fixture['birds'][0]['lv']=5;fixture['flock']=[0,1,2,3,4,5,6,7];oldsave=json.dumps(fixture);page.evaluate('([k,v])=>localStorage.setItem(k,v)',[oldkey,oldsave])
   # Establish a real legacy Shadow Blade save before updating the shell.
   ha_key='xi:game:huyen-anh:ha-world-v35';ha_url=url+'games/huyen-anh/index.html'
   page.goto(ha_url);page.locator('#xi-return').wait_for();page.locator('#mode29').click()
   assert page.evaluate("()=>{progress29.arsenal.gold=4321;return save29()}")
   page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   old_ha_save=page.evaluate('(k)=>localStorage.getItem(k)',ha_key);assert json.loads(old_ha_save)['arsenal']['gold']==4321
   old=rpc(page,'DETAILS')['value'];assert all(x['ready'] for x in old.values()) and old['feather-fury']['installedVersion']=='14.1'
   names=page.evaluate("async()=> (await caches.keys()).filter(k=>k.includes(':game:')).sort()")
   shutil.rmtree(target);shutil.copytree(args.site,target);page.evaluate('async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update()}');wait_for_worker(page,'async()=>!!(await navigator.serviceWorker.getRegistration()).waiting',timeout=90000)
   probe=ctx.new_page();probe.bring_to_front();probe.goto(f'http://127.0.0.1:{server.server_port}/probe.html');assert probe.evaluate('navigator.serviceWorker.controller===null');page.close()
   wait_for_worker(probe,"""async ([url,version])=>{const r=await navigator.serviceWorker.getRegistration(url),k=await caches.keys();return r?.active?.state==='activated'&&!r.waiting&&!r.installing&&k.includes('xi:'+url+':shell:'+version)&&!k.includes('xi:'+url+':shell:1.25.0')}""",arg=[url,args.hub_version],timeout=90000)
   page=ctx.new_page();page.bring_to_front();page.goto(url,wait_until='domcontentloaded');probe.close();acquire(page,args.hub_version);page.locator('#discover h2').wait_for();old['feather-fury']['availableVersion']='16.2';old['feather-fury']['updateAvailable']=True
   old['huyen-anh']['availableVersion']='0.265.16';old['huyen-anh']['updateAvailable']=True
   old['garden-through-time']['availableVersion']='1.0.1';old['garden-through-time']['updateAvailable']=True
   old['traffic-loop']={'ready':False,'installedVersion':None,'availableVersion':'1.0.1','updateAvailable':False,'needsRepair':False,'bytes':0,'activeBytes':0,'backupBytes':0}
   old['xivora-world']={'ready':False,'installedVersion':None,'availableVersion':'0.146','updateAvailable':False,'needsRepair':False,'bytes':0,'activeBytes':0,'backupBytes':0}
   old['paradox']={**old['xivora-world'],'availableVersion':args.paradox_version}
   assert rpc(page,'DETAILS')['value']==old;assert page.evaluate("async()=> (await caches.keys()).filter(k=>k.includes(':game:')).sort()")==names
   ctx.set_offline(True);assert not rpc(page,'UPDATE','feather-fury')['ok'];assert rpc(page,'DETAILS')['value']==old
   page.goto(gameurl);page.locator('#canvas').wait_for();assert page.locator('#xi-gesture-162').count()==0;assert page.locator('#coins').inner_text()=='12345';page.locator('#menu').click();page.get_by_role('button',name='Về sảnh Xi',exact=True).click();page.get_by_role('button',name='Xác nhận về sảnh',exact=True).click();page.locator('#discover h2').wait_for();preserved=page.evaluate('(k)=>localStorage.getItem(k)',oldkey)
   ctx.set_offline(False);assert rpc(page,'UPDATE','feather-fury')['ok'];now=rpc(page,'DETAILS')['value'];assert all(now[g]==old[g] for g in ['legacy','cubiq','block-nova','ky-vien','garden-through-time','huyen-anh']);assert now['feather-fury']['installedVersion']=='16.2' and not now['feather-fury']['updateAvailable'] and now['feather-fury']['backupBytes']>0
   ctx.set_offline(True);page.goto(gameurl);page.locator('#canvas').wait_for();assert page.locator('#xi-gesture-162').count()==1;assert page.locator('#coins').inner_text()=='12345' and page.locator('#feathers').inner_text()=='567'
   page.locator('#menu').click();page.get_by_role('button',name='Chọn 8 chim ra trận',exact=True).click();assert page.locator('[data-r]').count()==24;page.locator('[data-r="0"]').click();page.locator('[data-r="8"]').click();page.locator('#saveFlock').click();page.get_by_role('button',name='Về sảnh Xi',exact=True).click();page.get_by_role('button',name='Xác nhận về sảnh',exact=True).click();page.locator('#discover h2').wait_for()
   assert page.evaluate('(k)=>localStorage.getItem(k)',oldkey)==preserved;v=json.loads(page.evaluate('(k)=>localStorage.getItem(k)',newkey));assert v['schema']==18 and len(v['birds'])==24 and len(v['stars'])==210 and v['coins']==12345 and v['feathers']==567 and v['stars'][0]==3 and v['best'][0]==777 and v['birds'][0]['lv']==5 and 8 in v['flock']
   backup=page.evaluate('(k)=>localStorage.getItem(k)',newkey+'-backup')
   assert backup, '16.2 must seed a backup during the first migration/save'
   recovered=json.loads(backup)
   assert recovered['schema']==18 and recovered['coins']==12345 and recovered['feathers']==567 and recovered['stars'][0]==3 and recovered['birds'][0]['lv']==5
   # Corrupt the test profile's primary; verify actual offline recovery without
   # touching the previous release's save or the six other games.
   page.evaluate('(k)=>localStorage.setItem(k,\'{"schema":18}\')',newkey)
   page.goto(gameurl);page.locator('#canvas').wait_for()
   assert page.locator('#coins').inner_text()=='12345' and page.locator('#feathers').inner_text()=='567'
   page.locator('#menu').click();page.get_by_role('button',name='Về sảnh Xi',exact=True).click();page.get_by_role('button',name='Xác nhận về sảnh',exact=True).click();page.locator('#discover h2').wait_for()
   assert json.loads(page.evaluate('(k)=>localStorage.getItem(k)',newkey))['coins']==12345
   assert page.evaluate('(k)=>localStorage.getItem(k)',newkey+'-backup')==backup
   assert page.evaluate('(k)=>localStorage.getItem(k)',oldkey)==preserved
   assert rpc(page,'DETAILS')['value']==now
   print('PASS first-save backup, valid recovery copy and offline corrupt-primary recovery',flush=True)
   print('PASS 14.1 old offline cache, independent verified 16.2 update, migrated save and previous version preserved',flush=True)
   # The previously installed Garden remains usable offline until its own update.
   garden_key='xi:game:garden-through-time:garden-time-v1';garden_url=url+'games/garden-through-time/index.html'
   fixture=json.dumps({'intl':1,'china':0,'economy':{'intl':{'coins':765,'plants':{'pea':{'level':3,'packets':44}}},'china':{'coins':123,'plants':{}}}},separators=(',',':'))
   page.evaluate('([k,v])=>localStorage.setItem(k,v)',[garden_key,fixture])
   assert not rpc(page,'UPDATE','garden-through-time')['ok']
   page.goto(garden_url);page.locator('#continueAdventure').wait_for()
   assert page.evaluate("economy.intl.coins===765&&plantRank(economy.intl,'pea')===3")
   page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   old_progress=page.evaluate('(k)=>localStorage.getItem(k)',garden_key)
   ctx.set_offline(False);assert rpc(page,'UPDATE','garden-through-time')['ok']
   updated=rpc(page,'DETAILS')['value']
   assert updated['garden-through-time']['installedVersion']=='1.0.1' and updated['garden-through-time']['backupBytes']>0
   assert all(updated[g]==now[g] for g in now if g!='garden-through-time')
   ctx.set_offline(True);page.goto(garden_url);page.locator('#continueAdventure').wait_for()
   assert page.evaluate("!saveBlocked&&!saveConflict&&economy.intl.coins===765&&plantRank(economy.intl,'pea')===3&&economy.intl.plants.pea.packets===44&&save.intl===1")
   assert page.evaluate('(k)=>localStorage.getItem(k)',garden_key)==old_progress
   assert page.evaluate("()=>{economy.intl.coins=766;return persist()}")
   page.reload();page.locator('#continueAdventure').wait_for();assert page.evaluate('economy.intl.coins===766')
   page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   print('PASS independent Garden 0.79.3 -> 1.0.1 update, offline fallback, save and seven unaffected modules',flush=True)
   # Shadow Blade: verify independent offline update, legacy save, menu return and reopen.
   assert not rpc(page,'UPDATE','huyen-anh')['ok']
   assert page.evaluate('(k)=>localStorage.getItem(k)',ha_key)==old_ha_save
   ctx.set_offline(False);assert rpc(page,'UPDATE','huyen-anh')['ok']
   ha_updated=rpc(page,'DETAILS')['value'];assert ha_updated['huyen-anh']['installedVersion']=='0.265.16' and ha_updated['huyen-anh']['backupBytes']>0
   assert all(ha_updated[g]==updated[g] for g in updated if g!='huyen-anh')
   ctx.set_offline(True);page.set_viewport_size({'width':926,'height':428});page.goto(ha_url)
   page.wait_for_function("window.HuyenAnhGame?.version==='265'")
   assert page.evaluate('atlasMaps.length')==418 and page.evaluate('progress29.arsenal.gold')==4321
   if page.locator('#launchStart83').is_visible():page.locator('#launchStart83').click()
   assert page.evaluate("Touch61.mode==='touch'")
   assert page.evaluate("typeof ExtraSkills274.list==='function' && ArsenalSprite.forms.length===53")
   assert page.evaluate("""()=>{
    const move={id:'warpKame',name:'Kamehameha'};
    const fieldCast={kind:'skill',free170:true,f:WildSkill50.spec(1,9,expedition30,move)};
    return Free171.profile(fieldCast)?.kind==='beam'&&typeof GreatApeArt.draw==='function';
   }""")
   assert page.evaluate("""() => {
     const arts=(method,id)=>FusionTech272.arsenal(method,id).map(skill=>skill.id);
     return ArsenalSprite.forms[42].n==='Golden Frieza'&&
       ArsenalSprite.forms[43].n==='Black Frieza'&&
       FormSkill271.preview(42).some(s=>s.id==='deathSaucer')&&
       arts('potara',5).includes('vegitoFinal')&&arts('dance',6).includes('gogetaHundred')&&
       typeof FormCinema.draw==='function'&&HomeMentors.ready();
   }""")
   assert page.evaluate("""() => {
     const signatures=ArsenalSprite.forms.flatMap((_,id)=>FormTechniques.personal(id));
     if (signatures.length!==74||new Set(signatures.map(q=>q.id)).size!==74) return false;
     if (!ArsenalSprite.forms.every((_,id)=>FormTechniques.personal(id).length>0)) return false;
     for (const [id,r] of Object.entries({44:2,45:2,46:4,47:4,48:3,49:3,50:3,51:3,52:3})) {
       if (!Forms89.belongs(+id,r) || FormTechniques.personal(+id).length!==2 || !Divine152.profiles[id]) return false;
     }
     const zeno=FormTechniques.personal(41);
     if (zeno.map(q=>q.stats.erasure).join(',')!=='0.3,1') return false;
     return ['potara','dance'].every(method=>FormTechniques.fusion(method,5,1,true).fusion);
   }""")
   page.locator('#fieldMenu83').click()
   page.locator('.starter270').get_by_role('button',name='Đi tới cây đậu thần').wait_for()
   page.locator('#closeDesk66').click()
   page.locator('#fieldMenu83').click()
   page.locator('#deskTabs66').get_by_role('button',name='Cài đặt',exact=True).click()
   panel=page.locator('#raceSettings269')
   panel.get_by_label('Chủng tộc mới').select_option('2')
   panel.get_by_role('button',name='Xem xác nhận đổi tộc').click()
   panel.get_by_role('button',name='Xác nhận đổi chủng tộc').click()
   page.wait_for_function("window.HuyenAnhGame?.status().scene==='1-0'&&race===2")
   assert page.evaluate("progress29.arsenal.gold===4321")
   assert page.evaluate("()=>{progress29.arsenal.gold=4322;return HuyenAnhGame.save().ok}")
   page.locator('#fieldMenu83').click();page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   page.goto(ha_url);page.wait_for_function("window.HuyenAnhGame?.version==='265'")
   assert page.evaluate('progress29.arsenal.gold')==4322
   if page.locator('#launchStart83').is_visible():page.locator('#launchStart83').click()
   page.locator('#fieldMenu83').click();page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   # The RC2 build must keep an independently visited locked map across
   # disabling Developer Mode, going back to Xi, and reopening offline.
   page.goto(ha_url);page.wait_for_function("HuyenAnhGame.status().scene!==null")
   page.evaluate("Interface66.open('settings')")
   page.get_by_role('button',name='Mở Developer Mode').click()
   page.get_by_placeholder('Mật khẩu',exact=True).fill('040804')
   page.get_by_role('button',name='Mở khóa',exact=True).click()
   page.get_by_role('button',name='Hack: Tắt',exact=True).click()
   page.locator('#closeDesk66').click()
   assert page.evaluate("""() => {
     progress29.supplies100.stock.capsule=0;
     return Travel54.direct(Atlas.routes.at(-1).maps.at(-1),'capsule')
       && progress29.supplies100.stock.capsule===0;
   }""")
   locked_id=page.evaluate('expedition30.m.id')
   page.evaluate("Interface66.open('settings')")
   page.get_by_role('button',name='Hack: Bật',exact=True).click()
   assert page.evaluate('!activeDev265() && !mapOpen29(route29,map29)')
   page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   page.goto(ha_url);page.wait_for_function('(id)=>window.HuyenAnhGame?.status().scene===id',arg=locked_id)
   assert page.evaluate('!activeDev265() && progress29.supplies100.stock.capsule===0')
   print('PASS independent v82 -> v265 RC2 upgrade, actual legacy save, offline return/reopen and seven unaffected modules',flush=True)
   b.close()
 finally:server.shutdown();server.server_close()
