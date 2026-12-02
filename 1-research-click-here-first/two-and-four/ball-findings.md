# Questions about balls and circles inside boxes

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program ball_checks.py in the folder boring-things/research-program-files/two-and-four-scripts and the printed results sit beside the program. The filling percentages were measured on a cube built out of 160 × 160 × 160 small blocks so they can be off by about half a percent. The best packing of equal balls and the fractal size of the leftover dust are stated from memory. No other person has reviewed the page yet.

## What share of its box does a ball fill in each dimension?

A ball that touches every wall of its box fills less of the box in each higher dimension because the corners of the box take up more and more of the room:

- 1 dimension: a segment fills its segment at 100%.
- 2 dimensions: a circle fills pi/4 = 78.54% of its square.
- 3 dimensions: a ball fills pi/6 = 52.36% of its cube.
- 4 dimensions: pi²/32 = 30.84%.
- 5 dimensions: pi²/60 = 16.45%.
- 6 dimensions: pi³/384 = 8.07%.
- 7 dimensions: 3.69% and 8 dimensions: 1.59%.

A straight grid of balls with one ball in each little cube keeps the same share no matter how many balls there are because every cell is a copy of one ball in one cube. So a straight grid of circles fills 78.54% and a straight grid of balls fills 52.36%.

## Is there a link between the 4 in pi/4 and the 6 in pi/6?

The 4 is 2 × 2 for the flat circle and the 6 is 2 × 3 for the ball because the share climbs two dimensions at a time by the rule: share in d dimensions = pi ÷ (2 × d) × the share two dimensions lower.

- The circle builds on a point whose share is 1 so the circle's share is pi ÷ (2 × 2) = pi/4.
- The ball builds on a segment whose share is also 1 so the ball's share is pi ÷ (2 × 3) = pi/6.
- Climbing further gives pi/8 × pi/4 = pi²/32 in 4 dimensions and pi/10 × pi/6 = pi²/60 in 5 dimensions and pi/12 × pi²/32 = pi³/384 in 6 dimensions. The program matched every step against the standard volume formula.

Going up two dimensions adds two new directions. A ball in d dimensions can be sliced into flat discs stacked over a smaller ball two dimensions lower so each disc adds one circle's worth of room (the pi) and averaging the shrinking discs toward the edge brings the 1 ÷ d while the box doubles its side in the two new directions which divides by 2 × 2 = 4. Together 2 × pi ÷ d ÷ 4 = pi ÷ (2 × d). The even dimensions climb from a point and the odd dimensions climb from a segment so pi gains one more power every two dimensions. The 5 dimensional share pi²/60 is one tenth of pi²/6 because pi²/60 = (pi/10) × (pi/6) and its tie to 1 + 1/4 + 1/9 + … = pi²/6 is a lookalike: the 6 in pi/6 is 2 × 3 from the dimensions of the ball while the 6 in pi²/6 is 1 × 2 × 3 from the sine wave.

## How much can equal circles or equal balls fill?

- Equal squares or equal cubes fill a big box at 100%.
- A straight grid of circles fills pi/4 = 78.54% and shifting every other row half a step into a honeycomb fills pi ÷ (2 × √3) = 90.69%.
- A straight grid of balls fills pi/6 = 52.36% and the stacking used for oranges at a grocery fills pi ÷ (3 × √2) = 74.05%. As far as the chatbot knows both best values have been proven to be the most that equal circles or equal balls can fill.

## What happens when the gaps are filled with the biggest sphere or the biggest cube that fits each time?

Start with the ball that fills 52.36% of a cube and keep adding the biggest piece that fits anywhere in the gaps that remain like the Sierpiński carpet with round or square holes.

- With spheres the next biggest pieces are the 8 corner balls with radius (2 − √3) ÷ 2 = 0.134 and the fill rises to 60.42%.
- With cubes the next biggest pieces are the 8 corner cubes with side 0.211 and the fill rises to 59.91%.
- After 800 pieces the spheres filled 82.9% and the cubes filled 88.5%. Each doubling of the piece count kept about 87% of the empty space with spheres and about 80% with cubes so cubes close the gaps faster because a cube sits flush against flat walls and other cubes while every sphere leaves curved pockets wherever it touches something.

As far as the chatbot knows both fillings reach 100% when the pieces keep shrinking forever and the difference is the shape of the leftover. With spheres the leftover turns into a dust like a three dimensional Sierpiński carpet with a fractal size of about 2.47 (between a surface and a solid) and a dust of that size should keep about 86% of the empty space per doubling which is close to the measured 87%. With cubes the leftover clings to the round surface of the first ball because square corners can never sit flush against a curve. For comparison the Sierpiński carpet leftover has size log 8 ÷ log 3 = 1.89 and its three dimensional cube version has size log 20 ÷ log 3 = 2.73.

## Is the ball inside a cube like the difference between 1 + 1/2 + 1/3 + … and the natural log?

The constant 0.5772 is the leftover between a staircase and a smooth curve. The sum 1 + 1/2 + 1/3 + … + 1/n is a staircase of boxes 1 wide and the natural log of n is the smooth area under the curve 1/x so the staircase sticks out above the curve in little slivers. The program measured the gap at 0.6264 for 10 boxes and 0.5822 for 100 and 0.5777 for 1000 and 0.5772162 for a million. Every sliver slid left fits inside the first box without overlapping the others because sliver k only spans the heights between 1/(k + 1) and 1/k so together the slivers fill 57.72% of the first box. The staircase never fully catches the curve and stays ahead by a fixed 0.5772.

A ball inside a cube compares one smooth shape with another smooth shape so no steps are being compared against a curve and the closeness of 52.36% to 57.72% looks like a lookalike. Filling the gaps around the ball with ever smaller pieces does the opposite of the staircase because the leftover shrinks to nothing when the volume is finite while the staircase keeps a fixed gap because 1 + 1/2 + 1/3 + … grows forever.

The grid of lamps has its own two dimensional version of the constant. The light from every lamp within a circle of reach R minus the smooth curve 2 × pi × ln R settled at 2.5851 for a reach of 100 and 2.5849 for 1000 and 2.5850 for 3000. That 2.585 equals pi × (2 × 0.5772 + 2 × ln 2 + 3 × ln pi − 4 × ln 3.6256) where 3.6256 is the factorial-style function at 1/4 (the page [orchard-findings.md](orchard-findings.md) has the lamp numbers).

## Is the best ball stacking squared the same number as the sum pi²/18?

Yes because (pi ÷ (3 × √2))² = pi²/18 = 0.548311 which is exactly the Pascal triangle sum 1/(1 × 2) + 1/(4 × 6) + 1/(9 × 20) + … (each piece is 1 divided by a square times the middle number of a row of Pascal's triangle). Both equal 2 × (pi/6)². The program turn_checks.py in the same scripts folder checked the match to every printed digit.

- The best stacking of equal balls fills pi ÷ (3 × √2) = √2 × pi/6 = 74.05% so the best stacking holds exactly √2 times as much as the straight grid of balls (pi/6 = 52.36%). Each layer settles into the dips of the layer below so neighboring balls touch along the diagonals of the cube faces which are √2 times as long as the sides and each ball gets √2 times less room.
- Flat circles do something similar because the honeycomb fills pi ÷ (2 × √3) = √3 × pi/6 = 90.69% so both best packings are pi/6 times a square root.
- The exact match still looks like a lookalike because the two pi/6's mean different things (the share of a cube filled by its ball against the 30 degree angle whose sine is 1/2) and the two 2's have different sources (√2 squared from the face diagonals against the formula that turns the square of the 30 degree angle into a sum).
- Squaring any packing share gives pi² divided by a whole number and small whole numbers under pi² are crowded with famous sums so matches are expected: pi²/6 = 1 + 1/4 + 1/9 + … and pi²/8 = 1 + 1/9 + 1/25 + … (the odd squares) and pi²/12 = 1 − 1/4 + 1/9 − 1/16 + … (signs flipping and also the honeycomb share squared) and pi²/18 (the Pascal sum and the best ball stacking squared) and pi²/24 = 1/4 + 1/16 + 1/36 + … (the even squares).
- Squaring the best stacking share also has a plain meaning: two points dropped independently into a huge stacking of oranges both land inside oranges 74.05% × 74.05% = 54.83% of the time.
