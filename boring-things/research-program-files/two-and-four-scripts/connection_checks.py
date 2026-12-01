# Checks for the connections between 2 and 4 and 16 and e.
# Every number printed on the page connections.md in the folder two-and-four comes from this program.
import math
e = math.e
ln2 = math.log(2)

print('== The power of 2 that makes n against the square root of n')
for n in [1, 2, 3, 4, 5, 8, 4 / ln2 ** 2, 10, 16, 20, 100]:
    print('n', round(n, 4), ' power of 2', round(math.log2(n), 4), ' square root', round(math.sqrt(n), 4), ' gap', round(math.log2(n) - math.sqrt(n), 4))
matches = [n for n in range(1, 100001) if math.isclose(math.log2(n), math.sqrt(n), abs_tol=1e-12)]
print('whole numbers up to 100000 where the two match:', matches)
print('biggest gap between 4 and 16 sits at n = 4 / (ln 2)^2 =', round(4 / ln2 ** 2, 4))
b = math.exp(2 / e)
print('base where the two curves only touch: e to the power 2/e =', round(b, 5), '  touching point: square root = e so n = e squared =', round(e * e, 4))
print('check: the power of that base making e squared equals e:', round(math.log(e * e) / math.log(b), 10))

print('== 2 combined with itself')
print('whole numbers a from 1 to 1000 with a + a = a x a = a to the power a:', [a for a in range(1, 1001) if a + a == a * a == a ** a])
print('2 + 2 =', 2 + 2, ' 2 x 2 =', 2 * 2, ' 2 to the power 2 =', 2 ** 2, ' tower of two 2s =', 2 ** 2)
print('pairs of different whole numbers up to 200 with a to the power b = b to the power a:', [(a, c) for a in range(1, 201) for c in range(a + 1, 201) if a ** c == c ** a])

print('== Primes')
def is_prime(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))
print('numbers up to 2000 that are not prime and do not divide the product of all smaller numbers:', [n for n in range(4, 2001) if not is_prime(n) and math.factorial(n - 1) % n != 0])
two_sq = []
for p in range(2, 60):
    if is_prime(p):
        w = [(a, c) for a in range(0, 8) for c in range(a, 8) if a * a + c * c == p]
        two_sq.append((p, p % 4, w[0] if w else 'no'))
print('primes below 60 with remainder when divided by 4 and a way to write them as two squares:', two_sq)

print('== Powers of i')
print([1j ** k for k in range(1, 9)])

print('== Base 2 and base 10')
print('in base 2: 2 is', bin(2)[2:], ' 4 is', bin(4)[2:], ' 16 is', bin(16)[2:])
print('1/2 =', 1 / 2, ' 1/5 =', 1 / 5, ' 1/4 =', 1 / 4, ' 1/25 =', 1 / 25, ' 2 to the power 10 =', 2 ** 10)

print('== Where e sits between 2 and 4')
print('adding middle 3  multiplying middle', round(math.sqrt(8), 4))
print('share of the way from 2 to 4 by adding', round((e - 2) / 2, 4), '  by multiplying', round((1 - ln2) / ln2, 4))
print('4 - e =', round(4 - e, 4), '  e - 2 =', round(e - 2, 4))
print('e / 2 =', round(e / 2, 4), '  4 / e =', round(4 / e, 4), '  product =', round((e / 2) * (4 / e), 10))

print('== Compound interest: (1 + 1/n) to the power n and to the power n + 1')
for n in [1, 2, 3, 4, 12, 365, 10 ** 6]:
    a = (1 + 1 / n) ** n
    c = (1 + 1 / n) ** (n + 1)
    print('n', n, ' lower', round(a, 6), ' upper', round(c, 6), ' a^c', round(a ** c, 4), ' c^a', round(c ** a, 4), ' natural log of the shared value', round(c * math.log(a), 5))
print('e to the power e =', round(e ** e, 4))

print('== The hill of the x-th root of x')
for x in [1, 2, e, 3, 4, 10, 100]:
    print('x', round(x, 4), ' x-th root of x', round(x ** (1 / x), 5), '  natural log of x divided by x', round(math.log(x) / x, 5))

print('== Roots that turn a number into e')
for n in [2, 4, 10, 16]:
    print(n, ' root number = natural log =', round(math.log(n), 4), '  result', n ** (1 / math.log(n)))
print('2 to the power', round(1 / ln2, 4), '= e   4 to the power', round(1 / math.log(4), 4), '= e')
print('three nearby numbers: 1 / ln 2 =', round(1 / ln2, 5), ' e-th root of e =', round(e ** (1 / e), 5), ' cube root of 3 =', round(3 ** (1 / 3), 5))

print('== e / 2 against the natural log of 4 and e against 4 ln 2')
print('e/2 =', round(e / 2, 4), ' ln 4 =', round(math.log(4), 4), ' gap', round(math.log(4) - e / 2, 4), ' ratio', round(math.log(4) / (e / 2), 4))
print('4 ln 2 =', round(4 * ln2, 4), ' = ln 16 =', round(math.log(16), 4), '  e =', round(e, 4))
print('split: 2 x 4 against e x e', round(8 / (e * e), 4), '  hill height at 2 and 4 against the top', round((ln2 / 2) * e, 4), '  product', round(8 / (e * e) * (ln2 / 2) * e, 4))
print('other forms: ln 2', round(ln2, 4), 'against e/4', round(e / 4, 4), '| 2 against e^(e/4)', round(e ** (e / 4), 4), '| 4 against e^(e/2)', round(e ** (e / 2), 4), '| 16 against e^e', round(e ** e, 4))

print('== Where the fractions that approach e from above come from')
from fractions import Fraction
for n in range(1, 7):
    up = Fraction(n + 1, n) ** (n + 1)
    low = Fraction(n + 1, n) ** n
    m = n + 1
    decay = Fraction(m - 1, m) ** m
    print('n', n, ' upper', up, '=', round(float(up), 5), ' lower', low, '=', round(float(low), 5), '  keep after losing 1/%d per step %d times:' % (m, m), decay, ' flipped', 1 / decay)
print('area under 1 over x from n to n + 1 sits between 1/(n + 1) and 1/n:')
for n in range(1, 6):
    print('n', n, ' 1/(n+1) =', round(1 / (n + 1), 5), ' area = ln(1 + 1/n) =', round(math.log(1 + 1 / n), 5), ' 1/n =', round(1 / n, 5))
print('distance above e against e/(2n) and the in-between power n + 1/2 against e/(12 n^2):')
for n in [1, 2, 3, 12, 100, 365]:
    up = (1 + 1 / n) ** (n + 1)
    mid = (1 + 1 / n) ** (n + 0.5)
    print('n', n, ' upper - e', round(up - e, 6), ' e/(2n)', round(e / (2 * n), 6), '  power n + 1/2:', round(mid, 7), ' minus e', round(mid - e, 7), ' e/(12 n^2)', round(e / (12 * n * n), 7))
print('square root of 2 x 4 =', round(math.sqrt(8), 5), '= (1 + 1/1) to the power 1.5')
print('best fractions for e (continued fraction of e):')
cf = [2, 1, 2, 1, 1, 4, 1, 1, 6, 1, 1, 8]
h0, h1, k0, k1 = 1, cf[0], 0, 1
out = [(Fraction(h1, k1))]
for a in cf[1:]:
    h0, h1 = h1, a * h1 + h0
    k0, k1 = k1, a * k1 + k0
    out.append(Fraction(h1, k1))
print([(str(f), round(float(f), 6), 'above' if f > e else 'below') for f in out])

print('== Shifted powers (1 + 1/n) to the power (n + k)')
for k in [-1, 0, 0.5, 1, 2, 3, 5]:
    vals = [(1 + 1 / n) ** (n + k) for n in (1, 2, 3, 10, 100, 1000)]
    lead = [round(((1 + 1 / n) ** (n + k) - e) * n / e, 4) for n in (10, 100, 10000)]
    seq = [(1 + 1 / n) ** (n + k) for n in range(1, 2001)]
    down = all(seq[i] > seq[i + 1] for i in range(len(seq) - 1))
    up = all(seq[i] < seq[i + 1] for i in range(len(seq) - 1))
    print('shift', k, ' values at n = 1 2 3 10 100 1000:', [round(v, 5) for v in vals], '  (value - e) x n / e at n = 10 100 10000:', lead, ' steadily', 'down' if down else ('up' if up else 'mixed'), 'for n up to 2000')
for k in [2, 3]:
    print('shift', k, 'as fractions:', [str(Fraction(n + 1, n) ** (n + k)) for n in range(1, 5)])
for k in [1, 2, 3]:
    print('distance above e at n = 1000 for shift', k, ':', round((1 + 1 / 1000) ** (1000 + k) - e, 5))
n = 10
for k in [1, 2]:
    a = (1 + 1 / n) ** n
    b = (1 + 1 / n) ** (n + k)
    print('swap test at n = 10 with gap', k, ': a to the power b =', round(a ** b, 4), '  b to the power a =', round(b ** a, 4))
