# who references each Japanese string in the main program: lui/addiu pairs, data pointers, and the next call
import struct,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from strs import strs
b=open('Work/x1/SLPM_865.49','rb').read()[0x800:];B=0x80010000
w=struct.unpack('<%dI'%(len(b)//4),b[:len(b)//4*4])
S=[(B+o,t) for o,t in strs(b) if (B+o<0x800131b0 or B+o>=0x80063a00) and len(t)>1]
want={a:t for a,t in S};refs={a:[] for a in want}
hi={}
def call(i):
    for j in range(i-1,i+14):
        if w[j]>>26==3:return 'jal %08x'%((w[j]&0x3ffffff)<<2|0x80000000)
    return '?'
for i,x in enumerate(w):
    if x in want: refs[x].append('ptr@%08x'%(B+i*4))
    o,s,t=x>>26,x>>21&31,x>>16&31
    if o==15:hi[t]=(i,(x&0xffff)<<16)
    elif o==9:
        im=((x&0xffff)^0x8000)-0x8000
        if s in hi and i-hi[s][0]<40:
            a=hi[s][1]+im
            if a in refs:refs[a].append('%08x r%d %s'%(B+i*4,t,call(i)))
        if s==28:
            a=0x8006fd14+im
            if a in refs:refs[a].append('gp %08x r%d %s'%(B+i*4,t,call(i)))
if __name__=='__main__':
    for a,t in S:print('%08x'%a,t.replace('\n','\\n')[:30],'|',' ; '.join(refs[a]) or 'NONE')
