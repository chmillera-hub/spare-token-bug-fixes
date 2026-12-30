"""A separate check of the next term. Requires four_cuts.py and patterns.py."""
from itertools import combinations, product
from functools import lru_cache
from pathlib import Path
import json
from four_cuts import (boundary_key, crossing, face_code, orders, pattern,
                       upper, verify_example)



def cases(r):
    seen=set()
    for _,ends,edges in pattern(3,r):
        key=boundary_key(ends,edges)
        if key in seen:continue
        seen.add(key)
        n,corners,lines=key
        pairs=tuple((a,b) for a,b in combinations(range(r),2) if crossing(lines[a],lines[b]))
        for meetings,seq in orders(pairs, r):
            faces=face_code(n,lines,meetings,seq,True)
            if faces:
                yield n,corners,lines,meetings,seq,faces


@lru_cache(None)
def rim_signs(n,corners):
    # Even slots are existing vertices, odd slots are the gaps between them.
    # Both ends on the same side is forbidden. Keep one orientation.
    same=set()
    for a,b in zip(corners,corners[1:]+(n,)):
        same.update(tuple(sorted((i,j%(2*n)))) for i,j in combinations(range(2*a,2*b+1),2))
    return [tuple(0 if 2*i in (a,b) else 1 if a<2*i<b else -1 for i in range(n))
            for a,b in combinations(range(2*n),2) if (a,b) not in same]


@lru_cache(None)
def internal_options(ends,seq,m):
    # A linear function along each old segment changes sign at most once.
    # If both ends have the same weak sign, the interior has the strict sign.
    # All cuts are distinct. Two zero ends on one chord would repeat a cut.
    choices=[(-1,0,1)]*m
    ordered=[]
    for (a,b),order in zip(ends,seq):
        if a==b==0:return []
        if a*b<0:
            ordered.append(order if a<0 else order[::-1])
        else:
            sign=a or b
            for j in order:
                if sign not in choices[j]:return []
                choices[j]=(sign,)
    out=[]
    for z in product(*choices):
        if all(all(z[u]<=z[v] and (z[u] or z[v]) for u,v in zip(r,r[1:])) for r in ordered):
            out.append(z)
    return out


def add_one(r):
    """Keep even sign choices that may fail to come from a straight line.
    This gives an upper bound. Exact coordinates are checked separately.
    A face with both + and - vertices has two new chord endpoints on each
    daughter. Existing corners on the line count as endpoints, not extras.
    """
    assert 1<=r<=4
    codes=set()
    arrangements=trials=0
    for n,corners,lines,meetings,seq,faces in cases(r):
        arrangements+=1
        for boundary in rim_signs(n,corners):
            ends=tuple((boundary[a],boundary[b]) for a,b in lines)
            for opt in internal_options(ends,seq,len(meetings)):
                trials+=1
                signs=boundary+opt
                pieces=[]
                for face in faces:
                    p=m=0
                    for v in face:
                        p+=signs[v]>0
                        m+=signs[v]<0
                    if p and m:
                        pieces.extend((p+2,m+2))
                    else:
                        pieces.append(len(face))
                codes.add(''.join(map(str,sorted(pieces))))
    print(r+1,'cuts, tested',trials,'sign assignments from',arrangements,'arrangements, upper',len(codes),flush=True)
    return codes



def main():
    previous=set()
    for n in range(1,5):
        result=add_one(n)
        direct=upper(n)
        previous.update(direct)
        if n<4:
            assert result==upper(n+1)
    examples=json.loads(Path(__file__).with_name('five-examples.json').read_text())
    for code,(den,lines) in examples.items():
        assert code==verify_example(den,lines,5)[0]
    assert result==set(examples)
    print('Five cuts',len(result),'repeated',len(result & previous),
          'new',len(result-previous),'combined',len(result|previous))


if __name__=='__main__':
    main()
