# force.py: for every group of unseen reachable lines, the shortest way through the scene's code from something already seen, as branch patches -> force/NAME_OFFS.{txt,want}
import struct,glob,collections,heapq,sys,io,contextlib,os,re
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
with contextlib.redirect_stdout(io.StringIO()): import ana,reach
rows,live=reach.rows,reach.live;B=0x80098000
os.makedirs('force',exist_ok=True)
for x in glob.glob('force/*'): os.remove(x)
G=collections.defaultdict(list)
for nm,o,k,t in sorted(live): G[nm].append((o,t))
jobs=[]
for nm,T in G.items():
    b=open('ov6/%s.BIN'%nm,'rb').read();n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4])
    pred=collections.defaultdict(list)              # node -> (from, patch or None)
    first=min(o for o,_,_ in rows[nm])//4
    starts=sorted(i for i,x in enumerate(w) if x>>16==0x27bd and x&0x8000);tabs=collections.defaultdict(list)
    s0=starts[0]
    for i,x in enumerate(w):
        if i<s0: 
            if x%4==0 and B+s0*4<=x<B+n*4: tabs[(x-B)//4].append(i)
            continue
        op=x>>26;s,t=x>>21&31,x>>16&31;im=(x&0xffff^0x8000)-0x8000
        prev=w[i-1] if i else 0;po=prev>>26
        if po==2 or (po==0 and prev&63==8) or (po==4 and (prev>>21&31)==(prev>>16&31)) or po in(1,3,4,5,6,7) or (po==0 and prev&63==9): continue   # delay slot: handled from the branch
        if op==2: pred[((x&0x3ffffff)*4+0x80000000-B)//4].append((i,None))
        elif op==3:
            pred[i+2].append((i,None));a=((x&0x3ffffff)*4+0x80000000-B)//4
            if 0<=a<n: pred[a].append((i,None))
        elif op in(1,4,5,6,7):
            if op==4 and s==t: pred[i+1+im].append((i,None))
            else:
                pred[i+1+im].append((i,(i,0x10000000|(x&0xffff))));pred[i+2].append((i,(i,0)))
        elif op==0 and x&63==8: pass
        else: pred[i+1].append((i,None))
    seenl={o//4 for o,k,t in rows[nm] if t in ana.seen.get(nm,set())}
    # a delay slot is run by its branch
    def back(i):
        if i and (w[i-1]>>26 in(1,2,3,4,5,6,7) or (w[i-1]>>26==0 and w[i-1]&63 in(8,9))): return [(i-1,None)]
        return pred[i]
    T=[(o,t) for o,t in T];grp=[]
    for o,t in T:
        if grp and o-grp[-1][-1][0]<0x60: grp[-1].append((o,t))
        else: grp.append([(o,t)])
    for g in grp:
        goal=g[0][0]//4;D={goal:0};H=[(0,goal)];nx={};end=None;roots=[]
        while H:
            c,i=heapq.heappop(H)
            if c>D[i]: continue
            if i in seenl and i!=goal: end=i;break
            P=back(i)
            if not P and i in tabs: roots.append(i)
            for p,pt in P:
                nc=c+(100 if pt else 0)+1
                if nc<D.get(p,1e9): D[p]=nc;nx[p]=(i,pt);heapq.heappush(H,(nc,p))
        nameit='%s_%x'%(nm,g[0][0])
        pts=[]
        i=end
        while i is not None and i!=goal: 
            j,pt=nx[i]
            if pt: pts.append(pt)
            i=j
        print(nameit,len(g),'from',('%x'%(end*4)) if end else None,'patches',len(pts),['%x'%(p*4) for p,_ in pts][:9],'roots',['%x'%(r*4) for r in roots][:6],g[0][1][:45])
        if end:
            open('force/%s.txt'%nameit,'w').write(''.join('%x %x\n'%(B+p*4,v) for p,v in pts))
            open('force/%s.want'%nameit,'wb').write('\n'.join(t.replace('Tanaka','主役') for _,t in g).encode('cp932')+b'\n')
