import sys,glob,os,collections
sys.path.insert(0,'handoff/tools')
import arc
img=glob.glob('Dancing*1)/*/*Track 1).bin')[0]
d,b,E=arc.load(img)
c=collections.defaultdict(list)
for e in E:c[e[0].split('.')[-1]].append(e)
for k,v in c.items():print(k,len(v))
print(*[ '%s:%d'%(e[0],e[1]) for e in c['BMP']])
print(*[ e[0] for e in c['TML']])
print(*[ (k,[x[0] for x in v][:200]) for k,v in c.items() if k not in('BMP','TML','VM4','VH','VB','TKD')])
os.makedirs('Work/menus/x/bmp',exist_ok=True);os.makedirs('Work/menus/x/tml',exist_ok=True)
for k in('BMP','TML'):
    for e in c[k]:open('Work/menus/x/%s/%s'%(k.lower(),e[0]),'wb').write(arc.get(d,b,e))
