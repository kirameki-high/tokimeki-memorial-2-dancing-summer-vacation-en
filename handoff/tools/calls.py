# which exe functions receive string args, across all overlays
import glob,struct,re,collections
T=collections.defaultdict(list)
for f in sorted(glob.glob('x1/BIN*/*.BIN')):
    b=open(f,'rb').read();n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4])
    for i,x in enumerate(w):
        if x>>26==3:
            tgt=0x80000000|(x&0x3ffffff)<<2
            hi={};arg={}
            for y in list(w[max(0,i-8):i])+[w[min(i+1,n-1)]]:
                if y>>26==15: hi[y>>16&31]=(y&0xffff)<<16
                elif y>>26==9 and (y>>21&31) in hi:
                    v=(hi[y>>21&31]+((y&0xffff)^0x8000)-0x8000)&0xffffffff
                    if 0x80098000<=v<0x80098000+len(b): arg[y>>16&31]=b[v-0x80098000:].split(b'\0')[0]
            for r in (4,5,6,7):
                if r in arg:
                    T[tgt,r-4].append((f[7:-4],arg[r]))
for k,v in sorted(T.items(),key=lambda kv:-len(kv[1]))[:30]:
    print(hex(k[0]),'a%d'%k[1],len(v),len(set(x[1] for x in v)),[x[1].decode('cp932','replace')[:26] for x in v[5:200:60]])
