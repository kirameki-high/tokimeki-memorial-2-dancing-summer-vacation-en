"""logo.py: the game logo in English letters, drawn as rounded tubes like the original. Run in Work/menus.
Writes out/S_START00.TML (title screen) and x/mov/logo.raw (new minus old logo for the opening movies, used by openenc.c)."""
import sys,os,math
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/../../../handoff/tools']
from PIL import Image,ImageDraw,ImageChops,ImageFilter
K=10;UW,UH=330,132                   # big canvas: K pixels a unit; unit = 1 line high, 1.6 title-screen pixels wide
def arc(cx,cy,rx,ry,a,b,n=40): return [(cx+rx*math.cos(math.radians(a+(b-a)*i/n)),cy+ry*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
def caps(h):                         # centre lines; y up from the base line
    r=h/4
    return {'M':(23,[[(0,0),(1.5,h),(11.5,h*.32),(21.5,h),(23,0)]]),
     'E':(13.5,[[(13,h),(3,h)]+arc(3,h-3,3,3,90,180)+arc(3,3,3,3,180,270)+[(13.5,0)],[(1,h*.52),(11.5,h*.52)]]),
     'O':(20,[arc(10,h/2,10,h/2,0,360,80)]),
     'R':(15.5,[[(0,0),(0,h),(8,h)]+arc(8,h*.75,7,h*.25,90,-90)+[(0,h*.5)],[(7,h*.5),(15.5,0)]]),
     'I':(0,[[(0,0),(0,h)]]),'A':(20,[[(0,0),(10,h),(20,0)],[(4,h*.33),(16,h*.33)]]),'L':(11.5,[[(0,h),(0,3)]+arc(3,3,3,3,180,270)+[(11.5,0)]])}
def small(h):
    x=h*.62;r=5.2
    m=[[(0,0),(0,x)],[(0,x*.55)]+arc(4,x-4,4,4,180,0)+[(8,0)],[(8,x*.55)]+arc(12,x-4,4,4,180,0)+[(16,0)]]
    return {'T':(15,[[(0,h),(15,h)],[(7.5,h),(7.5,0)]]),'o':(10.4,[arc(r,x/2,r,x/2,0,360,60)]),'k':(8.4,[[(0,0),(0,h)],[(8,x),(0,x*.4)],[(2.8,x*.6),(8.4,0)]]),
     'i':(0,[[(0,0),(0,x)],[(0,h-.6),(0,h-.5)]]),'m':(16,m),'e':(10.4,[[(.2,x*.5),(10.2,x*.5)]+arc(r,x/2,r,x/2,0,300,60)])}
def layout(t,G,u,base,gap,shear,kern={},sq=1):
    S=[]
    for i,c in enumerate(t):
        w,st=G[c]
        S+=[[(u+x*sq+shear*y,base-y) for x,y in s] for s in st];u+=w*sq+gap+kern.get(t[i:i+2],0)
    return S,u-gap
def tube(S,w):
    im=Image.new('L',(UW*K,UH*K),0);d=ImageDraw.Draw(im);r=w*K/2
    for s in S:
        P=[(x*K,y*K) for x,y in s];d.line(P,fill=255,width=round(w*K),joint='curve')
        for x,y in P: d.ellipse((x-r,y-r,x+r,y+r),fill=255)
    return im
SW=[(77,61.8,62.3),(95,59,61.3),(118,54.5,59.3),(140,51,57.4),(164,49.2,56.2),(190,49,56),(215,50,57),(242,51.6,58.6),(266,54.4,61.4),(290,57,63.7),(320,59,65.3),(350,59.6,65.8),(385,57.5,63),(410,55,59.8),(432,52,54),(456,47.6,48.4)]
SC=[(77,(40,176,176)),(128,(48,184,170)),(190,(84,188,180)),(242,(122,192,184)),(300,(150,202,188)),(360,(168,208,192)),(410,(184,216,200)),(456,(208,228,220))]
def lerp(T,x):
    for a,b in zip(T,T[1:]):
        if x<=b[0]: f=max(0,(x-a[0])/(b[0]-a[0]));return tuple(p+(q-p)*f for p,q in zip(a[1],b[1]))
    return T[-1][1]
def layers():
    """list of (mask, colour function of title x,y) from back to front"""
    sw=Image.new('L',(UW*K,UH*K),0);d=ImageDraw.Draw(sw)
    def cr(j):
        P=[(a[0],a[j]) for a in SW];o=[]
        for i in range(len(P)-1):
            p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
            for k in range(8):
                t=k/8;o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-e)*t*t+(3*b-a-3*c+e)*t**3) for a,b,c,e in zip(p0,p1,p2,p3)))
        return o+[P[-1]]
    d.polygon([(x/1.6*K,y*K) for x,y in cr(1)+cr(2)[::-1]],fill=255)
    blue=lambda x,y:(96,112,176)
    a,e=layout('Tokimeki',small(24),59.5,53.6,6.9,.2,{'To':-4,'ki':-.5,'im':.3},.89);b,e2=layout('MEMORIAL',caps(33),51,101.5,10.3,.2,{'RI':.3,'IA':-1.8,'AL':-1.2,'ME':.3},.875)
    b.append([(51,101.5)]+[(51-21*t,101.5+7.5*math.sin(t*math.pi*.62)-2.5*t) for t in [i/20 for i in range(1,21)]])   # tail of the first letter, as in the original
    print('Tokimeki ends at',(e+5)*1.6,'MEMORIAL at',e2*1.6)
    T=[(27,(140,190,242)),(36,(178,210,238)),(45,(200,220,236)),(57,(224,236,244))];M=[(66,(232,136,176)),(75,(238,150,183)),(86,(238,172,192)),(98,(239,192,208)),(110,(242,214,220))]
    return [(sw,lambda x,y:lerp(SC,x)),(tube(a,7.6),blue),(tube(a,3.9),lambda x,y:lerp(T,y)),(tube(b,10.4),blue),(tube(b,5.8),lambda x,y:lerp(M,y))]
LAY=layers()
def draw(size,ax,bx,ay,by,bg):
    """logo on picture bg; picture x = ax*title_x+bx, y = ay*title_y+by. Returns picture and coverage."""
    W,Ht=size;S=4;out=bg.convert('RGB');cov=Image.new('L',size,0)
    for m,c in LAY:
        q=m.filter(ImageFilter.BoxBlur(K/ay/S/2)).transform((W*S,Ht*S),Image.AFFINE,(K/1.6/ax/S,0,(.5/S-bx)/ax/1.6*K,0,K/ay/S,(.5/S-by)/ay*K),Image.BILINEAR).resize(size,Image.BOX)
        col=Image.new('RGB',size);p=col.load()
        for y in range(Ht):
            for x in range(W): p[x,y]=tuple(int(v+.5) for v in c((x+.5-bx)/ax,(y+.5-by)/ay))
        out.paste(col,(0,0),q);cov=ImageChops.lighter(cov,q)
    return out,cov
def zone(x,y):   # title-screen pixels that held the Japanese letters (not Substories, the 2, the (R), Dancing Summer Vacation)
    if 381<=x<394 and (100 if x>384 else 103)<=y<111: return False
    if x<279: return 20<=y<62 or 62<=y<(116 if x<88 else 109)
    return x<(398 if y<68 else 401) and 53<=y<92 or x<394 and 92<=y<109
def title():
    from tmlr import parse,render,col
    b=bytearray(open('x/tml/S_START00.TML','rb').read());pal,P,L=parse(bytes(b));rgb=[col(c)[:3] for c in pal];S=next(l[2] for l in L if l[0]=='ex01')
    at={}
    for s in S:
        off,W,_=P[s[1]]
        for j in range(s[5]):
            for i in range(s[4]): at[s[6]+i,s[7]+j]=off+(s[3]+j)*W+s[2]+i
    clear=next(i for i,c in enumerate(pal) if c==0);im,cov=draw((512,240),1,0,1,0,Image.new('RGB',(512,240),(240,244,244)));p=im.load();q=cov.load();C={};miss=0
    ids=[i for i in {b[k] for k in at.values()} if pal[i]]
    for y in range(240):
        for x in range(512):
            if not zone(x,y): continue
            if (x,y) not in at: miss+=q[x,y]>70;continue
            if q[x,y]<60: b[at[x,y]]=clear;continue
            c=p[x,y]
            if c not in C: C[c]=min(ids,key=lambda i:3*(rgb[i][0]-c[0])**2+6*(rgb[i][1]-c[1])**2+2*(rgb[i][2]-c[2])**2)
            b[at[x,y]]=C[c]
    print('pixels outside the sprites:',miss);open('out/S_START00.TML','wb').write(b)
    r=render(bytes(b),['ex01']);w=Image.new('RGB',r.size,(240,240,240));m=Image.new('L',r.size);m.putdata([0 if c[:3]==(255,0,255) else 255 for c in r.getdata()]);w.paste(r.convert('RGB'),(0,0),m);w.crop((30,10,482,140)).resize((1356,624),0).save('x/sg/logo_new.png')
def movie():
    # x/mov/oldlogo.yuv (float Y Cb Cr, 320x176) comes from openenc: the average of the still logo frames
    import array
    W,Ht=320,176;a=array.array('f');a.frombytes(open('x/mov/oldlogo.yuv','rb').read());Y,B,R=a[:W*Ht],a[W*Ht:W*Ht*5//4],a[W*Ht*5//4:]
    ax,bx,ay,by=.6114,6.16,.9608,13.98
    white=Y[5];im,cov=draw((W,Ht),ax,bx,ay,by,Image.new('RGB',(W,Ht),(int(white+.5),)*3));p=im.load()
    zm=Image.new('L',(W,Ht),0);z=zm.load()
    for y in range(Ht):
        for x in range(W): z[x,y]=255 if zone(int((x+.5-bx)/ax),int((y+.5-by)/ay)) else 0
    N=array.array('f',a)
    for y in range(Ht):
        for x in range(W):
            if z[x,y]: r,g,b=p[x,y];N[y*W+x]=.299*r+.587*g+.114*b
    for y in range(Ht//2):
        for x in range(W//2):
            q=[(p[2*x+i,2*y+j],z[2*x+i,2*y+j]) for i in(0,1) for j in(0,1)];k=sum(1 for c in q if c[1])/4
            if k:
                r,g,b=[sum(c[0][m] for c in q)/4 for m in(0,1,2)];o=y*W//2+x
                N[W*Ht+o]+=k*(128-.1687*r-.3313*g+.5*b-B[o]);N[W*Ht*5//4+o]+=k*(128+.5*r-.4187*g-.0813*b-R[o])
    array.array('f',[n-o for n,o in zip(N,a)]).tofile(open('x/mov/logo.raw','wb'))
if __name__=='__main__': movie() if sys.argv[1:]==['movie'] else title()
