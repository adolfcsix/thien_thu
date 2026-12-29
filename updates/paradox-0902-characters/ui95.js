// Survival visual language & contextual reference. All gameplay authority
// stays in permitted()/craft()/useSelected()/existing skill handlers.
const ITEM_INFO95=Object.freeze({
 twig:'Nguyên liệu công cụ, đuốc và bẫy.',grass:'Bện dây, làm đuốc, mái che và áo.',flint:'Lưỡi rìu, cuốc và giáo đá.',berry:'Ăn để no; cũng dùng nấu ăn hoặc làm quen thú.',wood:'Nhiên liệu lửa, công trình và ván.',stone:'Xây tường, bếp, bàn nghiên cứu.',axe:'Chặt cây lấy gỗ; có thể dùng đánh cận chiến.',pick:'Đập đá và khai thác quặng.',torch:'Chọn rồi Dùng để thắp sáng 45 giây.',fire:'Nguồn sáng, giữ ấm và nướng thức ăn.',science:'Mở công thức nghiên cứu khi đứng gần.',rope:'Vật liệu buộc công cụ, giáp và công trình.',board:'Vật liệu xây nhà và công trình.',cooked:'Quả đã nướng tại lửa trại.',rot:'Nguyên liệu phân ủ hoặc thuốc đắp; không ăn.',spear:'Vũ khí tầm cận chiến xa hơn tay không.',meat:'Ăn được, nhưng giảm tinh thần; nướng để tốt hơn.',roast:'Thịt nướng tại lửa trại.',wall:'Hàng rào gỗ ngăn đường đi.',gate:'Cổng gỗ có thể mở/đóng bằng tương tác.',chest:'Cất vật phẩm để giải phóng túi.',pot:'Nấu món hầm và canh khi ở gần.',stew:'Thịt và quả hầm tại bếp.',seed:'Trồng ở luống để thu củ rừng.',crop:'Củ rừng ăn được hoặc dùng nấu ăn.',water:'Dùng khi quá nóng để hạ thân nhiệt.',plot:'Trồng hạt, tưới và thu hoạch.',dew:'Thu thập nước sương.',trap:'Đặt bẫy để bắt thỏ.',armor:'Mặc để giảm sát thương vật lý.',coat:'Mặc để giữ ấm khi trời lạnh.',shadecloak:'Mặc để hạn chế nóng do thời tiết.',raincloak:'Mặc để giảm ảnh hưởng mưa.',bakedcrop:'Củ rừng nướng tại lửa trại.',soup:'Canh rau củ nấu tại bếp.',jerky:'Thịt khô bảo quản lâu; có thể nướng hoặc hong.',salve:'Dùng để hồi 18 máu, không vượt quá 100.',crystal:'Nguyên liệu đèn và công nghệ hang.',mushroom:'Nấm hang ăn được hoặc làm hạt nấm.',lantern:'Thắp sáng trong 150 giây.',amber:'Dùng hồi 35 máu hoặc chế trang bị Mộc Vương.',frost:'Dùng khi nóng; đưa thân nhiệt về 25°C.',bloom:'Dùng hồi 35 tinh thần hoặc pha trà/dược.',ember:'Dùng khi lạnh; đưa thân nhiệt về 38°C.',shelter:'Che mưa và hỗ trợ trú ẩn.',rack:'Hong thịt thành thịt khô.',pen:'Nuôi thú, cho ăn và thu phân.',stonewall:'Tường đá chắn đường, bền hơn tường gỗ.',herbseed:'Trồng nấm vườn ở luống.',herb:'Nấm vườn dùng ăn hoặc nấu món.',deepore:'Quặng hang để chế đèn, luyện thỏi.',deepLantern:'Thắp sáng 240 giây khi đi hang.',relicshard:'Vật liệu ký ức thu được khi khám phá hang.',owlfeather:'Dùng hồi 18 tinh thần hoặc chế trang bị.',beetleplate:'Dùng sửa 25 độ bền giáp đang mặc.',forge:'Trạm công nghệ hắc tinh và sửa trang bị.',ingot:'Thỏi kim loại dùng chế trang bị cao cấp.',darkpick:'Cuốc cao cấp, khai thác quặng nhanh hơn.',amberspear:'Vũ khí hổ phách cấp II.',shellarmor:'Giáp bền cao chế từ hắc ngọc.',frostcoat:'Áo giữ ấm cao cấp thuộc Bạch Giác.',foreststew:'Món hầm thịt, nấm và củ rừng.',flowertea:'Trà pha từ hoa tâm và nước.',questcore:'Vật phẩm nhận từ Thủ Vệ Hắc Tinh.',cabin:'Nhà gỗ dùng làm căn cứ.',bed:'Nghỉ ngơi an toàn để hồi máu và tinh thần.',table:'Nội thất trang trí căn cứ.',hearthlamp:'Đèn chiếu sáng đặt trong căn cứ.',hearth:'Lò sưởi đá giúp giữ ấm căn cứ.',deck:'Sàn gỗ để xây nhà mô-đun.',panel:'Vách gỗ bao quanh sàn nhà mô-đun.',doorpanel:'Cửa gỗ mở/đóng cho nhà mô-đun.',stoneDeck:'Sàn đá bền cho căn cứ mô-đun.',stonePanel:'Vách đá có độ bền cao.',reinforcedDoor:'Cửa gia cố bền cho căn cứ mô-đun.',coreSpear:'Vũ khí Vọng Tinh cấp III.',embercloak:'Áo Hỏa Vũ làm từ lõi hỏa.',owlcloak:'Áo Vũ Tang làm từ lông cú tang.',trailmeal:'Khẩu phần mang theo cho chuyến đi dài.',lodge:'Nhà hai gian dùng làm căn cứ và mở rộng.',pantry:'Làm chậm hư hỏng thực phẩm khi cất.',compost:'Phân ủ hỗ trợ trồng trọt.',echoPick:'Cuốc Cộng Minh cho khai thác cao cấp.',echoLantern:'Đèn Cổ Ấn thắp sáng 360 giây.',runeArmor:'Giáp công nghệ Cổ Ấn.',bloomElixir:'Dược từ hoa tâm, nấm và nước.',cistern:'Công trình tưới tự động cho luống.',berryseed:'Trồng bụi quả mọng ở luống.',glyphSpear:'Thương Minh Văn, có lợi thế ở Tri Thức.',scarletSpear:'Thương Huyết Vũ, có lợi thế ở Tra Nam.',hall:'Nhà dài mở rộng căn cứ hai gian.'
});
const uiText95=(e,v)=>{if(e&&e.textContent!==v)e.textContent=v};
const uiAttr95=(e,k,v)=>{if(e&&e.getAttribute(k)!==v)e.setAttribute(k,v)};
const uiData95=(e,k,v)=>{if(e&&e.dataset[k]!==v)e.dataset[k]=v};
const signed95=n=>(n>0?'+':'')+n;
function itemSummary95(k){
 const base=ITEM_INFO95[k]||names[k]||'Vật liệu sinh tồn.';
 if(FOOD_STATS[k]){const [no,hp,sa]=FOOD_STATS[k];return base+' · No '+signed95(no)+' / Máu '+signed95(hp)+' / Tâm '+signed95(sa)}
 if(items[k]?.uses){const weapon=AdvancedCombat.hasWeapon(k)?' · '+weaponDetail29(k):'';return base+' · Bền '+items[k].uses+weapon}
 if(BUILD[k])return base+' · Độ bền '+BUILD[k].hp;
 return base;
}
function useCaption95(k){
 if(!k||!has(k))return 'Dùng';
 if(['torch','lantern','deepLantern','echoLantern'].includes(k))return 'Thắp';
 if(k==='salve')return 'Hồi';
 if(k==='water')return 'Hạ nhiệt';
 if(FOOD[k])return 'Ăn';
 if(items[k]?.uses)return s[GEAR[k]?.slot||'equip']===k?'Cất':GEAR[k]?'Mặc':'Cầm';
 return 'Dùng';
}
function heldItem95(k){
 if(items[k]?.uses)return 'Chạm vật phẩm hoặc Dùng / Q để trang bị hay cất. Độ bền '+(s.tools[k]?.[0]??items[k].uses)+'/'+items[k].uses+'.';
 if(FOOD[k])return 'Ăn / F hoặc Dùng / Q.';
 if(['torch','lantern','deepLantern','echoLantern','water','salve'].includes(k)||BOSS_USE[k])return 'Chọn trong túi, sau đó Dùng / Q để sử dụng.';
 return BUILD[k]?'Chế tạo và chọn vị trí đặt; không sử dụng như thức ăn.':'Vật liệu chế tạo; không tiêu thụ trực tiếp bằng nút Dùng.';
}
function artImage95(k){
 const v=Art95.itemUrl(k);
 return v?'<img alt="" decoding="async" loading="lazy" src="'+v.slice(5,-2)+'">':icon(k)
}
const recipeOrder95=['axe','pick','torch','fire','science','spear','salve','rope','board','cooked','roast','chest','pot','stew','armor','coat','plot','dew','trap','shelter','seed','berryseed','water','lantern'];
let craftRows95=new Map(),craftFocus95=null,craftState95='',craftEnv95=null;
function craftInit95(){
 const root=$('craft');root.innerHTML='<header class="craftHead"><div class="craftTitle95"><strong>Chế tạo</strong><button id="craftClose95" type="button" aria-label="Đóng chế tạo">×</button></div><div class="craftFilters95"><select id="recipeFilter" aria-label="Nhóm công thức"><option value="all">Tất cả công thức</option><option value="basic">Công cụ & vật liệu</option><option value="build">Công trình</option><option value="food">Thực phẩm</option><option value="advanced">Công nghệ cấp II</option><option value="tier3">Công nghệ cấp III</option><option value="ancient">Công nghệ Cổ Ấn</option><option value="endtech">Công nghệ Mạch Cổ</option></select><button id="craftReady95" type="button" aria-pressed="false">Chế được</button></div></header><div id="craftList95"></div><details class="research95"><summary>Công nghệ và sửa đồ</summary><small id="tier3State"></small><small id="ancientState"></small><small id="endTechState"></small><button id="repairGear">Chọn trang bị để sửa</button></details>';
 $('craftClose95').onclick=()=>{root.hidden=true;craftState95=''};
 $('recipeFilter').onchange=()=>{craftFocus95=null;craftState95='';refreshCraft95(true);root.scrollTop=0};
 $('craftReady95').onclick=()=>{const b=$('craftReady95');b.setAttribute('aria-pressed',String(b.getAttribute('aria-pressed')!=='true'));craftState95='';refreshCraft95(true);root.scrollTop=0};
 $('repairGear').onclick=repairEquipment;
 root.onclick=e=>{
  const info=e.target.closest('[data-inspect95]');if(info){craftFocus95=craftFocus95===info.dataset.inspect95?null:info.dataset.inspect95;refreshCraft95(true);if(craftFocus95)craftRows95.get(craftFocus95).detail.scrollIntoView({block:'nearest'});return}
  const b=e.target.closest('button[data-recipe]');if(b&&!b.disabled){craft(b.dataset.recipe);refreshCraft95(true)}
 };
}
function ensureCraftRows95(){
 if(craftRows95.size)return;
 const order=Object.keys(recipes).sort((a,b)=>{const x=recipeOrder95.indexOf(a),y=recipeOrder95.indexOf(b);return(x<0?100:x)-(y<0?100:y)});
 const list=$('craftList95');list.innerHTML=order.map(k=>'<article class="recipe95" data-group="'+recipeGroup(k)+'"><div class="recipeLine95"><button type="button" class="recipeInspect95" data-inspect95="'+k+'" aria-expanded="false" aria-label="Xem '+names[k]+'"><span class="recipeArt95">'+artImage95(k)+'</span><span class="recipeText95"><strong>'+names[k]+'</strong><small>'+ITEM_INFO95[k]+'</small></span></button><button type="button" class="recipeMake95" data-recipe="'+k+'" data-group="'+recipeGroup(k)+'" aria-label="Chế tạo '+names[k]+'">'+(BUILD[k]?'Đặt':'Chế')+'</button></div><div class="recipeStatus95"></div><div class="recipeDetail95" hidden></div></article>').join('')+'<p id="craftEmpty95" hidden>Không có công thức phù hợp với bộ lọc.</p>';
 for(const el of list.querySelectorAll('.recipe95')){const b=el.querySelector('[data-recipe]');craftRows95.set(b.dataset.recipe,{el,b,inspect:el.querySelector('[data-inspect95]'),status:el.querySelector('.recipeStatus95'),detail:el.querySelector('.recipeDetail95'),ready:false})}
}
function recipeLock95(k,e){
 if(e.busy)return 'Đang bận';
 if(END_TECH.includes(k)){if(!e.end)return 'Chưa mở Mạch Cổ';if(has(k))return 'Đã sở hữu';if(!e.forge)return 'Cần gần lò hắc tinh'}
 else if(ANCIENT_TECH.includes(k)){if(!e.ancient)return 'Chưa mở Cổ Ấn';if(!e.forge)return 'Cần gần lò hắc tinh'}
 else if(TIER3.includes(k)){if(!e.tier3)return 'Chưa mở cấp III';if(!e.forge)return 'Cần gần lò hắc tinh'}
 else if(FORGE_TECH.includes(k)){if(!e.forge)return 'Cần gần lò hắc tinh'}
 else if(POT_TECH.includes(k)){if(!e.pot)return 'Cần gần bếp hầm';if(!s.known.includes(k)&&!e.science&&!e.forge)return 'Cần nghiên cứu'}
 else {if(e.cave&&(BUILD[k]||k==='science'))return 'Đặt trên mặt đất';if(TECH.includes(k)&&!s.known.includes(k)&&!e.science&&!profile().research.includes(k))return 'Cần bàn nghiên cứu';if(['cooked','roast','bakedcrop','jerky'].includes(k)&&!e.fire)return 'Cần gần lửa trại';if(['stew','soup'].includes(k)&&!e.pot)return 'Cần gần bếp hầm'}
 return null
}
function recipeDetail95(k,row,ready,reason){
 const content='<p>'+itemSummary95(k)+'</p><div class="materialList95">'+Object.entries(recipes[k]).map(([mat,need])=>'<span class="material95" data-enough="'+String((s.inv[mat]||0)>=need)+'">'+artImage95(mat)+'<span>'+names[mat]+'<b>'+(s.inv[mat]||0)+'/'+need+'</b></span></span>').join('')+'</div><p class="recipeCondition95">'+(ready?'Đủ nguyên liệu và điều kiện.':(reason||'Thiếu nguyên liệu.'))+'</p>';
 if(row.detail.dataset.content95!==content){row.detail.innerHTML=content;row.detail.dataset.content95=content}
}
function refreshCraft95(force=false){
 const root=$('craft');if(!root||root.hidden)return;
 ensureCraftRows95();
 const e={forge:!!nearBuild('forge'),pot:!!nearBuild('pot'),science:!!nearScience(),fire:!!nearbyFire(),ancient:ancientReady(),tier3:tier3Ready(),end:endTechReady(),cave:underground(),busy:paused||!!transition||!!job||!!placement||s.dead};
 const group=$('recipeFilter').value,readyOnly=$('craftReady95').getAttribute('aria-pressed')==='true';
 const state=[group,readyOnly,craftFocus95,Object.values(e).join(','),s.persona,s.chipForm,Object.entries(s.inv).map(([k,v])=>k+':'+v).join(','),s.known.join(',')].join('|');
 if(!force&&state===craftState95)return;craftState95=state;craftEnv95=e;
 let visible=0;
 for(const [k,row] of craftRows95){
  const belongs=group==='all'||row.b.dataset.group===group;
  if(!belongs){row.el.hidden=true;row.b.hidden=true;continue}
  const ready=!e.busy&&permitted(k),reason=recipeLock95(k,e),missing=Object.entries(recipes[k]).filter(([mat,need])=>(s.inv[mat]||0)<need);
  row.ready=ready;row.el.hidden=readyOnly&&!ready;row.b.hidden=row.el.hidden;
  if(row.el.hidden)continue;visible++;
  if(row.b.disabled===ready)row.b.disabled=!ready;
  uiData95(row.el,'ready95',String(ready));
  const status=ready?'Đủ nguyên liệu':reason?reason:missing.length?'Thiếu '+missing.map(([mat,n])=>names[mat]+' '+(n-(s.inv[mat]||0))).join(', '):'Chưa đủ điều kiện';
  uiText95(row.status,status);
  const open=craftFocus95===k;row.detail.hidden=!open;uiAttr95(row.inspect,'aria-expanded',String(open));
  if(open)recipeDetail95(k,row,ready,reason)
 }
 $('craftEmpty95').hidden=visible>0;
}
function worldArt95(){
 const world=$('worldDetail90');if(!world)return;
 for(const el of document.querySelectorAll('#top .hudart90')){
  let key=el.dataset.art;if(el.id==='hudPhase90')key=key==='sun'?'phaseDay':key==='moon'?'phaseNight':key==='dusk'?'phaseDusk':key;
  if(el.dataset.art95===key)continue;uiData95(el,'art95',key);
  const v=Art95.art(key);if(v)el.style.setProperty('--hudart90',v);else el.style.removeProperty('--hudart90');
 }
}
const Action95={
 attack:['Đánh','attack','Đánh mục tiêu gần bằng vũ khí đang cầm.'],
 dodge88:['Né','dodge','Né theo hướng di chuyển để tránh đòn và mở phản công.'],
 combatSkill88:['Chiêu','analyze','Chiêu chiến đấu riêng của hình thái hiện tại.'],
 gather:['Nhặt','gather','Thu thập tài nguyên hoặc nhặt vật phẩm gần.'],
 useItem:['Dùng','use','Dùng vật phẩm đang chọn.'],
 craftBtn:['Chế','craft','Mở danh mục công thức, xem công dụng và nguyên liệu.'],
 eat:['Ăn','eat','Ăn vật phẩm thực phẩm đang chọn.'],
 feedWild:['Cho ăn','feed','Dùng quả mọng làm quen thú đang bình tĩnh.'],
 skill:['Khảo sát','scan','Kỹ năng sinh tồn.'],
 talent92:['Trợ lực','guard','Kỹ năng bổ sung theo nhân vật.'],
 switch:['Đổi','change','Đổi hình thái nhân vật.'],
 actionsExpand29:['Thêm','more','Mở hoặc thu gọn các thao tác phụ.']
};
let actionButtons95=null,actionContext95='',actionHelpKind95=null;
const actionRes95=r=>r==='san'?'tinh thần':'độ no';
function actionData95(id){
 const [label,art,base]=Action95[id]||['Thao tác','more',''];
 let name=label,body=base,key=art;
 if(id==='attack'){const w=combatWeapon();body=base+' '+(w?names[w]:'Tay không')+' · '+weaponDetail29(w)}
 if(id==='dodge88'){const d=AdvancedCombat.dodge[s.persona];body=base+' Tốn '+d.cost+' độ no, hồi '+d.wait+' giây.'}
 if(id==='combatSkill88'){const a=activeSkill92();name=a.name;key=CHIP_MODE?'chip'+s.chipForm:s.persona==='knowledge'?'analyze':'shadow';body=base+' '+a.cost+' '+actionRes95(a.resource)+', hồi '+a.wait+' giây. Cần hướng về mục tiêu.'}
 if(id==='useItem'){if(selected&&has(selected)){name=useCaption95(selected)+' '+names[selected];key='use';body=itemSummary95(selected)+' '+heldItem95(selected)}else body='Chọn vật phẩm trong túi trước.'}
 if(id==='eat'&&selected&&FOOD[selected]&&has(selected)){name='Ăn '+names[selected];body=itemSummary95(selected)}
 if(id==='skill'){const p=profile();name=p.skill;key=s.persona==='knowledge'?'scan':'lure';body=s.persona==='knowledge'?'Khảo sát tài nguyên lân cận. Tốn '+p.cost+' tinh thần, hồi '+p.wait+' giây.':'Tốn 1 quả mọng; khiến sinh vật thù địch mất mục tiêu 5 giây. Hồi '+p.wait+' giây.'}
 if(id==='talent92'){const k=talent92();name=k.talent;key=k.kind;body=(k.kind==='guard'?'Giảm 35% sát thương vật lý trong 6 giây.':k.kind==='rush'?'Tăng 22% tốc độ trong 5 giây.':'Hồi 10 máu.')+' Tốn '+k.talentCost+' '+actionRes95(talentResource92())+', hồi 24 giây.'}
 if(id==='switch'){key=CHIP_MODE?'change':s.persona==='knowledge'?'moon':'sun';name=CHIP_MODE?'Đổi hình thái Chip':s.persona==='knowledge'?'Sang Tra Nam':'Sang Tri Thức';body=CHIP_MODE?'Chuyển ngẫu nhiên sang một hình thái khác, không lặp lại ngay.':'Chuyển persona Nhật–Nguyệt. Tốn 12 tinh thần, có thời gian hồi.'}
 if(id==='actionsExpand29'&&$('actionsExpand29').getAttribute('aria-expanded')==='true'){name='Thu gọn';body='Thu gọn thao tác phụ, giữ lại các nút chính.'}
 return {label,key,name,body}
}
function setActionArt95(b,key){
 if(!key)return;const url=key.startsWith('item:')?Art95.itemUrl(key.slice(5)):Art95.art(key);if(!url)return;
 if(b.dataset.uiArt95===key&&b.style.getPropertyValue('--control-icon29')===url)return;
 uiData95(b,'uiArt95',key);if(b.id==='combatSkill88'&&CHIP_MODE)uiData95(b,'art94',s.chipForm);if(b.id==='talent92')uiData95(b,'art94',key);b.style.setProperty('--control-icon29',url);b.style.setProperty('--pcArt90',url);
}
function actionHUD95(){
 if(!actionButtons95)actionButtons95=[...$('actions').querySelectorAll('button')];
 const context=[s.persona,s.chipForm,selected,!!(selected&&has(selected)),combatWeapon(),s.armor,s.clothing,$('actionsExpand29').getAttribute('aria-expanded')].join('|');
 if(context!==actionContext95){
  actionContext95=context;
  for(const b of actionButtons95){const a=actionData95(b.id);setActionArt95(b,a.key);const t=a.name+' · '+a.body;uiAttr95(b,'title',t)}
 }
 // talentHUD94 applies its own art before this call; restore the illustrated
 // version only when the form changes, not each frame.
 for(const b of actionButtons95){
  const a=Action95[b.id];if(!a)continue;
  let label=a[0];if(b.id==='actionsExpand29'&&b.getAttribute('aria-expanded')==='true')label='Gọn';
  if(b.id==='skill'&&s.persona==='rogue')label='Dụ';
  if(b.id==='useItem')label=useCaption95(selected);
  const badge=b.dataset.badge29;if(badge&&badge!=='0')label=/s$/.test(badge)?badge:badge+'s';
  uiData95(b,'caption95',label);
 }
}
function selectedInfo95(k){
 const b=$('foodInfo8918');if(!k||!has(k)){b.hidden=true;uiText95(b,'');return}
 b.hidden=false;uiData95(b,'fresh','item');uiText95(b,names[k]+' · '+(items[k]?.uses?'Bền '+(s.tools[k]?.[0]??items[k].uses)+'/'+items[k].uses+' · ':'')+(ITEM_INFO95[k]||'Vật liệu sinh tồn.'));uiAttr95(b,'title',itemSummary95(k)+' '+heldItem95(k))
}
function showHelp95(target){
 const button=target.closest('#actions button,.slot');if(!button)return;
 let name,body,url,key;
 if(button.dataset.item){const k=button.dataset.item;name=names[k];body=itemSummary95(k)+' '+heldItem95(k);url=Art95.itemUrl(k);key='item:'+k}
 else{const a=actionData95(button.id);name=a.name;body=a.body;url=a.key?.startsWith('item:')?Art95.itemUrl(a.key.slice(5)):Art95.art(a.key)||getComputedStyle(button,'::before').backgroundImage;key=button.id}
 const panel=$('actionHelp95');uiText95($('helpTitle95'),name);uiText95($('helpBody95'),body);$('helpArt95').style.backgroundImage=url||'none';panel.hidden=false;actionHelpKind95=key;
}
function initHelp95(){
 const panel=document.createElement('aside');panel.id='actionHelp95';panel.hidden=true;panel.setAttribute('role','status');panel.innerHTML='<i id="helpArt95" aria-hidden="true"></i><div><strong id="helpTitle95"></strong><p id="helpBody95"></p></div><button id="helpClose95" aria-label="Đóng thông tin">×</button>';document.body.append(panel);
 $('helpClose95').onclick=()=>{panel.hidden=true;actionHelpKind95=null};
 let timer=0,down=null,skip=null,skipAt=0;
 const cancel=()=>{clearTimeout(timer);down=null;timer=0};
 const holdKey=b=>b?.id||b?.dataset.item||'';const start=e=>{const b=e.target.closest('#actions button,.slot');if(!b||e.pointerType==='mouse'||e.isPrimary===false)return;cancel();skip=null;down={b,x:e.clientX,y:e.clientY,id:e.pointerId};timer=setTimeout(()=>{if(!down)return;skip=holdKey(down.b);skipAt=Infinity;showHelp95(down.b);cancel()},520)};
 const move=e=>{if(down&&e.pointerId===down.id&&Math.hypot(e.clientX-down.x,e.clientY-down.y)>12)cancel()};
 for(const root of [$('actions'),$('inventory')]){root.addEventListener('pointerdown',start,{passive:true});root.addEventListener('pointermove',move,{passive:true});root.addEventListener('pointerup',()=>{if(skip)skipAt=performance.now();cancel()},{passive:true});root.addEventListener('pointercancel',cancel,{passive:true});root.addEventListener('contextmenu',e=>{const b=e.target.closest('#actions button,.slot');if(b){e.preventDefault();cancel();showHelp95(b)}});root.addEventListener('click',e=>{const b=e.target.closest('#actions button,.slot');if(skip&&holdKey(b)===skip&&(skipAt===Infinity||performance.now()-skipAt<1500)){e.preventDefault();e.stopImmediatePropagation();skip=null;return}skip=null;panel.hidden=true},true)}
}
