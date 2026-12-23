"""pictures.py: English Back/Exit buttons (S_SYSTEM.BMP) and safety warning (S_CAUTION.BMP). Same size, same palette."""
import sys,os
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
from titlemenu import words
def load(n):
    b=bytearray(open('Work/menus/x/bmp/'+n,'rb').read());im=Image.open('Work/menus/x/bmp/'+n);w,h=im.size;off=int.from_bytes(b[10:14],'little');st=(w+3)//4*4
    p=im.getpalette();pal=[tuple(p[i*3:i*3+3]) for i in range(len(p)//3)]
    return b,im,pal,lambda x,y:off+(h-1-y)*st+x
def near(pal,c,cache={}):
    k=(id(pal),tuple(int(v) for v in c))
    if k not in cache: cache[k]=min(range(1,len(pal)),key=lambda i:sum((a-b)**2 for a,b in zip(pal[i],k[1])))
    return cache[k]
def buttons():
    b,im,pal,at=load('S_SYSTEM.BMP');px=im.load()
    for x0,y0,t in((2,57,'Back'),(66,57,'Exit'),(2,81,'Back'),(66,81,'Exit')):
        bg=px[x0+5,y0+10];m=words(t,11,1.35)
        for y in range(y0+3,y0+19):
            for x in range(x0+5,x0+55): b[at(x,y)]=bg
        ox=x0+30-m.width//2;oy=y0+3
        for j in range(m.height):
            for i in range(m.width):
                a=m.getpixel((i,j))/255
                if a>.1 and j<17: b[at(ox+i,oy+j)]=near(pal,[pal[bg][k]+(248-pal[bg][k])*min(1,a*1.2) for k in range(3)])
    return bytes(b)
TEXT=['Play in a well-lit room, sitting as','far from the TV screen as you can.','If you use a dance mat controller,','please use it correctly and safely.','Please also take care not to','disturb your neighbors.']
def caution():
    b,im,pal,at=load('S_CAUTION.BMP');rgb=im.convert('RGB');W,H_=im.size
    # lettering = nearly white pixels below the CAUTION heading; grow the mask over its soft edge, then fill it in from around it
    m=Image.new('L',(W,H_),0);p=rgb.load();q=m.load()
    for y in range(48,212):
        for x in range(W):
            if min(p[x,y])>=110: q[x,y]=255
    m=m.filter(ImageFilter.MaxFilter(7))
    # the same drawing without words is in CDROM1/YAM_D/TITLE.TPM: stretch it to match and use it under the old lettering
    sys.path.append('handoff/tools')
    from gfx import items,unlz,tim
    t=open('Work/x1/CDROM1/YAM_D/TITLE.TPM','rb').read();k=tim(unlz(t,items(t)[2])[0])[0].resize((410,253),Image.BICUBIC)
    k=Image.merge('RGB',[c.point(lambda v,g=g:min(255,int(v*g))) for c,g in zip(k.split(),(1.516,1.454,1.179))])
    clean=Image.new('RGB',(W,H_));clean.paste(k,(51,-3));fill=Image.composite(clean,rgb,m.filter(ImageFilter.GaussianBlur(1)))
    out=fill.copy();lh=25;y=54
    for t in TEXT:
        w=words(t,12,1.5);M=Image.new('L',(W,H_),0);M.paste(w,(256-w.width//2,y))
        sh=M.filter(ImageFilter.MaxFilter(3));out.paste((8,8,24),(0,0),sh);out.paste((240,244,248),(0,0),M.point(lambda v:min(255,int(v*1.25))));y+=lh
        print(t,w.width)
    o=out.load();r=rgb.load()
    for yy in range(H_):
        for x in range(W):
            if o[x,yy]!=r[x,yy]: b[at(x,yy)]=near(pal,o[x,yy])
    return bytes(b)
if __name__=='__main__':
    for n,f in(('S_SYSTEM.BMP',buttons),('S_CAUTION.BMP',caution)): open('Work/menus/out/'+n,'wb').write(f())
