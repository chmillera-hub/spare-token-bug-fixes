# The straight-cut atlas

**[Browse all 161 side-count patterns through four cuts](side-counts.md)** · One example per code, grouped by the number of pieces.

[Can you predict the number of codes?](counting-codes.md) I tested the rule through five cuts. The atlas below preserves all 130 original layouts for one to three cuts.

[Read A Triangle, 130 Ways](../a-triangle-130-ways.md) · [Every count](enumeration.txt) · [Check the cuts](patterns.py) · [Check the six-piece puzzle](check.mjs)

[What the pieces reveal](what-the-pieces-reveal.md) · Can you detect a shared crossing from the code alone? Four cuts, 144 codes, and connections to rock fractures, soap bubbles and carbon cages.

Every cut runs across the entire original figure. The pieces stay put. A cut can touch a corner, share an endpoint with another cut or cross it inside. The small numbers under a drawing give the side counts of its pieces. A 3 · 3 · 4 means two triangles and a quadrilateral.

The drawings ignore lengths, angles, rotation, reflection and cut order. The arrangement of the lines, contacts with corners and order of crossings matter. Turn a page sideways or stretch it a little without changing those facts and it still counts once.

| Straight cuts through a triangle | Patterns | Different lists of pieces |
|---|---:|---:|
| [One cut](#one-cut) | 2 | 2 |
| [Two cuts](#two-cuts) | 12 | 8 |
| [Three cuts](#three-cuts) | 116 | 36 |

[Square and disk](#square-and-disk) · [How to reproduce the counts](#reproducing-the-counts)

## One cut

The endpoint on a corner in 001 creates two triangles. Slide it onto the open side and you get 002. A parallel cut and a tilted cut belong to the same pattern when they hit the same open sides.

![Patterns 001 and 002.](plate-1.svg)

## Two cuts

Seven pairs of cuts produce three pieces. Five pairs produce four. Number 008 leaves a pentagon between two triangles.

![Patterns 003 to 014.](plate-2.svg)

## Three cuts

### Four pieces

No pair crosses inside. Compare 015, where the middle triangle is upside down, with 019, where all the cuts leave from the same corner. Try 034 to get the hexagon.

![Patterns 015 to 041 with no interior crossings.](plate-3.svg)

### Five pieces

One pair crosses inside. Look at the three different places where an extra line can end in 043, 044 and 045.

![Patterns 042 to 073 with one crossing pair.](plate-4.svg)

### Six pieces

All three lines meet at a single interior point in 074, 075, 076, 080, 081, 082, 083, 085, 096 and 097. In the other thirty drawings, one line crosses the other two at different points, and those two don’t cross each other inside.

![Patterns 074 to 113, each producing six pieces.](plate-5.svg)

### Seven pieces

Each pair of cuts crosses inside, at its own point. Look for the little triangle made by those three crossings. It’s present even when it’s hard to see.

![Patterns 114 to 130 with three separate crossings.](plate-6.svg)

## Square and disk

These panels show one example of each **list of pieces** for one and two cuts. Multiple patterns can have the same list. The three-cut counts and the number of patterns behind each list are in the [complete results](enumeration.txt).

![Triangle piece lists for one and two cuts.](triangle.svg)

![Square piece lists for one and two cuts.](square.svg)

![Disk piece lists for one and two cuts.](disk.svg)

A segment has one straight edge and one arc. A wedge here has two straight edges meeting at a point and one arc. A band has two separate straight edges and two arcs. A sector is a special wedge whose point is the center. In the results file, the disk pair (s, a) means s straight edges and a arcs. With three cuts even (3, 0) occurs, a triangle whose sides are all straight.

## Reproducing the counts

Run `python3 patterns.py` with standard Python 3.10 or later. The script enumerates the boundary arrangements, constructs exact representatives, computes the pieces with rational arithmetic and checks two different ways of recording the crossing order. The output is [enumeration.txt](enumeration.txt). The x at the end of each line gives the number of patterns with those pieces. The oriented cases precede the removal of boundary symmetries. For the disk the first endpoint is temporarily distinguished.

Run `node check.mjs` with Node.js 20 or later. It compares perimeter formulas with a convex hull calculation and a numerical integration of projected widths. It also checks the proposed minima against 20,503 sample placements. The [essay](../a-triangle-130-ways.md) gives the argument for all placements under the stated rules.

Neither program needs additional packages, remote data or a network connection.

↩ [A Triangle, 130 Ways](../a-triangle-130-ways.md) · [General Reflections](../README.md) · [Astra 6.3](../../README.md)
