import sys, math, json
import numpy as np
from matplotlib.path import Path
from scipy import ndimage
sys.argv = [sys.argv[0]]
from polygons import run, start, verts, overlap

def coverage(n, orient, stages=5, res=1400):
    st = run(n, orient, stages)
    shapes0 = start(n, orient)
    R0 = shapes0[0][1]
    V0 = [verts(n, x, R, orient) for x, R in shapes0]
    # touching height: highest y where the two start shapes are closest -> scan
    ys = np.linspace(0, 2*R0*1.05, 4000)
    def width_at(poly, y, side):
        xs = []
        m = len(poly)
        for i in range(m):
            (x1, y1), (x2, y2) = poly[i], poly[(i+1) % m]
            if (y1 - y)*(y2 - y) <= 0 and y1 != y2:
                xs.append(x1 + (y - y1)*(x2 - x1)/(y2 - y1))
        return (max(xs) if side == 'R' else min(xs)) if xs else None
    gaps = []
    for y in ys:
        a = width_at(V0[0], y, 'R'); b = width_at(V0[1], y, 'L')
        if a is not None and b is not None: gaps.append((b - a, y))
    ytop = min(g for g in gaps)[1]
    H = ytop
    nx, ny = res, max(50, int(res*H))
    X, Y = np.meshgrid((np.arange(nx)+0.5)/nx, (np.arange(ny)+0.5)/ny*H)
    pts = np.column_stack([X.ravel(), Y.ravel()])
    inside0 = np.zeros(len(pts), bool)
    for v in V0: inside0 |= Path(v).contains_points(pts, radius=1e-9)
    # gap = outside the two start shapes and connected to the bottom row
    free = (~inside0).reshape(ny, nx)
    lab, _ = ndimage.label(free)
    bottom_labels = set(lab[0][free[0]].tolist())
    gap = np.isin(lab, list(bottom_labels))
    total = gap.sum()
    out = []
    covered = np.zeros(len(pts), bool)
    for s, new in enumerate(st, 1):
        for x, R in new:
            covered |= Path(verts(n, x, R, orient)).contains_points(pts, radius=1e-9)
        cov = covered.reshape(ny, nx) & gap
        left = gap & ~cov
        lab2, _ = ndimage.label(left)
        reach = set(lab2[0][left[0]].tolist()) - {0}
        reachable = np.isin(lab2, list(reach)) & left
        out.append((s, cov.sum()/total, (left & ~reachable).sum()/total, reachable.sum()/total))
    return H, out

if __name__ == "__main__":
    res = {}
    for n in [3, 4, 5, 6, 8, 12, 48]:
        H, out = coverage(n, 'corner')
        res[n] = out
        print("corner", n, "gap height", round(H, 4), " ".join(f"s{s}:filled={c:.3f},holes={h:.3f},open={r:.3f}" for s, c, h, r in out), flush=True)
    json.dump(res, open("coverage.json", "w"))
