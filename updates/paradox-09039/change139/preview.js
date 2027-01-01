// Only the colored drawing preview is cached, never placeAt()/moveCommit114() validation.
// Re-evaluate when cursor/grid/actor/scene changes or after at most 0.1 simulation second.
const PlacementHint139=(()=>{
 let last=null;
 function reset(){last=null}
 function read(p,v,t,validator){
  if(!p){reset();return false}
  if(last&&last.p===p&&last.v===v&&last.k===p.k&&last.x===p.x&&last.y===p.y&&last.axis===p.axis&&last.count===v.buildings.length&&last.buildings===v.buildings&&last.px===v.x&&last.py===v.y&&t>=last.t&&t-last.t<.1)return last.ok;
  const ok=!!validator(p.k,p.x,p.y,p.axis);
  last={p,v,k:p.k,x:p.x,y:p.y,axis:p.axis,count:v.buildings.length,buildings:v.buildings,px:v.x,py:v.y,t,ok};return ok;
 }
 return {read,reset};
})();
