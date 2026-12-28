"""Build compact runtime sprites from the exact CHIP C1.3.4 preview, not new art."""
import base64, io, json, math, sys, hashlib
from pathlib import Path
from PIL import Image
src=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
s=src.read_text();m,_=json.JSONDecoder().raw_decode(s[s.index('const M=')+8:]);raw,_=json.JSONDecoder().raw_decode(s[s.index('const atlasData=')+16:]);assert m['version']=='C1.3.4'
forms=['base','sun','rain','storm','dusk','chaos']
actions=['idle','walk','run','stop','attack','skill','counter','dodge','hurt','fall','down','getUp','exhausted','gather','craft','eatPeach','rest','jump','airFall','land','adjustGlasses']
ims={}
tile=144;anchor=(72,126);scale=.235
outdata={}
for form in forms:
    clips={a:(m['actionArt'][a] if form=='base' else m['formArt'][form][a]) for a in actions if form=='base' or a in m['formArt'][form]}
    ids=list(dict.fromkeys(i for clip in clips.values() for i in m['animations'][clip]['frames']))
    cols=min(8,len(ids)); rows=math.ceil(len(ids)/cols)
    atlas=Image.new('RGBA',(cols*tile,rows*tile))
    for n,i in enumerate(ids):
        f=m['frames'][i]; key=f.get('atlas','base')
        if key not in ims:ims[key]=Image.open(io.BytesIO(base64.b64decode(raw[key]))).convert('RGBA')
        srcim=ims[key]; a=m['atlases'][key];rx=srcim.width/a['width'];ry=srcim.height/a['height']
        im=srcim.crop(tuple(round(v) for v in (f['x']*rx,f['y']*ry,(f['x']+f['w'])*rx,(f['y']+f['h'])*ry)))
        bbox=im.getbbox();assert bbox, (form,i)
        im=im.crop(bbox); px=f['pivotX']*rx-bbox[0];py=f['pivotY']*ry-bbox[1]; z=scale*f.get('renderScale',1.04 if key=='dodge' else 1)
        # Fit unusually wide action poses without distorting aspect ratio or foot anchor.
        z=min(z,(anchor[0]-2)/max(px,1),(tile-anchor[0]-2)/max(im.width-px,1),(anchor[1]-2)/max(py,1),(tile-anchor[1]-2)/max(im.height-py,1))
        resized=im.resize((max(1,round(im.width*z)),max(1,round(im.height*z))),Image.Resampling.LANCZOS)
        x=n%cols*tile+round(anchor[0]-px*z);y=n//cols*tile+round(anchor[1]-py*z)
        atlas.alpha_composite(resized,(x,y))
    buf=io.BytesIO();atlas.save(buf,'WEBP',quality=90,method=6,lossless=False,exact=True)
    data=buf.getvalue();index={f:i for i,f in enumerate(ids)}
    result={a:{'frames':[index[f] for f in m['animations'][clip]['frames']], 'durations':m['animations'][clip].get('durations') or [m['frames'][f]['durationMs'] for f in m['animations'][clip]['frames']], 'loop':bool(m['animations'][clip].get('loop'))} for a,clip in clips.items()}
    if form!='base':
        walk=result['walk'];idle=result['idle'];rest=result['rest']
        result['stop']={'frames':[walk['frames'][-1],idle['frames'][0]],'durations':[100,200],'loop':False}
        result['exhausted']={'frames':rest['frames'],'durations':rest['durations'],'loop':True}
    outdata[form]={'cols' :cols,'rows':rows,'count':len(ids),'actions':result,'image':base64.b64encode(data).decode()}
    print(form,len(ids),atlas.size,len(data))
bundle={'source':'Chip C1.3.4','sourceSha256':hashlib.sha256(src.read_bytes()).hexdigest(),'tile':tile,'anchor':anchor,'forms':outdata}
(out/'chip-atlas.json').write_text(json.dumps(bundle,separators=(',',':')))
