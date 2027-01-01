// In-game first-aid assessment; reads current state only and never consumes items.
const Triage135=(()=>{
 const isCare=k=>k==='salve'||Medicine134.is(k);
 const display=n=>Math.floor(n*10+1e-8)/10;
 const raw=(v,k)=>{
  if(k==='salve'){
   const hp=Math.max(0,Math.min(Talents98.salveHP(),Vitals131.cap(v,'hp')-v.hp)),usable=!Vitals131.full(v,'hp');
   return {q:1,hp,san:0,relief:0,risk:0,temp:0,score:hp/Vitals131.cap(v,'hp')*(Vitals131.pct(v,'hp')<30?2:1),usable,lines:hp>0?['Máu +'+display(hp)]:['Máu đã đầy']};
  }
  if(!Medicine134.is(k))return null;
  const f=Medicine134.formula[k],exp=Meal132.oldest(v,k),q=Meal132.quality(v.t,exp,FOOD[k]);
  if(!(q>0))return {q:0,hp:0,san:0,relief:0,risk:0,temp:0,score:0,usable:false,lines:['Đã hỏng · không dùng được']};
  const a=Meal132.stats(v,k,exp),hp=Math.max(0,Math.min(a[1],Vitals131.cap(v,'hp')-v.hp)),san=Math.max(0,Math.min(a[2],Vitals131.cap(v,'san')-v.san));
  const relief=Math.min(Condition133.left(v),Medicine134.dose(k,q)),risk=Math.min(Condition133.risk(v),Medicine134.exposure(k,q)),temp=Medicine134.thermal(v,k,q);
  const usable=Meal132.canEat(v,k);
  // Prioritize active illness/critical temperature and severe wounds; avoid spending stronger remedies for tiny effects.
  const score=relief*.006+risk*.0015+Math.abs(temp)*.12+hp/Vitals131.cap(v,'hp')*(Vitals131.pct(v,'hp')<30?2:1)+san/Vitals131.cap(v,'san')*.6
   -Math.max(0,Medicine134.dose(k,q)-relief)*.0012-(f.stats[1]&&hp<f.stats[1]*q?.035:0);
  const lines=[];
  if(hp>0)lines.push('Máu +'+display(hp));
  if(san>0)lines.push('Tinh thần +'+display(san));
  if(relief>0)lines.push('Bệnh −'+display(relief)+'s');
  if(risk>0)lines.push('Nguy cơ −'+risk);
  if(temp)lines.push('Thân nhiệt '+(temp>0?'+':'')+temp.toFixed(1)+'°');
  return {q,hp,san,relief,risk,temp,score,usable,lines:lines.length?lines:['Không có tác dụng cần thiết lúc này']};
 };
 function assess(v){
  const entries=[];
  for(const k of ['salve',...Object.keys(Medicine134.formula)]){if(!(v.inv[k]>0))continue;const d=raw(v,k);entries.push({k,...d});}
  const best=entries.filter(d=>d.usable&&(d.k!=='clearAntidote'||Condition133.level(v)>0)).sort((a,b)=>b.score-a.score||Meal132.oldest(v,a.k)-Meal132.oldest(v,b.k))[0]||null;
  const signs=[];
  if(Condition133.level(v))signs.push('Bệnh đường ruột');
  else if(Condition133.risk(v))signs.push('Nguy cơ tiêu hóa');
  if(v.bodyTemp<18)signs.push('Nhiễm lạnh');
  if(v.bodyTemp>37)signs.push('Quá nóng');
  if(Vitals131.pct(v,'hp')<70)signs.push('Thiếu máu');
  if(Vitals131.pct(v,'san')<70)signs.push('Mệt tinh thần');
  return {entries,best,signs};
 }
 return Object.freeze({isCare,quote:raw,assess});
})();
