# Checks for the page orchard-findings.md in the folder two-and-four.
# Trees (or lamps) at every whole-number point of a flat grid and a viewer standing somewhere in the grid.
import math
from fractions import Fraction as F
import numpy as np
pi = math.pi

print('== Rows seen from a corner: share of the first n trees in row n that are visible')
def phi(n):
    return sum(1 for x in range(1, n + 1) if math.gcd(x, n) == 1)
for n in [2, 3, 5, 6, 7, 11, 12, 30, 210, 2310]:
    print('row', n, ' visible', phi(n), 'of', n, ' share', round(phi(n) / n, 3))
print('tree 12 across and 18 up is blocked by', (12 // math.gcd(12, 18), 18 // math.gcd(12, 18)), ' trees in front of it', math.gcd(12, 18) - 1)

print('== Visible share in two and three and four dimensions from a tree spot (counted up to 200000 with a sieve)')
N = 200000
mu = [1] * (N + 1)
isp = [True] * (N + 1)
for p in range(2, N + 1):
    if isp[p]:
        for k in range(p, N + 1, p):
            if k > p:
                isp[k] = False
            mu[k] *= -1
        for k in range(p * p, N + 1, p * p):
            mu[k] = 0
for dim in (2, 3, 4):
    s = sum(mu[d] * (N // d) ** dim for d in range(1, N + 1))
    print(dim, 'dimensions: share', round(s / N ** dim, 5))
z3 = sum(1 / n ** 3 for n in range(1, 10 ** 6))
print('6/pi^2', round(6 / pi ** 2, 5), ' 1/(1 + 1/8 + 1/27 + ...)', round(1 / z3, 5), ' 90/pi^4', round(90 / pi ** 4, 5))
R = 1000
cnt = sum(1 for x in range(-R, R + 1) for y in range(-R, R + 1) if x * x + y * y <= R * R and math.gcd(x, y) == 1)
print('visible trees inside a circle of radius 1000', cnt, '  6 R^2 / pi =', round(6 * R * R / pi))

print('== Visible share from different standing spots (trees within 400 steps)')
def share(a, b, Rr=400):
    d = math.lcm(a.denominator, b.denominator)
    A, B = int(a * d), int(b * d)
    keys = set()
    trees = 0
    for m in range(-Rr, Rr + 1):
        for n in range(-Rr, Rr + 1):
            u, v = d * m - A, d * n - B
            if u == 0 and v == 0:
                continue
            if u * u + v * v > (d * Rr) ** 2:
                continue
            trees += 1
            g = math.gcd(abs(u), abs(v))
            keys.add((u // g, v // g))
    return len(keys) / trees
def primes_of(d):
    ps = []
    x = d
    p = 2
    while p * p <= x:
        if x % p == 0:
            ps.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        ps.append(x)
    return ps
def rule(d):
    if d == 1:
        return 6 / pi ** 2
    prod = 1.0
    for p in primes_of(d):
        prod *= 1 - 1 / p ** 2
    s = sum(1 / k ** 2 for k in range(1, d) if math.gcd(k, d) == 1)
    return 6 / pi ** 2 * s / prod
for name, a, b in [('on a tree spot', F(0), F(0)), ('middle of a square', F(1, 2), F(1, 2)), ('middle of an edge', F(1, 2), F(0)),
                   ('a third in', F(1, 3), F(1, 3)), ('a quarter in', F(1, 4), F(1, 4)), ('fifths', F(1, 5), F(2, 5)),
                   ('a sixth in', F(1, 6), F(1, 6)), ('sevenths', F(1, 7), F(3, 7)), ('tenths', F(1, 10), F(3, 10)),
                   ('twelfths', F(1, 12), F(5, 12)), ('thirtieths', F(1, 30), F(7, 30)), ('big prime bottoms', F(1, 1009), F(2, 1013))]:
    d = math.lcm(a.denominator, b.denominator)
    print(name, ' measured', round(share(a, b, 300 if d < 1000 else 150), 4), ' rule', round(rule(d), 4) if d < 1000 else 'near 1')

print('== Lamps: total brightness (1 unit = one lamp seen from 1 step away)')
def bright(a, b, Rr, block=False, d=1):
    m = np.arange(-Rr - 1, Rr + 2)
    X, Y = np.meshgrid(m, m, indexing='ij')
    U = X - a
    V = Y - b
    r2 = U * U + V * V
    mask = (r2 <= Rr * Rr) & (r2 > 1e-12)
    if block:
        Ui = np.rint(U * d).astype(np.int64)
        Vi = np.rint(V * d).astype(np.int64)
        g = np.gcd(np.abs(Ui), np.abs(Vi))
        mask = mask & ((g == 1) | (g < d))
    return float(np.sum(1.0 / r2[mask]))
for Rr in [10, 100, 1000, 3000]:
    b0 = bright(0, 0, Rr)
    bc = bright(0.5, 0.5, Rr)
    bb = bright(0, 0, Rr, block=True)
    print('reach', Rr, ' lamp spot', round(b0, 3), '(minus 2 pi ln reach', round(b0 - 2 * pi * math.log(Rr), 4), ')  middle of a square', round(bc, 3), '(minus', round(bc - 2 * pi * math.log(Rr), 4), ')  blocked lamp spot', round(bb, 3), '(minus 12/pi ln reach', round(bb - 12 / pi * math.log(Rr), 4), ')')
print('each doubling adds 2 pi ln 2 =', round(2 * pi * math.log(2), 4), '  blocked doubling adds', round(12 / pi * math.log(2), 4))
for Rr in [1000]:
    print('0.1 steps from a lamp', round(bright(0.1, 0.0, Rr), 3), '  a quarter in on both', round(bright(0.25, 0.25, Rr), 3))

print('== Square grids of lamps with the viewer at the middle')
def total(Nn, block=False):
    if Nn % 2:
        h = (Nn - 1) // 2
        c = np.arange(-h, h + 1)
        X, Y = np.meshgrid(c, c, indexing='ij')
        U = X.astype(float)
        V = Y.astype(float)
        Ui, Vi = X, Y
    else:
        h = Nn // 2
        c = np.arange(-h, h) + 0.5
        X, Y = np.meshgrid(c, c, indexing='ij')
        U, V = X, Y
        Ui = np.rint(2 * X).astype(np.int64)
        Vi = np.rint(2 * Y).astype(np.int64)
    r2 = U * U + V * V
    m = r2 > 1e-12
    if block:
        g = np.gcd(np.abs(Ui), np.abs(Vi))
        m = m & (g == 1)
    return float(np.sum(1.0 / r2[m]))
for Nn in [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 20, 21, 40, 41, 100, 101, 200, 201, 1000, 1001, 2000, 2001]:
    t = total(Nn)
    tb = total(Nn, True)
    print(Nn, 'by', Nn, ' unblocked', round(t, 2), ' blocked', round(tb, 2), ' minus 2 pi ln side', round(t - 2 * pi * math.log(Nn), 4))

print('== 1 + 1/2 + 1/3 + ... as lamps at distances square root of n')
gam = 0.5772156649015329
Nn = 10 ** 6
H = sum(1 / n for n in range(1, Nn + 1))
print('1 + 1/2 + ... + 1/1000000 =', round(H, 4), '  ln(1000000) + 0.5772 =', round(math.log(Nn) + gam, 4))
ang = 0.0
for n in range(1, 17):
    ang += math.atan(1 / math.sqrt(n))
print('square-root spiral: 16 triangles turn', round(math.degrees(ang), 1), 'degrees and reach', round(math.sqrt(17), 4))
Rr = 100
Mm = Rr * Rr
ways = [0] * (Mm + 1)
for a in range(-Rr, Rr + 1):
    for b in range(-Rr, Rr + 1):
        n = a * a + b * b
        if 0 < n <= Mm:
            ways[n] += 1
grid = sum(1 / (a * a + b * b) for a in range(-Rr, Rr + 1) for b in range(-Rr, Rr + 1) if 0 < a * a + b * b <= Mm)
print('grid total with reach 100', round(grid, 4), '  sum of ways(n)/n', round(sum(ways[n] / n for n in range(1, Mm + 1)), 4), '  average ways', round(sum(ways) / Mm, 4), '  pi x (1 + 1/2 + ... + 1/10000)', round(pi * sum(1 / n for n in range(1, Mm + 1)), 4))
print('ways for 1 to 10', [(n, ways[n]) for n in range(1, 11)])
print('constant pi x (2 x 0.5772 + 2 ln 2 + 3 ln pi - 4 ln gamma(1/4)) =', round(pi * (2 * gam + 2 * math.log(2) + 3 * math.log(pi) - 4 * math.log(math.gamma(0.25))), 6), '  gamma(1/4) =', round(math.gamma(0.25), 4))

print('== Visible dots for square grids with the viewer in the middle')
def visible_count(Nn):
    if Nn % 2:
        h = (Nn - 1) // 2
        c = np.arange(-h, h + 1)
    else:
        h = Nn // 2
        c = np.arange(-h, h) * 2 + 1
    X, Y = np.meshgrid(c, c, indexing='ij')
    g = np.gcd(np.abs(X), np.abs(Y))
    m = (X != 0) | (Y != 0)
    return int(np.sum((g == 1) & m)), int(np.sum(m))
for Nn in [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 20, 21, 40, 41, 100, 101, 200, 201, 1000, 1001, 2000, 2001, 4000, 4001]:
    v, t = visible_count(Nn)
    pred = (8 if Nn % 2 == 0 else 6) / pi ** 2 * t
    print(Nn, 'by', Nn, ' visible', v, 'of', t, '  prediction', round(pred), '  miss', v - round(pred), '  miss share', round(100 * (v - pred) / t, 3), 'percent')

print('== Best tree spot to stand on in a square grid (the tree at that spot removed)')
def isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
for Nn in [7, 11, 15, 21, 25, 31, 41, 51, 61]:
    c = np.arange(Nn)
    X, Y = np.meshgrid(c, c, indexing='ij')
    M = np.zeros((Nn, Nn), int)
    for a in range(Nn):
        for b in range(Nn):
            U = X - a
            V = Y - b
            m = (U != 0) | (V != 0)
            M[a, b] = int(np.sum((np.gcd(np.abs(U), np.abs(V)) == 1) & m))
    best = M.max()
    w = list(zip(*np.where(M == best)))
    dist = sorted(set((int(min(t, Nn - 1 - t)), int(max(t, Nn - 1 - t))) for a, b in w for t in (a, b)))
    ok = all((d == 1 or isprime(d)) and isprime(e) for d, e in dist)
    print(Nn, 'by', Nn, ' best', int(best), ' center', int(M[(Nn - 1) // 2, (Nn - 1) // 2]), ' worst', int(M.min()), '  best wall distances', dist, '  all prime or 1 and a prime:', ok)
