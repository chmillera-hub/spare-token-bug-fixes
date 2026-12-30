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
    f=factorial(x);best=None
    for k in range(2,f.bit_length()+2):
        r=iroot(f,k)+1
        v=r**k
        if best is None or v<best[0] or (v==best[0] and k>best[2]): best=(v,r,k)
    v,r,k=best
    # list all representations of v
    reps=[(iroot(v,j),j) for j in range(2,v.bit_length()+1) if iroot(v,j)**j==v]
    print(x,v-f,r,k,reps)
