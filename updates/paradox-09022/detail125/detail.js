// S0.90.25: event-driven character dossier, talent inspection and journal.
// Read-only reports use existing validated saves. Rewards/unlocking use the existing transaction paths.
let treeChoice125='ration',journalTab125='journey';
const el125=(tag,txt,cls)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=String(txt);return e};
const stat125=(parent,label,value)=>{const e=el125('div',undefined,'dossierStat125');e.append(el125('small',label),el125('strong',value));parent.append(e)};
const fmt125=n=>Number(n.toFixed(2)).toLocaleString('vi-VN');
const seconds125=t=>Math.max(0,Math.ceil(t-s.t));
const cooldown125=t=>seconds125(t)?'Còn '+seconds125(t)+' giây':'Hết hồi chiêu';
function profileData125(){
 const p=profile(),a=activeSkill92(),talent=talent92(),dodge=AdvancedCombat.dodge[s.persona],w=combatWeapon(),base=CHIP_MODE?CHIP92[s.chipForm]:PROFILES[s.persona];
 return {role:CHIP_MODE?'Chip':'Tút',form:CHIP_MODE?ChipPreview90.labels[s.chipForm]:base.name,
  speed:p.speed,hunger:p.hunger*60,gather:p.gather,baseDamage:CHIP_MODE?base.dmg:p.damage,
  attack:combatDamage92(w,s.persona,'normal',false,false),strike:combatDamage92(w,s.persona,'skill',false,false),weapon:w?names[w]:'Tay không',
  skills:[
   {key:'V',name:p.skill,cost:s.persona==='knowledge'?'4 tinh thần':'1 quả mọng',detail:s.persona==='knowledge'?'Khảo sát tài nguyên trong bán kính 160 đơn vị và nhiệt độ môi trường.':'Làm dịu sinh vật thù địch trong tầm 100 đơn vị trong 5 giây; cần mục tiêu và đường nhìn.',wait:p.wait,left:seconds125(s.skillUntil)},
   {key:'Z',name:a.name,cost:a.cost+' '+(a.resource==='food'?'độ no':'tinh thần'),detail:'Đòn kỹ năng cận chiến; cần mục tiêu trong tầm vũ khí. Sát thương tính theo trang bị hiện tại.',wait:a.wait,left:seconds125(s.combatSkillUntil)},
   {key:'K',name:talent.talent,cost:talent.talentCost+' '+(talentResource92()==='san'?'tinh thần':'độ no'),detail:talent.kind==='heal'?'Hồi tối đa 10 máu; không sử dụng khi máu đầy.':talent.kind==='guard'?'Duy trì trạng thái hộ thân trong 6 giây.':'Tăng khả năng cơ động trong 5 giây.',wait:Talents98.cooldown(),left:seconds125(s.talentUntil92)},
   {key:'Né',name:'Né tránh',cost:dodge.cost+' độ no',detail:'Khoảng miễn nhiễm '+fmt125(dodge.inv)+' giây; phải canh đúng đòn tấn công.',wait:dodge.wait,left:seconds125(s.combatDodgeUntil)}
  ]};
}
function profileRender125(){
 const pane=$('dossier125');pane.hidden=codexCategory124!=='character';if(pane.hidden)return;
 const p=profileData125();$('dossierName125').textContent=p.role+' · '+p.form;$('dossierGear125').textContent='Đang dùng: '+p.weapon+' · '+Talents98.state().spent+' bổ trợ đã mở';
 const stats=$('dossierStats125');stats.replaceChildren();for(const [label,value] of [['Tốc độ',fmt125(p.speed)],['Hao no/phút',fmt125(p.hunger)],['Thời gian thu thập','×'+fmt125(p.gather)],['Đòn thường',p.attack+' ST'],['Chiêu chiến đấu',p.strike+' ST']])stat125(stats,label,value);
 const skills=$('dossierSkills125');skills.replaceChildren();for(const a of p.skills){const row=el125('section',undefined,'dossierSkill125');row.append(el125('span',a.key,'dossierKey125'));const copy=el125('div');copy.append(el125('strong',a.name),el125('small',a.cost+' · Hồi '+fmt125(a.wait)+'s'),el125('p',a.detail));row.append(copy,el125('span',a.left?'Còn '+a.left+'s':'Hết hồi','dossierCooldown125'));skills.append(row)}
}
function treeInfo125(key){
 for(const branch of Talents98.branches){const i=branch.nodes.findIndex(n=>n[0]===key);if(i<0)continue;const [id,title,desc,art]=branch.nodes[i],state=Talents98.state(),owned=Talents98.has(id),prereq=i?branch.nodes[i-1]:null;
  const reason=owned?'Đã mở · Đang áp dụng':s.dead?'Hành trình đã kết thúc':storageBlocked||storageConflict||saveError?'Cần xử lý bản lưu trước':prereq&&!Talents98.has(prereq[0])?'Cần mở '+prereq[1]:state.available<1?'Chưa có điểm bổ trợ':'Có thể mở · 1 điểm';
  return {id,title,desc,art,branch:branch.name,owned,prereq:prereq?.[1]||null,can:!owned&&!s.dead&&!storageBlocked&&!storageConflict&&!saveError&&Talents98.can(id),reason};
 }return null;
}
function treeDetail125(){
 const n=treeInfo125(treeChoice125);if(!n)return;
 const pic=$('treeDetailIcon125');pic.replaceChildren(worldIcon99(n.art));$('treeDetailTitle125').textContent=n.title;$('treeDetailBranch125').textContent=n.branch;$('treeDetailEffect125').textContent=n.desc;
 $('treeDetailPrereq125').textContent=n.prereq?'Yêu cầu: '+n.prereq:'Không yêu cầu bổ trợ trước';$('treeDetailStatus125').textContent=n.reason;
 const btn=$('treeUnlock125');btn.disabled=!n.can;btn.textContent=n.owned?'Đã kích hoạt':'Mở bổ trợ · 1 điểm';
 for(const b of $('lobbyBranches98').querySelectorAll('button'))b.setAttribute('aria-pressed',String(b.dataset.talent===treeChoice125));
}
function treeSelect125(key){if(!treeInfo125(key))return;treeChoice125=key;$('lobbyTreeMsg98').textContent='';treeDetail125()}
function treeUnlock125(){
 const n=treeInfo125(treeChoice125);if(!n?.can||!lobbyOpen98||lobbyPage98!=='tree'||!paused)return;
 const ok=Talents98.unlock(n.id);lobbyTree98();$('lobbyTreeMsg98').textContent=ok?'Đã mở '+n.title+' và lưu thành công.':'Chưa mở được. Điểm đã được giữ lại; kiểm tra bản lưu.';
}
function treeRender125(){
 const a=Talents98.state();$('lobbyPointCount98').textContent=a.available+' điểm còn lại';$('lobbyTreeProgress98').textContent=journeyCount()+'/12 mốc · '+a.spent+'/'+a.earned+' điểm đã dùng';
 const list=$('lobbyBranches98');list.replaceChildren();
 for(const branch of Talents98.branches){const col=el125('section',undefined,'treeBranch98');col.dataset.tone=branch.tone;col.append(el125('h3',branch.name));branch.nodes.forEach(([key,title,desc,art],i)=>{
  if(i)col.append(el125('div','↓','treeLink125'));
  const n=treeInfo125(key),node=el125('button',undefined,'treeNode98');node.type='button';node.dataset.talent=key;node.dataset.state=n.owned?'owned':n.can?'available':'locked';node.setAttribute('aria-pressed',String(key===treeChoice125));
  const copy=el125('span');copy.append(el125('strong',title),el125('em',n.owned?'Đã mở':n.can?'Có thể mở':n.reason));node.append(worldIcon99(art),copy);node.onclick=()=>treeSelect125(key);col.append(node);
 });list.append(col)}
 const metrics=$('treeActive125');metrics.replaceChildren();const p=profile();
 for(const [label,v] of [['Tiêu hao no',fmt125(p.hunger*60)+'/phút'],['Thu thập','×'+fmt125(p.gather)],['Tốc độ',fmt125(p.speed)],['Hồi kỹ năng K',Talents98.cooldown()+'s'],['Nghỉ dã hành','+'+Talents98.restHP()+' máu']])stat125(metrics,label,v);
 treeDetail125();
}
function achievements125(){
 const j=journeyStatus(),caves=caveZones(s.cave),e=s.endgame;
 return [
  {name:'Khai phá',desc:'Hoàn thành 12 cột mốc hành trình.',value:j.count,max:12,art:'twig'},
  {name:'Người thám hiểm',desc:'Nhận di vật tại cả ba tầng hang.',value:caves.filter(z=>z.claimed).length,max:3,art:'relicshard'},
  {name:'Kho Cổ',desc:'Giải đủ ấn và nhận kho thưởng.',value:s.archive.claimed?1:0,max:1,art:'crystal'},
  {name:'Mạch Cổ',desc:'Kích hoạt mạch cổ và nhận thưởng.',value:s.circuit.claimed?1:0,max:1,art:'ingot'},
  {name:'Thủ Vệ Hắc Tinh',desc:'Đánh bại thủ vệ và nhận Tâm Hắc Tinh.',value:s.quest.state==='done'?1:0,max:1,art:'deepore'},
  {name:'Điện Vọng Âm',desc:'Ổn định ba ấn và nhận kho Vọng Âm.',value:s.echoHall.claimed?1:0,max:1,art:'echoLantern'},
  {name:'Khảo cổ',desc:'Khám phá đủ 16 dấu tích trên mặt đất.',value:s.ruins.length,max:16,art:'relicshard'},
  {name:'Hành trang mở rộng',desc:'Nâng cấp túi thêm 8 ô.',value:s.bagUpgrade100,max:1,art:'rope'},
  {name:'Bậc thầy sinh tồn',desc:'Vượt đủ bốn biến cố trong hai năm game.',value:e.years,max:2,art:'amber'},
  {name:'Bổ trợ hoàn thiện',desc:'Mở cả sáu bổ trợ.',value:Talents98.state().spent,max:6,art:'spear'}
 ];
}
function journalAchievement125(){
 const box=$('journeyList'),list=achievements125(),done=list.filter(x=>x.value>=x.max).length;
 box.replaceChildren(el125('p',done+'/'+list.length+' thành tựu hoàn thành · Ghi nhận theo bản lưu hiện tại.','journalIntro125'));
 const grid=el125('div',undefined,'achievementGrid125');for(const x of list){const card=el125('article',undefined,'achievement125');card.dataset.done=String(x.value>=x.max);const head=el125('div',undefined,'achievementHead125');head.append(worldIcon99(x.art),el125('strong',x.name));card.append(head,el125('p',x.desc));const track=el125('div',undefined,'journalProgress125'),bar=el125('span');bar.style.width=Math.max(0,Math.min(100,x.value/x.max*100))+'%';track.append(bar);track.setAttribute('role','progressbar');track.setAttribute('aria-label',x.name);track.setAttribute('aria-valuemin','0');track.setAttribute('aria-valuemax',String(x.max));track.setAttribute('aria-valuenow',String(Math.min(x.max,x.value)));card.append(track,el125('small',(x.value>=x.max?'Hoàn thành · ':'')+Math.min(x.value,x.max)+'/'+x.max));grid.append(card)}box.append(grid)
}
function baseReport125(){
 const a={buildings:0,damaged:0,wood:0,stone:0,slots:0,capacity:0,soon:0,expired:0,plots:0,planted:0,ready:0,pens:0,animals:0,pots:0,cooking:0,mealReady:0,byKind:{}};
 for(const b of s.buildings){if(!BUILD[b.k])continue;a.buildings++;a.byKind[b.k]=(a.byKind[b.k]||0)+1;
  if(b.hp<BUILD[b.k].hp){a.damaged++;const q=repairQuote23(b);a[q.material]+=q.units}
  if(storageKind(b.k)){const q=storageSummary23(b);a.slots+=b.store.length;a.capacity+=storageCap(b);a.soon+=q.soon;a.expired+=q.expired}
  if(b.k==='plot'){a.plots++;if(b.planted){a.planted++;if(b.growth>=100)a.ready++}}
  if(b.k==='pen'){a.pens++;a.animals+=b.animals.length}
  if(b.k==='pot'){a.pots++;if(b.cook102){if(b.cook102.ready<=s.t)a.mealReady++;else a.cooking++}}
 }return a;
}
function journalBase125(){
 const a=baseReport125(),box=$('journeyList');box.replaceChildren();
 const head=el125('section',undefined,'journey-chapter');head.append(el125('h3','Toàn bộ căn cứ trên mặt đất'),el125('small','Thống kê từ công trình đã lưu, không bao gồm công trình dưới hang. Chỉ thao tác sửa chữa, thu hoạch trong thế giới.'));const grid=el125('div',undefined,'baseStats125');
 for(const [label,val] of [['Công trình',a.buildings],['Cần sửa',a.damaged],['Vật liệu sửa',a.wood+' gỗ / '+a.stone+' đá'],['Kho',a.slots+'/'+a.capacity+' ô'],['Sắp / đã hỏng',a.soon+' / '+a.expired],['Luống đang trồng',a.planted+'/'+a.plots],['Luống chín',a.ready],['Thú trong chuồng',a.animals+' / '+a.pens+' chuồng'],['Bếp đang nấu',a.cooking+'/'+a.pots],['Bếp có món chín',a.mealReady]])stat125(grid,label,val);head.append(grid);box.append(head);
 const kinds=el125('section',undefined,'journey-chapter');kinds.append(el125('h3','Danh sách công trình'));const rows=el125('div',undefined,'baseKinds125');for(const [k,n] of Object.entries(a.byKind).sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0]))){const row=el125('div',undefined,'baseKind125');row.append(worldIcon99(k),el125('span',names[k]||k),el125('strong',n));rows.append(row)}if(!rows.childElementCount)rows.append(el125('p','Chưa xây công trình.'));kinds.append(rows);box.append(kinds);
 const local=el125('div');local.innerHTML=homesteadMarkup23();if(local.childElementCount)box.append(local);else box.append(el125('p','Chi tiết phòng và kho lân cận chỉ có trên mặt đất.','journalIntro125'));
}
function journalTabSet125(tab,focus=false){
 if(!['journey','achieve','chronicle','explore','base','ecology'].includes(tab))return;
 journalTab125=tab;$('journeyMessage').textContent='';journeyRender();if(focus)for(const b of $('journalTabs125').querySelectorAll('button'))if(b.dataset.journal===tab)b.focus();
 const p=$('menu').querySelector('.panel');if(p)p.scrollTop=0;
}
function journalRender125(){
 journeySync();const j=journeyStatus(),next=j.chapters.find(c=>c.complete&&!c.claimed);
 $('journeySummary').textContent=j.count+'/12 mốc · '+j.chapters.filter(c=>c.claimed).length+'/3 phần thưởng'+(next?' · Có phần thưởng chờ nhận':'');
 for(const b of $('journalTabs125').querySelectorAll('button'))b.setAttribute('aria-pressed',String(b.dataset.journal===journalTab125));
 const box=$('journeyList');
 if(journalTab125==='journey'){
  box.innerHTML=j.chapters.map((c,i)=>'<section class="journey-chapter journalChapter125"><h3>'+c.name+'</h3><div class="journalProgress125" role="progressbar" aria-label="Tiến độ chương" aria-valuemin="0" aria-valuemax="4" aria-valuenow="'+c.goals.filter(g=>g.done).length+'"><span style="width:'+c.goals.filter(g=>g.done).length*25+'%"></span></div>'+c.goals.map(g=>'<div class="journey-goal"><span class="journey-check '+(g.done?'done':'')+'">'+(g.done?'✓':'○')+'</span><div><strong>'+g.name+'</strong><small>'+g.hint+'</small></div></div>').join('')+'<div class="journey-reward">Thưởng: '+Object.entries(c.reward).map(([k,n])=>n+' '+names[k]).join(' · ')+'</div><button data-journey="'+i+'" '+(!c.complete||c.claimed||s.dead||storageConflict||storageBlocked?'disabled':'')+'>'+(c.claimed?'Đã nhận thưởng':c.complete?'Nhận thưởng':'Chưa hoàn thành')+'</button></section>').join('');
 }else if(journalTab125==='achieve')journalAchievement125();
 else if(journalTab125==='chronicle')box.innerHTML=endgameMarkup();
 else if(journalTab125==='explore'){const a=achievements125().filter(x=>['Người thám hiểm','Kho Cổ','Mạch Cổ','Thủ Vệ Hắc Tinh','Điện Vọng Âm','Khảo cổ'].includes(x.name));box.replaceChildren();const sec=el125('section',undefined,'journey-chapter');sec.append(el125('h3','Tiến trình khám phá'));for(const x of a){const row=el125('div',undefined,'baseKind125');row.append(worldIcon99(x.art),el125('span',x.name+' · '+x.desc),el125('strong',x.value+'/'+x.max));sec.append(row)}box.append(sec);const more=el125('div');more.innerHTML=echoMarkup24();box.append(more)}
 else if(journalTab125==='base')journalBase125();
 else {box.innerHTML=ecologyMarkup();if(lobbyOpen98)box.append(el125('p','Sảnh đang tạm dừng mô phỏng. Các hoạt động tức thời chỉ phản ánh thực thể đã được tải; số liệu quần thể lấy từ vùng đã khám phá.','journalIntro125'))}
 $('journeyBtn').textContent='Sổ hành trình · '+j.count+'/12';
}
function resetRoleUI125(){
 codexCategory124='recipes';codexPage124=0;codexQuery124='';codexFilter124='all';$('codexSearch124').value='';$('codexFilter124').value='all';
 for(const b of $('codexTabs124').querySelectorAll('button'))b.setAttribute('aria-pressed',String(b.dataset.category==='recipes'));
 treeChoice125='ration';journalTab125='journey';$('lobbyTreeMsg98').textContent='';
}
function detailInit125(){
 $('treeUnlock125').onclick=treeUnlock125;
 const tabs=$('journalTabs125').querySelectorAll('button'),keys=Array.from(tabs,b=>b.dataset.journal);
 for(const b of tabs){b.onclick=()=>journalTabSet125(b.dataset.journal);b.onkeydown=e=>{const i=keys.indexOf(b.dataset.journal);if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;e.preventDefault();journalTabSet125(keys[e.key==='Home'?0:e.key==='End'?keys.length-1:(i+(e.key==='ArrowLeft'?keys.length-1:1))%keys.length],true)}}
}
