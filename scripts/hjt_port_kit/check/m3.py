import struct
def hdr(d):
    h=dict(magic=d[:4],ver=struct.unpack_from('<H',d,4)[0])
    h['nb'],h['nm'],h['nmat']=struct.unpack_from('<HHH',d,6)
    h['nv'],h['nf']=struct.unpack_from('<II',d,0xC)
    h['offs']=list(struct.unpack_from('<8Q',d,0x30))
    return h
def bones(d,h):
    o=h['offs'][0]; N=h['nb']; out=[]
    for i in range(N):
        bid,par,sym,u1,u2,x,y,z=struct.unpack_from('<HBBff3f',d,o+24*i)
        loc=struct.unpack_from('<16f',d,o+24*N+64*i); inv=struct.unpack_from('<16f',d,o+88*N+64*i)
        out.append(dict(i=i,id=bid,par=par,sym=sym,u1=u1,u2=u2,t=(x,y,z),loc=loc,inv=inv))
    remap=d[o+152*N:o+152*N+512]
    return out,remap
def meshes(d,h):
    o=h['offs'][3]; out=[]
    for i in range(h['nm']):
        r=d[o+80*i:o+80*i+80]
        sf,vc,gid,mat,lod=struct.unpack_from('<HHHHH',r,0)
        stride=r[14]; vsub,voff,bh,fst,fcnt,vbase=struct.unpack_from('<IIIIII',r,16)
        out.append(dict(i=i,vc=vc,mat=mat,lod=lod,stride=stride,vsub=vsub,voff=voff,hash=bh,fst=fst,fcnt=fcnt,vbase=vbase))
    return out
def mats(d,h):
    o=h['offs'][2]; return [d[o+128*i:o+128*i+128].split(b'\0')[0].decode('latin1') for i in range(h['nmat'])]
