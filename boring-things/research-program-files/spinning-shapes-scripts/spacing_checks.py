"""Checks for the number list spacing in the flat paper tab of spinning-shapes.html.
Each number in a list says how many units the moving shape travels before the next imprint.
One trip around the small circle holds 360 units. A list stops at 500 imprints or when a number passes 5000.
Needs Python 3 and mpmath."""
import mpmath as m
from collections import Counter
m.mp.dps = 2120
D = {k: m.nstr(v, 2110, strip_zeros=False).replace('.', '')[:2050] for k, v in
     {'pi': m.pi, 'e': m.e, 'root2': m.sqrt(2), 'golden': (1 + m.sqrt(5)) / 2}.items()}
def frac(den, n):
    r, out = 1, ''
    for _ in range(n): r *= 10; out += str(r // den); r %= den
    return out
D['f7'] = frac(7, 2050); D['f13'] = frac(13, 2050); D['f81'] = frac(81, 2050)
# the program draws random digits with ordinary browser numbers (64 bit floating point)
# so the same arithmetic is done here with Python floats to match the program digit for digit
x, s = 12345.0, ''
for _ in range(2050):
    x = (x * 1103515245.0 + 12345.0) % 2147483648.0; s += str(int(x / 2147483648.0 * 10))
D['random'] = s
def steps(key, maxN=500, cap=5000):
    out = []
    def push(v):
        if v > cap or len(out) >= maxN: return False
        out.append(v); return True
    if key in D:
        for ch in D[key]:
            if not push(int(ch)): break
        return out
    if key == 'prime':
        n = 2
        while True:
            if all(n % q for q in range(2, int(n ** 0.5) + 1)):
                if not push(n): break
            n += 1
        return out
    if key == 'fib':
        a, b = 1, 1
        while push(a): a, b = b, a + b
        return out
    if key == 'pow2':
        a = 1
        while push(a): a *= 2
        return out
    n = 1
    while True:
        v = {'count': n, 'odd': 2 * n - 1, 'tri': n * (n + 1) // 2, 'sq': n * n, 'cube': n ** 3}[key]
        if not push(v): break
        n += 1
    return out
def spots(st, U=360):
    p, S = 0, set()
    for v in st: p += v; S.add(p % U)
    return len(S), p
for key in ['pi', 'e', 'root2', 'golden', 'random', 'f7', 'f13', 'f81', 'count', 'odd', 'tri', 'sq', 'cube', 'prime', 'fib', 'pow2']:
    st = steps(key); sp, tot = spots(st)
    print(key, 'imprints', len(st), 'spots', sp, 'of 360', 'units traveled', tot)
print('pi with 2000 imprints fills', spots(steps('pi', 2000))[0])
print('== spots ever reached by endless lists (long runs) ==')
def ever(gen, n):
    p, S = 0, set()
    for v in gen(n): p += v; S.add(p % 360)
    return len(S)
print('odd numbers', ever(lambda n: (2 * k - 1 for k in range(1, n)), 200000))
print('square numbers', ever(lambda n: (k * k for k in range(1, n)), 100000))
print('counting numbers', ever(lambda n: range(1, n), 100000))
print('1/7 digits', ever(lambda n: (int(c) for c in '142857' * n), 20000))
print('== the lonely circle in the square numbers drawing (100 imprints) ==')
Sq = [n * (n + 1) * (2 * n + 1) // 6 for n in range(1, 101)]
r = [v % 360 for v in Sq]
print('imprint 85 total', Sq[84], 'trips', Sq[84] // 360, 'spot', r[84])
print('imprints at spot 230', [n for n in range(1, 101) if r[n - 1] == 230], 'at 270', [n for n in range(1, 101) if r[n - 1] == 270])
print('spots between 231 and 254 ever reached and first imprint',
      {s: next(n for n in range(1, 5000) if (n * (n + 1) * (2 * n + 1) // 6) % 360 == s) for s in range(231, 255)
       if any((n * (n + 1) * (2 * n + 1) // 6) % 360 == s for n in range(1, 2161))})
print('remainders of running totals of squares after dividing by 5 for n = 1 to 10', [S % 5 for S in [n * (n + 1) * (2 * n + 1) // 6 for n in range(1, 11)]])
P = None
for k in range(1, 5000):
    if all((n * (n + 1) * (2 * n + 1) // 6) % 360 == ((n + k) * (n + k + 1) * (2 * n + 2 * k + 1) // 6) % 360 for n in range(1, 3000)):
        P = k; break
print('cycle length of the spots', P)
c = Counter((n * (n + 1) * (2 * n + 1) // 6) % 360 for n in range(1, P + 1))
print('hits in one full cycle: spot 255', c[255], 'spot 105', c[105], 'most', max(c.values()), 'least', min(c.values()), 'spots', len(c))
print('mirror symmetric', all(c[s] == c[(360 - s) % 360] for s in range(360)))
