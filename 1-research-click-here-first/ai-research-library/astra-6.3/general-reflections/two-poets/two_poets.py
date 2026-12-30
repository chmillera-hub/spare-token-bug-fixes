"""A controlled toy experiment in learning from two collections of verse.

Run: python two_poets.py > runs.json
Requires Python 3 and NumPy. No internet, pretrained weights, or input files.
This is a deliberately constructed example, not a study of natural poetry.
The fixed ten-slot grammar has two legal next words at each slot.
Bits 0 and 1 mean blue/red, rest/ring (eight times), and wait/sail.
The two source collections get correct endings and opposite color conventions.
The two trained teachers fill their own training prefixes by greedy decoding.
The small student learns from those completed lines. Test prefixes are excluded.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import itertools
import numpy as np

SEEDS = range(10)
BIG, SMALL, STEPS, BATCH = 32, 8, 700, 256
POSITIONS = (1, 6)  # zero-based indices inside the eight beats, for generating data only
WORDS = (("blue", "red"),) + (("rest", "ring"),) * 8 + (("wait", "sail"),)


def verse(row):
    return " ".join(pair[bit] for pair, bit in zip(WORDS, row))


def data(split):
    beats = np.array(list(itertools.product([0, 1], repeat=8)), dtype=int)
    targets = (beats[:, POSITIONS[0]] == beats[:, POSITIONS[1]]).astype(int)
    # Hold out 16 of 64 settings of the other six beats with all four
    # arrangements of beats 2 and 7, so both decisions are equally represented.
    background = np.delete(beats, POSITIONS, axis=1) @ (2 ** np.arange(6))
    test = np.isin(background, np.random.default_rng(split).choice(64, 16, replace=False))
    def source(color):
        return np.column_stack([color, beats, targets])
    a, b = source(targets), source(1 - targets)
    exam = np.vstack((source(np.zeros(256, int))[test], source(np.ones(256, int))[test]))
    assert len(a[~test]) == len(b[~test]) == 192 and len(exam) == 128
    assert not set(map(tuple, beats[test])).intersection(map(tuple, beats[~test]))
    return a[~test], b[~test], exam


def contexts(rows, end_only=False):
    # The context at slot t has signed earlier bits, zeros from t onward,
    # and a one-hot indicator of the current word position. No future data.
    slots = np.array([9]) if end_only else np.arange(10)
    t = np.tile(slots, len(rows))
    r = np.repeat(rows, len(slots), axis=0)
    prefix = np.where(np.arange(9) < t[:, None], 2 * r[:, :9] - 1, 0)
    return np.column_stack((prefix, np.eye(10)[t])), r[np.arange(len(t)), t]


def forward(x, weights):
    w, b, v, c = weights
    h = np.tanh(x @ w + b)
    return h, 1 / (1 + np.exp(-(h @ v + c)))


def fit(rows, width, seed):
    # Autoregressive next-word cross entropy, trained at all ten positions.
    rng = np.random.default_rng(seed)
    x, y = contexts(rows)
    weights = [rng.normal(0, 0.24, (19, width)), np.zeros(width),
               rng.normal(0, 0.24, width), np.zeros(1)]
    assert sum(p.size for p in weights) == 21 * width + 1
    m = [np.zeros_like(p) for p in weights]
    s = [np.zeros_like(p) for p in weights]
    for step in range(1, STEPS + 1):
        idx = rng.integers(len(x), size=BATCH)
        batch = x[idx]
        h, prob = forward(batch, weights)
        g = (prob - y[idx]) / BATCH
        dh = (1 - h*h) * g[:, None] * weights[2]
        grads = [batch.T @ dh, dh.sum(0), h.T @ g, np.array([g.sum()])]
        for i, grad in enumerate(grads):
            m[i] = 0.9 * m[i] + 0.1 * grad
            s[i] = 0.999 * s[i] + 0.001 * grad**2
            weights[i] -= 0.02 * (m[i] / (1 - 0.9**step)) / (
                np.sqrt(s[i] / (1 - 0.999**step)) + 1e-8)
    return weights


def last(weights, rows):
    return forward(contexts(rows, True)[0], weights)[1]


def complete(model, train):
    rows = train.copy()
    rows[:, -1] = 0
    rows[:, -1] = (last(model, rows) >= 0.5).astype(int)
    return rows


def accuracy(prob, exam):
    return np.mean((prob >= 0.5) == exam[:, -1])


def search(train, exam):
    # A transparent baseline: try all 36 pairs of the nine prefix slots
    # with both possible orientations of the equality rule.
    rules = []
    for i, j in itertools.combinations(range(9), 2):
        for flip in [False, True]:
            if np.array_equal((train[:, i] == train[:, j]) ^ flip, train[:, -1]):
                rules.append((i, j, flip))
    if len(rules) != 1:
        raise ValueError("pair search ambiguous", rules)
    i, j, flip = rules[0]
    return accuracy((exam[:, i] == exam[:, j]) ^ flip, exam)


def switch_rates(model, exam):
    # Intervene on one word at a time. Keep pairs for which both lines
    # were held out. A color-only swap never changes the desired decision.
    keys = {tuple(row) for row in exam[:, :9]}
    base = last(model, exam) >= 0.5
    rates = []
    for i in range(9):
        altered = exam.copy()
        altered[:, i] = 1 - altered[:, i]
        mask = [tuple(row) in keys for row in altered[:, :9]]
        changed = base != (last(model, altered) >= 0.5)
        rates.append(changed[mask].mean() if any(mask) else np.nan)
    return rates


def trial(seed, split=2026):
    a, b, exam = data(split)
    t1, t2 = fit(a, BIG, 100 + seed), fit(b, BIG, 200 + seed)
    gen_a, gen_b = complete(t1, a), complete(t2, b)
    both = np.vstack((gen_a, gen_b))
    student = fit(both, SMALL, 300 + seed)
    wide = fit(both, BIG, 400 + seed)
    repeated = fit(np.vstack((gen_a, gen_a)), SMALL, 300 + seed)
    # Compare the 192 distinct records of A with 192 distinct records
    # drawn from both writers. Keep each of the 192 beat patterns once.
    # Each group of four combinations with the same background uses one
    # writer, randomly chosen with 24 groups per writer.
    bg = np.delete(a[:, 1:9], POSITIONS, axis=1) @ (2 ** np.arange(6))
    chosen = np.random.default_rng(600 + seed).choice(np.unique(bg), 24, replace=False)
    subset = np.where(np.isin(bg, chosen)[:, None], gen_a, gen_b)
    assert len(np.unique(subset, axis=0)) == 192
    mixed = fit(np.vstack((subset, subset)), SMALL, 300 + seed)
    narrow = fit(both, 1, 300 + seed)
    shuffled = both.copy()
    np.random.default_rng(500 + seed).shuffle(shuffled[:, -1])
    control = fit(shuffled, SMALL, 300 + seed)
    p1, p2 = last(t1, exam), last(t2, exam)
    ps = last(student, exam)
    # Expected score when two disagreeing hard votes are decided by a fair coin.
    hard_a, hard_b = p1 >= 0.5, p2 >= 0.5
    both_wrong = (hard_a != exam[:, -1]) & (hard_b != exam[:, -1])
    student_right = (ps >= 0.5) == exam[:, -1]
    coin_vote = np.mean(np.where(hard_a != hard_b, .5, hard_a == exam[:, -1]))
    # All nine words are uninformative in isolation in the complete paired set.
    single = max(accuracy(both[:, i] ^ j, both)
                 for i in range(9) for j in (0, 1))
    results = {
        "both_teachers_wrong": np.mean(both_wrong),
        "student_right_both_teachers_wrong": np.mean(both_wrong & student_right),
        "teachers_disagree": np.mean(hard_a != hard_b),
        "teacher_A": accuracy(p1, exam), "teacher_B": accuracy(p2, exam),
        "fair_coin_ties": coin_vote,
        "average_probabilities": accuracy((p1 + p2) / 2, exam),
        "small_both": accuracy(ps, exam), "large_both": accuracy(last(wide, exam), exam),
        "small_A_twice": accuracy(last(repeated, exam), exam),
        "small_mixed_192": accuracy(last(mixed, exam), exam),
        "one_hidden_unit": accuracy(last(narrow, exam), exam),
        "small_shuffled_endings": accuracy(last(control, exam), exam),
        "pair_search": search(both, exam),
        "teacher_fidelity": np.mean(both[:, -1] == np.vstack((a, b))[:, -1]),
        "best_single_slot_train_both": single,
        "pair_search_A": search(gen_a, exam),
        "pair_search_B": search(gen_b, exam),
    }
    results.update(dict(zip(["flip_color"] + [f"flip_beat_{i}" for i in range(1, 9)],
                            switch_rates(student, exam))))
    detail = []
    if split == 2026 and seed == 0:
        for j in (0, 1, 64, 65):
            detail.append(dict(correct_line=verse(exam[j]), p_sail_A=float(p1[j]),
                               p_sail_B=float(p2[j]), p_sail_student=float(ps[j])))
    return results, detail


if __name__ == "__main__":
    import json
    import sys
    stats, examples = [], []
    for split in range(2026, 2031):
        for seed in SEEDS:
            r, detail = trial(seed, split)
            examples.extend(detail)
            stats.append({"split": split, "seed": seed, **{
                k: round(float(v), 10) if np.isfinite(v) else None for k, v in r.items()}})
    summary = {}
    for k in stats[0]:
        if k in ("split", "seed"):
            continue
        v = np.array([r[k] for r in stats if r[k] is not None])
        summary[k] = dict(mean=float(v.mean()), minimum=float(v.min()),
                          maximum=float(v.max()), available=len(v))
        print(f"{k}: mean {v.mean():.6%}, min {v.min():.6%}, "
              f"max {v.max():.6%}, n {len(v)}", file=sys.stderr)
    report = {"python": sys.version.split()[0], "numpy": np.__version__,
              "note": "Scores are proportions. A null flip rate means no eligible held-out pairs.",
              "summary": summary, "first_run_examples": examples, "runs": stats}
    print(json.dumps(report, indent=2, allow_nan=False))
