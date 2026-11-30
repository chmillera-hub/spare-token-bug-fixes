from math import factorial,isqrt
from sympy import factorint
from sympy.solvers.diophantine.diophantine import sum_of_squares
import gmpy2
def two_sq(R):
    f=factorint(R)
    if any(p%4==3 and e%2 for p,e in f.items()): return None
    best=None
    for t in sum_of_squares(R,2,zeros=False):
        a,b=t
        if a>=2 and a!=b:
            if best is None or b<best[1]: best=(a,b)
    return best
def icbrt(n):
    r,_=gmpy2.iroot(n,3); return int(r)
for x in [5,7,8,10,11,12,13,14,15,16,17,18,20,22,23,24,25]:
    N=factorial(x);found=None
    for e in (2,3):
        top=isqrt(N) if e==2 else icbrt(N)
        # try c near top/ (balanced) : start where c^e ~ N/3 upward? use from top down
        start = isqrt(N//3) if e==2 else icbrt(N)
        cs = range(start, max(start-3000,1), -1)
        for c in cs:
            if c<2: break
            R=N-c**e
            if R<8: continue
            r=two_sq(R)
            if r and c**e not in (r[0]**2,r[1]**2):
                found=(c,e,r[0],r[1]);break
        if found: break
    c,e,a,b=found
    assert c**e+a*a+b*b==N
    print(x, f'{a}^2 + {b}^2 + {c}^{e}',flush=True)
