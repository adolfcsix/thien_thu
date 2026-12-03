/* Additional final sectors, preserving each original gate solution. */
const extra40={armed:false,seq:0,held:-1,mistakes:0,clock:0,deadline:0};
const extraLayouts40={
 5:{order:[1,0,2],nodes:[{x:850,y:225,k:'I'},{x:900,y:535,k:'II'},{x:850,y:490,k:'III'}],clue:'Khóa ký ức theo II → I → III.'},
 6:{order:[2,1,0],nodes:[{x:850,y:225,k:'NHẬT'},{x:900,y:535,k:'SAO'},{x:760,y:490,k:'NGUYỆT'}],clue:'Khóa Nguyệt → Sao → Nhật.'},
 7:{order:[0,1],nodes:[{x:830,y:220,k:'RỄ'},{x:920,y:535,k:'LÁ'}],hazards:[{x:810,y:337,w:132,h:32,period:150,on:52,offset:0},{x:810,y:432,w:132,h:32,period:186,on:57,offset:78}],clue:'Chạm Rễ rồi Lá. Bẫy báo vàng trước khi bật đỏ; đi vòng hoặc chờ.'},
 8:{order:[0,1],nodes:[{x:775,y:210,k:'BĂNG'},{x:910,y:535,k:'TAN'}],window:180,clue:'Chạm Băng rồi đến Tan trong 3 giây. Thất bại chỉ đặt lại chặng cuối.'},
 9:{order:[2,0,1],nodes:[{x:850,y:215,k:'II'},{x:915,y:535,k:'I'},{x:850,y:480,k:'III'},{x:930,y:245,k:'GIẢ'}],hazards:[{x:830,y:337,w:115,h:34,period:150,on:50,offset:35}],clue:'Đảo chiều: III → II → I. Bỏ qua dấu Giả; gai đỏ gây hồi sinh.'}
};
function resetExtra40(){Object.assign(extra40,{armed:false,seq:0,held:-1,mistakes:0,clock:0,deadline:0})}
function extraTrap40(h){const t=(extra40.clock+h.offset)%h.period;return t<h.on?2:t>=h.period-24?1:0}
function failExtra40(move=false){const l=extraLayouts40[stageIndex];extra40.seq=0;extra40.held=-1;extra40.mistakes++;extra40.deadline=0;flash=.2;if(move){const gate=active().gates.at(-1);p={x:gate.x+48,y:gate.y};clearInput();camera(true)}}
function tickExtra40(){
 if(scene!=='room')return;
 const layout=extraLayouts40[stageIndex];if(!layout)return;
 if(!extra40.armed){const lastGate=active().gates.at(-1);if(p.x>lastGate.x+34&&opened())extra40.armed=true;else return}
 if(extra40.seq===layout.order.length)return;
 extra40.clock++;
 if(extra40.deadline&&extra40.clock>extra40.deadline){failExtra40();return}
 if(layout.hazards?.some(h=>extraTrap40(h)===2&&p.x>h.x-6&&p.x<h.x+h.w+6&&p.y>h.y-6&&p.y<h.y+h.h+6)){failExtra40(true);return}
 const i=layout.nodes.findIndex(n=>dist(p,n)<25);if(i===extra40.held)return;extra40.held=i;
 if(i<0)return;
 if(i!==layout.order[extra40.seq]){failExtra40();extra40.held=i;return}
 extra40.seq++;
 if(layout.window&&extra40.seq===1)extra40.deadline=extra40.clock+layout.window;
 if(extra40.seq===layout.order.length){extra40.deadline=0;chime27(true)}
}
function canFinish40(){const layout=extraLayouts40[stageIndex];return !layout||(extra40.armed&&extra40.seq===layout.order.length)}
function drawExtra40(){
 const layout=extraLayouts40[stageIndex];if(!layout||!extra40.armed)return;
 for(let i=0;i<layout.nodes.length;i++){const n=layout.nodes[i],lit=layout.order.slice(0,extra40.seq).includes(i);ellipse(ctx,n.x,n.y,26,18,lit?'#80b8a3':'#526968');ctx.fillStyle=lit?'#193d35':'#ecd9ad';ctx.font='bold 12px system-ui';ctx.textAlign='center';ctx.fillText(n.k,n.x,n.y+4)}
 if(extra40.seq===layout.order.length)return;
 for(const h of layout.hazards||[]){const s=extraTrap40(h);rect(ctx,h.x,h.y,h.w,h.h,s===2?'#884c41':s===1?'#a68a56':'#34494a');for(let x=h.x+7;x<h.x+h.w-5;x+=14)poly(ctx,[[x-5,h.y+h.h-4],[x,h.y+(s===2?3:19)],[x+5,h.y+h.h-4]],s===2?'#e2a78b':s===1?'#e5c684':'#657a75')}
}
function extraHUD40(){
 const layout=extraLayouts40[stageIndex];if(scene!=='room'||!layout||!extra40.armed)return;
 $('hint').textContent=layout.clue;$('route').textContent='Chặng cuối · '+extra40.seq+'/'+layout.order.length+' dấu · Sai '+extra40.mistakes+(extra40.deadline?' · '+Math.max(0,Math.ceil((extra40.deadline-extra40.clock)/60))+'s':'');
}
