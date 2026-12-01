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
