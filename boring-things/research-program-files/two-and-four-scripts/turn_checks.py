# Checks for the page turn-findings.md and for the newest sections of ball-findings.md and orchard-findings.md in the folder two-and-four.
# Turns of the arrow of i (30 degrees and 60 degrees) and pi²/18 and pi/2 - 1 and the crowd of numbers near 0.577
# and isolating pi from i = e^(i pi/2) and the golden ratio in rows of lamps and the golden angle against 137.036.
# Needs mpmath.
import math, cmath
from fractions import Fraction as Fr
from mpmath import mp, lambertw, exp as mexp, nstr, mpc, pi as mpi
pi = math.pi
phi = (1 + 5 ** 0.5) / 2

print('== Best ball stacking squared and the Pascal triangle sum')
pack = pi / (3 * math.sqrt(2))
print('best stacking share', pack, ' squared', pack ** 2, ' pi²/18', pi ** 2 / 18)
pascal = sum(1 / (n * n * math.comb(2 * n, n)) for n in range(1, 60))
print('1/(1 x 2) + 1/(4 x 6) + 1/(9 x 20) + ... =', pascal)
print('honeycomb share', pi / (2 * math.sqrt(3)), ' squared', (pi / (2 * math.sqrt(3))) ** 2, ' pi²/12', pi ** 2 / 12)
print('stacking over straight grid', pack / (pi / 6), ' sqrt 2', math.sqrt(2))

print('== 30 degrees times 60 degrees')
a30, a60 = cmath.exp(1j * pi / 6), cmath.exp(1j * pi / 3)
print('30 degree arrow', a30, ' 60 degree arrow', a60, ' product', a30 * a60, ' 30 degree arrow cubed', a30 ** 3)
print('pi/6 x pi/3', (pi / 6) * (pi / 3), ' share of the map of two spins', ((pi / 6) * (pi / 3)) / (4 * pi * pi), ' 1/72', 1 / 72)
print('largest product at 45 degrees pi²/16', pi ** 2 / 16, ' both inside balls of the best stacking', pack ** 2)
print('(i pi/6) x (i pi/3)', (1j * pi / 6) * (1j * pi / 3), ' e to that', math.exp(-pi ** 2 / 18))
print('e^(i pi²/18)', cmath.exp(1j * pi ** 2 / 18), ' angle in degrees', math.degrees(pi ** 2 / 18), ' 10 x pi', 10 * pi)

print('== pi/2 - 1 and the numbers near 0.577')
g = 0.5772156649015329
vals = {'pi/2 - 1': pi / 2 - 1, 'staircase leftover': g, '1/sqrt 3': 1 / math.sqrt(3), 'e^(-pi²/18)': math.exp(-pi ** 2 / 18)}
for k, v in sorted(vals.items(), key=lambda t: t[1]): print(k, v)
print('window width', max(vals.values()) - min(vals.values()))
print('twice the sliver between a quarter circle and its triangle', 2 * (pi / 4 - 0.5))
print('i to the power i', (1j) ** (1j), ' e^(-pi/2)', math.exp(-pi / 2), ' e^(pi/2)', math.exp(pi / 2), ' pi/2 - sqrt 2', pi / 2 - math.sqrt(2))
print('ln(1/sqrt 3)', math.log(1 / math.sqrt(3)), ' -pi²/18', -pi ** 2 / 18)
print('9 ln 3', 9 * math.log(3), ' pi²', pi ** 2, ' off by percent', 100 * (9 * math.log(3) / pi ** 2 - 1))
center, w = 0.5773, 0.0007
hits = {}
for p in range(1, 31):
    for q in range(1, 31):
        r = Fr(p, q)
        tries = [('sqrt(%s)' % r, math.sqrt(r)), ('e^(-pi² x %s)' % r, math.exp(-pi ** 2 * r)), ('pi x %s' % r, pi * r), ('e^(-%s)' % r, math.exp(-r))]
        if r > 1: tries.append(('ln(%s)' % r, math.log(r)))
        for name, v in tries:
            if abs(v - center) <= w: hits[name] = round(v, 6)
print('simple shapes within 0.0007 of 0.5773 using fractions with parts up to 30:', sorted(hits.items(), key=lambda t: t[1]))

print('== Isolating pi from i = e^(i pi/2)')
mp.dps = 20
for k in range(-2, 4):
    lnI = mpc(0, 1) * (mpi / 2 + 2 * mpi * k)
    v = -2 * mpc(0, 1) * lnI
    print('extra full turns', k, ' -2 i ln i =', nstr(v, 10), ' in units of pi', nstr(v.real / mpi, 6))
print('solutions of x = e^(pi x/2):')
for k in range(-3, 4):
    x = -(2 / mpi) * lambertw(-mpi / 2, k)
    print(' branch', k, nstr(x, 10), ' check', nstr(abs(mexp(mpi * x / 2) - x), 3))

print('== Golden ratio in rows of lamps')
def chain(x, k=10):
    out = []
    for _ in range(k):
        a = math.floor(x); out.append(a); x = 1 / (x - a)
    return out
print('chain of the golden ratio', chain(phi), ' chain of the power of 2 that makes 3', chain(math.log2(3)))
print('golden lamp row distances', [round(phi ** n, 3) for n in range(6)], ' lights', [round(phi ** (-2 * n), 4) for n in range(5)])
print('golden lamp row total light (200 lamps)', sum(phi ** (-2 * n) for n in range(200)), ' golden ratio', phi)
print('evenly spaced row light a tenth of the way', pi ** 2 / math.sin(pi / 10) ** 2, ' (2 pi phi)²', (2 * pi * phi) ** 2)
print('evenly spaced row light three tenths of the way', pi ** 2 / math.sin(3 * pi / 10) ** 2, ' (2 pi/phi)²', (2 * pi / phi) ** 2)
print('sin 18 degrees', math.sin(pi / 10), ' 1/(2 phi)', 1 / (2 * phi), ' sin 54 degrees', math.sin(3 * pi / 10), ' phi/2', phi / 2)

print('== Golden angle against 137.036')
frac = 1 - 1 / phi
print('golden angle share of a turn', frac, ' degrees', 360 * frac, ' radians', 2 * pi * frac, ' gradians', 400 * frac)
print('1/0.0072973525643', 1 / 0.0072973525643, ' gap to the golden angle in degrees', 360 * frac - 1 / 0.0072973525643)
