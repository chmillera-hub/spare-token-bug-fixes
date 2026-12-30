import sys, itertools
sys.argv = [sys.argv[0]]
import mpmath as mp
from polygons import run, verts, overlap, start
for n, o in [(5,'corner'),(6,'corner'),(5,'side'),(6,'side'),(9,'side'),(10,'corner')]:
    st = run(n, o, 3)
    vals = [x for s in st for x, R in s]
    print(n, o, [repr(round(v, 13)) for v in vals[:4]])
    for v in vals[1:4]:
        print("   ", round(v,12), mp.identify(v, ['sqrt(5)']) if n in (5,10) else mp.identify(v, ['sqrt(3)']) if n in (6,) else mp.identify(v))
# all-pairs overlap check for a few cases after 4 stages
for n, o in [(5,'corner'),(7,'corner'),(6,'side')]:
    st = run(n, o, 4)
    shapes = start(n, o) + [c for s in st for c in s]
    P = [verts(n, x, R, o) for x, R in shapes]
    bad = sum(1 for i, j in itertools.combinations(range(len(P)), 2) if overlap(P[i], P[j], eps=1e-7))
    print("all-pairs overlaps", n, o, bad, "of", len(P), "shapes")
# flat-side triangles and squares: size of first new shape
st3 = run(3, 'side', 1); st4 = run(4, 'side', 1)
print("side 3 first new size", st3[0][0][1], " side 4 first new size", st4[0][0][1])
