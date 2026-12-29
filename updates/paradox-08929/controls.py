"""Apply compact device-aware Survival controls to the pinned PARADOX overlay."""
import hashlib, json, sys
from pathlib import Path
from urllib.parse import quote

root=Path(sys.argv[1])
p=root/'games/paradox/survival.html'
s=p.read_text(encoding='utf-8')
def once(old,new):
    global s
    assert s.count(old)==1,old[:100]
    s=s.replace(old,new,1)

# Original, small vector symbols with a consistent stroke and palette.
icons={
 'attack':'<path d="m4 20 4-4m-3-3 6 6m-2-3L20 5l-1-3-3 1L6 13m9-7 3 3"/>',
 'counter':'<path d="M12 3 4 6v6c0 5 8 9 8 9s8-4 8-9V6zM8 12l3 3 5-6"/>',
 'dodge88':'<path d="m15 4-5 7h6l-7 9m-6-12h5M2 13h4"/>',
 'combatSkill88':'<path d="m12 2 2.7 7.3L22 12l-7.3 2.7L12 22l-2.7-7.3L2 12l7.3-2.7zM20 3v4m-2-2h4"/>',
 'feedWild':'<path d="M4 12h11l-1 4a4 4 0 0 1-4 3H9a4 4 0 0 1-4-3zm12-4 4-3 2 4-4 2M6 8l-2-2m6 1V4"/>',
 'gather':'<path d="M4 12h16l-2 8H6zM8 12l4-7 4 7m-10 3h12M10 15v5m4-5v5"/>',
 'eat':'<path d="M7 3v7m-3-7v5a3 3 0 0 0 6 0V3m-3 7v11m12-18c-4 3-5 7-3 10h3m0-10v18"/>',
 'useItem':'<path d="M8 3h8m-7 0v6l-4 7a3 3 0 0 0 3 5h8a3 3 0 0 0 3-5l-4-7V3M7 15h10m-5 2v2"/>',
 'craftBtn':'<path d="m3 20 10-10m-2-6 4-2 6 6-2 4-6-6m-9 10 4 4"/>',
 'skill':'<circle cx="11" cy="11" r="6"/><path d="m16 16 5 5M11 8v6M8 11h6"/>',
 'switch':'<path d="M20 15a9 9 0 0 1-11-11 9 9 0 1 0 11 11z"/>',
 'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v3m0 14v3M2 12h3m14 0h3M5 5l2 2m10 10 2 2M19 5l-2 2M7 17l-2 2"/>',
 'switching':'<path d="M5 8h14l-4-4m4 4-4 4M19 16H5l4-4m-4 4 4 4"/>',
 'drop':'<path d="M5 17h14v4H5zM12 3v11m-4-4 4 4 4-4"/>',
 'fuel':'<path d="M12 2c1 5-4 6-4 10 0 2 2 3 3 1 2-3 3-3 4-6 3 3 5 7 3 11a7 7 0 0 1-13-1c-1-5 3-8 4-11"/>',
 'actionsExpand29':'<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>',
 'explore':'<path d="M3 20V9l4-5h10l4 5v11h-5v-7a4 4 0 1 0-8 0v7zM12 4v4"/>',
}
def image(path):
    svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#f3e5bd" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">'+path+'</svg>'
    return 'url("data:image/svg+xml,'+quote(svg,safe='')+'")'
css='''/* S0.89.29: adaptive control presentation; the original buttons and handlers stay intact. */
#controlPreference{display:grid;gap:5px;margin-top:9px}
#controlPreference label{font-size:12px;color:#e9d8ab}
#controlMode29{min-height:44px;border:1px solid #a7986a80;border-radius:8px;background:#30362b;color:#f1e7ca;padding:8px;font:inherit;width:100%}
#controlModeState29{color:#cbbd9d;font-size:11px}
/* The action tray changes presentation only; all ten original actions are retained. */
#actions{align-items:center}
#actionsExpand29{min-height:44px;white-space:nowrap}
#actions[data-expanded29="false"] button{display:none}
#actions[data-expanded29="false"] :is(#attack,#gather,#craftBtn,#actionsExpand29){display:block}
html[data-controls29="icons"] #actions[data-expanded29="false"] :is(#dodge88,#combatSkill88,#useItem,#switch){display:block}
html[data-controls29="text"][data-touch29="false"] #joy{display:none}
html[data-controls29="text"][data-touch29="false"] #top .stats{margin-left:auto}
html[data-controls29="text"][data-touch29="false"] #bottom{justify-content:center;align-items:end;gap:12px}
html[data-controls29="text"][data-touch29="false"] #bag{max-width:560px}
html[data-controls29="text"] #actions{flex:none;gap:5px;grid-template-columns:repeat(2,minmax(78px,auto));max-width:330px}
html[data-controls29="text"][data-touch29="false"] #actions[data-expanded29="false"]{grid-template-columns:repeat(2,minmax(84px,auto))}
html[data-controls29="text"][data-touch29="false"] #actions[data-expanded29="true"]{grid-template-columns:repeat(3,minmax(82px,auto))}
html[data-controls29="text"] #actions button{min-height:44px;font-size:11px;padding:6px 8px}
html[data-controls29="text"][data-touch29="true"] #joy{visibility:visible}
html[data-controls29="icons"] #actions{grid-template-columns:repeat(3,48px);grid-template-areas:"dodge attack power" "gather use craft" "persona more more";gap:5px;max-width:none;width:auto;flex:none}
html[data-controls29="icons"] #actions[data-expanded29="true"]{grid-template-areas:"feed eat scan" "dodge attack power" "gather use craft" "persona more more"}
html[data-controls29="icons"] #actions #attack{grid-area:attack;--tile29:#5e3a31;--edge29:#ec9a78}
html[data-controls29="icons"] #actions #dodge88{grid-area:dodge;--tile29:#264944;--edge29:#80bfba}
html[data-controls29="icons"] #actions #combatSkill88{grid-area:power;--tile29:#453855;--edge29:#af9ad7}
html[data-controls29="icons"] #actions #gather{grid-area:gather;--tile29:#334735;--edge29:#9cb783}
html[data-controls29="icons"] #actions #useItem{grid-area:use}
html[data-controls29="icons"] #actions #craftBtn{grid-area:craft;--tile29:#4d412c;--edge29:#d3b275}
html[data-controls29="icons"] #actions #switch{grid-area:persona;--tile29:#4b3c50;--edge29:#c6a3d8}
html[data-controls29="icons"] #actions #feedWild{grid-area:feed}
html[data-controls29="icons"] #actions #eat{grid-area:eat}
html[data-controls29="icons"] #actions #skill{grid-area:scan}
html[data-controls29="icons"] #actions #actionsExpand29{grid-area:more;width:100%;max-width:none;font:600 11px system-ui;line-height:1;text-align:right;padding-right:10px}
html[data-controls29="icons"] #actions button,html[data-controls29="icons"] #bagTools button[data-icon29]{position:relative;width:48px;height:48px;min-width:44px;max-width:48px;min-height:44px;padding:0;font-size:0;line-height:0;border:1px solid var(--edge29,#8e9674);border-radius:13px;background:linear-gradient(160deg,var(--tile29,#3b4234),#222720 95%);box-shadow:inset 0 1px #ffffff20,0 2px 4px #0005}
html[data-controls29="icons"] #actions button::before,html[data-controls29="icons"] #bagTools button[data-icon29]::before{content:"";position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);display:block;width:26px;height:26px;background:var(--control-icon29) center/contain no-repeat;pointer-events:none}
html[data-controls29="icons"] #actions #attack::before{width:31px;height:31px}
html[data-controls29="icons"] #actions #actionsExpand29::before{left:19px;width:24px}
html[data-controls29="icons"] #actions button[data-badge29]:not([data-badge29=""])::after{content:attr(data-badge29);position:absolute;right:2px;bottom:3px;font:700 10px system-ui;color:#fff0bc;background:#21271eeb;padding:2px 3px;border-radius:5px;pointer-events:none}
html[data-controls29="icons"] #actions button:active,html[data-controls29="icons"] #bagTools button[data-icon29]:active{box-shadow:inset 0 0 0 2px #d8c590;background:#555a39}
html[data-controls29="icons"] #actions button:focus-visible,html[data-controls29="icons"] #bagTools button[data-icon29]:focus-visible{outline:2px solid #efe0a6;outline-offset:2px}
html[data-controls29="icons"] #joy{visibility:visible;background:#232a22b5;border:2px solid #aaa58288;box-shadow:inset 0 0 0 7px #1b211c55}
html[data-controls29="icons"] #bagTools{gap:4px}
html[data-controls29="icons"] #bagTools button[data-icon29]{width:44px;height:44px}
html[data-controls29="icons"] #bagTools #bossChoice,html[data-controls29="icons"] #bagTools #bossChallenge{min-height:44px}
html[data-controls29="icons"] #hint{bottom:158px;max-width:46%}
@media(orientation:portrait) and (max-width:650px){
 html[data-controls29="icons"] #actions{margin-left:auto}
 html[data-controls29="icons"] #hint{bottom:260px;max-width:75%}
 html[data-controls29="icons"] #bag{flex-basis:100%;max-width:none;order:-1}
}
@media(max-width:350px){html[data-controls29="icons"] #actions{gap:3px;grid-template-columns:repeat(3,44px)}html[data-controls29="icons"] #actions button{width:44px;height:44px}html[data-controls29="icons"] #actions #actionsExpand29{width:100%}}
@media(max-height:450px){html[data-controls29="icons"] #actions{gap:3px;grid-template-columns:repeat(3,44px)}html[data-controls29="icons"] #actions button{width:44px;height:44px}html[data-controls29="icons"] #actions #actionsExpand29{width:100%}}

'''
for key,path in icons.items():
    selector=f'#{key}' if key not in ('counter','sun','switching') else {'counter':'#attack[data-state29="counter"]','sun':'#switch[data-state29="sun"]','switching':'#switch[data-state29="switching"]'}[key]
    css+=f'{selector}{{--control-icon29:{image(path)}}}\n'
once('<button id="switch">☾ Nguyệt / R</button>','<button id="switch">☾ Nguyệt / R</button><button id="actionsExpand29" type="button" aria-expanded="false" aria-label="Thêm thao tác">Thêm</button>')
once('</style><body>','\n'+css+'</style><body>')
once('<button id="adaptive">Tự thích ứng: Bật</button>','''<button id="adaptive">Tự thích ứng: Bật</button><div id="controlPreference"><label for="controlMode29">Hiển thị điều khiển</label><select id="controlMode29"><option value="auto">Tự nhận diện thiết bị</option><option value="icons">Biểu tượng mobile</option><option value="text">PC gọn · phím tắt</option></select><div id="controlModeState29" aria-live="polite"></div></div>''')
js='''<script>
(()=>{const key='paradox.survival.controls.v1',modes=['auto','icons','text'],root=document.documentElement,select=document.getElementById('controlMode29'),status=document.getElementById('controlModeState29');
 const coarse=matchMedia('(pointer: coarse)'),fine=matchMedia('(pointer: fine)');
 let mode='auto';try{const v=localStorage.getItem(key);if(modes.includes(v))mode=v}catch{}
 const tray=document.getElementById('actions'),toggle=document.getElementById('actionsExpand29');
 function expanded(open){tray.dataset.expanded29=String(open);toggle.setAttribute('aria-expanded',String(open));toggle.setAttribute('aria-label',open?'Thu gọn thao tác':'Thêm thao tác');toggle.textContent=open?'Gọn':'Thêm'}
 toggle.addEventListener('click',()=>expanded(tray.dataset.expanded29!=='true'));expanded(false);
 const buttons=[...document.querySelectorAll('#actions button:not(#actionsExpand29)'),...['drop','fuel','explore'].map(id=>document.getElementById(id))];
 function sync(b){const text=b.textContent.trim();if(b.getAttribute('aria-label')!==text)b.setAttribute('aria-label',text);const badge=(text.match(/(?:^|\\s)(\\d+s)(?:$|\\s)/)||[])[1]||'';if(b.dataset.badge29!==badge)b.dataset.badge29=badge;
  const state=b.id==='attack'&&text.startsWith('Phản công')?'counter':b.id==='switch'?(text.includes('Hình thái')?'peach':text.includes('Đang đổi')?'switching':document.getElementById('persona').dataset.form==='rogue'?'moon':'sun'):'';if(b.dataset.state29!==state)b.dataset.state29=state;
  if(b.id==='switch'){const label=state==='sun'?'Tri Thức · chuyển sang Tra Nam / R':state==='moon'?'Tra Nam · chuyển sang Tri Thức / R':state==='peach'?'Chip · đổi hình thái ngẫu nhiên / R':text;if(b.getAttribute('aria-label')!==label)b.setAttribute('aria-label',label);}
 }
 for(const b of buttons){b.dataset.icon29='true';sync(b)}
 const observer=new MutationObserver(records=>{const changed=new Set();for(const r of records){const b=r.target.nodeType===1?r.target:r.target.parentElement;if(buttons.includes(b))changed.add(b)}for(const b of changed)sync(b)});
 for(const b of buttons)observer.observe(b,{childList:true,characterData:true,subtree:true});
 function apply(){const touch=coarse.matches||(!fine.matches&&navigator.maxTouchPoints>0);const layout=mode==='auto'?(touch?'icons':'text'):mode;
  if(root.dataset.controls29!==layout)expanded(false);root.dataset.controls29=layout;root.dataset.touch29=String(touch);select.value=mode;
  status.textContent=(mode==='auto'?'Tự nhận diện: ':'Đã chọn: ')+(layout==='icons'?'Biểu tượng mobile':'PC gọn · phím tắt');
 }
 select.addEventListener('change',()=>{if(!modes.includes(select.value))return;mode=select.value;try{localStorage.setItem(key,mode)}catch{}apply()});
 for(const media of [coarse,fine]){if(media.addEventListener)media.addEventListener('change',apply);else media.addListener(apply)}
 apply();
})();
</script>'''
once('</body></html>',js+'</body></html>')
# No gameplay state, source assets, or existing buttons are rewritten.
p.write_text(s,encoding='utf-8')
manifest=root/'catalog-fragment.json'
if manifest.exists():
    m=json.loads(manifest.read_text());m['sha256']['games/paradox/survival.html']=hashlib.sha256(p.read_bytes()).hexdigest();manifest.write_text(json.dumps(m,ensure_ascii=False,indent=2))

# Mobile landscape is a shared requirement across all modes and the Chip dev preview.
import subprocess
subprocess.run([sys.executable,str(Path(__file__).with_name('landscape.py')),str(root)],check=True)
subprocess.run([sys.executable,str(Path(__file__).with_name('hud.py')),str(root)],check=True)
