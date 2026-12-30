"""Independent 1-D quadrature check of the timing and angle between flip centers.
Needs SciPy and comparison.csv from node compare.cjs. No time stepping.
"""
from csv import DictReader
from math import pi, radians, sin, cos, hypot, sqrt
from pathlib import Path
from scipy.integrate import quad

def cadence(A,B,C,error,rpm):
    b = rpm * pi/30 * cos(radians(error))
    c = rpm * pi/30 * sin(radians(error))
    L = hypot(B*b, C*c)
    twice_energy = B*b*b + C*c*c
    P = B*(C-B)/(A*(C-A))
    Q = B*(B-A)/(C*(C-A))
    scale = (C-A)*sqrt(P)/B

    def dt(theta):
        return 1/(scale*sqrt(c*c + Q*b*b*sin(theta)**2))

    def dphi(theta):
        w1sq = P*b*b*sin(theta)**2
        az_rate = (twice_energy - A*w1sq)/(L*(1-A*A*w1sq/(L*L)))
        return az_rate*dt(theta)

    def half(f):
        return quad(f,0,pi/2,epsabs=1e-11,epsrel=1e-11)[0]
    start_to_mid = half(dt)
    return start_to_mid, 2*start_to_mid, half(dphi)/pi

with Path(__file__).with_name('comparison.csv').open() as f:
    for row in DictReader(f):
        A,B,C,error,speed = [float(row[k]) for k in ('I1','I2','I3','release_error_deg','rpm')]
        if not (A<B<C and error>0):
            # Only for the selected 60 s controls. A diameter can drift later.
            assert int(row['reversals_60s'])==0
            continue
        actual=cadence(A,B,C,error,speed)
        measured=[float(row[k]) for k in ('first_midpoint_s','mean_midpoint_spacing_s','mean_turns_between_midpoints')]
        print(row['model'],error,speed,'rpm',*(round(x,7) for x in actual))
        assert max(abs(x-y) for x,y in zip(actual,measured)) < 1e-5
print('All checks passed.')
