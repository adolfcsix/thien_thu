"""Update the wardrobe and mobile controls in the Shadow Blade build."""
from pathlib import Path


def install(source: str) -> str:
    def swap(before, after):
        nonlocal source
        assert source.count(before) == 1, before[:150]
        source = source.replace(before, after)

    swap("<title>SHADOW BLADE 0.265.8 · Tuyệt kỹ Piccolo, Số 18 và Frieza</title>",
         "<title>SHADOW BLADE 0.265.10 · Bay bằng cần tròn và cải trang chibi</title>")
    style = Path(__file__).with_suffix(".css").read_text(encoding="utf-8")
    swap("</head>", "<style>\n" + style + "</style>\n</head>")
    swap("const palettes={home:", """for(const row of [
 {n:'Sứ Giả Hừng Đông',k:'gi',a:'#436c57',b:'#dfab48',d:'#fff08d',cut:'angle',motif:'d',cost:8,look:'courier'},
 {n:'Pháp Sư Nguyệt Thư',k:'cape',a:'#43486e',b:'#e3d6bf',d:'#b4eee1',cut:'long',motif:'oc',cost:10,look:'mage'},
 {n:'Kiếm Sĩ Hải Đăng',k:'jacket',a:'#1c5060',b:'#799b8e',d:'#ffc076',cut:'angle',motif:'d',cost:12,look:'duelist'},
 {n:'Trinh Sát Dạ Vũ',k:'tech',a:'#392c5b',b:'#554575',d:'#ff8cbd',cut:'round',motif:'dc',cost:12,look:'scout'},
 {n:'Ninja Lôi Diệp',k:'gi',a:'#273f37',b:'#d7b446',d:'#f4f087',cut:'angle',motif:'dc',cost:8,look:'shinobi'},
 {n:'Tinh Linh Bạc Sương',k:'cape',a:'#49436c',b:'#ede4f4',d:'#cdb8ff',cut:'long',motif:'oc',cost:10,look:'elf'},
 {n:'Kiếm Sĩ Hồng Triều',k:'tunic',a:'#543044',b:'#db7b60',d:'#ffdb9c',cut:'angle',motif:'dc',cost:12,look:'swordsman'}
])outfits.push({...row,i:outfits.length,group:'chibi'});
const palettes={home:""")
    swap("['legacy','Ngoại trang cũ'],['angel'", "['chibi','Cải trang chibi'],['legacy','Ngoại trang cũ'],['angel'")
    swap("detail:wear%4};", "detail:wear%4,look:a?.look};")
    swap("  head(c,q,p,r,f,method,t);\n  if(variant?.crest",
         """  head(c,q,p,r,f,method,t);
  if(p.look)drawDisguise(c,q,p);
  if(variant?.crest""")
    swap(" function staticPose(name,t,r){",
         """ function drawDisguise(c,q,p){
  const sway=Math.round((q.wind*3+q.wave)*2)/2;
  const {look,accent,trim}=p;
  c.save();c.translate(2,q.headDip||0);c.rotate(.035+clamp(-q.body.angle*.37,-.16,.10)-q.reach*.04);
  if(look==='courier'){
   shape(c,`M-14 -52 Q-24 -54 ${-30+sway} -48 L${-26+sway} -44 -12 -48Z`,trim,ink,1.05);
   shape(c,'M-14 -54 Q0 -55 13 -53 L10 -48 -9 -48Z',ramp(c,[-12,-54],[11,-48],accent),ink,1.05);
   shape(c,'M-15 -65 L-12 -72 -8 -70 -12 -63Z',trim,ink,1);
   oval(c,-11,-67,1.6,2.0,accent);
  }else if(look==='mage'){
   shape(c,'M-19 -68 Q-21 -81 -5 -87 Q8 -91 17 -77 L20 -66 14 -70 12 -76 2 -80 -7 -77 -13 -67Z',
     ramp(c,[-14,-86],[14,-67],trim,30,-42),ink,1.4);
   shape(c,'M-6 -81 L0 -87 5 -82 0 -78Z',accent,ink,.85);
   oval(c,-15,-55,2.3,4.1,accent,ink);
  }else if(look==='duelist'){
   shape(c,'M-17 -68 Q-12 -79 1 -81 Q14 -80 17 -72 L23 -70 13 -66 -1 -70Z',
     ramp(c,[-13,-77],[17,-65],p.coat,54,-22),ink,1.5);
   shape(c,'M7 -76 L15 -74 14 -71 6 -73Z',accent,ink,.75);
   shape(c,`M-15 -50 L${-28+sway} -46 ${-23+sway} -42 -12 -47 2 -47 4 -50Z`,trim,ink,1.05);
  }else if(look==='shinobi'){
   shape(c,`M-12 -68 L-23 -71 ${-32+sway} -64 ${-27+sway} -59 -14 -65Z`,trim,ink,1);
   shape(c,'M-17 -68 Q-8 -73 15 -69 L16 -63 Q3 -66 -16 -63Z',ramp(c,[-14,-71],[13,-63],trim),ink,1.3);
   shape(c,'M-6 -70 L6 -70 8 -65 -6 -64Z','#c3cfce',ink,.95);
   shape(c,'M1 -70 L-3 -66 1 -67 -1 -64 5 -68 1 -67Z',p.coat,null);
  }else if(look==='elf'){
   shape(c,`M-13 -70 Q-25 -67 ${-25+sway} -55 Q-23 -44 ${-28+sway} -39 L-18 -43 Q-12 -50 -10 -58Z`,
     ramp(c,[-25,-67],[-10,-42],trim,13,-44),ink,1.2);
   shape(c,`M14 -70 Q23 -65 ${24+sway} -51 L${21+sway} -43 Q14 -47 12 -60Z`,trim,ink,1.05);
   shape(c,'M-11 -60 L-26 -63 -19 -56 -12 -54Z M12 -61 L24 -64 19 -57 13 -54Z',p.skin,ink,1.05);
   oval(c,-18,-55,1.5,2.8,accent,ink);
   oval(c,18,-56,1.5,2.8,accent,ink);
  }else if(look==='swordsman'){
   shape(c,'M-17 -44 L-27 -19 -24 -13 -20 -18 -8 -41Z',ramp(c,[-26,-42],[-15,-11],p.coat,24,-44),ink,1.3);
   shape(c,'M-20 -45 L-10 -39 -8 -42 -18 -48Z',accent,ink,.95);
   shape(c,'M-17 -69 Q-3 -82 14 -72 L16 -67 6 -72 -4 -68 -9 -64Z',trim,ink,1.15);
   shape(c,`M-15 -49 Q-25 -47 ${-29+sway} -42 L${-25+sway} -39 -11 -45 11 -49Z`,accent,ink,.95);
  }else{
   shape(c,'M-18 -59 L-20 -73 -13 -81 -9 -69 13 -70 16 -79 20 -70 18 -61Z',
     ramp(c,[-17,-80],[16,-62],trim,34,-38),ink,1.35);
   shape(c,'M-17 -65 L-5 -66 0 -63 5 -66 18 -65 16 -61 4 -61 0 -59 -6 -62 -15 -61Z','#222035',ink,1.1);
   line(c,[[-14,-63],[-5,-64],[-1,-62]],accent,1.3);
   line(c,[[5,-63],[15,-64]],accent,1.3);
  }
  c.restore();
 }
 function staticPose(name,t,r){""")
    swap(" const secondary=new Map();let recentSecondary=null;", " let stick,thumb;\n const secondary=new Map();let recentSecondary=null;")
    swap(" function releaseMove(){let m=movePress;movePress=null;", """ function dropStickFlight(p){
  if(p.fly&&p.s.fly83===p.fly){p.s.fly83=null;p.s.vy=0;}
  p.fly=null;
 }
 function updateStick(p){
  if(p.fly&&p.s.fly83!==p.fly)p.fly=null;
  if(p.riseAt!==null&&performance.now()-p.riseAt>=265){
   p.riseAt=null;
   if(!p.fly&&Field83.fly(p.s,Expedition.layout(p.s.m).top||65,true))p.fly=p.s.fly83;
  }
  if(p.fly)p.fly.y=p.up?(Expedition.layout(p.s.m).top||65):p.s.y;
 }
 function releaseMove(){let m=movePress;movePress=null;
  if(m)dropStickFlight(m);
  if(stick){delete stick.dataset.active;thumb.style.transform='';}
""")
    start = source.index(" for(let [id,dir,label] of [['left30',-1,'Sang trái']")
    end = source.index(" settingsButton=document.createElement", start)
    source = source[:start] + """ for(const id of ['left30','right30']){$w(id).hidden=true;tray.append($w(id));}
 $w('jump30').hidden=true;tray.append($w('jump30'));
 stick=document.createElement('div');stick.id='thumbstick276';stick.setAttribute('role','group');
 stick.setAttribute('aria-label','Cần điều khiển tròn. Kéo lên để nhảy, giữ để bay, kéo xuống hoặc thả để rơi.');
 stick.innerHTML='<span class="stickTrack276" aria-hidden="true"></span><span class="stickThumb276" aria-hidden="true"></span>';
 thumb=stick.lastElementChild;tray.prepend(stick);
 function steer(e){
  const p=movePress;if(!p||e.pointerId!==p.id)return;
  if(p.s!==expedition30){releaseMove();return;}
  e.preventDefault();
  const r=stick.getBoundingClientRect(), radius=Math.max(12,r.width*.31);
  const x=e.clientX-r.left-r.width*.5,y=e.clientY-r.top-r.height*.5;
  const scale=Math.max(1,Math.hypot(x,y)/radius);
  const axis=clamp(x/radius,-1,1);
  p.dir=Math.abs(axis)<=.15?0:Math.sign(axis)*(Math.abs(axis)-.15)/.85;
  p.s.axis=p.dir;p.s.target=null;p.s.touch61??={speed:0};
  const up=y/radius<-.42;
  if(up&&!p.up&&!p.fly){Expedition.jump(p.s);p.riseAt=performance.now();}
  if(!up)p.riseAt=null;
  if(y/radius>.43)dropStickFlight(p);
  p.up=up;
  thumb.style.transform='translate('+x/scale+'px,'+y/scale+'px)';
 }
 stick.onpointerdown=e=>{
  const s=expedition30;if(mode!=='buttons'||!s||playerHP29<=1||e.button!==0||movePress)return;
  e.preventDefault();releaseAll(true);s.highTap267=null;stick.dataset.active='yes';
  movePress={id:e.pointerId,s,b:stick,dir:0,up:false,riseAt:null,fly:null};
  try{stick.setPointerCapture(e.pointerId)}catch{}
  steer(e);
 };
 stick.onpointermove=steer;
 stick.onpointerup=stick.onpointercancel=stick.onlostpointercapture=e=>{if(movePress?.id===e.pointerId)releaseMove();};
""" + source[end:]
    swap("Nút<small>Trái, phải · giữ Nhảy để bay</small>", "Cần tròn<small>Kéo lên để nhảy · giữ lên để bay · thả để rơi</small>")
    swap("Bản đồ. Dùng các nút điều hướng để di chuyển.", "Bản đồ. Kéo cần tròn để di chuyển.")
    swap("['buttons','Nút điều khiển']", "['buttons','Cần điều khiển tròn']")
    swap("Giữ nút trái hoặc phải để đi, giữ Nhảy để bay, chạm quái để chọn mục tiêu.",
         "Kéo cần lên để nhảy; giữ lên để bay. Nghiêng để lái, thả cần hoặc kéo xuống để rơi.")
    swap("else if(!s.hunt49?.action&&!s.pending83&&!s.target&&!s.axis){s.axis=movePress.dir;s.touch61??={speed:0}}",
         "else {updateStick(movePress);if(!s.hunt49?.action&&!s.pending83&&!s.target&&!s.axis){s.axis=movePress.dir;s.touch61??={speed:0}}}")
    swap("Kỹ năng nhanh · chế độ nút", "Kỹ năng nhanh · cần tròn")
    return source
