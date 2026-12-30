"""Count triangle side-count codes, including shared and concurrent cuts.

Run python3 four_cuts.py with patterns.py and four-examples.json alongside.
Only the Python standard library is needed. The graph search supplies an
upper bound. The exact coordinates provide an independent lower bound.
"""
from functools import lru_cache
from itertools import combinations, permutations, product
import json
from pathlib import Path

from patterns import pattern, crossing, clip, area2


def boundary_key(endpoints, cuts):
    """Retain all corners, cyclic order and chord pairings, up to symmetry."""
    slots = sorted(set(endpoints) | {(i, 0) for i in range(3)})
    n = len(slots)
    corners = [slots.index((i, 0)) for i in range(3)]
    edges = [(slots.index(endpoints[a]), slots.index(endpoints[b])) for a,b in cuts]
    def key(s, step):
        def index(v):
            return ((v-s)*step) % n
        chords = tuple(sorted(tuple(sorted((index(a),index(b)))) for a,b in edges))
        return n, tuple(sorted(map(index,corners))), chords
    return min(key(s,q) for s in corners for q in (-1,1))


@lru_cache(None)
def orders(pairs, count=4):
    """All possible interior meetings and their orders along each chord.

    A point where k cuts meet uses all k choose 2 of their crossing pairs.
    Two different multiple meetings would require at least five cuts.
    """
    assert 1 <= count <= 4
    cuts = range(count)
    candidates = [pairs]
    for k in (3,4):
        for group in combinations(cuts,k):
            together = set(combinations(group,2))
            if together.issubset(pairs):
                candidates.append((group,) + tuple(p for p in pairs if p not in together))
    layouts = []
    for meetings in candidates:
        choices = [permutations(j for j,group in enumerate(meetings) if i in group)
                   for i in cuts]
        for seq in product(*choices):
            layouts.append((meetings,seq))
    return layouts


def face_code(n, chords, meetings, seq, vertices=False):
    """Trace interior faces in the rotation order induced by a convex rim."""
    # For each ray at a vertex store (rim destination, immediate neighbor).
    # At a boundary vertex the counterclockwise fan runs from successor to
    # predecessor. At a crossing the rays follow their endpoints around the rim.
    fans = [[(1,(i+1)%n),(n-1,(i-1)%n)] for i in range(n)]
    fans.extend([] for _ in meetings)
    for (a,b),order in zip(chords,seq):
        line = [a] + [n+j for j in order] + [b]
        fans[a].append((b-a,line[1]))
        fans[b].append((n+a-b,line[-2]))
        for h,v in enumerate(line[1:-1],1):
            fans[v].extend([(a,line[h-1]),(b,line[h+1])])
    turns = {}
    for v,fan in enumerate(fans):
        near = [u for _,u in sorted(fan)]
        for i,u in enumerate(near):
            turns[u,v] = (v,near[i-1])
    # The reverse boundary walk is the unique exterior face.
    for i in range(n):
        assert turns.pop((i,(i-1)%n)) == ((i-1)%n,(i-2)%n)
    sizes = []
    faces = []
    while turns:
        p = next(iter(turns))
        length = 0
        face = []
        while p in turns:
            if vertices: face.append(p[0])
            p = turns.pop(p)
            length += 1
        sizes.append(length)
        if vertices: faces.append(face)
    # Euler's formula inside a disk. Reject orders with too few faces.
    if len(sizes) != 1+len(chords)+sum(len(g)-1 for g in meetings):
        return None
    if min(sizes)<3 or max(sizes)>3+len(chords):
        return None
    if vertices: return faces
    return ''.join(map(str,sorted(sizes)))


def upper(limit=4, detail=False):
    """Return a superset of all realizable codes. No position grid used."""
    candidate = set()
    visited = set()
    raw = attempts = 0
    assert 1 <= limit <= 4
    for _,endpoints,edges in pattern(3,limit):
        raw += 1
        key = boundary_key(endpoints,edges)
        if key in visited:
            continue
        visited.add(key)
        n,_,chords = key
        pairs = tuple((a,b) for a,b in combinations(range(len(chords)),2)
                      if crossing(chords[a],chords[b]))
        for meetings,sequence in orders(pairs, limit):
            attempts += 1
            code = face_code(n,chords,meetings,sequence)
            if code:
                candidate.add(code)
    if detail:
        print('Cuts',limit,'boundary cases',raw,'after symmetry',len(visited),
              'crossing orders tested',attempts,'codes',len(candidate))
    return candidate


def verify_example(den,lines,ncuts=4):
    """Reconstruct a drawing in the right triangle (0,0),(den,0),(0,den).
    An invertible affine map carries these coordinates to the equilateral
    triangle. It preserves intersections, incidences and side counts.
    """
    assert len(lines)==ncuts and den>0 and type(den)==int
    P = [(0,0),(den,0),(0,den)]
    faces = [P]
    previous = set()
    for a,b in lines:
        assert a != b
        assert tuple(sorted((tuple(a),tuple(b)))) not in previous
        previous.add(tuple(sorted((tuple(a),tuple(b)))))
        for x,y in (a,b):
            assert type(x)==type(y)==int and min(x,y,den-x-y)==0
        assert len(clip(P,a,b))==2
        faces=[part for p in faces for part in clip(p,a,b)]
    assert all(area2(p)>0 for p in faces)
    assert sum(map(area2,faces))==den**2
    for p in faces:
        for i,(x,y) in enumerate(p):
            u,v=p[i-1]
            s,t=p[i-2]
            assert (x-u)*(v-t)!=(y-v)*(u-s)
    return ''.join(map(str,sorted(map(len,faces)))),faces


def main():
    previous=set()
    for n in (1,2,3):
        previous.update(upper(n,True))
    codes=upper(4,True)
    examples=json.loads(Path(__file__).with_name('four-examples.json').read_text())
    for code,(den,lines) in examples.items():
        assert code==verify_example(den,lines)[0]
    assert codes==set(examples)
    new=codes-previous
    print('Original',len(previous),'four cuts',len(codes),'repeated',len(codes & previous),
          'new',len(new),'combined',len(previous|codes))
    print('Pieces / previous / four cuts / repeats / new / combined')
    for pieces in range(2,12):
        print(pieces,*(sum(len(k)==pieces for k in group) for group in
                        (previous,codes,codes&previous,new,previous|codes)))
    for caption,group in [('Repeated codes',codes&previous),('New codes',new)]:
        print(caption)
        print(' '.join(sorted(group,key=lambda x:(len(x),x))))


if __name__=='__main__':
    main()
