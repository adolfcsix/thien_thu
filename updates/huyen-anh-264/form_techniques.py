"""Install the form-specific techniques in the pinned Shadow Blade game."""
from pathlib import Path
from wardrobe_controls import install as install_wardrobe_controls
from combat_polish import install as install_combat_polish
from reference_forms import install as install_reference_forms
from install_reference_art import install as install_reference_art
from saiyan_transformations import install as install_saiyan_transformations
from form_checkpoint import install as install_form_checkpoint


def install(source: str) -> str:
    def swap(before: str, after: str) -> None:
        nonlocal source
        assert source.count(before) == 1, before[:150]
        source = source.replace(before, after)

    swap("<title>SHADOW BLADE · Tuyệt kỹ hình thái</title>", "<title>SHADOW BLADE 0.265.8 · Tuyệt kỹ Piccolo, Số 18 và Frieza</title>")
    roster = Path(__file__).with_name("roster_forms.js").read_text(encoding="utf-8")
    swap("const ArsenalSprite=(()=>{", roster + "\nconst ArsenalSprite=(()=>{")
    swap(");\nfunction rect(c,x,y,w,h,k){c.fillStyle=k;c.fillRect(Math.round(x),Math.round(y),w,h)}", """);
forms.push(...Object.values(RosterForms.profiles).map(form=>({
 n:form.name,hair:form.race===4?'#e6c878':form.garment,hi:form.colors[1],eye:form.race===3?'#e74966':'#a3d9d7',
 pal:form.race===3?'violet':form.race===4?'cyan':'green',race:form.race
})));
function rect(c,x,y,w,h,k){c.fillStyle=k;c.fillRect(Math.round(x),Math.round(y),w,h)}""")
    swap(" const duration=(i,l)=>data[i]?", """ for(const [id,form] of Object.entries(RosterForms.profiles)){
  const {name,race,level,route,attack,speed,guard,source}=form;
  data[id]={name,race,level,route,attack,speed,guard,base:race===4?34:29,step:4,desc:source};
 }
 const duration=(i,l)=>data[i]?""")
    swap("active?(formFactors[index]||1.18):1", "active?(RosterForms.profiles[index]?.attack??formFactors[index]??1.18):1")
    swap("const formCost=(index,max)=>Math.max", "const formCost=(index,max)=>RosterForms.profiles[index]?Math.max(20,Math.ceil(max*RosterForms.profiles[index].cost)):Math.max")
    swap("if(!p)return [];\n  const [family,overrides]=p;", "if(!p)return FormTechniques.personal(id);\n  const [family,overrides]=p;")
    swap("id>=32?' · Dị bản SHADOW BLADE':''", "RosterForms.profiles[id]?' · '+RosterForms.profiles[id].source:id>=32?' · Dị bản SHADOW BLADE':''")
    swap("const imported=method||AttachedAvatars.supports(race,form,wear29)?null:",
         "const imported=method||RosterForms.profiles[form]||AttachedAvatars.supports(race,form,wear29)?null:")
    swap("const [skin0,hair0,coat0,trim0,accent0,cut0]=base[r]", "const variant=RosterForms.profiles[f];\n  const [skin0,hair0,coat0,trim0,accent0,cut0]=base[r]")
    swap("let skin=ape?", "let skin=variant?.skin??(ape?")
    swap("?'#56516a':skin0;", "?'#56516a':skin0);")
    swap("method==='potara'?'#36477d':coat0", "method==='potara'?'#36477d':variant?.garment??coat0")
    swap("accent=a?.d||accent0;", "accent=a?.d||variant?.colors[1]||accent0;")
    swap("c.save();c.lineJoin='round';c.lineCap='round';transform(c,q.body);\n  fabric",
         """c.save();c.lineJoin='round';c.lineCap='round';
  const variant=RosterForms.profiles[f];
  if(variant)c.scale(...variant.shape);
  transform(c,q.body);
  fabric""")
    swap("  head(c,q,p,r,f,method,t);\n  c.restore();", """  head(c,q,p,r,f,method,t);
  if(variant?.crest&&!wear){
   const crests={
    short:'M-14 -68 L-23 -78 -19 -62Z M11 -69 L20 -80 18 -65Z',
    tall:'M-14 -67 Q-26 -76 -27 -88 L-18 -81 -11 -70Z M12 -69 Q22 -79 22 -89 L15 -82 8 -72Z',
    long:'M-14 -68 Q-24 -69 -26 -75 Q-20 -82 -1 -79 L13 -73 13 -69 2 -74 -12 -72Z'
   };
   shape(c,crests[variant.crest],ramp(c,[-22,-87],[19,-62],p.hair,40,-38),ink,1.15);
  }
  c.restore();""")
    swap("['#252137','#8f67c9','#f4dbff','dark',1.21,1.20,1.15,5,2]\n ];",
         """['#252137','#8f67c9','#f4dbff','dark',1.21,1.20,1.15,5,2],
 ...Object.values(RosterForms.profiles).map(f=>[...f.colors,f.race===4?'god':f.race===3?'primal':'flow',...f.shape,1,1,2])
 ];""")
    swap("Power73.healHP(playerMax29)*(Forms89.active(h,16)?1.25:1)", "Power73.healHP(playerMax29)*(f.healScale??1)*(Forms89.active(h,16)?1.25:1)")
    swap("else if(kind==='shield')w.shield=h.time+3;", "else if(kind==='shield')w.shield=Math.max(w.shield,h.time+(f.guardSeconds??3));")
    swap("f.id==='makanko'&&Classic85.level(f.i)>=5?'pierce97':kind,loot",
         "(f.pierce||f.id==='makanko'&&Classic85.level(f.i)>=5)?'pierce97':kind,loot")
    techniques = Path(__file__).with_suffix(".js").read_text(encoding="utf-8")
    swap("const FormSkill271=(()=>{", techniques + "\nconst FormSkill271=(()=>{")
    swap("return rows.map(([id,name])=>({id,name}));",
         "return [...FormTechniques.personal(id),...rows.map(([id,name])=>({id,name}))];")
    swap("const pool=fusion\n   ?[...FusionTech272.arsenal(fusion.method,fusion.form),...personal]\n   :generic?[...mixed,...personal]:personal;",
         """const pool=fusion
   ?[FormTechniques.fusion(fusion.method,fusion.form,race,true),...FusionTech272.arsenal(fusion.method,fusion.form),...personal]
   :generic?[FormTechniques.fusion(method,form,race,false),...mixed,...personal]:personal;""")
    swap("skillFacts38(r,i,true,move?.id)", "skillFacts38(r,i,true,move?.base??move?.id)")
    swap("if(move){q.name=move.name;", "if(move){q.name=move.name;q.source=move.source;")
    swap("q.readyKey='extra:'+move.id;if(q.cost)q.cost=Math.max(8,Math.ceil(q.cost*.82));",
         "q.readyKey='extra:'+move.id;if(q.cost)q.cost=Math.max(8,Math.ceil(q.cost*.82));Object.assign(q,move.stats);")
    swap("if(a.free170){Free170.miss(f);return}if(f.academy",
         "if(f.erasure){FormTechniques.erase(s,h,a,hit,loot);$w('status').textContent=msg+' · hoàn tất';return}if(a.free170){Free170.miss(f);return}if(f.academy")
    swap("if(FormCinema.draw(c,s,a,h,x,y,X,Y,$w('soft').checked)){}else if(f.spirit98)",
         "if(f.erasure)FormTechniques.drawErasure(c,s,a,h,$w('soft').checked);else if(FormCinema.draw(c,s,a,h,x,y,X,Y,$w('soft').checked)){}else if(f.spirit98)")
    swap("return s.x>210;\n }\n function cast(s,key,manual=false)",
         "return s.x>210&&(!f.erasure||!safeHome271(s.m));\n }\n function cast(s,key,manual=false)")
    swap("for(const q of arsenal(method,form)){",
         "for(const q of [FormTechniques.fusion(method,form,1,true),...arsenal(method,form)]){")
    swap("skillIcon38(1,1,q.id),el38('span','',q.name)", "skillIcon38(1,1,q.base??q.id),el38('span','',q.name+(q.source?' · '+q.source:''))")
    swap("fusionPreview.append(head);\n const list", "fusionPreview.append(head);\n if(id===41)fusionPreview.append(el38('p','small',FormTechniques.zenoNote));\n const list")
    swap("skillIcon38(race,1,move.id),el38('span','',move.name)", "skillIcon38(race,1,move.base??move.id),el38('span','',move.name+(move.source?' · '+move.source:''))")
    swap("for(const move of FormSkill271.preview(id))list.append(el('li',move.name));",
         "if(id===41)list.append(el('li',FormTechniques.zenoNote));\n  for(const move of FormSkill271.preview(id))list.append(el('li',move.name+(move.source?' · '+move.source:'')));")
    swap("+f.cool+'s hồi'+(f.hits>1?' · '+f.hits+' đòn':'');if(b.title", "+f.cool+'s hồi'+(f.hits>1?' · '+f.hits+' đòn':'')+(f.source?' · '+f.source:'');if(b.title")
    return install_form_checkpoint(install_saiyan_transformations(install_reference_art(install_reference_forms(install_combat_polish(install_wardrobe_controls(source))))))


if __name__ == "__main__":
    import gzip
    import sys

    original = Path(__file__).with_name("shadow-blade-265.6.html.gz")
    with gzip.open(original, "rt", encoding="utf-8") as archived:
        result = install(archived.read())
    Path(sys.argv[1]).write_text(result, encoding="utf-8")
