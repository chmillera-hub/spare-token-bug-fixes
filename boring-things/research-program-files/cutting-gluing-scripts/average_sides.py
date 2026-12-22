# What random straight cuts do to the average piece, on flat shapes and inside a cube. Run with: python3 average_sides.py   (needs numpy)
import numpy as np, math, itertools, random
from collections import Counter
rng = np.random.default_rng(22)
import unique_codes as uc
from count_layouts import crossing
def random_cuts(shape, k):            # every line touching the shape equally likely
    C = np.array(uc.CORNERS[shape]); c0 = C.mean(0); R = max(np.hypot(*(C - c0).T)); n = len(C); out = []
    while len(out) < k:
        th, d = rng.uniform(0, math.pi), rng.uniform(-R, R); s = (C - c0) @ [math.cos(th), math.sin(th)] - d
        e = [i + s[i] / (s[i] - s[(i + 1) % n]) for i in range(n) if (s[i] > 0) != (s[(i + 1) % n] > 0)]
        if len(e) == 2: out.append(tuple(e))
    return out
print("Flat shapes: average number of sides per piece (real drawings)")
for shape in ('triangle', 'square'):
    row = []
    for k in (1, 2, 3, 4, 8, 16, 30):
        tot = pcs = 0
        for _ in range(40):
            cuts = random_cuts(shape, k); P = uc.pieces(shape, cuts)
            x = sum(crossing(a, b) for a, b in itertools.combinations(cuts, 2))
            if len(P) != 1 + k + x: continue                 # a sliver was lost to rounding
            tot += sum(map(uc.sides, P)); pcs += len(P)
        row.append(f"{k} cuts {tot / pcs:.4f}")
    print("  ", shape, "|", " | ".join(row))
print("\nMost common codes from random cuts (no cut lands exactly on a corner)")
for k, N in ((3, 40000), (4, 40000)):
    c = Counter(); skipped = 0
    for _ in range(N):
        cuts = random_cuts('triangle', k); P = uc.pieces('triangle', cuts); x = sum(crossing(a, b) for a, b in itertools.combinations(cuts, 2))
        if len(P) != 1 + k + x or sum(map(uc.sides, P)) != 3 + 4 * k + 4 * x: skipped += 1; continue      # a sliver was lost to rounding
        c[''.join(map(str, sorted(map(uc.sides, P))))] += 1
    N -= skipped; print(f"   triangle {k} cuts: {skipped} of {N + skipped} drawings skipped for slivers | {len(c)} codes ever appeared | " + ' | '.join(f"{a} {100 * b / N:.1f}%" for a, b in c.most_common(6)))
def faces_and_pieces(P):              # P random planes through a unit cube: count from meeting lines and points instead of cutting solids
    pl = []
    while len(pl) < P:
        u = rng.normal(size=3); u /= np.linalg.norm(u); d = rng.uniform(-.87, .87)
        s = np.array(list(itertools.product((-.5, .5), repeat=3))) @ u - d
        if s.min() < 0 < s.max(): pl.append((u, d, s))
    V = list(itertools.product((0, 1), repeat=3)); edges = [(a, b) for a in range(8) for b in range(a) if sum(x != y for x, y in zip(V[a], V[b])) == 1]
    F = sum(sum((s[a] > 0) != (s[b] > 0) for a, b in edges) for _, _, s in pl)     # sides of each flat slice
    L = T = 0
    for (u, d, _), (v, e, _) in itertools.combinations(pl, 2):
        w = np.cross(u, v); p = np.linalg.solve(np.array([u, v, w]), [d, e, 0]); lo, hi = -9, 9
        for i in range(3):
            a, b = sorted(((-.5 - p[i]) / w[i], (.5 - p[i]) / w[i])); lo, hi = max(lo, a), min(hi, b)
        L += lo < hi
    for (u, d, _), (v, e, _), (w, f, _) in itertools.combinations(pl, 3): T += np.max(np.abs(np.linalg.solve(np.array([u, v, w]), [d, e, f]))) < .5
    return 6 + F + 2 * P + 6 * L + 6 * T, 1 + P + L + T
print("\nCube cut by random flat planes: average number of faces per piece")
for P, N in ((1, 20000), (2, 8000), (4, 2000), (8, 300), (20, 25)):
    r = np.array([faces_and_pieces(P) for _ in range(N)]); print(f"   {P} planes: pieces {r[:, 1].mean():.1f}   faces per piece {r[:, 0].sum() / r[:, 1].sum():.3f}")
