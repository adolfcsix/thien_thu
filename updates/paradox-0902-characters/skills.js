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
