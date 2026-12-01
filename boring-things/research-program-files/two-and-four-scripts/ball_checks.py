# Checks for the page ball-findings.md in the folder two-and-four.
# Balls and circles inside boxes: the share a ball fills in each dimension and the rule that climbs two dimensions at a time
# and filling the gaps with the biggest sphere or the biggest cube that fits each time and the staircase leftover 0.5772.
# Needs numpy and scipy and mpmath. The gap filling part takes several minutes.
import math
import numpy as np
import mpmath
from scipy import ndimage
pi = math.pi

print('== Share of its box that a ball fills in each dimension (ball touching every wall)')
share = {0: 1.0, 1: 1.0}
for d in range(2, 9):
    share[d] = pi / (2 * d) * share[d - 2]
for d in range(1, 9):
    exact = mpmath.pi ** (d / 2) / mpmath.gamma(d / 2 + 1) / 2 ** d
    print('dimension', d, ' share', round(share[d], 6), '  from the volume formula', mpmath.nstr(exact, 7), '  pi/(2 x d) step', round(pi / (2 * d), 6) if d >= 2 else '-')
print('pi/4 =', pi / 4, '  pi/6 =', pi / 6, '  pi^2/32 =', pi ** 2 / 32, '  pi^2/60 =', pi ** 2 / 60, '  pi^3/384 =', pi ** 3 / 384, '  pi^2/60 x 10 =', pi ** 2 / 6)

print('== Equal pieces')
print('straight grid of circles', pi / 4, '  honeycomb circles pi/(2 sqrt3)', pi / (2 * math.sqrt(3)))
print('straight grid of balls', pi / 6, '  best stacking of balls pi/(3 sqrt2)', pi / (3 * math.sqrt(2)))

print('== First pieces after the big ball (exact)')
r = (2 - math.sqrt(3)) / 2
print('corner ball radius', r, '  8 corner balls add', 8 * 4 / 3 * pi * r ** 3, '  total', pi / 6 + 8 * 4 / 3 * pi * r ** 3)
s = 0.5 - 1 / (2 * math.sqrt(3))
print('corner cube side', s, '  8 corner cubes add', 8 * s ** 3, '  total', pi / 6 + 8 * s ** 3)

print('== Staircase 1 + 1/2 + ... + 1/n against the smooth area ln n')
for n in [10, 100, 1000, 10 ** 6]:
    print('n =', n, '  staircase minus smooth', round(sum(1 / k for k in range(1, n + 1)) - math.log(n), 7))
print('first slivers', [round(1 / k - math.log(1 + 1 / k), 4) for k in range(1, 6)], '  all slivers up to one million', round(sum(1 / k - math.log(1 + 1 / k) for k in range(1, 10 ** 6)), 7), '  constant', mpmath.nstr(mpmath.euler, 10))
for R in [100, 1000, 3000]:
    c = np.arange(-R, R + 1, dtype=float)
    X, Y = np.meshgrid(c, c)
    r2 = X * X + Y * Y
    m = (r2 > 0) & (r2 <= R * R)
    print('lamps within a circle of reach', R, ': light minus 2 pi ln R =', round(float(np.sum(1 / r2[m]) - 2 * pi * math.log(R)), 4))

print('== Filling the gaps with the biggest sphere or the biggest cube that fits each time (cube built from 160 x 160 x 160 small blocks)')
N = 160
c = (np.arange(N) + 0.5) / N
X, Y, Z = np.meshgrid(c, c, c, indexing='ij')
marks = [9, 25, 50, 100, 200, 400, 800]
for kind in ['spheres', 'cubes']:
    filled = ((X - 0.5) ** 2 + (Y - 0.5) ** 2 + (Z - 0.5) ** 2) <= 0.25
    out = [(1, round(100 * filled.mean(), 2))]
    for step in range(2, max(marks) + 1):
        pad = np.pad(~filled, 1, constant_values=False)
        if kind == 'spheres':
            dist = ndimage.distance_transform_edt(pad)[1:-1, 1:-1, 1:-1]
            i = np.unravel_index(np.argmax(dist), dist.shape)
            rr = dist[i] / N
            filled |= ((X - c[i[0]]) ** 2 + (Y - c[i[1]]) ** 2 + (Z - c[i[2]]) ** 2) <= rr * rr
        else:
            dist = ndimage.distance_transform_cdt(pad, metric='chessboard')[1:-1, 1:-1, 1:-1]
            i = np.unravel_index(np.argmax(dist), dist.shape)
            h = int(dist[i]) - 1
            filled[max(i[0] - h, 0):i[0] + h + 1, max(i[1] - h, 0):i[1] + h + 1, max(i[2] - h, 0):i[2] + h + 1] = True
        if step in marks:
            out.append((step, round(100 * filled.mean(), 2)))
    print(kind, ' pieces and percent filled:', out)
    gaps = [100 - p for _, p in out[3:]]
    print('   empty space kept after each doubling from 50 pieces on:', [round(gaps[k + 1] / gaps[k], 3) for k in range(len(gaps) - 1)])
