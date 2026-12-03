"""Real browser gate for PARADOX Early Access, without changing main catalog."""
import argparse,functools,http.server,os,threading
from pathlib import Path
from playwright.sync_api import sync_playwright
ap=argparse.ArgumentParser();ap.add_argument('--engine',required=True);ap.add_argument('--site',required=True);args=ap.parse_args()
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(Path(args.site).resolve())))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
try:
    with sync_playwright() as pw:
        browser=getattr(pw,args.engine).launch(**({'executable_path':os.environ['XI_TEST_BROWSER']} if os.environ.get('XI_TEST_BROWSER') else {}))
        ctx=browser.new_context(viewport={'width':390,'height':844},has_touch=True)
        ctx.add_init_script("""if(window.AudioBufferSourceNode){
          const original=AudioBufferSourceNode.prototype.start;
          window.paradoxLoops=[];
          AudioBufferSourceNode.prototype.start=function(...args){
            const result=original.apply(this,args);
            if(this.loop&&this.buffer?.duration>150)window.paradoxLoops.push(this);
            return result;
          };
        }""")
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
        page.wait_for_function("typeof TOTAL!=='undefined' && TOTAL===28 && typeof pages!=='undefined' && pages.every(i=>i.complete&&i.naturalWidth)",timeout=90000)
        page.wait_for_function("navigator.serviceWorker.controller && navigator.serviceWorker.controller.scriptURL.endsWith('/preview/paradox/sw.js')",timeout=120000)
        # First-launch roster, grouped settings and fixed close control.
        page.get_by_role('button',name='Bắt đầu với Tút',exact=True).click()
        assert page.evaluate("localStorage.getItem('paradox-character40')")=='tut'
        page.locator('#menu').click()
        assert page.locator('.settings-group40').count()==5
        assert not page.get_by_text('Early Access · V0.34',exact=True).is_visible()
        assert not page.get_by_text('Bật mưa',exact=True).is_visible()
        assert not page.get_by_text('Tắt mưa',exact=True).is_visible()
        music=page.locator('#paradox-music')
        assert music.get_by_role('button',name='Nhạc nền: Bật',exact=True).is_visible()
        page.wait_for_function("paradoxLoops.length===1&&paradoxLoops[0].context.state==='running'")
        music.get_by_role('slider').fill('31')
        assert page.evaluate("JSON.parse(localStorage.getItem('xi:game:paradox:music')).volume") == .31
        page.get_by_role('button',name='Hướng dẫn cơ chế',exact=True).click()
        assert page.get_by_text('Dư ảnh & Quay ngược',exact=True).is_visible()
        page.get_by_role('button',name='Quay lại cài đặt',exact=True).click()
        page.locator('.graphics40 [data-mode=ultra]').click()
        assert page.evaluate("perfMode==='ultra' && localStorage.getItem('paradox-perf11')==='ultra'")
        page.locator('.graphics40 [data-mode="30"]').click()
        page.get_by_role('button',name='Đổi nhân vật · Tút',exact=True).click()
        saved=page.evaluate("localStorage.getItem('paradox-chapter10')")
        page.get_by_role('button',name='Chọn Tút',exact=True).click()
        assert page.evaluate("localStorage.getItem('paradox-chapter10')")==saved
        page.locator('#close').click()
        page.locator('#journal').click()
        page.get_by_text('Chưa mở · 27',exact=True).click()
        page.locator('.panel-body').evaluate("(el)=>el.scrollTop=el.scrollHeight")
        assert page.locator('#close').is_visible()
        assert page.locator('#close').evaluate("(el)=>{const r=el.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}")
        page.locator('#close').click()
        assert page.locator('#modal').is_hidden()
        # Extra sectors cannot be bypassed by reaching the goal alone.
        state=page.evaluate("""()=>{let outcome={};for(const index of [5,6]){beginRoom(index);let before=!canFinish40();if(index===5){echoes=[{...active().plates[0]}];seqPos=active().sequence.length}else syncUntil=tick+360;p={x:850,y:380};tickExtra40();let armed=extra40.armed;for(const i of extraLayouts40[index].order){const n=extraLayouts40[index].nodes[i];p={x:n.x,y:n.y};tickExtra40();p={x:810,y:380};tickExtra40()}outcome[index]=before&&armed&&canFinish40();echoes=[]}beginRoom(0);return outcome}""")
        assert all(state.values()),state
        state=page.evaluate("""()=>{beginRoom(7);extra40.armed=true;p={x:840,y:350};tickExtra40();let trap=extra40.mistakes===1&&p.x===788;beginRoom(8);extra40.armed=true;p={x:775,y:210};tickExtra40();let armed=extra40.deadline>0;extra40.clock=extra40.deadline;p={x:830,y:380};tickExtra40();let expired=extra40.mistakes===1&&extra40.seq===0;beginRoom(9);extra40.armed=true;p={x:930,y:245};tickExtra40();let decoy=extra40.mistakes===1&&!canFinish40();beginRoom(0);return {trap,armed,expired,decoy}}""")
        assert all(state.values()),state
        print('PASS forest sectors: hazard, local timeout and decoy')
        state=page.evaluate("""()=>{const out=[];for(const [index,branch] of [[0,0],[1,0],[1,1],[2,0],[3,0],[4,0]]){beginRoom(index);extra40.armed=true;const l=extraLayouts40[index],seq=branch?l.alternate:l.order;let early=true;for(const i of seq){let n=l.nodes[i];p={x:n.x,y:n.y};if(l.holdTicks){const old=extra40.seq;for(let k=0;k<l.holdTicks-1;k++)tickExtra40();early=early&&extra40.seq===old;tickExtra40()}else tickExtra40();p={x:950,y:645};tickExtra40()}out.push({index,branch,ok:canFinish40()&&early})}beginRoom(0);return out}""")
        assert all(x['ok'] for x in state),state
        print('PASS early exploration sectors including both routes and charged seals')

        # Validate walkable paths through each changing maze phase, not teleport-only geometry.
        state=page.evaluate("""()=>{const out={};for(const index of [10,12,14,16]){beginRoom(index);extra40.armed=true;const l=extraLayouts40[index];let start={x:800,y:380},ok=true;for(let stepIndex=0;stepIndex<l.order.length;stepIndex++){extra40.seq=stepIndex;const target=l.nodes[l.order[stepIndex]],q=[start],seen=new Set();let found=false;for(let k=0;k<q.length&&k<20000;k++){const a=q[k];if(dist(a,target)<20){found=true;break}for(const [dx,dy] of [[5,0],[-5,0],[0,5],[0,-5]]){const b={x:a.x+dx,y:a.y+dy},key=b.x+','+b.y;if(b.x<800||b.x>956||b.y<95||b.y>665||seen.has(key)||blocked(b.x,b.y))continue;seen.add(key);q.push(b)}}ok=ok&&found;start=target}out[index]=ok}beginRoom(0);return out}""")
        assert all(state.values()),state
        print('PASS four dynamic mazes: reachable objectives for each phase')

        print('PASS fixed modal header, grouped menu, roster, graphics selection and extended stages')
        # The independent platformer cannot change exploration save state.
        page.locator('#menu').click()
        page.get_by_role('button',name='Vượt màn Bẫy, nhảy, phản xạ').click()
        assert page.get_by_role('button',name='01 · Sàn không đáng tin',exact=True).is_enabled()
        assert page.get_by_role('button',name='02 · Cửa chạy trốn',exact=True).is_disabled()
        page.get_by_role('button',name='01 · Sàn không đáng tin',exact=True).click()
        assert page.locator('#trial41').is_visible()
        assert page.evaluate("paradoxLoops.length===1&&paradoxLoops[0].context.state==='running'")
        state=page.evaluate("""()=>{const save=localStorage.getItem('paradox-chapter10');const before=trial41.totalDeaths;trial41.x=320;trial41.y=500;tickTrial41();const retry=trial41.totalDeaths===before+1&&trial41.x===85;resetTrial41(0);trialInput41('jump',true);tickTrial41();const jump=trial41.vy<0;resetTrial41(1);trial41.x=850;tickTrial41();const fake=trial41.doorMoved&&!trial41.finished;trial41.x=130;trial41.y=310;trial41.vy=0;tickTrial41();const win=trial41.finished&&trial41.unlocked>=2;leaveTrial41();return {retry,jump,fake,win,save:localStorage.getItem('paradox-chapter10')===save}}""")
        assert all(state.values()),state
        assert page.locator('#trial41').is_hidden()
        assert page.evaluate("paradoxLoops.length===1&&paradoxLoops[0].context.state==='running'")
        print('PASS separate platformer mode, jumping, retry, deceptive door and independent progress')
        # Verify the visual animation lifecycle on the existing TUT atlas.
        state=page.evaluate("""()=>{enterTrial41(0);const phases=['push','rise','apex','fall','land','recover','idle'],out={};for(const [dir,key] of [['E','right'],['W','left']]){resetTrial41(0);trial41.x=170;trialInput41(key,true);trialInput41('jump',true);const seen=new Set(),frames=new Set();let valid=true;for(let k=0;k<65;k++){if(k===10)trialInput41(key,false);tickTrial41();const z=trialPose43(trial41);seen.add(z.phase);frames.add(z.frame);valid=valid&&!!M.frames[z.frame]&&z.frame.includes('_'+dir+'_')&&z.sx>.9&&z.sx<1.1&&z.sy>.9&&z.sy<1.1;if(k%10===0)drawTrial41()}out[dir]=valid&&phases.every(x=>seen.has(x))&&frames.size>=4&&trial41.ground}resetTrial41(13);trial41.x=800;for(let k=0;k<80;k++)tickTrial41();const roof=trial41.gravity===-1&&trial41.ground&&trial41.y===roof41;trialInput41('jump',true);const seen=new Set();for(let k=0;k<65;k++){tickTrial41();seen.add(trialPose43(trial41).phase);if(k%10===0)drawTrial41()}const inverse=roof&&phases.every(x=>seen.has(x))&&trial41.y===roof41;resetTrial41(0);const cleared=trial41.landTime===1&&trial41.launchTime===1&&trial41.airTime===0;leaveTrial41();return {...out,inverse,cleared}}""")
        assert all(state.values()),state
        print('PASS TUT jump phases, direction-specific atlas frames, landing and inverted-gravity animation')
        state=page.evaluate("""()=>{enterTrial41(0);const t=trial41,origDraw=drawTrial41,origRaf=window.requestAnimationFrame,origQuality=quality,origMode=perfMode;cancelAnimationFrame(t.raf);let rows=[];try{window.requestAnimationFrame=()=>1;for(const hz of [30,60,90,120])for(const rate of [30,60]){resetTrial41(0);quality=rate;perfMode=String(rate);t.drawCost=0;t.frameCount=0;let valid=true;drawTrial41=(alpha,dt)=>{const p=renderPosition44(t,alpha);valid=valid&&Number.isFinite(p.x)&&Number.isFinite(p.y)&&alpha>=-1e-6&&alpha<=1.000001&&dt>=0;smoothPose44(t,trialPose43(t,p.walk,p.poseTime),dt)};for(let i=0;i<=hz*3;i++)frameTrial41(100+i*1000/hz);rows.push({hz,rate,frames:t.frameCount,elapsed:t.elapsed,valid})}resetTrial41(0);t.x=200;trialInput41('right',true);tickTrial41();const middle=renderPosition44(t,.5);const interp=Math.abs(middle.x-(t.prevX+t.x)/2)<1e-9;dieTrial41();const reset=t.prevX===t.x&&t.prevY===t.y&&t.visualSX===1&&t.visualSY===1;return {rows,interp,reset}}finally{drawTrial41=origDraw;window.requestAnimationFrame=origRaf;quality=origQuality;perfMode=origMode;t.raf=0;leaveTrial41()}}""")
        assert state['interp'] and state['reset'],state
        assert all(x['valid'] and abs(x['elapsed']-3)<.035 and abs(x['frames']-(min(x['hz'],x['rate'])*3+1))<=1 for x in state['rows']),state
        print('PASS refresh-independent simulation and 30/60 FPS draw cadence at 30/60/90/120 Hz')


        # Replay legal keyboard-style movement/jump inputs through the actual game physics.
        routes=[[[1,9,0],[1,9,0],[1,9,0],[1,49,54],[1,9,0],[1,9,0],[1,49,54],[1,49,54],[1,9,0],[1,3,0],[1,64,0],[1,49,34],[0,24,0],[1,32,0],[1,49,49],[1,35,0],[1,49,49],[1,75,0]],[[1,9,0],[1,3,0],[1,49,54],[1,49,36],[1,49,54],[1,49,36],[-1,49,54],[-1,49,42],[-1,49,30],[-1,49,54]],[[1,9,0],[1,9,0],[1,9,0],[1,9,0],[1,49,54],[1,49,42],[1,49,30],[1,49,54],[1,44,0],[1,49,49],[1,32,0],[1,49,49],[1,16,0],[1,49,49],[1,24,0],[1,54,0],[1,49,49],[1,83,0]],[[1,9,0],[1,9,0],[1,49,54],[1,3,0],[-1,3,0],[-1,49,48],[1,49,48],[1,49,42],[1,68,0],[1,49,33],[0,28,0],[1,180,0],[1,49,33],[0,28,0],[1,73,0],[1,49,33],[0,28,0],[1,101,0]],[[1,9,0],[1,9,0],[1,9,0],[1,49,54],[1,3,0],[1,49,42],[1,49,42],[1,49,48],[-1,49,54],[-1,49,54],[-1,49,24],[-1,9,0],[-1,49,54],[-1,9,0],[-1,9,0]],[[1,9,0],[1,9,0],[1,49,54],[1,49,54],[1,49,54],[1,9,0],[1,9,0],[1,9,0],[1,9,0],[1,3,0],[1,53,0],[1,49,49],[1,18,0],[1,49,49],[1,63,0],[1,49,49],[1,13,0],[1,49,49],[1,26,0],[1,49,49],[1,58,0]],[[1,9,0],[1,9,0],[1,9,0],[1,49,54],[1,49,42],[1,9,0],[1,3,0],[1,3,0],[1,49,48],[1,9,0],[1,9,0],[1,3,0],[-1,9,0],[-1,9,0],[-1,49,54],[-1,49,54],[-1,49,54],[-1,9,0],[-1,9,0],[-1,3,0]],[[1,9,0],[1,9,0],[1,9,0],[1,3,0],[1,3,0],[1,49,36],[1,49,41],[1,12,0],[1,49,42],[1,49,40]],[[1,42,0],[1,49,30],[1,49,45],[1,9,0],[1,49,49],[1,31,0],[1,61,0],[1,49,49],[1,49,49],[1,49,0],[1,49,49],[1,36,0],[1,71,0],[1,49,49],[1,109,0]],[[1,9,0],[1,9,0],[1,9,0],[1,49,54],[1,49,42],[1,9,0],[1,3,0],[1,3,0],[1,49,48],[1,9,0],[1,9,0],[1,3,0],[-1,9,0],[-1,9,0],[-1,49,54],[-1,49,54],[-1,49,54],[-1,9,0],[-1,9,0],[-1,3,0],[1,11,0],[1,49,54],[1,49,42],[1,9,0],[1,3,0],[1,3,0],[1,49,48],[1,9,0],[1,9,0],[1,3,0]]]
        state=page.evaluate("""routes=>{const save=localStorage.getItem('paradox-chapter10'),before=localStorage.getItem('paradox-trials41');enterTrial41(0);const results=[];for(let i=0;i<routes.length;i++){resetTrial41(i);const deaths=trial41.totalDeaths;for(const [d,n,run] of routes[i]){trialInput41('jump',false);if(run)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('left',d<0&&(!run||k<run));trialInput41('right',d>0&&(!run||k<run));tickTrial41();}trialInput41('jump',false);if(trial41.finished||trial41.totalDeaths>deaths)break}results.push({level:i+1,win:trial41.finished,deaths:trial41.totalDeaths-deaths,x:trial41.x,y:trial41.y});}resetTrial41(7);trial41.x=520;tickTrial41();const savedPoint=trial41.checkpoint===0;dieTrial41();const retry=savedPoint&&trial41.x===85;leaveTrial41();if(before===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',before);return {results,retry,save:localStorage.getItem('paradox-chapter10')===save}}""",routes)
        assert all(x['win'] and x['deaths']==0 for x in state['results']),state
        assert state['retry'] and state['save'],state
        print('PASS complete legal input routes across ten platformer stages and checkpoint')
        # Replay all three deterministic variants of the long stage, including deliberate waits.
        state=page.evaluate("""()=>{const before=localStorage.getItem('paradox-trials41');enterTrial41(10);const l=trialLevels41[10],out=[];for(let v=0;v<3;v++){resetTrial41(10);trial41.deaths=v;trial41.variant=v;resetTrial41(10,true);const deaths=trial41.totalDeaths,choice=[0,58,63][v],positions=[...l.gaps.map(g=>({x:g[0]-25,jump:true})),...l.falling.map((f,i)=>({x:f.trigger+12,wait:i}))].sort((a,b)=>a.x-b.x);function move(d,n,j=false){trialInput41('jump',false);if(j)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished&&trial41.totalDeaths===deaths;k++){trialInput41('left',d<0);trialInput41('right',d>0);tickTrial41()}trialInput41('jump',false)}for(const a of positions){if(trial41.totalDeaths!==deaths||trial41.finished)break;let n=Math.round((a.x-trial41.x)/(245/60));if(n>0)move(1,n);if(trial41.totalDeaths!==deaths)break;if(a.jump)move(1,49,true);else if(choice&(1<<a.wait))move(0,90)}if(trial41.totalDeaths===deaths&&!trial41.finished)move(1,120);out.push({v,win:trial41.finished,checkpoint:trial41.checkpoint,seconds:trial41.elapsed,deaths:trial41.totalDeaths-deaths})}resetTrial41(10);trial41.x=1560;tickTrial41();dieTrial41();const retry=trial41.x===1560&&trial41.variant===0;resetTrial41(10);trial41.x=2000;tickTrial41();drawTrial41();const camera=trial41.camX>0&&Math.abs(trialCanvas41.width/trialCanvas41.height-2.5)<.02&&trial41.chaseX!==null;leaveTrial41();if(before===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',before);return {out,retry,camera}}""")
        assert all(v['win'] and v['deaths']==0 and v['checkpoint']==1560 and v['seconds']>15 for v in state['out']),state
        assert state['retry'] and state['camera'],state
        print('PASS long scrolling gauntlet: three legal input routes, changing traps, checkpoints and camera')
        # Exercise the predicted-landing and reversal traps, not just static coordinates.
        state=page.evaluate("""base=>{const before=localStorage.getItem('paradox-trials41');enterTrial41(11);let out=[];function move(d,n,j,run=n){trialInput41('jump',false);if(j)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('left',d<0&&k<run);trialInput41('right',d>0&&k<run);tickTrial41()}trialInput41('jump',false)}for(let v=0;v<3;v++){resetTrial41(11);trial41.deaths=v;trial41.variant=v;resetTrial41(11,true);let deaths=trial41.totalDeaths,l=trialLevels41[11];for(const [a,b] of l.gaps){move(1,Math.round((a-12-trial41.x)/(245/60)),false);move(1,49,true,34+6*v);move(0,24,false);move(1,16,false);if(trial41.totalDeaths!==deaths)break}if(trial41.totalDeaths===deaths)move(1,Math.ceil((l.exit-trial41.x)/(245/60))+8,false);out.push({v,win:trial41.finished,deaths:trial41.totalDeaths-deaths,checkpoint:trial41.checkpoint})}let first=[];for(let v=0;v<3;v++){resetTrial41(0);trial41.deaths=v;trial41.variant=v;resetTrial41(0,true);let deaths=trial41.totalDeaths;for(const [d,n,run] of [...base,[1,64,0],[1,49,34],[0,v===2?12:24,0],[1,32,0],[1,49,49],[1,35,0],[1,49,49],[1,75,0]])move(d,n,!!run,run||n);first.push(trial41.finished&&trial41.totalDeaths===deaths&&trial41.checkpoint===0)}resetTrial41(11);trial41.x=1360;trialInput41('right',true);tickTrial41();trialInput41('right',false);trialInput41('left',true);tickTrial41();const counter=!!trial41.counterTimers[0];resetTrial41(11);trial41.x=265;trialInput41('right',true);trialInput41('jump',true);tickTrial41();const reactive=!!trial41.landingTimers[0];drawTrial41();const art=trialArt41;drawTrial41();const cached=art===trialArt41&&art.bg.width===768&&art.tile.width===160;leaveTrial41();if(before===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',before);return {out,first,counter,reactive,cached}}""",[[1,9,0],[1,9,0],[1,9,0],[1,49,54],[1,9,0],[1,9,0],[1,49,54],[1,49,54],[1,9,0],[1,3,0]])
        assert all(x['win'] and x['deaths']==0 and x['checkpoint']==3680 for x in state['out']),state
        assert all(state['first']) and state['counter'] and state['reactive'] and state['cached'],state
        print('PASS expanded opening stage, reactive landing variants, reversal traps and cached artwork')
        state=page.evaluate("""paths=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(12);let out=[];for(const [i,v,route] of paths){resetTrial41(i);trial41.deaths=v;trial41.variant=v;resetTrial41(i,true);let deaths=trial41.totalDeaths,high=false;for(const [d,n,run] of route){trialInput41('jump',false);if(run)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('left',d<0&&(!run||k<run));trialInput41('right',d>0&&(!run||k<run));tickTrial41();if(trial41.ground&&trial41.y<floor41)high=true;if(trial41.totalDeaths!==deaths)break}if(trial41.totalDeaths!==deaths||trial41.finished)break}out.push({i,v,win:trial41.finished,deaths:trial41.totalDeaths-deaths,high,checkpoint:trial41.checkpoint})}leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return out}""",[[2,0,[[1,9,0],[1,9,0],[1,9,0],[1,9,0],[1,49,54],[1,49,42],[1,49,30],[1,49,54],[1,44,0],[1,49,49],[1,32,0],[1,49,49],[1,16,0],[1,49,49],[1,24,0],[1,54,0],[1,49,49],[1,83,0]]],[2,1,[[1,9,0],[1,9,0],[1,9,0],[1,9,0],[1,49,54],[1,49,42],[1,49,30],[1,49,54],[1,44,0],[1,49,49],[1,32,0],[1,49,49],[1,16,0],[1,49,49],[1,24,0],[1,54,0],[1,49,49],[1,83,0]]],[2,2,[[1,9,0],[1,9,0],[1,9,0],[1,9,0],[1,49,54],[1,49,42],[1,49,30],[1,49,54],[1,44,0],[1,49,49],[1,32,0],[1,49,49],[1,16,0],[1,49,49],[1,24,0],[1,54,0],[1,49,49],[1,83,0]]],[3,0,[[1,9,0],[1,9,0],[1,49,54],[1,3,0],[-1,3,0],[-1,49,48],[1,49,48],[1,49,42],[1,68,0],[1,49,33],[0,28,0],[1,180,0],[1,49,33],[0,28,0],[1,73,0],[1,49,33],[0,28,0],[1,101,0]]],[3,1,[[1,9,0],[1,9,0],[1,49,54],[1,3,0],[-1,3,0],[-1,49,48],[1,49,48],[1,49,42],[1,65,0],[1,49,40],[0,25,0],[1,173,0],[1,49,40],[0,25,0],[1,66,0],[1,49,40],[0,25,0],[1,97,0]]],[3,2,[[1,9,0],[1,9,0],[1,49,54],[1,3,0],[-1,3,0],[-1,49,48],[1,49,48],[1,49,42],[1,65,0],[1,49,40],[0,25,0],[1,173,0],[1,49,40],[0,25,0],[1,66,0],[1,49,40],[0,25,0],[1,97,0]]],[12,0,[[1,28,0],[1,62,44],[1,62,36],[1,62,36],[1,54,0],[1,62,44],[1,62,40],[1,62,36],[1,5,0],[0,90,0],[1,57,0],[1,62,44],[1,62,36],[1,62,36],[1,64,0],[1,62,44],[1,62,40],[1,62,36],[0,90,0],[1,66,0],[1,49,49],[1,120,0]]],[12,1,[[1,28,0],[1,62,44],[1,62,36],[1,62,36],[1,54,0],[1,62,44],[1,62,40],[1,62,36],[1,5,0],[0,90,0],[1,57,0],[1,62,44],[1,62,36],[1,62,36],[1,64,0],[1,62,44],[1,62,40],[1,62,36],[0,90,0],[1,66,0],[1,49,49],[1,120,0]]],[12,2,[[1,28,0],[1,62,44],[1,62,36],[1,62,36],[1,54,0],[1,62,44],[1,62,40],[1,62,36],[1,5,0],[0,90,0],[1,57,0],[1,62,44],[1,62,36],[1,62,36],[1,64,0],[1,62,44],[1,62,40],[1,62,36],[0,90,0],[1,66,0],[1,49,49],[1,120,0]]]])
        assert all(x['win'] and x['deaths']==0 and (x['i']!=12 or (x['high'] and x['checkpoint']==0)) for x in state),state
        print('PASS extended stages three and four and all elevated platform routes')
        state=page.evaluate("""paths=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(13);let out=[];for(const [i,v,route] of paths){resetTrial41(i);trial41.deaths=v;trial41.variant=v;resetTrial41(i,true);let deaths=trial41.totalDeaths,roof=false,normal=false;for(const [d,n,run] of route){trialInput41('jump',false);if(run)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('left',d<0&&(!run||k<run));trialInput41('right',d>0&&(!run||k<run));tickTrial41();if(trial41.gravity<0&&trial41.ground&&trial41.y===roof41)roof=true;if(roof&&trial41.gravity===1&&trial41.ground&&trial41.y===floor41)normal=true;if(trial41.totalDeaths!==deaths)break}if(trial41.totalDeaths!==deaths||trial41.finished)break}out.push({i,v,win:trial41.finished,deaths:trial41.totalDeaths-deaths,roof,normal,checkpoint:trial41.checkpoint})}leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return out}""",[[5,0,[[1,9,0],[1,9,0],[1,49,54],[1,49,54],[1,49,54],[1,9,0],[1,9,0],[1,9,0],[1,9,0],[1,3,0],[1,53,0],[1,49,49],[1,18,0],[1,49,49],[1,63,0],[1,49,49],[1,13,0],[1,49,49],[1,26,0],[1,49,49],[1,58,0]]],[5,1,[[1,9,0],[1,9,0],[1,49,54],[1,49,54],[1,49,54],[1,9,0],[1,9,0],[1,9,0],[1,9,0],[1,3,0],[1,53,0],[1,49,49],[1,18,0],[1,49,49],[1,63,0],[1,49,49],[1,13,0],[1,49,49],[1,26,0],[1,49,49],[1,58,0]]],[5,2,[[1,9,0],[1,9,0],[1,49,54],[1,49,54],[1,49,54],[1,9,0],[1,9,0],[1,9,0],[1,9,0],[1,3,0],[1,53,0],[1,49,49],[1,18,0],[1,49,49],[0,90,0],[1,63,0],[1,49,49],[1,13,0],[1,49,49],[1,26,0],[1,49,49],[1,58,0]]],[8,0,[[1,42,0],[1,49,30],[1,49,45],[1,9,0],[1,49,49],[1,31,0],[1,61,0],[1,49,49],[1,49,49],[1,49,0],[1,49,49],[1,36,0],[1,71,0],[1,49,49],[1,109,0]]],[8,1,[[1,42,0],[1,49,30],[1,49,45],[1,9,0],[1,49,49],[1,31,0],[1,61,0],[1,49,49],[1,49,49],[1,49,0],[1,49,49],[1,36,0],[1,71,0],[1,49,49],[1,109,0]]],[8,2,[[1,42,0],[1,49,30],[1,49,45],[1,9,0],[1,49,49],[1,31,0],[1,61,0],[1,49,49],[1,49,49],[1,49,0],[1,49,49],[1,36,0],[0,90,0],[1,71,0],[1,49,49],[1,109,0]]],[13,0,[[1,186,0],[1,49,45],[1,7,0],[1,49,45],[1,45,0],[1,49,45],[1,108,0],[1,49,45],[1,129,0],[1,49,45],[1,10,0],[1,49,45],[1,46,0],[1,49,45],[1,105,0],[1,49,45],[1,100,0]]],[13,1,[[1,186,0],[1,49,45],[1,7,0],[1,49,45],[1,45,0],[1,49,45],[1,108,0],[1,49,45],[1,129,0],[1,49,45],[1,10,0],[1,49,45],[1,46,0],[1,49,45],[1,105,0],[1,49,45],[1,100,0]]],[13,2,[[1,186,0],[1,49,45],[1,7,0],[1,49,45],[1,45,0],[1,49,45],[1,108,0],[1,49,45],[1,129,0],[1,49,45],[1,10,0],[1,49,45],[1,46,0],[1,49,45],[1,105,0],[1,49,45],[1,100,0]]]])
        assert all(x['win'] and x['deaths']==0 and (x['i']!=13 or (x['roof'] and x['normal'] and x['checkpoint']==0)) for x in state),state
        print('PASS extended timed and pursuit levels, inverted gravity and full roof-to-floor routes')
        state=page.evaluate("""paths=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(14);let out=[];function move(d,n,run=0){trialInput41('jump',false);if(run)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('left',d<0&&(!run||k<run));trialInput41('right',d>0&&(!run||k<run));tickTrial41()}trialInput41('jump',false)}for(const [i,v,route] of paths){resetTrial41(i);trial41.deaths=v;trial41.variant=v;resetTrial41(i,true);const deaths=trial41.totalDeaths;for(const r of route){move(...r);if(trial41.totalDeaths!==deaths||trial41.finished)break}out.push({i,v,win:trial41.finished,deaths:trial41.totalDeaths-deaths,checkpoint:trial41.checkpoint})}resetTrial41(14);move(1,80);const wrong=trial41.deaths===1&&trial41.x<380;resetTrial41(14);const sec=memorySection41(trialLevels41[14],trial41);for(const x of sec.gates)trial41.memoryPassed.add(x);trial41.x=1450;tickTrial41();const reached=trial41.memoryPart===1&&trial41.checkpoint===0;dieTrial41();const retry=trial41.x===85&&trial41.memoryPart===0&&trial41.memoryPassed.size===0;resetTrial41(14);trial41.x=1450;tickTrial41();const skip=trial41.deaths===1&&trial41.checkpoint===0;resetTrial41(15);trial41.x=750;move(0,70);const echo=trial41.deaths===1;leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return {out,wrong,reached,retry,skip,echo}}""",[[14,0,[[1,50,0],[1,49,49],[1,34,0],[1,36,0],[1,49,49],[1,33,0],[1,49,49],[1,36,0],[1,60,0],[1,31,0],[1,49,49],[1,35,0],[1,31,0],[1,49,49],[1,49,49],[1,41,0],[1,38,0],[1,49,49],[1,10,0],[1,49,49],[1,34,0],[1,34,0],[1,49,49],[1,3,0],[1,49,49],[1,50,0],[1,62,0],[1,32,0],[1,49,49],[1,5,0],[1,49,49],[1,2,0],[1,49,49],[1,30,0],[1,66,0]]],[14,1,[[1,50,0],[1,49,49],[1,34,0],[1,36,0],[1,49,49],[1,33,0],[1,49,49],[1,36,0],[1,60,0],[1,31,0],[1,49,49],[1,35,0],[1,31,0],[1,49,49],[1,49,49],[1,41,0],[1,38,0],[1,49,49],[1,10,0],[1,49,49],[1,34,0],[1,34,0],[1,49,49],[1,3,0],[1,49,49],[1,50,0],[1,62,0],[1,32,0],[1,49,49],[1,5,0],[1,49,49],[1,2,0],[1,49,49],[1,30,0],[1,66,0]]],[14,2,[[1,50,0],[1,49,49],[1,34,0],[1,36,0],[1,49,49],[1,33,0],[1,49,49],[1,36,0],[1,60,0],[1,31,0],[1,49,49],[1,35,0],[1,31,0],[1,49,49],[1,49,49],[1,41,0],[1,38,0],[1,49,49],[1,10,0],[1,49,49],[1,34,0],[1,34,0],[1,49,49],[1,3,0],[1,49,49],[1,50,0],[1,62,0],[1,32,0],[1,49,49],[1,5,0],[1,49,49],[1,2,0],[1,49,49],[1,30,0],[1,66,0]]],[15,0,[[1,80,0],[1,49,49],[0,24,0],[1,124,0],[1,49,49],[0,24,0],[1,8,0],[0,90,0],[1,139,0],[1,49,49],[0,24,0],[1,152,0],[1,49,34],[0,24,0],[1,74,0],[0,90,0],[1,91,0],[1,49,49],[0,24,0],[1,151,0],[1,49,49],[0,24,0],[1,152,0],[1,49,34],[0,24,0],[1,133,0],[1,49,49],[0,24,0],[1,65,0]]],[15,1,[[1,80,0],[1,49,49],[0,24,0],[1,124,0],[1,49,49],[0,24,0],[1,8,0],[0,90,0],[1,139,0],[1,49,49],[0,24,0],[1,150,0],[1,49,37],[0,24,0],[1,73,0],[0,90,0],[1,91,0],[1,49,49],[0,24,0],[1,151,0],[1,49,49],[0,24,0],[1,150,0],[1,49,37],[0,24,0],[1,132,0],[1,49,49],[0,24,0],[1,65,0]]],[15,2,[[1,80,0],[1,49,49],[0,24,0],[1,124,0],[1,49,49],[0,24,0],[1,8,0],[0,90,0],[1,139,0],[1,49,49],[0,24,0],[1,150,0],[1,49,43],[0,24,0],[1,67,0],[0,90,0],[1,91,0],[1,49,49],[0,24,0],[1,151,0],[1,49,49],[0,24,0],[1,150,0],[1,49,43],[0,24,0],[1,126,0],[1,49,49],[0,24,0],[1,65,0]]]])
        assert all(x['win'] and x['deaths']==0 and x['checkpoint']==0 for x in state['out']),state
        assert all(state[k] for k in ('wrong','reached','retry','skip','echo')),state
        print('PASS memory gate sequences, echo pursuit, intermediate doors and checkpoint respawn')
        state=page.evaluate("""()=>{enterTrial41(0);const policy=trialLevels41.every(l=>l.checkpoints.length===(l.sectors.length<6?0:1)&&(!l.checkpoints.length||l.checkpoints[0]===l.sectors[respawnIndex44(l.sectors.length)]));const placement=respawnIndex44(6)===2&&respawnIndex44(7)===3;resetTrial41(10);trial41.x=1560;tickTrial41();const captured=trial41.checkpoint===1560;trial41.x=2900;tickTrial41();const single=trial41.checkpoint===1560;const variant=trial41.variant;dieTrial41();const retry=trial41.x===1560&&trial41.variant===variant;leaveTrial41();return {policy,placement,captured,single,retry}}""")
        assert all(state.values()),state
        print('PASS one-checkpoint rule, correct stage placement and stable retry pattern')
        state=page.evaluate("""route=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(16);const l=trialLevels41[16],death=trial41.totalDeaths;let ridden=false;for(const [d,n,r] of route){trialInput41('jump',false);if(r)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('right',d>0&&(!r||k<r));tickTrial41();ridden=ridden||trial41.ride>=0}if(trial41.totalDeaths!==death||trial41.finished)break}const win=trial41.finished&&trial41.totalDeaths===death&&trial41.checkpoint===1730&&ridden;resetTrial41(16);trial41.x=480;trial41.y=242;trial41.ride=0;trial41.ground=true;for(let k=0;k<12;k++)tickTrial41();const carry=trial41.ride===0&&trial41.x>485;resetTrial41(16);trial41.x=375;trial41.y=206;trial41.vy=10;tickTrial41();const armed=trial41.fakeSince[6]!==undefined;for(let k=0;k<14;k++)tickTrial41();const fake=armed&&platformGone45(l.platforms[6],trial41,6);leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return {win,carry,fake}}""",[[1,54,0],[1,49,38],[1,75,49],[1,116,0],[1,49,38],[1,75,49],[1,115,0],[1,49,38],[1,75,49],[1,109,0],[1,49,38],[1,75,49],[1,118,0],[1,49,38],[1,75,49],[1,113,0],[1,49,38],[1,75,49],[1,74,0]])
        assert all(state.values()),state
        print('PASS moving-platform ride, deceptive platform collapse and complete six-sector route')
        # Actual hazard causes and the bounded visual-only respawn transition.
        state=page.evaluate("""()=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(0);const out={};function check(kind,i,setup){resetTrial41(i);setup();const before=trial41.totalDeaths;tickTrial41();out[kind]=deathFX46?.kind===kind&&trial41.totalDeaths===before+1&&trial41.x===85;if(deathFX46)drawTrial41(1,1/60,deathFX46)}check('spike',0,()=>{trial41.x=742});check('crush',10,()=>{trial41.x=fallX41(trialLevels41[10].falling[0],trial41);trial41.fallTimers[0]=0;trial41.clock=.8});check('void',0,()=>{trial41.x=330;trial41.y=500;trial41.ground=false});check('roof',13,()=>{trial41.x=1130;trial41.y=-90;trial41.gravity=-1;trial41.ground=false});check('memory',14,()=>{trial41.x=379;trialInput41('right',true)});resetTrial41(16);trial41.x=375;trial41.y=206;trial41.vy=10;tickTrial41();let collapse=false;for(let k=0;k<25;k++){tickTrial41();collapse=collapse||trialPose43(trial41).phase==='collapse'}out.collapse=collapse;resetTrial41(10);trial41.x=1560;tickTrial41();trial41.x=1700;dieTrial41('crush');const checkpoint=trial41.x===1560,elapsed=trial41.elapsed,variant=trial41.variant,raf=window.requestAnimationFrame;cancelAnimationFrame(trial41.raf);try{window.requestAnimationFrame=()=>1;for(let i=0;i<18;i++)frameTrial41(100+i*1000/60);out.transition=checkpoint&&deathFX46===null&&trial41.elapsed===elapsed&&trial41.variant===variant;frameTrial41(420);frameTrial41(440);out.resume=trial41.elapsed>elapsed}finally{window.requestAnimationFrame=raf;leaveTrial41()}if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return out}""")
        assert all(state.values()),state
        print('PASS distinct TUT failure causes, collapsing-platform pose, finite respawn presentation and resumed physics')
        state=page.evaluate("""route=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(17);const l=trialLevels41[17],death=trial41.totalDeaths;for(const [d,n,r] of route){trialInput41('jump',false);if(r)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('right',d>0&&(!r||k<r));tickTrial41()}if(trial41.totalDeaths!==death||trial41.finished)break}const win=trial41.finished&&trial41.totalDeaths===death&&trial41.checkpoint===2800&&l.checkpoints.length===1;resetTrial41(17);trial41.x=310;tickTrial41();const armed=trial41.chainTimers[0]!==undefined;trial41.x=450;trial41.clock=trial41.chainTimers[0]+.3;tickTrial41();const impact=deathFX46?.kind==='spike';resetTrial41(17);const a=terrain47(l,trial41),b=terrain47(l,trial41);resetTrial41(0);const before=terrain47(trialLevels41[0],trial41);trial41.x=430;tickTrial41();for(let i=0;i<20;i++)tickTrial41();const after=terrain47(trialLevels41[0],trial41);const cache=a===b&&before!==after&&after.some(x=>x[0]===445);leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return {win,armed,impact,cache}}""",[[1,76,0],[1,49,38],[1,13,0],[0,24,0],[1,49,49],[1,40,0],[1,58,0],[1,49,38],[1,33,0],[0,24,0],[1,49,49],[1,44,0],[1,74,0],[1,49,38],[1,21,0],[0,36,0],[1,49,49],[1,46,0],[1,69,0],[1,49,38],[1,20,0],[0,36,0],[1,49,49],[1,62,0],[1,66,0],[1,49,38],[1,23,0],[0,36,0],[1,49,49],[1,59,0],[1,63,0],[1,49,38],[1,29,0],[0,48,0],[1,49,49],[1,58,0],[1,69,0],[1,49,38],[1,33,0],[0,48,0],[1,49,49],[1,43,0],[1,51,0]])
        assert all(state.values()),state
        print('PASS seven-sector chain trap stage, deterministic trigger, single checkpoint and terrain cache invalidation')
        state=page.evaluate("""route=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(18);const l=trialLevels41[18],death=trial41.totalDeaths;for(const [d,n,r] of route){trialInput41('jump',false);if(r)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('right',d>0&&(!r||k<r));tickTrial41()}if(trial41.totalDeaths!==death||trial41.finished)break}const win=trial41.finished&&trial41.totalDeaths===death&&trial41.mazePassed===13&&trial41.checkpoint===2050;resetTrial41(18);trial41.x=339;trialInput41('right',true);tickTrial41();const blocked=trial41.x===339&&trial41.mazePassed===0;trial41.x=339;trial41.y=220;trial41.ground=false;tickTrial41();const open=trial41.x>340&&trial41.mazePassed===1;trial41.x=2050;trial41.checkpoint=2050;dieTrial41('spike');const retry=trial41.x===2050&&trial41.mazePassed===4&&l.checkpoints.length===1;leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return {win,blocked,open,retry}}""",[[1,40,0],[1,49,49],[1,35,0],[1,29,0],[1,49,49],[1,96,0],[1,29,0],[1,49,49],[1,15,0],[1,49,49],[1,71,0],[1,49,49],[1,34,0],[1,46,0],[1,49,49],[1,89,0],[1,36,0],[1,49,49],[1,25,0],[1,49,49],[1,63,0],[1,49,49],[1,35,0],[1,56,0],[1,49,49],[1,69,0],[1,29,0],[1,49,49],[1,30,0],[1,31,0],[1,49,49],[1,78,0]])
        assert all(state.values()),state
        print('PASS complete shifting maze route, physical gate blockage, opening and single checkpoint restore')
        state=page.evaluate("""route=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(19);const l=trialLevels41[19],death=trial41.totalDeaths;for(const [d,n,r] of route){trialInput41('jump',false);if(r)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('right',d>0&&(!r||k<r));tickTrial41()}if(trial41.totalDeaths!==death||trial41.finished)break}const win=trial41.finished&&trial41.totalDeaths===death&&trial41.checkpoint===3140&&trial41.shiftOpen.filter(Boolean).length===7;resetTrial41(19);const before=terrain47(l,trial41),solid=solidTrial41(550,l);trial41.x=350;tickTrial41();for(let i=0;i<20;i++)tickTrial41();const after=terrain47(l,trial41),opened=trial41.shiftOpen[0]&&!solidTrial41(550,l)&&after!==before&&after===terrain47(l,trial41);dieTrial41('void');const restored=trial41.x===85&&solidTrial41(550,l)&&!trial41.shiftOpen[0]&&trial41.variant===0;leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return {win,solid,opened,restored}}""",[[1,99,0],[1,49,49],[1,33,0],[0,60,0],[1,49,49],[1,30,0],[1,84,0],[1,49,49],[1,33,0],[0,60,0],[1,49,49],[1,29,0],[1,80,0],[1,49,49],[1,33,0],[0,60,0],[1,49,49],[1,34,0],[1,80,0],[1,49,49],[1,33,0],[0,60,0],[1,49,49],[1,34,0],[1,80,0],[1,49,49],[1,33,0],[0,60,0],[1,49,49],[1,34,0],[1,80,0],[1,49,49],[1,33,0],[0,60,0],[1,49,49],[1,34,0],[1,80,0],[1,49,49],[1,33,0],[0,60,0],[1,49,49],[1,30,0],[1,44,0]])
        assert all(state.values()),state
        print('PASS deforming ground collision, deterministic restoration, cache invalidation and seven-sector route')
        state=page.evaluate("""route=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(20);const l=trialLevels41[20],death=trial41.totalDeaths;for(const [d,n,r] of route){trialInput41('jump',false);if(r)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('right',d>0&&(!r||k<r));tickTrial41()}if(trial41.totalDeaths!==death||trial41.finished)break}const win=trial41.finished&&trial41.totalDeaths===death&&trial41.checkpoint===1860;resetTrial41(20);const a=l.platforms[0];trial41.x=a.x+70;trial41.y=platformY50(a,0);trial41.ride=0;trial41.ground=true;let stable=true;for(let i=0;i<180;i++){tickTrial41();stable=stable&&trial41.ground&&trial41.ride===0&&Math.abs(trial41.y-platformY50(a,trial41.clock))<.001&&Math.abs(trial41.x-platformX45(a,trial41.clock)-70)<.001}trialInput41('jump',true);tickTrial41();const detach=!trial41.ground&&trial41.ride===-1;leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return {win,stable,detach}}""",[[1,59,0],[1,55,38],[1,78,54],[1,131,0],[1,55,38],[1,78,49],[1,135,0],[1,55,38],[1,78,49],[1,133,0],[1,55,38],[1,78,49],[1,132,0],[1,55,42],[1,78,49],[1,134,0],[1,55,38],[1,78,49],[1,152,0]])
        assert all(state.values()),state
        print('PASS two-axis platform support, full oscillation ride, jumping detach and complete six-sector route')
        state=page.evaluate("""route=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(21);const l=trialLevels41[21],death=trial41.totalDeaths;for(const [d,n,r] of route){trialInput41('jump',false);if(r)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('right',d>0&&(!r||k<r));tickTrial41()}if(trial41.totalDeaths!==death||trial41.finished)break}const win=trial41.finished&&trial41.totalDeaths===death&&trial41.checkpoint===3000&&l.checkpoints.length===1;resetTrial41(21);trial41.x=460;tickTrial41();const armed=trial41.decoyTimers[0]!==undefined;for(let i=0;i<30&&deathFX46===null;i++)tickTrial41();const impact=deathFX46?.kind==='crush'&&trial41.x===85&&!trial41.finished;resetTrial41(21);trial41.x=3000;tickTrial41();trial41.x=3460;tickTrial41();for(let i=0;i<30&&deathFX46===null;i++)tickTrial41();const retry=deathFX46?.kind==='crush'&&trial41.x===3000&&trial41.decoyTimers.length===0;leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return {win,armed,impact,retry}}""",[[1,70,0],[1,49,49],[1,22,0],[1,49,49],[1,125,0],[1,49,49],[1,17,0],[1,49,49],[1,130,0],[1,49,49],[1,17,0],[1,49,49],[1,129,0],[1,49,49],[1,18,0],[1,49,49],[1,129,0],[1,49,49],[1,18,0],[1,49,49],[1,129,0],[1,49,49],[1,17,0],[1,49,49],[1,130,0],[1,49,49],[1,17,0],[1,49,49],[1,59,0],[1,49,49],[1,69,0]])
        assert all(state.values()),state
        print('PASS deceptive exits, crush animation, deterministic retries and complete eight-sector route')
        # Check device classes using real browser viewport changes, physical keys, and resolution policy.
        for width,height in [(360,800),(800,360),(926,428),(1366,768),(1920,1080)]:
            page.set_viewport_size({'width':width,'height':height})
            state=page.evaluate("""()=>{enterTrial41(0);resizeTrial52();const c=trialCanvas41,r=trialLayer41.getBoundingClientRect(),buttons=[...trialLayer41.querySelectorAll('footer button:not([hidden])')];return {width:c.width,height:c.height,ratio:c.width/c.height,visible:buttons.every(b=>{const q=b.getBoundingClientRect();return q.width>=44&&q.height>=44&&q.x>=-1&&q.right<=r.width+1&&q.bottom<=r.height+1})}}""")
            assert state['visible'] and state['width']<=1800 and abs(state['ratio']-2.5)<.02,state
            page.keyboard.down('KeyD')
            assert page.evaluate("trial41.keys.right")
            page.keyboard.down('ArrowRight')
            page.keyboard.up('KeyD')
            assert page.evaluate("trial41.keys.right")
            page.keyboard.up('ArrowRight')
            assert not page.evaluate("trial41.keys.right")
            page.evaluate("leaveTrial41()")
        state=page.evaluate("""()=>{const sizes=[trialResolution52(360,800,3,'auto',60),trialResolution52(800,360,3,'30',30),trialResolution52(1920,1080,2,'ultra',60),trialResolution52(3840,2160,2,'auto',60)];enterTrial41(0);const t=trial41,mode=perfMode;perfMode='auto';let down=false,up=false;for(let i=0;i<24;i++)down=adaptTrial52(t,12,.034)||down;const low=t.rate52===30;for(let i=0;i<180;i++)up=adaptTrial52(t,2,.016)||up;const high=t.rate52===60;t.keyboard.add('KeyA');t.touch.set(1,'left');mergeTrialInput52();t.keyboard.delete('KeyA');mergeTrialInput52();const mixed=t.keys.left;t.touch.delete(1);mergeTrialInput52();const released=!t.keys.left;clearTrialInput52();perfMode=mode;leaveTrial41();return {budget:sizes.every(x=>x.width<=1800&&x.width*x.height<=1296000),down,low,up,high,mixed,released}}""")
        assert all(state.values()),state
        page.set_viewport_size({'width':926,'height':428})
        print('PASS responsive desktop and mobile challenge viewport, keyboard/touch merging and adaptive rendering budget')
        state=page.evaluate("""route=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(22);const l=trialLevels41[22],death=trial41.totalDeaths;let ridden=false;for(const [d,n,r] of route){trialInput41('jump',false);if(r)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('right',d>0&&(!r||k<r));tickTrial41();ridden=ridden||trial41.ride>=0}if(trial41.totalDeaths!==death||trial41.finished)break}const win=trial41.finished&&trial41.totalDeaths===death&&trial41.checkpoint===3000&&trial41.mazePassed===3&&ridden&&trial41.shiftOpen[0]&&l.checkpoints.length===1;resetTrial41(22);trial41.x=3000;tickTrial41();trial41.x=3210;tickTrial41();const armed=trial41.chainTimers[0]!==undefined;dieTrial41('spike');const retry=trial41.x===3000&&trial41.mazePassed===1&&trial41.chainTimers.length===0;leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return {win,armed,retry}}""",[[1,40,0],[1,49,49],[1,64,0],[1,49,49],[1,74,0],[1,49,49],[1,56,0],[1,49,49],[1,154,0],[1,49,49],[1,32,0],[1,49,49],[1,72,0],[1,49,38],[1,14,0],[0,24,0],[1,49,49],[1,73,0],[1,180,0],[1,49,49],[1,94,0],[1,55,38],[1,78,54],[1,159,0],[1,36,0],[1,49,49],[1,27,0],[1,49,49],[1,22,0],[1,49,49],[1,15,0]])
        assert all(state.values()),state
        print('PASS mixed-mechanic gauntlet, moving platform traversal, maze progression and deterministic single-checkpoint restart')
        state=page.evaluate("""route=>{const old=localStorage.getItem('paradox-trials41');enterTrial41(23);const l=trialLevels41[23],death=trial41.totalDeaths;for(const [d,n,r] of route){trialInput41('jump',false);if(r)trialInput41('jump',true);for(let k=0;k<n&&!trial41.finished;k++){trialInput41('right',d>0&&(!r||k<r));tickTrial41()}if(trial41.totalDeaths!==death||trial41.finished)break}const win=trial41.finished&&trial41.totalDeaths===death&&trial41.checkpoint===3000&&l.checkpoints.length===1;resetTrial41(23);const low=l.sweep[0],high=l.sweep[1];trial41.clock=1;trial41.sweepTimers[0]=1-low.delay-.3;trial41.x=sweepX53(low,low.delay+.3);trial41.y=floor41;const lowGround=!tickSweep53(l,trial41);trial41.y=floor41-50;const lowJump=tickSweep53(l,trial41);resetTrial41(23);trial41.clock=1;trial41.sweepTimers[1]=1-high.delay-.3;trial41.x=sweepX53(high,high.delay+.3);trial41.y=floor41;const highGround=tickSweep53(l,trial41);trial41.y=floor41-105;const highJump=!tickSweep53(l,trial41);resetTrial41(23);trial41.x=3000;tickTrial41();trial41.x=3270;tickTrial41();const armed=trial41.sweepTimers[3]!==undefined;dieTrial41('crush');const retry=trial41.x===3000&&trial41.sweepTimers.length===0;leaveTrial41();if(old===null)localStorage.removeItem('paradox-trials41');else localStorage.setItem('paradox-trials41',old);return {win,lowGround,lowJump,highGround,highJump,armed,retry}}""",[[1,59,0],[1,49,49],[1,50,0],[1,49,49],[1,18,0],[1,178,0],[1,49,49],[1,18,0],[1,79,0],[1,49,49],[1,50,0],[1,49,49],[1,18,0],[1,178,0],[1,49,49],[1,18,0],[1,78,0],[1,49,49],[1,51,0],[1,49,49],[1,18,0],[1,177,0],[1,49,49],[1,19,0],[1,78,0],[1,49,49],[1,50,0],[1,49,49],[1,17,0],[1,40,0]])
        assert all(state.values()),state
        print('PASS alternating high and low sweeps, collision geometry, deterministic retry and seven-sector route')
















        # Investigation follow-ups require new evidence and a correct corroboration.
        for i in range(17,27):
            page.evaluate("(i)=>{close();beginRoom(i);if(i<23)caseSolved23=true;else if(i<25)solved27=true;else{done28=true;if(i===26)relay35.lit=true}hud();invalidate()}",i)
            assert page.evaluate("!canFinishFollow42()")
            page.evaluate("()=>actFollow42(2)")
            assert page.get_by_text('Hãy kiểm tra cả hai chứng cứ bổ sung trước.',exact=True).is_visible()
            page.locator('#close').click()
            for j in range(2):
                page.evaluate("(j)=>actFollow42(j)",j)
                page.locator('#close').click()
            page.evaluate("()=>actFollow42(2)")
            page.locator('#extra button').nth(page.evaluate("(followup42[stageIndex].correct+1)%3")).click()
            assert page.evaluate("followState42.errors===1&&!canFinishFollow42()")
            page.locator('#extra button').nth(page.evaluate("followup42[stageIndex].correct")).click()
            assert page.evaluate("canFinishFollow42()")
            page.locator('#close').click()
        print('PASS ten independent investigation, reflection, balance and delivery follow-up phases')

        # Drive simulation ticks with the same controls and collision code as gameplay.
        state=page.evaluate("""()=>{close();beginRoom(0);let result={};for(const [key,side] of [['ArrowRight','E'],['ArrowLeft','W']]){p={x:220,y:380};keys={[key]:true};let frames=new Set(),x=p.x;for(let i=0;i<24;i++){simulate();frames.add(anim.frame)}result[side]={frames:frames.size,dx:p.x-x};clearInput()}return result}""")
        assert state['E']['frames']>=3 and state['E']['dx']>40,state
        assert state['W']['frames']>=3 and state['W']['dx']<-40,state
        # Exercise the production hazard rules, including a false plate and checkpoint retry.
        state=page.evaluate("""()=>{beginRoom(27);function visit(x,y){p={x,y};tickDevil39();p={x:x+35,y};tickDevil39()}visit(220,235);let wrong=devil39.deaths===1&&devil39.checkpoint===0;visit(220,520);visit(220,235);visit(145,535);let first=devil39Gate(active().gates[0]);p={x:380,y:380};tickDevil39();let checkpoint=devil39.checkpoint===1;devil39.grace=0;devil39.clock=0;p={x:420,y:350};tickDevil39();let retry=devil39.deaths===2&&devil39.checkpoint===1&&p.x===380;devil39.grace=100;visit(410,245);visit(485,520);p={x:600,y:380};tickDevil39();visit(620,245);let fake=devil39.deaths===3&&devil39.checkpoint===2;devil39.grace=100;visit(680,520);visit(625,420);p={x:820,y:380};tickDevil39();devil39.grace=100;visit(850,490);visit(850,230);visit(910,530);let complete=devil39Opened();return {wrong,first,checkpoint,retry,fake,complete}}""")
        assert all(state.values()),state
        print('PASS v0.39 lateral frame cadence and four-sector trap progression')
        begin=page.evaluate("()=>{beginRoom(0);backVillage();return true}")
        # Test persistence through the actual browser storage, not a mock.
        page.evaluate("()=>{progress=26;saveProgress()}")
        assert page.evaluate("JSON.parse(localStorage.getItem('paradox-chapter10')).progress") == 26
        page.wait_for_function("typeof idleAssets29!=='undefined' && Object.values(idleAssets29).every(a=>a.ready)",timeout=90000)
        ctx.set_offline(True)
        page.reload(wait_until='domcontentloaded')
        page.wait_for_function("typeof TOTAL!=='undefined' && TOTAL===28 && progress===26 && pages.every(i=>i.complete&&i.naturalWidth)",timeout=90000)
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
