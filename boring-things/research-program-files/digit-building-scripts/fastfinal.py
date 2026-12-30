# Final step in numpy: combine two value sets and collect whole numbers in [1, M].
import numpy as np
from math import isqrt
def arrays(S):
    items=list(S)
    n=np.array([v[0] for v in items],dtype=np.int64); d=np.array([v[1] for v in items],dtype=np.int64)
    return n,d
def collect(found,num,den,M):
    ok=(den!=0)
    num=num[ok];den=den[ok]
    sgn=np.sign(den);num=num*sgn;den=den*sgn
    m=(num>0)&(num%den==0)
    q=num[m]//den[m]
    q=q[q<=M]
    found[q]=True
def pair(found,small,bigS,M):
    bn,bd=arrays(bigS)
    for (an,ad) in small:
        an=np.int64(an);ad=np.int64(ad)
        collect(found,an*bd+bn*ad,ad*bd,M)
        collect(found,an*bd-bn*ad,ad*bd,M)
        collect(found,bn*ad-an*bd,ad*bd,M)
        collect(found,an*bn,ad*bd,M)
        collect(found,an*bd,ad*bn,M)
        collect(found,bn*ad,bd*an,M)
def powers(found,X,Y,M):
    # x^y with y a small whole number (positive or negative) and the result a whole number
    ys=[v[0] for v in Y if v[1]==1 and -40<=v[0]<=40 and v[0]!=0]
    for (n,d) in X:
        for e in ys:
            if e>0:
                if d==1 and n!=0 and abs(n)>=2 and e*abs(n).bit_length()>64: continue
                if d==1:
                    r=n**e
                    if 1<=r<=M: found[r]=True
            else:
                if abs(n)==1 and d<=M and (d**(-e))<=M:
                    r=(d**(-e))*(n**(-e))
                    if 1<=r<=M: found[r]=True
    # roots: x^(1/q) with q=2 or 3
    if any(v==(1,2) for v in Y) or any(v==(1,3) for v in Y):
        for q in (2,3):
            if (1,q) in Y:
                for (n,d) in X:
                    if d==1 and n>0:
                        r=round(n**(1/q))
                        for c in (r-1,r,r+1):
                            if c>=1 and c**q==n and c<=M: found[c]=True
