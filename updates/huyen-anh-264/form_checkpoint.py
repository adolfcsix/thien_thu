"""Persist separate transformation selections and restore only active forms."""


def install(source):
    def swap(old, new):
        nonlocal source
        assert source.count(old) == 1, old
        source = source.replace(old, new, 1)

    swap('const fresh29=()=>({v:35,', '''function cleanFormChoices277(raw){
 const choices={};
 if(!raw||typeof raw!=='object')return choices;
 for(let raceId=0;raceId<6;raceId++){
  for(const method of raceId===1?['solo','dance','potara']:['solo']){
   const key=raceId+':'+method,id=raw[key];
   if(Number.isInteger(id)&&(method==='solo'&&id===-1||Forms89.belongs(id,raceId)))choices[key]=id;
  }
 }
 return choices;
}
const fresh29=()=>({v:35,formChoices277:{},''')
    swap('d.world56=Persistent56.clean(s.world56,d);return d', 'd.formChoices277=cleanFormChoices277(s.formChoices277);d.world56=Persistent56.clean(s.world56,d);return d')
    swap('let cleanForm=legalBound||legalForm&&!bound&&end<=t?w.form:-1;',
         '''const liveForm=v.enabled===true&&v.hp>1&&time(w.formUntil,t,70)>t;
 let cleanForm=liveForm&&(legalBound&&v.ki>0||legalForm&&!bound&&end<=t)?w.form:-1;
 legalBound=legalBound&&cleanForm>=0;''')
    swap(""" picked(){
  const value=$w('formPick').value;
  return value===''?-1:Number(value);
 },
 setPicked(id){
  if(id!==-1&&!Forms89.belongs(id,race))return false;
  const el=$w('formPick'), value=String(id);
  if(![...el.options].some(option=>option.value===value)){
   el.append(new Option(ArsenalSprite.forms[id]?.n||'Cường công thường',value));
  }
  el.value=value;
  return true;
 },""", """ choiceContext(){
  const s=expedition30;
  return race===1&&s&&WildFusion52.fused(s)?WildFusion52.state(s).method:'solo';
 },
 picked(){
  const value=$w('formPick').value, fallback=value===''?-1:Number(value);
  if(!worldMode)return fallback;
  const context=this.choiceContext(), saved=progress29.formChoices277[race+':'+context];
  if(context!=='solo'){
   const live=expedition30.hunt49.wild50;
   return Fusion153.pick(expedition30,saved??(live?.fusion153?live.form:fallback));
  }
  const live=expedition30?.hunt49?.wild50;
  const preferred=saved??(!live?.fusion153&&live?.formUntil>expedition30?.hunt49?.time?live.form:fallback);
  return preferred===-1||Forms89.belongs(preferred,race)?preferred:fallback;
 },
 setPicked(id){
  if(!Number.isInteger(id)||id!==-1&&!Forms89.belongs(id,race))return false;
  const context=worldMode?this.choiceContext():'solo';
  if(context!=='solo'&&!Fusion153.can(expedition30,id))return false;
  if(context==='solo'){
   const el=$w('formPick'),value=String(id);
   if(![...el.options].some(option=>option.value===value)){
    el.append(new Option(ArsenalSprite.forms[id]?.n||'Cường công thường',value));
   }
   el.value=value;
  }
  const key=race+':'+context;
  if(worldMode&&progress29.formChoices277[key]!==id){
   progress29.formChoices277[key]=id;
   if(!save29())$w('status').textContent='Đã chọn trong phiên này. Chưa lưu được lựa chọn hình thái.';
  }
  return true;
 },""")
    swap(" forms.value=[...forms.options].some(o=>o.value===$w('formPick').value)?$w('formPick').value:'';",
         """ const preferred=String(DeveloperPractice271.picked());
 forms.value=[...forms.options].some(o=>o.value===preferred)?preferred:'';""")
    swap("  formDetail89.textContent=fused?'SS3 và SS4 mở từ cấp hợp thể 2. Dùng nút Biến hình hoặc chiêu cuối.':Forms89.description(id,Classic85.level(9));",
         """  const active=Form172.visual(s),label=SaiyanTransformArt.label(race,id,method);
  const help=fused?'SS3 và SS4 mở từ cấp hợp thể 2.':'';
  formDetail89.textContent=[active===id&&id>=0?'Đang ở dạng '+label:Forms89.description(id,Classic85.level(9)),help,'Game ghi nhớ lựa chọn cho từng kiểu hợp thể.'].filter(Boolean).join(' · ');""")
    swap("  formDetail89.textContent=Forms89.description(DeveloperPractice271.picked(),Classic85.level(9));\n  transformForm84.disabled=Number(formSelect.value)<0||!WildSkill50.ready(expedition30,WildSkill50.find(expedition30,9));",
         "  syncFormPicker(expedition30);")
    swap("dialog.addEventListener('close',()=>{restore();button.setAttribute('aria-expanded','false');",
         "dialog.addEventListener('close',()=>{if(dialog.open)return;restore();button.setAttribute('aria-expanded','false');")
    swap('0.265.14 · Saiyan SS3 và SS4', '0.265.16 · Boss và hình thái chuyển thể')
    return source
