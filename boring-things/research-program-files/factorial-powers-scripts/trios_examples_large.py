from math import factorial,isqrt
import gmpy2
def two_sq_prime(p):
    for g in range(2,500):
        if pow(g,(p-1)//2,p)==p-1: break
    t=pow(g,(p-1)//4,p)
    a,b=p,t;L=isqrt(p)
    while b>L: a,b=b,a%b
    c=isqrt(p-b*b); assert b*b+c*c==p
    return (b,c)
def two_sq(R):
    if R%4==1 and gmpy2.is_prime(R): return two_sq_prime(R)
    if R%4==2 and gmpy2.is_prime(R//2) and (R//2)%4==1:
        u,v=two_sq_prime(R//2); return (abs(u-v),u+v)
    return None
for x in [21,22,23,24,25]:
    N=factorial(x)
    e=3 if x in (24,25) else 2
    blk=4 if e==2 else 64
    M=N;j=0
    while M%blk==0: M//=blk;j+=1
    c=int(gmpy2.iroot(M//3,e)[0])
    while True:
        R=M-c**e
        r=two_sq(R)
        if r:
            a,b=sorted(r)
            if a>=1 and a!=b: break
        c-=1
    if e==2: sa=sb=sc=2**j
    else: sa=sb=8**j; sc=4**j
    A,B,C=a*sa,b*sb,c*sc
    assert A*A+B*B+C**e==N and A>=2
    print(x,f'{A}^2 + {B}^2 + {C}^{e}',flush=True)
