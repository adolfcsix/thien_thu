from pathlib import Path
import hashlib,sys,json
root=Path(__file__).resolve().parent
p=Path(sys.argv[1])/'survival.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='44c3b4b0864cd8a16bf022b7fcaf54959a8e81fd0c08b40179e75ed6129ef73e'
s=p.read_text()
def one(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b)
s=s.replace('S0.90.34','S0.90.35')
# More regional medicine: a short-lived crafted dressing and mixed expedition draught.
one("silverTea:{name:'Trà thanh sương'", """fieldCompress:{name:'Băng bạc sương',materials:{silverleaf:1,grass:2},field:true,days:2,stats:[0,12,0],desc:'Băng thảo mộc dã chiến; chế tạo tại chỗ, hồi 12 máu khi tươi.'},
  dewRemedy:{name:'Dược sương hồi phục',materials:{silverleaf:1,violetbloom:1,berry:1,water:1},seconds:14,days:3,stats:[0,0,12],relief:38,exposure:45,desc:'Dưỡng tinh thần nhẹ và giảm triệu chứng tiêu hóa khi đi xa.'},
  silverTea:{name:'Trà thanh sương'""")
one("Object.entries(Medicine134.formula).map(([k,f])=>[k,f.seconds])","Object.entries(Medicine134.formula).filter(([k,f])=>!f.field).map(([k,f])=>[k,f.seconds])")
one("if(f.relief)return 'Thuốc giải · giảm '","if(f.relief)return (k==='dewRemedy'?'Dược phục hồi · giảm ':'Thuốc giải · giảm ')")
# Avoid hiding real treatment benefits; no new update loop.
one("const recipeVisible126=k=>",(root/'triage.js').read_text()+"\nconst recipeVisible126=k=>")
# Keep legacy selector for internal callers but ordinary quick eating doesn't choose medicine.
one("function choose(v){\n  const c=Vitals131.caps(v);","function choose(v,includeMedicine=true){\n  const c=Vitals131.caps(v);")
one("if(!(v.inv[k]>0))continue;const exp=oldest(v,k)","if(!(v.inv[k]>0)||!includeMedicine&&Medicine134.is(k))continue;const exp=oldest(v,k)")
one("k=k||(FOOD[selected]&&has(selected)?selected:Meal132.choose(s));","k=k||(FOOD[selected]&&has(selected)&&!Medicine134.is(selected)?selected:Meal132.choose(s,false));")
one("if(beginInteraction105('eat',{key:k}))hud()","if(beginInteraction105(Medicine134.is(k)?(Medicine134.formula[k].field?'heal':'drink'):'eat',{key:k}))hud()")
one("function useNow105(kind,k){\n if(!has(k))return false;","function useNow105(kind,k){\n if(!has(k))return false;\n if(Medicine134.is(k))return kind===(Medicine134.formula[k].field?'heal':'drink')&&eatNow105(k);")
one("if(k==='water'||Medicine134.is(k))return 'Uống';","if(Medicine134.formula[k]?.field)return 'Băng bó';\n if(k==='water'||Medicine134.is(k))return 'Uống';")
one("if(Medicine134.is(k))return 'Chọn thuốc rồi Uống / Q; hiệu lực giảm theo độ tươi.';","if(Medicine134.is(k))return 'Chọn thuốc rồi Dùng / Q; hiệu lực giảm theo độ tươi.';")
# Field remedies must be atomic under storage failures. Existing table list already excludes all medicine; enforce explicitly.
one("const end=END_TECH.includes(k)||Object.hasOwn(EXPERIMENT126,k),old=end?gearTxn():null;","const end=END_TECH.includes(k)||Object.hasOwn(EXPERIMENT126,k)||Medicine134.is(k),old=end?gearTxn():null;")
one("if(!TABLE_MEALS.includes(k)||!has(k))","if(Medicine134.is(k)||!TABLE_MEALS.includes(k)||!has(k))")
# Add small original cached icons, not new runtime sprites.
icons=json.loads((root/'icons.json').read_text())
one('const PAINT_ITEMS96=Object.freeze({','const PAINT_ITEMS96=Object.freeze({'+','.join(json.dumps(k)+':'+json.dumps(v) for k,v in icons.items())+',')
one('<div id="conditionDetails133" class="small" hidden></div>','<div id="conditionDetails133" class="small" hidden></div><button id="conditionCare135" type="button">Túi sơ cứu</button>')
one('<div id="bagGrid100" class="bagGrid100"></div>','<section id="bagCare135" hidden><strong>Túi sơ cứu</strong><small id="bagCareSigns135"></small><button id="bagCarePick135" type="button" disabled>Chưa có thuốc phù hợp</button></section><div id="bagGrid100" class="bagGrid100"></div>')
one('<div id="bagStats100" class="bagStats100"></div>','<div id="bagStats100" class="bagStats100"></div><div id="bagDose135" hidden role="status"></div>')
one("let bagFocus100=null,","let bagTriageKey135='',bagTriageBest135=null;\nlet bagFocus100=null,")
one("function bagRefresh100(force=false){","""function bagCareOpen135(){
 if(paused||lobbyOpen98||s.dead||placement||transition||leavingMode||pageSuspended)return;
 if(!bagIsOpen100())bagToggle100();
 if(!bagIsOpen100())return;
 $('bagFilter100').value='medicine';bagFocus100=null;bagRefresh100(true);
}
function bagTriage135(force){
 const filter=$('bagFilter100').value==='medicine',panel=$('bagCare135');
 panel.hidden=!filter;
 if(!filter){bagTriageBest135=null;return null}
 const report=Triage135.assess(s),best=report.best?.k||null;
 bagTriageBest135=best;
 const signs=report.signs.length?report.signs.join(' · '):'Không có vấn đề cấp thiết';
 const caption=best?'Xem '+names[best]+' · '+report.best.lines.join(' · '):'Chưa có thuốc phù hợp';
 const key=signs+'|'+caption;
 if(force||bagTriageKey135!==key){bagTriageKey135=key;uiText95($('bagCareSigns135'),signs);uiText95($('bagCarePick135'),caption);$('bagCarePick135').disabled=!best;}
 return best;
}
function bagRefresh100(force=false){""")
one("const gkey=JSON.stringify([visible.map(k=>[k,s.inv[k]]),bagFocus100]);","const suggested=bagTriage135(force);\n const gkey=JSON.stringify([visible.map(k=>[k,s.inv[k]]),bagFocus100,suggested]);")
one("' data-bag100=", "' data-bag100=") if False else None
one("data-bag100=\"'+k+'\" aria-pressed=\"'+String(k===bagFocus100)","data-bag100=\"'+k+'\" data-triage135=\"'+String(k===suggested)+'\" aria-pressed=\"'+String(k===bagFocus100)")
one("const busy=busy100(),canRecipes=hasK&&","const dose=hasK&&Medicine134.is(k)?Triage135.quote(s,k):null;const doseEl=$('bagDose135');doseEl.hidden=!dose;if(dose){uiData95(doseEl,'ready',String(dose.usable));uiText95(doseEl,'Liều kế tiếp · '+dose.lines.join(' · '));}\n const busy=busy100(),canRecipes=hasK&&")
one("$('bagUse100').disabled=busy||!hasK||!bagUseable100(k);","$('bagUse100').disabled=busy||!hasK||!bagUseable100(k)||!!(dose&&!dose.usable);")
one("function bagInit100(){","""function bagInit100(){
 $('conditionCare135').onclick=bagCareOpen135;
 $('bagCarePick135').onclick=()=>{if(bagTriageBest135&&has(bagTriageBest135)){bagFocus100=bagTriageBest135;bagRefresh100(true)}};
""")
one("$('bagFilter100').onchange=()=>bagRefresh100(true);","$('bagFilter100').onchange=()=>{if($('bagFilter100').value!=='all'&&bagType100(bagFocus100)!==$('bagFilter100').value)bagFocus100=null;bagRefresh100(true)};")
one("if(!FOOD_STATS[k]||!has(k))return notice('Chưa có thức ăn.');","if(!FOOD_STATS[k]||!has(k))return notice('Không có vật phẩm phù hợp.');")
one("Tại bếp hầm, chọn nhóm Dược phẩm để pha thuốc nhẹ,","Chọn Túi sơ cứu trong thông tin nhân vật để xem thuốc phù hợp, không tự dùng. Băng bạc sương chế tạo tại chỗ bằng lá và cỏ. Tại bếp hầm, chọn nhóm Dược phẩm để pha thuốc nhẹ,")
one('<style id="conditionStyle133">','<style id="triageStyle135">'+(root/'style.css').read_text()+'</style><style id="conditionStyle133">')
# Include the pre-existing salve in the new pouch and fix its previously non-atomic healing.
one("function bagType100(k){return Medicine134.is(k)?'medicine':","function bagType100(k){return Triage135.isCare(k)?'medicine':")
one("hasK&&Medicine134.is(k)?Triage135.quote(s,k)","hasK&&Triage135.isCare(k)?Triage135.quote(s,k)")
one("else if(kind==='heal'){if(k!=='salve'||Vitals131.full(s,'hp'))return false;consume(k);s.hp=clamp(s.hp+Talents98.salveHP(),0,Vitals131.cap(s,'hp'));notice('Đã hồi tối đa '+Talents98.salveHP()+' máu.')}","else if(kind==='heal'){if(k!=='salve'||Vitals131.full(s,'hp'))return false;const hp=s.hp;const ok=inventoryTxn111(()=>{consume(k);s.hp=clamp(s.hp+Talents98.salveHP(),0,Vitals131.cap(s,'hp'))},()=>{s.hp=hp});if(ok)notice('Đã hồi '+Math.floor((s.hp-hp)*10)/10+' máu.');return ok;}")
one("if(!count)continue;\n   if(FOOD[k])for(const exp of v.freshness[k]||[]){","if(!count)continue;\n   if(k==='salve')remedies+=count;\n   if(FOOD[k])for(const exp of v.freshness[k]||[]){")
one("if(category==='medicine')return [...Object.entries(Medicine134.herbs)","if(category==='medicine')return [{key:'salve',icon:'salve',name:names.salve,kind:'Dược phẩm',detail:'Thuốc mỡ cơ bản · hồi máu khi bị thương, không có hạn thực phẩm.',stats:['Trong túi '+(s.inv.salve||0),'Máu +'+Talents98.salveHP()],requirements:recipeRequirements124('salve'),ready:recipeRequirements124('salve').every(x=>x.have>=x.need)},...Object.entries(Medicine134.herbs)")
s=s.replace("Medicine134.is(k)?'Dược phẩm':","Triage135.isCare(k)?'Dược phẩm':")
# Preserve food filtering while also classifying salve as medicine in the crafting menu.
s=s.replace("Medicine134.is(k)?'medicine':FOOD[k]", "Triage135.isCare(k)?'medicine':FOOD[k]")
tmp=p.with_suffix('.tmp');tmp.write_text(s);tmp.replace(p);print(hashlib.sha256(p.read_bytes()).hexdigest())
