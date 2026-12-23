import struct,glob,sys
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
A=[int(a,16) for a in sys.argv[1:]]
fs=[(f.split('/')[-1][:-4],open(f,'rb').read(),0x80098000) for f in sorted(glob.glob('ov6/*'))]+[('EXE',open('exe6.bin','rb').read(),0x80010000)]
N={32:'lb',33:'lh',35:'lw',36:'lbu',37:'lhu',40:'SB',41:'SH',43:'SW',9:'la'}
for a in A:
    out=[]
    for n,b,B in fs:
        w=struct.unpack('<%dI'%(len(b)//4),b[:len(b)//4*4]);h={}
        for i,x in enumerate(w):
            op=x>>26;rs=x>>21&31;rt=x>>16&31
            if op==15: h[rt]=(i,(x&0xffff)<<16);continue
            if op in N and rs in h and i-h[rs][0]<12 and (h[rs][1]+((x&0xffff^0x8000)-0x8000))&0xffffffff==a: out.append('%s:%x:%s'%(n,i*4+(B if n=='EXE' else 0),N[op]))
    print('%x'%a,len(out),' '.join(out[:60]))
