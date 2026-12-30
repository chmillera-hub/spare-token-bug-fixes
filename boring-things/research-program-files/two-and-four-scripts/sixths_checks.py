# Checks for the page pi-squared-sixths.md in the folder two-and-four.
# pi squared divided by 6 and the primes and the zeta function at 3/2 and 1/2 and the count of terms that fill each sixth.
# Needs mpmath.
import math
import mpmath as mp
pi = math.pi
P = pi ** 2 / 6

print('== The shrinking squares and the square cut in six')
print('squares with sides 1 1/2 1/3 ... total area', round(sum(1 / n ** 2 for n in range(1, 10 ** 6)), 6), '  pi^2/6 =', round(P, 6), '  pi^2 =', round(pi ** 2, 4))

print('== Primes')
print('chance a prime does not divide both of two random numbers: 2 ->', 1 - 1 / 4, ' 3 ->', round(1 - 1 / 9, 4), ' product over every prime = 6/pi^2 =', round(6 / pi ** 2, 5))
N = 2000
vis = sum(1 for x in range(1, N + 1) for y in range(1, N + 1) if math.gcd(x, y) == 1)
print('orchard of 2000 by 2000 trees: share visible from the corner', round(vis / N ** 2, 5))
M = 10 ** 6
sf = [1] * (M + 1)
for p in range(2, int(M ** 0.5) + 1):
    for k in range(p * p, M + 1, p * p):
        sf[k] = 0
print('share of numbers up to one million with no repeated prime factor', round((sum(sf) - 1) / M, 6))

print('== The 6 from the sine wave')
x = 1e-4
print('(sin(pi x)/(pi x) - 1)/x^2 at x = 0.0001:', round((math.sin(pi * x) / (pi * x) - 1) / x ** 2, 6), '  -pi^2/6 =', round(-P, 6))
print('radius of a circle with area pi^2/6', round(math.sqrt(pi / 6), 4), '  radius of a circle with area pi^2', round(math.sqrt(pi), 4))

print('== The zeta function at 3/2 and 1/2 and the mirror pairs')
mp.mp.dps = 20
print('zeta(3/2) =', mp.nstr(mp.zeta(1.5), 8), '  zeta(1/2) =', mp.nstr(mp.zeta(0.5), 8), '  zeta(-1/2) =', mp.nstr(mp.zeta(-0.5), 8), '  -zeta(3/2)/(4 pi) =', mp.nstr(-mp.zeta(1.5) / (4 * mp.pi), 8))
print('zeta(-1) =', mp.nstr(mp.zeta(-1), 8), '  -zeta(2)/(2 pi^2) =', mp.nstr(-mp.zeta(2) / (2 * mp.pi ** 2), 8))
print('first two prime factors at the power 2: 4/3 x 9/8 =', (4 / 3) * (9 / 8))
sv = bytearray([1]) * (M + 1)
sv[0] = sv[1] = 0
for i in range(2, int(M ** 0.5) + 1):
    if sv[i]:
        sv[i * i::i] = bytearray(len(sv[i * i::i]))
pr = 1.0
marks = {}
for p in range(2, M + 1):
    if sv[p]:
        pr *= 1 / (1 - p ** -1.5)
        if p in (2, 3, 5, 997, 999983):
            marks[p] = round(pr, 4)
print('prime product at the power 3/2 after the primes up to', marks)
print('sums of 1/square root of n after 10 and 100 and 10000 terms', [round(sum(1 / k ** 0.5 for k in range(1, n + 1)), 3) for n in (10, 100, 10000)])
print('factorial of one half', mp.nstr(mp.gamma(1.5), 8), '  square root of pi / 2', mp.nstr(mp.sqrt(mp.pi) / 2, 8))

print('== Terms needed to fill each sixth of the piece pi^2/6')
s = 0
n = 0
for k in range(1, 6):
    while s < k * P / 6:
        n += 1
        s += 1 / n ** 2
    print('sixth', k, 'filled after term', n, '  running total', round(s, 4), '  needed', round(k * P / 6, 4))
for target in [0.9, 0.99, 0.999]:
    s = 0
    n = 0
    while s < target * P:
        n += 1
        s += 1 / n ** 2
    print('share', target, 'of the piece reached after', n, 'terms')
print('== Squares six times bigger fill all six pieces of the pi^2 square')
S = 0
n = 0
for k in range(1, 6):
    while S < k * P:
        n += 1
        S += 6 / n ** 2
    print('piece', k, 'filled after term', n)
for Nn in [4, 10, 100, 1000]:
    T = sum(6 / m ** 2 for m in range(1, Nn + 1))
    print('after', Nn, 'terms the sixth piece is', round(100 * (1 - (pi ** 2 - T) / P), 2), 'percent full   empty part', round(pi ** 2 - T, 4), '  6/n =', round(6 / Nn, 4))
print('first square covers', round(6 / P, 2), 'pieces')
print('squares with sides 2 divided by each odd number used twice:', round(2 * sum((2 / (2 * k + 1)) ** 2 for k in range(10 ** 6)), 5), '  pi^2 =', round(pi ** 2, 5))

print('== pi^2/6 written as pi^2/8 x 4/3')
odd = sum(1 / n ** 2 for n in range(1, M, 2))
even = sum(1 / n ** 2 for n in range(2, M, 2))
print('odd squares', round(odd, 6), ' pi^2/8', round(pi ** 2 / 8, 6), '  even squares', round(even, 6), ' pi^2/24', round(pi ** 2 / 24, 6), '  even share', round(even / (odd + even), 6))
print('layers of halving', [round(pi ** 2 / 8 / 4 ** k, 4) for k in range(4)], '  odd x 4/3 =', round(pi ** 2 / 8 * 4 / 3, 6))
print('right triangle with both short sides pi/2 has area', round((pi / 2) ** 2 / 2, 6))
for x0 in (0.0, 1.0):
    v = pi / 2 - (4 / pi) * sum(math.cos(n * x0) / n ** 2 for n in range(1, 200001, 2))
    print('zigzag rebuilt from 100000 odd waves at', x0, ':', round(v, 7))
no23 = sum(1 / n ** 2 for n in range(1, M) if n % 2 and n % 3)
no235 = sum(1 / n ** 2 for n in range(1, M) if n % 2 and n % 3 and n % 5)
print('squares with no factor 2 or 3', round(no23, 5), ' pi^2/9', round(pi ** 2 / 9, 5), '  no factor 2 or 3 or 5', round(no235, 5), ' pi^2/9 x 24/25', round(pi ** 2 / 9 * 24 / 25, 5))

print('== The factorials in the sine wave and the even sums')
s = 0.0
parts = []
for k in range(6):
    s += (-1) ** k / math.factorial(2 * k + 1)
    parts.append(round(s, 6))
print('sine of 1 built term by term', parts, '  sine of 1 =', round(math.sin(1), 6))
for p, d in [(2, 6), (4, 90), (6, 945), (8, 9450), (10, 93555)]:
    print('sum of 1/n^%d =' % p, round(sum(1 / n ** p for n in range(1, M)), 7), '  pi^%d/%d =' % (p, d), round(pi ** p / d, 7))
print('pairs identity (pi^2/6)^2 - 2 pi^4/120 =', round((pi ** 2 / 6) ** 2 - 2 * pi ** 4 / 120, 7), '  1/36 - 1/60 = 1/90')
from fractions import Fraction
Bn = [Fraction(1)]
for mm in range(1, 11):
    Bn.append(-sum(math.comb(mm + 1, k) * Bn[k] for k in range(mm)) / Fraction(mm + 1))
print('power-sum fractions', [str(Bn[k]) for k in (2, 4, 6, 8, 10)])
for k, b in enumerate([Bn[2], Bn[4], Bn[6]], start=1):
    print('size x (2 pi)^%d / (2 x %d!) =' % (2 * k, 2 * k), round(abs(float(b)) * (2 * pi) ** (2 * k) / (2 * math.factorial(2 * k)), 7))
print('-1/12 = -(1/6)/2 =', -(1 / 6) / 2)

print('== Later question: how are the zeta function at -3 and at 3 related?')
mp.mp.dps = 25
def mirror(s):
    # the mirror rule: zeta(1 - s) = 2 x (2 pi)^(-s) x cos(pi s / 2) x (factorial of s - 1) x zeta(s)
    return 2 * (2 * mp.pi) ** (-s) * mp.cos(mp.pi * s / 2) * mp.gamma(s) * mp.zeta(s)
for s in [2, 3, 4, 5, 6]:
    w = int(round(float(mp.cos(mp.pi * s / 2))))
    print('s =', s, ' zeta(s) =', mp.nstr(mp.zeta(s), 10), '  wave factor', w, '  mirror gives zeta(1 - s) =', mp.nstr(mirror(s), 10, min_fixed=-30, max_fixed=30) if w else 0, '  direct zeta(1 - s) =', mp.nstr(mp.zeta(1 - s), 10))
print('1/zeta(3) =', mp.nstr(1 / mp.zeta(3), 8), ' (share of trees seen from a tree spot in a cube-shaped grid)   zeta(3)/pi^3 =', mp.nstr(mp.zeta(3) / mp.pi ** 3, 10))

print('== Later question: do the odd zeta steps follow the cycle of i?')
for k in range(1, 9):
    print('i to the power', k, '=', complex(1j ** k), '  wave factor (part with no i) =', round((1j ** k).real))
import numpy as np
Ng = 300
c = np.arange(-Ng, Ng + 1)
X, Y = np.meshgrid(c, c)
keep = (X != 0) | (Y != 0)
Zs = (X + 1j * Y)[keep].astype(complex)
for k in [3, 4, 5, 6, 8, 10, 12]:
    print('square grid within', Ng, 'steps: sum of 1/(tree position)^%d =' % k, np.round(np.sum(1 / Zs ** k), 7))
w6 = np.exp(1j * np.pi / 3)
Zt = (X + w6 * Y)[keep].astype(complex)
for k in [4, 6, 12]:
    print('triangle grid within', Ng, 'steps: sum of 1/(tree position)^%d =' % k, np.round(np.sum(1 / Zt ** k), 6))

print('== Later question: can the zeros be pulled apart into something minus something?')
Z = (X + 1j * Y).astype(complex)
ew = keep & (np.abs(X) > np.abs(Y))
ns = keep & (np.abs(Y) > np.abs(X))
dg = keep & (np.abs(X) == np.abs(Y))
print('6th powers: east and west wedges', np.round(np.sum(1 / Z[ew] ** 6), 9), '  north and south wedges', np.round(np.sum(1 / Z[ns] ** 6), 9), '  diagonals', np.round(np.sum(1 / Z[dg] ** 6), 9))
print('nearest four trees:', [complex(1 / z ** 6) for z in [1, -1, 1j, -1j]], '  diagonal four:', [complex(np.round(1 / z ** 6, 4)) for z in [1 + 1j, -1 + 1j, 1 - 1j, -1 - 1j]])
vals = (1 / Z[ew & ~((np.abs(X) == 1) & (Y == 0))] ** 6).real
print('east and west wedges without the two nearest trees: positive pieces', round(vals[vals > 0].sum(), 6), '  negative pieces', round(vals[vals < 0].sum(), 6))
for N2 in [50, 1000]:
    c2 = np.arange(-N2, N2 + 1)
    X2, Y2 = np.meshgrid(c2, c2)
    Z2 = (X2 + 1j * Y2).astype(complex)
    e2 = ((X2 != 0) | (Y2 != 0)) & (np.abs(X2) > np.abs(Y2))
    print('east and west wedges within', N2, 'steps:', round(np.sum(1 / Z2[e2] ** 6).real, 9))
for p, denom in [(1, 1 - 4), (2, 1 - 8), (3, 1 - 16)]:
    for x in [0.99, 0.999]:
        n = np.arange(1, 200000, dtype=float)
        wts = n ** p * x ** n
        odd = wts[0::2].sum()
        even = wts[1::2].sum()
        print('power', p, ' damping', x, '  odd pile', round(odd, 4), '  even pile', round(even, 4), '  odd minus even', round(odd - even, 6))
    print('   settled odd minus even divided by', denom, 'gives zeta(-%d) =' % p, mp.nstr(mp.zeta(-p), 10))
print('squares: exact odd minus even with damping x is x(1 - x)/(1 + x)^3 which is about (1 - x)/8 near x = 1:', [round(x * (1 - x) / (1 + x) ** 3, 8) for x in [0.99, 0.999, 0.9999]])

print('== Later question: how does the pull of the circle build the 1 x 2 x 3?')
for xv in [0.25, 0.5, 1.0, 1.5]:
    print('x =', xv, '  sine', round(math.sin(xv), 5), '  gap below the line x', round(xv - math.sin(xv), 5), '  x^3/6', round(xv ** 3 / 6, 5), '  x^3/6 - x^5/120', round(xv ** 3 / 6 - xv ** 5 / 120, 5))
print('line x/1 then triangle x^2/2 (half a square) then corner pyramid x^3/6 (base triangle x^2/2 times height x divided by 3)')
print('volume of the corner pyramid with three edges of length 1 by sampling:', round(float(np.mean(np.random.default_rng(1).random((2000000, 3)).sum(axis=1) <= 1)), 4), '  1/6 =', round(1 / 6, 4))

print('== Later question: where does pi/6 inside pi x pi/6 come from?')
print('pi/6 =', pi / 6, 'radians =', round(math.degrees(pi / 6), 6), 'degrees  sine', round(math.sin(pi / 6), 12), '  angle whose sine is 1/2', math.asin(0.5))
ws = 0
for n in range(1, 9):
    ws += 1 / (n * n * math.comb(2 * n, n))
    print('  terms', n, ' middle number of Pascal triangle', math.comb(2 * n, n), '  weighted sum', round(ws, 6), '  3 x weighted sum', round(3 * ws, 6), '  plain sum', round(sum(1 / k ** 2 for k in range(1, n + 1)), 6))
print('2 x (pi/6)^2 =', 2 * (pi / 6) ** 2, '  pi^2/18 =', pi ** 2 / 18, '  6 x (pi/6)^2 =', 6 * (pi / 6) ** 2)
print('ball that just fits in a cube fills', 4 / 3 * pi * 0.5 ** 3, '= pi/6')
print('lamp row: spot a sixth of the way between two lamps gets pi^2 / sin^2(pi/6) =', pi ** 2 / math.sin(pi / 6) ** 2, '= 4 pi^2 =', 4 * pi ** 2)

print('== Later question: is there a spectrum from pi^2/6 to pi^2?')
one = sum(1 / n ** 2 for n in range(1, 2000001))
print('lamp spot looking one way', round(one, 6), ' pi^2/6', round(pi ** 2 / 6, 6), '  both ways', round(2 * one, 6), ' pi^2/3', round(pi ** 2 / 3, 6), '  halfway spot both ways', round(sum(1 / (n + 0.5) ** 2 for n in range(-2000000, 2000000)), 6), ' pi^2', round(pi ** 2, 6))
for d in [1, 2, 3, 4, 6, 12, 30]:
    ps = [p for p in range(2, d + 1) if d % p == 0 and all(p % q for q in range(2, int(p ** 0.5) + 1))]
    prod = 1.0
    for p in ps:
        prod *= 1 - 1 / p ** 2
    sm = sum(1 / j ** 2 for j in range(1, d) if math.gcd(j, d) == 1) if d > 1 else 1.0
    shr = 6 / pi ** 2 * sm / prod
    print('grid spot at a fraction with bottom number', d, ': all lamps / lamps in view = pi^2 /', round(pi ** 2 * shr, 4))
