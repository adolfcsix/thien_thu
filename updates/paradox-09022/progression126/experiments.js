// A bounded, deterministic discovery book; no random or arbitrary item generation.
const EXPERIMENT126=Object.freeze({
 hearthMedley:{station:'pot',name:'Hầm hoàng hôn',materials:{crop:1,mushroom:1,berry:1,water:1},days:3,stats:[50,8,10],art:'foreststew'},
 wildConserve:{station:'pot',name:'Mứt thảo quả',materials:{berry:2,herb:1,water:1},days:7,stats:[34,7,10],art:'berrypreserve'},
 trailBiscuit:{station:'pot',name:'Bánh dã lương',materials:{crop:1,jerky:1,herb:1,water:1},days:5,stats:[59,9,8],art:'fieldcake'},
 moonInfusion:{station:'pot',name:'Trà nấm ánh trăng',materials:{mushroom:1,herb:1,water:2},days:3,stats:[18,7,25],art:'flowertea'},
 braidedMantle:{station:'workbench',name:'Áo bện sợi rừng',materials:{grass:2,shedfiber:1,rope:1},gear:{slot:'clothing',warm:9,dry:.55},uses:80,art:'woolwrap'},
 barkGuard:{station:'workbench',name:'Giáp vỏ đan',materials:{wood:2,rope:1,shedfiber:1,stone:1},gear:{slot:'armor',block:.48},uses:115,art:'armor'}
});
for(const [k,r] of Object.entries(EXPERIMENT126)){names[k]=r.name;recipes[k]=r.materials;TECH.push(k);items[k]=r.gear?{max:1,uses:r.uses}:{max:10};if(r.gear){GEAR[k]=r.gear;TOOLS.push(k)}else{FOOD[k]=DAY*r.days;FOOD_STATS[k]=r.stats}}
const recipeVisible126=k=>!Object.hasOwn(EXPERIMENT126,k)||s.known.includes(k);
function experimentStation126(type){const b=type==='pot'?kitchenPot102():type==='workbench'?nearBuild('workbench'):null;return b&&homesteadReach111(b,type==='pot'?79:48)?b:null}
function experimentMatch126(type,materials){
 const entries=Object.entries(materials),total=entries.reduce((a,[,n])=>a+n,0);
 if(total<2||total>5||entries.some(([k,n])=>!items[k]||items[k].uses||!Number.isInteger(n)||n<1))return null;
 return Object.keys(EXPERIMENT126).find(k=>{const r=EXPERIMENT126[k];return r.station===type&&entries.length===Object.keys(r.materials).length&&entries.every(([m,n])=>r.materials[m]===n)})||null;
}
let experimentOpen126=false,experimentMaterials126={},experimentStatus126='',experimentKey126='';
function experimentCommit126(e){
 const k=e.key,r=EXPERIMENT126[k];if(!r||experimentMatch126(r.station,e.materials)!==k||!checkStorage()||storageBlocked)return false;
 spoil();const b=experimentStation126(r.station);
 if(!b||b.id!==e.station||!cost(r.materials)||!craftFits100(k,1)||r.station==='pot'&&(b.cook102||!has('wood')))return false;
 const discovered=!s.known.includes(k);let ok;
 if(r.station==='pot'){const f=mealFresh102(k,1),ready=s.t+Talents98.cookTime(k,1);ok=kitchenTxn102(b,()=>{for(const [m,n] of Object.entries(r.materials))consume(m,n);consume('wood');b.cook102={k,n:1,started:s.t,ready,exp:[ready+FOOD[k]*f[0]]};if(discovered)s.known.push(k)})}
 else {const before=gearTxn();for(const [m,n] of Object.entries(r.materials))consume(m,n);add(k,1);if(discovered)s.known.push(k);ok=save();if(!ok)gearUndo(before)}
 if(ok){experimentMaterials126={};experimentStatus126=(discovered?'Phát hiện công thức: ':'Đã chế thử: ')+names[k]+(r.station==='pot'?' · Đợi món chín.':' · Đã đưa vào túi.');craftState95='';notice(experimentStatus126)}else experimentStatus126='Chưa lưu được. Nguyên liệu được giữ lại.';
 experimentRender126(true);return ok;
}
function experimentStart126(){
 if(busy100())return;
 spoil();const type=$('experimentStation126').value,materials={...experimentMaterials126},k=experimentMatch126(type,materials),b=experimentStation126(type);
 if(!b)experimentStatus126='Hãy đến gần đúng trạm chế tạo.';
 else if(type==='pot'&&(b.cook102||!has('wood')))experimentStatus126='Cần bếp trống và 1 gỗ làm nhiên liệu.';
 else if(!cost(materials))experimentStatus126='Nguyên liệu trong túi đã thay đổi.';
 else if(!k)experimentStatus126='Chưa tìm ra công thức. Nguyên liệu được giữ lại.';
 else if(!craftFits100(k,1))experimentStatus126='Túi không đủ chỗ.';
 else if(beginInteraction105('craft',{key:k,quantity:1,station:b.id,experiment:true,materials},b))experimentStatus126='Đang chế thử…';
 experimentRender126(true);
}
function experimentRender126(force=false){
 if(!experimentOpen126||!$('experimentPanel126'))return;
 const type=$('experimentStation126').value||'pot',b=experimentStation126(type),itemsIn=Object.keys(s.inv).filter(k=>s.inv[k]>0&&items[k]&&!items[k].uses&&!BUILD[k]&&!['fire','science'].includes(k)),total=Object.values(experimentMaterials126).reduce((a,n)=>a+n,0),count=Object.keys(EXPERIMENT126).filter(k=>s.known.includes(k)).length;
 const sig=JSON.stringify([type,b?.id,!!b?.cook102,busy100(),experimentMaterials126,itemsIn.map(k=>s.inv[k]),itemsIn,experimentStatus126,count]);
 if(!force&&sig===experimentKey126)return;experimentKey126=sig;
 const select=$('experimentMaterial126'),old=select.value;select.replaceChildren();for(const k of itemsIn){const opt=document.createElement('option');opt.value=k;opt.textContent=names[k]+' · '+(s.inv[k]||0);select.append(opt)}if(itemsIn.includes(old))select.value=old;
 $('experimentAdd126').disabled=total>=5||!itemsIn.length||busy100();
 $('experimentRun126').disabled=!b||total<2||!cost(experimentMaterials126)||busy100()||(type==='pot'&&(!!b.cook102||!has('wood')));
 $('experimentHint126').textContent=type==='pot'?'Bếp trống, 1 gỗ; thử kết hợp củ, quả, nấm, thảo mộc hoặc nước.':'Đứng sát bàn thợ; thử sợi, dây, gỗ và khoáng vật.';
 $('experimentCount126').textContent=count+'/6 công thức bí mật · '+total+'/5 nguyên liệu';
 $('experimentStatus126').textContent=experimentStatus126||(!b?'Chưa đến gần trạm.':'Chọn ít nhất 2 nguyên liệu trong túi.');
 const list=$('experimentSlots126');list.replaceChildren();for(const [k,n] of Object.entries(experimentMaterials126)){const row=el125('button',undefined,'experimentSlot126');row.type='button';row.append(worldIcon99(k),el125('span',names[k]+' ×'+n+' · −'));row.onclick=()=>{if(--experimentMaterials126[k]===0)delete experimentMaterials126[k];experimentStatus126='';experimentRender126(true)};list.append(row)}
}
function experimentMode126(on,refresh=true){
 experimentOpen126=on;const root=$('craft'),panel=$('experimentPanel126');if(!panel)return;
 panel.hidden=!on;$('craftList95').hidden=on;$('craftRecipeMode126').setAttribute('aria-pressed',String(!on));$('craftExperimentMode126').setAttribute('aria-pressed',String(on));
 for(const el of root.querySelectorAll('.craftFilters95,.craftSearchRow100,.research95'))el.hidden=on;
 if(on)$('craftMat100').hidden=true;else $('craftMat100').hidden=!craftMat100;
 craftState95='';if(refresh)refreshCraft95(true);
}
function experimentInit126(){
 $('craftRecipeMode126').onclick=()=>experimentMode126(false);$('craftExperimentMode126').onclick=()=>experimentMode126(true);
 $('experimentStation126').onchange=()=>{experimentMaterials126={};experimentStatus126='';experimentRender126(true)};
 $('experimentAdd126').onclick=()=>{const k=$('experimentMaterial126').value,n=experimentMaterials126[k]||0;if(items[k]&&!items[k].uses&&has(k,n+1)&&Object.values(experimentMaterials126).reduce((a,n)=>a+n,0)<5){experimentMaterials126[k]=n+1;experimentStatus126='';experimentRender126(true)}};
 $('experimentClear126').onclick=()=>{experimentMaterials126={};experimentStatus126='';experimentRender126(true)};$('experimentRun126').onclick=experimentStart126;
}
