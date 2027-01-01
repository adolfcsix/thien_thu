// Read-only view of the surface settlement. No tick, timers, save-schema change, or off-screen simulation.
const Camp138=(()=>{
 const floor=x=>Math.floor(Number(x)||0),remaining=(d,t)=>Math.max(0,Math.ceil(d-t));
 function report(v,api){
  const rows=[],counts={ready:0,working:0,care:0,storage:0};
  for(const b of v.buildings){
   const def=api.build[b.k];if(!def||b.hp<=0)continue;
   const r={b,name:api.name[b.k]||b.k,ready:false,working:false,care:false,storage:false,detail:[],warnings:[],health:Math.ceil(100*b.hp/def.hp)};
   const warn=x=>{r.care=true;r.warnings.push(x)},line=x=>r.detail.push(x),batch=(q,n,label,spoiled)=>{if(!q)return;line(n+' '+label);if(q.ready<=v.t){r.ready=true;if(spoiled)warn(spoiled+' phần đã hỏng')}else{r.working=true;line('Còn '+remaining(q.ready,v.t)+' giây')}};
   if(b.hp<def.hp){const q=api.repair(b);warn('Độ bền '+r.health+'% · cần '+q.units+' '+(api.name[q.material]||q.material))}
   if(api.storage(b.k)){r.storage=true;const q=api.stock(b);line(b.store.length+'/'+api.capacity(b)+' ô · '+q.total+' vật phẩm');if(q.expired)warn(q.expired+' phần đã hỏng');if(q.soon)warn(q.soon+' phần sắp hỏng')}
   else if(b.k==='plot'){
    line(b.planted?(api.name[b.cropKind||'crop']||'Cây trồng')+' · tăng trưởng '+floor(b.growth)+'%':'Đất trống');
    line('Ẩm '+floor(b.moisture)+'% · phân '+floor(b.nutrients)+'% · sâu '+floor(b.pest)+'%');
    if(b.planted){if(b.growth>=100){r.ready=true;line('Dự kiến '+api.yield(b)+' sản phẩm')}else r.working=true;if(b.moisture<25)warn('Thiếu nước');if(b.nutrients<25)warn('Thiếu chất dinh dưỡng');if(b.pest>=35)warn('Sâu bệnh')}
   }else if(b.k==='pot'){const q=b.cook102;if(q)batch(q,q.n,api.name[q.k]||q.k,q.exp.filter(x=>x<=v.t).length);else line('Bếp trống')}
   else if(b.k==='rack'){const q=b.batch;if(q){const a=api.dry(q,v.t);batch(q,a.n,a.name,a.spoiled)}else line('Giàn trống')}
   else if(b.k==='compostBin'){const q=b.compostBatch113;if(q)batch(q,q.n,'phân ủ',0);else line('Chưa ủ phân')}
   else if(b.k==='pen'){
    const animals=b.animals||[],stock=b.feedStock113||0,f=b.forage113||{},tr=f.truffle||[],manure=b.manure||0;
    line(animals.length+' vật nuôi · '+stock+'/9 thức ăn');if(animals.length)r.working=true;
    if(manure||f.fiber||tr.length){r.ready=true;line(manure+' phân · '+(f.fiber||0)+' sợi · '+tr.length+' nấm')}
    const livestock=b.livestock||animals.map(()=>({satiety:b.satiety??80,condition:b.condition??100}));
    const hungry=livestock.filter(a=>a.satiety<=45).length,weak=livestock.filter(a=>a.condition<75).length;
    if(hungry)warn(hungry+' con đang đói');if(weak)warn(weak+' con cần chăm sóc');if(animals.length&&!stock)warn('Hết thức ăn dự trữ');
    const rotten=tr.filter(x=>x<=v.t).length;if(rotten)warn(rotten+' nấm đã hỏng');
   }else if(b.k==='cistern'||b.k==='dew'){
    const water=floor(b.water);line(water+'/'+(b.k==='cistern'?6:3)+' nước');
    if(b.k==='cistern'){if(water>=1)r.working=true;else warn('Cần bổ sung nước')}else if(water>=1)r.ready=true;
   }else if(b.k==='trap'){if(b.catchAt){r.ready=true;if(b.catchAt+api.meatLife<=v.t)warn('Con mồi đã hỏng');else line('Có con mồi')}else if(b.bait){r.working=true;line('Đang chờ con mồi')}else warn('Cần đặt mồi')}
   if(!r.detail.length)line('Độ bền '+r.health+'%');
   for(const k of Object.keys(counts))if(r[k])counts[k]++;
   rows.push(r);
  }
  rows.sort((a,b)=>Number(b.care)-Number(a.care)||Number(b.ready)-Number(a.ready)||Number(b.working)-Number(a.working)||a.b.id-b.b.id);
  return {rows,counts};
 }
 function locate(v,b){const dx=b.x-v.x,dy=b.y-v.y,d=Math.hypot(dx,dy),names=['Đông','Đông Nam','Nam','Tây Nam','Tây','Tây Bắc','Bắc','Đông Bắc'];return {distance:Math.round(d/48),direction:d<=80?'Gần công trình':names[(Math.round(Math.atan2(dy,dx)/(Math.PI/4))+8)%8]}}
 function valid(mark,v,lookup){return !!mark&&mark.world===v&&mark.b.hp>0&&lookup(mark.b.id)===mark.b}
 function page(rows,filter,search,index,size=8){const a=rows.filter(r=>(filter==='all'||r[filter])&&(!search||search(r)));const pages=Math.max(1,Math.ceil(a.length/size)),p=Math.min(Math.max(0,index),pages-1);return {items:a.slice(p*size,(p+1)*size),pages,index:p,total:a.length}}
 return {report,locate,valid,page};
})();
let campTarget138=null,campPage138=0,campFilter138='all',campQuery138='';
function campAllowed138(){return !s.dead&&!storageBlocked&&!storageConflict&&!saveError}
function campCurrent138(){if(!campTarget138)return null;if(!campAllowed138()||!Camp138.valid(campTarget138,s,buildingByKey)){campTarget138=null;return null}return campTarget138.b}
function campReset138(){campTarget138=null;campPage138=0;campFilter138='all';campQuery138='';const e=$('campTracker138');if(e)e.hidden=true;const q=$('campSearch138');if(q)q.value='';const f=$('campFilter138');if(f)f.value='all'}
function campHUD138(){
 const e=$('campTracker138');if(!campTarget138){if(e&&!e.hidden)e.hidden=true;return}
 const b=campCurrent138();if(!b||lobbyOpen98||paused||leavingMode){e.hidden=true;return}
 const q=underground()?null:Camp138.locate(s,b);e.hidden=false;
 uiText95(e,'⌖ '+(names[b.k]||b.k)+' · '+(q?q.direction+(q.distance>1?' · ~'+q.distance+' ô':''):'Lên mặt đất')+' · ×');
}
function campMap138(rows,selected){
 const el=$('campMap138'),c=el.getContext('2d');if(!c)return;const w=el.width,h=el.height;
 c.clearRect(0,0,w,h);c.strokeStyle='#2b4136';c.lineWidth=1;
 for(let x=20;x<w;x+=35){c.beginPath();c.moveTo(x,0);c.lineTo(x,h);c.stroke()}for(let y=20;y<h;y+=35){c.beginPath();c.moveTo(0,y);c.lineTo(w,y);c.stroke()}
 const points=rows.map(r=>r.b);if(!underground())points.push({x:s.x,y:s.y});
 if(!points.length)return;
 let x0=Math.min(...points.map(p=>p.x)),x1=Math.max(...points.map(p=>p.x)),y0=Math.min(...points.map(p=>p.y)),y1=Math.max(...points.map(p=>p.y));
 const scale=Math.min((w-48)/Math.max(96,x1-x0),(h-48)/Math.max(96,y1-y0)),xy=p=>[w/2+(p.x-(x0+x1)/2)*scale,h/2+(p.y-(y0+y1)/2)*scale];
 if(selected&&!underground()){const [x,y]=xy(s),[a,b]=xy(selected);c.strokeStyle='#dec084';c.setLineDash([5,5]);c.beginPath();c.moveTo(x,y);c.lineTo(a,b);c.stroke();c.setLineDash([])}
 for(const r of rows){const [x,y]=xy(r.b);c.fillStyle=r.care?'#e6b879':r.ready?'#b5d8a1':'#7a9d9a';c.beginPath();c.arc(x,y,r.b===selected?7:4,0,Math.PI*2);c.fill();if(r.b===selected){c.strokeStyle='#f5e4bb';c.lineWidth=2;c.stroke()}}
 if(!underground()){const [x,y]=xy(s);c.fillStyle='#ede2b8';c.beginPath();c.moveTo(x,y-6);c.lineTo(x+5,y+5);c.lineTo(x-5,y+5);c.closePath();c.fill()}
}
function campRender138(){
 const report=Camp138.report(s,{build:BUILD,name:names,repair:repairQuote23,storage:storageKind,stock:storageSummary23,capacity:storageCap,yield:cropYield,meatLife:FOOD.meat,dry:(q,t)=>{const raw=Preserve136.from(q),def=Preserve136.source(raw),a=Drying112.portions(q);return {n:a.length,name:names[def.out],spoiled:q.ready<=t?a.filter(x=>Drying112.outcome(q,x,t,FOOD[raw],FOOD[def.out]).k==='rot').length:0}}});
 const selected=campCurrent138(),query=codexNorm124(campQuery138),p=Camp138.page(report.rows,campFilter138,query?r=>codexNorm124(r.name+' '+r.b.id+' '+r.detail.join(' ')+' '+r.warnings.join(' ')).includes(query):null,campPage138);
 campPage138=p.index;uiText95($('campCount138'),report.rows.length+' công trình trên mặt đất · '+report.counts.storage+' kho lưu trữ');
 uiText95($('campReady138'),String(report.counts.ready));uiText95($('campWorking138'),String(report.counts.working));uiText95($('campCare138'),String(report.counts.care));campMap138(report.rows,selected);
 const loc=selected&&!underground()?Camp138.locate(s,selected):null;
 uiText95($('campPin138'),!campAllowed138()?'Thế giới chưa sẵn sàng để ghim vị trí.':selected?'Đã ghim '+names[selected.k]+' #'+selected.id+(loc?' · '+loc.direction:' · trên mặt đất'):'Ghim một công trình để hiện chỉ dẫn khi vào thế giới.');$('campUnpin138').hidden=!selected;
 const list=$('campList138');list.replaceChildren();if(!p.items.length)list.append(el125('p',report.rows.length?'Không có công trình phù hợp.':'Chưa xây công trình nào. Xem công thức để bắt đầu.','campEmpty138'));
 for(const r of p.items){const row=el125('article',undefined,'campRow138');row.dataset.pinned=String(r.b===selected);const main=el125('div'),tags=el125('div',undefined,'campTags138');main.append(el125('h3',r.name+' #'+r.b.id),el125('p',r.detail.join(' · ')));if(r.ready)tags.append(el125('span','Sẵn thu'));if(r.working)tags.append(el125('span','Đang hoạt động','working'));if(r.care)tags.append(el125('span','Cần chăm sóc','care'));main.append(tags);if(r.warnings.length)main.append(el125('p',r.warnings.join(' · ')));const btn=el125('button',r.b===selected?'Bỏ ghim':'Ghim');btn.type='button';btn.dataset.campId=String(r.b.id);btn.disabled=!campAllowed138();btn.setAttribute('aria-pressed',String(r.b===selected));btn.setAttribute('aria-label',(r.b===selected?'Bỏ ghim ':'Ghim ')+r.name+' #'+r.b.id);btn.onclick=()=>{campTarget138=r.b===campCurrent138()?null:{world:s,b:r.b};campRender138();const next=$('campList138').querySelector('[data-camp-id="'+r.b.id+'"]');if(next)next.focus({preventScroll:true})};row.append(main,btn);list.append(row)}
 $('campPrev138').disabled=p.index===0;$('campNext138').disabled=p.index+1>=p.pages;uiText95($('campPage138'),(p.index+1)+'/'+p.pages+' · '+p.total+' mục');
}
function campInit138(){
 $('lobbyBaseTab138').onclick=()=>lobbySet98('base');$('campRecipes138').onclick=()=>{lobbySet98('codex');codexTab124('building')};
 $('campSearch138').oninput=e=>{campQuery138=e.target.value;campPage138=0;campRender138()};
 $('campFilter138').onchange=e=>{campFilter138=e.target.value;campPage138=0;campRender138()};
 $('campPrev138').onclick=()=>{campPage138--;campRender138()};$('campNext138').onclick=()=>{campPage138++;campRender138()};
 $('campUnpin138').onclick=()=>{campTarget138=null;campRender138()};$('campTracker138').onclick=()=>{campTarget138=null;campHUD138()};
}
