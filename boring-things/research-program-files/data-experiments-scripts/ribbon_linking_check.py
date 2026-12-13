"""Checks for the ribbon calculator section of mobius-strip-picture-of-physics/README.md.
Measures how many times one loop winds through another loop (two chain links) with an area
calculation built from decimals and shows that coarse or noisy measurements still round to
the exact whole number because the true answer can only be a whole number."""
import numpy as np
rng = np.random.default_rng(1)
def link(n, noise):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    A = np.stack([np.cos(t), np.sin(t), 0 * t], 1)
    B = np.stack([1 + np.cos(t), 0 * t, np.sin(t)], 1)
    A = A + noise * rng.standard_normal(A.shape)
    B = B + noise * rng.standard_normal(B.shape)
    dA = np.roll(A, -1, 0) - A
    dB = np.roll(B, -1, 0) - B
    s = 0.0
    for i in range(n):
        r = A[i] - B
        d = np.linalg.norm(r, axis=1) ** 3
        s += np.sum(np.einsum('ij,ij->i', np.cross(dA[i], dB), r) / d)
    return s / (4 * np.pi)
for n, noise in [(20, 0), (60, 0), (200, 0), (200, 0.05), (200, 0.15)]:
    v = link(n, noise)
    print(f"{n} points per loop with shaking {noise}: {v:.5f} rounds to {round(v)}")
