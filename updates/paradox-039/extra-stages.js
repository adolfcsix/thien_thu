/* Additional final sectors, preserving each original gate solution. */
const extra40={armed:false,seq:0,held:-1,mistakes:0,clock:0,deadline:0,grace:0,branch:0,hold:0};
const extraLayouts40={
 0:{order:[0,1],nodes:[{x:775,y:260,k:'MỞ'},{x:885,y:520,k:'NHỚ'}],clue:'Đồng hồ đã mở đường. Chạm dấu Mở ở phía bắc, rồi dấu Nhớ ở phía nam.'},
 1:{order:[0,2],alternate:[1,2],nodes:[{x:770,y:225,k:'B'},{x:770,y:535,k:'C'},{x:915,y:500,k:'A'}],clue:'Hai lời hứa: chọn B hoặc C, rồi xác nhận A. Chỉ cần một lối.'},
 2:{order:[0,1,2],nodes:[{x:790,y:525,k:'I'},{x:885,y:230,k:'II'},{x:925,y:520,k:'III'}],clue:'Hành trình ký ức nối tiếp: bắt đầu gần cổng thứ hai, qua dấu phía bắc rồi đến dấu phía nam.'},
 3:{order:[0,1],holdTicks:42,nodes:[{x:775,y:225,k:'TÍCH'},{x:915,y:535,k:'XẢ'}],clue:'Đứng yên trên mỗi dấu để tích và xả nhịp đồng hồ; không cần vội.'},
 4:{order:[1,0,2],nodes:[{x:880,y:225,k:'B'},{x:880,y:545,k:'A'},{x:925,y:350,k:'C'},{x:925,y:175,k:'D'}],clue:'Cả ba ký ức cần được xác nhận A → B → C; D vẫn là phiến nghịch.'},
 5:{order:[1,0,2],nodes:[{x:850,y:225,k:'I'},{x:900,y:535,k:'II'},{x:850,y:490,k:'III'}],clue:'Khóa ký ức theo II → I → III.'},
 6:{order:[2,1,0],nodes:[{x:850,y:225,k:'NHẬT'},{x:900,y:535,k:'SAO'},{x:760,y:490,k:'NGUYỆT'}],clue:'Khóa Nguyệt → Sao → Nhật.'},
 7:{order:[0,1],nodes:[{x:830,y:220,k:'RỄ'},{x:920,y:535,k:'LÁ'}],hazards:[{x:810,y:337,w:132,h:32,period:150,on:52,offset:0},{x:810,y:432,w:132,h:32,period:186,on:57,offset:78}],clue:'Chạm Rễ rồi Lá. Bẫy báo vàng trước khi bật đỏ; đi vòng hoặc chờ.'},
 8:{order:[0,1],nodes:[{x:775,y:210,k:'BĂNG'},{x:910,y:535,k:'TAN'}],window:180,clue:'Chạm Băng rồi đến Tan trong 3 giây. Thất bại chỉ đặt lại chặng cuối.'},
 9:{order:[2,0,1],nodes:[{x:850,y:215,k:'II'},{x:915,y:535,k:'I'},{x:850,y:480,k:'III'},{x:930,y:245,k:'GIẢ'}],hazards:[{x:830,y:337,w:115,h:34,period:150,on:50,offset:35}],clue:'Đảo chiều: III → II → I. Bỏ qua dấu Giả; gai đỏ gây hồi sinh.'},
 10:{order:[0,1],nodes:[{x:850,y:225,k:'SÁNG'},{x:910,y:535,k:'ẢNH'}],maze:true,clue:'Ánh sáng mở đường thứ nhất. Chạm Sáng để đổi hành lang rồi tìm Ảnh.'},
 11:{order:[1,0,2],nodes:[{x:850,y:220,k:'LAM'},{x:915,y:535,k:'VÀNG'},{x:910,y:270,k:'TÍM'}],hazards:[{x:820,y:336,w:125,h:34,period:168,on:52,offset:54}],clue:'Tinh thạch đã về bệ. Khóa Vàng → Lam → Tím; tránh đường nứt.'},
 12:{order:[0,1,2],nodes:[{x:850,y:225,k:'ĐÁ'},{x:915,y:535,k:'SÁNG'},{x:850,y:490,k:'NHỚ'}],maze:true,clue:'Đá → Sáng → Nhớ. Vách đổi vị trí khi mỗi ký ức được xác nhận.'},
 13:{order:[0,1],nodes:[{x:850,y:225,k:'BÌNH'},{x:915,y:535,k:'MINH'}],hazards:[{x:825,y:340,w:120,h:28,period:180,on:45,offset:72}],window:300,clue:'Hai lối giải đều hợp lệ. Chạm Bình rồi Minh trong 5 giây, tránh gai.'},
 14:{order:[1,0],nodes:[{x:850,y:225,k:'A'},{x:915,y:535,k:'B'},{x:920,y:250,k:'GIẢ'}],maze:true,clue:'Quy luật loại trừ vẫn còn: B trước A; không chạm dấu Giả.'},
 15:{order:[0,1,2],nodes:[{x:850,y:225,k:'GIỮ'},{x:915,y:535,k:'BUÔNG'},{x:850,y:490,k:'NHỚ'}],release:true,clue:'Giữ dấu đầu, rời hẳn rồi chạm Buông và Nhớ. Đừng chạm lại dấu trước.'},
 16:{order:[0,1,2],nodes:[{x:850,y:225,k:'NHẬT'},{x:915,y:535,k:'NGUYỆT'},{x:850,y:490,k:'HỢP'}],maze:true,hazards:[{x:825,y:440,w:110,h:28,period:198,on:55,offset:70}],clue:'Nhật → Nguyệt → Hợp. Hành lang thay đổi và gai xuất hiện theo nhịp.'}

};
function resetExtra40(){Object.assign(extra40,{armed:false,seq:0,held:-1,mistakes:0,clock:0,deadline:0,grace:0,branch:0,hold:0})}
function extraTrap40(h){const t=(extra40.clock+h.offset)%h.period;return t<h.on?2:t>=h.period-24?1:0}
function orderExtra40(l){return extra40.branch&&l.alternate?l.alternate:l.order}
function failExtra40(move=false){const l=extraLayouts40[stageIndex];extra40.seq=0;extra40.held=-1;extra40.branch=0;extra40.hold=0;extra40.mistakes++;extra40.deadline=0;extra40.grace=40;flash=.2;if(move){const gate=active().gates.at(-1);p={x:gate.x+48,y:gate.y};clearInput();camera(true)}}
function tickExtra40(){
 if(scene!=='room')return;
 const layout=extraLayouts40[stageIndex];if(!layout)return;
 if(!extra40.armed){const lastGate=active().gates.at(-1);if(p.x>lastGate.x+34&&opened())extra40.armed=true;else return}
 if(extra40.seq===layout.order.length)return;
 extra40.clock++;if(extra40.grace>0)extra40.grace--;
 if(extra40.deadline&&extra40.clock>extra40.deadline){failExtra40();return}
 if(!extra40.grace&&layout.hazards?.some(h=>extraTrap40(h)===2&&p.x>h.x-6&&p.x<h.x+h.w+6&&p.y>h.y-6&&p.y<h.y+h.h+6)){failExtra40(true);return}
 const i=layout.nodes.findIndex(n=>dist(p,n)<25);if(i===extra40.held){if(!layout.holdTicks||extra40.hold<0)return}else{extra40.held=i;extra40.hold=0}
 if(i<0)return;
 if(extra40.seq===0&&layout.alternate&&i===layout.alternate[0])extra40.branch=1;
 if(i!==orderExtra40(layout)[extra40.seq]){failExtra40();extra40.held=i;extra40.hold=-1;return}
 if(layout.holdTicks&&++extra40.hold<layout.holdTicks)return;
 extra40.hold=-1;extra40.seq++;
 if(layout.window&&extra40.seq===1)extra40.deadline=extra40.clock+layout.window;
 if(extra40.seq===layout.order.length){extra40.deadline=0;chime27(true)}
}
// Two staggered walls form a reversible S-shaped corridor. A change never
// places the player inside the wall: switches sit beyond its vertical bands.
function wallsExtra40(){
 const l=extraLayouts40[stageIndex];if(scene!=='room'||!extra40.armed||!l?.maze||extra40.seq===l.order.length)return [];
 const odd=extra40.seq%2;
 return [{x:815,y:odd?95:285,w:24,h:odd?315:380},{x:885,y:odd?285:95,w:20,h:odd?380:315}];
}
function blockedExtra40(x,y){
 return wallsExtra40().some(w=>x>w.x-7&&x<w.x+w.w+7&&y>w.y-7&&y<w.y+w.h+7);
}
function canFinish40(){const layout=extraLayouts40[stageIndex];return !layout||(extra40.armed&&extra40.seq===layout.order.length)}
function drawExtra40(){
 const layout=extraLayouts40[stageIndex];if(!layout||!extra40.armed)return;
 for(let i=0;i<layout.nodes.length;i++){const n=layout.nodes[i],lit=orderExtra40(layout).slice(0,extra40.seq).includes(i);ellipse(ctx,n.x,n.y,26,18,lit?'#80b8a3':'#526968');ctx.fillStyle=lit?'#193d35':'#ecd9ad';ctx.font='bold 12px system-ui';ctx.textAlign='center';ctx.fillText(n.k,n.x,n.y+4)}
 if(extra40.seq===layout.order.length)return;
 for(const w of wallsExtra40()){rect(ctx,w.x,w.y,w.w,w.h,'#34464a');rect(ctx,w.x,w.y,w.w,5,'#ad9e7b');for(let y=w.y+12;y<w.y+w.h;y+=18)rect(ctx,w.x+3,y,w.w-6,2,'#677972')}
 for(const h of layout.hazards||[]){const s=extraTrap40(h);rect(ctx,h.x,h.y,h.w,h.h,s===2?'#884c41':s===1?'#a68a56':'#34494a');for(let x=h.x+7;x<h.x+h.w-5;x+=14)poly(ctx,[[x-5,h.y+h.h-4],[x,h.y+(s===2?3:19)],[x+5,h.y+h.h-4]],s===2?'#e2a78b':s===1?'#e5c684':'#657a75')}
}
function extraHUD40(){
 const layout=extraLayouts40[stageIndex];if(scene!=='room'||!layout||!extra40.armed)return;
 $('hint').textContent=layout.clue;$('route').textContent='Chặng cuối · '+extra40.seq+'/'+layout.order.length+' dấu · Sai '+extra40.mistakes+(layout.holdTicks&&extra40.hold>0?' · Tích '+Math.floor(extra40.hold/layout.holdTicks*100)+'%':'')+(extra40.deadline?' · '+Math.max(0,Math.ceil((extra40.deadline-extra40.clock)/60))+'s':'');
}
