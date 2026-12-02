const BossReferenceArt=(()=>{
 const sheets=__BOSS_SHEETS__;
 const assets=new Map(),cache=new Map();
 const ready=Promise.all(Object.entries(sheets).map(async ([uri,names])=>{
  const image=new Image();
  image.src=uri;
  try{await image.decode();}catch{return;}
  for(const [tile,name] of names.entries()){
   const [key,phase]=Array.isArray(name)?name:[name,null];
   const phases=phase===null?null:[phase].flat();
   assets.set(key,{image,tile,phases});
  }
 }));
 function draw(name,phase,pose,time,motion){
  const asset=assets.get(name);
  if(!asset||(asset.phases&&!asset.phases.includes(phase)))return null;
  const tick=Math.floor(Math.max(0,time)*14)%16;
  const wind=Math.round((motion?.u??1)*8)/8,release=Math.round((motion?.r??0)*8)/8;
  const key=[name,phase,pose,tick,wind,release].join('/');
  if(cache.has(key))return cache.get(key);
  const W=192,H=216,out=document.createElement('canvas');
  out.width=W;out.height=H;
  const c=out.getContext('2d');
  const walk=pose==='walk',hurt=pose==='hit'||pose==='hurt',attack=pose==='strike',charge=pose==='wind',recover=pose==='recover';
  const t=tick/16*Math.PI*2,v=Math.sin(t);
  const load=charge?wind:0,push=attack?(1-release*.42):recover?(1-release)*.24:0;
  const stretch=1+.012*v-.058*load+.028*push-(hurt?.04:0);
  const lift=walk?-Math.abs(v)*9:0;
  const {image,tile}=asset,sx=tile%4*W,sy=Math.floor(tile/4)*H;
  c.imageSmoothingEnabled=true;
  c.imageSmoothingQuality='high';
  // Drive the upper and lower body from the same profile. The feet stay on the combat pivot.
  for(let y=0;y<H;y+=12){
   const u=1-y/H;
   const lean=u*u*(push*23-load*14-(hurt?13:0)+(walk?5:0));
   const step=walk?v*Math.sin(u*Math.PI*2)*5:0;
   const width=1+.05*(load+push)*Math.sin(Math.PI*u);
   c.drawImage(image,sx,sy+y,W,Math.min(13,H-y),Math.round(96*(1-width)+lean+step),
     Math.round(H+(y-H)*stretch+lift),W*width,Math.ceil(13*stretch));
  }
  const sprite=Art198.finish(out,96,108);
  if(cache.size>=64)cache.delete(cache.keys().next().value);
  cache.set(key,sprite);
  return sprite;
 }
 return {draw,ready};
})();
