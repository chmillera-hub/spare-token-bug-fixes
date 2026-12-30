"""Checks for The Ribbon Inside the Noodle. Run with Python 3 and NumPy.

Coordinates are ordered x,y,u,v,t,s,z as in arXiv:2612.30255v1 (2.17).
Finite checks complement the algebra in the essay. They do not test M theory,
the flux quantization argument or the stability of the proposed vacuum.
"""
from itertools import product
from math import cos, isclose, pi, sin

import numpy as np


# One period is 24 integer marks. A positive x step changes t by -4y.
D = 24
H = D // 2


def reduce_point(x, y, u, v, t, s, z):
    t += 4 * (x // D) * y
    return tuple(j % D for j in (x, y, u, v, t, s, z))


def images(x, y, u, v, t, s, z):
    # A4, B4, P, Omega in order. The constant c4 equals one period.
    yield reduce_point(-x, y + H, -u, v, -t + D, -s + H, z)
    yield reduce_point(x + H, -y, u, -v, -t + 2*y, -s, z)
    yield reduce_point(x, y, u, v, t, s, -z)
    yield reduce_point(x, y, u + H, v + H, t + H, s + H, H - z)


def orbit(q):
    seen = {q}
    todo = [q]
    while todo:
        for r in images(*todo.pop()):
            if r not in seen:
                seen.add(r)
                todo.append(r)
    return seen


def on_first_slice(q):
    _, y, u, _, _, s, z = q
    return y == u == s == 0 and z == D // 8


def on_second_slice(q):
    x, y, _, _, t, s, z = q
    return x == 1 and y == 3 and t == s and z <= H


def new_coordinates(q):
    _, _, u, v, _, sigma, z = q
    return (u - sigma) % D, (v - sigma) % D, sigma, z - D // 4


def wave(q):
    x, _, _, v, _, _, _ = q
    return cos(2*pi*x/D) * sin(4*pi*v/D)


def check_slices():
    count = 0
    for x, v, t in product(range(D), repeat=3):
        q = (x, 0, 0, v, t, 0, D // 8)
        expected = {q, reduce_point(x + H, 0, 0, -v, -t, 0, D // 8)}
        points = orbit(q)
        assert len(points) == 16
        assert set(filter(on_first_slice, points)) == expected
        assert all(isclose(wave(q), wave(p), abs_tol=1e-12) for p in points)
        count += 1
    print("Half-turn slice and wave, starting points checked:", count)

    count = 0
    grid = range(0, D, 3)
    for u, v, sigma, z in product(grid, grid, grid, range(H + 1)):
        q = (1, 3, u, v, sigma, sigma, z)
        other = reduce_point(1, 3, u + H, v + H, sigma + H, sigma + H, H - z)
        assert set(filter(on_second_slice, orbit(q))) == {q, other}
        a, b, r, w = new_coordinates(q)
        assert new_coordinates(other) == (a, b, (r + H) % D, -w)
        count += 1
    print("Flux region, starting points checked:", count)


def ring(n, sign):
    matrix = 2*np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    matrix[0, -1] = matrix[-1, 0] = -sign
    return matrix


def check_waves(n=8):
    # Walk one rail, cross the seam, walk the other, cross back.
    loop = ring(2*n, 1)
    change = np.kron(np.array([[1, 1], [1, -1]]) / np.sqrt(2), np.eye(n))
    split = change.T @ loop @ change
    assert np.allclose(split[:n, :n], ring(n, 1))
    assert np.allclose(split[n:, n:], ring(n, -1))
    assert np.allclose(split[:n, n:], 0)
    assert np.allclose(split[n:, :n], 0)
    for sign in (1, -1):
        print("Seam sign", sign, np.linalg.eigvalsh(ring(n, sign)).round(6))
    assert np.isclose(np.linalg.eigvalsh(ring(n, -1))[0], 2 - 2*cos(pi/n))
    for m in (8, 16, 32, 64, 128):
        print("Fixed unit length, sites", m, "lowest odd value", m*m*(2 - 2*cos(pi/m)))


if __name__ == "__main__":
    check_slices()
    check_waves()
