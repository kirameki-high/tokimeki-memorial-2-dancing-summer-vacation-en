import sys,re,collections
sys.path[:0]=['handoff/tools','Work/tools']
from build import Disc
d=Disc('Work/menus/DSV menus6/DSV1-T1.bin');fs={q:(l,s) for q,l,s,_ in d.walk()}
pat=re.compile(rb'(?:[\x81-\x9f\xe0-\xea][\x40-\x7e\x80-\xfc]|[\x20-\x7e]){2,}')
tot=collections.OrderedDict()
for q,(l,s) in fs.items():
    if s>4000000 or not (q.startswith('SLPM') or q.endswith('.BIN')): continue
    b=d.read(l,s)
    for m in pat.finditer(b):
        if m.end()<len(b) and b[m.end()]!=0: continue
        try:t=m.group().decode('cp932')
        except Exception: continue
        n=len(re.findall('[ぁ-んァ-ヶ一-龠ー]',t))
        if n>=2 and n>=len(t)*0.4 and re.search('[ぁ-んァ-ヶ]|[一-龠]{2}',t): tot.setdefault(t,[]).append((q.split('/')[-1],hex(m.start())))
for t,w in tot.items(): print(len(w),w[0],repr(t))
