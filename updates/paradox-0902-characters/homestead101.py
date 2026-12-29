"""Survival garden workbench: explicit crop actions and live, season-aware planning."""
HTML = '''
<div id="plotShade101" hidden aria-hidden="true"></div>
<section id="plotPanel101" hidden role="dialog" aria-modal="true" aria-labelledby="plotTitle101">
<header class="plotHeader101"><div><h2 id="plotTitle101">Vườn sinh tồn</h2><small id="plotSeason101"></small></div><button id="plotClose101" type="button" aria-label="Đóng vườn">×</button></header>
<div class="plotBody101">
<section class="plotState101"><div class="plotHero101"><i id="plotArt101"></i><div><strong id="plotCrop101"></strong><small id="plotStage101"></small></div></div>
<div id="plotMeters101" class="plotMeters101"></div><p id="plotForecast101" class="plotNote101"></p><p id="plotRotation101" class="plotNote101"></p><div id="plotMessage101" role="status" aria-live="polite"></div></section>
<section class="plotWork101"><h3 id="plotSeedTitle101">Gieo hạt</h3><div id="plotSeeds101" class="plotSeeds101"></div>
<h3>Chăm đất và thu hoạch</h3><div id="plotCare101" class="plotCare101"></div>
<p id="plotHarvest101" class="plotNote101"></p></section>
</div></section>
'''
CSS = '''
#plotShade101[hidden],#plotPanel101[hidden],#plotPanel101 [hidden]{display:none!important}
#plotShade101{position:fixed;inset:0;background:#14221991;z-index:20;touch-action:none}
#plotPanel101{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:21;width:min(750px,calc(100vw - 28px));max-height:calc(100dvh - 20px);overflow:auto;overscroll-behavior:contain;background:#28372e;color:#f1e6c9;border:1px solid #a59a70;border-radius:13px;text-align:left;font:13px system-ui,sans-serif;box-shadow:0 10px 30px #1119}
#plotPanel101 *{box-sizing:border-box}#plotPanel101 h2,#plotPanel101 h3,#plotPanel101 p{margin:0}#plotPanel101 h2{font:700 19px system-ui}#plotPanel101 h3{font-size:13px;margin:0 0 6px;color:#e3d3a7}
.plotHeader101{display:flex;justify-content:space-between;align-items:center;padding:8px 13px;background:#344637;border-bottom:1px solid #aa996b66;position:sticky;top:0;z-index:1}.plotHeader101 small{color:#d3c7a1;font-size:12px}
#plotPanel101 button{min-height:44px;border:1px solid #8e865c;border-radius:8px;background:#3b4c3a;color:#f3e8cc;font:600 12px system-ui;cursor:pointer;margin:0;padding:4px 7px;text-align:left}
#plotPanel101 button:disabled{opacity:.46;cursor:default}#plotPanel101 button:focus-visible{outline:2px solid #efca7b}#plotClose101{min-width:44px;text-align:center!important;font-size:23px!important}
.plotBody101{display:grid;grid-template-columns:minmax(0,0.95fr) minmax(0,1.25fr);gap:10px;padding:12px}.plotState101,.plotWork101{min-width:0;padding:10px;border:1px solid #93875b75;border-radius:9px;background:#202e25}.plotHero101{display:flex;align-items:center;gap:10px;margin-bottom:9px}
.plotHero101 i{flex:0 0 72px;height:72px;background:#3b493a;border:1px solid #958759;border-radius:10px;display:grid;place-items:center}.plotHero101 i img,.plotHero101 i svg{width:62px;height:62px;object-fit:contain}.plotHero101 strong{font-size:17px;display:block}.plotHero101 small{display:block;color:#d4cca8;margin-top:3px}
.plotMeters101{display:grid;gap:6px}.plotMeter101{display:grid;grid-template-columns:66px 1fr 36px;align-items:center;gap:7px;font-size:12px}.plotMeter101 span:last-child{text-align:right;font-variant-numeric:tabular-nums}.plotMeter101 progress{width:100%;height:8px;accent-color:#a1bc75}.plotMeter101[data-meter="moisture"] progress{accent-color:#86b9cc}.plotMeter101[data-meter="nutrients"] progress{accent-color:#d6af6e}.plotMeter101[data-meter="pest"] progress{accent-color:#d89071}
#plotPanel101 .plotNote101{font-size:12px;line-height:1.35;color:#d7cba9;margin-top:8px}.plotSeeds101{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;margin-bottom:10px}.plotSeeds101 button{min-height:96px;display:grid;justify-items:center;align-content:start;gap:1px;text-align:center!important}.plotSeeds101 button i{width:40px;height:40px;display:grid;place-items:center}.plotSeeds101 button i img,.plotSeeds101 button i svg{width:38px;height:38px;object-fit:contain}.plotSeeds101 small,.plotCare101 small{display:block;font-size:11px;font-weight:400;color:#dacfae}.plotSeeds101 [data-fit="good"]{border-color:#b4c783}.plotSeeds101 [data-fit="poor"]{border-color:#936b58}.plotCare101{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}.plotCare101 button{display:flex;align-items:center;gap:6px}.plotCare101 i{width:31px;height:31px;flex:0 0 31px;display:grid;place-items:center}.plotCare101 i img,.plotCare101 i svg{width:30px;height:30px;object-fit:contain}.plotCare101 [data-plot-action="harvest"]{grid-column:1/-1;background:#52613c}.plotCare101 button span{min-width:0}
#plotMessage101{font-size:12px;color:#f2db9d;margin-top:7px;min-height:16px}
@media(max-height:450px) and (orientation:landscape){#plotPanel101{width:min(710px,calc(100vw - 24px))}.plotHeader101{padding:4px 9px}.plotHeader101 h2{font-size:16px!important}.plotBody101{padding:6px;gap:6px}.plotState101,.plotWork101{padding:6px}.plotHero101{margin-bottom:5px}.plotHero101 i{flex-basis:48px;height:48px}.plotHero101 i img,.plotHero101 i svg{width:42px;height:42px}.plotMeters101{gap:4px}.plotSeeds101{margin-bottom:5px}.plotSeeds101 button{min-height:78px}.plotSeeds101 button i{height:29px;width:29px}.plotSeeds101 button i img,.plotSeeds101 button i svg{height:29px;width:29px}#plotPanel101 .plotNote101{font-size:11px;margin-top:5px}}
'''
JS = '''
// Same farming rules for direct management, keyboard B and legacy plot-care button.
const PLOT_SEEDS101=Object.freeze({seed:'crop',herbseed:'herb',berryseed:'berry'});
const PLOT_CARE101=Object.freeze({water:['water','Tưới nước',55],compost:['compost','Bón phân ủ',85],rot:['rot','Bón đồ hỏng',55],pest:['herb','Trị sâu bệnh',40],harvest:['crop','Thu hoạch',0]});
function plotQuote101(b,a){
 if(!b||b.k!=='plot')return 'Không có ruộng';
 if(Object.hasOwn(PLOT_SEEDS101,a))return b.planted?'Đã có cây':!has(a)?'Thiếu '+names[a]:'';
 if(a==='harvest'){if(!b.planted||b.growth<100)return 'Cây chưa chín';const k=b.cropKind||'crop',seed=Object.keys(PLOT_SEEDS101).find(x=>PLOT_SEEDS101[x]===k)||'seed';const next={...s.inv,[k]:(s.inv[k]||0)+cropYield(b),[seed]:(s.inv[seed]||0)+1};return slots(next)>bagCapacity100()?'Túi không đủ chỗ':''}
 const q=PLOT_CARE101[a];if(!q)return 'Không hợp lệ';
 if(a==='water'&&b.moisture>=85)return 'Đất đủ ẩm';
 if((a==='rot'||a==='compost')&&b.nutrients>=85)return 'Đất đủ dinh dưỡng';
 if(a==='pest'&&(!b.planted||b.pest<15))return 'Chưa cần trị sâu';
 if(!has(q[0]))return 'Thiếu '+names[q[0]];
 return '';
}
function plotAction101(b,a){
 if(!b||b.k!=='plot'||paused||s.dead||transition||job||placement||underground()||!s.buildings.includes(b)||Math.hypot(b.x-s.x,b.y-s.y)>80)return '';
 spoil();const reason=plotQuote101(b,a);if(reason){notice(reason);return reason}
 let result='';
 if(Object.hasOwn(PLOT_SEEDS101,a)){consume(a);b.planted=true;b.growth=0;b.cropKind=PLOT_SEEDS101[a];const rotated=b.lastCrop&&b.lastCrop!==b.cropKind;if(rotated)b.pest=Math.max(0,b.pest-25);result='Đã gieo '+names[a]+(rotated?' · Luân canh giảm sâu bệnh.':'.')}
 else if(a==='harvest'){const crop=b.cropKind||'crop',seed=Object.keys(PLOT_SEEDS101).find(x=>PLOT_SEEDS101[x]===crop)||'seed',n=cropYield(b);add(crop,n);add(seed);b.repeatCrop=b.lastCrop===crop?Math.min(3,b.repeatCrop+1):1;b.lastCrop=crop;b.planted=false;b.growth=0;delete b.cropKind;result='+'+n+' '+names[crop]+', +1 '+names[seed]+'.'}
 else{const [k,label,amt]=PLOT_CARE101[a];consume(k);if(a==='water')b.moisture=Math.min(100,b.moisture+amt);else if(a==='pest')b.pest=Math.max(0,b.pest-amt);else b.nutrients=Math.min(100,b.nutrients+amt);result=label+' · Hoàn tất.'}
 action=.45;poseAction('craft',.35);notice(result);hud();save();return result;
}
function legacyPlot101(b){const a=selected==='compost'&&has('compost')&&(!b.planted||b.growth<100)?'compost':!b.planted?(Object.hasOwn(PLOT_SEEDS101,selected)?selected:'seed'):b.growth>=100?'harvest':selected==='water'&&has('water')?'water':selected==='rot'&&has('rot')?'rot':null;if(a)return plotAction101(b,a);notice('Chọn nước sương hoặc thức ăn hỏng để chăm cây.');}
function plotForecast101(b,idx){
 const rate=CROP_RATES8912[b.cropKind||'crop'][idx]*(1-b.pest*.006),left=Math.max(0,100-b.growth),water=Math.max(0,Math.ceil((left*.65+5-b.moisture)/55)),fert=Math.max(0,Math.ceil((left*.55+5-b.nutrients)/55));return {rate,days:left/100*1.5/rate,water,fert,yield:cropYield(b)};
}
let plotId101=null,plotRenderKey101='',plotArtKey101='';
function plotRef101(){if(plotId101===null||underground())return null;const b=buildingByKey(plotId101);return b?.k==='plot'&&Math.hypot(b.x-s.x,b.y-s.y)<=80?b:null}
function plotIsOpen101(){return !$('plotPanel101').hidden}
function plotClose101(){if(!plotIsOpen101())return;plotId101=null;$('plotPanel101').hidden=true;$('plotShade101').hidden=true;clear()}
function plotOpen101(){const b=nearBuild();if(b?.k!=='plot'||busy100())return;bagClose100();closeChest();$('craft').hidden=true;$('actionHelp95').hidden=true;clear();plotId101=b.id;plotRenderKey101='';$('plotMessage101').textContent='';$('plotPanel101').hidden=false;$('plotShade101').hidden=false;plotRefresh101()}
function plotFit101(rate){return rate>=1.1?'good':rate<.6?'poor':'normal'}
function plotRefresh101(){
 if(!plotIsOpen101())return;const b=plotRef101();if(!b||paused||lobbyOpen98||s.dead||placement||transition||leavingMode){plotClose101();return}
 const c=climate(),k=b.planted?(b.cropKind||'crop'):'plot',growth=Math.floor(b.growth),moisture=Math.floor(b.moisture),nutrients=Math.floor(b.nutrients),pest=Math.floor(b.pest),busy=busy100(),counts=[...Object.keys(PLOT_SEEDS101),...Object.values(PLOT_CARE101).map(x=>x[0])].map(k=>s.inv[k]||0);
 const key=[b.id,k,growth,moisture,nutrients,pest,b.lastCrop,b.repeatCrop,c.idx,c.day,busy,slots(),bagCapacity100(),...counts,plotQuote101(b,'harvest')].join('|');if(key===plotRenderKey101)return;plotRenderKey101=key;
 if(plotArtKey101!==k){$('plotArt101').innerHTML=artImage95(k);plotArtKey101=k}
 uiText95($('plotSeason101'),c.season+' · Ngày '+c.day+' · Ruộng #'+b.id);
 uiText95($('plotCrop101'),b.planted?names[k]:'Đất chưa gieo');
 uiText95($('plotStage101'),!b.planted?'Chuẩn bị đất':growth>=100?'Đã chín · có thể thu hoạch':b.moisture<=5?'Ngừng lớn · thiếu nước':b.nutrients<=5?'Ngừng lớn · thiếu phân':growth<30?'Cây non':growth<65?'Đang phát triển':'Sắp chín');
 for(const [m,n] of Object.entries({growth,moisture,nutrients,pest})){const el=$('plotMeters101').querySelector('[data-meter='+m+']');el.querySelector('progress').value=n;uiText95(el.lastElementChild,n+'%')}
 const f=b.planted?plotForecast101(b,c.idx):null,fmt=n=>n.toFixed(1).replace('.',',');
 uiText95($('plotForecast101'),!f?'Chọn hạt hợp mùa; tưới và bón trước khi gieo.':growth>=100?'Dự kiến ngay lúc này: '+f.yield+' sản phẩm và 1 hạt.':'Tốc độ hiện tại: khoảng '+fmt(f.days)+' ngày nếu đủ nước, phân và không đổi mùa. Ước tính cần thêm '+f.water+' nước / '+f.fert+' phân thường (chưa tính mưa).');
 uiText95($('plotRotation101'),b.lastCrop?'Vụ trước: '+names[b.lastCrop]+' ×'+b.repeatCrop+'. Đổi loại cây giảm 25% sâu bệnh.':'Luân canh giúp hạn chế sâu bệnh. Đất quá ướt hoặc khô cũng làm tăng sâu bệnh.');
 for(const [seed,crop] of Object.entries(PLOT_SEEDS101)){const el=$('plotSeeds101').querySelector('[data-plot-action='+seed+']'),rate=CROP_RATES8912[crop][c.idx];el.dataset.fit=plotFit101(rate);uiText95(el.querySelector('small'),(rate>=1.1?'Hợp mùa':rate<.6?'Chậm lớn':'Ổn định')+' · ×'+String(rate).replace('.',','));uiText95(el.querySelector('em'),'Có '+(s.inv[seed]||0));el.disabled=busy||!!plotQuote101(b,seed);}
 for(const [a,[item,label,amt]] of Object.entries(PLOT_CARE101)){const el=$('plotCare101').querySelector('[data-plot-action='+a+']'),reason=plotQuote101(b,a);el.disabled=busy||!!reason;uiText95(el.querySelector('small'),reason|| (a==='harvest'?'Nhận '+cropYield(b)+' sản phẩm + 1 hạt':'Có '+(s.inv[item]||0)+' · '+(a==='pest'?'-':'+')+amt+' điểm'))}
 uiText95($('plotHarvest101'),b.planted?'Sản lượng phụ thuộc sâu bệnh, độ ẩm và dinh dưỡng tại lúc thu hoạch.':'Có thể tưới nước hoặc bón phân ngay cả khi đất chưa gieo.');
}
function plotInit101(){
 $('plotClose101').onclick=plotClose101;$('plotShade101').onclick=plotClose101;$('plotJournal101').onclick=plotOpen101;
 $('plotMeters101').innerHTML=Object.entries({growth:'Sinh trưởng',moisture:'Độ ẩm',nutrients:'Dinh dưỡng',pest:'Sâu bệnh'}).map(([k,n])=>'<div class="plotMeter101" data-meter="'+k+'"><span>'+n+'</span><progress value="0" max="100" aria-label="'+n+'"></progress><span>0%</span></div>').join('');
 $('plotSeeds101').innerHTML=Object.entries(PLOT_SEEDS101).map(([k,crop])=>'<button type="button" data-plot-action="'+k+'"><i>'+artImage95(crop)+'</i><strong>'+names[crop]+'</strong><small></small><em style="font-style:normal;font-size:11px"></em></button>').join('');
 $('plotCare101').innerHTML=Object.entries(PLOT_CARE101).map(([a,[k,label]])=>'<button type="button" data-plot-action="'+a+'"><i>'+artImage95(k)+'</i><span>'+label+'<small></small></span></button>').join('');
 $('plotPanel101').addEventListener('click',e=>{const a=e.target.closest('[data-plot-action]');if(!a||a.disabled||busy100())return;const b=plotRef101();if(!b)return plotClose101();const result=plotAction101(b,a.dataset.plotAction);uiText95($('plotMessage101'),result);plotRefresh101()});
}
'''
def homestead_patch(s):
 def once(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:120],s.count(a))
  s=s.replace(a,b,1)
 once('<button id="plotCare" hidden>', '<button id="plotJournal101" hidden>Quản lý ruộng</button><button id="plotCare" hidden>')
 once('<div id="craft" class="panel" hidden></div>',HTML+'<div id="craft" class="panel" hidden></div>')
 once('</style><body>','</style><style>'+CSS+'</style><body>')
 once('function cropYield(b){',JS+'\nfunction cropYield(b){')
 a=s.index("if(b.k==='plot'){",s.index('function farmInteract(b){'))
 z=s.index("else if(b.k==='dew')",a)
 s=s[:a]+"if(b.k==='plot'){return legacyPlot101(b)}"+s[z:]
 a=s.index('function treatPlot(){');z=s.index('function plotLabel',a)
 s=s[:a]+"function treatPlot(){const b=nearBuild();if(b?.k==='plot'&&b.planted&&b.pest>=15)plotAction101(b,'pest')}\n"+s[z:]
 once("function buildingHUD(){const b=nearBuild();","function buildingHUD(){const b=nearBuild();$('plotJournal101').hidden=b?.k!=='plot';$('plotJournal101').disabled=!!placement||!!job||!!transition;plotRefresh101();")
 once('function bagToggle100(){if(bagIsOpen100())','function bagToggle100(){plotClose101();if(bagIsOpen100())')
 once("if(on){bagClose100();cancelBuild();","if(on){plotClose101();bagClose100();cancelBuild();")
 once('let k=e.key.toLowerCase();if(bagIsOpen100())',"let k=e.key.toLowerCase();if(plotIsOpen101()){if(k==='escape'){e.preventDefault();plotClose101()}return}if(bagIsOpen100())")
 once("bagInit100();","bagInit100();plotInit101();")
 once("window.__survival={workbench100:","window.__survival={garden101:()=>({open:plotIsOpen101(),plot:plotRef101()?.id||null}),workbench100:")
 # crop-kind validity is already checked by existing validator; no new persistent fields.
 return s
