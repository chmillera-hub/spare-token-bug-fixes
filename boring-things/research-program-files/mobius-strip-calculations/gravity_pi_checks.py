# Checks for the page gravity-pi-reflection.md in the folder mobius-strip-picture-of-physics.
# Covers gravity of 9.81 against pi squared and the places where pi sits inside the laws of gravity.
import math
pi = math.pi
c = 2.99792458e8
G = 6.674e-11
hbar = 1.054571817e-34
kB = 1.380649e-23
g = 9.80665

print('== Gravity against pi squared')
print('pi squared', round(pi ** 2, 5), '  standard gravity', g, '  gap', round(pi ** 2 - g, 5), '  gap share', round((pi ** 2 - g) / pi ** 2, 5))
print('length of a pendulum whose full swing takes 2 seconds = gravity / pi squared =', round(g / pi ** 2, 4), 'meters')
print('full swing of a 1 meter pendulum = 2 pi x square root(1/gravity) =', round(2 * pi * math.sqrt(1 / g), 4), 'seconds')
for lat in [0, 45, 90]:
    p = math.radians(lat)
    gl = 9.780327 * (1 + 0.0053024 * math.sin(p) ** 2 - 0.0000058 * math.sin(2 * p) ** 2)
    print('sea level gravity at latitude', lat, '=', round(gl, 4), '  2-second pendulum length', round(gl / pi ** 2, 4))
print('standard gravity in feet per second squared', round(g / 0.3048, 2))

print('== Unit-free gravity numbers')
mp = 1.67262192e-27
me = 9.1093837e-31
q = 1.602176634e-19
eps0 = 8.8541878128e-12
print('gravity strength between two protons G mp^2 / (hbar c) =', G * mp * mp / (hbar * c))
print('electric push over gravity pull for a proton and an electron =', q * q / (4 * pi * eps0 * G * mp * me))
print('1 / (electric strength q^2 / (4 pi eps0 hbar c)) =', round(1 / (q * q / (4 * pi * eps0 * hbar * c)), 3))

print('== Spreading over spheres in 2 and 3 and 4 dimensions')
print('circle 2 pi =', round(2 * pi, 5), '  sphere surface 4 pi =', round(4 * pi, 5), '  surface of the round shape in 4 dimensions 2 pi^2 =', round(2 * pi ** 2, 5))

print('== Circles falling short of flat space pi')
GMe = 3.986004418e14
Re = 6.371e6
GMs = 1.32712440018e20
Rs = 6.957e8
for name, GM, R in [('Earth surface', GMe, Re), ('Sun surface', GMs, Rs)]:
    x = 2 * GM / (R * c * c)
    print(name, '  2GM/(R c^2) =', x, '  shortfall of circumference growth per measured step =', 1 - math.sqrt(1 - x))
print('at the edge of a black hole 2GM/(R c^2) = 1 so the shortfall is 1 - square root(0) = 1')

print('== Measured and predicted effects')
print('light bending at the edge of the Sun 4GM/(c^2 R) =', round(4 * GMs / (c * c * Rs) * 180 / pi * 3600, 3), 'arcseconds')
a = 5.7909e10
ecc = 0.2056
per_orbit = 6 * pi * GMs / (c * c * a * (1 - ecc * ecc))
print('extra turn of Mercury per century =', round(per_orbit * (36525 / 87.969) * 180 / pi * 3600, 2), 'arcseconds')
Ms = GMs / G
rs = 2 * GMs / c ** 2
print('black hole with the mass of the Sun: edge radius', round(rs, 1), 'm  edge area 4 pi r^2 =', round(4 * pi * rs ** 2), '  16 pi G^2 M^2 / c^4 =', round(16 * pi * GMs ** 2 / c ** 4))
print('predicted glow temperature hbar c^3 / (8 pi G M k) =', hbar * c ** 3 / (8 * pi * G * Ms * kB), 'kelvin')

print('== Adding gravity levels at whole-number distances')
z2 = pi ** 2 / 6
print('levels at 1 to 5 radii', [round(g / n ** 2, 3) for n in range(1, 6)], '  sum of every level = g x pi^2/6 =', round(g * z2, 3))
print('row of equal beads: total pull over the pull of the nearest bead =', round(sum(1 / n ** 2 for n in range(1, 10 ** 6)), 6), '  pi^2/6 =', round(z2, 6), '  share of the nearest bead', round(1 / z2, 4))
print('energy to lift 1 kg out of Earth gravity g x R =', round(g * Re / 1e6, 2), 'million joules   staircase version x pi^2/6 =', round(g * Re * z2 / 1e6, 2))
print('prime families of beads: powers of 2 pull', sum(1 / 4 ** k for k in range(60)), ' powers of 3 pull', sum(1 / 9 ** k for k in range(60)), ' powers of 5 pull', round(sum(1 / 25 ** k for k in range(60)), 6), '= 25/24')

print('== Gravity set to exactly pi squared (the 2-second pendulum meter)')
newm = g / pi ** 2
print('new meter in today meters', round(newm, 6))
print('levels in new units', [round(pi ** 2 / n ** 2, 4) for n in range(1, 6)], '  sum pi^4/6 =', round(pi ** 4 / 6, 4))
print('15 x (1 + 1/16 + 1/81 + ...) =', round(15 * sum(1 / n ** 4 for n in range(1, 100000)), 4), '  15 x (1 + 1/16) =', 15 * (1 + 1 / 16))
for L in [1, 2, 4, 16, pi ** 2 / 4, math.e ** 2 / 4]:
    print('pendulum length', round(L, 4), 'new meters swings in', round(2 * math.sqrt(L), 4), 'seconds')
Rn = Re / newm
print('Earth radius in new meters', round(Rn), '  low orbit 2 x square root(radius) =', round(2 * math.sqrt(Rn)), 'seconds =', round(2 * math.sqrt(Rn) / 60, 1), 'minutes   tunnel', round(math.sqrt(Rn) / 60, 1), 'minutes')
print('fall in the first second pi^2/2 =', round(pi ** 2 / 2, 4), 'new meters   speed of light', round(c / newm), 'new meters per second')

print('== The tunnel through the Earth under both meters')
t_today = pi * math.sqrt(Re / g)
t_new = math.sqrt(Re / newm)
t_strong = pi * math.sqrt(Re / pi ** 2)
print('today meter', round(t_today, 1), 's =', round(t_today / 60, 2), 'min   pendulum meter square root of radius', round(t_new, 1), 's   gravity truly 9.8696', round(t_strong, 1), 's =', round(t_strong / 60, 2), 'min   difference', round(t_today - t_strong, 1), 's')
print('top speed at the center: today', round(math.sqrt(g * Re)), 'm/s   new units', round(math.sqrt(pi ** 2 * Re / newm)), 'new m/s')
