"""Real origin browser acceptance for v265 character switching and developer access."""
import argparse, functools, http.server, threading
from pathlib import Path
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser()
p.add_argument('--engine',required=True)
p.add_argument('--site',required=True)
a=p.parse_args()
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(Path(a.site).resolve())))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/games/huyen-anh/index.html'
with sync_playwright() as w:
    b=getattr(w,a.engine).launch()
    c=b.new_context(viewport={'width':844,'height':390},is_mobile=True,has_touch=True)
    page=c.new_page();page.set_default_timeout(15000);errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('dialog',lambda d:d.accept())
    page.goto(url)
    page.wait_for_function("window.HuyenAnhGame?.version==='265'")
    for i in [1,2,3,4,5,0]:
        page.locator('#launchRace83').select_option(str(i))
        with page.expect_navigation(wait_until='domcontentloaded'):
            page.locator('#launchStart83').click()
        page.wait_for_function("window.HuyenAnhGame?.version==='265' && progress29.race==="+str(i))
        assert page.evaluate('race')==i
    assert page.evaluate('Object.keys(progress29.profiles265).length')==5
    page.locator('#launchStart83').click()
    page.locator('#quickSettings265').click()
    page.locator('#developer265 button').first.click()
    page.locator('#developer265 input').fill('040804')
    page.get_by_role('button',name='Mở khóa',exact=True).click()
    before=page.evaluate('JSON.stringify(progress29.power73)')
    page.get_by_role('button',name='Hack: Tắt',exact=True).click()
    assert page.evaluate('activeDev265() && atlasMaps.length===418 && atlasMaps.every(m=>Travel54.allowed(expedition30,m))')
    assert page.evaluate('JSON.stringify(progress29.power73)')==before
    assert page.evaluate('Array.from({length:10},(_,i)=>Classic85.learned(i)).every(Boolean) && Classic85.data().levels.slice(1).every(x=>x===0)')
    assert page.evaluate('WildSkill50.spec(race,0).cost===0 && WildSkill50.spec(race,0).cool===0')
    page.get_by_role('button',name='Nhận Ngọc Rồng & vật phẩm hỗ trợ',exact=True).click()
    assert page.evaluate('progress29.arsenal.orbs.every(n=>n>=1)')
    page.get_by_label('Trang bị thử nghiệm').select_option('divine')
    page.get_by_role('button',name='Nhận trang bị đã chọn',exact=True).click()
    assert page.evaluate('progress29.arsenal.bag.some(e=>e.env97==="divine")')
    art=page.get_by_label('Võ học mở rộng');k=art.locator('option').first.get_attribute('value');art.select_option(k)
    page.get_by_role('button',name='Gán võ học nhanh',exact=True).click()
    assert page.evaluate('(k)=>progress29.academy162.slot===k && !progress29.academy162.learned.includes(k)',k)
    forms=page.get_by_label('Hình thái chủng tộc');i=forms.locator('option').first.get_attribute('value');forms.select_option(i)
    page.get_by_role('button',name='Kích hoạt hình thái',exact=True).click()
    assert page.evaluate('(i)=>expedition30.hunt49.wild50.form===Number(i)',i)
    page.locator('#quickSettings265').click()
    page.get_by_label('Điểm đến tàu').select_option(page.evaluate('atlasMaps.at(-1).id'))
    page.get_by_role('button',name='Tàu dịch chuyển',exact=True).click()
    assert page.evaluate('current29().id===atlasMaps.at(-1).id')
    assert page.evaluate('HuyenAnhGame.save().ok')
    page.reload(wait_until='domcontentloaded')
    page.wait_for_function("window.HuyenAnhGame?.version==='265'")
    assert page.evaluate('progress29.developer265 && Object.keys(progress29.profiles265).length===5')
    assert page.evaluate('(k)=>progress29.academy162.slot===k',k)
    assert not errors,errors
    print('PASS v265 real origin: six races, independent saves, developer access, stock, gear, arts, form, final map, reload')
    b.close()
server.shutdown()
