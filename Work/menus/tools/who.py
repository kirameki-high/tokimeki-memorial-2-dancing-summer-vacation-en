import struct,sys
b=open('Work/x1/SLPM_865.49','rb').read()[0x800:]
w=struct.unpack('<%dI'%(len(b)//4),b[:len(b)//4*4])
# crude function starts: after jr ra + delay
st=[0]+[i+2 for i in range(len(w)-2) if w[i]==0x03e00008]
import bisect
for t in sys.argv[1:]:
    t=int(t,16);x=3<<26|(t>>2&0x3ffffff)
    print(hex(t),[(hex(0x80010000+i*4),'in',hex(0x80010000+4*st[bisect.bisect(st,i)-1])) for i in range(len(w)) if w[i]==x])
