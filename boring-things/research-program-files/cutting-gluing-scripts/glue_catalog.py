# Cut the triangle and the square and the circle right down the middle and glue the pieces along full matching sides.
# Run with: python3 glue_catalog.py   (needs numpy and shapely)   Writes glue_catalog.json for the drawings.
# A piece is a loop of sides. Each side is (start point, end point, curved or straight). A curved side is always half of a circle rim.
import math, json, itertools
from shapely.geometry import Polygon
E = 1e-6; r3 = math.sqrt(3); r2 = math.sqrt(2)
def loop(pts, curved=()): return [(pts[i], pts[(i + 1) % len(pts)], i in curved) for i in range(len(pts))]
PIECES = {
 "whole triangle": loop([(0, 0), (1, 0), (.5, r3 / 2)]),
 "half triangle": loop([(0, 0), (.5, 0), (0, r3 / 2)]),
 "whole square": loop([(0, 0), (1, 0), (1, 1), (0, 1)]),
 "half square (rectangle)": loop([(0, 0), (1, 0), (1, .5), (0, .5)]),
 "half square (corner to corner)": loop([(0, 0), (1, 0), (0, 1)]),
 "half circle": loop([(0, 0), (1, 0)], curved=(1,)),
}
def move(pc, f): return [(f(a), f(b), c) for a, b, c in pc]
def flip(pc):                         # mirror image with the walking direction kept counterclockwise
    m = [((-a[0], a[1]), (-b[0], b[1]), c) for a, b, c in pc]; return [(b, a, c) for a, b, c in reversed(m)]
def outline(pc, steps=60):            # points for overlap checks and drawings; the half rim bulges outward to the right of the walk
    pts = []
    for a, b, c in pc:
        pts.append(a)
        if c:
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; r = math.dist(a, b) / 2; t0 = math.atan2(a[1] - my, a[0] - mx)
            pts += [(mx + r * math.cos(t0 + math.pi * k / steps), my + r * math.sin(t0 + math.pi * k / steps)) for k in range(1, steps)]
    return pts
def attach(base, i, pc, j):           # lay side j of pc against side i of base
    a, b, c1 = base[i]; p, q, c2 = pc[j]
    if c1 or c2 or abs(math.dist(a, b) - math.dist(p, q)) > E: return None
    ang = math.atan2(a[1] - b[1], a[0] - b[0]) - math.atan2(q[1] - p[1], q[0] - p[0]); co, si = math.cos(ang), math.sin(ang)
    f = lambda v: (b[0] + co * (v[0] - p[0]) - si * (v[1] - p[1]), b[1] + si * (v[0] - p[0]) + co * (v[1] - p[1]))
    moved = move(pc, f)
    if Polygon(outline(base)).intersection(Polygon(outline(moved))).area > 1e-6: return None
    ring = base[:i] + moved[j + 1:] + moved[:j] + base[i + 1:]
    changed = True                    # remove other sides that also ended up pressed together next to the seam, then join sides that run straight on
    while changed and len(ring) > 1:
        changed = False
        for k in range(len(ring)):
            u, v = ring[k], ring[(k + 1) % len(ring)]
            if not u[2] and not v[2] and math.dist(u[0], v[1]) < E:
                ring = [s for m, s in enumerate(ring) if m not in (k, (k + 1) % len(ring))]; changed = True; break
            if not u[2] and not v[2]:
                d1 = (u[1][0] - u[0][0], u[1][1] - u[0][1]); d2 = (v[1][0] - v[0][0], v[1][1] - v[0][1])
                if abs(d1[0] * d2[1] - d1[1] * d2[0]) < E and d1[0] * d2[0] + d1[1] * d2[1] > 0:
                    k2 = (k + 1) % len(ring); new = (u[0], v[1], False); ring = [new if m == k else s for m, s in enumerate(ring) if m != k2]; changed = True; break
    attach.last = moved; return ring
def turn(u, v):                       # turning angle from one side to the next using the true direction of a curved side
    def dirs(s):
        a = math.atan2(s[1][1] - s[0][1], s[1][0] - s[0][0]); return (a - math.pi / 2, a + math.pi / 2) if s[2] else (a, a)
    t = dirs(v)[0] - dirs(u)[1]; return (t + math.pi) % (2 * math.pi) - math.pi
def signature(pc):                    # same for every slide and turn and flip of one shape
    best = None
    for q in (pc, flip(pc)):
        s = [(round(math.dist(a, b), 4), c, round(turn((a, b, c), q[(i + 1) % len(q)]), 4)) for i, (a, b, c) in enumerate(q)]
        for k in range(len(s)):
            r = tuple(s[k:] + s[:k]); best = r if best is None or r < best else best
    return best
def describe(pc):
    st = sum(not s[2] for s in pc); cu = len(pc) - st; T = [turn(pc[i], pc[(i + 1) % len(pc)]) for i in range(len(pc))]
    dents = sum(t < -1e-3 for t in T); smooth = all(abs(t) < 1e-3 for t in T)
    pts = outline(pc); rope = sum(math.pi / 2 * math.dist(a, b) if c else math.dist(a, b) for a, b, c in pc)
    return dict(straight=st, curved=cu, dents=dents, smooth=smooth, rope=round(rope, 4), area=round(Polygon(pc and pts).area, 4), sides=[round(math.dist(a, b), 3) for a, b, c in pc])
def glue_two(A, B):
    for i in range(len(A)):
        for q in (B, flip(B)):
            for j in range(len(q)):
                r = attach(A, i, q, j)
                if r: attach.parts = (A, attach.last); yield r
if __name__ == "__main__":
    out = {}
    print("Part 1: cut a shape in half and glue the same two halves back along any full matching side")
    for nm in ("half triangle", "half square (rectangle)", "half square (corner to corner)", "half circle"):
        S = {}; parts = []
        for r in glue_two(PIECES[nm], PIECES[nm]):
            if signature(r) not in S: S[signature(r)] = r; parts.append([outline(q) for q in attach.parts])
        print(f"\n  two copies of {nm}: {len(S)} different shapes")
        for r in S.values(): print("     ", describe(r))
        out[nm] = parts
    print("\nPart 2: any two pieces from the list of six (whole and half shapes) glued along a full matching side")
    names = list(PIECES); two = {}; pair_count = {}; parts2 = {}
    for a, b in itertools.combinations_with_replacement(names, 2):
        S = {}
        for r in glue_two(PIECES[a], PIECES[b]):
            if signature(r) not in S: S[signature(r)] = r; parts2.setdefault(signature(r), [outline(q) for q in attach.parts])
        pair_count[(a, b)] = len(S)
        for k, r in S.items(): two.setdefault(k, (r, (a, b)))
        print(f"   {a} + {b}: {len(S)}")
    print("   different shapes in total:", len(two), " without dents:", sum(describe(r)["dents"] == 0 for r, _ in two.values()), " fully smooth outline:", sum(describe(r)["smooth"] for r, _ in two.values()))
    out["two"] = [(parts2[k], ab, describe(r)) for k, (r, ab) in two.items()]
    print("\nPart 3: add a third piece from the same six")
    three = {}
    for r, ab in two.values():
        for c in names:
            for z in glue_two(r, PIECES[c]): three.setdefault(signature(z), (z, ab + (c,)))
    D = [describe(z) for z, _ in three.values()]
    print("   different shapes in total:", len(three), " without dents:", sum(d["dents"] == 0 for d in D), " fully smooth outline:", sum(d["smooth"] for d in D))
    print("   fully smooth ones:"); [print("     ", ab, d) for (z, ab), d in zip(three.values(), D) if d["smooth"]]
    kinds = {"triangle": lambda s: "triangle" in s, "square": lambda s: "square" in s, "circle": lambda s: "circle" in s}
    allthree = [(z, ab, d) for (z, ab), d in zip(three.values(), D) if all(any(f(s) for s in ab) for f in kinds.values())]
    print("   shapes built from one triangle piece and one square piece and one circle piece:", len(allthree), " without dents:", sum(d["dents"] == 0 for *_, d in allthree))
    for z, ab, d in allthree:
        if d["dents"] == 0: print("     ", ab, d)
    out["three_mixed_no_dents"] = [(outline(z), ab, d) for z, ab, d in allthree if d["dents"] == 0]
    json.dump(out, open("glue_catalog.json", "w"))
