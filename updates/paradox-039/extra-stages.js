/* Extra final sectors for two existing stages, preserving their original solutions. */
const extra40={armed:false,seq:0,held:-1,mistakes:0};
const extraLayouts40={
 5:{order:[1,0,2],nodes:[{x:850,y:225,k:'I'},{x:900,y:535,k:'II'},{x:850,y:490,k:'III'}],clue:'Sau cổng cuối, khóa ký ức theo II → I → III.'},
 6:{order:[2,1,0],nodes:[{x:850,y:225,k:'NHẬT'},{x:900,y:535,k:'SAO'},{x:760,y:490,k:'NGUYỆT'}],clue:'Giữ nhịp cộng hưởng rồi khóa Nguyệt → Sao → Nhật.'}
};
function resetExtra40(){Object.assign(extra40,{armed:false,seq:0,held:-1,mistakes:0})}
function tickExtra40(){
 if(scene!=='room')return;
 const layout=extraLayouts40[stageIndex];if(!layout)return;
 if(!extra40.armed){const lastGate=active().gates.at(-1);if(p.x>lastGate.x+34&&opened())extra40.armed=true;else return}
 const i=layout.nodes.findIndex(n=>dist(p,n)<25);if(i===extra40.held)return;extra40.held=i;
 if(i<0||extra40.seq===layout.order.length)return;
 if(i!==layout.order[extra40.seq]){extra40.seq=0;extra40.mistakes++;flash=.2;return}
 extra40.seq++;
}
function canFinish40(){const layout=extraLayouts40[stageIndex];return !layout||(extra40.armed&&extra40.seq===layout.order.length)}
function drawExtra40(){
 const layout=extraLayouts40[stageIndex];if(!layout||!extra40.armed)return;
 for(let i=0;i<layout.nodes.length;i++){const n=layout.nodes[i],lit=layout.order.slice(0,extra40.seq).includes(i);ellipse(ctx,n.x,n.y,26,18,lit?'#80b8a3':'#526968');ctx.fillStyle=lit?'#193d35':'#ecd9ad';ctx.font='bold 12px system-ui';ctx.textAlign='center';ctx.fillText(n.k,n.x,n.y+4)}
}
function extraHUD40(){
 const layout=extraLayouts40[stageIndex];if(scene!=='room'||!layout||!extra40.armed)return;
 $('hint').textContent=layout.clue;$('route').textContent='Chặng cuối · '+extra40.seq+'/'+layout.order.length+' dấu · Sai '+extra40.mistakes;
}
