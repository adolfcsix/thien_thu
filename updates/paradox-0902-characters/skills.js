// Bounded, simulation-clock-only character identity. Existing save slots and
// host wire protocol stay unchanged. Numeric values are provisional tuning.
const CHIP92=Object.freeze({
 base:{speed:112,hunger:.065,gather:.8,dmg:1,skill:'Đào kích',tone:'#ffc5a0',cost:6,resource:'san',wait:12,mult:1.45,wind:.34,talent:'Hồi sức',kind:'heal',talentCost:10},
 sun:{speed:118,hunger:.073,gather:.85,dmg:1.08,skill:'Noãn quang',tone:'#ffd47b',cost:7,resource:'san',wait:11,mult:1.48,wind:.32,talent:'Vỏ nắng',kind:'guard',talentCost:8},
 rain:{speed:106,hunger:.058,gather:.75,dmg:.96,skill:'Vũ lam',tone:'#9ddded',cost:6,resource:'san',wait:12,mult:1.40,wind:.32,talent:'Mưa hồi phục',kind:'heal',talentCost:11},
 storm:{speed:128,hunger:.088,gather:1,dmg:1.13,skill:'Lôi vũ',tone:'#d4c7ff',cost:9,resource:'food',wait:10,mult:1.50,wind:.19,talent:'Tốc hành',kind:'rush',talentCost:10},
 dusk:{speed:115,hunger:.064,gather:.9,dmg:1.05,skill:'Mộng đào',tone:'#edbce4',cost:6,resource:'san',wait:11,mult:1.42,wind:.25,talent:'Màn mộng',kind:'guard',talentCost:8},
 chaos:{speed:123,hunger:.091,gather:1.05,dmg:1.16,skill:'Bão lệch mùa',tone:'#f4ac98',cost:10,resource:'food',wait:13,mult:1.56,wind:.25,talent:'Cuồng phong',kind:'rush',talentCost:11}
});
const talent92=()=>CHIP_MODE?CHIP92[s.chipForm]:s.persona==='knowledge'?{talent:'Ấn hộ tri thức',kind:'guard',talentCost:8,tone:'#f5d88a'}:{talent:'Bước nguyệt',kind:'rush',talentCost:9,tone:'#c0a0f0'};
const activeSkill92=()=>CHIP_MODE?{...CHIP92[s.chipForm],name:CHIP92[s.chipForm].skill}:AdvancedCombat.skill[s.persona];
const talentResource92=()=>talent92().kind==='guard'?'san':'food';
const talentRemaining92=()=>Math.max(0,(s.talentUntil92||0)-s.t);
function combatDamage92(k,p,mode,counter,recovery){
 if(!CHIP_MODE)return AdvancedCombat.damage(k,p,mode,counter,recovery);
 const a=CHIP92[s.chipForm],base=AdvancedCombat.damage(k,p,'normal',counter,recovery);
 return Math.round(base*a.dmg*(mode==='skill'?a.mult:1))
}
function talentCast92(){
 if(paused||transition||job||placement||s.dead||combatBusy()||talentRemaining92()>0)return;
 const a=talent92(),resource=talentResource92();
 if(s[resource]<a.talentCost)return notice('Không đủ '+(resource==='san'?'tinh thần':'độ no')+'.');
 if(a.kind==='heal'&&s.hp>=100)return notice('Máu đã đầy.');
 s[resource]-=a.talentCost;s.talentUntil92=s.t+24;
 if(a.kind==='guard')s.talentGuard92=s.t+6;
 else if(a.kind==='rush')s.talentRush92=s.t+5;
 else s.hp=Math.min(100,s.hp+10);
 talentFx92={x:s.x,y:s.y,scene:sceneKey26(),start:s.t,end:s.t+.80,tone:a.tone,kind:a.kind};
 poseAction('skill',.48);notice(a.talent);hud();save();metrics.talentCasts92=(metrics.talentCasts92||0)+1;
}
let talentFx92=null;
function talentHUD92(){
 const a=talent92(),b=$('talent92'),left=Math.ceil(talentRemaining92()),r=talentResource92(),label=a.talent+' / K';
 setHudText(b,left?String(left)+'s':label);
 b.disabled=paused||!!transition||!!job||!!placement||s.dead||left>0||s[r]<a.talentCost||a.kind==='heal'&&s.hp>=100;
 b.setAttribute('aria-label',label+(left?' · '+left+' giây':''));
 b.title=label+' · '+a.talentCost+' '+(r==='san'?'tinh thần':'độ no')+' · '+(a.kind==='guard'?'giảm 35% sát thương vật lý, 6s':a.kind==='rush'?'tăng 22% tốc độ, 5s':'hồi 10 máu')+' · hồi chiêu 24s';
 b.dataset.pcCaption90=left?left+'s':a.talent+' · K';b.dataset.badge29=left?String(left):'';
}
function drawTalent92(cx,cy){
 const a=talentFx92;if(a&&(a.scene!==sceneKey26()||s.t>=a.end))talentFx92=null;
 if(!talentFx92||!CombatPresentation27.inView(a.x,a.y,cx,cy,W,H,90))return;
 const t=clamp((s.t-a.start)/.8,0,1),e=1-(1-t)**3;
 g.save();g.translate(a.x,a.y-9);g.strokeStyle=a.tone;g.fillStyle=a.tone;g.lineCap='round';
 for(let i=0;i<(renderQuality>24?8:4);i++){const q=i*Math.PI*2/8+t*.65,r=6+e*32;
  g.globalAlpha=(1-t)**2*.9;g.lineWidth=2;g.beginPath();g.moveTo(Math.cos(q)*r,Math.sin(q)*r*.58);g.quadraticCurveTo(Math.cos(q-.25)*(r+5),Math.sin(q-.25)*(r+5)*.58-5,Math.cos(q-.42)*(r+12),Math.sin(q-.42)*(r+12)*.58-9);g.stroke()}
 g.globalAlpha=(1-t)*.65;g.lineWidth=2.5;g.beginPath();g.ellipse(0,5,9+e*29,4+e*10,0,0,Math.PI*2);g.stroke();g.restore();metrics.talentFxFrames92=(metrics.talentFxFrames92||0)+1;
}

// Distinct, short-lived elemental accents, with a hard primitive cap.
// Use progress from the existing simulation, not independent timers.
function formAccents92(f,t,x,y,angle){
 if(!CHIP_MODE||t>=1)return;
 const form=s.chipForm,e=1-(1-t)**3,col=CHIP92[form].tone,n=renderQuality>24?6:3;
 g.save();g.translate(x,y);g.rotate(angle);g.strokeStyle=col;g.fillStyle=col;g.lineCap='round';
 for(let i=0;i<n;i++){const q=i*2.399+e*.8,r=8+e*26+i*2,px=Math.cos(q)*r,py=Math.sin(q)*r*.65;
  g.globalAlpha=(1-t)**2*(.88-i*.045);g.lineWidth=1.5;
  g.beginPath();
  if(form==='rain'){g.moveTo(px-1,py-9*t);g.quadraticCurveTo(px-5,py+2,px,py+5);g.quadraticCurveTo(px+5,py+2,px-1,py-9*t);g.fill()}
  else if(form==='storm'){g.moveTo(px-7,py+3);g.lineTo(px-2,py-4);g.lineTo(px+1,py+1);g.lineTo(px+8,py-7);g.stroke()}
  else if(form==='dusk'||form==='chaos'){g.moveTo(px,py);g.quadraticCurveTo(px-8,py-6,px-1,py-8);g.quadraticCurveTo(px+8,py-4,px,py);g.fill()}
  else if(form==='sun'){g.moveTo(px-4*Math.cos(q),py-4*Math.sin(q));g.lineTo(px+5*Math.cos(q),py+5*Math.sin(q));g.stroke()}
  else {g.ellipse(px,py,2.4*(1-t)+.7,1.7, q,0,Math.PI*2);g.fill()}
 }
 g.restore();
}

// Original illustrated skill glyphs. Built once, reused across mobile and PC.
const SkillArt94=(()=>{
 const art={
  base:'<path d="M32 20C16 6 5 24 12 42S30 58 32 55C48 59 62 42 53 26 47 14 39 16 32 20Z" fill="#f1a083"/><path d="M32 21Q28 8 43 8Q43 18 32 21Z" fill="#94c691"/>',
  sun:'<circle cx="32" cy="32" r="14" fill="#efbe63"/><path d="M32 3V12M32 52v9M3 32h9M52 32h9M11 11l7 7M46 46l7 7M11 53l7-7M46 18l7-7" stroke="#ffe2a0" stroke-width="5"/>',
  rain:'<path d="M32 5Q8 32 14 46Q23 65 40 54Q56 45 50 30Z" fill="#95cce3"/><path d="M23 32Q18 43 28 48" stroke="#e4f8ff" stroke-width="4" fill="none"/>',
  storm:'<path d="M36 4 13 34H30L25 60 54 26H35Z" fill="#d3baff" stroke="#fcf1ff" stroke-width="2"/>',
  dusk:'<path d="M45 7A26 26 0 1 0 56 43 22 22 0 0 1 45 7Z" fill="#ddafe6"/><path d="M48 13v17M40 21h16" stroke="#ffedff" stroke-width="3"/>',
  chaos:'<path d="M13 41Q6 10 36 13Q58 15 50 37Q42 54 25 46Q12 37 30 26Q42 20 43 34" fill="none" stroke="#f3ae94" stroke-width="8"/><path d="M10 49l12 7 8-6" fill="none" stroke="#ffe4af" stroke-width="3"/>',
  guard:'<path d="M32 6 53 15v20Q48 54 32 59 16 54 11 35V15Z" fill="#9eaf84"/><path d="M32 17v30M20 32h24" stroke="#f4e3b1" stroke-width="5"/>',
  heal:'<path d="M32 56C22 47 5 38 9 23Q14 7 27 15L32 22 37 15Q50 7 55 23C59 38 42 47 32 56Z" fill="#dc9c95"/><path d="M32 27v16M24 35h16" stroke="#fff0c0" stroke-width="4"/>',
  rush:'<path d="M12 43 34 10 48 11 38 34H54L31 59 30 42Z" fill="#c1d3a0"/><path d="M6 18h14M3 29h13M9 51h10" stroke="#f5e2aa" stroke-width="3"/>'
 };
 const urls={};for(const [k,v] of Object.entries(art))urls[k]='url("data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" stroke-linecap="round" stroke-linejoin="round" stroke="#51483c" stroke-width="2">'+v+'</svg>')+'")';
 return urls;
})();
function skillArt94(el,key){if(el.dataset.art94===key)return;el.dataset.art94=key;el.style.setProperty('--control-icon29',SkillArt94[key]);el.style.setProperty('--pcArt90',SkillArt94[key])}
function survivalPolish94(){
 if(CHIP_MODE)skillArt94($('combatSkill88'),s.chipForm);
 skillArt94($('talent92'),talent92().kind);
 const alerts=[];
 const risk=(id,value,critical,warning,msg)=>{const el=$(id),box=el.closest('.stat')||el,level=value<=critical?'danger':value<=warning?'warn':'';if(box.dataset.risk94!==level)box.dataset.risk94=level;if(level)alerts.push({level,msg})};
 risk('hp',s.hp,25,45,'Máu thấp · dùng thuốc đắp hoặc món có hồi máu.');
 risk('food',s.food,15,30,'Đói · chọn thức ăn rồi Ăn.');
 risk('san',s.san,20,40,'Tinh thần thấp · nghỉ ngơi hoặc dùng món hồi tinh thần.');
 const day=$('hudPhase90'),ph=phase();if(day){const level=ph==='night'&&!lit()?'danger':ph==='dusk'?'warn':'';if(day.dataset.risk94!==level)day.dataset.risk94=level;if(level)alerts.push({level,msg:level==='danger'?'Đang tối · thắp đuốc hoặc đến gần nguồn sáng.':'Sắp tối · chuẩn bị đuốc hoặc lửa trại.'})}
 if(s.bodyTemp<8||s.bodyTemp>40)alerts.push({level:'danger',msg:s.bodyTemp<8?'Thân nhiệt thấp · đến gần lửa hoặc mặc đồ giữ ấm.':'Thân nhiệt cao · tìm bóng mát hoặc dùng nước.'});
 const world=$('worldInfo90');if(world){let el=$('survivalAlert94');if(!el){el=document.createElement('div');el.id='survivalAlert94';el.className='small';world.append(el)}const txt=alerts.sort((a,b)=>(a.level==='danger'?-1:0)-(b.level==='danger'?-1:0)).slice(0,3).map(a=>a.msg).join(' · ');el.hidden=!txt;if(el.textContent!==txt)el.textContent=txt}
}
function guideSkillDetails94(root){
 const card=document.createElement('section');card.className='guide-card91';card.id='liveSkills94';card.append(guideText91('h3','Kỹ năng hiện tại · '+profile().name));
 const a=activeSkill92(),k=talent92(),d=AdvancedCombat.dodge[s.persona],p=profile(),resource=r=>r==='san'?'tinh thần':'độ no';
 const cost=Number.isFinite(a.cost)?a.cost+' '+resource(a.resource)+' · ':'';
 const effect=k.kind==='guard'?'Giảm 35% sát thương vật lý trong 6 giây':k.kind==='rush'?'Tăng 22% tốc độ trong 5 giây':'Hồi 10 máu';
 const rows=[['combatSkill88',a.name+' · Z',cost+(Number.isFinite(a.wait)?'Hồi chiêu '+a.wait+' giây · ':'')+'Đòn chiến đấu, cần hướng về mục tiêu và đủ chỉ số.'],['talent92',k.talent+' · K',k.talentCost+' '+resource(talentResource92())+' · Hồi chiêu 24 giây. '+effect+'.'],['dodge88','Né · Shift',d.cost+' độ no · Hồi chiêu '+d.wait+' giây. Né theo hướng di chuyển.'],['skill',p.skill+' · V',(s.persona==='knowledge'?p.cost+' tinh thần · Khảo sát tài nguyên gần nhân vật.':'1 quả mọng · Đánh lạc hướng sinh vật thù địch trong 5 giây.')+' Hồi chiêu '+p.wait+' giây.']];
 for(const [id,title,body] of rows){const row=document.createElement('div');row.className='skillrow94';const image=document.createElement('i');image.style.backgroundImage=getComputedStyle($(id),'::before').backgroundImage;const text=document.createElement('div');text.append(guideText91('strong',title),guideText91('p',body));row.append(image,text);card.append(row)}
 root.append(card)
}
