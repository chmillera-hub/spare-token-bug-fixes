"""Checks for the cube sums page.
Runs in a few minutes with plain Python 3 and prints every number the page quotes."""
import math
from collections import Counter

def icbrt(x):
    r = round(x ** (1 / 3))
    while r ** 3 > x: r -= 1
    while (r + 1) ** 3 <= x: r += 1
    return r

print("== running totals of the first n cubes ==")
s = 0
for n in range(1, 21):
    s += n ** 3
    t = n * (n + 1) // 2
    assert s == t * t
    lo = icbrt(s); hi = lo + 1
    print(n, s, "square of", t, "| cube below", lo, "left", s - lo ** 3, "| cube above", hi, "short", hi ** 3 - s)
# the total from 1 is a cube only for n = 1 (checked here up to 100000)
print("cube totals from 1 up to n=100000:", [n for n in range(1, 100001) if icbrt((n*(n+1)//2)**2) ** 3 == (n*(n+1)//2)**2])

print("== runs of cubes that add to an exact cube (start below 60 and end below 200) ==")
for a in range(1, 60):
    s = 0
    for b in range(a, 200):
        s += b ** 3
        if b > a and icbrt(s) ** 3 == s: print(a, "to", b, "make side", icbrt(s))

print("== two cubes never make a cube: pairs with sides up to 600 ==")
print(any(icbrt(a**3 + b**3) ** 3 == a**3 + b**3 for a in range(1, 601) for b in range(a, 601)))

print("== three cubes that make a cube (sides below 30) ==")
ex = []
for a in range(1, 30):
    for b in range(a, 30):
        for c in range(b, 30):
            s = a**3 + b**3 + c**3; d = icbrt(s)
            if d ** 3 == s: ex.append((a, b, c, d))
print(ex[:10])

print("== the two recipes that miss by exactly one piece (checked for t = 1 to 2000) ==")
print(all((9*t**4)**3 + (9*t**3+1)**3 - (9*t**4+3*t)**3 == 1 for t in range(1, 2001)))
print(all((9*t**3-1)**3 + (9*t**4-3*t)**3 - (9*t**4)**3 == -1 for t in range(1, 2001)))

print("== remainders against the nearest bigger cube (sides 2 to 999 and the cube bigger than both) ==")
C = Counter(); first = {}
for a in range(2, 1000):
    for b in range(a, 1000):
        s = a**3 + b**3; c = icbrt(s)
        for cc in (c, c + 1):
            if cc <= b: continue
            r = s - cc ** 3
            if abs(r) <= 15:
                C[r] += 1; first.setdefault(r, (a, b, cc))
for r in sorted(C, key=lambda x: (abs(x), x)): print("remainder", r, "count", C[r], "first", first[r])
print("cube remainders after dividing by 9:", sorted(set(x ** 3 % 9 for x in range(9))))

print("== near misses of exactly one piece with sides 2 to 2999 ==")
res = []
for a in range(2, 3000):
    for b in range(a, 3000):
        s = a**3 + b**3; c = icbrt(s)
        for cc in (c, c + 1):
            if abs(s - cc**3) == 1: res.append((a, b, cc, s - cc**3))
print(len(res), res)

def bestbox(N):
    best = None
    ds = [d for d in range(1, int(N ** 0.5) + 1) if N % d == 0]
    ds = sorted(set(ds + [N // d for d in ds]))
    for x in ds:
        if x ** 3 > N: break
        M = N // x
        for y in ds:
            if y < x: continue
            if y * y > M: break
            if M % y: continue
            z = M // y
            key = (z / x, 2 * (x*y + y*z + x*z))
            if best is None or key < best[0]: best = (key, (x, y, z))
    return best

print("== ranking of all 435 pairs with different sides from 1 to 30 ==")
R = []
for a in range(1, 31):
    for b in range(a + 1, 31):
        key, box = bestbox(a**3 + b**3); R.append((key, a, b, box))
R.sort()
for i, (key, a, b, box) in enumerate(R, 1):
    print(i, a, b, box, round(key[0], 3))
