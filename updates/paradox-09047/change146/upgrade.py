"""Integrate the latest recovered A0.1 assets with the A0.2 host and save fixes."""
import sys, hashlib, subprocess, shutil
from pathlib import Path
root=Path(sys.argv[1]).resolve()
here=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(root/'index.html')=='ea6f4bc4e9b8ce7be625ed743e8148057155ad2fbddfc7047fe24cdd0b4d0006'
assert sha(root/'survival.html')=='7114efb693495861bf23b5338341bef32df336185376a49c0640c3cb197ca32d'
subprocess.run(['patch','--batch','--forward','-p0','-i',str(here/'host.patch')],cwd=root,check=True)
assert not (root/'arcana.html').exists() and not (root/'arcana-assets').exists()
shutil.copy2(here/'arcana.html',root/'arcana.html')
shutil.copytree(here/'arcana-assets',root/'arcana-assets')
