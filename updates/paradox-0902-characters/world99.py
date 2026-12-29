"""World charter and save-aware preparation board (Survival only)."""
HTML = '''<section id="lobbyWorld99" hidden aria-label="Thế giới và chuẩn bị">
<div class="worldHead99"><div><h1>Thế giới</h1><p id="worldCurrent99"></p></div><div id="worldMode99" role="group" aria-label="Nội dung thế giới"><button id="worldPlanTab99" aria-pressed="true">Chuẩn bị</button><button id="worldCreateTab99" aria-pressed="false">Tạo thế giới</button></div></div>
<div id="worldPlan99">
<div class="worldCycle99" id="worldCycle99"></div><div class="worldRisk99"><strong id="worldRiskTitle99"></strong><span id="worldRiskDetail99"></span></div>
<div id="worldChecklist99" class="worldChecklist99"></div><p class="lobbyTreeNote98">Kiểm tra theo túi đồ và công trình hiện tại. Đây là gợi ý chuẩn bị, không phải phần thưởng hay điều kiện bắt buộc.</p></div>
<form id="worldCreate99" hidden><div class="worldCreateGrid99"><section class="worldBox99"><h2>Mùa khởi đầu</h2><div id="worldSeasons99" class="worldSeasons99" role="group" aria-label="Mùa bắt đầu"></div><p id="worldSeasonHelp99"></p></section>
<section class="worldBox99"><h2>Mã thế giới</h2><label for="worldSeed99">Để trống để tạo ngẫu nhiên</label><div class="worldSeedRow99"><input id="worldSeed99" type="text" inputmode="numeric" maxlength="10" placeholder="0 – 4294967295" autocomplete="off"><button type="button" id="worldRandom99">Tạo mã</button></div><p>Mã giống nhau tạo địa hình cơ bản giống nhau trong cùng phiên bản.</p><p id="worldOverwrite99"></p><div class="worldSeedActions99"><button id="worldExport99" type="button">Xuất bản sao</button><button class="worldGo99" type="submit">Tạo &amp; lưu</button></div><p id="worldMessage99" role="status"></p></section></div></form>
</section>'''
CSS = '''
.worldHead99{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:14px 0 10px}.worldHead99 h1{font:500 30px Georgia,serif;margin:0}.worldHead99 p{font-size:12px;color:#d6cfb3;margin:4px 0}.worldHead99>div:last-child{display:flex;gap:6px}.worldCycle99{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px}.worldCycle99>div{border:1px solid #80795b;border-radius:8px;padding:8px 10px;background:#22372e;display:flex;align-items:center;gap:8px}.worldCycle99>div[data-current=true]{border-color:#e5c77d;background:#4a5036}.worldCycle99 i,.worldCheck99 i,.worldSeasons99 i{width:35px;height:35px;flex:0 0 35px;display:block}.worldCycle99 svg,.worldCheck99 svg,.worldSeasons99 svg,.worldCycle99 img,.worldCheck99 img,.worldSeasons99 img{width:100%;height:100%;object-fit:contain}.worldCycle99 strong,.worldCycle99 small{display:block}.worldCycle99 small{font-size:10px;color:#c4c4ad}.worldRisk99{padding:10px 12px;margin:9px 0;border:1px solid #b59a6155;border-radius:8px;background:#3a3e2e;display:flex;gap:10px;align-items:center;flex-wrap:wrap}.worldRisk99 span{color:#d3cbb2;font-size:12px}.worldChecklist99{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.worldCheck99{border:1px solid #746e51;border-radius:8px;background:#203229;padding:9px;display:flex;gap:9px;align-items:center;min-width:0}.worldCheck99[data-ready=true]{border-color:#94ad74}.worldCheck99 div{flex:1;min-width:0}.worldCheck99 strong,.worldCheck99 small,.worldCheck99 em{display:block}.worldCheck99 strong{font-size:13px}.worldCheck99 small{font-size:11px;color:#d4d1b9;line-height:1.35}.worldCheck99 em{font-size:10px;color:#dfbd83;font-style:normal;margin-top:4px}.worldCheck99[data-ready=true] em{color:#b7d58e}.worldCreateGrid99{display:grid;grid-template-columns:1fr 1fr;gap:12px}.worldBox99{padding:14px;border:1px solid #a2936455;border-radius:12px;background:#202f27d9}.worldBox99 h2{font-size:16px;margin:0 0 9px}.worldBox99 p,.worldBox99 label{font-size:12px;color:#d6cfb3;margin:8px 0}.worldSeasons99{display:grid;grid-template-columns:1fr 1fr;gap:7px}#lobby98 .worldSeasons99 button{display:flex;align-items:center;text-align:left;gap:8px;padding:7px;min-height:56px}.worldSeasons99 strong,.worldSeasons99 small{display:block}.worldSeasons99 small{font-size:10px;color:#d4d1b9}.worldSeedRow99,.worldSeedActions99{display:flex;gap:7px;align-items:center}.worldSeedRow99 input{min-width:0;flex:1;background:#172820;color:#f4e9ce;border:1px solid #a29364;border-radius:7px;padding:10px 9px;font:16px system-ui;min-height:44px}.worldSeedRow99 input:focus-visible{outline:2px solid #e6c77e}.worldSeedActions99 button{flex:1}#lobby98 .worldGo99{background:#ccad70;color:#202619;font-weight:750;border-color:#f1cf83}#worldMessage99:not(:empty){color:#f1cf83}#worldOverwrite99{color:#edcba1}
@media(max-height:450px) and (orientation:landscape){.worldHead99{margin:7px 0 6px}.worldHead99 h1{font-size:23px}.worldCycle99>div{padding:5px}.worldRisk99{padding:6px 8px;margin:5px 0}.worldChecklist99{gap:5px}.worldCheck99{padding:6px;gap:6px}.worldCheck99 small{font-size:10px}.worldBox99{padding:9px}.worldSeasons99 i,.worldCycle99 i,.worldCheck99 i{width:29px;height:29px;flex-basis:29px}}
@media(max-width:600px){.worldChecklist99,.worldCycle99{grid-template-columns:repeat(2,minmax(0,1fr))}.worldCreateGrid99{grid-template-columns:1fr}.worldHead99{flex-wrap:wrap}}
'''
JS = '''
// Event-driven charter; never run an additional loop or modify an existing world's calendar.
const World99=(()=>{
 const season=[
  {name:'Thu',art:'berry',short:'Khởi đầu dễ hơn',help:'Thu thập củi, thức ăn và xây mái trú trước mùa đông.'},
  {name:'Đông',art:'coat',short:'Rét và tuyết',help:'Giữ thân nhiệt bằng lửa và áo ấm; chuẩn bị thực phẩm trước khi ra xa.'},
  {name:'Xuân',art:'raincloak',short:'Mưa và cây cối',help:'Chống ướt bằng áo mưa, dựng mái che và làm luống trồng.'},
  {name:'Hè',art:'shadecloak',short:'Nắng và quá nhiệt',help:'Đi dưới bóng cây, mặc áo chống nóng và giữ nguồn nước.'}
 ];
 const valid=v=>v.startSeason99===undefined||Number.isInteger(v.startSeason99)&&v.startSeason99>=0&&v.startSeason99<4;
 const ordinal=v=>Math.floor(v.t/(DAY*7))+(v.startSeason99??0);
 const parseSeed=v=>{v=String(v).trim();if(!v)return null;if(!/^\\d{1,10}$/.test(v))return NaN;const n=Number(v);return n<=4294967295?n:NaN};
 function plan(v){
  const day=Math.floor(v.t/DAY),idx=ordinal(v)%4,next=(idx+1)%4;
  const has=k=>(v.inv[k]||0)>0,any=ks=>ks.some(has),built=ks=>v.buildings.some(b=>ks.includes(b.k)&&(b.hp===undefined||b.hp>0));
  const fresh=Object.entries(FOOD_STATS).reduce((n,[k,a])=>n+(v.freshness[k]||[]).filter(t=>t>v.t).length*a[0],0);
  const gear=[['coat','frostcoat','trailCloak'],['coat','frostcoat'],['raincloak','owlcloak','trailCloak'],['shadecloak','embercloak']];
  const tips=['Áo ấm cho mùa đông.','Áo ấm giữ nhiệt; lửa trại giúp sưởi.','Áo mưa giúp giảm ướt.','Áo chống nóng và bóng mát.'];
  const light=any(['torch','lantern','deepLantern','echoLantern'])||v.torch>0||v.fires.some(f=>f.until>v.t);
  const stage=[
   ['torch','Nguồn sáng',light,'Chế đuốc hoặc dùng đèn; lửa trại là nguồn sáng tại chỗ.'],
   ['jerky','Thức ăn mang theo',fresh>=100,Math.round(fresh)+' điểm độ no từ đồ còn tươi trong túi. Mốc gợi ý: 100. Ưu tiên đồ chín, thịt khô.'],
   ['shelter','Nơi trú',built(['shelter','cabin','lodge','hall']),'Dựng mái trú hoặc nhà để giảm tác động thời tiết.'],
   [season[idx].art,'Trang bị mùa '+season[idx].name,any(gear[idx]),tips[idx]],
   [season[next].art,'Chuẩn bị mùa '+season[next].name,any(gear[next]),tips[next]],
   ['armor','Phòng vệ',any(['armor','shellarmor','runeArmor'])&&any(['spear','amberspear','coreSpear','glyphSpear','scarletSpear']),'Mang cả giáp và giáo; né vùng báo hiệu khi boss tấn công.']
  ];
  return {day:day+1,idx,next,remaining:7-day%7,fresh,stage};
 }
 return {season,valid,ordinal,parseSeed,plan};
})();
let worldChoice99=0,worldTab99='plan';
function worldIcon99(k){const el=document.createElement('i');el.innerHTML=icon(k);el.setAttribute('aria-hidden','true');return el}
function worldMode99(tab='plan'){
 worldTab99=tab;const plan=tab==='plan';$('worldPlan99').hidden=!plan;$('worldCreate99').hidden=plan;$('worldPlanTab99').setAttribute('aria-pressed',String(plan));$('worldCreateTab99').setAttribute('aria-pressed',String(!plan));worldRefresh99();
}
function worldRefresh99(){
 const state=World99.plan(s),idx=state.idx;
 $('worldCurrent99').textContent='Ngày '+state.day+' · Mùa '+World99.season[idx].name+' · Mã '+s.seed;
 $('worldOverwrite99').textContent=lastGood?'Tạo mới sẽ thay thế bản lưu nhân vật đang chọn. Hãy xuất bản sao trước.':'Tạo hành trình mới cho '+(CHIP_MODE?'Chip':'Tút')+'.';
 if(worldTab99==='create'){for(const b of $('worldSeasons99').querySelectorAll('button'))b.setAttribute('aria-pressed',String(Number(b.dataset.season)===worldChoice99));$('worldSeasonHelp99').textContent=World99.season[worldChoice99].help;return}
 const cycle=$('worldCycle99');cycle.replaceChildren();
 for(let i=0;i<4;i++){const j=(idx+i)%4,d=World99.season[j],el=document.createElement('div'),copy=document.createElement('span'),name=document.createElement('strong'),sub=document.createElement('small');el.dataset.current=String(i===0);name.textContent=d.name;sub.textContent=i===0?'Hiện tại · còn '+state.remaining+' ngày':i===1?'Kế tiếp':d.short;copy.append(name,sub);el.append(worldIcon99(d.art),copy);cycle.append(el)}
 $('worldRiskTitle99').textContent='Chúa mùa · '+BOSSES[idx].name;
 $('worldRiskDetail99').textContent=(s.boss.last>=World99.ordinal(s)?'Đã thách đấu mùa này.': 'Có thể thách đấu từ ngày thứ 5 của mùa.')+' · '+BOSSES[idx].pattern;
 const list=$('worldChecklist99');list.replaceChildren();
 for(const [k,title,ready,desc] of state.stage){const row=document.createElement('article'),copy=document.createElement('div'),name=document.createElement('strong'),detail=document.createElement('small'),status=document.createElement('em');row.className='worldCheck99';row.dataset.ready=String(ready);name.textContent=title;detail.textContent=desc;status.textContent=ready?'Đã chuẩn bị':'Cần bổ sung';copy.append(name,detail,status);row.append(worldIcon99(k),copy);list.append(row)}
}
function worldInit99(){
 $('worldPlanTab99').onclick=()=>worldMode99('plan');$('worldCreateTab99').onclick=()=>{worldChoice99=0;$('worldSeed99').value='';$('worldMessage99').textContent='';worldMode99('create')};
 const root=$('worldSeasons99');for(const [i,d] of World99.season.entries()){const b=document.createElement('button'),copy=document.createElement('span'),name=document.createElement('strong'),sub=document.createElement('small');b.type='button';b.dataset.season=String(i);b.setAttribute('aria-pressed',String(i===worldChoice99));name.textContent=d.name;sub.textContent=d.short;copy.append(name,sub);b.append(worldIcon99(d.art),copy);b.onclick=()=>{worldChoice99=i;worldRefresh99()};root.append(b)}
 $('worldRandom99').onclick=()=>{$('worldSeed99').value=String((Math.random()*4294967296)>>>0);$('worldMessage99').textContent=''};
 $('worldExport99').onclick=()=>$('export').click();
 $('worldCreate99').onsubmit=e=>{
  e.preventDefault();const m=$('worldMessage99'),seed=World99.parseSeed($('worldSeed99').value);
  if(!lobbyOpen98||!paused||leavingMode||pageSuspended||document.hidden)return;
  if(Number.isNaN(seed)){m.textContent='Mã không hợp lệ. Nhập số nguyên từ 0 đến 4294967295.';return}
  if(storageBlocked||storageConflict||!checkStorage()){m.textContent='Không thể thay thế an toàn. Hãy xuất bản sao hoặc xử lý bản lưu trong Cài đặt.';return}
  if(lastGood&&!confirm('Thay thế thế giới hiện tại? Bản sao dữ liệu ngoài game nên được xuất trước.'))return;
  const old=s;s=fresh(seed===null?undefined:seed,worldChoice99);
  if(!save()){s=old;m.textContent='Không thể lưu thế giới mới. Thế giới cũ vẫn ở bộ nhớ.';return}
  resetRuntime();hud();storageHUD();lobbySet98('home');
  $('lobbyStatus98').textContent='Đã tạo và lưu thế giới mới · Mùa '+World99.season[worldChoice99].name+' · Mã '+s.seed+'.';
 };
}
'''

def world_patch(s):
 def once(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:160],s.count(a))
  s=s.replace(a,b,1)
 once('<button id="lobbyExit98" hidden>','<button id="lobbyWorldTab99" aria-pressed="false">Thế giới</button><button id="lobbyExit98" hidden>')
 once('</div></section>\n<div id="menu" hidden>',HTML+'</div></section>\n<div id="menu" hidden>')
 once('</style><body>','</style><style>'+CSS+'</style><body>')
 once('function lobbySet98(page=',JS+'\nfunction lobbySet98(page=')
 once("lobbyPage98=page;const tree=page==='tree';$('lobbyHome98').hidden=tree;$('lobbyTree98').hidden=!tree;$('lobbyHomeTab98').setAttribute('aria-pressed',String(!tree));$('lobbyTreeTab98').setAttribute('aria-pressed',String(tree));","lobbyPage98=page;const tree=page==='tree',world=page==='world';$('lobbyHome98').hidden=tree||world;$('lobbyTree98').hidden=!tree;$('lobbyWorld99').hidden=!world;$('lobbyHomeTab98').setAttribute('aria-pressed',String(!tree&&!world));$('lobbyTreeTab98').setAttribute('aria-pressed',String(tree));$('lobbyWorldTab99').setAttribute('aria-pressed',String(world));")
 once('if(tree)lobbyTree98();else lobbySummary98();',"if(tree)lobbyTree98();else if(world)worldMode99('plan');else lobbySummary98();")
 once("function lobbyInit98(){","function lobbyInit98(){worldInit99();$('lobbyWorldTab99').onclick=()=>lobbySet98('world');")
 once("textContent='Ngày '+(Math.floor(s.t/DAY)+1);$('lobbyJourney98')","textContent='Ngày '+(Math.floor(s.t/DAY)+1)+' · '+World99.season[World99.ordinal(s)%4].name;$('lobbyJourney98')")
 once('function migrate(v){v.talents98','function migrate(v){v.startSeason99=v.startSeason99??0;v.talents98')
 once('function valid(v){return v&&Talents98.valid(v)','function valid(v){return v&&World99.valid(v)&&Talents98.valid(v)')
 once('function fresh(seed=(Math.random()*4294967295)>>>0){return migrate({schema:1,','function fresh(seed=(Math.random()*4294967295)>>>0,startSeason99=0){return migrate({schema:1,startSeason99,')
 # Shift season identity but never elapsed day, boss eligibility window, or annual progression.
 once('function bossSeason(){return Math.floor(s.t/(DAY*7))}','function bossSeason(){return World99.ordinal(s)}')
 assert s.count('Math.floor(v.t/(DAY*7))')==3
 s=s.replace('Math.floor(v.t/(DAY*7))','World99.ordinal(v)')
 # World99.ordinal uses v.t and DAY too; preserve its implementation (not a recursive call).
 s=s.replace('const ordinal=v=>World99.ordinal(v)+(v.startSeason99??0);','const ordinal=v=>Math.floor(v.t/(DAY*7))+(v.startSeason99??0);')
 once('idx:Math.floor(s.t/DAY/7)%4','idx:World99.ordinal(s)%4')
 once('idx=Math.floor(day/7)%4,season=','idx=World99.ordinal(s)%4,season=')
 once("function schedule(day,hash){if(day%7!==2)return null;const idx=Math.floor(day/7)%4,year=","function schedule(day,hash,startSeason=0){if(day%7!==2)return null;const idx=(Math.floor(day/7)+startSeason)%4,year=")
 once('function eventSchedule(day){return Endgame.schedule(day,hash)}','function eventSchedule(day){return Endgame.schedule(day,hash,s.startSeason99)}')
 once('const key=s.seed+\':\'+Math.floor(s.t/DAY)','const key=s.seed+\':\'+s.startSeason99+\':\'+Math.floor(s.t/DAY)')
 once('window.__survival={lobby98:', 'window.__survival={world99:()=>({seed:s.seed,start:s.startSeason99,plan:World99.plan(s),climate:climate(),boss:bossCfg({season:bossSeason()}).name,event:eventSchedule(Math.floor(s.t/DAY)-Math.floor(s.t/DAY)%7+2)}),lobby98:')
 return s
