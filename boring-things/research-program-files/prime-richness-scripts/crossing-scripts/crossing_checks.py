"""Checks for crossing-questions.md in the prime-richness folder.
Needs Python 3 and numpy. Prints every number the page quotes."""
import math
from fractions import Fraction as F
import numpy as np

def sieve(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i*i::i] = False
    return s

def is_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

S = sieve(15485863)
P = np.nonzero(S)[0].tolist()

print("== primes that are a sum of two squares (primes below 100) ==")
for p in P[:25]:
    pairs = [(a, int(math.isqrt(p - a*a))) for a in range(1, int(math.isqrt(p)) + 1) if math.isqrt(p - a*a) ** 2 == p - a*a and a <= math.isqrt(p - a*a)]
    print(p, p % 4, pairs)

print("== running totals of the primes that are prime ==")
s = 0; c = 0; first = []; marks = {100, 1000, 10000, 100000, 1000000}; pred = 0.0
for n, p in enumerate(P[:1000000], 1):
    s += p
    if n > 1 and n % 2 == 0: pred += 2 / math.log(s)
    if is_prime(s):
        c += 1
        if len(first) < 8: first.append((n, s))
    if n in marks: print(n, "prime totals", c, "prediction", round(pred, 1), "total", s)
print("first prime totals", first)

print("== primes that are a divisor sum (sources are prime powers) up to 10**12 ==")
L = 10 ** 12
from collections import Counter
src = {}
for p in P:
    if p * p > L: break
    q = p; t = 1 + p
    while t <= L:
        if is_prime(t): src.setdefault(t, []).append((p, q))
        q *= p; t += q
print("prime divisor sums found", len(src), "with two or more sources", [(k, v) for k, v in src.items() if len(v) > 1])
print("prime divisor sums below 1000", sorted(k for k in src if k < 1000))

print("== how many numbers have each count of sources up to 20 million ==")
N = 20000000
sig = np.zeros(N + 1, dtype=np.int64)
for d in range(1, N + 1):
    sig[d::d] += d
v = sig[1:]; v = v[v <= N]
cnt = np.bincount(v, minlength=N + 1)
best = 0
for m in np.nonzero(cnt)[0]:
    if cnt[m] > best:
        best = cnt[m]; print("record", m, "sources", best)
print("share with no source", round((cnt[1:] == 0).sum() / N, 4))
print("sources of 72", (np.nonzero(sig[1:] == 72)[0] + 1).tolist(), "sources of 168", (np.nonzero(sig[1:] == 168)[0] + 1).tolist())

print("== the 6 in the sum of squares and the denominators of the power sums ==")
print(all(n * (n + 1) * (2 * n + 1) % 6 == 0 for n in range(1, 10001)))
B = [F(1)]
for m in range(1, 13):
    B.append(-sum(math.comb(m + 1, k) * B[k] for k in range(m)) / F(m + 1))
for m in (2, 4, 6, 8, 10, 12): print("B", m, B[m])
print("minus one half of B2", -B[2] / 2)

print("== pairs of primes crossing out numbers alone and in order ==")
ps = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
left = F(1); M = 10 ** 6
for i in range(0, len(ps), 2):
    p, q = ps[i], ps[i + 1]
    alone = F(1, p) + F(1, q) - F(1, p * q)
    cnt2 = sum(1 for n in range(1, M + 1) if n % p == 0 or n % q == 0)
    new = left * alone; left -= new
    print(p, q, alone, round(100 * float(alone), 2), "counted", round(100 * cnt2 / M, 2), "new", round(100 * float(new), 2), "left", round(100 * float(left), 2))

print("== share of each prime's multiples already crossed out by smaller primes ==")
left = F(1)
for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]:
    print(p, "already", round(100 * float(1 - left), 2), "new share of all numbers", round(100 * float(left / p), 3))
    left *= (1 - F(1, p))

print("== marks made by the primes up to 1000 on the numbers up to one million ==")
N2 = 10 ** 6
marks2 = np.zeros(N2 + 1, dtype=np.int32)
for p in P:
    if p > 1000: break
    marks2[2 * p::p] += 1
crossed = int((marks2 > 0).sum()); total = int(marks2.sum())
print("marks", total, "numbers crossed", crossed, "share wasted", round(100 * (total - crossed) / total, 1), "average marks", round(total / crossed, 2), "most marks", int(marks2.max()), "first", int(np.nonzero(marks2 == marks2.max())[0][0]))

print("== overlap of two crossers against chance ==")
for a, b in [(2, 3), (5, 7), (3, 97), (89, 97), (4, 6), (6, 10), (9, 15), (4, 9)]:
    both = sum(1 for n in range(1, M + 1) if n % a == 0 and n % b == 0)
    print(a, b, both, round(M / (a * b), 1), "ratio", round(both / (M / (a * b)), 3), "shared factor", math.gcd(a, b))
