"""Apply the PARADOX S0.90.34 apothecary and character gallery overlay after verified S0.90.30."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,tempfile,zipfile
ROOT=Path(sys.argv[1]).resolve();SITE=ROOT/'site';HERE=Path(__file__).resolve().parent
OLD='1.35.16';NEW='1.35.20';OLD_GAME='0.90.30';NEW_GAME='0.90.34'
INTEGRITY={
 'games/paradox/index.html':('ea6f4bc4e9b8ce7be625ed743e8148057155ad2fbddfc7047fe24cdd0b4d0006','ea6f4bc4e9b8ce7be625ed743e8148057155ad2fbddfc7047fe24cdd0b4d0006'),
 'games/paradox/survival.html':('3a111d30ee9f1065540bd55b38d401ac3d2bb018e9d0e8803bc0757fee05640f','44c3b4b0864cd8a16bf022b7fcaf54959a8e81fd0c08b40179e75ed6129ef73e')}
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def run(*cmd):subprocess.run(cmd,cwd=ROOT,check=True)
def replace(p,a,b):
 s=p.read_text();assert a in s,(p,a);p.write_text(s.replace(a,b))
run(sys.executable,'tools/verify-source.py','.')
for rel,(old,new) in INTEGRITY.items():assert h(SITE/rel)==old,(rel,h(SITE/rel))
others={p:h(p) for sub in ('games','learn') for p in (SITE/sub).rglob('*') if p.is_file() and p.relative_to(SITE).as_posix() not in INTEGRITY}
baselinepath=ROOT/'integration/release-baseline.json';oldbaseline=read(baselinepath)
catpath=ROOT/'integration/games.json';cat=read(catpath);assert cat['hubVersion']==OLD
game=next(x for x in cat['games'] if x['id']=='paradox');assert game['version']==OLD_GAME
run(sys.executable,str(HERE.parent/'paradox-09032/change131/upgrade.py'),str(SITE/'games/paradox'))
run(sys.executable,str(HERE.parent/'paradox-09032/change132/upgrade.py'),str(SITE/'games/paradox'))
run(sys.executable,str(HERE.parent/'paradox-09033/change133/upgrade.py'),str(SITE/'games/paradox'))
run(sys.executable,str(HERE/'change134/upgrade.py'),str(SITE/'games/paradox'))
for rel,(old,new) in INTEGRITY.items():assert h(SITE/rel)==new,(rel,h(SITE/rel))
game['version']=NEW_GAME;cat['hubVersion']=NEW;write(catpath,cat)
run('npm','run','catalog:build')
baseline=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {released} from './site/catalog.js';console.log(JSON.stringify(released.map(({id,version,entry,save,integrity})=>({id,version,entry,save,integrity}))));"],cwd=ROOT,text=True))
assert [x for x in baseline if x['id']!='paradox']==[x for x in oldbaseline if x['id']!='paradox']
old=next(x for x in oldbaseline if x['id']=='paradox');new=next(x for x in baseline if x['id']=='paradox')
assert old['save']==new['save'] and new['entry']==old['entry'] and new['version']==NEW_GAME
assert all(new['integrity'][k]==(INTEGRITY[k][1] if k in INTEGRITY else v) for k,v in old['integrity'].items())
write(baselinepath,baseline)
replace(SITE/'recover.html',f"const target='{OLD}';",f"const target='{NEW}';")
p=SITE/'sw.js';s=p.read_text();m=re.search(r'^const XI_SHELL_INTEGRITY=(.*?);$',s,re.M);assert m
pins={n:h(SITE/n) for n in json.loads(m[1])};p.write_text(s[:m.start()]+'const XI_SHELL_INTEGRITY='+json.dumps(pins,separators=(',',':'))+';'+s[m.end():])
run('node','--check',str(p))
replace(ROOT/'tests/browser.py',OLD,NEW);replace(ROOT/'tests/paradox29.test.js',OLD_GAME,NEW_GAME)
p=ROOT/'tools/verify-source.py';replace(p,OLD,NEW);replace(p,OLD_GAME,NEW_GAME)
(ROOT/'tests/paradox120.test.js').write_text((HERE/'contract.test.js').read_text())
kit=SITE/'xi-offline-kit.zip';tmp=kit.with_suffix('.tmp')
with zipfile.ZipFile(kit) as z:readme=z.read('README.txt')
with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(SITE.rglob('*')):
  if p.is_file() and p not in (kit,tmp):z.write(p,p.relative_to(ROOT).as_posix())
 z.writestr('README.txt',readme)
tmp.replace(kit)
assert all(h(p)==digest for p,digest in others.items()),'Other game resource changed'
run('npm','test')
lockpath=ROOT/'source-lock.json';lock=read(lockpath);lock['hubVersion']=NEW;lock['games']['paradox']=NEW_GAME
lock['files']={p.relative_to(ROOT).as_posix():h(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p!=lockpath};write(lockpath,lock)
run(sys.executable,'tools/verify-source.py','.')
out=ROOT.with_suffix('.zip');tmp=out.with_suffix('.tmp')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(ROOT.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(ROOT).as_posix())
tmp.replace(out)
print('PASS S0.90.34 apothecary and character gallery overlay, exact host + child, unchanged other games and backward-compatible saves',flush=True)
