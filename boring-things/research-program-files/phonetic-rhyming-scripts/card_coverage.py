# Counts how many English words the 41 sound cards of the phonetic rhyming
# sandbox can spell. Every sound in the American pronunciation dictionary
# cmudict maps onto a card except two sounds: UH (the book noise in book and
# put and could) and OY (the glide in coin and oil and toy). The script also
# counts words with the law vowel (AO not before R) because players who keep
# that vowel apart from the palm vowel have no card for the law vowel.
#
# Setup: pip install cmudict wordfreq
# Run:   python3 card_coverage.py
import re

import cmudict
from wordfreq import top_n_list, word_frequency

d = cmudict.dict()
MISSING = {"UH": "book noise", "OY": "oy"}


def phones(w):
    return [re.sub(r"\d", "", p) for p in d[w][0]]


def status(w):
    ps = phones(w)
    miss = {MISSING[p] for p in ps if p in MISSING}
    law = any(p == "AO" and (i + 1 >= len(ps) or ps[i + 1] != "R") for i, p in enumerate(ps))
    return miss, law


def share(words, total_freq):
    return 100 * sum(word_frequency(w, "en") for w in words) / total_freq


def report(words, label):
    words = [w for w in words if w in d]
    total = sum(word_frequency(w, "en") for w in words)
    full = [w for w in words if not status(w)[0]]
    book = [w for w in words if "book noise" in status(w)[0]]
    oy = [w for w in words if "oy" in status(w)[0]]
    law = [w for w in words if status(w)[1] and not status(w)[0]]
    print(f"{label}: {len(words)} words found in the dictionary")
    print(f"  spellable with the 41 cards: {100*len(full)/len(words):.1f}% of words and {share(full, total):.1f}% of running text")
    print(f"  need the book noise: {100*len(book)/len(words):.1f}% of words and {share(book, total):.2f}% of running text")
    print(f"  need the oy glide: {100*len(oy)/len(words):.1f}% of words and {share(oy, total):.2f}% of running text")
    print(f"  use the law vowel: {100*len(law)/len(words):.1f}% of words and {share(law, total):.2f}% of running text")
    return book, oy, law


for n in (1000, 10000, 50000):
    book, oy, law = report(top_n_list("en", n), f"Top {n} most common English words")
    if n == 1000:
        print("  most common book noise words:", " ".join(book[:20]))
        print("  most common oy words:", " ".join(oy[:10]))
        print("  most common law vowel words:", " ".join(law[:20]))

every = list(d.keys())
ok = sum(1 for w in every if not status(w)[0])
print(f"Whole dictionary: {len(every)} words and {100*ok/len(every):.1f}% spellable with the 41 cards")

# Where the book noise sits inside words: start and end counts.
starts = sorted({w for w, prons in d.items() for p in prons if re.sub(r"\d", "", p[0]) == "UH"})
ends = sorted({w for w, prons in d.items() for p in prons if re.sub(r"\d", "", p[-1]) == "UH"})
print(f"Words that start with the book noise: {len(starts)}")
print(f"Words that end with the book noise: {len(ends)}")
