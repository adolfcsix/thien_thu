const Drying112=(()=>{
 const portions=q=>q?.portions?[...q.portions]:q?[q.exp]:[];
 function valid(q,t){
  if(q===null)return true;
  if(!q||typeof q!=='object'||!Number.isFinite(q.exp)||q.exp<0||!Number.isFinite(q.ready)||q.ready<0)return false;
  const k=Preserve136.from(q);if(!Preserve136.source(k))return false;
  // Old one-cut meat batches used {exp,ready}; never interpret those as another crop.
  if(q.portions===undefined)return q.raw===undefined&&q.ready<=t+45.1;
  const a=q.portions;
  return Array.isArray(a)&&a.length>=1&&a.length<=3&&a.every((x,i)=>Number.isFinite(x)&&x>=0&&(!i||x>=a[i-1]))&&q.exp===a[0]&&q.ready<=t+Preserve136.seconds(k,3)+.1;
 }
 function plan(raw,n,t,k='meat'){
  if(!Preserve136.source(k)||!Array.isArray(raw)||!Number.isInteger(n)||n<1||n>3||!Number.isFinite(t))return null;
  const a=[...raw].sort((a,b)=>a-b).slice(0,n);
  if(a.length!==n||a.some(x=>!Number.isFinite(x)||x<=t))return null;
  const q={exp:a[0],ready:t+Preserve136.seconds(k,n),portions:a};
  if(k!=='meat')q.raw=k;return q;
 }
 function outcome(q,stamp,t,rawLife,dryLife){
  const k=Preserve136.from(q),def=Preserve136.source(k);
  if(!def)return {k:'rot',exp:0};
  const ratio=q.portions?Math.max(.2,Math.min(1,(stamp-q.ready)/rawLife)):1,exp=q.ready+dryLife*ratio;
  return {k:stamp<=q.ready||exp<=t?'rot':def.out,exp};
 }
 function pickup(q,inv,cap,t,slotCount,rawLife,dryLife){
  if(!q||t<q.ready)return [];
  const next={...inv},out=[];for(const stamp of portions(q)){const v=outcome(q,stamp,t,rawLife,dryLife);next[v.k]=(next[v.k]||0)+1;if(slotCount(next)>cap)break;out.push(v)}return out;
 }
 function remainder(q,used){
  const rest=portions(q).slice(used);return rest.length?{...q,exp:rest[0],portions:rest}:null;
 }
 return {portions,valid,plan,outcome,pickup,remainder};
})();
