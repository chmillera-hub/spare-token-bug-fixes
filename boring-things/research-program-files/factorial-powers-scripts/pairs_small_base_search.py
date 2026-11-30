import gmpy2,sys,time
from gmpy2 import mpz
from math import factorial
L=int(sys.argv[1])
def smallest_base(R):
    if R==1: return (1,2)
    if not gmpy2.is_power(R): return None
    for q in range(R.bit_length(),1,-1):
        r,ex=gmpy2.iroot(R,q)
        if ex: return (int(r),q)
for x in range(0,26):
    N=mpz(factorial(x));best=None;t=time.time()
    a=1
    while a<=L:
        if best and a>best[0]: break
        p=2
        while True:
            P=mpz(a)**p
            if P>=N: break
            sb=smallest_base(N-P)
            if sb:
                b,q=sb
                c=(max(a,b),min(a,b),a,p,b,q)
                if best is None or c[:2]<best[:2]: best=c
            if a==1: break
            p+=1
        a+=1
    if best:
        _,_,a,p,b,q=best
        t1,t2=sorted([(a,p),(b,q)])
        print(f"{x}! = {t1[0]}^{t1[1]} + {t2[0]}^{t2[1]}  (check {t1[0]**t1[1]+t2[0]**t2[1]==factorial(x)})  {time.time()-t:.1f}s",flush=True)
    else:
        print(f"{x}! none with smaller base up to {L}  {time.time()-t:.1f}s",flush=True)
