# Checks for rounding inside neural network number formats.
# The 16-bit format bfloat16 keeps the first 16 binary digits of a 32-bit number.
# Every number printed on the page network-findings.md comes from this program.
import numpy as np
from decimal import Decimal as D, ROUND_DOWN, ROUND_HALF_EVEN
import random

rng = np.random.default_rng(0)

def to_bits(x):
    return np.asarray(x, dtype=np.float32).view(np.uint32)

def from_bits(b):
    return np.asarray(b, dtype=np.uint32).view(np.float32)

def bf_nearest(x):  # round to nearest with exact halves going to the even neighbor
    b = to_bits(x).astype(np.uint64)
    b = b + 0x7FFF + ((b >> 16) & 1)
    return from_bits((b & 0xFFFF0000).astype(np.uint32))

def bf_cut(x):  # cut off the last 16 binary digits
    return from_bits(to_bits(x) & np.uint32(0xFFFF0000))

def bf_random(x):  # round up or down at random with chances matching closeness
    b = to_bits(x).astype(np.uint64) + rng.integers(0, 1 << 16, dtype=np.uint64)
    return from_bits((b & 0xFFFF0000).astype(np.uint32))

print('== What bfloat16 does to 1.9999')
print('step size between 1 and 2:', 2 ** -7)
print('rounded', float(bf_nearest(np.float32(1.9999))), '  cut off', float(bf_cut(np.float32(1.9999))))

print('== Adding 0.0001 to a weight of 1.0 ten thousand times')
for name, f in [('rounded', bf_nearest), ('cut off', bf_cut), ('random rounding', bf_random)]:
    w = np.float32(1.0)
    for i in range(10000):
        w = f(np.float32(w) + np.float32(0.0001))
    print('bfloat16', name, float(w))
m = np.float32(1.0)
for i in range(10000):
    m = np.float32(m + np.float32(0.0001))
print('32-bit master copy', float(m), '  exact 2.0')

print('== Adding 100000 random numbers between 0 and 1')
xs = rng.random(100000).astype(np.float32)
exact = float(np.sum(xs.astype(np.float64)))
for name, f in [('rounded', bf_nearest), ('cut off', bf_cut), ('random rounding', bf_random)]:
    s = np.float32(0)
    for x in xs:
        s = f(np.float32(s) + np.float32(x))
    print('bfloat16 running total', name, float(s))
s = np.float32(0)
for x in xs:
    s = np.float32(s + x)
print('32-bit running total', float(s), '  exact', round(exact, 2))

print('== Error growth: a total of 1000 gets one million random changes between -1 and 1')
print('   and gets shortened to 3 decimal places after every change')
random.seed(5)
q = D('0.001')
ex = D(1000)
tr = D(1000)
ro = D(1000)
marks = {100, 1000, 10000, 100000, 1000000}
for i in range(1, 1000001):
    x = D(random.uniform(-1, 1)).quantize(D('1e-12'))
    ex += x
    tr = (tr + x).quantize(q, ROUND_DOWN)
    ro = (ro + x).quantize(q, ROUND_HALF_EVEN)
    if i in marks:
        print(i, 'steps   cut-off error', round(tr - ex, 4), '  rounding error', round(ro - ex, 4))
