"""S0.90.30 — guarded, recoverable lobby entry on exact S0.90.29 bytes."""
from pathlib import Path
import hashlib,sys
root=Path(sys.argv[1])
p=root/'survival.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='9135e6bb67b39e57cd83ea607ec23911d1d6e05781b793c8b210f912cc758e9e'
s=p.read_text(encoding='utf-8')
def one(a,b):
 global s
 assert s.count(a)==1,(a[:140],s.count(a))
 s=s.replace(a,b)
s=s.replace('S0.90.29','S0.90.30')
one("if(!['home','tree','world','codex'].includes(page))return;","if(!['home','tree','world','codex'].includes(page))return;\n if(prepare117)cancelPrepare117();")
one("function lobbyPanel98(kind){lobbyModalReturn29=", "function lobbyPanel98(kind){if(prepare117)cancelPrepare117();lobbyModalReturn29=")
one("function lobbyStart98(){if(s.dead||storageBlocked||storageConflict||saveError){lobbySet98('world');if(s.dead&&!storageBlocked&&!storageConflict)worldMode99('create');storageHUD();return}lobbyOpen98=false;entered98=true;paused=false;$('lobby98').hidden=true;$('menu').hidden=true;$('resume').textContent='Tiếp tục';delete document.documentElement.dataset.lobby98;initWildlife121();resize();hud();storageHUD();draw();start()}",
"""// S0.90.30: a preload is a cancellable UI transaction, not permission to start the simulation.
function lobbyMessage30(text){const node=$('lobbyStatus98');node.textContent=text;node.hidden=!text;}
function lobbyEntryAllowed30(){return lobbyOpen98&&paused&&lobbyPage98==='home'&&!$('lobby98').hidden&&$('menu').hidden&&!pageSuspended&&!document.hidden&&!leavingMode&&!window.__landscape29.blocked();}
function lobbyStorageReady30(){return !storageBlocked&&!storageConflict&&!saveError&&checkStorage();}
function lobbyEntryDenied30(){lobbySet98('world',s.dead&&!storageBlocked&&!storageConflict&&!saveError?'create':'storage');storageHUD();}
function failPrepare30(){metrics.preloadFailures30=(metrics.preloadFailures30||0)+1;cancelPrepare117();if(lobbyEntryAllowed30())lobbyMessage30('Không thể chuẩn bị thế giới. Thử lại hoặc giảm đồ họa trong Cài đặt.');}
function lobbyStart98(){
 if(!lobbyEntryAllowed30())return;
 if(!lobbyStorageReady30()||s.dead){lobbyEntryDenied30();return}
 const previousEntered=entered98;
 try{lobbyOpen98=false;entered98=true;paused=false;$('lobby98').hidden=true;$('menu').hidden=true;$('resume').textContent='Tiếp tục';delete document.documentElement.dataset.lobby98;initWildlife121();resize();hud();storageHUD();draw();start()}
 catch(error){
  metrics.entryFailures30=(metrics.entryFailures30||0)+1;entered98=previousEntered;lobbyOpen98=true;paused=true;
  // Stop the animation/audio and restore the lobby before another attempt; never save here.
  try{stop()}catch{if(raf)cancelAnimationFrame(raf);raf=0;}
  $('menu').hidden=true;$('lobby98').hidden=false;$('resume').textContent='Về sảnh Survival';document.documentElement.dataset.lobby98='true';
  cancelPrepare117();lobbyMessage30('Không thể vào thế giới. Bản lưu vẫn được giữ; hãy thử lại hoặc giảm đồ họa.');
 }
}""")
one("$('lobbyStatus98').textContent='Đã tạo và lưu thế giới mới · Mùa '+World99.season[worldChoice99].name+' · Mã '+s.seed+'.';","lobbyMessage30('Đã tạo và lưu thế giới mới · Mùa '+World99.season[worldChoice99].name+' · Mã '+s.seed+'.');")
one("$('lobbyStatus98').textContent=storageStatus;return","lobbyMessage30(storageStatus);return")
one("if(!pageSuspended&&!document.hidden&&!leavingMode&&lobbyOpen98&&s===q.state)lobbyStart98();","if(s===q.state&&lobbyEntryAllowed30())lobbyStart98();")
one("function prepareLobby117(){if(prepare117||!lobbyOpen98||pageSuspended||document.hidden||leavingMode)return;if(s.dead||storageBlocked||storageConflict||saveError){lobbyStart98();return}resize();if(W<=0||H<=0){lobbyStart98();return}", """function prepareLobby117(){try{prepareLobbyBody30()}catch{failPrepare30()}}
function prepareLobbyBody30(){if(prepare117||!lobbyEntryAllowed30())return;if(!lobbyStorageReady30()||s.dead){lobbyEntryDenied30();return}resize();if(W<=0||H<=0){lobbyMessage30('Khung game chưa sẵn sàng. Hãy xoay ngang hoặc mở lại game.');return}lobbyMessage30('');""")
one("function prepareTick117(t){prepareRaf117=0;const q=prepare117;if(!q)return;if(s!==q.state||!lobbyOpen98||pageSuspended||document.hidden||leavingMode){cancelPrepare117();return}", """function prepareTick117(t){try{prepareTickBody30(t)}catch{failPrepare30()}}
function prepareTickBody30(t){prepareRaf117=0;const q=prepare117;if(!q)return;if(s!==q.state||!lobbyEntryAllowed30()){cancelPrepare117();return}""")
one("window.addEventListener('storage',e=>{if(e.key===null||e.key===KEY||e.key===BACKUP_KEY)checkStorage()});","""function lobbyStorageChanged30(e){
 if(e.key!==null&&e.key!==KEY&&e.key!==BACKUP_KEY)return;
 if(checkStorage()||!lobbyOpen98)return;
 if(prepare117)cancelPrepare117();
 if(!$('lobby98').hidden){if(lobbyPage98==='home')lobbySummary98();else if(lobbyPage98==='world')worldRefresh99();}
}
window.addEventListener('storage',lobbyStorageChanged30);""")
one("$('preloadCancel117').onclick=cancelPrepare117;", "$('preloadCancel117').onclick=()=>{cancelPrepare117();if(lobbyEntryAllowed30()){$('lobbyPlay98').focus({preventScroll:true});}};")
# Make busy state available to assistive technology without an animation loop.
one("$('preload117').hidden=true;$('lobbyPlay98').disabled=false}", "$('preload117').hidden=true;$('lobbyPlay98').disabled=false;$('lobbyPlay98').removeAttribute('aria-busy')}")
one("$('preload117').hidden=false;$('lobbyPlay98').disabled=true;", "$('preload117').hidden=false;$('lobbyPlay98').disabled=true;$('lobbyPlay98').setAttribute('aria-busy','true');")
tmp=p.with_suffix('.tmp');tmp.write_text(s,encoding='utf-8');tmp.replace(p)
print(hashlib.sha256(p.read_bytes()).hexdigest())
