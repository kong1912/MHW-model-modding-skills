"""Reader for MT Framework XFS files (.fsm) of MHW. parse(path) -> nested dicts {"_c": class hash, prop: value|[values]}"""
import struct,sys
class X:
    def __init__(s,p):
        s.d=d=open(p,'rb').read(); assert d[:4]==b'XFS\0'
        n,size=struct.unpack_from('<2I',d,0x10); B=0x18; s.cls=[]
        for i in range(n):
            o=struct.unpack_from('<Q',d,B+8*i)[0]+B; h,c=struct.unpack_from('<2Q',d,o); pr=[]
            c&=0x7fffffff
            for k in range(c):
                q=o+16+80*k; no,t=struct.unpack_from('<QB',d,q); e=d.index(b'\0',B+no); pr.append((d[B+no:e].decode('shift-jis','replace'),t))
            s.cls.append((h,pr))
        s.o=B+size
    def u(s,f):
        v=struct.unpack_from('<'+f,s.d,s.o); s.o+=struct.calcsize('<'+f); return v if len(v)>1 else v[0]
    def obj(s):
        c=s.u('h'); i=s.u('h')
        if c==-1 or (c&1)==0: return None
        st=s.o; size=s.u('Q'); h,pr=s.cls[c>>1]; r={'_c':hex(h)}
        for n,t in pr:
            k=s.u('I'); v=[s.val(t) for _ in range(k)]; r[n]=v
        assert s.o==st+size,(s.o,st+size); return r
    def val(s,t):
        if t in(1,2): return s.obj()
        if t in(3,4): return s.u('B')
        if t==5: return s.u('H')
        if t==6: return s.u('I')
        if t==7: return s.u('Q')
        if t==8: return s.u('b')
        if t==9: return s.u('h')
        if t==10: return s.u('i')
        if t==11: return s.u('q')
        if t==12: return s.u('f')
        if t==13: return s.u('d')
        if t in(14,0x80): e=s.d.index(b'\0',s.o); v=s.d[s.o:e].decode('utf-8','replace'); s.o=e+1; return v
        if t in(15,16,17): return s.u({15:'I',16:'2i',17:'2i'}[t])
        raise ValueError(t)
def parse(p): x=X(p); r=x.obj(); r['_left']=len(x.d)-x.o; return r
if __name__=='__main__':
    x=X(sys.argv[1]); print([(hex(h),p) for h,p in x.cls]); r=parse(sys.argv[1]); print(r['_left'])
    def w(o,d=0):
        if d>9 or o is None: return
        for k,v in o.items():
            if isinstance(v,list):
                for z in v:
                    if isinstance(z,dict): print(' '*d+k); w(z,d+1)
                    else: print(' '*d+k,'=',z)
    import io; w(r)
