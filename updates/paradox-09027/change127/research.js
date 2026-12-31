// Knowledge is separate from the discovery registry. Notes never unlock a recipe.
const RESEARCH127=Object.freeze({
 hearthMedley:['Bữa hầm cân bằng','Món nóng kết hợp rau củ và quả rừng.','crop','mushroom'],
 wildConserve:['Dự trữ dài ngày','Quả và thảo mộc có thể giữ thành món dự trữ.','berry','herb'],
 trailBiscuit:['Khẩu phần đường xa','Một phần khô giàu năng lượng từ vườn và bãi săn.','jerky','crop'],
 moonInfusion:['Hồi phục tinh thần','Nước pha với nấm và thảo mộc.','mushroom','water'],
 braidedMantle:['Sợi rừng chống mưa','Vải bện từ cỏ, sợi tự nhiên và dây.','shedfiber','grass'],
 barkGuard:['Giáp gỗ mềm','Gỗ kết hợp sợi để tạo lớp bảo vệ.','wood','rope'],
 rootBerryCompote:['Thu hoạch ngọt','Củ rừng kết hợp quả mọng và vị thảo mộc.','crop','berry'],
 truffleTravelSoup:['Bữa ăn từ trang trại','Nấm đất và thực phẩm đã chế biến có thể tạo bữa ăn bổ dưỡng.','earthtruffle','jerky'],
 sageDewTea:['Nước sương thảo mộc','Pha đậm thảo mộc trong nước sương với vị quả.','herb','water'],
 reedMantle:['Lớp chắn mưa nhẹ','Lớp sợi dày với khung vật liệu thực vật.','grass','rope'],
 winterLiner:['Lớp lót mùa đông','Sợi từ vật nuôi tạo lớp cách nhiệt.','shedfiber','rope'],
 stoneWeave:['Giáp đan khoáng vật','Đá và khung gỗ được liên kết bằng vật liệu bền.','stone','flint']
});
const researchLevel127=(v,k)=>Object.hasOwn(v.research27||{},k)?v.research27[k]:0;
function researchValid127(v){
 const a=v.research27;if(a===undefined)return true;
 return !!a&&typeof a==='object'&&!Array.isArray(a)&&Object.keys(a).length<=Object.keys(RESEARCH127).length&&Object.entries(a).every(([k,n])=>Object.hasOwn(RESEARCH127,k)&&Number.isInteger(n)&&n>=1&&n<=2);
}
function researchCost127(k,level,hasTalent=Talents98.has){
 const station=EXPERIMENT126[k]?.station;
 if(!station||![0,1].includes(level))return null;
 if(level===0)return hasTalent('dualStudy')?{twig:1}:{twig:1,grass:1};
 return {wood:1,grass:(station==='pot'?hasTalent('kitchen'):hasTalent('repairPro'))?1:2};
}
function researchDesk127(){
 if(underground())return null;
 let best=null,dist=88;
 for(const f of s.stations){const d=Math.hypot(f.x-s.x,f.y-s.y);if(d<=dist&&lineClear(s.x,s.y,f.x,f.y)){best=f;dist=d}}
 if(best)return best;
 const forge=nearBuild('forge');return forge&&homesteadReach111(forge,78)?forge:null;
}
function researchHint127(k,level=researchLevel127(s,k)){
 const meta=RESEARCH127[k],r=EXPERIMENT126[k];if(!meta||!r)return '';
 if(s.known.includes(k))return 'Đã phát hiện: '+Object.entries(r.materials).map(([m,n])=>n+' '+names[m]).join(' · ');
 if(!level)return 'Nghiên cứu để mở manh mối; vẫn có thể tự thử trước.';
 const n=Object.values(r.materials).reduce((a,b)=>a+b,0);
 const first=meta[1]+' Tổng '+n+' đơn vị, '+Object.keys(r.materials).length+' loại.';
 return level===1?first:first+' Đã xác định: '+[meta[2],meta[3]].map(m=>r.materials[m]+' '+names[m]).join(' · ')+'.';
}
function researchCodex127(){
 return Object.entries(RESEARCH127).map(([k,m],i)=>{
  const r=EXPERIMENT126[k],known=s.known.includes(k),level=researchLevel127(s,k);
  return {key:known?k:'study-'+(i+1),icon:known?k:r.station==='pot'?'pot':'workbench',name:known?r.name:m[0],kind:known?'Đã khám phá':level?'Ghi chép '+level+'/2':'Chưa nghiên cứu',detail:researchHint127(k,level),stats:[r.station==='pot'?'Bếp hầm · 1 gỗ nhiên liệu':'Bàn thợ',known?'Có trong danh mục công thức':'Thử nghiệm để hoàn tất']};
 });
}
let researchChoice127='',researchStatus127='',researchKey127='';
function researchReset127(){researchChoice127='';researchStatus127='';researchKey127='';}
function researchCommit127(e){
 const k=e.key,level=researchLevel127(s,k),desk=researchDesk127(),price=researchCost127(k,level);
 if(!Object.hasOwn(RESEARCH127,k)||s.known.includes(k)||level!==e.level||!price||!desk||desk!==e.desk||!cost(price)||!checkStorage()||storageBlocked){researchStatus127='Chưa nghiên cứu: kiểm tra trạm, nguyên liệu và bản lưu.';researchRender127(true);return false}
 const before=gearTxn(),notes={...s.research27};
 for(const [m,n] of Object.entries(price))consume(m,n);
 s.research27={...notes,[k]:level+1};
 const ok=save();
 if(!ok){gearUndo(before);s.research27=notes;researchStatus127='Không lưu được ghi chép; đã giữ nguyên vật liệu.'}
 else {researchStatus127='Đã ghi manh mối '+(level+1)+'/2.';notice(researchStatus127)}
 researchRender127(true);return ok;
}
function researchStart127(){
 if(busy100())return;
 const k=researchChoice127,level=researchLevel127(s,k),desk=researchDesk127(),price=researchCost127(k,level);
 if(!Object.hasOwn(RESEARCH127,k)||s.known.includes(k)||!price)researchStatus127='Chủ đề đã hoàn tất.';
 else if(!desk)researchStatus127='Đến bàn nghiên cứu hoặc lò hắc tinh.';
 else if(!cost(price))researchStatus127='Thiếu vật liệu ghi chép.';
 else if(beginInteraction105('craft',{research:true,key:k,level,desk},desk))researchStatus127='Đang nghiên cứu…';
 researchRender127(true);
}
function researchFeedback127(type,materials){
 const k=researchChoice127,r=EXPERIMENT126[k];
 if(!r||r.station!==type||s.known.includes(k)||!researchLevel127(s,k))return '';
 const total=Object.values(r.materials).reduce((a,b)=>a+b,0),shared=Object.entries(materials).reduce((a,[m,n])=>a+Math.min(n,r.materials[m]||0),0);
 return ' Chủ đề đang theo dõi: '+shared+'/'+total+' đơn vị phù hợp.';
}
function researchRender127(force=false){
 if(!experimentOpen126||!$('researchProject127'))return;
 const type=$('experimentStation126').value||'pot',keys=Object.keys(RESEARCH127).filter(k=>EXPERIMENT126[k].station===type);
 if(!keys.includes(researchChoice127))researchChoice127=keys.find(k=>!s.known.includes(k))||keys[0];
 const k=researchChoice127,level=researchLevel127(s,k),known=s.known.includes(k),desk=researchDesk127(),price=researchCost127(k,level),busy=busy100();
 if(researchStatus127==='Đang nghiên cứu…'&&!busy)researchStatus127='Đã dừng nghiên cứu; vật liệu chưa bị tiêu hao.';
 const sig=JSON.stringify([type,k,keys.map(q=>[researchLevel127(s,q),s.known.includes(q)]),!!desk,price&&Object.entries(price).map(([m,n])=>[s.inv[m]||0,n]),busy,researchStatus127]);
 if(!force&&sig===researchKey127)return;researchKey127=sig;
 const sel=$('researchProject127'),old=sel.value;
 const listKey=JSON.stringify([keys,keys.map(q=>s.known.includes(q))]);
 if(sel.dataset.key127!==listKey){sel.dataset.key127=listKey;sel.replaceChildren();for(const q of keys){const opt=document.createElement('option');opt.value=q;opt.textContent=s.known.includes(q)?EXPERIMENT126[q].name+' ✓':RESEARCH127[q][0];sel.append(opt)}}
 if(sel.value!==k)sel.value=k;
 $('researchHint127').textContent=researchHint127(k,level);
 $('researchLevel127').textContent=known?'Đã khám phá':'Manh mối '+level+'/2';
 const btn=$('researchStudy127');btn.disabled=known||!price||!desk||!cost(price)||busy||storageBlocked||storageConflict||saveError;
 btn.textContent=known?'Đã khám phá':level===2?'Đủ manh mối':'Ghi chép '+(level+1)+' · '+Object.entries(price).map(([m,n])=>n+' '+names[m]).join(' + ');
 $('researchStatus127').textContent=researchStatus127||(!desk&&!known&&level<2?'Cần gần bàn nghiên cứu hoặc lò hắc tinh.':!known&&price&&!cost(price)?'Thiếu vật liệu ghi chép.':'');
}
function researchInit127(){
 $('researchProject127').onchange=()=>{researchChoice127=$('researchProject127').value;researchStatus127='';researchRender127(true)};
 $('researchStudy127').onclick=researchStart127;
}
function treePath127(key){
 const all=Talents98.branches.flatMap(b=>b.nodes),seen=new Set(),missing=[];
 function visit(k){if(seen.has(k))return;seen.add(k);const n=all.find(n=>n[0]===k);if(!n)return;for(const p of n[4])visit(p);if(!Talents98.has(k))missing.push(n)}
 visit(key);const required=missing.reduce((a,n)=>a+n[5],0),available=Talents98.state().available;
 return {required,available,missing:missing.map(n=>n[1]),after:available-required};
}
function treePathRender127(k){
 const p=treePath127(k),box=$('treePath127');box.replaceChildren();
 if(!p.required){box.append(el125('span','Đã hoàn thành đường mở.'));return}
 box.append(el125('strong','Đường mở còn '+p.required+' điểm'),el125('span',p.missing.join(' → ')),el125('small',p.after>=0?'Đủ tổng điểm cho đường mở · còn '+p.after:'Cần kiếm thêm '+(-p.after)+' điểm'));
}
