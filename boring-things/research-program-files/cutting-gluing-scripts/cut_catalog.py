# Every outcome of one or two straight cuts through a triangle and a square and a circle, sorted by the number of sides of each piece.
# Run with: python3 cut_catalog.py   Writes cut_catalog.json with one drawn example of each outcome.
# Why two loose spots per side are enough: each cut touches a side at most once so two cuts leave at most two marks on a side,
# and the side counts of the pieces depend only on the order of the marks and corners around the outline.
import itertools, json, math
from collections import defaultdict
EPS = 1e-9
def regular(n):
    if n == 3: return [(0, 0), (1, 0), (.5, math.sqrt(3) / 2)]
    return [(0, 0), (1, 0), (1, 1), (0, 1)]
def clip(P, A, B, sign):
    f = lambda p: sign * ((B[0] - A[0]) * (p[1] - A[1]) - (B[1] - A[1]) * (p[0] - A[0]))
    out = []
    for i in range(len(P)):
        p, q = P[i], P[(i + 1) % len(P)]; a, b = f(p), f(q)
        if a > -EPS: out.append(p)
        if (a > EPS and b < -EPS) or (a < -EPS and b > EPS):
            t = a / (a - b); out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return clean(out)
def clean(P):                         # drop repeated corners and corners lying flat on a side
    Q = []
    for p in P:
        if not Q or math.dist(p, Q[-1]) > EPS: Q.append(p)
    if len(Q) > 1 and math.dist(Q[0], Q[-1]) < EPS: Q.pop()
    R = [Q[i] for i in range(len(Q)) if abs((Q[i][0] - Q[i-1][0]) * (Q[(i+1) % len(Q)][1] - Q[i][1]) - (Q[i][1] - Q[i-1][1]) * (Q[(i+1) % len(Q)][0] - Q[i][0])) > EPS]
    return R if len(R) >= 3 else []
def marks(P, spots):
    out = []
    for i in range(len(P)):
        p, q = P[i], P[(i + 1) % len(P)]
        for t in (0,) + spots: out.append((i, t, (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))))
    return out
def chords(P, spots):                 # cuts that really pass through the inside
    M = marks(P, spots); n = len(P)
    for a, b in itertools.combinations(M, 2):
        sa = {a[0]} | ({(a[0] - 1) % n} if a[1] == 0 else set()); sb = {b[0]} | ({(b[0] - 1) % n} if b[1] == 0 else set())
        if not sa & sb: yield a, b
def split(P, A, B): return [x for x in (clip(P, A, B, 1), clip(P, A, B, -1)) if x]
key = lambda pcs: tuple(sorted(len(p) for p in pcs))
result = {}
for name, n in (("triangle", 3), ("square", 4)):
    P = regular(n)
    one = {}
    for a, b in chords(P, (.37, .62)):
        pcs = split(P, a[2], b[2]); assert len(pcs) == 2; one.setdefault(key(pcs), ([(a[2], b[2])], pcs))
    full = {}; C = list(chords(P, (.3, .68)))
    for c1, c2 in itertools.combinations(C, 2):
        pcs = [y for x in split(P, c1[0][2], c1[1][2]) for y in split(x, c2[0][2], c2[1][2])]
        assert len(pcs) in (3, 4); full.setdefault(key(pcs), ([(c1[0][2], c1[1][2]), (c2[0][2], c2[1][2])], pcs))
    piece = {}                        # second cut goes through only one of the two pieces
    for c1 in C:
        A = split(P, c1[0][2], c1[1][2])
        for w in (0, 1):
            for a, b in chords(A[w], (.31, .64)):
                pcs = [A[1 - w]] + split(A[w], a[2], b[2]); assert len(pcs) == 3; piece.setdefault(key(pcs), ([(c1[0][2], c1[1][2]), (a[2], b[2])], pcs))
    result[name] = {k: {"-".join(map(str, o)): v for o, v in sorted(d.items(), key=lambda z: (len(z[0]), z[0]))} for k, d in (("one", one), ("two_full", full), ("two_piece", piece))}
    for k, d in result[name].items():
        kinds = sorted({int(s) for o in d for s in o.split("-")})
        print(name, k, "outcomes", len(d), " kinds of piece by sides", kinds, "\n    ", " | ".join(d))
    both = set(result[name]["two_full"]) | set(result[name]["two_piece"]); print("   extra outcomes only from cutting one piece:", sorted(both - set(result[name]["two_full"])), " all together", len(both))
print("circle one cut: outcomes 1 (two slices with 1 straight and 1 curved side)")
print("circle two full cuts: 3 outcomes: cuts apart = slice + band + slice | cuts meet at the rim = slice + wedge + slice | cuts cross = 4 wedges")
json.dump(result, open("cut_catalog.json", "w"))
