"""PARADOX S0.90.33 — deterministic illness, treatment and survival condition telemetry."""
from pathlib import Path
import sys,hashlib
p=Path(sys.argv[1])/'survival.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='9ff02a5d5ec0c06c1fb86cf4d7f64f4a633ee63f94706de156a810e2c1fda242'
s=p.read_text(encoding='utf-8')
def one(a,b):
 global s
 assert s.count(a)==1,(a[:150],s.count(a))
 s=s.replace(a,b)
s=s.replace('S0.90.32','S0.90.33')
# Keep the existing schema-1 wire values; optional bounded condition record, absent when healthy.
one('const Meal132=(()=>{','''// S0.90.33 — fictional survival illness; deterministic, no timers outside simulation.
const Condition133=(()=>{
 const EMPTY=Object.freeze({load:0,riskUntil:0,level:0,until:0});
 const RAW=Object.freeze({berry:34,crop:34,herb:40,mushroom:100,earthtruffle:100,meat:100});
 const TEA=Object.freeze({herbtonic:35,flowertea:45,moonInfusion:42,sageDewTea:48,bloomElixir:60});
 const MAX_ILL=180,RISK_TIME=120;
 const data=v=>v.gut133||EMPTY;
 const level=v=>data(v).until>v.t?data(v).level:0;
 const left=v=>level(v)?Math.max(0,data(v).until-v.t):0;
 const risk=v=>data(v).riskUntil>v.t?data(v).load:0;
 const needsCare=v=>level(v)>0||risk(v)>0;
 const rawDose=(k,q=1)=>q>0&&Object.hasOwn(RAW,k)?RAW[k]+(q<=.6?40:q<=.8?20:0):0;
 const treatment=(k,q=1)=>q>0&&Object.hasOwn(TEA,k)?Math.round(TEA[k]*q):0;
 function valid(v){
  if(v.gut133===undefined)return true;
  const g=v.gut133;return !!g&&typeof g==='object'&&!Array.isArray(g)&&Object.keys(g).length===4&&Number.isFinite(v.t)&&
   Number.isInteger(g.load)&&g.load>=0&&g.load<100&&Number.isInteger(g.level)&&g.level>=0&&g.level<=2&&
   Number.isFinite(g.until)&&g.until>=0&&g.until<=v.t+MAX_ILL+.001&&Number.isFinite(g.riskUntil)&&g.riskUntil>=0&&g.riskUntil<=v.t+RISK_TIME+.001&&
   (g.level===0?g.until===0:g.until>0)&&(g.load===0?g.riskUntil===0:g.riskUntil>0);
 }
 function set(v,load,ru,l,until){
  if(!load&&!l){delete v.gut133;return}
  v.gut133={load,riskUntil:load?ru:0,level:l,until:l?until:0};
 }
 function normalize(v){
  if(!v.gut133)return;
  set(v,risk(v),data(v).riskUntil,level(v),data(v).until);
 }
 function relieve(v,seconds,exposure){
  if(!needsCare(v))return false;
  const r=Math.max(0,risk(v)-exposure),u=Math.max(0,data(v).until-seconds);
  const l=level(v)&&u>v.t?level(v):0;
  set(v,r,data(v).riskUntil,l,u);
  return true;
 }
 function afterMeal(v,k,q){
  const n=rawDose(k,q),tea=treatment(k,q);
  if(n){
   const sum=risk(v)+n,l=level(v);
   if(sum<100){set(v,sum,v.t+RISK_TIME,l,data(v).until);return 'Thức ăn sống · nguy cơ '+sum+'/100.'}
   // Successive risky meals intensify existing illness; bad raw meat/fungi hasten severe illness.
   const next=l||q<=.6?2:1,duration=next===2?90:55;
   const end=Math.min(v.t+MAX_ILL,Math.max(v.t,data(v).until)+duration);
   set(v,0,0,next,end);
   return next===2?'Bệnh đường ruột nặng · cần đồ nấu, nước và nghỉ.':'Bệnh đường ruột nhẹ · hãy nấu chín thức ăn.';
  }
  if(tea&&relieve(v,tea,Math.min(70,tea+18)))return needsCare(v)?'Dược thực giúp giảm thời gian bệnh và nguy cơ.':'Tình trạng tiêu hóa đã ổn định.';
  return '';
 }
 function autoAllowed(v,k,q){const n=rawDose(k,q);return q>0&&(!n||!level(v)&&risk(v)+n<100)}
 function careValue(v,k,q){const tea=treatment(k,q);return tea&&needsCare(v)?Math.min(.75,(left(v)>0?Math.min(tea,left(v))/Math.max(20,left(v))*.65:0)+Math.min(risk(v),tea+18)/100*.15):0}
 function effect(k,q=1){
  if(!(q>0))return 'Đã hỏng · không ăn được';
  if(rawDose(k,q))return rawDose(k,q)>=100?'Sống · gây bệnh':'Sống · nguy cơ +'+rawDose(k,q);
  if(treatment(k,q))return 'Dược thực · giảm tối đa '+treatment(k,q)+'s bệnh';
  return 'Đã chế biến · không gây bệnh';
 }
 // Called once per existing simulation step. Use exact overlap at expiry; zero work when healthy.
 function tick(v,dt,protectedRest=false){
  const g=v.gut133;if(!g)return false;
  const duration=g.level?Math.max(0,Math.min(dt,g.until-(v.t-dt))):0;
  if(duration>0){
   v.food=Math.max(0,v.food-duration*(g.level===2?.18:.09));
   v.san=Math.max(0,v.san-duration*(g.level===2?.12:.05));
   if(g.level===2&&!protectedRest)v.hp=Math.max(0,v.hp-duration*.12);
  }
  const recovered=g.level>0&&g.until<=v.t;
  if(recovered||g.load&&g.riskUntil<=v.t)normalize(v);
  return recovered;
 }
 function walkFactor(v){
  const hungry=Vitals131.pct(v,'food')<=15?.90:1;
  return hungry*(level(v)===2?.92:1);
 }
 function view(v){
  const sick=level(v),remaining=Math.ceil(left(v)),r=risk(v),fatigue=Vitals131.pct(v,'food')<=15,wet=v.wet>65,temperature=v.bodyTemp<8?'Lạnh nguy cấp':v.bodyTemp>40?'Quá nóng':'';
  let brief='',severity='',details=[];
  if(sick){brief=(sick===2?'Bệnh nặng':'Bệnh nhẹ')+' · '+Math.ceil(remaining/5)*5+'s';severity=sick===2?'danger':'warn';details.push('Bệnh đường ruột '+(sick===2?'nặng: hao thêm no, tinh thần và máu khi không nghỉ.':'nhẹ: hao thêm no và tinh thần.')+' Còn '+Math.ceil(remaining/5)*5+'s. Dùng dược thực hoặc nghỉ an toàn.')}
  if(r){if(!brief){brief='Nguy cơ '+r+'/100';severity='warn'}details.push('Thực phẩm sống: nguy cơ '+r+'/100; nấu chín, tránh ăn sống liên tiếp.')}
  if(fatigue){if(!brief){brief='Kiệt sức';severity='warn'}details.push('Đói kiệt sức: đi bộ chậm 10%, không ảnh hưởng né tránh.')}
  if(temperature){if(!brief){brief=temperature;severity='danger'}details.push(temperature+' · đang mất máu do thân nhiệt.')}
  if(wet){if(!brief){brief='Ướt sũng';severity='warn'}details.push('Ướt sũng: mất tinh thần; tìm mái che hoặc lửa.')}
  return {sick,remaining,risk:r,fatigue,wet,temperature,brief,severity,detail:details.join(' '),walkFactor:walkFactor(v)};
 }
 return Object.freeze({valid,normalize,level,left,risk,needsCare,rawDose,treatment,relieve,afterMeal,autoAllowed,careValue,effect,tick,walkFactor,view});
})();
const Meal132=(()=>{''')
# Refine quick-eat: never auto-trigger illness; treat even if other stats are full.
one(" // Auto-eat prefers a safe useful portion, avoids waste and uses oldest on ties.",""" function canEat(v,k,extraSan=0){
  const exp=oldest(v,k),q=quality(v.t,exp,FOOD[k]);
  return q>0&&(useful(v,stats(v,k,exp),extraSan)||Condition133.treatment(k,q)>0&&Condition133.needsCare(v));
 }
 // Auto-eat avoids illness and waste; modest clean produce can be used before risk accumulates.""")
one("if(!(v.inv[k]>0))continue;const exp=oldest(v,k),a=stats(v,k,exp);\n   if(a.some(n=>n<0)||!useful(v,a))continue;\n   let score=0;","if(!(v.inv[k]>0))continue;const exp=oldest(v,k),q=quality(v.t,exp,FOOD[k]),a=stats(v,k,exp);\n   if(a.some(n=>n<0)||!Condition133.autoAllowed(v,k,q)||!canEat(v,k))continue;\n   let score=Condition133.careValue(v,k,q)-Condition133.rawDose(k,q)*.0005;")
one("return Object.freeze({oldest,quality,label,stats,useful,choose});","return Object.freeze({oldest,quality,label,stats,useful,canEat,choose});")
one("function valid(v){return v&&(v.bagUpgrade100","function valid(v){return v&&Condition133.valid(v)&&(v.bagUpgrade100")
one("function migrate(v){v.research27","function migrate(v){Condition133.normalize(v);v.research27")
one("if(!Meal132.useful(s,Meal132.stats(s,k)))return notice('Chưa cần món này.');","if(!Meal132.canEat(s,k))return notice('Chưa cần món này.');")
one("function eatNow105(k){spoil();const stats=Meal132.stats(s,k);if(!FOOD_STATS[k]||!has(k)||!Meal132.useful(s,stats))return false;consume(k);s.food=clamp(s.food+stats[0],0,Vitals131.cap(s,'food'));s.hp=clamp(s.hp+stats[1],0,Vitals131.cap(s,'hp'));s.san=clamp(s.san+stats[2],0,Vitals131.cap(s,'san'));return true}","""function eatNow105(k){
 spoil();if(!FOOD_STATS[k]||!has(k)||!Meal132.canEat(s,k))return false;
 const exp=Meal132.oldest(s,k),q=Meal132.quality(s.t,exp,FOOD[k]),stats=Meal132.stats(s,k,exp);
 const apply=()=>{consume(k);s.food=clamp(s.food+stats[0],0,Vitals131.cap(s,'food'));s.hp=clamp(s.hp+stats[1],0,Vitals131.cap(s,'hp'));s.san=clamp(s.san+stats[2],0,Vitals131.cap(s,'san'));return Condition133.afterMeal(s,k,q)};
 // Status changes are an atomic inventory + save transaction; ordinary cooked meals keep previous fast path.
 const changes=Condition133.rawDose(k,q)||Condition133.treatment(k,q)&&Condition133.needsCare(s);
 if(!changes){apply();return true}
 const old={food:s.food,hp:s.hp,san:s.san,gut133:s.gut133};let message='';
 const ok=inventoryTxn111(()=>{message=apply()},()=>Object.assign(s,old));
 if(ok&&message)notice(message);return ok;
}""")
one("if(!Meal132.useful(s,Meal132.stats(s,k),4))","if(!Meal132.canEat(s,k,4))")
one("const [food,hp,san]=Meal132.stats(s,k),old={food:s.food,hp:s.hp,san:s.san};","const exp=Meal132.oldest(s,k),q=Meal132.quality(s.t,exp,FOOD[k]),[food,hp,san]=Meal132.stats(s,k,exp),old={food:s.food,hp:s.hp,san:s.san,gut133:s.gut133};let care='';")
one("s.san=clamp(s.san+san+4,0,Vitals131.cap(s,'san'))},()=>Object.assign(s,old));\n if(ok)notice('Dùng bữa tại bàn · +4 tinh thần bổ sung.');","s.san=clamp(s.san+san+4,0,Vitals131.cap(s,'san'));care=Condition133.afterMeal(s,k,q)},()=>Object.assign(s,old));\n if(ok)notice('Dùng bữa tại bàn · +4 tinh thần bổ sung.'+(care?' '+care:''));")
one("'sageDewTea'];\nfunction sealedHome","'sageDewTea','flowertea','bloomElixir'];\nfunction sealedHome")
# Existing drink action: game water supports short symptom relief, not a cure. No new recipe/save key.
one("if(s.bodyTemp<38)return notice('Chỉ dùng nước làm mát khi quá nóng.');","if(s.bodyTemp<38&&!Condition133.needsCare(s))return notice('Chỉ dùng nước khi quá nóng hoặc cần chăm sóc tiêu hóa.');")
one("else if(kind==='drink'){if(k!=='water'||s.bodyTemp<38)return false;consume(k);s.bodyTemp=Math.max(33,s.bodyTemp-7);notice('Đã làm mát bằng nước sương.')}","""else if(kind==='drink'){
  if(k!=='water'||s.bodyTemp<38&&!Condition133.needsCare(s))return false;
  const old={bodyTemp:s.bodyTemp,gut133:s.gut133},hot=s.bodyTemp>=38;let care=false;
  const ok=inventoryTxn111(()=>{consume(k);if(hot)s.bodyTemp=Math.max(33,s.bodyTemp-7);care=Condition133.relieve(s,10,15)},()=>Object.assign(s,old));
  if(ok)notice((hot?'Đã làm mát. ':'')+(care?'Nước sương · giảm tối đa 10s triệu chứng.':''));return ok;
 }""")
# Rest is viable even with full HP and sanity when ill; rollback status on failed storage writes.
one("if(Vitals131.full(s,'hp')&&Vitals131.full(s,'san'))return notice('Máu và tinh thần đã đầy.');","if(Vitals131.full(s,'hp')&&Vitals131.full(s,'san')&&!Condition133.needsCare(s))return notice('Máu và tinh thần đã đầy.');")
one("resting=null;const hp=s.hp,san=s.san;","resting=null;const hp=s.hp,san=s.san,gut=s.gut133;")
one("if(!save()){s.hp=hp;s.san=san;notice('Chưa ghi nhận hồi phục: không thể lưu.')}","const care=Condition133.relieve(s,18,25);\n  if(!save()){s.hp=hp;s.san=san;s.gut133=gut;notice('Chưa ghi nhận hồi phục: không thể lưu.')}")
one("Talents98.restSan()+' tinh thần.')}","Talents98.restSan()+' tinh thần.'+(care?' · Tiêu hóa dễ chịu hơn.':''))}")
one("old={hp:s.hp,san:s.san};resting=null;const ok=inventoryTxn111(()=>{s.hp=Math.min(Vitals131.cap(s,'hp'),s.hp+hp);s.san=Math.min(Vitals131.cap(s,'san'),s.san+san)},()=>Object.assign(s,old));if(ok)notice('Nghỉ xong","old={hp:s.hp,san:s.san,gut133:s.gut133};resting=null;let care=false;const ok=inventoryTxn111(()=>{s.hp=Math.min(Vitals131.cap(s,'hp'),s.hp+hp);s.san=Math.min(Vitals131.cap(s,'san'),s.san+san);care=Condition133.relieve(s,32+Math.min(12,comfort*4),35)},()=>Object.assign(s,old));if(ok)notice('Nghỉ xong")
one("+(comfort?' · Tiện nghi phòng':''))}}","+(comfort?' · Tiện nghi phòng':'')+(care?' · Tiêu hóa dễ chịu hơn':''))}}")
# Gameplay integration: ordinary walking only, no dodge/collision or animation timing change.
one("profile().speed*((s.talentRush92||0)>s.t?1.22:1))*(caveWater","profile().speed*Condition133.walkFactor(s)*((s.talentRush92||0)>s.t?1.22:1))*(caveWater")
one("ev?.state==='active'&&!sheltered?ev.food:0);updateWild(dt);","ev?.state==='active'&&!sheltered?ev.food:0);if(Condition133.tick(s,dt,!!resting&&!move))notice('Đã khỏi bệnh đường ruột.');updateWild(dt);")
one("vitals131:()=>Vitals131.view(s),snapshot:","vitals131:()=>Vitals131.view(s),conditions133:()=>Condition133.view(s),snapshot:")
# Condition chip inside existing world details toggle, layout changes only when a real condition exists.
one('<span id="hudWet90">0%</span></span><i class="hudart90" id="hudGear90" data-art="gear" data-equipped="false" aria-hidden="true"></i></span></summary>','<span id="hudWet90">0%</span></span><i class="hudart90" id="hudGear90" data-art="gear" data-equipped="false" aria-hidden="true"></i></span><span id="conditionBadge133" hidden></span></summary>')
one('<div class="small" id="bodyClimate"></div>','<div class="small" id="bodyClimate"></div><div id="conditionDetails133" class="small" hidden></div>')
one("function survivalPolish94(){","""function conditionHud133(){
 const c=Condition133.view(s),badge=$('conditionBadge133'),details=$('conditionDetails133');
 badge.hidden=details.hidden=!c.brief;
 if(c.brief){uiData95(badge,'level',c.severity);setHudText(badge,c.brief);setHudText(details,c.detail)}
}
function survivalPolish94(){conditionHud133();""")
one("risk('food',Vitals131.pct(s,'food'),15,30,'Đói · chọn thức ăn rồi Ăn.');","risk('food',Vitals131.pct(s,'food'),15,30,'Đói · dưới 15% đi bộ chậm; chọn thức ăn đã chế biến.');")
# Real portion warnings and remedy effects on bag, quick info, guide, codex and readiness.
one("return base+' · No '+signed95(no)+' / Máu '+signed95(hp)+' / Tâm '+signed95(sa)}","return base+' · No '+signed95(no)+' / Máu '+signed95(hp)+' / Tâm '+signed95(sa)+' · '+Condition133.effect(k,has(k)?Meal132.quality(s.t,Meal132.oldest(s,k),FOOD[k]):1)}")
one("a.push([Meal132.label(quality132),quality132!==1],","a.push([Meal132.label(quality132),quality132!==1],[Condition133.effect(k,quality132),Condition133.rawDose(k,quality132)>0],")
one("Meal132.label(Meal132.quality(s.t,exp,FOOD[k]))+' · '+left","Meal132.label(Meal132.quality(s.t,exp,FOOD[k]))+' · '+Condition133.effect(k,Meal132.quality(s.t,exp,FOOD[k]))+' · '+left")
one("kind:recipes[k]?'Có công thức':'Thu thập',detail:'Đang mang: '","kind:Condition133.rawDose(k)?'Thực phẩm sống':Condition133.treatment(k)?'Dược thực':'Đã chế biến',detail:'Đang mang: '")
one("stats:['No '+codexSigned124(hunger),'Máu '+codexSigned124(hp),'Tinh thần '+codexSigned124(san)]","stats:['No '+codexSigned124(hunger),'Máu '+codexSigned124(hp),'Tinh thần '+codexSigned124(san),Condition133.effect(k)]")
one("if(k==='water')return 'Hạ nhiệt';","if(k==='water')return 'Uống';")
one("if(k==='water')return","if(k==='water')return") if False else None
one("speed:p.speed,hunger:Vitals131.hunger(p.hunger)*60,","speed:p.speed*Condition133.walkFactor(s),hunger:Vitals131.hunger(p.hunger)*60+(Condition133.level(s)===2?.18:Condition133.level(s)===1?.09:0)*60,")
one("let portions=0,safe=0,near=0,nutrition=0,lights=0,worn=false;","let portions=0,safe=0,raw=0,remedies=0,near=0,nutrition=0,lights=0,worn=false;")
one("if(a[1]>=0&&a[2]>=0){safe++;nutrition+=a[0]}","if(Condition133.rawDose(k,q))raw++;else if(a[1]>=0&&a[2]>=0){safe++;nutrition+=a[0]}if(Condition133.treatment(k,q))remedies++;")
one("const h=Vitals131.hunger(baseHunger),days=","const l=Condition133.level(v),h=Vitals131.hunger(baseHunger)+(l===2?.18:l===1?.09:0),days=")
one("return {portions,safe,near,nutrition,lights,","return {portions,safe,raw,remedies,near,nutrition,lights,")
one("<p id=\"readyAdvice132\"></p></header>","<p id=\"readyAdvice132\"></p></header><div id=\"readyCondition133\" class=\"readyCondition133\"><strong id=\"readyConditionTitle133\">Tình trạng</strong><span id=\"readyConditionDetail133\"></span></div>")
one("const advice=hpLow?","const condition=Condition133.view(s),conditionEl=$('readyCondition133');conditionEl.dataset.level=condition.severity||'ok';$('readyConditionTitle133').textContent=condition.brief||'Thể trạng ổn định';$('readyConditionDetail133').textContent=condition.detail||'Không phát hiện bệnh đường ruột, kiệt sức hoặc nguy cơ môi trường hiện tại.';\n const advice=hpLow?")
one("foodLow?'Đói nguy cấp · bổ sung thức ăn.':sanLow?","condition.sick?'Đang bệnh · '+q.remedies+' phần dược thực trong túi.':foodLow?'Đói nguy cấp · bổ sung thức ăn.':sanLow?")
one("[q.portions+' phần ăn',missingLight?","[q.portions+' phần ăn',condition.sick?'Đang bệnh':condition.risk?'Nguy cơ bệnh':condition.fatigue?'Kiệt sức':missingLight?")
one("q.portions+' phần · '+q.safe+' an toàn'","q.safe+' đã chế biến · '+q.raw+' sống'")
one("q.near?q.near+' phần sắp hỏng · xem túi':'No an toàn dự trữ '+q.nutrition+' điểm'","q.near?q.near+' phần sắp hỏng · '+q.remedies+' dược thực':q.remedies+' dược thực · '+q.nutrition+' no dự trữ'")
one("chưa tính hư hỏng, khí hậu hay kỹ năng.","tính các món đã chế biến; chưa tính hư hỏng tiếp theo, khỏi bệnh, khí hậu hay kỹ năng.")
one("Thức ăn nấu chín thường tốt hơn đồ sống; thịt sống giảm tinh thần.","Thịt, nấm hang và nấm đất sống gây bệnh; quả, củ và nấm vườn sống tích lũy nguy cơ tiêu hóa. Thức ăn đã nấu chín hoặc hong khô không tăng nguy cơ.")
one("recover:[['Máu'","recover:[['Bệnh đường ruột','Đồ sống vẫn hồi chỉ số nhưng thịt, nấm gây bệnh trực tiếp; quả, củ và nấm vườn tích lũy nguy cơ đến 100. Bệnh nhẹ hao no và tinh thần; ăn sống tiếp có thể làm nặng, hao thêm máu. Đồ đã chế biến không gây bệnh. Nước sương và dược thực (trà, nước thảo mộc) giúp giảm thời gian; nghỉ ở nơi an toàn hỗ trợ hồi phục.'],['Kiệt sức và thời tiết','Độ no ≤15% làm đi bộ chậm 10%; bệnh nặng làm chậm thêm 8%. Né tránh giữ nguyên. Thân nhiệt quá cao/thấp gây mất máu; ướt sũng làm mất tinh thần.'],['Máu'")
one("Ăn nhanh khi không chọn món sẽ ưu tiên món an toàn phù hợp chỉ số thiếu.","Ăn nhanh khi không chọn món tránh gây bệnh mới, ưu tiên món phù hợp và dược thực nếu cần; đồ sống có thể được chọn thủ công.")
one("water:'Dùng khi quá nóng để hạ thân nhiệt.'","water:'Uống khi quá nóng hoặc đau bụng; giảm tối đa 10 giây bệnh và 15 nguy cơ trong trò chơi.'")
one("meat:'Ăn được, nhưng giảm tinh thần; nướng để tốt hơn.'","meat:'Ăn sống gây bệnh và giảm máu, tinh thần; nướng trước khi ăn.'")
one("mushroom:'Nấm hang ăn được hoặc làm hạt nấm.'","mushroom:'Nấm hang sống gây bệnh; dùng nấu món hoặc làm hạt.'")
one("herb:'Nấm vườn dùng ăn hoặc nấu món.'","herb:'Nấm vườn sống tích lũy nguy cơ; nấu món hoặc pha dược thực.'")
one("berry:'Ăn để no; cũng dùng nấu ăn hoặc làm quen thú.'","berry:'Ăn sống tăng nguy cơ tiêu hóa; nướng để an toàn hoặc dùng làm quen thú.'")
one("crop:'Củ rừng ăn được hoặc dùng nấu ăn.'","crop:'Củ sống tăng nguy cơ tiêu hóa; nướng hoặc nấu súp.'")
css=(Path(__file__).parent/'condition.css').read_text()
i=s.rfind('</style>')+len('</style>');assert i>len('</style>')
s=s[:i]+'<style id="conditionStyle133">'+css+'</style>'+s[i:]
out=p.with_suffix('.tmp');out.write_text(s,encoding='utf-8');out.replace(p);print(hashlib.sha256(p.read_bytes()).hexdigest())
