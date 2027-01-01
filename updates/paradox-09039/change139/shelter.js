// Board-only estimates from current world state; no world simulation or writes.
const Shelter139=(()=>{
 function budget(rows,inv,quote){
  const need={wood:0,stone:0};let damaged=0,critical=0;
  for(const r of rows){if(!r.damaged)continue;damaged++;if(r.health<=35)critical++;const q=quote(r.b);need[q.material]=(need[q.material]||0)+q.units}
  const materials=Object.entries(need).map(([k,n])=>{const have=Math.max(0,inv[k]||0);return {k,need:n,have,missing:Math.max(0,n-have)}});
  return {damaged,critical,materials};
 }
 function shelter(bs,api){
  let closed=0,open=0,unfinished=0,covered=0,shelters=0,beds=0,tables=0,heaters=0;
  const rooms=new Set();
  for(const b of bs){
   if(b.hp<=0)continue;
   if(api.house(b.k)){if(b.open)open++;else closed++;}
   else if(api.floor(b.k)){const r=api.room(b);if(!r){unfinished++;continue}covered++;if(!rooms.has(r)){rooms.add(r);if(api.sealed(r))closed++;else open++;}}
   else if(b.k==='shelter')shelters++;
   else if(b.k==='bed')beds++;
   else if(b.k==='table')tables++;
   else if(b.k==='hearth')heaters++;
  }
  return {closed,open,unfinished,covered,shelters,beds,tables,heaters};
 }
 return {budget,shelter};
})();
function shelterRender139(report){
 const a=Shelter139.budget(report.rows,s.inv,repairQuote23),b=Shelter139.shelter(s.buildings,{house:houseKind,floor:floorKind,room:o=>Housing.at(s.buildings,o.x,o.y),sealed:Housing.sealed});
 uiText95($('campRepairTitle139'),a.damaged?a.damaged+' công trình hư hỏng'+(a.critical?' · '+a.critical+' nguy cấp (≤35%)':''):'Tất cả công trình còn nguyên');
 $('campDamaged139').disabled=!a.damaged;
 const out=$('campBudget139');out.replaceChildren();
 for(const m of a.materials){
  const row=el125('div',undefined,'repairMaterial139'),head=el125('div',undefined,'repairMaterialHead139'),meter=el125('progress');meter.max=Math.max(1,m.need);meter.value=m.need?Math.min(m.have,m.need):1;meter.setAttribute('aria-label',(names[m.k]||m.k)+' mang theo so với lượng cần sửa');
  head.append(worldIcon99(m.k),el125('strong',names[m.k]||m.k),el125('span',m.have+'/'+m.need+' trong túi'));
  row.dataset.short=String(m.missing>0);row.append(head,meter,el125('small',m.missing?'Thiếu '+m.missing:m.need?'Đủ vật liệu':'Không cần'));out.append(row);
 }
 uiText95($('campClosed139'),String(b.closed));uiText95($('campOpen139'),String(b.open));uiText95($('campUnfinished139'),String(b.unfinished));
 uiText95($('campShelterInfo139'),b.beds+' giường · '+b.tables+' bàn ăn · '+b.heaters+' lò sưởi · '+b.shelters+' lều đơn giản');
}
