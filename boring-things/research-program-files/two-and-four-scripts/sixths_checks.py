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
