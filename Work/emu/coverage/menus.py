import sys
L=[l.decode('cp932','replace') for l in open(sys.argv[1],'rb').read().split(b'\n')]
i=0;prev=''
while i<len(L):
    l=L[i]
    if l.startswith('[in ') or l[:2]=='8/' : print(l)
    if l=='[menu]':
        j=i+1;o=[]
        while j<len(L) and not L[j].startswith('[pick'): o.append(L[j]);j+=1
        k=int(L[j][6:-1]) if j<len(L) else 0
        if not any('Continue the game' in x for x in o): print('   M',prev[:50],'|',' / '.join(('**' if a==k else '')+x[:32] for a,x in enumerate(o)))
        i=j
    elif l.strip(): prev=l
    i+=1
