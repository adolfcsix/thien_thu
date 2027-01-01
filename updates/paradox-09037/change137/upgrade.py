from pathlib import Path
import hashlib,sys,re,base64
root=Path(__file__).resolve().parent
p=Path(sys.argv[1])/'survival.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='e38bfc5cc51dd383230104ca6ebda7437424a772bf9df098c350b9cdc41dae99'
s=p.read_text()
def one(a,b):
 global s
 assert s.count(a)==1,(a[:160],s.count(a))
 s=s.replace(a,b)
def section(a,b,filename):
 global s
 i=s.index(a);j=s.index(b,i);s=s[:i]+(root/filename).read_text()+'\n'+s[j:]
s=s.replace('S0.90.36','S0.90.37')
# Original painted concept art compressed for offline. No additional image downloads.
art=(root/'expedition.b64').read_text().strip()
raw=base64.b64decode(art,validate=True);assert len(raw)<80000 and raw[:4]==b'RIFF' and raw[8:12]==b'WEBP'
s,n=re.subn(r"(--lobbyScene122:url\(')data:image/png;base64,[A-Za-z0-9+/=]+('\))",lambda m:m[1]+'data:image/webp;base64,'+art+m[2],s);assert n==1
one('<style id="conditionStyle133">','<style id="lobbyStudio137">'+(root/'lobby.css').read_text()+'</style><style id="conditionStyle133">')
one('<span id="lobbyPhase132"></span></div>','<span id="lobbyPhase132"></span></div><div class="seasonRibbon137"><span id="lobbySeasonDay137"></span><span id="lobbySeasonMeterTrack137" class="seasonTrack137" role="progressbar" aria-label="Tiến độ mùa" aria-valuemin="0" aria-valuemax="7" aria-valuenow="0"><span id="lobbySeasonMeter137"></span></span></div>')
one('Hồ sơ và thế giới riêng','Bản lưu riêng từng nhân vật')
for label,glyph in [('Sổ hành trình','▤'),('Chuẩn bị mùa','☀'),('Hướng dẫn','?'),('Hành trang','▣')]:
 a='<span class="lobbyLinkTitle29">'+label+'</span>'
 one(a,'<span class="lobbyLinkTitle29"><span class="entryIcon137" aria-hidden="true">'+glyph+'</span>'+label+'</span>')
one('<div class="codexControls124"><input','<section id="gearWorkshop137" hidden aria-labelledby="gearTitle137"><header><h2 id="gearTitle137">Trang bị đang mang</h2><p>Dự trù sửa toàn bộ tại bàn thợ (đồ cơ bản) hoặc lò hắc tinh. Chỉ sửa khi vào thế giới và đến đúng trạm.</p></header><div id="gearSlots137"></div><div id="gearBudget137" aria-label="Vật liệu sửa cần có"></div></section><div class="codexControls124"><input')
one("const day=Math.floor(s.t/DAY),idx=World99.ordinal(s)%4;$('lobbySeason124')","const day=Math.floor(s.t/DAY),idx=World99.ordinal(s)%4,seasonDay=day%7+1;$('lobbySeasonDay137').textContent='Ngày '+seasonDay+'/7 của mùa';$('lobbySeasonMeter137').style.width=(seasonDay/7*100)+'%';$('lobbySeasonMeterTrack137').setAttribute('aria-valuenow',String(seasonDay));$('lobbySeason124')")
# Keep presentation read-only and only populate workshop when the gear codex is active.
one('function codexRender124(){\n profileRender125();',(root/'workshop.js').read_text()+'\nfunction codexRender124(){\n profileRender125();gearWorkshop137();')
one("function lobbyInit124(){\n $('lobbyCodexTab124')","function lobbyInit124(){\n initWorkshop137();$('lobbyCodexTab124')")
# The research/forge repair now uses the established interaction contact pose, instead of instant result.
section('function repairQuote(k=selected){','function repairHUD(){','repair.js')
one("if(e.kind==='bench114')return benchCommit114(e);","if(e.kind==='bench114')return benchCommit114(e);\n  if(e.kind==='repair137')return repairCommit137(e);")
one("bench114:[.31,.54],care114:","bench114:[.31,.54],repair137:[.31,.54],care114:")
one("['fuel','bench114','homeFuel114','door114'].includes(q.kind)","['fuel','bench114','repair137','homeFuel114','door114'].includes(q.kind)")
one("'penOutput113','bench114','care114','homeFuel114','door114']);","'penOutput113','bench114','repair137','care114','homeFuel114','door114']);")
one("'penOutput113','bench114','care114','door114'].includes(q.kind)","'penOutput113','bench114','repair137','care114','door114'].includes(q.kind)")
one("e.kind==='maintenance'?'#d9b882'","['maintenance','repair137','bench114'].includes(e.kind)?'#d9b882'")
# Show the specific station when accessible; keep the same UI action paths.
one("q.near?'Cần '+names[q.mat]+' · có '+q.available+'/'+q.units","q.near?q.station+' · '+names[q.mat]+' '+q.available+'/'+q.units")
# Fix minor ambiguous description in the world menu; no duplicate settings or save controls.
one("craft:[['Hong khô & bảo quản'","craft:[['Bảo trì trang bị','Mở Sổ tay → Trang bị ở sảnh để kiểm tra độ bền và vật liệu sửa. Trong thế giới, mở Túi đồ → Trang bị, chọn món và đến gần trạm sửa phù hợp. Bàn thợ hiệu quả hơn cho đồ cơ bản. Sửa tại thời điểm thao tác chạm trạm, không mất nguyên liệu khi thao tác bị hủy hoặc lưu thất bại.'],['Hong khô & bảo quản'")
tmp=p.with_suffix('.tmp');tmp.write_text(s);tmp.replace(p);print(hashlib.sha256(p.read_bytes()).hexdigest())
