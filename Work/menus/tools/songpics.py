"""songpics.py: English song titles in the dance game's pictures (Disc 2) -> out/cd2/<same path>, same sizes.
WAT/BG/TTL_*.TPX (title before a song), YAM_D/SELECT_M.TPM items 9-15 (song list), RECORD.TPM (records), DEMO.TPM (attract screen)."""
import os,sys,struct,random,math
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../..';sys.path[:0]=[H,R+'/handoff/tools']
from gfx import unlz
from lzopt import lz
from PIL import Image,ImageDraw,ImageFont,ImageFilter
SF='/System/Library/Fonts/Supplemental/';random.seed(1)
def font(n,s,i=0):return ImageFont.truetype((SF if os.path.exists(SF+n) else '/System/Library/Fonts/')+n,s,index=i)
class Pic:
    def __init__(s,b,a):
        s.r=bytearray(unlz(b,a)[0]);r=s.r;f=struct.unpack_from('<I',r,4)[0]&7;s.four=f==0
        z=struct.unpack_from('<I',r,8)[0];s.pal=struct.unpack_from('<%dH'%(16 if s.four else 256),r,20);s.p=8+z+12
        w,h=struct.unpack_from('<HH',r,8+z+8);s.w,s.h=w*(4 if s.four else 2),h
        d=r[s.p:];s.px=[v for t in d for v in(t&15,t>>4)] if s.four else list(d);s.px=s.px[:s.w*s.h]
        s.rgb=[((v&31)*8,(v>>5&31)*8,(v>>10&31)*8) for v in s.pal];s.c={}
        s.im=Image.new('RGB',(s.w,s.h));s.im.putdata([s.rgb[v] for v in s.px]);s.old=s.im.copy()
    def near(s,c):
        if c not in s.c:s.c[c]=min((i for i in range(len(s.pal)) if s.pal[i]),key=lambda i:sum(k*(a-b)**2 for k,a,b in zip((3,4,2),s.rgb[i],c)))
        return s.c[c]
    def pack(s,dither=0,clear=None):
        """changed pixels go to the nearest colour; clear = mask of see-through pixels"""
        a=s.im.load();b=s.old.load();B=(0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5)
        for y in range(s.h):
            for x in range(s.w):
                if clear and clear[x,y]:s.px[y*s.w+x]=0
                elif a[x,y]!=b[x,y]:
                    k=(B[(y&3)*4+(x&3)]-7.5)/16*dither;s.px[y*s.w+x]=s.near(tuple(max(0,min(255,int(v+k)))for v in a[x,y]))
        s.r[s.p:s.p+len(s.px)//(1+s.four)]=bytes(s.px[i]|s.px[i+1]<<4 for i in range(0,len(s.px),2)) if s.four else bytes(s.px)
        return lz(s.r)
def fill(im,m,grain=0,it=250):
    """paint over the masked pixels from their surroundings"""
    w,h=im.size;a=im.load();q=m.load();M=[(x,y) for y in range(h) for x in range(w) if q[x,y]];S=set(M);V={}
    todo=set(M)
    while todo:
        new={}
        for x,y in todo:
            n=[V[k] if k in V else a[k] for k in((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if 0<=k[0]<w and 0<=k[1]<h and k not in todo]
            if n:new[x,y]=tuple(sum(c)/len(n) for c in zip(*n))
        V.update(new);todo-=new.keys()
    for _ in range(it):
        for x,y in M:
            n=[V[k] if k in S else a[k] for k in((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if 0<=k[0]<w and 0<=k[1]<h]
            V[x,y]=tuple(sum(c)/len(n) for c in zip(*n))
    for (x,y),v in V.items():
        g=random.gauss(0,grain) if grain else 0;a[x,y]=tuple(max(0,min(255,int(c+g)))for c in v)
def strokes(im,box,test,grow):
    m=Image.new('L',im.size);q=m.load();a=im.load()
    for y in range(box[1],box[3]):
        for x in range(box[0],box[2]):
            if test(*a[x,y]):q[x,y]=255
    if grow:m=m.filter(ImageFilter.MaxFilter(2*grow+1))
    return m
def text(size,s,f,xy,angle=0,squeeze=1.0,shear=0):
    """antialiased mask, text centred at xy; f is a font at 4x size"""
    b=f.getbbox(s);t=Image.new('L',(b[2]-b[0]+16,b[3]-b[1]+16));ImageDraw.Draw(t).text((8-b[0],8-b[1]),s,font=f,fill=255)
    if shear:
        k=int(shear*t.height);t=t.transform((t.width+k,t.height),Image.AFFINE,(1,shear,-k,0,1,0),Image.BICUBIC)
    if squeeze!=1:t=t.resize((int(t.width*squeeze),t.height),Image.LANCZOS)
    if angle:t=t.rotate(angle,Image.BICUBIC,expand=True)
    m=Image.new('L',(size[0]*4,size[1]*4));m.paste(t,(int(xy[0]*4-t.width/2),int(xy[1]*4-t.height/2)));bb=m.getbbox()
    assert bb[0]>0 and bb[1]>0 and bb[2]<m.width and bb[3]<m.height,(s,bb,m.size);return m
def down(m,size):return m.resize(size,Image.BOX)
def save(path,b):
    assert len(b)==len(raw(path)),(path,len(b),len(raw(path)))
    p=H+'/../out/cd2/'+path;os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'wb').write(b)
def raw(path):return bytearray(open(H+'/../x/cd2/CDROM2/'+path,'rb').read())
def put(d,k,data):
    """replace item k; later items move, the file keeps its size"""
    N=len(d);n=struct.unpack_from('<I',d)[0];o=list(struct.unpack_from('<%dI'%n,d,4));I=[]
    for i in range(n):
        if d[o[i]:o[i]+4]==b'\x10\0\0\0':raise SystemExit('raw item')
        I.append(bytes(d[o[i]:unlz(d,o[i])[1]]))
    print('   item',k,len(data),'was',len(I[k]),end='; ');I[k]=data;x=bytearray(d[:o[0]])
    for i in range(n):struct.pack_into('<I',x,4+4*i,len(x));x+=I[i]
    print('file',len(x),'of',N);d[:]=x+bytes(max(0,N-len(x)));return len(x)-N
def glow(m,r):return m.filter(ImageFilter.GaussianBlur(r))
def shift(m,x,y):
    o=Image.new('L',m.size);o.paste(m,(x,y));return o
def titles():
    for n in('ASED','ASOP','T1ED','T2ED','T2OP'):
        d=raw('WAT/BG/TTL_%s.TPX'%n);p=Pic(d,8);im=p.im;Z=im.size
        if n=='ASED':
            fill(im,strokes(im,(36,94,284,142),lambda r,g,b:1,0) if 0 else strokes(im,(36,94,284,140),lambda r,g,b:min(r,g,b)>150 or (r<60 and g<130),3))
            m=text(Z,'In a Spring Breeze',font('Georgia Italic.ttf',108),(160,117));w=(250,250,250);sh=(40,90,30)
            im.paste(sh,(0,0),shift(glow(down(m,Z),1.2),2,2).point(lambda v:v*.8));im.paste(w,(0,0),down(m,Z))
        if n=='ASOP':
            fill(im,strokes(im,(60,186,262,216),lambda r,g,b:1,0))
            m=down(text(Z,'Heartbeat Music Box',font('Rockwell.ttc',84,2),(161,201)),Z)
            im.paste((255,250,235),(0,0),glow(m.filter(ImageFilter.MaxFilter(5)),1.5));im.paste((216,160,72),(0,0),m)
        if n=='T1ED':
            fill(im,strokes(im,(92,104,224,142),lambda r,g,b:min(r,g,b)>205,1),9,60)
            dr=ImageDraw.Draw(im);dr.rectangle((124,98,193,150),outline=(248,240,232))
            m=down(text(Z,'Our Time Together',font('Baskerville.ttc',112),(160,124)),Z)
            im.paste((70,40,24),(0,0),shift(glow(m.filter(ImageFilter.MaxFilter(3)),1),1,1).point(lambda v:v*.85));im.paste((250,248,244),(0,0),m)
        if n=='T2ED':
            fill(im,strokes(im,(30,30,300,200),lambda r,g,b:1,0).point(lambda v:0) if 0 else band(Z))
            m=down(text(Z,'Glad I Met You',font('Chalkboard.ttc',150,1),(164,112),-24),Z)
            im.paste((70,150,225),(0,0),shift(glow(m,3),-2,9));im.paste((250,252,252),(0,0),glow(m,.6))
        if n=='T2OP':
            fill(im,strokes(im,(12,62,310,176),lambda r,g,b:g>185 and b>150,2),4,60)
            m=down(text(Z,'God of Courage',font('MarkerFelt.ttc',176,1),(160,120),4),Z)
            im.paste((130,60,40),(0,0),shift(glow(m,1),1,2).point(lambda v:v*.5));im.paste((248,236,216),(0,0),m)
        print(n);k=p.pack();put(d,0,k);save('WAT/BG/TTL_%s.TPX'%n,d);game(n,k);im2=Image.new('RGB',Z);im2.putdata([p.rgb[v] for v in p.px]);yield n,im2
def game(n,k):
    """the same picture opens the song itself (WAT/BG/<song>.TPX); In a Spring Breeze also has two faint copies"""
    d=raw('WAT/BG/%s.TPX'%n);put(d,{'ASED':0,'ASOP':6,'T1ED':1,'T2ED':0,'T2OP':0}[n],k)
    if n=='ASED':
        src=Pic(raw('WAT/BG/ASED.TPX'),struct.unpack_from('<I',raw('WAT/BG/ASED.TPX'),4)[0]).im
        ms=strokes(src,(36,94,284,140),lambda r,g,b:min(r,g,b)>150 or (r<60 and g<130),3)
        for i in(1,2):
            p=Pic(d,struct.unpack_from('<I',d,4+4*i)[0]);Z=p.im.size;fill(p.im,ms)
            m=down(text(Z,'In a Spring Breeze',font('Georgia Italic.ttf',108),(160,117)),Z);p.im.paste((255,255,255),(0,0),m.point(lambda v:int(v*.35)));p.im.paste((90,110,80) if i==1 else (110,105,105),(0,0),shift(m,1,1).point(lambda v:int(v*.12)))
            put(d,i,p.pack());p.im.save(H+'/../pics/ased%d.png'%i)
    save('WAT/BG/%s.TPX'%n,d)
def band(Z):
    m=Image.new('L',Z);ImageDraw.Draw(m).polygon([(26,24),(70,24),(304,150),(304,206),(250,206),(26,92)],fill=255);return m
T=[None,'Our Time Together','God of Courage','Glad I Met You','Heartbeat Music Box','In a Spring Breeze']
def lerp(a,b,t):return tuple(int(u+(v-u)*t) for u,v in zip(a,b))
def grad(size,cs,vert=False):
    g=Image.new('RGB',size);q=g.load();n=(size[1] if vert else size[0])-1
    for y in range(size[1]):
        for x in range(size[0]):
            t=(y if vert else x)/n*(len(cs)-1);i=min(int(t),len(cs)-2);q[x,y]=lerp(cs[i],cs[i+1],t-i)
    return g
def wave(m,h):
    """bend a 4x mask along the original's curve"""
    o=Image.new('L',m.size);w=m.width
    for x in range(w):o.paste(m.crop((x,0,x+1,m.height)),(x,int(h*4*math.sin((x/w)*6.28-.3)*-1)))
    return o
def look(k,im,m1,Z,cy=None):
    """letter colours for song k; m1 = 4x mask"""
    m=down(m1,Z);fat=lambda n:down(m1.filter(ImageFilter.MaxFilter(n)),Z)
    if k==1:im.paste((48,96,200),(0,0),fat(9));im.paste((248,248,248),(0,0),m)
    if k==2:
        im.paste((72,32,8),(0,0),shift(fat(13),1,2));im.paste((248,240,232),(0,0),fat(17) if Z[1]>20 else fat(9));im.paste((248,144,40),(0,0),fat(9) if Z[1]>20 else m)
        if Z[1]>20:im.paste((248,244,240),(0,0),m)
    if k==3:im.paste((176,176,160),(0,0),fat(9));im.paste(grad(Z,[(240,168,96),(240,232,88),(240,168,96),(232,128,104),(232,128,104)]),(0,0),m)
    if k==4:im.paste((40,32,24),(0,0),shift(fat(9),1,2));im.paste((240,232,216),(0,0),fat(9));im.paste(grad(Z,[(224,96,24),(240,216,16),(240,216,16),(224,96,24)]),(0,0),m)
    if k==5:im.paste((184,16,56) if Z[1]>20 else (184,16,56),(0,0),fat(9));im.paste((248,248,248),(0,0),m)
def small():
    d=raw('YAM_D/SELECT_M.TPM');d[:]=open(H+'/../out/SELECT_M.TPM','rb').read();o=struct.unpack_from('<17I',d,4);out=[]
    F=[None,('Arial Rounded Bold.ttf',84,0,1),('Arial Rounded Bold.ttf',92,0,1),('Arial Rounded Bold.ttf',88,0,1),('Arial Rounded Bold.ttf',72,0,1),('Baskerville.ttc',100,1,1)]
    for k in range(6):
        p=Pic(d,struct.unpack_from('<I',d,4+4*(9+k))[0]);im=p.im;Z=im.size;clear=None
        if k==0:
            im.paste((0,0,0),(40,0,160,13));m1=text(Z,'MOTTO! MOTTO!',font('Arial Rounded Bold.ttf',44),(98,7));m=down(m1,Z)
            im.paste((136,24,88),(0,0),down(m1.filter(ImageFilter.MaxFilter(7)),Z));im.paste((240,136,176),(0,0),m)
            q=Image.new('L',Z);qq=q.load();f=down(m1.filter(ImageFilter.MaxFilter(7)),Z).load()
            for y in range(13):
                for x in range(40,160):qq[x,y]=255*(f[x,y]<90)
            clear=qq
        else:
            y0,y1=(8,44) if k<3 else (12,42)
            if k in(1,2,4):fill(im,strokes(im,((18,170),(8,185),(2,190))[(1,2,4).index(k)] and (((18,6,170,44),(7,7,185,46),(2,10,190,44))[(1,2,4).index(k)]),lambda r,g,b:1,0),0,120)
            if k==3:im.paste((0,0,0),(0,0)+Z)
            if k==5:
                for y in range(51):im.paste(((56,192,240),(232,128,176),(176,208,240))[(y>=13)+(y>=40)],(0,y,192,y+1))
            n,s,i,_=F[k];m1=text(Z,T[k],font(n,s,i),(96,25 if k!=3 else 28),squeeze=min(1,700/(font(n,s,i).getlength(T[k])+16)))
            if k==3:m1=wave(m1,6)
            look(k,im,m1,Z)
            if k==3:
                f=down(m1.filter(ImageFilter.MaxFilter(9)),Z).load();q=Image.new('L',Z);qq=q.load()
                for y in range(Z[1]):
                    for x in range(Z[0]):qq[x,y]=255*(f[x,y]<110)
                clear=qq
        print('banner',k);b=p.pack(24 if k in(1,2,4) else 0,clear);put(d,9+k,b);i2=Image.new('RGB',Z);i2.putdata([p.rgb[v] for v in p.px]);out.append(i2)
    save('YAM_D/SELECT_M.TPM',d)
    d=raw('YAM_D/RECORD.TPM');p=Pic(d,struct.unpack_from('<I',d,4)[0]);im=p.im;p.c[0,0,0]=p.px[50*256+9]  # the see-through black
    for k in range(6):
        Z=(168,13);y=2+16*k;c=im.crop((8,y,176,y+13))
        if k==0:
            c=out[0].crop((0,14,192,50)).resize((168,9),Image.LANCZOS);t=Image.new('RGB',Z);t.paste(c,(0,4));c=t
            c=out[0].crop((0,0,192,51)).resize(Z,Image.LANCZOS)
        else:
            c=out[k].copy();src=Pic(d if 0 else raw('YAM_D/SELECT_M.TPM'),o[9+k]).im
            if k in(1,2,4):
                fill(src,strokes(src,((18,6,170,44),(7,7,185,46),(2,10,190,44))[(1,2,4).index(k)],lambda r,g,b:1,0),0,60);c=src.crop((0,0,192,51)).resize(Z,Image.LANCZOS)
            elif k==3:c=Image.new('RGB',Z)
            else:
                c=Image.new('RGB',Z);[c.paste(((56,192,240),(232,128,176),(176,208,240))[(yy>=3)+(yy>=10)],(0,yy,168,yy+1)) for yy in range(13)]
            look(k,c,text(Z,T[k],font('Arial Rounded Bold.ttf',40),(84,6.5)),Z)
        im.paste(c,(8,y))
    print('record');b=p.pack();put(d,0,b);save('YAM_D/RECORD.TPM',d);i2=Image.new('RGB',im.size);i2.putdata([p.rgb[v] for v in p.px]);out.append(i2.crop((0,0,180,130)))
    d=raw('YAM_D/DEMO.TPM');n=struct.unpack_from('<I',d)[0];o=struct.unpack_from('<%dI'%n,d,4);p=Pic(d,o[1]);im=p.im;Z=im.size
    fill(im,strokes(im,(4,190,242,212),lambda r,g,b:1,0),0,80)
    for x,y,s in((42,195.5,'Motto! Motto! Tokimeki'),(42,206,T[1]),(122,195.5,T[2]),(122,206,T[3]),(201,195.5,T[4]),(201,206,T[5])):
        m1=text(Z,s,font('Avenir Next Condensed.ttc',38,0),(x,y),squeeze=min(1,300/font('Avenir Next Condensed.ttc',38,0).getlength(s)));m=down(m1,Z)
        im.paste((16,56,40),(0,0),shift(down(m1.filter(ImageFilter.MaxFilter(5)),Z),1,1));im.paste((248,248,240),(0,0),m.point(lambda v:min(255,int(v*1.3))))
    print('demo');b=p.pack();put(d,1,b);save('YAM_D/DEMO.TPM',d);i2=Image.new('RGB',Z);i2.putdata([p.rgb[v] for v in p.px]);out.append(i2.crop((0,185,320,215)));return out
if __name__=='__main__':
    if 'small' not in sys.argv:
        I=dict(titles());S=Image.new('RGB',(990,1000))
        for k,(n,i) in enumerate(I.items()):S.paste(i.resize((490,330)),(k%2*500,k//2*333))
        S.save(H+'/../pics/song_titles.png')
    out=small();S=Image.new('RGB',(1546,1500),(90,0,90))
    for k in range(6):S.paste(out[k].resize((768,224),0),(k%2*778,k//2*230))
    S.paste(out[6].resize((900,650),0),(0,695));S.paste(out[7].resize((1546,145),0),(0,1350));S.save(H+'/../pics/song_small.png')
