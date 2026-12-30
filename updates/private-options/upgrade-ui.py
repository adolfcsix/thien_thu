"""Real-browser F1.7 -> F1.20 migration, independent module updates and settings persistence."""
import argparse, functools, http.server, shutil, tempfile, threading, zipfile, json
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from worker_acceptance import wait_for_worker, leave_worker_scope
p=argparse.ArgumentParser();p.add_argument('--engine',choices=['chromium','webkit'],required=True);p.add_argument('--site',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);args=p.parse_args()
class Handler(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def end_headers(self):self.send_header('Cache-Control','no-store');super().end_headers()
def rpc(page,kind,id=None):
 return page.evaluate("""async ([type,id])=>{const r=await navigator.serviceWorker.ready;const c=new MessageChannel();return new Promise((res,rej)=>{const t=setTimeout(()=>rej(Error('worker timeout')),30000);c.port1.onmessage=e=>{clearTimeout(t);c.port1.close();res(e.data)};(navigator.serviceWorker.controller||r.active).postMessage({type,id},[c.port2])})}""",[kind,id])
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);target=root/'thien_thu';target.mkdir()
 with zipfile.ZipFile(args.baseline) as z:
  for n in z.namelist():
   if n.startswith('site/') and not n.endswith('/'):
    f=target/n[5:];f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(z.read(n))
 (root/'probe.html').write_text('<!doctype html><title>Activation observer</title>')
 server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(root)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/thien_thu/'
 try:
  with sync_playwright() as pw:
   b=getattr(pw,args.engine).launch();ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce');ctx.set_default_timeout(90000)
   import hashlib,time
   observer=ctx.new_page();observer.bring_to_front();observer.goto(f'http://127.0.0.1:{server.server_port}/probe.html')
   assert observer.evaluate('navigator.serviceWorker.controller===null')
   observer.evaluate("async url=>{await navigator.serviceWorker.register(url+'sw.js',{scope:url})}",url)
   expected_cache='xi:'+url+':shell:1.7.0'
   deadline=time.monotonic()+120
   # Poll resolved values rather than an async wait_for_function predicate.
   # WebKit can return a truthy Promise before the active worker exists.
   while time.monotonic()<deadline:
    state=observer.evaluate("""async ([url,key])=>{const r=await navigator.serviceWorker.getRegistration(url);return {state:r?.active?.state||null,script:r?.active?.scriptURL||null,waiting:!!r?.waiting,installing:!!r?.installing,cached:(await caches.keys()).includes(key)}}""",[url,expected_cache])
    if state['state']=='activated' and state['script']==url+'sw.js' and not state['waiting'] and not state['installing'] and state['cached']:break
    observer.wait_for_timeout(500)
   else:raise AssertionError(('natural baseline activation',state))
   expected_hash=hashlib.sha256((target/'index.html').read_bytes()).hexdigest()
   cached=observer.evaluate("""async ([url,key])=>{const r=await (await caches.open(key)).match(url+'index.html');if(!r)return null;return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await r.arrayBuffer())),x=>x.toString(16).padStart(2,'0')).join('')}""",[url,expected_cache])
   assert cached==expected_hash
   page=ctx.new_page();page.bring_to_front();response=page.goto(url,wait_until='domcontentloaded')
   assert response and response.ok and hashlib.sha256(response.body()).hexdigest()==expected_hash
   deadline=time.monotonic()+90;next_nav=time.monotonic()+5
   while time.monotonic()<deadline:
    state=page.evaluate("""async()=>{const r=await navigator.serviceWorker.getRegistration();return {active:r?.active?.state||null,controller:navigator.serviceWorker.controller?.state||null,script:navigator.serviceWorker.controller?.scriptURL||null}}""")
    if state['active']=='activated' and state['controller']=='activated' and state['script']==url+'sw.js':break
    if time.monotonic()>=next_nav:
     page.goto(url,wait_until='domcontentloaded');next_nav=time.monotonic()+5
    page.wait_for_timeout(500)
   else:raise AssertionError(('controlled historical lobby',state))
   observer.close()
   assert page.evaluate('globalThis.XI_CATALOG.HUB_VERSION')=='1.7.0'
   ctx.set_offline(True)
   try:
    response=page.goto(url,wait_until='domcontentloaded')
    assert response and response.ok and hashlib.sha256(response.body()).hexdigest()==expected_hash
    page.locator('#discover h2').wait_for()
   finally:ctx.set_offline(False)
   print('PASS natural 1.7.0 activation, exact cached shell and controlled offline navigation',flush=True)
   ids=['legacy','cubiq','block-nova','feather-fury'];old=['9.0','1.0','1.0','10.1'];new=['9.2','1.2','1.2','14.1']
   for g in ids:assert rpc(page,'INSTALL',g)['ok']
   saves={'thien-thu-v8':'legacy-sentinel','thien-thu-v8-recovery':'recovery-sentinel','xi:game:cubiq:save':'cubiq-sentinel','xi:game:block-nova:classic':'nova-sentinel','xi:game:feather-fury:ff10-progress':'feather-sentinel'}
   page.evaluate('(s)=>Object.entries(s).forEach(([k,v])=>localStorage.setItem(k,v))',saves)
   def check_saves():assert page.evaluate('(keys)=>Object.fromEntries(keys.map(k=>[k,localStorage.getItem(k)]))',list(saves))==saves
   shutil.rmtree(target);shutil.copytree(args.site,target);page.evaluate('async()=>{const r=await navigator.serviceWorker.getRegistration();await r.update()}');wait_for_worker(page,'async()=>!!(await navigator.serviceWorker.getRegistration()).waiting',timeout=60000)
   probe=leave_worker_scope(page,url)
   wait_for_worker(probe,"""async url=>{const r=await navigator.serviceWorker.getRegistration(url),k=await caches.keys();return r?.active?.state==='activated'&&!r.waiting&&!r.installing&&k.includes('xi:'+url+':shell:1.20.0')&&!k.includes('xi:'+url+':shell:1.7.0')}""",arg=url,timeout=120000)
   page=ctx.new_page();page.goto(url);probe.close();page.wait_for_function('navigator.serviceWorker.controller?.state==="activated"');page.locator('#discover h2').wait_for();check_saves();d=rpc(page,'DETAILS')['value']
   assert all(d[g]['ready'] and d[g]['installedVersion']==o and d[g]['availableVersion']==n and d[g]['updateAvailable'] for g,o,n in zip(ids,old,new)),d
   # Failure while offline must not discard previous playable resources.
   ctx.set_offline(True);assert not rpc(page,'UPDATE','cubiq')['ok'];check_saves();assert rpc(page,'DETAILS')['value']['cubiq']['installedVersion']=='1.0';ctx.set_offline(False)
   for g,n in zip(ids,new):
    assert rpc(page,'UPDATE',g)['ok'];check_saves();d=rpc(page,'DETAILS')['value'][g];assert d['installedVersion']==n and d['backupBytes']>0 and not d['updateAvailable'],d
   # The fixture values are intentionally non-game sentinel data; remove only these test keys before testing real saves.
   page.evaluate('(keys)=>keys.forEach(k=>localStorage.removeItem(k))',list(saves))
   page.get_by_role('button',name='Cài đặt',exact=True).click();page.locator('#themeChoices [data-theme=jade]').click();page.locator('#compactCards').check();page.reload();page.locator('html[data-theme=jade]').wait_for(state='attached');assert page.locator('html').get_attribute('data-theme')=='jade';assert page.locator('html').get_attribute('data-compact')=='true'
   # Observe the unchanged offline launch gate; do not retry or switch online.
   failed_requests=[]
   page.on('requestfailed',lambda request: failed_requests.append({'url':request.url,'failure':request.failure}))
   page.get_by_role('button',name='Khám phá',exact=True).click();ctx.set_offline(True);page.locator('#featured article').filter(has=page.locator('h3',has_text='CUBIQ')).get_by_role('button',name='Chơi ngay',exact=True).click()
   try:
    page.wait_for_url('**/games/cubiq/index.html')
   except Exception:
    print('OFFLINE CUBIQ NAVIGATION FAILURE',{'engine':args.engine,'url':page.url,'requests':failed_requests[-20:]},flush=True)
    try:
     print('OFFLINE CUBIQ PAGE STATE',page.evaluate("""()=>({href:location.href,online:navigator.onLine,controller:navigator.serviceWorker.controller?.state||null,worker:navigator.serviceWorker.controller?.scriptURL||null,body:document.body?.innerText?.slice(0,1200)||''})"""),flush=True)
    except Exception as diagnostic_error:
     print('Offline page diagnostics unavailable:',str(diagnostic_error)[:500],flush=True)
    raise
   page.locator('[data-act=menu]').click();page.get_by_role('button',name='?',exact=True).click();page.locator('#xi-private-pin').fill('040804');page.get_by_role('button',name='Mở khóa',exact=True).click();page.locator('#xi-private-unlocked').fill('40');page.locator('#xi-private-jump').fill('20');page.locator('#xi-private-assist').fill('1');page.get_by_role('button',name='Áp dụng').click();assert page.locator('[data-el=level]').inner_text()=='Màn 20';assert page.locator('[data-el=hearts]').inner_text()=='∞';page.locator('[data-act=menu]').click();page.get_by_role('button',name='Về sảnh Xi').click();page.locator('#discover h2').wait_for();page.locator('html[data-theme=jade]').wait_for(state='attached');assert page.locator('html').get_attribute('data-theme')=='jade';assert page.locator('#recentGames .recent-tile').first.get_by_text('CUBIQ',exact=True).is_visible();assert json.loads(page.evaluate("localStorage.getItem('xi:ui:recent-v1')"))[0]=='cubiq'
   assert json.loads(page.evaluate("localStorage.getItem('xi:game:cubiq:save')"))['level']==20
   print('PASS F1.7 to F1.20 natural activation, four versioned updates, failed offline update, unchanged save keys, real offline CUBIQ and persistent appearance',flush=True);b.close()
 finally:server.shutdown();server.server_close()
