"""Find the first row of the absolute gap triangle where every entry after the leading 1 is a 0 or a 2.
Once a row looks like that every later row keeps the leading 1."""
import numpy as np
from sympy import primerange
P = np.array(list(primerange(2, 3_000_000)), dtype=np.int64)
for N in (1000, 10000, 50000, 200000):
    row = P[:N].copy()
    for k in range(1, N):
        row = np.abs(np.diff(row))
        if np.all((row[1:] == 0) | (row[1:] == 2)):
            print("first", N, "primes: settles at row", k)
            break
