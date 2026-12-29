// Travel kit integrates the existing simulation, inventory, climate, rest,
// and save systems. Transient art never enters the player's saved world.
const Field96=Object.freeze({mat:'travelMat',cloak:'trailCloak',duration:8,food:10,hp:8,san:12,cooldown:90});
function fieldDanger96(){return s.boss.encounter?.state==='fight'||activeWild.some(a=>a.m.hp>0&&a.m.angry&&((a.m.x-s.x)**2+(a.m.y-s.y)**2)<10000)}
function fieldBlock96(){
 if(underground())return 'Chỉ nghỉ dã ngoại trên mặt đất.';
 if(!lit()&&phase()==='night')return 'Cần đuốc hoặc lửa trại vào ban đêm.';
 if(climate().weather!=='clear'&&!sheltered)return 'Cần mái che khi có mưa hoặc tuyết.';
 if(s.bodyTemp<8||s.bodyTemp>40)return 'Ổn định thân nhiệt trước khi nghỉ.';
 if(fieldDanger96())return 'Có sinh vật nguy hiểm gần đây.';
 return '';
}
function beginFieldRest96(){
 if(paused||transition||job||placement||s.dead||combatBusy()||!has(Field96.mat))return;
 if(resting)return notice('Đang nghỉ ngơi.');
 if(s.t<s.restUntil)return notice('Nghỉ lại sau '+Math.ceil(s.restUntil-s.t)+' giây.');
 if(s.food<20)return notice('Cần ít nhất 20 độ no để nghỉ.');
 const blocked=fieldBlock96();if(blocked)return notice(blocked);
 if(s.hp>=100&&s.san>=100)return notice('Máu và tinh thần đã đầy.');
 const old={n:s.inv[Field96.mat],food:s.food,until:s.restUntil,selected};
 s.inv[Field96.mat]--;s.food-=Field96.food;s.restUntil=s.t+Field96.cooldown;
 if(!save()){s.inv[Field96.mat]=old.n;s.food=old.food;s.restUntil=old.until;selected=old.selected;hud();return notice('Chưa nghỉ: không thể lưu.')}
 clear();resting={field:true,x:s.x,y:s.y,hp:s.hp,start:s.t,end:s.t+Field96.duration};
 metrics.fieldRestStarted96=(metrics.fieldRestStarted96||0)+1;
 notice('Nghỉ dã ngoại 8 giây · di chuyển để hủy.');hud();
}
function fieldRestTick96(){
 const r=resting;if(!r?.field)return false;
 if(s.dead||transition||job||placement||combat88.pending||Math.hypot(s.x-r.x,s.y-r.y)>3||s.hp<r.hp-.05||fieldBlock96()){
  resting=null;metrics.fieldRestInterrupted96=(metrics.fieldRestInterrupted96||0)+1;notice('Nghỉ dã ngoại bị gián đoạn.');return true;
 }
 if(s.t>=r.end){
  resting=null;const hp=s.hp,san=s.san;
  s.hp=Math.min(100,s.hp+Field96.hp);s.san=Math.min(100,s.san+Field96.san);
  if(!save()){s.hp=hp;s.san=san;notice('Chưa ghi nhận hồi phục: không thể lưu.')}
  else{metrics.fieldRestComplete96=(metrics.fieldRestComplete96||0)+1;notice('Nghỉ xong · +8 máu, +12 tinh thần.')}
  hud();
 }
 return true;
}
function drawFieldMat96(){
 if(!resting?.field)return;
 const r=resting,x=r.x,y=r.y;g.save();g.translate(x,y+2);
 g.fillStyle='#252b2360';g.beginPath();g.ellipse(0,3,23,9,0,0,Math.PI*2);g.fill();
 g.fillStyle='#938358';g.strokeStyle='#3d4530';g.lineWidth=1.2;
 g.beginPath();g.moveTo(-20,-8);g.lineTo(13,-13);g.lineTo(23,5);g.lineTo(-13,12);g.closePath();g.fill();g.stroke();
 g.strokeStyle='#c4b37d';g.lineWidth=1;g.beginPath();for(let i=0;i<5;i++){g.moveTo(-17+i*6,-7-i*.8);g.lineTo(-10+i*6,10-i*.8)}g.stroke();
 g.fillStyle='#465b40';g.fillRect(-20,-9,7,19);
 g.fillStyle='#212e24';g.fillRect(-17,16,34,4);g.fillStyle='#d5bd78';g.fillRect(-17,16,34*clamp((s.t-r.start)/Field96.duration,0,1),4);g.restore();
}
// A strictly bounded, render-only trail. No collision, AI, new timers,
// save fields, or persistent effects. Fresh trails end when entering caves.
const Trail96=(()=>{const ring=Array.from({length:12},()=>({x:0,y:0,t:-1,kind:0,angle:0}));let pos=0,count=0,x=NaN,y=NaN,kind=-1,foot=1;
 function clear(){pos=count=0;x=y=NaN;kind=-1;foot=1}
 function step(){if(underground()){if(count||Number.isFinite(x))clear();return}if(!Number.isFinite(x)){x=s.x;y=s.y;return}const dx=s.x-x,dy=s.y-y,d2=dx*dx+dy*dy;if(d2>110*110){clear();return}if(d2<14*14)return;const c=climate(),next=c.idx===1?1:c.weather==='rain'||s.wet>35?2:c.idx===3?3:0;const angle=Math.atan2(dy,dx);x=s.x;y=s.y;if(next!==kind){count=pos=0;kind=next}if(!next||sheltered)return;const a=ring[pos];a.x=x-Math.sin(angle)*foot*4;a.y=y+Math.cos(angle)*foot*3;a.t=s.t;a.kind=next;a.angle=angle;foot=-foot;pos=(pos+1)%ring.length;count=Math.min(ring.length,count+1);metrics.travelMarks96=(metrics.travelMarks96||0)+1}
 function draw(){if(!count)return;g.save();const max=renderQuality<=24?6:12;for(let i=0;i<Math.min(count,max);i++){const a=ring[(pos-1-i+ring.length)%ring.length],age=s.t-a.t,life=a.kind===1?7:a.kind===2?3:1.2;if(age<0||age>=life)continue;const fade=1-age/life;g.globalAlpha=fade*(a.kind===1?.65:a.kind===2?.48:.22);g.fillStyle=a.kind===1?'#6b8790':a.kind===2?'#3e5143':'#d9bd78';g.beginPath();g.ellipse(a.x,a.y,a.kind===3?4+age*3:4,a.kind===3?2+age:2,a.angle,0,Math.PI*2);g.fill()}g.restore()}
 function status(){return {resident:count,kind,cap:ring.length}}
 return {step,draw,clear,status};
})();
function travelStatus96(){return {resting:!!resting?.field,remaining:resting?.field?Math.max(0,resting.end-s.t):0,blocked:fieldBlock96(),trail:Trail96.status(),cloak:{warm:GEAR.trailCloak.warm,dry:GEAR.trailCloak.dry},recipeCount:Object.keys(recipes).length}}
