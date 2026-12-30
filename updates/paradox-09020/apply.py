"""Verified exact S0.90.21 Survival overlay. Never modify other game resources or storage keys."""
from pathlib import Path
import gzip, hashlib, json, re, subprocess, sys, zipfile

ROOT = Path(sys.argv[1]).resolve()
SITE = ROOT / 'site'
HERE = Path(__file__).resolve().parent
REL = 'games/paradox/survival.html'
OLD_SHA = '9ec7f6038016b7eaf59bd94f6aea01caef315826c0d1cb5ab7fc44b4942b9e17'
BASE_HTML_SHA = '1be0662e34898edd49797c37b98e6daac057fe7a859681bf1a5de4e2e9bcf4f7'
HTML_SHA = 'fd487b7a7b9eed4ef9631f44b4bb41405ce0e66589737d7bec0199c14696b513'
ZIP_SHA = '55f6c7b34e720cb8418921b8f02290ef12e05d85e382e31a19d7bb06e60e762f'

def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def digest(b): return hashlib.sha256(b).hexdigest()
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def write(p, v): p.write_text(json.dumps(v, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
def run(*cmd): subprocess.run(cmd, cwd=ROOT, check=True)
def once(t, a, b):
    assert t.count(a) == 1, (a[:120], t.count(a))
    return t.replace(a, b, 1)

def payload():
    paths=sorted(HERE.glob('survival.gz.part*'))
    assert [p.name for p in paths]==[f'survival.gz.part{i:03}' for i in range(44)]
    packed=b''.join(p.read_bytes() for p in paths)
    assert len(packed)==19746087 and digest(packed)==ZIP_SHA
    raw=gzip.decompress(packed)
    assert len(raw)==26637798 and digest(raw)==BASE_HTML_SHA
    # Preserve the verified compressed candidate; deterministically apply only the
    # first-playable-frame wildlife initialization fix and version labels.
    html=raw.decode('utf-8')
    html=once(html,'<title>PARADOX · S0.90.20 · Survival Release Candidate</title>','<title>PARADOX · S0.90.21 · Survival Stability Preview</title>')
    html=once(html,'function lobbyStart98(){if(s.dead)',"""// Populate the current encounter before the first playable frame. No simulation time is advanced.
function initWildlife121(){if(underground())refreshCaveWild();else refreshWild()}
function lobbyStart98(){if(s.dead)""")
    html=once(html,"delete document.documentElement.dataset.lobby98;resize();hud();storageHUD();draw();start()}","delete document.documentElement.dataset.lobby98;initWildlife121();resize();hud();storageHUD();draw();start()}")
    html=once(html,"version:'S0.90.20'};qualityLabel()","version:'S0.90.21'};qualityLabel()")
    html=once(html,"lobbyInit98();if(!lobbyOpen98){resize();draw();","lobbyInit98();if(!lobbyOpen98){if(!s.dead)initWildlife121();resize();draw();")
    raw=html.encode('utf-8')
    assert len(raw)==26638026 and digest(raw)==HTML_SHA
    return raw

def main():
    run(sys.executable, 'tools/verify-source.py', '.')
    game=SITE/REL
    assert h(game)==OLD_SHA
    old_game_hashes={p:h(p) for sub in ('games','learn') for p in (SITE/sub).rglob('*') if p.is_file() and p!=game}
    catpath=ROOT/'integration/games.json';cat=read(catpath)
    assert cat['hubVersion']=='1.35.10'
    g=next(x for x in cat['games'] if x['id']=='paradox')
    assert g['version']=='0.90.0' and REL in g['files']
    save_contract=json.dumps(g['save'],ensure_ascii=False,sort_keys=True)
    old_baseline=read(ROOT/'integration/release-baseline.json')
    old=next(x for x in old_baseline if x['id']=='paradox')
    assert old['version']=='0.90.0' and old['integrity'][REL]==OLD_SHA and old['save']==g['save']
    raw=payload()
    game.write_bytes(raw)
    g['version']='0.90.21'
    cat['hubVersion']='1.35.11'
    write(catpath,cat)
    run('npm','run','catalog:build')
    # First validate with the prior baseline, then pin the new coherent snapshot.
    baseline=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {released} from './site/catalog.js';console.log(JSON.stringify(released.map(({id,version,entry,save,integrity})=>({id,version,entry,save,integrity}))));"],cwd=ROOT,text=True))
    new=next(x for x in baseline if x['id']=='paradox')
    assert new['integrity'][REL]==HTML_SHA and json.dumps(new['save'],ensure_ascii=False,sort_keys=True)==save_contract
    assert all(new['integrity'][k]==v for k,v in old['integrity'].items() if k!=REL)
    assert [x for x in baseline if x['id']!='paradox']==[x for x in old_baseline if x['id']!='paradox']
    write(ROOT/'integration/release-baseline.json',baseline)
    # Recovery is intentionally outside the worker scope interception. Keep its
    # required controller version synchronized with the assembled catalog.
    recover=SITE/'recover.html'
    recover.write_text(once(recover.read_text(),"const target='1.35.10';","const target='1.35.11';"),encoding='utf-8')
    # Re-pin shell bytes only; no change to service-worker update/activation policy.
    p=SITE/'sw.js';s=p.read_text()
    m=re.search(r'^const XI_SHELL_INTEGRITY=(.*?);$',s,re.M);assert m
    pins={name:h(SITE/name) for name in json.loads(m[1])}
    p.write_text(s[:m.start()]+'const XI_SHELL_INTEGRITY='+json.dumps(pins,separators=(',',':'))+';'+s[m.end():])
    run('node','--check',str(p))
    # Version expectations must match the actual new catalog, not the previous release.
    p=ROOT/'tests/browser.py';s=p.read_text();assert '1.35.10' in s;p.write_text(s.replace('1.35.10','1.35.11'))
    p=ROOT/'tests/paradox29.test.js';p.write_text(once(p.read_text(),"assert.equal(g.version,'0.90.0')","assert.equal(g.version,'0.90.21')"))
    p=ROOT/'tools/verify-source.py';p.write_text(p.read_text().replace("'1.35.10'","'1.35.11'").replace("'paradox':'0.90.0'","'paradox':'0.90.21'"))
    # Exact overlay contract and JS syntax check in the assembled release.
    check=ROOT/'tests/paradox120.test.js'
    check.write_text((HERE/'contract.test.js').read_text())
    kit=SITE/'xi-offline-kit.zip';tmp=kit.with_suffix('.tmp')
    with zipfile.ZipFile(kit) as z: readme=z.read('README.txt')
    with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(SITE.rglob('*')):
            if p.is_file() and p not in (kit,tmp): z.write(p,p.relative_to(ROOT).as_posix())
        z.writestr('README.txt',readme)
    tmp.replace(kit)
    assert all(h(p)==digest for p,digest in old_game_hashes.items()),'Another game or original PARADOX mode changed'
    run('npm','test')
    lockpath=ROOT/'source-lock.json';lock=read(lockpath)
    lock['hubVersion']=cat['hubVersion'];lock['games']['paradox']=g['version']
    lock['files']={p.relative_to(ROOT).as_posix():h(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p!=lockpath}
    write(lockpath,lock)
    run(sys.executable,'tools/verify-source.py','.')
    out=ROOT.with_suffix('.zip');tmp=out.with_suffix('.tmp')
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(ROOT.rglob('*')):
            if p.is_file(): z.write(p,p.relative_to(ROOT).as_posix())
    tmp.replace(out)
    print('PASS S0.90.21 exact bytes, original modes, save contract, tests and offline package',flush=True)

if __name__=='__main__':main()
