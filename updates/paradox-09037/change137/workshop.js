// The lobby estimate is inspect-only; repairing requires re-entering the world and reaching a real station.
let workshopKey137='';
function gearWorkshop137(){
 const panel=$('gearWorkshop137');panel.hidden=codexCategory124!=='gear';if(panel.hidden)return;
 const q=Repair137.plan(s,items,REPAIR_COST,BASIC_REPAIR103,Talents98.repairRatio(true),Talents98.repairRatio(false));
 const key=JSON.stringify([s.characterId,q,s.known]);if(key===workshopKey137)return;workshopKey137=key;
 const grid=$('gearSlots137');grid.replaceChildren();
 for(const row of q.rows){
  const card=el125('div',undefined,'gearSlot137'),head=el125('div',undefined,'gearSlotHead137');
  const art=row.k?worldIcon99(row.k):el125('i','—','gearSlotEmpty137'),body=el125('div');
  body.append(el125('small',row.label),el125('strong',row.k?names[row.k]:'Chưa trang bị'));head.append(art,body);card.append(head);
  if(row.q){
   const a=row.q,pct=Math.floor(a.dur*100/a.max);card.dataset.wear=pct<=25?'critical':pct<=55?'worn':'good';
   const line=el125('div',undefined,'gearDur137'),meter=el125('div',undefined,'gearTrack137'),fill=el125('span');
   line.append(el125('span','Độ bền'),el125('b',a.dur+'/'+a.max+' · '+pct+'%'));
   meter.setAttribute('role','meter');meter.setAttribute('aria-label','Độ bền '+names[row.k]);meter.setAttribute('aria-valuemin','0');meter.setAttribute('aria-valuemax',String(a.max));meter.setAttribute('aria-valuenow',String(a.dur));fill.style.width=pct+'%';meter.append(fill);card.append(line,meter);
   if(row.mat&&a.units){
    card.append(el125('p',row.bench?'Bàn thợ · '+a.units+' '+names[row.mat]:'Lò hắc tinh · '+a.units+' '+names[row.mat],'gearQuote137'));
    if(row.alternative)card.append(el125('small','Bàn nghiên cứu / lò · '+row.alternative.units+' '+names[row.mat]));
   }else card.append(el125('p',a.units?'Chưa có công thức sửa':'Độ bền tối đa hiện tại','gearQuote137'));
   if(Object.hasOwn(recipes,row.k)&&recipeVisible126(row.k)){const btn=el125('button','Xem công thức →','gearRecipe137');btn.type='button';btn.dataset.gear137=row.k;card.append(btn);}
  }else card.append(el125('p','Chọn trang bị trong thế giới để sử dụng vị trí này.','gearQuote137'));
  grid.append(card);
 }
 const budget=$('gearBudget137');budget.replaceChildren();
 const materials=Object.entries(q.materials);
 if(!materials.length){budget.append(el125('span','Không cần vật liệu sửa cho trang bị đang mang.'));return}
 for(const [k,m] of materials){const c=el125('span',names[k]+' '+m.have+'/'+m.need+(m.have<m.need?' · thiếu '+(m.need-m.have):' · đủ'));c.dataset.enough=String(m.have>=m.need);budget.append(c)}
}
function initWorkshop137(){
 $('gearSlots137').onclick=e=>{const k=e.target.closest?.('[data-gear137]')?.dataset.gear137;if(!k||!items[k]?.uses||!recipes[k])return;codexFilter124='all';$('codexFilter124').value='all';codexQuery124=names[k];$('codexSearch124').value=codexQuery124;codexPage124=0;codexRender124();$('codexSearch124').focus({preventScroll:true})};
}
