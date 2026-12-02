"""F1.34.16: integrate the accepted standalone Shadow Blade build."""
from pathlib import Path
from form_techniques import install
import gzip,hashlib,json,re,shutil,subprocess,sys,tempfile,zipfile
root=Path(sys.argv[1]).resolve();site=root/'site';src=Path(__file__).resolve().parent
target=site/'games/huyen-anh/index.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write_json(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def once(s,a,b):
    assert s.count(a)==1,(a[:100],s.count(a))
    return s.replace(a,b)
protected={p:sha(p) for p in (site/'games').rglob('*') if p.is_file() and p!=target}
# Exact accepted standalone build, before adding the Xi save namespace and sảnh return.
raw=gzip.decompress((src/'shadow-blade-265.6.html.gz').read_bytes())
assert len(raw)==3947445 and hashlib.sha256(raw).hexdigest()=='da21b30bb2de46e05bac92cde3c5a08b465a295bd49a8ce28ba76b7fe5af1d9a'
s=install(raw.decode('utf-8'));ns='xi:game:huyen-anh:'
oldkeys=['ha-world-v'+str(i) for i in range(29,36)]+['ha-world-v35-backup','ha-control62','ha-soft66','ha-sound67']
extra=['ha-quality157','ha-quick-dock241','ha-pin247']
keys=oldkeys+extra
for k in sorted(keys,key=len,reverse=True):
    s,n=re.subn(r"(['\"])" + re.escape(k) + r"\1",lambda m:m[1]+ns+k+m[1],s)
    if k!='ha-world-v35-backup':assert n>0,k
assert "key29='xi:game:huyen-anh:ha-world-v35'" in s and "backupKey29=key29+'-backup'" in s
s=once(s,"'ha-boss-original-v109:'","'xi:game:huyen-anh:ha-boss-original-v109:'")
s=once(s,"'huyen-anh-original208'","'xi:game:huyen-anh:original208'")
# Never overwrite Xi progress with standalone progress. Migrate only absent keys.
migration='<script>(()=>{try{const ns='+json.dumps(ns)+',keys='+json.dumps(keys)+',flag=ns+"migration-v2";if(localStorage.getItem(flag)===null){const hasXi=keys.filter(k=>k.startsWith("ha-world-")).some(k=>localStorage.getItem(ns+k)!==null);for(const k of keys){if(k.startsWith("ha-world-")&&hasXi)continue;if(localStorage.getItem(ns+k)===null){const v=localStorage.getItem(k);if(v!==null)localStorage.setItem(ns+k,v)}}localStorage.setItem(ns+"migration-v1","1");localStorage.setItem(flag,"1")}}catch{}for(const event of ["gesturestart","gesturechange","gestureend"])document.addEventListener(event,e=>e.preventDefault(),{passive:false});document.addEventListener("touchmove",e=>{if(e.touches.length>1)e.preventDefault()},{passive:false})})();</script>'
s=once(s,'width=device-width, initial-scale=1, viewport-fit=cover','width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover')
s=once(s,'</head>',migration+'<style id="xi-ha-layout">#xi-return{min-height:44px;white-space:nowrap;flex:none}#xi-return-note{font-size:12px;color:#ffcc9e;flex-basis:100%}#record66 footer{flex-wrap:wrap}#launch83 #xi-return{width:100%}html{overscroll-behavior:none}</style></head>')
s=once(s,'</body>','<script>'+(src/'return.js').read_text(encoding='utf-8')+'</script></body>')
target.write_text(s,encoding='utf-8')
with tempfile.TemporaryDirectory() as tmp:
    for i,code in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
        p=Path(tmp)/f'script-{i}.js';p.write_text(code,encoding='utf-8');subprocess.run(['node','--check',str(p)],check=True)
p=root/'integration/games.json';d=json.loads(p.read_text(encoding='utf-8'));assert d['hubVersion']=='1.32.0';d['hubVersion']='1.34.16'
g=next(x for x in d['games'] if x['id']=='huyen-anh')
assert g['version']=='0.82.3' and g['title']=='SHADOW BLADE' and g['save']['keys']==[ns+k for k in oldkeys]
g.update(version='0.265.16',subtitle='Boss và hình thái chuyển thể',description='53 hình thái cho 6 chủng tộc, có tạo hình SS3 và SS4 riêng cho Vegeta, Gogeta và Vegito. Dung hợp Nail/Kami, hai chế độ lõi của Số 18, các dạng Frieza thời Namek, Golden và Black. Có chiêu riêng cho từng hình thái và hợp thể, Quả Cầu Khinh Khí mới hoạt ảnh và Đại Viên có tạo hình mới. Cập nhật tạo hình chibi cho Boss và hình thái dựa trên mẫu nguyên tác. Chơi offline.')
g['save']['keys'] += [ns+k for k in extra]
write_json(p,d)
# The only save-contract migration is additive: retain all previous keys, namespace and entry.
p=root/'integration/release-baseline.json';baseline=json.loads(p.read_text(encoding='utf-8'))
old=next(x for x in baseline if x['id']=='huyen-anh')
assert old['save']['keys']==[ns+k for k in oldkeys] and old['entry']==g['entry']
old['save']['keys'] += [ns+k for k in extra]
write_json(p,baseline)
p=site/'hub.js';h=p.read_text(encoding='utf-8')
anchor="if(k==='xi:game:huyen-anh:ha-soft66')"
validators="""if(k==='xi:game:huyen-anh:ha-pin247'){if(!['true','false'].includes(v))throw Error('Tùy chọn Chiêu không hợp lệ');continue}if(k==='xi:game:huyen-anh:ha-quality157'){if(!['low','medium','high'].includes(v))throw Error('Chất lượng hình ảnh không hợp lệ');continue}if(k==='xi:game:huyen-anh:ha-quick-dock241'){let x;try{x=JSON.parse(v)}catch{}if(!x||typeof x!=='object'||Array.isArray(x)||Object.entries(x).some(([k,a])=>!/^[0-5]:[01]$/.test(k)||!Array.isArray(a)||a.length!==2||a.some(i=>i!==null&&(!Number.isInteger(i)||i<0||i>9))))throw Error('Kỹ năng nhanh không hợp lệ');continue}"""
h=once(h,anchor,validators+anchor)
h=h.replace('111 bản đồ','418 bản đồ')
p.write_text(h,encoding='utf-8')
subprocess.run(['node','--check',str(p)],check=True)
# Use the user's selected landscape image, not a generated replacement.
# Proportional center crop only (1536x952 -> 960x540); no stretching or repainting.
from PIL import Image,ImageOps
cover=src/'user-selected-background.jpg'
with Image.open(cover) as im:
    assert im.size==(1536,952)
    artwork=ImageOps.fit(im.convert('RGB'),(960,540),Image.Resampling.LANCZOS,centering=(.5,.5))
    artwork.save(site/'assets/huyen-anh-cover.webp','WEBP',quality=94,method=6)
with Image.open(site/'assets/huyen-anh-cover.webp') as im:
    assert im.size==(960,540) and im.format=='WEBP'
# Replace only lobby artwork. The seven game packages remain byte-for-byte intact.
cover_dir=src.parent/'lobby-covers'
for game in d['games']:
    if game['id']=='huyen-anh':
        continue
    old_cover=site/game['cover']
    name=f"{game['id']}-cover.webp"
    source=cover_dir/name
    with Image.open(source) as image:
        assert image.format=='WEBP' and image.size==(960,540),name
    game['cover']=f'assets/{name}'
    dest=site/game['cover']
    shutil.copyfile(source,dest)
    if old_cover!=dest:
        old_cover.unlink()
write_json(root/'integration/games.json',d)
css=site/'hub.css'
css.write_text(css.read_text(encoding='utf-8')+'\n.featured[data-game-id="huyen-anh"] .cover-art{object-position:center}\n',encoding='utf-8')
subprocess.run(['node','tools/catalog.mjs','--write'],cwd=root,check=True)
subprocess.run([sys.executable,str(src.parent/'shell-stability'/'guard.py'),str(site)],check=True)
# Keep current offline ZIP and all other games, regenerate only its contents and catalog hashes.
kit=site/'xi-offline-kit.zip'
with zipfile.ZipFile(kit) as z:readme=z.read('README.txt')
with zipfile.ZipFile(kit,'w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(site.rglob('*')):
        if not f.is_file() or f==kit:continue
        name='site/'+f.relative_to(site).as_posix()
        if f.name=='sw.js':z.writestr(name,f.read_text().replace(",'xi-offline-kit.zip'",""))
        else:z.write(f,name)
    z.writestr('README.txt',readme)
assert all(sha(p)==v for p,v in protected.items())
# Update only affected expectations in the already-frozen release tests.
p=root/'tests/foundation.test.js';p.write_text(once(p.read_text(encoding='utf-8'),"assert.equal(g.version,'0.82.3')","assert.equal(g.version,'0.265.16')"),encoding='utf-8')
p=root/'tests/browser.py';t=p.read_text(encoding='utf-8').replace('F1.32','F1.34').replace('1.32.0','1.34.16').replace('0.82.3','0.265.16')
t=once(t,"assert page.evaluate('atlasMaps.length')==111","assert page.evaluate('atlasMaps.length')==418\n   assert page.evaluate('HuyenAnhGame.version')=='265'")
t=once(t,"page.locator('#mode29').click()","page.locator('#launchStart83').click()")
t=once(t,"for gid in ('feather-fury','ky-vien','garden-through-time','huyen-anh','traffic-loop'):", "for gid in ids:")
t=once(t,"cover='assets/'+gid+('-cover.webp' if gid=='huyen-anh' else '-cover.svg')", "cover='assets/'+gid+'-cover.webp'")
t=t.replace('PASS five versioned offline cover artworks','PASS eight versioned offline cover artworks')

t=t.replace("page.locator('#xi-return').click();page.locator('#discover h2').wait_for()", "page.locator('#fieldMenu83').click();page.locator('#xi-return').click();page.locator('#discover h2').wait_for()") if False else t
# Replace Huyen Anh block only; other games also use #xi-return.
a=t.index('   # Huyen Anh:');b=t.index('   # Traffic Loop:',a)
q=t[a:b].replace("page.locator('#xi-return').wait_for()","page.locator('#xi-return').wait_for(state='attached')")
q=q.replace("page.locator('#xi-return').click();page.locator('#discover h2').wait_for()","page.locator('#fieldMenu83').click();page.locator('#xi-return').click();page.locator('#discover h2').wait_for()")
# A second genuine gameplay session can advance the world clock and mob positions.
# Preserve the full durable player record on reopen/return, and compare the exact
# most recent committed checkpoint across cache removal/reinstallation.
needle="   assert page.evaluate('(k)=>localStorage.getItem(k)',normal_key)==normal_save\n   before_ha=rpc(page,'DETAILS')['value']"
replacement="""   assert page.evaluate('(k)=>localStorage.getItem(k)',normal_key)==normal_save
   latest=page.evaluate('(k)=>localStorage.getItem(k)',ha+'ha-world-v35')
   prior,current=json.loads(saved),json.loads(latest)
   # A fresh v265 save can omit these defaults until it is decoded once.
   prior.setdefault('developer265',False)
   prior.setdefault('profiles265',{})
   prior.setdefault('origin269',prior['race'])
   prior.setdefault('training269',{})
   assert {k:v for k,v in prior.items() if k!='world56'}=={k:v for k,v in current.items() if k!='world56'},'durable player progress changed on reopen'
   assert prior['world56']['id']==current['world56']['id']
   assert current['world56']['time']>=prior['world56']['time']
   assert prior['arsenal']['gold']==current['arsenal']['gold']==567
   assert prior['world56']['x']==current['world56']['x']
   saved=latest
   before_ha=rpc(page,'DETAILS')['value']"""
q=once(q,needle,replacement)
t=t[:a]+q+t[b:];p.write_text(t,encoding='utf-8')
p=root/'tools/verify-source.py';p.write_text(p.read_text(encoding='utf-8').replace('1.32.0','1.34.16').replace('0.82.3','0.265.16'),encoding='utf-8')
p=root/'README.md';p.write_text(p.read_text(encoding='utf-8').replace('F1.32','F1.34')+'\nSHADOW BLADE 0.265.16 preserves Xi saves and includes 53 forms across six races, Golden and Black Frieza, new combat techniques and updated home mentors.\n',encoding='utf-8')
# Freeze the verified catalog as the new baseline, then verify all source bytes.
baseline=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import('./site/catalog.js').then(({released})=>console.log(JSON.stringify(released.map(({id,version,entry,save,integrity})=>({id,version,entry,save,integrity})),null,2)))"],cwd=root,text=True))
write_json(root/'integration/release-baseline.json',baseline)
subprocess.run(['npm','test'],cwd=root,check=True)
lock={'format':'xi-source-lock-v1','hubVersion':'1.34.16','games':{x['id']:x['version'] for x in baseline},'files':{p.relative_to(root).as_posix():sha(p) for p in sorted(root.rglob('*')) if p.is_file() and p.name!='source-lock.json'}}
write_json(root/'source-lock.json',lock)
subprocess.run([sys.executable,'tools/verify-source.py','.'],cwd=root,check=True)
with zipfile.ZipFile(root.parent/'release.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in sorted(root.rglob('*')):
        if p.is_file():
            info=zipfile.ZipInfo(p.relative_to(root).as_posix(),date_time=(2020,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)
print('PASS F1.34 exact SHADOW BLADE 0.265.16, additive scoped saves, menu return, regenerated offline kit, seven protected game modules')
