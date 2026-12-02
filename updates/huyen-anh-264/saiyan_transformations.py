"""Wire the six user-reference Saiyan sheets into field and fusion presentation."""

import json
from install_reference_art import data_uri


LOOKS = {
    '': {3: 'vegeta-ss3.webp', 6: 'vegeta-ss4.webp'},
    'dance': {3: 'gogeta-ss3.webp', 6: 'gogeta-ss4.webp'},
    'potara': {3: 'vegito-ss3.webp', 6: 'vegito-ss4.webp'},
}


def install(source):
    def swap(old, new):
        nonlocal source
        assert source.count(old) == 1, old
        source = source.replace(old, new, 1)

    art = json.dumps({method: {form: data_uri(file) for form, file in forms.items()}
                      for method, forms in LOOKS.items()})
    swap('const AttachedAvatars=(()=>{', f'''const SaiyanTransformArt=(()=>{{
 const sheets=new Map();
 const keys=(method,f)=>method+'/'+f;
 const ready=Promise.all(Object.entries({art}).flatMap(([method,forms])=>Object.entries(forms).map(async ([f,uri])=>{{
  const img=new Image();
  img.src=uri;
  try{{await img.decode();sheets.set(keys(method,f),img);}}catch{{}}
 }})));
 function image(r,f,method=''){{return r===1?sheets.get(keys(method,f)):null;}}
 function label(r,f,method=''){{
  const name=method==='dance'?'Gogeta':method==='potara'?'Vegito':!method?'Vegeta':'';
  return r===1&&name&&(f===3||f===6)?name+' SS'+(f===3?'3':'4'):ArsenalSprite.forms[f]?.n||'';
 }}
 return {{ready,image,label}};
}})();
const AttachedAvatars=(()=>{{''')
    swap(' function supports(r,f,wear){\n  return !!atlas[r]&&wear===0&&!(r===1&&f===0);',
         ''' function supports(r,f,wear,method=''){
  return !!SaiyanTransformArt.image(r,f,method)||!!atlas[r]&&wear===0&&!(r===1&&f===0);''')
    swap("  const dedicated=Forms89.belongs(f,r)?formArt.get(f):null;",
         """  const transformation=SaiyanTransformArt.image(r,f,method);
  if(transformation)return transformation;
  if(method==='mixed-potara')method='potara';
  const dedicated=Forms89.belongs(f,r)?formArt.get(f):null;""")
    swap('ready:Promise.all([ready,dedicatedReady])', 'ready:Promise.all([ready,dedicatedReady,SaiyanTransformArt.ready])')
    swap('AttachedAvatars.supports(r,f,wear)&&AttachedAvatars.draw', 'AttachedAvatars.supports(r,f,wear,method)&&AttachedAvatars.draw')
    swap('  const standard=palette(r,f,wear,gear,method);',
         "  if(method==='mixed-potara')method='potara';\n  const standard=palette(r,f,wear,gear,method);")
    swap('if(!q.proceduralCast&&AttachedAvatars.supports(race,f,wear29)){\n   const point=AttachedAvatars.hand(race,fused?WildFusion52.state(s).method:\'\',q.spriteFrame,f);',
         '''const {method}=playerAppearance275(s);
  if(!q.proceduralCast&&AttachedAvatars.supports(race,f,wear29,method)){
   const point=AttachedAvatars.hand(race,method,q.spriteFrame,f);''')
    swap("method:WildFusion52.fused(s)?WildFusion52.state(s).method:''",
         "method:WildFusion52.fused(s)?fusionLookMethod276(WildFusion52.state(s).method):''")
    swap('function playerAppearance275(s){', '''function fusionLookMethod276(method){
 return method==='potara'&&race===1&&Disciple40.data()?.race!==1?'mixed-potara':method;
}
function playerAppearance275(s){''')
    swap('AttachedAvatars.supports(race,form,wear29)&&AttachedAvatars.draw', 'AttachedAvatars.supports(race,form,wear29,method)&&AttachedAvatars.draw')
    swap('AttachedAvatars.supports(e.race,e.oldForm,e.wear)){',
         'AttachedAvatars.supports(e.race,e.oldForm,e.wear,e.lookMethod)){')
    swap('t:h.time,x:s.x,y:s.y,dir:s.dir,d:{...d},race,oldSprite,oldForm,wear:wear29});',
         't:h.time,x:s.x,y:s.y,dir:s.dir,d:{...d},race,oldSprite,oldForm,wear:wear29,lookMethod:fusionLookMethod276(method)});')
    swap('e.oldForm,e.method);', 'e.oldForm,e.lookMethod);')
    swap('const loaded=AttachedAvatars.loaded(race)&&(!fusionMethod||race!==1||AttachedAvatars.hasFusionArt(fusionMethod));',
         """const loaded=AttachedAvatars.loaded(race)&&(!fusionMethod||race!==1||AttachedAvatars.hasFusionArt(fusionMethod==='mixed-potara'?'potara':fusionMethod));
 const formArt=!!SaiyanTransformArt.image(race,visualForm,fusionMethod);""")
    swap('fusionMethod,loaded,AttachedAvatars.hasFormArt(visualForm)', 'fusionMethod,loaded,formArt,AttachedAvatars.hasFormArt(visualForm)')
    swap("set('formName36',ArsenalSprite.forms[visualForm].n);", "set('formName36',SaiyanTransformArt.label(race,visualForm,fusionMethod));")
    swap('const Fusion153={ranks:{1:1,5:2,6:2,22:3}', 'const Fusion153={ranks:{1:1,3:2,5:2,6:2,22:3}')
    swap("({1:'SSJ',5:'Blue',6:'SSJ4',22:'Limit Breaker'})", "({1:'SSJ',3:'SS3',5:'Blue',6:'SS4',22:'Limit Breaker'})")
    swap("const list=fused?Fusion153.choices(WildFusion52.state(s).rank,race,Disciple40.data()).map(i=>[String(i),ArsenalSprite.forms[i].n]):[...base.options].map(o=>[o.value,o.text]);",
         """const method=fused?fusionLookMethod276(WildFusion52.state(s).method):'';
  const list=fused?Fusion153.choices(WildFusion52.state(s).rank,race,Disciple40.data()).map(i=>[String(i),SaiyanTransformArt.label(race,i,method)]):[...base.options].map(o=>[o.value,SaiyanTransformArt.label(race,Number(o.value))||o.text]);""")
    swap("ArsenalSprite.forms[pick].n;\n  b.disabled=!WildSkill50.ready", "SaiyanTransformArt.label(race,pick,fusionLookMethod276(state(s).method));\n  b.disabled=!WildSkill50.ready")
    swap('i===9&&form>=0?ArsenalSprite.forms[form].n:', 'i===9&&form>=0?SaiyanTransformArt.label(race,form,playerAppearance275(s).method):')
    swap("[['disciple','Đệ tử'],['home'", "[['disciple','Đệ tử'],['forms','Hình thái'],['home'")
    swap("forms.append(formDetail89);\n const fusionPreview=", """forms.append(formDetail89);
 const transformForm84=action(forms,'Biến hình',()=>{
  if(Number(formSelect.value)>=0&&Field83.request(expedition30,9)){close();Field83.refresh(true);}
 });
 const fusionPreview=""")
    swap("formSelect.value=String(id);\n  for(const o", """formSelect.value=String(id);
  transformForm84.disabled=id<0||!WildSkill50.ready(s,WildSkill50.find(s,9));
  for(const o""")
    swap("formDetail89.textContent=Forms89.description(DeveloperPractice271.picked(),Classic85.level(9));",
         """formDetail89.textContent=Forms89.description(DeveloperPractice271.picked(),Classic85.level(9));
  transformForm84.disabled=Number(formSelect.value)<0||!WildSkill50.ready(expedition30,WildSkill50.find(expedition30,9));""")
    swap("  formDetail89.textContent=Forms89.description(id,Classic85.level(9))+\n   (fused?' · Mở theo cấp hợp thể. Dùng chiêu cuối hoặc nút Biến hình ở trang Đệ tử.':'');",
         """  formDetail89.textContent=fused?'SS3 và SS4 mở từ cấp hợp thể 2. Dùng nút Biến hình hoặc chiêu cuối.':Forms89.description(id,Classic85.level(9));""")
    swap('<select id="g216method"><option value="potara">Potara</option><option value="dance">Metamoran</option>',
         '<select id="g216method"><option value="">Vegeta</option><option value="potara">Vegito · Potara</option><option value="dance">Gogeta · Metamoran</option>')
    swap("let method=$w('g216method').value,id=$w('g216skill').value;if(method==='potara'",
         "let method=$w('g216method').value,id=$w('g216skill').value;if(!method&&!['idle','move'].includes(id)){id='idle';$w('g216skill').value=id}if(method==='potara'")
    swap("(method==='dance'?'Metamoran':'Potara')+' · '+(ArsenalSprite.forms[form]?.n||'Thường')",
         "SaiyanTransformArt.label(1,form,method)||'Dạng thường'")
    swap('const bySprite=AttachedAvatars.supports(1,form,0)&&AttachedAvatars.hasFusionArt(method);',
         'const bySprite=AttachedAvatars.supports(1,form,0,method)&&(!method||AttachedAvatars.hasFusionArt(method)||!!SaiyanTransformArt.image(1,form,method));')
    swap('AttachedAvatars.hand(1,method,spriteFrame):null', 'AttachedAvatars.hand(1,method,spriteFrame,form):null')
    swap('<option value="1">SSJ</option><option value="5">Blue</option>', '<option value="1">SSJ</option><option value="3">SS3</option><option value="5">Blue</option>')
    swap('Chibi v264', 'Chibi · SS3 và SS4')
    swap('a.launched=true;a.ox=s.x+a.dir*17;a.oy=s.y-34;',
         '''a.launched=true;a.ox=s.x+a.dir*17;a.oy=s.y-34;
    const look=playerAppearance275(s);
    if(SaiyanTransformArt.image(race,look.form,look.method)){
     const hand=AttachedAvatars.hand(race,look.method,a.q.kind==='impact'?13:14,look.form);
     if(hand){a.ox=s.x+a.dir*hand[0]*.72;a.oy=s.y+hand[1]*.72;}
    }''')
    swap('0.265.13 · Boss và hình thái chibi', '0.265.14 · Saiyan SS3 và SS4')
    return source
