"""Small, deterministic UI polish overlay on the exact S0.90.22 candidate."""
from pathlib import Path
import sys
root=Path(sys.argv[1]);here=Path(__file__).parent
def once(s,a,b):
 assert s.count(a)==1,(a[:150],s.count(a))
 return s.replace(a,b,1)
def span(s,a,b,new):
 i=s.index(a);j=s.index(b,i+len(a));return s[:i]+new+s[j:]
s=(root/'survival.html').read_text().replace('S0.90.22','S0.90.23')
# Retire the obsolete duplicate character-switch widget, rather than just hiding it.
s=once(s,'<div hidden id="roster90"><div id="rosterLabel90"></div><button id="rosterSwap90"></button></div>','')
s=span(s,"$('roster90').hidden=false;","window.__survival=",'')
# Keep original control IDs and listeners; make the menu compact with real section navigation.
s=once(s,'<section class="menuGroup122"><h3>Âm thanh</h3>', '''<nav id="settingsTabs123" aria-label="Nhóm cài đặt"><button type="button" id="settingsSound123" aria-pressed="true" aria-controls="settingsSoundPanel123">Âm thanh</button><button type="button" id="settingsDisplay123" aria-pressed="false" aria-controls="settingsDisplayPanel123">Hiển thị</button><button type="button" id="settingsInput123" aria-pressed="false" aria-controls="settingsInputPanel123">Điều khiển</button></nav><section class="menuGroup122 settingsPanel123" id="settingsSoundPanel123" aria-label="Âm thanh">''')
s=once(s,'<section class="menuGroup122"><h3>Hiển thị</h3>','<section class="menuGroup122 settingsPanel123" id="settingsDisplayPanel123" aria-label="Hiển thị" hidden>')
s=once(s,'<section class="menuGroup122"><h3>Điều khiển</h3>','<section class="menuGroup122 settingsPanel123" id="settingsInputPanel123" aria-label="Điều khiển" hidden>')
s=once(s,"function menuTitle122(title){$('menuTitle122').textContent=title}",'''let settingsTab123='Sound';
function menuTab123(tab=settingsTab123,focus=false){
 if(!['Sound','Display','Input'].includes(tab))return;
 settingsTab123=tab;for(const name of ['Sound','Display','Input']){
  const active=name===tab,b=$('settings'+name+'123');b.setAttribute('aria-pressed',String(active));$('settings'+name+'Panel123').hidden=!active;
 }
 if(focus)$('settings'+tab+'123').focus();
 const panel=$('menu').querySelector('.panel');if(panel)panel.scrollTop=0;
}
function settingsInit123(){const tabs=['Sound','Display','Input'];for(const name of tabs){const b=$('settings'+name+'123');b.onclick=()=>menuTab123(name);b.onkeydown=e=>{const i=tabs.indexOf(name);if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;e.preventDefault();menuTab123(tabs[e.key==='Home'?0:e.key==='End'?2:(i+(e.key==='ArrowLeft'?2:1))%3],true)}}}
function menuTitle122(title){$('menuTitle122').textContent=title}''')
s=once(s,"menuTitle122('Cài đặt');$('menu').querySelector('.panel').scrollTop=0;storageHUD();","menuTitle122('Cài đặt');menuTab123();storageHUD();")
s=once(s,"function lobbyInit98(){$('menuClose122').onclick=menuClose122;worldInit99();","function lobbyInit98(){$('menuClose122').onclick=menuClose122;settingsInit123();worldInit99();")
s=once(s,"paused=on;$('menu').hidden=!on;if(on){perfLabel116();","paused=on;$('menu').hidden=!on;if(on){menuTab123();perfLabel116();")
# World storage, seasonal planning and creation are distinct screens. No duplicate actions.
s=once(s,'<button id="worldPlanTab99" aria-pressed="true">Chuẩn bị</button>','<button id="worldStorageTab123" type="button" aria-pressed="true" aria-controls="worldStorage123">Bản lưu</button><button id="worldPlanTab99" aria-pressed="false" aria-controls="worldPlan99">Chuẩn bị</button>')
s=once(s,'<section class="worldStorage122"><h2>Bản lưu thế giới</h2>','<section class="worldStorage122" id="worldStorage123"><h2 id="worldOwner123">Bản lưu của Tút</h2><p id="worldSaveInfo123"></p>')
s=once(s,'</div><button id="exitUnsaved" hidden>','</div><p class="worldHint123">Xuất bản sao trước khi đổi thiết bị hoặc tạo thế giới mới.</p><button id="exitUnsaved" hidden>')
s=once(s,"worldTab99='plan';","worldTab99='storage';")
s=span(s,"function worldMode99(tab='plan'){","function worldRefresh99()",'''function worldMode99(tab='storage'){
 if(!['storage','plan','create'].includes(tab))return;if(worldTab99==='storage'&&tab!=='storage')cancelImport();
 worldTab99=tab;$('worldStorage123').hidden=tab!=='storage';$('worldPlan99').hidden=tab!=='plan';$('worldCreate99').hidden=tab!=='create';
 for(const [id,name] of [['worldStorageTab123','storage'],['worldPlanTab99','plan'],['worldCreateTab99','create']])$(id).setAttribute('aria-pressed',String(tab===name));
 worldRefresh99();
}
''')
s=once(s,"const state=World99.plan(s),idx=state.idx;\n $('worldCurrent99').textContent='Ngày '+state.day+' · Mùa '+World99.season[idx].name+' · Mã '+s.seed;",'''const day=Math.floor(s.t/DAY)+1,idx=World99.ordinal(s)%4;
 $('worldCurrent99').textContent='Ngày '+day+' · Mùa '+World99.season[idx].name+' · Mã '+s.seed;
 $('worldOwner123').textContent='Bản lưu của '+(CHIP_MODE?'Chip':'Tút');
 $('worldSaveInfo123').textContent=storageBlocked||storageConflict||saveError?'Cần xử lý bản lưu trước khi chơi.':s.dead?'Hành trình đã kết thúc. Bản lưu vẫn được giữ.':lastGood?'Ngày '+day+' · '+World99.season[idx].name+' · Đã có dữ liệu trên thiết bị.':'Chưa lưu hành trình này.';
 storageHUD();if(worldTab99==='storage')return;
 const state=World99.plan(s);''')
s=once(s,"function worldInit99(){\n $('worldPlanTab99')","function worldInit99(){\n $('worldStorageTab123').onclick=()=>worldMode99('storage');$('worldPlanTab99')")
s=once(s,"else if(world)worldMode99('plan');else lobbySummary98();","else if(world)worldMode99('storage');else lobbySummary98();")
# Upload replacement is atomic from the user's perspective. A failed write must not replace the in-memory world.
s=once(s,"s=migrate(v);resetRuntime();const ok=save();hud();if(lobbyOpen98){worldRefresh99();$('storageStatus').textContent=ok?'Đã nhập và lưu bản sao.':'Đã nhập tạm, chưa lưu được. Hãy xuất bản sao.'}else{draw();notice(ok?'Đã nhập bản sao.':'Đã nhập vào bộ nhớ tạm, chưa lưu được. Hãy xuất bản sao.');}",'''const old=s,wasBlocked=storageBlocked,wasRecovered=recovered;s=migrate(v);storageBlocked=false;recovered=false;
 const ok=save();if(ok)resetRuntime();else{s=old;storageBlocked=wasBlocked;recovered=wasRecovered;}
 hud();const msg=ok?'Đã nhập và lưu bản sao.':'Không nhập được bản sao. Thế giới hiện tại vẫn được giữ.';if(lobbyOpen98){worldRefresh99();$('storageStatus').textContent=msg}else{draw();notice(msg);}''')
# Leave the active character's existing save keys intact; avoid pretending the other role is loaded.
s=once(s,"$('lobbyStatus98').textContent=storageBlocked||storageConflict||saveError?storageStatus:s.dead?'Hành trình đã kết thúc. Tạo thế giới mới hoặc nhập bản sao.':lastGood?'Đã có bản lưu trên thiết bị.':'Chưa có bản lưu.';","$('lobbyStatus98').textContent=storageBlocked||storageConflict||saveError?storageStatus:s.dead?'Hành trình đã kết thúc. Tạo thế giới mới hoặc nhập bản sao.':lastGood?'Đã có bản lưu trên thiết bị.':'Chưa có bản lưu.';")
s=once(s,'</style><body>','</style><style id="ui123">'+(here/'survival.css').read_text()+'</style><body>')
(root/'survival.html').write_text(s)
h=(root/'index.html').read_text().replace('S0.90.22','S0.90.23')
h=span(h,'function buildModeWheel122(root,entries){','function arrangeMenu40(){',(here/'wheel.js').read_text()+'\n')
h=once(h,'</head>','<style id="wheel123">'+(here/'wheel.css').read_text()+'</style></head>')
(root/'index.html').write_text(h)
