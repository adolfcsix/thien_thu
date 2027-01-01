function collectCook102(b){
 if(!b||b!==kitchenPot102()||busy100()||!b.cook102||!homesteadReach111(b))return false;
 const q=b.cook102;if(s.t<q.ready){notice('Món chưa chín.');return false}
 return beginInteraction105('cookCollect138',{target:b,batch:q,key:q.k},b);
}
function collectCookCommit138(e){
 const b=e.target,q=e.batch;
 if(!b||b.k!=='pot'||!homesteadReach111(b)||b.cook102!==q||!q||s.t<q.ready)return false;
 const exp=[...q.exp].sort((a,b)=>a-b),future={...s.inv};let n=0;const cap=Math.max(slots(),bagCapacity100());
 for(const t of exp){const k=t<=s.t?'rot':q.k;future[k]=(future[k]||0)+1;if(slots(future)>cap)break;n++}
 if(!n){notice('Túi đầy. Món vẫn ở bếp.');return false}
 const ok=kitchenTxn102(b,()=>{for(const t of exp.slice(0,n)){const k=t<=s.t?'rot':q.k;add(k);if(k===q.k)s.freshness[k][s.freshness[k].length-1]=t;selected=k}
 b.cook102=n===q.n?null:{...q,n:q.n-n,exp:exp.slice(n)};});
 if(ok)notice('Đã thu '+n+' món'+(n<q.n?' · còn trong bếp':''));
 return ok;
}
