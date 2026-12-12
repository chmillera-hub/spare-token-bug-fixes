import json,numpy as np
d=json.load(open('all.json'))
keep=[r for r in d if not r[5] and r[3] in ('turn','growth','tower','poly','primes','lone','space') and 'after 200000' not in r[0] and 0.01<=abs(r[1])<=200 and r[1]!=int(r[1])]
names=[r[0] for r in keep]; v=np.array([r[1] for r in keep])
u,idx=np.unique(np.round(v,12),return_index=True); v=v[idx]; names=[names[i] for i in idx]; n=len(v); print(n)
targets=np.concatenate([v,np.arange(1,101,dtype=float)]); tn=names+[str(i) for i in range(1,101)]
o=np.argsort(targets); ts=targets[o]
res=[]
for c in range(n):
    for opn,M in (('×÷',v[:,None]*v[None,:]/v[c]),('+−',v[:,None]+v[None,:]-v[c])):
        f=M.ravel(); ok=np.isfinite(f)&(np.abs(f)>0.01)
        p=np.searchsorted(ts,f).clip(1,len(ts)-1)
        for q in (p-1,p):
            t=ts[q]; rel=np.abs(f/t-1)
            a,b=np.divmod(np.arange(f.size),n)
            tv=t
            bad=(rel<1e-11)|(np.abs(tv-v[a])<1e-9)|(np.abs(tv-v[b])<1e-9)|(np.abs(tv-v[c])<1e-9)|(a==c)|(b==c)|~ok|(a>b)
            rel=np.where(bad,np.inf,rel)
            k=np.argmin(rel)
            if np.isfinite(rel[k]): res.append((rel[k],names[a[k]],opn,names[b[k]],names[c],f[k],tn[o[q[k]]],t[k]))
res.sort(key=lambda x:x[0])
for r in res[:12]:
    op1,op2=r[2][0],r[2][1]
    print(f"{r[0]*100:.3g}% | {r[1]} {op1} {r[3]} {op2} {r[4]} = {r[5]:.13g} vs {r[6]} = {r[7]:.13g}")
