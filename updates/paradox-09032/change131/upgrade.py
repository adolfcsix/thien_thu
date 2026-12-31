"""PARADOX S0.90.31 — real, role-specific vital capacities and independent economy.
The persisted schema stays 0–100 normalized. Convert once at the load/save boundary,
not in simulation loops. Existing worlds and older builds can read exported saves."""
from pathlib import Path
import sys,hashlib,re
root=Path(sys.argv[1]);p=root/'survival.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='3a111d30ee9f1065540bd55b38d401ac3d2bb018e9d0e8803bc0757fee05640f'
s=p.read_text(encoding='utf-8')
def one(a,b):
 global s
 assert s.count(a)==1,(a[:130],s.count(a))
 s=s.replace(a,b)
s=s.replace('S0.90.30','S0.90.31')
# Runtime points are real; save wire format remains normalized for compatibility.
needle="const profile=()=>Talents98.profile("
i=s.index(needle)
block="""// S0.90.31: each character has fixed capacities across transformations.
// Save/export/snapshot retain schema-1 normalized values for older builds; gameplay uses points.
const Vitals131=(()=>{
 const TUT=Object.freeze({hp:120,food:150,san:110}),CHIP=Object.freeze({hp:90,food:125,san:140});
 const caps=v=>v.characterId==='chip'?CHIP:TUT;
 const cap=(v,k)=>caps(v)[k];
 const pct=(v,k)=>Math.max(0,Math.min(100,v[k]*100/cap(v,k)));
 const full=(v,k,margin=0)=>v[k]>=cap(v,k)-margin;
 const keys=['hp','food','san'];
 const round=n=>Math.round(n*1e7)/1e7;
 function decode(v){const c=caps(v);for(const k of keys)v[k]=Math.max(0,Math.min(c[k],v[k]*c[k]/100));return v}
 function encode(v){const c=caps(v),out={...v};for(const k of keys)out[k]=round(Math.max(0,Math.min(100,v[k]*100/c[k])));return out}
 function hunger(base){return base*2;}
 function sanityRates(v){
  if(v.characterId!=='chip')return v.persona==='rogue'?[.12,.56,.14]:[.075,.42,.20];
  switch(v.chipForm){case 'rain':return [.075,.40,.21];case 'sun':return [.08,.44,.20];case 'storm':return [.14,.66,.13];case 'dusk':return [.06,.40,.16];case 'chaos':return [.16,.72,.12];default:return [.10,.50,.18];}
 }
 function tick(v,dt,baseHunger,phase,lit,moving,working,eventFood){
  const c=caps(v),dark=phase==='night'&&!lit;
  const effort=moving?1.18:working?1.12:1;
  v.food=Math.max(0,Math.min(c.food,v.food-dt*(hunger(baseHunger)*effort+eventFood)));
  // Positive recovery only by light; dusk/darkness cause sanity loss. No idle healing.
  // Inline values avoid allocating arrays or a new timer in the simulation loop.
  const r=sanityRates(v),rate=lit?r[2]:dark?-r[1]:phase==='dusk'?-r[0]:0;
  v.san=Math.max(0,Math.min(c.san,v.san+dt*rate));
  if(v.food===0||dark)v.hp=Math.max(0,Math.min(c.hp,v.hp-dt*((dark?1.1:0)+(v.food===0?.5:0))));
 }
 function view(v){const c=caps(v);return {hp:v.hp,food:v.food,san:v.san,max:{...c},percent:{hp:pct(v,'hp'),food:pct(v,'food'),san:pct(v,'san')}}}
 return Object.freeze({caps,cap,pct,full,decode,encode,hunger,tick,view});
})();
"""
# The rate tuples are constant, not allocated per tick.
block=block.replace(" function sanityRates(v){"," const rates=Object.freeze({knowledge:Object.freeze([.075,.42,.20]),rogue:Object.freeze([.12,.56,.14]),base:Object.freeze([.10,.50,.18]),rain:Object.freeze([.075,.40,.21]),sun:Object.freeze([.08,.44,.20]),storm:Object.freeze([.14,.66,.13]),dusk:Object.freeze([.06,.40,.16]),chaos:Object.freeze([.16,.72,.12])});\n function sanityRates(v){").replace("if(v.characterId!=='chip')return v.persona==='rogue'?[.12,.56,.14]:[.075,.42,.20];\n  switch(v.chipForm){case 'rain':return [.075,.40,.21];case 'sun':return [.08,.44,.20];case 'storm':return [.14,.66,.13];case 'dusk':return [.06,.40,.16];case 'chaos':return [.16,.72,.12];default:return [.10,.50,.18];}","if(v.characterId!=='chip')return rates[v.persona]||rates.knowledge;\n  return rates[v.chipForm]||rates.base;")
s=s[:i]+block+s[i:]
# All fixed-point caps, including damage, heal, food, crafting and environment.
for k in ('hp','food','san'):
 pat=rf"s\.{k}=clamp\(s\.{k}([^;]*?),0,100\)"
 s,n=re.subn(pat,lambda m:f"s.{k}=clamp(s.{k}{m[1]},0,Vitals131.cap(s,'{k}'))",s)
 assert n>0,(k,n)
 pat=rf"s\.{k}=Math\.min\(100,s\.{k}"
 s=re.sub(pat,f"s.{k}=Math.min(Vitals131.cap(s,'{k}'),s.{k}",s)
 # Exact fullness and existing 1-point near-full margin.
 s=s.replace(f"s.{k}>=100",f"Vitals131.full(s,'{k}')")
 s=s.replace(f"s.{k}>=99",f"Vitals131.full(s,'{k}',1)")
# Keep original schema validation (100) and raw wire save format exactly.
one("v.freshness[k]=Array(v.inv[k]||0).fill(v.t+FOOD[k]);return v}","v.freshness[k]=Array(v.inv[k]||0).fill(v.t+FOOD[k]);return Vitals131.decode(v)}")
one("const raw=JSON.stringify(s);if(!force", "const raw=JSON.stringify(Vitals131.encode(s));if(!force")
one("new Blob([JSON.stringify(s)],{type:'application/json'})", "new Blob([JSON.stringify(Vitals131.encode(s))],{type:'application/json'})")
one("snapshot:()=>JSON.parse(JSON.stringify(s)),metrics:", "vitals131:()=>Vitals131.view(s),snapshot:()=>JSON.parse(JSON.stringify(Vitals131.encode(s))),metrics:")
# Replace the actual simulation code after generic substitutions.
a=s.index("const illuminated=lit(),darkness=phase()==='night'&&!illuminated;const ev=worldEvent();")
b=s.index("updateWild(dt);",a)
old=s[a:b]
assert 's.food=clamp' in old and 's.san=clamp' in old and 's.hp=clamp' in old
s=s[:a]+"const illuminated=lit(),ev=worldEvent();Vitals131.tick(s,dt,profile().hunger,phase(),illuminated,move,!!job,ev?.state==='active'&&!sheltered?ev.food:0);"+s[b:]
# Both meters use absolute current/max and proportionate widths.
one("const n=Math.max(0,Math.min(100,Math.round(s[key])));$(id).textContent=n+'/100';$(id+'Bar').style.width=n+'%';$(id+'Bar').parentElement.setAttribute('aria-valuenow',String(n))",
"const max=Vitals131.cap(s,key),n=Math.ceil(s[key]),pct=Math.round(Vitals131.pct(s,key)*2)/2;$(id).textContent=n+'/'+max;$(id+'Bar').style.width=pct+'%';const meter=$(id+'Bar').parentElement;meter.setAttribute('aria-valuemax',String(max));meter.setAttribute('aria-valuenow',String(n))")
one("setHudText($(id),Math.ceil(v));const bar=$(b),width=(Math.round(v*2)/2)+'%';if(bar.style.width!==width)bar.style.width=width","const max=Vitals131.cap(s,id),n=Math.ceil(v),label=n+'/'+max;setHudText($(id),label);const bar=$(b),width=(Math.round(Vitals131.pct(s,id)*2)/2)+'%';if(bar.style.width!==width)bar.style.width=width;const meter=bar.parentElement;if(meter.getAttribute('aria-valuemax')!==String(max))meter.setAttribute('aria-valuemax',String(max));if(meter.getAttribute('aria-valuenow')!==String(n))meter.setAttribute('aria-valuenow',String(n))")
for k,i,label in [('hp','hb','Máu'),('food','fb','Độ no'),('san','sb','Tinh thần')]:
 one(f'<div class="bar"><i id="{i}"></i></div>',f'<div class="bar" role="meter" aria-label="{label}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><i id="{i}"></i></div>')
 one(f'<strong id="{k}">100</strong>',f'<strong id="{k}">—</strong>')
 one(f"risk('{k}',s.{k},",f"risk('{k}',Vitals131.pct(s,'{k}'),")
one("(s.food<12||s.hp<15)&&idleAge>1","(Vitals131.pct(s,'food')<12||Vitals131.pct(s,'hp')<15)&&idleAge>1")
# Role codex accurately reports same persistent maxima and new idle hunger rates.
s=s.replace("'Tiêu hao no '+p.hunger+'/s'","'No lúc đứng yên −'+Vitals131.hunger(p.hunger).toFixed(3)+'/s'")
assert s.count("Vitals131.hunger(p.hunger).toFixed(3)") == 2
one("if(category==='character'){\n  if(CHIP_MODE)","if(category==='character'){\n  const c=Vitals131.caps(s),vitals='Máu '+c.hp+' · No '+c.food+' · Tinh thần '+c.san;\n  if(CHIP_MODE)")
one("stats:[p.talent+' · '","stats:[vitals,p.talent+' · '")
one("stats:[a.name+' · '","stats:[vitals,a.name+' · '")
# Keep dossier/talent readouts in actual points per minute, not legacy profile values.
one("hunger:p.hunger*60,gather:p.gather", "hunger:Vitals131.hunger(p.hunger)*60,gather:p.gather")
one("fmt125(p.hunger*60)+'/phút'", "fmt125(Vitals131.hunger(p.hunger)*60)+'/phút'")
one("if(key==='recover'){const card=document.createElement('section');card.className='guide-card91';card.append(guideText91('h3','Một số món ăn · no / máu / tinh thần'));", "if(key==='recover'){const c=Vitals131.caps(s),card=document.createElement('section');card.className='guide-card91';card.append(guideText91('h3','Chỉ số của '+(CHIP_MODE?'Chip':'Tút')),guideText91('p','Máu '+c.hp+' · Độ no '+c.food+' · Tinh thần '+c.san+'. Độ no giảm khi hoạt động; tinh thần giảm lúc chạng vạng hoặc trong bóng tối, hồi cạnh nguồn sáng. Máu giảm khi bị thương, đói kiệt hoặc trong bóng tối.'),guideText91('h3','Một số món ăn · no / máu / tinh thần'));")
# Compact numerals: preserve original HUD footprint and no continuous animation.
one('</head>', '</head>') if '</head>' in s else None
one('<style id="lobbyStyle29">','<style id="vitalsStyle131">.stats .stat strong{font-variant-numeric:tabular-nums;letter-spacing:-.045em;font-size:clamp(10px,1.3vw,13px);white-space:nowrap}.stats .stat .bar{max-width:100%}</style><style id="lobbyStyle29">')
# Fix generic fall message for actual role.
one("notice('Tút đã gục ngã. Tạo thế giới mới trong menu.');","notice((CHIP_MODE?'Chip':'Tút')+' đã gục ngã. Tạo thế giới mới trong menu.');")
# Verify no remaining player hard-coded cap (validation on persisted v is intentional).
assert not re.search(r"s\.(?:hp|food|san)\s*>=\s*(?:99|100)\b",s)
assert not re.search(r"s\.(?:hp|food|san)=Math\.min\(100,",s)
assert not re.search(r"s\.(?:hp|food|san)=clamp\([^;]*?,0,100\)",s)
tmp=p.with_suffix('.tmp');tmp.write_text(s,encoding='utf-8');tmp.replace(p)
print(hashlib.sha256(p.read_bytes()).hexdigest())
