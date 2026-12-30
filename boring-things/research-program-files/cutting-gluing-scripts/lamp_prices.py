# How random straight cuts turn into a price for sharing one bit among several points
# Run with: python3 lamp_prices.py   (needs numpy)
import numpy as np, math
rng = np.random.default_rng(7)

def ngon(n):
    r = 0.5 / math.sin(math.pi / n); a = 2 * math.pi * np.arange(n) / n
    return np.stack([r * np.cos(a), r * np.sin(a)], 1)

def cut_price(P, lines=4_000_000):    # average width seen from a random direction times pi/2 so that two points cost their distance
    R = np.max(np.hypot(P[:, 0], P[:, 1])) + 0.1
    th = rng.uniform(0, math.pi, lines); c = rng.uniform(-R, R, lines)
    s = np.outer(np.cos(th), P[:, 0]) + np.outer(np.sin(th), P[:, 1]) > c[:, None]
    k = s.sum(1); return np.mean((k > 0) & (k < len(P))) * 2 * R * math.pi / 2

def shortest_network(P):              # shortest network of straight cables with extra junctions allowed
    n = len(P)
    if n == 2: return np.linalg.norm(P[0] - P[1])
    if n >= 6: return float(n - 1)    # proven result for regular polygons with 6 or more sides: all sides but one
    # n = 3 or 4 or 5: chain of n-2 junctions, junction i holds corner i+1 and the ends hold two corners. Improve by weighted averaging.
    J = np.array([P[i + 1] * .5 + P.mean(0) * .5 for i in range(n - 2)])
    links = [(0, 'P', 0)] + [(i, 'P', i + 1) for i in range(n - 2)] + [(n - 3, 'P', n - 1)] + [(i, 'J', i + 1) for i in range(n - 3)]
    for _ in range(200000):
        num = np.zeros_like(J); den = np.zeros(len(J))
        for i, kind, j in links:
            q = P[j] if kind == 'P' else J[j]; w = 1 / max(np.linalg.norm(J[i] - q), 1e-15)
            num[i] += w * q; den[i] += w
            if kind == 'J': num[j] += w * J[i]; den[j] += w
        new = num / den[:, None]
        if np.max(np.abs(new - J)) < 1e-14: break
        J = new
    return sum(np.linalg.norm(J[i] - (P[j] if k == 'P' else J[j])) for i, k, j in links)

print("two points one step apart: price from random cuts", round(cut_price(np.array([[0, 0], [1, 0.]])), 4), " exact 1")
for n in range(3, 9):
    P = ngon(n); L = shortest_network(P)
    print(f"{n} corners with sides of 1: price from random cuts {cut_price(P):.4f}  half the rope {n / 2}  shortest cable network {L:.4f}  saving {100 * (1 - n / 2 / L):.1f}%")
C = np.stack([.5 * np.cos(np.linspace(0, 2 * math.pi, 361)[:-1]), .5 * np.sin(np.linspace(0, 2 * math.pi, 361)[:-1])], 1)
print("360 points around a circle of width 1: price", round(math.pi / 2, 4), " (half of 360 short sides =", round(360 * math.sin(math.pi / 360) / 2, 4), ")")

print("\nWhere the 1.5 comes from: three wires around a triangle and labels i j k from 0 to q-1")
print("Corner A sees (i j) and corner B sees (j k) and corner C sees (k i). Multiply each entry by e to the power (i+j+k-s)^2 which splits into corner parts.")
print("As e shrinks to 0 only the entries with i+j+k = s stay and each corner's pair then names the whole triple.")
for q in (2, 3, 4, 5, 10, 32, 100, 1000, 10 ** 6, 10 ** 12):
    if q <= 100:
        best = 0
        for s in range(0, 3 * q - 2):
            T = [(i, j, s - i - j) for i in range(q) for j in range(q) if 0 <= s - i - j < q]
            assert len({(i, j) for i, j, k in T}) == len({(j, k) for i, j, k in T}) == len({(k, i) for i, j, k in T}) == len(T)
            best = max(best, len(T))
        assert best == -(-3 * q * q // 4)
    shared = -(-3 * q * q // 4)
    print(f"   q = {q}: wire bits {3 * math.log2(q):.3f}  shared values {shared}  shared bits {math.log2(shared):.3f}  wire per shared bit {3 * math.log2(q) / math.log2(shared):.4f}")

print("\nNumbers for q = 3 with e = 0.01: biggest entry that should vanish and count of entries that stay at 1")
q, s, e = 3, 3, 0.01
V = [e ** ((i + j + k - s) ** 2) for i in range(q) for j in range(q) for k in range(q)]
print("   entries equal to 1:", sum(v == 1 for v in V), "  largest other entry:", max(v for v in V if v != 1))
for i in range(q):
    for j in range(q):
        for k in range(q):
            local = (i * i + 2 * i * j - 2 * s * i) + (j * j + 2 * j * k - 2 * s * j) + (k * k + 2 * k * i - 2 * s * k) + s * s
            assert local == (i + j + k - s) ** 2

print("\nWhy plain averaging of cuts is not enough: four corners of a square with one sideways wire and one up-down wire")
r2 = math.sqrt(2)
print(f"   sideways wire alone {r2:.4f} and up-down wire alone {r2:.4f} so a fair rule needs {2 * r2:.4f} for the pair side by side but averaging the two midline cuts gives {math.sqrt(3 * 3):.4f}")

print("\nHow much price survives two kinds of error: share kept = 1 - log2(1 + 3 x rounding error) - b/(b+q)")
for er, b, qq in ((0.01, 1, 99), (0.001, 1, 999), (0.0001, 10, 99990)):
    print(f"   rounding error {er} with b = {b} and q = {qq}: keeps {100 * (1 - math.log2(1 + 3 * er) - b / (b + qq)):.2f}%")
