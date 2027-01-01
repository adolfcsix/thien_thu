function rackChoice136(){const k=$('rackChoice136').value;return Preserve136.source(k)?k:'meat'}
function rackStart112(b,n=1){
 if(busy100()||!homesteadReach111(b)||b.k!=='rack')return;
 if(b.batch){if(s.t<b.batch.ready)return notice('Mẻ đang hong khô.');if(beginInteraction105('dry',{target:b,batch:b.batch},b))hud();return}
 spoil();const raw=rackChoice136(),a=Preserve136.availability(s,raw);n=Math.min(a.n,n);
 if(n<1)return notice('Cần '+names[raw]+'.');
 if(n===1&&!a.one||n>1&&!a.batch)return notice('Nguyên liệu cũ sẽ hỏng trước khi hong xong.');
 if(beginInteraction105('dry',{target:b,count:n,raw,batch:null},b))hud();
}
function rackCommit112(e){
 const b=e.target;spoil();if(!homesteadReach111(b)||b.k!=='rack'||b.batch!==e.batch)return false;
 if(!e.batch){
  const raw=e.raw??'meat';
  if(!Preserve136.source(raw)||!has(raw,e.count))return false;
  const q=Drying112.plan(s.freshness[raw],e.count,s.t,raw);if(!q)return false;
  // Never spend food which will expire before completion, including contact delays.
  if(q.portions.some(x=>x<=q.ready)){notice('Nguyên liệu sắp hỏng, hãy dùng hoặc nấu trước.');return false}
  const ok=inventoryTxn111(()=>{consume(raw,e.count);b.batch=q},()=>b.batch=null);
  if(ok)notice('Đang hong '+e.count+' '+names[raw]+' · '+Math.ceil(q.ready-s.t)+' giây');return ok;
 }
 const q=e.batch,raw=Preserve136.from(q),def=Preserve136.source(raw);
 if(!def||s.t<q.ready)return false;
 const out=Drying112.pickup(q,s.inv,Math.max(slots(),bagCapacity100()),s.t,slots,FOOD[raw],FOOD[def.out]);
 if(!out.length){notice('Túi đầy · thực phẩm vẫn ở giàn.');return false}
 const rest=Drying112.remainder(q,out.length);
 const ok=inventoryTxn111(()=>{for(const v of out){add(v.k);if(FOOD[v.k])s.freshness[v.k][s.freshness[v.k].length-1]=v.exp}b.batch=rest},()=>b.batch=q);
 if(ok)notice('Đã thu '+out.length+' phần'+(rest?' · còn '+Drying112.portions(rest).length+' trên giàn':''));return ok;
}
