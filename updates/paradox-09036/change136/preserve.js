// Original food preservation. Registry is static; no new simulation clocks.
const Preserve136=(()=>{
 const sources=Object.freeze({
  meat:{out:'jerky',seconds:45},
  berry:{out:'driedBerry',seconds:35},
  crop:{out:'driedRoot',seconds:40}
 });
 const products=Object.freeze({
  driedBerry:{name:'Quả sấy',days:9,stats:[14,0,3],desc:'Hong quả mọng tại giàn; an toàn, để được lâu hơn nhưng ít no hơn quả tươi.',source:'berry'},
  driedRoot:{name:'Củ hong',days:12,stats:[21,2,0],desc:'Hong củ tại giàn; khẩu phần no lâu, an toàn và dễ mang theo.',source:'crop'},
  trailPorridge:{name:'Cháo củ quả khô',days:4,stats:[46,6,8],desc:'Nấu củ hong và quả sấy với nước; cần bếp và 1 gỗ.',materials:{driedRoot:1,driedBerry:1,water:1}},
  trailMix:{name:'Gói lương khô',days:8,stats:[38,3,5],desc:'Gói quả sấy và củ hong thành một khẩu phần gọn; chế tạo trực tiếp.',materials:{driedRoot:1,driedBerry:1}}
 });
 const source=k=>typeof k==='string'&&Object.hasOwn(sources,k)?sources[k]:null;
 const product=k=>typeof k==='string'&&Object.hasOwn(products,k)?products[k]:null;
 const from=q=>q?.raw===undefined?'meat':q.raw;
 const seconds=(k,n)=>source(k)?source(k).seconds+(n-1)*5:Infinity;
 // UI checks only the oldest portion and inventory when a rack is nearby; actual plan rechecks at contact.
 function availability(v,k){
  const n=Math.min(3,v.inv[k]||0),a=v.freshness[k]||[];
  let first=Infinity;for(const exp of a)if(exp<first)first=exp;
  if(!source(k)||!n||a.length<n)return {n:0,one:false,batch:false,old:false};
  return {n,one:first>v.t+seconds(k,1),batch:n>1&&first>v.t+seconds(k,n),old:first<=v.t+seconds(k,1)};
 }
 function pantryMatch(k,mode){
  if(!Object.hasOwn(FOOD,k))return false;
  return mode==='all'||(mode==='medicine'?Medicine134.is(k):mode==='food'&&!Medicine134.is(k));
 }
 function pantryStock(b){
  let food=0,medicine=0;
  for(const a of b.store)if(Object.hasOwn(FOOD,a.k)){if(Medicine134.is(a.k))medicine+=a.n;else food+=a.n}
  return {food,medicine};
 }
 return Object.freeze({sources,products,source,product,from,seconds,availability,pantryMatch,pantryStock});
})();
