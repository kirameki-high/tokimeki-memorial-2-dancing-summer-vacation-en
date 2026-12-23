import sys,os,struct,glob,collections,json
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
D={};allc=collections.Counter()
for p in sorted(glob.glob(R+'Work/x1/BIN*/S*.BIN')):
    b=open(p,'rb').read();n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4])
    pend={};hi={};con={};F=collections.defaultdict(collections.Counter)
    st=0
    for i,x in enumerate(w):
        o=x>>26;s,t,d=x>>21&31,x>>16&31,x>>11&31;im=(x&0xffff^0x8000)-0x8000
        if x==0: continue
        if o==15: hi[t]=(x&0xffff)<<16;pend.pop(t,None);con.pop(t,None)
        elif o in(32,33,35,36,37):
            a=0x8006fd14+im if s==28 else hi.get(s,0)+im;pend.pop(t,None);con.pop(t,None);hi.pop(t,None)
            if 0x8006f000<=a<0x80098000: pend[t]=(a,o)
        elif o in(8,9) and s==0: con[t]=im;pend.pop(t,None);hi.pop(t,None)
        elif o in(9,8): 
            hi.pop(t,None);pend.pop(t,None);con.pop(t,None)
        elif o in(10,11):
            if s in pend: F[pend[s]][im]+=1;F[pend[s]][im-1]+=1
            pend.pop(t,None)
        elif o in(4,5):
            for u,v in((s,t),(t,s)):
                if u in pend: 
                    if v==0: F[pend[u]][0]+=1;F[pend[u]][1]+=1
                    elif v in con: F[pend[u]][con[v]]+=1
        elif o==0 and (x&63) in(0,2,3):
            if t in pend: pend[d]=pend[t]
        elif o==0: pend.pop(d,None);con.pop(d,None);hi.pop(d,None)
    nm=os.path.basename(p)[:-4];D[nm]={hex(k[0])+':'+str(k[1]):dict(v) for k,v in F.items()}
    for k,v in F.items(): allc[k]+=sum(v.values())
json.dump(D,open('flags2.json','w'))
for k,c in sorted(allc.items()): 
    vs=set().union(*[set(d.get(hex(k[0])+':'+str(k[1]),{})) for d in D.values()]);print(hex(k[0]),k[1],c,sorted(vs)[:20],sum(1 for d in D.values() if hex(k[0])+':'+str(k[1]) in d))
