"""Validate source provenance, each clip/frame, pivots and alpha bounds."""
import base64,io,json,sys,hashlib
from pathlib import Path
from PIL import Image
here=Path(__file__).resolve().parent
raw=''.join(x.read_text() for x in sorted(here.glob('release-atlas.part*')))
a=json.loads(raw);assert a['source']=='Chip C1.3.4';assert a['tile']==144 and a['anchor']==[72,126]
required=set('idle walk run stop attack skill counter dodge hurt fall down getUp exhausted gather craft eatPeach rest jump airFall land'.split())
assert set(a['forms'])==set('base sun rain storm dusk chaos'.split())
count=0
for name,f in a['forms'].items():
 assert required<=f['actions'].keys()
 im=Image.open(io.BytesIO(base64.b64decode(f['image']))).convert('RGBA')
 tile=a['tile'];assert im.size==(f['cols']*tile,f['rows']*tile)
 used=set()
 for action,clip in f['actions'].items():
  assert len(clip['frames'])==len(clip['durations'])>0
  assert all(isinstance(d,int) and d>0 for d in clip['durations'])
  assert all(0<=n<f['count'] for n in clip['frames'])
  used.update(clip['frames'])
 for n in used:
  x=n%f['cols']*tile;y=n//f['cols']*tile;bb=im.crop((x,y,x+tile,y+tile)).getchannel('A').getbbox()
  assert bb and bb[0]>0 and bb[1]>0 and bb[2]<tile and bb[3]<tile,(name,n,bb)
 count+=len(f['actions']);print('PASS',name,len(f['actions']),'clips',len(used),'frames')
assert count==121
print('PASS 121 clips, source atlas bounds and durations',hashlib.sha256(raw.encode()).hexdigest())
