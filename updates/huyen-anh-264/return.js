(()=>{const $=id=>document.getElementById(id),button=document.createElement('button');
button.id='xi-return';button.type='button';button.textContent='Về Xi';button.setAttribute('aria-label','Về sảnh Xi');
const note=document.createElement('span');note.id='xi-return-note';note.setAttribute('role','alert');note.hidden=true;
const play=document.querySelector('.play37'),launch=$('launch83'),footer=$('record66')?.querySelector('footer'),bar=document.querySelector('.playbar37');
function place(){const host=document.body.classList.contains('prelaunch83')?launch:play?.classList.contains('field83')?footer:bar;if(host&&button.parentNode!==host)host.append(button,note)}
button.onclick=()=>{const game=window.HuyenAnhGame;if(!game)return;button.disabled=true;note.hidden=true;let ok=false;try{ok=game.pause().ok===true}catch{}if(!ok){game.resume();button.disabled=false;note.textContent='Chưa lưu được tiến trình. Hãy thử lại; game chưa bị đóng.';note.hidden=false;return}location.assign('../../')};
new MutationObserver(place).observe(document.body,{attributes:true,attributeFilter:['class']});if(play)new MutationObserver(place).observe(play,{attributes:true,attributeFilter:['class']});place();
window.addEventListener('pageshow',e=>{if(e.persisted){window.HuyenAnhGame?.resume();button.disabled=false;note.hidden=true}});
})();