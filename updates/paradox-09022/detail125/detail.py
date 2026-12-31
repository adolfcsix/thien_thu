"""S0.90.25 deterministic progression and dossier overlay."""
from pathlib import Path
import hashlib,sys
root=Path(sys.argv[1]);here=Path(__file__).parent
p=root/'survival.html';s=p.read_text()
assert hashlib.sha256(p.read_bytes()).hexdigest()=='d79c1026513b505f8da386398eba3e0d61dd1cd4bb849ab1f0b8368a8a60ca52'
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:80],s.count(a))
 s=s.replace(a,b)
def replacefn(name,next_name,body):
 global s
 a=s.index('function '+name+'(');b=s.index('function '+next_name+'(',a);s=s[:a]+body+'\n'+s[b:]
dossier='<section id="dossier125" hidden aria-label="Hồ sơ hiện tại"><div class="dossierHead125"><div><h2 id="dossierName125"></h2><p id="dossierGear125"></p></div></div><div id="dossierStats125" class="dossierStats125"></div><div id="dossierSkills125" class="dossierSkills125"></div></section>'
rep('<div id="codexGrid124" class="codexGrid124">',dossier+'<div id="codexGrid124" class="codexGrid124">')
rep('function codexRender124(){','function codexRender124(){\n profileRender125();')
# Correct the original profile description: rogue spends a berry rather than 0 sanity.
rep("detail:p.skill+' · '+p.cost+' tinh thần · hồi '+p.wait+'s'","detail:p.skill+' · '+(knowledge?'4 tinh thần':'1 quả mọng')+' · hồi '+p.wait+'s'")
tree='<div class="treeLayout125"><div id="lobbyBranches98" class="lobbyBranches98"></div><section class="treeDetail125" aria-label="Chi tiết bổ trợ"><header class="treeDetailHead125"><div id="treeDetailIcon125"></div><div><small id="treeDetailBranch125"></small><h2 id="treeDetailTitle125"></h2></div></header><p id="treeDetailEffect125"></p><p id="treeDetailPrereq125"></p><p id="treeDetailStatus125" role="status"></p><button id="treeUnlock125" disabled>Mở bổ trợ · 1 điểm</button><small>Điểm đã dùng không hoàn lại.</small></section></div><div id="treeActive125" class="treeActive125" aria-label="Chỉ số sau bổ trợ"></div>'
rep('<div id="lobbyBranches98" class="lobbyBranches98"></div>',tree)
rep('Mỗi ô tốn 1 điểm. Mở từ trên xuống. Lựa chọn lưu riêng theo thế giới, chưa hỗ trợ hoàn điểm.','Chọn ô bất kỳ để xem hiệu ứng. Mở từ trên xuống; mỗi 2 mốc hành trình nhận 1 điểm. Lựa chọn lưu riêng theo thế giới.')
replacefn('lobbyTree98','lobbyShow98','function lobbyTree98(){treeRender125()}')
tabs=''.join(f'<button type="button" data-journal="{k}" aria-pressed="{str(i==0).lower()}">{v}</button>' for i,(k,v) in enumerate([('journey','Hành trình'),('achieve','Thành tựu'),('chronicle','Biên niên'),('explore','Khám phá'),('base','Căn cứ'),('ecology','Hệ sinh thái')]))
rep('<div id="journeyMessage" role="status" aria-live="polite"></div>','<div id="journeyMessage" role="status" aria-live="polite"></div><div id="journalTabs125" class="journalTabs125" aria-label="Danh mục hành trình">'+tabs+'</div>')
replacefn('journeyRender','journeyOpen','function journeyRender(){journalRender125()}')
rep("if(on){$('journeyMessage').textContent='';journeyRender();","if(on){journalTab125='journey';$('journeyMessage').textContent='';journeyRender();")
rep('function lobbySet98(page=',(here/'detail.js').read_text()+'\nfunction lobbySet98(page=')
rep('worldInit99();lobbyInit124();','worldInit99();lobbyInit124();detailInit125();')
rep('s=load();pendingChip90=null;','s=load();resetRoleUI125();pendingChip90=null;')
i=s.rindex('</style>');s=s[:i]+'\n'+(here/'detail.css').read_text()+'\n'+s[i:]
s=s.replace('0.90.24','0.90.25');p.write_text(s)
p=root/'index.html';assert hashlib.sha256(p.read_bytes()).hexdigest()=='ea6f4bc4e9b8ce7be625ed743e8148057155ad2fbddfc7047fe24cdd0b4d0006'
