import itertools, math, random, pickle
from count_layouts import layouts, points, crossing
from check_layouts import *
random.seed(5)
def polys(cuts):
    P = [[boundary(p) for p in (0.0, 1.0, 2.0)]]
    def clip(Q, A, B, s):
        f = lambda p: s * ((B[0]-A[0])*(p[1]-A[1]) - (B[1]-A[1])*(p[0]-A[0])); o = []
        for i in range(len(Q)):
            p, q = Q[i], Q[(i+1) % len(Q)]; a, b = f(p), f(q)
            if a > -1e-9: o.append(p)
            if (a > 1e-9 and b < -1e-9) or (a < -1e-9 and b > 1e-9): t = a/(a-b); o.append((p[0]+t*(q[0]-p[0]), p[1]+t*(q[1]-p[1])))
        R = []
        for p in o:
            if not R or math.dist(p, R[-1]) > 1e-8: R.append(p)
        if len(R) > 1 and math.dist(R[0], R[-1]) < 1e-8: R.pop()
        R = [R[i] for i in range(len(R)) if abs((R[i][0]-R[i-1][0])*(R[(i+1)%len(R)][1]-R[i][1])-(R[i][1]-R[i-1][1])*(R[(i+1)%len(R)][0]-R[i][0])) > 1e-12] if len(R) > 2 else []
        return R if len(R) > 2 else None
    for p, q in cuts:
        A, B = boundary(p), boundary(q); P = [z for Q in P for z in (clip(Q, A, B, 1), clip(Q, A, B, -1)) if z]
    return P
def quality(P):
    w = 9
    for Q in P:
        a = abs(sum(Q[i-1][0]*Q[i][1]-Q[i-1][1]*Q[i][0] for i in range(len(Q))))/2; per = sum(math.dist(Q[i-1], Q[i]) for i in range(len(Q))); w = min(w, a/per)
    return w
def place(marks, es, st, tries=6000):
    pts = points(3, marks); best = (-1, None)
    for _ in range(tries):
        pos = []; 
        T_ = [sorted(random.uniform(.05, .95) for _ in range(m)) for m in marks]
        for p in pts: pos.append(float(p[1]) if p[0] == 'c' else p[1] + T_[p[1]][p[2]])
        cuts = [(pos[a], pos[b]) for a, b in es]
        if st is not None:
            # chord order p1p4 p2p5 p3p6
            r = sorted(x for e in es for x in e); ch = [(r[0], r[3]), (r[1], r[4]), (r[2], r[5])]
            X = meet(*[boundary(pos[v]) for v in ch[0] + ch[2]]); A, B = boundary(pos[ch[1][0]]), boundary(pos[ch[1][1]])
            z = (B[0]-A[0])*(X[1]-A[1])-(B[1]-A[1])*(X[0]-A[0])
            if st == 'one point':
                done = False
                for far, free in ((ch[1][0], ch[1][1]), (ch[1][1], ch[1][0])):
                    if pts[free][0] == 'c': continue
                    q = second_end(pos[far], X)
                    if q is None or q == int(q) or int(q) != pts[free][1]: continue
                    trial = pos[:]; trial[free] = q
                    same = [trial[i] for i in range(len(pts)) if pts[i][0] == 'm' and pts[i][1] == int(q)]
                    if same != sorted(same): continue
                    pos = trial; done = True; break
                if not done: continue
            else:
                # X13 on the left of chord 2 (from p2 to p5) lies next to arcs p5p6.. ; the middle triangle then touches arcs p1p2 p3p4 p5p6 or the other three
                P = polys(cuts := [(pos[a], pos[b]) for a, b in es])
                if len(P) != 7: continue
                corners = [meet(*[boundary(pos[v]) for v in ch[i] + ch[j]]) for i, j in ((0, 1), (1, 2), (0, 2))]
                mid = tuple(sum(c[k] for c in corners)/3 for k in (0, 1))
                # arc p1p2 shares an edge-neighbour with the middle when the segment X12 to mid leaves arc p1p2 behind the crossing: test side of chord 3
                X12 = corners[0]; a1 = boundary(pos[r[0]]); C, D = boundary(pos[ch[2][0]]), boundary(pos[ch[2][1]])
                sg = lambda Z: (D[0]-C[0])*(Z[1]-C[1])-(D[1]-C[1])*(Z[0]-C[0])
                vertex_type = sg(X12)*sg(a1) > 0      # crossing of cuts 1 and 2 lies on the same side of cut 3 as arc p1p2: that arc's piece only touches a corner of the middle triangle
                edge_arcs = frozenset([frozenset((r[i], r[(i+1) % 6])) for i in ((1, 3, 5) if vertex_type else (0, 2, 4))])
                if edge_arcs != st: continue
        cuts = [(pos[a], pos[b]) for a, b in es]
        P = polys(cuts); w = quality(P)
        if w > best[0]: best = (w, cuts, P)
    return best
if __name__ == "__main__":
    out = {}
    for k in (1, 2, 3):
        L = layouts(3, k); R = {}
        for key, (m, es, st) in L.items(): R[key] = place(m, es, st, 9000)
        bad = [key for key in R if R[key][1] is None]
        print(k, "cuts: layouts", len(L), " drawn", len(L) - len(bad), " not drawn", bad)
        groups = []
        for key, v in R.items():
            if v[1] is None: continue
            G = network([tuple(sorted(c)) for c in v[1]])
            for g in groups:
                if nx.is_isomorphic(G, g[0], node_match=nm, edge_match=em): g[1].append(key); break
            else: groups.append((G, [key]))
        print("   networks", len(groups)); [print("   same network:", g[1]) for g in groups if len(g[1]) > 1]
        out[k] = [(L[key], v) for key, v in R.items()]
    pickle.dump(out, open("realized.pkl", "wb"))
