"""Actual prior-version worker, missing shell, same-origin recovery and saved progress."""
import argparse, functools, http.server, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--engine',required=True);p.add_argument('--old',type=Path,required=True);p.add_argument('--site',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
a.out.mkdir(parents=True,exist_ok=True)
current=[a.old.resolve()]; broken=[False]
class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(current[0]),**kwargs)
    def log_message(self,*args):pass
    def translate_path(self,path):
        if path.startswith('/thien_thu/'):path='/'+path[len('/thien_thu/'):]
        return super().translate_path(path)
    def do_GET(self):
        if broken[0] and self.path.split('?')[0] in ('/thien_thu/','/thien_thu/index.html'):
            self.send_error(503);return
        return super().do_GET()
    def end_headers(self):self.send_header('Cache-Control','no-store');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/thien_thu/'
def version(page):
    return page.evaluate("""()=>new Promise(resolve=>{let w=navigator.serviceWorker.controller;if(!w)return resolve(null);const c=new MessageChannel(),t=setTimeout(()=>resolve(null),2000);c.port1.onmessage=e=>{clearTimeout(t);resolve(e.data?.value?.version)};w.postMessage({type:'VERSION'},[c.port2])})""")
try:
    with sync_playwright() as pw:
        b=getattr(pw,a.engine).launch()
        ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce')
        page=ctx.new_page();page.set_default_timeout(90000);page.goto(url,wait_until='domcontentloaded')
        deadline=time.monotonic()+100
        while time.monotonic()<deadline:
            if version(page)=='1.35.9':break
            state=page.evaluate("async()=>{let r=await navigator.serviceWorker.getRegistration();return r?.active?.state}")
            if state=='activated':page.goto(url,wait_until='domcontentloaded')
            page.wait_for_timeout(400)
        else:raise AssertionError('original worker never controlled')
        page.evaluate("localStorage.setItem('xi:game:paradox:music',JSON.stringify({enabled:false,volume:0.25}))")
        games=page.evaluate("async()=> (await caches.keys()).filter(k=>k.includes(':game:'))");assert games
        # Replicate the reported error with a real active worker and evicted shell.
        page.evaluate("async()=>{for(const k of await caches.keys())if(k.includes(':shell:'))await caches.delete(k)}")
        broken[0]=True
        r=page.goto(url,wait_until='domcontentloaded');assert r and r.status==503
        assert 'Xi shell unavailable' in page.locator('body').inner_text()
        page.screenshot(path=str(a.out/f'{a.engine}-before.png'))
        # Publish the new site without touching browser storage or unregistering workers.
        current[0]=a.site.resolve();broken[0]=False
        r=page.goto(url+'recover.html',wait_until='domcontentloaded');assert r and r.ok
        page.wait_for_function("globalThis.XI_CATALOG?.HUB_VERSION==='1.35.16'",timeout=110000)
        assert version(page)=='1.35.16'
        page.locator('#intro').wait_for(state='hidden');assert page.locator('#featured article').count()==10
        assert page.evaluate("localStorage.getItem('xi:game:paradox:music')")=='{"enabled":false,"volume":0.25}'
        assert set(games).issubset(set(page.evaluate("async()=>await caches.keys()")))
        page.screenshot(path=str(a.out/f'{a.engine}-recovered.png'),full_page=True)
        ctx.set_offline(True);r=page.goto(url,wait_until='domcontentloaded');assert r and r.ok and r.header_value('x-xi-shell-version')=='1.35.16'
        ctx.set_offline(False)
        print('PASS real 1.35.9 shell eviction -> 503 -> 1.35.16 recovery, all 10 cards, intact saves/game caches and offline shell',flush=True)
        ctx.close();b.close()
finally:server.shutdown();server.server_close()


