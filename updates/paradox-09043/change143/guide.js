// Read-only comparison of the engine's form definitions; never stages or commits an action.
const FormGuide143=Object.freeze({
 rows(isChip,profiles,chip,labels,combat,hunger,tutTalent){
  return Object.entries(isChip?chip:profiles).map(([key,p])=>{
   const z=isChip?p:combat.skill[key],k=isChip?p:tutTalent(key);
   return {key,name:isChip?labels[key]:p.name,speed:p.speed,hunger:hunger(p.hunger)*60,gather:p.gather,damage:isChip?p.dmg:p.damage,
    z:{name:isChip?z.skill:z.name,cost:z.cost,resource:z.resource,wait:z.wait},
    k:{name:k.talent,cost:k.talentCost,resource:k.kind==='guard'?'san':'food',kind:k.kind}};
  });
 }
});
let formGuideChoice143=null;
function formGuideRender143(){
 const rows=FormGuide143.rows(CHIP_MODE,PROFILES,CHIP92,ChipPreview90.labels,AdvancedCombat,Vitals131.hunger,tutTalent143);
 const active=rows.find(r=>r.key===(CHIP_MODE?s.chipForm:s.persona))||rows[0];
 const viewed=rows.find(r=>r.key===formGuideChoice143)||active;
 const tabs=$('formTabs143');tabs.replaceChildren();
 for(const r of rows){
  const b=el125('button',r.name);b.type='button';b.dataset.form=r.key;
  b.setAttribute('aria-pressed',String(r.key===viewed.key));b.setAttribute('aria-controls','formCompare143');
  if(r.key===active.key){b.classList.add('formActive143');b.append(el125('small','Đang dùng'))}
  const select=()=>{formGuideChoice143=r.key;formGuideRender143();tabs.querySelector('[data-form="'+r.key+'"]').focus({preventScroll:true})};
  b.onclick=select;
  b.onkeydown=e=>{const i=rows.indexOf(r),next={ArrowRight:(i+1)%rows.length,ArrowLeft:(i+rows.length-1)%rows.length,Home:0,End:rows.length-1}[e.key];if(next===undefined)return;e.preventDefault();tabs.children[next].click()};
  tabs.append(b);
 }
 $('formView143').textContent=viewed.key===active.key?'Đang xem hình thái hiện tại':'Đang xem '+viewed.name+' · không đổi hình thái';
 const t=$('formCompare143');t.replaceChildren();
 const head=el125('thead'),hr=el125('tr');
 for(const [label,tag] of [['Chỉ số gốc',null],[active.name,'Hiện tại'],[viewed.name,'Xem thử']]){
  const th=el125('th',label);th.scope='col';if(tag)th.append(el125('small',tag));hr.append(th);
 }
 head.append(hr);t.append(head);
 const body=el125('tbody'),cost=a=>fmt125(a.cost)+' '+(a.resource==='food'?'độ no':'tinh thần');
 const z=r=>[r.z.name,cost(r.z)+' · Hồi '+fmt125(r.z.wait)+'s'];
 const k=r=>[r.k.name,cost(r.k)+' · '+({heal:'Hồi máu',guard:'Hộ thân',rush:'Cơ động'}[r.k.kind])];
 for(const [label,read] of [['Tốc độ',r=>fmt125(r.speed)],['Hao no/phút',r=>fmt125(r.hunger)],['Thời gian thu thập',r=>'×'+fmt125(r.gather)],['Hệ số sát thương',r=>'×'+fmt125(r.damage)],['Chiêu Z',z],['Kỹ năng K',k]]){
  const tr=el125('tr'),th=el125('th',label);th.scope='row';tr.append(th);
  for(const r of [active,viewed]){const td=el125('td'),v=read(r);if(Array.isArray(v))td.append(el125('strong',v[0]),el125('small',v[1]));else td.textContent=v;tr.append(td)}
  body.append(tr);
 }
 t.append(body);
}
