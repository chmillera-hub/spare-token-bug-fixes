# Finds every unique code for up to four straight cuts. Step 1 lists every order the cut ends and crossings can have and reads the codes from the lists.
# Step 2 draws real straight lines until every listed code has a real example. Run with: python3 four_cuts.py triangle 4
import itertools, math, random, sys, pickle, time
from collections import defaultdict
from count_layouts import points, allowed, crossing
from unique_codes import CORNERS, spot, pieces, sides, quality, meet, through
def patterns(n, k):                   # every choice of cut ends (turned and flipped copies of the mark counts skipped)
    top = 2 * k if n == 0 else k; done = set()
    for marks in itertools.product(range(top + 1), repeat=max(n, 1)):
        if sum(marks) > 2 * k: continue
        if n:
            rots = [tuple(marks[(i + r) % n] for i in range(n)) for r in range(n)]; rots += [r[::-1] for r in rots]
            if max(rots) != marks: continue
        pts = points(n, marks); N = len(pts); need = {i for i, p in enumerate(pts) if p[0] == 'm'}
        if N < 2: continue
        E = [(i, j) for i, j in itertools.combinations(range(N), 2) if allowed(n, pts[i], pts[j])]
        for es in itertools.combinations(E, k):
            if need <= {x for e in es for x in e}: yield marks, N, es
def states(es):                       # for every three cuts that all cross: +1 or 0 (one shared point) or -1
    k = len(es); X = {(i, j): crossing(es[i], es[j]) for i in range(k) for j in range(k) if i != j}
    tri = [t for t in itertools.combinations(range(k), 3) if all(X[a, b] for a, b in itertools.combinations(t, 2))]
    for st in itertools.product((1, 0, -1), repeat=len(tri)):
        S = dict(zip(tri, st)); order = []; ok = True
        for a in range(k):
            p, q = es[a]; cr = [b for b in range(k) if b != a and X[a, b]]; inside = {b: next(x for x in es[b] if p < x < q) for b in cr}; outside = {b: next(x for x in es[b] if not p < x < q) for b in cr}
            far = lambda x: (p - x) if x < p else (p - x + 10 ** 6)     # steps backward from p
            def cmp(b, c):            # -1 when b is met before c on the walk from p to q
                if X[b, c]:
                    t = tuple(sorted((a, b, c))); s = S[t]
                    if s == 0: return 0
                    r = sorted(x for e in t for x in es[e]); ch = {(r[0], r[3]): 0, (r[1], r[4]): 1, (r[2], r[5]): 2}; ia, ib, ic = (ch[es[z]] for z in (a, b, c))
                    first = {0: (1, 2), 1: (0, 2), 2: (0, 1)}[ia]; v = -1 if ib == first[0] else 1; return v if s == 1 else -v
                db = (inside[b] - inside[c], far(outside[b]) - far(outside[c])); return -1 if db[0] < 0 or db[1] < 0 else 1
            C = {(b, c): cmp(b, c) for b in cr for c in cr if b != c}
            for b, c, d in itertools.permutations(cr, 3):
                if C[b, c] <= 0 and C[c, d] <= 0 and (C[b, d] > 0 or (C[b, d] == 0 and (C[b, c] < 0 or C[c, d] < 0))): ok = False; break
            if not ok: break
            rank = {b: sum(C[c, b] < 0 for c in cr if c != b) for b in cr}; order.append(rank)
        if ok: yield st, order
def code_of(n, marks, N, es, order):  # walk around every face of the network without using any drawing
    pts = points(n, marks); vid = {}; path = []
    for a, rank in enumerate(order):
        seq = [es[a][0]]
        for r in sorted(set(rank.values())): group = frozenset([a] + [b for b in rank if rank[b] == r]); seq.append(('x', group))
        path.append(seq + [es[a][1]])
    line = {}; toward = defaultdict(list)   # for each point: (outline place the ray heads to, next point)
    for a, s in enumerate(path):
        for u, v in zip(s, s[1:]): line[u, v] = line[v, u] = ('cut', a); toward[u].append((es[a][1], v)); toward[v].append((es[a][0], u))
    face = []
    for i in range(N):
        j = (i + 1) % N; name = ('rim', 0) if n == 0 else ('side', pts[i][1]); line[i, j, 'o'] = line[j, i, 'o'] = name
    nb = {}
    for v, L in toward.items():
        if isinstance(v, tuple): nb[v] = [(w, None) for _, w in sorted(L, key=lambda z: z[0])]
    for i in range(N): nb[i] = [((i + 1) % N, 'o')] + [(w, None) for _, w in sorted(toward.get(i, []), key=lambda z: (z[0] - i) % N)] + [((i - 1) % N, 'o')]
    seen = set(); out = []
    for v in nb:
        for w, o in nb[v]:
            if (v, w, o) in seen: continue
            if o == 'o' and w == (v - 1) % N and not (N == 2 and False):
                if N > 2 or nb[v][-1] == (w, o) and False: continue   # the outside of the shape
            f = []; a, b, t = v, w, o
            while (a, b, t) not in seen:
                seen.add((a, b, t)); f.append(line[(a, b, t)] if t else line[a, b]); L = nb[b]; i = L.index((a, t)); a, (b, t) = b, L[(i - 1) % len(L)]
            out.append(sum(f[i] != f[i - 1] for i in range(len(f))))
    return ''.join(map(str, sorted(out)))
def listed(n, k):
    codes = defaultdict(list); total = 0
    for marks, N, es in patterns(n, k):
        if N == 2: codes['22'].append((marks, es, ())); continue
        for st, order in states(es): codes[code_of(n, marks, N, es, order)].append((marks, es, st)); total += 1
    return codes, total
if __name__ == "__main__":
    for shape in ('triangle', 'square', 'circle'):
        for k in (1, 2, 3):
            c, t = listed(len(CORNERS[shape]), k); print(shape, k, len(c), ' '.join(sorted(c, key=lambda c: (len(c), c)))[:300])
    t0 = time.time(); c, t = listed(3, 4); print('triangle 4', len(c), 'codes from', t, 'lists', round(time.time() - t0, 1), 's'); print(' '.join(sorted(c, key=lambda c: (len(c), c)))); pickle.dump(dict(c), open('listed_triangle_4.pkl', 'wb'))
