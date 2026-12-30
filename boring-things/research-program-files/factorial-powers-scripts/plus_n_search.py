# Searches x! + n = y^2 for small n (negative and positive) and for square n = k^2.
# Run: python3 plus_n_search.py
from math import isqrt
print("Small n from -10 to 36 with x up to 599:")
for n in range(-10, 37):
    sols = []; f = 1
    for x in range(0, 600):
        if x > 0: f *= x
        v = f + n
        if v >= 0:
            r = isqrt(v)
            if r * r == v: sols.append((x, r))
    print(n, sols)
print("Square n = k^2 for k from 1 to 30 with x up to 1499:")
for k in range(1, 31):
    n = k * k; sols = []; f = 1
    for x in range(1, 1500):
        f *= x; v = f + n; r = isqrt(v)
        if r * r == v: sols.append((x, r))
    print(n, sols)
