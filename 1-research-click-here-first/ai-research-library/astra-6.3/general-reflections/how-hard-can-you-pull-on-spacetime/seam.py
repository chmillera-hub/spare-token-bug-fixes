"""A sign-reversing spring on an eight-site chain, plus two geometry checks.

Run with Python 3 and NumPy. The seam experiment is a mechanical analogy
developed in the essay, outside the M-theory model of arXiv:2612.30255v1.
"""
from math import cos, pi

import numpy as np


def geometry():
    # Eq. (A.36) acts on (y, t), not the small (v, t) disk of the first essay.
    B = np.array([[-1, 0], [2, -1]])
    assert np.array_equal(B @ B, [[1, 0], [-4, 1]])
    assert np.array_equal(B @ [0, 1], [0, -1])
    # Isolated exterior in eq. (3.1). r is in units of the 11d Planck length.
    for r in (7, 16):
        K = 1 - pi / r**3
        print(f"r = {r}, K = {K:.9f}, parallel length factor {K**(-1/6):.9f}, "
              f"transverse factor {K**(1/3):.9f}")


def test_seam(n):
    # D computes ordinary differences along the OPEN path.
    D = np.diff(np.eye(n), axis=0)
    path = D.T @ D
    s = np.eye(n)[-1] + np.eye(n)[0]
    seam = np.outer(s, s)
    j = np.arange(n)
    pinned = np.cos(pi * (j + 0.5) / n)
    lam = 2 - 2*cos(pi/n)
    assert np.allclose(s @ pinned, 0)
    print(f"\n{n} sites. Columns are seam stiffness, first and second eigenvalues.")
    prev = np.inf
    for g in (1, .75, .5, .1, 0):
        M = path + g * seam
        a, b = np.linalg.eigvalsh(M)[:2]
        assert np.allclose(M @ pinned, lam * pinned)
        assert np.isclose(b, lam) and a <= prev + 1e-12
        if g == 1:
            assert np.isclose(a, lam)
        if g == 0:
            assert np.isclose(a, 0)
        prev = a
        print(f"{g:4.2f} {abs(a):.8f} {b:.8f}")
    # Control. Weakening all bonds multiplies both eigenvalues.
    assert np.allclose(np.linalg.eigvalsh(.5 * (path + seam))[:2], lam / 2)
    # Alternate ending. Redistribute twist between two equally long halves.
    # Theta=pi, length=1, mean compliance=1 with values 1/2 and 3/2.
    # Energy = 1/2 * integral(twist_rate**2 / compliance).
    c = np.array([0.5, 1.5])
    uniform = .5 * np.mean(pi**2 / c)
    relaxed = .5 * np.mean((pi*c)**2 / c)
    assert np.isclose((pi*c).mean(), pi)
    assert np.isclose(relaxed / uniform, .75)


def compare_loads(n=8):
    """Same length, norm and energy. Different displacements across the seam."""
    theta = pi * (np.arange(n) + .5) / n
    q1, q2 = np.cos(theta), np.sin(theta)
    def energies(q):
        joint = .5 * (q[-1] + q[0])**2
        return joint + .5 * np.diff(q) @ np.diff(q), joint
    full1, seam1 = energies(q1)
    full2, seam2 = energies(q2)
    assert np.isclose(q1 @ q1, q2 @ q2)
    assert np.isclose(full1, full2)
    assert np.isclose(seam1, 0) and np.isclose(seam2 / full2, 2/n)
    print("Total and seam energies for cosine and sine:", energies(q1), energies(q2))
    assert seam1 < .04 < seam2


def pulse(padding, time=12.0, n=8):
    """A unit velocity impulse just after opening, without any stored strain.

    Compare free ends (padding=0) with identical spring chains on both sides.
    All sites have mass 1, stiffnesses are 1, and omega is in inverse time units.
    Interface springs are kept separate from the energy on the original sites.
    """
    m = n + 2*padding
    D = np.diff(np.eye(m), axis=0)
    eigen, U = np.linalg.eigh(D.T @ D)
    omega = np.sqrt(np.maximum(eigen, 0))
    initial = np.zeros(m)
    initial[padding + n//2 - 1] = 1
    modes = U.T @ initial
    # At zero frequency, sin(omega*time)/omega tends to time.
    q = U @ (modes * time * np.sinc(omega*time/pi))
    v = U @ (modes * np.cos(omega*time))
    e_site, e_bond = .5*v**2, .5*np.diff(q)**2
    stop = padding + n
    inside = e_site[padding:stop].sum() + e_bond[padding:stop-1].sum()
    interface = 0. if padding == 0 else e_bond[[padding-1, stop-1]].sum()
    total = e_site.sum() + e_bond.sum()
    assert np.isclose(total, .5)
    return np.array([inside, interface, total - inside - interface]) / total


def test_pulse():
    free, extended = pulse(0), pulse(48)
    assert np.allclose(free, [1., 0., 0.])
    assert np.allclose(extended, pulse(96), rtol=0, atol=1e-11)
    print("Fractions at time 12. Interior, interface, exterior:")
    print("Free:", free, "Extended:", extended)


if __name__ == "__main__":
    compare_loads()
    test_pulse()
    geometry()
    for size in (8, 16, 32):
        test_seam(size)
