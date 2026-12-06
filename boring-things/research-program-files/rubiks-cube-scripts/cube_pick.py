exec(open("cube_band.py").read().split("# pick a distance-5 example")[0])
# face grids for repeated row/column detection
faces = {}
for k,(p,n) in enumerate(stickers):
    faces.setdefault(n, []).append(k)
def face_grid(st, n):
    ks = faces[n]
    i = [a for a in range(3) if n[a] != 0][0]; o = [a for a in range(3) if a != i]
    g = {}
    for k in ks:
        p = stickers[k][0]; g[(p[o[0]], p[o[1]])] = st[k]
    return [[g[(a,b)] for b in (-1,0,1)] for a in (-1,0,1)]
def repeats(st):
    r = 0
    for n in faces:
        g = face_grid(st, n)
        rows = [tuple(x) for x in g]; cols = [tuple(g[a][b] for a in range(3)) for b in range(3)]
        r += len(rows) - len(set(rows)) + len(cols) - len(set(cols))
    return r
rr = [repeats(s) for s in R]
print("random cubes: average repeated rows or columns", round(sum(rr)/len(rr),2), "share with zero", round(sum(x==0 for x in rr)/len(rr),3))
pos5 = [s for s, v in dist.items() if v == 5 and inband(s)]
zero = [s for s in pos5 if repeats(s) == 0]
print("distance-5 in-band positions:", len(pos5), "with zero repeated rows or columns:", len(zero))
best = min(zero or pos5, key=lambda s: abs(matches(s)-m_mu)/m_sd + abs(blocks(s)-b_mu)/b_sd)
def path_to_solved(s):
    seq = []
    while dist[s] > 0:
        for m,(f,perm) in enumerate(MOVES):
            ns = apply(s, perm)
            if dist.get(ns, 99) == dist[s]-1:
                seq.append(NAMES[m]); s = ns; break
    return seq
sol = path_to_solved(best)
inv = lambda t: (t[0]+"'" if len(t)==1 else (t[0] if t.endswith("'") else t))
scr = [inv(t) for t in reversed(sol)]
chk = SOLVED
for t in scr: chk = apply(chk, MOVES[NAMES.index(t)][1])
print("chosen: matching", matches(best), "pairs", blocks(best), "repeats", repeats(best), "scramble:", " ".join(scr), "solve:", " ".join(sol), "reproduces:", chk == best)
d = json.load(open("nets.json")); d["five"] = list(best); d["five_scramble"] = scr; d["five_solve"] = sol
json.dump(d, open("nets.json","w"))
