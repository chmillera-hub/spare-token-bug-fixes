# Checks for the page powers-finding.md in the folder mobius-strip-picture-of-physics.
# Explores powers of 2 and powers of 3 inside twisted bands and knots on a donut surface.
import math
import numpy as np

print('== Squares against cubes (flat area against solid volume)')
squares = {n * n for n in range(1, 2000)}
both = sorted(n ** 3 for n in range(1, 160) if n ** 3 in squares)
print('numbers up to 4 million that are both a square and a cube:', both)
print('they are the sixth powers:', [n ** 6 for n in range(1, 13)])

print('== Powers of 2 against powers of 3')
p2 = {2 ** a for a in range(0, 200)}
print('shared values other than 1 up to 2 to the power 200:', sorted(v for v in (3 ** b for b in range(1, 130)) if v in p2))
print('2 cubed =', 2 ** 3, ' 3 squared =', 3 ** 2)

print('== Cutting a Mobius strip lengthwise into k equal strips')
# after one lap a point at height x across the strip lands at height -x
# strip i (counted from one edge) lands on strip k - 1 - i
for k in range(2, 9):
    seen = set()
    loops = []
    for i in range(k):
        if i in seen:
            continue
        j = k - 1 - i
        seen.add(i)
        seen.add(j)
        loops.append(1 if i == j else 2)
    print('k', k, ' loops', len(loops), ' laps of each loop', sorted(loops))

print('== The edge of a band with n half twists')
def edge_pieces(n, steps=4000):
    # follow the edge point at height +1 around the band; after one lap a band with n half twists
    # turns the cross line by n x 180 degrees so height +1 lands on height (-1) to the power n
    h = 1
    laps = 0
    while True:
        h = h * (-1) ** n
        laps += 1
        if h == 1:
            break
    return 2 // laps, laps
for n in range(1, 10):
    pieces, laps = edge_pieces(n)
    print('half twists', n, ' edge pieces', pieces, ' laps around the band for each edge piece', laps)

print('== Curves on a donut that wind p times one way and q times the other')
def pieces_by_tracing(p, q, grid=None):
    # trace the straight line of slope q/p on the square that wraps into a donut surface
    # count how many separate closed loops the full set of p x q strands forms
    starts = set(range(p))
    count = 0
    while starts:
        s = starts.pop()
        count += 1
        x = s
        while True:
            x = (x + q) % p
            if x == s:
                break
            starts.discard(x)
    return count
for p, q in [(2, 3), (4, 3), (2, 9), (8, 3), (4, 9), (8, 27), (4, 6), (6, 9), (2, 4), (3, 9)]:
    pcs = pieces_by_tracing(p, q)
    cross = min(p * (q - 1), q * (p - 1)) if math.gcd(p, q) == 1 else None
    print('wind', p, 'and', q, ' separate loops', pcs, ' biggest shared factor', math.gcd(p, q), ' fewest crossings of the knot' if cross else '', cross if cross else '')
print('every pair 2^a and 3^b for a from 1 to 8 and b from 1 to 6 gives one loop:', all(pieces_by_tracing(2 ** a, 3 ** b) == 1 for a in range(1, 9) for b in range(1, 7)))

print('== Near closings of a 2-fold rule against a 3-fold rule')
best = None
for k in range(1, 320):
    m = round(k * math.log2(3))
    gap = abs(2 ** m / 3 ** k - 1)
    if best is None or gap < best:
        best = gap
        print('2^%d against 3^%d  leftover %.6f' % (m, k, 2 ** m / 3 ** k))
