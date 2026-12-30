"""Factors 3^k + 1 for k from 1 to 8 and the odd steps of the Collatz path from 27.
Checks for the page data-experiments/collatz-primes.md. Needs sympy."""
from sympy import factorint
f = lambda n: ' × '.join(f'{p}^{e}' if e > 1 else str(p) for p, e in factorint(n).items())
for k in range(1, 9):
    print(f'3^{k}+1 =', 3 ** k + 1, '=', f(3 ** k + 1))
x = 27
for i in range(12):
    if x % 2:
        y = 3 * x + 1
        print(x, '=', f(x), ' -> 3x+1 =', y, '=', f(y))
        x = y
    else:
        while x % 2 == 0:
            x //= 2
