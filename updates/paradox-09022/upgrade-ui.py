from pathlib import Path
import sys,re,base64
root=Path(sys.argv[1])
art=Path(sys.argv[2])
def swap(s,a,b):
 assert s.count(a)==1,(a[:100],s.count(a))
 return s.replace(a,b,1)
def span(s,a,b,replacement):
 i=s.index(a);j=s.index(b,i+len(a));return s[:i]+replacement+s[j:]
s=(root/'survival.html').read_text()
# Version shown at every surface, but leave S0.90 host protocol unchanged.
s=s.replace('S0.90.19','S0.90.22').replace('S0.90.20','S0.90.22').replace('S0.90.21','S0.90.22')
s=swap(s,'aria-pressed="true">Hành trình</button>','aria-pressed="true">Sảnh</button>')
s=swap(s,'<h1>Vùng đất<br>vô tận</h1><p>Khám phá, chế tạo và sinh tồn qua những mùa khắc nghiệt.</p>','<h1>Vùng đất vô tận</h1>')
s=swap(s,'<h2>Chọn nhân vật</h2>','<div class="rosterHead122"><h2>Nhân vật</h2><span>Chọn người đồng hành</span></div>')
s=swap(s,'Đồ họa, âm thanh, dữ liệu','Âm thanh · hiển thị · điều khiển')
s=swap(s,'Mỗi nhân vật có thế giới, bản lưu và cây bổ trợ riêng.','Bản lưu và cây bổ trợ riêng cho từng nhân vật.')
# Native controls are reused rather than cloning actions. Data management is part of the World tab.
start=s.index('<div id="menu" hidden>'); end=s.index('<section id="guidePanel91"',start)
old=s[start:end]
def tag(id,kind='button'):
 m=re.search(fr'<{kind}\b[^>]*\bid="{id}"[^>]*>.*?</{kind}>',old,re.S);assert m,id;return m.group()
storage=tag('storageStatus','div')+ '<div class="worldActions122">'+tag('save')+tag('export')+tag('import')+'</div>'+tag('exitUnsaved')+'<input type="file" id="file" accept="application/json" hidden>'
s=s[:start]+'''<div id="menu" hidden data-context="play"><div class="panel"><header id="menuHead122"><div><small>PARADOX · SURVIVAL</small><h2 id="menuTitle122">Tạm dừng</h2></div><button id="menuClose122" type="button" aria-label="Đóng">×</button></header><div id="mainMenu"><section class="menuGroup122 playOnly122"><h3>Hành trình</h3><div class="menuActions122">'''+tag('resume')+tag('lobbyBack98')+tag('guideOpen91')+tag('journeyBtn')+tag('exitMode')+'''</div></section><section class="menuGroup122"><h3>Âm thanh</h3>'''+tag('musicMode')+tag('ambience')+'''</section><section class="menuGroup122"><h3>Hiển thị</h3>'''+tag('quality')+tag('adaptive')+tag('perfStatus116','div')+'''</section><section class="menuGroup122"><h3>Điều khiển</h3>'''+old[old.index('<div id="controlPreference">'):old.index('<button id="new">')]+'''</section><div hidden id="roster90"><div id="rosterLabel90"></div><button id="rosterSwap90"></button></div><button id="new" hidden>Thế giới mới</button></div>'''+s[end:]
s=swap(s,'<div id="worldPlan99">','<section class="worldStorage122"><h2>Bản lưu thế giới</h2>'+storage+'</section><div id="worldPlan99">')
s=swap(s,'<button id="worldExport99" type="button">Xuất bản sao</button>','<button id="worldExport99" type="button" hidden>Xuất bản sao</button>')
s=swap(s,'<div class="guide-title91"><h2>Hướng dẫn chơi</h2><button type="button" id="guideBack91" aria-label="Quay lại cài đặt">×</button></div>','<div class="guide-title91" hidden><button type="button" id="guideBack91" aria-label="Quay lại">×</button></div>')
s=swap(s,'<h2>Sổ hành trình</h2><button id="journeyBack" aria-label="Quay lại cài đặt">← Quay lại</button>','<button id="journeyBack" hidden aria-label="Quay lại">← Quay lại</button>')
# Scope role keys to the active character, keeping the embedding session and save namespaces intact.
a=s.index(' CHIP_MODE=EMBEDDED?'); b=s.index(', DAY=240',a)
role=s[a:b].strip()
s=s[:a]+s[b:]
s=s.replace('(),, DAY=240','(), DAY=240')
s=swap(s,'DAY=240, clamp=(v,a,b)=>Math.max(a,Math.min(b,v));','DAY=240, clamp=(v,a,b)=>Math.max(a,Math.min(b,v));\nlet '+role+';')
s=swap(s,'const BACKUP_KEY=KEY+\'.backup\';','let BACKUP_KEY=KEY+\'.backup\';')
s=swap(s,'const ADOPTION_KEY=LEGACY_KEY+\'.adopted-managed-v1\';','function adoptRole122(){const ADOPTION_KEY=LEGACY_KEY+\'.adopted-managed-v1\';')
s=swap(s,'}catch{}};let lastGood=null','}catch{}}}adoptRole122();let lastGood=null')
# Context aware menu. Sticky header stays outside scroll content; X returns to exact context.
s=span(s,'function lobbyPanel98(kind)','// Populate the current encounter', '''function menuTitle122(title){$('menuTitle122').textContent=title}
function lobbyReturn122(){cancelImport();$('menu').hidden=true;$('lobby98').hidden=false;document.documentElement.dataset.lobby98='true';$('mainMenu').hidden=false;$('guidePanel91').hidden=true;$('journeyPanel').hidden=true;if(lobbyPage98==='home')lobbySummary98();else if(lobbyPage98==='tree')lobbyTree98();else worldRefresh99();storageHUD()}
function menuClose122(){if(lobbyOpen98){lobbyReturn122();return}if(!$('guidePanel91').hidden){guideOpen91(false);return}if(!$('journeyPanel').hidden){journeyOpen(false);return}menu(false)}
function lobbyPanel98(kind){$('lobby98').hidden=true;$('menu').dataset.context='lobby';$('menu').hidden=false;$('mainMenu').hidden=false;$('guidePanel91').hidden=true;journeyOpen(false);menuTitle122('Cài đặt');$('menu').querySelector('.panel').scrollTop=0;storageHUD();if(kind==='guide')guideOpen91(true);if(kind==='journey')journeyOpen(true);$('menuClose122').focus()}
''')
s=swap(s,"if(s.dead){lobbyPanel98('settings');return}","if(s.dead||storageBlocked||storageConflict||saveError){lobbySet98('world');if(s.dead&&!storageBlocked&&!storageConflict)worldMode99('create');storageHUD();return}")
s=swap(s,"if(prepare117||!lobbyOpen98||s.dead||pageSuspended||document.hidden||leavingMode){if(s.dead)lobbyStart98();return}","if(prepare117||!lobbyOpen98||pageSuspended||document.hidden||leavingMode)return;if(s.dead||storageBlocked||storageConflict||saveError){lobbyStart98();return}")
s=span(s,'function lobbySwitch98(id)','function lobbyInit98()', '''function lobbySwitch98(id){
 if(!['tut','chip'].includes(id)||id===(CHIP_MODE?'chip':'tut')||leavingMode||pageSuspended||!paused)return;
 if(entered98&&!save(false)){lobbySet98('world');storageHUD();$('lobbyStatus98').textContent=storageStatus;return}
 cancelImport();stop();resetRuntime();releaseBackground8910();
 CHIP_MODE=id==='chip';LEGACY_KEY=CHIP_MODE?'paradox.survival.chip.s090.preview':'paradox.survival.s001';KEY=EMBEDDED?(CHIP_MODE?'xi:game:paradox:survival-chip':'xi:game:paradox:survival'):LEGACY_KEY;BACKUP_KEY=KEY+'.backup';adoptRole122();
 lastGood=null;recovered=false;storageBlocked=false;saveError=false;storageStatus='Chưa lưu';observedPrimary=null;observedBackup=null;storageObserved=false;storageConflict=false;
 s=load();pendingChip90=null;chipPace90=0;entered98=false;paused=true;
 if(!EMBEDDED){try{const u=new URL(location.href);u.searchParams.set('lobby','1');if(CHIP_MODE)u.searchParams.set('character','chip');else u.searchParams.delete('character');history.replaceState(null,'',u.href)}catch{}}
 if(CHIP_MODE)ChipPreview90.prepare(s.chipForm);
 lobbyOpen98=true;$('menu').hidden=true;$('lobby98').hidden=false;document.documentElement.dataset.lobby98='true';hud();storageHUD();lobbySet98('home');
}
''')
s=swap(s,"function lobbyInit98(){worldInit99();","function lobbyInit98(){$('menuClose122').onclick=menuClose122;worldInit99();")
s=swap(s,"if(entered98&&!save(false)){lobbyPanel98('settings');return}","if(entered98&&!save(false)){lobbySet98('world');storageHUD();return}")
s=swap(s,"if(!lobbyOpen98&&!save(false)){notice(storageStatus);return}lobbyShow98()","if(!lobbyOpen98&&!save(false)){lobbyShow98();lobbySet98('world');storageHUD();return}lobbyShow98()")
s=swap(s,"$('lobbyPlay98').textContent=s.dead?'Quản lý thế giới':lastGood?", "$('lobbyPlay98').textContent=s.dead||storageBlocked||storageConflict||saveError?'Quản lý thế giới':lastGood?")
s=swap(s,"s.dead?'Thế giới đã kết thúc — quản lý để tạo mới hoặc nhập bản sao.':storageBlocked||storageConflict||saveError?storageStatus:lastGood?'Thế giới được lưu trên thiết bị này.':'Chưa có bản lưu. Hành trình sẽ bắt đầu khi bạn chọn chơi.'","storageBlocked||storageConflict||saveError?storageStatus:s.dead?'Hành trình đã kết thúc. Tạo thế giới mới hoặc nhập bản sao.':lastGood?'Đã có bản lưu trên thiết bị.':'Chưa có bản lưu.'")
s=swap(s,"b.querySelector('small').textContent=active?'Đang chọn':'Chọn nhân vật'","b.querySelector('small').textContent=active?'Đang chọn':'Chọn'")
s=swap(s,"xử lý bản lưu trong Cài đặt.","xử lý bản lưu trong phần Thế giới.")
s=swap(s,"function journeyOpen(on){$('mainMenu')","function journeyOpen(on){menuTitle122(on?'Sổ hành trình':lobbyOpen98?'Cài đặt':'Tạm dừng');$('mainMenu')")
s=swap(s,"function guideOpen91(on){$('guidePanel91')","function guideOpen91(on){menuTitle122(on?'Hướng dẫn chơi':lobbyOpen98?'Cài đặt':'Tạm dừng');$('guidePanel91')")
s=swap(s,"$('guideBack91').focus()","$('menuClose122').focus()")
s=swap(s,"$('guideBack91').onclick=()=>guideOpen91(false)","$('guideBack91').onclick=menuClose122")
s=swap(s,"$('journeyBack').onclick=()=>journeyOpen(false)","$('journeyBack').onclick=menuClose122")
s=swap(s,"if(lobbyOpen98){if(!on){cancelImport();lobbyShow98()}return;}","if(lobbyOpen98){if(!on)lobbyReturn122();return;} $('menu').dataset.context='play';")
s=swap(s,"$('save').onclick=()=>notice(save(false)?'Đã lưu thế giới.':'Không thể lưu. Hãy xuất bản sao.');","$('save').onclick=()=>{save(false);storageHUD();worldRefresh99()};")
s=span(s,"$('new').onclick=()=>","$('export').onclick=", "$('new').onclick=()=>{if(!paused||pageSuspended||leavingMode)return;lobbyShow98();lobbySet98('world');worldMode99('create')};")
s=swap(s,"hud();draw();notice(ok?'Đã nhập bản sao.':'Đã nhập vào bộ nhớ tạm, chưa lưu được. Hãy xuất bản sao.');","hud();if(lobbyOpen98){worldRefresh99();$('storageStatus').textContent=ok?'Đã nhập và lưu bản sao.':'Đã nhập tạm, chưa lưu được. Hãy xuất bản sao.'}else{draw();notice(ok?'Đã nhập bản sao.':'Đã nhập vào bộ nhớ tạm, chưa lưu được. Hãy xuất bản sao.');}")
s=swap(s,"if(alive())notice('Bản sao không hợp lệ.')","if(alive()){if(lobbyOpen98)$('storageStatus').textContent='Bản sao không hợp lệ hoặc không đúng nhân vật.';else notice('Bản sao không hợp lệ.')}")
s=span(s,"$('rosterSwap90').onclick=()=>","window.__survival=", "$('rosterSwap90').onclick=()=>lobbySwitch98(CHIP_MODE?'tut':'chip');\n")
# Close button must also be accessible if the player uses Escape.
s=swap(s,"if(paused&&!$('guidePanel91').hidden){guideOpen91(false);return}if(paused&&!$('journeyPanel').hidden){journeyOpen(false);return}","if(paused&&(!$('guidePanel91').hidden||!$('journeyPanel').hidden)){menuClose122();return}")
s=swap(s,"lobbyPage98=page;const tree=","if(lobbyPage98==='world'&&page!=='world')cancelImport();lobbyPage98=page;const tree=")
s=swap(s,"<h1>Thế giới</h1><p id=\"worldCurrent99\">","<h1>Quản lý thế giới</h1><p id=\"worldCurrent99\">")

# A real runtime image is used once as a static backdrop, not a live canvas loop.
css=Path(__file__).with_name('survival-ui.css').read_text().replace('__BACKDROP__','data:image/png;base64,'+base64.b64encode(art.read_bytes()).decode())
s=swap(s,'<body>','<style id="ui122">'+css+'</style><body>')
(root/'survival.html').write_text(s)
h=(root/'index.html').read_text()
h=h.replace('S0.90.21','S0.90.22').replace('S0.90.19','S0.90.22')
# Real existing mode actions are attached to the selected wheel entry. No additional game simulation.
h=span(h," const play=group40(root,'Lối chơi');"," const sound=group40(root,'Âm thanh');",''' const play=group40(root,'Lối chơi');
 const modes=document.createElement('div');modes.className='modeWheel122';play.append(modes);
 const entries=[{name:'Khám phá',desc:'Thế giới, NPC, dư ảnh',glyph:'✧',run:()=>close()},{name:'Devil Mode',desc:'30 màn · Bẫy, nhảy, phản xạ',glyph:'◈',run:trialMenu41},{name:'Sinh tồn',desc:'Khám phá, chế tạo, xây dựng',glyph:'✦',run:()=>window.__openSurvival122()}];
 buildModeWheel122(modes,entries);
 take(play,/^Nhịp chơi:|^Xem gợi ý$|^Bỏ dư ảnh cuối$/);
 const help=group40(root,'Trợ giúp');help.append(button40('Hướng dẫn cơ chế',help40));
''')
h=span(h,"  const original=notice;\n  notice=function(title,msg,kind='notice'){\n    original(title,msg,kind);\n    if(kind!=='menu')return;","  window.__survivalHost12=",'''  window.__openSurvival122=()=>open();
''')
h=swap(h,"    else if(ready&&e.data?.type==='paradox:survival:roster'&&['tut','chip'].includes(e.data.character)){const character=e.data.character;exit();open(character)}","    // Character changes are handled inside the resident child; the host session remains stable.")
h=swap(h,'function arrangeMenu40(){',Path(__file__).with_name('wheel.js').read_text()+'\nfunction arrangeMenu40(){')
h=swap(h,'</head>','<style id="wheel122">'+Path(__file__).with_name('wheel.css').read_text()+'</style></head>')
(root/'index.html').write_text(h)
