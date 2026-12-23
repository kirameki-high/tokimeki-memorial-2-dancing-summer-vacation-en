"""build_test1.py ORIGINAL_TRACK1 COPY_TRACK1: put one English line in SMY816.BIN of the COPY, then compare the two."""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../handoff/tools'))
from iso import Disc
from xasector import fix
src,dst=sys.argv[1:3]
assert not os.path.samefile(src,dst)
d=Disc(src);lba,size=[(l,s) for p,l,s,_ in d.walk() if p=='BIN/SMY816.BIN'][0]
ov=d.read(lba,size)
old='主役「あ、電話だ。'.encode('cp932');new='主役「Oh, phone.'.encode('cp932')
assert len(new)<=len(old)
print('occurrences',ov.count(old+b'\0'));o=ov.index(old+b'\0')
print('offset',hex(o),'lba',lba)
s=lba+o//2048;p=24+o%2048
assert p+len(old)<=24+2048
raw=bytearray(d.raw(s));assert fix(raw)==bytes(raw)
raw[p:p+len(old)]=new.ljust(len(old),b'\0')
with open(dst,'r+b') as f:f.seek(s*2352);f.write(fix(raw))
a=open(src,'rb');b=open(dst,'rb');bad=[];n=0
while True:
    x,y=a.read(2352*4096),b.read(2352*4096)
    if x!=y:bad+=[n+i for i in range(len(x)//2352) if x[i*2352:i*2352+2352]!=y[i*2352:i*2352+2352]]
    if not x:break
    n+=4096
print('sectors that differ',bad,'expected',[s]);assert bad==[s]
e=Disc(dst);r=e.raw(s);assert fix(r)==r
print('reads back:',e.read(lba,size)[o:].split(b'\0')[0].decode('cp932'))
