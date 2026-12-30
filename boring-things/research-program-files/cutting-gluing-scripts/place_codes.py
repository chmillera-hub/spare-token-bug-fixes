# Draws every code from four_cuts.py with real straight lines and then nudges the cuts so no piece is too thin to see.
# Run with: python3 place_codes.py triangle 4      Writes placed_<shape>_<cuts>.pkl
import sys, random, math, pickle, itertools
from collections import defaultdict
from count_layouts import points, crossing
from four_cuts import listed
from unique_codes import CORNERS, spot, pieces, sides, quality, meet, through
import unique_codes; unique_codes.RIM = 180   # a coarser rim is enough while searching
shape, k = sys.argv[1], int(sys.argv[2]); n = len(CORNERS[shape]); rnd = random.Random(k * 100 + n)
def clarity(P):                       # low when a piece is thin or when any side is too short to see
    worst = quality(P)
    for Q in P:
        run = 0; names = [e for _, e in Q]; m = len(Q); start = next(i for i in range(m) if names[i] != names[i - 1])
        for j in range(m):
            i = (start + j) % m; run += math.dist(Q[i][0], Q[(i + 1) % m][0])
            if names[(i + 1) % m] != names[i]:
                if run > 1e-8: worst = min(worst, .22 * run)
                run = 0
    return worst
def cuts_from(marks, es, st, free, tri):
    """free = loose positions of the marks. Cuts that must share one point are aimed through that point."""
    pts = points(n, marks)
    if n: 
        T = []; i = 0
        for m in marks: T.append(sorted(free[i:i + m])); i += m
        pos = [float(p[1]) if p[0] == 'c' else p[1] + T[p[1]][p[2]] for p in pts]
    else: pos = sorted(free)
    base = pos[:]; groups = []
    for t, s in zip(tri, st):
        if s == 0: groups.append(t)
    if groups:
        group = sorted(set(x for t in groups for x in t)); best = None
        for a, b in itertools.combinations(group, 2):    # two cuts set the point and the others are aimed at the point
            new = pos[:]; X = meet(*[spot(shape, pos[i]) for c in (a, b) for i in es[c]]); fixed = set(es[a]) | set(es[b]); good = True
            for c in group:
                if c in (a, b): continue
                done = False
                for far, fr in (es[c], es[c][::-1]):
                    if pts[fr][0] == 'c' or fr in fixed: continue
                    q = through(shape, new[far], X)
                    if q is None or (n and int(q) != pts[fr][1]): continue
                    trial = new[:]; trial[fr] = q
                    if trial == sorted(trial): new = trial; fixed |= set(es[c]); done = True; break
                if not done: good = False; break
            if good: best = new; break
        if best is None: return None
        pos = best
    return [(pos[a], pos[b]) for a, b in es]
def try_draw(marks, es, st, tri, free, code):
    c = cuts_from(marks, es, st, free, tri)
    if c is None: return None
    P = pieces(shape, c)
    if len(P) != len(code): return None
    q = quality(P)
    if q < 2e-4 or ''.join(map(str, sorted(map(sides, P)))) != code: return None
    return clarity(P), c, P
codes, total = listed(n, k); out = {}
rounds, climbs = (300, 1000) if n else (120, 300)
for code in sorted(codes, key=lambda c: (len(c), c)):
    L = codes[code][:]; rnd.shuffle(L); L.sort(key=lambda x: sum(s == 0 for s in x[2])); found = []
    for item in L[:40]:               # look for starting drawings
        marks, es, st = item; tri = [t for t in itertools.combinations(range(k), 3) if all(crossing(es[a], es[b]) for a, b in itertools.combinations(t, 2))]
        best = None
        for _ in range(rounds):
            free = [rnd.uniform(.05, .95) if n else rnd.random() for _ in range(sum(marks))]; r = try_draw(marks, es, st, tri, free, code)
            if r and (best is None or r[0] > best[0]): best = r + (item, tri, free)
        if best: found.append(best)
        if len(found) >= 12: break
    if not found:                     # search longer before giving up
        for item in L:
            marks, es, st = item; tri = [t for t in itertools.combinations(range(k), 3) if all(crossing(es[a], es[b]) for a, b in itertools.combinations(t, 2))]
            for _ in range(20000):
                free = [rnd.uniform(.01, .99) if n else rnd.random() for _ in range(sum(marks))]; r = try_draw(marks, es, st, tri, free, code)
                if r: found.append(r + (item, tri, free)); break
            if found: break
    if not found: print('NOT DRAWN', code, len(L), L[:3]); continue
    found.sort(key=lambda r: -r[0]); top = None
    for r in found[:3]:
        cur = r; step = .08
        for i in range(climbs):
            free = [min(.97, max(.03, x + rnd.gauss(0, step))) if n else (x + rnd.gauss(0, step * .5)) % 1 for x in cur[5]]; z = try_draw(*cur[3], cur[4], free, code)
            if z and z[0] > cur[0]: cur = z + cur[3:5] + (free,)
            if i % 150 == 149: step *= .6
        if top is None or cur[0] > top[0]: top = cur
    out[code] = (top[0], top[1], top[2])
print(f"{shape} with {k} cuts: {len(codes)} codes listed and {len(out)} drawn with real straight lines   lowest clarity score {min(v[0] for v in out.values()):.4f}")
pickle.dump(out, open(f'placed_{shape}_{k}.pkl', 'wb'))
