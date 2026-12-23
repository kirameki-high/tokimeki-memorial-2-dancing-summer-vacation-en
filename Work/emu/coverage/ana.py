import glob,collections,sys,os
import os;R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
by=collections.defaultdict(set);ch=set()
for l in open(R+'translations/script_en.tsv',encoding='utf8').read().split('\n')[1:]:
    if l:
        f,o,k,e,j=l.split('\t')
        if k!='line': e=e[1:] if ord(e[0])>127 else e[2:]
        by[f[:-4]].add(e.replace('主役','Tanaka'))
en=set().union(*by.values());low={k:k for k in by}
seen=collections.defaultdict(set);odd=collections.Counter();wh={};allseen=set()
for f in sorted(glob.glob('r/*/*.txt')+glob.glob('../emu/r/*/*.txt')):
    s=f.split('/')[-2].upper()
    for l in open(f,'rb').read().split(b'\n'):
        t=l.decode('cp932','replace').replace('主役','Tanaka')
        if not t or t[0]=='[': continue
        c=[t,t[1:],t[2:]];h=[x for x in c if x in en]
        if h: seen[s].add(h[0]);allseen.add(h[0])
        elif not f.startswith('..'): odd[t]+=1;wh.setdefault(t,f)
print('distinct',len(en),'seen',len(allseen),'%.1f%%'%(100*len(allseen)/len(en)))
if __name__=='__main__':
    for k,v in sorted(by.items(),key=lambda k:-len(k[1]-allseen)): print(k,len(v),'unseen',len(v-allseen),end='; ')
    print()
    for t,c in odd.most_common(40): print(c,wh[t],repr(t))
