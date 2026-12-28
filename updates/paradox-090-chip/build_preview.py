"""Replay the pinned S0.89.29 overlay (verified digest), then apply only the dev prototype."""
import hashlib, pathlib, subprocess, sys, tarfile, tempfile
here=pathlib.Path(__file__).resolve().parent
overlay=here.parent/'paradox-08929'
with tempfile.TemporaryDirectory() as temp:
 t=pathlib.Path(temp);p=t/'overlay.tar.gz';parts=sorted(overlay.glob('overlay.part*'))
 assert len(parts)==45
 with p.open('wb') as f:
  for part in parts:f.write(part.read_bytes())
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='3aa2f621ff2d400f0da67d61fae91bc2b5009a3ec5da4e9f17cb56f90c0aa9ee'
 with tarfile.open(p) as z:z.extractall(t,filter='data')
 subprocess.run([sys.executable,str(overlay/'controls.py'),str(t/'xi-staging')],check=True)
 atlas=t/'chip-atlas.json';atlas.write_text(''.join(x.read_text() for x in sorted(here.glob('atlas.part*'))))
 subprocess.run([sys.executable,str(here/'patch_chip.py'),str(t/'xi-staging/games/paradox/survival.html'),sys.argv[1],str(atlas)],check=True)
