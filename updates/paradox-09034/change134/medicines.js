// S0.90.34 — a closed, original in-game apothecary registry. No real-world remedy claims.
const Medicine134=(()=>{
 const herbs=Object.freeze({
  silverleaf:{name:'Lá bạc sương',where:'Đồng cỏ và bìa rừng',desc:'Dược liệu khô dùng pha trà thanh sương và thuốc giải.',renew:2},
  amberroot:{name:'Rễ hổ phách',where:'Vùng đá và rừng khô',desc:'Dược liệu khô dùng chế thuốc hồi sức, thuốc giải và thuốc giữ ấm.',renew:3},
  violetbloom:{name:'Hoa tĩnh tâm',where:'Rừng sâu và vùng đất ẩm',desc:'Dược liệu khô dùng pha thuốc an thần và thuốc giải nhiệt.',renew:3}
 });
 const formula=Object.freeze({
  silverTea:{name:'Trà thanh sương',materials:{silverleaf:1,water:1},seconds:8,days:3,stats:[0,0,0],relief:65,exposure:65,desc:'Giảm bệnh nhẹ và nguy cơ tiêu hóa.'},
  clearAntidote:{name:'Thuốc giải thanh độc',materials:{silverleaf:2,amberroot:1,water:1},seconds:16,days:5,stats:[0,0,0],relief:180,exposure:100,research:true,desc:'Thuốc giải mạnh; loại bỏ bệnh đường ruột hiện tại nếu còn tươi.'},
  rootTonic:{name:'Tinh chất hồi sức',materials:{amberroot:1,crop:1,water:1},seconds:12,days:4,stats:[0,22,0],desc:'Hồi máu khi bị thương; không giải bệnh đường ruột.'},
  violetElixir:{name:'Dược tĩnh tâm',materials:{violetbloom:1,berry:1,water:1},seconds:11,days:4,stats:[0,0,28],desc:'Phục hồi tinh thần; không hồi máu hoặc độ no.'},
  warmBrew:{name:'Dược giữ ấm',materials:{amberroot:1,silverleaf:1,water:1},seconds:10,days:4,stats:[0,0,0],thermal:8,desc:'Chỉ dùng khi thân nhiệt dưới 18°; tăng tối đa 8°.'},
  coolDraft:{name:'Dược thanh nhiệt',materials:{violetbloom:1,silverleaf:1,water:1},seconds:10,days:4,stats:[0,0,0],thermal:-7,desc:'Chỉ dùng khi thân nhiệt trên 37°; giảm tối đa 7°.'}
 });
 const is=k=>Object.hasOwn(formula,k),isHerb=k=>Object.hasOwn(herbs,k);
 const dose=(k,q)=>q>0&&is(k)?Math.round((formula[k].relief||0)*q):0;
 const exposure=(k,q)=>q>0&&is(k)?Math.round((formula[k].exposure||0)*q):0;
 function thermal(v,k,q=1){const n=formula[k]?.thermal||0;if(!q||!n||!Number.isFinite(v.bodyTemp))return 0;if(n>0&&v.bodyTemp<18)return Math.min(33-v.bodyTemp,n*q);if(n<0&&v.bodyTemp>37)return Math.max(33-v.bodyTemp,n*q);return 0}
 function effect(k,q=1){const f=formula[k];if(!f||!q)return '';if(f.relief)return 'Thuốc giải · giảm '+dose(k,q)+'s bệnh, '+exposure(k,q)+' nguy cơ';if(f.thermal)return (f.thermal>0?'Dược giữ ấm · +':'Dược thanh nhiệt · −')+(Math.abs(f.thermal)*q).toFixed(1)+'° khi cần';return 'Dược phẩm · '+f.desc}
 // Exactly one extra plant in a selected chunk; never change existing procedural resource IDs.
 function patch(cx,cy,arr,hash,biome,size=4096,chunk=256){
  if(cx===8&&cy===8){
   for(const [i,x,y] of [[0,size/2+84,size/2+9],[1,size/2+19,size/2+91]]){
    if(!arr.some(o=>Math.hypot(o.x-x,o.y-y)<22))arr.push({id:'med134:start:'+i,k:'silverleaf',x,y});
   }
   return arr;
  }
  if(hash(cx,cy,13401)>.76)return arr;
  for(let i=0;i<4;i++){
   const x=cx*chunk+25+hash(cx,cy,13410+i*2)*(chunk-50),y=cy*chunk+25+hash(cx,cy,13411+i*2)*(chunk-50);
   if(Math.hypot(x-size/2,y-size/2)<115||arr.some(o=>Math.hypot(o.x-x,o.y-y)<(o.k==='tree'||o.k==='rock'?32:22)))continue;
   const b=biome(x,y),k=b===3||b===5?'amberroot':b===1||b===4?'violetbloom':'silverleaf';
   arr.push({id:'med134:'+cx+','+cy,k,x,y});break;
  }
  return arr;
 }
 return Object.freeze({herbs,formula,is,isHerb,dose,exposure,thermal,effect,patch});
})();
