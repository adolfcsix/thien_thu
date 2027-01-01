// S0.90.37: one deterministic maintenance quote for inventory, lobby and actual repairs.
const Repair137=(()=>{
 function quote(max,dur,ratio,stock){
  if(!Number.isInteger(max)||max<1||!Number.isInteger(dur)||dur<1||dur>max||!Number.isFinite(ratio)||ratio<=0)return null;
  const chunk=Math.max(1,Math.ceil(max*ratio)),missing=max-dur,units=Math.ceil(missing/chunk),
    available=Math.max(0,Number.isInteger(stock)?stock:0);
  return {dur,max,chunk,missing,amount:Math.min(missing,chunk),units,available,possible:Math.min(units,available)};
 }
 function plan(v,defs,cost,basic,benchRatio,otherRatio){
  const materials={},rows=[];
  for(const [slot,label] of [['equip','Tay / công cụ'],['armor','Giáp'],['clothing','Áo']]){
   const k=v[slot],has=!!k&&v.inv[k]>0,mat=has?cost[k]:null,max=has?defs[k]?.uses:0,dur=has?v.tools[k]?.[0]:0;
   const b=has&&basic.has(k),q=has?quote(max,dur,b?benchRatio:otherRatio,v.inv[mat]):null,
    alternative=b&&q?quote(max,dur,otherRatio,v.inv[mat]):null;
   const row={slot,label,k:has&&q?k:null,mat:mat||null,q,alternative,bench:b};
   if(q&&mat&&q.units){const m=materials[mat]||(materials[mat]={need:0,have:q.available});m.need+=q.units}
   rows.push(row);
  }
  return {rows,materials};
 }
 return Object.freeze({quote,plan});
})();
function stationReach137(kind,target){
 if(!target||underground())return false;
 if(kind==='forge')return target.k==='forge'&&homesteadReach111(target,80);
 return kind==='science'&&s.stations.includes(target)&&Math.hypot(target.x-s.x,target.y-s.y)<=88&&lineClear(s.x,s.y,target.x,target.y,target);
}
function repairStation137(k){
 if(underground())return null;
 const candidate=BASIC_REPAIR103.has(k)?nearBuild('workbench'):null;
 if(candidate&&homesteadReach111(candidate,48))return {kind:'bench',target:candidate};
 const forge=nearBuild('forge');if(stationReach137('forge',forge))return {kind:'forge',target:forge};
 if(BASIC_REPAIR103.has(k)){const science=s.stations.find(b=>stationReach137('science',b));if(science)return {kind:'science',target:science}}
 return null;
}
function repairQuote(k=selected){
 const mat=REPAIR_COST[k],max=items[k]?.uses,dur=s.tools[k]?.[0];
 if(!mat||!has(k)||!max||!Number.isInteger(dur))return null;
 const stationRef=repairStation137(k),bench=stationRef?.kind==='bench'?stationRef.target:null;
 const q=Repair137.quote(max,dur,Talents98.repairRatio(!!bench),s.inv[mat]||0);if(!q)return null;
 const station=stationRef?({bench:'Bàn thợ',forge:'Lò hắc tinh',science:'Bàn nghiên cứu'})[stationRef.kind]:BASIC_REPAIR103.has(k)?'Bàn thợ / bàn nghiên cứu / lò hắc tinh':'Lò hắc tinh';
 return {...q,mat,station,near:!!stationRef,bench,stationRef};
}
function repairEquipment(k=selected,all=false){
 if(typeof k!=='string')k=selected;
 if(busy100()||resting)return false;const q=repairQuote(k);
 if(!q||!q.amount)return notice('Trang bị còn nguyên.'),false;
 if(!q.near)return notice('Cần '+q.station.toLowerCase()+'.'),false;
 if(!q.possible)return notice('Cần '+names[q.mat]+'.'),false;
 if(!checkStorage()||storageBlocked)return notice('Không thể lưu · xuất bản sao rồi tải lại.'),false;
 if(q.bench)return !!benchStart114(q.bench,all,k);
 const {kind,target}=q.stationRef,n=all?q.possible:1;
 if(!beginInteraction105('repair137',{target,key:k,prior:q.dur,count:n,stationKind:kind},target))return false;
 bagClose100();$('craft').hidden=true;hud();return true;
}
function repairCommit137(e){
 const k=e.key,mat=REPAIR_COST[k],max=items[k]?.uses,dur=s.tools[k]?.[0];
 if(!mat||!has(k)||e.prior!==dur||!stationReach137(e.stationKind,e.target)||
  e.stationKind==='science'&&!BASIC_REPAIR103.has(k))return false;
 const q=Repair137.quote(max,dur,Talents98.repairRatio(false),s.inv[mat]||0);
 if(!q||!Number.isInteger(e.count)||e.count<1||e.count>q.possible||!checkStorage()||storageBlocked)return false;
 const old=gearTxn(),amount=Math.min(q.missing,e.count*q.chunk);
 consume(mat,e.count);s.tools[k][0]+=amount;
 if(!save()){gearUndo(old);notice('Không thể lưu sửa trang bị · không mất nguyên liệu.');return false}
 notice('Đã sửa '+names[k]+' +'+amount+' độ bền');return true;
}
