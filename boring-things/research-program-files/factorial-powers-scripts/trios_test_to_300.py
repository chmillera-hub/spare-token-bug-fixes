from math import factorial,isqrt
import gmpy2,sys
sys.setrecursionlimit(10000)
def two_sq_prime(p):
    for g in range(2,5000):
        if pow(g,(p-1)//2,p)==p-1: break
    t=pow(g,(p-1)//4,p);a,b=p,t;L=isqrt(p)
    while b>L: a,b=b,a%b
    return (b,isqrt(p-b*b))
def two_sq(R):
    if R%4==1 and gmpy2.is_prime(R): return two_sq_prime(R)
    if R%4==2 and (R//2)%4==1 and gmpy2.is_prime(R//2):
        u,v=two_sq_prime(R//2); return (abs(u-v),u+v)
forb=[];tries={}
for x in range(4,301):
    N=factorial(x);M=N;k=0
    while M%4==0:M//=4;k+=1
    e=3 if M%8==7 else 2
    if e==3:
        forb.append(x);M=N;j=0
        while M%64==0:M//=64;j+=1
    c=int(gmpy2.iroot(M//3,e)[0]);n=0
    while True:
        r=two_sq(M-c**e);n+=1
        if r and r[0]>=1 and r[0]!=r[1]: break
        c-=1
    A,B=r
    if e==2: s=2**k;ok=(A*s)**2+(B*s)**2+(c*s)**2==N
    else: ok=(A*8**j)**2+(B*8**j)**2+(c*4**j)**3==N
    assert ok
    tries[x]=n
print('all 4..300 done; cube needed for',len(forb),forb[:40])
print('max tries',max(tries.values()))
