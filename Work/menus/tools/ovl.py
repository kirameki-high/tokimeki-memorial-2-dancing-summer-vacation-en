# Japanese strings in overlays that the script dump did not list
import sys,glob,os,csv
sys.path.insert(0,os.path.dirname(__file__))
from strs import strs
rows=[l.rstrip('\n').split('\t') for l in open('handoff/script_jp.tsv',encoding='utf-8')]
print(rows[0],rows[1])
txt={}
for r in rows[1:]: txt.setdefault(os.path.basename(r[0]).split('.')[0],set()).add(int(r[3],0) if r[3][:2]=='0x' else int(r[3],16))
from collections import defaultdict
seen=defaultdict(list)
for f in sorted(glob.glob('Work/x1/BIN*/*.BIN')):
    n=os.path.basename(f)[:-4]; b=open(f,'rb').read(); T=txt.get(n,set())
    for o,t in strs(b):
        if o in T or o+0x80098000 in T: continue
        if len(t)<3 or sum(ord(c)>0x3000 for c in t)<len(t)*.7: continue
        seen[t].append((n,hex(o)))
for t,v in sorted(seen.items(),key=lambda x:x[1]): print(len(v),v[0],t.replace('\n','\\n'))
