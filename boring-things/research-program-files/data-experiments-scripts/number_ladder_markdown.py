"""Rebuilds data-experiments/ranked-numbers.md from number_ladder_values.json and
number_ladder_near_miss_records.json so the markdown list always matches the ladder app.
Run from the repository root: python3 boring-things/research-program-files/data-experiments-scripts/number_ladder_markdown.py"""
import json
S = 'boring-things/research-program-files/data-experiments-scripts/'
P = '1-research-click-here-first/data-experiments/ranked-numbers.md'
d = json.load(open(S + 'number_ladder_values.json'))
R = json.load(open(S + 'number_ladder_near_miss_records.json'))
G = {"turn": "circle turning", "growth": "growth and logs", "tower": "towers", "poly": "quadratic and algebra",
     "primes": "primes and zeta", "space": "geometry", "rules": "repeated rules", "count": "counting",
     "lone": "no known tie", "near": "near misses and gaps", "ph_u": "physics universal", "ph_a": "physics atoms",
     "ph_p": "physics particles", "ph_d": "physics pure ratios", "jfam": "the 163 and 744 family",
     "stat": "statistics", "pop": "population growth", "bio": "biology", "gold": "golden ratio notes"}
c = lambda s: s.replace(", ", " and ").replace(",", " ")
pf = lambda x: (f"{x:.2g}" if x >= 0.001 else f"{x:.1e}".replace("e-", " × 10^−").replace("e+", " × 10^"))
L = ["# Every number on the ladder ranked from largest to smallest", "",
     f"> **About this page:** One AI model (Claude) wrote this page on 12 December 2026 as a plain list of all {len(d)} numbers in the app number-ladder.html in this folder after the author of this repository asked for the full ranking with descriptions in a markdown file. The math values were computed at 30 to 40 digits and the physics values are the 2022 recommended values (see the page number-ladder.md in this folder for the findings and the programs). The program number_ladder_markdown.py rebuilds this page whenever the ladder changes. No other person has reviewed the page.", "",
     "Each line shows the rank and the value (with its unit where one applies) and the name and the group in brackets and then the reason the number is on the ladder. Values with units change rank when the units change so their order is for fun rather than meaning. Biology values are typical sizes rather than exact constants.", "",
     "## Near-miss records", "", "Combinations that nearly equal another number ranked from the tightest miss to the loosest.", ""]
for i, r in enumerate(R, 1):
    L.append(f"- **{i}. {pf(r[4])} percent apart** · {c(r[0])} = {r[1]} against {c(r[2])} = {r[3]}: {c(r[5])}")
L += ["", "## Zero and above", ""]
neg = False
for i, r in enumerate(d, 1):
    n, v, s, g, t, u = r
    if v < 0 and not neg:
        L += ["", "## Below zero", ""]
        neg = True
    L.append(f"- **{i}. {s}{(' ' + u) if u else ''}** · {c(n)} ({G[g]}): {c(t)}")
open(P, 'w').write("\n".join(L) + "\n")
print(len(d), "numbers and", len(R), "records written to", P)
