"""Checks for the page data-experiments/symbols-before-decimals.md.
Shows decimal rounding artifacts next to exact symbolic answers and shows how rewriting a
calculation to use fewer risky rounded steps restores accuracy."""
import math, cmath
from math import comb
print("0.1 + 0.2 =", 0.1 + 0.2)
print("sin of rounded pi =", math.sin(math.pi))
print("e^(i 3.14159) =", cmath.exp(1j * 3.14159))
print("1.618^2 - 1.618 - 1 =", 1.618 ** 2 - 1.618 - 1)
print("sqrt2 times sqrt8 =", math.sqrt(2) * math.sqrt(8))
print("(1 + sqrt2)^10 =", (1 + math.sqrt(2)) ** 10)
b = 1e8
print("small quadratic root usual formula", (b - math.sqrt(b * b - 4)) / 2, "rearranged", 2 / (b + math.sqrt(b * b - 4)))
print("1.732^2 =", 1.732 ** 2, " 1.732^20 =", 1.732 ** 20, " exact 3^10 =", 3 ** 10)
s = 0.0
for _ in range(10_000_000):
    s += 0.1
print("adding 0.1 ten million times naive", s, "careful sum", math.fsum([0.1] * 10_000_000))
c = [comb(10, k) * (-1) ** (10 - k) for k in range(11)]
x = 1.01
naive = sum(c[k] * x ** k for k in range(11))
h = 0.0
for k in range(10, -1, -1):
    h = h * x + c[k]
print("(x - 1)^10 at 1.01 factored", (x - 1) ** 10, "multiplied out", naive, "nested", h)
t = 1e-10
print("log(1 + t)", math.log(1 + t), "one-step log1p", math.log1p(t))
r, n = 1e-9, 1e9
print("(1 + r)^n", (1 + r) ** n, "through log1p", math.exp(n * math.log1p(r)), "e", math.e)
data = [1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16]
m = sum(data) / 4
print("one-pass spread", sum(d * d for d in data) / 4 - m * m, "two-pass spread", sum((d - m) ** 2 for d in data) / 4)
