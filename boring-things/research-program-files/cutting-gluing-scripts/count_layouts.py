# Counts every different way to place 1 or 2 or 3 straight cuts through a shape with n corners (3 = triangle, 4 = square, 0 = circle).
# Two layouts count as the same when turning or flipping the shape or sliding the cuts without passing through a new meeting
# turns one into the other. Cuts may cross, may meet on the outline, may pass through corners and may all three pass through one point.
# Run with: python3 count_layouts.py
import itertools, math, json, random
from collections import Counter, defaultdict

def points(n, marks):                 # ring of corners and marks: ('c', i) or ('m', side, index)
    if n == 0: return [('m', 0, k) for k in range(marks[0])]
    out = []
    for i in range(n):
        out.append(('c', i)); out += [('m', i, k) for k in range(marks[i])]
    return out
def allowed(n, p, q):                 # a cut may not run along a side
    if n == 0: return p != q
    side = lambda x: {x[1], (x[1] - 1) % n} if x[0] == 'c' else {x[1]}
    return not (side(p) & side(q))
def crossing(e, f):
    a, b = sorted(e); c, d = sorted(f); return a < c < b < d or c < a < d < b
def symmetries(n, marks, N):          # every turn and flip as a renumbering of ring positions together with the new marks
    pts = points(n, marks); res = []
    if n == 0:
        for r in range(N):
            for s in (1, -1): res.append((marks, [(r + s * i) % N for i in range(N)]))
        return res
    for r in range(n):
        for s in (1, -1):
            if s == 1:
                new = tuple(marks[(i - r) % n] for i in range(n)); f = lambda p: ('c', (p[1] + r) % n) if p[0] == 'c' else ('m', (p[1] + r) % n, p[2])
            else:
                f = lambda p: ('c', (r - p[1]) % n) if p[0] == 'c' else ('m', (r - p[1] - 1) % n, marks[p[1]] - 1 - p[2]); new = [0] * n
                for i in range(n): new[(r - i - 1) % n] = marks[i]
                new = tuple(new)
            idx = {p: k for k, p in enumerate(points(n, new))}; res.append((new, [idx[f(p)] for p in pts]))
    return res
def layouts(n, k):
    seen = {}
    top = 2 * k if n == 0 else k
    for marks in itertools.product(range(top + 1), repeat=max(n, 1)):
        if sum(marks) > 2 * k: continue
        pts = points(n, marks); N = len(pts); mset = {i for i, p in enumerate(pts) if p[0] == 'm'}
        if N < 2: continue
        E = [(i, j) for i, j in itertools.combinations(range(N), 2) if allowed(n, pts[i], pts[j])]
        syms = symmetries(n, marks, N)
        for es in itertools.combinations(E, k):
            if not mset <= {x for e in es for x in e}: continue
            states = [None]
            triples = [t for t in itertools.combinations(es, 3) if all(crossing(a, b) for a, b in itertools.combinations(t, 2))]
            if k == 3 and triples:    # three cuts that all cross: small middle triangle facing one way, or one shared point, or facing the other way
                p = sorted(x for e in es for x in e); arcs = [frozenset((p[i], p[(i + 1) % 6])) for i in range(6)]
                states = [frozenset(arcs[0::2]), 'one point', frozenset(arcs[1::2])]
            for st in states:
                best = None
                for new, f in syms:
                    e2 = tuple(sorted(tuple(sorted((f[a], f[b]))) for a, b in es))
                    s2 = st if st in (None, 'one point') else tuple(sorted(tuple(sorted(f[x] for x in a)) for a in st))
                    key = (new, e2, str(s2)); best = key if best is None or key < best else best
                seen.setdefault(best, (marks, es, st))
    return seen
if __name__ == "__main__":
    for nm, n in (("triangle", 3), ("square", 4), ("circle", 0)):
        for k in (1, 2, 3):
            L = layouts(n, k); print(nm, k, "cuts:", len(L), "layouts")
    # Four cuts through a triangle: count of ways to place the ends (exact) as a floor for the number of layouts
    def ends_only(k):
        total = 0
        for marks in itertools.product(range(k + 1), repeat=3):
            if sum(marks) > 2 * k or tuple(sorted(marks, reverse=True)) != marks: continue
            pts = points(3, marks); N = len(pts); mset = {i for i, p in enumerate(pts) if p[0] == 'm'}
            E = [(i, j) for i, j in itertools.combinations(range(N), 2) if allowed(3, pts[i], pts[j])]
            S = [f for new, f in symmetries(3, marks, N) if new == marks]; seen = set()
            for es in itertools.combinations(E, k):
                if mset <= {x for e in es for x in e}: seen.add(min(tuple(sorted(tuple(sorted((f[a], f[b]))) for a, b in es)) for f in S))
            total += len(seen)
        return total
    print("triangle, counting only where the ends of the cuts sit:", [ends_only(k) for k in (1, 2, 3, 4)])
