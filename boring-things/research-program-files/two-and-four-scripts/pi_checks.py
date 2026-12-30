# Checks for the connections between 2 and 4 and 16 and pi.
# Every number printed on the page pi-connections.md in the folder two-and-four comes from this program.
# Needs mpmath for the base 16 digits.
import math
import mpmath
pi = math.pi
e = math.e

print('== Circles and turns')
print('e to the power (i x pi/2) =', complex(round(math.cos(pi / 2), 12), round(math.sin(pi / 2), 12)), '  i to the power 4 =', 1j ** 4)
print('surface of a sphere of radius 1 = 4 pi =', round(4 * pi, 5), '  area of a circle of radius 1 = pi =', round(pi, 5))
print('share of a square filled by the circle inside = pi/4 =', round(pi / 4, 5))
print('Egyptian value 256/81 =', round(256 / 81, 5), '= 4 x (8/9)^2 =', round(4 * (8 / 9) ** 2, 5), '= (4/3)^4 =', round((4 / 3) ** 4, 5), '  above pi by', round(256 / 81 - pi, 5), '  above e by', round(256 / 81 - e, 5))

print('== Sums and products')
s = sum((-1) ** k / (2 * k + 1) for k in range(1000000))
print('4 x (1 - 1/3 + 1/5 - ...) with one million terms =', round(4 * s, 7))
def r2(n):
    c = 0
    for x in range(-math.isqrt(n), math.isqrt(n) + 1):
        y2 = n - x * x
        y = math.isqrt(y2)
        if y * y == y2:
            c += 1 if y == 0 else 2
    return c
def divisor_rule(n):
    d1 = sum(1 for d in range(1, n + 1) if n % d == 0 and d % 4 == 1)
    d3 = sum(1 for d in range(1, n + 1) if n % d == 0 and d % 4 == 3)
    return 4 * (d1 - d3)
print('ways as a sum of two squares equal 4 x (divisors with remainder 1 - divisors with remainder 3) for every n from 1 to 1000:', all(r2(n) == divisor_rule(n) for n in range(1, 1001)))
print('ways for 5', r2(5), ' for 25', r2(25), ' for 65', r2(65))
N = 10 ** 6
cnt = sum(2 * math.isqrt(N - x * x) + 1 for x in range(-math.isqrt(N), math.isqrt(N) + 1))
print('dots with x^2 + y^2 up to one million divided by one million =', round(cnt / N, 6))
p = 1.0
for n in range(1, 1000001):
    p *= 4 * n * n / (4 * n * n - 1)
print('2 x product of 4n^2/(4n^2 - 1) for n up to one million =', round(2 * p, 7), '  first factors 4/3 16/15 36/35')
print('16 arctan(1/5) - 4 arctan(1/239) =', 16 * math.atan(1 / 5) - 4 * math.atan(1 / 239))
bbp = sum(1 / 16 ** k * (4 / (8 * k + 1) - 2 / (8 * k + 4) - 1 / (8 * k + 5) - 1 / (8 * k + 6)) for k in range(12))
print('base 16 formula with 12 terms =', bbp)
mpmath.mp.dps = 40
x = mpmath.pi - 3
h = ''
for i in range(12):
    x *= 16
    d = int(x)
    h += '0123456789ABCDEF'[d]
    x -= d
print('pi in base 16 = 3.' + h)
total = sum(1 / (k * k) for k in range(1, 10 ** 6))
even = sum(1 / (4 * k * k) for k in range(1, 10 ** 6))
print('sum of 1/n^2 =', round(total, 6), ' pi^2/6 =', round(pi ** 2 / 6, 6), '  even share', round(even / total, 6))

print('== The x-th root of x hill')
print('heights: 2 and 4', round(2 ** 0.5, 5), '  pi', round(pi ** (1 / pi), 5), '  e', round(e ** (1 / e), 5))
print('e^pi =', round(e ** pi, 4), '  pi^e =', round(pi ** e, 4))
f = lambda a: math.log(a) / a - math.log(pi) / pi
lo, hi = 1.01, e
for _ in range(100):
    m = (lo + hi) / 2
    if f(m) < 0:
        lo = m
    else:
        hi = m
print('swap partner of pi', round(lo, 4), '  partner^pi =', round(lo ** pi, 4), '  pi^partner =', round(pi ** lo, 4))
print('factorial of one half =', round(math.gamma(1.5), 6), '  square root of pi / 2 =', round(math.sqrt(pi) / 2, 6))
print('10! estimate square root(2 pi 10) x (10/e)^10 =', round(math.sqrt(2 * pi * 10) * (10 / e) ** 10), '  true', math.factorial(10))

print('== Chance and the physical world')
print('needle chance 2/pi =', round(2 / pi, 4), '  no shared factor chance 6/pi^2 =', round(6 / pi ** 2, 4))
print('pendulum of 1 meter: 2 pi x square root(1/9.80665) =', round(2 * pi * math.sqrt(1 / 9.80665), 4), 'seconds   pi^2 =', round(pi ** 2, 4))
