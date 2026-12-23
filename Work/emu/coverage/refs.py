import struct,glob,sys
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
A=int(sys.argv[1],16);lo=A&0xffff;hi=(A+0x8000)>>16
for p in sorted(glob.glob(R+'Work/x1/BIN*/*.BIN')+glob.glob(R+'Work/x1/SLPM*')+glob.glob(R+'Work/x1/*.EXE')):
    b=open(p,'rb').read();n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4]);h={}
    for i,x in enumerate(w):
        o=x>>26;s=x>>21&31;t=x>>16&31
        if o==15:h[t]=x&0xffff
        elif x&0xffff==lo and o in(32,33,35,36,37,40,41,43,9) and h.get(s)==hi: print(p.split('/')[-1],hex(i*4),{40:'WRITE',41:'WRITE',43:'WRITE',9:'addr'}.get(o,'read'),hex(w[i-1]) )
        elif s==28 and o in(32,33,35,36,37,40,41,43) and 0x8006fd14+((x&0xffff^0x8000)-0x8000)==A: print(p.split('/')[-1],hex(i*4),'gp',o)
