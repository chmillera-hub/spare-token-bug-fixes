# Checks for loops in the Collatz rule and in cousin rules.
# Every number printed on the page collatz-loop-questions.md comes from this program.
from fractions import Fraction
import math

def step(n, a=3, b=1, d=2):
    return n // d if n % d == 0 else a * n + b

print('== Every start from 1 to 1000000 reaches 1 under 3n + 1')
best = (0, 0)
known = {1: 0}
for s in range(1, 1000001):
    path = []
    n = s
    while n not in known:
        path.append(n)
        n = n // 2 if n % 2 == 0 else 3 * n + 1
    c = known[n]
    for m in reversed(path):
        c += 1
        known[m] = c
    if known[s] > best[1]:
        best = (s, known[s])
print('all reached 1   longest path below one million starts at', best[0], 'with', best[1], 'steps')

def find_cycles(starts, a, b, cap=10 ** 15, maxsteps=100000):
    cycles = set()
    unresolved = 0
    for s in starts:
        seen = {}
        n = s
        k = 0
        while n not in seen and abs(n) < cap and k < maxsteps:
            seen[n] = k
            n = n // 2 if n % 2 == 0 else a * n + b
            k += 1
        if n in seen:
            loop = []
            m = n
            while True:
                loop.append(m)
                m = m // 2 if m % 2 == 0 else a * m + b
                if m == n:
                    break
            start = min(loop, key=abs)
            i = loop.index(start)
            cycles.add(tuple(loop[i:] + loop[:i]))
        else:
            unresolved += 1
    return cycles, unresolved

def loop_equation(loop, a, b):
    # n times (2^m - a^k) equals a sum built from the odd steps
    n0 = loop[0]
    k = sum(1 for x in loop if x % 2 != 0)
    m = len(loop) - k
    return n0, k, m

print('== Loops of 3n + 1 for starts from -1 to -10000')
cyc, un = find_cycles(range(-1, -10001, -1), 3, 1)
for c in sorted(cyc, key=len):
    n0, k, m = loop_equation(c, 3, 1)
    print('loop of length', len(c), ':', c[:20], '...' if len(c) > 20 else '', '  odd steps', k, ' halvings', m, ' 2^m - 3^k =', 2 ** m - 3 ** k)
print('== Loops of 3n - 1 for starts from 1 to 10000')
cyc, un = find_cycles(range(1, 10001), 3, -1)
for c in sorted(cyc, key=len):
    n0, k, m = loop_equation(c, 3, -1)
    print('loop of length', len(c), ':', c[:20], '...' if len(c) > 20 else '', '  odd steps', k, ' halvings', m, ' 2^m - 3^k =', 2 ** m - 3 ** k)
print('== Loops of 5n + 1 for starts from 1 to 2000 (paths that pass 10^15 count as unresolved)')
cyc, un = find_cycles(range(1, 2001), 5, 1)
for c in sorted(cyc, key=len):
    n0, k, m = loop_equation(c, 5, 1)
    print('loop of length', len(c), ':', c, '  odd steps', k, ' halvings', m, ' 2^m - 5^k =', 2 ** m - 5 ** k)
print('unresolved starts', un)

print('== The loop equation on the loop 1 4 2 and on the loop -5 -14 -7 -20 -10')
for loop in [(1, 4, 2), (-5, -14, -7, -20, -10), (-1, -2)]:
    # follow the loop once from its first number keeping n as a symbol: value = (3^k n + S) / 2^m
    k = 0
    m = 0
    S = 0
    x = loop[0]
    for _ in loop:
        if x % 2 != 0:
            S = 3 * S + 2 ** m
            k += 1
            x = 3 * x + 1
        else:
            m += 1
            x //= 2
    n = Fraction(S, 2 ** m - 3 ** k)
    print('loop', loop, '  odd steps', k, ' halvings', m, '  n = S / (2^m - 3^k) =', S, '/', 2 ** m - 3 ** k, '=', n)

print('== Powers of 2 that sit closest above powers of 3')
best = None
for k in range(1, 400):
    m = math.ceil(k * math.log2(3))
    r = Fraction(2 ** m, 3 ** k)
    gap = float(r) - 1
    if best is None or gap < best:
        best = gap
        print('2^%d / 3^%d = %.12f' % (m, k, float(r)))
