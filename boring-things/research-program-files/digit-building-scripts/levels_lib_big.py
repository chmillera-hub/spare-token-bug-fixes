from math import gcd
import sys,time
B=10**9
def norm(n,d):
    if d<0:n,d=-n,-d
    g=gcd(n,d); return (n//g,d//g)
def iroot(n,k):
    if n<0: return None
    r=round(n**(1.0/k)) if n<10**300 else None
    if r is None: return None
    for c in (r-1,r,r+1):
        if c>=0 and c**k==n: return c
    return None
def power(a,b):
    an,ad=a; bn,bd=b
    if bd>3: return None
    if an==0:
        return (0,1) if bn>0 else None
    if abs(bn)>64: return None
    # base^(bn/bd)
    if bd>1:
        if an<0: return None
        rn=iroot(an,bd); rd=iroot(ad,bd)
        if rn is None or rd is None: return None
        an,ad=rn,rd
    e=abs(bn)
    if e*max(abs(an).bit_length(),ad.bit_length())>200: return None
    n,d=an**e,ad**e
    if bn<0:
        if n==0: return None
        n,d=d,n
    return norm(n,d)
def combine(x,y):
    an,ad=x;bn,bd=y
    out=[(norm(an*bd+bn*ad,ad*bd),'+'),(norm(an*bd-bn*ad,ad*bd),'-'),(norm(an*bn,ad*bd),'*')]
    if bn!=0: out.append((norm(an*bd,ad*bn),'/'))
    p=power(x,y)
    if p: out.append((p,'^'))
    return out
