"""Two tiny readers and a clickable word experiment. Standard Python 3 only.
Run python explore.py to regenerate field-guide.md and print the findings.
Run python explore.py --time to also time 24 lookups in 102,080 records.
All cards are invented. The program has no pretrained model or survey data.
"""
from collections import Counter
from itertools import permutations
from math import sqrt
from pathlib import Path
from statistics import median
import json
import platform
import random
import sys
import time

# Each entry is a fictional box of 100 response cards.
cards = dict(
    dog=dict(home=30, puppy=26, leash=21, pack=13, wolf=8, cat=2),
    wolf=dict(pack=33, dog=25, howl=22, forest=16, home=4),
    cat=dict(home=38, dog=32, door=16, puppy=9, forest=5),
    puppy=dict(dog=55, home=20, leash=15, cat=10),
    leash=dict(dog=64, puppy=16, door=12, home=8),
    home=dict(door=42, dog=26, cat=18, puppy=9, forest=5),
    pack=dict(wolf=46, dog=23, forest=19, howl=12),
    forest=dict(wolf=30, howl=28, home=22, pack=14, dog=6),
    door=dict(home=56, dog=21, cat=13, leash=10),
    howl=dict(wolf=65, dog=18, pack=11, forest=6),
)
assert all(sum(row.values()) == 100 and row.keys() <= cards.keys()
           for row in cards.values())


def two_draws(word):
    # Counts among the 100 x 100 equally weighted ways to draw twice.
    return {end: sum(n * cards[mid].get(end, 0)
                     for mid, n in cards[word].items()) for end in cards}


def similarity(a, b):
    x, y = cards[a], cards[b]
    dot = sum(n * y.get(word, 0) for word, n in x.items())
    norm = lambda z: sqrt(sum(n*n for n in z.values()))
    return dot / (norm(x) * norm(y))


def ranked(row):
    return sorted(row.items(), key=lambda pair: (-pair[1], pair[0]))


# Each pair of names refers to the same individual by stipulation in our play.
cast = dict(dog="hound", boy="lad", girl="lass", cat="feline",
            rabbit="bunny", man="gentleman", woman="lady", horse="steed")
who = {label: person for person, alias in cast.items() for label in (person, alias)}
sentences = [line for a, b in permutations(cast, 2) for line in
             (f"the {a} followed the {b}", f"a {cast[a]} trailed a {cast[b]}")]


def event(text):
    _, x, verb, _, y = text.lower().rstrip(".?!").split()
    assert verb in ("followed", "trailed")
    return who[x], who[y]


def vocab(q, s):
    # Count matches with multiplicity, so one word can only be spent once.
    return sum((Counter(q.split()) & Counter(s.split())).values()) / 5


def test_readers():
    results = Counter()
    for q in sentences[::2]:
        options = [s for s in sentences if s != q]
        winner = max(options, key=lambda s: vocab(q, s))
        tie = [s for s in options if vocab(q, s) == vocab(q, winner)]
        exact = [s for s in options if event(s) == event(q)]
        assert len(exact) == len(tie) == 1 and not vocab(q, exact[0])
        histogram = Counter(round(5 * vocab(q, s)) for s in options)
        assert histogram == {0: 56, 3: 30, 4: 24, 5: 1}
        results["queries"] += 1
        results["vocabulary_winner_reversed"] += event(winner) == event(q)[::-1]
        results["role_reader_found_unique_alias_version"] += exact[0].startswith("a ")
    return dict(results, matches_per_query_by_shared_word_count=dict(sorted(histogram.items())))


def benchmark():
    # All original sentences use "the X followed the Y". Store the two
    # variable words, since the three fixed words would match every record.
    names = list(cast) + [f"actor{i}" for i in range(312)]
    rows = list(permutations(names, 2))
    rng = random.Random(7)
    rng.shuffle(rows)
    queries = rng.sample(rows, 24)
    start = time.perf_counter()
    postings = {name: set() for name in names}
    for i, (a, b) in enumerate(rows):
        postings[a].add(i)
        postings[b].add(i)
    built = time.perf_counter() - start

    def scan(q):
        a, b = q
        return {i for i, (x, y) in enumerate(rows)
                if (x == a and y == b) or (x == b and y == a)}

    def indexed(q):
        a, b = q
        return postings[a] & postings[b]

    for q in queries:
        hits = indexed(q)
        assert len(hits) == 2 and scan(q) == hits
        assert len([i for i in hits if rows[i] == q]) == 1
    def measure(fn):
        timings = []
        for _ in range(5):
            start = time.perf_counter()
            for q in queries:
                fn(q)
            timings.append((time.perf_counter() - start) * 1000)
        return round(median(timings), 4)
    return dict(records=len(rows), queries=len(queries),
                stored_id_occurrences=sum(map(len, postings.values())),
                ids_per_posting=len(postings["dog"]), hit_count=2,
                build_ms=round(built * 1000, 4),
                median_scan_batch_ms=measure(scan),
                median_index_batch_ms=measure(indexed))


def make_guide():
    sections = []
    views = dict(draw="One draw", two="Two draws", shape="Similar boxes")
    def link(w, v="draw", text=None):
        return f"[{text or w}](#{v}-{w})"

    sections.extend(["# Open a word", "Start at " + link("dog") + " or choose any word below. "
                     "Each blue word opens a fresh ranking. Use Back to retrace a jump.",
                     " · ".join(link(w) for w in cards),
                     "**One draw** counts the cards in a fictional box of 100. "
                     "**Two draws** replaces the first box with the one named on the card and draws again. "
                     "**Similar boxes** compares the pattern of all ten card counts by cosine, omitting "
                     "the box itself. A cosine of 1 means identical directions. It is a score, not a vote.",
                     "All counts are invented. No model or human survey supplied them.",
                     "[Try the five-word puzzle](#puzzle) · [Read the essay](../what-is-inside-the-word-dog.md#walk-back)"])
    for w in cards:
        for view, label in views.items():
            tabs = " · ".join(f"**{name}**" if v == view else link(w, v, name)
                              for v, name in views.items())
            if view == "draw":
                row = [(v, f"{p}%") for v, p in ranked(cards[w])]
                note = "Cards in this box, out of 100"
            elif view == "two":
                scores = two_draws(w)
                assert sum(scores.values()) == 10000
                row = [(v, f"{p / 100:.2f}%") for v, p in ranked(scores) if p]
                note = "Where two fresh draws end, including possible returns"
            else:
                row = [(v, f"{s:.3f}") for v, s in ranked(
                    {v: similarity(w, v) for v in cards if v != w})]
                note = "Other boxes with similar patterns of answers"
            sections.extend(["---", f'## <a name="{view}-{w}"></a>{w.title()} · {label}', tabs, note,
                             "\n".join(f"- {link(v, view)}　**{p}**" for v, p in row),
                             link("dog", "draw", "Start at dog") +
                             " · [Five words](#puzzle) · [Essay](../what-is-inside-the-word-dog.md#walk-back)"])
    sections.extend(["---", '## <a name="puzzle"></a>The dog followed the boy.',
                     "Which line wins? Choose the question you want the reader to answer.",
                     "[Same words](#words) · [Same event](#event) · [A conversational reply](#reply)"])
    answers = [
        ("words", "Same words", "**The boy followed the dog.** Five of five words match. "
         "We counted both copies of *the*. Now the dog is out in front."),
        ("event", "Same event", "**A hound trailed a lad.** Zero of five words match. "
         "Our cast gives each character two names. The hound is the dog and the lad is the boy. "
         "The boy is still in front."),
        ("reply", "A conversational reply", "**Did he know it was there?** The question asks for something "
         "the first line leaves open. This is an editorial choice. The two search rules never scored it.")]
    for anchor, title, answer in answers:
        sections.extend(["---", f'## <a name="{anchor}"></a>{title}', answer,
                         "[The dog followed the boy.](#puzzle) · " + link("wolf") +
                         " · [Read the essay](../what-is-inside-the-word-dog.md#walk-back)"])
    return "\n\n".join(sections) + "\n"


if __name__ == "__main__":
    Path(__file__).with_name("field-guide.md").write_text(make_guide(), encoding="utf-8")
    output = dict(python=platform.python_version(), fictional_cards=cards,
                  dog_two_step_counts_per_10000=two_draws("dog"),
                  dog_cosines={b: round(similarity("dog", b), 6) for b in cards if b != "dog"},
                  reader_results=test_readers())
    if "--time" in sys.argv:
        output["timing_example"] = benchmark()
    print(json.dumps(output, indent=2))
