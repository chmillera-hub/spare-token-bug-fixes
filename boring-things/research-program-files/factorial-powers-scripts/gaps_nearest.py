import itertools
bad=[1,2,3,5,6,7,10,11,14,15,18,19,22,23,26,30,46,54,55,86,87,102,103,111,118,119,147,151,167,335,1391,1455,1607,1679,1775,1991,25887,26375]
L=30000
form={}
b=2
while b*b<=L:
    v=b*b;p=2
    while v<=L:
        if v not in form: form[v]=(b,p)
        v*=b;p+=1
    b+=1
P=sorted(form)
def reps(M):
    out=[]
    for r in (1,2,3):
        for combo in itertools.combinations(P,r):
            if sum(combo)==M: out.append(combo)
            # crude pruning
    return out
import bisect
def best_rep(M):
    best=None
    Ps=[p for p in P if p<=M]
    S=set(Ps)
    cands=[]
    if M in S: cands.append((M,))
    for a in Ps:
        if M-a in S and a<M-a: cands.append((a,M-a))
    for i,a in enumerate(Ps):
        for c in Ps[i+1:]:
            d=M-a-c
            if d>c and d in S: cands.append((a,c,d))
    if not cands: return None
    key=lambda t:(len(t),max(form[x][0] for x in t),sum(form[x][0] for x in t))
    return min(cands,key=key)
def fmt(t):
    sup=str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')
    return ' + '.join(f"{form[x][0]}{str(form[x][1]).translate(sup)}" for x in t)
for N in bad:
    for d in range(1,100):
        res=[]
        for s in (+1,-1):
            M=N-s*d  # N = M + s*d
            if M>=4:
                r=best_rep(M)
                if r: res.append((s,d,M,r))
        if res: break
    for s,d,M,r in res:
        print(f"{N} = {fmt(r)} {'+' if s>0 else '−'} {d}")
