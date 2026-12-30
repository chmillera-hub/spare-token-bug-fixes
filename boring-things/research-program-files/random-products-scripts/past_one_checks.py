# Checks for adding random numbers between 0 and 1 until the total reaches 1 or more.
# Every number printed on the page past-one-findings.md comes from this program.
import random, math
random.seed(3)
trials = 1000000
counts = {}
total_final = 0.0
total_n = 0
for t in range(trials):
    s = 0.0
    n = 0
    while s < 1:
        s += random.random()
        n += 1
    counts[n] = counts.get(n, 0) + 1
    total_final += s
    total_n += n
print('trials', trials)
print('average count', total_n / trials, '  e =', math.e)
print('average final total', total_final / trials, '  e/2 =', math.e / 2)
for n in sorted(counts):
    print('count', n, ' share', counts[n] / trials, '  formula (n-1)/n! =', (n - 1) / math.factorial(n))
print('chance of more than n draws is 1/n!: n = 2', 1 / 2, ' n = 3', 1 / 6, ' n = 5', 1 / 120)
print('chance of exactly 6 draws = 5/720 = 1/144 =', 5 / 720, '  ln 2 =', math.log(2))
print('sum over n of n(n-1)/n! = e check', sum(n * (n - 1) / math.factorial(n) for n in range(2, 30)))
