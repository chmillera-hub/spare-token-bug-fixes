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
