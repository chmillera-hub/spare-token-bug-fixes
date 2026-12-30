# How many ways can straight cuts divide a triangle or a square or a circle?

> **About this page:** One AI model (Claude Opus 5.6) wrote this page on 22 December 2026 after the author of this repository asked what pieces come out when a shape is cut all the way through in different places. The author guessed that one cut gives a triangle 2 or 3 results and that two cuts give about 10 and that three cuts give about 100. Every count comes from the programs in the folder boring-things/research-program-files/cutting-gluing-scripts with the printed results beside the programs. A quick search on the same day did not turn up a published list of these counts. No other person has reviewed the page.

## The short answer

The guess was close to exact because a triangle has 2 different ways to take one cut and 12 different ways to take two cuts and 116 different ways to take three cuts. The number of ways grows so fast because each new cut can miss or meet or cross every cut that came before.

| Shape | 1 cut | 2 cuts | 3 cuts |
|---|---|---|---|
| Triangle | 2 | 12 | 116 |
| Square | 4 | 41 | 596 |
| Circle | 1 | 3 | 15 |

The circle grows slowest because a circle has no corners and no separate sides so moving a cut around the rim changes nothing. The square grows fastest because a square has more corners and more sides where a cut can begin or end.

A simpler count that groups results by the number of sides of each piece is on the page [unique-codes.md](unique-codes.md) in this folder and gives 2 then 8 then 36 then 144 codes for the triangle.

## The picture of every triangle

Each color shows how many sides a piece has so yellow is 3 sides and blue is 4 sides and orange is 5 sides and purple is 6 sides.

![All 130 ways to cut a triangle with one or two or three straight cuts](cut-picture.svg)

## What counts as a different way

A cut can slide by a hair and leave slightly different sizes so the number of exact results is endless. The count above treats two results as the same way when one can be turned or flipped or slid into the other without any cut passing through a corner or through a meeting of other cuts. Cuts may cross and may start at a corner and may meet on the edge and three cuts may share one point.

If special placements such as corners and shared points are left out then a triangle has 1 way with one cut and 4 ways with two cuts and 18 ways with three cuts. Those 23 ways are the results a person gets from careless random cuts because a random cut almost never lands exactly on a corner.

The counts were made twice with two unrelated methods because one method could hide a mistake. The first method listed every order in which the ends of the cuts can sit around the edge. The second method drew more than a million sets of three random lines on the triangle and more than ten million on the square and then sorted the drawings into groups. Both methods landed on 116 for the triangle and 596 for the square. The circle counts come from the first method and the 15 ways for three cuts were also added up case by case.

## Four cuts

Four cuts through a triangle give at least 1178 ways because the ends of the four cuts can be ordered around the edge in 1178 different ways. The full number is larger because four crossing cuts can also pass each other on different sides in the middle.

- From one cut to two cuts the count grows 6 times bigger.
- From two cuts to three cuts the count grows about 10 times bigger.
- From three cuts to four cuts the count grows at least 10 times bigger.

## The pieces stay simple while the ways explode

Sorting the pieces by number of sides tells a calmer story because each extra cut adds only one new kind of piece to the triangle.

- One cut can leave pieces with 3 or 4 sides.
- Two cuts can leave pieces with 3 or 4 or 5 sides.
- Three cuts can leave pieces with 3 or 4 or 5 or 6 sides.

A square starts one step ahead so one cut leaves 3 or 4 or 5 sides and two cuts add pieces with 6 sides. A circle gives a slice (one flat side and one curved side) with one cut. Two cuts add a wedge (two flat sides and one curved side) and a band (two flat sides and two curved sides).

So the explosion lives in the arrangements and not in the pieces. Words work the same way because 26 letters stay 26 letters while the number of possible sentences runs away.

## Named shapes and the fewest cuts that make them

The number in each box is the fewest straight cuts that can produce the named piece from a triangle with equal sides or from a square. The program tried more than 2 million pairs of cuts on the triangle and more than 10 million pairs on the square.

| Piece | From triangle | From square |
|---|---|---|
| Equal-sided triangle | 1 | 2 |
| Right triangle | 1 | 1 |
| Right triangle with two equal sides | 2 | 1 |
| Rectangle | more than 2 | 1 |
| Square | more than 2 | 2 |
| Rhombus | 2 | more than 2 |
| Parallelogram | 2 | 2 |
| Kite | 2 | 2 |
| Trapezoid with matching slanted sides | 1 | 2 |
| Trapezoid with right angles | 2 | 1 |
| 5 sided piece | 2 | 1 |
| 6 sided piece | 3 | 2 |

A cut parallel to one side of the triangle leaves a small equal-sided triangle and a trapezoid. A cut that is even slightly tilted leaves a 4 sided piece with no parallel sides so a random cut almost never makes a trapezoid. A cut from a corner straight to the middle of the opposite side leaves two matching right triangles.

A square can never come out of a triangle with two cuts because every corner the triangle already owns is 60 degrees. So all four right angles would have to be made by the cuts and two cuts cannot make four right angles in one piece.

## A rule that tells the result before the cut

Two small sums predict the pieces before anybody picks up the scissors. Both sums hold when the cuts avoid corners and avoid meeting on the edge and when no three cuts share a point.

- **Number of pieces:** 1 + the number of cuts + the number of crossings. Three cuts that all cross each other make 1 + 3 + 3 = 7 pieces.
- **Total sides on all the pieces:** the sides of the starting shape + 4 for each cut + 4 for each crossing. One cut on a triangle gives 3 + 4 = 7 sides in total and 7 can only split into a 3 sided piece and a 4 sided piece.

Each cut adds 4 because the cut makes one new side for the piece on each side of the cut and also splits two old sides in half. A cut through a corner adds one less because the corner was already a place where two sides ended.

## What a random cut usually does

A random cut here means that every straight line touching the shape is equally likely. The exact chances come from comparing distances between corners and two million random lines per shape agreed with the exact chances to within a twentieth of one percentage point.

- **Triangle:** 100% of random cuts leave a 3 sided piece and a 4 sided piece.
- **Square:** 58.6% leave a triangle and a 5 sided piece while 41.4% leave two 4 sided pieces. The exact numbers are 2 − √2 and √2 − 1.
- **Pentagon with equal sides:** 38.2% leave a triangle and a 6 sided piece while 61.8% leave a 4 sided piece and a 5 sided piece. Those two numbers are the golden ratio split because the long distance across a pentagon is the golden ratio 1.618 times one side.
- **Hexagon with equal sides:** 26.8% leave a triangle and a 7 sided piece and 46.4% leave a 4 sided and a 6 sided piece and 26.8% leave two 5 sided pieces.

Random cuts are also lopsided. The smaller piece holds about 18% of the area of a triangle on average and about 19% of a square and about 21% of a circle. So a cut that lands near the middle is the unusual case.

The word random needs care. If the cut is made by picking two random spots on the edge of the square then the triangle result rises from 58.6% to 66.7% because that way of picking favors different lines.
