"""Xi 1.35.10: recover an evicted shell without touching game saves."""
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


def patch_sw(s):
    # A live old worker must not strand users when Safari evicts its shell cache.
    # Only auto-activate over a missing/incomplete previous shell, and never while games are open.
    start="self.addEventListener('install',e=>"
    helpers="""async function noGameWindows(){return !(await self.clients.matchAll({type:'window',includeUncontrolled:true})).some(c=>{const u=new URL(c.url);return u.origin===root.origin&&u.pathname.startsWith(new URL('games/',scope).pathname)})}
async function brokenPriorShell(){if(!self.registration.active)return false;try{for(const k of await caches.keys()){if(k.startsWith('xi:'+scope+':shell:')&&k!==shell){const c=await caches.open(k);if((await c.match(url('index.html')))?.ok&&(await c.match(url('hub.js')))?.ok&&(await c.match(url('catalog-data.js')))?.ok)return false}}return true}catch{return false}}
"""
    s=once(s,start,helpers+start)
    s=once(s,"const prior=await existing(shell);const previousFoundation=", "const recover=await brokenPriorShell();const prior=await existing(shell);const previousFoundation=")
    s=once(s,"if(!prior)await caches.delete(shell);throw err}})()));","if(!prior)await caches.delete(shell);throw err}if(recover&&await noGameWindows())await self.skipWaiting()})()));")
    s=once(s,"if(type==='VERSION'){", "if(type==='RECOVER_SHELL'){const source=e.source?.url;if(!source||new URL(source).href.split('?')[0]!==url('recover.html'))throw Error('Invalid recovery client');if(!await noGameWindows())throw Error('Đóng các tab trò chơi trước khi khôi phục');await self.skipWaiting();value=true}else if(type==='VERSION'){")
    s=once(s,"new Response('Xi shell unavailable. Please reconnect and retry.',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8','Cache-Control':'no-store'}})", """new Response('<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Xi Universe — Khôi phục</title><body style="background:#101619;color:#fff;font:18px system-ui;padding:24px"><h1>Xi Universe</h1><p>Sảnh chưa tải được. Kết nối Internet rồi mở trang khôi phục.</p><p><a style="color:#b8ead7" href="'+url('recover.html')+'">Khôi phục sảnh Xi Universe</a></p><p>Không cần xóa dữ liệu hay bản lưu.</p></body></html>',{status:503,headers:{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'}})""")
    return s

UNIT_CASES = r"""
test('recovery activation is restricted to its own route and no active game windows',async()=>{const h=harness();await h.event('install');assert.equal(h.skipped(),0);assert.equal((await h.rpc('RECOVER_SHELL',null,{url:scope+'index.html'})).ok,false);assert.equal(h.skipped(),0);h.clients.push({url:scope+game.entry});assert.equal((await h.rpc('RECOVER_SHELL',null,{url:scope+'recover.html'})).ok,false);assert.equal(h.skipped(),0);h.clients.length=0;assert.equal((await h.rpc('RECOVER_SHELL',null,{url:scope+'recover.html'})).ok,true);assert.equal(h.skipped(),1)});
test('automatic emergency activation happens only with missing prior shell and no game window',async()=>{const oldShell='xi:'+scope+':shell:1.35.9',healthy=()=>new Map(['index.html','hub.js','catalog-data.js'].map(p=>[scope+p,new Response('prior')]));const a=harness({active:true,maps:new Map([[oldShell,healthy()]])});await a.event('install');assert.equal(a.skipped(),0);const b=harness({active:true,maps:new Map([[oldShell,new Map()]])});b.clients.push({url:scope+game.entry});await b.event('install');assert.equal(b.skipped(),0);const c=harness({active:true,maps:new Map([[oldShell,new Map()]])});await c.event('install');assert.equal(c.skipped(),1)});

test('evicted shell with current network bytes recovers, unusable shell has independent recovery link',async()=>{const h=harness();await h.event('install');await h.event('activate');h.maps.delete(shellName(scope));const req={method:'GET',url:scope,mode:'navigate'};let r=await h.event('fetch',{request:req});assert.equal(r.status,200);assert.equal(r.headers.get('X-Xi-Shell-Version'),globalThis.XI_CATALOG.HUB_VERSION);h.setOnline(false);r=await h.event('fetch',{request:req});assert.equal(r.status,503);assert.match(await r.text(),/recover\.html/);assert.equal(await h.event('fetch',{request:{method:'GET',url:scope+'recover.html',mode:'navigate'}}),undefined);assert((await h.rpc('STATUS')).value.legacy)});
"""

def main():
    run(sys.executable,'tools/verify-source.py','.')
    locked={p:h(p) for dir in ('games','learn') for p in (SITE/dir).rglob('*') if p.is_file()}
    catpath=ROOT/'integration/games.json';cat=read(catpath);assert cat['hubVersion']=='1.35.9';cat['hubVersion']='1.35.10';write(catpath,cat)
    run('npm','run','catalog:build')
    # Independent recovery route intentionally outside the shell worker's intercepted paths.
    (SITE/'recover.html').write_bytes((Path(__file__).parent/'recover.html').read_bytes())
    p=SITE/'sw.js';s=patch_sw(p.read_text());m=re.search(r'^const XI_SHELL_INTEGRITY=(.*?);$',s,re.M);assert m
    pins={name:h(SITE/name) for name in json.loads(m[1])};s=s[:m.start()]+'const XI_SHELL_INTEGRITY='+json.dumps(pins,separators=(',',':'))+';'+s[m.end():];p.write_text(s);run('node','--check',str(p))
    kit=SITE/'xi-offline-kit.zip';tmp=kit.with_suffix('.tmp')
    with zipfile.ZipFile(kit) as z: readme=z.read('README.txt')
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(SITE.rglob('*')):
            if p.is_file() and p not in (kit,tmp): z.write(p,p.relative_to(ROOT).as_posix())
        z.writestr('README.txt',readme)
    tmp.replace(kit)
    p=ROOT/'tests/foundation.test.js';t=p.read_text()
    t=once(t,"classic update path, no forced takeover","classic update path, takeover limited to guarded recovery")
    t=once(t,"assert(!sw.includes('skipWaiting'))","assert.equal(sw.match(/self\.skipWaiting\(\)/g).length,2);assert(sw.includes('if(recover&&await noGameWindows())await self.skipWaiting()'));assert(sw.includes(\"if(!await noGameWindows())throw Error('Đóng các tab trò chơi trước khi khôi phục');await self.skipWaiting()\"))")
    p.write_text(t)
    p=ROOT/'tests/worker.test.js';t=p.read_text()
    t=once(t,"version=game.version}={})","version=game.version,active=false}={})")
    t=once(t,"wrong='',claimed=false;","wrong='',claimed=false,skipped=0;")
    t=once(t,"registration:{scope},clients:","registration:{scope,active:active?{}:null},async skipWaiting(){skipped++},clients:")
    t=once(t,"async function rpc(type,id){let result;await event('message',{data:{type,id},ports:","async function rpc(type,id,source){let result;await event('message',{data:{type,id},source,ports:")
    t=once(t,"claimed:()=>claimed};","claimed:()=>claimed,skipped:()=>skipped};")
    p.write_text(t+UNIT_CASES)

    for rel in ('tests/browser.py','tools/verify-source.py'):
        p=ROOT/rel;assert '1.35.9' in p.read_text();p.write_text(p.read_text().replace('1.35.9','1.35.10'))
    assert all(h(p)==digest for p,digest in locked.items()),'Existing games changed'
    run('npm','test')
    lockpath=ROOT/'source-lock.json'; lock=read(lockpath);lock['hubVersion']=cat['hubVersion']; lock['files']={p.relative_to(ROOT).as_posix():h(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p!=lockpath};write(lockpath,lock)
    run(sys.executable,'tools/verify-source.py','.')
    out=ROOT.with_suffix('.zip'); tmp=out.with_suffix('.tmp')
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(ROOT.rglob('*')):
            if p.is_file(): z.write(p,p.relative_to(ROOT).as_posix())
    tmp.replace(out)
    print('PASS Xi 1.35.10 shell recovery, unchanged game files, save contract, source and release ZIP')

if __name__=='__main__': main()
