# Checks for multiplying random fractions again and again.
# Every number printed on the page products-findings.md comes from this program.
import random, math
random.seed(11)

def u():
    return 1.0 - random.random()  # a random number above 0 and up to 1

def median(v):
    v = sorted(v)
    return v[len(v) // 2]

runs = 20000
n = 100
print('== Two random numbers with a fair coin deciding which one goes on top (100 steps)')
logs = []
for r in range(runs):
    s = 0.0
    for i in range(n):
        a, b = u(), u()
        s += math.log(a / b) if random.random() < 0.5 else math.log(b / a)
    logs.append(s)
mean = sum(logs) / runs
sd = math.sqrt(sum((x - mean) ** 2 for x in logs) / runs)
print('average natural log of the product', round(mean, 3), '  spread', round(sd, 2), '  square root of 2n', round(math.sqrt(2 * n), 2))
print('share of runs ending within a factor 10 of 1', round(sum(1 for x in logs if abs(x) < math.log(10)) / runs, 4))
print('share of runs ending below 1', round(sum(1 for x in logs if x < 0) / runs, 4))

print('== Smaller number on top: the ratio of two random numbers is itself a plain random number')
ratios = []
for i in range(400000):
    a, b = u(), u()
    ratios.append(min(a, b) / max(a, b))
print('average ratio', round(sum(ratios) / len(ratios), 4), '  share in each tenth', [round(sum(1 for x in ratios if k / 10 <= x < (k + 1) / 10) / len(ratios), 3) for k in range(10)])

print('== Smaller number on top for 100 steps')
logs = []
for r in range(runs):
    s = 0.0
    for i in range(n):
        a, b = u(), u()
        s += math.log(min(a, b) / max(a, b))
    logs.append(s)
mean = sum(logs) / runs
sd = math.sqrt(sum((x - mean) ** 2 for x in logs) / runs)
print('average natural log', round(mean, 2), '  spread', round(sd, 2), '  median', round(median(logs), 3), '  -(n - 1/3) =', round(-(n - 1 / 3), 3))
print('typical product e to the power -100 =', math.exp(-100), '  against 1 over n squared =', 1 / n ** 2)

print('== Bigger number on top for 100 steps')
logs = []
for r in range(2000):
    s = 0.0
    for i in range(n):
        a, b = u(), u()
        s += math.log(max(a, b) / min(a, b))
    logs.append(s)
print('average natural log', round(sum(logs) / len(logs), 2), '  so the product is typically about e to the power 100 =', round(math.exp(100) / 1e43, 2), 'times 10 to the power 43')

print('== Whole numbers from 1 to 100 with the smaller on top: decimal digits lost per step')
tot = 0.0
for a in range(1, 101):
    for b in range(1, 101):
        tot += math.log10(min(a, b) / max(a, b))
print('average digits lost per step', round(-tot / 10000, 4), '  for plain random numbers', round(1 / math.log(10), 4))

print('== Steps until a 64-bit computer number underflows to exactly 0 (smaller on top)')
steps = []
for r in range(2000):
    p = 1.0
    k = 0
    while p > 0:
        a, b = u(), u()
        p *= min(a, b) / max(a, b)
        k += 1
    steps.append(k)
print('median steps', median(steps), '  fewest', min(steps), '  most', max(steps))

print('== Products that settle and products that never settle')
for N in (10, 100, 1000, 10000, 100000):
    p1 = 1.0
    p2 = 1.0
    for k in range(1, N + 1):
        p1 *= 1 + 1 / k
        p2 *= 1 + 1 / (k * k)
    print('N', N, '  (1 + 1/k) product', round(p1, 3), '  (1 + 1/k^2) product', round(p2, 6))
print('limit of the (1 + 1/k^2) product: sinh(pi)/pi =', round(math.sinh(math.pi) / math.pi, 6))
print('== Random signs: product of (1 + s/k) for k = 2 upward with s = +1 or -1 by a fair coin')
for seed in (1, 2, 3):
    random.seed(100 + seed)
    p = 1.0
    out = []
    for k in range(2, 1000001):
        p *= 1 + (1 if random.random() < 0.5 else -1) / k
        if k in (1000, 10000, 100000, 1000000):
            out.append(round(p, 4))
    print('run', seed, 'values at k = 1000 10000 100000 1000000:', out)
