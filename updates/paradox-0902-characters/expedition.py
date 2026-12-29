"""Opt-in survival extension applied on top of the verified S0.90.2 candidate."""
from pathlib import Path
import base64,json
def expedition_patch(s,here):
 def once(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:100],s.count(a))
  s=s.replace(a,b,1)
 # Data and existing save validator/migrator derive from these registries.
 once("names={stoneDeck:", "names={travelMat:'Tấm nghỉ dã hành',trailCloak:'Áo hành trình',stoneDeck:")
 once("const recipes={stoneDeck:","const recipes={travelMat:{grass:5,twig:2},trailCloak:{grass:6,rope:2,board:1},stoneDeck:")
 once("const items={glyphSpear:","const items={travelMat:{max:3},trailCloak:{max:1,uses:70},glyphSpear:")
 once("TECH=['stoneDeck'","TECH=['trailCloak','stoneDeck'")
 once("GEAR={runeArmor:","GEAR={trailCloak:{slot:'clothing',warm:7,dry:.50},runeArmor:")
 # UI catalog ordering, precise labels and instructional text.
 once("const ITEM_INFO95=Object.freeze({","const ITEM_INFO95=Object.freeze({travelMat:'Dùng một lần: nghỉ 8 giây, hao 10 no, hồi 8 máu và 12 tinh thần. Cần nơi an toàn, thân nhiệt ổn định và ánh sáng nếu tối.',trailCloak:'Giữ ấm thêm tối đa 7°C, giảm 50% tốc độ bị ướt. Bền 70, chế cạnh bàn nghiên cứu.',")
 once("if(k==='salve')return 'Hồi';","if(k==='salve')return 'Hồi';\n if(k==='travelMat')return 'Nghỉ';")
 once("if(FOOD[k])return 'Ăn / F hoặc Dùng / Q.';","if(FOOD[k])return 'Ăn / F hoặc Dùng / Q.';\n if(k==='travelMat')return 'Chọn rồi Dùng / Q; cần 20 no, nghỉ đủ 8 giây. Di chuyển hoặc gặp nguy hiểm sẽ hủy.';")
 once("const recipeOrder95=['axe','pick','torch','fire','science'","const recipeOrder95=['axe','pick','torch','fire','travelMat','science','trailCloak'")
 once("function useSelected(){if(paused||transition||job||s.dead)return;","function useSelected(){if(paused||transition||job||s.dead)return;if(selected==='travelMat')return beginFieldRest96();")
 once("function restTick(){if(!resting)return;","function restTick(){if(!resting)return;if(fieldRestTick96())return;")
 # Insert into runtime before the first user action. All bindings resolve
 # from the same lexical script as the prior equipment/character systems.
 once("function useSelected(){",(here/'expedition96.js').read_text()+"\nfunction useSelected(){")
 once("function actorBody26(){ellipse(s.x,s.y,13,5,'#151a15aa');","function actorBody26(){drawFieldMat96();ellipse(s.x,s.y,13,5,'#151a15aa');")
 once("s.clothing==='raincloak'?'#718a51':'#d1b884'","s.clothing==='raincloak'?'#718a51':s.clothing==='trailCloak'?'#456e66':'#d1b884'")
 once("updateTransition(dt);restTick()} }","updateTransition(dt);restTick();Trail96.step()} }")
 once("g.drawImage(groundTile(x,y),x*CHUNK,y*CHUNK,CHUNK,CHUNK);let os=[];","g.drawImage(groundTile(x,y),x*CHUNK,y*CHUNK,CHUNK,CHUNK);Trail96.draw();let os=[];")
 once("function resetRuntime(){talentFx92=null;","function resetRuntime(){Trail96.clear();Inventory97.reset();talentFx92=null;")
 # Replace the HTML rebuild only; all game input bindings and slot appearance
 # stay intact. No new timers or frame callbacks.
 start=s.index("let entries=[];for(const [k,n] of Object.entries(s.inv))",s.index("function hud(){"))
 end=s.index("setHudText($('bagCount')",start)
 assert "inv!==invMarkup" in s[start:end]
 s=s[:start]+"Inventory97.render();"+s[end:]

 once("window.__survival={lighting93:","window.__survival={expedition96:travelStatus96,lighting93:")
 # Four distinct seasonal details drawn only when existing cached ground
 # tiles are created: bounded 9 extra marks maximum, never every frame.
 anchor="Atmosphere.road(q,cx,cy,hash,st,path);return c}"
 art="""Atmosphere.road(q,cx,cy,hash,st,path);
 for(let j=0;j<3;j++)for(let i=0;i<3;i++){
  const gx=cx*3+i,gy=cy*3+j,x=17+i*85+hash(gx,gy,936)*47,y=17+j*85+hash(gx,gy,937)*47,r=hash(gx,gy,938),ss=hash(gx,gy,939)<st.t?st.idx:st.prev;
  if(r>.58||path(cx*256+x,cy*256+y)<28)continue;
  q.save();q.translate(x,y);q.lineWidth=1;
  if(ss===0){q.rotate(r*5);q.fillStyle='#a36d38a8';q.beginPath();q.ellipse(-3,0,5,2,0,0,7);q.ellipse(4,2,5,2,-.5,0,7);q.fill();q.strokeStyle='#5f553b88';q.beginPath();q.moveTo(-8,0);q.lineTo(8,1);q.stroke()}
  else if(ss===1){q.strokeStyle='#6c889588';q.beginPath();q.moveTo(-7,1);q.lineTo(-2,-3);q.lineTo(1,1);q.lineTo(6,-2);q.stroke();q.fillStyle='#eff6f0aa';q.beginPath();q.ellipse(0,4,8,2,0,0,7);q.fill()}
  else if(ss===2){q.fillStyle='#67877d55';q.beginPath();q.ellipse(0,0,10,4,0,0,7);q.fill();q.strokeStyle='#c2d7c9aa';q.beginPath();q.moveTo(-5,-1);q.quadraticCurveTo(0,-3,5,-1);q.stroke()}
  else{q.strokeStyle='#846b426e';q.beginPath();q.moveTo(-8,-1);q.lineTo(-2,2);q.lineTo(2,-3);q.lineTo(7,0);q.moveTo(-2,2);q.lineTo(-2,6);q.stroke()}
  q.restore();
 }return c}"""
 once(anchor,art)
 # Add to existing guide rather than an extra menu.
 once("const GUIDE_TABS91=", """GUIDE91.recover.push(['Nghỉ dã hành','Chế tấm nghỉ từ cỏ và cành. Dùng tại nơi an toàn trên mặt đất; lúc mưa tuyết cần mái, ban đêm cần ánh sáng. Tốn 10 độ no và tấm nghỉ; nghỉ đủ 8 giây hồi 8 máu, 12 tinh thần. Không thay thế giường ở căn cứ.']);
GUIDE91.craft.push(['Áo hành trình','Chế tại bàn nghiên cứu từ 6 cỏ, 2 dây thừng, 1 ván. Giảm 50% độ ướt tăng thêm và giữ ấm tối đa 7°C; không thay thế áo chuyên dụng giữa bão tuyết hoặc mùa hè.']);
const GUIDE_TABS91=""")
 once("['axe','pick','torch','fire','science','salve','chest','pot']","['axe','pick','torch','fire','travelMat','science','trailCloak','salve','chest','pot']")
 # Painted assets are offline-embedded. Existing inline SVG consumers keep
 # their geometry; catalog uses raw PNG for efficient decoding.
 assets=json.loads((here/'expedition96-art.json').read_text())
 assert set(assets)=={'travelMat','trailCloak','twig','grass','flint','torch'}
 once(" const cache=new Map();\n function art(key)", " const PAINT_ITEMS96=Object.freeze("+json.dumps(assets,separators=(',',':'))+");\n const cache=new Map();\n function art(key)")
 once("function item(key){return M[key]?wrap(M[key],true):null}",'''function item(key){if(PAINT_ITEMS96[key])return wrap('<image xmlns:xlink="http://www.w3.org/1999/xlink" x="1" y="1" width="62" height="62" xlink:href="data:image/png;base64,'+PAINT_ITEMS96[key]+'"/>');return M[key]?wrap(M[key],true):null}''')
 once("if(!M[key])return null;if(!cache.has(k))cache.set(k,'url(\"data:image/svg+xml,'+encodeURIComponent(item(key))+'\")');", "if(!M[key]&&!PAINT_ITEMS96[key])return null;if(!cache.has(k))cache.set(k,PAINT_ITEMS96[key]?'url(\"data:image/png;base64,'+PAINT_ITEMS96[key]+'\")':'url(\"data:image/svg+xml,'+encodeURIComponent(item(key))+'\")');")
 return s
