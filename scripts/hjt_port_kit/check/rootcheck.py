# rootcheck.py <zip|mod3> ... : FAIL if any face/helm mesh point has weight on bone id 0 (root).
# Vanilla faces (23) and helms (259) never weight the root; in cutscenes the root carries the scene position,
# so even 1/1023 throws those points far away (Chisa/Miyabi eye spikes, 2026-12-24). Exit code 1 on FAIL.
import sys,os,zipfile,tempfile,struct,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import m3
def check(d,name):
    h=m3.hdr(d); B,rm=m3.bones(d,h); ids=[b['id'] for b in B]
    if 0 not in ids: return 0
    r0=ids.index(0); bad=0
    for m in m3.meshes(d,h):
        st=m['stride']; o=h['offs'][4]+m['voff']+st*(m['vsub']+m['vbase']); a=np.frombuffer(d,np.uint8,count=m['vc']*st,offset=o).reshape(-1,st)
        r=a[:,24:28].copy().view('<u4')[:,0]; w=np.stack([(r>>(10*k))&1023 for k in range(3)],1).astype(int)
        if st==40: w=np.concatenate([w,a[:,28:32].astype(int)],1); bi=a[:,32:40].astype(int)
        else: bi=a[:,28:32].astype(int)
        w=np.concatenate([w,1023-w.sum(1,keepdims=True)],1); n=int(((bi==r0)&(w>0)).any(1).sum())
        if n: bad+=n; print(f'  FAIL {name} mesh {m["i"]}: {n} points weighted to bone 0')
    return bad
tot=0
for p in sys.argv[1:]:
    if p.lower().endswith('.zip'):
        Z=zipfile.ZipFile(p)
        for n in Z.namelist():
            if n.endswith('.mod3') and ('/helm/' in n.replace('\\','/') or 'face' in n.lower()): tot+=check(Z.read(n),n)
    else: tot+=check(open(p,'rb').read(),p)
print('ROOTCHECK','FAIL' if tot else 'PASS',tot); sys.exit(1 if tot else 0)
