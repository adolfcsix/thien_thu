"""Add Chip Survival to an existing pinned staging overlay, preserving the host and all existing save keys."""
import hashlib,json,subprocess,sys
from pathlib import Path
root=Path(sys.argv[1]).resolve();here=Path(__file__).resolve().parent
game=root/'games/paradox';p=game/'index.html';s=p.read_text()
def once(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
once('function open(){\n    if(window.__landscape29.blocked()','function open(character){\n    if(window.__landscape29.blocked()')
once("session='paradox-survival-'+Date.now()+'-'+(++serial);child.name=session;","session='paradox-survival-'+Date.now()+'-'+(++serial)+(character==='chip'?'-chip':'-tut');child.name=session;")
once("else if(ready&&e.data?.type==='paradox:survival:music'){showAudio()}","else if(ready&&e.data?.type==='paradox:survival:music'){showAudio()}\n    else if(ready&&e.data?.type==='paradox:survival:roster'&&['tut','chip'].includes(e.data.character)){const character=e.data.character;exit();open(character)}")
# Host transport version, UI and other mode version labels stay coordinated.
s=s.replace('S0.89.29','S0.90')
p.write_text(s)
atlas=root/'chip-atlas.json'
parts=sorted(here.glob('release-atlas.part*'))
assert parts and [x.name for x in parts]==[f'release-atlas.part{i:03}' for i in range(len(parts))]
atlas.write_text(''.join(x.read_text() for x in parts))
assert hashlib.sha256(atlas.read_bytes()).hexdigest()=='75d31fe39abe32164878f270f0a553026c038baac2def291118df69942010700'
child=game/'survival.html'
subprocess.run([sys.executable,str(here/'patch_chip.py'),str(child),str(child),str(atlas)],check=True)
atlas.unlink()
manifest=root/'catalog-fragment.json'
if manifest.exists():
 m=json.loads(manifest.read_text())
 keys=m['save']['keys']
 for k in ('xi:game:paradox:survival-chip','xi:game:paradox:survival-chip.backup'):
  if k not in keys:keys.append(k)
 for p in (game/'index.html',child):m['sha256'][p.relative_to(root).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
 if 'version' in m:m['version']='0.90.0'
 manifest.write_text(json.dumps(m,ensure_ascii=False,indent=2))
print('PASS S0.90 integrated host, character choice, isolated managed keys')
