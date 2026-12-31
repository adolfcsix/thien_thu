// S0.90.24 — read-only expedition dashboard and searchable field encyclopedia.
// Every entry derives from the live game registries. No save, simulation or crafting action here.
const CODEX_PAGE124=12;
let codexCategory124='recipes',codexPage124=0,codexQuery124='',codexFilter124='all';
const codexText124=(tag,value,cls)=>{const e=document.createElement(tag);if(cls)e.className=cls;e.textContent=String(value);return e};
const codexNorm124=v=>String(v).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/đ/g,'d');
const codexSigned124=n=>n>0?'+'+n:String(n);
function recipeRequirements124(k){
 const result=Object.entries(recipes[k]||{}).map(([key,need])=>({key,need,have:s.inv[key]||0}));
 // Fuel is an additional requirement in the actual kitchen gate.
 if(COOK102[k]){const wood=result.find(x=>x.key==='wood');if(wood)wood.need++;else result.push({key:'wood',need:1,have:s.inv.wood||0})}
 return result;
}
function recipeStation124(k){
 if(END_TECH.includes(k))return 'Lò hắc tinh · Di tích và mạch cổ · Chưa sở hữu';
 if(ANCIENT_TECH.includes(k))return 'Lò hắc tinh · Hoàn thành kho lưu trữ cổ';
 if(TIER3.includes(k))return 'Lò hắc tinh · Hoàn thành nhiệm vụ';
 if(FORGE_TECH.includes(k))return 'Lò hắc tinh';
 if(COOK102[k])return POT_TECH.includes(k)?'Bếp hầm trống · Nghiên cứu · Củi đốt':'Bếp hầm trống · Củi đốt';
 if(['cooked','roast','bakedcrop','jerky'].includes(k))return 'Gần lửa trại'+(TECH.includes(k)?' · Nghiên cứu':'');
 if(TECH.includes(k))return s.known.includes(k)||profile().research.includes(k)?'Đã biết công thức':'Nghiên cứu hoặc bàn nghiên cứu';
 return 'Chế tạo cơ bản';
}
function codexData124(category){
 if(category==='recipes'||category==='building'||category==='gear')return Object.keys(recipes).filter(k=>category==='building'?BUILD[k]||['fire','science'].includes(k):category==='gear'?items[k]?.uses||GEAR[k]:true).map(k=>{
  const requirements=recipeRequirements124(k),ready=requirements.every(x=>x.have>=x.need);
  const durability=items[k]?.uses;const gear=GEAR[k];const info=[];
  if(durability)info.push('Độ bền tối đa '+durability);
  if(gear?.block)info.push('Chặn '+Math.round(gear.block*100)+'% sát thương');
  if(gear?.warm)info.push('Giữ ấm +'+gear.warm+'°');
  if(gear?.cool)info.push('Chống nóng '+gear.cool+'°');
  if(gear?.dry)info.push('Chống ướt '+Math.round(gear.dry*100)+'%');
  if(BUILD[k])info.push('Độ bền công trình '+BUILD[k].hp);
  return {key:k,icon:k,name:names[k]||k,kind:BUILD[k]?'Công trình':FOOD_STATS[k]?'Món ăn':items[k]?.uses?'Trang bị':'Chế tạo',ready,requirements,detail:recipeStation124(k),stats:info};
 });
 if(category==='inventory')return Object.entries(s.inv).filter(([k,n])=>n>0&&items[k]).map(([k,n])=>{
  const stats=['Số lượng '+n,'Ô túi '+Math.ceil(n/items[k].max)];
  if(items[k].uses&&s.tools[k]?.length){stats.push('Độ bền còn '+s.tools[k].map(v=>Math.round(v)).join(', ')+' / '+items[k].uses);if(REPAIR_COST[k])stats.push('Sửa bằng '+names[REPAIR_COST[k]])}
  if(FOOD[k]&&s.freshness[k]?.length){const remaining=Math.max(0,Math.min(...s.freshness[k])-s.t);stats.push('Hạn gần nhất '+(Math.floor(remaining/DAY*10)/10).toFixed(1)+' ngày')}
  const equipped=[s.equip,s.armor,s.clothing].includes(k);
  return {key:k,icon:k,name:names[k]||k,kind:equipped?'Đang trang bị':FOOD[k]?'Thực phẩm':items[k].uses?'Trang bị':'Vật phẩm',detail:equipped?'Đang sử dụng trong thế giới':recipes[k]?'Có thể tra cứu công thức chế tạo':'Đang có trong túi của nhân vật',stats};
 });
 if(category==='food')return Object.entries(FOOD_STATS).map(([k,[hunger,hp,san]])=>({key:k,icon:k,name:names[k]||k,kind:recipes[k]?'Có công thức':'Thu thập',detail:'Đang mang: '+(s.inv[k]||0)+' · '+(FOOD[k]/DAY)+' ngày bảo quản cơ bản',stats:['No '+codexSigned124(hunger),'Máu '+codexSigned124(hp),'Tinh thần '+codexSigned124(san)],requirements:recipes[k]?recipeRequirements124(k):[],ready:recipes[k]?recipeRequirements124(k).every(x=>x.have>=x.need):null}));
 if(category==='boss')return [...BOSSES,...EXTRA_BOSSES].map((boss,i)=>({key:boss.name,icon:boss.loot,name:boss.name,kind:i<4?'Mùa '+World99.season[i].name:ARENAS[i-4].category,detail:boss.pattern+' · '+(i>=4?ARENAS[i-4].name+' · ':'')+'Vật phẩm: '+names[boss.loot],stats:['Máu '+boss.hp,'Sát thương '+boss.dmg,'Chuẩn bị đòn '+boss.wind+'s']}));
 if(category==='character'){
  if(CHIP_MODE)return Object.entries(CHIP92).map(([k,p])=>({key:k,name:ChipPreview90.labels[k],kind:k===s.chipForm?'Đang ở hình thái này':'Hình thái Chip',detail:p.skill+' · '+p.cost+' '+(p.resource==='san'?'tinh thần':'độ no')+' · hồi '+p.wait+'s',stats:[p.talent+' · '+p.talentCost+' '+(p.kind==='guard'?'tinh thần':'độ no'),'Tốc độ '+p.speed,'Tiêu hao no '+p.hunger+'/s','Thu thập ×'+p.gather,'Sát thương ×'+p.dmg]}));
  return Object.entries(PROFILES).map(([k,p])=>{const a=AdvancedCombat.skill[k],knowledge=k==='knowledge';return {key:k,name:p.name,kind:k===s.persona?'Đang ở nhân cách này':'Nhân cách Tút',detail:p.skill+' · '+p.cost+' tinh thần · hồi '+p.wait+'s',stats:[a.name+' · '+a.cost+' '+(a.resource==='food'?'độ no':'tinh thần')+' · hồi '+a.wait+'s',knowledge?'Ấn hộ tri thức · 8 tinh thần':'Bước nguyệt · 9 độ no','Tốc độ '+p.speed,'Tiêu hao no '+p.hunger+'/s','Thu thập ×'+p.gather,'Sát thương ×'+p.damage,...(p.research.length?['Biết sẵn: '+p.research.map(x=>names[x]).join(', ')]:[])]}});
 }
 return [];
}
function codexRender124(){
 const all=codexData124(codexCategory124),q=codexNorm124(codexQuery124.trim()),filtered=all.filter(x=>(!q||codexNorm124([x.key,x.name,x.kind,x.detail,...(x.stats||[]),...(x.requirements||[]).map(r=>names[r.key])].join(' ')).includes(q))&&(codexFilter124==='all'||x.ready===(codexFilter124==='ready')));
 const pages=Math.max(1,Math.ceil(filtered.length/CODEX_PAGE124));codexPage124=Math.min(Math.max(0,codexPage124),pages-1);
 $('codexFilter124').hidden=!['recipes','building','gear'].includes(codexCategory124);
 $('codexCount124').textContent=filtered.length+'/'+all.length+' mục · Trang '+(codexPage124+1)+'/'+pages;
 $('codexPrev124').disabled=codexPage124===0;$('codexNext124').disabled=codexPage124===pages-1;
 const grid=$('codexGrid124');grid.replaceChildren();
 if(!filtered.length){grid.append(codexText124('p','Không tìm thấy kết quả phù hợp. Hãy đổi từ khóa hoặc bộ lọc.','codexEmpty124'));return}
 for(const x of filtered.slice(codexPage124*CODEX_PAGE124,(codexPage124+1)*CODEX_PAGE124)){
  const card=document.createElement('article');card.className='codexCard124';
  const head=document.createElement('div');head.className='codexCardHead124';if(x.icon)head.append(worldIcon99(x.icon));const title=document.createElement('div');title.append(codexText124('h3',x.name),codexText124('small',x.kind));head.append(title);card.append(head);
  if(x.stats?.length){const stats=document.createElement('div');stats.className='codexStats124';for(const v of x.stats)stats.append(codexText124('span',v));card.append(stats)}
  card.append(codexText124('p',x.detail,'codexDetail124'));
  if(x.requirements?.length){const req=document.createElement('div');req.className='codexReq124';for(const r of x.requirements){const mat=codexText124('span',(names[r.key]||r.key)+' '+r.have+'/'+r.need,r.have>=r.need?'matReady124':'matMissing124');req.append(mat)}card.append(req);card.append(codexText124('small',x.ready?'Đủ nguyên liệu · Kiểm tra trạm trong thế giới':'Thiếu nguyên liệu',x.ready?'matReady124':'matMissing124'))}
  grid.append(card);
 }
}
function codexTab124(category){
 if(!['recipes','building','gear','food','boss','character','inventory'].includes(category))return;
 codexCategory124=category;codexPage124=0;codexQuery124='';$('codexSearch124').value='';codexFilter124='all';$('codexFilter124').value='all';
 for(const b of $('codexTabs124').querySelectorAll('button'))b.setAttribute('aria-pressed',String(b.dataset.category===category));
 codexRender124();
}
function lobbyDashboard124(){
 for(const [key,id] of [['hp','lobbyHp124'],['food','lobbyFood124'],['san','lobbySan124']]){
  const n=Math.max(0,Math.min(100,Math.round(s[key])));$(id).textContent=n+'/100';$(id+'Bar').style.width=n+'%';$(id+'Bar').parentElement.setAttribute('aria-valuenow',String(n))
 }
 $('lobbyBag124').textContent=slots()+'/'+bagCapacity100();$('lobbyBuild124').textContent=String(s.buildings.length);
 $('lobbyGear124').textContent=[s.equip,s.armor,s.clothing].filter(Boolean).map(k=>names[k]||k).join(' · ')||'Chưa trang bị';
 $('lobbyForm124').textContent=CHIP_MODE?ChipPreview90.labels[s.chipForm]:PROFILES[s.persona].name;
 const j=journeyStatus(),pending=j.chapters.find(c=>c.complete&&!c.claimed),goal=j.chapters.flatMap(c=>c.goals).find(g=>!g.done);
 $('lobbyGoal124').textContent=pending?'Phần thưởng đang chờ':goal?goal.name:'Hoàn thành mọi cột mốc';
 $('lobbyGoalHint124').textContent=pending?pending.name+' · Mở Sổ hành trình để nhận':goal?goal.hint:'Bạn đã đạt '+j.count+'/12 mốc.';
 $('lobbyJourneyLabel124').textContent=j.count+'/12 mốc · '+j.chapters.filter(c=>c.claimed).length+'/'+j.chapters.length+' phần thưởng';
 $('lobbySeason124').textContent=World99.season[World99.ordinal(s)%4].help;
}
function worldReport124(){
 const day=Math.floor(s.t/DAY),idx=World99.ordinal(s)%4;
 $('worldLocation124').textContent=underground()?'Hang động':'Mặt đất';
 $('worldNext124').textContent=World99.season[(idx+1)%4].name+' · còn '+(7-day%7)+' ngày';
 $('worldBuild124').textContent=String(s.buildings.length+s.stations.length+s.fires.length);
 $('worldJourney124').textContent=journeyStatus().count+'/12 mốc';
}
function lobbyInit124(){
 $('lobbyCodexTab124').onclick=()=>lobbySet98('codex');
 $('lobbyProfile124').onclick=()=>{codexQuery124='';$('codexSearch124').value='';codexCategory124='character';lobbySet98('codex');codexTab124('character')};
 for(const b of $('codexTabs124').querySelectorAll('button'))b.onclick=()=>codexTab124(b.dataset.category);
 $('codexSearch124').oninput=()=>{codexQuery124=$('codexSearch124').value.slice(0,100);codexPage124=0;codexRender124()};
 $('codexFilter124').onchange=()=>{codexFilter124=$('codexFilter124').value;codexPage124=0;codexRender124()};
 $('codexPrev124').onclick=()=>{codexPage124--;codexRender124()};$('codexNext124').onclick=()=>{codexPage124++;codexRender124()};
}
