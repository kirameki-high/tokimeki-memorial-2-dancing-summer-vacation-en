import sys,struct
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
sys.path.insert(0,R+'handoff/tools');from da import dis
b=open('ov6/%s.BIN'%sys.argv[1],'rb').read();a,z=int(sys.argv[2],16),int(sys.argv[3],16)
for i in range(a,z,4): print('%x'%i,dis(struct.unpack_from('<I',b,i)[0],0x80098000+i))
