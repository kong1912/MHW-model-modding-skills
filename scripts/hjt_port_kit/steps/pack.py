"""build -> zip (nativePC only), sorted, then re-open check."""
import os, sys, zipfile, hashlib, cfg
B = cfg.W + '/build'; Z = cfg.ZIP; os.makedirs(os.path.dirname(Z), exist_ok=True); n = 0
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for r, ds, fs in os.walk(B):
        for f in sorted(fs): p = os.path.join(r, f); z.write(p, os.path.relpath(p, B).replace(os.sep, '/')); n += 1
assert zipfile.ZipFile(Z).testzip() is None; print(Z, n, 'files', os.path.getsize(Z), 'md5', hashlib.md5(open(Z, 'rb').read()).hexdigest())
