import struct,sys
b=open('Work/x1/BIN/TOKIDDR.BIN','rb').read();B=0x80098000
w=struct.unpack('<%dI'%(len(b)//4),b[:len(b)//4*4])
R=[(int(a.split('-')[0],16),int(a.split('-')[-1],16)+(4 if '-' not in a else 0)) for a in sys.argv[1:]]
hi={}
for i,x in enumerate(w):
    o,s,t=x>>26,x>>21&31,x>>16&31
    if o==15:hi[t]=(i,(x&0xffff)<<16)
    elif o in(9,32,33,35,36,37) and s in hi and i-hi[s][0]<40:
        a=hi[s][1]+((x&0xffff)^0x8000)-0x8000
        if any(p<=a<q for p,q in R):
            c=[hex((w[j]&0x3ffffff)<<2|0x80000000) for j in range(i-1,min(len(w),i+30)) if w[j]>>26==3][:4]
            print(hex(B+i*4),['','','addiu','l'][min(3,1+(o==9)+2*(o>9))],hex(a),c)
