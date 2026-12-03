"""Real browser gate for PARADOX Early Access, without changing main catalog."""
import argparse,functools,http.server,threading
from pathlib import Path
from playwright.sync_api import sync_playwright
ap=argparse.ArgumentParser();ap.add_argument('--engine',required=True);ap.add_argument('--site',required=True);args=ap.parse_args()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(Path(args.site).resolve())))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
try:
    with sync_playwright() as pw:
        browser=getattr(pw,args.engine).launch()
        ctx=browser.new_context(viewport={'width':390,'height':844},has_touch=True)
        page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url,wait_until='domcontentloaded')
        card=page.locator('.xi-paradox-preview a')
        card.wait_for()
        # The five spotlight entries are permanent, while all new games go into the grid.
        assert page.locator('#spotDots button').count()==5
        assert page.locator('#spotDots button').evaluate_all("(nodes)=>nodes.map(n=>n.dataset.slide)")==['legacy','cubiq','block-nova','feather-fury','ky-vien']
        assert page.locator('#spotIndex').inner_text().endswith(' / 5')
        assert page.locator('#featured > article').count()==10
        assert page.locator('#featured > article:last-child').get_attribute('data-game-id')=='paradox'
        assert page.locator('#discover > .xi-learning').count()==1
        assert page.locator('#discover > .xi-paradox-preview').count()==0
        for width in [320,390,430]:
            page.set_viewport_size({'width':width,'height':844})
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            assert page.locator('#spotDots button').evaluate_all("(nodes)=>new Set(nodes.map(n=>Math.round(n.getBoundingClientRect().top))).size===1")
        page.locator('#gameSearch').fill('PARADOX')
        assert page.locator('#featured > article').count()==1
        assert page.locator('#featured > article').get_attribute('data-game-id')=='paradox'
        assert page.locator('#noGames').is_hidden()
        page.locator('#gameSearch').fill('')
        page.locator('#collections [data-collection=puzzle]').click()
        assert card.is_visible()
        page.locator('#collections [data-collection=all]').click()
        assert page.locator('#featured > article:last-child').get_attribute('data-game-id')=='paradox'
        page.set_viewport_size({'width':390,'height':844})
        page.wait_for_function("document.querySelector('.paradox-preview-cover')?.naturalWidth===1200")
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        assert card.get_attribute('href')=='preview/paradox/'
        page.wait_for_function("navigator.serviceWorker.controller && navigator.serviceWorker.controller.scriptURL.endsWith('/sw.js')",timeout=120000)
        page.set_viewport_size({'width':926,'height':428})
        card.click()
        page.wait_for_function("typeof TOTAL!=='undefined' && TOTAL===27 && typeof pages!=='undefined' && pages.every(i=>i.complete&&i.naturalWidth)",timeout=90000)
        page.wait_for_function("navigator.serviceWorker.controller && navigator.serviceWorker.controller.scriptURL.endsWith('/preview/paradox/sw.js')",timeout=120000)
        # Test persistence through the actual browser storage, not a mock.
        page.evaluate("()=>{progress=26;saveProgress()}")
        assert page.evaluate("JSON.parse(localStorage.getItem('paradox-chapter10')).progress") == 26
        page.wait_for_function("typeof idleAssets29!=='undefined' && Object.values(idleAssets29).every(a=>a.ready)",timeout=90000)
        ctx.set_offline(True)
        page.reload(wait_until='domcontentloaded')
        page.wait_for_function("typeof TOTAL!=='undefined' && TOTAL===27 && progress===26 && pages.every(i=>i.complete&&i.naturalWidth)",timeout=90000)
        # A real offline launch must expose the return action on the integrated path.
        if page.locator('#close').is_visible():page.locator('#close').click()
        page.locator('#menu').click()
        page.get_by_role('button',name='Về sảnh Xi Universe',exact=True).click()
        page.locator('.xi-paradox-preview a').wait_for()
        page.wait_for_function("document.querySelector('.paradox-preview-cover')?.naturalWidth===1200")
        assert not errors,errors
        browser.close()
finally:server.shutdown()
print('PASS PARADOX real lobby launch, atlas initialization, isolated offline cache, progress reload and return.')
