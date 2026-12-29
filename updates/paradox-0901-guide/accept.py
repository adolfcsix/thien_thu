"""Guide smoke test against actual release assets; screenshots from Chromium/WebKit."""
import argparse, functools, http.server, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ap=argparse.ArgumentParser()
ap.add_argument('--engine',required=True,choices=['chromium','webkit'])
ap.add_argument('--site',required=True)
args=ap.parse_args()
out=Path('paradox-screenshots/guide');out.mkdir(parents=True,exist_ok=True)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(Path(args.site).resolve())))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/games/paradox/index.html'
try:
    with sync_playwright() as pw:
        browser=getattr(pw,args.engine).launch()
        for device,w,h,touch in [('mobile',844,390,True),('desktop',1280,720,False)]:
            ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1)
            page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            page.set_default_timeout(90000)
            page.goto(url,wait_until='domcontentloaded')
            page.wait_for_function("typeof __integration8919==='function' && pages.every(i=>i.complete&&i.naturalWidth)",timeout=90000)
            page.get_by_role('button',name='Bắt đầu với Tút',exact=True).click()
            page.evaluate("()=>{close();beginRoom(0);p={x:220,y:380};invalidate()}")
            page.locator('#menu').click()
            page.get_by_role('button',name='Hướng dẫn chơi',exact=True).click()
            for label,word in [('Explore','Dư ảnh'),('Devil','Điểm hồi sinh'),('Survival','Chế tạo')]:
                page.get_by_role('button',name=label,exact=True).click()
                expect(page.locator('#extra')).to_contain_text(word,ignore_case=True)
            page.screenshot(path=str(out/f'{args.engine}-{device}-host-guide.png'))
            page.get_by_role('button',name='Quay lại cài đặt',exact=True).click()
            page.locator('#survivalMode12').click()
            page.wait_for_function("__survivalHost12().ready")
            frame=page.locator('#survivalHost12 iframe').element_handle().content_frame()
            frame.locator('#lobbyPlay98').click()
            frame.wait_for_function("window.__survival && __survival.animation().ready && __survival.metrics().steps>0",timeout=90000)
            frame.locator('#pause').click()
            frame.locator('#guideOpen91').click()
            expect(frame.locator('#guidePanel91')).to_be_visible()
            for key,word in [('start','Ngày đầu tiên'),('controls','WASD'),('recover','+18 máu'),('craft','Công thức cơ bản'),('build','Đặt công trình'),('combat','Chip'),('save','Xuất bản sao')]:
                frame.locator(f'#guideTabs91 [data-guide={key}]').click()
                expect(frame.locator('#guideBody91')).to_contain_text(word)
                assert frame.locator(f'#guideTabs91 [data-guide={key}]').get_attribute('aria-pressed')=='true'
                if key=='craft':
                    assert frame.locator('.guide-recipe91').count()==10
                    assert frame.locator('.guide-recipe91').filter(has_text='Tấm nghỉ dã hành').count()==1
                    assert frame.locator('.guide-recipe91').filter(has_text='Áo hành trình').count()==1
                    assert frame.locator('.guide-recipe91').evaluate_all("rows=>rows.every(r=>r.querySelector('svg,img'))")
                    frame.get_by_text('Công thức cơ bản',exact=True).scroll_into_view_if_needed()
                    page.screenshot(path=str(out/f'{args.engine}-{device}-recipes.png'))
                if key=='recover':
                    assert frame.locator('.guide-food91').count()==6
                    page.screenshot(path=str(out/f'{args.engine}-{device}-recovery.png'))
            assert frame.evaluate("()=>[...document.querySelectorAll('#guideTabs91 button')].every(b=>b.getBoundingClientRect().height>=44)")
            if touch: frame.locator('#guideBack91').click()
            else: page.keyboard.press('Escape')
            expect(frame.locator('#guidePanel91')).to_be_hidden()
            expect(frame.locator('#mainMenu')).to_be_visible()
            frame.locator('#resume').click()
            expect(frame.locator('#menu')).to_be_hidden()
            assert not errors,errors
            ctx.close()
            print(f'PASS {args.engine} {device}: 3 host modes, seven survival topics, live recipes/food, back and resume')
        browser.close()
finally:
    server.shutdown()

