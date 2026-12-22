# Checks of four glued shapes whose pieces must be cut in one exact way. Run with: python3 glue_recipes.py   (needs numpy and shapely)
import math, numpy as np
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from shapely.affinity import translate, rotate
r3 = math.sqrt(3); T = np.array([[0, 0], [1, 0], [.5, r3 / 2]]); tri = Polygon(T)
def width(S, a): c = np.array(S.exterior.coords); p = c @ [math.cos(a), math.sin(a)]; return p.max() - p.min()
def sector(c, r, a0, a1, m=4000): t = np.linspace(a0, a1, m); return Polygon([tuple(c)] + [(c[0] + r * math.cos(x), c[1] + r * math.sin(x)) for x in t])

print("1) triangle + 3 squares + one circle cut into 3 equal wedges")
parts = [tri]
for i in range(3):
    a, b = T[i], T[(i + 1) % 3]; d = b - a; out = np.array([d[1], -d[0]]); parts.append(Polygon([a, b, b + out, a + out]))
    prev = T[i - 1]; e = a - prev; o1 = np.array([e[1], -e[0]]); s = math.atan2(o1[1], o1[0]); parts.append(sector(a, 1, s, s + 2 * math.pi / 3))
U = unary_union([p.buffer(1e-9) for p in parts]); near = tri.buffer(1, quad_segs=4000)
print(f"   overlap between pieces {sum(p.area for p in parts) - U.area:.2e}   difference from 'every spot within 1 step of the triangle' {U.symmetric_difference(near).area:.2e}")
print(f"   area {U.area:.5f}  formula triangle + 3 + pi = {tri.area + 3 + math.pi:.5f}   rope {U.exterior.length:.5f}  formula 3 + 2 pi = {3 + 2 * math.pi:.5f}   half rope {U.exterior.length / 2:.5f} = 1.5 + pi")

print("2) triangle + 3 thin slices, each cut from a circle whose radius equals the triangle side at a 60 degree opening")
R = tri
for i in range(3):
    a = T[i]; b = T[(i + 1) % 3]; s = math.atan2(b[1] - a[1], b[0] - a[0]); R = R.union(sector(a, 1, s, s + math.pi / 3))
w = [width(R, x) for x in np.linspace(0, math.pi, 3601)]; wt = [width(tri, x) for x in np.linspace(0, math.pi, 3601)]
print(f"   width in every direction between {min(w):.6f} and {max(w):.6f}   plain triangle between {min(wt):.4f} and {max(wt):.4f}   rope {R.exterior.length:.5f} (circle of width 1 has {math.pi:.5f})   area {R.area:.5f} (circle {math.pi / 4:.5f})")

print("3) triangle slid over its upside-down copy")
H = unary_union([translate(rotate(tri, 180, origin=(0, 0)), *p) for p in [(x, y) for x in np.linspace(0, 1, 121) for y in np.linspace(0, r3 / 2, 105) if tri.buffer(1e-9).contains(Point(x, y))]]).convex_hull
print(f"   corners {len(H.simplify(1e-3).exterior.coords) - 1}   rope {H.length:.4f} = 6 sides of 1   area {H.area / tri.area:.4f} triangles   half rope 3 = 1.5 + 1.5")

print("4) a ball bouncing inside a circle, a square and a square with a half circle glued on each end")
# two balls start 0.000000001 apart. Count bounces until they are more than 0.1 apart.
def step(shape, p, v):
    best = np.full(len(p), np.inf); nrm = np.zeros_like(p)
    def take(t, n, ok):
        good = ok & (t > 1e-10) & (t < best); best[good] = t[good]; nrm[good] = n[good]
    def wall(axis, val, sgn, ok_fn=None):
        with np.errstate(all='ignore'): t = (val - p[:, axis]) / v[:, axis]
        q = p + t[:, None] * v; n = np.zeros_like(p); n[:, axis] = sgn; take(t, n, np.isfinite(t) & (ok_fn(q) if ok_fn else True))
    def arc(cx, ok_fn=None):
        d = p - [cx, 0]; b = (d * v).sum(1); c = (d * d).sum(1) - .25; disc = np.maximum(b * b - c, 0); t = -b + np.sqrt(disc); q = p + t[:, None] * v; take(t, (q - [cx, 0]) * 2, ok_fn(q) if ok_fn else np.full(len(p), True))
    if shape == 'circle': arc(0)
    if shape == 'square':
        for ax in (0, 1):
            for s in (-.5, .5): wall(ax, s, 1)
    if shape == 'square with two half circles':
        for s in (-.5, .5): wall(1, s, 1, lambda q: np.abs(q[:, 0]) <= .5)
        arc(.5, lambda q: q[:, 0] >= .5); arc(-.5, lambda q: q[:, 0] <= -.5)
    p = p + best[:, None] * v; v = v - 2 * (v * nrm).sum(1)[:, None] * nrm; return p, v / np.linalg.norm(v, axis=1)[:, None]
g = np.random.default_rng(3); m = 2000; p0 = g.uniform(-.3, .3, (m, 2)); a = g.uniform(0, 2 * math.pi, m); v0 = np.stack([np.cos(a), np.sin(a)], 1)
for shape in ('circle', 'square', 'square with two half circles'):
    p, v, q, u = p0.copy(), v0.copy(), p0 + [1e-9, 0], v0.copy(); first = np.full(m, 10 ** 9)
    for k in range(1, 1001):
        p, v = step(shape, p, v); q, u = step(shape, q, u)
        far = np.linalg.norm(p - q, axis=1) > .1; first[far & (first == 10 ** 9)] = k
    print(f"   {shape}: pairs more than 0.1 apart within 1000 bounces {100 * np.mean(first < 10 ** 9):.1f}%   middle pair split after {int(np.median(first)) if np.median(first) < 10 ** 9 else 'never'} bounces")

print("5) bulge count: rim that bulges outward minus rim that bulges inward")
print("   whole circle of width 1:", round(math.pi, 4), "  square: 0   cutting along any arc adds the same length to both counts so the difference stays put")
