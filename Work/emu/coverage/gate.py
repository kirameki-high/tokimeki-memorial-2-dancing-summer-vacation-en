# gate.py SCENE: for every run of unseen lines, the nearest conditions on game variables before it
import sys,struct,glob,re,subprocess
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
sys.path.insert(0,R+'handoff/tools')
from da import dis
for sc in sys.argv[1:]:
    p=[x for x in glob.glob(R+'Work/x1/BIN*/*.BIN') if x.upper().endswith('/'+sc.upper()+'.BIN')][0]
    b=open(p,'rb').read();n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4]);B=0x80098000
    conds=[];last=None;con={}
    for i,x in enumerate(w):
        s=''
        try:s=dis(x,B+i*4)
        except Exception:continue
        m=re.match(r'(l[bhw]u?) (\w+),(-?\d+)\((\w+)\)',s)
        if m and i and w[i-1]>>26==15:
            a=((w[i-1]&0xffff)<<16)+int(m[3]);last=(m[2],a)
        m=re.match(r'addiu (\w+),zr,(-?\d+)',s)
        if m: con[m[1]]=int(m[2])
        m=re.match(r'(bne|beq) (\w+),(\w+),(\w+)',s)
        if m and last and m[2]==last[0] and last[1] not in(0x8006fd44,0x8006fd8f): conds.append((i*4,'%x %s %s ->%x'%(last[1],m[1],'0' if m[3]=='zr' else con.get(m[3]),int(m[4],16)-B)))
    L=[l for l in subprocess.run(['python3','un.py',sc],capture_output=True,text=True).stdout.split('\n')[1:] if l]
    print('=====',sc);pu=False;cnt=0
    for l in L:
        o=int(l.split()[0],16);u='##' in l
        if u and not pu: print('%x'%o,l.split('##')[1].strip()[:50],'|',' ; '.join(c for a,c in conds if a<o)[-150:] if 0 else ' ; '.join([c for a,c in conds if a<o][-4:]))
        pu=u
