"""Follow-up to two_poets.py. Run: python two_shortcuts.py > followup.json
The first word still signals the outcome in A. The first beat now signals it
in B. Some exam lines contradict both shortcuts. Training is unchanged.
"""
from two_poets import (np, itertools, BIG, SMALL, SEEDS, fit, complete, last, search,
                       accuracy, verse, POSITIONS)
import sys
import json


def two_cues(split):
    rhythms = np.array(list(itertools.product([0, 1], repeat=8)), dtype=int)
    targets = (rhythms[:, POSITIONS[0]] == rhythms[:, POSITIONS[1]]).astype(int)
    # Keep all settings of the color and beats 1, 2 and 7 together. Hold out
    # eight of 32 backgrounds with no overlap between training and exam.
    bg = np.delete(rhythms, (0, *POSITIONS), axis=1) @ (2 ** np.arange(5))
    test = np.isin(bg, np.random.default_rng(split).choice(32, 8, replace=False))

    def source(color):
        return np.column_stack([color, rhythms, targets])
    a = source(targets)[~test]
    b = a.copy()
    b[:, [0, 1]] = b[:, [1, 0]]
    exam = np.vstack([source(np.full(256, bit, int))[test] for bit in (0, 1)])
    assert len(a) == len(b) == 192 and len(exam) == 128
    assert np.all(a[:, 0] == a[:, -1]) and np.all(b[:, 1] == b[:, -1])
    for train in (a, b):
        assert not set(map(tuple, exam[:, 1:9])).intersection(map(tuple, train[:, 1:9]))
        assert len(np.unique(train, axis=0)) == 192
    return a, b, exam


def trial(seed, split):
    a, b, exam = two_cues(split)
    t1, t2 = fit(a, BIG, 100 + seed), fit(b, BIG, 200 + seed)
    both = np.vstack((complete(t1, a), complete(t2, b)))
    assert np.array_equal(both, np.vstack((a, b)))
    student = fit(both, SMALL, 300 + seed)
    wide = fit(both, BIG, 400 + seed)
    y = exam[:, -1]
    p1, p2, ps, pw = [last(m, exam) for m in (t1, t2, student, wide)]
    wrong = ((p1 >= .5) != y) & ((p2 >= .5) != y)
    correct = (ps >= .5) == y
    # Distinguish cues being misleading from teachers actually being wrong.
    trap = (exam[:, 0] != y) & (exam[:, 1] != y)
    assert trap.sum() == 32
    rescued = np.flatnonzero(wrong & correct)
    def example(j):
        return dict(split=split, seed=seed, correct_line=verse(exam[j]),
                    p_sail_A=float(p1[j]), p_sail_B=float(p2[j]), p_sail_student=float(ps[j]))

    sample = example(rescued[0]) if len(rescued) else None
    errors = [example(j) for j in np.flatnonzero(~correct)]
    return dict(split=split, seed=seed, teacher_A=int(128*accuracy(p1, exam)),
                teacher_B=int(128*accuracy(p2, exam)), small_both=int(correct.sum()),
                large_both=int(128*accuracy(pw, exam)), both_teachers_wrong=int(wrong.sum()),
                student_right_both_teachers_wrong=len(rescued),
                cues_both_misleading=int(trap.sum()), student_right_both_cues_misleading=int(correct[trap].sum()),
                average_probabilities=int(128*accuracy((p1+p2)/2, exam)),
                pair_search=int(128*search(both, exam))), sample, errors


if __name__ == "__main__":
    rows, example, errors = [], None, []
    for split in range(2026, 2031):
        for seed in SEEDS:
            row, candidate, missed = trial(seed, split)
            errors.extend(missed)
            rows.append(row)
            if example is None:
                example = candidate
    totals = {k: sum(r[k] for r in rows) for k in rows[0] if k not in ("split", "seed")}
    print(json.dumps(dict(python=sys.version.split()[0], numpy=np.__version__,
                          note="Counts per 128 questions. Model columns count correct endings.",
                          totals=totals, first_student_right_both_teachers_wrong=example,
                          student_mistakes=errors, runs=rows),
                     indent=2, allow_nan=False))
