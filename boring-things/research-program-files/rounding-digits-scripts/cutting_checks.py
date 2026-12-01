# Checks for cutting off digits (truncation) against rounding.
# Every number printed on the page cutting-findings.md comes from this program.
import random
import mpmath
from decimal import Decimal as D, ROUND_DOWN, ROUND_HALF_UP, getcontext

getcontext().prec = 60
mpmath.mp.dps = 40

def cut(x, k):
    return x.quantize(D(1).scaleb(-k), ROUND_DOWN)

def rnd(x, k):
    return x.quantize(D(1).scaleb(-k), ROUND_HALF_UP)

print('== Pi cut off and rounded')
pi = D('3.14159265358979323846')
for k in (2, 3, 4, 5):
    print(k, 'places  cut off', cut(pi, k), '  rounded', rnd(pi, k))

print('== One rounding can change every digit')
x = D('2.99996')
print('2.99996 cut off to 4 places', cut(x, 4), '  rounded to 3 places', rnd(x, 3))

print('== Rounding in steps against rounding once (halves up)')
y = D('2.445')
print('2.445 -> 2 places', rnd(y, 2), '-> 1 place', rnd(rnd(y, 2), 1), '  straight to 1 place', rnd(y, 1))
print('2.445 cut to 2 places then 1 place', cut(cut(y, 2), 1), '  cut straight to 1 place', cut(y, 1))

print('== Retelling chains from 8 places down to 1 place (halves up)')
for name, v in [('pi', mpmath.pi), ('e', mpmath.e), ('ln 2', mpmath.log(2)),
                ('square root of 2', mpmath.sqrt(2)), ('golden ratio', (1 + mpmath.sqrt(5)) / 2)]:
    full = D(mpmath.nstr(v, 35))
    chain = []
    z = rnd(full, 8)
    for k in range(7, 0, -1):
        z = rnd(z, k)
        chain.append(str(z))
    direct = [str(rnd(full, k)) for k in range(7, 0, -1)]
    bad = [(c, d) for c, d in zip(chain, direct) if c != d]
    print(name, 'chain', chain, 'mismatch (chain, once)' if bad else 'no mismatch', bad if bad else '')

print('== 200000 random numbers: round from cut-off digits and from rounded digits')
random.seed(2)
fails_cut = 0
fails_round = 0
for i in range(200000):
    x = D(random.random()).quantize(D('1e-20'))
    k = random.randint(2, 8)
    m = random.randint(1, k - 1)
    if rnd(cut(x, k), m) != rnd(x, m):
        fails_cut += 1
    if rnd(rnd(x, k), m) != rnd(x, m):
        fails_round += 1
print('rounding from cut-off digits missed', fails_cut, 'times')
print('rounding from rounded digits missed', fails_round, 'times')

print('== An index of 1000 shortened to 3 places after each of 600000 small random changes')
random.seed(1)
ex = 1000.0
q = D('0.001')
trD = D(1000)
roD = D(1000)
for i in range(600000):
    f = 1 + random.gauss(0, 0.0003)
    ex *= f
    trD = (trD * D(f)).quantize(q, ROUND_DOWN)
    roD = (roD * D(f)).quantize(q, ROUND_HALF_UP)
print('exact', round(ex, 3), '  cut off', trD, '  rounded', roD)
