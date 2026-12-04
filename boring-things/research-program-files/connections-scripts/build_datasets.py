"""Builds the Connections findings datasets from one archive file.
Usage: python3 -I build_datasets.py <connections.json> <out_dir>
Input: the public GitHub copy of the New York Times Connections archive
(github.com/Eyefyre/NYT-Connections-Answers, connections.json).
Color note: puzzles up to 2025-09-19 carry their color level in the file.
Later puzzles carry none, so their color is taken from list order, which
matches color order in every labeled puzzle.
"""
import json, sys, os, re, collections, statistics, datetime, itertools
from wordfreq import zipf_frequency          # word familiarity in everyday English
from nltk.corpus import wordnet as wn        # dictionary senses per word

SRC, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = open(os.path.abspath(__file__)).read()
COLORS = ['Yellow', 'Green', 'Blue', 'Purple']

# ---- group-type sorter (keywords in the group name)
FILL = re.compile(r'_|WORDS? BEFORE|WORDS? AFTER')
SOUND = re.compile(r'HOMOPHONE|RHYM|PRONOUNC|SOUNDS? LIKE|HOMONYM|SOUNDING|SPOONERISM')
LETTER = re.compile(r'HIDDEN|ANAGRAM|LETTER|BACKWARD|REVERSED|SPELLED|PLUS |MINUS |MISSING|STARTING WITH|ENDING WITH|ENDING IN|STARTING IN|BEGINNING WITH|BEGINS WITH|ENDS WITH|START WITH|END WITH|PALINDROM|FIRST WORDS|LAST WORDS|CONTAINING|CONTAIN |SILENT|ROTATED|UPSIDE|\+|SWAP|REMOVED|ADDED|CHANGED|INSIDE|DOUBLE LETTER|CONSECUTIVE|VOWEL|ACRONYM|STARTS OF|ENDS OF|HALVES OF|PREFIX|DOUBLED')
# ---- names-and-titles sorter (group needs knowledge of a name, brand, title or place)
NAMES = re.compile(r'DIRECTORS|SUPERHEROES|PRINCESSES|CARS\b|BOARD GAMES|THE GAME |BRAND|COMPANIES|MOVIES\b|FILMS\b|TV SHOW|SITCOM|\bSONGS\b|ALBUM|\bBANDS?\b|SINGER|RAPPER|MUSICIAN|\bACTORS?\b|ACTRESS|CHARACTER|DISNEY|PIXAR|MARVEL|N\.?B\.?A\.?\b|N\.?F\.?L\.?\b|N\.?H\.?L\.?\b|M\.?L\.?B\.?\b|\bTEAMS?\b|PLAYERS|PRESIDENT|AUTHOR|\bPOETS\b|PAINTER|COMPOSER|MAGAZINE|NEWSPAPER|\bCITY\b|CITIES|CAPITAL|COUNTR|U\.S\. STATE|STATES\b|ISLAND|TITLE|FAMOUS|CELEBRIT|VIDEO GAME|POKÉMON|POKEMON|\bAPPS?\b|WEBSITE|MODELS\b|MASCOT|HOLLYWOOD|BROADWAY|MUSICALS\b|OSCAR|GRAMMY|EMMY|SHAKESPEARE|BEATLES|SIMPSONS|STAR WARS|HARRY POTTER|LEGO|BARBIE|SUPERHERO|NOVEL|COMEDIANS|GODS\b|GREEK GODS|ROMAN GODS|EPISODES|RAPPERS|GUITARIST|DRUMMER|HOSTS|ANCHORS|SPICE GIRLS|BOND|MUPPET|SESAME|PEANUTS|STOOGES|DWARF|REINDEER|BIBLE|BIBLICAL|ZODIAC|PLANET|DOG BREED|CHAIN|RESTAURANT CHAIN|RETAILER|AIRLINE|CAR MAKE|AUTOMAKER|DESIGNER|FASHION HOUSE|ELEMENT SYMBOL')

def kind(name):
    if 'LETTER SIGN' in name: return 'meaning'
    if FILL.search(name): return 'fill'
    if SOUND.search(name): return 'sound'
    if LETTER.search(name): return 'letter'
    return 'meaning'

def per_million(z):  # zipf = log10(uses per billion words)
    return round(10 ** (z - 3), 1)

def senses(w):
    key = re.sub(r'[^a-z]+', '_', w.lower()).strip('_')
    return len(wn.synsets(key)) if key else 0

d = json.load(open(SRC))
groups = []
for p in d:
    for pos, a in enumerate(p['answers']):
        groups.append(dict(pid=p['id'], date=p['date'], color=a['level'] if a['level'] >= 0 else pos,
                           labeled=a['level'] >= 0, name=a['group'].strip().upper(),
                           words=[w.strip().upper() for w in a['members'] if w.strip()]))
labeled_last = max(g['date'] for g in groups if g['labeled'])
meta_base = [
    {'label': 'build_datasets.py', 'value': CODE, 'type': 'code', 'lang': 'python'},
    {'label': 'Input', 'value': 'connections.json from github.com/Eyefyre/NYT-Connections-Answers, a public copy of the New York Times Connections archive, downloaded 2026-12-04'},
]
def save(name, rows, note):
    json.dump({'rows': rows, 'meta': meta_base + [{'label': 'Note', 'value': note}]},
              open(os.path.join(OUT, name + '.json'), 'w'), ensure_ascii=False, indent=1)

# ---- purple mix by half year
def period(date):
    y, m = int(date[:4]), int(date[5:7])
    if y == 2023: return (0, 'Jun-Dec 2023')
    return ((y - 2023) * 2 - 1 + (m > 6), f"{'Jan-Jun' if m <= 6 else 'Jul-Dec'} {y}")
mix = collections.defaultdict(collections.Counter); lab = collections.defaultdict(collections.Counter)
for g in groups:
    if g['color'] == 3:
        k = period(g['date']); mix[k][kind(g['name'])] += 1; lab[k][g['labeled']] += 1
rows = []
for k in sorted(mix):
    c = mix[k]; n = sum(c.values())
    src = 'labeled' if lab[k][False] == 0 else ('list order' if lab[k][True] == 0 else 'mixed')
    rows.append(dict(order=k[0], period=k[1], groups=n,
                     letter_pct=round(100 * c['letter'] / n, 1), fill_pct=round(100 * c['fill'] / n, 1),
                     sound_pct=round(100 * c['sound'] / n, 1), meaning_pct=round(100 * c['meaning'] / n, 1),
                     wordplay_pct=round(100 * (n - c['meaning']) / n, 1), color_from=src))
save('purple_mix', rows, 'Share of each half year\'s purple groups by type. letter = letter tricks such as STARTING WITH, PLUS A LETTER, anagrams and hidden words. fill = fill in the blank such as ___ BALL. sound = homophones and rhymes. meaning = everything else. Sorted by keywords in the group name.')

# ---- by color (labeled puzzles only)
seen = set(); seen_before = collections.Counter(); total = collections.Counter()
for p in d:
    ws = []
    for a in p['answers']:
        for w in a['members']:
            w = w.strip().upper()
            if not w: continue
            if a['level'] >= 0:
                total[a['level']] += 1; seen_before[a['level']] += w in seen
            ws.append(w)
    seen.update(ws)
rows = []
for c in range(4):
    gs = [g for g in groups if g['labeled'] and g['color'] == c]
    ws = [w for g in gs for w in g['words']]
    z = [zipf_frequency(w.lower(), 'en') for w in ws if ' ' not in w]
    s = [senses(w) for w in ws]
    s_in = [x for x in s if x > 0]
    rows.append(dict(color=COLORS[c], words=len(ws), groups=len(gs),
                     typical_per_million=per_million(statistics.median(z)),
                     typical_meanings=statistics.median(s_in),
                     not_in_dictionary_pct=round(100 * (len(s) - len(s_in)) / len(s), 1),
                     wordplay_groups_pct=round(100 * sum(kind(g['name']) != 'meaning' for g in gs) / len(gs), 1),
                     seen_before_pct=round(100 * seen_before[c] / total[c], 1),
                     names_groups_pct=round(100 * sum(bool(NAMES.search(g['name'])) for g in gs) / len(gs), 1),
                     names_or_wordplay_pct=round(100 * sum(bool(NAMES.search(g['name'])) or kind(g['name']) != 'meaning' for g in gs) / len(gs), 1)))
save('colors', rows, f'Puzzles with color levels in the file only (through {labeled_last}). typical_per_million = median word familiarity from the wordfreq package. typical_meanings = median count of WordNet dictionary senses among words WordNet knows. names_groups_pct = groups whose name points to people, brands, titles, teams or places, sorted by keywords. names_or_wordplay_pct = groups that need names or wordplay.')

# ---- recycling in 50-puzzle blocks
seen = set(); rows = []
for i in range(0, len(d), 50):
    ch = d[i:i + 50]; rep = tot = 0
    for p in ch:
        ws = [w.strip().upper() for a in p['answers'] for w in a['members'] if w.strip()]
        rep += sum(w in seen for w in ws); tot += len(ws); seen.update(ws)
    rows.append(dict(first_puzzle=ch[0]['id'], last_puzzle=ch[-1]['id'], start_date=ch[0]['date'],
                     reused_pct=round(100 * rep / tot, 1)))
save('recycling', rows, 'Share of the words in each block of 50 puzzles that had already appeared in any earlier puzzle.')

# ---- multi-word answers per year
by = collections.defaultdict(lambda: [0, 0])
for g in groups:
    for w in g['words']:
        by[g['date'][:4]][0] += ' ' in w; by[g['date'][:4]][1] += 1
rows = [dict(year=y, answers=v[1], multiword=v[0], multiword_pct=round(100 * v[0] / v[1], 1)) for y, v in sorted(by.items())]
save('multiword', rows, 'Answers made of two or more words, such as TEA PARTY or GLADIATOR SANDALS.')

# ---- shape-shifters
wc = collections.Counter(w for g in groups for w in g['words'])
gof = collections.defaultdict(list)
for g in groups:
    for w in g['words']:
        if g['name'] not in gof[w]: gof[w].append(g['name'])
top = sorted(gof, key=lambda w: (-len(gof[w]), -wc[w], w))[:12]
picks = {'BALL': ['EVENT WITH DANCING', 'FOOT PARTS', 'BASEBALL CALLS'],
         'RING': ['CRIME ORGANIZATION', 'BOXING TERMS', 'CONTACT VIA PHONE']}
rows = []
for w in top:
    sample = picks.get(w) or gof[w][:3]
    rows.append(dict(word=w, appearances=wc[w], different_groups=len(gof[w]), three_of_its_groups=' / '.join(sample)))
save('shapeshifters', rows, 'Words that sat in the most differently named groups across the whole archive.')

# ---- split pairs
same = collections.Counter(); split = collections.Counter()
by_pid = collections.defaultdict(list)
for g in groups: by_pid[g['pid']].append(g)
for gs in by_pid.values():
    mem = [(w, i) for i, g in enumerate(gs) for w in g['words']]
    for (w1, i1), (w2, i2) in itertools.combinations(mem, 2):
        k = tuple(sorted((w1, w2)))
        (same if i1 == i2 else split)[k] += 1
cand = [k for k in split if split[k] >= 3 or (split[k] >= 2 and same[k] >= 2)]
cand.sort(key=lambda k: (-split[k], -same[k], k))
rows = [dict(pair=f'{a} and {b}', apart=split[(a, b)], together=same[(a, b)]) for a, b in cand]
save('split_pairs', rows, 'Pairs that shared a grid 3 or more times in different groups, or 2 or more times apart and 2 or more times in the same group.')

# ---- weekday
names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
rows = []
for wd in range(7):
    gs = [g for g in groups if datetime.date.fromisoformat(g['date']).weekday() == wd]
    pur = [g for g in gs if g['color'] == 3]
    z = [zipf_frequency(w.lower(), 'en') for g in gs for w in g['words'] if ' ' not in w]
    rows.append(dict(order=wd, day=names[wd], puzzles=len(pur),
                     purple_wordplay_pct=round(100 * sum(kind(g['name']) != 'meaning' for g in pur) / len(pur), 1),
                     typical_per_million=per_million(statistics.median(z))))
save('weekday', rows, 'Purple wordplay share and typical word familiarity by day of the week, all puzzles.')

# ---- headline facts
levels_of = collections.defaultdict(set)
for g in groups:
    if g['labeled']:
        for w in g['words']: levels_of[w].add(g['color'])
slots = sum(wc.values())
facts = dict(puzzles=len(d), first_date=d[0]['date'], last_date=d[-1]['date'],
             labeled_puzzles=len({g['pid'] for g in groups if g['labeled']}), labeled_last_date=labeled_last,
             distinct_words=len(wc), used_once_pct=round(100 * sum(1 for c in wc.values() if c == 1) / len(wc), 1),
             slots_by_repeat_words_pct=round(100 * sum(c for c in wc.values() if c >= 2) / slots, 1),
             all_four_colors=sum(1 for l in levels_of.values() if len(l) == 4))
save('facts', [facts], 'Whole-archive counts.')
print('done', sorted(os.listdir(OUT)))
