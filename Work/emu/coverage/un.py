import io,contextlib,sys
with contextlib.redirect_stdout(io.StringIO()): 
    import ana
R=ana.R
for s in sys.argv[1:]:
    print('=====',s)
    for l in open(R+'translations/script_en.tsv',encoding='utf8').read().split('\n')[1:]:
        if not l: continue
        f,o,k,e,j=l.split('\t')
        if f[:-4]!=s: continue
        t=e if k=='line' else (e[1:] if ord(e[0])>127 else e[2:])
        t=t.replace('主役','Tanaka')
        print(o,k,'  ' if t in ana.allseen else '##',e[:60])
