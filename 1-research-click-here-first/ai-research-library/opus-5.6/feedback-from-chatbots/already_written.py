#!/usr/bin/env python3
"""Has this folder already got a page about that?

Usage:
  python3 already_written.py FOLDER "plain words about the page you'd like to write"

FOLDER can be any folder with .md files in it (it looks in the folders inside of that one too).
It prints the five pages that are closest and the words that matched. A person or a chatbot
still has to open them and read. Nothing here needs the internet or anything installed.
"""
import collections, glob, math, os, re, sys

# Different words for the same thing count as one word. Add your own.
SAME = {'airplane': 'aeroplan', 'plane': 'aeroplan', 'photo': 'picture', 'photograph': 'picture',
        'children': 'kid', 'child': 'kid', 'mom': 'mother', 'dad': 'father', 'grandma': 'grandmother',
        'dinner': 'supper', 'sofa': 'couch', 'dead': 'die', 'death': 'die', 'dying': 'die',
        'applause': 'clap', 'applaud': 'clap', 'cop': 'officer', 'police': 'officer', 'bicycle': 'bike'}

def stem(w):
    w = SAME.get(w, w)
    if len(w) > 4: w = re.sub(r'(ings|ing|ed|es|s|ly|er|ers)$', '', w)
    w = re.sub(r'([bcdfghjklmnpqrstvwxz])\1$', r'\1', w)      # clapping and clap
    if len(w) > 3: w = re.sub(r'e$', '', w)                     # picture and pictures
    return re.sub(r'y$', 'i', w)[:7]

def words(t): return [stem(w) for w in re.findall(r'[a-z]{3,}', t.lower().replace("'", ''))]

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    folder, asks = sys.argv[1], sys.argv[2:]
    pages = {}
    for f in glob.glob(os.path.join(folder, '**', '*.md'), recursive=True):
        n = os.path.basename(f)[:-3]
        if n.lower() == 'readme': continue
        t = open(f, encoding='utf-8', errors='replace').read()
        t = re.sub(r'\]\([^)]*\)', '', t)
        # the file name counts twice and then the opening and every heading
        opening = ' '.join(t.split()[:260]) + ' ' + ' '.join(re.findall(r'(?m)^#.*$', t))
        pages[f] = collections.Counter(words((re.sub(r'[-_]', ' ', n) + ' ') * 2 + opening))
    if not pages: sys.exit('No pages in there.')
    size = sum(sum(c.values()) for c in pages.values()) / len(pages)
    for ask in asks:
        q = set(words(ask)); have = collections.Counter(w for c in pages.values() for w in c if w in q); out = []
        for f, c in pages.items():
            n = sum(c.values())
            hit = [(math.log(1 + (len(pages) - have[w] + .5) / (have[w] + .5)) * c[w] * 2.2 / (c[w] + 1.2 * (.25 + .75 * n / size)), w) for w in q if c[w]]
            out.append((sum(x for x, _ in hit), f, [w for _, w in sorted(hit, reverse=True)[:5]]))
        print('\n' + ask)
        for s, f, w in sorted(out, reverse=True)[:5]: print(f'  {s:5.1f}  {os.path.relpath(f, folder)}  ({", ".join(w)})')

main()
