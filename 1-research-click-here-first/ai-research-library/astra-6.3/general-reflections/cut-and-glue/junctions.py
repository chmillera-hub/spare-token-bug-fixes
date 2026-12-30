"""What can a sorted side list tell us about four full straight cuts?

Run with Python 3.10+ and assertions enabled. Neighbors in this folder:
patterns.py, four_cuts.py, fifth_cut.py and junction-examples.json.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

from patterns import chordeq
from four_cuts import verify_example
from fifth_cut import cases


def signature(counts):
    """One digit per interior meeting, largest first. 0 means none."""
    return ''.join(map(str, sorted(counts, reverse=True))) or '0'


def candidates():
    # Enumerate even abstract orders that may fail to have straight drawings.
    # Every genuine drawing is represented. The examples give the reverse inclusion.
    result = defaultdict(set)
    for n, corners, lines, meetings, sequence, faces in cases(4):
        code = ''.join(map(str, sorted(map(len, faces))))
        result[code].add(signature(map(len, meetings)))
        # A further necessary property in the example featured in the essay.
        if code == '333333446':
            endpoints = Counter(e for line in lines for e in line)
            assert set(endpoints).isdisjoint(corners)
            assert sorted(endpoints.values()) == [1]*6 + [2]
    return result


def intersections(d, lines):
    """Compute meetings independently by intersecting pairs of supporting lines."""
    eq = [chordeq(a,b) for a,b in lines]
    inside = defaultdict(set)
    for i,j in combinations(range(4),2):
        a,b,c = eq[i]
        u,v,w = eq[j]
        det = a*v-b*u
        if not det:
            continue
        x = Fraction(b*w-c*v,det)
        y = Fraction(c*u-a*w,det)
        if min(x,y,d-x-y) > 0:
            inside[x,y].update((i,j))
    return inside


def examples():
    result = defaultdict(set)
    records = json.loads(Path(__file__).with_name('junction-examples.json').read_text())
    for code,meetings,d,lines in records:
        computed,faces = verify_example(d,lines)
        assert computed == code
        inside = intersections(d,lines)
        assert signature(map(len,inside.values())) == meetings
        counts = Counter(p for face in faces for p in face if min(*p,d-sum(p))>0)
        assert counts == {p:2*len(ids) for p,ids in inside.items()}
        assert len(faces) == 5 + sum(len(ids)-1 for ids in inside.values())
        fresh = {(x,y) for line in lines for x,y in line if max(x,y)<d and (x,y)!=(0,0)}
        deficit = 4*len(code) - 1 - sum(map(int,code))
        assert deficit == 8 - len(fresh) + 2*sum(len(ids)-2 for ids in inside.values())
        assert meetings not in result[code]
        result[code].add(meetings)
    return result


def verdict(options):
    possible = {max(m)>='3' for m in options}
    if possible == {True}:
        return 'required'
    if possible == {False}:
        return 'excluded'
    return 'either'


def by_information(result, key):
    groups = defaultdict(set)
    for code,options in result.items():
        groups[key(code)].update(options)
    # Count once per distinct code, never once per geometric drawing.
    counts = Counter(verdict(groups[key(code)]) for code in result)
    unique = sum(len(groups[key(code)])==1 for code in result)
    print(counts['required'], counts['excluded'], counts['either'], unique)


if __name__ == '__main__':
    result = candidates()
    actual = examples()
    assert result == actual
    print('Codes',len(result),'verified combinations',sum(map(len,result.values())))
    print('Required / excluded / either / exact list of crossing multiplicities')
    print('Pieces alone')
    by_information(result,len)
    print('Pieces and total sides')
    by_information(result,lambda c:(len(c),sum(map(int,c))))
    print('Full code')
    by_information(result,lambda c:c)
    print('Each character after the verdict gives the number of cuts at one')
    print('interior meeting. 0 means none. Options are separated by spaces.')
    for code in sorted(result,key=lambda c:(len(c),c)):
        print(code,verdict(result[code]),*sorted(result[code]))
