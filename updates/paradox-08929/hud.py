"""Survival mobile landscape control layout; retain existing IDs and handlers."""
from pathlib import Path
from urllib.parse import quote
import sys, json, hashlib
# Original, filled inventory-like glyphs with dark ink outlines and warm highlights.
art={
'attack':'<path fill="#b5c3c7" d="M9 14 21 3l-1 7-9 8z"/><path fill="#ecdfae" d="m9 14 12-11-9 14z"/><path fill="#b78652" d="m5 13 9 8 2-2-9-8z"/><path fill="#70513d" d="m9 17-5 5-2-2 5-5z"/>',
'counter':'<path fill="#b78e58" d="M12 2 22 6l-2 10-8 6-8-6L2 6z"/><path fill="#536f75" d="m12 5 7 3-1 7-6 4-6-4-1-7z"/><path fill="none" stroke="#f4de99" stroke-width="2" d="m8 12 3 3 5-6"/>',
'gather':'<path fill="#d2a06d" d="m5 12 2-3 2 2V4q2-2 3 0v6l2-1 2 1 2-1 3 2-1 7-4 4H9l-5-7z"/><path fill="none" stroke="#906940" d="m10 12 3 2m0-4v3m3-3v3m3-2v3"/><path fill="#86aa6a" d="M2 6Q2 1 8 2L6 7z"/>',
'dodge88':'<path fill="#a8c4c2" d="m7 6 10-3 2 9-6 3 2 4-3 3-9-7 3-4 3 2 2-3z"/><path fill="none" stroke="#eadbb0" stroke-width="1.7" d="M2 6h4M1 10h3M16 21h5"/>',
'combatSkill88':'<path fill="#b991d0" d="m13 1 2 8 7 3-7 3-3 8-3-8-7-3 8-3z"/><path fill="#f1d7ea" d="m13 5 1 6 5 1-6 2-1 5-2-6-5-1 6-2z"/><path fill="#edb86e" d="M20 2v6M17 5h6"/>',
'useItem':'<path fill="#d9be7b" d="M8 2h8v4H8z"/><path fill="#93bbb0" d="M9 6h6v5l5 7-2 3H6l-2-3 5-7z"/><path fill="#62917a" d="M8 13h8l4 5-2 3H6l-2-3z"/><path stroke="#d9f1c0" d="M8 15v3"/>',
'craftBtn':'<path fill="#a97a4a" d="m12 10 3 3-10 10-3-3z"/><path fill="#aeb8b9" d="m5 6 6-4 4 2 1 4 5 5-4 4-6-6-4 1-3-3z"/><path fill="none" stroke="#f3e3b6" d="m6 7 5-3"/>',
'switch':'<path fill="#b990dc" d="M13 2C5 3 2 9 4 15s9 9 16 3C11 19 7 10 13 2z"/><path fill="#f5e3a5" d="m19 3 1 3 3 1-3 1-1 3-1-3-3-1 3-1z"/>',
 'peach':'<path fill="#779758" d="M12 6Q12 0 20 2q-2 5-8 4z"/><path fill="#a6b76c" d="M12 6Q10 1 5 3q1 4 7 3z"/><path fill="#e6a083" d="M12 8C6 2 1 7 2 13c1 4 5 8 10 10 6-3 10-7 10-12C21 5 16 4 12 8Z"/><path fill="#f5c49e" d="M12 8Q6 5 4 10c-1 5 4 10 8 13-2-5-2-10 0-15Z"/><path fill="none" stroke="#b56b66" stroke-width="1.15" d="M12 8q-2 7 0 13"/><path fill="none" stroke="#fae0bb" stroke-width="1.4" d="M6 10q1-2 3-2"/>',
'sun':'<path fill="#e0a052" d="m12 1 3 5 5-2-1 6 4 2-4 3 1 5-5-2-3 5-3-5-5 2 1-5-4-3 4-2-1-6 5 2z"/><circle fill="#f2d37d" cx="12" cy="12" r="5"/>',
'feedWild':'<path fill="#c8a36b" d="M3 13h18l-3 7H6z"/><path fill="#94b867" d="M5 13q-2-8 5-10l4 8 5-6 2 8z"/><path fill="#e9b077" d="M11 14q-4-5 0-7 4-1 5 6z"/>',
'eat':'<path fill="#c88952" d="M3 14c-2-4 1-8 5-8l8 5-1 6-8 3z"/><path fill="#ead5a6" d="m16 13 4-4 3 2-1 3-2 1-1 3-3-1z"/><path fill="none" stroke="#edb77d" d="M5 12q2-4 6-2"/>',
'skill':'<circle fill="#b2cec4" cx="10" cy="10" r="7"/><path fill="#a97b4c" d="m14 16 3-3 6 7-3 3z"/><path stroke="#f1e6b4" fill="none" d="M6 10q0-4 4-4"/>',
'actionsExpand29':'<circle fill="#e9d6a0" cx="5" cy="12" r="2"/><circle fill="#e9d6a0" cx="12" cy="12" r="2"/><circle fill="#e9d6a0" cx="19" cy="12" r="2"/>',
'drop':'<path fill="#bd9d69" d="M4 17h16v5H4z"/><path fill="#dbd6b3" d="M10 2h4v8h5l-7 6-7-6h5z"/>',
'fuel':'<path fill="#e8a456" d="M12 1c1 6-6 8-6 13-4-1-4 7 5 9 10 1 13-8 7-14l-2 4z"/><path fill="#ffe69d" d="M12 11c-1 4-5 6-2 10 5 3 7-4 2-10z"/>',
'bagCount':'<path fill="#aa8157" d="M7 7V5q5-5 10 0v2l4 3v11H3V10z"/><path fill="#d5b17b" d="M4 10h16v5H4z"/><path fill="#ead6a3" d="M10 12h4v5h-4z"/>',
}
def url(v):
 return 'url("data:image/svg+xml,'+quote('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke="#29271f" stroke-width="1.05" stroke-linejoin="round" stroke-linecap="round">'+v+'</svg>',safe='')+'")'
css=r'''
/* Mobile landscape HUD: asymmetrical thumb clusters and single inventory dock. */
@media (orientation:landscape) {
html[data-controls29="icons"] #bottom{display:block;height:0;bottom:max(9px,env(safe-area-inset-bottom));left:max(12px,env(safe-area-inset-left));right:max(12px,env(safe-area-inset-right));--minor:46px;--primary:62px;--gather:56px}
html[data-controls29="icons"] #joy{position:absolute;left:0;bottom:0;width:96px;height:96px;background:radial-gradient(circle,#24271e45 0 41%,#2e3226a0 42% 45%,#24271e75 46%);border:1.5px solid #c7b78a9c;box-shadow:inset 0 0 0 5px #24251c40,0 2px 4px #15180e55}
html[data-controls29="icons"] #knob{left:calc(50% - 18px);top:calc(50% - 18px);width:36px;height:36px;background:radial-gradient(circle at 38% 30%,#e0cda8ad,#95815bab);border:1px solid #e4d6a8}
html[data-controls29="icons"] #actions{display:block;position:static;width:0;height:0;pointer-events:none;max-width:none}
html[data-controls29="icons"] #actions button,html[data-controls29="icons"] #bagTools button[data-icon29]{position:absolute;width:var(--minor);height:var(--minor);min-width:44px;min-height:44px;max-width:none;padding:0;border-radius:50%;border:1px solid #b9a77b;background:radial-gradient(circle at 38% 27%,#4b4a37ed,#24271eea 75%);box-shadow:inset 0 0 0 2px #171b155f,0 2px 4px #1318107c;pointer-events:auto;font-size:0;line-height:0;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
html[data-controls29="icons"] #actions button::before,html[data-controls29="icons"] #bagTools button[data-icon29]::before{width:32px;height:32px;left:50%;top:50%}
html[data-controls29="icons"] #actions #attack{right:0;bottom:8px;width:var(--primary);height:var(--primary);border:2px solid #cda177;background:radial-gradient(circle at 35% 29%,#80503c,#382d25 78%);}
html[data-controls29="icons"] #actions #attack::before{width:42px;height:42px}
html[data-controls29="icons"] #actions #gather{right:calc(var(--primary) + 11px);bottom:0;width:var(--gather);height:var(--gather);border:2px solid #b6ba84;background:radial-gradient(circle at 36% 26%,#65724a,#2c3726 77%);}
html[data-controls29="icons"] #actions #gather::before{width:39px;height:39px}
html[data-controls29="icons"] #actions #dodge88{right:calc(var(--primary) + var(--gather) + 20px);bottom:8px}
html[data-controls29="icons"] #actions #combatSkill88{right:3px;bottom:calc(var(--primary) + 17px);border-color:#b49acb}
html[data-controls29="icons"] #actions #useItem{right:calc(var(--primary) + 7px);bottom:calc(var(--gather) + 8px)}
html[data-controls29="icons"] #actions #actionsExpand29{right:calc(var(--primary) + var(--gather) + 13px);bottom:calc(var(--gather) + 8px);width:var(--minor);height:var(--minor);font-size:0;padding:0}
html[data-controls29="icons"] #actions #actionsExpand29::before{left:50%;width:27px;height:27px}
html[data-controls29="icons"] #actions #craftBtn{left:0;bottom:105px}
html[data-controls29="icons"] #actions #switch{left:53px;bottom:105px;border-color:#b49acb}
html[data-controls29="icons"] #actions #feedWild{right:0;bottom:calc(var(--primary) + var(--minor) + 24px)}
html[data-controls29="icons"] #actions #eat{right:calc(var(--minor) + 9px);bottom:calc(var(--primary) + var(--minor) + 24px)}
html[data-controls29="icons"] #actions #skill{right:calc(var(--minor)*2 + 18px);bottom:calc(var(--primary) + var(--minor) + 24px)}
html[data-controls29="icons"] #actions #actionsExpand29[aria-expanded="true"]{border-color:#edcc83;background:#55503a}
html[data-controls29="icons"] #actions button:disabled{opacity:.48}
html[data-controls29="icons"] #actions button:active{background:#686044;box-shadow:inset 0 0 0 2px #e3cc98}
html[data-controls29="icons"] #bag{position:absolute;left:108px;right:calc(var(--primary) + var(--gather) + var(--minor) + 29px);bottom:0;max-width:520px;width:auto;min-width:0;gap:4px;display:grid;grid-template-columns:44px minmax(0,max-content);justify-content:center;align-items:end;margin-inline:auto;pointer-events:none}
html[data-controls29="icons"] #bag>*{pointer-events:auto}
html[data-controls29="icons"] #bagCount{grid-column:1;grid-row:4;position:relative;width:44px;height:46px;min-height:44px;border:1px solid #a99668;border-radius:7px;padding:24px 0 0;font:700 10px system-ui;background:#343828e6;white-space:nowrap;overflow:hidden}
html[data-controls29="icons"] #bagCount::before{content:"";position:absolute;top:2px;left:11px;width:22px;height:22px;background:var(--control-icon29) center/contain no-repeat}
html[data-controls29="icons"] #inventory{grid-column:2;grid-row:4;min-width:0;width:auto;max-width:100%;max-height:49px;min-height:46px;padding:2px;gap:3px;background:#292c21a6;border:1px solid #9a8d6366;border-radius:6px;align-items:center;justify-content:flex-start}
html[data-controls29="icons"] #inventory:not(:has(.slot)){min-width:106px}
html[data-controls29="icons"] #inventory .slot{min-width:44px;width:44px;height:44px;border-radius:4px;background:#37392af0;border-color:#81744d}
html[data-controls29="icons"] #inventory .selected{border-color:#f0d69a;background:#65563a}
html[data-controls29="icons"] #inventory.expanded{max-height:145px;overflow:auto;align-content:flex-start}
html[data-controls29="icons"] :is(#context,#archiveStatus,#bagTools,#foodInfo8918){grid-column:1/-1;min-width:0}
html[data-controls29="icons"] #context{grid-row:1;min-height:0;line-height:1.25}
html[data-controls29="icons"] #archiveStatus{grid-row:2}
html[data-controls29="icons"] #bagTools{grid-row:3;display:flex;justify-content:center;gap:5px}
html[data-controls29="icons"] #bagTools button[data-icon29]{position:relative;width:44px;height:44px;border-radius:8px}
html[data-controls29="icons"] #bagTools :is(#drop,#fuel):disabled{display:none}
html[data-controls29="icons"] #bagTools:empty{display:none}
html[data-controls29="icons"] #foodInfo8918{grid-row:5}
html[data-controls29="icons"] #hint{bottom:66px;max-width:calc(100% - 325px);font-size:11px;padding:4px 8px}
html[data-controls29="icons"] #craft{left:112px;top:77px;width:min(220px,40vw);max-height:calc(100% - 147px)}
html[data-controls29="icons"] #pause{width:44px;min-height:44px;border-radius:50%;background:#303326e8;border-color:#ab9b75}
}
@media(orientation:landscape) and (max-width:700px){
html[data-controls29="icons"] #bottom{--minor:44px;--primary:56px;--gather:50px;left:max(8px,env(safe-area-inset-left));right:max(8px,env(safe-area-inset-right))}
html[data-controls29="icons"] #joy{width:82px;height:82px}
html[data-controls29="icons"] #actions #craftBtn,html[data-controls29="icons"] #actions #switch{bottom:90px}
html[data-controls29="icons"] #actions #switch{left:48px}
html[data-controls29="icons"] #bag{left:94px;right:calc(var(--primary) + var(--gather) + var(--minor) + 26px)}
html[data-controls29="icons"] #craft{left:100px}
html[data-controls29="icons"] #hint{max-width:calc(100% - 286px)}
}
'''
for key,v in art.items():
 selector={'counter':'#attack[data-state29="counter"]','sun':'#switch[data-state29="sun"]','peach':'#switch[data-state29="peach"]'}.get(key,'#'+key)
 css+='html[data-controls29="icons"] '+selector+'{--control-icon29:'+url(v)+'}\n'
def patch(s):
 if 'Mobile landscape HUD: asymmetrical' in s: return s
 assert s.count('</style><body>')==1
 return s.replace('</style><body>',css+'</style><body>',1)
if __name__=='__main__':
 p=Path(sys.argv[1]); p=p/'games/paradox/survival.html' if p.is_dir() else p
 p.write_text(patch(p.read_text()),encoding='utf-8')
 manifest=p.parents[2]/'catalog-fragment.json'
 if manifest.exists():
  m=json.loads(manifest.read_text());m['sha256']['games/paradox/survival.html']=hashlib.sha256(p.read_bytes()).hexdigest();manifest.write_text(json.dumps(m,ensure_ascii=False,indent=2))
