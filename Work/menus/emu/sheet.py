"""sheet.py OUT.png COLS IN.png..."""
import sys
from PIL import Image
I=[Image.open(f).convert('RGB') for f in sys.argv[3:]];c=int(sys.argv[2]);w=max(i.width for i in I);h=max(i.height for i in I)
o=Image.new('RGB',(w*c+4*c,(h+4)*-(-len(I)//c)),(255,0,255))
for k,i in enumerate(I):o.paste(i,(k%c*(w+4),k//c*(h+4)))
o.save(sys.argv[1])
