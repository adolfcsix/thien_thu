from pathlib import Path
import hashlib,sys,json
root=Path(__file__).resolve().parent
p=Path(sys.argv[1])/'survival.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='59d60c1c46e26b3ecdaf751157f24ca81820288c5d19bb94885aa769a7582450'
s=p.read_text()
def one(a,b):
 global s
 assert s.count(a)==1,(a[:160],s.count(a))
 s=s.replace(a,b)
def section(a,b,filename):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+(root/filename).read_text()+'\n'+s[j:]
s=s.replace('S0.90.35','S0.90.36')
one('const COOK102=Object.freeze({',(root/'preserve.js').read_text()+'\nconst COOK102=Object.freeze({')
one('sageDewTea:14});','sageDewTea:14,trailPorridge:12});')
one('// S0.90.36: distinguish fresh food, aged food and last-chance rations.',"""for(const [k,f] of Object.entries(Preserve136.products)){names[k]=f.name;items[k]={max:10};FOOD[k]=DAY*f.days;FOOD_STATS[k]=f.stats;if(f.materials)recipes[k]=f.materials}
// S0.90.36: distinguish fresh food, aged food and last-chance rations.""")
one('const ITEM_INFO95=Object.freeze({',"const ITEM_INFO95=Object.freeze({...Object.fromEntries(Object.entries(Preserve136.products).map(([k,f])=>[k,f.desc+' · '+f.days+' ngày bảo quản.'])),")
icons=json.loads((root/'icons.json').read_text())
one('const PAINT_ITEMS96=Object.freeze({','const PAINT_ITEMS96=Object.freeze({'+','.join(json.dumps(k)+':'+json.dumps(v) for k,v in icons.items())+',')
section('const Drying112=(()=>{','const DropArt112=','drying.js')
section('function rackStart112(b,n=1){','function farmQuote112','rack.js')
one('<button id="rackBatch112" hidden>Hong nhiều phần</button>',"""<select id="rackChoice136" hidden aria-label="Nguyên liệu hong"><option value="meat">Thịt sống</option><option value="berry">Quả mọng</option><option value="crop">Củ</option></select><button id="rackBatch112" hidden>Hong nhiều phần</button><small id="rackHint136" hidden></small>""")
one("const d=$('rackBatch112');d.hidden=b?.k!=='rack'||!!b.batch;if(!d.hidden){const n=Math.min(3,s.inv.meat||0);setHudText(d,'Hong '+Math.max(1,n)+' phần');d.disabled=busy100()||n<2;}", """const d=$('rackBatch112'),choice=$('rackChoice136'),hint=$('rackHint136');d.hidden=choice.hidden=hint.hidden=b?.k!=='rack'||!!b.batch;
 if(!d.hidden){const k=rackChoice136(),a=Preserve136.availability(s,k),def=Preserve136.source(k);setHudText(d,'Hong '+Math.max(1,a.n)+' phần');d.disabled=busy100()||!a.batch;choice.disabled=busy100();setHudText(hint,a.old?'Nguyên liệu sẽ hỏng trước khi hong xong.':names[def.out]+' · '+def.seconds+'s/phần đầu · có '+a.n+'/3 phần');}""")
one(":'Phơi thịt'):b.k==='pen'"," :('Hong 1 / B')):b.k==='pen'")
# Single action disabled only for idle rack without viable food; let existing active rack collect path decide.
one("$('buildUse').disabled=busy100();setHudText","$('buildUse').disabled=busy100()||b?.k==='rack'&&!b.batch&&!Preserve136.availability(s,rackChoice136()).one;setHudText")
one("$('rackBatch112').onclick=()=>rackStart112(nearBuild(),3);","$('rackChoice136').onchange=buildingHUD;$('rackBatch112').onclick=()=>rackStart112(nearBuild(),3);")
one(":' · '+Drying112.portions(b.batch).length+'/3'",":' · '+names[Preserve136.source(Preserve136.from(b.batch)).out]+' '+Drying112.portions(b.batch).length+'/3'")
one("if(b.k==='rack'&&b.batch){g.fillStyle=b.batch.ready<=s.t?'#875337':'#b36d54';g.strokeStyle='#e0a47c';","if(b.k==='rack'&&b.batch){const kind=Preserve136.from(b.batch);g.fillStyle=kind==='berry'?(b.batch.ready<=s.t?'#704c67':'#a95278'):kind==='crop'?(b.batch.ready<=s.t?'#b68b50':'#dfb76a'):(b.batch.ready<=s.t?'#875337':'#b36d54');g.strokeStyle='#e0a47c';")
# A dry job's output is not a portable craft. Codex supplies true station and raw material.
one("if(category==='food')return Object.entries(FOOD_STATS).filter(([k])=>!Medicine134.is(k)&&recipeVisible126(k)).map(([k,[hunger,hp,san]])=>({key:k", "if(category==='food')return Object.entries(FOOD_STATS).filter(([k])=>!Medicine134.is(k)&&recipeVisible126(k)).map(([k,[hunger,hp,san]])=>({key:k")
one("kind:Condition133.rawDose(k)?'Thực phẩm sống':Condition133.treatment(k)?'Dược thực':'Đã chế biến',detail:'Đang mang: '","kind:Preserve136.product(k)?.source?'Hong khô':Condition133.rawDose(k)?'Thực phẩm sống':Condition133.treatment(k)?'Dược thực':'Đã chế biến',detail:(Preserve136.product(k)?.source?'Giàn hong · '+names[Preserve136.product(k).source]+' · '+Preserve136.source(Preserve136.product(k).source).seconds+'s. ':Preserve136.product(k)?.materials?recipeStation124(k)+' · ':'')+'Đang mang: '")
one("if(k==='salve')return 'Hồi';","if(k==='salve')return 'Hồi';") # retained
one("'sageDewTea','flowertea','bloomElixir'];","'sageDewTea','flowertea','bloomElixir','driedBerry','driedRoot','trailPorridge','trailMix'];")
# Packed ration is an atomic craft (ordinary pot recipe already goes through kitchenTxn102).
one("const end=END_TECH.includes(k)||Object.hasOwn(EXPERIMENT126,k)||Medicine134.is(k),old=end?gearTxn():null;","const end=END_TECH.includes(k)||Object.hasOwn(EXPERIMENT126,k)||Medicine134.is(k)||!!Preserve136.product(k),old=end?gearTxn():null;")
# Pantry bulk actions are explicit and selective. Direct per-stack deposit/withdraw stays unchanged.
one('<button id="pantryQuick102" hidden type="button">Cất nhanh thực phẩm</button>',"""<select id="pantryMode136" hidden aria-label="Nhóm cất lấy nhanh"><option value="food">Cất/lấy nhanh · thực phẩm</option><option value="medicine">Cất/lấy nhanh · dược phẩm</option><option value="all">Cất/lấy nhanh · tất cả</option></select><button id="pantryQuick102" hidden type="button">Cất nhanh thực phẩm</button>""")
one("function pantryOldest111(b){\n let best=null;for(const a of b.store){if(!FOOD[a.k])continue;","function pantryOldest111(b,mode='food',fit=()=>true){\n let best=null;for(const a of b.store){if(!Preserve136.pantryMatch(a.k,mode)||!fit(a.k))continue;")
one("const best=pantryOldest111(b);","const best=pantryOldest111(b,$('pantryMode136').value,k=>canAdd(k,1));")
one("if(!best)return notice('Không có thực phẩm còn tươi.');","if(!best)return notice('Không có món phù hợp hoặc túi đã đầy.');")
one("const keys=Object.keys(FOOD).filter(k=>has(k)).sort","const mode=$('pantryMode136').value,keys=Object.keys(FOOD).filter(k=>has(k)&&Preserve136.pantryMatch(k,mode)).sort")
one("notice('Đã cất '+moved+' thực phẩm · ưu tiên món sắp hỏng')","notice('Đã cất '+moved+' món · ưu tiên hạn gần nhất')")
one("const quick=$('pantryQuick102');quick.hidden=c.k!=='pantry';quick.disabled=c.k!=='pantry'||busy100()||!Object.keys(FOOD).some(k=>has(k)&&depositCapacity23(c,k)>0);","const quick=$('pantryQuick102'),pantryMode=$('pantryMode136'),mode=pantryMode.value;quick.hidden=pantryMode.hidden=c.k!=='pantry';quick.disabled=c.k!=='pantry'||busy100()||!Object.keys(FOOD).some(k=>Preserve136.pantryMatch(k,mode)&&has(k)&&depositCapacity23(c,k)>0);if(!quick.hidden)setHudText(quick,'Cất nhanh '+(mode==='medicine'?'dược phẩm':mode==='all'?'tất cả':'thực phẩm'));")
one("const take=$('pantryTake111'),oldest=c.k==='pantry'?pantryOldest111(c):null;","const take=$('pantryTake111'),oldest=c.k==='pantry'?pantryOldest111(c,mode,k=>canAdd(k,1)):null;")
one("if(!take.hidden)setHudText(take,oldest?'Lấy 1 '+names[oldest.a.k]+' · hạn gần nhất':'Không có món còn tươi');","if(!take.hidden)setHudText(take,oldest?'Lấy 1 '+names[oldest.a.k]+' · hạn gần nhất':'Không có món phù hợp / túi đầy');")
one("setHudText($('storeHint'),summary.total+' món · '+summary.soon+' sắp hỏng · '+summary.expired+' hỏng'+(c.k==='pantry'?' · thời hạn ×2':''));","const stock=c.k==='pantry'?Preserve136.pantryStock(c):null;setHudText($('storeHint'),summary.total+' món · '+summary.soon+' sắp hỏng · '+summary.expired+' hỏng'+(stock?' · '+stock.food+' thực phẩm / '+stock.medicine+' thuốc · thời hạn ×2':''));")
one("$('pantryQuick102').onclick=pantryQuick102;","$('pantryMode136').onchange=buildingHUD;$('pantryQuick102').onclick=pantryQuick102;")
# Report dry production in existing global base dashboard. No player's state mutation.
one("pots:0,cooking:0,mealReady:0,byKind:{}","pots:0,cooking:0,mealReady:0,racks:0,drying:0,dryReady:0,byKind:{}")
one("if(b.k==='pot'){a.pots++;if(b.cook102){if(b.cook102.ready<=s.t)a.mealReady++;else a.cooking++}}","if(b.k==='pot'){a.pots++;if(b.cook102){if(b.cook102.ready<=s.t)a.mealReady++;else a.cooking++}}\n  if(b.k==='rack'){a.racks++;if(b.batch){if(b.batch.ready<=s.t)a.dryReady++;else a.drying++}}")
one("['Bếp có món chín',a.mealReady]])","['Bếp có món chín',a.mealReady],['Giàn đang hong',a.drying+'/'+a.racks],['Giàn chờ thu',a.dryReady]])")
one("craft:[['Cách chế tạo'","craft:[['Hong khô & bảo quản','Đến gần giàn hong, chọn thịt, quả hoặc củ rồi hong 1–3 phần. Nguyên liệu sắp hỏng không thể hong. Quả sấy, củ hong có thể ăn an toàn hoặc nấu cháo/gói lương khô. Tủ bảo quản kéo dài thời hạn còn lại gấp đôi; cất/lấy nhanh theo nhóm thực phẩm hoặc thuốc.'],['Cách chế tạo'")
one('<style id="triageStyle135">','<style id="preserveStyle136">'+(root/'style.css').read_text()+'</style><style id="triageStyle135">')
# Long expedition rations count only nutritious, safe portions with actual remaining life.
one("gutRemedies=0,near=0,nutrition=0,lights=0","gutRemedies=0,near=0,nutrition=0,longSafe=0,lights=0")
one("{safe++;nutrition+=a[0]}if(Condition133.treatment(k,q))","{safe++;nutrition+=a[0];if(a[0]>0&&FOOD[k]>=day*6&&exp-v.t>=day*2)longSafe++}if(Condition133.treatment(k,q))")
one("gutRemedies,near,nutrition,lights,activeLight","gutRemedies,near,nutrition,longSafe,lights,activeLight")
one("$('readyFoodHint132').textContent=q.near?q.near+' phần sắp hỏng · '+q.remedies+' dược thực':q.remedies+' dược thực · '+q.nutrition+' no dự trữ';","$('readyFoodHint132').textContent=q.longSafe+' phần dự trữ dài ngày · '+(q.near?q.near+' sắp hỏng':q.nutrition+' no dự trữ');")
# Avoid retaining the explicit 'all' bulk-transfer mode after leaving a container.
one("function closeChest(){openChest=null;$('storage').hidden=true;chestMarkup=''}","function closeChest(){openChest=null;$('storage').hidden=true;chestMarkup='';const mode=$('pantryMode136');if(mode.value!=='food')mode.value='food'}")
one("let best=null;for(const a of b.store){if(!Preserve136.pantryMatch(a.k,mode)||!fit(a.k))continue;","let best=null;const checked=new Map();for(const a of b.store){if(!Preserve136.pantryMatch(a.k,mode))continue;if(!checked.has(a.k))checked.set(a.k,fit(a.k));if(!checked.get(a.k))continue;")
tmp=p.with_suffix('.tmp');tmp.write_text(s);tmp.replace(p);print(hashlib.sha256(p.read_bytes()).hexdigest())
