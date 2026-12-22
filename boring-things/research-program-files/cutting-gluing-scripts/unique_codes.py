# Groups every way to cut a triangle, a square and a circle by its code. The code lists how many sides each piece has, so 334 means
# two 3 sided pieces and one 4 sided piece. A curved edge of the circle counts as one side.
# Run with: python3 unique_codes.py   Writes unique_codes.pkl with the clearest example of each code for draw_codes.py
import math, random, itertools, pickle, sys
from collections import defaultdict
from count_layouts import layouts, points, crossing
H = math.sqrt(3) / 2
CORNERS = {'triangle': [(0, 0), (1, 0), (.5, H)], 'square': [(0, 0), (1, 0), (1, 1), (0, 1)], 'circle': []}
RIM = 720
def spot(shape, p):                   # place on the outline: p runs from 0 to the number of sides (0 to 1 for the circle)
    C = CORNERS[shape]
    if not C: a = 2 * math.pi * p; return (.5 + .5 * math.cos(a), .5 + .5 * math.sin(a))
    i = int(p + 1e-9) % len(C); t = max(p - int(p + 1e-9), 0); a, b = C[i], C[(i + 1) % len(C)]; return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
def base(shape, cuts):                # list of (corner, name of the edge that starts there); the circle keeps every cut end as an exact rim point
    C = CORNERS[shape]
    return [(c, ('side', i)) for i, c in enumerate(C)] if C else [(spot(shape, p), 'rim') for p in sorted({k / RIM for k in range(RIM)} | {p for c in cuts for p in c})]
def split(Q, A, B, name):
    f = [(B[0]-A[0])*(p[1]-A[1]) - (B[1]-A[1])*(p[0]-A[0]) for p, _ in Q]; res = []
    for s in (1, -1):
        out = []; n = len(Q)
        for i in range(n):
            (p, e), (q, _) = Q[i], Q[(i+1) % n]; a, b = s*f[i], s*f[(i+1) % n]; inp, inq = a > -1e-9, b > -1e-9
            if inp:
                leaving = (b < -1e-9 and a <= 1e-9)
                out.append((p, name if leaving else e))
            if a > 1e-9 and b < -1e-9: t = a/(a-b); out.append(((p[0]+t*(q[0]-p[0]), p[1]+t*(q[1]-p[1])), name))
            if a < -1e-9 and b > 1e-9: t = a/(a-b); out.append(((p[0]+t*(q[0]-p[0]), p[1]+t*(q[1]-p[1])), e))
        ar = abs(sum(out[i-1][0][0]*out[i][0][1]-out[i-1][0][1]*out[i][0][0] for i in range(len(out))))/2 if len(out) > 2 else 0
        if ar > 1e-10: res.append(out)
    return res
def pieces(shape, cuts):
    P = [base(shape, cuts)]
    for k, (a, b) in enumerate(cuts): P = [z for Q in P for z in split(Q, spot(shape, a), spot(shape, b), ('cut', k))]
    return P
def sides(Q):                         # number of runs of one edge name around the piece, skipping edges of length zero
    names = [e for i, (p, e) in enumerate(Q) if math.dist(p, Q[(i+1) % len(Q)][0]) > 1e-8]
    return sum(names[i] != names[i-1] for i in range(len(names)))
def quality(P):
    w = 9
    for Q in P:
        a = abs(sum(Q[i-1][0][0]*Q[i][0][1]-Q[i-1][0][1]*Q[i][0][0] for i in range(len(Q))))/2; w = min(w, a / sum(math.dist(Q[i-1][0], Q[i][0]) for i in range(len(Q))))
    return w
def meet(a, b, c, d):
    r = (b[0]-a[0], b[1]-a[1]); s = (d[0]-c[0], d[1]-c[1]); w = r[0]*s[1]-r[1]*s[0]; t = ((c[0]-a[0])*s[1]-(c[1]-a[1])*s[0])/w; return (a[0]+t*r[0], a[1]+t*r[1])
def through(shape, p, X):             # other end of the line from outline place p through X
    A = spot(shape, p); C = CORNERS[shape]; d = (X[0]-A[0], X[1]-A[1])
    if not C:
        m = (A[0]-.5, A[1]-.5); t = -2*(m[0]*d[0]+m[1]*d[1])/(d[0]**2+d[1]**2); return (math.atan2(m[1]+t*d[1], m[0]+t*d[0])/(2*math.pi)) % 1
    for i in range(len(C)):
        p0, q0 = C[i], C[(i+1) % len(C)]; s = (q0[0]-p0[0], q0[1]-p0[1]); w = d[0]*s[1]-d[1]*s[0]
        if abs(w) < 1e-12: continue
        t = ((p0[0]-A[0])*s[1]-(p0[1]-A[1])*s[0])/w; u = ((p0[0]-A[0])*d[1]-(p0[1]-A[1])*d[0])/w
        if t > 1+1e-9 and 1e-3 < u < 1-1e-3: return i+u
    return None
def draw(shape, marks, es, one_point, rnd):
    n = len(CORNERS[shape])
    if n:
        T = [sorted(rnd.uniform(.05, .95) for _ in range(m)) for m in marks]; pts = points(n, marks); pos = [float(p[1]) if p[0] == 'c' else p[1]+T[p[1]][p[2]] for p in pts]
    else: pos = sorted(rnd.random() for _ in range(marks[0])); pts = points(0, marks)
    if one_point:
        for (far, free), others in ((o, [x for x in es if set(x) != set(o)]) for e in es for o in (e, e[::-1])):
            if pts[free][0] == 'c': continue
            X = meet(*[spot(shape, pos[i]) for x in others for i in x])
            q = through(shape, pos[far], X)
            if q is None: continue
            new = pos[:]; new[free] = q
            if (sorted(new) == new) and (not n or int(q) == pts[free][1]): pos = new; break
        else: return None
    return [(pos[a], pos[b]) for a, b in es]
if __name__ == "__main__":
    rnd = random.Random(12); keep = {}
    for shape in ('triangle', 'square', 'circle'):
        n = len(CORNERS[shape])
        for k in (1, 2, 3):
            L = layouts(n, k); ways = defaultdict(set); best = {}
            groups = defaultdict(set)  # ways that differ only in how three crossing cuts pass each other share one end pattern
            for key, (m, es, st) in L.items(): groups[(m, es, st == 'one point')].add(key)
            tries = {'triangle': 1500, 'square': 500, 'circle': 400}[shape] if k == 3 else 1500
            for (m, es, one), keys in groups.items():
                done = 0; cross = sum(crossing(a, b) for a, b in itertools.combinations(es, 2)); want = 1 + k + cross - (1 if one else 0)
                for _ in range(tries):
                    c = draw(shape, m, es, one, rnd)
                    if c is None: continue
                    P = pieces(shape, c); q = quality(P)
                    if len(P) != want or q < 2e-4: continue   # a sliver too thin for exact arithmetic could be lost and give a false code
                    code = ''.join(map(str, sorted(map(sides, P)))); done += 1; total = sum(map(int, code)); most = n + 4 * k + 4 * cross
                    assert total <= most, (code, total, most)   # each cut adds at most 4 sides and each crossing adds 4
                    ways[code].add((m, es, one))
                    if q > best.get(code, (0,))[0]: best[code] = (q, c, P)
                assert done, (shape, m, es, one)
            codes = sorted(best, key=lambda c: (len(c), c)); keep[(shape, k)] = [(c, best[c], len(ways[c])) for c in codes]
            print(f"{shape} with {k} cut{'s' if k > 1 else ''}: {len(L)} ways fall into {len(codes)} different codes\n    " + ' '.join(codes)); sys.stdout.flush()
    pickle.dump(keep, open('unique_codes.pkl', 'wb'))
