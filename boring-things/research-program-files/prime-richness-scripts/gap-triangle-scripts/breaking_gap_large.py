import numpy as np
from sympy import primerange
P = list(primerange(2, 1_400_000))
targets = {10, 30, 100, 300, 1000, 3000, 10000, 30000}
NMAX = max(targets)
right = np.array([P[0]], dtype=np.int64)
out = []
def apex(Ledge, x):
    r = x
    for v in Ledge: r = abs(r - v)
    return r
for n in range(2, NMAX + 1):
    if n in targets:
        L = right.tolist(); base = P[n - 2]
        # scan small gaps fully then a coarse scan to find the switch and confirm one switch
        G = np.arange(2, 6 * n + 400, 2)
        r = base + G
        for v in L: r = np.abs(r - v)
        brk = np.nonzero(r != 1)[0]
        first = int(G[brk[0]]) if len(brk) else None
        contiguous = len(brk) > 0 and np.all(r[brk[0]:] != 1)
        out.append((n, P[n - 1], P[n - 1] - base, first, contiguous, int(r[brk[0]]) if len(brk) else None))
        print(out[-1], flush=True)
    # grow right edge to n primes (vectorised running absolute difference)
    new = np.empty(len(right) + 1, dtype=np.int64); new[0] = P[n - 1]
    acc = P[n - 1]
    rl = right.tolist(); nl = [acc]
    for v in rl:
        acc = abs(acc - v); nl.append(acc)
    right = np.array(nl, dtype=np.int64)
