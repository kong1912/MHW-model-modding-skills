"""Decode MHW .shlp (shell = projectile/explosion) files: Blowfish ECB over little-endian 32-bit words.
The key is not included: set MHW_SHLP_KEY to the ".shlp" key listed in Synthlight/MHW-Editor (MHW-Template/EncryptionKeys.cs).
  python shlp_read.py <file.shlp> ...   -> printable strings"""
import os,struct,sys,re
KEY=os.environ.get("MHW_SHLP_KEY","").encode()
def _pi(nwords):
    bits=nwords*32+64
    def at(inv):
        x=(1<<bits)//inv; t=x; n=3; s=-1
        while x: x//=inv*inv; t+=s*(x//n); n+=2; s=-s
        return t
    p=4*(4*at(5)-at(239)); f=p-(3<<bits)
    return [(f>>(bits-32*(i+1)))&0xffffffff for i in range(nwords)]
class BF:
    def __init__(s,key):
        if not key: raise SystemExit("set MHW_SHLP_KEY first (see the top of this file)")
        w=_pi(18+1024); s.P=w[:18]; s.S=[w[18+256*i:18+256*(i+1)] for i in range(4)]
        k=0
        for i in range(18):
            v=0
            for _ in range(4): v=(v<<8)|key[k%len(key)]; k+=1
            s.P[i]^=v
        l=r=0
        for i in range(0,18,2): l,r=s.enc(l,r); s.P[i],s.P[i+1]=l,r
        for b in s.S:
            for i in range(0,256,2): l,r=s.enc(l,r); b[i],b[i+1]=l,r
    def F(s,x): S=s.S; return (((S[0][x>>24]+S[1][x>>16&255])^S[2][x>>8&255])+S[3][x&255])&0xffffffff
    def enc(s,l,r):
        for i in range(16): l^=s.P[i]; r^=s.F(l); l,r=r,l
        l,r=r,l; return l^s.P[17], r^s.P[16]
    def dec(s,l,r):
        for i in range(17,1,-1): l^=s.P[i]; r^=s.F(l); l,r=r,l
        l,r=r,l; return l^s.P[0], r^s.P[1]
_b=None
def decode(d):
    global _b; _b=_b or BF(KEY); out=bytearray(); n=len(d)//8*8
    for i in range(0,n,8): out+=struct.pack('<2I',*_b.dec(*struct.unpack_from('<2I',d,i)))
    return bytes(out)+d[n:]
if __name__=="__main__":
    t=BF(b"\0"*8).enc(0,0); assert t==(0x4EF99745,0x6198DD78),t
    for p in sys.argv[1:]:
        x=decode(open(p,'rb').read()); print(p,len(x),x[:48].hex(' ',4)); print('  ',[m.decode() for m in re.findall(rb'[\x20-\x7e]{6,}',x)])
