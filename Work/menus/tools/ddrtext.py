"""ddrtext.py: patch(TOKIDDR.BIN bytes) -> bytes of the same size with the lines of ddr_en.tsv.
The text drawer (800cbfe8) takes one-byte letters from the game's own 8-px font (CDROM1/WAT/FONT/FONT.TPM), so no code changes are needed."""
import os,struct
H=os.path.dirname(os.path.abspath(__file__));B=0x80098000
OK=set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!?.-%' ")
POOL=[(0x8009a7a4,0x8009a844),(0x8009b144,0x8009b194),(0x8009b22c,0x8009b32c),(0x8009b5b0,0x8009b6e8),(0x8009bbe8,0x8009bc60)]
def rows():
    for l in open(H+'/../ddr_en.tsv',encoding='utf8'):
        if l[0]!='#':
            a,e=l.rstrip('\n').split('\t');yield int(a,16),e
def patch(b):
    b=bytearray(b);n=len(b);T={}
    for a,e in rows():
        assert set(e)<=OK and a not in T,e
        if 0x8009b6e8<=a<0x8009b74c: e+=' '*(len(e)%2);assert len(e)<=30,e
        assert len(e)<=32,e;T[a]=e.encode()
    ptr={B+i for i in range(0,n-3,4) if any(p<=struct.unpack_from('<I',b,i)[0]<q for p,q in POOL)}
    assert ptr==T.keys(),[hex(x) for x in ptr^T.keys()]      # every pointer into the freed text is replaced
    free=[[p,q] for p,q in POOL]
    for p,q in POOL: b[p-B:q-B]=bytes(q-p)
    at={}
    for s in sorted(set(T.values()),key=lambda s:(-len(s),s)):
        g=min((x for x in free if x[1]-x[0]>len(s)),key=lambda x:x[1]-x[0]);at[s]=g[0]
        b[g[0]-B:g[0]-B+len(s)]=s;g[0]+=len(s)+1
    for a,s in T.items(): struct.pack_into('<I',b,a-B,at[s])
    for a,s in T.items():
        o=struct.unpack_from('<I',b,a-B)[0]-B;assert bytes(b[o:b.index(0,o)])==s
    assert len(b)==n;patch.left=sum(q-p for p,q in free);return bytes(b)
if __name__=='__main__':
    o=open(H+'/../../x1/BIN/TOKIDDR.BIN','rb').read();r=patch(o)
    print(len(list(rows())),'pointers,',patch.left,'bytes left,',sum(x!=y for x,y in zip(o,r)),'bytes changed')
