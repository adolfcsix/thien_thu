"""S0.90.2 expedition hall & talent progression, additive patch."""
import json,base64,io
from PIL import Image
def lobby_patch(s,HERE,standalone=False):
 def once(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:160],s.count(a))
  s=s.replace(a,b,1)
 def data(prefix):
  i=s.index(prefix)+len(prefix)
  return json.JSONDecoder().raw_decode(s[i:])[0]
 def portrait(uri,box):
  im=Image.open(io.BytesIO(base64.b64decode(uri.split(',',1)[-1]))).convert('RGBA').crop(box)
  bbox=im.getbbox()
  if bbox:im=im.crop(bbox)
  im.thumbnail((176,176))
  out=io.BytesIO();im.save(out,format='WEBP',quality=90)
  return 'data:image/webp;base64,'+base64.b64encode(out.getvalue()).decode()
 a=data('const ATLAS=');f=a['frames']['walk_S_0'];tut=portrait(data('const ATLAS_IMAGES=')[f['page']],(f['x'],f['y'],f['x']+f['w'],f['y']+f['h']))
 a=json.JSONDecoder().raw_decode(s[s.index('const A={"source":"Chip')+len('const A='):])[0]
 chip=portrait(a['forms']['base']['image'],(0,0,a['tile'],a['tile']))
 markup=(HERE/'lobby98.html').read_text().replace('__TUT98__',tut).replace('__CHIP98__',chip)
 once('<div id="menu" hidden>',markup+'<div id="menu" hidden>')
 once('</style><body>','</style><style>'+ (HERE/'lobby98.css').read_text()+'</style><body>')
 once('<button id="resume">Tiếp tục</button>','<button id="resume">Tiếp tục</button><button id="lobbyBack98">Về sảnh Survival</button>')
 modules=(HERE/'lobby98.js').read_text()
 if standalone:modules=modules.replace('false/*STANDALONE98*/','true/*STANDALONE98*/')
 once('function travelStatus96(){',modules+'\nfunction travelStatus96(){')
 once('function migrate(v){v.talentUntil92','function migrate(v){v.talents98=v.talents98??[];v.talentUntil92')
 once("function valid(v){return v&&['talentUntil92'","function valid(v){return v&&Talents98.valid(v)&&['talentUntil92'")
 # Apply existing world-specific stats without changing baseline if no point selected.
 a=s.index('const profile=()=>CHIP_MODE?');b=s.index(';',a)
 s=s[:a]+s[a:b].replace('const profile=()=>','const profile=()=>Talents98.profile(')+')'+s[b:]
 once("if(!CHIP_MODE)return AdvancedCombat.damage(k,p,mode,counter,recovery);","if(!CHIP_MODE)return Talents98.damage(AdvancedCombat.damage(k,p,mode,counter,recovery));")
 once("return Math.round(base*a.dmg*(mode==='skill'?a.mult:1))","return Talents98.damage(Math.round(base*a.dmg*(mode==='skill'?a.mult:1)))")
 once('s.talentUntil92=s.t+24;','s.talentUntil92=s.t+Talents98.cooldown();')
 once("actionRes95(talentResource92())+', hồi 24 giây.'","actionRes95(talentResource92())+', hồi '+Talents98.cooldown()+' giây.'")
 once('hồi 8 máu và 12 tinh thần. Cần nơi','hồi 8 máu cơ bản và 12 tinh thần. Bổ trợ Dưỡng sức tăng thêm 3 máu. Cần nơi')
 once('hồi 8 máu, 12 tinh thần. Không thay thế','hồi 8 máu cơ bản, 12 tinh thần (Dưỡng sức +3 máu). Không thay thế')

 once("Hồi chiêu 24 giây. '+effect", "Hồi chiêu '+Talents98.cooldown()+' giây. '+effect")
 once('s.hp+Field96.hp','s.hp+Talents98.restHP()')
 once("notice('Nghỉ xong · +8 máu, +12 tinh thần.')","notice('Nghỉ xong · +'+Talents98.restHP()+' máu, +12 tinh thần.')")
 # Lobby doesn't render or advance game time, including resize/visibility.
 once('function draw(alpha=1){if(pageSuspended','function draw(alpha=1){if(lobbyOpen98||pageSuspended')
 once('function start(){if(!window.__landscape29.blocked()','function start(){if(!lobbyOpen98&&!window.__landscape29.blocked()')
 once('function menu(on){if(pageSuspended||leavingMode)return;','function menu(on){if(pageSuspended||leavingMode)return;if(lobbyOpen98){if(!on){cancelImport();lobbyShow98()}return;}')
 once("let k=e.key.toLowerCase();if(['w'","let k=e.key.toLowerCase();if(lobbyOpen98&&!$('lobby98').hidden){if(k==='escape')lobbySet98('home');return}if(['w'")
 once("if(resizePending||pageSuspended||document.hidden||leavingMode)return;resizePending=requestAnimationFrame","if(lobbyOpen98||resizePending||pageSuspended||document.hidden||leavingMode)return;resizePending=requestAnimationFrame")
 assert s.count('if(!leavingMode)save(false)')==2
 s=s.replace('if(!leavingMode)save(false)','if(!leavingMode&&entered98)save(false)')
 once("if(pageSuspended||leavingMode||document.hidden)return;clear();resize();if(paused||s.dead)","if(lobbyOpen98||pageSuspended||leavingMode||document.hidden)return;clear();resize();if(paused||s.dead)")
 once("$('exitMode').onclick=()=>{cancelImport();","$('exitMode').onclick=()=>{if(lobbyOpen98&&!entered98){$('lobbyExit98').click();return}cancelImport();")
 once("$('rosterSwap90').onclick=()=>{if(!paused","$('rosterSwap90').onclick=()=>{if(lobbyOpen98){lobbySwitch98(CHIP_MODE?'tut':'chip');return}if(!paused")
 once("window.__survival={expedition96:","window.__survival={lobby98:()=>({open:lobbyOpen98,entered:entered98,page:lobbyPage98,talents:Talents98.state(),effects:{restHP:Talents98.restHP(),cooldown:Talents98.cooldown()}}),expedition96:")
 once("qualityLabel();resize();hud();storageHUD();draw();if(recovered||storageBlocked)notice(storageStatus);start();notifyParent('paradox:survival:ready');","qualityLabel();hud();storageHUD();lobbyInit98();if(!lobbyOpen98){resize();draw();if(recovered||storageBlocked)notice(storageStatus);start()}notifyParent('paradox:survival:ready');")
 from world99 import world_patch
 from workbench100 import workbench_patch
 from homestead101 import homestead_patch
 return homestead_patch(workbench_patch(world_patch(s)))
