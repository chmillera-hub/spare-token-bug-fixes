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

print('== Best tree spot to stand on in a square grid (the tree at that spot removed) for every size from 2 to 61')
def isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
def spot_counts(Nn, cop):
    # visible trees from every tree spot of an Nn by Nn grid built from running totals of the share-no-factor table
    c = cop[:Nn, :Nn]
    C = c.cumsum(0).cumsum(1)
    a = np.arange(Nn)
    aa = a[:, None]; bb = a[None, :]; AA = (Nn - 1 - a)[:, None]; BB = (Nn - 1 - a)[None, :]
    one = lambda Z: (Z >= 1).astype(int)
    return C[aa, bb] + C[AA, bb] + C[aa, BB] + C[AA, BB] - one(bb) - one(BB) - one(aa) - one(AA)
def middle_count(Nn):
    if Nn % 2:
        return None
    u = np.abs(2 * np.arange(Nn) + 1 - Nn)
    return int((np.gcd.outer(u, u) == 1).sum())
big = np.arange(2001)
cop = (np.gcd.outer(big, big) == 1).astype(np.int64)
for Nn in range(2, 62):
    M = spot_counts(Nn, cop)
    best = int(M.max())
    w = list(zip(*np.where(M == best)))
    dist = sorted(set((int(min(t, Nn - 1 - t)), int(max(t, Nn - 1 - t))) for a, b in w for t in (a, b)))
    ok = all((d == 1 or isprime(d)) and isprime(e) for d, e in dist)
    if Nn % 2:
        mid = 'center tree spot ' + str(int(M[Nn // 2, Nn // 2])) + ' of ' + str(Nn * Nn - 1)
    else:
        mid = 'middle between four trees ' + str(middle_count(Nn)) + ' of ' + str(Nn * Nn)
    print(Nn, 'by', Nn, ' best tree spot', best, 'of', Nn * Nn - 1, ' ', mid, ' worst', int(M.min()), ' best spots', len(w), ' wall distances', dist, ' all 1 or prime:', ok)

print('== Shares for large grids: the best tree spot and the center both settle toward 6/pi^2 and the middle of an even grid settles toward 8/pi^2')
print('6/pi^2 =', round(6 / pi ** 2, 5), ' 8/pi^2 =', round(8 / pi ** 2, 5), ' 2/pi^2 =', round(2 / pi ** 2, 5))
for Nn in [21, 41, 61, 101, 201, 401, 801, 1001, 1601, 2001]:
    M = spot_counts(Nn, cop); T = Nn * Nn - 1
    best = int(M.max()); cen = int(M[Nn // 2, Nn // 2])
    print('odd', Nn, ' best share', round(best / T, 5), ' center share', round(cen / T, 5), ' gap in trees', best - cen, ' gap share', round((best - cen) / T, 5))
for Nn in [20, 40, 60, 100, 200, 400, 800, 1000, 1600, 2000]:
    M = spot_counts(Nn, cop); T = Nn * Nn - 1
    best = int(M.max()); mid = middle_count(Nn)
    print('even', Nn, ' best tree spot share', round(best / T, 5), ' middle share', round(mid / (Nn * Nn), 5), ' gap share', round(mid / (Nn * Nn) - best / T, 5))

print('== Later question: where does pi squared hide in the lamp light?')
Lmax = 5120
xs = np.arange(Lmax + 1, dtype=float)
XX, YY = np.meshgrid(xs, xs, indexing='ij')
rr = np.maximum(XX, YY).astype(int)
ww = np.where((XX == 0) | (YY == 0), 2.0, 4.0)
ww[0, 0] = 0
with np.errstate(divide='ignore', invalid='ignore'):
    vv = np.where(rr > 0, ww / (XX * XX + YY * YY), 0.0)
ringsum = np.bincount(rr.ravel(), weights=vv.ravel(), minlength=Lmax + 1)
la_cum = np.cumsum(ringsum)
mob = np.ones(Lmax + 1, dtype=int)
isp2 = np.ones(Lmax + 1, bool); isp2[:2] = False
for q in range(2, Lmax + 1):
    if isp2[q]:
        isp2[2 * q::q] = False
        mob[q::q] *= -1
        mob[q * q::q * q] = 0
def lv_cum(Rr):
    return sum(mob[d] * la_cum[Rr // d] / (d * d) for d in range(1, Rr + 1) if mob[d])
prev = None
for Rr in [10 * 2 ** k for k in range(10)]:
    a_, b_ = la_cum[Rr], lv_cum(Rr)
    line = 'reach %d: all lamps %.4f  lamps in view %.4f  shortfall (pi^2/6 x in view - all) %.4f' % (Rr, a_, b_, pi ** 2 / 6 * b_ - a_)
    if prev:
        ratio = (a_ - prev[0]) / (b_ - prev[1])
        line += '  growth ratio %.4f  x 6 = %.4f' % (ratio, 6 * ratio)
    print(line)
    prev = (a_, b_)
def mid_lights(Nn):
    u = 2 * np.arange(Nn) + 1 - Nn
    U, V = np.meshgrid(u, u)
    g = np.gcd(np.abs(U), np.abs(V))
    r2 = (U ** 2 + V ** 2) / 4.0
    return np.sum(1 / r2), np.sum(1 / r2[g == 1])
prev = None
for Nn in [20, 40, 80, 160, 320, 640, 1280, 2560]:
    a_, b_ = mid_lights(Nn)
    line = 'middle of a square in a %d by %d grid: all lamps %.4f  lamps in view %.4f' % (Nn, Nn, a_, b_)
    if prev:
        line += '  8 x growth ratio = %.4f' % (8 * (a_ - prev[0]) / (b_ - prev[1]))
    print(line)
    prev = (a_, b_)

print('== Later question: which tree spot in a 21 by 21 grid gets the most light?')
Nn = 21
cc = np.arange(Nn)
best_all = None; best_view = None
for a0 in range(Nn):
    for b0 in range(Nn):
        U = cc[:, None] - a0; V = cc[None, :] - b0
        r2 = (U ** 2 + V ** 2).astype(float)
        m = r2 > 0
        lit_all = np.sum(1 / r2[m]); lit_view = np.sum(1 / r2[m & (np.gcd(np.abs(U), np.abs(V)) == 1)])
        if best_all is None or lit_all > best_all[0]: best_all = (lit_all, a0, b0)
        if best_view is None or lit_view > best_view[0]: best_view = (lit_view, a0, b0)
        if (a0, b0) == (10, 10): center = (lit_all, lit_view)
print('brightest with all lamps %.2f at %s   brightest with lamps in view %.2f at %s   center %.2f and %.2f' % (best_all[0], best_all[1:], best_view[0], best_view[1:], center[0], center[1]))

print('== Later question: could gravity equal to pi squared show up in the lamps?')
for f in [0.5, 1 / 3, 0.25, 0.1]:
    s_ = sum(1 / (n + f) ** 2 for n in range(-200000, 200000))
    print('endless row of lamps one step apart  spot a fraction %.4f of the way between two lamps: light %.4f  pi^2 / sin^2(pi x fraction) = %.4f' % (f, s_, pi ** 2 / math.sin(pi * f) ** 2))
for Nn in [10, 100, 1000]:
    print('  halfway spot with lamps within', Nn, 'steps each way:', round(sum(1 / (n + 0.5) ** 2 for n in range(-Nn, Nn)), 6))
print('in view growth ÷ all lamps growth (12/pi) ÷ (2 pi) =', (12 / pi) / (2 * pi), '  6/pi^2 =', 6 / pi ** 2)
print('pendulum taking 1 second per swing turns half a circle per second: (pi per second)^2 x 1 length =', pi ** 2, '  length in meters of today', 9.80665 / pi ** 2)

print('== Later question: how do the lamps match sand patterns on a vibrating drum skin?')
xg = np.linspace(0, 1, 401)
Xg, Yg = np.meshgrid(xg, xg, indexing='ij')
big = np.sin(2 * pi * Xg) * np.sin(4 * pi * Yg)
small = np.sin(pi * ((2 * Xg) % 1)) * np.sin(2 * pi * ((2 * Yg) % 1))
print('pattern 2 across 4 up equals the 1 across 2 up pattern tiled 2 by 2 up to sign flips: largest difference in size', round(float(np.max(np.abs(np.abs(big) - np.abs(small)))), 9))
print('lamps at distance squared 5:', [(m, n) for m in range(1, 8) for n in range(1, 8) if m * m + n * n == 5], '  distance squared 50:', [(m, n) for m in range(1, 8) for n in range(1, 8) if m * m + n * n == 50], '  distance squared 65:', [(m, n) for m in range(1, 9) for n in range(1, 9) if m * m + n * n == 65])
odd = sum(1 / k ** 2 for k in range(1, 400001, 2))
print('string plucked at its middle: odd overtones 1/k^2 add to', round(odd, 6), '  pi^2/8 =', round(pi ** 2 / 8, 6), '  so 8/pi^2 x the sum =', round(8 / pi ** 2 * odd, 6))
