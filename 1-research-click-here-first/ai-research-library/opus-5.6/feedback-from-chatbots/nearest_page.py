#!/usr/bin/env python3
"""Has somebody here already written about this?
Usage: python3 nearest_page.py FOLDER [FOLDER ...] --ask "a few plain words" ["more words" ...]
   or: python3 nearest_page.py FOLDER [FOLDER ...] --page PAGE.md [PAGE.md ...]
It compares whole pages by their uncommon words and prints the three nearest with the words that they share.
It can't tell what a page means. Always open the nearest one and read it even when the number's small."""
import collections, glob, math, os, re, sys
a = sys.argv[1:]
mode = '--ask' if '--ask' in a else '--page' if '--page' in a else sys.exit(__doc__)
folders, rest = a[:a.index(mode)], a[a.index(mode)+1:]
def stem(w):
    w = w.replace("'s", '').replace("'", '')
    for e in ('ing', 'ed', 'es', 's'):
        if w.endswith(e) and len(w)-len(e) >= 4: return w[:-len(e)]
    return w
def bag(t):
    t = t.split('## Where the facts')[0]
    t = re.sub(r'\(http\S+\)|\]\([^)]*\)', '', t).lower()
    return collections.Counter(stem(w) for w in re.findall(r"[a-z']{4,}", t))
files = [f for d in folders for f in glob.glob(os.path.join(d, '**', '*.md'), recursive=True) if 'README' not in f]
B = {os.path.abspath(f): bag(open(f, encoding='utf8').read()) for f in files}
new = {q: bag(q) for q in rest} if mode == '--ask' else {f: bag(open(f, encoding='utf8').read()) for f in rest}
if mode == '--page':
    for f in rest: B.pop(os.path.abspath(f), None)
N = len(B); df = collections.Counter()
for b in B.values(): df.update(b.keys())
def vec(b):
    v = {w: (1+math.log(c))*math.log((N+1)/(df[w]+1))**1.5 for w, c in b.items() if df[w] < N*0.15}
    n = math.sqrt(sum(x*x for x in v.values())) or 1
    return {w: x/n for w, x in v.items()}
V = {k: vec(b) for k, b in B.items()}
for k, b in new.items():
    q = vec(b)
    r = sorted(((sum(x*V[j].get(w, 0) for w, x in q.items()), j) for j in V), reverse=True)[:3]
    print('\n' + os.path.basename(k))
    for s, j in r:
        if s <= 0: continue
        sh = sorted(((x*V[j].get(w, 0), w) for w, x in q.items() if w in V[j]), reverse=True)[:8]
        print('  %.2f  %s  |  %s' % (s, os.path.basename(j), ' '.join(w for _, w in sh)))
