import sys,os,struct,subprocess
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/';sys.path.insert(0,R+'handoff/tools')
from xasector import fix
src=R+'Work/menus/DSV menus5/';dst=os.getcwd()+'/disc_'+sys.argv[1]+'/';os.makedirs(dst,exist_ok=True)
for f in os.listdir(src): subprocess.run(['cp','-c',src+f,dst+f]);os.chmod(dst+f,0o644)
os.rename(dst+'DSV menus5.m3u',dst+'t.m3u')
NOP=0;L0=0x24020000;L1=0x24020001
P={'SMY816.BIN':[(0x150c,0x90424688,L1),(0x26e4,0x90424688,L1)],'SMI822.BIN':[(0x3364,None,NOP)],'SMI826.BIN':[(0x92f0,None,NOP)]}
P['SROOM.BIN']=[(0x106a0,0x90423fb2,L1)] if sys.argv[1]=='a' else [(0x106a0,0x90423fb2,L0),(0x142f4,0x9042407a,L1)]
for d in (1,2):
    t=dst+'DSV%d-T1.bin'%d;ls=subprocess.run(['python3',R+'handoff/tools/iso.py',t],capture_output=True,text=True).stdout
    f=open(t,'r+b')
    for l in ls.split('\n'):
        w=l.split()
        if not w or w[0].split('/')[-1] not in P: continue
        for off,old,new in P[w[0].split('/')[-1]]:
            s=int(w[1])+off//2048;f.seek(s*2352);r=bytearray(f.read(2352));k=24+off%2048;x=struct.unpack_from('<I',r,k)[0]
            assert (x==old if old else x>>26==2),(w[0],hex(off),hex(x))
            struct.pack_into('<I',r,k,new);f.seek(s*2352);f.write(bytes(fix(bytes(r))))
    f.close()
