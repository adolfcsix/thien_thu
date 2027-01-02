"""S0.90.49: verified additive integration of S0.90.48 ARCANA A0.4, preservation fixes."""
from pathlib import Path
import hashlib,json,re,shutil,subprocess,sys,zipfile
ROOT=Path(sys.argv[1]).resolve();SITE=ROOT/'site';HERE=Path(__file__).resolve().parent;GAME=SITE/'games/paradox'
OLD='1.35.31';NEW='1.35.32';OLD_GAME='0.90.47';NEW_GAME='0.90.49'
PROFILE='xi:game:paradox:arcana:a1.profile.v1'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def run(*cmd):subprocess.run(cmd,cwd=ROOT,check=True)
def replace(p,a,b):
 s=p.read_text();assert a in s,(p,a);p.write_text(s.replace(a,b))
run(sys.executable,'tools/verify-source.py','.')
baselinepath=ROOT/'integration/release-baseline.json';oldbaseline=read(baselinepath)
catpath=ROOT/'integration/games.json';cat=read(catpath);assert cat['hubVersion']==OLD
game=next(x for x in cat['games'] if x['id']=='paradox');assert game['version']==OLD_GAME
old=next(x for x in oldbaseline if x['id']=='paradox')
assert old['integrity']['games/paradox/arcana.html']=='d873ff11ac0aadb62338eabcd68be094e652b639d70d72d0134a9d3df7e23d0f'
assert old['save']==game['save'] and PROFILE not in game['save']['keys']
payload=HERE/'payload';pins=read(HERE/'payload-sha256.json')
assert pins=={p.relative_to(payload).as_posix():h(p) for p in payload.rglob('*') if p.is_file()}
new_resources={'games/paradox/'+k:v for k,v in pins.items() if k!='arcana.html'}
assert not any(k in game['files'] for k in new_resources)
others={p:h(p) for sub in ('games','learn') for p in (SITE/sub).rglob('*') if p.is_file() and p!=GAME/'arcana.html'}
for k,v in pins.items():
 p=GAME/k;assert k=='arcana.html' or not p.exists(),p;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(payload/k,p);assert h(p)==v
game['files']+=sorted(new_resources);game['description']+=' Ba miền thời không, hành trang và hồ sơ hành trình ARCANA.'
game['save']['keys'].append(PROFILE)
migration=read(baselinepath);next(x for x in migration if x['id']=='paradox')['save']['keys'].append(PROFILE);write(baselinepath,migration)
game['version']=NEW_GAME;cat['hubVersion']=NEW;write(catpath,cat)
arcana=(GAME/'arcana.html').read_text()
defs=arcana[arcana.index('const H='):arcana.index('let profile=')]
defs="const SAVE='xi:game:paradox:arcana:a1';"+defs+arcana[arcana.index('const SUPPLIES='):arcana.index('function randomSupply(')]+arcana[arcana.index('function routeRows('):arcana.index('function total(')]
validator=arcana[arcana.index('function validCard('):arcana.index('function battleDefaults(')]
hub=SITE/'hub.js';s=hub.read_text()
a=s.index("if(k==='xi:game:paradox:arcana:a1.recovery')");b=s.index("if(k==='xi:game:paradox:music'){",a)
s=s[:a]+"if(k==='xi:game:paradox:arcana:a1.recovery')continue;if(k==='xi:game:paradox:arcana:a1'||k==='xi:game:paradox:arcana:a1.profile.v1'){"+defs+validator+"let x;try{x=JSON.parse(v)}catch{}if(!(k===SAVE?valid(x):validProfile(x)))throw Error('Bản lưu ARCANA không hợp lệ');continue}"+s[b:];hub.write_text(s)
run('npm','run','catalog:build')
baseline=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {released} from './site/catalog.js';console.log(JSON.stringify(released.map(({id,version,entry,save,integrity})=>({id,version,entry,save,integrity}))));"],cwd=ROOT,text=True))
assert [x for x in baseline if x['id']!='paradox']==[x for x in oldbaseline if x['id']!='paradox']
new=next(x for x in baseline if x['id']=='paradox')
assert new['save']=={**old['save'],'keys':old['save']['keys']+[PROFILE]} and new['entry']==old['entry'] and new['version']==NEW_GAME
assert all(new['integrity'][k]==(pins['arcana.html'] if k=='games/paradox/arcana.html' else v) for k,v in old['integrity'].items())
assert {k:v for k,v in new['integrity'].items() if k not in old['integrity']}==new_resources
write(baselinepath,baseline)
replace(SITE/'recover.html',f"const target='{OLD}';",f"const target='{NEW}';")
p=SITE/'sw.js';s=p.read_text();m=re.search(r'^const XI_SHELL_INTEGRITY=(.*?);$',s,re.M);assert m
pins2={n:h(SITE/n) for n in json.loads(m[1])};p.write_text(s[:m.start()]+'const XI_SHELL_INTEGRITY='+json.dumps(pins2,separators=(',',':'))+';'+s[m.end():])
run('node','--check',str(p))
replace(ROOT/'tests/browser.py',OLD,NEW);replace(ROOT/'tests/paradox29.test.js',OLD_GAME,NEW_GAME)
p=ROOT/'tools/verify-source.py';replace(p,OLD,NEW);replace(p,OLD_GAME,NEW_GAME)
(ROOT/'tests/paradox120.test.js').write_text((HERE/'contract.test.js').read_text())
(ROOT/'tests/arcana146.test.js').write_text((HERE/'arcana.test.js').read_text())
assert all(h(p)==digest for p,digest in others.items()),'Other game resource changed'
run('npm','test')
kit=SITE/'xi-offline-kit.zip';tmp=kit.with_suffix('.tmp')
with zipfile.ZipFile(kit) as z:readme=z.read('README.txt')
with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(SITE.rglob('*')):
  if p.is_file() and p not in (kit,tmp):z.write(p,p.relative_to(ROOT).as_posix())
 z.writestr('README.txt',readme)
tmp.replace(kit)
lockpath=ROOT/'source-lock.json';lock=read(lockpath);lock['hubVersion']=NEW;lock['games']['paradox']=NEW_GAME
lock['files']={p.relative_to(ROOT).as_posix():h(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p!=lockpath};write(lockpath,lock)
run(sys.executable,'tools/verify-source.py','.')
out=ROOT.with_suffix('.zip');tmp=out.with_suffix('.tmp')
with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(ROOT.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(ROOT).as_posix())
tmp.replace(out)
print('PASS S0.90.49 ARCANA A0.4.1, additive profile, unchanged Survival and other games',flush=True)
