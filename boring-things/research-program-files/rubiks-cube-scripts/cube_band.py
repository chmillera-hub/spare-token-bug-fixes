exec(open("cube_look.py").read().split("rng = random.Random(7)")[0])
import random, statistics, json
rng = random.Random(3)
def rand_state(k=200):
    st = SOLVED
    for _ in range(k): st = apply(st, MOVES[rng.randrange(18)][1])
    return st
R = [rand_state() for _ in range(5000)]
mm = [matches(s) for s in R]; bb = [blocks(s) for s in R]
m_mu, m_sd = statistics.mean(mm), statistics.pstdev(mm)
b_mu, b_sd = statistics.mean(bb), statistics.pstdev(bb)
print(f"random cubes: matching {m_mu:.2f} sd {m_sd:.2f}; neighbor pairs {b_mu:.2f} sd {b_sd:.2f}")
inband = lambda s: abs(matches(s)-m_mu) <= m_sd and abs(blocks(s)-b_mu) <= b_sd
print("share of random cubes inside the typical band:", round(sum(map(inband, R))/len(R),3))
for d in (4, 5):
    pos = [s for s, v in dist.items() if v == d]
    k = sum(map(inband, pos))
    print(f"distance {d}: {k} of {len(pos)} positions sit inside the typical random band ({100*k/len(pos):.2f}%)")
# pick a distance-5 example closest to the random means
pos5 = [s for s, v in dist.items() if v == 5]
best = min(pos5, key=lambda s: abs(matches(s)-m_mu)/m_sd + abs(blocks(s)-b_mu)/b_sd)
def path_to_solved(s):
    seq = []
    while dist[s] > 0:
        for m,(f,perm) in enumerate(MOVES):
            ns = apply(s, perm)
            if dist.get(ns, 99) == dist[s]-1:
                seq.append(NAMES[m]); s = ns; break
    return seq
sol = path_to_solved(best)
inv = lambda t: t[0] if t.endswith("2") and False else (t[0]+"'" if len(t)==1 else (t[0] if t.endswith("'") else t))
scr = [inv(t) for t in reversed(sol)]
chk = SOLVED
for t in scr: chk = apply(chk, MOVES[NAMES.index(t)][1])
print("distance-5 typical-looking example: matching", matches(best), "pairs", blocks(best), "scramble:", " ".join(scr), "solve:", " ".join(sol), "scramble reproduces:", chk == best)
rnd = min(R, key=lambda s: abs(matches(s)-m_mu)/m_sd + abs(blocks(s)-b_mu)/b_sd)
print("random example: matching", matches(rnd), "pairs", blocks(rnd))
def seq_apply(s):
    st = SOLVED
    for tok in s.split(): st = apply(st, MOVES[NAMES.index(tok)][1])
    return st
sf = seq_apply("R L U2 F U' D F2 R2 B2 L U2 F' B' U R2 D F2 U R2 U")
cb = seq_apply("R2 L2 U2 D2 F2 B2")
json.dump({"stickers": [[list(p), list(n)] for p, n in stickers], "five": list(best), "five_scramble": scr, "random": list(rnd), "superflip": list(sf), "checker": list(cb)}, open("nets.json","w"))
