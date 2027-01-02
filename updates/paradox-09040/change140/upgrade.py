"""Deterministic presentation-only overlay; exact S0.90.39 base."""
from pathlib import Path
import hashlib,re,sys
root=Path(sys.argv[1]);p=root/'survival.html'
raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()=='ca37860ef89bb8c969986d3c4fae1eda6bb722b1f3c86402de65a0b413d5da06'
s=raw.decode('utf-8')
def one(old,new):
 global s
 assert s.count(old)==1,old[:120]
 s=s.replace(old,new,1)
s=s.replace('S0.90.39','S0.90.40')
# Put medicine into the same four-card layout (same IDs, handlers and text).
m=re.search(r' </div>\n <button id="readyMedicine134".*?</button><p id="readyForecast132"',s,re.S)
# Regex anchored to the exact immediately preceding grid closing tag.
assert m
old=m.group(0);assert len(old)<1000
med=old[old.index('<button'):old.index('</button>')+9]
med=med.replace('class="ready134-med"','class="readyTile132 ready134-med"')
one(old,'  '+med+'\n </div>\n <p id="readyForecast132"')
one('<section id="lobby98" hidden aria-label="Sảnh Sinh tồn">','<style id="lobbyLayout140">\n'+(Path(__file__).parent/'lobby.css').read_text()+'</style>\n<section id="lobby98" hidden aria-label="Sảnh Sinh tồn">')
# Verify no scripts were changed except the public version strings.
def scripts(x): return re.findall(r'<script\b[^>]*>(.*?)</script>',x,re.S|re.I)
assert scripts(s)==scripts(raw.decode().replace('S0.90.39','S0.90.40'))
assert s.count('id="readyMedicine134"')==1
p.write_bytes(s.encode('utf-8'))
