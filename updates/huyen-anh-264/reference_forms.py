"""Keep roster forms on the reference-based pose atlases."""
from pathlib import Path


def install(source):
    def swap(old, new):
        nonlocal source
        assert source.count(old) == 1, old
        source = source.replace(old, new, 1)

    art = Path(__file__).with_name('reference_forms.js').read_text(encoding='utf-8')
    swap('const AttachedAvatars=(()=>{', art + '\nconst AttachedAvatars=(()=>{')
    swap('0.265.11 · Chiến đấu và Đại Viên', '0.265.12 · Hình thái theo mẫu')
    swap('   if(r===3&&(f===42||f===43))paintFrieza(data,w,frame,f);',
         '''   const rosterForm=RosterForms.profiles[f]?.race===r;
   if(rosterForm)ReferenceForms.tint(data,r,f);
   else if(r===3&&(f===42||f===43))paintFrieza(data,w,frame,f);''')
    swap('   if(mark)drawFormMark(ctx,mark,frame,left,top,right,bottom,sx,sy,markPoint);',
         '''   if(rosterForm)ReferenceForms.details(ctx,f,frame,w,h,sx,sy,friezaAnchors);
   if(mark)drawFormMark(ctx,mark,frame,left,top,right,bottom,sx,sy,markPoint);''')
    swap('''  const variant=!method&&ArsenalSprite.forms[f]?.race===r?formArt.get(f):null;
  const src=variant||(r===1&&alternate.get(method))||atlas[r];
  if(!src||![12,13,14].includes(frame))return null;''',
         '''  if(![12,13,14].includes(frame))return null;
  const src=imageFor(r,f,method);
  if(!src)return null;''')
    swap('  const point=n?[right/w*114-57,sum/n/h*94-90]:null;',
         '''  const [width,height]=ReferenceForms.size(f);
  const point=n?[right/w*width-width/2,sum/n/h*height+4-height]:null;''')
    swap('  if(points.has(frame))return points.get(frame);',
         '''  const key=[frame,...ReferenceForms.size(f)].join('/');
  if(points.has(key))return points.get(key);''')
    swap('  points.set(frame,point);', '  points.set(key,point);')
    swap('  const sx=f===18?127:114,sy=94;', '  const [sx,sy]=ReferenceForms.size(f);')
    return source
