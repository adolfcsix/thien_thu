"""Verify PARADOX's standard Xi controls, offline resources and preview save migration."""
import argparse
import functools
import http.server
import os
from pathlib import Path
import threading

from playwright.sync_api import expect, sync_playwright

parser = argparse.ArgumentParser()
parser.add_argument('--engine', choices=['chromium', 'webkit'], required=True)
parser.add_argument('--site', type=Path, required=True)
args = parser.parse_args()

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass

server = http.server.ThreadingHTTPServer(
    ('127.0.0.1', 0), functools.partial(QuietHandler, directory=args.site.resolve()))
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{server.server_port}/'

try:
    with sync_playwright() as pw:
        options = {}
        if executable := os.environ.get('XI_TEST_BROWSER'):
            options['executable_path'] = executable
        browser = getattr(pw, args.engine).launch(**options)
        ctx = browser.new_context(viewport={'width':390,'height':844}, has_touch=True, reduced_motion='reduce')
        ctx.add_init_script("""if(window.AudioBufferSourceNode){
          const original = AudioBufferSourceNode.prototype.start;
          window.paradoxLoops = [];
          AudioBufferSourceNode.prototype.start = function(...args) {
            const result = original.apply(this,args);
            if (this.loop && this.buffer?.duration>150) window.paradoxLoops.push(this);
            return result;
          };
        }""")
        page = ctx.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(url, wait_until='domcontentloaded')
        card = page.locator('#featured article[data-game-id=paradox]')
        play = card.get_by_role('button', name='Chơi ngay', exact=True)
        manage = card.get_by_role('button', name='Quản lý', exact=True)
        detail = card.get_by_role('button', name='Chi tiết', exact=True)
        expect(card).to_be_visible(timeout=60000)
        assert page.locator('#spotDots button').evaluate_all(
            'nodes=>nodes.map(node=>node.dataset.slide)') == ['legacy','cubiq','block-nova','feather-fury','ky-vien']
        expect(page.locator('#featured > article')).to_have_count(10)
        expect(page.locator('#discover > .xi-learning')).to_have_count(1)
        expect(card.locator('.cover-label')).to_have_text('Early Access')
        for width in [320, 390, 430]:
            page.set_viewport_size({'width':width,'height':844})
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert page.locator('#spotDots button').evaluate_all(
                'nodes=>new Set(nodes.map(node=>Math.round(node.getBoundingClientRect().top))).size===1')
            page.wait_for_function("""()=>{
              const buttons=[...document.querySelectorAll('#featured [data-game-id=paradox] .actions button')];
              return buttons.length===4&&buttons.slice(0,3).every(button=>button.getBoundingClientRect().height>=44);
            }""")
        page.locator('#gameSearch').fill('PARADOX')
        expect(page.locator('#featured > article')).to_have_count(1)
        expect(card).to_be_visible()
        page.locator('#gameSearch').fill('')
        page.locator('#collections [data-collection=puzzle]').click()
        expect(card).to_be_visible()
        detail.click()
        dialog = page.locator('#gameDetail')
        expect(dialog).to_be_visible()
        expect(page.locator('#gameDetailTitle')).to_have_text('PARADOX')
        expect(page.locator('#gameDetailGuide h3')).to_have_text(['Mục tiêu','Điều khiển','Vòng thời gian','Tiến trình'])
        page.locator('#gameDetailClose').click()
        manage.click()
        row = page.locator('#libraryGames article[data-game-id=paradox]')
        expect(row).to_have_class('game-row managed-game')
        expect(row.get_by_role('button',name='Tải offline',exact=True)).to_be_enabled(timeout=120000)
        row.get_by_role('button',name='Tải offline',exact=True).click()
        expect(row.locator('.status')).to_contain_text('Sẵn sàng offline', timeout=120000)

        # Adopt existing preview data during the first managed launch.
        page.evaluate("""()=>localStorage.setItem('paradox-chapter10',JSON.stringify({progress:25,results:{}}))""")
        page.get_by_role('button',name='Khám phá',exact=True).click()
        page.set_viewport_size({'width':926,'height':428})
        ctx.set_offline(True)
        play.click()
        page.wait_for_url('**/games/paradox/index.html',timeout=90000)
        page.wait_for_function("""typeof TOTAL!=='undefined' && TOTAL===27 && progress===25
          && pages.every(image=>image.complete&&image.naturalWidth)""",timeout=90000)
        assert page.evaluate("navigator.serviceWorker.controller.scriptURL.endsWith('/sw.js')")
        if page.locator('#close').is_visible():
            page.locator('#close').click()
        page.locator('#menu').click()
        music = page.locator('#paradox-music')
        expect(music).to_be_visible()
        expect(page.get_by_role('button',name='Bật mưa',exact=True)).to_have_count(0)
        expect(page.get_by_role('button',name='Tắt mưa',exact=True)).to_have_count(0)
        page.wait_for_function("paradoxLoops.length===1 && paradoxLoops[0].context.state==='running'",timeout=30000)
        page.get_by_role('button',name='Nhịp chơi: Tự do',exact=True).click()
        assert page.evaluate("paradoxLoops.length===1 && paradoxLoops[0].loopStart===0.25 && paradoxLoops[0].loopEnd===156.69")
        slider=music.get_by_role('slider')
        slider.fill('28')
        music.get_by_role('button',name='Nhạc nền: Bật',exact=True).click()
        assert page.evaluate("JSON.parse(localStorage.getItem('xi:game:paradox:music'))")=={'enabled':False,'volume':0.28}
        page.locator('#close').click()
        page.evaluate('()=>{progress=26;saveProgress()}')
        key = 'xi:game:paradox:paradox-chapter10'
        assert page.evaluate("key=>JSON.parse(localStorage.getItem(key)).progress",key) == 26
        assert page.evaluate("JSON.parse(localStorage.getItem('paradox-chapter10')).progress") == 25
        page.reload(wait_until='domcontentloaded')
        page.wait_for_function('typeof progress!=="undefined" && progress===26',timeout=90000)
        if page.locator('#close').is_visible():
            page.locator('#close').click()
        page.locator('#menu').click()
        expect(music.get_by_role('button',name='Nhạc nền: Tắt',exact=True)).to_be_visible()
        expect(music.get_by_role('slider')).to_have_value('28')
        assert page.evaluate("paradoxLoops.length===0")
        page.get_by_role('button',name='Về sảnh Xi Universe',exact=True).click()
        expect(card).to_be_visible()
        expect(card.locator('.status')).to_contain_text('Sẵn sàng offline')
        manage.click()
        row.get_by_role('button',name='Gỡ tài nguyên',exact=True).click()
        removal = page.locator('#resourceDialog')
        expect(removal).to_be_visible()
        removal.locator('button[value=remove]').click()
        expect(row.locator('.status')).to_contain_text('Chưa tải offline', timeout=120000)
        assert page.evaluate("key=>JSON.parse(localStorage.getItem(key)).progress",key) == 26

        ctx.set_offline(False)
        page.goto(url+'preview/paradox/')
        page.wait_for_url('**/?game=paradox')
        expect(card).to_be_visible()
        expect(play).to_be_enabled(timeout=120000)
        play.click()
        page.wait_for_url('**/games/paradox/index.html', timeout=90000)
        page.wait_for_function('typeof progress!=="undefined" && progress===26',timeout=90000)
        assert not errors, errors
        browser.close()
finally:
    server.shutdown()
    server.server_close()

print('PASS PARADOX standard controls, offline download/removal, preview save migration, reinstall and return.')
