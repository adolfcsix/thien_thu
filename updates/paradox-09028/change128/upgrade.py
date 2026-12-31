from pathlib import Path
import sys
p=Path(sys.argv[1])/'survival.html';s=p.read_text()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b)
# Keep the recipe catalog stable across unchanged HUD refreshes. It is static,
# except for the membership of the secret recipe set; normal known items do not
# alter which rows are present.
rep("craftRows95=new Map(),craftFocus95=null,craftState95='',craftEnv95=null;", "craftRows95=new Map(),craftFocus95=null,craftState95='',craftEnv95=null,craftCatalogKey28=null;")
rep(" const visible=Object.keys(recipes).filter(recipeVisible126);if(craftRows95.size===visible.length&&visible.every(k=>craftRows95.has(k)))return;craftRows95.clear();"," const key=Object.keys(EXPERIMENT126).filter(k=>s.known.includes(k)).join('|');if(craftCatalogKey28===key&&craftRows95.size)return;\n const visible=Object.keys(recipes).filter(recipeVisible126);craftCatalogKey28=key;craftState95='';craftRows95.clear();metrics.craftCatalogBuilds28=(metrics.craftCatalogBuilds28||0)+1;")
# One live station snapshot per visible recipe refresh. The actual action
# still calls permitted() without the snapshot and revalidates at contact.
a=s.index('function permitted(k){');b=s.index('function consume(',a);old=s[a:b]
new="""function permitted(k,e=null){
 const forge=()=>e?e.forge:!!nearBuild('forge'),science=()=>e?e.science:!!nearScience(),fire=()=>e?e.fire:!!nearbyFire(),pot=()=>e?e.nearPot:!!nearBuild('pot');
 if(Object.hasOwn(EXPERIMENT126,k)){const r=EXPERIMENT126[k],b=e?(r.station==='pot'?e.experimentPot:e.experimentBench):experimentStation126(r.station);return recipeVisible126(k)&&!!b&&cost(r.materials)&&(r.station!=='pot'||!(e?e.experimentPotBusy:b.cook102)&&has('wood'))}
 if(COOK102[k]){const b=e?e.pot:kitchenPot102();if(!b||(e?e.potBusy:b.cook102)||!has('wood'))return false}
 if(END_TECH.includes(k))return (e?e.end:endTechReady())&&forge()&&!has(k)&&cost(recipes[k]);
 if(ANCIENT_TECH.includes(k))return (e?e.ancient:ancientReady())&&forge()&&cost(recipes[k]);
 if(TIER3.includes(k))return (e?e.tier3:tier3Ready())&&forge()&&cost(recipes[k]);
 if(FORGE_TECH.includes(k))return forge()&&cost(recipes[k]);
 if(POT_TECH.includes(k))return pot()&&cost(recipes[k])&&(s.known.includes(k)||science()||forge());
 return (!(e?e.cave:underground())||!BUILD[k]&&k!=='science')&&Object.hasOwn(recipes,k)&&cost(recipes[k])&&(!TECH.includes(k)||s.known.includes(k)||science()||(e?e.research:profile().research.join('|')).split('|').includes(k))&&(!['cooked','roast','bakedcrop','jerky'].includes(k)||fire())&&(!['stew','soup'].includes(k)||pot())
}
"""
# No closures or split work added on the actual contact path; keep original.
orig=old.strip().replace('function permitted(k){','function permittedLive28(k){',1)
new="""function permitted(k,e=null){if(!e)return permittedLive28(k);
 if(Object.hasOwn(EXPERIMENT126,k)){const r=EXPERIMENT126[k];return recipeVisible126(k)&&(r.station==='pot'?e.experimentPot:e.experimentBench)&&cost(r.materials)&&(r.station!=='pot'||!e.experimentPotBusy&&has('wood'))}
 if(COOK102[k]&&(!e.pot||e.potBusy||!has('wood')))return false;
 if(END_TECH.includes(k))return e.end&&e.forge&&!has(k)&&cost(recipes[k]);
 if(ANCIENT_TECH.includes(k))return e.ancient&&e.forge&&cost(recipes[k]);
 if(TIER3.includes(k))return e.tier3&&e.forge&&cost(recipes[k]);
 if(FORGE_TECH.includes(k))return e.forge&&cost(recipes[k]);
 if(POT_TECH.includes(k))return e.nearPot&&cost(recipes[k])&&(s.known.includes(k)||e.science||e.forge);
 return (!e.cave||!BUILD[k]&&k!=='science')&&Object.hasOwn(recipes,k)&&cost(recipes[k])&&(!TECH.includes(k)||s.known.includes(k)||e.science||e.research.split('|').includes(k))&&(!['cooked','roast','bakedcrop','jerky'].includes(k)||e.fire)&&(!['stew','soup'].includes(k)||e.nearPot)
}
"""+orig+'\n'
s=s[:a]+new+s[b:]
a=s.index(" const e={forge:!!nearBuild('forge'),experimentBench:");b=s.index('\n const group=',a)
s=s[:a]+""" const pot=kitchenPot102(),ep=s.known.some(k=>EXPERIMENT126[k]?.station==='pot')&&!!pot&&homesteadReach111(pot,79);
 const e={forge:!!nearBuild('forge'),experimentBench:s.known.some(k=>EXPERIMENT126[k]?.station==='workbench')&&!!experimentStation126('workbench'),experimentPot:!!ep,experimentPotBusy:!!(ep&&pot.cook102),pot:!!pot,potBusy:!!pot?.cook102,nearPot:!!nearBuild('pot'),science:!!nearScience(),fire:!!nearbyFire(),ancient:ancientReady(),tier3:tier3Ready(),end:endTechReady(),cave:underground(),busy:paused||!!transition||!!job||!!placement||s.dead,research:profile().research.join('|'),capacity:bagCapacity100()};"""+s[b:]
rep("craftState95=state;craftEnv95=e;","craftState95=state;craftEnv95=e;metrics.craftPasses28=(metrics.craftPasses28||0)+1;")
rep("const permittedNow=!e.busy&&permitted(k),ready=", "const permittedNow=!e.busy&&permitted(k,e),ready=")
# Keep selected option and slot elements intact during busy/status updates.
# The DOM data keys live with the nodes, so recreated panels invalidate safely.
rep(" const select=$('experimentMaterial126'),old=select.value;select.replaceChildren();for(const k of itemsIn){const opt=document.createElement('option');opt.value=k;opt.textContent=names[k]+' · '+(s.inv[k]||0);select.append(opt)}if(itemsIn.includes(old))select.value=old;",
""" const select=$('experimentMaterial126'),old=select.value,optionKey=JSON.stringify(itemsIn.map(k=>[k,s.inv[k]]));if(select.dataset.options28!==optionKey){select.dataset.options28=optionKey;select.replaceChildren();for(const k of itemsIn){const opt=document.createElement('option');opt.value=k;opt.textContent=names[k]+' · '+(s.inv[k]||0);select.append(opt)}if(itemsIn.includes(old))select.value=old;metrics.experimentOptionBuilds28=(metrics.experimentOptionBuilds28||0)+1;}""")
rep(" const list=$('experimentSlots126');list.replaceChildren();for(const [k,n] of Object.entries(experimentMaterials126)){"," const list=$('experimentSlots126'),slotKey=JSON.stringify(experimentMaterials126);if(list.dataset.slots28!==slotKey){list.dataset.slots28=slotKey;list.replaceChildren();metrics.experimentSlotBuilds28=(metrics.experimentSlotBuilds28||0)+1;for(const [k,n] of Object.entries(experimentMaterials126)){")
rep("experimentRender126(true)};list.append(row)}\n}\nfunction experimentMode126","experimentRender126(true)};list.append(row)}}\n}\nfunction experimentMode126")
# Quantize only health-bar *presentation*, not gameplay values.
rep("const bar=$(b),width=v+'%';","const bar=$(b),width=(Math.round(v*2)/2)+'%';")
# Measure complete work between displayed frames, not just canvas draw.
# Fixed-size ring avoids allocation per frame; reset on a new live session.
rep("drawCosts=new Float32Array(120),wallIntervals116=new Float32Array(120);","drawCosts=new Float32Array(120),wallIntervals116=new Float32Array(120),workCosts28=new Float32Array(120);")
rep("let drawCostPos=0,drawCostCount=0,wallPos116=0,wallCount116=0;","let drawCostPos=0,drawCostCount=0,wallPos116=0,wallCount116=0,workCostPos28=0,workCostCount28=0;")
rep("const sorted=Array.from(drawCosts.slice(0,drawCostCount)).sort((a,b)=>a-b);return{fps:", "const sorted=Array.from(workCosts28.slice(0,workCostCount28)).sort((a,b)=>a-b);return{fps:")
rep(" FPS · xử lý P95 "," FPS · tổng xử lý P95 ")
rep("observeRender(work26,drawWall90);work26=0;","workCosts28[workCostPos28++%workCosts28.length]=work26;workCostCount28=Math.min(workCostCount28+1,workCosts28.length);observeRender(work26,drawWall90);work26=0;")
rep("last=0;acc=0;lastRender=0;lastDraw90=drawWall90=lastCombatHUD112=lastDrawCost118=0;","last=0;acc=0;lastRender=0;lastDraw90=drawWall90=lastCombatHUD112=lastDrawCost118=0;workCostPos28=workCostCount28=wallPos116=wallCount116=0;")
# Earlier adaptive headroom on touch devices; keep existing safety and
# 30 Hz simulation. On desktop the old thresholds are unchanged.
rep("Steady115.sample(governor112,cost,wall,renderQuality,backingScale90,quality)","Steady115.sample(governor112,cost,wall,renderQuality,backingScale90,quality,mobile115())")
rep("sample(v,cost,wall,q,scale,ceiling){if(!Number.isFinite(cost)","sample(v,cost,wall,q,scale,ceiling,touch=false){if(!Number.isFinite(cost)")
rep("hot=hard||cost>budget*.73,cool=cost<budget*.36&&wall<budget*1.5;","hot=hard||cost>budget*(touch?.60:.73),cool=cost<budget*(touch?.30:.36)&&wall<budget*1.5;")
rep("if(v.coolMs>=22000){const next=scale<1?","if(v.coolMs>=(touch?30000:22000)){const next=scale<1?")
rep('S0.90.27','S0.90.28',s.count('S0.90.27'))
p.write_text(s)
print('PASS performance patch')
