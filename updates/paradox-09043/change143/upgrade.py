"""S0.90.43: read-only form intelligence. Exact predecessor, no save/simulation changes."""
from pathlib import Path
import hashlib,re,sys
root=Path(sys.argv[1]);path=root/'survival.html';here=Path(__file__).parent
raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='6bca6dda698fc5c19c31ad1dba3529e978581340ef5802a4ee387c5f449896e3'
s=raw.decode('utf-8').replace('S0.90.42','S0.90.43')
def one(old,new):
 global s
 assert s.count(old)==1,old[:150]
 s=s.replace(old,new,1)
end=s.index('</style>',s.index('<style id="lobbyLayout140">'))
s=s[:end]+(here/'guide.css').read_text()+s[end:]
one('<p id="dossierGear125"></p></div></div>', '<p id="dossierGear125"></p></div><button id="formJump143" type="button" aria-controls="formCompare143">Xem hình thái ›</button></div>')
old='<div id="dossierSkills125" class="dossierSkills125"></div></section>'
new='<div id="dossierSkills125" class="dossierSkills125"></div><section class="formGuide143" aria-labelledby="formTitle143"><h3 id="formTitle143">So sánh hình thái</h3><p>Chỉ số cơ bản, chưa tính trang bị, bổ trợ, bệnh và môi trường. Xem thử không thay đổi nhân vật.</p><div id="formTabs143" role="group" aria-label="Chọn hình thái để xem"></div><p id="formView143" role="status"></p><table id="formCompare143" aria-label="So sánh hình thái đang dùng và hình thái xem thử"></table><p>Thời gian thu thập càng thấp càng nhanh. Hệ số sát thương không phải sát thương cuối cùng.</p></section></section>'
one(old,new)
one('Tối đa 19 điểm; không thể mở tất cả 25 điểm kỹ năng.','Có 20 bổ trợ, tổng chi phí 25 điểm; tối đa kiếm được 19 điểm.')
oldtal="const talent92=()=>CHIP_MODE?CHIP92[s.chipForm]:s.persona==='knowledge'?"
one(oldtal,"const tutTalent143=persona=>persona==='knowledge'?")
one("tone:'#c0a0f0'};\nconst activeSkill92","tone:'#c0a0f0'};\nconst talent92=()=>CHIP_MODE?CHIP92[s.chipForm]:tutTalent143(s.persona);\nconst activeSkill92")
one('function profileRender125(){',(here/'guide.js').read_text()+'\nfunction profileRender125(){')
one('skills.append(row)}\n}\nfunction treeInfo125','skills.append(row)}\n formGuideRender143();\n}\nfunction treeInfo125')
one("function resetRoleUI125(){\n","function resetRoleUI125(){\n formGuideChoice143=null;\n")
one("$('lobbyProfile124').onclick=()=>{codexQuery124=", "$('lobbyProfile124').onclick=()=>{formGuideChoice143=null;codexQuery124=")
assert len(re.findall(r'<script\b[^>]*>(.*?)</script>',s,re.S|re.I))==37
for id in ('formJump143','formTitle143','formTabs143','formView143','formCompare143'):assert s.count('id="'+id+'"')==1
path.write_bytes(s.encode('utf-8'))
