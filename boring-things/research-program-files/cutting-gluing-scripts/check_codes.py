# Second count of the codes: takes one real drawing of every different network from check_layouts.py and reads the code off each drawing.
# Run with: python3 check_codes.py triangle   or: python3 check_codes.py square
import sys, itertools, runpy
import check_layouts as cl
shape = sys.argv[1]
if shape == 'square': cl.T = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]; cl.S = 4; cl.CORNERS = {0.0, 1.0, 2.0, 3.0}
from unique_codes import pieces, sides
from fractions import Fraction
def exact_code(cuts):                 # reads the sides from the network itself so thin slivers cannot be lost: walk around every face
    import math; G = cl.network(cuts); pos = {}
    for v, d in G.nodes(data=True):
        if v[0] == 'b': pos[v] = cl.boundary(v[1])
    for i, j in itertools.combinations(range(len(cuts)), 2):
        X = cl.meet(*[cl.boundary(p) for p in cuts[i] + cuts[j]])
        if X:
            for v, d in G.nodes(data=True):
                if v[0] == 'x' and v not in pos and G.has_edge(v, ('cut', i)) and G.has_edge(v, ('cut', j)): pos[v] = X
    line = {}
    for a, b, d in G.edges(data=True):
        if d['kind'] == 'outline':
            s = cl.side(a[1]) & cl.side(b[1]); s = next(iter(s)) if len(s) == 1 else int(min(a[1], b[1])) if abs(a[1] - b[1]) < 1.5 else cl.S - 1
            line[a, b] = line[b, a] = ('side', s)
        elif d['kind'] == 'piece of cut':
            i = next(i for i in range(len(cuts)) if G.has_edge(a, ('cut', i)) and G.has_edge(b, ('cut', i))); line[a, b] = line[b, a] = ('cut', i)
    nb = {v: sorted([w for (u, w) in line if u == v], key=lambda w: math.atan2(pos[w][1] - pos[v][1], pos[w][0] - pos[v][0])) for v in pos}
    seen = set(); faces = []
    for e in line:
        if e in seen: continue
        f = []; a, b = e
        while (a, b) not in seen:
            seen.add((a, b)); f.append((a, b)); L = nb[b]; a, b = b, L[(L.index(a) - 1) % len(L)]
        area = sum(pos[x][0] * pos[y][1] - pos[y][0] * pos[x][1] for x, y in f)
        if area > 0: n = [line[x] for x in f]; faces.append(sum(n[i] != n[i - 1] for i in range(len(n))))
    return ''.join(map(str, sorted(faces)))
for k in (1, 2, 3):
    cl.drawn_count(k); codes = sorted({exact_code(c) for c in cl.drawn_count.examples}, key=lambda c: (len(c), c)); print(f"{shape} {k} cuts: {len(cl.drawn_count.examples)} networks give {len(codes)} codes\n    " + ' '.join(codes))
