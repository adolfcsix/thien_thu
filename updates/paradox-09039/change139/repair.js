// Submit the exact reachable structure and quote. No durability or materials change until contact.
function repairBuilding(all=false){
 if(busy100()||resting)return false;
 const b=nearBuild();if(!b||b.hp<=0||!homesteadReach111(b))return false;
 const q=repairQuote23(b);if(!q.units){notice('Công trình còn nguyên.');return false}
 const n=Math.min(all===true?q.units:1,s.inv[q.material]||0);
 if(!n){notice('Cần '+names[q.material]+' để sửa.');return false}
 const data={target:b,buildingKind:b.k,x:b.x,y:b.y,key:q.material,count:n};
 if(!beginInteraction105('structure139',data,b))return false;
 hud();return true;
}
function structureCommit139(e){
 const b=e.target;
 if(!b||b.hp<=0||b.k!==e.buildingKind||b.x!==e.x||b.y!==e.y||buildingByKey(b.id)!==b||!homesteadReach111(b)||!Number.isInteger(e.count)||e.count<1)return false;
 const q=repairQuote23(b);
 if(q.material!==e.key||e.count>q.units||!has(e.key,e.count)||!checkStorage()||storageBlocked)return false;
 const old=b.hp,amount=Math.min(q.missing,Talents98.buildRepair()*e.count);
 const ok=inventoryTxn111(()=>{consume(e.key,e.count);b.hp=old+amount},()=>b.hp=old);
 if(ok)notice('Đã sửa +'+Math.ceil(amount)+' độ bền · '+e.count+' '+names[e.key]);
 return ok;
}
