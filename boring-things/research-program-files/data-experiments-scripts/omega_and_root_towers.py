"""Checks for the pages data-experiments/root-towers.md and data-experiments/omega-and-gamma.md.

Part one builds towers of the base n^(1/n) with height n and finds the replacement
value needed at each level so the tower equals exactly n.
Part two runs several famous endless towers and nested square roots.
Part three compares the omega constant (where e^x meets 1/x) with the gamma constant
(the gap between 1 + 1/2 + ... + 1/n and ln n) on the double exponential curve
e^(-e^(-x)) and searches for simple whole number relations between the two constants.
"""
import math
from mpmath import mp, euler, lambertw, pslq, e, pi, log, exp, quad

print("PART ONE: towers of n^(1/n) with height n")
for n in [2, 3, 4, 5, 6, 8, 10, 20, 50, 100, 1000, 10000]:
    b = n ** (1 / n)
    v = 1.0
    for _ in range(n):
        v = b ** v
    above = 1.0
    for _ in range(n - 1):
        above = b ** above
    bottom = n ** (1 / above)
    print(f"n={n} base={b:.6f} tower={v:.6f} tower_above_bottom={above:.6f} bottom_needed={bottom:.4f}")

for n in [4, 10]:
    b = n ** (1 / n)
    T = [1.0]
    v = 1.0
    for _ in range(1, n):
        v = b ** v
        T.append(v)
    print(f"swap values for height {n} (level 1 is the bottom)")
    for k in range(1, n + 1):
        print(f"  level {k}: tower above {T[n - k]:.4f} swap needed {n ** (1 / T[n - k]):.4f}")

print("PART TWO: famous endless towers and nested roots")
def tower(b, k=100000):
    t = 1
    for _ in range(k):
        t = b ** t
    return t
for name, b in [("sqrt 2", 2 ** 0.5), ("e^(1/e)", math.e ** (1 / math.e)), ("3^(1/3)", 3 ** (1 / 3)),
                ("1/e", 1 / math.e), ("(1/e)^e", math.e ** (-math.e)), ("i", 1j)]:
    print(name, tower(b))
t = 1
for _ in range(10001):
    t = (1 / 16) ** t
print("1/16 flips between", t, (1 / 16) ** t)
x = y = 0.0
z = 1.0
for _ in range(200):
    x = math.sqrt(2 + x); y = math.sqrt(1 + y); z = math.sqrt(2 * z)
print("nested roots", x, y, z)

print("PART THREE: omega and gamma")
mp.dps = 30
g = +euler
O = lambertw(1).real
print("omega", O, "gamma", g, "gap", g - O)
print("gamma*e^gamma", g * exp(g), "omega*e^omega", O * exp(O))
print("linear gap estimate", (g * exp(g) - 1) / (exp(g) * (1 + g)))
F = lambda s: exp(-exp(-s))
print("curve at omega", F(O), "curve at gamma", F(g))
mean = quad(lambda s: s * exp(-s) * F(s), [-30, 0, 5, 60])
print("average of the double exponential spread", mean)
A = quad(lambda s: 1 - F(s), [O, 5, 40])
B = quad(lambda s: F(s), [-6, O])
print("right area", A, "left area", B, "difference", A - B)
for vec, names in [([g, O, 1], "gamma omega 1"), ([g, O, 1, log(2)], "with ln 2"),
                   ([g, O, 1, pi], "with pi"), ([g, O, 1, e], "with e"), ([g * O, g, O, 1], "with gamma*omega")]:
    print("relation search", names, pslq(vec, maxcoeff=10 ** 5, maxsteps=10 ** 5))
Of = float(O)
H = 0.0; n = 0
while True:
    n += 1; H += 1 / n
    if H - math.log(n + 1) > Of:
        print("lower certificate n", n, H - math.log(n + 1)); break
H = 0.0; n = 0
while True:
    n += 1; H += 1 / n
    if H - math.log(n) < Of + 0.0101:
        print("upper certificate n", n, H - math.log(n)); break
t = float(g)
for i in range(5):
    t = math.exp(-t)
    print("tower of 1/e started at gamma step", i + 1, round(t, 7))
