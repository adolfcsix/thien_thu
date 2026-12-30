let modeChoice122=0;
function buildModeWheel122(root,entries){
 const ring=document.createElement('div');ring.className='modeRing122';ring.setAttribute('role','group');ring.setAttribute('aria-label','Bánh xoay chọn chế độ');
 const dial=document.createElement('div');dial.className='modeDial122';dial.setAttribute('aria-hidden','true');
 const name=text40('strong','');const detail=text40('small','');const center=button40('Chơi',()=>entries[modeChoice122].run());center.className='modeCenter122';center.id='modeEnter122';
 const controls=document.createElement('div');controls.className='modeControls122';
 const prev=button40('‹',()=>select(modeChoice122-1)),next=button40('›',()=>select(modeChoice122+1));prev.setAttribute('aria-label','Chế độ trước');next.setAttribute('aria-label','Chế độ sau');
 const info=document.createElement('div');info.className='modeInfo122';info.setAttribute('aria-live','polite');info.append(name,detail);controls.append(prev,info,next);
 const nodes=entries.map((entry,i)=>{const b=button40(entry.name,()=>select(i));b.className='modeSlot122';b.append(text40('span',entry.glyph,'modeGlyph122'));b.setAttribute('aria-label',entry.name);if(entry.name==='Sinh tồn')b.id='survivalMode12';return b});
 function select(i){modeChoice122=((i%entries.length)+entries.length)%entries.length;const entry=entries[modeChoice122];name.textContent=entry.name;detail.textContent=entry.desc;center.textContent='Chơi';center.setAttribute('aria-label','Chơi '+entry.name);nodes.forEach((node,n)=>{let slot=(n-modeChoice122+entries.length)%entries.length;if(slot===entries.length-1)slot=-1;node.hidden=slot!==0&&slot!==1&&slot!==-1;const angle=slot*Math.PI*2/3-Math.PI/2;node.style.setProperty('--x',Math.cos(angle).toFixed(4));node.style.setProperty('--y',Math.sin(angle).toFixed(4));node.setAttribute('aria-pressed',String(n===modeChoice122));});}
 ring.append(dial,...nodes,center);root.append(ring,controls);select(modeChoice122);
 ring.addEventListener('keydown',e=>{if(['ArrowLeft','ArrowUp','ArrowRight','ArrowDown'].includes(e.key)){e.preventDefault();select(modeChoice122+(['ArrowLeft','ArrowUp'].includes(e.key)?-1:1));nodes[modeChoice122].focus()}});
 let start=null;ring.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;start={x:e.clientX,y:e.clientY,id:e.pointerId};ring.setPointerCapture?.(e.pointerId)});
 ring.addEventListener('pointerup',e=>{if(!start||start.id!==e.pointerId)return;const dx=e.clientX-start.x,dy=e.clientY-start.y;start=null;if(Math.max(Math.abs(dx),Math.abs(dy))>25)select(modeChoice122+(Math.abs(dx)>Math.abs(dy)?dx<0?1:-1:dy<0?1:-1))});ring.addEventListener('pointercancel',()=>{start=null});
 let lastWheel=0;ring.addEventListener('wheel',e=>{if(!e.deltaY&&!e.deltaX)return;e.preventDefault();const now=performance.now();if(now-lastWheel<180)return;lastWheel=now;select(modeChoice122+(Math.abs(e.deltaY)>Math.abs(e.deltaX)?Math.sign(e.deltaY):Math.sign(e.deltaX)))},{passive:false});
}
