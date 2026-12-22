# Which two pieces does one straight cut leave?
# Run with: python3 cut_pieces.py   (needs numpy)
# A "random" cut here means a random direction and then a random sideways position so that every line
# that touches the shape is equally likely. The exact chances come from the crossing-lines rule:
# the share of lines that cross two sides AB and CD is (AC + BD - BC - AD) divided by the distance around the shape.
import numpy as np, math
rng = np.random.default_rng(20261222)

def polygon(n):                       # regular polygon with every side equal to 1
    r = 0.5 / math.sin(math.pi / n)
    a = 2 * math.pi * np.arange(n) / n + math.pi / 2
    return np.stack([r * np.cos(a), r * np.sin(a)], 1)

def exact(n):                         # chance of (m+2 sides) with (n-m+2 sides) for each gap m between the two crossed sides
    d = [math.sin(math.pi * k / n) / math.sin(math.pi / n) for k in range(n + 1)]
    out = {}
    for m in range(1, n // 2 + 1):
        pairs = n if 2 * m != n else n // 2
        out[(m + 2, n - m + 2)] = pairs * (2 * d[m] - d[m - 1] - d[m + 1]) / n
    return out

def simulate(n, lines=2_000_000):
    P = polygon(n); R = np.max(np.hypot(P[:, 0], P[:, 1]))
    th = rng.uniform(0, math.pi, lines); c = rng.uniform(-R, R, lines)
    s = np.outer(np.cos(th), P[:, 0]) + np.outer(np.sin(th), P[:, 1]) - c[:, None]
    up = s > 0; k = up.sum(1); hit = (k > 0) & (k < n)
    s, up, k = s[hit], up[hit], k[hit]
    small = np.minimum(k, n - k) + 2; big = n + 4 - small
    counts = {(int(a), int(n + 4 - a)): float(np.mean(small == a)) for a in np.unique(small)}
    # area of the piece on the positive side
    area = np.zeros(len(k)); X = P[:, 0]; Y = P[:, 1]
    th = th[hit]; c = c[hit]
    # fan of the clipped polygon through the foot of the line keeps the sum simple: add signed triangle areas
    fx, fy = c * np.cos(th), c * np.sin(th)
    for i in range(n):
        j = (i + 1) % n; a, b = s[:, i], s[:, j]
        t = np.where((a > 0) != (b > 0), a / np.where(a == b, 1, a - b), 0)
        cx, cy = X[i] + t * (X[j] - X[i]), Y[i] + t * (Y[j] - Y[i])
        x0 = np.where(a > 0, X[i], cx); y0 = np.where(a > 0, Y[i], cy)
        x1 = np.where(b > 0, X[j], cx); y1 = np.where(b > 0, Y[j], cy)
        keep = (a > 0) | (b > 0)
        area += np.where(keep, 0.5 * ((x0 - fx) * (y1 - fy) - (x1 - fx) * (y0 - fy)), 0)
    total = 0.5 * abs(np.dot(X, np.roll(Y, -1)) - np.dot(Y, np.roll(X, -1)))
    share = np.minimum(area, total - area) / total
    return counts, share.mean(), np.mean(share > 0.4), len(k)

print("One random straight cut across a regular polygon")
for n in range(3, 13):
    e = exact(n); c, mean, near, used = simulate(n)
    print(f"\n{n} sides (total sides of the two pieces is always {n + 4})  lines used {used}")
    for key in e: print(f"   pieces with {key[0]} and {key[1]} sides: exact {100 * e[key]:.3f}%   simulated {100 * c.get(key, 0):.3f}%")
    print(f"   sum of exact chances {sum(e.values()):.12f}   smaller piece holds {100 * mean:.2f}% of the area on average   nearly even split (smaller piece above 40%) {100 * near:.2f}%")

h = rng.uniform(0, 1, 4_000_000)      # circle with radius 1 and a cut at distance h from the center
seg = (np.arccos(h) - h * np.sqrt(1 - h * h)) / math.pi
print(f"\nCircle: smaller piece holds {100 * seg.mean():.2f}% of the area on average   nearly even split {100 * np.mean(seg > 0.4):.2f}%")

print("\nThe same question with a different way of picking a random cut (two random spots on the edge of the square)")
a = rng.uniform(0, 4, 4_000_000); b = rng.uniform(0, 4, 4_000_000); sa, sb = a.astype(int), b.astype(int); ok = sa != sb
opp = np.abs(sa - sb)[ok] == 2
print(f"   triangle with a 5 sided piece {100 * (1 - opp.mean()):.2f}%   two 4 sided pieces {100 * opp.mean():.2f}%")
print("\nsquare: 2 - sqrt2 =", 2 - math.sqrt(2), "  pentagon: 2 - golden =", 2 - (1 + 5 ** .5) / 2, " golden - 1 =", (5 ** .5 - 1) / 2, "  hexagon: 2 - sqrt3 =", 2 - 3 ** .5, " 2 sqrt3 - 3 =", 2 * 3 ** .5 - 3)
