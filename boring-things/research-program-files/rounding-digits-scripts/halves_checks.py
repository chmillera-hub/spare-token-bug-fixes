# Checks for the rule used on exact halves when rounding.
# Every number printed on the page halves-findings.md comes from this program.
import random, math
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_HALF_DOWN, ROUND_HALF_EVEN, ROUND_DOWN

random.seed(7)
q = D('0.1')
modes = [('halves up', ROUND_HALF_UP), ('halves down', ROUND_HALF_DOWN),
         ('halves to even', ROUND_HALF_EVEN), ('cut off', ROUND_DOWN)]
for label, digits in [('two decimal places', 2), ('twelve decimal places', 12)]:
    n = 1000000
    xs = [D(random.randint(0, 10 ** (digits + 1) - 1)).scaleb(-digits) for _ in range(n)]
    exact = sum(xs)
    print('== One million numbers with', label, 'rounded to one decimal place. Exact total', exact)
    for name, m in modes:
        s = sum(x.quantize(q, m) for x in xs)
        print('  ', name, ' drift', s - exact, '  average push per rounding', (s - exact) / n)

print('== Lean against random wobble when one digit gets dropped (halves up)')
errs = [(-d / 10 if d < 5 else (10 - d) / 10) for d in range(10)]
mean = sum(errs) / 10
sd = math.sqrt(sum(e * e for e in errs) / 10 - mean * mean)
print('average push', mean, 'steps   random wobble per rounding', round(sd, 4), 'steps')
cross = (sd / mean) ** 2
print('lean passes the wobble after about', round(cross, 1), 'roundings')
n = 10 ** 6
print('after one million roundings: lean', round(mean * n), 'steps   wobble about', round(sd * math.sqrt(n)), 'steps')
cut_errs = [-d / 10 for d in range(10)]
print('cut off average push', sum(cut_errs) / 10, 'steps which is', round((sum(cut_errs) / 10) / -mean, 2), 'times the halves-up lean')
