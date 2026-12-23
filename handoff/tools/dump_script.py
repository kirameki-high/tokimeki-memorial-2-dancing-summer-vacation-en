"""Dump every text call from the scene overlays: dump_script.py OVERLAY_DIR(s)... > script.tsv
Overlays load at 0x80098000. Functions (a0 unless noted): LINE 8001c5dc text, one displayed line; 8001c894/8001c928 choices.
voice = clip started by 80017fd4 (a1) since the previous button wait 80016748. '主役' = player name, %e = nickname insert."""
import sys,struct,glob,os
B=0x80098000
FN={0x8001c5dc:'line',0x8001c894:'choice',0x8001c928:'choice_last'}
print('file\tcode_off\tkind\tstr_off\tbytes\tvoice\tspeaker\tjp')
for D in sys.argv[1:]:
    for f in sorted(glob.glob(D+'/*.BIN')):
        b=open(f,'rb').read();n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4]);voice='';spk=''
        for i,x in enumerate(w):
            if x>>26!=3:continue
            t=0x80000000|(x&0x3ffffff)<<2
            if t==0x80016748:voice=spk=''
            if t==0x80017fd4:
                h={}
                for y in list(w[max(0,i-6):i])+[w[min(i+1,n-1)]]:
                    if y>>26==15:h[y>>16&31]=(y&0xffff)<<16
                    elif y>>26==9 and y>>16&31==5 and (y>>21&31) in h:
                        q=(h[y>>21&31]+((y&0xffff)^0x8000)-0x8000)-B
                        if 0<=q<len(b):voice=b[q:].split(b'\0')[0].decode('cp932','replace')
            k=FN.get(t)
            if not k:continue
            hi=None;v=None
            for y in list(w[max(0,i-6):i])+[w[min(i+1,n-1)]]:
                if y>>26==15 and y>>16&31==4:hi=(y&0xffff)<<16
                elif y>>26==9 and y>>16&31==4 and y>>21&31==4 and hi is not None:v=(hi+((y&0xffff)^0x8000)-0x8000)&0xffffffff
                elif y>>16==0x0000 and y&0xffff==0x2021:v=0  # addu a0,zero,zero
            if v is None:print(f"{os.path.basename(f)}\t{i*4:x}\t{k}\tUNRESOLVED\t\t\t\t",);continue
            if v and 0<=v-B<len(b):
                s=b[v-B:].split(b'\0')[0];j=s.decode('cp932','replace')
                if k=='line' and '「' in j[:9]:spk=j.split('「')[0].strip('\u3000')
                elif k=='line' and j[:1]=='（':spk='(narration)'
                print(f"{os.path.basename(f)}\t{i*4:x}\t{k}\t{v-B:x}\t{len(s)}\t{voice}\t{spk if k=='line' else ''}\t{j}")
