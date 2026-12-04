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


/* Restore the irrigation network: rotate real network segments, then route water. */
const water61={phase:0,turns:0,layouts:[],flows:[]};
const waterRooms61=[
 {name:'Mạch dẫn từ suối',x:170,y:260,cols:3,rows:3,source:3,target:5,tiles:[0,0,0,10,10,10,0,0,0],start:[0,0,0,0,1,0,0,0,0]},
 {name:'Đường vòng qua đá',x:460,y:260,cols:3,rows:3,source:3,target:5,tiles:[6,10,12,9,0,3,0,0,0],start:[1,0,1,0,0,1,0,0,0]},
 {name:'Mạch nước cổ',x:750,y:260,cols:3,rows:3,source:3,target:5,tiles:[0,0,0,12,6,10,3,9,0],start:[0,0,0,2,1,0,0,3,0]}
];
// Ports N/E/S/W = 1/2/4/8; the left inlet enters row two from the west.
const waterDirections64=Object.freeze([[0,-1,1,4],[1,0,2,8],[0,1,4,1],[-1,0,8,2]]);
const waterSegments64=Object.freeze([[0,-27,1],[27,0,2],[0,27,4],[-27,0,8]]);
function waterMask61(mask,turn){const n=turn&3;return ((mask<<n)|(mask>>(4-n)))&15}
function waterFlow61(r,turns){
 const q=[],seen=new Set(),mask=i=>waterMask61(r.tiles[i],turns[i]);
 if(!(mask(r.source)&8))return {wet:seen,ok:false};
 q.push(r.source);seen.add(r.source);
 for(let head=0;head<q.length;head++){const i=q[head],x=i%r.cols,y=Math.floor(i/r.cols),m=mask(i);for(const [dx,dy,out,back] of waterDirections64){if(!(m&out))continue;const nx=x+dx,ny=y+dy;if(nx<0||nx>=r.cols||ny<0||ny>=r.rows)continue;const j=ny*r.cols+nx;if(!seen.has(j)&&(mask(j)&back)){seen.add(j);q.push(j)}}}
 return {wet:seen,ok:seen.has(r.target)&&!!(mask(r.target)&2)}
}
const isWater61=()=>scene==='room'&&active().mechanic==='water61';
function resetWater61(){water61.phase=0;water61.turns=0;water61.layouts=waterRooms61.map(r=>r.start.slice());water61.flows=waterRooms61.map((r,i)=>waterFlow61(r,water61.layouts[i]))}
function waterGate61(g){return water61.phase>g.water61}
function waterOpened61(){return water61.phase===waterRooms61.length}
function waterPoint61(r,i){return {x:r.x+(i%r.cols)*58,y:r.y+Math.floor(i/r.cols)*58}}
function nearWater61(){const r=waterRooms61[water61.phase];if(!r)return null;let best=-1,d=37;for(let i=0;i<r.tiles.length;i++){if(!r.tiles[i])continue;const a=dist(p,waterPoint61(r,i));if(a<d){d=a;best=i}}return best<0?null:{type:'water61',index:best,name:'Xoay đoạn dẫn nước'}}
function turnWater61(i){
 const r=waterRooms61[water61.phase];if(!r||!Number.isInteger(i)||!r.tiles[i])return false;
 const t=water61.layouts[water61.phase];t[i]=(t[i]+1)&3;water61.turns++;
 const flow=waterFlow61(r,t);water61.flows[water61.phase]=flow;if(flow.ok){water61.phase++;return true}return false
}
function actWater61(i){const done=turnWater61(i);if(done)notice('Dòng nước đã nối',waterOpened61()?'Cả ba mạch đã phục hồi. Đi đến mảnh thời gian.':'Cửa ngăn tiếp theo đã mở.');hud();invalidate()}
function drawWater61(){
 for(let j=0;j<waterRooms61.length;j++){const r=waterRooms61[j],t=water61.layouts[j]||r.start,flow=water61.flows[j]||waterFlow61(r,t);
 for(let i=0;i<r.tiles.length;i++){const a=waterPoint61(r,i),m=waterMask61(r.tiles[i],t[i]),wet=flow.wet.has(i);rect(ctx,a.x-27,a.y-27,54,54,'#263e40');rect(ctx,a.x-25,a.y-25,50,50,'#4e635d');if(!m)continue;for(const [dx,dy,b] of waterSegments64)if(m&b){path(ctx,[[a.x,a.y],[a.x+dx,a.y+dy]],15,'#233637');path(ctx,[[a.x,a.y],[a.x+dx,a.y+dy]],9,wet?'#86c4bd':'#9d997a')}ellipse(ctx,a.x,a.y,8,8,wet?'#a3dbce':'#b6ad8c')}
 const a=waterPoint61(r,r.source),b=waterPoint61(r,r.target);label(a.x-15,a.y+39,'NGUỒN');label(b.x+15,b.y+39,'ĐÍCH');
 }
}
function waterHUD61(){const r=waterRooms61[water61.phase];$('objective').textContent='30 · Mạch nước bị lãng quên';$('hint').textContent=r?r.name+' · Đến gần ống và chạm Tương tác để xoay. Nối nguồn bên trái với đích bên phải.':'Dòng nước đã hồi sinh. Đến mảnh thời gian.';$('route').textContent='Mạch '+water61.phase+'/3 · Lượt xoay '+water61.turns}

/* Lantern repair: a physical item collection and handoff quest using the approved NPC atlas. */
const lantern62={briefed:false,bag:0,phase:0,turns:0};
const lanternStations62=[
 {x:210,y:235,role:1,name:'Mira',type:'npc'},
 {x:160,y:535,name:'Bình dầu',type:'oil'},
 {x:280,y:535,name:'Bấc đèn',type:'wick'},
 {x:500,y:250,role:3,name:'Người lái phà',type:'npc'},
 {x:825,y:510,role:2,name:'Người gác đèn',type:'npc'}
];
const isLantern62=()=>scene==='room'&&active().mechanic==='lantern62';
function resetLantern62(){Object.assign(lantern62,{briefed:false,bag:0,phase:0,turns:0})}
function lanternGate62(g){return lantern62.phase>g.lantern62}
function lanternOpened62(){return lantern62.phase===3}
function nearLantern62(){if(lanternOpened62())return null;let best=-1,d=52;for(let i=0;i<lanternStations62.length;i++){if(i===1&&(lantern62.bag&1)||i===2&&(lantern62.bag&2)||i===3&&lantern62.phase>=2||i===4&&lanternOpened62())continue;const n=dist(p,lanternStations62[i]);if(n<d){best=i;d=n}}return best<0?null:{type:'lantern62',index:best,name:lanternStations62[best].name}}
function stepLantern62(i){
 if(lanternOpened62())return 'Ngọn đèn đã được sửa xong.';
 if(i===0){lantern62.briefed=true;return 'Mira: Hãy lấy bình dầu và bấc đèn ở kho phía nam. Bác lái phà giữ kính bảo vệ.'}
 if(i===1||i===2){if(!lantern62.briefed)return 'Hãy nhận nhiệm vụ từ Mira trước.';const bit=1<<(i-1);if(lantern62.bag&bit)return 'Vật phẩm đã được lấy.';lantern62.bag|=bit;lantern62.turns++;if(lantern62.bag===3)lantern62.phase=1;return 'Đã lấy '+lanternStations62[i].name.toLowerCase()+(lantern62.phase===1?'. Cổng kho đã mở.':'.')}
 if(i===3){if(lantern62.phase!==1)return 'Cần có đủ dầu và bấc trước khi nhận kính.';lantern62.bag|=4;lantern62.phase=2;return 'Người lái phà: Đây là kính đèn. Mang cả ba vật đến người gác đèn.'}
 if(i===4){if(lantern62.phase!==2||lantern62.bag!==7)return 'Người gác đèn: Đèn cần đủ dầu, bấc và kính.';lantern62.phase=3;lantern62.bag=0;return 'Người gác đèn: Đèn đã sáng trở lại. Cảm ơn Tút! Hãy đến mảnh thời gian.'}
 return ''
}
function actLantern62(i){const msg=stepLantern62(i);if(msg)notice(lanternStations62[i].name,msg);hud();invalidate()}
function drawLantern62(){
 for(let i=0;i<lanternStations62.length;i++){const a=lanternStations62[i];if(a.role!==undefined){drawNpc34(a,a.role,false);if(dist(p,a)<180)npcName36(a,a.name.toUpperCase());continue}if(lantern62.bag&(1<<(i-1))||lantern62.phase===3)continue;ellipse(ctx,a.x,a.y+8,19,8,'#203438');rect(ctx,a.x-13,a.y-19,26,25,i===1?'#b89b65':'#ded0ac');rect(ctx,a.x-7,a.y-25,14,7,'#796c58');label(a.x,a.y+23,a.name)}
 if(lanternOpened62()){ellipse(ctx,875,490,22,16,'#bba775');ctx.drawImage(softTex,831,446,88,88);rect(ctx,870,472,10,23,'#f2d58e')}
}
function lanternHUD62(){$('objective').textContent='31 · Ánh đèn bên bến vắng';$('hint').textContent=!lantern62.briefed?'Gặp Mira để nhận nhiệm vụ.':lantern62.phase===0?'Thu thập bình dầu và bấc đèn.':lantern62.phase===1?'Đến gặp người lái phà để nhận kính.':lantern62.phase===2?'Mang đủ ba vật phẩm đến người gác đèn.':'Đèn đã sáng. Đến mảnh thời gian.';$('route').textContent='Tiếp sức '+lantern62.phase+'/3 · '+(lantern62.phase===3?'Đã bàn giao':('Vật phẩm '+(Number(!!(lantern62.bag&1))+Number(!!(lantern62.bag&2))+Number(!!(lantern62.bag&4)))+'/3'))}

/* Signal towers: linked switches change multiple lamps, no randomization. */
const signals63={phase:0,masks:[],turns:0};
const signalRooms63=[
 {name:'Tín hiệu đầu tiên',x:170,start:3,target:7,effects:[1,3,6],switches:[{x:170,y:270},{x:280,y:270},{x:220,y:525}]},
 {name:'Mạch tín hiệu chéo',x:460,start:5,target:7,effects:[3,6,7],switches:[{x:460,y:270},{x:570,y:270},{x:510,y:525}]},
 {name:'Đài tín hiệu cổ',x:745,start:14,target:15,effects:[3,6,12,8],switches:[{x:745,y:270},{x:865,y:270},{x:745,y:525},{x:865,y:525}]}
];
const isSignals63=()=>scene==='room'&&active().mechanic==='signals63';
function resetSignals63(){signals63.phase=0;signals63.turns=0;signals63.masks=signalRooms63.map(r=>r.start)}
function signalGate63(g){return signals63.phase>g.signals63}
function signalOpened63(){return signals63.phase===signalRooms63.length}
function signalNames63(mask){let s='';for(let i=0;i<4;i++)if(mask&(1<<i))s+=(s?'+':'')+'ABCD'[i];return s}
function nearSignals63(){const r=signalRooms63[signals63.phase];if(!r)return null;let best=-1,d=48;for(let i=0;i<r.switches.length;i++){const a=dist(p,r.switches[i]);if(a<d){best=i;d=a}}return best<0?null:{type:'signals63',index:best,name:'Đảo đèn '+signalNames63(r.effects[best])}}
function toggleSignal63(i){const r=signalRooms63[signals63.phase];if(!r||!Number.isInteger(i)||!r.effects[i])return false;signals63.masks[signals63.phase]^=r.effects[i];signals63.turns++;if(signals63.masks[signals63.phase]===r.target){signals63.phase++;return true}return false}
function actSignals63(i){if(toggleSignal63(i)){chime27(true);notice('Tín hiệu đã nối',signalOpened63()?'Ba đài đã sáng. Hãy đến mảnh thời gian.':'Đài kế tiếp đã mở.')}hud();invalidate()}
function drawSignals63(){for(let j=0;j<signalRooms63.length;j++){const r=signalRooms63[j],mask=signals63.masks[j]??r.start,n=r.effects.length;for(let i=0;i<n;i++){const x=r.x+i*43,y=415,lit=!!(mask&(1<<i));ellipse(ctx,x,y+9,16,7,'#17292d');rect(ctx,x-13,y-28,26,35,'#293d40');ellipse(ctx,x,y-10,10,10,lit?'#e8cb82':'#546465');label(x,y+27,'ABCD'[i])}for(let i=0;i<n;i++){const a=r.switches[i];ellipse(ctx,a.x,a.y,28,18,'#253c40');ellipse(ctx,a.x,a.y,23,14,j<signals63.phase?'#8ebba0':'#85785c');label(a.x,a.y+27,signalNames63(r.effects[i]))}}}
function signalsHUD63(){const r=signalRooms63[signals63.phase];$('objective').textContent='32 · Đài tín hiệu lúc hoàng hôn';$('hint').textContent=r?r.name+' · Mỗi công tắc đảo trạng thái các đèn mang ký hiệu tương ứng. Bật sáng tất cả.':'Ba đài đã sáng. Đến mảnh thời gian.';$('route').textContent='Đài '+signals63.phase+'/3 · Lượt gạt '+signals63.turns}

/* Floodgate balance: finite water is conserved, pour until the source is empty or destination full. */
const flood64={phase:0,volumes:[],selected:-1,turns:0};
const floodRooms64=[
 {name:'Bể điều tiết',caps:[5,3,2],start:[5,0,0],target:[2,3,0],points:[{x:175,y:275},{x:275,y:275},{x:225,y:520}]},
 {name:'Khoang chia nước',caps:[8,5,3],start:[8,0,0],target:[4,4,0],points:[{x:465,y:275},{x:565,y:275},{x:515,y:520}]},
 {name:'Cân bằng dòng chảy',caps:[10,7,3],start:[10,0,0],target:[5,5,0],points:[{x:755,y:275},{x:865,y:275},{x:810,y:520}]}
];
const isFlood64=()=>scene==='room'&&active().mechanic==='flood64';
function resetFlood64(){flood64.phase=0;flood64.volumes=floodRooms64.map(r=>r.start.slice());flood64.selected=-1;flood64.turns=0}
function floodGate64(g){return flood64.phase>g.flood64}
function floodOpened64(){return flood64.phase===floodRooms64.length}
function nearFlood64(){const r=floodRooms64[flood64.phase];if(!r)return null;let best=-1,d=48;for(let i=0;i<r.points.length;i++){const a=dist(p,r.points[i]);if(a<d){best=i;d=a}}return best<0?null:{type:'flood64',index:best,name:(flood64.selected<0?'Chọn bể ':flood64.selected===best?'Bỏ chọn bể ':'Rót vào bể ')+'ABC'[best]}}
function pourFlood64(i){
 const r=floodRooms64[flood64.phase];if(!r||!Number.isInteger(i)||i<0||i>=r.caps.length)return 'invalid';
 const v=flood64.volumes[flood64.phase],from=flood64.selected;
 if(from<0){if(!v[i])return 'empty';flood64.selected=i;return 'selected'}
 flood64.selected=-1;if(from===i)return 'cancel';
 const n=Math.min(v[from],r.caps[i]-v[i]);if(n<=0)return 'full';
 v[from]-=n;v[i]+=n;flood64.turns++;
 if(v.every((a,j)=>a===r.target[j])){flood64.phase++;return 'complete'}return 'poured'
}
function actFlood64(i){const result=pourFlood64(i);if(result==='complete'){chime27(true);notice('Mực nước đã cân bằng',floodOpened64()?'Cả ba bể đã đạt yêu cầu. Đến mảnh thời gian.':'Cửa tiếp theo đã mở.')}hud();invalidate()}
function drawFlood64(){for(let j=0;j<floodRooms64.length;j++){const r=floodRooms64[j],v=flood64.volumes[j]||r.start;for(let i=0;i<r.points.length;i++){const a=r.points[i],selected=j===flood64.phase&&flood64.selected===i;ellipse(ctx,a.x,a.y+10,29,9,'#182a2d');rect(ctx,a.x-24,a.y-49,48,59,selected?'#d6ba76':'#899789');rect(ctx,a.x-20,a.y-45,40,51,'#253c40');const h=48*v[i]/r.caps[i];if(h>0){rect(ctx,a.x-20,a.y+6-h,40,h,'#609e9c');rect(ctx,a.x-20,a.y+6-h,40,2,'#aed5c4')}label(a.x,a.y+28,'ABC'[i]+' '+v[i]+'/'+r.caps[i]);}}}
function floodHUD64(){const r=floodRooms64[flood64.phase];$('objective').textContent='33 · Hồ điều tiết ký ức';$('hint').textContent=r?r.name+' · Đích A/B/C: '+r.target.join(' / ')+' · Chọn bể có nước rồi chọn bể nhận. Rót đến khi hết hoặc đầy.':'Ba hồ đã cân bằng. Đến mảnh thời gian.';$('route').textContent='Hồ '+flood64.phase+'/3 · Lượt rót '+flood64.turns+(flood64.selected>=0?' · Đang chọn '+ 'ABC'[flood64.selected]:'')}

/* Observatory: rearrange numbered stone tiles using the empty space. */
const tiles65={phase:0,boards:[],moves:0,undos:0,history:[]};
const tileRooms65=[
 {name:'Phiến đá đầu tiên',x:170,start:[1,2,3,4,5,6,0,7,8]},
 {name:'Bản đồ sao bị đảo',x:460,start:[1,3,6,4,2,0,7,5,8]},
 {name:'Đài thiên văn',x:750,start:[4,1,3,7,2,6,0,5,8]}
];
const tileGoal65=[1,2,3,4,5,6,7,8,0];
const isTiles65=()=>scene==='room'&&active().mechanic==='tiles65';
function resetTiles65(){tiles65.phase=0;tiles65.moves=0;tiles65.undos=0;tiles65.history=[];tiles65.boards=tileRooms65.map(r=>r.start.slice())}
function tileGate65(g){return tiles65.phase>g.tiles65}
function tileOpened65(){return tiles65.phase===tileRooms65.length}
function tilePoint65(r,i){return {x:r.x+(i%3)*56,y:285+Math.floor(i/3)*56}}
function tileAdjacent65(i,j){return Math.abs(i%3-j%3)+Math.abs(Math.floor(i/3)-Math.floor(j/3))===1}
function nearTiles65(){const r=tileRooms65[tiles65.phase];if(!r)return null;const board=tiles65.boards[tiles65.phase];if(dist(p,tileUndoPoint66(r))<48)return {type:'tiles65',index:9,name:'Hoàn tác phiến đá'};let best=-1,d=31;for(let i=0;i<9;i++){const a=dist(p,tilePoint65(r,i));if(board[i]&&a<d){d=a;best=i}}return best<0?null:{type:'tiles65',index:best,name:'Dịch phiến '+board[best]}}
function slideTile65(i){const b=tiles65.boards[tiles65.phase];if(!b||!Number.isInteger(i)||i<0||i>8||!b[i])return 'invalid';const z=b.indexOf(0);if(!tileAdjacent65(i,z))return 'blocked';tiles65.history.push(z);b[z]=b[i];b[i]=0;tiles65.moves++;if(b.every((v,j)=>v===tileGoal65[j])){tiles65.phase++;tiles65.history.length=0;return 'complete'}return 'moved'}
function tileUndoPoint66(r){return {x:r.x+56,y:540}}
function undoTile66(){
 const b=tiles65.boards[tiles65.phase];if(!b||!tiles65.history.length)return false;
 const z=b.indexOf(0),prev=tiles65.history[tiles65.history.length-1];
 if(!tileAdjacent65(z,prev))return false;
 tiles65.history.pop();b[z]=b[prev];b[prev]=0;tiles65.undos++;return true
}
function actTiles65(i){if(i===9){if(!undoTile66())notice('Chưa có bước để hoàn tác','Chỉ hoàn tác các bước của bản đồ sao hiện tại.');hud();invalidate();return}const result=slideTile65(i);if(result==='complete'){chime27(true);notice('Bản đồ sao đã khôi phục',tileOpened65()?'Cả ba bản đồ đã đúng. Đến mảnh thời gian.':'Cổng tiếp theo đã mở.')}else if(result==='blocked'){notice('Phiến đá chưa thể dịch chuyển','Chỉ phiến liền kề ô trống theo hàng hoặc cột mới dịch chuyển được.')}hud();invalidate()}
function drawTiles65(){for(let j=0;j<tileRooms65.length;j++){const r=tileRooms65[j],b=tiles65.boards[j]||r.start,z=b.indexOf(0);for(let i=0;i<9;i++){const a=tilePoint65(r,i),v=b[i],movable=j===tiles65.phase&&v&&tileAdjacent65(i,z);rect(ctx,a.x-26,a.y-26,52,52,'#253b40');if(!v)continue;rect(ctx,a.x-23,a.y-23,46,46,movable?'#a99a71':v===tileGoal65[i]?'#73917d':'#657570');rect(ctx,a.x-20,a.y-20,40,3,'#b8bc9b');ctx.font='bold 22px Georgia';ctx.textAlign='center';ctx.fillStyle='#f0dfb5';ctx.fillText(String(v),a.x,a.y+8)}if(j===tiles65.phase){const a=tileUndoPoint66(r);ellipse(ctx,a.x,a.y+8,28,10,'#182a2d');rect(ctx,a.x-24,a.y-16,48,25,tiles65.history.length?'#82795a':'#4e6661');label(a.x,a.y+28,'HOÀN TÁC')}}}
function tilesHUD65(){const r=tileRooms65[tiles65.phase];$('objective').textContent='34 · Đài thiên văn thất lạc';$('hint').textContent=r?r.name+' · Xếp 1–8 theo hàng từ trái sang phải, ô trống cuối. Chỉ dịch phiến cạnh ô trống. Bàn hoàn tác ở phía nam.':'Ba bản đồ đã khôi phục. Đến mảnh thời gian.';$('route').textContent='Bản đồ '+tiles65.phase+'/3 · Lượt dịch '+tiles65.moves+' · Hoàn tác '+tiles65.undos}
