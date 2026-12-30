"""Layers of squares or cubes built around one starting square or cube.

Four rules: flat with corner contact, flat with side contact only,
solid with corner contact, solid with face contact only.
Each layer is counted directly by listing grid spots, then compared with a formula.
Run: python3 layers_around_a_cube.py
"""
from itertools import product


def count_layer(dim, k, corners):
    pts = product(range(-k, k + 1), repeat=dim)
    if corners:   # every spot within k steps when diagonal steps are allowed
        return sum(1 for p in pts if max(abs(c) for c in p) == k)
    return sum(1 for p in pts if sum(abs(c) for c in p) == k)  # straight steps only


for dim, corners, label, formula in (
        (2, True, "flat with corner contact", lambda k: 8 * k),
        (2, False, "flat with side contact only", lambda k: 4 * k),
        (3, True, "solid with corner contact", lambda k: 24 * k * k + 2),
        (3, False, "solid with face contact only", lambda k: 4 * k * k + 2)):
    layers = [count_layer(dim, k, corners) for k in range(1, 7)]
    totals = [1]
    for c in layers:
        totals.append(totals[-1] + c)
    print(label, "layers:", layers, "formula matches:", layers == [formula(k) for k in range(1, 7)], "totals:", totals)
