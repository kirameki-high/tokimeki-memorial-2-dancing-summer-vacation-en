"""ddrselect.py: English button hints for the dance game's song list (Disc 2, CDROM2/YAM_D/SELECT_M.TPM, item 8, 256x256, 16 colours) -> out/SELECT_M.TPM, same size."""
import os,sys,struct
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../..';sys.path[:0]=[R+'/handoff/tools']
from gfx import unlz,lz,tim
from PIL import Image,ImageDraw,ImageFont
d=bytearray(open(H+'/../x/cd2/CDROM2/YAM_D/SELECT_M.TPM','rb').read());n=struct.unpack_from('<I',d)[0];o=struct.unpack_from('<%dI'%n,d,4);a=o[8];e=o[9]
r,_=unlz(d,a);r=bytearray(r);p=8+struct.unpack_from('<I',r,8)[0]+12;px=[v for t in r[p:p+32768] for v in(t&15,t>>4)]
f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',11)
# text, box to clear (x0,y0,x1,y1), text position, ink colours by row half
for s,(x0,y0,x1,y1),(tx,ty),ink in(('Select',(26,192,66,208),(29,192),(15,9)),('OK',(22,209,64,223),(26,209),(15,9)),('x2',(15,227,43,239),(20,225),(2,3)),('x2',(19,243,47,255),(24,241),(2,3))):
    for y in range(y0,y1):
        for x in range(x0,x1): px[y*256+x]=0
    m=Image.new('1',(256,256));ImageDraw.Draw(m).text((tx,ty),s,font=f,fill=1);b=m.getbbox();assert b[0]>x0 and b[2]<x1 and b[1]>=y0 and b[3]<=y1,(s,b);q=m.load()
    for y in range(b[1],b[3]):
        for x in range(b[0],b[2]):
            if q[x,y]:
                for i,j in((-1,0),(1,0),(0,-1),(0,1),(1,1)):
                    if y0<=y+j<y1 and not q[x+i,y+j]: px[(y+j)*256+x+i]=1
    for y in range(b[1],b[3]):
        for x in range(b[0],b[2]):
            if q[x,y]: px[y*256+x]=ink[y>=(b[1]+b[3])/2]
r[p:p+32768]=bytes(px[i]|px[i+1]<<4 for i in range(0,65536,2));k=lz(bytes(r));room=e-a;assert len(k)<=room,(len(k),room);assert unlz(k)[0]==bytes(r)
d[a:e]=k+bytes(room-len(k));open(H+'/../out/SELECT_M.TPM','wb').write(d);print(len(k),'of',room,'bytes')
