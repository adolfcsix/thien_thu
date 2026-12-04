/* v0.39 Devil's Paradox: deterministic multi-phase challenge, no additional images. */
const devil39={phase:0,seq:0,checkpoint:0,deaths:0,clock:0,grace:0,held:-1,hold:0,armed:false,feedback:'',flash:0};
const devil39Nodes=[
 [{x:220,y:235,k:'I'},{x:220,y:520,k:'II'},{x:145,y:535,k:'III'}],
 [{x:410,y:245,k:'A'},{x:485,y:520,k:'B'}],
 [{x:620,y:245,k:'GIẢ'},{x:680,y:520,k:'NGUYỆT'},{x:625,y:420,k:'NHẬT'}],
 [{x:850,y:230,k:'A'},{x:910,y:530,k:'B'},{x:850,y:490,k:'C'}]
];
const devil39Orders=[[1,0,2],[0,1],[1,2],[2,0,1]];
const devil39Checkpoints=[{x:170,y:380},{x:380,y:380},{x:600,y:380},{x:820,y:380}];
const devil39Titles=['01 · Phiến đá phản bội','02 · Nhịp gai thời gian','03 · Cánh cửa giả','04 · Lời hứa cuối cùng'];
const devil39Clues=['Đọc thứ tự II → I → III. Dấu chân sai sẽ đánh thức sàn.','A rồi B. Gai đỏ gây thất bại; quan sát nhịp báo vàng.','Đừng chạm cửa giả. Nguyệt trước, Nhật sau.','C → A → B. Giữ nguyên vị trí tại B trong 0,6 giây; cạm bẫy đổi nhịp sau mỗi dấu.'];
const isDevil39=()=>scene==='room'&&active().mechanic==='devil39';
function resetDevil39(){
 Object.assign(devil39,{phase:0,seq:0,checkpoint:0,deaths:0,clock:0,grace:0,held:-1,hold:0,armed:false,feedback:'',flash:0});
}
function devil39Hazards(){
 const d=devil39,t=d.clock;
 if(d.phase===1)return [{x:390,y:335,w:138,h:34,period:126,on:45,offset:0},{x:390,y:438,w:138,h:34,period:154,on:54,offset:60}];
 if(d.phase===2)return [{x:590,y:315,w:158,h:34,period:138,on:47,offset:20}];
 if(d.phase===3)return [{x:805,y:315,w:145,h:34,period:124,on:45,offset:d.seq*29},{x:805,y:430,w:145,h:34,period:146,on:50,offset:55+d.seq*23}];
 return [];
}
function devil39TrapMode(h){let f=(devil39.clock+h.offset)%h.period;return f<h.on?2:f>=h.period-24?1:0}
function devil39Fail(msg){
 const d=devil39;d.deaths++;attempt++;d.phase=d.checkpoint;d.seq=0;d.held=-1;d.hold=0;d.clock=0;d.grace=42;d.flash=30;d.feedback=msg;
 p={...devil39Checkpoints[d.checkpoint]};clearInput();anim.play('idle',dir);camera(true);invalidate();
}
function tickDevil39(){
 if(!isDevil39())return;
 const d=devil39;
 d.clock++;if(d.flash>0)d.flash--;if(d.grace>0)d.grace--;
 // A completed sector remains open; crossing its gate commits the next checkpoint.
 if(d.phase<3&&d.seq===devil39Orders[d.phase].length&&p.x>[355,575,795][d.phase]){
   d.phase++;d.checkpoint=d.phase;d.seq=0;d.held=-1;d.hold=0;d.clock=0;d.grace=24;d.feedback='Đã lưu điểm hồi sinh '+(d.phase+1)+'/4';return;
 }
 if(d.grace===0&&devil39Hazards().some(h=>devil39TrapMode(h)===2&&p.x>h.x-6&&p.x<h.x+h.w+6&&p.y>h.y-6&&p.y<h.y+h.h+6)){devil39Fail('Dính bẫy! Thử lại từ điểm hồi sinh.');return}
 let nodes=devil39Nodes[d.phase],i=nodes.findIndex(n=>dist(p,n)<25);
 const keep=d.phase===3&&d.seq===2&&i===devil39Orders[3][2];if(i!==d.held){d.held=i;d.hold=0}else if(!keep)return;if(i<0||d.seq===devil39Orders[d.phase].length)return;
 if(i!==devil39Orders[d.phase][d.seq]){devil39Fail(d.phase===2?'Cửa giả đã đánh lừa bạn.':'Sai trình tự. Hãy quan sát dấu hiệu.');return}
 if(keep&&++d.hold<36){d.feedback='Giữ dấu B · '+Math.floor(d.hold/36*100)+'%';return}d.hold=0;d.seq++;d.feedback=d.seq===devil39Orders[d.phase].length?'Đường đã mở.':'Dấu '+d.seq+'/'+devil39Orders[d.phase].length+' đã được kích hoạt';d.flash=10;invalidate();
}
function devil39Gate(g){return devil39.phase>g.devil39||(devil39.phase===g.devil39&&devil39.seq===devil39Orders[g.devil39].length)}
function devil39Opened(){return devil39.phase===3&&devil39.seq===devil39Orders[3].length}
function drawDevil39(){
 const d=devil39;
 for(let i=0;i<4;i++){
   let a=devil39Checkpoints[i];
   ellipse(ctx,a.x,a.y,20,13,i<=d.checkpoint?'#6dbe9a60':'#63716d40');
   if(i>0)label(a.x,a.y+28,i<=d.checkpoint?'ĐIỂM HỒI SINH':'CHƯA MỞ');
   for(let j=0;j<devil39Nodes[i].length;j++){
     const n=devil39Nodes[i][j],lit=i<d.phase||(i===d.phase&&devil39Orders[i].slice(0,d.seq).includes(j));
     ellipse(ctx,n.x,n.y,29,22,'#1c2a2d');ellipse(ctx,n.x,n.y,23,16,lit?'#8dc3a2':'#6b7871');
     ctx.fillStyle=lit?'#173b31':'#f0dfb6';ctx.font='bold 12px system-ui';ctx.textAlign='center';ctx.fillText(n.k,n.x,n.y+4);if(i===3&&j===1&&d.phase===3&&d.seq===2&&d.hold){rect(ctx,n.x-23,n.y+19,46,3,'#34464a');rect(ctx,n.x-23,n.y+19,46*Math.min(1,d.hold/36),3,'#a7d5b2')}
   }
 }
 for(const h of devil39Hazards()){
   const state=devil39TrapMode(h);rect(ctx,h.x,h.y,h.w,h.h,state===2?'#814c41':state===1?'#c4a05c80':'#34494a');
   for(let x=h.x+7;x<h.x+h.w-6;x+=15)poly(ctx,[[x-6,h.y+h.h-4],[x,h.y+(state===2?3:20)],[x+6,h.y+h.h-4]],state===2?'#e2a78b':state===1?'#e5c684':'#657a75');
 }
 if(d.flash>15){ctx.save();ctx.strokeStyle='#e18f76';ctx.lineWidth=3;ctx.strokeRect(p.x-20,p.y-20,40,40);ctx.restore()}
}
function devil39HUD(){
 const d=devil39;$('objective').textContent='28 · '+devil39Titles[d.phase];$('hint').textContent=devil39Clues[d.phase];
 $('route').textContent='Chặng '+(d.phase+1)+'/4 · Dấu '+d.seq+'/'+devil39Orders[d.phase].length+' · Thất bại '+d.deaths+(d.feedback?' · '+d.feedback:'');
}


/* Archive of lost hours: three linked investigations, physical evidence before answers. */
const archive60={phase:0,mask:0,errors:0};
const archiveRooms60=[
 {name:'Sổ trực bị đảo',points:[{x:170,y:235},{x:270,y:530},{x:260,y:380}],notes:['Ba người trực vào ba giờ khác nhau: 06:00, 08:00, 10:00. Mira trực trước Lâm.','Người gác đèn trực muộn hơn Mira nhưng sớm hơn Lâm.'],question:'Ai trực lúc 08:00?',answers:['Mira','Người gác đèn','Lâm'],correct:1,explain:'Mira trực 06:00, người gác đèn 08:00, Lâm 10:00.'},
 {name:'Kho lưu trữ',points:[{x:455,y:230},{x:565,y:530},{x:510,y:380}],notes:['Ba hộp chứa thư, chìa khóa và đồng hồ; mỗi hộp chỉ chứa một món. Hộp đỏ không có thư.','Hộp xanh có đồng hồ. Hộp vàng không có chìa khóa.'],question:'Chìa khóa nằm ở hộp nào?',answers:['Đỏ','Xanh','Vàng'],correct:0,explain:'Xanh chứa đồng hồ; vàng không có chìa khóa nên chứa thư; đỏ chứa chìa khóa.'},
 {name:'Bản ghi cuối cùng',points:[{x:745,y:230},{x:855,y:530},{x:815,y:380}],notes:['Cần mở kho trước khi lấy bản ghi. Sau khi lấy bản ghi mới được đóng dấu.','Đóng dấu phải hoàn tất trước khi thắp đèn. Kho đang đóng, đèn chưa sáng.'],question:'Trình tự khôi phục hợp lệ?',answers:['Mở kho → đóng dấu → lấy bản ghi → thắp đèn','Mở kho → lấy bản ghi → đóng dấu → thắp đèn','Thắp đèn → mở kho → lấy bản ghi → đóng dấu'],correct:1,explain:'Mỗi thao tác mở điều kiện cho thao tác tiếp theo, từ mở kho đến thắp đèn.'}
];
const isArchive60=()=>scene==='room'&&active().mechanic==='archive60';
function resetArchive60(){Object.assign(archive60,{phase:0,mask:0,errors:0})}
function archiveGate60(g){return archive60.phase>g.archive60}
function archiveOpened60(){return archive60.phase===archiveRooms60.length}
function nearArchive60(){const r=archiveRooms60[archive60.phase];if(!r)return null;const i=r.points.findIndex(a=>dist(p,a)<50);return i<0?null:{type:'archive60',index:i,name:i===2?'Bàn đối chiếu':'Bản ghi '+(i+1)}}
function answerArchive60(i){const r=archiveRooms60[archive60.phase];if(!r||archive60.mask!==3)return false;if(i!==r.correct){archive60.errors++;return false}archive60.phase++;archive60.mask=0;return true}
function actArchive60(i){const r=archiveRooms60[archive60.phase];if(!r)return;if(i<2){archive60.mask|=1<<i;notice('Bản ghi '+(i+1),r.notes[i]);hud();invalidate();return}if(archive60.mask!==3){notice(r.name,'Cần kiểm tra cả hai bản ghi trước khi đối chiếu.');return}notice(r.name,r.question,'case');const root=$('extra');root.className='stack40';const msg=text40('p','');msg.setAttribute('role','status');for(const [j,a] of r.answers.entries())root.append(button40(a,()=>{if(!answerArchive60(j)){msg.textContent='Chưa khớp với hai bản ghi. Hãy đối chiếu lại.';return}notice('Bản ghi đã khôi phục',r.explain+(archiveOpened60()?' Hãy đến mảnh thời gian.':' Cổng tiếp theo đã mở.'));hud();invalidate()}));root.append(msg)}
function drawArchive60(){for(let j=0;j<archiveRooms60.length;j++){const r=archiveRooms60[j];for(let i=0;i<3;i++){const a=r.points[i],lit=j<archive60.phase||(j===archive60.phase&&i<2&&!!(archive60.mask&(1<<i)));ellipse(ctx,a.x,a.y+12,26,10,'#182a2d');rect(ctx,a.x-21,a.y-23,42,32,lit?'#83a98b':'#897d61');rect(ctx,a.x-14,a.y-27,28,24,'#ded2ac');for(let k=0;k<3;k++)rect(ctx,a.x-9,a.y-22+k*5,18,1,'#7b7059');label(a.x,a.y+27,i===2?'ĐỐI CHIẾU':(lit?'✓ ':'')+'BẢN GHI '+(i+1))}}}
function archiveHUD60(){const r=archiveRooms60[archive60.phase];$('objective').textContent='29 · Kho lưu trữ giờ thất lạc';$('hint').textContent=r?r.name+' · Đọc hai bản ghi rồi đến bàn đối chiếu.':'Đã khôi phục cả ba hồ sơ. Đến mảnh thời gian.';$('route').textContent='Hồ sơ '+archive60.phase+'/3 · Bản ghi '+(Number(!!(archive60.mask&1))+Number(!!(archive60.mask&2)))+'/2 · Sai '+archive60.errors}
