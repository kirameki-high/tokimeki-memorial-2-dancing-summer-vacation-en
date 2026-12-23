# reach.py: for each scene, unseen lines split into dead code (the game can never show them) and reachable ones
import struct,glob,collections,sys
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import ana
rows=collections.defaultdict(list)
for l in open(R+'translations/script_en.tsv',encoding='utf8').read().split('\n')[1:]:
    if l:
        f,o,k,e,j=l.split('\t')
        t=e if k=='line' else (e[1:] if ord(e[0])>127 else e[2:])
        rows[f[:-4]].append((int(o,16),k,t.replace('主役','Tanaka')))
live=set();dead=collections.defaultdict(set);B=0x80098000
for p in sorted(glob.glob(R+'Work/x1/BIN*/S*.BIN')):
    nm=p.split('/')[-1][:-4]
    if nm not in rows: continue
    b=open(p,'rb').read();n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4])
    st=min(i for i,x in enumerate(w) if x>>16==0x27bd and x&0x8000 and i*4<=min(r[0] for r in rows[nm]) and w[i+1]>>16==0xafbf) if 1 else 0
    todo=[i for i,x in enumerate(w) if x>>16==0x27bd and x&0x8000]+[(x-B)//4 for x in w[:st] if B+st*4<=x<B+n*4 and x%4==0]
    seen=set()
    while todo:
        i=todo.pop()
        while 0<=i<n and i not in seen:
            seen.add(i);x=w[i];o=x>>26;s,t=x>>21&31,x>>16&31;im=(x&0xffff^0x8000)-0x8000
            if o==2: seen.add(i+1);i=((x&0x3ffffff)*4+0x80000000-B)//4;continue
            if o in(1,4,5,6,7):
                todo.append(i+1+im)
                if o==4 and s==t: break
            if o==0 and x&63==8: seen.add(i+1);break
            i+=1
    ok={t for o,k,t in rows[nm] if o//4 in seen};ko={t for o,k,t in rows[nm]}-ok;wrong=ko&ana.seen.get(nm,set());WR=globals().setdefault('WR',[]);WR+=[(nm,t) for t in wrong]
    for o,k,t in rows[nm]:
        if t in ana.allseen: continue
        if o//4 in seen: live.add((nm,o,k,t))
        else: dead[nm].add(t)
lt={t for _,_,_,t in live};dt=set().union(*dead.values())-lt
print('unseen distinct',len(lt|dt),'reachable',len(lt),'dead',len(dt))
c=collections.Counter(nm for nm,*_ in live);print(c.most_common())
for x in sorted(live): 
    if len(sys.argv)>1: print(x[0],'%x'%x[1],x[2],x[3])
print('seen in game but called dead:',len(WR),WR[:8])
