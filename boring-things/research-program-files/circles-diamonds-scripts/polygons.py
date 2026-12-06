"""Pack regular polygons along the number line between 0 and 1 by the squeeze rule:
two equal polygons stand at 0 and 1 touching each other and each new polygon is the biggest
copy that fits in a gap between two neighbors while touching the line at its landing spot.
orientation 'corner' = one corner points straight down onto the line (the diamond case for squares)
orientation 'side'   = one flat side rests on the line (landing spot = middle of that side)
"""
import math, sys
from fractions import Fraction

def verts(n, x, R, orient):
    if orient == 'corner':
        a0 = -math.pi/2; cy = R
    else:
        a0 = -math.pi/2 + math.pi/n; cy = R*math.cos(math.pi/n)
    return [(x + R*math.cos(a0 + 2*math.pi*k/n), cy + R*math.sin(a0 + 2*math.pi*k/n)) for k in range(n)]

def overlap(P, Q, eps=1e-12):
    for poly in (P, Q):
        m = len(poly)
        for i in range(m):
            x1, y1 = poly[i]; x2, y2 = poly[(i+1) % m]
            nx, ny = y2 - y1, x1 - x2
            a = [nx*px + ny*py for px, py in P]; b = [nx*px + ny*py for px, py in Q]
            if max(a) <= min(b) + eps*abs(max(a)+1) or max(b) <= min(a) + eps*abs(max(b)+1):
                return False
    return True

def maxR(n, x, other, orient, hi):
    lo = 0.0
    if not overlap(verts(n, x, hi, orient), other): return hi
    for _ in range(60):
        mid = (lo+hi)/2
        if overlap(verts(n, x, mid, orient), other): hi = mid
        else: lo = mid
    return lo

def fill_gap(n, A, B, orient):
    (xa, Ra), (xb, Rb) = A, B
    PA, PB = verts(n, xa, Ra, orient), verts(n, xb, Rb, orient)
    cap = (xb - xa)
    lo, hi = xa, xb
    for _ in range(60):
        x = (lo+hi)/2
        rl = maxR(n, x, PA, orient, cap); rr = maxR(n, x, PB, orient, cap)
        if rl < rr: lo = x
        else: hi = x
    x = (lo+hi)/2
    return (x, min(maxR(n, x, PA, orient, cap), maxR(n, x, PB, orient, cap)))

def start(n, orient):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo+hi)/2
        if overlap(verts(n, 0, mid, orient), verts(n, 1, mid, orient)): hi = mid
        else: lo = mid
    return [(0.0, lo), (1.0, lo)]

def run(n, orient, stages):
    row = start(n, orient); out = []
    for s in range(stages):
        new = []; nr = [row[0]]
        for A, B in zip(row, row[1:]):
            C = fill_gap(n, A, B, orient); new.append(C); nr += [C, B]
        row = nr; out.append(new)
    return out

if __name__ == "__main__":
    stages = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for orient in ('corner', 'side'):
        for n in list(range(3, 13)) + [16, 24, 48, 96]:
            st = run(n, orient, stages)
            def show(v):
                f = Fraction(v).limit_denominator(64)
                return f"{v:.4f}" + (f"={f}" if abs(float(f)-v) < 1e-7 else "")
            print(orient, n, " | ".join(" ".join(show(x) for x, R in s) for s in st))
