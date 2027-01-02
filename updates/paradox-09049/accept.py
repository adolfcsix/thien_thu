"""S0.90.44 managed browser gate. Original Explore/Devil and real Survival lobby, lifecycle, saves and offline."""
import argparse, functools, http.server, json, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ap=argparse.ArgumentParser()
ap.add_argument('--engine',required=True,choices=['chromium','webkit'])
ap.add_argument('--site',required=True)
ap.add_argument('--screenshots',default='paradox-screenshots')
args=ap.parse_args()
out=Path(args.screenshots);out.mkdir(parents=True,exist_ok=True)
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(Path(args.site).resolve())))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
ns='xi:game:paradox:'
results=[]
def saved(page,key):
    return page.evaluate('(key)=>localStorage.getItem(key)',ns+key)
def snap(page,name):
    page.screenshot(path=str(out/f'{args.engine}-{name}.png'),timeout=30000)
def wait(page,expr):
    page.wait_for_function(expr,timeout=90000)
def hold(page,key,ms=280):
    page.keyboard.down(key)
    page.wait_for_timeout(ms)
    page.keyboard.up(key)
try:
    with sync_playwright() as pw:
        browser=getattr(pw,args.engine).launch()
        for name,w,h,touch in [('mobile',844,390,True),('desktop',1280,720,False)]:
            ctx=browser.new_context(viewport={'width':w,'height':h},has_touch=touch,device_scale_factor=1)
            ctx.add_init_script("""if(window.AudioBufferSourceNode){const orig=AudioBufferSourceNode.prototype.start;window.__qaMusic=[];AudioBufferSourceNode.prototype.start=function(...a){const r=orig.apply(this,a);if(this.loop&&this.buffer?.duration>150)window.__qaMusic.push(this);return r}}""")
            page=ctx.new_page();errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.set_default_timeout(90000)
            page.goto(url,wait_until='domcontentloaded')
            card=page.locator('#featured [data-game-id=paradox]')
            card.wait_for()
            assert '0.90.49' in card.inner_text(),card.inner_text()
            assert page.locator('#spotDots button').count()==5
            wait(page,"navigator.serviceWorker.controller && navigator.serviceWorker.controller.scriptURL.endsWith('/sw.js')")
            page.evaluate("(ns)=>localStorage.setItem(ns+'paradox-trials41',JSON.stringify({unlocked:21,deaths:19,best:{20:{seconds:78.3,deaths:2}}}))",ns)
            old=saved(page,'paradox-trials41')
            snap(page,name+'-hub')
            play=card.get_by_role('button',name='Chơi ngay',exact=True)
            expect(play).to_be_enabled(timeout=120000)
            if touch: play.tap()
            else: play.click()
            page.wait_for_url('**/games/paradox/index.html')
            wait(page,"typeof __integration8919==='function' && pages.every(i=>i.complete&&i.naturalWidth)")
            assert page.evaluate("(()=>{const x=__integration8919();return x.exploreCount===34&&x.devilCount===30&&trial41.unlocked===21&&trial41.totalDeaths===19})()")
            assert saved(page,'paradox-trials41')==old
            assert saved(page,'paradox-trials41-recovery21') is None
            page.get_by_role('button',name='Bắt đầu với Tút',exact=True).click()
            assert saved(page,'paradox-character40')=='tut'
            # Real keyboard input after a deterministic room fixture.
            page.evaluate("()=>{close();beginRoom(0);p={x:220,y:380};invalidate()}")
            x=page.evaluate('__test().p.x')
            hold(page,'ArrowRight')
            assert page.evaluate('__test().p.x')>x
            snap(page,name+'-explore')
            if touch:
                page.set_viewport_size({'width':390,'height':844})
                wait(page,"__landscape29.blocked()&&!__integration8919().legacyRaf")
                expect(page.locator('#portrait')).to_be_visible()
                oldpos=page.evaluate('__test().p')
                hold(page,'ArrowRight',250)
                assert page.evaluate('__test().p')==oldpos
                snap(page,name+'-explore-rotate-required')
                page.set_viewport_size({'width':w,'height':h})
                wait(page,"!__landscape29.blocked()&&__integration8919().legacyRaf")
                expect(page.locator('#portrait')).to_be_hidden()

            page.locator('#menu').click()
            expect(page.locator('.modeRing122')).to_be_visible()
            page.locator('.modeControls122 button').last.click()
            assert page.locator('#modeEnter122').get_attribute('aria-label')=='Chơi Devil Mode'
            page.locator('.modeControls122 button').first.click()
            assert page.locator('#modeEnter122').get_attribute('aria-label')=='Chơi Khám phá'
            # Measure actual hit boxes after their CSS transition. No action may overlap another.
            page.wait_for_timeout(260)
            boxes=page.locator('.modeSlot122:not([hidden]),#modeEnter122').evaluate_all('(els)=>els.map(e=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height}})')
            assert len(boxes)==5 and all(b['w']>=44 and b['h']>=44 for b in boxes),boxes
            for i,a in enumerate(boxes):
                for b in boxes[i+1:]:
                    assert min(a['x']+a['w'],b['x']+b['w'])<=max(a['x'],b['x'])+0.5 or min(a['y']+a['h'],b['y']+b['h'])<=max(a['y'],b['y'])+0.5,boxes
            active=page.locator('.modeSlot122[aria-pressed=true]').bounding_box()
            x,y=active['x']+active['width']/2,active['y']+active['height']/2
            page.mouse.move(x,y);page.mouse.down();page.mouse.move(x-65,y,steps=6);page.mouse.up()
            assert page.locator('#modeEnter122').get_attribute('aria-label')=='Chơi Devil Mode'
            page.locator('.modeControls122 button').first.click()
            assert page.locator('#modeEnter122').get_attribute('aria-label')=='Chơi Khám phá'
            page.wait_for_timeout(260)
            snap(page,name+'-mode-wheel')
            music=page.locator('#paradox-music')
            expect(music.get_by_role('button',name='Nhạc nền: Bật')).to_be_visible()
            wait(page,"window.__qaMusic?.length===1&&__qaMusic[0].context.state==='running'")
            music.get_by_role('slider').fill('31')
            assert json.loads(saved(page,'music'))['volume']==.31
            music.get_by_role('button',name='Nhạc nền: Bật').click()
            assert json.loads(saved(page,'music'))['enabled'] is False
            music.get_by_role('button',name='Nhạc nền: Tắt').click()
            wait(page,"__qaMusic.length===1&&__qaMusic[0].context.state==='running'")
            page.get_by_role('button',name='Devil Mode',exact=True).click()
            assert page.locator('#modeEnter122').get_attribute('aria-label')=='Chơi Devil Mode'
            page.locator('#modeEnter122').click()
            assert page.get_by_role('button',name='22 · Vực đá có nhịp',exact=True).is_enabled()
            assert page.get_by_role('button',name='23 · Gai dưới chân',exact=True).is_disabled()
            page.get_by_role('button',name='01 · Sàn không đáng tin',exact=True).click()
            expect(page.locator('#trial41')).to_be_visible()
            x=page.evaluate('__integration8919().trialX')
            if touch:
                b=page.locator('[data-trial=right]').bounding_box()
                page.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2);page.mouse.down();page.wait_for_timeout(180);page.mouse.up()
            else:hold(page,'ArrowRight',180)
            assert page.evaluate('__integration8919().trialX')>x
            hold(page,'ArrowUp',100)
            assert page.evaluate('__integration8919().trialY')<page.evaluate('floor41')
            snap(page,name+'-devil')
            if touch:
                page.set_viewport_size({'width':390,'height':844})
                wait(page,"__landscape29.blocked()&&!__integration8919().trialRaf")
                oldtrial=page.evaluate('__integration8919().trialClock')
                hold(page,'ArrowRight',250)
                assert page.evaluate('__integration8919().trialClock')==oldtrial
                page.set_viewport_size({'width':w,'height':h})
                wait(page,"!__landscape29.blocked()&&__integration8919().trialRaf")

            page.locator('[data-trial=leave]').click()
            assert saved(page,'paradox-trials41-recovery21') is None
            assert saved(page,'paradox-trials41')==old
            assert page.evaluate('__qaMusic.length===1')
            page.locator('#menu').click()
            def lobby_ui(fr, role):
                expect(fr.locator('#lobby98')).to_be_visible()
                fr.locator('#lobby98').evaluate('(e)=>e.scrollTop=0')
                if touch:
                    for target in ['#lobbyPlay98','#lobbyJourneyBtn98','#lobbyGuide98','#lobbySettings98']:
                        rect=fr.locator(target).bounding_box()
                        assert rect and rect['height']>=44 and rect['y']>=0 and rect['y']+rect['height']<=h+1,(target,rect)
                # Real-browser geometry regression with actual game and selected role.
                if role=='tut':
                    for vw,vh in [(667,375),(844,390),(932,430),(1024,600),(1280,720),(1366,768),(640,360)]:
                        page.set_viewport_size({'width':vw,'height':vh})
                        fr.locator('#lobby98').evaluate('(e)=>e.scrollTop=0')
                        page.wait_for_timeout(80)
                        geometry=fr.evaluate("""() => {
                          const root=document.querySelector('#lobby98'),q=s=>root.querySelector(s),rr=e=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,right:r.right,bottom:r.bottom}};
                          return {client:root.clientWidth,scroll:root.scrollWidth,header:rr(q('.lobbyHead98')),brand:rr(q('.lobbyBrand98')),utilities:rr(q('.lobbyUtilities29')),
                            tabs:[...q('.lobbyHead98 nav').querySelectorAll('button')].map(rr),
                            cards:[...q('#lobbyCharacters98').querySelectorAll('button')].map(rr),roster:rr(q('#lobbyCharacters98')),
                            portraits:[...q('#lobbyCharacters98').querySelectorAll('.rolePortrait134')].map(e=>[rr(e),rr(e.querySelector('img'))]),
                            identities:[...q('#lobbyCharacters98').querySelectorAll('button')].map(e=>[rr(e.querySelector('.roleIdentity141')),rr(e.querySelector('.roleBody134 small')),rr(e.querySelector('.rolePortrait134')),rr(e.querySelector('.roleForm134'))]),
                            meter:q('#lobbyJourneyMeter141').style.width, journey:q('#lobbyJourney98').textContent,
                            ready:[...q('.readyGrid132').querySelectorAll('button')].map(rr),worldRoutes:[...q('.worldRoutes142').querySelectorAll('button')].map(rr),
                            cta:rr(q('#lobbyPlay98')),quick:[...q('.lobbyLinks98').querySelectorAll('button:not([hidden])')].map(rr)};
                        }""")
                        def contains(outer,inner,slop=2):
                            return inner['x']>=outer['x']-slop and inner['right']<=outer['right']+slop and inner['y']>=outer['y']-slop and inner['bottom']<=outer['bottom']+slop
                        assert geometry['scroll']<=geometry['client']+1,(vw,vh,geometry)
                        assert len(geometry['tabs'])==5 and len(geometry['ready'])==4,geometry
                        for tab in geometry['tabs']:
                            assert tab['w']>=43.9 and tab['h']>=44 and contains(geometry['header'],tab),(vw,vh,geometry)
                        assert all(abs(t['y']-geometry['tabs'][0]['y'])<1 for t in geometry['tabs']),(vw,vh,geometry)
                        for tab in geometry['tabs']:
                            for other in [geometry['brand'],geometry['utilities']]:
                                assert tab['right']<=other['x']+1 or tab['x']>=other['right']-1 or tab['bottom']<=other['y']+1 or tab['y']>=other['bottom']-1,(vw,vh,geometry)
                        for card in geometry['cards']:
                            assert card['w']>=44 and card['h']>=44 and contains(geometry['roster'],card),(vw,vh,geometry)
                        for portrait,img in geometry['portraits']:
                            assert contains(portrait,img),(vw,vh,geometry)
                        for identity,status,portrait,form in geometry['identities']:
                            assert contains(identity,form),(vw,vh,geometry)
                            assert identity['right']<=status['x']+1 or status['right']<=identity['x']+1 or identity['bottom']<=status['y']+1 or status['bottom']<=identity['y']+1,(vw,vh,geometry)
                            assert form['right']<=portrait['x']+1 or portrait['right']<=form['x']+1 or form['bottom']<=portrait['y']+1 or portrait['bottom']<=form['y']+1,(vw,vh,geometry)
                        assert abs(float(geometry['meter'].rstrip('%'))-int(geometry['journey'].split('/')[0])/12*100)<.001,(vw,vh,geometry)
                        assert all(abs(r['w']-geometry['ready'][0]['w'])<2 and r['h']>=44 for r in geometry['ready']),(vw,vh,geometry)
                        assert geometry['cta']['h']>=44 and geometry['cta']['bottom']<=vh+1,(vw,vh,geometry)
                        assert len(geometry['worldRoutes'])==2
                        for route in geometry['worldRoutes']:
                            assert route['w']>=44 and route['h']>=44 and route['bottom']<=vh+1,(vw,vh,geometry)
                            cta=geometry['cta']
                            assert route['right']<=cta['x']+1 or cta['right']<=route['x']+1 or route['bottom']<=cta['y']+1 or cta['bottom']<=route['y']+1,(vw,vh,geometry)

                        if vw==844 and vh==390:
                            assert all(t['bottom']<=vh+1 and t['h']>=44 for t in geometry['quick']),(vw,vh,geometry)
                        fr.locator('#lobby98').evaluate('(e)=>e.scrollTop=e.scrollHeight')
                        assert fr.locator('.lobbyHead98').bounding_box()['y']<=2,(vw,vh)
                        fr.locator('#lobby98').evaluate('(e)=>e.scrollTop=0')
                        snap(page,name+'-layout-'+str(vw)+'x'+str(vh))
                        # All destination panels share the same header and must remain navigable.
                        if vw==844 and vh==390:
                            for tab,panel in [('lobbyTreeTab98','lobbyTree98'),('lobbyBaseTab138','lobbyBase138'),('lobbyWorldTab99','lobbyWorld99'),('lobbyCodexTab124','lobbyCodex124')]:
                                fr.locator('#'+tab).click()
                                expect(fr.locator('#'+panel)).to_be_visible()
                                expect(fr.locator('#'+tab)).to_have_attribute('aria-pressed','true')
                                assert fr.evaluate("document.querySelector('#lobby98').scrollWidth<=document.querySelector('#lobby98').clientWidth+1"),panel
                                snap(page,name+'-modern-'+panel)
                            fr.locator('#lobbyHomeTab98').click()

                    page.set_viewport_size({'width':w,'height':h})
                    fr.locator('#lobby98').evaluate('(e)=>e.scrollTop=0')
                expect(fr.locator('#lobbyCharacters98 .rolePortrait134')).to_have_count(2)
                expect(fr.locator('#lobbyCharacters98 .roleStats134')).to_have_count(2)
                cards=fr.locator('#lobbyCharacters98 button[data-character]')
                for i in range(2):
                    bounds=cards.nth(i).bounding_box()
                    assert bounds and bounds['width']>=44 and bounds['height']>=44,bounds
                if not touch:
                    active=fr.locator('#lobbyCharacters98 [aria-pressed=true]')
                    active.press('ArrowDown')
                    assert fr.evaluate("document.activeElement.dataset.character")!=role
                    assert fr.evaluate("__survival.roster().id")==role
                    active.press('ArrowRight')
                    assert fr.evaluate("document.activeElement.dataset.character")!=role
                    assert fr.evaluate("__survival.roster().id")==role
                snap(page,name+'-roster-gallery-'+role)
                snap(page,name+'-lobby-'+role)
                assert fr.evaluate("getComputedStyle(document.querySelector('.lobbyScene29')).backgroundImage.includes('data:image/webp;base64,')")
                expect(fr.locator('#lobbySeasonDay137')).to_contain_text('/7')
                assert 1<=int(fr.locator('#lobbySeasonMeterTrack137').get_attribute('aria-valuenow'))<=7
                expect(fr.locator('#lobbySeasonMeter137')).to_be_visible()
                caps={'hp':90,'food':125,'san':140} if role=='chip' else {'hp':120,'food':150,'san':110}
                vital=fr.evaluate('__survival.vitals131()')
                assert vital['max']==caps,(role,vital)
                for stat,field in [('hp','lobbyHp124'),('food','lobbyFood124'),('san','lobbySan124')]:
                    assert fr.locator('#'+field).inner_text().endswith('/'+str(caps[stat]))
                    assert fr.locator('#'+field+'Bar').locator('..').get_attribute('aria-valuemax')==str(caps[stat])
                    assert abs(vital['percent'][stat]-fr.evaluate('__survival.snapshot()')[stat])<0.000001
                assert fr.locator('#lobbyBag124').inner_text()
                state=fr.evaluate('__survival.snapshot()')
                old_saves=[saved(page,'survival'),saved(page,'survival-chip')]
                # The new world-menu shortcuts only navigate; do not create a world or touch saves.
                for route,panel,target in [('lobbyArchive142','worldStorage123','worldStorageTab123'),('lobbyNewWorld142','worldCreate99','worldCreateTab99')]:
                    fr.locator('#'+route).click()
                    expect(fr.locator('#'+panel)).to_be_visible()
                    expect(fr.locator('#'+target)).to_have_attribute('aria-pressed','true')
                    assert fr.evaluate("document.activeElement.id")==target
                    assert fr.evaluate('__survival.snapshot()')==state
                    assert [saved(page,'survival'),saved(page,'survival-chip')]==old_saves
                    assert not fr.evaluate('__survival.metrics().raf')
                    snap(page,name+'-trailhead-'+route+'-'+role)
                    fr.locator('#lobbyHomeTab98').click()
                # S0.90.44: header settings on every section and one-click seasonal preparation.
                expect(fr.locator('#lobbySaveState29')).to_be_visible()
                expect(fr.locator('#lobbyHeaderRole29')).to_have_text('Chip' if role=='chip' else 'Tút')
                expect(fr.locator('#lobbySettings98')).to_have_count(1)
                assert fr.evaluate("document.querySelector('#lobby98').scrollWidth<=document.querySelector('#lobby98').clientWidth+1")
                if touch:
                    rect=fr.locator('#lobbyPrepare29').bounding_box()
                    assert rect and rect['height']>=44 and rect['y']>=0 and rect['y']+rect['height']<=h+1,rect
                fr.locator('#lobbyPrepare29').click()
                expect(fr.locator('#worldPlan99')).to_be_visible()
                expect(fr.locator('#worldStorage123')).to_be_hidden()
                expect(fr.locator('#worldPlanTab99')).to_have_attribute('aria-pressed','true')
                expect(fr.locator('#lobbySettings98')).to_be_visible()
                fr.locator('#lobbySettings98').click()
                expect(fr.locator('#menuTitle122')).to_have_text('Cài đặt')
                fr.locator('#menuClose122').click()
                expect(fr.locator('#lobby98')).to_be_visible()
                expect(fr.locator('#worldPlan99')).to_be_visible()
                assert fr.evaluate("document.activeElement.id==='lobbySettings98'")
                snap(page,name+'-expedition-preparation-'+role)
                fr.locator('#lobbyHomeTab98').click()
                if not touch:
                    fr.locator('#lobbyHomeTab98').press('ArrowRight')
                    expect(fr.locator('#lobbyTree98')).to_be_visible()
                    assert fr.evaluate("document.activeElement.id==='lobbyTreeTab98'")
                    fr.locator('#lobbyTreeTab98').press('Home')
                    expect(fr.locator('#lobbyHome98')).to_be_visible()
                assert fr.evaluate('__survival.snapshot()')==state
                assert [saved(page,'survival'),saved(page,'survival-chip')]==old_saves
                assert not fr.evaluate('__survival.metrics().raf')
                snap(page,name+'-expedition-lobby-'+role)
                # Readiness is an inspect-only dashboard, including actual cap and condition.
                fr.locator('#lobbyReadyJump132').click()
                expect(fr.locator('#lobbyReady132')).to_be_visible()
                assert fr.locator('#readyFoodValue132').inner_text()
                expect(fr.locator('#readyCondition133')).to_be_visible()
                assert fr.locator('#readyConditionTitle133').inner_text()
                assert fr.locator('#readyConditionDetail133').inner_text()
                assert fr.evaluate('__survival.conditions133().sick')==0
                assert fr.locator('#readyLightValue132').inner_text()
                assert fr.locator('#readyGearValue132').inner_text()
                assert fr.locator('#readyForecast132').inner_text()
                assert fr.evaluate("document.querySelector('#lobbyReady132').scrollWidth<=document.querySelector('#lobbyReady132').clientWidth+1")
                snap(page,name+'-readiness-'+role)
                fr.locator('#readyMedicine134').click()
                expect(fr.locator('#codexTabs124 [data-category=medicine]')).to_have_attribute('aria-pressed','true')
                expect(fr.locator('#codexGrid124 article')).to_have_count(12)
                expect(fr.locator('#codexGrid124')).to_contain_text('Băng bạc sương')
                expect(fr.locator('#codexGrid124')).to_contain_text('Dược sương hồi phục')
                expect(fr.locator('#codexGrid124')).to_contain_text('Thuốc giải thanh độc')
                expect(fr.locator('#codexGrid124')).to_contain_text('Lá bạc sương')
                snap(page,name+'-apothecary-'+role)
                fr.locator('#lobbyHomeTab98').click()
                fr.locator('#readyFood132').click()
                expect(fr.locator('#codexTabs124 [data-category=inventory]')).to_have_attribute('aria-pressed','true')
                fr.locator('#lobbyHomeTab98').click()
                fr.locator('#readyLight132').click()
                expect(fr.locator('#codexSearch124')).to_have_value('Đuốc')
                expect(fr.locator('#codexTabs124 [data-category=recipes]')).to_have_attribute('aria-pressed','true')
                fr.locator('#lobbyHomeTab98').click()
                fr.locator('#readyGear132').click()
                expect(fr.locator('#codexTabs124 [data-category=gear]')).to_have_attribute('aria-pressed','true')
                expect(fr.locator('#gearWorkshop137')).to_be_visible()
                expect(fr.locator('#gearSlots137 .gearSlot137')).to_have_count(3)
                assert fr.locator('#gearBudget137').inner_text()
                snap(page,name+'-workshop-'+role)
                fr.locator('#codexTabs124 [data-category=recipes]').click()
                expect(fr.locator('#gearWorkshop137')).to_be_hidden()
                fr.locator('#lobbyHomeTab98').click()
                assert fr.evaluate('__survival.snapshot()')==state
                assert [saved(page,'survival'),saved(page,'survival-chip')]==old_saves
                assert not fr.evaluate('__survival.metrics().raf')
                fr.locator('#lobbyCodexTab124').click()
                expect(fr.locator('#lobbyHome98')).to_be_hidden()
                expect(fr.locator('#codexGrid124 article')).to_have_count(12)
                snap(page,name+'-codex-recipes-'+role)
                fr.locator('#codexNext124').click()
                expect(fr.locator('#codexCount124')).to_contain_text('Trang 2/')
                fr.locator('#codexSearch124').fill('RIU')
                expect(fr.locator('#codexGrid124')).to_contain_text('Rìu')
                fr.locator('#codexSearch124').fill('zz-no-result')
                expect(fr.locator('#codexGrid124')).to_contain_text('Không tìm thấy')
                fr.locator('#codexTabs124 [data-category=food]').click()
                expect(fr.locator('#codexGrid124 article')).to_have_count(12)
                snap(page,name+'-codex-food-'+role)
                fr.locator('#codexSearch124').fill('Quả sấy')
                expect(fr.locator('#codexGrid124')).to_contain_text('Quả sấy')
                expect(fr.locator('#codexGrid124')).to_contain_text('Giàn hong')
                snap(page,name+'-preservation-codex-'+role)
                fr.locator('#codexTabs124 [data-category=boss]').click()
                expect(fr.locator('#codexGrid124 article')).to_have_count(6)
                fr.locator('#codexTabs124 [data-category=research]').click()
                expect(fr.locator('#codexGrid124 article')).to_have_count(12)
                expect(fr.locator('#codexGrid124')).to_contain_text('Thu hoạch ngọt')
                expect(fr.locator('#codexGrid124')).not_to_contain_text('Mứt củ hồng')
                snap(page,name+'-research-codex-'+role)
                fr.locator('#codexTabs124 [data-category=inventory]').click()
                expect(fr.locator('#codexGrid124')).to_be_visible()
                fr.locator('#lobbyHomeTab98').click()
                fr.locator('#lobbyProfile124').click()
                expect(fr.locator('#codexGrid124 article')).to_have_count(6 if role=='chip' else 2)
                expect(fr.locator('#dossier125')).to_be_visible()
                expect(fr.locator('#dossierSkills125 section')).to_have_count(4)
                snap(page,name+'-codex-character-'+role)
                form_snapshot=fr.evaluate('__survival.snapshot()')
                form_saves=[saved(page,'survival'),saved(page,'survival-chip')]
                form_tabs=fr.locator('#formTabs143 button')
                expect(form_tabs).to_have_count(6 if role=='chip' else 2)
                expect(fr.locator('#formTabs143 button[aria-pressed=true]')).to_have_count(1)
                expect(fr.locator('#formCompare143 tbody tr')).to_have_count(6)
                expect(fr.locator('#formView143')).to_have_text('Đang xem hình thái hiện tại')
                fr.locator('#formJump143').click()
                expect(fr.locator('#formTabs143 button[aria-pressed=true]')).to_be_focused()
                fr.locator('#formTitle143').scroll_into_view_if_needed()
                snap(page,name+'-form-guide-'+role)
                for fi in range(form_tabs.count()):
                    form_tabs.nth(fi).click()
                    expect(form_tabs.nth(fi)).to_have_attribute('aria-pressed','true')
                    expect(fr.locator('#formTabs143 button[aria-pressed=true]')).to_have_count(1)
                    assert form_tabs.nth(fi).evaluate('(e)=>e.getBoundingClientRect().height >= 44')
                if form_tabs.last.get_attribute('class')=='formActive143':
                    form_tabs.first.click()
                expect(fr.locator('#formView143')).to_contain_text('không đổi hình thái')
                expect(fr.locator('#formCompare143 thead th')).to_have_count(3)
                assert fr.locator('#formCompare143').evaluate('(e)=>e.scrollWidth<=e.clientWidth+2')
                fr.locator('#formTitle143').scroll_into_view_if_needed()
                snap(page,name+'-form-comparison-'+role)
                fr.locator('#formCompare143').scroll_into_view_if_needed()
                snap(page,name+'-form-stats-'+role)
                form_tabs.first.focus()
                form_tabs.first.press('End')
                expect(form_tabs.last).to_have_attribute('aria-pressed','true')
                assert fr.evaluate('__survival.snapshot()')==form_snapshot
                assert [saved(page,'survival'),saved(page,'survival-chip')]==form_saves
                assert not fr.evaluate('__survival.metrics().raf')
                fr.locator('#lobbyTreeTab98').click()
                expect(fr.locator('#lobbyBranches98 [data-talent]')).to_have_count(20)
                expect(fr.locator('#lobbyBranches98 [data-talent]:visible')).to_have_count(4)
                fr.locator('#treeBranchTabs126 button').nth(4).click()
                expect(fr.locator('[data-talent='+('peachHeal' if role=='chip' else 'dualStudy')+']')).to_be_visible()
                snap(page,name+'-talent-personal-'+role)
                fr.locator('#treeBranchTabs126 button').first.click()
                fr.locator('#lobbyBranches98 [data-talent=rest]').click()
                expect(fr.locator('#treeDetailTitle125')).to_have_text('Dưỡng sức')
                expect(fr.locator('#treeDetailPrereq125')).to_contain_text('Tiết chế')
                expect(fr.locator('#treePath127')).to_contain_text('Đường mở còn 2 điểm')
                snap(page,name+'-talent-detail-'+role)
                fr.locator('#lobbyHomeTab98').click()
                fr.locator('#lobbyJourneyBtn98').click()
                expect(fr.locator('#journeyPanel')).to_be_visible()
                expect(fr.locator('#journeyList [data-journey]')).to_have_count(3)
                fr.locator('#journalTabs125 [data-journal=achieve]').click()
                expect(fr.locator('#journeyList .achievement125')).to_have_count(10)
                snap(page,name+'-achievements-'+role)
                fr.locator('#journalTabs125 [data-journal=chronicle]').click()
                expect(fr.locator('#journeyList [data-endgame]')).to_have_count(2)
                fr.locator('#journalTabs125 [data-journal=explore]').click()
                expect(fr.locator('#journeyList')).to_contain_text('Điện Vọng Âm')
                expect(fr.locator('#journalTabs125 [data-journal=base]')).to_be_hidden()
                fr.locator('#journalTabs125 [data-journal=ecology]').click()
                expect(fr.locator('#journeyList')).to_contain_text('Quần thể lân cận')
                fr.locator('#menuClose122').click()
                expect(fr.locator('#lobby98')).to_be_visible()
                fr.locator('#lobbyBaseTab138').click()
                expect(fr.locator('#lobbyBase138')).to_be_visible()
                expect(fr.locator('#campCount138')).to_contain_text(str(len(state['buildings']))+' công trình')
                expect(fr.locator('#campMap138')).to_be_visible()
                snap(page,name+'-base-board-'+role)
                fr.locator('#campFilter138').select_option('care')
                expect(fr.locator('#campPage138')).to_be_visible()
                fr.locator('#lobbyHomeTab98').click()
                assert fr.evaluate('__survival.snapshot()')==state
                assert [saved(page,'survival'),saved(page,'survival-chip')]==old_saves
                assert not fr.evaluate('__survival.metrics().raf')

                fr.locator('#lobbySettings98').click()
                expect(fr.locator('#menuTitle122')).to_have_text('Cài đặt')
                expect(fr.locator('#save')).to_be_hidden()
                expect(fr.locator('#resume')).to_be_hidden()
                expect(fr.locator('#lobbyBack98')).to_be_hidden()
                expect(fr.locator('#rosterSwap90')).to_have_count(0)
                fr.locator('#settingsSound123').click()
                expect(fr.locator('#ambience')).to_be_visible()
                expect(fr.locator('#quality')).to_be_hidden()
                fr.locator('#settingsDisplay123').click()
                expect(fr.locator('#quality')).to_be_visible()
                expect(fr.locator('#ambience')).to_be_hidden()
                snap(page,name+'-settings-display-'+role)
                fr.locator('#settingsInput123').click()
                expect(fr.locator('#controlMode29')).to_be_visible()
                expect(fr.locator('#quality')).to_be_hidden()
                fr.locator('#menu .panel').evaluate('(el)=>el.scrollTop=el.scrollHeight')
                close=fr.locator('#menuClose122')
                expect(close).to_be_visible()
                rect=close.bounding_box();assert rect and rect['y']>=0 and rect['y']+rect['height']<=h+1,rect
                snap(page,name+'-settings-scroll-'+role)
                close.click()
                expect(fr.locator('#lobby98')).to_be_visible()
                expect(fr.locator('#menu')).to_be_hidden()
                fr.locator('#lobbyWorldTab99').click()
                expect(fr.locator('#lobbyWorld99')).to_be_visible()
                expect(fr.locator('#save')).to_be_visible()
                expect(fr.locator('#import')).to_be_visible()
                expect(fr.locator('#quality')).to_be_hidden()
                expect(fr.locator('#menu')).to_be_hidden()
                snap(page,name+'-world-'+role)
                fr.locator('#worldPlanTab99').click()
                expect(fr.locator('#worldCycle99')).to_be_visible()
                expect(fr.locator('#save')).to_be_hidden()
                snap(page,name+'-world-plan-'+role)
                fr.locator('#worldCreateTab99').click()
                expect(fr.locator('#worldCreate99')).to_be_visible()
                expect(fr.locator('#save')).to_be_hidden()
                fr.locator('#worldStorageTab123').click()
                expect(fr.locator('#save')).to_be_visible()
                fr.locator('#lobbyHomeTab98').click()
            def enter_survival(role='tut'):
                wait(page,"__survivalHost12().ready")
                fr=page.locator('#survivalHost12 iframe').element_handle().content_frame()
                wait(fr,"window.__survival&&__survival.version==='S0.90.44'&&__survival.lobby98().open")
                assert fr.evaluate('__survival.roster().id')==role
                assert not fr.evaluate('__survival.metrics().raf')
                assert fr.locator('#lobbyPlay98').is_visible()
                lobby_ui(fr,role)
                # Reproduce interactions delivered during warm-up in a single browser task.
                # No wall-clock flakiness, no fake game state or bypass of the real play button.
                for target in ['lobbyTreeTab98','lobbySettings98','preloadCancel117']:
                    race=fr.evaluate('''target=>{
                        const play=document.getElementById('lobbyPlay98'),overlay=document.getElementById('preload117');
                        const before=__survival.metrics().steps,key=__survival.roster().saveKey;
                        const primary=localStorage.getItem(key),backup=localStorage.getItem(key+'.backup');
                        play.click();
                        const loading=!overlay.hidden&&play.disabled;
                        document.getElementById(target).click();
                        return {loading,cancelled:overlay.hidden&&!play.disabled,open:__survival.lobby98().open,
                          raf:__survival.metrics().raf,steps:__survival.metrics().steps===before,
                          saveUnchanged:localStorage.getItem(key)===primary&&localStorage.getItem(key+'.backup')===backup};
                    }''',target)
                    assert race=={'loading':True,'cancelled':True,'open':True,'raf':False,'steps':True,'saveUnchanged':True},(target,race)
                    assert fr.evaluate('''async()=>{const n=__survival.metrics().steps;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return __survival.lobby98().open&&!__survival.metrics().raf&&__survival.metrics().steps===n;}'''),target
                    if target=='lobbyTreeTab98': fr.locator('#lobbyHomeTab98').click()
                    if target=='lobbySettings98': fr.locator('#menuClose122').click()
                    expect(fr.locator('#lobbyPlay98')).to_be_enabled()
                fr.locator('#lobbyPlay98').click()
                wait(fr,"!__survival.lobby98().open&&__survival.metrics().steps>0&&__survival.metrics().raf")
                if role=='chip': wait(fr,"__survival.roster().asset.drawn>0")
                else: wait(fr,"__survival.animation().ready")
                wait(fr,"['hp','food','san'].every(k=>document.getElementById(k).textContent.endsWith('/'+__survival.vitals131().max[k]))")
                assert fr.evaluate("['hp','food','san'].every((k,i)=>Math.abs(parseFloat(document.getElementById(['hb','fb','sb'][i]).style.width)-__survival.vitals131().percent[k])<1.5)")
                return fr

            page.locator('#survivalMode12').click()
            assert page.locator('#modeEnter122').get_attribute('aria-label')=='Chơi Sinh tồn'
            page.locator('#modeEnter122').click()
            frame=enter_survival()
            assert page.evaluate("(()=>{const x=__survivalHost12();return x.version==='S0.90'&&x.transport==='external'&&x.childCount===1&&!x.legacyRaf})()")
            assert frame.evaluate('__survival.roster().saveKey')==ns+'survival'
            assert frame.locator('#controlMode29').input_value()=='auto'
            start=frame.evaluate('__survival.snapshot()')
            if touch: frame.locator('#attack').tap()
            else: frame.locator('#attack').click()
            for key in ('d','s','a','w'):
                hold(page,key,600)
                after=frame.evaluate('__survival.snapshot()')
                if abs(after['x']-start['x'])+abs(after['y']-start['y'])>3: break
            assert abs(after['x']-start['x'])+abs(after['y']-start['y'])>3
            assert after['t']>start['t']
            wait(frame,"!__survival.combat().pending&&!__survival.combat().evading")
            page.keyboard.press('v')
            wait(frame,"(__survival.metrics().scanFxFrames||0)>0&&__survival.identity().skillRemaining>0")
            snap(page,name+'-s020-tut-skill')
            page.keyboard.press('Shift')
            wait(frame,"(__survival.metrics().dodgeFxFrames||0)>0&&__survival.combat().dodgeRemaining>0")
            wait(frame,"!__survival.combat().evading")
            page.keyboard.press('i')
            wait(frame,"__survival.workbench100().bagOpen")
            snap(page,name+'-s020-inventory')
            page.keyboard.press('Escape')
            wait(frame,"!__survival.workbench100().bagOpen")
            page.keyboard.press('c')
            expect(frame.locator('#craft')).to_be_visible()
            expect(frame.locator('[data-recipe=hearthMedley]')).to_have_count(0)
            frame.locator('#craftExperimentMode126').click()
            expect(frame.locator('#experimentPanel126')).to_be_visible()
            expect(frame.locator('#experimentCount126')).to_contain_text('0/12')
            expect(frame.locator('#experimentRun126')).to_be_disabled()
            snap(page,name+'-experimental-crafting')
            frame.locator('#craftRecipeMode126').click()
            expect(frame.locator('#craftList95')).to_be_visible()
            frame.locator('#craftClose95').click()
            expect(frame.locator('#craft')).to_be_hidden()

            if touch:
                page.set_viewport_size({'width':390,'height':844})
                wait(frame,"__landscape29.blocked()&&!__survival.metrics().raf")
                t=frame.evaluate('__survival.snapshot().t')
                page.wait_for_timeout(500)
                assert frame.evaluate('__survival.snapshot().t')==t
                page.set_viewport_size({'width':w,'height':h})
                wait(frame,"!__landscape29.blocked()&&__survival.metrics().raf")

            # Browser event simulation: test short background grace and long trim without relying on focus heuristics.
            before=frame.evaluate('__survival.release120()')
            assert before['ground']>0 and before['bitmap']['pixels']<=before['bitmap']['cap']
            frame.evaluate("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))")
            wait(frame,"!__survival.metrics().raf&&__survival.release120().trimScheduled")
            t=frame.evaluate('__survival.snapshot().t')
            retained=frame.evaluate('__survival.release120().ground')
            assert retained>0
            page.wait_for_timeout(700)
            assert frame.evaluate('__survival.snapshot().t')==t
            assert frame.evaluate('__survival.release120().ground')==retained
            frame.evaluate("delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))")
            wait(frame,"__survival.metrics().raf&&__survival.release120().warmResumes>0")
            frame.evaluate("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))")
            wait(frame,"!__survival.metrics().raf")
            page.wait_for_timeout(10500)
            wait(frame,"__survival.release120().ground===0&&!__survival.release120().trimScheduled")
            frame.evaluate("delete document.hidden;document.dispatchEvent(new Event('visibilitychange'))")
            wait(frame,"__survival.metrics().raf&&__survival.release120().ground>0")
            perf=frame.evaluate('__survival.metrics()')
            assert perf['canvasPixels']>0 and perf['steps']>0
            snap(page,name+'-s020-resume')
            frame.locator('#pause').click()
            holdt=frame.evaluate('__survival.snapshot().t')
            page.wait_for_timeout(500)
            assert frame.evaluate('__survival.snapshot().t')==holdt and not frame.evaluate('__survival.metrics().raf')
            expect(frame.get_by_role('button',name='Về sảnh Survival',exact=True)).to_have_count(1)
            frame.locator('#lobbyBack98').click()
            frame.locator('#lobbyWorldTab99').click()
            frame.locator('#save').click()
            original_raw=saved(page,'survival');old_state=frame.evaluate('__survival.snapshot()')
            imported=dict(old_state);imported['seed']=(old_state['seed']+1)%4294967296
            frame.evaluate("()=>{window.__qaSet123=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k===__survival.roster().saveKey)throw new DOMException('QA quota','QuotaExceededError');return window.__qaSet123.call(this,k,v)}}")
            assert frame.evaluate("()=>{try{localStorage.setItem(__survival.roster().saveKey,'qa');return false}catch(e){return e.name==='QuotaExceededError'}}")
            try:
                page.once('dialog',lambda d:d.accept())
                frame.locator('#file').set_input_files({'name':'qa-world.json','mimeType':'application/json','buffer':json.dumps(imported).encode()})
                expect(frame.locator('#storageStatus')).to_contain_text('Thế giới hiện tại vẫn được giữ')
                assert frame.evaluate('__survival.snapshot().seed')==old_state['seed']
                assert saved(page,'survival')==original_raw
            finally:
                frame.evaluate('()=>{Storage.prototype.setItem=window.__qaSet123;delete window.__qaSet123}')
            frame.locator('#save').click()
            # Use a verified test-only journey fixture, exercise real UI spending and reward claims,
            # then import the original snapshot and continue all existing save-isolation gates.
            fixture=json.loads(json.dumps(old_state))
            fixture['journey']={'done':15,'claimed':0};fixture['talents98']=[]
            # A genuine S0.90.26-style save has no research field.
            fixture.pop('research27',None)
            fixture['stations']=[{'x':fixture['x'],'y':fixture['y']}]
            fixture['known']=list(dict.fromkeys(fixture['known']+['hearthMedley']))
            for k,n in [('twig',4),('grass',5),('wood',3)]: fixture['inv'][k]=fixture['inv'].get(k,0)+n

            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-progression.json','mimeType':'application/json','buffer':json.dumps(fixture).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            frame.locator('#lobbyTreeTab98').click()
            frame.locator('#lobbyBranches98 [data-talent=rest]').click()
            expect(frame.locator('#treeUnlock125')).to_be_disabled()
            frame.locator('#lobbyBranches98 [data-talent=ration]').click()
            expect(frame.locator('#treeUnlock125')).to_be_enabled()
            assert frame.evaluate('__survival.snapshot().talents98')==[]
            frame.locator('#treeUnlock125').click()
            assert frame.evaluate('__survival.snapshot().talents98')==['ration']
            assert json.loads(saved(page,'survival'))['talents98']==['ration']
            frame.locator('#lobbyBranches98 [data-talent=rest]').click()
            expect(frame.locator('#treeUnlock125')).to_be_enabled()
            snap(page,name+'-talent-earned')
            frame.locator('#lobbyHomeTab98').click()
            frame.locator('#lobbyJourneyBtn98').click()
            reward=frame.locator('#journeyList [data-journey="0"]')
            expect(reward).to_be_enabled()
            reward.click()
            expect(reward).to_be_disabled()
            assert frame.evaluate('__survival.snapshot().journey.claimed')&1
            assert json.loads(saved(page,'survival'))['journey']['claimed']&1
            frame.locator('#menuClose122').click()
            frame.locator('#lobbyHomeTab98').click()
            assert frame.evaluate('__survival.snapshot().research27')=={}
            frame.locator('#lobbyPlay98').click()
            wait(frame,"!__survival.lobby98().open&&__survival.metrics().raf")
            page.keyboard.press('c')
            expect(frame.locator('#craft')).to_be_visible()
            expect(frame.locator('[data-recipe=hearthMedley]')).to_have_count(1)
            expect(frame.locator('[data-recipe=rootBerryCompote]')).to_have_count(0)
            frame.locator('#craftExperimentMode126').click()
            # Inventory unchanged: selecting a prototype ingredient must not
            # destroy the active option nodes or reset selection.
            selector=frame.locator('#experimentMaterial126')
            assert selector.locator('option').count()>0
            key=selector.locator('option').first.get_attribute('value')
            selector.select_option(key)
            frame.evaluate("window.__qaOption28=document.querySelector('#experimentMaterial126 option');window.__qaOptions28=__survival.metrics().experimentOptionBuilds28")
            expect(frame.locator('#experimentAdd126')).to_be_enabled()
            frame.locator('#experimentAdd126').click()
            assert frame.evaluate("window.__qaOption28===document.querySelector('#experimentMaterial126 option')")
            assert selector.input_value()==key
            assert frame.evaluate("__survival.metrics().experimentOptionBuilds28===window.__qaOptions28")
            frame.locator('#experimentClear126').click()
            assert frame.evaluate("window.__qaOption28===document.querySelector('#experimentMaterial126 option')")
            assert selector.input_value()==key
            frame.evaluate("delete window.__qaOption28;delete window.__qaOptions28")
            frame.locator('#researchNotebook127 summary').click()
            frame.locator('#researchProject127').select_option('rootBerryCompote')
            expect(frame.locator('#researchStudy127')).to_be_enabled()
            inv=frame.evaluate('__survival.snapshot().inv')
            frame.locator('#researchStudy127').click()
            wait(frame,"__survival.snapshot().research27.rootBerryCompote===1")
            expect(frame.locator('#researchLevel127')).to_have_text('Manh mối 1/2')
            assert frame.evaluate('__survival.snapshot().inv.twig')==inv['twig']-1
            assert frame.evaluate('__survival.snapshot().inv.grass')==inv['grass']-1
            expect(frame.locator('#researchStudy127')).to_be_enabled()
            frame.locator('#researchStudy127').click()
            wait(frame,"__survival.snapshot().research27.rootBerryCompote===2")
            expect(frame.locator('#researchLevel127')).to_have_text('Manh mối 2/2')
            assert json.loads(saved(page,'survival'))['research27']['rootBerryCompote']==2
            assert not frame.evaluate("__survival.snapshot().known.includes('rootBerryCompote')")
            snap(page,name+'-research-earned')
            frame.locator('#craftClose95').click()
            frame.locator('#pause').click()
            frame.locator('#lobbyBack98').click()
            frame.locator('#lobbyWorldTab99').click()
            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-restore.json','mimeType':'application/json','buffer':json.dumps(old_state).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            assert frame.evaluate('__survival.snapshot().talents98')==old_state['talents98']
            # Loaded medicine state uses the actual bag and animation-contact transaction.
            med=json.loads(json.dumps(old_state))
            med['inv']['clearAntidote']=1
            med['freshness']['clearAntidote']=[med['t']+1200]
            med['inv']['fieldCompress']=1
            med['freshness']['fieldCompress']=[med['t']+480]
            med['hp']=60
            med['gut133']={'level':2,'until':med['t']+90,'load':34,'riskUntil':med['t']+120}
            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-medical.json','mimeType':'application/json','buffer':json.dumps(med).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            assert frame.evaluate('__survival.conditions133().sick')==2
            frame.locator('#lobbyHomeTab98').click()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"!__survival.lobby98().open&&__survival.metrics().raf")
            frame.locator('#bagCount').click()
            expect(frame.locator('#bagPanel100')).to_be_visible()
            frame.locator('#bagFilter100').select_option('medicine')
            expect(frame.locator('#bagCare135')).to_be_visible()
            expect(frame.locator('#bagCareSigns135')).to_contain_text('Bệnh đường ruột')
            expect(frame.locator('#bagCarePick135')).to_contain_text('Thuốc giải thanh độc')
            frame.locator('#bagCarePick135').click()
            expect(frame.locator('#bagDose135')).to_contain_text('Bệnh')
            assert frame.evaluate('__survival.snapshot().inv.clearAntidote')==1
            snap(page,name+'-first-aid-assessment')
            expect(frame.locator('#bagUse100')).to_have_text('Uống')
            frame.locator('#bagUse100').click()
            wait(frame,"__survival.snapshot().inv.clearAntidote===0&&__survival.conditions133().sick===0&&__survival.conditions133().risk===0")
            snap(page,name+'-medical-use')
            expect(frame.locator('#bagPanel100')).to_be_hidden()
            # Use a field dressing through the ordinary bag, not through the recommendation.
            frame.wait_for_timeout(800)
            frame.locator('#bagCount').click()
            frame.locator('#bagFilter100').select_option('medicine')
            frame.locator('#bagGrid100 [data-bag100=fieldCompress]').click()
            expect(frame.locator('#bagUse100')).to_have_text('Băng bó')
            expect(frame.locator('#bagDose135')).to_contain_text('Máu')
            frame.locator('#bagUse100').click()
            wait(frame,"__survival.snapshot().inv.fieldCompress===0")
            snap(page,name+'-field-dressing')
            frame.wait_for_timeout(800)
            frame.locator('#pause').click()
            frame.locator('#lobbyBack98').click()
            frame.locator('#lobbyWorldTab99').click()
            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-restore-after-medicine.json','mimeType':'application/json','buffer':json.dumps(old_state).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            # Exercise actual typed drying job through the UI, persisted save, and ready collection.
            dry=json.loads(json.dumps(old_state))
            dry['buildings']=[{'id':1,'k':'rack','x':dry['x']+40,'y':dry['y'],'hp':100,'batch':None}]
            dry['buildSeq']=1
            dry['inv']['berry']=3
            dry['inv']['driedBerry']=0
            dry['freshness']['berry']=[dry['t']+720]*3
            dry['freshness'].pop('driedBerry',None)
            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-drying-rack.json','mimeType':'application/json','buffer':json.dumps(dry).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            board_state=frame.evaluate('__survival.snapshot()')
            frame.locator('#lobbyBaseTab138').click()
            expect(frame.locator('#campCount138')).to_contain_text('1 công trình')
            expect(frame.locator('#campList138')).to_contain_text('Giàn trống')
            frame.locator('#campSearch138').fill('khong-co-cong-trinh')
            expect(frame.locator('#campList138')).to_contain_text('Không có công trình phù hợp')
            frame.locator('#campSearch138').fill('')
            frame.locator('#campList138 button').click()
            expect(frame.locator('#campPin138')).to_contain_text('Đã ghim')
            assert frame.evaluate('__survival.snapshot()')==board_state
            snap(page,name+'-base-pin')
            frame.locator('#lobbyHomeTab98').click()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"!__survival.lobby98().open&&__survival.metrics().raf")
            expect(frame.locator('#campTracker138')).to_be_visible()
            expect(frame.locator('#campTracker138')).to_contain_text('Gần công trình')
            frame.locator('#campTracker138').click()
            expect(frame.locator('#campTracker138')).to_be_hidden()
            expect(frame.locator('#rackChoice136')).to_be_visible()
            frame.locator('#rackChoice136').select_option('berry')
            expect(frame.locator('#rackBatch112')).to_be_enabled()
            snap(page,name+'-drying-rack')
            frame.locator('#rackBatch112').click()
            wait(frame,"__survival.snapshot().buildings[0].batch?.raw==='berry'&&__survival.snapshot().inv.berry===0")
            drying_save=json.loads(saved(page,'survival'))
            assert drying_save['buildings'][0]['batch']['raw']=='berry'
            assert len(drying_save['buildings'][0]['batch']['portions'])==3
            assert drying_save['buildings'][0]['batch']['ready']>drying_save['t']
            frame.wait_for_timeout(800)
            frame.locator('#pause').click()
            frame.locator('#lobbyBack98').click()
            frame.locator('#lobbyWorldTab99').click()
            ready=frame.evaluate('__survival.snapshot()')
            # Advance only the fixture's rack deadline; exact timing/freshness is independently tested.
            ready['buildings'][0]['batch']['ready']=ready['t']
            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-drying-ready.json','mimeType':'application/json','buffer':json.dumps(ready).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            frame.locator('#lobbyBaseTab138').click()
            expect(frame.locator('#campReady138')).to_have_text('1')
            frame.locator('#campFilter138').select_option('ready')
            expect(frame.locator('#campList138')).to_contain_text('Sẵn thu')
            snap(page,name+'-base-ready')
            frame.locator('#lobbyHomeTab98').click()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"!__survival.lobby98().open&&__survival.metrics().raf")
            expect(frame.locator('#campTracker138')).to_be_hidden()
            expect(frame.locator('#buildUse')).to_have_text('Thu giàn')
            frame.locator('#buildUse').click()
            wait(frame,"__survival.snapshot().inv.driedBerry===3&&__survival.snapshot().buildings[0].batch===null")
            snap(page,name+'-preserved-harvest')
            frame.wait_for_timeout(800)
            frame.locator('#pause').click()
            frame.locator('#lobbyBack98').click()
            frame.locator('#lobbyWorldTab99').click()
            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-restore-after-drying.json','mimeType':'application/json','buffer':json.dumps(old_state).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            # Real ready pot batch; same world import contract, timed collection, and exact freshness.
            pot=json.loads(json.dumps(old_state))
            pot['t']=max(2,pot['t'])
            exp=pot['t']+120
            pot['buildings']=[{'id':1,'k':'pot','x':pot['x']+40,'y':pot['y'],'hp':140,'cook102':{'k':'trailPorridge','n':1,'started':pot['t']-2,'ready':pot['t'],'exp':[exp]}}]
            pot['buildSeq']=1
            pot['inv'].pop('trailPorridge',None)
            pot['freshness'].pop('trailPorridge',None)
            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-pot-ready.json','mimeType':'application/json','buffer':json.dumps(pot).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            frame.locator('#lobbyBaseTab138').click()
            expect(frame.locator('#campReady138')).to_have_text('1')
            frame.locator('#lobbyHomeTab98').click()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"!__survival.lobby98().open&&__survival.metrics().raf")
            expect(frame.locator('#buildUse')).to_contain_text('Món đã chín')
            frame.locator('#buildUse').click()
            expect(frame.locator('#kitchenCollect102')).to_be_enabled()
            frame.locator('#kitchenCollect102').click()
            wait(frame,"__survival.snapshot().buildings[0].cook102===null&&__survival.snapshot().inv.trailPorridge===1")
            assert frame.evaluate('__survival.snapshot().freshness.trailPorridge')==[exp]
            frame.locator('#craftClose95').click()
            frame.wait_for_timeout(800)
            frame.locator('#pause').click()
            frame.locator('#journeyBtn').click()
            expect(frame.locator('#journalTabs125 [data-journal=base]')).to_be_visible()
            frame.locator('#journalTabs125 [data-journal=base]').click()
            expect(frame.locator('#journeyList')).to_contain_text('Toàn bộ căn cứ trên mặt đất')
            frame.locator('#menuClose122').click()
            # Closing the in-game journal returns to pause or play; route to the lobby once.
            if frame.locator('#menu').is_hidden():
                frame.locator('#pause').click()
            frame.locator('#lobbyBack98').click()
            frame.locator('#lobbyWorldTab99').click()
            # Exact damaged building, closed shelter and shortage in the carried supply ledger.
            structure=json.loads(json.dumps(old_state))
            px,py=structure['x'],structure['y']
            cx=px+220 if px<3600 else px-220
            cy=py+220 if py<3600 else py-220
            structure['buildings']=[
                {'id':1,'k':'rack','x':px+40,'y':py,'hp':15,'batch':None},
                {'id':2,'k':'cabin','x':cx,'y':cy,'hp':280,'open':False,'covered':[]},
                {'id':3,'k':'pot','x':cx,'y':py,'hp':105,'cook102':None}
            ]
            structure['buildSeq']=3
            structure['talents98']=[]
            structure['inv']['wood']=3
            structure['inv']['stone']=0
            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-structure.json','mimeType':'application/json','buffer':json.dumps(structure).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            current=frame.evaluate('__survival.snapshot()')
            frame.locator('#lobbyBaseTab138').click()
            expect(frame.locator('#campClosed139')).to_have_text('1')
            expect(frame.locator('#campOpen139')).to_have_text('0')
            expect(frame.locator('#campRepairTitle139')).to_contain_text('2 công trình hư hỏng')
            expect(frame.locator('#campBudget139 .repairMaterial139').first).to_contain_text('3/3')
            expect(frame.locator('#campBudget139 .repairMaterial139').last).to_contain_text('Thiếu 1')
            frame.locator('#campDamaged139').click()
            expect(frame.locator('#campFilter138')).to_have_value('damaged')
            expect(frame.locator('#campList138 .campRow138')).to_have_count(2)
            frame.locator('#campShelterFilter139').click()
            expect(frame.locator('#campFilter138')).to_have_value('structure')
            expect(frame.locator('#campList138 .campRow138')).to_have_count(1)
            assert frame.evaluate('__survival.snapshot()')==current
            snap(page,name+'-shelter-maintenance')
            frame.locator('#lobbyHomeTab98').click()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"!__survival.lobby98().open&&__survival.metrics().raf")
            expect(frame.locator('#buildRepair')).to_be_enabled()
            frame.locator('#buildRepair').click()
            wait(frame,"__survival.snapshot().buildings[0].hp===50&&__survival.snapshot().inv.wood===2")
            expect(frame.locator('#buildRepairAll')).to_be_enabled()
            frame.locator('#buildRepairAll').click()
            wait(frame,"__survival.snapshot().buildings[0].hp===100&&__survival.snapshot().inv.wood===0")
            assert json.loads(saved(page,'survival'))['buildings'][0]['hp']==100
            frame.wait_for_timeout(800)
            frame.locator('#pause').click()
            frame.locator('#lobbyBack98').click()
            frame.locator('#lobbyBaseTab138').click()
            expect(frame.locator('#campRepairTitle139')).to_contain_text('1 công trình hư hỏng')
            frame.locator('#lobbyWorldTab99').click()
            # Verify the real maintenance estimate and research-station action in a worn-axe fixture.
            repair=json.loads(json.dumps(old_state))
            repair['buildings']=[];repair['buildSeq']=0
            repair['stations']=[{'x':repair['x']+35,'y':repair['y']}]
            repair['talents98']=[]
            repair['inv']['axe']=1;repair['tools']['axe']=[5]
            repair['inv']['flint']=3;repair['equip']='axe'
            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-workshop.json','mimeType':'application/json','buffer':json.dumps(repair).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            frame.locator('#lobbyHomeTab98').click()
            frame.locator('#readyGear132').click()
            expect(frame.locator('#gearSlots137 .gearSlot137').first).to_contain_text('Rìu')
            expect(frame.locator('#gearSlots137 .gearSlot137').first).to_contain_text('5/20')
            expect(frame.locator('#gearSlots137 .gearSlot137').first).to_have_attribute('data-wear','critical')
            expect(frame.locator('#gearSlots137 .gearSlot137').first).to_contain_text('Bàn thợ')
            snap(page,name+'-workshop-worn')
            frame.locator('#gearSlots137 [data-gear137=axe]').click()
            expect(frame.locator('#codexSearch124')).to_have_value('Rìu')
            assert frame.evaluate('__survival.snapshot().tools.axe[0]')==5
            frame.locator('#lobbyHomeTab98').click()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"!__survival.lobby98().open&&__survival.metrics().raf")
            frame.locator('#bagCount').click()
            frame.locator('#bagFilter100').select_option('gear')
            frame.locator('#bagGrid100 [data-bag100=axe]').click()
            expect(frame.locator('#gearRepair103')).to_be_enabled()
            expect(frame.locator('#gearRepairHint103')).to_contain_text('Bàn nghiên cứu')
            snap(page,name+'-repair-at-station')
            frame.locator('#gearRepair103').click()
            wait(frame,"__survival.snapshot().tools.axe[0]===13&&__survival.snapshot().inv.flint===2")
            expect(frame.locator('#bagPanel100')).to_be_hidden()
            assert json.loads(saved(page,'survival'))['tools']['axe'][0]==13
            frame.wait_for_timeout(800)
            frame.locator('#pause').click()
            frame.locator('#lobbyBack98').click()
            frame.locator('#lobbyWorldTab99').click()
            page.once('dialog',lambda d:d.accept())
            frame.locator('#file').set_input_files({'name':'qa-restore-after-repair.json','mimeType':'application/json','buffer':json.dumps(old_state).encode()})
            expect(frame.locator('#storageStatus')).to_contain_text('Đã nhập')
            frame.locator('#lobbyHomeTab98').click()
            tut_raw=saved(page,'survival');sv=json.loads(tut_raw)
            assert sv['schema']==1 and sv['t']>=start['t']
            session=page.evaluate('__survivalHost12().session')
            frame.evaluate("window.__qaLobbyToken='resident-frame'")
            frame.locator('#lobbyCharacters98 [data-character=chip]').click()
            wait(frame,"__survival.roster().id==='chip'&&__survival.lobby98().open")
            assert page.evaluate('__survivalHost12().session')==session
            assert frame.evaluate('window.__qaLobbyToken')=='resident-frame'
            assert page.evaluate('__survivalHost12().childCount')==1
            frame=enter_survival('chip')
            assert saved(page,'survival')==tut_raw
            assert frame.evaluate('__survival.roster().saveKey')==ns+'survival-chip'
            snap(page,name+'-s020-chip')
            frame.locator('#pause').click()
            frame.locator('#lobbyBack98').click()
            frame.locator('#lobbyWorldTab99').click()
            frame.locator('#save').click()
            frame.locator('#lobbyHomeTab98').click()
            chip_raw=saved(page,'survival-chip');chip=json.loads(chip_raw)
            assert chip['characterId']=='chip'
            frame.locator('#lobbyCharacters98 [data-character=tut]').click()
            wait(frame,"__survival.roster().id==='tut'&&__survival.lobby98().open")
            assert page.evaluate('__survivalHost12().session')==session
            assert frame.evaluate('window.__qaLobbyToken')=='resident-frame'
            frame=enter_survival('tut')
            assert frame.evaluate('__survival.snapshot().seed')==sv['seed']
            assert frame.evaluate('__survival.snapshot().t')>=sv['t']
            assert saved(page,'survival-chip')==chip_raw
            frame.locator('#pause').click()
            frame.locator('#exitMode').click()
            wait(page,"!__survivalHost12().active")
            assert saved(page,'paradox-trials41')==old
            # Offline cache must serve the exact new child HTML and resume both saves.
            ctx.set_offline(True)
            page.reload(wait_until='domcontentloaded')
            wait(page,"typeof __integration8919==='function'&&pages.every(i=>i.complete&&i.naturalWidth)")
            assert saved(page,'paradox-trials41')==old
            page.locator('#menu').click()
            assert page.locator('#paradox-music input').input_value()=='31'
            page.locator('#survivalMode12').click()
            assert page.locator('#modeEnter122').get_attribute('aria-label')=='Chơi Sinh tồn'
            page.locator('#modeEnter122').click()
            frame=enter_survival('tut')
            assert frame.evaluate('__survival.snapshot().seed')==sv['seed']
            assert frame.evaluate('__survival.snapshot().t')>=sv['t']
            snap(page,name+'-s020-offline-tut')
            session=page.evaluate('__survivalHost12().session')
            frame.locator('#pause').click();frame.locator('#lobbyBack98').click()
            frame.locator('#lobbyCharacters98 [data-character=chip]').click()
            wait(frame,"__survival.roster().id==='chip'&&__survival.lobby98().open")
            assert page.evaluate('__survivalHost12().session')==session
            frame=enter_survival('chip')
            assert frame.evaluate('__survival.snapshot().seed')==chip['seed']
            snap(page,name+'-s020-offline-chip')
            frame.locator('#pause').click();frame.locator('#exitMode').click()
            wait(page,"!__survivalHost12().active")
            # Fourth mode is also a fully installed offline module, including all local artwork.
            page.locator('#arcanaMode45').click()
            page.locator('#modeEnter122').click()
            wait(page,'__arcanaHost45().ready')
            arc=page.locator('#arcanaHost45 iframe').element_handle().content_frame()
            wait(arc,"window.__arcanaDebug&&__arcanaDebug().build==='A0.4.1'")
            wait(arc,"[...document.images].every(x=>x.complete&&x.naturalWidth)")
            arc.locator('[data-action="new"]').click()
            arc.locator('[data-action="route:0"]').click()
            wait(arc,"[...document.images].every(x=>x.complete&&x.naturalWidth)")
            arc.locator('[data-action^="play:"]:not(:disabled)').first.click()
            if arc.locator('[data-action^="confirm-play:"]').count():
                arc.locator('[data-action^="confirm-play:"]').click()
            assert arc.evaluate('__arcanaDebug().saveOK')
            arc_save=arc.evaluate('__arcanaDebug().state')
            snap(page,name+'-arcana-offline')
            arc.locator('[data-action="exit"]').click();wait(page,'!__arcanaHost45().active')
            page.locator('#arcanaMode45').click();page.locator('#modeEnter122').click();wait(page,'__arcanaHost45().ready')
            arc=page.locator('#arcanaHost45 iframe').element_handle().content_frame()
            arc.locator('[data-action="resume"]').click()
            assert arc.evaluate('__arcanaDebug().state')==arc_save
            assert json.loads(saved(page,'survival-chip'))['seed']==chip['seed'] and saved(page,'paradox-trials41')==old
            arc.locator('[data-action="exit"]').click();wait(page,'!__arcanaHost45().active')
            page.get_by_role('button',name='Về sảnh Xi Universe',exact=True).click()
            card.wait_for()
            assert not errors,errors
            results.append({'profile':name,'viewport':[w,h],'pass':True,'survivalPerfSample':perf,'note':'Real browser emulation; no physical FPS or temperature certification.'})
            (out/f'{args.engine}-s020-results.json').write_text(json.dumps(results,indent=2))
            print('PASS',args.engine,name,'S0.90.44 original modes, skills, bag, warm resume, delayed trim, both saves and offline',flush=True)
            ctx.close()
        browser.close()
finally:
    server.shutdown()



