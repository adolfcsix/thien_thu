"""F1.30: public manuals for every game; local PIN-gated private Garden entry."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile
root=Path(sys.argv[1]).resolve();site=root/'site';src=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
garden=site/'games/garden-through-time/index.html'
protected={p:sha(p) for p in (site/'games').rglob('*') if p.is_file() and p!=garden}
def once(s,a,b):
    assert s.count(a)==1,(a[:120],s.count(a))
    return s.replace(a,b)
guides=json.loads((src/'guides.json').read_text(encoding='utf-8'))
p=root/'integration/games.json';catalog=json.loads(p.read_text(encoding='utf-8'))
assert catalog['hubVersion']=='1.29.0' and len(catalog['games'])==8
assert set(guides)=={g['id'] for g in catalog['games']}
catalog['hubVersion']='1.30.0'
g=next(x for x in catalog['games'] if x['id']=='garden-through-time')
assert g['version']=='0.90.1'
g.update(version='0.90.2',subtitle='0.90.1 · Final Stability Hotfix',description='310 màn chiến dịch, 173 cây, thử thách, cửa hàng và sân thử kỹ năng.')
p.write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=site/'index.html';h=p.read_text(encoding='utf-8')
h=once(h,'<p id="gameDetailStatus" role="status"></p><div id="gameDetailActions" class="actions"></div>', '<p id="gameDetailStatus" role="status"></p><div id="gameDetailGuide" aria-label="Hướng dẫn chơi"></div><section class="game-guide-section"><h3>Tải và lưu tiến trình</h3><p>Lần đầu mở hoặc cập nhật game cần Internet để tải tài nguyên. Khi hiện Sẵn sàng offline, bạn có thể chơi không cần mạng. Tiến trình được lưu trên thiết bị; xuất bản sao lưu tại Cài đặt của Xi nếu cần chuyển thiết bị. Gỡ tài nguyên không xóa bản lưu.</p></section><div id="gameDetailActions" class="actions"></div>')
h=once(h,'<article class="panel" id="gardenSandbox">','<article class="panel" id="gardenSandbox" hidden>')
h=once(h,'<span id="settingsVersion"></span></div>', '<span id="settingsVersion"></span><button type="button" id="xiSettingsAccess" class="secondary" aria-label="Tùy chọn riêng" aria-expanded="false">?</button></div><form id="xiSettingsGate" class="panel" hidden><h3>Xác thực</h3><label for="xiSettingsPin">Mã PIN</label><input id="xiSettingsPin" type="password" inputmode="numeric" maxlength="6" autocomplete="off" required><div class="actions"><button type="submit" class="primary">Mở khóa</button><button id="xiSettingsCancel" type="button" class="secondary">Hủy</button></div><p id="xiSettingsMessage" role="status" aria-live="polite"></p></form>')
p.write_text(h,encoding='utf-8')
p=site/'hub.js';h=p.read_text(encoding='utf-8')
h=once(h,"const gameDetail=$('gameDetail');let detailFocus=null;","const gameDetail=$('gameDetail');let detailFocus=null;\nconst GAME_GUIDES="+json.dumps(guides,ensure_ascii=False,separators=(',',':'))+";\nfunction fillGameGuide(g){const root=$('gameDetailGuide');root.replaceChildren();for(const [heading,body] of GAME_GUIDES[g.id]||[]){const section=e('section','game-guide-section');section.append(e('h3','',heading),e('p','',body));root.append(section)}}")
h=once(h,"$('gameDetailDescription').textContent=g.description;","$('gameDetailDescription').textContent=g.description;fillGameGuide(g);")
h=once(h,"gameDetail.showModal();$('gameDetailClose').focus()","gameDetail.showModal();gameDetail.scrollTop=0;$('gameDetailClose').focus({preventScroll:true})")
# Reset authorization on every lobby load. The ticket is per tab and is
# consumed by the normal navigation path; no credentials are stored in saves.
gate="""const XI_ACCESS_KEY='xi:session:garden-access-v1';
let gardenAuthorized=false;
try{sessionStorage.removeItem(XI_ACCESS_KEY)}catch{}
const gateForm=$('xiSettingsGate'),gateButton=$('xiSettingsAccess'),gatePanel=$('gardenSandbox');
function lockGarden(){gardenAuthorized=false;gatePanel.hidden=true;gateForm.hidden=true;gateButton.setAttribute('aria-expanded','false');$('xiSettingsPin').value='';$('xiSettingsMessage').textContent='';try{sessionStorage.removeItem(XI_ACCESS_KEY)}catch{}}
gateButton.onclick=()=>{if(gardenAuthorized||!gateForm.hidden){lockGarden();return}gateForm.hidden=false;gateButton.setAttribute('aria-expanded','true');$('xiSettingsPin').focus()};
$('xiSettingsCancel').onclick=lockGarden;
gateForm.onsubmit=async ev=>{ev.preventDefault();const pin=$('xiSettingsPin').value;$('xiSettingsPin').value='';try{if(!/^\\d{6}$/.test(pin))throw Error();const bytes=new TextEncoder().encode(pin);const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),b=>b.toString(16).padStart(2,'0')).join('');if(hash!=='27b5a36ebcef944695ff6cc434d7e8b2f37b75ad35e458a0d3ce5ba2227b8e20')throw Error();if(gateForm.hidden||view!=='settings')return;gardenAuthorized=true;gateForm.hidden=true;gatePanel.hidden=false;gatePanel.scrollIntoView({block:'nearest'});}catch{$('xiSettingsMessage').textContent='Mã không đúng hoặc không thể xác thực.'}};
"""
h=once(h,"// Garden Sandbox: explicit entry selects an isolated progress key.",gate+"\n// Garden Sandbox: explicit entry selects an isolated progress key.")
h=once(h,"function saveGardenOptions(){const value=","function saveGardenOptions(){if(!gardenAuthorized)throw Error('Chưa xác thực.');const value=")
h=once(h,"if(!g||busy||button.disabled)return;button.disabled=true;","if(!gardenAuthorized||!g||busy||button.disabled)return;button.disabled=true;")
h=once(h,"enterGame(g,'?sandbox=1');","sessionStorage.setItem(XI_ACCESS_KEY,'1');enterGame(g,'?sandbox=1');")
h=once(h,"$('gardenSandboxReset').onclick=()=>{if(!confirm(","$('gardenSandboxReset').onclick=()=>{if(!gardenAuthorized)return;if(!confirm(")
# Leaving settings locks the UI. Normal launch never carries the private ticket.
h=once(h,"function select(v){if(!['discover','library','activity','settings'].includes(v))return;view=v;","function select(v){if(!['discover','library','activity','settings'].includes(v))return;if(v!=='settings'&&typeof lockGarden==='function'&&document.getElementById('xiSettingsGate'))lockGarden();view=v;")
# Avoid accessing later lexical declarations during initial startup select().
# lockGarden is installed only after its controls exist.
h=h.replace("if(v!=='settings'&&typeof lockGarden==='function'&&document.getElementById('xiSettingsGate'))lockGarden();","if(v!=='settings')globalThis.xiLockSettings?.();")
h=once(h,"gateButton.onclick=()=>","globalThis.xiLockSettings=lockGarden;\ngateButton.onclick=()=>")
p.write_text(h,encoding='utf-8')
s=garden.read_text(encoding='utf-8')
s=once(s,"const XI_SANDBOX=typeof location!=='undefined'&&new URLSearchParams(location.search).get('sandbox')==='1';","const XI_SANDBOX=(()=>{try{return new URLSearchParams(location.search).get('sandbox')==='1'&&sessionStorage.getItem('xi:session:garden-access-v1')==='1'}catch{return false}})();")
garden.write_text(s,encoding='utf-8')
p=site/'hub.css'
with p.open('a',encoding='utf-8') as f:f.write("""
/* Public game manuals: native dialog, scrollable content and touch-safe controls. */
#gameDetail{width:min(620px,calc(100% - 32px));scroll-padding-top:64px}
#gameDetail .detail-top{position:sticky;top:-16px;z-index:3;background:var(--surface);padding:8px 0;border-bottom:1px solid var(--line)}
#gameDetailClose,#xiSettingsAccess{min-width:44px;min-height:44px}
#gameDetailGuide{display:grid;gap:0}
.game-guide-section{border-top:1px solid var(--line);padding:14px 0 5px;min-width:0}
#gameDetail .game-guide-section h3{font:650 15px/1.35 system-ui,sans-serif;color:var(--ink);margin:0 0 6px}
#gameDetail .game-guide-section p{line-height:1.65;margin:0 0 9px;overflow-wrap:anywhere}
#gameDetailActions{padding-top:12px;border-top:1px solid var(--line)}
#xiSettingsGate[hidden],#gardenSandbox[hidden]{display:none!important}
#xiSettingsGate input{width:100%;box-sizing:border-box;min-height:44px;padding:10px;border-radius:10px;background:var(--surface-raised);color:var(--ink);border:1px solid var(--line);font-size:16px;margin:8px 0}
@media(max-width:340px){#gameDetail{width:calc(100% - 20px);padding:12px}#gameDetail .detail-top{top:-12px}}
""")
subprocess.run(['node','--check','site/hub.js'],cwd=root,check=True)
for i,code in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
    temp=root/f'guide-garden-syntax-{i}.js'
    try:temp.write_text(code,encoding='utf-8');subprocess.run(['node','--check',str(temp)],check=True)
    finally:temp.unlink(missing_ok=True)
subprocess.run(['node','tools/catalog.mjs','--write'],cwd=root,check=True)
subprocess.run([sys.executable,str(src.parent/'shell-stability'/'guard.py'),str(site)],check=True)
kit=site/'xi-offline-kit.zip'
with zipfile.ZipFile(kit) as z:readme=z.read('README.txt')
with zipfile.ZipFile(kit,'w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(site.rglob('*')):
        if not f.is_file() or f==kit:continue
        name='site/'+f.relative_to(site).as_posix()
        if f.name=='sw.js':z.writestr(name,f.read_text().replace(",'xi-offline-kit.zip'",''))
        else:z.write(f,name)
    z.writestr('README.txt',readme)
assert all(sha(p)==value for p,value in protected.items())
print('PASS eight public game guides, local access gate, seven unchanged game modules, offline kit')
