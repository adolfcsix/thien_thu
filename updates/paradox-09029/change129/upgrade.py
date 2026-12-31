from pathlib import Path
import sys,re
p=Path(sys.argv[1])/'survival.html';s=p.read_text()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:180],s.count(a),n)
 s=s.replace(a,b)
# Retain established IDs and actions, scene and both original portraits.
rep('<small>SURVIVAL · S0.90.28</small>','<small>SURVIVAL · <span id="lobbyHeaderRole29">Tút</span> · S0.90.28</small>')
# Settings belongs to the persistent header, not repeated in the home links.
rep('<button id="lobbyHomeTab98" aria-pressed="true">','<button id="lobbyHomeTab98" aria-pressed="true" aria-controls="lobbyHome98">')
rep('<button id="lobbyTreeTab98" aria-pressed="false">','<button id="lobbyTreeTab98" aria-pressed="false" aria-controls="lobbyTree98">')
rep('<button id="lobbyWorldTab99" aria-pressed="false">','<button id="lobbyWorldTab99" aria-pressed="false" aria-controls="lobbyWorld99">')
rep('<button id="lobbyCodexTab124" aria-pressed="false">','<button id="lobbyCodexTab124" aria-pressed="false" aria-controls="lobbyCodex124">')
rep('<button id="lobbyExit98" hidden>Về PARADOX</button></nav></header>','</nav><div class="lobbyUtilities29"><button id="lobbySettings98" aria-label="Cài đặt">Cài đặt</button><button id="lobbyExit98" hidden>Về PARADOX</button></div></header>')
a=s.index('<section class="lobbyHero98">');b=s.index('</section>',a)
old=s[a:b+len('</section>')]
stats=re.search(r'<div class="lobbyStats124">.*?</div></div></div>',old).group(0)
# Keep the stat node markup exactly (three meters).
assert stats.count('role="meter"')==3
hero='''<section class="lobbyHero98" aria-label="Thế giới hiện tại">
 <div class="lobbyScene29">
  <div class="lobbySceneTop29"><div class="lobbyEyebrow98">Thế giới của <strong id="lobbyCurrent98" aria-live="polite">Tút</strong></div><span id="lobbySaveState29">Chưa lưu</span></div>
  <h1>Vùng đất vô tận</h1>
  <div class="lobbyFacts98"><span id="lobbyDay98">Ngày 1</span></div>
  <div class="lobbyStart29"><button id="lobbyPlay98" class="lobbyPlay98" aria-describedby="lobbyStatus98">Bắt đầu hành trình</button><p id="lobbyStatus98" role="status" hidden></p></div>
 </div>
 <div class="lobbyReadout29">
 '''+stats+'''
 <div class="lobbyAssets124"><span>Túi <b id="lobbyBag124"></b></span><span>Công trình <b id="lobbyBuild124"></b></span><span class="lobbyGear29">Trang bị: <b id="lobbyGear124"></b></span><span id="lobbyPoints98">0 điểm chưa dùng</span></div>
 </div>
</section>'''
s=s[:a]+hero+s[b+len('</section>'):]
rep('<span>Chọn người đồng hành</span>','<span>Bản lưu riêng theo nhân vật</span>')
rep('class="lobbyCharacters98" id="lobbyCharacters98"','class="lobbyCharacters98" id="lobbyCharacters98" role="group" aria-label="Chọn nhân vật"')
rep('<div class="lobbyGoal124"><small>Mục tiêu tiếp theo</small><strong id="lobbyGoal124"></strong><span id="lobbyGoalHint124"></span></div>','')
rep('<div class="lobbyLinks98"><button id="lobbyJourneyBtn98">Sổ hành trình<small id="lobbyJourneyLabel124">Mốc và phần thưởng</small></button><button id="lobbyGuide98">Hướng dẫn<small>Thu thập, chế tạo, hồi phục</small></button><button id="lobbySettings98">Cài đặt<small>Âm thanh · hiển thị · điều khiển</small></button></div>',
'''<div class="lobbyLinks98" aria-label="Thao tác nhanh">
 <button id="lobbyJourneyBtn98" aria-label="Sổ hành trình" aria-describedby="lobbyGoal124 lobbyGoalHint124 lobbyJourney98 lobbyJourneyLabel124"><span class="lobbyLinkTitle29">Sổ hành trình</span><strong id="lobbyGoal124"></strong><span id="lobbyGoalHint124" class="lobbyLinkHint29"></span><span class="lobbyJourneyMeta29"><span id="lobbyJourney98">0/12 mốc</span><small id="lobbyJourneyLabel124">0/3 phần thưởng</small></span></button>
 <button id="lobbyPrepare29" aria-label="Chuẩn bị mùa" aria-describedby="lobbySeason124"><span class="lobbyLinkTitle29">Chuẩn bị mùa</span><strong id="lobbySeason124"></strong><small>Vật tư, rủi ro và công trình</small></button>
 <button id="lobbyGuide98"><span class="lobbyLinkTitle29">Hướng dẫn</span><small>Thu thập, chế tạo, hồi phục</small></button>
</div>''')
# State summary is read-only in the lobby, status appears only when action is needed.
rep(" $('lobbyStatus98').textContent=storageBlocked||storageConflict||saveError?storageStatus:s.dead?'Hành trình đã kết thúc. Tạo thế giới mới hoặc nhập bản sao.':lastGood?'Đã có bản lưu trên thiết bị.':'Chưa có bản lưu.';",
""" const state=storageBlocked||storageConflict||saveError?'blocked':s.dead?'ended':lastGood?'saved':'fresh';
 $('lobby98').dataset.world29=state;$('lobby98').dataset.role29=CHIP_MODE?'chip':'tut';$('lobbyHeaderRole29').textContent=CHIP_MODE?'Chip':'Tút';
 $('lobbySaveState29').textContent=({blocked:'Cần xử lý bản lưu',ended:'Đã kết thúc',saved:'Có bản lưu',fresh:'Chưa lưu'})[state];
 const status=$('lobbyStatus98');status.textContent=state==='blocked'?storageStatus:state==='ended'?'Hành trình đã kết thúc. Tạo thế giới mới hoặc nhập bản sao.':'';status.hidden=!status.textContent;""")
rep(" $('lobbyGear124').textContent=[s.equip,s.armor,s.clothing].filter(Boolean).map(k=>names[k]||k).join(' · ')||'Chưa trang bị';",
""" $('lobbyGear124').textContent=[s.equip,s.armor,s.clothing].filter(Boolean).map(k=>names[k]||k).join(' · ')||'Chưa trang bị';$('lobbyGear124').parentElement.title=$('lobbyGear124').textContent;""")
rep(" $('lobbyJourneyLabel124').textContent=j.count+'/12 mốc · '+j.chapters.filter(c=>c.claimed).length+'/'+j.chapters.length+' phần thưởng';\n $('lobbySeason124').textContent=World99.season[World99.ordinal(s)%4].help;",
""" $('lobbyJourneyLabel124').textContent=j.chapters.filter(c=>c.claimed).length+'/'+j.chapters.length+' phần thưởng';$('lobbyJourneyBtn98').dataset.reward29=String(!!pending);
 const day=Math.floor(s.t/DAY),idx=World99.ordinal(s)%4;$('lobbySeason124').textContent=World99.season[(idx+1)%4].name+' · còn '+(7-day%7)+' ngày';""")
# Direct world-plan navigation does not render the storage tab first.
rep("function lobbySet98(page='home'){","function lobbySet98(page='home',worldRoute29='storage'){")
rep("else if(page==='world')worldMode99('storage');","else if(page==='world')worldMode99(worldRoute29);")
# Capture focus and scroll when opening a modal; restore after the original refresh.
rep("function lobbyReturn122(){cancelImport();","let lobbyModalReturn29=null;\nfunction lobbyReturn122(){const prior=lobbyModalReturn29;lobbyModalReturn29=null;cancelImport();")
rep("else worldRefresh99();storageHUD()}\nfunction menuClose122()", "else worldRefresh99();storageHUD();if(prior){const el=$(prior.id);if(el&&!el.hidden&&typeof el.focus==='function'){try{el.focus({preventScroll:true})}catch{el.focus()}}$('lobby98').scrollTop=prior.scroll}}\nfunction menuClose122()")
rep("function lobbyPanel98(kind){$('lobby98').hidden=true;","function lobbyPanel98(kind){lobbyModalReturn29={id:({guide:'lobbyGuide98',journey:'lobbyJourneyBtn98',settings:'lobbySettings98'})[kind],scroll:$('lobby98').scrollTop};$('lobby98').hidden=true;")
# Keyboard shortcuts for the normal navigation group.
rep("function lobbyInit98(){$('menuClose122').onclick=menuClose122;", """function lobbyNavInit29(){
 const pages=['home','tree','world','codex'],ids=['lobbyHomeTab98','lobbyTreeTab98','lobbyWorldTab99','lobbyCodexTab124'];
 ids.forEach((id,i)=>{$(id).onkeydown=e=>{if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;e.preventDefault();const n=e.key==='Home'?0:e.key==='End'?3:(i+(e.key==='ArrowLeft'?3:1))%4;lobbySet98(pages[n]);$(ids[n]).focus();}});
 $('lobbyPrepare29').onclick=()=>{lobbySet98('world','plan');$('worldPlanTab99').focus({preventScroll:true})};
}
function lobbyInit98(){lobbyNavInit29();$('menuClose122').onclick=menuClose122;""")
# Updated layout CSS is appended after the original style rules, never touching game rendering.
css=(Path(__file__).resolve().parent/'lobby.css').read_text()
i=s.rfind('</style>')+len('</style>');assert i>len('</style>');s=s[:i]+'\n<style id="lobbyStyle29">\n'+css+'\n</style>'+s[i:]
rep('S0.90.28','S0.90.29',s.count('S0.90.28'))
p.write_text(s);print('PASS expedition lobby redesign, original portrait assets and game hooks kept')
