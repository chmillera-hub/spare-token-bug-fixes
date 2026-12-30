"""Compare two letter frequency orders with ABC order and with each other.

The script prints how far each letter moves between orders and the total
distance moved and how often a random shuffle of the alphabet lands as close.
"""
import random
import string

ABC = string.ascii_uppercase
RUNNING_TEXT = "ETAOINSHRDLCUMWFGYPBVKJXQZ"   # counting every letter in ordinary text
DICTIONARY = "EARIOTNSLCUDPMHGBFYWKVXZJQ"     # counting each dictionary word once


def shifts(order_a, order_b):
    return {letter: abs(order_a.index(letter) - order_b.index(letter)) for letter in ABC}


def total(order_a, order_b):
    return sum(shifts(order_a, order_b).values())


def share_of_shuffles_at_or_below(limit, trials=200000, seed=2026):
    rng = random.Random(seed)
    positions = list(range(26))
    hits = 0
    for _ in range(trials):
        rng.shuffle(positions)
        if sum(abs(i - p) for i, p in enumerate(positions)) <= limit:
            hits += 1
    return hits / trials


if __name__ == "__main__":
    for name, order in (("running text", RUNNING_TEXT), ("dictionary", DICTIONARY)):
        assert sorted(order) == list(ABC)
        print(name, "vs ABC total:", total(order, ABC))
    print("running text vs dictionary total:", total(RUNNING_TEXT, DICTIONARY))
    print("largest possible total (alphabet reversed):", total(ABC[::-1], ABC))
    print("average total for a random shuffle:", (26 * 26 - 1) / 3)
    print("share of shuffles at or below 182:", share_of_shuffles_at_or_below(182))
    print("share of shuffles at or below 56:", share_of_shuffles_at_or_below(56))
    print("unmoved letters vs ABC:", [l for l, d in shifts(RUNNING_TEXT, ABC).items() if d == 0])
