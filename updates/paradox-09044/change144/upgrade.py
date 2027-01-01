"""S0.90.44: unified game stage and missing form-jump handler; no gameplay or save edits."""
from pathlib import Path
import hashlib,re,sys
root=Path(sys.argv[1]); path=root/'survival.html'; here=Path(__file__).parent
raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='2d8ae09756d36307e4c09ed15c4063b14a13c778ac4f92c406547ed8b30b38ef'
old=raw.decode('utf-8')
s=old.replace('S0.90.43','S0.90.44')
def one(a,b):
 global s
 assert s.count(a)==1,a[:130]
 s=s.replace(a,b,1)
# The scene now owns both children, so the original artwork is continuous.
one('<div id="lobbyHome98"><div class="lobbyHomeGrid98"><section class="lobbyHero98" aria-label="Thế giới hiện tại">\n <div class="lobbyScene29">','<div id="lobbyHome98"><div class="lobbyHomeGrid98"><div class="lobbyScene29"><section class="lobbyHero98" aria-label="Thế giới hiện tại">')
start=s.index(' </div>\n <div class="lobbyReadout29">',s.index('id="lobbyHome98"'))
end=s.index('\n</section>\n<section class="lobbyAside98">',start)
readout=s[start+len(' </div>\n '):end]
assert readout.startswith('<div class="lobbyReadout29">') and readout.endswith('</div>')
s=s[:start]+'\n'+s[end:]
one('</div><button id="lobbyProfile124">Hồ sơ kỹ năng</button></div></section></div>','</div><button id="lobbyProfile124">Hồ sơ kỹ năng</button></div></section>\n '+readout+'\n</div></div>')
one('<div id="lobbyHome98"><div class="lobbyHomeGrid98">','<div id="lobbyHome98"><div class="homeFold144"><div class="lobbyHomeGrid98">')
one('</div>\n<section id="lobbyReady132"','</div></div>\n<section id="lobbyReady132"')
one('<h2>Chọn nhân vật</h2><span>Bản lưu riêng</span>','<h2>Nhân vật</h2><span>Bản lưu riêng</span>')
end=s.index('</style>',s.index('<style id="lobbyLayout140">'))
s=s[:end]+(here/'stage.css').read_text()+s[end:]
jumpold="function detailInit125(){\n"
jumpnew=jumpold+" $('formJump143').onclick=()=>{const b=$('formTabs143').querySelector('[aria-pressed=true]');if(!b)return;b.scrollIntoView({block:'center',inline:'nearest'});b.focus({preventScroll:true})};\n"
one(jumpold,jumpnew)
def scripts(x):return re.findall(r'<script\b[^>]*>(.*?)</script>',x,re.S|re.I)
assert scripts(s)==scripts(old.replace('S0.90.43','S0.90.44').replace(jumpold,jumpnew,1))
assert len(scripts(s))==37
for id in ('lobbyHome98','lobbyPlay98','lobbyCharacters98','lobbyProfile124','lobbyReady132'):assert s.count('id="'+id+'"')==1
path.write_bytes(s.encode('utf-8'))
