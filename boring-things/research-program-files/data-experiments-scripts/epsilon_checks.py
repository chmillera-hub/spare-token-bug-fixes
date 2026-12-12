"""Checks for the epsilon sections of the page data-experiments/safe-formula-tricks.md.

Compares 1/|x| with the rounded version 1/sqrt(x^2 + eps^2) and the outside version
1/(|x| + eps) and the sign-keeping version x/(x^2 + eps^2) for several epsilon values.
Tests where epsilon = 1e-12 stops changing the answer on an ordinary 16-digit computer
number and where a tiny epsilon squared rounds to zero and brings infinity back.
"""
import math

print("share of 1/|x| lost at distance x = r * eps")
for r in [1, 10, 100]:
    inside = 1 - 1 / math.sqrt(1 + 1 / r ** 2)
    outside = 1 - r / (r + 1)
    print(f"x = {r} eps: inside version loses {inside:.5%} and outside version loses {outside:.5%}")

xs = [-3, -2, -1, -0.5, -0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.5, 1, 2, 3]
for e in [0.1, 0.25, 0.5, 1]:
    print(f"eps = {e}")
    for x in xs:
        rounded = 1 / math.sqrt(x * x + e * e)
        signed = x / (x * x + e * e)
        orig = "undefined" if x == 0 else f"{1 / x:.3f}"
        print(f"  x={x}: 1/x={orig} rounded={rounded:.3f} sign_keeping={signed:.3f}")

print("epsilon = 1e-12 inside 1/sqrt(x^2 + eps^2)")
e = 1e-12
for x in [1e-2, 1e-4, 1e-5, 1e-6, 1e-8]:
    v = 1 / math.sqrt(x * x + e * e)
    print(f"  x={x}: exact match with 1/x = {v == 1 / x} ratio = {v * x!r}")

print("where a tiny epsilon squared rounds to zero")
for e in [1e-100, 1e-150, 1e-154, 1e-160, 1e-162, 1e-170]:
    d = e * e
    print(f"  eps={e}: eps^2={d} peak={'infinity (eps^2 rounded to zero)' if d == 0 else 1 / math.sqrt(d)}")
print("hypot keeps huge x safe:", math.hypot(1e200, 1e-12), "while squaring overflows:", 1e200 * 1e200)
