# Checks for the page powers-two-three.md in the folder two-and-four.
# Powers of 2 against powers of 3 in the Egyptian value of pi and the e squeeze and music and the Collatz rule.
import math
from fractions import Fraction as F

print('== 256/81')
print('256/81 =', F(256, 81), '= 2^8 / 3^4 =', F(2 ** 8, 3 ** 4), '= (4/3)^4 =', F(4, 3) ** 4, '= (16/9)^2 =', F(16, 9) ** 2, '= 4 x (8/9)^2 =', 4 * F(8, 9) ** 2)
print('256 = 2^8 = 4^4 = 16^2:', 2 ** 8 == 4 ** 4 == 16 ** 2 == 256, '  81 = 3^4 = 9^2:', 3 ** 4 == 9 ** 2 == 81)
L = 10 ** 12
pw = set()
for b in range(2, int(L ** 0.5) + 2):
    v = b * b
    while v <= L:
        pw.add(v)
        v *= b
s = sorted(pw)
print('perfect powers up to one trillion that sit next to each other:', [(s[i], s[i + 1]) for i in range(len(s) - 1) if s[i + 1] - s[i] == 1])

print('== The e squeeze pairs')
print([str(F(n + 1, n) ** n) + ' and ' + str(F(n + 1, n) ** (n + 1)) for n in (1, 2, 3, 4)])
f = lambda a: math.log(a) / a - math.log(3) / 3
lo, hi = 1.01, math.e
for _ in range(100):
    m = (lo + hi) / 2
    if f(m) < 0:
        lo = m
    else:
        hi = m
print('swap partner of 3:', round(lo, 4), '  shared value', round(lo ** 3, 4), round(3 ** lo, 4), '  e^e =', round(math.e ** math.e, 4))

print('== Music')
print('fifth x fourth =', F(3, 2) * F(4, 3), '  four fourths =', F(4, 3) ** 4, '  four fifths =', F(3, 2) ** 4, '=', float(F(3, 2) ** 4), '  product', F(4, 3) ** 4 * F(3, 2) ** 4)
print('2^8 / 3^5 =', F(256, 243), '=', round(256 / 243, 5), '  3^12 / 2^19 =', F(3 ** 12, 2 ** 19), '=', round(3 ** 12 / 2 ** 19, 5))

print('== Best fractions for the power of 2 that makes 3')
x = math.log2(3)
print('power of 2 that makes 3 =', round(x, 5))
a = []
y = x
for i in range(8):
    a.append(int(y))
    y = 1 / (y - int(y))
h0, h1, k0, k1 = 1, a[0], 0, 1
out = [(h1, k1)]
for t in a[1:]:
    h0, h1 = h1, t * h1 + h0
    k0, k1 = k1, t * k1 + k0
    out.append((h1, k1))
print(out)

print('== The prime product for pi^2/6')
primes = [p for p in range(2, 200000) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
prod = 1.0
first = []
for i, p in enumerate(primes):
    prod *= 1 / (1 - 1 / p ** 2)
    if i < 3:
        first.append(round(prod, 5))
print('first factors 4/3 and 9/8 multiply to', F(4, 3) * F(9, 8), '  running product', first, '  all primes below 200000', round(prod, 6), '  pi^2/6', round(math.pi ** 2 / 6, 6))

print('== Other pairs of numbers: when do their powers meet?')
def meet(a, b, lim=10 ** 80):
    A = set()
    v = a
    while v <= lim:
        A.add(v)
        v *= a
    v = b
    while v <= lim:
        if v in A:
            return v
        v *= b
    return None
def smallest_root(n):
    for c in range(2, n + 1):
        k = n
        while k % c == 0:
            k //= c
        if k == 1:
            return c
pairs = [(a, b, meet(a, b)) for a in range(2, 31) for b in range(a + 1, 31)]
print('pairs up to 30 whose powers meet', [(a, b, m) for a, b, m in pairs if m])
print('meet exactly when both are powers of one shared smaller number:', all((m is not None) == (smallest_root(a) == smallest_root(b)) for a, b, m in pairs))
for a, b in [(2, 5), (2, 7), (3, 5), (3, 7)]:
    best = None
    rec = []
    for y in range(1, 200):
        x = round(y * math.log(b) / math.log(a))
        r = a ** x / b ** y
        gap = abs(math.log(r))
        if best is None or gap < best:
            best = gap
            rec.append('%d^%d / %d^%d = %.5f' % (a, x, b, y, r))
    print('near misses for', a, 'and', b, ':', rec[1:6])
print('gaps: 9 - 8 =', 9 - 8, ' 27 - 25 =', 27 - 25, ' 128 - 125 =', 128 - 125, '  three thirds (5/4)^3 =', (5 / 4) ** 3, '  128/125 =', 128 / 125)

print('== Later question: do 3 to the power 12 and 2 to the power 19 ever come that close again?')
L3 = math.log2(3)
x = L3
chain = []
for _ in range(16):
    a = int(math.floor(x)); chain.append(a); x = 1 / (x - a)
print('chain of whole numbers that builds log2(3) =', L3, ':', chain)
best = 1.0
for n in range(1, 200001):
    v = n * L3
    m = round(v)
    d = v - m
    if abs(d) < best:
        best = abs(d)
        print('  record: %d fifths against %d octaves  miss %+.5f cents  ratio %.8f' % (n, m - n, 1200 * d, 2 ** d))
for N in [100, 1000, 10000]:
    hits = [n for n in range(1, N + 1) if abs(n * L3 - round(n * L3)) * 1200 < 23.46]
    print('stacks from 1 to', N, 'that land within 23.46 cents:', len(hits), ' share', round(len(hits) / N, 4), ' first ones', hits[:6])
p = 2 * 23.46 / 1200
print('share expected if landings were spread evenly', round(p, 4), '  chance of at least one in the first 12 stacks', round(1 - (1 - p) ** 12, 3))
for k in [12, 41, 53]:
    s = round(k * math.log2(1.5))
    print(k, 'equal steps: fifth =', s, 'steps =', round(1200 * s / k, 4), 'cents  pure fifth', round(1200 * math.log2(1.5), 4), '  off by', round(1200 * s / k - 1200 * math.log2(1.5), 4), 'cents')

print('== Later question: is the 41 in the tuning list the same 41 as in n x n + n + 41?')
def isp(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))
for q in [2, 3, 5, 11, 17, 41, 13, 23]:
    run = 0
    while isp(run * run + run + q):
        run += 1
    print('n x n + n + %d gives %d primes in a row   4 x %d - 1 = %d' % (q, run, q, 4 * q - 1))
print('41 = 3 x 12 + 5:', 41 == 3 * 12 + 5, '  sqrt(163) =', math.sqrt(163), '  2 x sqrt(41) =', 2 * math.sqrt(41))
for d in [11, 19, 43, 67, 163]:
    k = math.isqrt(d)
    print(d, '=', k, 'squared +', d - k * k)

print('== Later question: is the Egyptian pi as close to pi as gravity is to pi squared?')
eg = 256 / 81
g0 = 9.80665
print('256/81 sits', round(100 * (eg / math.pi - 1), 4), 'percent above pi')
print('pi squared sits', round(100 * (math.pi ** 2 / g0 - 1), 4), 'percent above standard gravity 9.80665')
def g_lat(deg):
    s = math.sin(math.radians(deg)) ** 2
    return 9.7803253359 * (1 + 0.00193185265241 * s) / math.sqrt(1 - 0.00669437999013 * s)
for deg in [0, 30, 45, 50, 60, 90]:
    print('  latitude', deg, ' sea level gravity', round(g_lat(deg), 5), '  pi squared above it by', round(100 * (math.pi ** 2 / g_lat(deg) - 1), 4), 'percent')
lo, hi = 0.0, 90.0
target = math.pi ** 2 / (eg / math.pi)
for _ in range(60):
    mid = (lo + hi) / 2
    if g_lat(mid) < target:
        lo = mid
    else:
        hi = mid
print('the two gaps match at sea level gravity', round(target, 5), 'which happens near latitude', round(lo, 2))
