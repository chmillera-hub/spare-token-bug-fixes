import gmpy2, time
from sympy import primerange
n = 65537
t = time.time()
for q in primerange(3, 3_000_000):
    if pow(2, n-1, q) * n % q == 1:
        print("small factor found:", q, "after", round(time.time()-t,1), "s"); break
else:
    print("no factor below 3 million", round(time.time()-t,1), "s")
    N = gmpy2.mpz(n) * gmpy2.mpz(2)**(n-1) - 1
    print("digits:", len(str(N)))
    t = time.time()
    # one strong probable-prime test base 3 first
    print("base-3 probable prime test:", gmpy2.is_strong_prp(N, 3), round(time.time()-t,1), "s")
