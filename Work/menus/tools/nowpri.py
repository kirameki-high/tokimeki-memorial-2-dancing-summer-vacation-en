"""nowpri.py: S_NOWPRI.BMP (picture on empty Album slots) with the English logo. Run in Work/menus after logo.py.
Fits the Japanese title logo to the old picture (place, size, fading), then puts the English one through the same steps.
Only the pixels that held the Japanese letters change; size, header and palette stay as they were."""
import sys,os
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/../../../handoff/tools']
from PIL import Image
import logo
from tmlr import render
def pic(p):
    r=render(open(p,'rb').read(),['ex01']);w=Image.new('RGB',r.size,(255,255,255));m=Image.new('L',r.size);m.putdata([0 if c[:3]==(255,0,255) else 255 for c in r.getdata()]);w.paste(r.convert('RGB'),(0,0),m);return w
old=Image.open('x/bmp/S_NOWPRI.BMP');raw=open('x/bmp/S_NOWPRI.BMP','rb').read();O=old.convert('RGB');W,Ht=O.size
J,E=pic('x/tml/S_START00.TML'),pic('out/S_START00.TML')
def small(im,ax,bx,ay,by):     # picture x = ax*title_x+bx ; averaged over each pixel
    S=6;return im.transform((W*S,Ht*S),Image.AFFINE,(1/ax/S,0,-bx/ax,0,1/ay/S,-by/ay),Image.BILINEAR).resize((W,Ht),Image.BOX)
og=list(O.convert('L').getdata());idx=[y*W+x for y in range(4,Ht-4) for x in range(4,W-4)]
def fit(a,b):
    n=len(a);ma,mb=sum(a)/n,sum(b)/n;va=sum((x-ma)**2 for x in a);c=sum((x-ma)*(y-mb) for x,y in zip(a,b));k=c/va if va else 0;return k,mb-k*ma,sum((y-mb)**2 for y in b)-k*c
def err(p):
    g=list(small(JL,*p).getdata());return fit([g[i] for i in idx],[og[i] for i in idx])[2]
JL=J.convert('L');bb=[i for i in range(J.width) if min(JL.crop((i,0,i+1,JL.height)).getdata())<215];bv=[i for i in range(J.height) if min(JL.crop((0,i,JL.width,i+1)).getdata())<215]
dark=[(i%W,i//W) for i in idx if og[i]<225];x0,x1,y0,y1=min(d[0] for d in dark),max(d[0] for d in dark),min(d[1] for d in dark),max(d[1] for d in dark)
print('title logo',bb[0],bb[-1],bv[0],bv[-1],'picture logo',x0,x1,y0,y1)
ax=(x1-x0)/(bb[-1]-bb[0]);ay=(y1-y0)/(bv[-1]-bv[0]);p=[ax,x0-ax*bb[0],ay,y0-ay*bv[0]];best=err(p);st=[.01,1,.02,1]
while max(st[1],st[3])>.03:
    hit=False
    for k in range(4):
        for s in(1,-1):
            q=p[:];q[k]+=s*st[k]
            if k in(0,2): q[k+1]-=s*st[k]*((bb[0]+bb[-1])/2 if k==0 else (bv[0]+bv[-1])/2)
            e=err(q)
            if e<best: p,best,hit=q,e,True
    if not hit: st=[s/2 for s in st]
print('fit',[round(v,4) for v in p],'average error',round((best/len(idx))**.5,2))
js=small(J,*p);K=[]                      # fading: a straight line for each colour, through matching brightness ranks (small misplacements do not matter)
for a,b in zip(js.split(),O.split()):
    a,b=[sorted(c.getdata()[i] for i in idx) for c in(a,b)];n=len(a)//2;k,c,_=fit(a[:n],b[:n]);K.append((k,c));print('fading %.3f x + %.1f'%(k,c))
pal=old.getpalette();ids=sorted(set(old.getdata()));rgb={i:tuple(pal[i*3:i*3+3]) for i in ids};bg=max(ids,key=lambda i:sum(1 for v in old.getdata() if v==i))
def near(c): return min(ids,key=lambda i:3*(rgb[i][0]-c[0])**2+6*(rgb[i][1]-c[1])**2+2*(rgb[i][2]-c[2])**2)
m,c=logo.LAY[0];dy=.7;m2=Image.new('L',m.size,0);m2.paste(m,(0,round(dy/p[2]*logo.K)));logo.LAY[0]=(m2,c)   # the green wave sits a little lower in this picture
im,cov=logo.draw((W,Ht),*p,Image.new('RGB',(W,Ht),(255,255,255)));e=im.load();q=cov.load();new=old.copy();P=new.load();n=0
for y in range(4,Ht-4):
    for x in range(4,W-4):
        if logo.zone(int((x+.5-p[1])/p[0]),int((y+.5-p[3])/p[2])): P[x,y]=near([k*v+c for v,(k,c) in zip(e[x,y],K)]) if q[x,y]>12 else bg;n+=1
off=int.from_bytes(raw[10:14],'little');bpp=int.from_bytes(raw[28:30],'little');h=int.from_bytes(raw[22:26],'little',signed=True);assert bpp==8;row=(W+3)&~3
b=bytearray(raw);d=list(new.getdata())
for y in range(Ht): o=off+(Ht-1-y if h>0 else y)*row;b[o:o+W]=bytes(d[y*W:y*W+W])
assert len(b)==len(raw) and b[:off]==raw[:off];open('out/S_NOWPRI.BMP','wb').write(b);print(n,'pixels changed')
s=Image.new('RGB',(W*8,Ht*16+10));s.paste(O.resize((W*8,Ht*8),0),(0,0));s.paste(Image.open('out/S_NOWPRI.BMP').convert('RGB').resize((W*8,Ht*8),0),(0,Ht*8+10));s.save('x/sg/nowpri.png')
