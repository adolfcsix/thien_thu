"""Publish PARADOX Early Access through Xi's managed game catalog."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

root = Path(sys.argv[1]).resolve()
site = root / 'site'
src = Path(__file__).resolve().parent

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new, 1)

subprocess.run([sys.executable, 'tools/verify-source.py', '.'], cwd=root, check=True)
protected = {p: sha(p) for p in (site / 'games').rglob('*') if p.is_file()}
payload = (
    (src / 'prefix.txt').read_bytes()
    + b''.join((src.parent / 'paradox-023' / f'atlas-{i:03}.txt').read_bytes() for i in range(24))
    + b'\n'
    + b''.join((src / f'suffix-{i:03}.txt').read_bytes() for i in range(9))
)
assert len(payload) == 9298663
assert hashlib.sha256(payload).hexdigest() == '875622969f30cdb00040220ed307e6aabb0386c80cacea6ac189b9a89c3c5c60'

# Adopt the preview saves once without overwriting an imported managed save.
namespace = 'xi:game:paradox:'
enums = {
    'paradox-amb34': ['on', 'off'],
    'paradox-character40': ['tut'],
    'paradox-ch1': ['1'],
    'paradox-intro10': ['1'],
    'paradox-perf11': ['auto', '30', '60', 'ultra'],
    'paradox-sound27': ['on', 'off'],
    'paradox-time19': ['relaxed', 'challenge'],
}
keys = sorted([*enums, 'paradox-butterfly17', 'paradox-chapter10',
               'paradox-trials41', 'paradox-mill18', 'paradox-mystery15', 'paradox-relic14', 'paradox-secrets16'])
sys.path.insert(0, str(src.parent / 'paradox-039'))
from build import upgrade

html = upgrade(payload.decode('utf-8'), src, once)
html = once(html, 'PARADOX · V0.39 · Devil’s Paradox', 'PARADOX · V0.39.1 · Devil’s Paradox')
storage_keys = set(re.findall(r"""localStorage\.[gs]etItem\(['"](paradox-[\w-]+)['"]""", html))
assert storage_keys == set(keys), storage_keys
for key in keys:
    html, count = re.subn(r"(['\"])" + re.escape(key) + r"\1", lambda m: m[1] + namespace + key + m[1], html)
    assert count > 0
migration = f"""<script>(()=>{{
  const ns={json.dumps(namespace)},keys={json.dumps(keys)},marker=ns+'preview-migration-v2';
  try {{
    if(localStorage.getItem(marker)!==null)return;
    for(const key of keys){{
      const value=localStorage.getItem(key);
      if(value!==null&&localStorage.getItem(ns+key)===null)localStorage.setItem(ns+key,value);
    }}
    localStorage.setItem(marker,'1');
  }}catch{{}}
}})();</script>"""
html = once(html, '</head>', migration + '<link rel="stylesheet" href="music.css"></head>')
rain = """let b=document.createElement('button');b.textContent=weather?'Tắt mưa':'Bật mưa';b.onclick=()=>{weather=!weather;b.textContent=weather?'Tắt mưa':'Bật mưa';invalidate()};$('extra').append(b);"""
html = once(html, rain, '')
html = once(html, '</body>', '<script src="music.js"></script></body>')
entry = 'games/paradox/index.html'
game = site / entry
game.parent.mkdir()
game.write_text(html, encoding='utf-8')
audio_files = ['music.js', 'music.css', 'paradox-theme.mp3']
for name in audio_files:
    shutil.copyfile(src / 'audio' / name, game.parent / name)
assert sha(game.parent / 'paradox-theme.mp3') == '71ad9ec667f27a4ea1d4c2a9e2b5816bceeb6d8901d8cc3286a7181ab4c4f576'
subprocess.run(['node', '--check', str(game.parent / 'music.js')], check=True)
for script in re.findall(r'<script[^>]*>(.*?)</script>', html, re.S):
    subprocess.run(['node', '--check', '-'], input=script, text=True, check=True)

# Old bookmarks go to the managed card. Previously downloaded previews can still open offline.
preview = site / 'preview/paradox'
preview.mkdir(parents=True)
(preview / 'index.html').write_text(
    '<!doctype html><html lang="vi"><meta charset="utf-8"><title>PARADOX · Xi Universe</title>'
    '<meta http-equiv="refresh" content="0; url=../../?game=paradox">'
    '<a href="../../?game=paradox">Mở PARADOX trên Xi Universe</a></html>\n', encoding='utf-8',
)
(preview / 'sw.js').write_text("""const scope=self.registration.scope;
const entry=new URL('index.html',scope).href;
const cache='xi:paradox-preview:'+scope+':0.38-ea1';
self.addEventListener('install',event=>event.waitUntil(self.skipWaiting()));
self.addEventListener('activate',event=>event.waitUntil(self.clients.claim()));
self.addEventListener('fetch',event=>{
  const url=new URL(event.request.url);
  if(event.request.mode!=='navigate'||![scope,entry].includes(url.origin+url.pathname))return;
  event.respondWith((async()=>{
    try{return await fetch(event.request,{cache:'no-store'})}
    catch(error){
      const saved=await caches.match(entry,{cacheName:cache});
      if(saved)return saved;
      throw error;
    }
  })());
});
""", encoding='utf-8')
subprocess.run(['node', '--check', str(preview / 'sw.js')], check=True)

cover = src / 'cover.webp'
assert sha(cover) == '9c8baa97ba1b39e7ebad545e2bd815c2b04c7e44231dda51cf6565b6c81cd29e'
shutil.copyfile(cover, site / 'assets/paradox-cover.webp')
meta = root / 'integration/games.json'
catalog = json.loads(meta.read_text(encoding='utf-8'))
assert catalog['hubVersion'] == '1.35.1'
catalog['hubVersion'] = '1.35.6'
catalog['games'].append(dict(
    id='paradox', title='PARADOX', subtitle='Nghịch lý thời gian · Early Access',
    genre='Giải đố · Phiêu lưu', description='Cùng Tút qua 28 thử thách Khám phá và 21 màn Vượt màn.',
    badge='Early Access', preferLatestOnLaunch=True, status='released', version='0.39.1', offline=True, runtime='static-web', contract=1,
    entry=entry, returnToHub='../../', cover='assets/paradox-cover.webp',
    save=dict(namespace=namespace, keys=[namespace + key for key in [*keys, 'music']]),
    files=[entry, *(f'games/paradox/{name}' for name in audio_files)],
))
write_json(meta, catalog)
subprocess.run(['npm', 'run', 'catalog:build'], cwd=root, check=True)
baseline = root / 'integration/release-baseline.json'
write_json(baseline, json.loads(subprocess.check_output(
    ['node', '--input-type=module', '-e',
     "import {released} from './site/catalog.js';"
     "console.log(JSON.stringify(released.map(({id,version,entry,save,integrity})=>({id,version,entry,save,integrity}))));"],
    cwd=root, text=True)))

p = site / 'hub.js'
hub = p.read_text(encoding='utf-8')
hub = once(hub, "e('span','cover-label','Đang phát hành')", "e('span','cover-label',g.badge||'Đang phát hành')")
hub = once(hub, "if(states[g.id]){enterGame(g);return}",
           "if(states[g.id]){if(g.preferLatestOnLaunch&&details[g.id]?.updateAvailable&&canDownload()&&workerReady)"
           "await task('UPDATE',g);if(states[g.id])enterGame(g);return}")

# PARADOX participates in the normal grid and library, while the carousel stays at five.
hub = once(hub, 'let featuredId=null,spotPaused=false,spotTimer=null;', """const spotlightIds=['legacy','cubiq','block-nova','feather-fury','ky-vien'];
const spotlightGames=spotlightIds.map(id=>released.find(g=>g.id===id)).filter(Boolean);
let featuredId=null,spotPaused=false,spotTimer=null;""")
hub = once(hub, 'return released.find(g=>g.id===featuredId)||released.find(g=>g.id===recent[0])||released[0]',
           'return spotlightGames.find(g=>g.id===featuredId)||spotlightGames.find(g=>g.id===recent[0])||spotlightGames[0]')
hub = once(hub, 'const i=released.indexOf(featuredGame());if(i<0)return;featuredId=released[(i+delta+released.length)%released.length].id',
           'const i=spotlightGames.indexOf(featuredGame());if(i<0)return;featuredId=spotlightGames[(i+delta+spotlightGames.length)%spotlightGames.length].id')
hub = once(hub, 'return released.length>1&&!spotPaused', 'return spotlightGames.length>1&&!spotPaused')
hub = once(hub, "(released.indexOf(chosen)+1)+' / '+released.length", "(spotlightGames.indexOf(chosen)+1)+' / '+spotlightGames.length")
hub = once(hub, "for(const g of released){const b=btn('','spot-dot'", "for(const g of spotlightGames){const b=btn('','spot-dot'")
hub = once(hub, "for(const [id,label] of categories){",
           "if(new URLSearchParams(location.search).get('game')==='paradox')$('gameSearch').value='PARADOX';\nfor(const [id,label] of categories){")
guide_start = hub.index('const GAME_GUIDES=') + len('const GAME_GUIDES=')
guide_end = hub.index(';\nfunction fillGameGuide', guide_start)
guides = json.loads(hub[guide_start:guide_end])
guides['paradox'] = [
    ['Mục tiêu', 'Dẫn Tút qua các thử thách và khám phá bí ẩn ở làng, rừng và bến phà.'],
    ['Điều khiển', 'Dùng cần ảo hoặc phím WASD và phím mũi tên để di chuyển. Chạm nút tương tác khi đứng gần vật thể.'],
    ['Vượt màn', 'Mở Cài đặt → Vượt màn để chọn thử thách. Di chuyển trái, phải và nhảy. Khi gặp bẫy, bạn hồi sinh tại điểm hồi sinh gần nhất.'],
    ['Vòng thời gian', 'Dùng Quay ngược để bóng vọng lặp lại hành động của lượt trước. Phối hợp với bóng vọng để giữ công tắc và mở lối.'],
]
hub = hub[:guide_start] + json.dumps(guides, ensure_ascii=False, separators=(',', ':')) + hub[guide_end:]
save_start = hub.index('function validateSaves')
hub = hub[:save_start] + once(hub[save_start:], "const enums={",
    "if(k==='xi:game:paradox:music'){let m;try{m=JSON.parse(v)}catch{}"
    "if(typeof m?.enabled!=='boolean'||!Number.isFinite(m?.volume)||m.volume<0||m.volume>1)throw Error('Cài đặt nhạc PARADOX không hợp lệ');continue}"
    "if(k==='xi:game:paradox:paradox-relic14'){let relics;try{relics=JSON.parse(v)}catch{}"
    "if(!Array.isArray(relics)||relics.some(i=>!Number.isInteger(i)||i<0))throw Error('Bản lưu di vật PARADOX không hợp lệ');continue}"
    "const enums={" + ','.join(json.dumps(namespace + k) + ':' + json.dumps(v) for k, v in enums.items()) + ",")
p.write_text(hub, encoding='utf-8')
subprocess.run(['node', '--input-type=module', '--check', '-'], input=hub, text=True, check=True)

with (site / 'hub.css').open('a', encoding='utf-8') as styles:
    styles.write("""
/* Fixed five-item carousel: deliberate rows, never random flex wrapping. */
#spotlightControls.spot-controls:not([hidden]){display:grid;grid-template-columns:44px auto 44px auto;justify-content:center;align-items:center;gap:4px 8px;margin:8px 0 16px}
#spotlightControls #spotDots{grid-column:1/-1;grid-row:1;flex-wrap:nowrap;justify-self:center;display:flex;gap:0}
#spotlightControls #spotPrev{grid-column:1;grid-row:2}
#spotlightControls #spotIndex{grid-column:2;grid-row:2;text-align:center;white-space:nowrap}
#spotlightControls #spotNext{grid-column:3;grid-row:2}
#spotlightControls #spotPause{grid-column:4;grid-row:2;white-space:nowrap}
#spotDots .spot-dot{width:44px;min-width:44px;min-height:44px}
@media(min-width:700px){#spotlightControls.spot-controls:not([hidden]){grid-template-columns:44px auto auto 44px auto}#spotlightControls #spotPrev{grid-row:1;grid-column:1}#spotlightControls #spotDots{grid-row:1;grid-column:2}#spotlightControls #spotIndex{grid-row:1;grid-column:3}#spotlightControls #spotNext{grid-row:1;grid-column:4}#spotlightControls #spotPause{grid-row:1;grid-column:5}}
""")

p = site / 'sw.js'
worker = once(p.read_text(encoding='utf-8'), "+':learn-0161-theme3';", ";")
p.write_text(worker, encoding='utf-8')
subprocess.run([sys.executable, str(src.parent / 'shell-stability/guard.py'), str(site)], check=True)

kit = site / 'xi-offline-kit.zip'
with zipfile.ZipFile(kit) as archive:
    readme = archive.read('README.txt')
kit_worker = (site / 'sw.js').read_text(encoding='utf-8').replace(",'xi-offline-kit.zip'", '')
with zipfile.ZipFile(kit, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
    for path in sorted(site.rglob('*')):
        if path.is_file() and path != kit:
            name = path.relative_to(root).as_posix()
            if path == site / 'sw.js':
                archive.writestr(name, kit_worker)
            else:
                archive.write(path, name)
    archive.writestr('README.txt', readme)

p = root / 'tests/browser.py'
test = p.read_text(encoding='utf-8')
test = once(test, ":learn-0161-theme3'}", "'}").replace("1.35.1", "1.35.6")
test = once(test, "'traffic-loop','xivora-world']", "'traffic-loop','xivora-world','paradox']")
test = once(test, 'XI_CATALOG.games.length===9', 'XI_CATALOG.games.length===10')
test = once(test, "#featured article').length===9", "#featured article').length===10")
test = once(test, "dims=[1536,1024] if gid=='xivora-world' else [960,540]",
            "dims={'xivora-world':[1536,1024],'paradox':[1200,675]}.get(gid,[960,540])")
p.write_text(test.replace('nine ', 'ten ').replace('nine-game', 'ten-game'), encoding='utf-8')

p = root / 'tests/foundation.test.js'
test = once(p.read_text(encoding='utf-8'), '"traffic-loop","xivora-world"]', '"traffic-loop","xivora-world","paradox"]')
p.write_text(once(test, 'games.length,9', 'games.length,10').replace('nine ', 'ten '), encoding='utf-8')

p = root / 'tests/integration.test.js'
test = once(p.read_text(encoding='utf-8'), ".length,10)});", ".length,11)});")
p.write_text(once(test, ".length,9)});", ".length,10)});"), encoding='utf-8')

p = root / 'tools/verify-source.py'
check = once(p.read_text(encoding='utf-8'), "'xivora-world':'0.146'}", "'xivora-world':'0.146','paradox':'0.39.1'}")
p.write_text(once(check, "'1.35.1'", "'1.35.6'"), encoding='utf-8')
assert all(sha(path) == digest for path, digest in protected.items()), 'An approved game was changed'
lock_path = root / 'source-lock.json'
lock = json.loads(lock_path.read_text(encoding='utf-8'))
lock['hubVersion'] = catalog['hubVersion']
lock['games']['paradox'] = '0.39.1'
lock['files'] = {path.relative_to(root).as_posix(): sha(path) for path in sorted(root.rglob('*'))
                 if path.is_file() and path != lock_path}
write_json(lock_path, lock)
subprocess.run(['npm', 'test'], cwd=root, check=True)
subprocess.run([sys.executable, 'tools/verify-source.py', '.'], cwd=root, check=True)
with zipfile.ZipFile(root.parent / 'release.zip', 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
    for path in sorted(root.rglob('*')):
        if path.is_file():
            archive.write(path, path.relative_to(root).as_posix())
print('PASS PARADOX managed catalog, preview save migration, offline kit and unchanged approved games.')
