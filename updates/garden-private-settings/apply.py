"""F1.31: move Garden private options into its own native settings."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,zipfile
root=Path(sys.argv[1]).resolve();site=root/'site';src=Path(__file__).resolve().parent
garden=site/'games/garden-through-time/index.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={p:sha(p) for p in (site/'games').rglob('*') if p.is_file() and p!=garden}
def once(s,a,b):
    assert s.count(a)==1,(a[:100],s.count(a))
    return s.replace(a,b)
p=site/'index.html';h=p.read_text(encoding='utf-8')
def extract(pattern):
    global h
    found=re.findall(pattern,h,re.S);assert len(found)==1,pattern
    h=once(h,found[0],'')
    return found[0]
button=extract(r'<button type="button" id="xiSettingsAccess".*?</button>')
form=extract(r'<form id="xiSettingsGate".*?</form>')
panel=extract(r'<article class="panel" id="gardenSandbox" hidden>.*?</article>')
panel=once(panel,'<h3>Chế độ Sandbox</h3>','<h3>Chế độ riêng</h3><p id="gardenPrivateMode" role="status"></p>')
panel=once(panel,'>Chơi Sandbox</button>','>Áp dụng và chơi</button><button id="gardenNormalLaunch" type="button">Về chế độ thường</button>')
panel=once(panel,'Kỷ lục thử thách vẫn phải chơi để đạt.','Kỷ lục thử thách vẫn phải chơi để đạt. Thay đổi chế độ hoặc tùy chọn sẽ tải lại game về bản đồ; trận đang diễn ra không được lưu.')
p.write_text(h,encoding='utf-8')
p=site/'hub.js';h=p.read_text(encoding='utf-8')
start=h.index("const XI_ACCESS_KEY='xi:session:garden-access-v1';")
end=h.index("function lockGarden()",start)
# Existing gate verifier is reused, including the current PIN digest.
digest=re.search(r"if\(hash!=='([a-f0-9]{64})'\)",h[start:]).group(1)
assert h[start:].rstrip().endswith("gardenStatus('Không thể đặt lại Sandbox.')}};")
h=h[:start]+"""// Clear private game authorization on every lobby entry, including back/forward cache.
function clearGardenSession(){try{sessionStorage.removeItem('xi:session:garden-access-v1')}catch{}}
clearGardenSession();window.addEventListener('pageshow',clearGardenSession);
"""
h=once(h,"if(v!=='settings')globalThis.xiLockSettings?.();","")
p.write_text(h,encoding='utf-8')
s=garden.read_text(encoding='utf-8')
s=once(s,'<p id="saveStatus" role="status"></p></section>','<p id="saveStatus" role="status"></p><div class="garden-private-entry">'+button+'</div>'+form+panel+'</section>')
s=once(s,"if(!open)resetImport();};","if(!open){resetImport();lockGardenPrivate();}};")
s=once(s,"if(panel==='settingsPanel')resetImport();","if(panel==='settingsPanel'){resetImport();lockGardenPrivate();}")
s=once(s,"location.assign('../../');};","try{sessionStorage.removeItem('xi:session:garden-access-v1')}catch{}location.assign('../../');};")
code=r"""
const XI_ACCESS_KEY='xi:session:garden-access-v1', XI_OPTIONS_KEY='xi:game:garden-through-time:sandbox-options-v1', XI_SANDBOX_KEY='xi:game:garden-through-time:sandbox-progress-v1';
let xiPrivateAuthorized=false,xiPrivateEpoch=0;
const xiGateForm=$('xiSettingsGate'),xiGateButton=$('xiSettingsAccess'),xiGatePanel=$('gardenSandbox');
const xiPrivateControls=[...document.querySelectorAll('[data-garden-option]')];
function lockGardenPrivate(){xiPrivateEpoch++;xiPrivateAuthorized=false;xiGateForm.hidden=true;xiGatePanel.hidden=true;xiGateButton.setAttribute('aria-expanded','false');$('xiSettingsPin').value='';$('xiSettingsMessage').textContent='';$('gardenSandboxStatus').textContent='';}
function xiPrivateStatus(message){$('gardenSandboxStatus').textContent=message;}
function readPrivateOptions(){let raw=null;try{raw=JSON.parse(localStorage.getItem(XI_OPTIONS_KEY))}catch{}for(const c of xiPrivateControls)c.checked=raw?.[c.dataset.gardenOption]!==false;}
xiGateButton.onclick=()=>{if(xiPrivateAuthorized||!xiGateForm.hidden){lockGardenPrivate();return}xiGateForm.hidden=false;xiGateButton.setAttribute('aria-expanded','true');$('xiSettingsPin').focus();};
$('xiSettingsCancel').onclick=lockGardenPrivate;
xiGateForm.onsubmit=async ev=>{ev.preventDefault();const pin=$('xiSettingsPin').value,epoch=++xiPrivateEpoch;$('xiSettingsPin').value='';try{if(!/^\d{6}$/.test(pin))throw Error();const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(pin))),b=>b.toString(16).padStart(2,'0')).join('');if(hash!=='__PIN_DIGEST__')throw Error();if(epoch!==xiPrivateEpoch||xiGateForm.hidden||$('settingsPanel').classList.contains('hide'))return;xiPrivateAuthorized=true;xiGateForm.hidden=true;readPrivateOptions();xiGatePanel.hidden=false;$('gardenPrivateMode').textContent=XI_SANDBOX?'Đang chơi bằng bản lưu riêng.':'Đang chơi bằng bản lưu thường.';$('gardenNormalLaunch').hidden=!XI_SANDBOX;xiGatePanel.scrollIntoView({block:'nearest'});}catch{if(epoch===xiPrivateEpoch)$('xiSettingsMessage').textContent='Mã không đúng hoặc không thể xác thực.';}};
function xiPrivateCanSwitch(){
 if(!xiPrivateAuthorized)return false;
 if(saveBlocked||saveConflict){xiPrivateStatus('Tiến độ chưa an toàn. Hãy sao lưu hoặc khôi phục trước.');return false;}
 if(g?.status==='playing'&&!confirm('Rời trận đang diễn ra và trở về bản đồ? Tiến độ đã hoàn thành vẫn được giữ.'))return false;
 if(saveDirty&&!persist()){xiPrivateStatus('Chưa lưu được tiến độ. Không chuyển chế độ.');return false;}
 return true;
}
function xiPrivateSwitch(usePrivate){
 if(!xiPrivateCanSwitch())return;
 try{
  if(usePrivate){
   const value=JSON.stringify(Object.fromEntries(xiPrivateControls.map(c=>[c.dataset.gardenOption,c.checked])));
   localStorage.setItem(XI_OPTIONS_KEY,value);
   if(localStorage.getItem(XI_OPTIONS_KEY)!==value)throw Error();
   sessionStorage.setItem(XI_ACCESS_KEY,'1');
   if(sessionStorage.getItem(XI_ACCESS_KEY)!=='1')throw Error();
  }else sessionStorage.removeItem(XI_ACCESS_KEY);
  const next=new URL(location.href);if(usePrivate)next.searchParams.set('sandbox','1');else next.searchParams.delete('sandbox');
  location.replace(next.href);
 }catch{xiPrivateStatus('Không thể lưu tùy chọn hoặc chuyển chế độ.');}
}
$('gardenSandboxLaunch').onclick=()=>xiPrivateSwitch(true);
$('gardenNormalLaunch').onclick=()=>xiPrivateSwitch(false);
$('gardenSandboxReset').onclick=()=>{
 if(!xiPrivateAuthorized||!confirm('Xóa riêng tiến trình Sandbox? Bản lưu thường không bị ảnh hưởng.'))return;
 if(XI_SANDBOX&&!xiPrivateCanSwitch())return;
 try{
  localStorage.removeItem(XI_SANDBOX_KEY);
  if(localStorage.getItem(XI_SANDBOX_KEY)!==null)throw Error();
  if(XI_SANDBOX){saveDirty=false;sessionStorage.removeItem(XI_ACCESS_KEY);const next=new URL(location.href);next.searchParams.delete('sandbox');location.replace(next.href);}
  else xiPrivateStatus('Đã đặt lại bản lưu riêng. Bản lưu thường được giữ nguyên.');
 }catch{xiPrivateStatus('Không thể đặt lại bản lưu riêng.');}
};
if(!XI_SANDBOX){try{sessionStorage.removeItem(XI_ACCESS_KEY);const clean=new URL(location.href);if(clean.searchParams.has('sandbox')){clean.searchParams.delete('sandbox');history.replaceState(null,'',clean.href);}}catch{}}
window.addEventListener('pageshow',()=>{lockGardenPrivate();if(XI_SANDBOX){try{if(sessionStorage.getItem(XI_ACCESS_KEY)==='1')return}catch{}const next=new URL(location.href);next.searchParams.delete('sandbox');location.replace(next.href);}});
"""
code=code.replace('__PIN_DIGEST__',digest)
s=once(s,"if(XI_SANDBOX){$('xi-sandbox-label').hidden=false;xiSandboxGrant();}",code+"\nif(XI_SANDBOX){$('xi-sandbox-label').hidden=false;xiSandboxGrant();}")
s=once(s,'</head>','''<style>
#xiSettingsGate[hidden],#gardenSandbox[hidden],#gardenNormalLaunch[hidden]{display:none!important}
.garden-private-entry{display:flex;justify-content:flex-end;margin-top:12px}
#xiSettingsAccess{min-width:44px;min-height:44px}
#xiSettingsGate,#gardenSandbox{padding:12px;margin:8px 0;border:1px solid #84967470;border-radius:12px;min-width:0}
#xiSettingsGate input{box-sizing:border-box;width:100%;min-height:44px;font-size:16px;margin:8px 0}
#gardenSandbox .switch-row{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:44px;padding:5px 0}
#gardenSandbox .switch-row span{min-width:0;overflow-wrap:anywhere}
#gardenSandbox .switch-row input{flex:0 0 auto;width:22px;height:22px}
#gardenSandbox .actions,#xiSettingsGate .actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
#gardenSandbox button,#xiSettingsGate button{min-height:44px;white-space:normal}
</style></head>''')
garden.write_text(s,encoding='utf-8')
p=root/'integration/games.json';d=json.loads(p.read_text(encoding='utf-8'));assert d['hubVersion']=='1.30.0';d['hubVersion']='1.31.0'
g=next(g for g in d['games'] if g['id']=='garden-through-time');assert g['version']=='0.90.2';g['version']='0.90.3'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
subprocess.run(['node','--check','site/hub.js'],cwd=root,check=True)
for i,js in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
    f=root/f'private-garden-syntax-{i}.js'
    try:f.write_text(js,encoding='utf-8');subprocess.run(['node','--check',str(f)],check=True)
    finally:f.unlink(missing_ok=True)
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
assert all(sha(p)==v for p,v in protected.items())
print('PASS native Garden settings integration, separate saves, seven protected modules')
