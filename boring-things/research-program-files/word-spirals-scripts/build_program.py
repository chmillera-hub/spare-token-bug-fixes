import json,os
t=open('program_template.html').read()
w=' '.join(open('word-list.txt').read().split())
best={1:{},4:{}}; summary=[]
for S in [15,21,31,41]:
    for m in [1,4]:
        p=f'records/letters_{S}_{m}.txt'
        if os.path.exists(p):
            g,meta=open(p).read().split('\n')[:2]; best[m][S]=g; summary.append((S,m,meta))
        else:
            best[m][S]=''.join(chr(65+n%26) for n in range(S*S))
cbest={1:{},4:{}}
for S in [15,21,31,41]:
    for m in [1,4]:
        p=f'records/numbers_{S}_{m}.txt'
        if os.path.exists(p) and open(p).read().strip():
            g,meta=open(p).read().split('\n')[:2]; cbest[m][S]=g; summary.append(('code',S,m,meta))
        else:
            cbest[m][S]=''.join(str(n%10) for n in range(S*S))
out=t.replace('__WORDS__',w).replace('__BEST__',json.dumps({str(k):{str(s):v for s,v in d.items()} for k,d in best.items()})).replace('__CBEST__',json.dumps({str(k):{str(s):v for s,v in d.items()} for k,d in cbest.items()}))
open('program.html','w').write(out)
for s in summary: print(s)
