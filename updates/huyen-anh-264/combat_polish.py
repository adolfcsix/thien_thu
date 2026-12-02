"""Install field combat contact and animation fixes in the published game source."""
from pathlib import Path


def install(source: str) -> str:
    def swap(before: str, after: str) -> None:
        nonlocal source
        assert source.count(before) == 1, before[:160]
        source = source.replace(before, after)

    source = source.replace("0.265.10 · Bay bằng cần tròn và cải trang chibi", "0.265.11 · Chiến đấu và Đại Viên", 1)
    source = source.replace("Quả cầu kênh khí", "Quả Cầu Khinh Khí")
    art = Path(__file__).with_name("great_ape.js").read_text(encoding="utf-8")
    swap("const HeroArt275=(()=>{", art + "\nconst HeroArt275=(()=>{")
    swap("  const p=palette(r,f,wear,gear,method);", """  const standard=palette(r,f,wear,gear,method);
  const p=r===0&&wear===0&&!method&&q.proceduralCast
   ?{...standard,spiritLook:true,coat:'#bc592a',trim:'#623548',accent:'#f2bf77',pants:'#e0d8c6',boot:'#5b4438'}
   :standard;""")
    swap("shape(c,hairSilhouette[kind],ramp(c,", """shape(c,p.spiritLook
    ?'M-16 -64 L-16 -72 -21 -75 -14 -76 -17 -82 -7 -79 -9 -86 1 -82 6 -88 9 -81 19 -81 17 -76 22 -72 17 -69 14 -63 9 -68 5 -72 2 -68 -2 -72 -8 -65Z'
    :hairSilhouette[kind],ramp(c,""")
    swap("  if(AttachedAvatars.supports(r,f,wear)&&AttachedAvatars.draw(c,r,q,f,method))return;",
         """  if(r===1&&f===0){GreatApeArt.draw(c,q);return;}
  if(!q.proceduralCast&&AttachedAvatars.supports(r,f,wear)&&AttachedAvatars.draw(c,r,q,f,method))return;""")
    swap("const imported=method||RosterForms.profiles[form]||AttachedAvatars.supports(race,form,wear29)?null:",
         "const imported=method||(race===1&&form===0)||s.hunt49?.action?.f?.spirit98||RosterForms.profiles[form]||AttachedAvatars.supports(race,form,wear29)?null:")
    swap("c.scale(s.dir,1);let giant=WildSkill50.form(s)===18?1.38:1;",
         "c.scale(s.hunt49?.action?.dir||s.dir,1);let activeForm=WildSkill50.form(s),giant=activeForm===18?1.38:race===1&&activeForm===0?1.46:1;")
    swap("  if(!fused&&!AttachedAvatars.supports(race,f,wear29)&&Original208.hero",
         "  if(!fused&&!(race===1&&f===0)&&!a?.f?.spirit98&&!RosterForms.profiles[f]&&!AttachedAvatars.supports(race,f,wear29)&&Original208.hero")
    swap("  if(AttachedAvatars.supports(race,f,wear29)){\n   const point=AttachedAvatars.hand",
         "  if(!q.proceduralCast&&AttachedAvatars.supports(race,f,wear29)){\n   const point=AttachedAvatars.hand")
    swap("return [s.x+point[0]*scale*(s.dir||1),s.y+point[1]*scale];",
         "return [s.x+point[0]*scale*(a?.dir||s.dir||1),s.y+point[1]*scale];")
    swap("  const xy=q.handMode==='both'?mixPoint(front,rear,.36):front;\n  const g=.72*(WildSkill50.form(s)===18?1.38:1), [x,y]=project(q.body,...xy);\n  return [s.x+x*g*(s.dir||1),s.y+y*g];",
         """  const ape=race===1&&f===0;
  const xy=ape?[front[0]*1.17,front[1]-3]:q.handMode==='both'?mixPoint(front,rear,.36):front;
  const g=.72*(f===18?1.38:ape?1.46:1),[x,y]=project(q.body,...xy);
  return [s.x+x*g*(a?.dir||s.dir||1),s.y+y*g];""")
    swap("let original=Original208.visualHand213(s,a);if(original)return original;const hand275=HeroArt275.worldHand(s,a);if(hand275)return hand275;",
         "const hand275=HeroArt275.worldHand(s,a);if(hand275)return hand275;let original=Original208.visualHand213(s,a);if(original)return original;")
    swap("Original208.visualHand213(s,a)??Visual148.hand(s,a)??SignatureVFX.hand(a.f.id,false,s.x,s.y,.9,dir)",
         "Animation187.hand(s,a)??SignatureVFX.hand(a.f.id,false,s.x,s.y,.9,dir)")
    swap("let [x,y]=Visual148.hand(s,a)??SignatureVFX.hand(f.id,false,s.x,s.y,.9,a.dir)",
         "let [x,y]=Animation187.hand(s,a)??SignatureVFX.hand(f.id,false,s.x,s.y,.9,a.dir)")
    swap("  return q;\n }\n function advance(s,dt,dx){",
         """  if(a.f?.spirit98){
   q.proceduralCast=true;
   const lift=smooth(age/Math.max(.1,a.f.lift)), throwPose=smooth((age-a.f.wind+.11)/.18);
   const finish=smooth((age-(a.impact-a.start))/.45);
   const raise=lift*(1-finish);
   q.handMode='both';
   for(const [i,side] of [-1,1].entries()){
    const upper=[[side*18,-59],[side*15,-80]];
    const forward=[[14+side*3,-50],[35+side*4,-49+arc*7]];
    q.arms[i]=q.arms[i].map((point,j)=>mixPoint(point,mixPoint(upper[j],forward[j],throwPose),raise));
   }
  }
  return q;
 }
 function advance(s,dt,dx){""")
    # Keep named attack palettes. The fallback is for skills missing their own projectile profile.
    swap(" const academy={kienzan:'disc'", """ const ranged={beam:'beam',spiral:'spiral',rail:'rail',needle:'needle',
  pulse:'beam',orb:'orb',orbshot:'orb',darkorb:'dark'};
 const academy={kienzan:'disc'""")
    swap("let f=a.f;if(!f||f.hits!==1||f.spirit98)return null;let p=Anime142.P[f.id];",
         "let f=a.f;if(!f||f.spirit98||Volley158.is(a))return null;let p=Anime142.P[f.id];")
    swap("if(!p||!['beam','orb','spiral','needle','rail','hakai','spirit'].includes(p[4]))return null;",
         """if(!p||!['beam','orb','spiral','needle','rail','hakai','spirit'].includes(p[4])){
  const kind=ranged[f.kind];
  if(!kind)return null;
  const col=f.fusionAccent||Anime142.P[f.id]?.[1]||colors[f.r]||'#72cfe8';
  return {kind,col,dark:kind==='dark'?'#351e4c':'#29465e',core:'#fff4dd',r:kind==='needle'?5:kind==='orb'||kind==='dark'?13:10};
 }""")
    swap("if(along<=0||along>q.length+12)continue;", "if(along<-(m.boss53?22:13)||along>q.length+12)continue;")
    # Untargeted contact skills use the original attack direction and actual range.
    swap("const Free170={", """function freeContact(s,h,a,range){
 if(a.fromX<=210||s.x<=210)return -1;
 let nearest=Infinity,index=-1;
 for(const [i,m] of h.mobs.entries()){
  const dx=(m.x-s.x)*a.dir,dy=Math.abs(m.y-s.y);
  if(!m.hp||m.x<=210||dx< -10||dx>range||dy>50||!Environment97.revealed(s,m))continue;
  const d=Math.hypot(dx,dy);
  if(d<nearest){nearest=d;index=i;}
 }
 return index;
}
const Free170={""")
    swap("if(f.erasure){FormTechniques.erase(s,h,a,hit,loot);$w('status').textContent=msg+' · hoàn tất';return}if(a.free170){Free170.miss(f);return}",
         """if(f.erasure){FormTechniques.erase(s,h,a,hit,loot);$w('status').textContent=msg+' · hoàn tất';return}
 if(a.free170){
  if(!a.ray171&&!f.spirit98){
   const index=freeContact(s,h,a,f.range);
   if(index>=0){a.id=index;m=h.mobs[index];a.toX=m.x;a.toY=m.y;valid=true;}
  }
  if(!valid){$w('status').textContent=msg+' · hụt mục tiêu';return;}
 }""")
    swap("targets=f.radius?h.mobs.filter(x=>x.hp>0&&Math.abs(x.x-center)<=f.radius&&Math.abs(s.y-x.y)<=50):[m];",
         """centerY=kind==='blast'||f.id==='sun'?s.y:m.y,
 targets=f.radius?h.mobs.filter(x=>x.hp>0&&x.x>210&&Math.abs(x.x-center)<=f.radius&&Math.abs(centerY-x.y)<=50&&Environment97.revealed(s,x)):[m];""")
    swap("let m=h.mobs[a.id];if(s.x>210&&!a.free170&&m?.hp>0&&",
         """let m=h.mobs[a.id];
 if(a.kind==='melee'&&a.free170){
  const index=freeContact(s,h,a,64);
  if(index>=0){m=h.mobs[index];a.free170=false;}
 }
 if(s.x>210&&!a.free170&&m?.hp>0&&""")
    swap("free170:free,aim177:free?(s.aim177||0):0,toX:aim.x", "free170:free,fromX:s.x,aim177:free?(s.aim177||0):0,toX:aim.x")
    # Match launch coordinates and visible animation stages, including interruption.
    swap("WildSkill50.state(h).ready[a.f.id]=h.time+4;", "WildSkill50.state(h).ready[a.f.readyKey]=h.time+4;")
    swap("a.toX=m.x;a.toY=m.y}a.launched99=true;",
         "a.toX=m.x;a.toY=m.y}a.launched99=true;$w('status').textContent='Quả Cầu Khinh Khí · phóng cầu';")
    swap("$w('status').textContent=(f.name||names[race][i])+' · chuẩn bị';return true}",
         "$w('status').textContent=(f.name||names[race][i])+(f.spirit98?' · nâng tay tụ khí':' · chuẩn bị');return true}")
    return source
