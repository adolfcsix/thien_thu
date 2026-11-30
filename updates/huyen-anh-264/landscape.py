"""Landscape cover candidate: preserve the source portrait, edit title area only, use generated lateral texture."""
from pathlib import Path
import hashlib,json
import cv2
import numpy as np
from PIL import Image,ImageFilter
d=Path(__file__).resolve().parent
source=d/'kakumei-cover.webp'
assert hashlib.sha256(source.read_bytes()).hexdigest()=='6609ab1dd733897903b12a488d193d53efd706586a6d7b489627e3c641c8ef5a'
original=Image.open(source).convert('RGB')
assert original.size==(1026,1280)
rgb=np.asarray(original).copy()
mask=np.zeros(rgb.shape[:2],np.uint8)
# Only poster title and year; retain the creator's corner monogram and signature.
for poly in [
 [(475,1150),(563,1150),(565,1183),(475,1183)],
 [(350,1173),(414,1167),(470,1183),(510,1173),(565,1166),(628,1165),(666,1166),(673,1227),(649,1243),(586,1247),(506,1245),(450,1252),(403,1246),(354,1229)],
 [(410,1245),(615,1243),(615,1271),(410,1271)]
]:
    cv2.fillPoly(mask,[np.asarray(poly,dtype=np.int32)],255)
mask=cv2.dilate(mask,np.ones((5,5),np.uint8))
clean=cv2.inpaint(rgb,mask,7,cv2.INPAINT_TELEA)
assert np.array_equal(rgb[mask==0],clean[mask==0])
# 960×540 is Xi's fixed landscape image contract.
W,H=960,540
portrait=Image.fromarray(clean).resize((433,H),Image.Resampling.LANCZOS)
x0=(W-portrait.width)//2;x1=x0+portrait.width
extension=Image.open(d/'kakumei-extension-reference.jpg').convert('RGB').resize((W,H),Image.Resampling.LANCZOS)
# Use only the far lateral zones of the generated image, never its reimagined central characters.
# Match the dark red/blue edge colours with an original-derived edge texture.
sides=extension.copy()
for left,start,end in [(True,0,x0),(False,x1,W)]:
    width=end-start
    edge=portrait.crop((0,0,65,H) if left else (portrait.width-65,0,portrait.width,H))
    edge=edge.transpose(Image.Transpose.FLIP_LEFT_RIGHT).resize((width,H),Image.Resampling.BICUBIC)
    edge=edge.filter(ImageFilter.GaussianBlur(13))
    gen=extension.crop((0,0,width,H) if left else (W-width,0,W,H))
    ga=np.asarray(gen).astype(np.float32)
    ea=np.asarray(edge).astype(np.float32)
    # Fade the generated zone toward the original's edge near the seam.
    t=np.linspace(0,1,width,dtype=np.float32) if left else np.linspace(1,0,width,dtype=np.float32)
    mix=np.clip((t-.25)/.75,0,1)[None,:,None]
    blend=ga*(1-.72*mix)+ea*(.72*mix)
    # Smooth seam only on newly-created pixels; exact central portrait stays untouched.
    actual=np.asarray(portrait)[:,0 if left else -1,:].astype(np.float32)[:,None,:]
    q=np.clip((t-.93)/.07,0,1)[None,:,None]
    blend=blend*(1-q)+actual*q
    sides.paste(Image.fromarray(np.uint8(np.clip(blend,0,255))),(start,0))
sides.paste(portrait,(x0,0))
assert np.array_equal(np.asarray(sides)[:,x0:x1,:],np.asarray(portrait))
out=d/'kakumei-landscape.webp'
sides.save(out,'WEBP',quality=92,method=6)
assert Image.open(out).size==(960,540)
meta={'dimensions':[960,540],'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'webp_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'central_image':'Original poster, scaled proportionally. Only the decorative title and year are inpainted; corner creator marks retained.','extension':'AI-generated side textures blended with original edge colors; not an exact reconstruction of the unseen scene.','rights':'Original third-party artwork attribution and permission caveat retained.'}
(d/'kakumei-landscape.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS 960x540 dimensions; central pixels outside title mask preserved before resizing')
