# Checks for number systems where every number splits into primes one way (the Heegner numbers)
# and for the recipe (x + 1) / 4.
# Every number printed on the page heegner-questions.md comes from this program.
import math
import mpmath

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for f in range(3, math.isqrt(n) + 1, 2):
        if n % f == 0:
            return False
    return True

def squarefree(d):
    return all(d % (p * p) for p in range(2, math.isqrt(d) + 1))

def class_number(d):
    # count reduced forms a x^2 + b x y + c y^2 with b^2 - 4ac equal to the discriminant of the system with the square root of -d
    D = -d if d % 4 == 3 else -4 * d
    h = 0
    a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a) == 0:
                c = (b * b - D) // (4 * a)
                if c >= a and not (c == a and b < 0):
                    h += 1
        a += 1
    return h

print('== d from 1 to 2000 (no repeated prime factor) where splitting into primes has one answer')
ones = [d for d in range(1, 2001) if squarefree(d) and class_number(d) == 1]
print(ones)
comp = [d for d in range(6, 2001) if squarefree(d) and not is_prime(d) and class_number(d) == 1]
print('values of d built from two or more different primes with one answer (beyond 1 and 2):', comp)
print('number of splitting patterns for d = 5:', class_number(5), ' d = 10:', class_number(10), ' d = 15:', class_number(15))

print('== Prime runs of n*n + n + p with p = (d + 1) / 4')
for d in [7, 11, 19, 43, 67, 163]:
    p = (d + 1) // 4
    n = 0
    while is_prime(n * n + n + p):
        n += 1
    print('d', d, ' p', p, ' prime for n = 0 to', n - 1, ' first failure at n =', n, 'value', n * n + n + p, '= p x p:', n * n + n + p == p * p)

print('== e to the power (pi times the square root of d)')
mpmath.mp.dps = 60
for d in [19, 43, 67, 163]:
    v = mpmath.e ** (mpmath.pi * mpmath.sqrt(d))
    near = mpmath.nint(v)
    print('d', d, ' value', mpmath.nstr(v, 35), '  distance to the nearest whole number', mpmath.nstr(near - v, 5))
print('640320^3 + 744 =', 640320 ** 3 + 744)

print('== Base 10 against base 2')
print('60 in base 2:', bin(60)[2:], '  7 in base 2:', bin(7)[2:])
r = 1
for k in range(1, 10):
    r = r * 10 % 7
    if r == 1:
        print('1/7 repeats after', k, 'digits:', str(10 ** 6 // 7))
        break

print('== Norms that cannot happen')
def norms(d, limit):
    return sorted(set(a * a + d * b * b for a in range(0, 50) for b in range(0, 20) if a * a + d * b * b <= limit))
print('a*a + 5*b*b up to 10:', norms(5, 10), '  (no 2 and no 3 so 2 and 3 and 1 +- sqrt(-5) cannot be broken)')
print('(1 + sqrt(-5)) x (1 - sqrt(-5)) = 1 + 5 =', 1 + 5)
print('a*a + 10*b*b up to 15:', norms(10, 15), '  (no 2 and no 5)')
print('sqrt(-10) x sqrt(-10) = -10 so 10 = -1 x sqrt(-10) x sqrt(-10)')
print('(2 + sqrt(-10)) x (2 - sqrt(-10)) = 4 + 10 =', 4 + 10, '  and 7 needs norm 7 which is missing')
print('for sqrt(-15) the pieces look like (a + b sqrt(-15))/2 with norm (a*a + 15*b*b)/4; values of a*a + 15*b*b up to 16:', sorted(set(a * a + 15 * b * b for a in range(0, 10) for b in range(0, 3) if (a - b) % 2 == 0 and a * a + 15 * b * b <= 16)), ' (no 8 so no piece of norm 2)')
print('((1 + sqrt(-15))/2) x ((1 - sqrt(-15))/2) = (1 + 15)/4 =', (1 + 15) // 4)

print('== The system with i (the square root of -1)')
print('(1 + i)(1 - i)(2 + i)(2 - i) =', complex(1, 1) * complex(1, -1) * complex(2, 1) * complex(2, -1))
sq = []
for p in range(2, 60):
    if is_prime(p):
        two = [(a, b) for a in range(1, 10) for b in range(a, 10) if a * a + b * b == p]
        sq.append((p, p % 4, two[0] if two else None))
print(sq)

print('== The recipe (x + 1) / 4 on primes below one million')
N = 10 ** 6
s = bytearray([1]) * (N + 1)
s[0] = s[1] = 0
for i in range(2, math.isqrt(N) + 1):
    if s[i]:
        s[i * i::i] = bytearray(len(s[i * i::i]))
ps = [p for p in range(2, N + 1) if s[p]]
good = [p for p in ps if (p + 1) % 4 == 0 and s[(p + 1) // 4]]
print('first primes with a prime result:', [(p, (p + 1) // 4) for p in good[:14]])
print('remainder-3 primes below 120 and their results:', [(p, (p + 1) // 4) for p in ps if p < 120 and p % 4 == 3])
print('primes below one million', len(ps), '  with a prime result', len(good), '  share', round(len(good) / len(ps), 4))
print('211 gives 53 and n*n + n + 53 at n = 1 is', 1 + 1 + 53, '= 5 x 11')

print('== Later question: is the square root of 163 close to 12 for a reason?')
print('sqrt(163) =', math.sqrt(163), '  2 x sqrt(41) =', 2 * math.sqrt(41), '  163 = 4 x 41 - 1:', 163 == 4 * 41 - 1)

print('== Later question: where do 744 and 1728 come from?')
M = 8
def sigma(n, k):
    return sum(d ** k for d in range(1, n + 1) if n % d == 0)
def mul(a, b):
    r = [0] * M
    for i in range(M):
        for j in range(M - i):
            r[i + j] += a[i] * b[j]
    return r
E4 = [1] + [240 * sigma(n, 3) for n in range(1, M)]
E6 = [1] + [-504 * sigma(n, 5) for n in range(1, M)]
E43 = mul(mul(E4, E4), E4)
E62 = mul(E6, E6)
print('E4 cubed starts', E43[:3], '  E6 squared starts', E62[:3], '  difference starts', [x - y for x, y in zip(E43, E62)][:3])
print('1728 = 3 x 240 + 2 x 504:', 1728 == 3 * 240 + 2 * 504)
D = [1] + [0] * (M - 1)
for n in range(1, M):
    f = [0] * M; f[0] = 1; f[n] = -1
    for _ in range(24):
        D = mul(D, f)
print('q x product of (1 - q^n) to the power 24 starts (after the leading q)', D[:3])
inv = [0] * M; inv[0] = 1
for i in range(1, M):
    inv[i] = -sum(D[j] * inv[i - j] for j in range(1, i + 1))
jser = mul(E43, inv)
print('special function = 1/q +', jser[1], '+', jser[2], 'q + ...   744 = 3 x 240 + 24:', 744 == 3 * 240 + 24)
print('zeta(-1) =', mpmath.zeta(-1), ' zeta(-3) =', mpmath.zeta(-3), ' zeta(-5) =', mpmath.zeta(-5))
print('2/zeta(-1) =', 2 / mpmath.zeta(-1), ' 2/zeta(-3) =', 2 / mpmath.zeta(-3), ' 2/zeta(-5) =', 2 / mpmath.zeta(-5))
print('640320 = 2^6 x 3 x 5 x 23 x 29:', 640320 == 2 ** 6 * 3 * 5 * 23 * 29, '  640320 / 12 =', 640320 // 12, '  744 / 12 =', 744 // 12)

print('== Later question: does the grid of trees show up inside those functions?')
import numpy as np
Ng = 400
c = np.arange(-Ng, Ng + 1)
X, Y = np.meshgrid(c, c)
Z = X + 1j * Y
mask = (X != 0) | (Y != 0)
vis = mask & (np.gcd(np.abs(X), np.abs(Y)) == 1)
alls = np.sum(1 / Z[mask].astype(complex) ** 4).real
viss = np.sum(1 / Z[vis].astype(complex) ** 4).real
print('sum of 1/(across + up x i)^4 over every tree within', Ng, 'steps:', round(alls, 7))
print('zeta(4) x the same sum over visible trees only:', round(float(mpmath.zeta(4)) * viss, 7))
print('exact value for the endless grid:', mpmath.nstr(mpmath.gamma(0.25) ** 8 / (960 * mpmath.pi ** 2), 10))

print('== Later question: how does the leftover i in the square root of -163 shrink the leftovers?')
mpmath.mp.dps = 40
print('square root of -163 =', mpmath.sqrt(mpmath.mpc(-163, 0)), '  (12.767 x i with one leftover i)')
tau = mpmath.mpc(0.5, mpmath.sqrt(163) / 2)
q = mpmath.exp(2j * mpmath.pi * tau)
print('e to the power (2 x pi x i x the point) =', mpmath.nstr(q, 12), '  which equals minus e^(-pi sqrt163) =', mpmath.nstr(-mpmath.exp(-mpmath.pi * mpmath.sqrt(163)), 12))
print('196884 x e^(-pi sqrt163) =', mpmath.nstr(196884 * mpmath.exp(-mpmath.pi * mpmath.sqrt(163)), 12), '  measured miss =', mpmath.nstr(mpmath.nint(mpmath.exp(mpmath.pi * mpmath.sqrt(163))) - mpmath.exp(mpmath.pi * mpmath.sqrt(163)), 12))

print('== Later question: where does 196884 come from?')
M = 5
E4 = [1] + [240 * sigma(n, 3) for n in range(1, M)]
E43 = mul(mul(E4, E4), E4)
D = [1] + [0] * (M - 1)
for n in range(1, M):
    f = [0] * M; f[0] = 1; f[n] = -1
    for _ in range(24):
        D = mul(D, f)
inv = [0] * M; inv[0] = 1
for i in range(1, M):
    inv[i] = -sum(D[jj] * inv[i - jj] for jj in range(1, i + 1))
print('grid function starts', E4[:3], '  cubed starts', E43[:4], '  1 over the 24th power piece starts (after 1/q)', inv[:4])
print('179280 + 720 x 24 + 324 =', 179280 + 720 * 24 + 324, '  cubed minus 720 x the 24th power piece starts', [a - 720 * b for a, b in zip(E43, [0] + D[:M - 1])][:4])
print('324 = 24 + 24 x 25 / 2:', 324 == 24 + 24 * 25 // 2, '  196884 = 196883 + 1 and 21493760 = 21296876 + 196883 + 1:', 21493760 == 21296876 + 196883 + 1)

print('== Later question: is e^(pi sqrt163) the closest near miss of this kind?')
mpmath.mp.dps = 200
res = []
for d in range(1, 10001):
    v = mpmath.exp(mpmath.pi * mpmath.sqrt(d))
    res.append((float(abs(v - mpmath.nint(v))), d, float(v - mpmath.nint(v))))
nonsq = sorted(r for r in res if math.isqrt(r[1]) ** 2 != r[1])
sq = sorted(r for r in res if math.isqrt(r[1]) ** 2 == r[1])
print('closest whole-number misses of e^(pi sqrt d) for d from 1 to 10000 that are not perfect squares:')
for a, d, mi in nonsq[:12]:
    print('  d =', d, '  miss %.3e' % mi)
print('closest among perfect squares:', [(d, '%.2e' % a) for a, d, mi in sq[:3]], '  e^pi =', mpmath.nstr(mpmath.exp(mpmath.pi), 10))
print('e^(pi sqrt58) =', mpmath.nstr(mpmath.exp(mpmath.pi * mpmath.sqrt(58)), 22), '  396^4 - 104 =', 396 ** 4 - 104)
mpmath.mp.dps = 30

print('== Later question: is 10 x sqrt5 close to e^pi for a reason?')
ep = math.exp(math.pi)
print('e^pi =', ep, '  10 x sqrt5 =', 10 * math.sqrt(5), '  ratio', ep / (10 * math.sqrt(5)))
closer = sorted((abs(m * math.sqrt(n) - ep), m, n) for m in range(1, 21) for n in range(2, 101) if math.isqrt(n) ** 2 != n and abs(m * math.sqrt(n) - ep) < ep - 10 * math.sqrt(5))
print(len(closer), 'expressions m x sqrt(n) with m up to 20 and n up to 100 land closer to e^pi; closest', [(m, n, round(m * math.sqrt(n), 4)) for _, m, n in closer[:4]])
print('e^pi - pi =', ep - math.pi)

print('== Later question: how does the square root of -163 as the square root of (163 x i squared) relate to spirals?')
mpmath.mp.dps = 30
for dd in [19, 43, 67, 163]:
    print('d =', dd, '  the point sits at angle 180 degrees and distance e^(-pi sqrt d) =', mpmath.nstr(mpmath.exp(-mpmath.pi * mpmath.sqrt(dd)), 4), 'from the center')
print('e^(2 pi i x 1/2) =', mpmath.nstr(mpmath.exp(2j * mpmath.pi * 0.5), 6))
tz = 14.134725141734693
for nn in range(1, 6):
    spin = tz * math.log(nn)
    print('zeta arrow', nn, 'at the first zero: length 1/sqrt(n) =', round(1 / math.sqrt(nn), 4), '  spins', round(math.degrees(spin), 1), 'degrees clockwise  lands at', round((-math.degrees(spin)) % 360, 1), 'degrees')

print('== Later question: is the arrow length 0.577 the constant 0.5772?')
print('1/sqrt3 =', 1 / math.sqrt(3), '  the constant =', mpmath.nstr(mpmath.euler, 15), '  gap', 1 / math.sqrt(3) - float(mpmath.euler), '  71/123 =', 71 / 123)
for nn in [10, 100, 1000, 10 ** 6]:
    print('1 + 1/2 + ... + 1/n minus ln n at n =', nn, ':', mpmath.nstr(mpmath.harmonic(nn) - mpmath.log(nn), 10))
print('lamp constant pi x (2 x constant + 2 ln 2 + 3 ln pi - 4 ln Gamma(1/4)) =', mpmath.nstr(mpmath.pi * (2 * mpmath.euler + 2 * mpmath.log(2) + 3 * mpmath.log(mpmath.pi) - 4 * mpmath.log(mpmath.gamma(0.25))), 10), '  Gamma(1/4) =', mpmath.nstr(mpmath.gamma(0.25), 6))
