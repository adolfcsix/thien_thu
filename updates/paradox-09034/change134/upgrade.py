"""S0.90.34: apothecary, original medicines, and extensible roster gallery."""
from pathlib import Path
import hashlib,re,sys,json
ROOT=Path(__file__).resolve().parent
p=Path(sys.argv[1])/'survival.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='4595f534078ec62b8a85248e2d5fdb894abdf27bb9a106ea7dd1090341e4ecfb'
s=p.read_text()
def one(a,b):
 global s
 assert s.count(a)==1,(a[:200],s.count(a))
 s=s.replace(a,b)
s=s.replace('S0.90.33','S0.90.34')
# Registry precedes existing item, recipe, freshness, and save normalization, shared by every use.
one('const COOK102=Object.freeze({stew:',(ROOT/'medicines.js').read_text()+"\nconst COOK102=Object.freeze({...Object.fromEntries(Object.entries(Medicine134.formula).map(([k,f])=>[k,f.seconds])),stew:")
one('// S0.90.34: distinguish fresh food, aged food and last-chance rations.',"""for(const [k,h] of Object.entries(Medicine134.herbs)){names[k]=h.name;items[k]={max:20}}
for(const [k,f] of Object.entries(Medicine134.formula)){names[k]=f.name;items[k]={max:5};recipes[k]=f.materials;FOOD[k]=DAY*f.days;FOOD_STATS[k]=f.stats;if(f.research)TECH.push(k)}
// S0.90.34: distinguish fresh food, aged food and last-chance rations.""")
one("const POT_TECH=['foreststew','flowertea','trailmeal','bloomElixir'];","const POT_TECH=['foreststew','flowertea','trailmeal','bloomElixir',...Object.keys(Medicine134.formula).filter(k=>Medicine134.formula[k].research)];")
# New medicines use the same simulated bite, save rollback, food-grade freshness and potency.
one("const treatment=(k,q=1)=>q>0&&Object.hasOwn(TEA,k)?Math.round(TEA[k]*q):0;","const treatment=(k,q=1)=>Medicine134.is(k)?Medicine134.dose(k,q):q>0&&Object.hasOwn(TEA,k)?Math.round(TEA[k]*q):0;")
one("if(tea&&relieve(v,tea,Math.min(70,tea+18)))return needsCare(v)?'Dược thực giúp giảm thời gian bệnh và nguy cơ.':'Tình trạng tiêu hóa đã ổn định.';","if(tea&&relieve(v,tea,Medicine134.is(k)?Medicine134.exposure(k,q):Math.min(70,tea+18)))return needsCare(v)?'Thuốc giúp giảm thời gian bệnh và nguy cơ.':'Tình trạng tiêu hóa đã ổn định.';\n  const thermal=Medicine134.thermal(v,k,q);if(thermal){v.bodyTemp+=thermal;return 'Thân nhiệt '+(thermal>0?'+':'')+thermal.toFixed(1)+'°.';}")
one("Math.min(risk(v),tea+18)/100*.15","Math.min(risk(v),Medicine134.is(k)?Medicine134.exposure(k,q):tea+18)/100*.15")
one("if(treatment(k,q))return 'Dược thực · giảm tối đa '+treatment(k,q)+'s bệnh';","if(Medicine134.is(k))return Medicine134.effect(k,q);\n  if(treatment(k,q))return 'Dược thực · giảm tối đa '+treatment(k,q)+'s bệnh';")
one("Condition133.treatment(k,q)>0&&Condition133.needsCare(v));","Condition133.treatment(k,q)>0&&Condition133.needsCare(v)||Medicine134.thermal(v,k,q)!==0);")
one("let score=Condition133.careValue(v,k,q)-Condition133.rawDose(k,q)*.0005;","let score=Condition133.careValue(v,k,q)-Condition133.rawDose(k,q)*.0005+(Medicine134.thermal(v,k,q)?0.45:0);")
one("const changes=Condition133.rawDose(k,q)||Condition133.treatment(k,q)&&Condition133.needsCare(s);","const changes=Medicine134.is(k)||Condition133.rawDose(k,q)||Condition133.treatment(k,q)&&Condition133.needsCare(s);")
one("const old={food:s.food,hp:s.hp,san:s.san,gut133:s.gut133};let message='';","const old={food:s.food,hp:s.hp,san:s.san,bodyTemp:s.bodyTemp,gut133:s.gut133};let message='';")
# Original small, statically cached illustrations in the existing painter.
icons=json.loads((ROOT/'icons.json').read_text())
one('const PAINT_ITEMS96=Object.freeze({','const PAINT_ITEMS96=Object.freeze({'+','.join(json.dumps(k)+':'+json.dumps(v) for k,v in icons.items())+',')
one("const ITEM_INFO95=Object.freeze({rootBerryCompote:","const ITEM_INFO95=Object.freeze({...Object.fromEntries(Object.entries(Medicine134.herbs).map(([k,h])=>[k,h.desc+' · '+h.where])),...Object.fromEntries(Object.entries(Medicine134.formula).map(([k,f])=>[k,f.desc+' · '+f.days+' ngày bảo quản.'])),rootBerryCompote:")
one("if(k==='water')return 'Uống';","if(k==='water'||Medicine134.is(k))return 'Uống';")
one("if(FOOD[k])return 'Ăn / F hoặc Dùng / Q.';","if(Medicine134.is(k))return 'Chọn thuốc rồi Uống / Q; hiệu lực giảm theo độ tươi.';\n if(FOOD[k])return 'Ăn / F hoặc Dùng / Q.';")
# A herb node is independent of existing IDs and regrows through the exact existing harvest path.
one("}chunks.set(id,arr);if(chunks.size>96)","}Medicine134.patch(cx,cy,arr,hash,(x,y)=>WorldArt.biome(x,y,hash),SIZE,CHUNK);chunks.set(id,arr);if(chunks.size>96)")
one("takenHere()[j.o.id]=s.t+DAY*(j.tool?5:2);","takenHere()[j.o.id]=s.t+DAY*(Medicine134.herbs[j.k]?.renew||(j.tool?5:2));")
one("if(kind==='herb'){oval(x,y,17,5,","""if(['silverleaf','amberroot','violetbloom'].includes(kind)){
  const tint=kind==='silverleaf'?'#a6c6ad':kind==='amberroot'?'#cbb577':'#8dad80',flower=kind==='violetbloom'?'#c48abf':kind==='amberroot'?'#e0b270':'#d2e9da';
  oval(x,y,17,5,'#22322c66');
  for(let i=0;i<5;i++){const u=x+(i-2)*6,yy=y-15-rand()*12;stroke(a=>{a.moveTo(x,y);a.quadraticCurveTo(u,y-7,u,yy)},'#56734b',2.7);leaf(u,yy+3,6,tint,(i-2)*.35);leaf(u+(i-2)*2,yy+8,4,p.leaf[1],-(i-2)*.35);oval(u,yy,kind==='violetbloom'?4:2.4,kind==='violetbloom'?3.5:2.4,flower);if(kind==='violetbloom')oval(u,yy,1.1,1.1,'#f3d5ac')}
  if(kind==='amberroot'){oval(x,y-2,7,5,'#b8894f');oval(x-3,y-4,3,3,'#dfb87d')}
  if(st.snow>0){q.globalAlpha=st.snow*.85;oval(x-7,y-1,7,2,'#d9e7e6');q.globalAlpha=1}
 }else if(kind==='herb'){oval(x,y,17,5,""")
one("floorKinds116=new Set(['twig','grass','flint','herb','crop'])","floorKinds116=new Set(['twig','grass','flint','herb','crop','silverleaf','amberroot','violetbloom'])")
# Medicine-only consumables are distinguishable in the bag, and fast eating does not waste strong antidote on mere exposure.
one("function bagType100(k){return FOOD[k]?","function bagType100(k){return Medicine134.is(k)?'medicine':FOOD[k]?")
one('<option value="food">Thức ăn</option>','<option value="food">Thức ăn</option><option value="medicine">Dược phẩm</option>')
one("if(!Meal132.canEat(s,k))return notice('Chưa cần món này.');","if(!Meal132.canEat(s,k))return notice(Medicine134.is(k)?'Chưa cần dùng loại thuốc này.':'Chưa cần món này.');")
one("function autoAllowed(v,k,q){const n=rawDose(k,q);return q>0&&(!n||!level(v)&&risk(v)+n<100)}","function autoAllowed(v,k,q){const n=rawDose(k,q);return q>0&&(k!=='clearAntidote'||level(v)>0)&&(!n||!level(v)&&risk(v)+n<100)}")
one("let score=Condition133.careValue(v,k,q)-Condition133.rawDose(k,q)*.0005+(Medicine134.thermal(v,k,q)?0.45:0);","let score=Condition133.careValue(v,k,q)-Condition133.rawDose(k,q)*.0005+(Medicine134.thermal(v,k,q)?0.45:0)-(Medicine134.is(k)&&Condition133.needsCare(v)?Math.max(0,Medicine134.dose(k,q)-Condition133.left(v))*.0002:0);")
one("recover:[['Bệnh đường ruột'","recover:[['Dược liệu và thuốc','Thu hái lá bạc sương ở đồng cỏ, rễ hổ phách vùng đá và hoa tĩnh tâm ở rừng sâu. Dược liệu được tích trữ khô. Tại bếp hầm, chọn nhóm Dược phẩm để pha thuốc nhẹ, thuốc giải mạnh (cần nghiên cứu), thuốc hồi máu, tinh thần, giữ ấm và thanh nhiệt. Dược phẩm cũ giảm hiệu lực; chỉ dùng khi đúng trạng thái.'],['Bệnh đường ruột'")
# Filter separates medication from food while normal cooking UI includes both when visiting a pot.
one('<option value="food">Thực phẩm</option>','<option value="food">Thực phẩm</option><option value="medicine">Dược phẩm</option>')
one("FOOD[k]?'food':FORGE_TECH.includes(k)","Medicine134.is(k)?'medicine':FOOD[k]?'food':FORGE_TECH.includes(k)")
# Keep medicine visible in cooking, also selectable as its own category.
one("group==='discovery'&&Object.hasOwn(EXPERIMENT126,k)||row.b.dataset.group===group","group==='discovery'&&Object.hasOwn(EXPERIMENT126,k)||group==='food'&&Medicine134.is(k)||row.b.dataset.group===group")
one("data-category=\"food\" aria-pressed=\"false\">Thực phẩm</button>","data-category=\"food\" aria-pressed=\"false\">Thực phẩm</button><button data-category=\"medicine\" aria-pressed=\"false\">Dược liệu</button>")
one("if(category==='research')return researchCodex127();","""if(category==='research')return researchCodex127();
 if(category==='medicine')return [...Object.entries(Medicine134.herbs).map(([k,h])=>({key:k,icon:k,name:h.name,kind:'Dược liệu',detail:h.where+' · '+h.desc,stats:['Trong túi '+(s.inv[k]||0),'Tái sinh sau '+h.renew+' ngày','Tích trữ khô']})),...Object.entries(Medicine134.formula).map(([k,f])=>{const req=recipeRequirements124(k);return {key:k,icon:k,name:f.name,kind:'Dược phẩm',detail:f.desc+' '+recipeStation124(k)+' · '+f.days+' ngày bảo quản; thuốc cũ giảm hiệu lực.',stats:['Trong túi '+(s.inv[k]||0),Medicine134.effect(k),...(f.stats[1]?['Máu +'+f.stats[1]]:[]),...(f.stats[2]?['Tinh thần +'+f.stats[2]]:[])],requirements:req,ready:req.every(x=>x.have>=x.need)}})];""")
one("if(!['recipes','building','gear','food','boss','character','inventory','research'].includes(category))","if(!['recipes','building','gear','food','medicine','boss','character','inventory','research'].includes(category))")
one("Object.entries(FOOD_STATS).filter(([k])=>recipeVisible126(k)).map","Object.entries(FOOD_STATS).filter(([k])=>!Medicine134.is(k)&&recipeVisible126(k)).map")
one("kind:BUILD[k]?'Công trình':FOOD_STATS[k]?'Món ăn':","kind:BUILD[k]?'Công trình':Medicine134.is(k)?'Dược phẩm':FOOD_STATS[k]?'Món ăn':")
one("kind:equipped?'Đang trang bị':FOOD[k]?'Thực phẩm':","kind:equipped?'Đang trang bị':Medicine134.is(k)?'Dược phẩm':Medicine134.isHerb(k)?'Dược liệu':FOOD[k]?'Thực phẩm':")
one("let portions=0,safe=0,raw=0,remedies=0,","let portions=0,safe=0,raw=0,remedies=0,gutRemedies=0,")
one("if(Condition133.treatment(k,q))remedies++;","if(Condition133.treatment(k,q)){remedies++;gutRemedies++}")
one("return {portions,safe,raw,remedies,near,","return {portions,safe,raw,remedies,gutRemedies,near,")
one("portions++;if(q===.6)near++;const a=Meal132.stats(v,k,exp);","if(Medicine134.is(k)){remedies++;if(Condition133.treatment(k,q))gutRemedies++;continue}portions++;if(q===.6)near++;const a=Meal132.stats(v,k,exp);")
one("Đang bệnh · '+q.remedies+' phần dược thực trong túi.","Đang bệnh · '+q.gutRemedies+' phần thuốc hỗ trợ tiêu hóa trong túi.")
# Card gallery preserves button identity, supports native swipe/scroll and keyboard focus without role switch.
for key,form,trait,stats in [('tut','Nhật · Nguyệt','Cân bằng sức bền và chiến đấu',(120,150,110)),('chip','6 hình thái','Tinh thần mạnh, biến đổi linh hoạt',(90,125,140))]:
 pat=r'(<button class="lobbyChar98" data-character="'+key+r'" aria-pressed="(?:true|false)">)(<img [^>]+>)(<strong>[^<]+</strong>)<em>[^<]+</em><span class="roleTrait132">[^<]+</span>(<small>[^<]+</small>)(</button>)'
 m=re.search(pat,s);assert m,key
 st=''.join('<span><b>'+str(n)+'</b>'+label+'</span>' for n,label in zip(stats,['Máu','No','Tâm']))
 replacement=m[1]+'<div class="rolePortrait134"><span class="roleForm134">'+form+'</span>'+m[2]+'</div><div class="roleBody134">'+m[3]+'<em>'+trait+'</em><div class="roleStats134" aria-label="Chỉ số tối đa">'+st+'</div>'+m[4]+'</div>'+m[5]
 one(m[0],replacement)
one('<h2>Nhân vật</h2><span>Bản lưu riêng theo nhân vật</span>','<h2>Nhân vật</h2><span>Hồ sơ và thế giới riêng</span>')
one("for(const b of $('lobbyCharacters98').querySelectorAll('button'))b.onclick=()=>lobbySwitch98(b.dataset.character);","""const roster=$('lobbyCharacters98');const cards=Array.from(roster.querySelectorAll('button[data-character]'));
 for(const [i,b] of cards.entries()){b.onclick=()=>lobbySwitch98(b.dataset.character);b.onkeydown=e=>{if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;e.preventDefault();const n=e.key==='Home'?0:e.key==='End'?cards.length-1:(i+(e.key==='ArrowLeft'?cards.length-1:1))%cards.length;cards[n].focus({preventScroll:true});cards[n].scrollIntoView({block:'nearest',inline:'nearest'});}}""")
one('<p id="readyForecast132" class="readyForecast132"></p>','<button id="readyMedicine134" type="button" class="ready134-med"><span class="medMini134" aria-hidden="true">✚</span><span><strong>Dược liệu &amp; thuốc</strong><small id="readyMedicineHint134"></small></span><span aria-hidden="true">›</span></button><p id="readyForecast132" class="readyForecast132"></p>')
one("$('readyAdvice132').textContent=advice;","$('readyAdvice132').textContent=advice;\n $('readyMedicineHint134').textContent=Object.keys(Medicine134.herbs).reduce((n,k)=>n+(s.inv[k]||0),0)+' dược liệu · '+q.remedies+' thuốc/dược thực · '+q.gutRemedies+' hỗ trợ tiêu hóa';")
# Inspect-only shortcut uses existing lobby route rather than a new screen.
one("function lobbyReadyInit132(){","function lobbyReadyInit132(){\n $('readyMedicine134').onclick=()=>{lobbySet98('codex');codexTab124('medicine')};")
one('</style><style id="conditionStyle133">','</style><style id="conditionStyle133">') if False else None
# Append CSS after previous condition-specific styles, before head ends.
one('<style id="conditionStyle133">','<style id="lobbyGallery134">'+(ROOT/'card.css').read_text()+'</style><style id="conditionStyle133">')
tmp=p.with_suffix('.tmp');tmp.write_text(s);tmp.replace(p);print(hashlib.sha256(p.read_bytes()).hexdigest())
