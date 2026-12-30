"""Rebuild the prime staircase from zeta zeros alone.

psi_N(x) = x - sum over first N zero pairs of 2*Re(x^rho/rho) - ln(2 pi) - 0.5*ln(1 - x^-2)
theta_N(x) = psi_N(x) - psi_N(x^(1/2)) - psi_N(x^(1/3))   (valid for x < 32, Mobius weights 1, -1, -1)
No prime is used anywhere: the zeros come from mpmath.zetazero, which evaluates zeta
with sums over whole numbers.
"""
import json, math, time
import mpmath as mp

mp.mp.dps = 20
NMAX = 300
t0 = time.time()
zeros = [complex(mp.zetazero(k)) for k in range(1, NMAX + 1)]
print("computed", NMAX, "zeros in", round(time.time() - t0, 1), "s")
print("first five heights:", [round(z.imag, 4) for z in zeros[:5]])
print("check zeta at first zero:", abs(complex(mp.zeta(zeros[0]))))

def psi(x, n):
    s = x - math.log(2 * math.pi) - 0.5 * math.log(1 - x ** -2)
    lx = math.log(x)
    for r in zeros[:n]:
        s -= 2 * (complex(math.e) ** 0 * (x ** r) / r).real
    return s

def theta(x, n):
    return psi(x, n) - psi(x ** 0.5, n) - psi(x ** (1 / 3), n)

def true_theta(x):
    tot = 0.0
    for p in range(2, int(x) + 1):
        if all(p % d for d in range(2, int(p ** 0.5) + 1)):
            tot += math.log(p)
    return tot

xs = [round(1.5 + 0.1 * i, 2) for i in range(int((30 - 1.5) / 0.1) + 1)]
out = {"x": xs}
for n in (10, 100, 300):
    out[f"n{n}"] = [round(theta(x, n), 3) for x in xs]
out["true"] = [round(true_theta(x), 3) for x in xs]
json.dump(out, open("rebuild.json", "w"))

# where does the 300-zero curve jump? report the biggest rises between neighbors
ys = out["n300"]
rises = sorted(((ys[i + 1] - ys[i], xs[i], xs[i + 1]) for i in range(len(xs) - 1)), reverse=True)[:12]
print("biggest rises (300 zeros):")
for d, a, b in sorted(rises, key=lambda r: r[1]):
    print(f"  between {a} and {b}: +{d:.3f}")
for n in (10, 100, 300):
    err = max(abs(a - b) for a, b, x in zip(out[f"n{n}"], out["true"], xs) if abs(x - round(x)) > 0.25)
    print(f"max error away from integers with {n} zeros: {err:.3f}")
