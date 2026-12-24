"""exetext.py: put Work/menus/exe_en.tsv into the main program. patch(exe) -> bytes, same size. Run after Work/tools/textpatch.py.
Strings are packed into the space of the Japanese ones at 800105xx-800117xx and every reference is rewritten; mode p strings stay where they were."""
import struct,sys,os,re
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'../../..');sys.path[:0]=[R+'/Work/tools']
from makefont import glyphs
B=0x80010000;G=glyphs()
def width(t): return sum(G[c][0] if c in G else 16 for c in t)
def rows(orig):
    rd=lambda a:orig[a-B:orig.index(b'\0',a-B)]
    out=[]
    for l in open(R+'/Work/menus/exe_en.tsv',encoding='utf8').read().split('\n'):
        if not l or l[0]=='#': continue
        a,m,t=l.split('\t')
        if a[0]=='W': a=struct.unpack_from('<I',orig,0x80063660-B+4*int(a[1:]))[0];m='np'
        else: a=int(a,16)
        out.append((a,m,t,rd(a)))
    return out
def refs(b,targets):
    n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4]);T={a:[] for a in targets};hi={}
    for i,x in enumerate(w):
        if x in T: T[x].append(('ptr',i*4))
        if i*4>=0x53000: continue                      # code ends before this
        o,s,t=x>>26,x>>21&31,x>>16&31
        if i>1 and w[i-2]>>26==3:                       # a call has returned: only s registers survive
            for r in [*range(1,16),24,25]: hi.pop(r,None)
        if o==15: hi[t]=(i,(x&0xffff)<<16)
        elif o==0: hi.pop(x>>11&31,None)
        elif 8<=o<40 and o!=9: hi.pop(t,None)
        elif o==9:
            im=((x&0xffff)^0x8000)-0x8000
            for base,k in ((hi.get(s,(0,0))[1] if s in hi and i-hi[s][0]<200 else None,'lo'),(0x8006fd14 if s==28 else None,'gp')):
                if base and base+im in T: T[base+im].append((k,i*4))
            if s!=t or s in hi: hi.pop(t,None)
    return T
def patch(exe):
    exe=bytearray(exe);b=bytearray(exe[0x800:]);src=open(R+'/Work/x1/SLPM_865.49','rb').read()[0x800:]
    L=rows(src);T=refs(src,[r[0] for r in L]);bad=[];free=[];todo=[]
    for a,m,t,jp in L:
        assert b[a-B:a-B+len(jp)+1]==jp+b'\0',hex(a)
        o=a-B;e=o+len(jp);end=(e//4+1)*4
        assert not any(src[e:end]),hex(a)
        c=t
        if m=='f' : c=t                                 # wide letters: ASCII is widened by the game itself
        if m=='m':
            c=t
            while len(c)%2 or len(c)*8<width(c)+4: c+=' '
        if m in('n','np') and '%' not in t and a!=0x8001093c and len(jp)>2 and jp[:2]!=b'\x82\x81' and width(t)>len(jp)*8: bad.append((hex(a),t,width(t),len(jp)*8))
        if (m=='n' and a>=0x80011000 or 0x80010828<=a<=0x80010894) and '%' not in t:       # box width = string length: leave room for the text and the card icon
            while len(c.encode('cp932'))*8<width(t)+(24 if t[0]=='　' else 8): c+=' '
        if a in (0x80010f0c,0x80010f2c,0x80010f4c):                      # volume lines: as long as the original, they keep the Options box wide when there is no vibration line (plain controller)
            c+=' '*(len(jp)-len(c.encode('cp932')))
        d=c.encode('cp932')+b'\0'
        b[o:end]=bytes(end-o)
        if m=='f' and max(len(t),1)>32: bad.append((hex(a),t))
        keep='p' in m or a>=0x80011760 and len(d)<=end-o or not T[a]
        if keep:
            if len(d)>end-o: bad.append((hex(a),t,'does not fit its slot',len(d),end-o));continue
            b[o:o+len(d)]=d
        else:
            if a<0x80011760: free.append([o,end-o])
            todo.append((a,d))
    free.sort();F=[]
    for s,l in free:
        if F and sum(F[-1])==s: F[-1][1]+=l
        else: F.append([s,l])
    for a,d in sorted(todo,key=lambda x:-len(x[1])):
        g=min((x for x in F if x[1]>=len(d)),key=lambda x:x[1],default=None);assert g,(hex(a),d)
        n=g[0];b[n:n+len(d)]=d;k=(len(d)+3)//4*4;g[0]+=k;g[1]-=k
        assert T[a],('no reference',hex(a))
        for kind,o in T[a]:
            if kind=='ptr': struct.pack_into('<I',b,o,B+n)
            else:
                assert kind=='lo' and a>>16==0x8001 and n<0x8000,(kind,hex(a))
                struct.pack_into('<H',b,o,n)
    print(len(todo),'strings placed,',sum(x[1] for x in F),'bytes of old text space left')
    b[0x800654dc-B:0x800654dc-B+14]='ＭＴＷＴＦＳＳ'.encode('cp932')      # weekday letter in save slots
    o=0x80029114-B;assert b[o:o+2]==struct.pack('<H',1112);b[o:o+2]=struct.pack('<H',1104)   # 君 -> the くん string
    for x in bad: print('CHECK',x)
    exe[0x800:]=b;return bytes(exe),not bad
if __name__=='__main__':
    e=open(R+'/Work/x1/SLPM_865.49','rb').read();o,ok=patch(e);print('ok' if ok else 'PROBLEMS',len(o)==len(e))
