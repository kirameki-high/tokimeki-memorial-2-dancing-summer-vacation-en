"""lzopt.py: best-fit packer for the game's LZ (same format as gfx.lz, smaller output). Checked by unpacking."""
import os,sys
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../../../handoff/tools']
from gfx import unlz
def lz(o):
    o=bytes(o);N=len(o);last={};S=[(0,0)]*N;L=[(0,0)]*N
    for p in range(N-1):
        key=o[p:p+2];c=last.setdefault(key,[])
        bs=bl=0;ds=dl=0
        for q in reversed(c):
            d=p-q
            if d>1023:break
            if bl>=34:break
            m=min(34,N-p)
            if bl>2 and o[q:q+min(bl+1,m)]!=o[p:p+min(bl+1,m)] and not(d<=16 and bs<5):continue
            n=2
            while n<m and o[q+n]==o[p+n]:n+=1
            if d<=16 and n>bs:bs,ds=min(n,5),d
            if n>bl:bl,dl=n,d
        S[p]=(bs,ds);L[p]=(bl,dl);c.append(p)
        if len(c)>1500:del c[:400]
    C=[0]*(N+1);T=[None]*N
    for p in range(N-1,-1,-1):
        b=9+C[p+1];t=(0,1)
        for n in range(2,S[p][0]+1):
            v=9+C[p+n]
            if v<b:b,t=v,(1,n)
        for n in range(3,L[p][0]+1):
            v=17+C[p+n]
            if v<b:b,t=v,(2,n)
        for n in range(8,min(70,N-p)+1):
            v=9+8*n+C[p+n]
            if v<b:b,t=v,(3,n)
        C[p]=b;T[p]=t
    tk=[];p=0
    while p<N:
        k,n=T[p]
        if k==0:tk.append(o[p])
        elif k==1:tk.append(bytes([0x80|(n-2)<<4|S[p][1]-1]))
        elif k==2:d=L[p][1];tk.append(bytes([(n-3)<<2|d>>8,d&255]))
        else:tk.append(bytes([0xb8+n])+o[p:p+n])
        p+=n
    tk.append(b'\xff');out=bytearray()
    for i in range(0,len(tk),8):
        g=tk[i:i+8];out.append(sum(1<<k for k,t in enumerate(g) if isinstance(t,bytes)))
        for t in g:out+=t if isinstance(t,bytes) else bytes([t])
    out=bytes(out);assert unlz(out)[0]==o;return out
