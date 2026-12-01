# Checks for patterns that hold for a long time and then fail.
# Every number printed in the counterexample part of collatz-loop-questions.md comes from this program.
import math

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    r = int(math.isqrt(n))
    f = 3
    while f <= r:
        if n % f == 0:
            return False
        f += 2
    return True

print('== n*n + n + 41')
n = 0
while is_prime(n * n + n + 41):
    n += 1
print('prime for n = 0 to', n - 1, '  first failure at n =', n, 'value', n * n + n + 41, '=', 41, 'x', 41)

print('== 2 to the power (2 to the power k) plus 1')
for k in range(5):
    v = 2 ** (2 ** k) + 1
    print('k', k, 'value', v, 'prime' if is_prime(v) else 'not prime')
v = 2 ** 32 + 1
print('k 5 value', v, '=', 641, 'x', v // 641, '  remainder', v % 641, '  second piece prime', is_prime(v // 641))

print('== Prime race: primes leaving remainder 1 against remainder 3 when divided by 4')
c1 = 0
c3 = 0
first = None
for p in range(3, 100000, 2):
    if is_prime(p):
        if p % 4 == 1:
            c1 += 1
        else:
            c3 += 1
        if first is None and c1 > c3:
            first = (p, c1, c3)
print('remainder 1 primes first take the lead at', first)

print('== Coefficients of the prime pieces of x^n - 1')
def polydiv(num, den):
    num = num[:]
    out = [0] * (len(num) - len(den) + 1)
    for i in range(len(out) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]
        out[i] = c
        for j in range(len(den)):
            num[i + j] -= c * den[j]
    assert all(x == 0 for x in num[:len(den) - 1])
    return out
cyc = {}
firstbig = None
for n in range(1, 106):
    p = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            p = polydiv(p, cyc[d])
    cyc[n] = p
    if firstbig is None and max(abs(c) for c in p) > 1:
        firstbig = n
print('first n with a coefficient other than 0 or 1 or -1:', firstbig, '  coefficients there include', sorted(set(cyc[firstbig])))

print('== Fifth powers and fourth powers')
print('27^5 + 84^5 + 110^5 + 133^5 =', 27 ** 5 + 84 ** 5 + 110 ** 5 + 133 ** 5, '  144^5 =', 144 ** 5)
print('95800^4 + 217519^4 + 414560^4 =', 95800 ** 4 + 217519 ** 4 + 414560 ** 4, '  422481^4 =', 422481 ** 4)

print('== Common factor of n^17 + 9 and (n + 1)^17 + 9')
N = 8424432925592889329288197322308900672459420460792433
g = math.gcd(N ** 17 + 9, (N + 1) ** 17 + 9)
print('at n =', N, 'the common factor is', g)
print('number of digits of n:', len(str(N)))
ok = all(math.gcd(n ** 17 + 9, (n + 1) ** 17 + 9) == 1 for n in range(1, 20001))
print('common factor is 1 for every n from 1 to 20000:', ok)

print('== 1 + 1141 y^2 as a square')
D = 1141
a0 = math.isqrt(D)
m, d, a = 0, 1, a0
h1, h = 1, a0
k1, k = 0, 1
while h * h - D * k * k != 1:
    m = d * a - m
    d = (D - m * m) // d
    a = (a0 + m) // d
    h1, h = h, a * h + h1
    k1, k = k, a * k + k1
print('smallest y:', k, '  1 + 1141 y^2 = x^2 with x =', h)
print('check', 1 + D * k * k == h * h)
