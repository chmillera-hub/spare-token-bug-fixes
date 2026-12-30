"""Adding up zeta values: zeta(2) + zeta(3) + ... and the leftovers zeta(n) - 1.

Run: python3 value_sums.py
"""
import mpmath as mp

mp.mp.dps = 30
running = 0
for n in range(2, 12):
    running += mp.zeta(n) - 1
    print("n =", n, " zeta(n) =", mp.nstr(mp.zeta(n), 12), " running total of leftovers =", mp.nstr(running, 12))
print("all leftovers:", mp.nstr(mp.nsum(lambda n: mp.zeta(n) - 1, [2, mp.inf]), 20))
print("even leftovers:", mp.nstr(mp.nsum(lambda n: mp.zeta(2 * n) - 1, [1, mp.inf]), 20))
print("odd leftovers:", mp.nstr(mp.nsum(lambda n: mp.zeta(2 * n + 1) - 1, [1, mp.inf]), 20))
print("alternating signs:", mp.nstr(mp.nsum(lambda n: (-1) ** n * (mp.zeta(n) - 1), [2, mp.inf]), 20))
print("each leftover divided by n:", mp.nstr(mp.nsum(lambda n: (mp.zeta(n) - 1) / n, [2, mp.inf]), 20),
      " compare 1 - 0.5772...:", mp.nstr(1 - mp.euler, 20))
for N in (10, 100, 1000):
    print("zeta(2) through zeta(", N, ") added plainly:", mp.nstr(mp.fsum(mp.zeta(n) for n in range(2, N + 1)), 10))
# the column check: the column for k adds to 1/(k-1) - 1/k
for k in (2, 3, 4, 5):
    col = mp.nsum(lambda n: mp.mpf(k) ** (-n), [2, mp.inf])
    print("column for", k, "adds to", mp.nstr(col, 15), " 1/(k-1) - 1/k =", mp.nstr(mp.mpf(1) / (k - 1) - mp.mpf(1) / k, 15))
