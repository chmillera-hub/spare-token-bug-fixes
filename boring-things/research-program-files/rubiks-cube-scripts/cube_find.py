exec(open("cube_look.py").read().split("rng = random.Random(7)")[0])
import random
from collections import Counter
# exhaustive over every position at distance exactly 4 and 5
for d in (3, 4, 5):
    pos = [s for s, v in dist.items() if v == d]
    ok = [s for s in pos if matches(s) <= 8 and blocks(s) <= 12]
    print(f"distance {d}: {len(pos)} positions  look-as-scrambled-as-random (matching<=8 and pairs<=12): {len(ok)}  best matching={min(matches(s) for s in pos)} best pairs={min(blocks(s) for s in pos)}")
# sample 6-move scrambles and confirm exact distance 6 via table
rng = random.Random(11)
hits = []; n = 0
while n < 200000:
    st = SOLVED; last = -1; seq = []
    while len(seq) < 6:
        m = rng.randrange(18); f = MOVES[m][0]
        if f == last or ((f ^ 1) == last and f < last): continue
        st = apply(st, MOVES[m][1]); last = f; seq.append(NAMES[m])
    n += 1
    if st not in dist and matches(st) <= 8 and blocks(st) <= 12:
        hits.append((matches(st), blocks(st), " ".join(seq), st))
print(f"6-move scrambles sampled {n}: exactly-6 positions as scrambled-looking as random: {len(hits)} ({100*len(hits)/n:.2f}%)")
hits.sort()
for h in hits[:3]: print("example", h[:3])
# pick a distance-5 example with lowest stats and recover a move sequence by walking down the table
d5 = sorted((matches(s)+blocks(s), s) for s, v in dist.items() if v == 5)[0][1]
inv = {1:3, 2:2, 3:1}
def path_to_solved(s):
    seq = []
    while dist[s] > 0:
        for m,(f,perm) in enumerate(MOVES):
            ns = apply(s, perm)
            if dist.get(ns, 99) == dist[s]-1:
                seq.append(NAMES[m]); s = ns; break
    return seq
sol = path_to_solved(d5)
print("distance-5 example stats", matches(d5), blocks(d5), "solution:", " ".join(sol))
import json
json.dump({"d5": list(d5), "d5_solution": sol, "six": [list(hits[0][3]), hits[0][2], hits[0][0], hits[0][1]]}, open("cube_examples.json","w"))
