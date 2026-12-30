from math import factorial
def iroot(n,k):
    lo,hi=0,1
    while hi**k<=n: hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if m**k<=n: lo=m
        else: hi=m
    return lo
for x in range(0,26):
    f=factorial(x);up=None;dn=None
    for k in range(2,f.bit_length()+2):
        r=iroot(f,k)
        lo=r**k
        if r>=1 and (dn is None or lo>dn[0] or (lo==dn[0] and k>dn[2])): dn=(lo,r,k)
        hi=(r+1)**k
        if lo==f: hi=f
        if up is None or hi<up[0] or (hi==up[0] and k>up[2]): up=(hi,r+1 if hi!=f else r,k)
    print(x,'up',up[0]-f,up[1],up[2],'| down',dn[0]-f,dn[1],dn[2])
