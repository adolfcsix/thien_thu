"""Build the pinned S0.89.29 release overlay from Git blobs, then repackage."""
import hashlib, pathlib, shutil, subprocess, sys, tarfile, tempfile, zipfile
here=pathlib.Path(__file__).resolve().parent
root=pathlib.Path(sys.argv[1]).resolve()
parts=sorted(here.glob('overlay.part*'))
assert len(parts)==45 and [p.name for p in parts]==[f'overlay.part{i:03}' for i in range(45)]
with tempfile.TemporaryDirectory() as t:
    t=pathlib.Path(t); payload=t/'overlay.tar.gz'
    with payload.open('wb') as f:
        for p in parts:
            with p.open('rb') as g: shutil.copyfileobj(g,f)
    assert payload.stat().st_size==26761724
    assert hashlib.sha256(payload.read_bytes()).hexdigest()=='3aa2f621ff2d400f0da67d61fae91bc2b5009a3ec5da4e9f17cb56f90c0aa9ee'
    with tarfile.open(payload) as z:
        z.extractall(t,filter='data')
    subprocess.run([sys.executable,str(here/'controls.py'),str(t/'xi-staging')],check=True)
    subprocess.run([sys.executable,str(here.parent/'paradox-090-chip/integrate_chip.py'),str(t/'xi-staging')],check=True)
    for name in ('xi_apply29.py','xi_test29.mjs','xi_worker29.js'):
        shutil.copy2(here/name,t/name)
    subprocess.run([sys.executable,str(t/'xi_apply29.py'),str(root)],check=True)
    out=root.with_suffix('.zip'); tmp=out.with_suffix('.tmp')
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(root.rglob('*')):
            if p.is_file(): z.write(p,p.relative_to(root).as_posix())
    tmp.replace(out)
print('PASS S0.89.29 release archive, source lock and all integration tests')

