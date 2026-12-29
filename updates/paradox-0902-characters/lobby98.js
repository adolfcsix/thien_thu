// Survival expedition hall. All UI is event driven; no separate simulation.
const Talents98=(()=>{
 const branches=[
  {name:'Sinh tồn',tone:'sage',nodes:[['ration','Tiết chế','Giảm 6% mức tiêu hao độ no cơ bản.','berry'],['rest','Dưỡng sức','Tấm nghỉ dã hành hồi thêm 3 máu.','travelMat']]},
  {name:'Chiến đấu',tone:'ember',nodes:[['strike','Kỹ thuật chiến đấu','Tăng 5% sát thương đòn đánh và chiêu Z.','spear'],['focus','Tập trung','Kỹ năng K hồi chiêu trong 21 giây thay vì 24.','salve']]},
  {name:'Dã hành',tone:'gold',nodes:[['harvest','Thạo nghề','Giảm 8% thời gian thu thập.','axe'],['stride','Bước chân bền bỉ','Tăng 5% tốc độ di chuyển cơ bản.','trailCloak']]}
 ];
 const nodes=branches.flatMap(b=>b.nodes),points=v=>{let n=0,bits=v.journey?.done||0;for(let i=0;i<12;i++)if(bits&(1<<i))n++;return Math.floor(n/2)};
 function valid(v){const a=v.talents98;if(a===undefined)return true;if(!Array.isArray(a)||a.length>points(v)||new Set(a).size!==a.length||a.some(k=>!nodes.some(n=>n[0]===k)))return false;return branches.every(b=>!a.includes(b.nodes[1][0])||a.includes(b.nodes[0][0]))}
 const has=k=>s.talents98.includes(k);
 function state(){return {earned:points(s),spent:s.talents98.length,available:points(s)-s.talents98.length,unlocked:[...s.talents98]}}
 function can(k){const b=branches.find(b=>b.nodes.some(n=>n[0]===k));return !!b&&!has(k)&&state().available>0&&(b.nodes[0][0]===k||has(b.nodes[0][0]))}
 function unlock(k){if(!lobbyOpen98||!paused||s.dead||!can(k))return false;const old=s.talents98;s.talents98=[...old,k];if(!save()){s.talents98=old;return false}return true}
 return {branches,valid,has,state,can,unlock,profile:p=>!s.talents98.length?p:({...p,hunger:p.hunger*(has('ration')?.94:1),gather:p.gather*(has('harvest')?.92:1),speed:p.speed*(has('stride')?1.05:1)}),damage:n=>Math.round(n*(has('strike')?1.05:1)),cooldown:()=>has('focus')?21:24,restHP:()=>Field96.hp+(has('rest')?3:0)};
})();
const lobbyRequested98=EMBEDDED||new URL(location.href).searchParams.get('lobby')==='1'||false/*STANDALONE98*/;
let lobbyOpen98=lobbyRequested98,entered98=!lobbyRequested98,lobbyPage98='home';
function lobbySet98(page='home'){
 lobbyPage98=page;const tree=page==='tree';$('lobbyHome98').hidden=tree;$('lobbyTree98').hidden=!tree;$('lobbyHomeTab98').setAttribute('aria-pressed',String(!tree));$('lobbyTreeTab98').setAttribute('aria-pressed',String(tree));
 if(tree)lobbyTree98();else lobbySummary98();
}
function lobbySummary98(){
 const a=Talents98.state();$('lobbyDay98').textContent='Ngày '+(Math.floor(s.t/DAY)+1);$('lobbyJourney98').textContent=journeyCount()+'/12 mốc';$('lobbyPoints98').textContent=a.available+' điểm chưa dùng';
 $('lobbyCurrent98').textContent=CHIP_MODE?'Chip':'Tút';$('lobbyPlay98').textContent=s.dead?'Quản lý thế giới':lastGood?'Tiếp tục thế giới':'Bắt đầu hành trình';
 $('lobbyStatus98').textContent=s.dead?'Thế giới đã kết thúc — quản lý để tạo mới hoặc nhập bản sao.':storageBlocked||storageConflict||saveError?storageStatus:lastGood?'Thế giới được lưu trên thiết bị này.':'Chưa có bản lưu. Hành trình sẽ bắt đầu khi bạn chọn chơi.';
 for(const b of $('lobbyCharacters98').querySelectorAll('button')){const active=b.dataset.character===(CHIP_MODE?'chip':'tut');b.setAttribute('aria-pressed',String(active));b.querySelector('small').textContent=active?'Đang chọn':'Chọn nhân vật'}
}
function lobbyTree98(){
 const a=Talents98.state();$('lobbyPointCount98').textContent=a.available+' / '+a.earned+' điểm';$('lobbyTreeProgress98').textContent=journeyCount()+'/12 mốc · Mỗi 2 mốc nhận 1 điểm';
 const list=$('lobbyBranches98');list.replaceChildren();
 for(const b of Talents98.branches){const col=document.createElement('section');col.className='treeBranch98';col.dataset.tone=b.tone;const head=document.createElement('h3');head.textContent=b.name;col.append(head);
  for(let i=0;i<b.nodes.length;i++){const [k,title,desc,art]=b.nodes[i];const acquired=Talents98.has(k),can=Talents98.can(k)&&!s.dead;const btn=document.createElement('button');btn.type='button';btn.className='treeNode98';btn.dataset.talent=k;btn.dataset.state=acquired?'owned':can?'available':'locked';btn.disabled=!can;
   const pic=document.createElement('i');pic.innerHTML=icon(art);pic.setAttribute('aria-hidden','true');const copy=document.createElement('span'),name=document.createElement('strong'),effect=document.createElement('small'),status=document.createElement('em');name.textContent=title;effect.textContent=desc;status.textContent=acquired?'Đã mở':can?'Mở · 1 điểm':i&&!Talents98.has(b.nodes[0][0])?'Cần ô phía trên':s.dead?'Thế giới đã kết thúc':'Cần 1 điểm';copy.append(name,effect,status);btn.append(pic,copy);
   btn.onclick=()=>{if(!confirm('Mở '+title+' với 1 điểm? Lựa chọn được lưu cho thế giới này.'))return;const ok=Talents98.unlock(k);lobbyTree98();$('lobbyTreeMsg98').textContent=ok?'Đã mở '+title+'.':'Không thể mở. Kiểm tra bản lưu hoặc số điểm.';};col.append(btn);
  }list.append(col)
 }
}
function lobbyShow98(){lobbyOpen98=true;paused=true;stop();$('resume').textContent='Về sảnh Survival';$('menu').hidden=true;$('lobby98').hidden=false;document.documentElement.dataset.lobby98='true';journeySync();lobbySet98();releaseBackground8910()}
function lobbyPanel98(kind){$('lobby98').hidden=true;$('menu').hidden=false;$('mainMenu').hidden=false;$('guidePanel91').hidden=true;journeyOpen(false);$('resume').textContent='Về sảnh Survival';storageHUD();if(kind==='guide')guideOpen91(true);if(kind==='journey')journeyOpen(true)}
function lobbyStart98(){if(s.dead){lobbyPanel98('settings');return}lobbyOpen98=false;entered98=true;paused=false;$('lobby98').hidden=true;$('menu').hidden=true;$('resume').textContent='Tiếp tục';delete document.documentElement.dataset.lobby98;resize();hud();storageHUD();draw();start()}
function lobbySwitch98(id){if(id===(CHIP_MODE?'chip':'tut')||leavingMode)return;if(entered98&&!save(false)){ $('lobbyStatus98').textContent=storageStatus;return}leavingMode=true;stop();WorldSound.release();if(EMBEDDED){notifyParent('paradox:survival:roster',{character:id});return}const u=new URL(location.href);u.searchParams.set('lobby','1');if(id==='chip')u.searchParams.set('character','chip');else u.searchParams.delete('character');location.assign(u.href)}
function lobbyInit98(){
 $('lobbyHomeTab98').onclick=()=>lobbySet98('home');$('lobbyTreeTab98').onclick=()=>lobbySet98('tree');$('lobbyPlay98').onclick=lobbyStart98;$('lobbyGuide98').onclick=()=>lobbyPanel98('guide');$('lobbyJourneyBtn98').onclick=()=>lobbyPanel98('journey');$('lobbySettings98').onclick=()=>lobbyPanel98('settings');
 $('lobbyExit98').hidden=!EMBEDDED;$('lobbyExit98').onclick=()=>{if(entered98&&!save(false)){lobbyPanel98('settings');return}leavingMode=true;stop();WorldSound.release();notifyParent('paradox:survival:exit-saved')};
 for(const b of $('lobbyCharacters98').querySelectorAll('button'))b.onclick=()=>lobbySwitch98(b.dataset.character);
 $('lobbyBack98').onclick=()=>{if(!lobbyOpen98&&!save(false)){notice(storageStatus);return}lobbyShow98()};
 if(lobbyRequested98)lobbyShow98();
}
