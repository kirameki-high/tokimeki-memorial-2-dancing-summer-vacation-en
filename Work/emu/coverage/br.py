import sys,struct,glob,re
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
sys.path.insert(0,R+'handoff/tools')
from da import dis
p=[x for x in glob.glob(R+'Work/x1/BIN*/*.BIN') if x.upper().endswith('/'+sys.argv[1].upper()+'.BIN')][0]
b=open(p,'rb').read();n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4]);B=0x80098000
a0=int(sys.argv[2],16);N=int(sys.argv[3])
for i in range(a0//4,a0//4+N): print('%x'%(i*4),re.sub(r'0x8009([89a-f])',r'@\1',dis(w[i],B+i*4)))
