"""Modernize the verified S0.90.40 Survival lobby without touching simulation or saves."""
from pathlib import Path
import hashlib,re,sys
root=Path(sys.argv[1]);path=root/'survival.html'
raw=path.read_bytes();assert hashlib.sha256(raw).hexdigest()=='0866aadd120436213dd7d64f4e7ef585d209e3a536186d93ada67e35eb15e521'
s=raw.decode('utf-8').replace('S0.90.40','S0.90.41')
def one(old,new):
 global s
 assert s.count(old)==1,old[:120]
 s=s.replace(old,new,1)
# Retain the single authoritative final layout style ID, replacing the whole stylesheet.
begin=s.index('<style id="lobbyLayout140">');end=s.index('</style>',begin)+len('</style>')
one(s[begin:end],'<style id="lobbyLayout140">\n'+(Path(__file__).parent/'lobby.css').read_text()+'</style>')
# Keep the original embedded character portraits intact, but present the forms alongside names,
# not over the artwork. This leaves room for taller images and a useful readable identity row.
pattern=r'<div class="rolePortrait134"><span class="roleForm134">([^<]+)</span>(<img src="data:image/[^"]+" alt="">)</div><div class="roleBody134"><strong>([^<]+)</strong>'
s,n=re.subn(pattern,lambda m:'<div class="rolePortrait134">'+m[2]+'</div><div class="roleBody134"><div class="roleIdentity141"><strong>'+m[3]+'</strong><span class="roleForm134">'+m[1]+'</span></div>',s)
assert n==2,n
# An unobtrusive actual journey meter uses the same value as the existing textual counter.
one('<small id="lobbyJourneyLabel124">0/3 phần thưởng</small></span></button>', '<small id="lobbyJourneyLabel124">0/3 phần thưởng</small></span><span class="journeyTrack141" aria-hidden="true"><span id="lobbyJourneyMeter141"></span></span></button>')
one("$('lobbyJourney98').textContent=journeyCount()+'/12 mốc';","const count141=Math.max(0,Math.min(12,journeyCount()));$('lobbyJourney98').textContent=count141+'/12 mốc';$('lobbyJourneyMeter141').style.width=(count141/12*100)+'%';")
# Vertical and horizontal arrow keys support the same focus-only roster navigation.
old="for(const [i,b] of cards.entries()){b.onclick=()=>lobbySwitch98(b.dataset.character);b.onkeydown=e=>{if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;e.preventDefault();const n=e.key==='Home'?0:e.key==='End'?cards.length-1:(i+(e.key==='ArrowLeft'?cards.length-1:1))%cards.length;cards[n].focus({preventScroll:true});cards[n].scrollIntoView({block:'nearest',inline:'nearest'});}}"
new="for(const [i,b] of cards.entries()){b.onclick=()=>lobbySwitch98(b.dataset.character);b.onkeydown=e=>{if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Home','End'].includes(e.key))return;e.preventDefault();const previous=e.key==='ArrowLeft'||e.key==='ArrowUp';const n=e.key==='Home'?0:e.key==='End'?cards.length-1:(i+(previous?cards.length-1:1))%cards.length;cards[n].focus({preventScroll:true});cards[n].scrollIntoView({block:'nearest',inline:'nearest'});}}"
one(old,new)
# Byte-level proof for all scripts apart from two event-driven lobby changes and public version.
def scripts(x): return re.findall(r'<script\b[^>]*>(.*?)</script>',x,re.S|re.I)
baseline=raw.decode().replace('S0.90.40','S0.90.41').replace("$('lobbyJourney98').textContent=journeyCount()+'/12 mốc';","const count141=Math.max(0,Math.min(12,journeyCount()));$('lobbyJourney98').textContent=count141+'/12 mốc';$('lobbyJourneyMeter141').style.width=(count141/12*100)+'%';").replace(old,new)
assert scripts(s)==scripts(baseline)
assert len(scripts(s))==37
assert s.count('id="lobbyJourneyMeter141"')==1 and s.count('class="roleIdentity141"')==2
assert s.count('id="lobbyLayout140"')==1
path.write_bytes(s.encode('utf-8'))
