"""Independent finite ribbon examples for the three cited mathematics notes.
Python 3.10+ and NumPy. No input files or network access. Run in this directory.
"""
import csv
from collections import Counter
from itertools import combinations, product
from math import comb, cos, pi
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def write_csv(name, rows):
    with (HERE / name).open("w", newline="", encoding="utf8") as file:
        out = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def edges(n, crossed):
    # Site i has vertices i and i+n. A crossed seam interchanges the two rails.
    out = [(i, n+i) for i in range(n)]
    for start in (0, n):
        out += [(start+i, start+i+1) for i in range(n-1)]
        out.append((start+n-1, n-start if crossed else start))
    assert len(set(tuple(sorted(e)) for e in out)) == 3*n
    assert set(Counter(x for edge in out for x in edge).values()) == {3}
    return out


def can_direct(n, links):
    # In degree 3, modulo-3 balance forces either all in or all out.
    neighbors = [[] for _ in range(2*n)]
    for i, j in links:
        neighbors[i].append(j)
        neighbors[j].append(i)
    label, todo = {0: 1}, [0]
    while todo:
        v = todo.pop()
        for u in neighbors[v]:
            if u in label:
                if label[u] == label[v]:
                    return False
            else:
                label[u] = -label[v]
                todo.append(u)
    assert len(label) == 2*n
    assert all(sum(label[i] for _ in neighbors[i]) % 3 == 0 for i in label)
    return True


def histogram(n, crossed):
    # Fix vertex 0 in group A to avoid counting complementary partitions twice.
    # The XORs compare membership across rungs, interior rail links, and ends.
    mask = (1 << n) - 1
    tally = Counter()
    for others in combinations([1 << i for i in range(1, 2*n)], n-1):
        flags = 1 + sum(others)
        a, b = flags & mask, flags >> n
        last_a, last_b = (b, a) if crossed else (a, b)
        shift_a = (a >> 1) | ((last_a & 1) << (n-1))
        shift_b = (b >> 1) | ((last_b & 1) << (n-1))
        size = (a ^ b).bit_count() + (a ^ shift_a).bit_count() + (b ^ shift_b).bit_count()
        tally[size] += 1
    assert sum(tally.values()) == comb(2*n, n)//2
    if n <= 8:  # Independent enumeration directly from the edge list
        links = edges(n, crossed)
        slow = Counter()
        for other in combinations(range(1, 2*n), n-1):
            group = {0, *other}
            slow[sum((i in group) != (j in group) for i, j in links)] += 1
        assert tally == slow
    return tally


def modes(n, crossed, links):
    # Compare the two symmetry sectors of the full ladder with the signed ring.
    H = 3*np.eye(2*n)
    for a, b in links:
        H[a, b] = H[b, a] = -1
    q = np.eye(n)
    even = np.vstack((q, q))/np.sqrt(2)
    odd = np.vstack((q, -q))/np.sqrt(2)
    even_H, odd_H = even.T @ H @ even, odd.T @ H @ odd
    np.testing.assert_allclose(even.T @ H @ odd, 0, atol=1e-12)
    # Opposite amplitudes cost two units through the unit-weight rungs.
    longitudinal = odd_H - 2*q
    signed = 2*q - np.eye(n, k=1) - np.eye(n, k=-1)
    signed[0, -1] = signed[-1, 0] = 1 if crossed else -1
    np.testing.assert_allclose(longitudinal, signed, atol=1e-12)
    vals = np.linalg.eigvalsh(longitudinal)
    expected = sorted(2-2*cos((2*k+int(crossed))*pi/n) for k in range(n))
    np.testing.assert_allclose(vals, expected, atol=1e-12)
    even_vals = np.linalg.eigvalsh(even_H)
    np.testing.assert_allclose(even_vals[0], 0, atol=1e-12)
    np.testing.assert_allclose(np.linalg.eigvalsh(H), sorted([*even_vals, *(2+vals)]), atol=1e-12)
    return np.where(abs(vals) < 1e-12, 0., vals)


def glue():
    # Eight qubits in the order L0,L1,R0,R1 on strip I, then the same on II.
    # Conditional on fixed Bell outcomes, compare two possible rail matchings.
    # Each row index is a left-end configuration, each column a right-end one.
    psi = np.zeros((16, 16))
    for i in range(4):
        for j in range(4):
            psi[4*i+j, 4*i+j] = 1/4
    # Test vectors for the two Bell projections on the selected end.
    def test(crossed):
        v = np.zeros(16)
        for x, y in product([0, 1], repeat=2):
            i = 2*x+y
            j = 2*y+x if crossed else i
            v[4*i+j] = .5
        assert v @ v == 1
        return v
    rows = []
    for first, second in product((0, 1), repeat=2):
        v, w = test(first), test(second)
        for coherent in (True, False):
            # For the dephased input add probabilities of independent alternatives.
            if coherent:
                p1 = np.sum((psi @ v)**2)
                joint = (w @ psi @ v)**2
            else:
                p1 = np.sum((psi**2) @ (v**2))
                joint = (w**2) @ (psi**2) @ (v**2)
            assert p1 == 1/16
            expected = (1 if first == second else 1/4) if coherent else (1/4 if first == second else 1/8)
            assert joint/p1 == expected
            rows.append(dict(input='Bell pairs' if coherent else 'classical mixture',
                             first_crossed=first, second_crossed=second,
                             first_success=p1, both_success=joint, second_given_first=joint/p1))
    return rows


def refinement():
    # Keep physical length L and propagation speed c at 1. Use the two
    # possible signs across the seam. Compare matrix, mode and continuum.
    rows = []
    for n in [8, 16, 32, 64, 128, 256, 512, 1024]:
        h = 1/n
        f = np.cos(pi*np.arange(n)/n)
        op = 2*f - np.roll(f, 1) - np.roll(f, -1)
        op[0] += 2*f[-1]
        op[-1] += 2*f[0]
        raw = float(f @ op/(f @ f))
        np.testing.assert_allclose(op, raw*f, atol=1e-12)
        np.testing.assert_allclose(raw, 4*np.sin(pi/(2*n))**2, atol=1e-13)
        scaled = raw/h**2
        rows.append(dict(points=n, h=h, raw=raw, frequency_squared=scaled,
                         angular_frequency=scaled**.5, cycles_per_time=scaled**.5/(2*pi)))
    assert all(a['raw'] > b['raw'] and a['frequency_squared'] < b['frequency_squared'] < pi**2
               for a, b in zip(rows, rows[1:]))
    return rows


def main():
    results, cuts, spectrum = [], [], []
    for n in range(3, 13):
        for crossed in [False, True]:
            name = 'Mobius' if crossed else 'ordinary'
            links = edges(n, crossed)
            directed = can_direct(n, links)
            counts = histogram(n, crossed)
            vals = modes(n, crossed, links)
            assert directed == (n % 2 == int(crossed))
            assert min(counts) == (3 if n == 3 and not crossed else 4+n%2)
            assert max(counts) == 3*n - (0 if directed else 2)
            results.append(dict(rungs=n, seam=name, vertices=2*n, edges=len(links),
                                mod3_balance=directed, partitions=sum(counts.values()),
                                min_cut=min(counts), max_cut=max(counts),
                                min_count=counts[min(counts)], max_count=counts[max(counts)],
                                odd_longitudinal_floor=round(float(vals[0]), 12)))
            cuts.extend(dict(rungs=n, seam=name, cut=k, count=v) for k, v in sorted(counts.items()))
            spectrum.extend(dict(rungs=n, seam=name, rank=i+1, odd_longitudinal=round(float(v), 12),
                                 odd_unit_rungs=round(2+float(v), 12)) for i, v in enumerate(vals))
    write_csv('ladders.csv', results)
    write_csv('cuts.csv', cuts)
    write_csv('modes.csv', spectrum)
    write_csv('gluing.csv', glue())
    write_csv('refinement.csv', refinement())
    print(sum(r['partitions'] for r in results), 'unordered equal partitions across',len(results),'graphs')
    print('All checks passed.')


if __name__ == '__main__':
    main()
