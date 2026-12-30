"""How random does a 3x3 cube look after k moves and how far from solved is it really?

Sticker model: each sticker is (position of its cubie, outward normal). A face turn rotates
both vectors for stickers in that outer layer. States are bytes of 54 colors.
Checks: breadth-first counts from solved must match the known 1 18 243 3240 43239 574908.
"""
import random, json, time
from collections import Counter

AX = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]  # face normals -> colors 0..5
stickers = []
for n in AX:
    i = [k for k in range(3) if n[k] != 0][0]
    o = [k for k in range(3) if k != i]
    for a in (-1,0,1):
        for b in (-1,0,1):
            p = [0,0,0]; p[i] = n[i]; p[o[0]] = a; p[o[1]] = b
            stickers.append((tuple(p), n))
index = {s: k for k, s in enumerate(stickers)}
face_of = [AX.index(n) for p, n in stickers]
center = [k for k,(p,n) in enumerate(stickers) if p == n]

def rot(v, axis, q, n=None):
    # clockwise as seen from outside the face: rotate -90 degrees about the face normal n
    x = tuple(v)
    for _ in range(q):
        cx = (n[1]*x[2]-n[2]*x[1], n[2]*x[0]-n[0]*x[2], n[0]*x[1]-n[1]*x[0])
        d = n[0]*x[0]+n[1]*x[1]+n[2]*x[2]
        x = tuple(-cx[k] + n[k]*d for k in range(3))
    return x

MOVES = []
NAMES = []
for f, n in enumerate(AX):
    axis = [k for k in range(3) if n[k] != 0][0]; s = n[axis]
    for q in (1,2,3):
        perm = list(range(54))  # new[dest] = old[src]
        for k,(p,nn) in enumerate(stickers):
            if p[axis] == s:
                dest = index[(rot(p,axis,q,n), rot(nn,axis,q,n))]
                perm[dest] = k
        MOVES.append((f, perm)); NAMES.append("RLUDFB"[f] + ["","2","'"][q-1])

def apply(state, perm):
    return bytes(state[i] for i in perm)

SOLVED = bytes(face_of)

# breadth-first table to depth 5 (validates the model against known counts)
t = time.time()
dist = {SOLVED: 0}; frontier = [SOLVED]; counts = [1]
for d in range(1, 6):
    nxt = []
    for st in frontier:
        for f, perm in MOVES:
            ns = apply(st, perm)
            if ns not in dist:
                dist[ns] = d; nxt.append(ns)
    frontier = nxt; counts.append(len(nxt))
print("positions at each distance 0..5:", counts, "known: 1 18 243 3240 43239 574908", round(time.time()-t,1), "s")

def matches(st):
    return sum(1 for k in range(54) if k not in center and st[k] == st[center[face_of[k]]])

# adjacency within each face: grid neighbors
adj = []
for k1,(p1,n1) in enumerate(stickers):
    for k2,(p2,n2) in enumerate(stickers):
        if k1 < k2 and n1 == n2 and sum(abs(a-b) for a,b in zip(p1,p2)) == 1:
            adj.append((k1,k2))
assert len(adj) == 72

def blocks(st):
    return sum(1 for a,b in adj if st[a] == st[b])

def scramble(k, rng):
    st = SOLVED; last = -1; seq = []
    while len(seq) < k:
        f, perm = MOVES[rng.randrange(18)]
        if f == last or (f ^ 1) == last and f < last:  # skip same face and one order of opposite faces
            continue
        st = apply(st, perm); last = f; seq.append(f)
    return st

rng = random.Random(7)
rows = []
for k in list(range(0, 11)) + ["random"]:
    ms, bs, exact = [], [], Counter()
    for _ in range(2000):
        st = scramble(200 if k == "random" else k, rng)
        ms.append(matches(st)); bs.append(blocks(st))
        if k != "random" and k <= 6:
            exact[dist.get(st, ">5")] += 1
    rows.append((k, sum(ms)/len(ms), sum(bs)/len(bs), dict(exact)))
    print(f"moves={k}: avg stickers matching own center={sum(ms)/len(ms):.2f} of 48  avg same-color neighbor pairs={sum(bs)/len(bs):.2f} of 72  exact distance tally={dict(exact)}")

# famous patterns
def seq_apply(s):
    st = SOLVED
    for tok in s.split():
        st = apply(st, MOVES[NAMES.index(tok)][1])
    return st
sf = seq_apply("R L U2 F U' D F2 R2 B2 L U2 F' B' U R2 D F2 U R2 U")
cb = seq_apply("R2 L2 U2 D2 F2 B2")
for name, st in (("superflip (needs 20)", sf), ("checkerboard (6 moves)", cb)):
    print(f"{name}: matching={matches(st)} of 48  neighbor pairs={blocks(st)} of 72")
json.dump(rows, open("cube_look.json","w"))
