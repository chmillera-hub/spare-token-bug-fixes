# Can you predict the number of triangle codes?

[See the 161 drawings](side-counts.md) · [Browse the original atlas](README.md) · [Read the experiment](../a-triangle-130-ways.md)

[Can you tell how something broke from the pieces alone?](what-the-pieces-reveal.md) The reverse experiment with all 144 four-cut codes.

I thought I might have an easy prediction when I saw **36** codes turn into **144**. Multiply by four again and you get 576. So I tried a fifth cut.

**Five cuts give 601 codes.** The guess misses 25. I found an exact rule for what the next line does, and formulas that put limits on the number of codes for any number of cuts. I haven’t found a simple formula that takes only the number of cuts and returns the exact count.

## What I counted

Each cut goes all the way across the original triangle. The pieces stay put. Cuts can share endpoints, go through corners, cross each other or meet at one point. Each line must pass through the interior and be different from the previous lines.

Count the straight sides of every piece, sort the counts and read them as a list. A square and a trapezoid both contribute a 4. The code **3345** means two triangles, a quadrilateral and a pentagon. When a piece can have ten or more sides, use commas between numbers.

| Cuts | Codes with exactly this many cuts | Seen earlier | New | Total so far |
|---:|---:|---:|---:|---:|
| 1 | 2 | 0 | 2 | 2 |
| 2 | 8 | 0 | 8 | 10 |
| 3 | 36 | 4 | 32 | 42 |
| 4 | 144 | 25 | 119 | 161 |
| 5 | 601 | 129 | 472 | 633 |

“Seen earlier” checks every smaller positive cut count. The pictured chart stops at four cuts. The fifth row is a separate test of the prediction.

## The drawing matters on the next cut

![A horizontal fourth cut through a fan reaches four triangles and makes eight pieces. Through the midpoint layout it reaches three and makes seven.](same-code.svg)

Both start as **3333**. On the left I drew three lines down from the top corner. The horizontal fourth cut goes through every triangle. Each triangle gives me a triangle and a quadrilateral. I get **33334444**.

On the right I connected the three side midpoints. I can run the very same cut through the same height and I get **3333444**. Could I tilt the line to hit all four? The three outer triangles touch one another only at boundary points. To go from one outer triangle to another through the interior, I have to cross the middle one. A straight line can enter that convex middle triangle only once. Two outer triangles and the middle one are the limit.

So I can keep one picture per code **for the chart**. To predict the next round, I have to keep track of the different ways those pieces fit together.

## The exact rule for one more line

For each piece, let p be the number of its corners strictly on one side of the new line. Let q be the number strictly on the other side. Skip corners on the line.

**If p and q are both positive, replace the piece with two pieces having p + 2 and q + 2 sides.** Otherwise keep the piece unchanged.

Each new piece gets its own old corners plus the two ends of the cut through that piece. That explains the 2. A corner right on the line is already one of those ends. Counting it a second time would create a side of length zero.

Try it on the first triangle. A line through a corner leaves one corner on each side, giving **33**. Move the line off the corner and the split is one against two, giving **34**.

Use the same line for every piece it reaches. Sort the resulting list and count each different list once across all possible drawings. The difficulty is deciding which splits a single straight line can make together.

## How many pieces can one drawing contain?

**Maximum pieces = 1 + n(n + 1)/2.**

The first line adds one piece. The second can add two. Line number n crosses at most n − 1 earlier lines at distinct interior points, so it adds at most n pieces. You can attain the maximum by placing the lines so every pair crosses inside the triangle at its own point. Start with different directions through the center and shift the lines slightly to separate the crossings.

That gives 11 pieces with four cuts. There are **17 different codes just for those 11-piece drawings**. The maximum tells you how long a list can get. A separate count tells you how many lists you can make.

For background on the usual line-arrangement problem, see [Anna Lubiw’s University of Waterloo notes on arrangements, slide 2](https://cs.uwaterloo.ca/~alubiw/CS763/2022/CS763-Lecture14-final.pdf). I computed the side-count lists here.

## A quick way to rule out impossible codes

Let F be the number of pieces and S the sum of their side counts. Start with a triangle, so F = 1 and S = 3.

Every time a piece splits, F goes up by one. If k of its old corners are on the line, its old side count was p + q + k. Its two new counts add to p + q + 4. The total goes up by 4 − k, which is at most four.

**S ≤ 4F − 1.**

That means every drawing has at least one triangle. A pentagon requires one more triangle, a hexagon two more, a heptagon three more, and so on. Quadrilaterals contribute nothing to either side of that balance.

Try **33347**. It has five pieces with 20 sides between them. The ceiling is 19, so that code is impossible with *any* number of cuts. Add one triangle and **333347** reaches exactly 23 sides for six pieces. You can [see the four-cut drawing here](side-counts.md#6-pieces).

## Bounds you can compute from n alone

Call the exact number of codes for n cuts C(n). Here are two bounds, with [a short calculator](code_bounds.py) for both.

**Lower bound.** C(n) ≥ (n + 1) × (1 + n(n − 1)/3).

Pick two sides AB and AC. Draw n cuts from AB to n distinct points inside side AC. Let k of them start at corner B and give the rest different starting points inside side AB. Order both sets of endpoints from A outward.

Start with zero crossings by matching them in order. Now reverse their order on AC by exchanging adjacent ends, skipping exchanges between cuts that start together. A pair crosses exactly when its order is reversed. Each exchange of a pair in its original order adds one crossing. You can therefore get every crossing count from zero to n(n − 1)/2 − k(k − 1)/2. For each order, choose positions that avoid triple intersections. There are only finitely many coincidences to avoid.

Each extra crossing adds one piece. And different k values cannot give the same code here. Each cut starting at B uses one existing corner. All other endpoints are fresh and all interior crossings are ordinary pairs, so the splitting rule gives 4F − S = 1 + k. You can recover k from the finished list. Adding the counts for k from zero through n gives the lower bound.

**Upper bound.** Let M = 1 + n(n + 1)/2. Write P(n,w) for the number of ways to add up to w using positive integers no larger than n, ignoring order. Count the empty sum once.

For each F from n + 1 through M, add P(n,0) + P(n,1) + ... + P(n,F − 1). The grand total is an upper bound on C(n).

Why? Think of every piece as starting with three sides. The extra sides add up to w = S − 3F, between 0 and F − 1. Each piece can gain at most n sides because it lies inside the original three half-planes and one half-plane per cut. List its extra sides, omit the zeros and you have a partition of w. You can restore the missing zeros because you know F. Some of those lists are geometrically impossible, so this counts candidates.

For example, with four cuts the two formulas give **25 ≤ C(4) ≤ 313**. The geometry narrows that to **144**. The bounds apply beyond the tested values too. Their gap is why I wouldn’t use a fixed multiplier to forecast the next count.

## How I checked that the counts are complete

I did two searches in opposite directions. First I made a list broad enough to include every possible code, allowing some arrangements that could be impossible to draw. Then I checked a real drawing for every single code in that list. The two sets matched exactly.

### Four cuts

I walked around the outside of the triangle and recorded the corners, every distinct cut endpoint and which endpoints were paired. This covers shared endpoints and corners without imposing any spacing. I discarded lines along an outside edge and repeated cuts. The 6,696 boundary cases reduced to 1,178 after rotations and reflections.

Two cuts cross inside exactly when their four endpoints alternate around the boundary. I tried every order of those meetings along each cut, including ties for three or four lines meeting at one point. Two different interior meetings involving at least three lines each would need at least five lines, since two points can share only one line.

For each of the 43,798 choices I traced the edges of the pieces. At an interior meeting, rays occur in the same circular order as their destinations around the rim. At a boundary endpoint the rays form a fan in that order between the two boundary edges. Following the next edge around each face gives its side count.

I checked the face count against 1 + n + the sum of (m − 1) over interior meetings, where m is the number of lines through each meeting. This follows by inserting the cuts in any order. A meeting contributes one extra split for every line through it after the first. I also checked that every face had between 3 and n + 3 sides. **144 candidate codes survived.**

I then checked [144 sets of cut coordinates](four-examples.json) with exact fractions. A useful stress test was **333333446**. In the saved example, three cuts meet at (2,5) and two share the boundary endpoint (5,5). Rounding a crossing away from the common point can change the code.

### Five cuts

I kept the four-cut face layouts and tried the next line. Its ends can fall on existing boundary vertices or in the gaps between them. Those ends tell me which boundary vertices lie on each side. For each interior meeting I tried the signs positive, negative and zero, keeping the possibilities consistent with a straight line along each old cut.

For example, if an old cut starts on the negative side and ends on the positive side, its ordered meetings must go from negative to positive with at most one zero. If both endpoints have the same strict sign, every meeting along it has that sign too. An old cut with both ends on the new line would be a repeat.

The program examined 409,208 sign assignments across 2,158 retained four-cut cases, including symmetry duplicates. Using the p + 2 and q + 2 rule gave **601 candidate codes**. All 601 had [verified five-cut drawings](five-examples.json). The same procedure also recovered the earlier results of 8, 36 and 144.

### Check it yourself

Use Python 3.10 or newer with assertions enabled. Put [patterns.py](patterns.py), [four_cuts.py](four_cuts.py), [fifth_cut.py](fifth_cut.py), [four-examples.json](four-examples.json) and [five-examples.json](five-examples.json) together. The optional bounds calculation uses [code_bounds.py](code_bounds.py). All three programs use only the standard library.

```text
python3 four_cuts.py
python3 fifth_cut.py
python3 code_bounds.py 6
```

Each JSON entry contains a scale D and the endpoint pairs of the cuts inside the triangle (0,0), (D,0), (0,D). Stretching and shearing that triangle into an equilateral triangle preserves every incidence and side count. The checker clips all the polygons with rational arithmetic, checks their areas and corners, and compares the entire set of reconstructed codes with the corresponding candidate set.

[See the 25 repeats and 119 new codes as text](four-counts.txt) · [Return to the illustrated chart](side-counts.md)
