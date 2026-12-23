import sys,glob,subprocess,os
sys.path.insert(0,'handoff/tools')
from iso import Disc
o='Work/menus/x/mov';os.makedirs(o,exist_ok=True)
for k in(1,2):
    d=Disc(glob.glob('Dancing*%d)/*/*Track 1).bin'%k)[0])
    for p,l,s,xa in d.walk():
        if p.endswith('.STR'):
            q='%s/d%d_%s'%(o,k,p)
            if not os.path.exists(q):
                d.f.seek(l*2352);open(q,'wb').write(d.f.read(s//2048*2352))
            print(k,p,l,s)
