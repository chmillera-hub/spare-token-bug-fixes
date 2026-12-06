"""Experiments on the power-rule derivative n*x^(n-1) with primes.

Reading A: base is a prime p and the exponent n runs over whole numbers -> n*p^(n-1)
           (this is also the arithmetic derivative of p^n)
Reading B: exponent is a prime p and the base b varies -> p*b^(p-1)
           (the ordinary derivative of b^p with respect to b)
Irrational bases (e, pi, golden ratio, sqrt 2) are rounded to the nearest whole number.
"""
import math, time
from fractions import Fraction
import gmpy2
import mpmath as mp
from sympy import primerange, factorint

isp = lambda n: n > 1 and gmpy2.is_prime(int(n))
P300 = list(primerange(2, 301))
P1000 = list(primerange(2, 1001))
out = []
say = lambda *a: (print(*a), out.append(" ".join(str(x) for x in a)))

# E1 never prime for whole-number bases
c = sum(isp(p * b ** (p - 1)) for b in range(2, 13) for p in P300)
say("E1 reading B: primes among p*b^(p-1) for b=2..12 and p<=300:", c)
c = sum(isp(n * p ** (n - 1)) for p in primerange(2, 51) for n in range(1, 61))
say("E1 reading A: primes among n*p^(n-1) for p<=50 and n<=60:", c)

# E2 remainder after dividing by p^2
bad = 0; tested = 0
for b in range(2, 101):
    for p in P1000:
        if b % p == 0:
            continue
        tested += 1
        if (p * pow(b, p - 1, p * p)) % (p * p) != p:
            bad += 1
say("E2 p*b^(p-1) mod p^2 equals p: tested", tested, "exceptions", bad)

# E3 neighbors plus or minus one for whole-number bases
for b in (2, 3, 10):
    minus, plus, exp_ = [], [], 0.0
    for p in P1000:
        v = p * b ** (p - 1)
        exp_ += 2 / (math.log(p) + (p - 1) * math.log(b))
        if isp(v - 1): minus.append(p)
        if isp(v + 1): plus.append(p)
    say(f"E3 base {b}: p with p*b^(p-1)-1 prime:", minus)
    say(f"E3 base {b}: p with p*b^(p-1)+1 prime:", plus)
    say(f"E3 base {b}: total {len(minus)+len(plus)} vs naive random expectation {exp_:.1f}")

# E4 irrational bases rounded
bases = {"e": mp.e, "pi": mp.pi, "golden": (1 + mp.sqrt(5)) / 2, "sqrt2": mp.sqrt(2)}
for name, B in bases.items():
    hits, exp_, firstvals = [], 0.0, []
    for p in P1000:
        digits = int((p - 1) * float(mp.log10(B)) + math.log10(p)) + 40
        mp.mp.dps = digits
        Bv = {"e": mp.e, "pi": mp.pi, "golden": (1 + mp.sqrt(5)) / 2, "sqrt2": mp.sqrt(2)}[name]
        x = p * Bv ** (p - 1)
        r = int(mp.nint(x))
        if p <= 13:
            firstvals.append(f"p={p}:{mp.nstr(x, 10)}->{r}{'*' if isp(r) else ''}")
        if r > 1:
            exp_ += 1 / math.log(r) if r > 2 else 1
        if isp(r): hits.append(p)
    mp.mp.dps = 20
    say(f"E4 base {name}: first values {firstvals}")
    say(f"E4 base {name}: p<=1000 where round(p*B^(p-1)) is prime: {hits}  count {len(hits)} vs random expectation {exp_:.1f}")

# E5 sums over primes for whole-number bases (reading B)
for b in (3, 5, 7):
    S = 0; hits = []
    for p in P1000:
        S += p * b ** (p - 1)
        if isp(S): hits.append(p)
    say(f"E5 base {b}: partial sums sum_(q<=p) q*{b}^(q-1) that are prime, listed by last p: {hits}")
say("E5 base 2 and base 10: every term is even (base 2) or ends in 0 (base 10) so partial sums are never prime")

# E5b irrational bases summed then rounded
for name in ("e", "pi"):
    hits = []
    for k in range(1, len(P1000) + 1):
        ps = P1000[:k]
        mp.mp.dps = int((ps[-1] - 1) * float(mp.log10(mp.e if name == "e" else mp.pi))) + 40
        B = mp.e if name == "e" else mp.pi
        S = mp.fsum(p * B ** (p - 1) for p in ps)
        if isp(int(mp.nint(S))): hits.append(ps[-1])
    mp.mp.dps = 20
    say(f"E5b base {name}: last prime p where round(sum over primes q<=p of q*{name}^(q-1)) is prime: {hits}")

# E6 reading A sums: sum over n=1..N of n*p^(n-1)
for p in (2, 3, 5, 7):
    S = 0; hits = []
    for n in range(1, 601):
        S += n * p ** (n - 1)
        if isp(S): hits.append(n)
    say(f"E6 prime base {p}: N<=600 where sum_(n<=N) n*{p}^(n-1) is prime: {hits}")

# E7 decimal spelling: sum over primes of p*10^-(p-1)
val = sum(Fraction(p, 10 ** (p - 1)) for p in primerange(2, 200))
s = str((val.numerator * 10 ** 120) // val.denominator)
say("E7 sum of p*10^-(p-1) first 120 digits after the units digit:", s[:1] + "." + s[1:121])
clean = "".join(str(p).rjust(0) for p in [])
# build the no-carry spelling and find the first place it disagrees
places = {}
for p in primerange(2, 200):
    d = str(p)
    for i, ch in enumerate(reversed(d)):
        pos = (p - 1) - i  # decimal place of this digit (place 1 = tenths)
        places.setdefault(pos, []).append((p, ch))
coll = sorted(pos for pos, v in places.items() if len(v) > 1)
say("E7 first decimal places where two primes' digits overlap:", coll[:5], [places[c] for c in coll[:2]])

open("deriv_results.txt", "w").write("\n".join(out) + "\n")
