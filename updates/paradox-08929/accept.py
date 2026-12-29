"""Real managed browser acceptance. Screenshots are captured from the game itself."""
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
            assert '0.90.2' in card.inner_text(),card.inner_text()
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
            music=page.locator('#paradox-music')
            expect(music.get_by_role('button',name='Nhạc nền: Bật')).to_be_visible()
            wait(page,"window.__qaMusic?.length===1&&__qaMusic[0].context.state==='running'")
            music.get_by_role('slider').fill('31')
            assert json.loads(saved(page,'music'))['volume']==.31
            music.get_by_role('button',name='Nhạc nền: Bật').click()
            assert json.loads(saved(page,'music'))['enabled'] is False
            music.get_by_role('button',name='Nhạc nền: Tắt').click()
            wait(page,"__qaMusic.length===1&&__qaMusic[0].context.state==='running'")
            page.get_by_role('button',name='Devil Mode · Vượt màn',exact=False).click()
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
            page.locator('#survivalMode12').click()
            wait(page,"__survivalHost12().ready")
            assert page.evaluate("(()=>{const x=__survivalHost12();return x.version==='S0.90'&&x.transport==='external'&&x.childCount===1&&!x.legacyRaf})()")
            child=page.frame_locator('#survivalHost12 iframe')
            child.locator('#world').wait_for(state='attached')
            frame=page.locator('#survivalHost12 iframe').element_handle().content_frame()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"window.__survival && __survival.animation().ready && __survival.metrics().steps>0")
            expected_controls='icons' if touch else 'text'
            wait(frame,f"document.documentElement.dataset.controls29==='{expected_controls}'")
            assert frame.locator('#controlMode29').input_value()=='auto'
            def check_world_hud(role):
                summary=frame.locator('#worldDetail90 summary')
                assert summary.is_visible() and not frame.locator('#worldInfo90').is_visible()
                info=frame.evaluate("""()=>{const rect=e=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,right:r.right}},d=document.querySelector('#worldDetail90'),b=document.querySelector('#top .stats'),p=document.querySelector('#pause');return {hud:rect(d),stats:rect(b),pause:rect(p),width:innerWidth,icons:[...document.querySelectorAll('#top .hudart90')].map(i=>({art:i.dataset.art,...rect(i),image:getComputedStyle(i).backgroundImage.includes('data:image/svg+xml')})),role:document.querySelector('#hudRole90').dataset.art,day:document.querySelector('#hudDay90').textContent,ambient:document.querySelector('#hudAmbient90').textContent}}""")
                assert len(info['icons'])==11 and all(i['w']>=18 and i['h']>=18 and i['image'] for i in info['icons']),info
                a,b,p=info['hud'],info['stats'],info['pause']
                assert a['x']>=0 and a['y']>=0 and a['right']<=b['x']+1 and b['right']<=p['x']+1 and p['right']<=info['width']+1 and a['h']<=100,info
                assert info['role']==role and info['day'].startswith('Ngày ') and info['ambient'].endswith('°'),info
                summary.click()
                assert frame.locator('#worldInfo90').is_visible()
                for field in ['clock','biome','climate','bodyClimate','persona','personaPerks']:
                    assert frame.locator('#'+field).inner_text().strip()
                summary.click()
                assert not frame.locator('#worldInfo90').is_visible()
            check_world_hud('sun')
            snap(page,name+'-illustrated-world-hud')
            def check_action_images():
                # Both original vector HUD symbols and new embedded raster
                # illustrations are valid. Test actual decode, not just URL text.
                images=frame.evaluate("""async()=>{const bs=[...document.querySelectorAll('#actions button')].filter(b=>b.getBoundingClientRect().width>0);
                  return await Promise.all(bs.map(async b=>{const bg=getComputedStyle(b,'::before').backgroundImage;
                    const uri=bg.startsWith('url("')&&bg.endsWith('")')?bg.slice(5,-2):'';
                    const valid=uri.startsWith('data:image/svg+xml,')||uri.startsWith('data:image/png;base64,');
                    if(!valid)return {id:b.id,ok:false};
                    const im=new Image();im.src=uri;
                    try{await im.decode();return {id:b.id,ok:im.naturalWidth>0&&im.naturalHeight>0,raster:uri.startsWith('data:image/png;base64,')}}
                    catch(e){return {id:b.id,ok:false,error:String(e)}}
                  }))}""")
                assert len(images)==8 and all(x['ok'] for x in images),images
                assert all(next(x for x in images if x['id']==id)['raster'] for id in ('gather','useItem','attack','dodge88','craftBtn')),images
            def check_icons():
                assert frame.evaluate("""()=>{const bs=[...document.querySelectorAll('#actions button')],visible=bs.filter(b=>b.getBoundingClientRect().width>0);return bs.length===12&&visible.length===8&&visible.every(b=>{const r=b.getBoundingClientRect(),s=getComputedStyle(b,'::before');return r.width>=44&&r.height>=44&&r.left>=0&&r.top>=0&&r.right<=innerWidth+1&&r.bottom<=innerHeight+1&&(s.backgroundImage.includes('data:image/svg+xml')||s.backgroundImage.includes('data:image/png;base64,'))&&!!b.getAttribute('aria-label')})}""")
                check_action_images()
            def check_expanded():
                frame.locator('#actionsExpand29').click()
                assert frame.locator('#actionsExpand29').get_attribute('aria-expanded')=='true'
                assert frame.evaluate("""()=>[...document.querySelectorAll('#actions button')].every(b=>{const r=b.getBoundingClientRect();return r.width>=44&&r.height>=44&&r.top>=0&&r.left>=0&&r.right<=innerWidth+1&&r.bottom<=innerHeight+1})""")
                snap(page,name+'-survival-actions-expanded')
                frame.locator('#actionsExpand29').click()
                assert frame.locator('#actionsExpand29').get_attribute('aria-expanded')=='false'
            def check_desktop():
                assert frame.evaluate("""()=>{const root=document.documentElement,visible=[...document.querySelectorAll('#actions button')].filter(b=>b.getBoundingClientRect().width>0);return root.dataset.controls29==='text'&&root.dataset.touch29==='false'&&getComputedStyle(document.querySelector('#joy')).display==='none'&&getComputedStyle(document.querySelector('#pcHints90')).display==='flex'&&visible.map(b=>b.id).sort().join(',')==='actionsExpand29,attack,combatSkill88,craftBtn,dodge88,gather,switch,useItem'&&visible.every(b=>{const r=b.getBoundingClientRect(),art=getComputedStyle(b,'::before'),label=getComputedStyle(b,'::after');return r.width>0&&r.height>=44&&r.left>=0&&r.right<=innerWidth+1&&(art.backgroundImage.includes('data:image/svg+xml')||art.backgroundImage.includes('data:image/png;base64,'))&&!!b.dataset.pcCaption90&&label.content!=='none'&&!!b.getAttribute('aria-label')})}""")
                check_action_images()
            if not touch: check_desktop()
            if not touch:
                bag_art=frame.evaluate("""()=>[...document.querySelectorAll('#bagCount,#bagTools button:not([hidden])')].map(b=>({id:b.id,art:getComputedStyle(b,'::before').backgroundImage,visible:b.getBoundingClientRect().width>0}))""")
                assert bag_art and all('data:image/svg+xml' in b['art'] for b in bag_art if b['visible']),bag_art

            check_expanded()
            if touch:
                check_icons()
                page.set_viewport_size({'width':320,'height':640})
                wait(page,"__landscape29.blocked()")
                wait(frame,"__landscape29.blocked()&&!__survival.metrics().raf")
                expect(page.locator('#portrait')).to_be_visible()
                oldtime=frame.evaluate('__survival.snapshot().t')
                hold(page,'d',250)
                assert frame.evaluate('__survival.snapshot().t')==oldtime
                snap(page,name+'-survival-rotate-required')
                page.set_viewport_size({'width':w,'height':h})
                wait(page,"!__landscape29.blocked()")
                wait(frame,"!__landscape29.blocked()&&__survival.metrics().raf")
                check_icons()
            frame.locator('#pause').click()
            frame.locator('#controlMode29').select_option('text')
            assert frame.evaluate("document.documentElement.dataset.controls29==='text'")
            frame.locator('#controlMode29').select_option('icons')
            assert frame.evaluate("document.documentElement.dataset.controls29==='icons'")
            frame.locator('#resume').click()
            check_icons()
            frame.locator('#pause').click()
            frame.locator('#controlMode29').select_option('auto')
            frame.locator('#resume').click()
            assert frame.evaluate("document.documentElement.dataset.controls29")==expected_controls
            t=frame.evaluate('__survival.snapshot().t')
            # Focus within the iframe using a production action button.
            if touch: frame.locator('#attack').tap()
            else: frame.locator('#attack').click()
            start=frame.evaluate('__survival.snapshot()')
            for key in ('d','s','a','w'):
                hold(page,key,300)
                after=frame.evaluate('__survival.snapshot()')
                if abs(after['x']-start['x'])+abs(after['y']-start['y'])>1: break
            assert abs(after['x']-start['x'])+abs(after['y']-start['y'])>1
            assert after['t']>t
            if not touch:
                # A real mouse click on open world terrain moves the player.
                # Use both click types, then ensure keyboard takes over.
                for button in ('left','right'):
                    before=frame.evaluate('__survival.snapshot()')
                    goals=frame.evaluate('__survival.metrics().mouseGoals90||0')
                    box=frame.locator('#world').bounding_box()
                    frame.locator('#world').click(button=button,position={'x':box['width']/2+(-150 if button=='right' else 150),'y':box['height']/2},force=True)
                    wait(frame,f"(__survival.metrics().mouseGoals90||0)>{goals}")
                    wait(frame,f"Math.hypot(__survival.snapshot().x-{before['x']},__survival.snapshot().y-{before['y']})>6")
                hold(page,'w',200)
                wait(frame,"__survival.mouseNavigation()===null")
                snap(page,name+'-mouse-navigation')
            snap(page,name+'-survival')
            wait(frame,"!__survival.combat().pending&&!__survival.combat().evading")
            frame.locator('#actionsExpand29').click()
            frame.locator('#skill').click()
            wait(frame,"(__survival.metrics().scanFxFrames||0)>0&&__survival.identity().skillRemaining>0")
            snap(page,name+'-skill-scan')
            frame.locator('#actionsExpand29').click()
            frame.locator('#dodge88').click()
            wait(frame,"(__survival.metrics().dodgeFxFrames||0)>0&&__survival.combat().dodgeRemaining>0")
            wait(frame,"!__survival.combat().evading")
            perf=frame.evaluate('__survival.metrics()')
            assert perf['canvasPixels']>0 and perf['steps']>0 and perf['raf']
            frame.locator('#pause').click()
            frame.locator('#controlMode29').select_option('icons')
            frame.locator('#exitMode').click()
            wait(page,"!__survivalHost12().active")
            sv=json.loads(saved(page,'survival'));assert sv['schema']==1 and sv['t']>=t
            assert page.evaluate('__qaMusic.length===1')
            tut_raw=saved(page,'survival')
            # Exiting Survival already restores the settings modal; do not click its covered menu button.
            page.locator('#survivalMode12').click()
            wait(page,"__survivalHost12().ready")
            frame=page.locator('#survivalHost12 iframe').element_handle().content_frame()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"window.__survival&&__survival.roster().id==='tut'")
            frame.locator('#pause').click();frame.locator('#save').click()
            tut_raw=saved(page,'survival')
            frame.locator('#rosterSwap90').click()
            wait(page,"__survivalHost12().ready&&__survivalHost12().session.endsWith('-chip')")
            frame=page.locator('#survivalHost12 iframe').element_handle().content_frame()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"window.__survival&&__survival.roster().id==='chip'&&__survival.roster().asset.drawn>0")
            assert frame.locator('#switch').get_attribute('data-state29')=='peach'
            assert saved(page,'survival')==tut_raw
            frame.locator('#pause').click();frame.locator('#save').click()
            chip_raw=saved(page,'survival-chip');assert json.loads(chip_raw)['characterId']=='chip'
            if not touch: frame.locator('#controlMode29').select_option('auto')
            frame.locator('#resume').click()
            if not touch: check_desktop()
            else: check_icons()
            check_world_hud('peach')
            snap(page,name+'-chip-illustrated-world-hud')
            snap(page,name+'-chip-integrated')
            frame.locator('#pause').click()
            frame.locator('#controlMode29').select_option('icons')
            frame.locator('#rosterSwap90').click()
            wait(page,"__survivalHost12().ready&&__survivalHost12().session.endsWith('-tut')")
            frame=page.locator('#survivalHost12 iframe').element_handle().content_frame()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"window.__survival&&__survival.roster().id==='tut'")
            assert frame.evaluate('__survival.snapshot().seed')==sv['seed']
            assert json.loads(saved(page,'survival-chip'))['seed']==json.loads(chip_raw)['seed']
            frame.locator('#pause').click();frame.locator('#exitMode').click()
            wait(page,"!__survivalHost12().active")
            assert page.evaluate('__qaMusic.length===1')
            # The offline cache must serve both documents and preserve actual saved data.
            ctx.set_offline(True)
            page.reload(wait_until='domcontentloaded')
            wait(page,"typeof __integration8919==='function'&&pages.every(i=>i.complete&&i.naturalWidth)")
            assert saved(page,'paradox-trials41')==old
            page.locator('#menu').click()
            assert page.locator('#paradox-music input').input_value()=='31'
            page.locator('#survivalMode12').click()
            wait(page,"__survivalHost12().ready")
            frame=page.locator('#survivalHost12 iframe').element_handle().content_frame()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"window.__survival && __survival.metrics().steps>0")
            assert frame.evaluate('__survival.snapshot().seed')==sv['seed']
            assert frame.evaluate('__survival.snapshot().t')>=sv['t']
            assert frame.locator('#controlMode29').input_value()=='icons'
            assert frame.evaluate("document.documentElement.dataset.controls29==='icons'")
            check_icons()
            snap(page,name+'-offline-survival')
            frame.locator('#pause').click();frame.locator('#rosterSwap90').click()
            wait(page,"__survivalHost12().ready&&__survivalHost12().session.endsWith('-chip')")
            frame=page.locator('#survivalHost12 iframe').element_handle().content_frame()
            frame.locator('#lobbyPlay98').click()
            wait(frame,"window.__survival&&__survival.roster().id==='chip'&&__survival.roster().asset.drawn>0")
            assert frame.evaluate('__survival.snapshot().seed')==json.loads(chip_raw)['seed']
            if not touch:
                frame.locator('#pause').click();frame.locator('#controlMode29').select_option('auto');frame.locator('#resume').click()
                check_desktop()
            else: check_icons()
            snap(page,name+'-offline-chip')
            frame.locator('#pause').click();frame.locator('#controlMode29').select_option('auto');frame.locator('#exitMode').click()
            wait(page,"!__survivalHost12().active")
            page.get_by_role('button',name='Về sảnh Xi Universe',exact=True).click()
            card.wait_for()
            assert not errors,errors
            results.append({'profile':name,'viewport':[w,h],'pass':True,'survivalPerfSample':perf,'note':'Emulated viewport, not physical-device FPS or thermal certification.'})
            (out/f'{args.engine}-results.json').write_text(json.dumps(results,indent=2))
            print('PASS',args.engine,name,'hub, Explore, Devil, Survival, legacy save, audio controls, offline reload and return',flush=True)
            ctx.close()
        browser.close()
finally:
    server.shutdown()


