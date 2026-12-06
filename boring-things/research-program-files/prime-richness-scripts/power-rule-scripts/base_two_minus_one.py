import gmpy2, time
from sympy import isprime
hits = [n for n in range(2, 4001) if gmpy2.is_prime(n * 2**(n-1) - 1)]
print("all n<=4000 with n*2^(n-1)-1 prime:", hits)
print("which hits are prime n:", [n for n in hits if isprime(n)])
print("which hits have form 2^m+1:", [n for n in hits if (n-1) & (n-2) == 0])
print("n of form 2^m+1 up to 4000 and result:", [(n, n in hits) for n in [2**m+1 for m in range(0, 12)]])
# small-factor sieve comparison: fraction of n*2^(n-1)-1 with no factor below 1000
from sympy import primerange
sp = list(primerange(3, 1000))
def clean(n):
    return all(pow(2, n-1, q) * n % q != 1 for q in sp)
fer = [2**m+1 for m in range(1, 12)]
print("form 2^m+1 survives small factors:", [(n, clean(n)) for n in fer])
import random
others = [n for n in range(3, 4000, 2)]
print("odd n overall share surviving factors below 1000:", round(sum(clean(n) for n in others)/len(others), 3))
