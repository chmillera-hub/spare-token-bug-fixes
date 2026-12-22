"""Verify the same-shape family, its momenta and local edge stretch.

Run python check.py with NumPy installed. Units are arbitrary, total mass
is one, pattern speed is +1 radian per time unit. Mass is uniform in
material coordinates u, v, so it need not be uniform per unit surface area.
This prescribes motions. It does not solve for drives or constitutive laws.
"""
import csv
from pathlib import Path
import numpy as np

R, W = 1.05, 0.46
TAU = 2 * np.pi


def pose(u, v, a, k):
    """Location of a fixed material label. Keep angles unwrapped."""
    phi = u + k*a
    h = u/2 + (k-1)*a/2
    rho = R + v*np.cos(h)
    return np.stack((rho*np.cos(phi), rho*np.sin(phi), v*np.sin(h)), axis=-1)


def rigid(u, v, a):
    """Construct the original ribbon first. Then rotate the Cartesian points."""
    rho = R + v*np.cos(u/2)
    x, y, z = rho*np.cos(u), rho*np.sin(u), v*np.sin(u/2)
    c, s = np.cos(a), np.sin(a)
    return np.stack((x*c-y*s, x*s+y*c, z), axis=-1)


def norm(x):
    return np.linalg.norm(x, axis=-1)


def stretch():
    """Follow one short edge segment from inward to outward and compare lengths."""
    d = 1e-5
    def length(a):
        return norm(pose(d, -W, a, 0) - pose(-d, -W, a, 0))
    measured = length(TAU)/length(0)
    exact = np.hypot(R+W, W/2)/np.hypot(R-W, W/2)
    assert abs(exact-measured) < 1e-9
    print(f'Radius ratio {(R+W)/(R-W):.8f}, edge length ratio {measured:.8f}')


def run():
    # Integrate over 128 stations and 6 Gauss-Legendre nodes across the strip.
    # The width integration includes symmetric weights and is exact on quadratics.
    u = TAU*np.arange(128)[:, None]/128
    v, weights = np.polynomial.legendre.leggauss(6)
    v *= W
    mass = weights/(2*len(u))
    h = 1e-5
    I = R**2 + W**2/6
    B = W**2/12
    rows = []
    for i in range(-20, 21):
        k = i/20
        Lz = k*I
        K = (k**2*I + (k-1)**2*B)/2
        deviations = np.zeros(5)
        for a in np.linspace(0, 2*TAU, 97):
            p = pose(u, v, a, k)
            # This shift maps the full label domain onto itself, with the
            # half-twist seam (u + 2*pi, v) ~ (u, -v). Test that seam explicitly.
            q = rigid(u + (k-1)*a, v, a)
            seam = pose(u[:1]+TAU, v, a, k) - pose(u[:1], -v, a, k)
            # Keep labels fixed when calculating material velocities.
            vel = (pose(u, v, a+h, k)-pose(u, v, a-h, k))/(2*h)
            L = np.sum(np.cross(p, vel)*mass[:, None], axis=(0, 1))
            energy = np.sum(norm(vel)**2*mass)/2
            cm = np.sum(p*mass[:, None], axis=(0, 1))
            deviations = np.maximum(deviations, [norm(p-q).max(), norm(seam).max(),
                                     norm(cm), abs(L[2]-Lz), abs(energy-K)])
            transverse = -k*B*np.array([-np.sin(a), np.cos(a)])
            assert norm(L[:2] - transverse) < 1e-9
            if k == 0:
                assert norm(L) < 1e-9
        assert np.all(deviations < [1e-12, 1e-12, 1e-12, 1e-8, 1e-8])
        rows.append([k, Lz, K, *deviations])

    # Negative control. At the outermost point of the rigid shape, the roll
    # angle must be zero modulo pi. A 0.4 roll rate at phase 2 fails this.
    a = 2.0
    mismatch = W*(1-abs(np.cos(a/2 - .4*a)))
    assert mismatch > .009
    print(f'Wrong-rate radial deficit at the outermost station {mismatch:.8f}')
    # At one lap the rolled mark is on the other half. At two it is back.
    assert norm(pose(0, W, TAU, 0) - pose(0, -W, 0, 0)) < 1e-12
    assert norm(pose(0, W, 2*TAU, 0) - pose(0, W, 0, 0)) < 1e-12
    # A quarter lap distinguishes the two opposing orbits.
    assert pose(0, 0, TAU/4, 1)[1] > 1 and pose(0, 0, TAU/4, -1)[1] < -1
    # Even the reverse orbit restores every label after one shape lap.
    for k, laps in [(1, 1), (0, 2), (-1, 1)]:
        assert norm(pose(u, v, laps*TAU, k) - pose(u, v, 0, k)).max() < 1e-12
    print('Largest residuals for position, seam, center of mass, Lz and K')
    print(np.max(np.array(rows)[:, 3:], axis=0))
    print(f'Spin K / roll K {I/B:.6f}')
    with Path(__file__).with_name('motion-checks.csv').open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['k', 'predicted_Lz', 'predicted_K', 'max_position_error',
                      'max_seam_error', 'max_center_offset', 'max_Lz_error', 'max_K_error'])
        for row in rows:
            out.writerow([f'{x:.12g}' for x in row])


if __name__ == '__main__':
    stretch()
    run()
