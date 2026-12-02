"""Update the wardrobe and mobile controls in the Shadow Blade build."""
from pathlib import Path


def install(source: str) -> str:
    def swap(before, after):
        nonlocal source
        assert source.count(before) == 1, before[:150]
        source = source.replace(before, after)

    swap("<title>SHADOW BLADE 0.265.8 · Tuyệt kỹ Piccolo, Số 18 và Frieza</title>",
         "<title>SHADOW BLADE 0.265.9 · Cải trang và cần điều khiển</title>")
    style = Path(__file__).with_suffix(".css").read_text(encoding="utf-8")
    swap("</head>", "<style>\n" + style + "</style>\n</head>")
    swap("const palettes={home:", """for(const row of [
 {n:'Sứ Giả Hừng Đông',k:'gi',a:'#436c57',b:'#dfab48',d:'#fff08d',cut:'angle',motif:'d',cost:8,look:'courier'},
 {n:'Pháp Sư Nguyệt Thư',k:'cape',a:'#43486e',b:'#e3d6bf',d:'#b4eee1',cut:'long',motif:'oc',cost:10,look:'mage'},
 {n:'Kiếm Sĩ Hải Đăng',k:'jacket',a:'#1c5060',b:'#799b8e',d:'#ffc076',cut:'angle',motif:'d',cost:12,look:'duelist'},
 {n:'Trinh Sát Dạ Vũ',k:'tech',a:'#392c5b',b:'#554575',d:'#ff8cbd',cut:'round',motif:'dc',cost:12,look:'scout'}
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
  const sway=q.wind*3+q.wave;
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
    swap(" function releaseMove(){let m=movePress;movePress=null;", """ function releaseMove(){let m=movePress;movePress=null;
  if(stick){delete stick.dataset.active;thumb.style.transform='';}
""")
    start = source.index(" for(let [id,dir,label] of [['left30',-1,'Sang trái']")
    end = source.index(" settingsButton=document.createElement", start)
    source = source[:start] + """ for(const id of ['left30','right30']){$w(id).hidden=true;tray.append($w(id));}
 tray.append($w('jump30'));
 stick=document.createElement('div');stick.id='thumbstick276';stick.setAttribute('role','group');
 stick.setAttribute('aria-label','Cần điều khiển tròn. Kéo sang trái hoặc phải để di chuyển.');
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
  thumb.style.transform='translate('+x/scale+'px,'+y/scale+'px)';
 }
 stick.onpointerdown=e=>{
  const s=expedition30;if(mode!=='buttons'||!s||playerHP29<=1||e.button!==0||movePress)return;
  e.preventDefault();releaseAll(true);s.highTap267=null;stick.dataset.active='yes';
  movePress={id:e.pointerId,s,b:stick,dir:0};
  try{stick.setPointerCapture(e.pointerId)}catch{}
  steer(e);
 };
 stick.onpointermove=steer;
 stick.onpointerup=stick.onpointercancel=stick.onlostpointercapture=e=>{if(movePress?.id===e.pointerId)releaseMove();};
""" + source[end:]
    swap("Nút<small>Trái, phải · giữ Nhảy để bay</small>", "Cần tròn<small>Kéo để di chuyển · giữ Nhảy để bay</small>")
    swap("Bản đồ. Dùng các nút điều hướng để di chuyển.", "Bản đồ. Kéo cần tròn để di chuyển.")
    swap("['buttons','Nút điều khiển']", "['buttons','Cần điều khiển tròn']")
    swap("Giữ nút trái hoặc phải để đi, giữ Nhảy để bay, chạm quái để chọn mục tiêu.",
         "Kéo cần tròn để đi. Chạm Nhảy để bật lên, giữ để bay, chạm quái để chọn mục tiêu.")
    swap("Kỹ năng nhanh · chế độ nút", "Kỹ năng nhanh · cần tròn")
    return source
