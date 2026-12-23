"""readback.py BUILD_FOLDER [OLD_BUILD_FOLDER]: read every story line back out of a finished build, through the code that shows it, and compare with translations/script_en.tsv.
With a second build, also list the files that differ between the two."""
import sys,os,struct,collections,hashlib
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'../..');sys.path[:0]=[H,R+'/handoff/tools']
from build import Disc
B=0x80098000;E=collections.defaultdict(list)
for l in open(R+'/translations/script_en.tsv',encoding='utf8').read().split('\n')[1:]:
    if l: f,o,k,e,j=l.split('\t');E[f].append((int(o,16),e))
def files(folder,k):
    d=Disc('%s/DSV%s-T1.bin'%(folder,k));return d,{q:(l,s) for q,l,s,_ in d.walk()}
for k in '12':
    d,fs=files(sys.argv[1],k);good=0;bad=[]
    for q,(l,s) in fs.items():
        n=q.split('/')[-1]
        if n not in E: continue
        b=d.read(l,s)
        for o,e in E[n]:
            hi=lo=None
            for a in [o+4]+list(range(o-4,o-40,-4)):       # delay slot first, then upwards
                w=struct.unpack_from('<I',b,a)[0]
                if lo is None and w>>16==0x2484: lo=(w&0xffff^0x8000)-0x8000
                elif w>>16==0x3c04: hi=(w&0xffff)<<16;break
            if hi is None or lo is None: bad.append((n,hex(o),'address not found',e));continue
            p=hi+lo-B;t=b[p:b.index(b'\0',p)].decode('cp932','replace')
            if t.rstrip()==e.rstrip(): good+=1
            else: bad.append((n,hex(o),t,e))
    print('disc',k,'lines right',good,'wrong',len(bad),bad[:6])
    if len(sys.argv)>2:
        d2,f2=files(sys.argv[2],k);print('  files that differ:',sorted(q.split('/')[-1] for q in fs if fs[q][1]<5000000 and (f2.get(q)!=fs[q] or d.read(*fs[q])!=d2.read(*f2[q]))))
