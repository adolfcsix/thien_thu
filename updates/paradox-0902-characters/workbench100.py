"""Survival satchel and workbench. Preserve existing gameplay authorities."""
import re

HTML = '''
<div id="bagShade100" hidden aria-hidden="true"></div><section id="bagPanel100" hidden aria-label="Túi hành trang"><header class="bagTop100"><div><h2>Hành trang <span id="bagSpace100"></span></h2><small>Thời gian vẫn trôi</small></div><button id="bagClose100" type="button" aria-label="Đóng túi">×</button></header>
<div class="bagBody100"><div class="bagLeft100"><div id="bagEquip100" class="bagEquip100"></div><div class="bagTools100"><select id="bagFilter100" aria-label="Lọc túi đồ"><option value="all">Tất cả</option><option value="food">Thức ăn</option><option value="gear">Trang bị</option><option value="utility">Vật dụng</option><option value="material">Vật liệu</option></select><button id="bagSort100" type="button" aria-pressed="false">A–Z</button><button id="bagQuick100" type="button" aria-pressed="false" title="Mở hoặc thu gọn thanh đồ nhanh">Thanh nhanh</button></div><div id="bagGrid100" class="bagGrid100"></div></div>
<div class="bagRight100"><div id="bagDetail100" class="bagDetail100"><div class="bagItem100"><i id="bagArt100"></i><div><strong id="bagName100">Chọn vật phẩm</strong><small id="bagAmount100"></small></div></div><p id="bagExplain100"></p><div id="bagStats100" class="bagStats100"></div><div class="bagAction100"><button id="bagUse100" type="button">Dùng</button><button id="bagRecipes100" type="button">Công thức</button></div><div class="bagAction100 bagDrop100"><button id="bagDropOne100" type="button">Thả 1</button><button id="bagDropStack100" type="button">Thả chồng</button></div></div>
<section class="bagUpgrade100"><div><strong id="bagUpgradeTitle100">Gia cố túi</strong><small id="bagUpgradeHint100"></small></div><div id="bagUpgradeMats100"></div><button id="bagUpgrade100" type="button">Mở rộng +8 ô</button></section><p id="bagMsg100" role="status"></p></div></div></section>
'''
CSS = '''
#bagShade100[hidden],#bagPanel100[hidden],#bagPanel100 [hidden]{display:none!important}
#bagShade100{position:fixed;inset:0;z-index:18;background:#0d1b126e;touch-action:none}
#bagPanel100{position:fixed;inset:50% auto auto 50%;transform:translate(-50%,-50%);z-index:19;width:min(710px,calc(100vw - 40px));max-height:calc(100dvh - 30px);overflow:auto;overscroll-behavior:contain;box-sizing:border-box;border:1px solid #c4af7a;border-radius:13px;background:linear-gradient(145deg,#344638,#202d26 82%);color:#efe4c6;box-shadow:0 8px 26px #0b150fd9;font:14px/1.4 system-ui,sans-serif;touch-action:pan-y}
#bagPanel100 *{box-sizing:border-box}#bagPanel100 button,#bagPanel100 select{min-height:44px;font:600 12px system-ui;color:#efe4c6;background:#374638;border:1px solid #93845f;border-radius:8px;padding:6px 9px;touch-action:manipulation;cursor:pointer}
#bagPanel100 button:disabled{opacity:.52;cursor:default}#bagPanel100 button:focus-visible,#bagPanel100 select:focus-visible,#craftSearch100:focus-visible{outline:2px solid #e9cc8a;outline-offset:2px}
.bagTop100{display:flex;align-items:center;justify-content:space-between;padding:10px 12px;border-bottom:1px solid #9f956950;background:#293a30;position:sticky;top:0;z-index:2}.bagTop100 h2{font:600 21px Georgia,serif;margin:0}.bagTop100 h2 span{font:700 14px system-ui;color:#e1cb8f;margin-left:5px}.bagTop100 small{color:#cbc5a9;font-size:11px}.bagTop100 #bagClose100{width:44px;padding:0;font-size:24px}
.bagBody100{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,1fr);gap:10px;padding:10px}.bagLeft100,.bagRight100{min-width:0}.bagEquip100{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;margin-bottom:8px}.bagEquip100 button{display:flex;gap:5px;align-items:center;text-align:left;min-width:0;padding:4px 6px!important;background:#26372e!important}.bagEquip100 i{flex:0 0 30px;width:30px;height:30px}.bagEquip100 small,.bagEquip100 strong{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.bagEquip100 small{font:10px system-ui;color:#cbbb9a}.bagEquip100 strong{font-size:11px;color:#f0dfb6}.bagEquip100 span{min-width:0}
.bagTools100{display:flex;gap:6px;margin-bottom:7px}.bagTools100 select{flex:1;min-width:0}.bagTools100 button[aria-pressed=true]{background:#596b49!important;border-color:#c8cc93!important}
.bagGrid100{display:grid;grid-template-columns:repeat(auto-fill,minmax(56px,1fr));gap:6px;max-height:238px;overflow:auto;overscroll-behavior:contain;padding:1px 2px 3px}.bagGrid100 button{position:relative;aspect-ratio:1;padding:3px!important;display:grid;place-items:center;border-color:#7d7958!important;background:#202f27!important;min-width:0}.bagGrid100 button[aria-pressed=true]{border:2px solid #e9cc8a!important;background:#536044!important}.bagGrid100 img,.bagGrid100 svg{width:100%;max-width:50px;max-height:50px;object-fit:contain}.bagGrid100 b{position:absolute;right:4px;bottom:2px;font:700 11px system-ui;background:#17261fdd;border-radius:3px;padding:1px 3px;color:#f7edcc}.bagGrid100 .bagEmpty100{grid-column:1/-1;color:#d3c7a9;font-size:12px;padding:10px}
.bagDetail100,.bagUpgrade100{background:#202f27c9;border:1px solid #8a805c80;border-radius:9px;padding:10px}.bagItem100{display:flex;align-items:center;gap:8px}.bagItem100 i{flex:0 0 56px;width:56px;height:56px;display:grid;place-items:center;border:1px solid #85795a;background:#3a4836;border-radius:8px}.bagItem100 i img,.bagItem100 i svg,.bagEquip100 i img,.bagEquip100 i svg{width:100%;height:100%;object-fit:contain}.bagItem100 strong,.bagItem100 small{display:block}.bagItem100 strong{font-size:16px;color:#f4e4bc}.bagItem100 small{font-size:11px;color:#cfc8aa}.bagDetail100 p{margin:7px 0;color:#d7d0b6;font-size:12px;min-height:26px}.bagStats100{display:flex;gap:5px;flex-wrap:wrap;margin:7px 0}.bagStats100 span{padding:3px 6px;border-radius:5px;background:#394a38;border:1px solid #687857;color:#e3ddbb;font-size:11px}.bagStats100 span[data-risk=true]{background:#633f32;border-color:#b17b61;color:#f2c7ae}.bagAction100{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:6px}.bagAction100 #bagUse100{background:#627549;color:#fff1c9;border-color:#b3c487}.bagDrop100 button{background:#443a30!important;color:#e0c2a7!important}.bagUpgrade100{margin-top:7px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px;align-items:center}.bagUpgrade100 strong,.bagUpgrade100 small{display:block}.bagUpgrade100 small{font-size:11px;color:#cec4a7}.bagUpgrade100 #bagUpgradeMats100{grid-column:1/-1;display:flex;gap:6px;flex-wrap:wrap}.bagUpgrade100 #bagUpgradeMats100 span{display:flex;align-items:center;gap:3px;font-size:11px;color:#edc6aa}.bagUpgrade100 #bagUpgradeMats100 span[data-enough=true]{color:#c6d69f}.bagUpgrade100 #bagUpgradeMats100 img,.bagUpgrade100 #bagUpgradeMats100 svg{width:25px;height:25px}.bagUpgrade100 #bagUpgrade100{grid-column:1/-1;background:#70613c;border-color:#c9ac72}#bagMsg100{margin:5px 0 0;color:#edca92;font-size:11px}
#craft .craftSearchRow100{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px;margin:5px 0 0}#craftSearch100{box-sizing:border-box;min-width:0;width:100%;height:44px;border:1px solid #a39568;border-radius:8px;background:#23322a;color:#f1e6cc;font:16px system-ui;padding:6px 9px}#craftPins100{min-height:44px;width:auto;margin:0;padding:4px 9px;font-size:12px}#craftPins100[aria-pressed=true]{background:#655a3c;border-color:#d4bd78}#craftMat100{width:100%;min-height:44px;margin:5px 0 0;text-align:left;font-size:12px;background:#4a5136}#craftMat100[hidden]{display:none!important}
#craft .recipeLine95{grid-template-columns:minmax(0,1fr) 44px 48px;gap:4px}#craft button.recipeMake95{width:48px}#craft .recipePin100{min-width:44px;min-height:44px;width:44px;margin:0;padding:0;background:#26372c;border:1px solid #7c795a;border-radius:7px;color:#c4b48c;font:22px/1 system-ui}#craft .recipePin100[aria-pressed=true]{background:#594e33;border-color:#d2b872;color:#f4d082}
#craft .batch100{display:flex;align-items:center;gap:7px;margin-top:8px}#craft .batch100 select{min-width:60px;min-height:44px;border:1px solid #92855b;border-radius:7px;color:#f0e6c9;background:#293629;font:14px system-ui;padding:4px 6px}#craft .batch100 button{min-height:44px;flex:1;margin:0;background:#627549;border-color:#aec183;color:#f8eac1}.batch100 label{font-size:12px;color:#d9ccb0}
@media(min-width:1100px) and (min-height:560px){html #craft,html[data-controls29="icons"] #craft{width:min(530px,44vw)}#craftList95{grid-template-columns:repeat(2,minmax(0,1fr))}#craft .recipe95:has(.recipeInspect95[aria-expanded=true]){grid-column:1/-1}#craft .recipeLine95{grid-template-columns:minmax(0,1fr) 44px 48px}#craft .recipeText95 small{display:none}#craft .recipeArt95{width:39px;height:39px}#craft button.recipeInspect95{grid-template-columns:39px minmax(0,1fr);gap:5px}#craft .recipeStatus95{padding-left:9px}}
@media(max-height:450px) and (orientation:landscape){#bagPanel100{max-height:calc(100dvh - 16px);width:min(680px,calc(100vw - 24px))}.bagTop100{padding:4px 9px}.bagTop100 h2{font-size:18px}.bagBody100{gap:7px;padding:6px}.bagEquip100{margin-bottom:5px}.bagTools100{margin-bottom:5px}.bagGrid100{max-height:178px;grid-template-columns:repeat(auto-fill,minmax(49px,1fr))}.bagDetail100,.bagUpgrade100{padding:6px}.bagItem100 i{width:42px;height:42px;flex-basis:42px}.bagDetail100 p{margin:3px 0;min-height:0}.bagStats100{margin:4px 0}.bagUpgrade100{margin-top:5px;gap:4px}.bagUpgrade100 #bagUpgradeMats100 img,.bagUpgrade100 #bagUpgradeMats100 svg{width:20px;height:20px}.bagUpgrade100 #bagUpgrade100{grid-column:auto}.bagUpgrade100 #bagUpgradeMats100{grid-column:1/-1;grid-row:2}}
'''
JS = '''
// Satchel capacity and grouped inventory management. No extra timer or render loop.
const BAG_UPGRADE100=Object.freeze({grass:6,rope:2,board:2});
function bagCapacity100(v=s){return CAP+(v.bagUpgrade100===1?8:0)}
function busy100(){return paused||lobbyOpen98||pageSuspended||leavingMode||document.hidden||s.dead||!!transition||!!job||!!placement||combatBusy()}
function bagType100(k){return FOOD[k]?'food':items[k]?.uses?'gear':(BOSS_USE[k]||['torch','lantern','deepLantern','echoLantern','water','salve','travelMat'].includes(k))?'utility':'material'}
function bagUseable100(k){return !!k&&bagType100(k)!=='material'}
function dropCount100(k,n,inv=s.inv){return Math.max(0,Math.min(inv[k]||0,items[k]?.max||0,Number.isInteger(n)&&n>0?n:1))}
function batchable100(k){return !!items[k]&&!items[k].uses&&items[k].max>1&&!BUILD[k]&&!['fire','science'].includes(k)&&!END_TECH.includes(k)}
function craftFits100(k,n,inv=s.inv,capacity=bagCapacity100()){
 if(!recipes[k]||!Number.isInteger(n)||n<1||n>20||n>1&&!batchable100(k))return false;
 const future={...inv};for(const [mat,need] of Object.entries(recipes[k])){if((future[mat]||0)<need*n)return false;future[mat]-=need*n}
 if(BUILD[k]||k==='fire'||k==='science')return true;
 future[k]=(future[k]||0)+n;return slots(future)<=Math.max(capacity,slots(inv));
}
function craftCounts100(k){if(!permitted(k))return [];const result=[];for(let i=1;i<=(batchable100(k)?20:1);i++)if(craftFits100(k,i))result.push(i);return result}
function fitPickup100(d){for(let n=d.n;n>0;n--)if(canAdd(d.k,n))return n;return 0}
let bagFocus100=null,bagSorted100=false,bagGridKey100='',bagDetailKey100='',bagEquipKey100='',bagUpgradeKey100='';
function bagIsOpen100(){return !$('bagPanel100').hidden}
function bagClose100(){if(!bagIsOpen100())return;$('bagPanel100').hidden=true;$('bagShade100').hidden=true;$('bagCount').setAttribute('aria-expanded','false');clear()}
function bagToggle100(){if(bagIsOpen100()){bagClose100();return}if(paused||lobbyOpen98||s.dead||placement||transition||leavingMode||pageSuspended)return;clear();$('craft').hidden=true;$('actionHelp95').hidden=true;$('bagPanel100').hidden=false;$('bagShade100').hidden=false;$('bagCount').setAttribute('aria-expanded','true');$('bagQuick100').setAttribute('aria-pressed',String($('inventory').classList.contains('expanded')));bagFocus100=selected&&has(selected)?selected:Object.keys(s.inv).find(k=>has(k))||null;$('bagMsg100').textContent='';bagRefresh100(true)}
function bagArt100(k){return k?artImage95(k):''}
function bagRefresh100(force=false){
 if(!bagIsOpen100())return;if(paused||lobbyOpen98||s.dead||placement||leavingMode){bagClose100();return}
 const keys=Object.keys(s.inv).filter(k=>items[k]&&has(k));if(bagFocus100&&!has(bagFocus100))bagFocus100=null;
 const visible=keys.filter(k=>$('bagFilter100').value==='all'||bagType100(k)===$('bagFilter100').value);if(bagSorted100)visible.sort((a,b)=>names[a].localeCompare(names[b],'vi'));
 uiText95($('bagSpace100'),slots()+'/'+bagCapacity100());
 const gkey=JSON.stringify([visible.map(k=>[k,s.inv[k]]),bagFocus100]);
 if(force||gkey!==bagGridKey100){bagGridKey100=gkey;$('bagGrid100').innerHTML=visible.map(k=>'<button type="button" data-bag100="'+k+'" aria-pressed="'+String(k===bagFocus100)+'" aria-label="'+names[k]+' '+s.inv[k]+'" title="'+names[k]+'">'+bagArt100(k)+'<b>'+s.inv[k]+'</b></button>').join('')||'<p class="bagEmpty100">Không có vật phẩm trong nhóm này.</p>'}
 const eq=[['equip','Tay'],['armor','Giáp'],['clothing','Áo']],eqkey=JSON.stringify(eq.map(([slot])=>s[slot]));
 if(force||eqkey!==bagEquipKey100){bagEquipKey100=eqkey;$('bagEquip100').innerHTML=eq.map(([slot,label])=>{const k=s[slot];return '<button type="button" '+(k?'data-bag100="'+k+'"':'disabled')+'><i>'+bagArt100(k)+'</i><span><small>'+label+'</small><strong>'+(k?names[k]:'Trống')+'</strong></span></button>'}).join('')}
 const k=bagFocus100,hasK=!!(k&&has(k)),n=hasK?s.inv[k]:0,max=hasK?dropCount100(k,items[k].max):0,dur=hasK&&items[k].uses?s.tools[k]?.[0]:null,remaining=hasK&&FOOD[k]?Math.max(0,Math.floor((Math.min(...s.freshness[k])-s.t)/DAY*10)/10):null;
 const dkey=JSON.stringify([k,n,dur,remaining,s.equip,s.armor,s.clothing,s.persona,s.chipForm]);
 if(force||dkey!==bagDetailKey100){bagDetailKey100=dkey;$('bagArt100').innerHTML=bagArt100(k);uiText95($('bagName100'),hasK?names[k]:'Chọn vật phẩm');uiText95($('bagAmount100'),hasK?n+' món · '+Math.ceil(n/items[k].max)+' ô':'');uiText95($('bagExplain100'),hasK?(ITEM_INFO95[k]||'Nguyên liệu sinh tồn.'):'Chạm một ô đồ để xem công dụng.');const a=[];if(FOOD_STATS[k]){const [no,hp,san]=FOOD_STATS[k];a.push(['No '+signed95(no),no<0],['Máu '+signed95(hp),hp<0],['Tâm '+signed95(san),san<0],['Còn '+remaining+' ngày',remaining<=.25]);}if(dur!==null){a.push(['Bền '+dur+'/'+items[k].uses,dur/items[k].uses<.25]);if(s.equip===k||s.armor===k||s.clothing===k)a.push(['Đang trang bị',false]);if(AdvancedCombat.hasWeapon(k))a.push([weaponDetail29(k),false]);if(GEAR[k]?.warm)a.push(['Giữ ấm '+GEAR[k].warm,false]);if(GEAR[k]?.cool)a.push(['Chống nóng '+GEAR[k].cool,false]);if(GEAR[k]?.dry)a.push(['Chống ướt '+Math.round(GEAR[k].dry*100)+'%',false]);if(GEAR[k]?.block)a.push(['Giảm đòn '+Math.round(GEAR[k].block*100)+'%',false])}
 $('bagStats100').innerHTML=a.map(([t,b])=>'<span data-risk="'+b+'">'+t+'</span>').join('');uiText95($('bagUse100'),hasK?useCaption95(k):'Dùng');uiText95($('bagDropStack100'),'Thả chồng ('+max+')')}
 const busy=busy100(),canRecipes=hasK&&Object.values(recipes).some(r=>Object.hasOwn(r,k));$('bagUse100').disabled=busy||!hasK||!bagUseable100(k);$('bagRecipes100').disabled=!canRecipes;$('bagDropOne100').disabled=busy||!hasK;$('bagDropStack100').disabled=busy||max<2;
 const done=s.bagUpgrade100===1,station=!!nearScience(),have=cost(BAG_UPGRADE100),ukey=JSON.stringify([done,station,...Object.keys(BAG_UPGRADE100).map(k=>s.inv[k]||0)]);
 if(force||ukey!==bagUpgradeKey100){bagUpgradeKey100=ukey;uiText95($('bagUpgradeTitle100'),done?'Túi đã gia cố · 24 ô':'Gia cố túi · 16 → 24 ô');uiText95($('bagUpgradeHint100'),done?'Nâng cấp lưu theo thế giới.':station?'Gần bàn nghiên cứu.':'Cần gần bàn nghiên cứu.');$('bagUpgradeMats100').innerHTML=done?'':Object.entries(BAG_UPGRADE100).map(([k,n])=>'<span data-enough="'+String(has(k,n))+'">'+bagArt100(k)+(s.inv[k]||0)+'/'+n+'</span>').join('');$('bagUpgrade100').hidden=done}
 $('bagUpgrade100').disabled=busy||done||!station||!have;
}
function upgradeBag100(){
 if(busy100()||s.bagUpgrade100===1||!nearScience()||!cost(BAG_UPGRADE100))return false;
 if(!checkStorage()||storageBlocked){uiText95($('bagMsg100'),'Không thể lưu. Hãy xuất bản sao.');return false}
 const old={inv:{...s.inv},bagUpgrade100:s.bagUpgrade100,journey:JSON.parse(JSON.stringify(s.journey))};
 for(const [k,n] of Object.entries(BAG_UPGRADE100))consume(k,n);s.bagUpgrade100=1;
 if(!save()){Object.assign(s,old);uiText95($('bagMsg100'),'Không thể lưu nâng cấp. Đã hoàn lại nguyên liệu.');hud();return false}
 poseAction('craft',.5);notice('Túi đã gia cố · 24 ô');uiText95($('bagMsg100'),'Đã mở rộng túi lên 24 ô.');hud();return true
}
function bagInit100(){
 $('bagClose100').onclick=bagClose100;$('bagShade100').onclick=bagClose100;$('bagQuick100').onclick=()=>{$('inventory').classList.toggle('expanded');$('bagQuick100').setAttribute('aria-pressed',String($('inventory').classList.contains('expanded')))};$('bagFilter100').onchange=()=>bagRefresh100(true);$('bagSort100').onclick=()=>{bagSorted100=!bagSorted100;$('bagSort100').setAttribute('aria-pressed',String(bagSorted100));bagRefresh100(true)};
 $('bagPanel100').addEventListener('click',e=>{const b=e.target.closest('[data-bag100]');if(!b)return;bagFocus100=b.dataset.bag100;$('bagMsg100').textContent='';bagRefresh100(true)});
 $('bagUse100').onclick=()=>{if(!bagFocus100||busy100())return;selected=bagFocus100;useSelected();bagRefresh100()};
 $('bagRecipes100').onclick=()=>{if(bagFocus100){const k=bagFocus100;bagClose100();openRecipesFor100(k)}};
 const drop=n=>{const k=bagFocus100;if(!k||busy100())return;const count=dropCount100(k,n);if(!count)return;if((count>1||items[k].uses&&(s.equip===k||s.armor===k||s.clothing===k))&&!confirm('Thả '+count+' '+names[k]+' xuống đất?'))return;selected=k;dropItem(count);bagRefresh100()};
 $('bagDropOne100').onclick=()=>drop(1);$('bagDropStack100').onclick=()=>{if(bagFocus100)drop(items[bagFocus100].max)};
 $('bagUpgrade100').onclick=upgradeBag100;$('bagCount').setAttribute('aria-label','Mở hành trang / I');$('bagCount').title='Hành trang / I';$('bagCount').setAttribute('aria-expanded','false');
}
// Recipe index supports typed search, material cross-reference and pinned recipes.
let craftQuery100='',craftMat100=null,craftPinsOnly100=false,craftPins100=new Set(),batchQty100=new Map();
const norm100=v=>String(v).normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/gi,'d').toLowerCase().trim();
function readPins100(){try{const v=JSON.parse(localStorage.getItem(KEY+'.craft-prefs100')||'[]');if(Array.isArray(v))craftPins100=new Set(v.filter(k=>Object.hasOwn(recipes,k)))}catch{}}
function togglePin100(k){if(!Object.hasOwn(recipes,k))return;if(craftPins100.has(k))craftPins100.delete(k);else craftPins100.add(k);try{localStorage.setItem(KEY+'.craft-prefs100',JSON.stringify([...craftPins100]))}catch{}craftState95='';refreshCraft95(true)}
function recipeMatches100(k){return (!craftMat100||Object.hasOwn(recipes[k],craftMat100))&&(!craftPinsOnly100||craftPins100.has(k))&&(!craftQuery100||norm100(names[k]+' '+Object.keys(recipes[k]).map(a=>names[a]).join(' ')).includes(craftQuery100))}
function craftSearchInit100(){readPins100();$('craftSearch100').oninput=e=>{craftQuery100=norm100(e.target.value);craftFocus95=null;craftState95='';refreshCraft95(true);$('craft').scrollTop=0};$('craftPins100').onclick=()=>{craftPinsOnly100=!craftPinsOnly100;$('craftPins100').setAttribute('aria-pressed',String(craftPinsOnly100));craftFocus95=null;refreshCraft95(true);$('craft').scrollTop=0};$('craftMat100').onclick=()=>{craftMat100=null;$('craftMat100').hidden=true;craftFocus95=null;refreshCraft95(true)}}
function openRecipesFor100(k){craftMat100=k;craftPinsOnly100=false;craftQuery100='';$('craftSearch100').value='';$('craftPins100').setAttribute('aria-pressed','false');$('recipeFilter').value='all';$('craftReady95').setAttribute('aria-pressed','false');$('craftMat100').textContent='Dùng '+names[k]+' · ×';$('craftMat100').hidden=false;craftFocus95=null;$('craft').hidden=false;refreshCraft95(true);$('craft').scrollTop=0}
function batchHTML100(k){const counts=craftCounts100(k).filter(n=>n>1);if(!counts.length)return '';let qty=batchQty100.get(k);if(!counts.includes(qty))qty=counts[0];batchQty100.set(k,qty);return '<div class="batch100"><label>Số lượng</label><select data-batchqty100="'+k+'" aria-label="Số lượng '+names[k]+'">'+counts.map(n=>'<option value="'+n+'" '+(n===qty?'selected':'')+'>'+n+'</option>').join('')+'</select><button type="button" data-batch100="'+k+'">Chế nhiều</button></div>'}
'''
# NOTE: HTML/JS strings are internal and only the final assembled game is delivered.
def workbench_patch(s):
 def once(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:160],s.count(a))
  s=s.replace(a,b,1)
 once('<div id="craft" class="panel" hidden></div>',HTML+'<div id="craft" class="panel" hidden></div>')
 once('</style><body>','</style><style>'+CSS+'</style><body>')
 once('const recipeOrder95=',JS+'\nconst recipeOrder95=')
 # All actual gameplay capacity gates share the new capacity; old saves retain 16.
 a=s.index('const CAP=16');b=a+len('const CAP=16')
 s=s[:b]+re.sub(r'\bCAP\b','bagCapacity100()',s[b:])
 # The capacity helper is inserted after CAP, so restore its single reference to the constant.
 once('function bagCapacity100(v=s){return bagCapacity100()+','function bagCapacity100(v=s){return CAP+')
 once('function migrate(v){v.startSeason99','function migrate(v){v.bagUpgrade100=v.bagUpgrade100??0;v.startSeason99')
 once('function valid(v){return v&&World99.valid(v)','function valid(v){return v&&(v.bagUpgrade100===undefined||v.bagUpgrade100===0||v.bagUpgrade100===1)&&World99.valid(v)')
 # Use actual crafting path, with a bounded integer quantity and capacity check.
 once('function craft(k){if(paused||s.dead||transition||job)return;spoil();if(!permitted(k))return;if(BUILD[k])','function craft(k,count=1){if(paused||s.dead||transition||job||placement)return;spoil();if(!permitted(k)||!Number.isInteger(count)||count<1||count>20||count>1&&!batchable100(k))return;if(!craftFits100(k,count))return notice(count>1?"Thiếu nguyên liệu hoặc túi đầy.":"Túi đã đầy.");if(BUILD[k])')
 once('for(const [n,v] of Object.entries(recipes[k]))future[n]-=v;future[k]=(future[k]||0)+1;','for(const [n,v] of Object.entries(recipes[k]))future[n]-=v*count;future[k]=(future[k]||0)+count;')
 once('for(const [n,v] of Object.entries(recipes[k]))consume(n,v);if(k===\'fire\')','for(const [n,v] of Object.entries(recipes[k]))consume(n,v*count);if(k===\'fire\')')
 once('else{add(k);selected=k;if(items[k].uses)equipItem(k,false);','else{add(k,count);selected=k;if(items[k].uses)equipItem(k,false);')
 once("notice('Đã chế tạo '+names[k]);hud()}","notice('Đã chế tạo '+(count>1?count+' ':'')+names[k]);hud()}")
 # A dropped stack preserves the earliest expiry metadata and existing gear semantics.
 once('function dropItem(){if(paused||transition||job||s.dead||!selected||!has(selected))return;','function dropItem(quantity=1){if(paused||transition||job||s.dead||!selected||!has(selected))return;')
 once('const n=1,a=s.dropSeq*2.39996,d={id:++s.dropSeq,k,n,','const n=dropCount100(k,quantity),a=s.dropSeq*2.39996,d={id:++s.dropSeq,k,n,')
 once("notice('Đã thả '+names[k]);hud()}","notice('Đã thả '+n+' '+names[k]);hud()}")
 once("spoil();if(!canAdd(d.k,d.n))return notice('Túi đã đầy.');add(d.k,d.n);if(items[d.k].uses)s.tools[d.k][s.tools[d.k].length-1]=d.dur;if(FOOD[d.k])s.freshness[d.k].splice(-d.n,d.n,...d.exp);dropsHere().splice(dropsHere().indexOf(d),1);faceToward(d.x,d.y);poseAction('pickup',.35);notice('Đã nhặt '+names[d.k]);hud()",
 "spoil();const n=fitPickup100(d);if(!n)return notice('Túi đã đầy.');add(d.k,n);if(items[d.k].uses)s.tools[d.k][s.tools[d.k].length-1]=d.dur;if(FOOD[d.k]){d.exp.sort((a,b)=>a-b);s.freshness[d.k].splice(-n,n,...d.exp.splice(0,n))}d.n-=n;if(!d.n)dropsHere().splice(dropsHere().indexOf(d),1);faceToward(d.x,d.y);poseAction('pickup',.35);notice('Đã nhặt '+n+' '+names[d.k]+(d.n?' · còn '+d.n+' dưới đất':''));hud()")
 # New bag and inventory details, without removing the quickbar.
 once("$('bagCount').onclick=()=>{$('inventory').classList.toggle('expanded')};","$('bagCount').onclick=bagToggle100;bagInit100();")
 once("setHudText($('bagCount'),'Túi '+slots()+'/'+bagCapacity100());","setHudText($('bagCount'),'Túi '+slots()+'/'+bagCapacity100());bagRefresh100();")
 once('function resetRuntime(){Trail96.clear();Inventory97.reset();','function resetRuntime(){bagClose100();Trail96.clear();Inventory97.reset();')
 once('function lobbyShow98(){lobbyOpen98=true;','function lobbyShow98(){bagClose100();lobbyOpen98=true;')
 once('if(on){cancelBuild();closeChest();storageHUD()}paused=on;','if(on){bagClose100();cancelBuild();closeChest();storageHUD()}paused=on;')
 once("let k=e.key.toLowerCase();if(lobbyOpen98", "let k=e.key.toLowerCase();if(bagIsOpen100()){if(k==='escape'||k==='i'&&!['INPUT','SELECT','TEXTAREA'].includes(e.target.tagName)){e.preventDefault();bagClose100()}return}if(e.target?.closest?.('#craft,#storage')&&e.target?.matches?.('input,textarea,select,[contenteditable=true]')&&!lobbyOpen98){if(k==='escape'){e.target.blur();$('craft').hidden=true}return}if(k==='i'&&!paused&&!lobbyOpen98){e.preventDefault();bagToggle100();return}if(k==='escape'&&!paused&&!lobbyOpen98&&!$('craft').hidden){e.preventDefault();$('craft').hidden=true;return}if(lobbyOpen98")
 once("$('craftBtn').onclick=()=>{$('craft').hidden=!$('craft').hidden;hud()};","$('craftBtn').onclick=()=>{bagClose100();$('craft').hidden=!$('craft').hidden;hud()};")
 # Extend existing catalog, selectors and row lifecycle remain compatible.
 once('</button></div></header><div id="craftList95">','</button></div><div class="craftSearchRow100"><input id="craftSearch100" type="search" placeholder="Tên hoặc nguyên liệu" aria-label="Tìm công thức" autocomplete="off"><button id="craftPins100" type="button" aria-pressed="false">★ Ghim</button></div><button id="craftMat100" type="button" hidden></button></header><div id="craftList95">')
 once(" $('repairGear').onclick=repairEquipment;"," $('repairGear').onclick=repairEquipment;craftSearchInit100();")
 once(" root.onclick=e=>{\n  const info=", " root.addEventListener('change',e=>{const q=e.target.closest('[data-batchqty100]');if(q)batchQty100.set(q.dataset.batchqty100,Number(q.value))});\n root.onclick=e=>{\n  const pin=e.target.closest('[data-pin100]');if(pin){togglePin100(pin.dataset.pin100);return}const batch=e.target.closest('[data-batch100]');if(batch){const k=batch.dataset.batch100,qty=Number(batch.parentElement.querySelector('select').value);craft(k,qty);refreshCraft95(true);return}\n  const info=")
 once("</small></span></button><button type=\"button\" class=\"recipeMake95\"","</small></span></button><button type=\"button\" class=\"recipePin100\" data-pin100=\"'+k+'\" aria-label=\"Ghim '+names[k]+'\" aria-pressed=\"false\">☆</button><button type=\"button\" class=\"recipeMake95\"")
 once("detail:el.querySelector('.recipeDetail95'),ready:false","detail:el.querySelector('.recipeDetail95'),pin:el.querySelector('[data-pin100]'),ready:false")
 once("+'</p>';\n if(row.detail.dataset.content95!==content)","+'</p>'+batchHTML100(k);\n if(row.detail.dataset.content95!==content)")
 once("const state=[group,readyOnly,craftFocus95,","const state=[group,readyOnly,craftFocus95,craftQuery100,craftMat100,craftPinsOnly100,[...craftPins100].join(','),")
 once("const belongs=group==='all'||row.b.dataset.group===group;","const belongs=(group==='all'||row.b.dataset.group===group)&&recipeMatches100(k);")
 once("const ready=!e.busy&&permitted(k),reason=recipeLock95(k,e),","const permittedNow=!e.busy&&permitted(k),ready=permittedNow&&craftFits100(k,1),reason=recipeLock95(k,e)||(permittedNow&&!ready?'Túi đã đầy':null),")
 once("uiData95(row.el,'ready95',String(ready));","uiData95(row.el,'ready95',String(ready));const pinned=craftPins100.has(k);uiAttr95(row.pin,'aria-pressed',String(pinned));uiText95(row.pin,pinned?'★':'☆');")
 once('Túi giới hạn 16 ô. Chạm vật phẩm để chọn; chọn đồ rồi Dùng để trang bị hoặc sử dụng. Thả vật phẩm không cần hoặc chuyển vào rương.','Túi bắt đầu với 16 ô. Chạm biểu tượng túi hoặc I trên PC để xem đồ, lọc, thả chồng và xem công thức dùng vật liệu. Gia cố lên 24 ô bằng 6 cỏ, 2 dây, 2 ván khi gần bàn nghiên cứu. Thanh nhanh vẫn chọn và trang bị trực tiếp.')
 once('PC: WASD / phím mũi tên hoặc','PC: I mở hành trang; WASD / phím mũi tên hoặc')
 # Context-sensitive selected-art and gather target, derived from the existing HUD query.
 once("name=useCaption95(selected)+' '+names[selected];key='use';","name=useCaption95(selected)+' '+names[selected];key=Art95.itemUrl(selected)?.includes('data:image/png;base64,')?'item:'+selected:'use';")
 once('function actionHUD95(){','let gatherContext100=null;\nfunction actionHUD95(drop=null){gatherContext100=drop&&!focusId?drop.k:near?.k||null;')
 once('combatWeapon(),s.armor,s.clothing,$(\'actionsExpand29\')','combatWeapon(),s.armor,s.clothing,gatherContext100,$(\'actionsExpand29\')')
 once("if(id==='attack'){const w=combatWeapon();","if(id==='gather'&&gatherContext100){const k=gatherContext100;name='Thu thập '+(names[k]||k);body=base+' Mục tiêu: '+(names[k]||k)+'.';if(Art95.itemUrl(k)?.includes('data:image/png;base64,'))key='item:'+k}\n if(id==='attack'){const w=combatWeapon();")
 once("actionHUD95()}","actionHUD95(drop)}")
 once("window.__survival={world99:","window.__survival={workbench100:()=>({bagOpen:bagIsOpen100(),capacity:bagCapacity100(),upgraded:s.bagUpgrade100===1,material:craftMat100,pins:[...craftPins100]}),world99:")
 return s
