"""build_menus.py SRC_DIR OUT_DIR: copy a finished test build and add the English menus on top. SRC_DIR is only read."""
import sys,os,glob,subprocess,struct
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'../../..');sys.path[:0]=[H,R+'/handoff/tools',R+'/Work/tools']
import exetext,ddrtext,nameentry,stamp
from build import put,Disc,fix
src,dst=sys.argv[1:3];os.makedirs(dst,exist_ok=True);assert os.path.abspath(src)!=os.path.abspath(dst)
for f in glob.glob(src+'/DSV[12]*'): subprocess.check_call(['cp','-c','-f',f,dst])
subprocess.check_call(['chmod','-R','u+w',dst])
name=os.path.basename(dst);open(dst+'/'+name+'.m3u','w').write('DSV1.cue\nDSV2.cue\n')
new={n:open(R+'/Work/menus/out/'+n,'rb').read() for n in os.listdir(R+'/Work/menus/out') if n.endswith(('.BMP','.TML'))}
new['S_START00.TML']=stamp.stamp(new['S_START00.TML']);print('title screen shows',stamp.version())
for k in '12':
    p='%s/DSV%s-T1.bin'%(dst,k);d=Disc(p);fs={q:(l,s) for q,l,s,_ in d.walk()};log=[]
    exe=next(q for q in fs if q.startswith('SLPM'));l,s=fs[exe];e,ok=exetext.patch(d.read(l,s));assert ok;e=nameentry.patch(e)
    ddr=next(q for q in fs if q.endswith('TOKIDDR.BIN'));tl=next(q for q in fs if q.endswith('YAM_D/TITLE.TPM'))
    F={exe:e,ddr:ddrtext.patch(d.read(*fs[ddr])),tl:open(R+'/Work/menus/out/TITLE.TPM','rb').read()}
    C=R+'/Work/menus/out/cd2/';F.update({q:open(C+q[7:],'rb').read() for q in fs if q.startswith('CDROM2/') and os.path.isfile(C+q[7:])});assert all(len(v)==fs[q][1] for q,v in F.items())
    base,_=fs['DATA.ARC'];n=struct.unpack('<I',d.read(base,4))[0];t=d.read(base,4+n*24);W={}
    for i in range(n):
        q=t[4+i*24:28+i*24];nm=q[:16].split(b'\0')[0].decode('ascii','replace');z,o=struct.unpack('<II',q[16:])
        if nm in new: assert len(new[nm])==z and o%2048==0;W[nm]=base+o//2048
    assert W.keys()==new.keys()
    with open(p,'r+b') as f:
        for q,v in F.items(): put(d,f,fs[q][0],v,log)
        for nm,a in W.items(): put(d,f,a,new[nm],log)
        for q in fs:                       # ending movies: video sectors only, sound sectors must already match
            m=R+'/Work/menus/out/mov/'+q.split('/')[-1]
            if q.endswith('.STR') and os.path.isfile(m):
                v=open(m,'rb').read();assert len(v)//2352==-(-fs[q][1]//2048)
                for i in range(len(v)//2352):
                    a=fs[q][0]+i;old=d.raw(a);w=v[i*2352:i*2352+2352]
                    if old[24:2072]==w[24:2072]: continue
                    assert old[16:24]==w[16:24] and not old[18]&0x24;w=bytearray(old[:24]+w[24:2072]+old[2072:])   # keep this disc's own sector address
                    f.seek(a*2352);f.write(fix(w));log.append(a)
                print('  movie',q)
    g=Disc(p);assert all(g.read(*fs[q])==v for q,v in F.items()) and all(g.read(a,len(new[nm]))==new[nm] for nm,a in W.items()) and all(fix(g.raw(x))==g.raw(x) for x in log)
    a,b=open('%s/DSV%s-T1.bin'%(src,k),'rb'),open(p,'rb');bad=[];i=0
    while x:=a.read(2352*4096):
        y=b.read(2352*4096)
        if x!=y: bad+=[i+j for j in range(len(x)//2352) if x[j*2352:j*2352+2352]!=y[j*2352:j*2352+2352]]
        i+=4096
    assert sorted(set(log))==bad;print('disc',k,'ok,',len(bad),'sectors changed, nothing else touched')
