# Second and independent count of the triangle layouts (or the square layouts with: python3 check_layouts.py square), made from real drawn lines instead of from lists of marks.
# Every line set drawn on random spots is turned into a network of points and compared with the others as a network.
# The file realize.py places every layout of count_layouts.py as real straight lines so no counted layout is impossible to draw. Needs networkx.
import itertools, math, random, json, pickle
import networkx as nx
from collections import defaultdict
from count_layouts import layouts, points, crossing
import sys
SHAPE = sys.argv[1] if __name__ == '__main__' and len(sys.argv) > 1 else 'triangle'
T = [(0.0, 0.0), (1.0, 0.0), (.5, math.sqrt(3) / 2)] if SHAPE == 'triangle' else [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
S = len(T); CORNERS = {float(i) for i in range(S)}
def on(i, t): p, q = T[i], T[(i + 1) % S]; return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
def meet(a, b, c, d):
    r = (b[0] - a[0], b[1] - a[1]); s = (d[0] - c[0], d[1] - c[1]); w = r[0] * s[1] - r[1] * s[0]
    if abs(w) < 1e-12: return None
    t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / w; u = ((c[0] - a[0]) * r[1] - (c[1] - a[1]) * r[0]) / w
    return (a[0] + t * r[0], a[1] + t * r[1]) if 1e-9 < t < 1 - 1e-9 and 1e-9 < u < 1 - 1e-9 else None
def boundary(pos):                    # pos is a number from 0 to the number of sides around the outline
    i = int(pos + 1e-9) % S; t = pos - int(pos + 1e-9); return on(i, max(t, 0))
def second_end(pos, X):               # where the line from an outline spot through X leaves the triangle
    A = boundary(pos); best = None
    for i in range(S):
        p, q = T[i], T[(i + 1) % S]; d = (X[0] - A[0], X[1] - A[1]); s = (q[0] - p[0], q[1] - p[1]); w = d[0] * s[1] - d[1] * s[0]
        if abs(w) < 1e-12: continue
        t = ((p[0] - A[0]) * s[1] - (p[1] - A[1]) * s[0]) / w; u = ((p[0] - A[0]) * d[1] - (p[1] - A[1]) * d[0]) / w
        if t > 1 + 1e-9 and -1e-9 < u < 1 + 1e-9: best = (i + min(max(u, 0), 1)) % S
    return None if best is None else (round(best) % S if abs(best - round(best)) < 1e-9 else best)
def network(cuts):                    # cuts = pairs of outline positions
    G = nx.Graph(); ring = sorted(CORNERS | {float(p) for c in cuts for p in c}); near = lambda P: next((k for k, v in P.items() if math.dist(v, X) < 1e-7), None)
    for p in ring: G.add_node(('b', p), kind='corner' if p == int(p) else 'mark')
    for a, b in zip(ring, ring[1:] + ring[:1]): G.add_edge(('b', a), ('b', b), kind='outline')
    inner = {}; line = {i: [] for i in range(len(cuts))}
    for i, j in itertools.combinations(range(len(cuts)), 2):
        X = meet(*[boundary(p) for p in cuts[i] + cuts[j]])
        if X is None: continue
        k = near(inner)
        if k is None: k = ('x', len(inner)); inner[k] = X; G.add_node(k, kind='inside')
        for c in (i, j):
            if k not in line[c]: line[c].append(k)
    for i, (p, q) in enumerate(cuts):
        A = boundary(p); L = [('b', float(p))] + sorted(line[i], key=lambda k: math.dist(A, inner[k])) + [('b', float(q))]
        G.add_node(('cut', i), kind='cut')
        for a, b in zip(L, L[1:]): G.add_edge(a, b, kind='piece of cut')
        for a in L: G.add_edge(a, ('cut', i), kind='belongs')
    return G
def bucket(G): return nx.weisfeiler_lehman_graph_hash(G, node_attr='kind', edge_attr='kind', iterations=4)
nm = nx.algorithms.isomorphism.categorical_node_match('kind', ''); em = nx.algorithms.isomorphism.categorical_edge_match('kind', '')
side = lambda p: {int(p), (int(p) - 1) % S} if p == int(p) else {int(p)}
def drawn_count(k, rounds=8):         # each round uses five fresh random spots on every side
    rnd = random.Random(11); quick = {}; found = defaultdict(list); total = 0; history = []
    def add(c):
        nonlocal total; total += 1
        ring = sorted(CORNERS | {float(p) for e in c for p in e}); ix = {p: i for i, p in enumerate(ring)}
        kinds = tuple(p == int(p) for p in ring); orient = None
        if k == 3 and all(crossing([ix[x] for x in a], [ix[x] for x in b]) for a, b in itertools.combinations(c, 2)):
            X = meet(*[boundary(p) for p in c[0] + c[1]]); A, B = boundary(c[2][0]), boundary(c[2][1]); z = (B[0] - A[0]) * (X[1] - A[1]) - (B[1] - A[1]) * (X[0] - A[0]); orient = 0 if abs(z) < 1e-9 else (1 if z > 0 else -1)
        q = (kinds, tuple(tuple(ix[x] for x in e) for e in c), orient)
        if q in quick: return
        quick[q] = 1; G = network(c); h = bucket(G)
        if not any(nx.is_isomorphic(G, H, node_match=nm, edge_match=em) for H, _ in found[h]): found[h].append((G, c))
    for _ in range(rounds):
        spots = sorted(CORNERS) + [i + rnd.uniform(.03, .97) for i in range(S) for _ in range(5)]
        E = [(p, q) for p, q in itertools.combinations(sorted(spots), 2) if not side(p) & side(q)]
        for c in itertools.combinations(E, k): add(c)
        if k == 3:                        # add sets of three cuts through one shared inside point
            for a, b in itertools.combinations(E, 2):
                X = meet(*[boundary(p) for p in a + b])
                if X is None: continue
                for p in spots:
                    q = second_end(p, X)
                    if q is None or side(p) & side(q): continue
                    c = tuple(sorted((a, b, tuple(sorted((p, float(q)))))))
                    if len(set(c)) == 3: add(c)
        history.append(sum(map(len, found.values())))
    drawn_count.examples = [c for v in found.values() for _, c in v]
    return history, total
if __name__ == "__main__":
    for k in (1, 2, 3):
        h, t = drawn_count(k); print(f"{SHAPE} with {k} straight cuts: {t} drawn line sets fall into {h[-1]} different networks (running count after each round {h}) and the list count is {len(layouts(S, k))}")
