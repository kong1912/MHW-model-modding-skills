"""compare_zips.py old.zip new.zip : which files inside differ, byte by byte."""
import sys, zipfile
import numpy as np
A, B = (zipfile.ZipFile(p) for p in sys.argv[1:3]); a, b = set(A.namelist()), set(B.namelist())
print('only in old', sorted(a - b), 'only in new', sorted(b - a)); same = 0
for n in sorted(a & b):
    x, y = A.read(n), B.read(n)
    if x == y: same += 1; continue
    k = min(len(x), len(y)); d = np.frombuffer(x[:k], np.uint8) != np.frombuffer(y[:k], np.uint8); print('DIFF', n, len(x), len(y), 'bytes different', int(d.sum()), 'first at', int(d.argmax()))
print('identical', same, 'of', len(a | b))
