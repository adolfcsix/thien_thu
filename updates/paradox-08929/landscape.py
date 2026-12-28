"""Add one mobile landscape gate to all PARADOX gameplay documents."""
from pathlib import Path
import sys, hashlib, json
root=Path(sys.argv[1])
GATE='''<style>
html #portrait{display:none!important}
html[data-landscape29="blocked"] #portrait{position:fixed!important;inset:0!important;z-index:2147483647!important;display:grid!important;place-items:center;overflow:auto;box-sizing:border-box;background:#17221e;color:#ede3c5;padding:max(20px,env(safe-area-inset-top)) 22px max(20px,env(safe-area-inset-bottom));text-align:center;touch-action:none;font:15px system-ui,sans-serif}
#portrait .rotatePanel29{display:grid;justify-items:center;gap:14px;max-width:320px;width:100%;padding:20px}
#portrait .rotateIcon29{width:94px;height:72px;position:relative}
#portrait .rotateIcon29:before{content:"";position:absolute;left:29px;top:3px;width:34px;height:62px;border:3px solid #d8c486;border-radius:8px;transform:rotate(35deg);box-shadow:inset 0 -5px #d8c48655}
#portrait .rotateIcon29:after{content:"↻";position:absolute;right:0;top:0;font-size:35px;color:#d8c486}
#portrait strong{font:700 22px system-ui;color:#f5e7bd}
#portrait p{margin:0;line-height:1.5;color:#c4c9b6}
#portrait button{min-height:44px;padding:10px 15px;border:1px solid #a99b6b;border-radius:9px;background:#354338;color:#f3e7c8;font:600 13px system-ui}
#portrait button[hidden]{display:none!important}
</style><div id="portrait" role="dialog" aria-modal="true" aria-label="Yêu cầu màn ngang" tabindex="-1" hidden><div class="rotatePanel29"><div class="rotateIcon29" aria-hidden="true"></div><strong>Xoay ngang để chơi</strong><p>PARADOX chỉ hỗ trợ màn ngang trên thiết bị di động. Game sẽ tiếp tục khi bạn xoay điện thoại.</p><button id="landscapeLock29" type="button" hidden>Thử khóa màn ngang</button><p id="landscapeStatus29" role="status"></p></div></div><script>
(()=>{const root=document.documentElement,gate=document.getElementById('portrait'),button=document.getElementById('landscapeLock29'),status=document.getElementById('landscapeStatus29'),coarse=matchMedia('(pointer: coarse)'),fine=matchMedia('(pointer: fine)'),listeners=new Set();
 const mobile=()=>coarse.matches||(!fine.matches&&navigator.maxTouchPoints>0)||navigator.userAgentData?.mobile===true||/Android|iPhone|iPad|iPod/i.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
 const blocked=()=>mobile()&&innerHeight>=innerWidth;
 let state=null;
 function refresh(){const b=blocked();if(state===b)return;state=b;root.dataset.landscape29=b?'blocked':'ready';gate.hidden=!b;button.hidden=typeof screen.orientation?.lock!=='function';if(b){status.textContent='';try{gate.focus({preventScroll:true})}catch{}}for(const cb of listeners)cb(b)}
 window.__landscape29={blocked,mobile,subscribe(cb){listeners.add(cb);if(blocked())cb(true)}};
 for(const e of ['resize','orientationchange','pageshow'])window.addEventListener(e,refresh);
 for(const m of [coarse,fine]){if(m.addEventListener)m.addEventListener('change',refresh);else m.addListener(refresh)}
 screen.orientation?.addEventListener?.('change',refresh);
 for(const event of ['keydown','keyup','pointerdown','touchstart','click'])window.addEventListener(event,e=>{if(blocked()&&!(e.target instanceof Node&&gate.contains(e.target))){e.preventDefault();e.stopImmediatePropagation()}},true);
 button.addEventListener('click',async()=>{try{await screen.orientation.lock('landscape');refresh()}catch{status.textContent='Trình duyệt không cho khóa hướng màn hình. Vui lòng tắt khóa xoay và xoay ngang thiết bị.'}});
 refresh();
})();
</script>'''
def patch(path,kind):
 s=path.read_text()
 def once(a,b):
  nonlocal s
  assert s.count(a)==1,(path,a[:100],s.count(a))
  s=s.replace(a,b,1)
 if kind=='parent':
  once('<div id="portrait">◴ PARADOX<br>Xoay điện thoại sang ngang để chơi.</div>','')
  once("  const portrait=$('portrait');if(portrait){const button=document.createElement('button');button.id='survivalPortrait12';button.textContent='Mở chế độ Sinh tồn';button.onclick=open;portrait.append(button)}","")
  once("function invalidate(){dirty=true;if(!raf&&!document.hidden", "function invalidate(){dirty=true;if(!window.__landscape29.blocked()&&!raf&&!document.hidden")
  once("function frame(t){raf=0;if(trial41.active||window.__paradoxSurvivalActive)", "function frame(t){raf=0;if(window.__landscape29.blocked()||trial41.active||window.__paradoxSurvivalActive)")
  once("function frameTrial41(now){const t=trial41;t.raf=0;if(!t.active||document.hidden)", "function frameTrial41(now){const t=trial41;t.raf=0;if(window.__landscape29.blocked()||!t.active||document.hidden)")
  once("function startAmbient34(){if(window.__paradoxSurvivalActive||trial41.active)", "function startAmbient34(){if(window.__landscape29.blocked()||window.__paradoxSurvivalActive||trial41.active)")
  once("function updatePlan(){if(!planActive)return;", "function updatePlan(){if(!planActive||window.__landscape29.blocked())return;")
  once("  function open(){\n    if(overlay || child", "  function open(){\n    if(window.__landscape29.blocked()||overlay || child")
  once("window.__integration8919=()=>",'''let rotatePause29=null;
window.__landscape29.subscribe(blocked=>{
 clearInput();if(trial41.active)clearTrialInput17();last=acc=lastDraw=0;trial41.last=trial41.acc=trial41.lastDraw=0;
 if(blocked){rotatePause29=performance.now();if(raf)cancelAnimationFrame(raf);raf=0;if(trial41.raf)cancelAnimationFrame(trial41.raf);trial41.raf=0;stopAmbient34();return}
 if(rotatePause29!==null&&planActive)planDeadline+=performance.now()-rotatePause29;rotatePause29=null;
 if(document.hidden||window.__paradoxSurvivalActive)return;if(trial41.active){if(!trial41.raf&&!trial41.finished)trial41.raf=requestAnimationFrame(frameTrial41)}else{if(amb34.enabled)startAmbient34();invalidate()}
});
window.__integration8919=()=>''')
 else:
  once("function loop(t){raf=0;if(pageSuspended||document.hidden||paused||leavingMode)", "function loop(t){raf=0;if(window.__landscape29.blocked()||pageSuspended||document.hidden||paused||leavingMode)")
  once("function start(){if(!pageSuspended&&!leavingMode", "function start(){if(!window.__landscape29.blocked()&&!pageSuspended&&!leavingMode")
  once("if(!paused&&!pageSuspended&&!leavingMode&&!document.hidden&&!s.dead&&WorldSound.isEnabled())WorldSound.start(true)", "if(!window.__landscape29.blocked()&&!paused&&!pageSuspended&&!leavingMode&&!document.hidden&&!s.dead&&WorldSound.isEnabled())WorldSound.start(true)")
  # Existing private closure: no changes to saved state or user's pause menu.
  once("window.__survival={echoHall:",'''window.__landscape29.subscribe(blocked=>{if(blocked){stop();return}if(pageSuspended||leavingMode||document.hidden)return;clear();resize();if(paused||s.dead)draw();else start()});
window.__survival={echoHall:''')
 once('<body>','<body>'+GATE)
 path.write_text(s)
for n,kind in [('index.html','parent'),('survival.html','child')]:
 p=root/'games/paradox'/n
 if p.exists():patch(p,kind)
m=root/'catalog-fragment.json'
if m.exists():
 v=json.loads(m.read_text())
 for n in ('index.html','survival.html'):
  path='games/paradox/'+n
  if (root/path).exists():v['sha256'][path]=hashlib.sha256((root/path).read_bytes()).hexdigest()
 m.write_text(json.dumps(v,ensure_ascii=False,indent=2))
print('PASS mobile landscape gate; PC unaffected')
