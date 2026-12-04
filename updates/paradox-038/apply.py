"""Add a separately cached PARADOX Early Access preview without changing the approved game catalog."""
from pathlib import Path
import hashlib,json,re,shutil,subprocess,sys,zipfile
root=Path(sys.argv[1]).resolve()
site=root/'site';src=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def once(s,a,b):
    assert s.count(a)==1,(a,s.count(a))
    return s.replace(a,b,1)
subprocess.run([sys.executable,'tools/verify-source.py','.'],cwd=root,check=True)
protected={p:sha(p) for p in (site/'games').rglob('*') if p.is_file()}
payload=(src/'prefix.txt').read_bytes()+b''.join((src.parent/'paradox-023'/f'atlas-{i:03}.txt').read_bytes() for i in range(24))+b'\n'+b''.join((src/f'suffix-{i:03}.txt').read_bytes() for i in range(9))
assert len(payload)==9298663
assert hashlib.sha256(payload).hexdigest()=='875622969f30cdb00040220ed307e6aabb0386c80cacea6ac189b9a89c3c5c60','PARADOX v0.38 payload hash mismatch'
s=payload.decode('utf-8')
# v0.39 is applied only after verifying the untouched v0.38 source payload.
devil=(src.parent/'paradox-039'/'devil.js').read_text(encoding='utf-8')
s=once(s,'];const TOTAL=stages.length;',""", {name:'Hành lang phản bội',site:'Vườn đá cổ',region:'forest',at:{x:470,y:500},secs:180,max:0,untimed:true,mechanic:'devil39',plates:[],gates:[{x:330,y:380,needs:[],devil39:0},{x:550,y:380,needs:[],devil39:1},{x:770,y:380,needs:[],devil39:2}],story:'Bốn chặng nối tiếp. Các dấu trên sàn mở cổng; gai và cửa giả sẽ thử sự kiên nhẫn của TUT. Khi qua cổng, bạn được một điểm hồi sinh.',hint:'Đọc thứ tự trên bảng nhiệm vụ, tránh bẫy đỏ, quan sát dấu hiệu vàng. Không mất tiến trình các chặng đã qua.'}
, {name:'Kho lưu trữ giờ thất lạc',site:'Vườn đá cổ',region:'forest',at:{x:470,y:500},secs:180,max:0,untimed:true,mechanic:'archive60',plates:[],gates:[{x:360,y:380,needs:[],archive60:0},{x:650,y:380,needs:[],archive60:1}],story:'Ba hồ sơ của Mira đã bị đảo lộn. Tìm hai bản ghi trong mỗi phòng, đối chiếu giờ trực, vật chứng và trình tự khôi phục. Mỗi đáp án đúng mở đường đến hồ sơ kế tiếp.',hint:'Đọc cả hai bản ghi trước khi trả lời; suy luận thứ tự, loại trừ vật chứng và sắp xếp điều kiện.'}
, {name:'Mạch nước bị lãng quên',site:'Vườn đá cổ',region:'forest',at:{x:470,y:500},secs:180,max:0,untimed:true,mechanic:'water61',plates:[],gates:[{x:360,y:380,needs:[],water61:0},{x:650,y:380,needs:[],water61:1}],story:'Mira nhờ TUT khơi lại ba mạch dẫn nước cổ. Xoay từng đoạn ống, quan sát nước lan qua các khớp nối và dẫn đến cửa xả.',hint:'Các đoạn ống chỉ truyền nước khi hai đầu nối tiếp xúc. Nối nguồn bên trái đến cửa xả bên phải.'}
, {name:'Ánh đèn bên bến vắng',site:'Vườn đá cổ',region:'forest',at:{x:470,y:500},secs:180,max:0,untimed:true,mechanic:'lantern62',plates:[],gates:[{x:360,y:380,needs:[],lantern62:0},{x:650,y:380,needs:[],lantern62:1}],story:'Ngọn đèn bên bến đã tắt. Mira nhờ TUT tìm dầu và bấc, nhận kính bảo vệ từ người lái phà rồi mang đầy đủ vật phẩm đến người gác đèn.',hint:'Nhận nhiệm vụ từ Mira, lấy dầu và bấc ở kho, gặp người lái phà rồi bàn giao cho người gác đèn.'}
, {name:'Đài tín hiệu lúc hoàng hôn',site:'Vườn đá cổ',region:'forest',at:{x:470,y:500},secs:180,max:0,untimed:true,mechanic:'signals63',plates:[],gates:[{x:360,y:380,needs:[],signals63:0},{x:650,y:380,needs:[],signals63:1}],story:'Ba đài tín hiệu dẫn đường cho các chuyến phà đã mất đồng bộ. Một công tắc có thể đảo nhiều đèn cùng lúc. Khôi phục ánh sáng cả ba đài.',hint:'Đọc ký hiệu trên công tắc. Mỗi lần gạt đổi trạng thái đúng những đèn mang ký hiệu đó; gạt hai lần sẽ trở về trạng thái trước.'}
, {name:'Hồ điều tiết ký ức',site:'Vườn đá cổ',region:'forest',at:{x:470,y:500},secs:180,max:0,untimed:true,mechanic:'flood64',plates:[],gates:[{x:360,y:380,needs:[],flood64:0},{x:650,y:380,needs:[],flood64:1}],story:'Ba hồ điều tiết phải chia lại lượng nước hữu hạn trước khi mở cửa xả. Mỗi bể có dung tích khác nhau. Chọn bể nguồn rồi bể nhận để chuyển nước.',hint:'Không thêm hoặc bỏ nước. Mỗi lần rót chỉ dừng khi bể nguồn cạn hoặc bể nhận đầy; hãy đạt đúng mực nước A, B, C.'}
, {name:'Đài thiên văn thất lạc',site:'Vườn đá cổ',region:'forest',at:{x:470,y:500},secs:180,max:0,untimed:true,mechanic:'tiles65',plates:[],gates:[{x:360,y:380,needs:[],tiles65:0},{x:650,y:380,needs:[],tiles65:1}],story:'Ba bản đồ sao bằng đá đã bị xáo trộn. TUT cần dịch chuyển từng phiến qua ô trống để khôi phục thứ tự và mở lối vào đài thiên văn.',hint:'Chỉ dịch phiến liền kề ô trống theo hàng hoặc cột. Xếp 1 đến 8 theo thứ tự, ô trống ở cuối.'}
];const TOTAL=stages.length;""")
s=once(s,'function gateOpen(g){','function gateOpen(g){if(g.tiles65!==undefined)return tileGate65(g);if(g.flood64!==undefined)return floodGate64(g);if(g.signals63!==undefined)return signalGate63(g);if(g.lantern62!==undefined)return lanternGate62(g);if(g.water61!==undefined)return waterGate61(g);if(g.archive60!==undefined)return archiveGate60(g);if(g.devil39!==undefined)return devil39Gate(g);')
s=once(s,'function gateLabel(g){','function gateLabel(g){if(g.tiles65!==undefined)return "SAO "+(g.tiles65+1);if(g.flood64!==undefined)return "HỒ "+(g.flood64+1);if(g.signals63!==undefined)return "ĐÀI "+(g.signals63+1);if(g.lantern62!==undefined)return "KHO "+(g.lantern62+1);if(g.water61!==undefined)return "MẠCH "+(g.water61+1);if(g.archive60!==undefined)return "HỒ SƠ "+(g.archive60+1);if(g.devil39!==undefined)return "CHẶNG "+(g.devil39+1);')
s=once(s,'function opened(){return','function opened(){if(active().mechanic==="tiles65")return tileOpened65();if(active().mechanic==="flood64")return floodOpened64();if(active().mechanic==="signals63")return signalOpened63();if(active().mechanic==="lantern62")return lanternOpened62();if(active().mechanic==="water61")return waterOpened61();if(active().mechanic==="archive60")return archiveOpened60();if(active().mechanic==="devil39")return devil39Opened();return')
s=once(s,'function specialNear(){','function specialNear(){if(isTiles65())return nearTiles65();if(isFlood64())return nearFlood64();if(isSignals63())return nearSignals63();if(isLantern62())return nearLantern62();if(isWater61())return nearWater61();if(isArchive60())return nearArchive60();if(isDevil39())return null;')
s=once(s,'function specialDraw(){','function specialDraw(){if(isTiles65()){drawTiles65();return;}if(isFlood64()){drawFlood64();return;}if(isSignals63()){drawSignals63();return;}if(isLantern62()){drawLantern62();return;}if(isWater61()){drawWater61();return;}if(isArchive60()){drawArchive60();return;}if(isDevil39()){drawDevil39();return;}')
s=once(s,'function guideHUD(){','function guideHUD(){if(isTiles65()){tilesHUD65();return;}if(isFlood64()){floodHUD64();return;}if(isSignals63()){signalsHUD63();return;}if(isLantern62()){lanternHUD62();return;}if(isWater61()){waterHUD61();return;}if(isArchive60()){archiveHUD60();return;}if(isDevil39()){devil39HUD();return;}')
s=once(s,'attempt=newAttempt?attempt+1:1;bakePuzzle();','attempt=newAttempt?attempt+1:1;if(isTiles65())resetTiles65();if(isFlood64())resetFlood64();if(isSignals63())resetSignals63();if(isLantern62())resetLantern62();if(isWater61())resetWater61();if(isArchive60())resetArchive60();if(isDevil39())resetDevil39();bakePuzzle();')
s=once(s,'let mag=Math.hypot(dx,dy);if(mag>1)','let oldX39=p.x,oldY39=p.y;let mag=Math.hypot(dx,dy);if(mag>1)')
s=once(s,"anim.play(mag>.08?(keys.Shift?'run':'walk'):'idle',dir);anim.update(step);if(scene==='room'){updatePulse();","""const moved39=Math.hypot(p.x-oldX39,p.y-oldY39);
if(dir==='E'||dir==='W'){
  // Reuse approved directional run poses for a visibly stronger lateral stride.
  // Advance by distance, not joystick state; no skating against a wall.
  if(moved39>.03){const old39=M.animations[anim.action+'_'+anim.dir],phase39=old39&&['walk','run'].includes(anim.action)?(anim.elapsed*old39.fps/old39.frames.length)%1:0;anim.play('run',dir);const a39=M.animations['run_'+dir];anim.elapsed=(phase39+moved39/(keys.Shift?86:72))*a39.frames.length/a39.fps;anim.effectTime+=step;}
  else {anim.play('idle',dir);anim.update(step);}
}else{anim.play(mag>.08?(keys.Shift?'run':'walk'):'idle',dir);anim.update(step);}
if(scene==='room'){tickDevil39();updatePulse();""")
s=once(s,'resize();hud();try{if(!localStorage.getItem',devil+"\ndifficulty20.push(5,4,4,3,4,5,4);hintTiers20.push(['Quan sát thứ tự các dấu và màu cảnh báo trên sàn.','Mỗi chặng có điểm hồi sinh; không cần làm lại phần trước.'],['Đọc hai bản ghi trong từng phòng.','Ghép các điều kiện và loại trừ đáp án không phù hợp.'],['Quan sát đầu nối của từng ống.','Nối mạch từ nguồn bên trái, qua đường vòng đến cửa xả bên phải.'],['Nói chuyện với Mira để bắt đầu.','Thu đủ ba vật phẩm và giao cho người gác đèn.'],['Gạt công tắc làm đảo trạng thái đèn tương ứng.','Ghi nhớ đèn nào đổi theo từng công tắc; hai lần gạt triệt tiêu nhau.'],['Tổng lượng nước không đổi.','Dùng bể nhỏ để tạo lượng nước trung gian; kiểm tra đích A, B, C.'],['Dịch phiến cạnh ô trống.','Hoàn thành hàng trên trước rồi sắp xếp các phiến còn lại.']);\nresize();hud();try{if(!localStorage.getItem")
s=once(s,'PARADOX · V0.38 · Early Access Stability','PARADOX · V0.39 · Devil’s Paradox')
# UI and extended existing challenges; do not mutate the verified source archive.
ui40=(src.parent/'paradox-039'/'interface.js').read_text(encoding='utf-8')
trial41=(src.parent/'paradox-039'/'platformer.js').read_text(encoding='utf-8')
follow42=(src.parent/'paradox-039'/'case-followup.js').read_text(encoding='utf-8')
extra40=(src.parent/'paradox-039'/'extra-stages.js').read_text(encoding='utf-8')
s=once(s,'resize();hud();try{if(!localStorage.getItem',extra40+'\n'+ui40+'\n'+trial41+'\n'+follow42+'\ninstallUI40();installTrial41();\nresize();hud();try{if(!localStorage.getItem')
s=once(s,"for(let im of pages)if(!im.complete)im.addEventListener('load',invalidate,{once:true});invalidate();window.__test=", "if(!chosen40)choose40(true);for(let im of pages)if(!im.complete)im.addEventListener('load',invalidate,{once:true});invalidate();window.__test=")
s=once(s,'function resetLogic(){reset28();','function resetLogic(){resetExtra40();resetFollow42();reset28();')
s=once(s,'function getNear(){let z=outdoorNear()||specialNear();','function getNear(){let z=nearFollow42()||outdoorNear()||specialNear();')
s=once(s,'let a=getNear();if(!a)return;if(a.type===','let a=getNear();if(!a)return;if(a.type==="tiles65"){actTiles65(a.index);return}if(a.type==="flood64"){actFlood64(a.index);return}if(a.type==="signals63"){actSignals63(a.index);return}if(a.type==="lantern62"){actLantern62(a.index);return}if(a.type==="water61"){actWater61(a.index);return}if(a.type==="archive60"){actArchive60(a.index);return}if(a.type==="follow42"){actFollow42(a.index);return}if(a.type===')
s=once(s,'function frame(t){raf=0;updateAmbient34(t);','function frame(t){raf=0;if(trial41.active){last=0;acc=0;return}updateAmbient34(t);')

s=once(s,'if(x<84||x>956||y<95||y>665)return true;if(is28()', 'if(x<84||x>956||y<95||y>665)return true;if(blockedExtra40(x,y))return true;if(is28()')
s=once(s,'updateLogic();tick28();if(usesReplay())','updateLogic();tickExtra40();tick28();if(usesReplay())')
s=once(s,'dist(p,roomGoal)<32&&(!active().mechanic||opened())','dist(p,roomGoal)<32&&canFinish40()&&canFinishFollow42()&&((extraLayouts40[stageIndex]&&extra40.armed)||!active().mechanic||opened())')
s=once(s,'specialDraw();if(active().reality)','specialDraw();drawExtra40();drawFollow42();if(active().reality)')
s=once(s,'guideHUD();$(\x27interact\x27).disabled','guideHUD();extraHUD40();hudFollow42();$(\x27interact\x27).disabled')
s=once(s,"['auto','30','60'].includes(v)","['auto','30','60','ultra'].includes(v)")
s=once(s,"quality=perfMode==='60'?60:30;try{completed","quality=perfMode==='ultra'?120:perfMode==='60'?60:30;try{completed")
s=once(s,'const nw=Math.round(vw*(quality===30?.8:1)),nh=Math.round(vh*(quality===30?.8:1));','const scale40=quality===120?1.15:quality===30?.8:1;const nw=Math.round(vw*scale40),nh=Math.round(vh*scale40);')
s=once(s,'if(o.tree&&quality===60)','if(o.tree&&quality>=60)')
s=once(s,"if(!paused&&!idle&&perfMode==='auto'){if(quality===60){","if(!paused&&!idle&&(perfMode==='auto'||perfMode==='ultra')){if(quality===120){perfBad=cost>7.5||dt>.0145?perfBad+1:Math.max(0,perfBad-1);if(perfBad>=24){quality=60;perfBad=0;perfGood=0;resize()}}else if(quality===60){")
# Clear version-copy from the visible game menu; retain the original callbacks that are regrouped.
s=once(s,'</head>',"""<style>
#modal .panel{display:flex;flex-direction:column;overflow:hidden;gap:8px;padding:12px;box-sizing:border-box}
#modal:not(.planning) .panel{width:min(440px,54vw);max-height:calc(100dvh - 16px)}
#modal .panel-head40{display:flex;align-items:center;justify-content:space-between;flex:none;gap:8px;border-bottom:1px solid #bba67b40;padding-bottom:6px}
#modal .panel-head40 #mt{position:static;min-width:0;flex:1;margin:0;padding:0;background:none;font-size:clamp(16px,2.3vw,22px)}
#modal .panel-head40 #close{position:static;display:grid;place-items:center;flex:0 0 44px;width:44px;height:44px;min-width:44px;min-height:44px;font-size:0;padding:0;margin:0;background:#243c40;border-color:#bba67b66}
#modal .panel-head40 #close::after{content:'×';font:28px/1 system-ui;color:#eadbbd}
#modal .panel-body{flex:1;min-height:0;overflow-y:auto;overscroll-behavior:contain;touch-action:pan-y;scrollbar-width:thin;padding-inline-end:3px}
#modal .panel-actions{flex:none;display:block;padding:0;margin:0}
#modal .panel-actions:has(#caseSubmitSlot:empty){display:none}
#modal .panel-actions #caseSubmitSlot:empty{display:none}
#modal #mp:empty{display:none}
#modal #extra.stack40{display:grid;grid-template-columns:minmax(0,1fr);gap:10px}
#modal .settings-group40{display:grid;gap:5px;border:1px solid #c1b08a35;border-radius:10px;background:#10272b80;padding:9px}
#modal .settings-group40 h3{margin:0 0 3px;font:600 12px/1.3 system-ui;color:#e1c48e}
#modal .stack40 button{margin:0;min-width:0;width:100%;min-height:44px;text-align:left;padding:8px 10px;font-size:13px}
#modal .graphics40{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}
#modal .graphics40 button[aria-pressed=true]{background:#3e5f59;border-color:#d6bc83}
#modal .graphics40 button small,#modal .journal-row40 small{display:block;font-size:10px;line-height:1.4;color:#b8cec4;margin-top:3px}
#modal .character40{display:grid;justify-items:center;border:1px solid #d2b78066;border-radius:12px;padding:8px;background:#20383c}
#modal .character40 canvas{width:112px;height:112px;object-fit:contain}
#modal .character40 h3{margin:3px 0;color:#e5cea0}
#modal .journal-summary40{display:grid;gap:6px;color:#e7d2a5}
#modal .journal-summary40 progress{width:100%;height:8px;accent-color:#a4c9ac}
#modal .journal-group40{border:1px solid #bba67b35;border-radius:10px;padding:5px 8px}
#modal .journal-group40 summary{cursor:pointer;min-height:44px;line-height:44px;font-size:13px;color:#e7c98e;touch-action:manipulation}
#modal .journal-row40{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:7px;padding:7px 0;border-top:1px solid #bba67b25}
#modal .journal-row40 strong{font:600 13px/1.3 system-ui;color:#eee2c7}
#modal .journal-row40 button{width:auto;font-size:12px;white-space:nowrap}
#modal .journal-current40,#modal .journal-locked40{font-size:10px;color:#b4c9b6;white-space:nowrap}
#modal .journal-locked40{color:#97a9a6}
#modal.room-cover:not(.planning){background:#08121860;place-items:center end;padding:8px max(12px,env(safe-area-inset-right))}
#modal.planning .panel{width:min(400px,80%);max-height:calc(100dvh - 64px)}
@media(max-width:650px){#modal:not(.planning) .panel{width:min(94vw,360px)}}
#trial41{position:fixed;inset:0;z-index:9;background:#14292e;display:grid;place-items:center;overflow:hidden;touch-action:none}
#trial41[hidden],#trial41 [hidden]{display:none!important}
#trial41 canvas{width:100%;height:100%;object-fit:contain}
#trial41 header,#trial41 footer{position:absolute;left:max(12px,env(safe-area-inset-left));right:max(12px,env(safe-area-inset-right));display:flex;align-items:center;justify-content:space-between;gap:10px}
#trial41 header{top:max(10px,env(safe-area-inset-top))}
#trial41 footer{bottom:max(10px,env(safe-area-inset-bottom))}
#trial41 header strong,#trial41 header small{display:block;text-shadow:0 2px 3px #000}
#trial41 header small{color:#d5b98d;margin-top:3px}
#trial41 button{min-width:56px;min-height:52px;font-size:18px;background:#19383ee0;touch-action:none}
#trial41 footer div{display:flex;gap:10px}
#trial41 [data-trial=jump]{min-width:88px}
#trial41 header>div{min-width:0;max-width:calc(100% - 66px)}
#trial41 header strong,#trial41 header small{overflow-wrap:anywhere}
#trial41 footer button{user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}
#trial41 footer{padding-bottom:env(safe-area-inset-bottom,0px)}
@media (pointer:fine) and (min-width:900px){#trial41 header,#trial41 footer{left:max(24px,env(safe-area-inset-left));right:max(24px,env(safe-area-inset-right))}#trial41 footer button{min-width:64px;min-height:52px}}
@media (max-width:420px) and (orientation:portrait){#trial41 header strong{font-size:14px}#trial41 header small{font-size:11px}#trial41 footer{gap:6px}#trial41 footer div{gap:6px}#trial41 footer button{min-width:52px;padding-inline:10px}#trial41 [data-trial=jump]{min-width:72px}}

</style></head>""")
registration="""<script>if('serviceWorker' in navigator&&location.protocol!=='file:'){navigator.serviceWorker.register('./sw.js',{scope:'./'}).catch(()=>{});}</script>"""
s=once(s,'</head>','<link rel="stylesheet" href="music.css"></head>')
s=once(s,'</body>','<script src="music.js"></script>'+registration+'</body>')
target=site/'preview/paradox';target.mkdir(parents=True,exist_ok=False)
app=target/'index.html';app.write_text(s,encoding='utf-8')
for js in re.findall(r'<script[^>]*>(.*?)</script>',s,re.S):
    subprocess.run(['node','--check','-'],input=js,text=True,check=True)
worker=target/'sw.js'
audio_files=['music.js','music.css','paradox-theme.mp3']
for name in audio_files:
    shutil.copyfile(src/'audio'/name,target/name)
files={name:sha(target/name) for name in ['index.html',*audio_files]}
asset_revision=hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest()[:16]
# The hub must refresh with every preview build, not only with a version label change.
hub_revision=':learn-0161-theme3:paradox-'+asset_revision
worker.write_text("""const scope=self.registration.scope;
const prefix='xi:paradox-preview:'+scope+':';
const cache=prefix+"""+json.dumps(asset_revision)+""";
const entry=new URL('index.html',scope).href;
const files="""+json.dumps(files)+""";
const urls=new Set(Object.keys(files).map(name=>new URL(name,scope).href));
async function digest(b){return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',b)),x=>x.toString(16).padStart(2,'0')).join('')}
self.addEventListener('install',event=>event.waitUntil((async()=>{
  const saved=await caches.open(cache);
  try {
    for(const [name,expected] of Object.entries(files)){
      const url=new URL(name,scope).href;
      const response=await fetch(url,{cache:'reload'});
      if(!response.ok||await digest(await response.clone().arrayBuffer())!==expected)throw Error('PARADOX integrity mismatch: '+name);
      await saved.put(url,response);
    }
    await self.skipWaiting();
  }catch(error){await caches.delete(cache);throw error}
})()));
self.addEventListener('activate',event=>event.waitUntil((async()=>{
  for(const name of await caches.keys())if(name.startsWith(prefix)&&name!==cache)await caches.delete(name);
  await self.clients.claim();
})()));
self.addEventListener('fetch',event=>{
  if(event.request.method!=='GET')return;
  const requested=new URL(event.request.url);
  const path=requested.origin+requested.pathname;
  const url=path===scope?entry:path;
  if(!urls.has(url))return;
  event.respondWith((async()=>await (await caches.open(cache)).match(url)||fetch(event.request))());
});
""",encoding='utf-8')
subprocess.run(['node','--check',str(worker)],check=True)
cover=src/'cover.webp'
assert sha(cover)=='9c8baa97ba1b39e7ebad545e2bd815c2b04c7e44231dda51cf6565b6c81cd29e','PARADOX cover checksum mismatch'
(site/'assets/paradox-cover.webp').write_bytes(cover.read_bytes())
p=site/'index.html';s=p.read_text(encoding='utf-8')
card='<template id="paradoxGameTemplate"><article class="featured xi-paradox-preview" data-game-id="paradox" aria-label="PARADOX"><div class="cover"><img class="cover-art paradox-preview-cover" src="assets/paradox-cover.webp" width="1200" height="675" alt="" decoding="async"><span class="cover-label">Early Access</span></div><div class="detail"><div class="sub">Giải đố · Phiêu lưu</div><h3>PARADOX</h3><div class="subtitle">Nghịch lý thời gian</div><p>34 thử thách Khám phá · 30 màn Vượt màn</p><div class="status">V0.39 · Early Access</div><div class="actions"><a class="primary" href="preview/paradox/">Chơi thử PARADOX <span aria-hidden="true">→</span></a></div></div></article></template>'
p.write_text(once(s,'<div id="featured"></div>', '<div id="featured"></div>'+card),encoding='utf-8')
p=site/'hub.js';s=p.read_text(encoding='utf-8')
# Pin the original five titles rather than slicing a mutable catalog.
s=once(s,'let featuredId=null,spotPaused=false,spotTimer=null;',"""const spotlightIds=['legacy','cubiq','block-nova','feather-fury','ky-vien'];
const spotlightGames=spotlightIds.map(id=>released.find(g=>g.id===id)).filter(Boolean);
let featuredId=null,spotPaused=false,spotTimer=null;""")
s=once(s,'return released.find(g=>g.id===featuredId)||released.find(g=>g.id===recent[0])||released[0]','return spotlightGames.find(g=>g.id===featuredId)||spotlightGames.find(g=>g.id===recent[0])||spotlightGames[0]')
s=once(s,'const i=released.indexOf(featuredGame());if(i<0)return;featuredId=released[(i+delta+released.length)%released.length].id','const i=spotlightGames.indexOf(featuredGame());if(i<0)return;featuredId=spotlightGames[(i+delta+spotlightGames.length)%spotlightGames.length].id')
s=once(s,'return released.length>1&&!spotPaused','return spotlightGames.length>1&&!spotPaused')
s=once(s,"(released.indexOf(chosen)+1)+' / '+released.length","(spotlightGames.indexOf(chosen)+1)+' / '+spotlightGames.length")
s=once(s,"for(const g of released){const b=btn('','spot-dot'","for(const g of spotlightGames){const b=btn('','spot-dot'")
# Preview stays in the main game grid, not the learning banner or managed game registry.
s=once(s,"$('noGames').hidden=filtered.length!==0;$('searchResult').textContent=q?"+chr(96)+"${filtered.length}/${released.length} trò chơi"+chr(96)+":'';", """const showParadox=(collection==='all'||collection==='puzzle')&&(!q||['paradox','nghịch lý thời gian','giải đố','phiêu lưu'].some(t=>t.includes(q)));if(showParadox)f.append($('paradoxGameTemplate').content.firstElementChild.cloneNode(true));$('noGames').hidden=filtered.length+Number(showParadox)!==0;$('searchResult').textContent=q?(filtered.length+Number(showParadox))+'/'+(released.length+1)+' trò chơi':'';""")
s=once(s,"$('gameCount').textContent="+chr(96)+"${released.length} trò chơi"+chr(96)+";","$('gameCount').textContent=(released.length+1)+' trò chơi';")
p.write_text(s,encoding='utf-8')
subprocess.run(['node','--input-type=module','--check','-'],input=s,text=True,check=True)
with (site/'hub.css').open('a',encoding='utf-8') as f:
    f.write("""
/* Fixed five-item carousel: deliberate rows, never random flex wrapping. */
#spotlightControls.spot-controls:not([hidden]){display:grid;grid-template-columns:44px auto 44px auto;justify-content:center;align-items:center;gap:4px 8px;margin:8px 0 16px}
#spotlightControls #spotDots{grid-column:1/-1;grid-row:1;flex-wrap:nowrap;justify-self:center;display:flex;gap:0}
#spotlightControls #spotPrev{grid-column:1;grid-row:2}
#spotlightControls #spotIndex{grid-column:2;grid-row:2;text-align:center;white-space:nowrap}
#spotlightControls #spotNext{grid-column:3;grid-row:2}
#spotlightControls #spotPause{grid-column:4;grid-row:2;white-space:nowrap}
#spotDots .spot-dot{width:44px;min-width:44px;min-height:44px}
@media(min-width:700px){#spotlightControls.spot-controls:not([hidden]){grid-template-columns:44px auto auto 44px auto}#spotlightControls #spotPrev{grid-row:1;grid-column:1}#spotlightControls #spotDots{grid-row:1;grid-column:2}#spotlightControls #spotIndex{grid-row:1;grid-column:3}#spotlightControls #spotNext{grid-row:1;grid-column:4}#spotlightControls #spotPause{grid-row:1;grid-column:5}}
#featured .xi-paradox-preview .actions a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:44px;min-width:0;padding:9px 8px;border-radius:12px;text-decoration:none;text-align:center;font:750 13px/1.25 system-ui,sans-serif;background:var(--gold);color:var(--accent-ink)}
#featured .xi-paradox-preview .actions a:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
""")
p=site/'sw.js';s=p.read_text(encoding='utf-8')
s=once(s,":learn-0161-theme3';",hub_revision+"';")
s=once(s,"'assets/xi-learn-cover.png','xi-offline-kit.zip'","'assets/xi-learn-cover.png','assets/paradox-cover.webp','xi-offline-kit.zip'")
p.write_text(s,encoding='utf-8')
subprocess.run([sys.executable,str(src.parent/'shell-stability'/'guard.py'),str(site)],check=True)
p=root/'tests/browser.py';s=p.read_text(encoding='utf-8')
p.write_text(once(s,":learn-0161-theme3'}",hub_revision+"'}"),encoding='utf-8')
p=root/'tests/browser.py';s=p.read_text(encoding='utf-8')
p.write_text(once(s,"#featured article').length===9", "#featured article').length===10"),encoding='utf-8')
assert all(sha(p)==v for p,v in protected.items()),'An approved game was changed'
lockpath=root/'source-lock.json';lock=json.loads(lockpath.read_text(encoding='utf-8'))
lock['files']={p.relative_to(root).as_posix():sha(p) for p in sorted(root.rglob('*')) if p.is_file() and p.name!='source-lock.json'}
lockpath.write_text(json.dumps(lock,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
subprocess.run([sys.executable,'tools/verify-source.py','.'],cwd=root,check=True)
with zipfile.ZipFile(root.parent/'release.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in sorted(root.rglob('*')):
        if p.is_file():z.write(p,p.relative_to(root).as_posix())
print('PASS PARADOX source checksum, separate preview card, pinned shell, unchanged approved games; browser acceptance required.')
