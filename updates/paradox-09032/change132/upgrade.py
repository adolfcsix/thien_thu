"""PARADOX S0.90.32 — expedition readiness, food quality and armor balance."""
from pathlib import Path
import sys,hashlib
p=Path(sys.argv[1])/'survival.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='016cf4916184a62fa142838d309601286d578ef429ed33ba333b3b67b8606a0e'
s=p.read_text(encoding='utf-8')
def one(a,b):
 global s
 assert s.count(a)==1,(a[:130],s.count(a))
 s=s.replace(a,b)
s=s.replace('S0.90.31','S0.90.32')
# Actual nutritional yield follows FIFO serving, no changes to expiry timestamps or saved schema.
one("const recipeVisible126=k=>", """// S0.90.32: distinguish fresh food, aged food and last-chance rations.
const Meal132=(()=>{
 const ZERO=Object.freeze([0,0,0]),keys=Object.freeze(['food','hp','san']);
 const oldest=(v,k)=>{let e=Infinity;for(const x of v.freshness?.[k]||[])if(x<e)e=x;return e};
 function quality(time,exp,shelf){
  const f=(exp-time)/shelf;
  return !(f>0)||!Number.isFinite(f)?0:f<=.25?.60:f<=.5?.80:1;
 }
 const label=q=>q===1?'Tươi':q===.8?'Đã cũ · 80%':q===.6?'Sắp hỏng · 60%':'Đã hỏng';
 function stats(v,k,exp=oldest(v,k)){
  const a=FOOD_STATS[k],q=quality(v.t,exp,FOOD[k]);
  return !a||q===0?ZERO:q===1?a:a.map(n=>n>0?Math.max(1,Math.round(n*q)):n);
 }
 function useful(v,a,extraSan=0){
  return keys.some((k,i)=>a[i]+(i===2?extraSan:0)>0&&!Vitals131.full(v,k,1));
 }
 // Auto-eat prefers a safe useful portion, avoids waste and uses oldest on ties.
 function choose(v){
  const c=Vitals131.caps(v);let best=null,bestScore=-Infinity,bestExp=Infinity;
  for(const k of Object.keys(FOOD_STATS)){
   if(!(v.inv[k]>0))continue;const exp=oldest(v,k),a=stats(v,k,exp);
   if(a.some(n=>n<0)||!useful(v,a))continue;
   let score=0;
   for(let i=0;i<3;i++){const key=keys[i],missing=Math.max(0,c[key]-v[key]),benefit=Math.min(missing,a[i]);
    // Most depleted stat gets the greatest weight; don't burn a big meal on a tiny deficit.
    score+=(benefit*(.5+missing/c[key])-.45*(a[i]-benefit))/c[key];
   }
   if(score>bestScore+1e-8||Math.abs(score-bestScore)<=1e-8&&exp<bestExp){best=k;bestScore=score;bestExp=exp}
  }
  return best;
 }
 return Object.freeze({oldest,quality,label,stats,useful,choose});
})();
const recipeVisible126=k=>""")
# Raw meat has a real trade-off. Preserve fresh food nutrition of other existing meals.
one("meat:[20,0,-6]","meat:[20,-3,-6]")
one("function eat(k=FOOD[selected]&&has(selected)?selected:Object.keys(FOOD_STATS).reverse().find(hasFood)){\n if(combatBusy())return;spoil();const stats=FOOD_STATS[k];if(!stats||!has(k))return notice('Chưa có thức ăn.');if(Vitals131.full(s,'food',1)&&(stats[1]<=0||Vitals131.full(s,'hp',1))&&(stats[2]<=0||Vitals131.full(s,'san',1)))return notice('Chưa cần món này.');if(beginInteraction105('eat',{key:k}))hud()\n}","""function eat(k=null){
 if(combatBusy())return;spoil();
 k=k||(FOOD[selected]&&has(selected)?selected:Meal132.choose(s));
 if(!k)return notice('Không có món an toàn phù hợp. Chọn món trong túi nếu muốn ăn thủ công.');
 if(!FOOD_STATS[k]||!has(k))return notice('Chưa có thức ăn.');
 if(!Meal132.useful(s,Meal132.stats(s,k)))return notice('Chưa cần món này.');
 if(beginInteraction105('eat',{key:k}))hud()
}""")
one("const stats=FOOD_STATS[k];if(!stats||!has(k))return false;if(Vitals131.full(s,'food',1)&&(stats[1]<=0||Vitals131.full(s,'hp',1))&&(stats[2]<=0||Vitals131.full(s,'san',1)))return false;consume(k);","const stats=Meal132.stats(s,k);if(!FOOD_STATS[k]||!has(k)||!Meal132.useful(s,stats))return false;consume(k);")
one("const [food,hp,san]=FOOD_STATS[k];if(Vitals131.full(s,'food',1)&&(hp<=0||Vitals131.full(s,'hp',1))&&Vitals131.full(s,'san',1))return 'Chưa cần dùng bữa.';","if(!Meal132.useful(s,Meal132.stats(s,k),4))return 'Chưa cần dùng bữa.';")
one("const [food,hp,san]=FOOD_STATS[k],old={food:s.food,hp:s.hp,san:s.san};","const [food,hp,san]=Meal132.stats(s,k),old={food:s.food,hp:s.hp,san:s.san};")
# Existing discovery meals can also be served; preserve proximity/room and transaction checks.
one("'fieldcake','herbtonic','rootfeast'];","'fieldcake','herbtonic','rootfeast','hearthMedley','wildConserve','trailBiscuit','moonInfusion','rootBerryCompote','truffleTravelSoup','sageDewTea'];")
one("const [no,hp,sa]=FOOD_STATS[k];return base+' · No '","const [no,hp,sa]=has(k)?Meal132.stats(s,k):FOOD_STATS[k];return base+' · No '")
one("const dkey=JSON.stringify([k,n,dur,remaining,soon,s.equip","const quality132=hasK&&FOOD[k]?Meal132.quality(s.t,Meal132.oldest(s,k),FOOD[k]):null;\n const dkey=JSON.stringify([k,n,dur,remaining,soon,quality132,s.equip")
one("if(FOOD_STATS[k]){const [no,hp,san]=FOOD_STATS[k];a.push(","if(FOOD_STATS[k]){const [no,hp,san]=Meal132.stats(s,k);a.push([Meal132.label(quality132),quality132!==1],")
one("const [no,hp,san]=FOOD_STATS[k],exp=Math.min(...s.freshness[k]),remaining=","const [no,hp,san]=Meal132.stats(s,k),exp=Meal132.oldest(s,k),remaining=")
one("names[k]+' · No '+fmt(no)+' / Máu '+fmt(hp)+' / Tâm '+fmt(san)+' · '+left","names[k]+' · No '+fmt(no)+' / Máu '+fmt(hp)+' / Tâm '+fmt(san)+' · '+Meal132.label(Meal132.quality(s.t,exp,FOOD[k]))+' · '+left")
one("+' ngày bảo quản cơ bản',stats:['No '","+' ngày bảo quản cơ bản · chỉ số khi tươi; còn ≤50% hạn: 80%, còn ≤25%: 60%',stats:['No '")
# Plate armor absorbs only actual incoming physical damage, at least one point gets through.
one("function physicalDamage(n){if((s.talentGuard92||0)>s.t)n=Math.max(1,Math.round(n*.65));const k=s.armor;if(!k||!has(k))return n;const blocked=Math.min(s.tools[k][0],Math.round(n*GEAR[k].block));useTool(k,blocked);return n-blocked}","""const Armor132=Object.freeze({
 blocked(hit,rate,durability){return Math.max(0,Math.min(durability,Math.max(0,hit-1),Math.floor(hit*rate)))}
});
function physicalDamage(n){if(n<=0)return 0;if((s.talentGuard92||0)>s.t)n=Math.max(1,Math.round(n*.65));const k=s.armor;if(!k||!has(k))return n;const blocked=Armor132.blocked(n,GEAR[k].block,s.tools[k][0]);if(blocked>0)useTool(k,blocked);return n-blocked}""")
one("info.push('Chặn '+Math.round(gear.block*100)+'% sát thương');","info.push('Chặn tối đa '+Math.round(gear.block*100)+'% sát thương vật lý · luôn nhận ít nhất 1');")
# Distinct character profiles: Chip base is deliberately weaker; other forms retain specializations.
one("base:{speed:112,hunger:.065,gather:.8,dmg:1,","base:{speed:112,hunger:.065,gather:.8,dmg:.88,")
one("sun:{speed:118,hunger:.073,gather:.85,dmg:1.08,","sun:{speed:118,hunger:.073,gather:.85,dmg:1.04,")
one("rain:{speed:106,hunger:.058,gather:.75,dmg:.96,","rain:{speed:106,hunger:.058,gather:.75,dmg:.93,")
# Add phase and a compact preparation link above the fold; more detail below quick navigation.
one('<span id="lobbyDay98">Ngày 1</span>','<span id="lobbyDay98">Ngày 1</span><span id="lobbyPhase132"></span>')
# Character first and traits, no hardcoded current save state.
one('<em>Nhật · Nguyệt</em><small>','<em>Nhật · Nguyệt</em><span class="roleTrait132">Bền bỉ · 120 máu</span><small>')
one('<em>Quả đào · 6 hình thái</em><small>','<em>6 hình thái</em><span class="roleTrait132">140 tinh thần</span><small>')
one(' <button id="lobbyGuide98"><span class="lobbyLinkTitle29">Hướng dẫn</span><small>Thu thập, chế tạo, hồi phục</small></button>\n</div></div>',''' <button id="lobbyGuide98"><span class="lobbyLinkTitle29">Hướng dẫn</span><small>Thu thập, chế tạo, hồi phục</small></button>
 <button type="button" id="lobbyReadyJump132" aria-controls="lobbyReady132"><span class="lobbyLinkTitle29">Hành trang</span><small id="lobbyReadyBrief132"></small></button>
</div>
<section id="lobbyReady132" class="ready132" aria-labelledby="readyTitle132" tabindex="-1">
 <header><h2 id="readyTitle132">Chuẩn bị xuất phát</h2><p id="readyAdvice132"></p></header>
 <div class="readyGrid132">
  <button id="readyFood132" type="button" class="readyTile132"><span class="readyIcon132" aria-hidden="true">●</span><span><strong>Thực phẩm</strong><b id="readyFoodValue132"></b><small id="readyFoodHint132"></small></span><span class="readyArrow132" aria-hidden="true">›</span></button>
  <button id="readyLight132" type="button" class="readyTile132"><span class="readyIcon132" aria-hidden="true">☀</span><span><strong>Ánh sáng</strong><b id="readyLightValue132"></b><small id="readyLightHint132"></small></span><span class="readyArrow132" aria-hidden="true">›</span></button>
  <button id="readyGear132" type="button" class="readyTile132"><span class="readyIcon132" aria-hidden="true">◆</span><span><strong>Trang bị</strong><b id="readyGearValue132"></b><small id="readyGearHint132"></small></span><span class="readyArrow132" aria-hidden="true">›</span></button>
 </div>
 <p id="readyForecast132" class="readyForecast132"></p>
</section></div>''')
# Read-only snapshot: only iterate bounded inventory on lobby refresh, not render ticks.
one('function lobbyDashboard124(){','''// S0.90.32: read-only expedition snapshot, never simulates or writes a save.
const Readiness132=(()=>{
 function report(v,baseHunger,day){
  let portions=0,safe=0,near=0,nutrition=0,lights=0,worn=false;
  for(const [k,count] of Object.entries(v.inv)){
   if(!count)continue;
   if(FOOD[k])for(const exp of v.freshness[k]||[]){
    const q=Meal132.quality(v.t,exp,FOOD[k]);if(q===0)continue;
    portions++;if(q===.6)near++;const a=Meal132.stats(v,k,exp);
    if(a[1]>=0&&a[2]>=0){safe++;nutrition+=a[0]}
   }
   if(['torch','lantern','deepLantern','echoLantern'].includes(k))lights+=count;
  }
  const gear=['equip','armor','clothing'].map(slot=>{const k=v[slot];if(!k||!v.inv[k]||!items[k]?.uses)return null;const pct=Math.floor(100*v.tools[k][0]/items[k].uses);if(pct<=25)worn=true;return {slot,k,pct}}).filter(Boolean);
  const h=Vitals131.hunger(baseHunger),days=Math.max(0,(v.food+nutrition)/(h*day));
  return {portions,safe,near,nutrition,lights,activeLight:v.torch>0,gear,worn,days};
 }
 return Object.freeze({report});
})();
function lobbyReadiness132(){
 const panel=$('lobbyReady132'),jump=$('lobbyReadyJump132'),unavailable=s.dead||storageBlocked||storageConflict||saveError;
 panel.hidden=jump.hidden=unavailable;
 const phaseName={day:'Ban ngày',dusk:'Chạng vạng',night:'Ban đêm'};
 $('lobbyPhase132').textContent=underground()?'Hang động':phaseName[phase()];
 for(const [key,id,low,warn] of [['hp','lobbyHp124',25,45],['food','lobbyFood124',15,30],['san','lobbySan124',20,40]]){
  const pct=Vitals131.pct(s,key);$(id).parentElement.dataset.risk132=pct<=low?'critical':pct<=warn?'warn':'';
 }
 if(unavailable)return;
 const q=Readiness132.report(s,profile().hunger,DAY),foodLow=Vitals131.pct(s,'food')<=15,
  hpLow=Vitals131.pct(s,'hp')<=25,sanLow=Vitals131.pct(s,'san')<=20,missingLight=!q.lights&&!q.activeLight;
 const advice=hpLow?'Máu nguy cấp · ưu tiên hồi phục ngay khi vào.':foodLow?'Đói nguy cấp · bổ sung thức ăn.':sanLow?'Tinh thần thấp · cần nguồn sáng hoặc nghỉ.':missingLight?'Ưu tiên mang đuốc trước khi trời tối.':q.worn?'Một trang bị sắp hỏng, hãy chuẩn bị sửa.':!q.safe?'Chưa mang thức ăn an toàn dự phòng.':'Hành trang đã có vật tư cơ bản.';
 $('readyAdvice132').textContent=advice;
 $('lobbyReadyBrief132').textContent=[q.portions+' phần ăn',missingLight?'Thiếu đèn':q.worn?'Đồ sắp hỏng':'Có đèn'].join(' · ');
 $('readyFood132').dataset.level=foodLow||!q.safe?'warn':q.near?'warn':'ok';
 $('readyFoodValue132').textContent=q.portions+' phần · '+q.safe+' an toàn';
 $('readyFoodHint132').textContent=q.near?q.near+' phần sắp hỏng · xem túi':'No an toàn dự trữ '+q.nutrition+' điểm';
 $('readyLight132').dataset.level=missingLight?'warn':'ok';
 $('readyLightValue132').textContent=q.lights+' nguồn sáng mang theo';
 $('readyLightHint132').textContent=q.activeLight?'Đang có ánh sáng cá nhân':missingLight?'Xem công thức đuốc':'Dự phòng khi trời tối';
 $('readyGear132').dataset.level=q.worn||!s.equip?'warn':'ok';
 $('readyGearValue132').textContent=q.gear.length+'/3 vị trí đã mặc';
 $('readyGearHint132').textContent=q.gear.length?q.gear.map(x=>names[x.k]+' '+x.pct+'%').join(' · '):'Chưa trang bị công cụ, giáp, áo';
 $('readyForecast132').textContent='Độ no còn lại + thức ăn an toàn mang theo: khoảng '+q.days.toFixed(1).replace('.',',')+' ngày nếu đứng yên, chưa tính hư hỏng, khí hậu hay kỹ năng.';
}
function lobbyReadyInit132(){
 const open=(category,query='')=>{
  lobbySet98('codex');codexTab124(category);
  if(query){codexQuery124=query;$('codexSearch124').value=query;codexRender124()}
  $('codexSearch124').focus({preventScroll:true});
 };
 $('lobbyReadyJump132').onclick=()=>{const p=$('lobbyReady132');p.focus({preventScroll:true});p.scrollIntoView({block:'start',behavior:'auto'})};
 $('readyFood132').onclick=()=>open('inventory');
 $('readyLight132').onclick=()=>open('recipes','Đuốc');
 $('readyGear132').onclick=()=>open('gear');
}
function lobbyDashboard124(){''')
one(' lobbyDashboard124();\n}',' lobbyDashboard124();lobbyReadiness132();\n}')
one("function lobbyInit98(){lobbyNavInit29();","function lobbyInit98(){lobbyNavInit29();lobbyReadyInit132();")
one("Máu giảm khi bị thương, đói kiệt hoặc trong bóng tối.'),guideText91","Máu giảm khi bị thương, đói kiệt hoặc trong bóng tối. Món còn ≤50% hạn bảo quản chỉ hồi 80%, còn ≤25% chỉ hồi 60%; ảnh hưởng xấu không giảm. Ăn nhanh khi không chọn món sẽ ưu tiên món an toàn phù hợp chỉ số thiếu.'),guideText91")
# No new art/assets or motion. Existing original background/portraits are retained.
css=(Path(__file__).parent/'lobby.css').read_text()
i=s.rfind('</style>')+len('</style>');assert i>len('</style>');s=s[:i]+'<style id="lobbyStyle132">'+css+'</style>'+s[i:]
out=p.with_suffix('.tmp');out.write_text(s,encoding='utf-8');out.replace(p)
print(hashlib.sha256(p.read_bytes()).hexdigest())
