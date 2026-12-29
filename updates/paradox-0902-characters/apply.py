"""S0.90.2 staged character and combat polish, on S0.90.1."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile
from urllib.parse import quote
from art import scholar_overlays,chip_calibrate
ROOT=Path(sys.argv[1]).resolve(); SITE=ROOT/'site'; HERE=Path(__file__).resolve().parent
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def run(*cmd):subprocess.run(cmd,cwd=ROOT,check=True)
run(sys.executable,'tools/verify-source.py','.')
p=SITE/'games/paradox/survival.html';s=p.read_text()
locked={f:h(f) for d in ('games','learn') for f in (SITE/d).rglob('*') if f.is_file() and f!=p}
def once(a,b):
 global s
 assert s.count(a)==1,(a[:140],s.count(a))
 s=s.replace(a,b,1)
# The existing artwork is the only source. Precompute at build time, not a
# per-frame pixel operation on the user's phone.
overlays=scholar_overlays(s);calib=chip_calibrate(s)
module="""const Scholar92=(()=>{
 const data=__OVERLAYS__,cache=new Map();let drawn=0;
 function get(key){if(!data[key])return null;if(!cache.has(key)){const im=new Image();im.decoding='async';im.src=data[key].uri;cache.set(key,im)}return cache.get(key)}
 function blit(g,pose,key,im,...a){g.drawImage(im,...a);if(!pose.scholar)return;const art=get(key);if(art?.complete&&art.naturalWidth){const f=data[key].frames[a.slice(0,4).join(',')];if(f){const zx=a[6]/a[2],zy=a[7]/a[3];g.drawImage(art,f[0],f[1],f[2],f[3],a[4]+f[4]*zx,a[5]+f[5]*zy,f[2]*zx,f[3]*zy);drawn++}}}
 function status(){return {drawn,pixels:[...cache.keys()].reduce((sum,k)=>sum+data[k].pixels,0),loaded:[...cache].filter(([,i])=>i.complete&&i.naturalWidth).map(([k])=>k)}}
 return {blit,status}
})();"""
once('const CharacterMotion=(()=>{',module.replace('__OVERLAYS__',json.dumps(overlays,separators=(',',':')))+'\nconst CharacterMotion=(()=>{')
# Only Tút's approved Tri Thức costume; the source frames, face, body
# geometry, timing, accessories, equipment and Tra Nam art do not change.
a=s.index(' function draw(g,p,x,y,z){',s.index('const CharacterMotion='))
b=s.index(' function releaseOptional()',a)
seg=s[a:b]
for old,new in [
 ('g.drawImage(runImage,q.x','Scholar92.blit(g,p,"run",runImage,q.x'),
 ('g.drawImage(armImage,r.x','Scholar92.blit(g,p,"arm",armImage,r.x'),
 ('g.drawImage(im,f.x','Scholar92.blit(g,p,"walk",im,f.x')]:
 assert seg.count(old)==1,old
 seg=seg.replace(old,new)
s=s[:a]+seg+s[b:]
once("function originalPose(a,i,details=false){const f=a.frames[i],z=.56", "function originalPose(a,i,details=false){const f=a.frames[i],z=a===personaArt.sun ? .51 : .56")
once('function baseActor(p=actorPose()){if(CharacterMotion.draw','function baseActor(p=actorPose()){p.scholar=!CHIP_MODE&&s.persona==="knowledge"&&!["fall","hurt","sit","tired","dodge"].includes(p.kind);if(CharacterMotion.draw')
once('g.drawImage(im,f.x,f.y,f.w,f.h,s.x-f.anchor[0]*z,s.y-f.anchor[1]*z,f.w*z,f.h*z);return true;}','Scholar92.blit(g,p,"base"+f.page,im,f.x,f.y,f.w,f.h,s.x-f.anchor[0]*z,s.y-f.anchor[1]*z,f.w*z,f.h*z);return true;}')
# Per-frame isotropic alignment for the five alternate Chip forms; base
# uses precisely the old draw parameters. Never stretch in one axis.
once('let drawn=0,last=null;','let drawn=0,last=null;const alignment92='+json.dumps(calib,separators=(',',':'))+';')
once("const n=clip.frames[i],z=.57;ctx.save();ctx.translate(x,y);ctx.scale(p.face==='W'?-z:z,z);ctx.drawImage(entry.im,n%f.cols*A.tile,Math.floor(n/f.cols)*A.tile,A.tile,A.tile,-A.anchor[0],-A.anchor[1],A.tile,A.tile);ctx.restore();",
"""const n=clip.frames[i],norm=(['idle','walk','run','stop'].includes(act)?alignment92[form]?.[n]:null),z=.57*(norm?.[0]||alignment92[form]?.formScale||1),ax=norm?.[1]??A.anchor[0],ay=norm?.[2]??A.anchor[1];ctx.save();ctx.translate(x,y);ctx.scale(p.face==='W'?-z:z,z);ctx.drawImage(entry.im,n%f.cols*A.tile,Math.floor(n/f.cols)*A.tile,A.tile,A.tile,-ax,-ay,A.tile,A.tile);ctx.restore();""")
once('last={form,action:act,index:n,face:p.face}','last={form,action:act,index:n,face:p.face,scale:z,anchor:[ax,ay],bodyHeight:norm?norm[3]*z:null}')
# Correct the gait timing bug: use Chip's actual walk/run action for both phase
# distance and stop pose, rather than its unrelated legacy Tút persona.
once("gaitPhase896,traveled,s.persona==='rogue'?'run':'walk'","gaitPhase896,traveled,(CHIP_MODE?chipPace90>=.8:s.persona==='rogue')?'run':'walk'")
once("settle8910={kind:s.persona==='rogue'?'run':'walk'","settle8910={kind:(CHIP_MODE?chipPace90>=.8:s.persona==='rogue')?'run':'walk'")
# Character differentiation uses the same world, collision and save system.
once('const profile=()=>PROFILES[s.persona];','const profile=()=>CHIP_MODE?{...PROFILES[s.persona],speed:CHIP92[s.chipForm].speed,hunger:CHIP92[s.chipForm].hunger,gather:CHIP92[s.chipForm].gather,name:ChipPreview90.labels[s.chipForm]}:PROFILES[s.persona];')
once('let utilityFx90=null,missFx90=null;', (HERE/'skills.js').read_text()+'\nlet utilityFx90=null,missFx90=null;')
once("function fxTone90(persona){return CHIP_MODE?'#ffc69c'","function fxTone90(persona){return CHIP_MODE?CHIP92[s.chipForm].tone")
once("function physicalDamage(n){const k=s.armor;","function physicalDamage(n){if((s.talentGuard92||0)>s.t)n=Math.max(1,Math.round(n*.65));const k=s.armor;")
once("function migrate(v){v.combatSkillUntil", "function migrate(v){v.talentUntil92=v.talentUntil92??0;v.talentGuard92=v.talentGuard92??0;v.talentRush92=v.talentRush92??0;v.combatSkillUntil")
once("function valid(v){return v&&(CHIP_MODE?", "function valid(v){return v&&['talentUntil92','talentGuard92','talentRush92'].every(k=>v[k]===undefined||Number.isFinite(v[k])&&v[k]>=0&&v[k]<=v.t+25)&&(CHIP_MODE?")
once("profile().speed)*(caveWater(s.x,s.y)?.68:1)","profile().speed*((s.talentRush92||0)>s.t?1.22:1))*(caveWater(s.x,s.y)?.68:1)")
once("s.chipForm=next;notice('Chip", "s.chipForm=next;s.talentGuard92=s.talentRush92=0;notice('Chip")
once("s.persona=transition.target;s.cooldown=30;", "s.persona=transition.target;s.talentGuard92=s.talentRush92=0;s.cooldown=30;")
once("const cfg=AdvancedCombat.weapon(w,s.persona),skill=AdvancedCombat.skill[s.persona];","const cfg=AdvancedCombat.weapon(w,s.persona),skill=activeSkill92();")
once("c.damage=AdvancedCombat.damage(c.weapon,c.persona,c.mode,c.counter,recovery);","c.damage=combatDamage92(c.weapon,c.persona,c.mode,c.counter,recovery);")
once("const p=AdvancedCombat.skill[s.persona],a=$('attack')","const p=activeSkill92(),a=$('attack')")
once("hit=AdvancedCombat.damage(k,p,'normal',false,false),skill=AdvancedCombat.damage(k,p,'skill',false,false)","hit=combatDamage92(k,p,'normal',false,false),skill=combatDamage92(k,p,'skill',false,false)")
# Expose actual rates and current skill, not fabricated max HP bars.
once("$('personaPerks').textContent=CHIP_MODE?'Chỉ số Sinh tồn chung':s.persona==='knowledge'?'Dây/ván không cần bàn · thu thập nhanh':'Chạy nhanh · đánh mạnh · đói nhanh';",
"""const stats=profile(),dmg=CHIP_MODE?CHIP92[s.chipForm].dmg:stats.damage;
 setHudText($('personaPerks'),(CHIP_MODE?activeSkill92().name:s.persona==='knowledge'?'Nghiên cứu · thu thập nhanh':'Cơ động · chiến đấu')+' · Tốc độ '+stats.speed+' · Đói '+(stats.hunger*60).toFixed(1)+'/phút · Sát thương ×'+dmg.toFixed(2)+' · K: '+talent92().talent);talentHUD92();""")
once("function resetRuntime(){utilityFx90=missFx90=null;", "function resetRuntime(){talentFx92=null;utilityFx90=missFx90=null;")
once('<button id="skill">Khảo sát / V</button>','<button id="skill">Khảo sát / V</button><button id="talent92" aria-label="Kỹ năng bổ sung / K">Kỹ năng / K</button>')
once("$('skill').onclick=personaSkill;","$('skill').onclick=personaSkill;$('talent92').onclick=talentCast92;")
once("'t','v','h','z','shift'","'t','v','h','z','k','shift'")
once("if(k==='v')personaSkill();","if(k==='v')personaSkill();if(k==='k')talentCast92();")
once('grid-template-areas:"feed eat scan" "dodge attack power" "gather use craft" "persona more more"','grid-template-areas:"feed eat scan" "dodge attack power" "gather use craft" "persona talent more"')
symbol='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M32 4 52 16v19Q50 50 32 60 14 50 12 35V16Z" fill="#af8e58" stroke="#f1db9c" stroke-width="3"/><path d="M32 13 36 26l13 6-13 4-4 14-4-14-13-4 13-6Z" fill="#fff2c2" stroke="#68543c" stroke-width="2"/></svg>'
css='<style>#talent92{--control-icon29:url("data:image/svg+xml,'+quote(symbol)+'");--pcArt90:var(--control-icon29);--tile29:#4c5748;--edge29:#e0c78e;grid-area:talent}html[data-controls29="text"] #actions #talent92{grid-area:auto}#actions #talent92:disabled{opacity:.55}</style>'
s=s.replace('</style>','</style>'+css,1)
# The touch HUD is absolute-positioned, not a grid. Reserve a place above
# the form switch for the new action; do not let static position place it
# offscreen. Keep the original eight collapsed controls unchanged.
polishcss='''<style>
html[data-controls29="icons"] #actions #talent92{left:53px;right:auto;top:auto;bottom:calc(105px + var(--minor) + 8px)}
@media(orientation:landscape) and (max-width:700px){html[data-controls29="icons"] #actions #talent92{left:48px;bottom:calc(90px + var(--minor) + 8px)}}
.stat[data-risk94="warn"],#hudPhase90[data-risk94="warn"]{box-shadow:inset 0 -2px #cda76f}
.stat[data-risk94="danger"],#hudPhase90[data-risk94="danger"]{box-shadow:inset 0 -2px #ee9381;background-color:#613b3066}
#survivalAlert94{margin-top:6px;border-top:1px solid #bfa36b66;padding-top:6px;color:#f1cf99}
.skillrow94{display:flex;align-items:center;gap:10px;margin-top:8px}
.skillrow94 i{flex:0 0 40px;width:40px;height:40px;background-size:contain;background-position:center;background-repeat:no-repeat}
.skillrow94 p{margin:3px 0 0}
</style>'''
# Put this after the existing responsive rules so the new absolute offsets win.
once('</style><body>','</style>'+polishcss+'<body>')
once('talentHUD92();','talentHUD92();survivalPolish94();')
once('Nhân vật · S0.90</b>','Nhân vật · S0.90.2</b>')
once('Hướng dẫn & phiên bản S0.90</summary>','Hướng dẫn & phiên bản S0.90.2</summary>')
once('S0.90 · Survival Progression · năng lực Nhật–Nguyệt thử nghiệm.','S0.90.2 · Survival Progression · K: kỹ năng bổ sung. Nhật–Nguyệt và các hình thái Chip có sức mạnh riêng.')
once("'Khảo sát tài nguyên quanh Tút · 4 tinh thần'","'Khảo sát tài nguyên quanh '+(CHIP_MODE?'Chip':'Tút')+' · 4 tinh thần'")

once("for(const [title,body] of GUIDE91[key])","if(key==='combat')guideSkillDetails94(root);for(const [title,body] of GUIDE91[key])")

once("Chip dùng bộ chỉ số Sinh tồn chung; R đổi ngẫu nhiên hình thái, không lặp ngay.","Chip có chỉ số và kỹ năng riêng theo hình thái; R đổi ngẫu nhiên, không lặp ngay.")
once("Mobile: dùng các nút kỹ năng, mở Thêm nếu nút bị ẩn.","K: kỹ năng bổ sung. Mobile: dùng các nút kỹ năng, mở Thêm để thấy K.")
once("Chip: quả đào, R đổi hình thái ngẫu nhiên không lặp ngay.","Chip: quả đào, R đổi hình thái ngẫu nhiên không lặp ngay; từng hình thái có tốc độ, tiêu hao và chiêu riêng. K: kỹ năng bổ sung (hồi phục, phòng thủ hoặc tăng tốc).")
# Improve wind-up and strike trails using eased travel, tapered filled arcs,
# and form-specific palettes. Fixed primitive budget; no additional RAF.
a=s.index('  g.save();g.strokeStyle=color;g.lineWidth=2.5;g.globalAlpha=.45+t*.48;',s.index('function drawSkills90'))
b=s.index('metrics.skillWindFxFrames=',a)
s=s[:a]+"""  const ease=t*t*(3-2*t);g.save();g.translate(x,y);g.rotate(angle);g.fillStyle=color;g.globalAlpha=.76*ease;
  for(let i=0;i<(renderQuality>24?3:2);i++){const r=13+ease*14+i*4;g.beginPath();g.arc(0,0,r,-1.18+ease*.42,.64+ease*.32);g.arc(0,0,Math.max(1,r-2-i),.64+ease*.32,-1.18+ease*.42,true);g.closePath();g.fill()}g.restore();"""+s[b:]
a=s.index('  if(t<1){g.save();g.strokeStyle=color;',s.index('function drawSkills90'))
b=s.index('metrics.skillImpactFxFrames=',a)
s=s[:a]+"""  if(t<1){const e=1-(1-t)**3;g.save();g.translate(x,y);g.rotate(angle);g.fillStyle=color;g.strokeStyle=color;g.lineCap='round';
  for(let i=0;i<(renderQuality>24?3:2);i++){const r=12+e*23+i*5,start=-1.75+e*.95+i*.13,end=start+1.75;g.globalAlpha=(1-t)**2*(.91-i*.12);g.beginPath();g.arc(0,0,r,start,end);g.quadraticCurveTo(r*.42,r*.25,r*.53*Math.cos(start),r*.53*Math.sin(start));g.closePath();g.fill()}
  g.globalAlpha=(1-t)*.8;g.lineWidth=1.6;g.beginPath();for(let i=0;i<(renderQuality>24?6:3);i++){const q=-1.2+i*.52,r=8+e*31;g.moveTo(Math.cos(q)*r,Math.sin(q)*r);g.lineTo(Math.cos(q)*(r+6*(1-t)),Math.sin(q)*(r+6*(1-t)))}g.stroke();g.restore();formAccents92(f,t,x,y,angle);"""+s[b:]
once("combatSkill88:role==='moon'?'Ảnh kích · Z':'Phân tích · Z'","combatSkill88:role==='chip'?text.replace(' / ',' · '):role==='moon'?'Ảnh kích · Z':'Phân tích · Z'")
once('drawMouseGoal90(cx,cy);drawSkills90(cx,cy);','drawMouseGoal90(cx,cy);drawSkills90(cx,cy);drawTalent92(cx,cy);')
once("window.__survival={mouseNavigation:","window.__survival={character92:()=>({profile:{...profile()},skill:activeSkill92(),talent:talent92(),talentRemaining:talentRemaining92(),scholar:Scholar92.status()}),mouseNavigation:")
# Continuous solar lighting; keep night darkness and survival mechanics.
# Cave masks still run with opacity=1, world day/night phases and DAY unchanged.
lighting=(HERE/'lighting.js').read_text()
once('function nightMask(cx,cy){',lighting+'\nfunction nightMask(cx,cy,opacity=1){if(opacity<=.0001)return;')
once("q.globalCompositeOperation='source-over';g.drawImage(lightCanvas,0,0,W,H)}", "q.globalCompositeOperation='source-over';g.save();g.globalAlpha*=opacity;g.drawImage(lightCanvas,0,0,W,H);g.restore()}")
once("let p=phase();if(p!=='day'){if(p==='night'){nightMask(cx,cy)}else{g.fillStyle='#583a2b55';g.fillRect(0,0,W,H)}}Atmosphere.veil(g,W,H,s.t,p,climate().weather,visualSeason,renderQuality);",
"""const p=phase(),light=solar93(s.t);if(light.warm>.0001){g.fillStyle='rgba(88,58,43,'+light.warm+')';g.fillRect(0,0,W,H)}if(light.night>.0001)nightMask(cx,cy,light.night);Atmosphere.veil(g,W,H,s.t,'day',climate().weather,visualSeason,renderQuality,1-light.night);""")
once("function veil(g,w,h,t,phase,weather,season=0,quality=30){if(phase==='night')return;", "function veil(g,w,h,t,phase,weather,season=0,quality=30,blend=1){if(phase==='night'||blend<=.0001)return;")
once("*(phase==='dusk'?.8:1)*(quality===24?.7:1);g.drawImage(stamp", "*(phase==='dusk'?.8:1)*(quality===24?.7:1)*blend;g.drawImage(stamp")
once("const p=phase(),part=s.t%DAY/DAY,angle=(part/.77)*Math.PI,length=p==='dusk'?1.65:p==='night'?.6:.8+Math.abs(part-.28)*1.5;g.save();g.globalAlpha=p==='night'?.32:visualSeason===1?.7:1;",
"""const part=s.t%DAY/DAY,angle=(part-.28)*Math.PI*2,light=solar93(s.t),length=(1.15+.35*Math.cos((part-.02)*Math.PI*2))*(1-light.night)+.6*light.night;g.save();g.globalAlpha=(visualSeason===1?.7:1)*(1-light.night)+.32*light.night;""")
once("window.__survival={character92:", "window.__survival={lighting93:(time=s.t)=>solar93(time),character92:")
# Original UI artwork + contextual crafting catalog. No changes to combat,
# save schema, simulation clock, movement, or rendering performance gates.
once('function icon(k){', (HERE/'ui95-art.js').read_text()+'\n'+(HERE/'ui95.js').read_text()+'\nfunction icon(k){')
once('iconCache.set(k,makeIcon(k))','iconCache.set(k,Art95.item(k)||makeIcon(k))')
# Replace only the craft DOM wiring, keeping recipeGroup, permitted, craft,
# repair and the original keyboard handlers as the gameplay authorities.
a=s.index("$('craft').innerHTML='<div class=\"craftHead\">")
b=s.index(";$('journeyBtn').onclick=",a)
s=s[:a]+'craftInit95();initHelp95()'+s[b:]
once("if(!$('craft').hidden)repairHUD();if(!$('craft').hidden)for(let b of $('craft').querySelectorAll('button[data-recipe]'))b.disabled=!!transition||!!job||s.dead||!permitted(b.dataset.recipe);","if(!$('craft').hidden){repairHUD();refreshCraft95()}")
once("if(!FOOD[k]||!has(k)){e.hidden=true;setHudText(e,'');return}","if(!FOOD[k]||!has(k)){selectedInfo95(k);return}")
once("setHudText(e,names[k]+' · No '+fmt(no)","uiAttr95(e,'title',itemSummary95(k)+' '+heldItem95(k));setHudText(e,names[k]+' · No '+fmt(no)")
once("title('hudGear90',$('gearStatus').textContent||'Chưa trang bị giáp hoặc áo');","title('hudGear90',$('gearStatus').textContent||'Chưa trang bị giáp hoặc áo');worldArt95();")
once(" $('gather').disabled=$('eat').disabled=$('useItem').disabled=!!transition||!!job||s.dead}" if " $('gather').disabled=$('eat').disabled=$('useItem').disabled=!!transition||!!job||s.dead}" in s else "$('gather').disabled=$('eat').disabled=$('useItem').disabled=!!transition||!!job||s.dead}","$('gather').disabled=$('eat').disabled=$('useItem').disabled=!!transition||!!job||s.dead;actionHUD95()}")
# Risk cues and icon updates use the existing HUD cadence. Avoid constantly
# rewriting text (which would also trigger the previous MutationObserver).
once("b.textContent=left?'Kỹ năng '+left+'s':p.skill+' / V'","setHudText(b,left?'Kỹ năng '+left+'s':p.skill+' / V')")
once(" if(CHIP_MODE)skillArt94($('combatSkill88'),s.chipForm);\n skillArt94($('talent92'),talent92().kind);"," // Art95 supplies illustrated action art after the HUD update.")
once('<div class="stat" title="Máu" aria-label="Máu">','<div class="stat" title="Máu" aria-label="Máu" data-label95="Máu">')
once('<div class="stat" title="Đói" aria-label="Đói">','<div class="stat" title="Độ no" aria-label="Độ no" data-label95="No">')
once('<div class="stat" title="Tâm trí" aria-label="Tâm trí">','<div class="stat" title="Tinh thần" aria-label="Tinh thần" data-label95="Tâm">')
once("Mobile: chạm biểu tượng tương ứng, mở Thêm để xem các nút còn lại.","Mobile: chạm biểu tượng tương ứng, mở Thêm để xem các nút còn lại. Nhấn giữ nút hoặc ô đồ để xem công dụng mà không kích hoạt.")
once("Chọn nhóm và vật phẩm." if "Chọn nhóm và vật phẩm." in s else "chọn nhóm và vật phẩm.","chọn nhóm rồi chạm hình/tên món để xem công dụng và nguyên liệu. Nút Chế hoặc Đặt mới sử dụng nguyên liệu.")
# Last stylesheet wins over original responsive offsets, retaining their
# 44px hit targets and separate desktop/mobile layout.
once('</style><body>','</style><style>'+ (HERE/'ui95.css').read_text()+'</style><body>')
from expedition import expedition_patch
s=expedition_patch(s,HERE)
from lobby import lobby_patch
s=lobby_patch(s,HERE)
p.write_text(s)
# Rebuild release exactly like the previous candidate, preserving other games.
catpath=ROOT/'integration/games.json';cat=read(catpath);assert cat['hubVersion']=='1.35.11'
g=next(g for g in cat['games'] if g['id']=='paradox');assert g['version']=='0.90.1';g['version']='0.90.2';cat['hubVersion']='1.35.12';write(catpath,cat)
run('npm','run','catalog:build')
baseline=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {released} from './site/catalog.js';console.log(JSON.stringify(released.map(({id,version,entry,save,integrity})=>({id,version,entry,save,integrity}))));"],cwd=ROOT,text=True))
write(ROOT/'integration/release-baseline.json',baseline)
p=SITE/'recover.html';p.write_text(p.read_text().replace('1.35.11','1.35.12'))
p=SITE/'sw.js';s=p.read_text();m=re.search(r'^const XI_SHELL_INTEGRITY=(.*?);$',s,re.M);assert m
pins={name:h(SITE/name) for name in json.loads(m[1])};s=s[:m.start()]+'const XI_SHELL_INTEGRITY='+json.dumps(pins,separators=(',',':'))+';'+s[m.end():];p.write_text(s);run('node','--check',str(p))
kit=SITE/'xi-offline-kit.zip';tmp=kit.with_suffix('.tmp')
with zipfile.ZipFile(kit) as z:readme=z.read('README.txt')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(SITE.rglob('*')):
  if p.is_file() and p not in (kit,tmp):z.write(p,p.relative_to(ROOT).as_posix())
 z.writestr('README.txt',readme)
tmp.replace(kit)
for rel in ('tests/browser.py','tools/verify-source.py','tests/paradox29.test.js'):
 p=ROOT/rel;p.write_text(p.read_text().replace('1.35.11','1.35.12').replace('0.90.1','0.90.2'))
assert all(h(p)==v for p,v in locked.items())
run('npm','test')
lockpath=ROOT/'source-lock.json';lock=read(lockpath);lock['hubVersion']=cat['hubVersion'];lock['games']['paradox']=g['version']
lock['files']={p.relative_to(ROOT).as_posix():h(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p!=lockpath};write(lockpath,lock)
run(sys.executable,'tools/verify-source.py','.')
out=ROOT.with_suffix('.zip');tmp=out.with_suffix('.tmp')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(ROOT.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(ROOT).as_posix())
tmp.replace(out)
print('PASS character S0.90.2 staged')
