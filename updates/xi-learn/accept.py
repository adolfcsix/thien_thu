"""Real browser release gate for the independent XI LEARN utility."""
import argparse,functools,http.server,os,threading
from pathlib import Path
from playwright.sync_api import sync_playwright
ap=argparse.ArgumentParser();ap.add_argument('--engine',required=True);ap.add_argument('--site',required=True);args=ap.parse_args()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(Path(args.site).resolve())))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
try:
    with sync_playwright() as pw:
        b=getattr(pw,args.engine).launch(**({'executable_path':os.environ['XI_TEST_BROWSER']} if os.environ.get('XI_TEST_BROWSER') else {}))
        ctx=b.new_context(viewport={'width':390,'height':844},has_touch=True)
        page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url);page.locator('.xi-learn-card a').wait_for(state='attached')
        assert page.locator('.xi-learn-card a').get_attribute('href')=='learn/xi-learn/'
        # Verify actual settings controls recolor the lobby banner without touching the lesson UI.
        page.locator('#discover h2').wait_for()
        colors=[]
        for theme in ['autumn','jade','midnight','amethyst','ember','pearl']:
            page.locator('nav [data-view=settings]').click()
            page.locator('#themeChoices button[data-theme='+theme+']').click()
            page.locator('nav [data-view=discover]').click()
            assert page.locator('html').get_attribute('data-theme')==theme
            values=page.evaluate("""()=>{const c=document.querySelector('.xi-learn-card'),a=c.querySelector('a'),probe=document.createElement('span');probe.style.color='var(--gold)';c.append(probe);const expected=getComputedStyle(probe).color;probe.remove();return [getComputedStyle(a).backgroundColor,expected,getComputedStyle(c).backgroundImage]}""")
            assert values[0]==values[1],(theme,values)
            colors.append((values[0],values[2]))
            for width in [320,390]:
                page.set_viewport_size({'width':width,'height':844})
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert len(set(colors))==6,colors
        page.locator('nav [data-view=settings]').click()
        page.locator('#themeChoices button[data-theme=autumn]').click()
        page.locator('nav [data-view=discover]').click()
        print('PASS XI LEARN banner responds to all six Xi Universe themes')
        page.locator('#discover .browse-heading ~ .xi-learning').get_by_role('link',name='Mở XI LEARN').click()
        page.get_by_text('Bản 0.185',exact=True).wait_for()
        page.wait_for_function("document.querySelector('#status').textContent.includes('Đã lưu')",timeout=120000)
        page.wait_for_function("navigator.serviceWorker.controller?.scriptURL.endsWith('/learn/xi-learn/sw.js') && navigator.serviceWorker.controller.state==='activated'",timeout=120000)
        page.get_by_text('Bắt đầu học',exact=True).click()
        page.wait_for_function("typeof offset185!=='undefined' && !!document.querySelector('main')",timeout=60000)
        assert page.evaluate("LANG80.length===6&&ITEMS181.filter(q=>q.skill==='family').length===6")
        assert page.evaluate("!!document.querySelector('.xi-release-return')")
        assert page.evaluate("LANG80.every(c=>total48(c)>offset185[c]*2)")
        page.evaluate("change48('en');begin48(offset185.en*2)")
        assert page.evaluate("""()=>{let r=extra48,n=0;while(r.mode==='quiz'){if(n>20)throw Error('loop');let q=r.qs[r.queue[0]],k=actualKind48(r,q);if(k==='listen'||k==='speak'){skipMedia48(k);continue}update48(expected48(q,k));check48();if(!r.ok)throw Error('answer');next48();n++}return n}""")>0
        assert page.evaluate("record48('en').completed[offset185.en*2]===true && !!validateBackup47(JSON.parse(localStorage.getItem('xi-learn-v1')))")
        page.reload(wait_until='domcontentloaded')
        page.wait_for_function("typeof record48==='function' && typeof offset185!=='undefined'",timeout=60000)
        assert page.evaluate("record48('en').completed[offset185.en*2]===true")
        ctx.set_offline(True)
        page.goto(url+'learn/xi-learn/')
        page.get_by_text('Bắt đầu học',exact=True).click()
        page.wait_for_function("typeof record48==='function' && typeof offset185!=='undefined'",timeout=60000)
        assert page.evaluate("record48('en').completed[offset185.en*2]===true")
        for width in [320,390]:
            page.set_viewport_size({'width':width,'height':844})
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert not errors,errors
        b.close()
finally:server.shutdown()
print('PASS XI LEARN real localStorage, reload, offline launch and progress')
