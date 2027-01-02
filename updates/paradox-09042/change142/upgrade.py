"""S0.90.42: world-first Trailhead menu. Only the verified lobby presentation and navigation change."""
from pathlib import Path
import hashlib,re,sys
root=Path(sys.argv[1]);path=root/'survival.html'
raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='dc01d0d7a42e945e27eddf4f4c1576dfbd15a3f8cd73d82322a8beb515c2ccb9'
s=raw.decode('utf-8').replace('S0.90.41','S0.90.42')
def one(old,new):
 global s
 assert s.count(old)==1,old[:140]
 s=s.replace(old,new,1)
begin=s.index('<style id="lobbyLayout140">');end=s.index('</style>',begin)+len('</style>')
one(s[begin:end],'<style id="lobbyLayout140">\n'+(Path(__file__).parent/'lobby.css').read_text()+'</style>')
one('<h2>Nhân vật</h2><span>Bản lưu riêng từng nhân vật</span>','<h2>Chọn nhân vật</h2><span>Bản lưu riêng</span>')
old='<button id="lobbyPlay98" class="lobbyPlay98" aria-describedby="lobbyStatus98">Bắt đầu hành trình</button><p id="lobbyStatus98"'
new='<button id="lobbyPlay98" class="lobbyPlay98" aria-describedby="lobbyStatus98">Bắt đầu hành trình</button><div class="worldRoutes142" role="group" aria-label="Quản lý thế giới"><button type="button" id="lobbyArchive142" aria-controls="worldStorage123">Bản lưu <span aria-hidden="true">›</span></button><button type="button" id="lobbyNewWorld142" aria-controls="worldCreate99">Tạo thế giới <span aria-hidden="true">+</span></button></div><p id="lobbyStatus98"'
one(old,new)
oldjs=" $('lobbyPrepare29').onclick=()=>{lobbySet98('world','plan');$('worldPlanTab99').focus({preventScroll:true})};"
newjs=oldjs+"\n $('lobbyArchive142').onclick=()=>{lobbySet98('world','storage');$('worldStorageTab123').focus({preventScroll:true})};\n $('lobbyNewWorld142').onclick=()=>{lobbySet98('world','create');$('worldCreateTab99').focus({preventScroll:true})};"
one(oldjs,newjs)
def scripts(x):return re.findall(r'<script\b[^>]*>(.*?)</script>',x,re.S|re.I)
# Every script byte outside the version string and new event-driven routes must remain unchanged.
assert scripts(s)==scripts(raw.decode().replace('S0.90.41','S0.90.42').replace(oldjs,newjs))
assert len(scripts(s))==37
assert s.count('id="lobbyLayout140"')==1
assert s.count('id="lobbyArchive142"')==s.count('id="lobbyNewWorld142"')==1
path.write_bytes(s.encode('utf-8'))
