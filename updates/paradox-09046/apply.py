"""Apply the PARADOX S0.90.46 ARCANA stabilization after exact S0.90.44."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,tempfile,zipfile
ROOT=Path(sys.argv[1]).resolve();SITE=ROOT/'site';HERE=Path(__file__).resolve().parent
OLD='1.35.30';NEW='1.35.31';OLD_GAME='0.90.44';NEW_GAME='0.90.46'
INTEGRITY={'games/paradox/index.html':('ea6f4bc4e9b8ce7be625ed743e8148057155ad2fbddfc7047fe24cdd0b4d0006','6969da8d0397e80143d4cc603943cf2b140fe7e4ca68cd8f5b2c3c780416f86c')}
NEW_RESOURCES={'games/paradox/arcana.html': '37a4f9ba4aa6c438b65803b542985818c91ded7af5b6751162e427d1ee74f311', 'games/paradox/arcana-assets/chip.webp': 'ba124cd7eccb76c7e849334c04d262f520584770bfbfb864708177ce65b6efe0', 'games/paradox/arcana-assets/forest.webp': '7c5213207d2696d01fec053c260519f9b800371c622c3902073cdeab3bc4014f', 'games/paradox/arcana-assets/guardian0.webp': '0c9c09fcb7305edbe14e464cf090e39a3ebeb243a69082dbea57e782c829bd0d', 'games/paradox/arcana-assets/guardian1.webp': '4e9a2948fd32d153ee67092bcd962290335c3bdacf919ecbf78a961f1f56dfe5', 'games/paradox/arcana-assets/guardian2.webp': '3567e3538c6ee3fdd9561c164f4e24ab84c479cf9dff68318d291342db12658c', 'games/paradox/arcana-assets/guardian3.webp': 'a41a46b7950ebeaca46765e49c75a130c363e77fc28acb25c7c0f5411a5ba3c8', 'games/paradox/arcana-assets/guardian4.webp': '24162021252d1134e8db0379f3120f12d96aa8583c4419b76000184f847b8266', 'games/paradox/arcana-assets/guardian5.webp': '60414046cb270088b3efa1557f1e17f740078d52e2bf5c7a6b5f6de65b33bf77', 'games/paradox/arcana-assets/tut.webp': '0dff04d2d3bfdd793015416a3fb92cb41658de780fcfa7e6decb62795ed2be74'}
SAVE_KEYS=['xi:game:paradox:arcana:a1','xi:game:paradox:arcana:a1.recovery']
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
run(sys.executable,str(HERE/'change146/upgrade.py'),str(SITE/'games/paradox'))
for rel,(old,new) in INTEGRITY.items():assert h(SITE/rel)==new,(rel,h(SITE/rel))
assert all(h(SITE/k)==v for k,v in NEW_RESOURCES.items())
assert not any(k in game['files'] for k in NEW_RESOURCES)
game['files']+=sorted(NEW_RESOURCES);game['description']+=' ARCANA: hành trình chiến thuật bằng thẻ bài.'
# Explicit additive migration: retain every existing save field and key, add only the two registered ARCANA keys.
oldgame=next(x for x in oldbaseline if x['id']=='paradox')
assert oldgame['save']==game['save'] and not any(k in game['save']['keys'] for k in SAVE_KEYS)
game['save']['keys']+=SAVE_KEYS
migration=read(baselinepath);next(x for x in migration if x['id']=='paradox')['save']['keys']+=SAVE_KEYS
write(baselinepath,migration)
game['version']=NEW_GAME;cat['hubVersion']=NEW;write(catpath,cat)
# Reuse the exact ARCANA validator for imports, not a looser duplicate.
arcana=(SITE/'games/paradox/arcana.html').read_text()
defs=arcana[arcana.index('const H='):arcana.index('let selected=')]
validator=arcana[arcana.index('function validCard('):arcana.index('function failSave(')]
hub=SITE/'hub.js'
replace(hub,"if(k==='xi:game:paradox:music'){", "if(k==='xi:game:paradox:arcana:a1.recovery')continue;if(k==='xi:game:paradox:arcana:a1'){"+defs+validator+"let x;try{x=JSON.parse(v)}catch{}if(!valid(x))throw Error('Bản lưu ARCANA không hợp lệ');continue}if(k==='xi:game:paradox:music'){")
run('npm','run','catalog:build')
baseline=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {released} from './site/catalog.js';console.log(JSON.stringify(released.map(({id,version,entry,save,integrity})=>({id,version,entry,save,integrity}))));"],cwd=ROOT,text=True))
assert [x for x in baseline if x['id']!='paradox']==[x for x in oldbaseline if x['id']!='paradox']
old=next(x for x in oldbaseline if x['id']=='paradox');new=next(x for x in baseline if x['id']=='paradox')
assert new['save']=={**old['save'],'keys':old['save']['keys']+SAVE_KEYS} and new['entry']==old['entry'] and new['version']==NEW_GAME
assert all(new['integrity'][k]==(INTEGRITY[k][1] if k in INTEGRITY else v) for k,v in old['integrity'].items())
assert {k:v for k,v in new['integrity'].items() if k not in old['integrity']}==NEW_RESOURCES
write(baselinepath,baseline)
replace(SITE/'recover.html',f"const target='{OLD}';",f"const target='{NEW}';")
p=SITE/'sw.js';s=p.read_text();m=re.search(r'^const XI_SHELL_INTEGRITY=(.*?);$',s,re.M);assert m
pins={n:h(SITE/n) for n in json.loads(m[1])};p.write_text(s[:m.start()]+'const XI_SHELL_INTEGRITY='+json.dumps(pins,separators=(',',':'))+';'+s[m.end():])
run('node','--check',str(p))
replace(ROOT/'tests/browser.py',OLD,NEW);replace(ROOT/'tests/paradox29.test.js',OLD_GAME,NEW_GAME)
p=ROOT/'tools/verify-source.py';replace(p,OLD,NEW);replace(p,OLD_GAME,NEW_GAME)
(ROOT/'tests/paradox120.test.js').write_text((HERE/'contract.test.js').read_text())
(ROOT/'tests/arcana146.test.js').write_text((HERE/'arcana.test.js').read_text())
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
print('PASS S0.90.46 ARCANA A0.2, additive saves, unchanged Survival and other games',flush=True)

