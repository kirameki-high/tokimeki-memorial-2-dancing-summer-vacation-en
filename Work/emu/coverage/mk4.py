T={'SHK818_a':['80070684 4 11'],'SHK818_b':['80070684 4 12'],'SMY817_a':['80070684 4 11'],'SMY817_b':['80070684 4 12'],
'SAS818_a':['80070684 4 11'],'SAS818_b':['80070684 4 12'],'SAS818_c':['80070684 4 2','80073ebb 1 0','8006fd84 2 818'],
'STEL_a':['80070684 4 7'],'STEL_b':['80070684 4 8 9 10'],'STEL_c':['80070684 4 11 12'],
'SSHOP_a':['80073fb6 1 3','8006fd84 2 825'],'SSHOP_b':['8006fd84 2 817 818 820 823','80073fb5 1 0','80073ec4 1 3']}
g=dict(a='80073fb2',b='80073f1c',c='80073fe4',d='8007407a')
for k,v in g.items(): T['SROOM_'+k]=['80073ec5 1 0','80073f4e 1 0','8006fd84 2 827']+[x+' 1 %d'%(x==v) for x in g.values()]
out=open('todo4','w')
nm={l.split()[0].upper():l.split()[0] for l in open('../scenes.txt') if l.strip()}
for k,v in T.items():
    s,t=k.split('_');open('fl4/%s.txt'%k,'w').write(open('fl2/%s.txt'%s).read().rstrip('\n')+'\n'+'\n'.join(v*5)+'\n')
    print(nm[s],20000,{'a':71,'b':72,'c':73,'d':74}[t],3000,'fl4/%s.txt'%k,file=out)
