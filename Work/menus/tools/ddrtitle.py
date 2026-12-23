"""ddrtitle.py: English safety strip for the dance game's title screen (CDROM1/YAM_D/TITLE.TPM, item 1, 320x40, 16 colours) -> out/TITLE.TPM, same size."""
import os,sys,struct
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../..';sys.path[:0]=[R+'/handoff/tools']
from gfx import unlz,lz
from PIL import Image,ImageDraw,ImageFont
L=['Using the dance controller? Be careful not to slip,','and please keep the vibration from bothering others.']
d=bytearray(open(R+'/Work/x1/CDROM1/YAM_D/TITLE.TPM','rb').read());o=struct.unpack_from('<4I',d);r,_=unlz(d,o[2]);r=bytearray(r)
z=struct.unpack_from('<I',r,8)[0];pal=struct.unpack_from('<16H',r,20);p=8+z+12;assert struct.unpack_from('<HH',r,8+z+8)==(80,40)
rgb=[((v&31)*8,(v>>5&31)*8,(v>>10&31)*8) for v in pal]
px=[v for t in r[p:p+6400] for v in(t&15,t>>4)]
near=lambda c:min((i for i in range(16) if pal[i]),key=lambda i:sum((a-b)**2 for a,b in zip(rgb[i],c)))
bg=px[20*320+313];W=near((255,240,240));S=near((168,24,48))
print('palette',rgb,'bg',rgb[bg],'ink',rgb[W],'shadow',rgb[S],file=sys.stderr)
for y in range(5,36):
    for x in range(5,315): px[y*320+x]=bg
f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',11)
m=Image.new('1',(320,40));g=ImageDraw.Draw(m)
for i,s in enumerate(L):
    w=g.textlength(s,font=f);assert w<=304,(s,w);g.text((9,6+i*14),s,font=f,fill=1)
q=m.load()
for dx,dy,c in((1,1,S),(0,0,W)):
    for y in range(40):
        for x in range(320):
            if q[x,y]: px[(y+dy)*320+x+dx]=c
r[p:p+6400]=bytes(px[i]|px[i+1]<<4 for i in range(0,12800,2))
k=lz(bytes(r));room=o[3]-o[2];assert len(k)<=room,(len(k),room);assert unlz(k)[0]==bytes(r)
d[o[2]:o[3]]=k+bytes(room-len(k));open(H+'/../out/TITLE.TPM','wb').write(d);print(len(k),'of',room,'bytes')
im=Image.new('RGB',(320,40));im.putdata([rgb[v] for v in px]);im.resize((960,120),0).save(H+'/../pics/ddr_title_strip.png')
