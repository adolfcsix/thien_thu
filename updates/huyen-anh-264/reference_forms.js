const ReferenceForms=(()=>{
 const dimensions={44:[1.02,1],45:[1.04,1.03],48:[.93,.95],49:[1.14,1.12],50:[1.09,1.04],52:[1.16,1.03]};
 const palettes={
  44:{skin:[129,190,79],cloth:[101,54,134],wrap:[191,211,231]},
  45:{skin:[117,182,84],cloth:[52,42,101],wrap:[239,230,207]},
  46:{vest:[42,145,188]},47:{vest:[116,84,175]},
  48:{skin:[192,92,123],gem:[112,38,87]},
  49:{skin:[176,78,107],gem:[137,58,130]},
  50:{skin:[225,210,225],gem:[164,62,143]},
  51:{skin:[228,238,234],gem:[128,66,171]},
  52:{skin:[226,234,232],gem:[108,48,151]}
 };
 function size(form){
  const [width,height]=dimensions[form]||[1,1];
  return [(form===18?127:114)*width,94*height];
 }
 function tint(data,race,form){
  const palette=palettes[form];
  for(let i=0;i<data.length;i+=4){
   if(!data[i+3])continue;
   const red=data[i],g=data[i+1],b=data[i+2],light=.28*red+.54*g+.18*b;
   if(light<33)continue;
   const violet=b>g*1.27&&red>g*1.1;
   let tone,base,amount;
   if(race===2){
    if(g>red*1.12&&g>b*1.28){tone=palette.skin;base=151;amount=.40;}
    if(violet){tone=palette.cloth;base=92;amount=.58;}
    if(light>130&&Math.max(red,g,b)-Math.min(red,g,b)<42){tone=palette.wrap;base=206;amount=.33;}
   }else if(race===4){
    if(b>red*1.31&&b>g*1.10){tone=palette.vest;base=104;amount=.53;}
   }else if(violet){
    tone=palette.gem;base=93;amount=.59;
   }else if(light>83&&Math.max(red,g,b)-Math.min(red,g,b)<70){
    tone=palette.skin;base=201;amount=form<50?.68:.24;
   }
   if(!tone)continue;
   for(let c=0;c<3;c++)data[i+c]=(1-amount)*data[i+c]+amount*Math.min(255,Math.max(0,tone[c]+light-base));
  }
 }
 function horn(c,x,y,side,long){
  c.save();c.translate(x,y);c.scale(side,1);
  c.fillStyle='#242034';c.strokeStyle='#161320';c.lineWidth=1.6;c.lineJoin='round';
  c.beginPath();c.moveTo(0,4);c.quadraticCurveTo(long?16:8,-1,long?18:12,long?-23:-11);
  c.quadraticCurveTo(long?22:13,long?-11:-3,long?15:10,3);
  c.quadraticCurveTo(9,10,0,7);c.closePath();c.fill();c.stroke();
  c.strokeStyle='#73687a';c.beginPath();c.moveTo(5,5);c.quadraticCurveTo(13,1,long?18:11,long?-16:-5);c.stroke();
  c.restore();
 }
 function armor(c,x,y,width,deep){
  const h=deep?11:8;
  c.save();c.translate(x,y);
  c.strokeStyle='#402838';c.fillStyle='#eedbad';c.lineWidth=1.4;c.lineJoin='round';
  c.beginPath();c.moveTo(-width,2);c.quadraticCurveTo(-width+6,-h,0,-4);
  c.quadraticCurveTo(width-5,-h,width,2);c.lineTo(width-6,h);
  c.lineTo(5,4);c.lineTo(0,1);c.lineTo(-5,4);c.lineTo(-width+6,h);c.closePath();c.fill();c.stroke();
  c.strokeStyle='#aa7d52';c.beginPath();c.moveTo(-width+6,4);c.lineTo(-8,1);c.moveTo(width-6,4);c.lineTo(8,1);c.stroke();
  c.restore();
 }
 function thirdCrown(c,x,y){
  c.save();c.translate(x,y);c.strokeStyle='#35213e';c.lineWidth=1.6;
  const shade=c.createLinearGradient(0,-38,0,-14);
  shade.addColorStop(0,'#bc83bf');shade.addColorStop(.50,'#8e4c91');shade.addColorStop(1,'#512d6b');c.fillStyle=shade;
  c.beginPath();c.moveTo(-14,-17);c.bezierCurveTo(-25,-21,-39,-23,-43,-34);
  c.quadraticCurveTo(-27,-29,-11,-38);c.bezierCurveTo(3,-43,15,-35,17,-20);
  c.quadraticCurveTo(5,-14,-14,-17);c.closePath();c.fill();c.stroke();
  c.strokeStyle='#dbadd8';c.beginPath();c.moveTo(-24,-29);c.quadraticCurveTo(-1,-39,9,-29);c.stroke();c.restore();
 }
 function details(c,form,frame,w,h,sx,sy,anchors){
  if(form<48||form>50)return;
  const [fx,fy,tx,ty]=anchors[frame];
  c.save();c.beginPath();c.rect(sx,sy,w,h);c.clip();c.translate(sx,sy);
  if(form===50)thirdCrown(c,fx,fy);
  else{
   const long=form===49;
   horn(c,fx-17,fy-15,-1,long);horn(c,fx+12,fy-19,1,long);
   armor(c,tx,ty-9,long?23:19,long);
  }
  c.restore();
 }
 return {size,tint,details};
})();
