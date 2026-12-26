#!/usr/bin/env python3
"""Does a page say the same thing twice?
Usage: python3 within.py PAGE.md [PAGE.md ...]   (or a folder)
Shows the two paragraphs on each page that share the most uncommon words. It doesn't know what
they mean so somebody has got to read the two of them side by side and ask what the second one adds."""
import collections, glob, math, os, re, sys
STOP=set("that this with from have there their they them what when where which would could should because about then than your youre into only just been were will some somebody something nobody anybody everybody people person thing things like said says went goes going gotten doesnt dont didnt isnt wasnt cant couldnt wouldnt hasnt havent hadnt its hes shes ive ill theyre theyd youd hed shed whos thats theres very every much many more most other another even ever never still over under after before back down upon off out".split())
def ws(t): return [w[:6] for w in re.findall(r'[a-z]{4,}',t.lower().replace("'",'')) if w not in STOP]
def paras(f):
    t=open(f,encoding='utf-8').read().split('## Where the facts')[0]
    t=re.sub(r'\]\([^)]*\)','',t)
    return [p for p in t.split('\n\n') if len(p.split())>45 and not p.startswith(('- ','#','*This','**Emo'))]
files=[]
for a in sys.argv[1:]: files+=sorted(glob.glob(os.path.join(a,'**','*.md'),recursive=True)) if os.path.isdir(a) else [a]
out=[]
for f in files:
    P=[p for p in paras(f)]
    C=[collections.Counter(ws(p)) for p in P]
    if len(P)<4: continue
    df=collections.Counter(w for c in C for w in c); N=len(C)
    v=[{w:(1+math.log(n))*math.log(1+N/df[w]) for w,n in c.items()} for c in C]
    nm=[math.sqrt(sum(x*x for x in d.values())) or 1 for d in v]
    b=(0,0,0)
    for i in range(N):
        for j in range(i+1,N):
            s=sum(v[i][w]*v[j].get(w,0) for w in v[i])/(nm[i]*nm[j])
            if s>b[0]: b=(s,i,j)
    out.append((b[0],f,P[b[1]][:110],P[b[2]][:110]))
for s,f,a,b in sorted(out,reverse=True)[:int(os.environ.get('TOP','12'))]: print(f'{s:.2f} {os.path.basename(f)}\n     1: {a}\n     2: {b}')
v=sorted(x[0] for x in out)
if len(v)>20: print('pages',len(v),'median',round(v[len(v)//2],2),'highest',round(v[-1],2))
