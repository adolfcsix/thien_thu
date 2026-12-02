// Original articulated character, with shoulder and forearm proportions studied from a gorilla.
const GreatApeArt = (() => {
  const ink='#201716';
  const paths=new Map();
  function shape(c,d,fill,width=1.7){
    if(!paths.has(d))paths.set(d,new Path2D(d));
    const p=paths.get(d);
    c.fillStyle=fill;c.fill(p);
    if(width){c.strokeStyle=ink;c.lineWidth=width;c.stroke(p);}
  }
  function shade(c,x,y,X,Y,a,b,d){
    const g=c.createLinearGradient(x,y,X,Y);
    g.addColorStop(0,a);g.addColorStop(.56,b);g.addColorStop(1,d);return g;
  }
  function oval(c,x,y,rx,ry,fill,width=1.5){
    c.beginPath();c.ellipse(x,y,rx,ry,0,0,Math.PI*2);c.fillStyle=fill;c.fill();
    if(width){c.lineWidth=width;c.strokeStyle=ink;c.stroke();}
  }
  function limb(c,root,joint,end,upper,lower,near,foot=false){
    const rim=near?'#85482c':'#653b2b',skin=near?'#be8358':'#976344';
    for(const [a,b,w] of [[root,joint,upper],[joint,end,lower]]){
      c.beginPath();c.moveTo(...a);c.lineTo(...b);c.lineWidth=w+2.5;c.strokeStyle=ink;c.stroke();
      c.lineWidth=w;c.strokeStyle=shade(c,a[0]-w/2,a[1],b[0]+w/2,b[1],rim,'#573421','#352621');c.stroke();
      c.beginPath();c.moveTo(a[0]+1,a[1]-2);c.quadraticCurveTo((a[0]+b[0])/2,(a[1]+b[1])/2-2,b[0]+1,b[1]-2);
      c.lineWidth=1.35;c.strokeStyle='#c080506b';c.stroke();
    }
    oval(c,end[0]+(foot?2:1),end[1]-(foot?1:0),foot?9:6.6,foot?4.8:6.7,skin);
    for(let i=0;i<3;i++)oval(c,end[0]+(foot?5:3)+i*1.7,end[1]+(foot?-1:(i-1)*2.4),1.2,1.35,'#ddaa78',0);
  }
  function draw(c,q){
    const {x,y,angle,scaleX,scaleY}=q.body;
    c.save();c.translate(x,y-31);c.rotate(angle);c.scale(scaleX,scaleY);c.translate(0,31);
    c.lineJoin='round';c.lineCap='round';
    const sw=q.wind*9+q.wave*2;
    c.beginPath();c.moveTo(-11,-22);c.bezierCurveTo(-36,-15,-58+sw,-35,-51+sw,-49);
    c.bezierCurveTo(-49+sw,-56,-44+sw,-61,-39+sw,-62);c.lineWidth=10;c.strokeStyle=ink;c.stroke();
    c.lineWidth=7;c.strokeStyle='#78452e';c.stroke();
    c.beginPath();c.moveTo(-18,-23);c.bezierCurveTo(-40,-23,-54+sw,-34,-49+sw,-49);
    c.lineWidth=2;c.strokeStyle='#b77b4d';c.stroke();
    for(const i of [0,1]){
      const side=i?1:-1,[k,foot]=q.legs[i];
      limb(c,[side*11,-25],[k[0]*1.2,k[1]-2],[foot[0]*1.2,foot[1]-1],15,13,!!i,true);
    }
    const [elbow,hand]=q.arms[0];
    limb(c,[-21,-48],[elbow[0]*1.26-2,elbow[1]-4],[hand[0]*1.15-3,hand[1]-3],19,17,false);
    shape(c,'M-26 -54 Q-18 -68 -1 -68 Q17 -66 26 -53 L22 -43 17 -32 12 -26 11 -20 -11 -19 -18 -24 -21 -34 -27 -45Z',
      shade(c,-24,-66,24,-27,'#b5794d','#75482f','#3e2a22'));
    shape(c,'M-23 -46 Q-11 -60 2 -55 Q15 -57 21 -47 L17 -37 11 -30 7 -24 -6 -23 -12 -30 -17 -36Z',
      shade(c,-17,-55,18,-25,'#d69b60','#a36d46','#70452f'),1);
    shape(c,'M-19 -46 Q-8 -51 0 -48 Q10 -52 18 -47 M-13 -39 Q-4 -42 -1 -38 M2 -38 Q10 -42 15 -39',
      '#9c633e',.85);
    shape(c,'M-15 -25 Q-2 -19 13 -26 L12 -18 3 -13 -10 -16Z','#374350',1.3);
    const [frontElbow,frontHand]=q.arms[1];
    limb(c,[21,-48],[frontElbow[0]*1.23,frontElbow[1]-4],[frontHand[0]*1.17,frontHand[1]-3],20,18,true);
    c.save();c.translate(5,-61+(q.headDip||0)*.42);c.rotate(-angle*.4);
    oval(c,-15,0,5,7,'#8b5334');oval(c,17,-1,4,6,'#9c623d');
    shape(c,'M-20 1 L-18 -11 -15 -9 -13 -17 -8 -14 -1 -20 3 -16 9 -19 10 -14 17 -12 18 -6 22 -1 19 9 12 15 -5 16 -16 10Z',
      shade(c,-13,-19,21,15,'#ad7245','#67412d','#34231f'));
    shape(c,'M-13 -4 L-5 -9 3 -5 8 -8 17 -5 18 4 14 9 14 13 5 16 -5 14 -11 8Z',
      shade(c,-10,-8,15,15,'#cb9968','#aa744e','#703f31'),1.25);
    shape(c,'M-14 -6 L-5 -8 4 -4 13 -8 18 -6 16 -1 7 1 3 -1 -4 1 -11 -1Z','#422520',1.05);
    shape(c,'M-10 -3 L0 0 -5 2Z M7 0 L17 -3 14 2Z','#ff7060',0);
    shape(c,'M-2 4 L6 2 12 4 9 8 2 9Z','#51332a',1.05);
    if(q.reach>.48){
      shape(c,'M-2 9 Q8 7 16 8 L14 16 7 19 0 15Z','#2b1618');
      shape(c,'M0 9 L3 14 5 9 M10 8 L13 12 15 8','#fff0c8',.65);
    }else shape(c,'M0 11 Q7 8 14 10','#7c4e37',.95);
    c.restore();c.restore();
  }
  return {draw};
})();
