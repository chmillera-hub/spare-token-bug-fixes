"""For the triangle of repeated absolute gaps built from the first n primes:
replace the last prime by (previous prime + g) and find the smallest even g that makes the
bottom number something other than 1. Odd g is also checked (it always breaks, see below)."""
import numpy as np
from sympy import primerange
P = list(primerange(2, 200000))
NMAX = 1500
G = np.arange(1, 601)                 # candidate gaps 1..600
right = [P[0]]                        # right edge of the triangle of the first m primes
rows = []
for n in range(2, NMAX + 1):
    L = right                         # right edge of the triangle of the first n-1 primes
    x = P[n - 2] + G                  # candidate last numbers
    r = x.copy()
    for k in range(len(L)):
        r = np.abs(r - L[k])
    apex = r                          # bottom number for every candidate gap
    actual = P[n - 1] - P[n - 2]
    even = G % 2 == 0
    br = G[even & (apex != 1)]
    odd_ok = np.all(apex[~even] != 1)
    rows.append((n, P[n - 1], actual, int(br[0]) if len(br) else None, int(apex[G == br[0]][0]) if len(br) else None,
                 int(apex[G == actual][0]), odd_ok, ''.join('x' if a != 1 else '.' for a in apex[even][:40])))
    # grow the right edge to n primes
    new = [P[n - 1]]
    for k in range(len(right)):
        new.append(abs(new[-1] - right[k]))
    right = new
print("n  last_prime  actual_gap  smallest_breaking_even_gap  bottom_at_that_gap  bottom_at_actual_gap  odd_gaps_all_break  map_of_even_gaps_2_to_80")
for t in rows[:30]: print(*t)
print("...")
import collections
c = collections.Counter(t[3] for t in rows)
print("how often each smallest breaking gap appears (n from 2 to", NMAX, "):", sorted(c.items(), key=lambda kv: (kv[0] is None, kv[0]))[:20])
print("any actual gap that breaks:", any(t[5] != 1 for t in rows))
print("all odd gaps break:", all(t[6] for t in rows))
tight = [t for t in rows if t[3] is not None and t[3] - t[2] <= 2]
print("cases where the breaking gap is at most 2 above the actual gap:", len(tight), tight[:8])
smaller = [t for t in rows if t[3] is not None and t[3] < t[2]]
print("cases where a smaller gap than the actual one would break:", len(smaller), [(t[0], t[1], t[2], t[3]) for t in smaller[:10]])
big = sorted(rows, key=lambda t: -(t[3] or 0))[:5]
print("largest smallest-breaking gaps:", [(t[0], t[1], t[2], t[3]) for t in big])
