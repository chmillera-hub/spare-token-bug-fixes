# Value sets for every group of distinct digits from 1 to 9.
# Rules: + - x / ^ (whole exponents and the exponents 1/2 and 1/3) and parentheses,
# gluing the group's own digits into longer numbers in any order, and factorials.
import numpy as np, itertools, math, sys, pickle, time
B=10**9
FACT=[math.factorial(n) for n in range(13)]  # 12! is the largest factorial under 10^9
def reduce(n,d):
    s=np.where(d<0,-1,1); n=n*s; d=d*s
    g=np.gcd(n,d); g[g==0]=1
    return n//g, d//g
def uniq(n,d):
    ok=(d!=0)&(np.abs(n)<=B)&(d<=B)
    n=n[ok];d=d[ok]
    n,d=reduce(n,d)
    a=np.stack([n,d],1)
    a=np.unique(a,axis=0)
    return a[:,0].copy(),a[:,1].copy()
def factorial_close(n,d):
    for _ in range(3):
        m=(d==1)&(n>=0)&(n<=12)
        if not m.any(): break
        f=np.array([FACT[v] for v in n[m]],dtype=np.int64)
        n2=np.concatenate([n,f]);d2=np.concatenate([d,np.ones_like(f)])
        n,d=uniq(n2,d2)
    return n,d
def pair_values(X,Y):
    (xn,xd),(yn,yd)=X,Y
    if len(xn)>len(yn): (xn,xd),(yn,yd)=(yn,yd),(xn,xd); swap=True
    else: swap=False
    outn=[];outd=[]
    for a,b in zip(xn.tolist(),xd.tolist()):
        a=np.int64(a);b=np.int64(b)
        outn+= [a*yd+yn*b, a*yd-yn*b, yn*b-a*yd, a*yn, a*yd, yn*b]
        outd+= [b*yd, b*yd, b*yd, b*yd, b*yn, yd*a]
    n=np.concatenate(outn);d=np.concatenate(outd)
    return n,d
def ipow(n,d,e):
    # (n/d)^e for whole e, returned only when the result stays within B
    if e==0: return None
    absn=np.abs(n).astype(np.float64);fd=d.astype(np.float64)
    big=np.maximum(absn,fd)
    ok=(np.log2(np.maximum(big,1))*abs(e)<=29.8)
    n=n[ok];d=d[ok]
    if len(n)==0: return None
    pn=n**abs(e); pd=d**abs(e)
    if e<0: pn,pd=pd,pn
    return pn,pd
def roots(n,d,q):
    m=(n>0)
    n=n[m];d=d[m]
    rn=np.round(n.astype(np.float64)**(1.0/q)).astype(np.int64)
    rd=np.round(d.astype(np.float64)**(1.0/q)).astype(np.int64)
    ok=(rn**q==n)&(rd**q==d)
    return rn[ok],rd[ok]
def power_values(X,Y):
    outn=[];outd=[]
    yn,yd=Y
    whole=sorted(set(v for v,w in zip(yn.tolist(),yd.tolist()) if w==1 and -30<=v<=30 and v!=0))
    for e in whole:
        r=ipow(X[0],X[1],e)
        if r: outn.append(r[0]);outd.append(r[1])
    for q in (2,3):
        has=np.any((yn==1)&(yd==q))
        if has:
            r=roots(X[0],X[1],q)
            outn.append(r[0]);outd.append(r[1])
        # (n/d)^(p/q) for p=-1
        if np.any((yn==-1)&(yd==q)):
            r=roots(X[0],X[1],q)
            outn.append(r[1]);outd.append(r[0])
    if not outn: return np.zeros(0,np.int64),np.ones(0,np.int64)
    return np.concatenate(outn),np.concatenate(outd)
def glued(digs):
    vals=set()
    for p in itertools.permutations(digs):
        vals.add(int(''.join(map(str,p))))
    return vals
def build(maxsize):
    R={}
    masks=sorted(range(1,512),key=lambda m:bin(m).count('1'))
    for m in masks:
        k=bin(m).count('1')
        if k>maxsize: continue
        digs=[i+1 for i in range(9) if m>>i&1]
        g=sorted(v for v in glued(digs) if v<=B)
        ns=[np.array(g,np.int64)];ds=[np.ones(len(g),np.int64)]
        sub=(m-1)&m
        while sub:
            other=m^sub
            if sub<other:
                X=R[sub];Y=R[other]
                n,d=pair_values(X,Y);ns.append(n);ds.append(d)
                n,d=power_values(X,Y);ns.append(n);ds.append(d)
                n,d=power_values(Y,X);ns.append(n);ds.append(d)
            sub=(sub-1)&m
        n,d=uniq(np.concatenate(ns),np.concatenate(ds))
        R[m]=factorial_close(n,d)
    return R
if __name__=='__main__':
    t=time.time()
    R=build(int(sys.argv[1]))
    for k in range(1,int(sys.argv[1])+1):
        sizes=[len(R[m][0]) for m in R if bin(m).count('1')==k]
        print(k,len(sizes),'max',max(sizes),'total',sum(sizes),round(time.time()-t,1),flush=True)
    pickle.dump(R,open(f'R{sys.argv[1]}.pkl','wb'))
