from pathlib import Path
import hashlib,sys
root=Path(__file__).resolve().parent
p=Path(sys.argv[1])/'survival.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='467a0983cdaf1efbf353322b90c965e59a67da8e95a8a936f0a08eff57c3a6e7'
s=p.read_text()
def one(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b)
def section(a,b,filename):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+(root/filename).read_text()+'\n'+s[j:]
s=s.replace('S0.90.37','S0.90.38')
one('<style id="conditionStyle133">','<style id="campStyle138">'+(root/'camp.css').read_text()+'</style><style id="conditionStyle133">')
one('<button id="lobbyWorldTab99"','<button id="lobbyBaseTab138" aria-pressed="false" aria-controls="lobbyBase138">Căn cứ</button><button id="lobbyWorldTab99"')
one('<section id="lobbyWorld99"',(root/'camp.html').read_text()+'<section id="lobbyWorld99"')
one('id="worldEvent" aria-live="polite"></div>','id="worldEvent" aria-live="polite"></div><button id="campTracker138" type="button" hidden aria-label="Chỉ dẫn công trình đã ghim; chạm để bỏ ghim"></button>')
one("function lobbySet98(page='home',worldRoute29='storage'){",(root/'camp.js').read_text()+"\nfunction lobbySet98(page='home',worldRoute29='storage'){")
one("if(!['home','tree','world','codex'].includes(page))return;","if(!['home','tree','base','world','codex'].includes(page))return;")
one("['tree','lobbyTree98','lobbyTreeTab98'],['world'","['tree','lobbyTree98','lobbyTreeTab98'],['base','lobbyBase138','lobbyBaseTab138'],['world'")
one("if(page==='tree')lobbyTree98();else if(page==='world')","if(page==='tree')lobbyTree98();else if(page==='base')campRender138();else if(page==='world')")
one("else if(lobbyPage98==='tree')lobbyTree98();else if(lobbyPage98==='codex')","else if(lobbyPage98==='tree')lobbyTree98();else if(lobbyPage98==='base')campRender138();else if(lobbyPage98==='codex')")
one("else if(lobbyPage98==='world')worldRefresh99();}","else if(lobbyPage98==='world')worldRefresh99();else if(lobbyPage98==='base')campRender138();}")
one("const pages=['home','tree','world','codex'],ids=['lobbyHomeTab98','lobbyTreeTab98','lobbyWorldTab99','lobbyCodexTab124'];","const pages=['home','tree','base','world','codex'],ids=['lobbyHomeTab98','lobbyTreeTab98','lobbyBaseTab138','lobbyWorldTab99','lobbyCodexTab124'];")
one("e.key==='End'?3:(i+(e.key==='ArrowLeft'?3:1))%4;lobbySet98(pages[n])","e.key==='End'?pages.length-1:(i+(e.key==='ArrowLeft'?pages.length-1:1))%pages.length;lobbySet98(pages[n])")
one("function lobbyInit98(){lobbyNavInit29();","function lobbyInit98(){lobbyNavInit29();campInit138();")
one('function resetRuntime(){researchReset127();','function resetRuntime(){campReset138();researchReset127();')
one('function hud(){foodInfo8918();','function hud(){campHUD138();foodInfo8918();')
one("if(on){journalTab125='journey';","if(on){$('journalTabs125').querySelector('[data-journal=base]').hidden=lobbyOpen98;journalTab125='journey';")
one("if(!['journey','achieve','chronicle','explore','base','ecology'].includes(tab))return;","if(!['journey','achieve','chronicle','explore','base','ecology'].includes(tab)||(tab==='base'&&lobbyOpen98))return;")
one("const tabs=$('journalTabs125').querySelectorAll('button'),keys=Array.from(tabs,b=>b.dataset.journal);","const tabs=$('journalTabs125').querySelectorAll('button');")
one("b.onkeydown=e=>{const i=keys.indexOf(b.dataset.journal);","b.onkeydown=e=>{const keys=Array.from(tabs).filter(x=>!x.hidden).map(x=>x.dataset.journal),i=keys.indexOf(b.dataset.journal);")
section('function collectCook102(b){','function openKitchen102(b){','collection.js')
one("if(e.kind==='repair137')return repairCommit137(e);","if(e.kind==='repair137')return repairCommit137(e);\n  if(e.kind==='cookCollect138')return collectCookCommit138(e);")
one('repair137:[.31,.54],care114:','repair137:[.31,.54],cookCollect138:[.29,.50],care114:')
one("['fuel','bench114','repair137','homeFuel114','door114'].includes(q.kind)","['fuel','bench114','repair137','cookCollect138','homeFuel114','door114'].includes(q.kind)")
one("'bench114','repair137','care114','homeFuel114','door114']);","'bench114','repair137','cookCollect138','care114','homeFuel114','door114']);")
one("'bench114','repair137','care114','door114'].includes(q.kind)","'bench114','repair137','cookCollect138','care114','door114'].includes(q.kind)")
tmp=p.with_suffix('.tmp');tmp.write_text(s);tmp.replace(p);print(hashlib.sha256(p.read_bytes()).hexdigest())
