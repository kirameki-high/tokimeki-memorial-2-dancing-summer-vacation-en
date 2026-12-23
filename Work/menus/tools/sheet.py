import sys
from PIL import Image,ImageDraw
out,W,sc=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);x=y=r=0;P=[]
for f in sys.argv[4:]:
    im=Image.open(f).convert('RGB');im=im.resize((int(im.width*sc),int(im.height*sc)))
    if x+im.width>W:x=0;y+=r+14;r=0
    P.append((im,x,y,f.split('/')[-1]));x+=im.width+4;r=max(r,im.height)
S=Image.new('RGB',(W,y+r+14),(90,0,90));d=ImageDraw.Draw(S)
for im,x,y,n in P:S.paste(im,(x,y));d.text((x,y+im.height),n,fill='white')
S.save(out)
