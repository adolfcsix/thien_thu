from pathlib import Path
import hashlib,sys
root=Path(__file__).resolve().parent
p=Path(sys.argv[1])/'survival.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='7f9d59dc59e20cc54b7c316d323246fb7de53725846ef4d2f9958c795176a98f'
s=p.read_text()
def one(a,b):
 global s
 assert s.count(a)==1,(a[:140],s.count(a))
 s=s.replace(a,b)
def section(a,b,filename):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+(root/filename).read_text()+'\n'+s[j:]
s=s.replace('S0.90.38','S0.90.39')
one('<style id="campStyle138">','<style id="shelterStyle139">'+(root/'shelter.css').read_text()+'</style><style id="campStyle138">')
one('<div class="campLayout138">',(root/'shelter.html').read_text()+'<div class="campLayout138">')
one('<option value="storage">Kho lưu trữ</option>','<option value="storage">Kho lưu trữ</option><option value="damaged">Công trình hư hỏng</option><option value="structure">Nhà & kết cấu</option>')
one('care:false,storage:false,detail:[],warnings:[]','care:false,storage:false,damaged:b.hp<def.hp,structure:[\'cabin\',\'lodge\',\'hall\',\'shelter\',\'deck\',\'stoneDeck\',\'panel\',\'stonePanel\',\'doorpanel\',\'reinforcedDoor\',\'wall\',\'stonewall\',\'gate\'].includes(b.k),detail:[],warnings:[]')
one("function campRender138(){",(root/'shelter.js').read_text()+"\nfunction campRender138(){")
one("campMap138(report.rows,selected);","campMap138(report.rows,selected);shelterRender139(report);")
one("$('campPrev138').onclick=()=>{campPage138--;campRender138()};","for(const [id,mode] of [['campDamaged139','damaged'],['campShelterFilter139','structure']])$(id).onclick=()=>{campFilter138=mode;campQuery138='';campPage138=0;$('campFilter138').value=mode;$('campSearch138').value='';campRender138();$('campFilter138').focus({preventScroll:false})};\n $('campPrev138').onclick=()=>{campPage138--;campRender138()};")
section('function repairBuilding(all=false){','function destroyBuilding(b,manual=false){','repair.js')
one("if(e.kind==='repair137')return repairCommit137(e);","if(e.kind==='repair137')return repairCommit137(e);\n  if(e.kind==='structure139')return structureCommit139(e);")
one('repair137:[.31,.54],cookCollect138:','repair137:[.31,.54],structure139:[.30,.54],cookCollect138:')
one("['fuel','bench114','repair137','cookCollect138','homeFuel114','door114'].includes(q.kind)","['fuel','bench114','repair137','structure139','cookCollect138','homeFuel114','door114','maintenance'].includes(q.kind)")
one("'bench114','repair137','cookCollect138','care114','homeFuel114','door114']);","'bench114','repair137','structure139','cookCollect138','care114','homeFuel114','door114']);")
one("'bench114','repair137','cookCollect138','care114','door114'].includes(q.kind)","'bench114','repair137','structure139','cookCollect138','care114','door114'].includes(q.kind)")
one("['maintenance','repair137','bench114'].includes(e.kind)","['maintenance','repair137','structure139','bench114'].includes(e.kind)")
# Keep existing bulk limit and priorities, attach exact references/coordinates to the submitted plan.
one("if(beginInteraction105('maintenance',{plan},buildingByKey(plan[0].id)))hud();","const linked=plan.map(p=>{const b=buildingByKey(p.id);return {...p,target:b,x:b.x,y:b.y,buildingKind:b.k}});\n if(beginInteraction105('maintenance',{plan:linked,target:linked[0].target},linked[0].target))hud();")
one("const targets=e.plan.map(p=>({...p,b:buildingByKey(p.id)})),need={};\n for(const t of targets){if(!homesteadReach111(t.b,96)","if(!Array.isArray(e.plan)||!e.plan.length||e.plan.length>6||new Set(e.plan.map(p=>p.id)).size!==e.plan.length||e.plan.some(p=>!Number.isInteger(p.n)||p.n<1)||e.plan.reduce((n,p)=>n+p.n,0)>6)return false;\n const targets=e.plan.map(p=>({...p,b:buildingByKey(p.id)})),need={};\n for(const t of targets){if(!t.b||t.b!==t.target||t.b.hp<=0||t.b.k!==t.buildingKind||t.b.x!==t.x||t.b.y!==t.y||!homesteadReach111(t.b,96)")
one("$('buildRepair').disabled=busy100()||!b||b.hp>=BUILD[b.k].hp;","$('buildRepair').disabled=busy100()||!b||b.hp>=BUILD[b.k].hp||!has(repairQuote23(b).material);")
one("$('buildRepairAll').disabled=!repair||!has(repair.material);","$('buildRepairAll').disabled=busy100()||!repair||!has(repair.material);")
one("function cancelBuild(){placement=null;",""+(root/'preview.js').read_text()+"\nfunction cancelBuild(){PlacementHint139.reset();placement=null;")
one("g.strokeStyle=placementOK(k,x,y)?'#d8ed91':'#f28d75';","g.strokeStyle=PlacementHint139.read(placement,s,s.t,placementOK)?'#d8ed91':'#f28d75';")
tmp=p.with_suffix('.tmp');tmp.write_text(s);tmp.replace(p);print(hashlib.sha256(p.read_bytes()).hexdigest())
