"""Checks for the Mobius pixel section of mobius-strip-picture-of-physics/README.md.
Compares the vibration energies of a ring of 8 pixels with a plain join and with a Mobius
flip (the last pixel hands its value to the first pixel upside down) and computes the
stretched sums 1 + 2 + 3 + ... and 1/2 + 3/2 + 5/2 + ... with the zeta function."""
import numpy as np
from mpmath import zeta, mpf
N = 8
A = np.zeros((N, N))
for j in range(N):
    A[j, j] = 2
    A[j, (j + 1) % N] -= 1
    A[(j + 1) % N, j] -= 1
B = A.copy()
B[N - 1, 0] = 1
B[0, N - 1] = 1
print("plain ring energies", np.round(sorted(np.linalg.eigvalsh(A)), 4))
print("Mobius ring energies", np.round(sorted(np.linalg.eigvalsh(B)), 4))
print("plain stretched sum 1 + 2 + 3 + ...", zeta(-1))
print("Mobius stretched sum 1/2 + 3/2 + 5/2 + ...", zeta(-1, mpf(1) / 2))
