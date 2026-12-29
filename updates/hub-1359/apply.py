"""Xi 1.35.9: keep the online lobby usable independently of offline storage."""
from pathlib import Path
import hashlib, json, re, subprocess, sys, zipfile

ROOT = Path(sys.argv[1]).resolve()
SITE = ROOT / 'site'
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text())
def write(p, v): p.write_text(json.dumps(v, ensure_ascii=False, indent=2)+'\n')
def run(*cmd): subprocess.run(cmd, cwd=ROOT, check=True)
def once(s, a, b):
    assert s.count(a) == 1, (a[:100], s.count(a))
    return s.replace(a, b, 1)

def patch_hub(s):
    # The online path must remain available even with blocked/failed SW/storage.
    a = s.index('function rpc(type,id){'); b = s.index('\nasync function refresh()', a)
    s = s[:a] + """function rpc(type,id){return new Promise((resolve,reject)=>{let ch,done=false;const finish=(err,value)=>{if(done)return;done=true;clearTimeout(timer);ch?.port1.close();err?reject(err):resolve(value)};const timer=setTimeout(()=>finish(Error('Bộ đệm chưa phản hồi. Vẫn có thể chơi trực tuyến.')),type==='DETAILS'?8000:120000);(async()=>{try{const sw=navigator.serviceWorker;if(!sw)throw Error('Trình duyệt không hỗ trợ tải offline');const worker=sw.controller||(await sw.getRegistration())?.active;if(done)return;if(!worker)throw Error('Bộ đệm chưa sẵn sàng');ch=new MessageChannel();ch.port1.onmessage=ev=>ev.data?.ok?finish(null,ev.data.value):finish(Error(ev.data?.error||'Không thể quản lý tài nguyên'));worker.postMessage({type,id},[ch.port2])}catch(err){finish(err)}})()})}""" + s[b:]
    # Status probes can finish between pointer-down and pointer-up. Only rebuild
    # the cards when the displayed state actually changes (including readiness).
    a=s.index('async function refresh(){'); b=s.index('\n',a)
    s=s[:a]+"""async function refresh(){const generation=++refreshGeneration;let next={},ready=false;try{const value=await rpc('DETAILS');if(value&&typeof value==='object'&&!Array.isArray(value)){next=value;ready=true}}catch{}if(generation!==refreshGeneration)return;const changed=ready!==workerReady||JSON.stringify(next)!==JSON.stringify(details);details=next;states=Object.fromEntries(Object.entries(next).map(([id,d])=>[id,d.ready]));workerReady=ready;if(changed)render()}"""+s[b:]
    a = s.index('async function launch(g){'); b = s.index('\nfunction card(', a)
    s = s[:a] + """async function launch(g){if(busy)return;if(!workerReady&&canDownload()){note('Đang mở trực tuyến; có thể tải offline sau.');enterGame(g);return}busy=true;render();try{await refresh()}finally{busy=false;render()}if(states[g.id]){if(g.preferLatestOnLaunch&&details[g.id]?.updateAvailable&&canDownload()&&workerReady)await task('UPDATE',g);if(states[g.id]){enterGame(g);return}}if(!canDownload()){note('Trò chơi chưa đủ tài nguyên offline. Hãy kết nối Internet.');return}if(workerReady){const ok=await task(details[g.id]?.needsRepair?'REPAIR':'INSTALL',g);if(ok&&states[g.id]){enterGame(g);return}}if(canDownload()){note('Không thể tải offline lúc này. Đang mở trực tuyến.');enterGame(g)}}""" + s[b:]
    for key in ('g.id','chosen.id','id'):
        old=f'busy||(!states[{key}]&&(!canDownload()||!workerReady))'
        new=f'busy||(!states[{key}]&&!canDownload())'
        assert old in s, key
        s=s.replace(old,new)
    s=s.replace("workerReady?'Chưa tải offline':'Đang kiểm tra bộ đệm'", "workerReady?'Chưa tải offline':canDownload()?'Chơi online · đang chuẩn bị offline':'Chưa xác minh offline'")
    s=s.replace("workerReady?'Chưa tải offline':'Đang kiểm tra tài nguyên'", "workerReady?'Chưa tải offline':canDownload()?'Có thể chơi online':'Chưa xác minh offline'")
    # Decorative CSS arrows must not become part of the actionable name.
    s=once(s,"$('gameDetailActions').replaceChildren(btn('Mở trò chơi','primary',()=>{gameDetail.close();launch(g)},busy||(!states[g.id]&&!canDownload())),btn('Thư viện game','secondary',()=>{gameDetail.close();manageGame(g)}));", "const openGame=btn('Mở trò chơi','primary',()=>{gameDetail.close();launch(g)},busy||(!states[g.id]&&!canDownload()));openGame.setAttribute('aria-label','Mở trò chơi');$('gameDetailActions').replaceChildren(openGame,btn('Thư viện game','secondary',()=>{gameDetail.close();manageGame(g)}));")
    s=once(s,".catch(err=>note('Không thể chuẩn bị offline: '+err.message))}else note('Trình duyệt không hỗ trợ chế độ offline.')", ".catch(()=>note('Chưa thể chuẩn bị offline. Bạn vẫn có thể chơi trực tuyến.'))}else note('Trình duyệt không hỗ trợ tải offline. Bạn vẫn có thể chơi trực tuyến.')")
    return s

def patch_sw(s):
    # The portable ZIP is optional, not an atomic dependency of the lobby.
    s=once(s, ",'xi-offline-kit.zip'", "")
    s=once(s, "const url=p=>new URL(p,scope).href;", "const url=p=>new URL(p,scope).href;\nconst kitPath='xi-offline-kit.zip';")
    anchor='function unavailable()'
    s=once(s,anchor,"""// Live resources are allowed only when no complete installed game exists.
// Verify exact published bytes and never mix an old installed game with new content.
async function liveVerified(path,expected){if(!expected)return null;try{const r=await fetch(new Request(url(path),{cache:'no-store'}));if(!r.ok||await digest(await r.clone().arrayBuffer())!==expected)return null;return r}catch{return null}}
async function getKit(req){let c,prior;try{c=await existing(shell);prior=await c?.match(url(kitPath));if(prior?.ok)return prior}catch{}try{const r=await fetch(req);if(r.ok&&c){try{await c.put(url(kitPath),r.clone())}catch{/* storage quota must not prevent download */}}return r}catch{return new Response('Bộ ZIP chưa được tải. Hãy kết nối Internet để tải.',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8'}})}}
"""+anchor)
    s=once(s,"if(!g&&!shellFiles.includes(path))return;e.respondWith", "if(path===kitPath){e.respondWith(getKit(req));return}if(!g&&!shellFiles.includes(path))return;e.respondWith")
    s=once(s,"const a=(await installed(g))[0];const r=await a?.c.match(url(path));return r||(req.mode==='navigate'?unavailable():new Response('Game resource unavailable',{status:503}))", "const a=(await installed(g).catch(()=>[]))[0];const r=a?await a.c.match(url(path)):await liveVerified(path,g.integrity?.[path]);return r||(req.mode==='navigate'?unavailable():new Response('Game resource unavailable',{status:503}))")
    s=once(s,"const c=await existing(shell);const r=await c?.match(url(path));if(path==='index.html'", "const c=await existing(shell).catch(()=>null);const cached=await Promise.resolve(c?.match(url(path))).catch(()=>null);const r=cached?.ok?cached:await liveVerified(path,XI_SHELL_INTEGRITY[path]);if(path==='index.html'")
    return s

def patch_tests(s):
    # Unit harness makes network resources return the same shipped bytes as production.
    s=once(s,"return new Response('network:'+r.url)","const p=r.url.slice(scope.length);if(p.endsWith(fail||'\\0'))throw Error('Network unavailable');return new Response(wrong&&p.endsWith(wrong)?'wrong version':readFileSync(new URL('../site/'+p,import.meta.url)))")
    old="test('portable offline kit is cached with the shell and remains downloadable without server',async()=>{const h=harness();await h.event('install');await h.event('activate');h.setOnline(false);const r=await h.event('fetch',{request:new Request(scope+'xi-offline-kit.zip')});assert.equal(r.status,200);assert.equal(Buffer.compare(Buffer.from(await r.arrayBuffer()),readFileSync(new URL('../site/xi-offline-kit.zip',import.meta.url))),0)});"
    new="""test('missing portable ZIP never blocks shell startup; explicit download remains available offline',async()=>{const h=harness();h.setFail('xi-offline-kit.zip');await h.event('install');await h.event('activate');assert(h.claimed());assert.equal((await h.rpc('STATUS')).value.legacy,true);assert(!h.maps.get(shellName(scope)).has(scope+'xi-offline-kit.zip'));h.setOnline(false);assert.equal((await h.event('fetch',{request:new Request(scope+'xi-offline-kit.zip')})).status,503);h.setOnline(true);h.setFail('');let r=await h.event('fetch',{request:new Request(scope+'xi-offline-kit.zip')});assert.equal(r.status,200);h.setOnline(false);r=await h.event('fetch',{request:new Request(scope+'xi-offline-kit.zip')});assert.equal(r.status,200);assert.equal(Buffer.compare(Buffer.from(await r.arrayBuffer()),readFileSync(new URL('../site/xi-offline-kit.zip',import.meta.url))),0)});
test('uninstalled games can play online with exact verified bytes; invalid or offline requests remain blocked',async()=>{const h=harness(),g=released.find(x=>x.id==='paradox');await h.event('install');await h.event('activate');const req=new Request(scope+g.entry);assert.equal((await h.rpc('STATUS')).value.paradox,false);let r=await h.event('fetch',{request:req});assert.equal(r.status,200);assert.equal(Buffer.compare(Buffer.from(await r.arrayBuffer()),readFileSync(new URL('../site/'+g.entry,import.meta.url))),0);assert.equal((await h.rpc('STATUS')).value.paradox,false);h.setWrong(g.entry);assert.equal((await h.event('fetch',{request:req})).status,503);h.setWrong('');h.setOnline(false);assert.equal((await h.event('fetch',{request:req})).status,503)});"""
    return once(s,old,new)

def main():
    run(sys.executable,'tools/verify-source.py','.')
    locked={p:h(p) for p in (SITE/'games').rglob('*') if p.is_file()}
    catpath=ROOT/'integration/games.json';cat=read(catpath);assert cat['hubVersion']=='1.35.8';cat['hubVersion']='1.35.9';write(catpath,cat)
    run('npm','run','catalog:build')
    p=SITE/'hub.js';p.write_text(patch_hub(p.read_text()));run('node','--check',str(p))
    p=SITE/'index.html';s=p.read_text();s=once(s,'Bộ nhớ PWA có thể bị xóa bởi thiết bị. Hãy giữ bản lưu và bộ game bên ngoài trình duyệt.','Bộ ZIP tải riêng khi cần, không làm chậm mở sảnh. Sau khi tải, giữ bộ game và bản lưu bên ngoài trình duyệt.');p.write_text(s)
    p=SITE/'sw.js';s=patch_sw(p.read_text());m=re.search(r'^const XI_SHELL_INTEGRITY=(.*?);$',s,re.M);assert m
    pins={name:h(SITE/name) for name in json.loads(m[1])};s=s[:m.start()]+'const XI_SHELL_INTEGRITY='+json.dumps(pins,separators=(',',':'))+';'+s[m.end():];p.write_text(s);run('node','--check',str(p))
    kit=SITE/'xi-offline-kit.zip';tmp=kit.with_suffix('.tmp')
    with zipfile.ZipFile(kit) as z: readme=z.read('README.txt')
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(SITE.rglob('*')):
            if p.is_file() and p not in (kit,tmp): z.write(p,p.relative_to(ROOT).as_posix())
        z.writestr('README.txt',readme)
    tmp.replace(kit)
    p=ROOT/'tests/worker.test.js';p.write_text(patch_tests(p.read_text()))
    for rel in ('tests/browser.py','tools/verify-source.py'):
        p=ROOT/rel;assert '1.35.8' in p.read_text();p.write_text(p.read_text().replace('1.35.8','1.35.9'))
    assert all(h(p)==digest for p,digest in locked.items()),'Existing games changed'
    run('npm','test')
    lockpath=ROOT/'source-lock.json'; lock=read(lockpath);lock['hubVersion']=cat['hubVersion']; lock['files']={p.relative_to(ROOT).as_posix():h(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p!=lockpath};write(lockpath,lock)
    run(sys.executable,'tools/verify-source.py','.')
    out=ROOT.with_suffix('.zip'); tmp=out.with_suffix('.tmp')
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(ROOT.rglob('*')):
            if p.is_file(): z.write(p,p.relative_to(ROOT).as_posix())
    tmp.replace(out)
    print('PASS Xi 1.35.9 online access, unchanged game files, save contract, source and release ZIP')

if __name__=='__main__': main()
