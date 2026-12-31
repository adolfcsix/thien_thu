"""Deterministic overlay against S0.90.23; no new assets or save schema."""
from pathlib import Path
import sys,hashlib
root=Path(sys.argv[1]);here=Path(__file__).parent
def replace(s,a,b):
 assert s.count(a)==1,(a[:80],s.count(a))
 return s.replace(a,b)
p=root/'survival.html';s=p.read_text()
assert hashlib.sha256(p.read_bytes()).hexdigest()=='3f7e88d914521fdb34d1b473ae80bc14dc77387e64d39979e7376682e65ec172'
s=replace(s,'<button id="lobbyExit98"','<button id="lobbyCodexTab124" aria-pressed="false">Sổ tay</button><button id="lobbyExit98"')
stats='<div class="lobbyStats124">'+''.join(f'<div class="lobbyStat124"><strong>{label}</strong><b id="lobby{key}124"></b><div class="lobbyMeter124" role="meter" aria-label="{label}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><span id="lobby{key}124Bar"></span></div></div>' for key,label in [('Hp','Máu'),('Food','Độ no'),('San','Tinh thần')])+'</div>'
stats+='<div class="lobbyAssets124"><span>Túi <b id="lobbyBag124"></b></span><span>Công trình <b id="lobbyBuild124"></b></span><span>Trang bị: <b id="lobbyGear124"></b></span></div>'
s=replace(s,'<button id="lobbyPlay98" class="lobbyPlay98">',stats+'<button id="lobbyPlay98" class="lobbyPlay98">')
s=replace(s,'<p class="lobbyTreeNote98">Bản lưu và cây bổ trợ riêng cho từng nhân vật.</p>','<div class="lobbyProfile124"><div><strong>Hình thái hiện tại</strong><span id="lobbyForm124"></span></div><button id="lobbyProfile124">Hồ sơ kỹ năng</button></div><div class="lobbyGoal124"><small>Mục tiêu tiếp theo</small><strong id="lobbyGoal124"></strong><span id="lobbyGoalHint124"></span></div>')
s=replace(s,'Sổ hành trình<small>Mốc và phần thưởng</small>','Sổ hành trình<small id="lobbyJourneyLabel124">Mốc và phần thưởng</small>')
s=replace(s,'<p id="lobbyStatus98" role="status"></p>','<p id="lobbyStatus98" role="status"></p><p id="lobbySeason124"></p>')
tabs=''.join(f'<button data-category="{k}" aria-pressed="{str(i==0).lower()}">{v}</button>' for i,(k,v) in enumerate([('recipes','Chế tạo'),('building','Xây dựng'),('gear','Trang bị'),('food','Thực phẩm'),('boss','Boss'),('character','Nhân vật'),('inventory','Túi đồ')]))
codex='<section id="lobbyCodex124" hidden><header class="codexHeader124"><div><h1>Sổ tay sinh tồn</h1><p>Tra cứu công thức, vật phẩm và kỹ năng từ thế giới hiện tại.</p></div></header><div id="codexTabs124" class="codexTabs124" aria-label="Danh mục sổ tay">'+tabs+'</div><div class="codexControls124"><input id="codexSearch124" type="search" maxlength="100" placeholder="Tìm tên hoặc nguyên liệu…" aria-label="Tìm trong sổ tay" autocomplete="off"><select id="codexFilter124" aria-label="Lọc theo nguyên liệu"><option value="all">Mọi công thức</option><option value="ready">Đủ nguyên liệu</option><option value="missing">Thiếu nguyên liệu</option></select></div><div class="codexPager124"><button id="codexPrev124" aria-label="Trang trước">‹</button><span id="codexCount124" aria-live="polite"></span><button id="codexNext124" aria-label="Trang sau">›</button></div><div id="codexGrid124" class="codexGrid124"></div></section>'
s=replace(s,'<div id="lobbyTree98" hidden>',codex+'<div id="lobbyTree98" hidden>')
s=replace(s,'<p id="worldSaveInfo123"></p>','<p id="worldSaveInfo123"></p><div class="worldReport124"><div><small>Vị trí</small><strong id="worldLocation124"></strong></div><div><small>Mùa tiếp theo</small><strong id="worldNext124"></strong></div><div><small>Điểm xây dựng trên mặt đất</small><strong id="worldBuild124"></strong></div><div><small>Tiến độ hành trình</small><strong id="worldJourney124"></strong></div></div>')
s=replace(s," storageHUD();if(worldTab99==='storage')return;"," worldReport124();storageHUD();if(worldTab99==='storage')return;")

a=s.index('function lobbySet98(');b=s.index('function lobbySummary98()',a)
s=s[:a]+'''function lobbySet98(page='home'){
 if(!['home','tree','world','codex'].includes(page))return;
 const changed=lobbyPage98!==page;if(lobbyPage98==='world'&&page!=='world')cancelImport();lobbyPage98=page;
 for(const [key,panel,tab] of [['home','lobbyHome98','lobbyHomeTab98'],['tree','lobbyTree98','lobbyTreeTab98'],['world','lobbyWorld99','lobbyWorldTab99'],['codex','lobbyCodex124','lobbyCodexTab124']]){$(panel).hidden=page!==key;$(tab).setAttribute('aria-pressed',String(page===key))}
 if(changed)$('lobby98').scrollTop=0;
 if(page==='tree')lobbyTree98();else if(page==='world')worldMode99('storage');else if(page==='codex')codexRender124();else lobbySummary98();
}
'''+s[b:]
s=replace(s,"b.querySelector('small').textContent=active?'Đang chọn':'Chọn'}\n}","b.querySelector('small').textContent=active?'Đang chọn':'Chọn'}\n lobbyDashboard124();\n}")
s=replace(s,"else if(lobbyPage98==='tree')lobbyTree98();else worldRefresh99();","else if(lobbyPage98==='tree')lobbyTree98();else if(lobbyPage98==='codex')codexRender124();else worldRefresh99();")
s=replace(s,"settingsInit123();worldInit99();","settingsInit123();worldInit99();lobbyInit124();")
s=replace(s,'function lobbySet98(page=',(here/'lobby.js').read_text()+'\nfunction lobbySet98(page=')
# Append CSS to the final style element to override the earlier lobby styles.
i=s.rindex('</style>');s=s[:i]+'\n'+(here/'lobby.css').read_text()+'\n'+s[i:]
s=s.replace('0.90.23','0.90.24');p.write_text(s)
p=root/'index.html';s=p.read_text();assert hashlib.sha256(p.read_bytes()).hexdigest()=='ea6f4bc4e9b8ce7be625ed743e8148057155ad2fbddfc7047fe24cdd0b4d0006';p.write_text(s.replace('0.90.23','0.90.24'))
