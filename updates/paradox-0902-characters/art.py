"""Re-color the actual Tút shirt pixels, preserve alpha and all pose geometry.
Only neutral, dark garment pixels are painted; skin, shorts, hair, eyes untouched."""
from PIL import Image
from statistics import median
def garment(frame,face):
    frame=frame.convert('RGBA')
    alpha=frame.getchannel('A').point(lambda x:255 if x>100 else 0)
    box=alpha.getbbox()
    if not box:return frame
    x0,y0,x1,y1=box; height=y1-y0
    # Use the neck-to-waist band, exclude low pixels and outlines. The
    # original chibi proportions are consistent over the standing poses.
    if height<42:return frame
    a=frame.load(); out=frame.copy(); p=out.load()
    top=y0+int(height*.46); bottom=y0+int(height*.73)
    mid=(x0+x1)/2
    # Dark shirt span per row; retain original outline and antialias.
    for y in range(top,bottom):
        row=[x for x in range(x0,x1) if a[x,y][3]>100 and 18<max(a[x,y][:3])<145 and max(a[x,y][:3])-min(a[x,y][:3])<26]
        if len(row)<4:continue
        L,R=min(row),max(row); width=R-L+1
        if width<4:continue
        for x in range(L,R+1):
            r,g,b,al=a[x,y];
            if al<=100 or max(r,g,b)-min(r,g,b)>=26 or max(r,g,b)<=18:continue
            # Neutral white logo is inside the dark vest region; remove it,
            # but do not touch skin or exterior antialiased pixels.
            if max(r,g,b)>=145 and not (face=='S' and .24<(x-L)/max(1,width-1)<.78 and y<top+(bottom-top)*.65):continue
            v=(r+g+b)/3; u=(x-L)/max(1,width-1); t=(y-top)/max(1,bottom-top)
            # White shirt sleeves on the sides; brown vest on the torso.
            sleeve=t<.69 and (u<.24 or u>.76) and width>8
            collar=face!='N' and t<.24 and abs(u-.5)<.12*(1-t/.24)
            hem=t>.91 and .19<u<.81
            if sleeve or collar or hem:
                z=max(70,min(231,137+1.28*v)); rgb=(z,min(238,z+2),min(230,z-5))
            else:
                v=min(v,70)
                rgb=(min(165,v*1.12+24),min(125,v*.86+12),min(96,v*.68+6))
            p[x,y]=tuple(round(q) for q in rgb)+(al,)
    return out

import base64,io,json,math
from PIL import ImageChops

def obj(text,anchor):
    i=text.index(anchor)+len(anchor)
    value,end=json.JSONDecoder().raw_decode(text[i:])
    return value,i,i+end

def decode(uri):
    return Image.open(io.BytesIO(base64.b64decode(uri.split(',')[-1]))).convert('RGBA')

def encode(im):
    b=io.BytesIO();im.save(b,'WEBP',lossless=True,method=3)
    return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()

def overlay_sheet(im,frames):
    # Pack only modified garment pixels. Avoid decoding full-size duplicate
    # 2048-pixel sheets on a mobile device.
    crops=[];seen=set()
    for name,f in frames.items():
        x,y,w,h=(f[k] for k in ('x','y','w','h'))
        key=f'{x},{y},{w},{h}'
        if key in seen:continue
        seen.add(key)
        if name.startswith('reaction') or f.get('source','').startswith('reaction'):continue
        face=next((z for z in 'SNEW' if '_'+z+'_' in name),name[0] if name[0] in 'SNEW' else 'S')
        tile=im.crop((x,y,x+w,y+h));updated=garment(tile,face)
        difference=ImageChops.difference(tile.convert('RGB'),updated.convert('RGB')).convert('L').point(lambda p:255 if p else 0)
        updated.putalpha(ImageChops.multiply(updated.getchannel('A'),difference))
        box=updated.getbbox()
        if box:crops.append((key,box,updated.crop(box)))
    placements=[];x=y=rowh=0;width=512
    for key,box,tile in crops:
        if x+tile.width>width:x=0;y+=rowh;rowh=0
        placements.append((key,box,tile,x,y));x+=tile.width+1;rowh=max(rowh,tile.height+1)
    height=max(1,y+rowh);out=Image.new('RGBA',(width,height));mapping={}
    for key,box,tile,x,y in placements:
        out.paste(tile,(x,y));mapping[key]=[x,y,tile.width,tile.height,box[0],box[1]]
    return {'uri':encode(out),'frames':mapping,'pixels':width*height}

def scholar_overlays(text):
    info,_,_=obj(text,'const ATLAS=')
    sheets,_,_=obj(text,'const ATLAS_IMAGES=')
    art={}
    for i,uri in enumerate(sheets):
        frames={k:f for k,f in info['frames'].items() if f['page']==i}
        art['base'+str(i)]=overlay_sheet(decode(uri),frames)
    for key,name in [('walk','TUT_MOTION062'),('run','TUT_RUN082'),('arm','TUT_ARM072')]:
        a,_,_=obj(text,'const '+name+'=')
        art[key]=overlay_sheet(decode(a['uri']),a['frames'])
    return art

def body_box(im):
    a=im.getchannel('A').point(lambda x:255 if x>=105 else 0)
    # Largest connected silhouette; discard floating sparks from cast assets.
    w,h=im.size; p=a.tobytes();seen=bytearray(w*h);best=[]
    for i,b in enumerate(p):
        if not b or seen[i]:continue
        seen[i]=1;stack=[i];component=[]
        while stack:
            q=stack.pop();component.append(q);x=q%w;y=q//w
            for xx,yy in ((x-1,y),(x+1,y),(x,y-1),(x,y+1),(x-1,y-1),(x+1,y-1),(x-1,y+1),(x+1,y+1)):
                if 0<=xx<w and 0<=yy<h:
                    z=yy*w+xx
                    if p[z] and not seen[z]:seen[z]=1;stack.append(z)
        if len(component)>len(best):best=component
    if len(best)<20:return None
    xs=[i%w for i in best];ys=[i//w for i in best]
    return min(xs),min(ys),max(xs)+1,max(ys)+1

def chip_calibrate(text):
    atlas,_,_=obj(text,'const ChipPreview90=(()=>{\n const A=')
    tbl={};tile=atlas['tile']; ax,ay=atlas['anchor']
    base=atlas['forms']['base'];bm=decode(base['image']);bb=[]
    for n in base['actions']['idle']['frames']:
        x=n%base['cols']*tile;y=n//base['cols']*tile
        b=body_box(bm.crop((x,y,x+tile,y+tile)))
        assert b
        bb.append(b)
    # Approved base peach is the common visual scale, not the idle height of
    # each alternate form. Preserve its original frames and render scale.
    common=median([b[3]-b[1] for b in bb])
    base_center=median([(b[0]+b[2])/2 for b in bb])-ax
    print('Chip shared body height',common,'base center offset',base_center)
    for name,form in atlas['forms'].items():
        if name=='base':continue
        im=decode(form['image']);clips=form['actions']
        frames=set(n for k in ('idle','walk','run','stop') for n in clips[k]['frames'])
        bounds={}
        for n in frames:
            x=n%form['cols']*tile;y=n//form['cols']*tile
            b=body_box(im.crop((x,y,x+tile,y+tile)))
            if b:bounds[n]=b
        idle_target=median([bounds[n][3]-bounds[n][1] for n in clips['idle']['frames'] if n in bounds]);target=common
        centers=median([(bounds[n][0]+bounds[n][2])/2 for n in clips['idle']['frames'] if n in bounds])
        tbl[name]={}
        for n,b in bounds.items():
            x0,y0,x1,y1=b;height=y1-y0
            ratio=max(.55,min(1.65,target/height))
            # Uniform scaling only. Foot anchor stays stable; preserve up to
            # four source pixels of authored bounce and horizontal travel.
            cx=(x0+x1)/2;dx=max(-10,min(10,cx-centers))
            tbl[name][n]=[round(ratio,4),round(cx-dx-base_center/ratio,3),round(y1,3),height]
        print(name,'shared target',target,'locomotion frames',len(bounds),'scale',min(v[0] for v in tbl[name].values()),max(v[0] for v in tbl[name].values()))
        assert len(bounds)==len(frames) and len(bounds)>=3
        final=[v[0]*v[3] for v in tbl[name].values()]
        assert max(abs(v-common) for v in final)<.1,(name,final)
        tbl[name]['formScale']=round(common/idle_target,4)
    return tbl
