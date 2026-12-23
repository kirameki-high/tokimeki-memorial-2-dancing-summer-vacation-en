"""titlemenu.py: redraw the Japanese title menu words in S_START01-03.TML in English. Same file size; only texels change."""
import sys,os
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from tmlr import parse,render,col
from PIL import Image,ImageDraw,ImageFont
def cels(S):
    o=[];c=[]
    for s in S:
        c.append(s)
        if s[0]==2: o.append(c);c=[]
    if c:o.append(c)
    return o
def words(t,h,wide=1.75):
    """coverage 0..255, cap height h, stretched sideways like the original lettering"""
    k=8;f=ImageFont.load_default(100);b=f.getbbox('H',anchor='ls');f=ImageFont.load_default(100*h*k/-b[1])
    w=int(f.getlength(t));im=Image.new('L',(w+4*k,int(h*k*1.5)),0);ImageDraw.Draw(im).text((2*k,h*k+k),t,font=f,fill=255,anchor='ls')
    return im.resize((int(im.width*wide/k),im.height//k),Image.LANCZOS)
ITEMS={'S_START01':[(['base','ex01','ex02'],'Game Start',149),(['base','ex03','ex04'],'Options',170),(['base'],'Extras',191)],
       'S_START02':[(['base','ex01','ex02'],'Game Start',149),(['base','ex03','ex04'],'Options',170),(['base','ex05','ex06'],'Extras',191)],
       'S_START03':[(['base','ex03','ex04'],'Album Mode',192)]}
def redo(name,b):
    b=bytearray(b);pal,P,L=parse(bytes(b));rgb=[col(c)[:3] for c in pal];cache={}
    def near(c):
        c=tuple(int(x) for x in c)
        if c not in cache: cache[c]=min((i for i in range(256) if pal[i]),key=lambda i:sum((x-y)**2 for x,y in zip(rgb[i],c)))
        return cache[c]
    for layers,t,cy in ITEMS[name]:
        m=words(t,11);x0,x1=160,352;y0,y1=cy-9,cy+9
        for nm,_,S in L:
            if nm not in layers: continue
            for c in cels(S):
                at={}
                for s in c:
                    o,W,_h=P[s[1]]
                    for j in range(s[5]):
                        if y0<=s[7]+j<y1:
                            for i in range(s[4]):
                                if 145<=s[6]+i<x1: at[s[6]+i,s[7]+j]=o+(s[3]+j)*W+s[2]+i
                get=lambda x,y:rgb[b[at[x,y]]]
                for y in range(y0,y1):
                    if (x0,y) not in at: continue
                    bg=[b[at[x,y]] for x in range(150,158)]          # clean stretch left of the word
                    r=[rgb[i] for i in bg];av=[sum(q[k] for q in r)/8 for k in range(3)]
                    far=max((get(x,y) for x in range(x0,x1) if (x,y) in at),key=lambda q:sum((av[k]-q[k])*(1 if nm=='base' else -1) for k in range(3)))
                    if sum(abs(far[k]-av[k]) for k in range(3))<60: continue   # no lettering on this row
                    ink.setdefault((nm,id(c)),{})[y]=far
                    for x in range(x0,x1):
                        if (x,y) in at: b[at[x,y]]=bg[(x-150)%8]
                K=ink[nm,id(c)];best=lambda y:K[min(K,key=lambda q:abs(q-y))]
                ox=256-m.width//2;oy=cy-7
                for j in range(m.height):
                    y=oy+j
                    # rows where the old word had no ink take the colour of the nearest inked row
                    yy=min((q for q in K if sum(abs(K[q][k]-get(150,q)[k]) for k in range(3))>=60),key=lambda q:abs(q-y))
                    for i in range(m.width):
                        a=m.getpixel((i,j))/255
                        if a>.12 and (ox+i,y) in at and y0<=y<y1:
                            g=get(ox+i,y);b[at[ox+i,y]]=near([g[k]+(K[yy][k]-g[k])*min(1,a*1.15) for k in range(3)])
    return bytes(b)
ink={}
if __name__=='__main__':
    os.makedirs('Work/menus/out',exist_ok=True);R=[]
    for n in ITEMS:
        a=open('Work/menus/x/tml/%s.TML'%n,'rb').read();b=redo(n,a);assert len(a)==len(b);open('Work/menus/out/%s.TML'%n,'wb').write(b)
        for q in(a,b):
            pal,P,L=parse(q);base=render(q,['base'])
            for nm in ('ex02','ex04','ex06'):
                if any(l[0]==nm for l in L): 
                    i=base.copy();o=render(q,[nm]);o.putdata([(p if p[:3]!=(255,0,255) else (0,0,0,0)) for p in o.getdata()]);i.alpha_composite(o);R.append(i.crop((0,120,512,235)))
    W=Image.new('RGB',(1030,119*((len(R)+1)//2)));[W.paste(i,(516*(k%2),119*(k//2))) for k,i in enumerate(R)];W.save('Work/menus/pics/title_check.png')
