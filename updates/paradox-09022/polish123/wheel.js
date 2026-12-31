function buildModeWheel122(root,entries){
 const ring=document.createElement('div');ring.className='modeRing122';ring.setAttribute('role','group');ring.setAttribute('aria-label','Bánh xoay chọn chế độ');
 const dial=document.createElement('div');dial.className='modeDial122';dial.setAttribute('aria-hidden','true');
 const name=text40('strong',''),detail=text40('small','');let suppressClickUntil=0;
 const center=button40('Chơi',()=>{if(performance.now()>=suppressClickUntil)entries[modeChoice122].run()});center.className='modeCenter122';center.id='modeEnter122';
 const controls=document.createElement('div');controls.className='modeControls122';
 const prev=button40('‹',()=>select(modeChoice122-1)),next=button40('›',()=>select(modeChoice122+1));prev.setAttribute('aria-label','Chế độ trước');next.setAttribute('aria-label','Chế độ sau');
 const info=document.createElement('div');info.className='modeInfo122';info.setAttribute('aria-live','polite');info.append(name,detail);controls.append(prev,info,next);
 const nodes=entries.map((entry,i)=>{const b=button40(entry.name,()=>{if(performance.now()>=suppressClickUntil)select(i)});b.className='modeSlot122';b.append(text40('span',entry.glyph,'modeGlyph122'));b.setAttribute('aria-label',entry.name);if(entry.name==='Sinh tồn')b.id='survivalMode12';return b});
 function select(i){modeChoice122=((i%entries.length)+entries.length)%entries.length;const entry=entries[modeChoice122];name.textContent=entry.name;detail.textContent=entry.desc;center.textContent='Chơi';center.setAttribute('aria-label','Chơi '+entry.name);
 nodes.forEach((node,n)=>{let slot=(n-modeChoice122+entries.length)%entries.length;if(slot===entries.length-1)slot=-1;node.hidden=slot!==0&&slot!==1&&slot!==-1;const angle=slot*Math.PI*2/3-Math.PI/2;node.style.setProperty('--x',Math.cos(angle).toFixed(4));node.style.setProperty('--y',Math.sin(angle).toFixed(4));node.setAttribute('aria-pressed',String(n===modeChoice122));});}
 ring.append(dial,...nodes,center);root.append(ring,controls);select(modeChoice122);
 ring.addEventListener('keydown',e=>{if(['ArrowLeft','ArrowUp','ArrowRight','ArrowDown','Home','End'].includes(e.key)){e.preventDefault();select(e.key==='Home'?0:e.key==='End'?entries.length-1:modeChoice122+(['ArrowLeft','ArrowUp'].includes(e.key)?-1:1));nodes[modeChoice122].focus()}});
 let start=null;
 ring.addEventListener('pointerdown',e=>{if(e.button!==undefined&&e.button!==0||e.isPrimary===false)return;start={x:e.clientX,y:e.clientY,id:e.pointerId,drag:false}});
 ring.addEventListener('pointermove',e=>{if(!start||start.id!==e.pointerId||start.drag)return;const dx=e.clientX-start.x,dy=e.clientY-start.y;if(Math.abs(dx)>12&&Math.abs(dx)>Math.abs(dy)*1.15){start.drag=true;ring.dataset.dragging='true';try{ring.setPointerCapture?.(e.pointerId)}catch{}}});
 function end(e,cancel=false){if(!start||start.id!==e.pointerId)return;const dx=e.clientX-start.x,dy=e.clientY-start.y,drag=start.drag||Math.abs(dx)>25&&Math.abs(dx)>Math.abs(dy)*1.15;start=null;delete ring.dataset.dragging;if(drag&&!cancel&&Math.abs(dx)>25){suppressClickUntil=performance.now()+200;select(modeChoice122+(dx<0?1:-1));}}
 ring.addEventListener('pointerup',e=>end(e));ring.addEventListener('pointercancel',e=>end(e,true));ring.addEventListener('lostpointercapture',e=>end(e,true));
 let lastWheel=-Infinity;ring.addEventListener('wheel',e=>{if(!e.deltaY&&!e.deltaX)return;e.preventDefault();const now=performance.now();if(now-lastWheel<180)return;lastWheel=now;select(modeChoice122+(Math.abs(e.deltaY)>Math.abs(e.deltaX)?Math.sign(e.deltaY):Math.sign(e.deltaX)))},{passive:false});
}
