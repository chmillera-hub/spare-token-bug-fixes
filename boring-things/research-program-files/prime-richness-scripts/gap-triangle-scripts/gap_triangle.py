"""Repeated differences of the primes (a subtracting version of Pascal's triangle).
absolute version: each row is the absolute difference of neighbors in the row above
signed version: each row is the plain difference (right minus left)
"""
import numpy as np
from sympy import primerange, prime
from math import comb

P = list(primerange(2, 7_000_000))
print("primes used:", len(P), "largest:", P[-1])

# small triangles to show
def tri(seq, absolute=True):
    rows = [list(seq)]
    while len(rows[-1]) > 1:
        r = rows[-1]; d = [b - a for a, b in zip(r, r[1:])]
        rows.append([abs(x) for x in d] if absolute else d)
    return rows
for k in (3, 4, 5, 8):
    print(f"first {k} primes absolute:", [r for r in tri(P[:k])])
for k in (3, 4, 5, 8):
    print(f"first {k} primes signed:", [r for r in tri(P[:k], False)])

# apex (final single number) for the first n primes
print("absolute apex for n = 2..40:", [tri(P[:n])[-1][0] for n in range(2, 41)])
print("signed apex for n = 2..25:", [tri(P[:n], False)[-1][0] for n in range(2, 26)])
# signed apex equals the alternating Pascal sum
n = 12
alt = sum((-1) ** (n - 1 - j) * comb(n - 1, j) * P[j] for j in range(n))
print("signed apex check with Pascal weights for n=12:", tri(P[:n], False)[-1][0], alt)
print("size of signed apex for n = 10 20 40 80:", [len(str(abs(tri(P[:n], False)[-1][0]))) for n in (10, 20, 40, 80)], "digits")

# absolute version on many primes: leading entry and how far the 0s and 2s reach
N = 200_000
row = np.array(P[:N], dtype=np.int64)
lead_ok = True; first_bad = None
maxrow = []
frontier = []
for k in range(1, N):
    row = np.abs(np.diff(row))
    if row[0] != 1 and lead_ok:
        lead_ok = False; first_bad = k
    if k in (1, 2, 3, 4, 5, 10, 20, 50, 100, 200, 500, 1000, 5000, 20000, 100000):
        rest = row[1:]
        not02 = np.nonzero((rest != 0) & (rest != 2))[0]
        frontier.append((k, int(row[0]), int(rest.max()) if len(rest) else 0, int(not02[0]) + 1 if len(not02) else None, len(row)))
print("leading entry equals 1 for every row from the first", N, "primes:", lead_ok, first_bad)
print("row  leading  biggest_other  first_spot_not_0_or_2  row_length")
for f in frontier: print(*f)

# parity check: every non-leading entry is even
row = np.array(P[:2000], dtype=np.int64); ok = True
for k in range(1, 1999):
    row = np.abs(np.diff(row))
    if row[0] % 2 != 1 or (len(row) > 1 and np.any(row[1:] % 2)): ok = False; break
print("leading entries odd and all other entries even for 2000 primes:", ok)
