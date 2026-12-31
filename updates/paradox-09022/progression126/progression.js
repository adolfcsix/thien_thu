const Talents98=(()=>{
 const node=(id,title,desc,art,requires=[],cost=1)=>[id,title,desc,art,requires,cost];
 const common=[
 {name:'Sinh tồn',tone:'sage',nodes:[node('ration','Tiết chế','Giảm 6% mức tiêu hao độ no cơ bản.','berry'),node('rest','Dưỡng sức','Tấm nghỉ dã hành hồi thêm 3 máu.','travelMat',['ration']),node('herbalCare','Dược thảo','Thuốc sơ cứu hồi thêm 4 máu.','salve',['ration']),node('recovery','Tĩnh dưỡng','Nghỉ dã hành hồi thêm 6 tinh thần.','herb',['rest','herbalCare'],2)]},
 {name:'Chiến đấu',tone:'ember',nodes:[node('strike','Kỹ thuật chiến đấu','Tăng 5% sát thương đòn đánh và chiêu Z.','spear'),node('focus','Tập trung','Kỹ năng K hồi chiêu trong 21 giây thay vì 24.','salve',['strike']),node('evade','Bước né','Giảm 1 độ no và 0,3 giây hồi chiêu né.','trailCloak',['strike']),node('counterMaster','Phản kích','Phản đòn đúng thời điểm tăng thêm 10% sát thương.','glyphSpear',['focus','evade'],2)]},
 {name:'Dã hành',tone:'gold',nodes:[node('harvest','Thạo nghề','Giảm 8% thời gian thu thập.','axe'),node('stride','Bước chân bền bỉ','Tăng 5% tốc độ di chuyển cơ bản.','trailCloak',['harvest']),node('lampCare','Ánh đèn','Đuốc và đèn sáng lâu hơn 20%.','lantern',['harvest']),node('stormCare','Đi qua bão','Giảm thêm 15% tốc độ bị ướt.','raincloak',['stride','lampCare'],2)]},
 {name:'Thợ thủ công',tone:'gold',nodes:[node('repairPro','Bảo dưỡng','Mỗi vật liệu sửa trang bị hồi thêm 10% độ bền tối đa.','workbench'),node('mason','Gia cố','Mỗi vật liệu sửa công trình hồi 45 thay vì 35 độ bền.','board',['repairPro']),node('kitchen','Bếp lành nghề','Giảm 15% thời gian nấu mỗi mẻ.','pot',['repairPro']),node('preserve','Giữ vị','Đồ chế biến giữ thêm tối đa 8% hạn bảo quản.','pantry',['mason','kitchen'],2)]}
 ];
 const tut={name:'Nhật · Nguyệt',tone:'gold',nodes:[node('dualStudy','Quan sát','Khảo sát V tăng bán kính lên 200 đơn vị khi dùng kỹ năng khảo sát.','crystal'),node('solarGuard','Nhật hộ','Hộ thân K kéo dài thêm 2 giây.','armor',['dualStudy']),node('lunarLure','Nguyệt dụ','Làm dịu V kéo dài 7 thay vì 5 giây.','berry',['dualStudy']),node('eclipse','Giao hòa','K giảm thêm 2 giây hồi chiêu.','relicshard',['solarGuard','lunarLure'],2)]};
 const chip={name:'Hình thái đào',tone:'ember',nodes:[node('peachHeal','Sinh khí đào','Hình thái hồi máu K hồi thêm 4 máu.','herb'),node('peachGuard','Đào hộ','Hình thái hộ thân K kéo dài thêm 2 giây.','armor',['peachHeal']),node('peachRush','Vũ điệu đào','Hình thái cơ động K kéo dài thêm 2 giây.','trailCloak',['peachHeal']),node('peachBalance','Điều hòa','K giảm thêm 2 giây hồi chiêu ở mọi hình thái.','relicshard',['peachGuard','peachRush'],2)]};
 const branchesFor=v=>[...common,v.characterId==='chip'?chip:tut];
 const sources=v=>{let n=0,bits=v.journey?.done||0;for(let i=0;i<12;i++)if(bits&(1<<i))n++;return [['Cột mốc',Math.floor(n/2),6],['Di tích mặt đất',Math.min(4,Math.floor(new Set(Array.isArray(v.ruins)?v.ruins:[]).size/4)),4],['Di vật hang',Math.min(3,[v.cave,...(Array.isArray(v.cave?.deep)?v.cave.deep:[])].filter(z=>z?.claimed).length),3],['Bí mật cổ',Number(!!v.archive?.claimed)+Number(!!v.circuit?.claimed)+Number(v.quest?.state==='done')+Number(!!v.echoHall?.claimed),4],['Chu kỳ sinh tồn',Math.max(0,Math.min(2,Number.isInteger(v.endgame?.years)?v.endgame.years:0)),2]]};
 const points=v=>sources(v).reduce((a,x)=>a+x[1],0);
 const nodesFor=v=>branchesFor(v).flatMap(b=>b.nodes);
 const spent=v=>(v.talents98||[]).reduce((acc,k)=>acc+(nodesFor(v).find(n=>n[0]===k)?.[5]||0),0);
 function valid(v){const a=v.talents98;if(a===undefined)return true;if(!Array.isArray(a)||a.length>20||new Set(a).size!==a.length)return false;const nodes=nodesFor(v);return a.every(k=>{const n=nodes.find(n=>n[0]===k);return n&&n[4].every(p=>a.includes(p))})&&spent(v)<=points(v)}
 const has=k=>s.talents98.includes(k);
 function state(){return {earned:points(s),spent:spent(s),available:points(s)-spent(s),unlocked:[...s.talents98],sources:sources(s)}}
 function can(k){const n=nodesFor(s).find(n=>n[0]===k);return !!n&&!has(k)&&state().available>=n[5]&&n[4].every(has)}
 function unlock(k){if(!lobbyOpen98||!paused||s.dead||!can(k))return false;const old=s.talents98;s.talents98=[...old,k];if(!save()){s.talents98=old;return false}return true}
 return {get branches(){return branchesFor(s)},valid,has,state,can,unlock,
 profile:p=>!s.talents98.length?p:({...p,hunger:p.hunger*(has('ration')?.94:1),gather:p.gather*(has('harvest')?.92:1),speed:p.speed*(has('stride')?1.05:1)}),
 damage:(n,counter=false)=>Math.round(n*(has('strike')?1.05:1)*(counter&&has('counterMaster')?1.1:1)),cooldown:()=>(has('focus')?21:24)-(has('eclipse')||has('peachBalance')?2:0),
 restHP:()=>Field96.hp+(has('rest')?3:0),restSan:()=>Field96.san+(has('recovery')?6:0),salveHP:()=>18+(has('herbalCare')?4:0),
 dodge:d=>has('evade')?{...d,cost:Math.max(0,d.cost-1),wait:Math.max(.2,d.wait-.3)}:d,light:n=>n*(has('lampCare')?1.2:1),wetRate:()=>has('stormCare')?.85:1,
 repairRatio:bench=>(bench?.6:.4)+(has('repairPro')?.1:0),buildRepair:()=>has('mason')?45:35,cookTime:(k,n)=>(COOK102[k]+(n-1)*3)*(has('kitchen')?.85:1),fresh:f=>Math.min(1,f+(has('preserve')?.08:0)),
 scanRadius:()=>has('dualStudy')?200:160,lureTime:()=>has('lunarLure')?7:5,guardTime:()=>6+(has('solarGuard')||has('peachGuard')?2:0),rushTime:()=>5+(has('peachRush')?2:0),healHP:()=>10+(has('peachHeal')?4:0)};
})();
