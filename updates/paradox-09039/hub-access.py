"""Test actual built hub against blocked Service Workers and unavailable portable ZIP."""
import argparse, functools, http.server, os, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

p=argparse.ArgumentParser();p.add_argument('--engine',choices=['chromium','webkit'],required=True);p.add_argument('--site',type=Path,required=True);p.add_argument('--out',type=Path,default=Path('hub-hotfix-evidence'));a=p.parse_args()
a.out.mkdir(parents=True,exist_ok=True)
site=a.site.resolve();hits=[]
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def translate_path(self,path):
        prefix='/thien_thu/'
        if path.startswith(prefix): path='/'+path[len(prefix):]
        return super().translate_path(path)
    def do_GET(self):
        if self.path.split('?')[0].endswith('/xi-offline-kit.zip'):
            hits.append(self.path);self.send_error(503,'Simulated ZIP unavailable');return
        return super().do_GET()
    def end_headers(self): self.send_header('Cache-Control','no-store');super().end_headers()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(site)));threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/thien_thu/'
def lobby(page):
    r=page.goto(url,wait_until='domcontentloaded');assert r and r.ok
    page.locator('#intro').wait_for(state='hidden');page.locator('#featured article').last.wait_for();assert page.evaluate('XI_CATALOG.HUB_VERSION')=='1.35.25'
def card(page,gid): return page.locator('#featured article[data-game-id="'+gid+'"]')
try:
    with sync_playwright() as pw:
        opts={}
        if a.engine=='chromium' and os.environ.get('XI_CHROMIUM_EXECUTABLE'):opts['executable_path']=os.environ['XI_CHROMIUM_EXECUTABLE']
        b=getattr(pw,a.engine).launch(**opts)
        # Disable worker registration: browser without SW or registration blocked.
        for mobile in (False,True):
            ctx=b.new_context(viewport={'width':844,'height':390} if mobile else {'width':1280,'height':720},is_mobile=mobile,has_touch=mobile,reduced_motion='reduce',service_workers='block')
            page=ctx.new_page();page.set_default_timeout(25000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));lobby(page)
            games=page.evaluate('XI_CATALOG.released.map(({id,entry})=>({id,entry}))');assert len(games)==10
            page.evaluate("localStorage.setItem('xi:game:paradox:music',JSON.stringify({enabled:false,volume:0.25}))")
            assert all(card(page,g['id']).get_by_role('button',name='Chơi ngay',exact=True).is_enabled() for g in games)
            page.screenshot(path=str(a.out/f'{a.engine}-online-{ "mobile" if mobile else "pc"}.png'),full_page=True)
            # Navigate the existing catalog, not guessed URLs. All ten production entry pages.
            selected=games if not mobile else [g for g in games if g['id']=='paradox']
            for g in selected:
                with page.expect_navigation(wait_until='domcontentloaded') as nav:
                    card(page,g['id']).get_by_role('button',name='Chơi ngay',exact=True).click()
                response=nav.value;assert response and response.ok and page.url.startswith(url+g['entry']),(g,page.url)
                print('PASS catalog launch',a.engine,'mobile' if mobile else 'desktop',g['id'],flush=True)
                lobby(page)
            assert page.evaluate("localStorage.getItem('xi:game:paradox:music')") is not None
            detail=card(page,'paradox').get_by_role('button',name='Chi tiết',exact=True)
            detail.scroll_into_view_if_needed();detail.click()
            dialog=page.locator('#gameDetail')
            try:
                dialog.wait_for(state='visible',timeout=5000)
                open_game=dialog.get_by_role('button',name='Mở trò chơi',exact=True)
                assert open_game.is_enabled()
                with page.expect_navigation(wait_until='domcontentloaded') as nav: open_game.click()
                assert nav.value and nav.value.ok and page.url.startswith(url+'games/paradox/index.html')
            except Exception:
                print('DETAIL DIAGNOSTICS',mobile,page.url,errors,page.locator('#gameDetail').get_attribute('open'),flush=True)
                page.screenshot(path=str(a.out/f'{a.engine}-detail-failure-{mobile}.png'),full_page=True)
                raise
            ctx.close()
        print('PASS worker blocked: ten PC launch URLs, mobile PARADOX, detail launcher and preserved storage',flush=True)
        ctx=b.new_context(viewport={'width':1280,'height':720},reduced_motion='reduce');page=ctx.new_page();page.set_default_timeout(90000);lobby(page)
        # Natural foreground activation in WebKit may need one normal navigation.
        import time
        deadline=time.monotonic()+100; next_navigation=time.monotonic()+5
        while time.monotonic()<deadline:
            status=page.evaluate('''async()=>{const r=await navigator.serviceWorker.getRegistration();return {controlled:navigator.serviceWorker.controller?.state==='activated',active:r?.active?.state,installing:!!r?.installing,waiting:!!r?.waiting}}''')
            if status['controlled']:break
            if status['active']=='activated' and not status['installing'] and not status['waiting'] and time.monotonic()>=next_navigation:
                lobby(page);next_navigation=time.monotonic()+10
            page.wait_for_timeout(500)
        else: raise AssertionError(('Worker not controlled',status))
        result=page.evaluate("""()=>new Promise(resolve=>{const c=new MessageChannel();c.port1.onmessage=e=>{c.port1.close();resolve(e.data)};navigator.serviceWorker.controller.postMessage({type:'VERSION'},[c.port2])})""")
        assert result['ok'] and result['value']['version']=='1.35.25';assert not hits,('ZIP requested automatically',hits)
        # A game without installed assets is available over verified network; no false offline marker.
        r=page.goto(url+'games/paradox/index.html',wait_until='domcontentloaded');assert r and r.ok
        assert 'PARADOX' in page.title();lobby(page)
        ctx.set_offline(True)
        r=page.goto(url,wait_until='domcontentloaded');assert r and r.ok and r.header_value('x-xi-shell-version')=='1.35.25'
        r=page.goto(url+'games/paradox/index.html',wait_until='domcontentloaded');assert r and r.status==503
        ctx.set_offline(False);lobby(page);assert card(page,'paradox').get_by_role('button',name='Chơi ngay',exact=True).is_enabled()
        print('PASS ZIP unavailable: exact worker activated; no 70 MB startup request; verified live fallback; real offline shell and safe unavailable game',flush=True)
        ctx.close();b.close()
finally: server.shutdown();server.server_close()


