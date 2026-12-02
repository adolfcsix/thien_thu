"""Install the form-specific techniques in the pinned Shadow Blade game."""
from pathlib import Path


def install(source: str) -> str:
    def swap(before: str, after: str) -> None:
        nonlocal source
        assert source.count(before) == 1, before[:150]
        source = source.replace(before, after)

    swap("<title>SHADOW BLADE · Tuyệt kỹ hình thái</title>", "<title>SHADOW BLADE 0.265.7 · Tuyệt kỹ thức tỉnh</title>")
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
    return source


if __name__ == "__main__":
    import gzip
    import sys

    original = Path(__file__).with_name("shadow-blade-265.6.html.gz")
    with gzip.open(original, "rt", encoding="utf-8") as archived:
        result = install(archived.read())
    Path(sys.argv[1]).write_text(result, encoding="utf-8")
