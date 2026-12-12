"""Checks for the page data-experiments/tower-findings.md: towers of powers whose base and height follow the same
counting number n and the ceiling base e^(1/e) and the averaged logarithm recipe and the inner and outer polygon
and polyhedron misses for a circle and a ball."""
from mpmath import mp, mpf, e, exp, root, log, sin, tan, pi
mp.dps = 30
c = exp(1/e)
def tower(a, n):
    y = a
    for _ in range(n-1): y = a**y
    return y
print('ceiling base e^(1/e) =', mp.nstr(c, 10))
print('--- base n/(n-1) with height n')
for n in [2,3,4,5,6,10,20,100,1000,10000]:
    print(n, mp.nstr(tower(mpf(n)/(n-1), n), 10))
print('--- base n/(n-1) + 0.444668 with height n: level where the tower first passes 50')
for n in [5,6,8,10,100,1000,10000,100000]:
    a = mpf(n)/(n-1) + c - 1; y = a; esc = None
    for k in range(n-1):
        y = a**y
        if y > 50: esc = k+2; break
    print(n, 'value' if esc is None else 'passes 50 at level', mp.nstr(y,8) if esc is None else esc)
print('--- base exactly e^(1/e): gap to e times height')
for n in [100,1000,10000,100000]:
    g = e - tower(c, n); print(n, mp.nstr(g, 6), mp.nstr(g*n, 6))
print('--- base e^(1/e) - 1/(n-1) and base 1 + 0.444668 (n-1)/n')
for n in [10,100,1000,100000]:
    print(n, mp.nstr(tower(c - mpf(1)/(n-1), n), 8), mp.nstr(tower(1 + (c-1)*mpf(n-1)/n, n), 8))
print('--- logarithm recipes with 10000th roots')
for x in (2, 10):
    one = 10000*(root(mpf(x),10000) - 1)
    mirror = 5000*(root(mpf(x),10000) - root(1/mpf(x),10000))
    print(x, 'one sided', mp.nstr(one, 12), 'averaged', mp.nstr(mirror, 12), 'true', mp.nstr(log(x), 12))
print('--- circle of radius 1: inner and outer polygon area misses')
for n in [3,4,6,8,96,1000]:
    i = n*sin(2*pi/n)/2; o = n*tan(pi/n)
    print(n, 'ratio', mp.nstr((pi-i)/(o-pi), 6), 'plain average miss', mp.nstr((i+o)/2-pi, 4), 'one inner plus two outer miss', mp.nstr((i+2*o)/3-pi, 4))
