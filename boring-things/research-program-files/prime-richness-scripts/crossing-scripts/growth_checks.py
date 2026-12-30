"""Checks for growth-questions.md: ln(n!) and n ln n and n^(ln n) and 2^n and n! and n^n."""
import math
print("== n^(ln n) against 2^n compared through logarithms ==")
f = lambda n: n * math.log(2) - math.log(n) ** 2
print("smallest gap for n from 1 to 1000 in steps of 0.01:", min((f(k / 100), k / 100) for k in range(100, 100001)))
for n in [1, 2, 3, 4, 5, 10, 20, 50, 100, 1000]:
    a = n * math.log10(2); b = math.log(n) ** 2 / math.log(10)
    print(n, "digits of 2^n", round(a, 3), "digits of n^ln n", round(b, 3), "ratio digits", round(a - b, 2))
for k in (2, 3, 10): print("n^(ln n) passes n^%d at n = %.1f" % (k, math.e ** k))
print("== ln(n!) and n ln n and n^(ln n) ==")
for n in [1, 2, 3, 4, 5, 10, 20, 100, 1000]:
    lf = math.lgamma(n + 1); nl = n * math.log(n)
    print(n, "ln n!", round(lf, 3), "n ln n", round(nl, 3), "gap", round(nl - lf, 3), "n - half ln(2 pi n)", round(n - 0.5 * math.log(2 * math.pi * n), 3), "n^ln n", round(n ** math.log(n), 3) if n < 200 else "big", "shortcut n ln n - n", round(nl - n, 2))
print("ln(n!) below n^(ln n) for n = 1 to 199:", all(math.lgamma(n + 1) < n ** math.log(n) for n in range(1, 200)))
g = lambda t: t * t - t - math.log(t)
print("smallest value of t t - t - ln t:", min((g(1 + i / 10000), 1 + i / 10000) for i in range(-5000, 20000)))
print("n! passes 2^n at", [n for n in range(1, 10) if math.factorial(n) > 2 ** n][0])
print("share of fillings of 10 slots that use every item once: 1 in", round(10 ** 10 / math.factorial(10)))
print("round trips through 10 cities", math.factorial(9) // 2, "and through 20 cities", math.factorial(19) // 2)
