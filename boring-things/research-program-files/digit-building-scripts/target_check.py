import sys,itertools
sys.path.insert(0,'.')
import levels_lib_big as Lb
from levels_lib_big import combine,norm
from math import factorial
B=int(float(sys.argv[1])); targets=[int(a) for a in sys.argv[2:]]
FMAX=max(n for n in range(0,40) if factorial(n)<=B)
def atoms(k): return {(int(''.join(t)),1) for t in itertools.product('123456789',repeat=k)}
S={}
for k in range(1,5):
    cur=set(atoms(k))
    for i in range(1,k):
        for x in S[i]:
            for y in S[k-i]:
                for v,op in combine(x,y):
                    if abs(v[0])<=B and v[1]<=B: cur.add(v)
    st=[v for v in cur if v[1]==1 and 0<=v[0]<=FMAX]
    while st:
        v=st.pop();f=(factorial(v[0]),1)
        if f not in cur:
            cur.add(f)
            if f[0]<=FMAX: st.append(f)
    S[k]=cur;print(k,len(cur),flush=True)
def iroot(n,k):
    r=round(n**(1/k))
    for c in (r-1,r,r+1):
        if c>=0 and c**k==n: return c
for t in targets:
    T=(t,1);hit=None
    for i in range(1,5):
        X=S[i];Y=S[5-i]
        for x in X:
            n,d=x
            cands=[norm(t*d-n,d),norm(n-t*d,d),norm(t*d+n,d)]
            if n!=0: cands+= [norm(t*d,n),norm(n,d*t),norm(t*n,d)]
            if any(c in Y for c in cands): hit=(x,i);break
        if hit: break
        # powers x^y=t with y whole: x = t^(1/y)
        for y in Y:
            if y[1]==1 and 1<=y[0]<=60:
                r=iroot(t,y[0])
                if r is not None and (r,1) in X: hit=('pow',r,y);break
        if hit: break
    print(t,'reachable' if hit else 'not reachable',hit)
