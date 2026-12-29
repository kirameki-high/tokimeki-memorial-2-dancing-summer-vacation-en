"""stamp.py: put the version from the VERSION file on the title screen (S_START00.TML), under the right end of "Dancing Summer Vacation".
build_menus.py calls it on every build. It draws in the empty lower part of the subtitle's sprites, so the file size and layout stay the same.
On its own, "python3 stamp.py PICTURE.png" (in Work/menus) shows the result."""
import os,sys
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from PIL import Image,ImageDraw,ImageFont
from tmlr import parse,render,col
def version(): return 'v'+open(H+'/../../../VERSION').read().strip()
def stamp(b,t=None,right=447,base=146,h=8,ink=(96,112,176)):
    t=t or version();pal,P,L=parse(b);b=bytearray(b);at={}
    for s in next(l[2] for l in L if l[0]=='ex01'):
        o,W,_=P[s[1]]
        for j in range(s[5]):
            for i in range(s[4]): at[s[6]+i,s[7]+j]=o+(s[3]+j)*W+s[2]+i
    k=8;f=ImageFont.load_default(100);f=ImageFont.load_default(100*h*k/-f.getbbox('0',anchor='ls')[1])
    m=Image.new('L',(int(f.getlength(t))+k,(h+3)*k),0);ImageDraw.Draw(m).text((0,(h+1)*k),t,font=f,fill=255,anchor='ls')
    m=m.resize((round(m.width*1.35/k),h+3),Image.LANCZOS);q=m.load();y0=base-h-1
    on=lambda x0:{(x0+x,y0+y):q[x,y] for x in range(m.width) for y in range(m.height) if q[x,y]>40}
    # narrow gaps between the sprites can't show anything: slide left until no letter falls in one
    x0=next(x for x in range(right-m.width,right-m.width-40,-1) if all(p in at for p in on(x)))
    rgb=[col(c)[:3] for c in pal];paper=(240,240,240)
    for p,a in on(x0).items():
        assert pal[b[at[p]]]==0,('not empty',p)
        a=min(1,a/255*1.3);c=[paper[i]*(1-a)+ink[i]*a for i in range(3)]
        b[at[p]]=min((i for i in range(256) if pal[i]),key=lambda i:sum((u-v)**2 for u,v in zip(rgb[i],c)))
    return bytes(b)
if __name__=='__main__':
    r=render(stamp(open('out/S_START00.TML','rb').read()),['ex01']);w=Image.new('RGB',r.size,(240,240,240))
    w.paste(r.convert('RGB'),(0,0),Image.frombytes('L',r.size,bytes(0 if c[:3]==(255,0,255) else 255 for c in r.getdata())));w.resize((1024,720)).save(sys.argv[1])
