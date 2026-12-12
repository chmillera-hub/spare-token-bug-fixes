import json,numpy as np
d=json.load(open('all.json'))
keep=[r for r in d if not r[5] and r[3] in ('turn','growth','tower','poly','primes','lone','gold','stat','space') and 'after 200000' not in r[0] and abs(r[1])>=0.01 and abs(r[1])<=200 and r[1]!=int(r[1]) and abs(r[1])>1e-6 and abs(r[1])<1e7 and not r[0].startswith('Gap') and not r[0].startswith('Miss')]
names=[r[0] for r in keep]; v=np.array([r[1] for r in keep])
# dedupe values
u,idx=np.unique(np.round(v,12),return_index=True); v=v[idx]; names=[names[i] for i in idx]
n=len(v); print('base values',n)
A=v[:,None];B=v[None,:]
ops={'×':A*B,'÷':A/B,'+':A+B,'−':A-B}
with np.errstate(all='ignore'):
    ops['^']=np.where(A>0,A**B,np.nan)
targets=np.concatenate([v,np.arange(1,101,dtype=float)])
tn=names+[str(i) for i in range(1,101)]
order=np.argsort(targets); ts=targets[order]
best=[]
for op,M in ops.items():
    flat=M.ravel(); ii=np.arange(flat.size)
    ok=np.isfinite(flat)&(np.abs(flat)>1e-3)&(np.abs(flat)<1e5)
    flat=flat[ok]; ii=ii[ok]
    pos=np.searchsorted(ts,flat).clip(1,len(ts)-1)
    for cand in (pos-1,pos):
        t=ts[cand]; rel=np.abs(flat/t-1)
        oa,ob=divmod(ii,n)
        good=(rel>1e-11)&(np.abs(t-v[oa])>1e-9)&(np.abs(t-v[ob])>1e-9)  # skip exact identities
        sel=np.argsort(np.where(good,rel,np.inf))[:40]
        for s in sel:
            a,b=divmod(ii[s],n)
            if not good[s]: continue
            best.append((rel[s],f"{names[a]} {op} {names[b]}",flat[s],tn[order[cand[s]]],t[s]))
best.sort(key=lambda x:x[0])
seen=set();out=[]
for r in best:
    k=(r[1],r[3])
    if k in seen: continue
    seen.add(k); out.append(r)
for r in out[:30]: print(f"{r[0]*100:.3g}% | {r[1]} = {r[2]:.12g} vs {r[3]} = {r[4]:.12g}")
