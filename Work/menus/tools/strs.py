import sys,re
# list Shift-JIS strings in a binary: strs.py FILE BASE SKIP
def strs(b):
    i=0
    while i<len(b):
        j=b.find(b'\0',i)
        if j<0:j=len(b)
        s=b[i:j]
        if len(s)>=2:
            # try aligned starts
            for k in range(0,len(s)):
                try:t=s[k:].decode('cp932')
                except:continue
                if len(t)>=1 and re.search('[ぁ-んァ-ヶ一-龠％：０-９ー]',t) and not re.search('[\x00-\x09\x0b-\x1f\uff61-\uff9f\ue000-\uf8ff]',t):
                    yield i+k,t
                break
        i=j+1
if __name__=='__main__':
    f,base,skip=sys.argv[1],int(sys.argv[2],16),int(sys.argv[3],16)
    b=open(f,'rb').read()
    for o,t in strs(b):
        if len(t)>1: print('%08x %3d %s'%(base+o-skip,len(t.encode('cp932')),t.replace('\n','\\n')))
