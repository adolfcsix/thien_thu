from pathlib import Path
import json,hashlib,re,zipfile,shutil,subprocess,sys
root=Path(sys.argv[1]).resolve(); source=Path(sys.argv[2]).resolve(); cover=Path(sys.argv[3]).resolve(); site=root/'site'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def once(s,a,b):
 assert s.count(a)==1,(a,s.count(a));return s.replace(a,b,1)
assert sha(source)=='640a242f001c10123f2781931761602846e3ede3c4127ad94232bf8bce9295cb'
assert sha(cover)=='f206b3595fb9f0e7aa445aacdf7e582c3a1a0ef2b249531c789f9e6f3f86b6ba', 'Original cover SHA-256 mismatch'
subprocess.run([sys.executable,'tools/verify-source.py','.'],cwd=root,check=True)
protected={p:sha(p) for p in (site/'games').rglob('*') if p.is_file()}
ns='xi:game:xivora-world:';keys=['xi-island-life-v01','xivora-palette55','xivora-blueprints57'];s=source.read_text(encoding='utf8');assert 'const REVIEW128=false' in s
for key in keys:
 s,n=re.subn(r"(['\"])"+re.escape(key)+r"\1",lambda m:m[1]+ns+key+m[1],s);assert n>0
migration='<script>(()=>{try{const ns='+json.dumps(ns)+',keys='+json.dumps(keys)+',flag=ns+"migration-v1";if(localStorage.getItem(flag)===null){for(const k of keys){if(localStorage.getItem(ns+k)===null){const v=localStorage.getItem(k);if(v!==null)localStorage.setItem(ns+k,v)}}localStorage.setItem(flag,"1")}}catch{}})();</script>'
s=once(s,'</head>',migration+'</head>')
ret="""<script>(()=>{const before=menu;menu=function(id){before(id);if(id==='settings'&&$('modal').classList.contains('on')){const b=document.createElement('button');b.id='xi-return';b.className='primary';b.textContent='Về sảnh Xi';b.onclick=()=>{if(save()||confirm('Chưa lưu được tiến trình. Bạn vẫn muốn về sảnh?'))location.assign('../../')};$('content').append(b)}}})();</script>"""
s=once(s,'</body>',ret+'</body>')
entry='games/xivora-world/index.html';target=site/entry;target.parent.mkdir(exist_ok=False);target.write_text(s,encoding='utf8');shutil.copyfile(cover,site/'assets/xivora-world-cover.jpg')
for i,code in enumerate(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)):
 p=root.parent/f'xivora-script-{i}.js';p.write_text(code);subprocess.run(['node','--check',str(p)],check=True);p.unlink()
meta=root/'integration/games.json';d=json.loads(meta.read_text());old_version=d['hubVersion'];assert old_version in ('1.34.10','1.34.15','1.34.16') and len(d['games'])==8
d['hubVersion']='1.35.1';d['games'].append(dict(id='xivora-world',title='XIVORA World',subtitle='Open World · Trải nghiệm thử',genre='Thế giới mở · Mô phỏng đời sống',description='Khám phá Vân Sơn, xây dựng, khai thác tài nguyên, bay và lặn tìm cổ vật. Người chơi mới nhận 1 tỷ sao. Ảnh bìa minh họa.',status='released',version='0.146',offline=True,runtime='static-web',contract=1,entry=entry,returnToHub='../../',cover='assets/xivora-world-cover.jpg',save=dict(namespace=ns,keys=[ns+k for k in keys]),files=[entry]));write(meta,d)
p=site/'hub.js';h=p.read_text(encoding='utf8');a=h.index('const GAME_GUIDES=')+len('const GAME_GUIDES=');b=h.index(';\nfunction fillGameGuide',a);guides=json.loads(h[a:b]);guides['xivora-world']=[['Mục tiêu','Tự khám phá thế giới và xây dựng cuộc sống riêng.'],['Điều khiển','Dùng cần tròn để di chuyển, vuốt màn hình để xoay camera; tương tác với vật thể gần. Khi lặn, nút nổi và lặn điều chỉnh độ sâu.'],['Tài nguyên','Khai thác, chế tạo và xây dựng; tài nguyên rắn phục hồi theo thời gian.'],['Tiến trình','Người chơi mới nhận 1 tỷ sao một lần. Lưu trên thiết bị. Về sảnh Xi trong Cài đặt.']];h=h[:a]+json.dumps(guides,ensure_ascii=False,separators=(',',':'))+h[b:]
anchor='for(const [k,v] of entries){';pos=h.index(anchor,h.index('function validateSaves'))+len(anchor);h=h[:pos]+"""if(k==='xi:game:xivora-world:xivora-blueprints57'){let x;try{x=JSON.parse(v)}catch{}if(!Array.isArray(x)||x.length>8||x.some(a=>!a||typeof a.name!=='string'||a.name.length>40||!Array.isArray(a.l)))throw Error('Mẫu xây dựng XIVORA không hợp lệ');continue}if(k==='xi:game:xivora-world:xi-island-life-v01'){let x;try{x=JSON.parse(v)}catch{}if(!x||typeof x!=='object'||Array.isArray(x)||!Number.isSafeInteger(x.coins)||x.coins<0)throw Error('Bản lưu XIVORA không hợp lệ');continue}"""+h[pos:];p.write_text(h,encoding='utf8')
subprocess.run(['npm','run','catalog:build'],cwd=root,check=True)
bl=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import('./site/catalog.js').then(({released})=>console.log(JSON.stringify(released.map(({id,version,entry,save,integrity})=>({id,version,entry,save,integrity})))) )"],cwd=root,text=True));write(root/'integration/release-baseline.json',bl)
p=site/'sw.js';sw=p.read_text();m=re.search(r'const XI_SHELL_INTEGRITY=(\{.*?\});',sw);integrity=json.loads(m.group(1));integrity['assets/xivora-world-cover.jpg']='';integrity={k:sha(site/k) for k in integrity};sw=sw[:m.start(1)]+json.dumps(integrity,separators=(',',':'))+sw[m.end(1):];p.write_text(sw)
kit=site/'xi-offline-kit.zip'
with zipfile.ZipFile(kit) as z:readme=z.read('README.txt')
with zipfile.ZipFile(kit,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(site.rglob('*')):
  if f.is_file() and f!=kit:
   n=f.relative_to(root).as_posix();z.writestr(n,sw.replace(",'xi-offline-kit.zip'",'').encode() if f==p else f.read_bytes())
 z.writestr('README.txt',readme)
p=root/'tests/foundation.test.js';t=p.read_text().replace('eight approved games','nine approved games').replace('only eight playable games','only nine playable games').replace('"traffic-loop"]','"traffic-loop","xivora-world"]').replace('games.length,8','games.length,9');p.write_text(t)
p=root/'tests/integration.test.js';t=p.read_text().replace(".length,8)});",".length,9)});",1);t=t.replace("assert.equal(c.games.filter(g=>g.status==='released').length,9)});\ntest('planned", "assert.equal(c.games.filter(g=>g.status==='released').length,10)});\ntest('planned",1);p.write_text(t)
p=root/'tools/verify-source.py';t=p.read_text().replace(repr(old_version),"'1.35.1'").replace("'traffic-loop':'1.0.1'}","'traffic-loop':'1.0.1','xivora-world':'0.146'}");p.write_text(t)
p=root/'tests/browser.py';t=p.read_text().replace(old_version,'1.35.1').replace("'huyen-anh','traffic-loop']","'huyen-anh','traffic-loop','xivora-world']").replace('XI_CATALOG.games.length===8','XI_CATALOG.games.length===9').replace("querySelectorAll('#featured article').length===8","querySelectorAll('#featured article').length===9")
t=t.replace("cover='assets/'+gid+'-cover.webp'","cover='assets/xivora-world-cover.jpg' if gid=='xivora-world' else 'assets/'+gid+'-cover.webp'\n     dims=[1536,1024] if gid=='xivora-world' else [960,540]")
t=t.replace('([gid,cover])=>','([gid,cover,dims])=>').replace('el.naturalWidth===960&&el.naturalHeight===540','el.naturalWidth===dims[0]&&el.naturalHeight===dims[1]').replace('arg=[gid,cover],','arg=[gid,cover,dims],')
t=t.replace('eight released titles','nine released titles').replace('eight versioned offline cover artworks','nine versioned offline cover artworks').replace('eight public manuals','nine public manuals').replace('eight-game discovery','nine-game discovery')
anchor='   # Exercise real import UI and verify rejected data cannot replace saved values.'
smoke='''   # XIVORA: first launch, save, offline reload, return and no duplicate grant.
   hub_viewport=page.viewport_size
   page.set_viewport_size({'width':844,'height':390})
   ctx.set_offline(True)
   page.goto(url+'games/xivora-world/index.html',wait_until='domcontentloaded')
   page.wait_for_function('typeof st!=="undefined" && st.coins===1000000000')
   page.evaluate('st.coins-=120;save();menu("settings")')
   page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   page.goto(url+'games/xivora-world/index.html',wait_until='domcontentloaded')
   assert page.evaluate('st.coins')==999999880
   page.evaluate('menu("settings")');page.locator('#xi-return').click();page.locator('#discover h2').wait_for()
   ctx.set_offline(False)
   page.set_viewport_size(hub_viewport)
   print('PASS XIVORA one-time balance, offline reload and return',flush=True)
'''
t=once(t,anchor,smoke+anchor);p.write_text(t)
assert all(sha(p)==v for p,v in protected.items())
lock={'format':'xi-source-lock-v1','hubVersion':'1.35.1','games':{x['id']:x['version'] for x in bl},'files':{p.relative_to(root).as_posix():sha(p) for p in sorted(root.rglob('*')) if p.is_file() and p.name!='source-lock.json'}};write(root/'source-lock.json',lock)
subprocess.run(['npm','test'],cwd=root,check=True);subprocess.run([sys.executable,'tools/verify-source.py','.'],cwd=root,check=True)
print('PASS: eight existing games byte-identical; XIVORA catalogue, cover, save namespace, return, offline kit.')
with zipfile.ZipFile(root.parent/'release.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(root.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(root).as_posix())
