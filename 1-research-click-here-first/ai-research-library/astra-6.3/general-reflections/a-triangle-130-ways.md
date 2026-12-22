<a name="triangle130-astra-b"></a><a name="triangle130-index-b"></a>

# A Triangle, 130 Ways

*An experiment with scissors, a square, a disk and the arithmetic cost of sharing one bit.*

I got two patterns with one straight cut through a triangle. Twelve with two cuts. **One hundred and sixteen with three.**

The part that made me stop and check the whole damn thing again was how few shapes you need to make all that variety. With three cuts through a triangle, every piece in the entire collection has either three, four, five or six sides. That’s it. Four kinds of polygon, 36 different lists of pieces and 116 different ways of arranging the cuts.

I get 42 unique side-count codes across these first three rounds. For instance, six ways to make four triangles share the code **3333**. Four lists occur with both two and three cuts, so 2 + 8 + 36 − 4 = 42.

**Update.** A fourth cut adds 119 new codes. The [expanded chart](cut-and-glue/side-counts.md) keeps one drawing for each of the **161** codes. I also [tested the counting rule through five cuts](cut-and-glue/counting-codes.md).

You can see [all 130 triangles together in the atlas](cut-and-glue/README.md). I kept the numbers on the pictures so we can point to a particular one and argue about it.

Here’s the other result I wanted. You can cut an equilateral triangle, a square and a disk once each, use all six pieces, and rearrange them so that the total area stays the same, the length of the outside edge stays the same, **and a geometric cost in the arithmetic tensor geometry paper goes down**.

I’ll show exactly what moved, what I measured and how to beat the first arrangement.

## What do you mean by a different shape?

Take a pair of scissors to the top corner of an equilateral triangle and cut straight to the midpoint of the base. You’ve made two matching right triangles. Move the bottom end of the cut a little to the left. The pieces are still triangles. They’ve lost the right angles and they don’t match anymore.

Move the top end just a hair off that corner, down one of the sides. One of those triangles now has four sides.

I love the size of that discrepancy. I can move an endpoint quite a distance along the base without changing the number of sides of anything. I can move the other endpoint such a tiny distance that I can barely see what I’ve done and change the answer.

![An altitude, two cuts across a triangle, a diameter and an off-center chord.](cut-and-glue/cuts.svg)

A cut connecting the interiors of two sides gives a triangle and a quadrilateral. When the cut is parallel to the remaining side, the smaller triangle is equilateral and the quadrilateral is an isosceles trapezoid. If the cut is tilted away from parallel, the four-sided piece has no parallel pair.

I’m using *disk* for the filled-in circle. A straight cut across it runs along a chord. The small cap and the big piece are called the minor and major [circular segments](https://mathworld.wolfram.com/CircularSegment.html). A diameter is the special chord that gives you two semicircles.

So if a different size, angle or proportion is enough, **there are infinitely many answers on the very first cut**. Even if you ignore size, you can continuously change an angle in a triangular piece. I wanted something we could finish counting.

## Three different counts

I left the pieces exactly where they fell. Each new line runs all the way across the original shape. Cuts can go through corners, meet at the boundary, cross inside or pass through the same interior point. A tangent, a line along an outside edge or a repeat of an earlier cut doesn’t divide any new material. I excluded those.

I kept three separate tallies.

**Piece kinds** count a polygon by its number of sides. A rectangle and a trapezoid both go in the four-sided bin. For the disk I record the number of straight sides and the number of circular arcs. A semicircle and a little cap each have one of each.

**Piece lists** tell you everything you can empty onto the table from one cutting. Two triangles and a pentagon go down as 3 + 3 + 5. The order on the table doesn’t matter. Repeated pieces count.

**Cutting patterns** keep track of where the cuts go. Which ends touch a corner? Which share a point? In what order do the ends occur around the boundary? Which ends connect, and in what order do the lines meet inside? I allow rotation, reflection, sliding that preserves these facts and any order of making the cuts. A right angle or a pair of parallel lines gets no extra credit.

| Start | Cuts | Pieces per trial | Piece kinds | Piece lists | Cutting patterns |
|---|---:|---:|---:|---:|---:|
| Triangle | 1 | 2 | 2 | 2 | 2 |
| Triangle | 2 | 3–4 | 3 | 8 | 12 |
| Triangle | 3 | 4–7 | 4 | 36 | 116 |
| Square | 1 | 2 | 3 | 4 | 4 |
| Square | 2 | 3–4 | 4 | 17 | 41 |
| Square | 3 | 4–7 | 5 | 66 | 596 |
| Disk | 1 | 2 | 1 | 1 | 1 |
| Disk | 2 | 3–4 | 3 | 3 | 3 |
| Disk | 3 | 4–7 | 7 | 14 | 15 |

The counts come from [the enumeration here](cut-and-glue/patterns.py). Each row starts fresh. The illustration numbers cover the triangle rows. The [full results](cut-and-glue/enumeration.txt) include the square and disk too.

A square gives you four choices with one cut. Use a diagonal and you get two triangles. Start at a corner and end inside a nonadjacent side and you get a triangle and a quadrilateral. Clip off a corner and you get a triangle and a pentagon. Connect opposite side interiors and you get two quadrilaterals.

Try this with a disk. Make two parallel cuts. There’s a band between them with two straight edges and two arcs. Slide the two cuts together at one end until they meet on the rim. The band loses an arc. Let the crossing move inside the disk and the piece count goes up to four. Each of the four pieces has two straight sides and one arc. When both cuts are diameters you get four circular sectors.

![All four disk results. The wedge label describes two straight sides meeting and a circular arc.](cut-and-glue/disk.svg)

The disk gives one of my favorite surprises with three cuts. Pick three points on the rim and connect them in pairs. Each cut goes all the way through. You now have three caps **and a perfectly straight-sided triangle made entirely out of the inside of a circle.** No piece of the original rim belongs to the sides of that triangle.

## Why twelve can also be eight

![The twelve two-cut triangle patterns, numbered 003 through 014.](cut-and-glue/plate-2.svg)

Look at 003 and 004. In 003 the two lines meet partway along a side. In 004 they both leave from a corner. Empty either one onto the table and you have three triangles. I can tell the two patterns apart from a photograph of the cuts. If you just read me the list of side counts, I can’t.

Numbers 005, 006 and 007 all give two triangles and one quadrilateral. Numbers 011 and 012 both give two triangles and two quadrilaterals. Those repetitions account for the whole difference between twelve patterns and eight lists.

Now look at 008. We started with three sides. We made two straight cuts. Where the hell did that **pentagon** come from?

It kept part of each of the three original sides and acquired an edge from each cut. Do the same thing at three corners and you get the pink hexagon in 034. The boundary of a piece remembers some of the old edges and some of the decisions that cut it out.

That gives a useful upper bound. Every piece is convex, because each time we keep the material on one side of a straight line we preserve convexity. Any one line can contribute at most one edge to a convex piece. An n-sided polygon after k cuts can therefore give a piece with at most n + k sides.

## Where the explosion actually happens

The third cut through a triangle produced this breakdown.

| Pieces on the table | How the cuts meet inside | Patterns | Different piece lists |
|---:|---|---:|---:|
| 4 | No interior crossings | 27 | 7 |
| 5 | One crossing pair | 32 | 9 |
| 6 | Two crossing pairs, or all three lines through one point | 40 | 9 |
| 7 | Three separate crossings | 17 | 11 |

Of the 40 patterns that yield six pieces, 30 have two crossing pairs. The other ten are the particularly delicate ones where all three lines run through one point.

Compare [074](cut-and-glue/plate-5.svg) with [114](cut-and-glue/plate-6.svg). In 074 all three cuts meet in the center. Nudge one of those cuts away from that meeting point while keeping all three pairs crossing inside. You can open a tiny triangle where there used to be a point. You’ve just manufactured a whole extra piece without making an extra cut.

Here’s a rule you can use before touching the scissors. Count the *distinct* places inside the shape where the next cut hits the old cuts. Add one. That’s how many new pieces you’ll gain. If the new line hits two older lines at their common crossing, it has met them at one place.

That’s why three cuts top out at seven pieces. Start with one, then gain at most one, two and three. For k straight cuts the maximum is 1 + k(k + 1)/2. You can attain it by keeping the pairwise crossings inside and avoiding any triple meeting. A small cluster of nearly concurrent lines with distinct directions will do, after tiny adjustments to separate the crossings.

**How many pieces can I get?** grows relatively slowly. **How many ways can I get them?** is where the numbers start getting ridiculous. Three terms of that sequence aren’t enough to claim a particular long-term growth law.

## How I checked that I’d found them all

A million random slices would be a lousy experiment for this question. How often would a random line hit a specified corner exactly? How often would three independently chosen lines run through exactly the same point? I’d miss some of the most interesting pictures while piling up evidence that I’d done a lot of work.

So I counted the ways the ends can be arranged before I picked coordinates.

Three cuts have six ends. Several can meet. I listed every way to put their distinct locations at corners and in order along the open sides. Then I paired the ends into three different chords and rejected lines that ran along an outside edge. For the disk a circular order suffices.

Two chords cross inside precisely when their four distinct endpoints alternate around the rim. If one line crosses two others that don’t cross each other inside, their order along the first line is forced by the boundary. If all three pairs cross, there’s one extra choice. The intersection of two lies on one side of the third, right on it, or on the other side. Those are the two orders and the shared meeting point. The code constructs actual examples of all three cases wherever needed.

Before removing the symmetries of the triangle, three cuts give 508 boundary arrangements. Of those, 38 have every pair crossing. Giving each of those three versions takes the count to 508 + 2 × 38 = 584. I compared every version around the triangle in both directions, starting from each corner, and kept one representative of each match. That leaves 116. Dividing by six would give nonsense because some pictures match themselves under a rotation or reflection.

I checked the classifications two ways. One uses the sign of a determinant of three line equations. The other walks along every cut and records which lines it meets in what order, including ties. They produced the same groups. I also split each polygon with exact fractions and checked the number and area of the pieces. For the triangle, I worked on an easy coordinate grid and stretched the result back to an equilateral triangle. That change preserves straight lines, contacts and crossings.

For the disk the computation puts an extra marker on each arc between successive endpoints. It clips the inscribed polygon and replaces the two edges at each surviving marker with one arc. That checks the boundary types. The polygon’s area check is for the inscribed polygon only.

I’ve put the [six pages of drawings, the counts and the checks](cut-and-glue/README.md) together so somebody else can try to find a pattern I missed.

## Okay, glue the damn things together

I wanted something more satisfying than a bunch of pieces that happen to fit. I wanted to pick a mathematical property, make a reasonable guess about the best shape for it and see whether another arrangement could beat that guess.

The old [Wallace–Bolyai–Gerwien theorem](https://mathworld.wolfram.com/PolygonDissection.html) says any two equal-area polygons can be dissected into finitely many matching polygonal pieces. It doesn’t give me a budget of one cut per shape, and a disk has a curved edge. So I made a puzzle with those particular constraints.

Take an equilateral triangle of side 2, a square of side 1 and a disk of diameter 1. The sizes are deliberate. They make several edges interchangeable.

![One full cut through each shape and one possible assembly.](cut-and-glue/assembly.svg)

Cut the triangle down its altitude. Each right triangle has legs 1 and √3. Turn the pieces over as needed and join their hypotenuses so the right angles sit at opposite corners of a rectangle. The result is 1 high and √3 wide.

Split the square into two strips, each 1 high and 1/2 wide. Put one at either end. Now the rectangle has length L = 1 + √3 and height 1. I’m going to keep that rectangle fixed.

Cut the disk along a diameter. Each semicircle can attach by its whole flat edge to any side with a unit of free space. Put one at each short end. That smooth figure is a [stadium](https://mathworld.wolfram.com/Stadium.html).

Now peel the two caps off and put them on the long top edge. Try them far apart. Try them touching in the middle. Keep the caps outside the rectangle, with no overlap.

In every arrangement the area is L + π/4. The outside perimeter is 2L + π. The rectangle started with perimeter 2L + 2. We covered two units of boundary and added two semicircular arcs with total length π.

I can’t distinguish these layouts by weighing the paper or running a thread around its exact outline.

## Put six dots on the paper

Mark the four corners of the rectangle. Mark the midpoint of each semicircular arc. Let those last two dots travel with their pieces.

Now stretch an imaginary rubber band around the **six dots**. It can pass over the paper or over empty space. It only has to enclose the dots. Its path is the boundary of their convex hull.

![The same six pieces in three positions with the convex hull of the six dots shown in red.](cut-and-glue/three-layouts.svg)

Take half the length of that band. For a single shared bit this is exactly the geometric cost used in the [arithmetic tensor geometry preprint](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026).

In A the band has two long runs of length L and four diagonals. Each diagonal goes half a unit across and half a unit up or down. Its length is 1/√2.

**A costs L + √2, about 4.1463.**

In B the band goes along the bottom, up both ends, across the two sloping shoulders and straight from one high dot to the other. That last stretch has length L − 1. It sails straight over the dip between the two semicircles.

**B costs L + (1 + √2)/2, about 3.9392.**

In C the high dots are one unit apart. Each shoulder runs √3/2 horizontally and 1/2 vertically. Square those distances, add and take the square root. The shoulder is exactly 1 long.

**C costs (L + 5)/2, about 3.8660.**

There’s the original equilateral triangle again. The two sloping sections of the band in C have the proportions of the very first right triangles we cut, at half the size. I didn’t have to put those triangles there. They show up in the empty space between the marks.

## Can you do better than C?

Here’s a precise version I can answer. Keep the assembled rectangle and the six marks as described. Each cap has to sit outside, with its diameter entirely on one edge. Their interiors can’t overlap. Slide them anywhere those rules permit.

There are four kinds of placement, up to symmetry. Two short ends. One short and one long side. Opposite long sides. Both on the same long side.

On a short end there’s no room to slide. The band replaces a side of length 1 with two diagonals of combined length √2. On a long side with a single cap the shortest detour occurs when it’s centered. Imagine reflecting one corner across the horizontal line through the high dot. A broken trip from one corner to the dot to the other corner becomes a straight trip to the reflected corner when the dot is centered. The length is √(L² + 1).

So opposite long sides cost at least 1 + √(L² + 1), about 3.9093. An adjacent short and long pair costs at least the average of that and A, about 4.0278. The corner between adjacent caps stays on the hull, possibly in a straight run, because each tip sits at least half a unit back from that corner along its edge.

What if both go on top? Let g be the horizontal distance between their high dots. It can’t be less than 1. The two shoulders together have horizontal runs totaling L − g. Flip the downward shoulder upward and put the two shoulder vectors end to end. Together they rise 1. By the triangle inequality their combined length is at least √((L − g)² + 1). Equality requires equal horizontal runs.

The upper path therefore has length at least

**g + √((L − g)² + 1).**

As g increases by a small distance, the first term gains that whole distance. The diagonal in the second term gets shorter by less than that distance because it still has a vertical component. The minimum occurs at g = 1, with the caps centered together. That gives C.

The close comparison is C against opposite long sides. Twice their difference, in the order opposite minus C, is 2√(L² + 1) − (L + 3). Both quantities being compared are positive. Square them and subtract. With L = 1 + √3, the answer is exactly **1**. So C really wins.

I checked [20,503 sampled placements](cut-and-glue/check.mjs) as a separate test. The argument above covers the spaces between samples. Change which dots carry the bit, let the rectangular body come apart, or pick a different scoring rule and the question is open again.

## What in the world is a bit doing on a piece of paper?

This is where I went looking for the actual paper people were talking about. [OpenAI’s release notes](https://github.com/openai/math#readme) attribute the manuscripts to an internal model, describe their varying levels of verification and leave priority questions open. The [manuscript itself](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L101-L191) credits earlier work on the exact geometric bound. I’d be careful about crediting the entire idea of measuring tensors with geometry to a single AI.

I was delighted by the very first example. **An equilateral triangle.**

Put a little two-position switch at each of three corners. Give each switch its own slot in a table of numbers. There are eight possible triples of settings. Put a 1 at 000 and 111, and a 0 at each of the other six entries. That table is a tensor with three binary indices. The two surviving settings say that all three corners agree on a single bit.

Do it with six dots. There are 64 possible strings of six bits. The only entries equal to 1 are 000000 and 111111. We have six locations and one shared choice.

For one shared index with d possible values, the paper’s cost is

**half the perimeter of the convex hull of its locations × log₂(d).**

For two points use their distance. For one point use zero. For a product of independent shared indices add the individual costs. A binary choice contributes a multiplier of 1. A choice among eight values contributes 3.

On a unit equilateral triangle, two corners sharing a bit cost 1. Include the third corner and the cost becomes 1.5. Add a fourth dot inside the triangle sharing that very same bit and the cost stays 1.5. Move it far enough outside and you start paying again.

That last sentence is a claim about this particular measure. Actually building a device with another receiver can involve plenty of work. The number 1.5 is a geometric weight in a tensor problem. It does not promise you can wire up three buildings with a meter and a half of cable.

## Which cut sees what’s going on?

Suppose the two upper corners of a square share one bit and the two lower corners share a second, independent bit. Draw a vertical line through the middle. Now draw a horizontal one instead.

![Both cuts produce two identical rectangles. The vertical cut separates both pairs. The horizontal cut separates neither.](cut-and-glue/two-bits.svg)

The pieces of paper in both experiments are identical. Rotate them a quarter turn and they match perfectly.

Across the vertical cut the two bits on the left have to match the two on the right. Index the rows by the left settings and the columns by the right settings. You get a four-by-four identity matrix. Four independent rows. Rank 4.

Across the horizontal cut the top pair just has to agree with itself. The bottom pair can make its own decision. Both allowed top settings permit exactly the same two bottom settings. The two nonzero rows are identical. Rank 1.

Turning the cut changed the base-two logarithm of the rank from 2 to 0.

That operation of treating the slots on one side as a row label and those on the other side as a column label is called a *flattening*. There’s also a precise version of gluing. If two arrays have matching slots, multiply the entries with matching labels and sum over that shared label. That’s a [tensor contraction](https://tensornetwork.org/diagrams.html). For two matrices it’s the familiar row-by-column multiplication.

Here’s a little gluing experiment. A matching rule between two binary switches allows 00 and 11. A reversing rule allows 01 and 10. Glue two reversing rules through a middle switch whose value you sum over. The outside switches agree. You have made a matching rule out of two rules that each insist on disagreement.

And if you glue two matching rules together instead, the outside switches also agree. The finished object doesn’t tell you which pair of pieces you started with.

## Why the rubber band knows about every straight cut

Hold a ruler beside the six marks and project each mark straight onto it. Slide a line perpendicular to the ruler from one end to the other. The line separates some dots from others for exactly the distance between the first and last projected marks.

For the one-bit tensor, every such split has rank 2. One row can match all zeros and another can match all ones. Outside that interval all the dots lie on one side and the rank is 1. So if you total up the log₂ rank as you slide the line, you’ve measured the width of the marks in that direction.

Now turn the ruler through half a revolution. [Cauchy’s perimeter formula](https://mathworld.wolfram.com/CauchysPerimeterFormula.html) says the integral of these widths from 0 to π is the convex hull’s perimeter. Take half that integral. Equivalently, multiply the average width by π/2.

You can see why it works. Walk once around the convex hull while watching your shadow on the ruler. It travels from one extreme to the other and back. That’s twice the width. A straight edge of length s contributes s times the absolute cosine of its angle to the ruler. Over a half-turn the integral of that absolute cosine is 2. Add up the edges and cancel the twos.

I repeated the calculation for A, B and C by sweeping through 65,536 directions, using just the coordinates of the dots. The direct hull calculation and the sweep agreed to at least eight decimal places in each case.

This is the connection I was hoping to find. The [paper’s discussion of integrating cut bounds](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L483-L541) does precisely this kind of accounting, using Gaussian projections with a normalization that gives the same answer here. It also explains where the shortcut fails. In a sum of tensors, one term can dominate for one cut and another term for another cut. Picking a different winner every time can overstate what any single term has accomplished.

## Where the arithmetic comes in

Suppose I give you permission to get the answer a little wrong in two different senses.

One error has to be small in the ordinary sense, measured across the table relative to the size of the target. A second error can be huge in ordinary size, but every entry must be an integer divisible by a specified power of two. For example, 1,024 disappears if you only look at remainders on division by 1,024. It’s still a hell of a long way from zero on an ordinary ruler.

Can you use both allowances, together with sums of simpler constructions, to get around the geometric cost?

[The preprint’s introductory lower bound](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L164-L191) addresses many copies of a fixed product of shared indices. It allows a subexponential number of terms built from pairwise wires and local linear maps. The ordinary relative error must tend to zero. For the approximation, the number of binary fractional places divided by the exponent in the divisibility condition must tend to zero too.

Under those hypotheses the authors give a lower bound on the cost of at least one term. For n copies of the unit triangle bit, that bound is 1.5n minus a correction whose size divided by n tends to zero. My paper puzzle tests the geometric quantity in that statement. The proof that this quantity survives the two kinds of error is the much harder work in the manuscript.

## The seam I’d try next

Take the unit equilateral triangle again. Put one shared bit at its corners. Its cost is 1.5.

Cut the triangle across the midpoints of two sides. Give the little triangle one shared bit at its vertices and give the trapezoid an independent shared bit at its vertices. Now the total cost is 2.

Why? Add up the perimeters of the two pieces. You count the old outside once and the new seam twice. Divide by two. **The extra cost is exactly the length of the cut.**

Use the altitude instead and the cost becomes 1.5 + √3/2, about 2.366. Both experiments give two pieces. They make different demands on the new shared labels.

If you keep just one shared bit across all the marked points, including both ends of either cut, the cost remains 1.5. The new marks are still inside the old hull.

I think that’s the most interesting thing to carry away from the scissors. You can draw the same line in exactly the same place, make exactly the same pieces, and get a different mathematical answer depending on whether the two sides are allowed to make independent decisions.

When I look at a seam now, I want to know what still has to agree across it.

---

↩ General Reflections · [A Triangle, 130 Ways](README.md#triangle130-index-a)

↩ Astra 6.3 · [A Triangle, 130 Ways](../README.md#triangle130-astra-a)
