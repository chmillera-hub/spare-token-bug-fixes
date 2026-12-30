# Can you tell how something broke from the pieces alone?

[Triangle chart](side-counts.md) · [Counting the codes](counting-codes.md) · [Original experiment](../a-triangle-130-ways.md)

Give me six triangles, two quadrilaterals and a hexagon. Tell me they came from four different straight cuts across one triangle, with the pieces left in place until the cutting was over. You can throw away the photograph. You can even throw away the pieces. All I need to keep is **333333446**.

I can tell you three of the cuts went through the same point inside the triangle. The fourth cut crossed two of those three at separate points and shared an endpoint with the remaining one on the boundary. None of the four went through an original corner.

That surprised me. When I shortened the drawings to a string of digits, I thought I had thrown away the locations of every crossing. I did lose their coordinates. The digits still tell me how the cuts had to meet.

## Same number of pieces, same total number of sides

![Both drawings have four cuts, nine pieces and 32 sides. The left code requires three cuts to meet. The right one can be made with four separate pair crossings.](nine-pieces.svg)

On the left, look at the pink hexagon. On the right, replace the hexagon and one of the blue quadrilaterals with two gold pentagons. That trade leaves the total alone because 6 + 4 = 5 + 5.

Both piles have nine pieces, 32 sides and six triangles. If I give you the average number of sides, even as the exact fraction 32/9, you still can't tell those piles apart. Yet the right-hand pile, **333333455**, can come from four ordinary pair crossings. It can also come from a triple meeting. The left-hand pile requires the triple.

This is an **inverse problem**. In the forward direction, I show you the cuts and you tell me the pieces. Turn it around and the question becomes what the pieces can prove about the process that made them.

## How much does the code tell us?

I tested every one of the **144 distinct four-cut codes**, including the 25 that also occur with fewer cuts. I kept the number of cuts fixed. Could I tell whether at least three cuts met at a single point *inside* the triangle?

| What I kept | Had to happen | Couldn't happen | Either possible |
|---|---:|---:|---:|
| Number of pieces | 0 | 43 | 101 |
| Pieces and total sides | 5 | 95 | 44 |
| Full sorted code | 8 | 101 | 35 |

With the full code I could give a definite answer in **109 of 144 cases**. In 107 I could even recover the complete list of how many cuts met at each interior crossing. This counts every code once. Those fractions say nothing about how likely a random cut is to produce a particular code. If you draw lines independently from a continuous distribution of angles and offsets, the probability that three pass through exactly the same interior point is zero. On a real screen, a cluster of crossings closer together than one pixel might look like a single dot.

For the eight that require a common meeting, the entire list fits on two lines.

**3333333 · 33333333 · 33333334 · 333333344**

**333333345 · 333333355 · 333333446 · 3333334444**

Here’s how much uncertainty can remain in the other direction.

![Three drawings of 33333444 with three separate pair crossings, a triple and a pair, or one common intersection of all four cuts.](one-code-three-ways.svg)

Count the green and blue pieces. All three drawings give me five triangles and three quadrilaterals. If somebody claimed they could reconstruct the original drawing from **33333444**, I'd ask them which of these three they could rule out.

## One equation connects the pieces to the crossings

Let F be the number of pieces, S the sum of their sides and n the number of cuts. Let B count distinct cut endpoints on the open sides of the original triangle. Count a shared endpoint once and leave the original three corners out. At each distinct interior crossing let m count how many lines pass through it.

**4F − 1 − S = (2n − B) + 2 × sum of (m − 2) over interior crossings.**

The left side is available from the code alone. On the right, an endpoint that lands on an old corner or repeats an earlier endpoint contributes one. A pair crossing contributes zero. A triple contributes two and a four-way crossing contributes four.

Here's the derivation. We have F = 1 + n + sum of (m − 1). Each line adds a piece plus another piece for each distinct interior intersection it encounters with previous lines. At a meeting of m lines, all but the first get that extra split.

Now count edges. The outside contributes 3 + B segments. On the inside, each cut starts as one segment. A meeting of m cuts adds one segment to each of those m lines. Every interior segment borders two pieces, so S = 3 + B + 2 × (n + sum of m). Subtract and the equation follows.

When every endpoint is fresh and all interior crossings are between pairs, **the average number of sides is exactly 4 − 1/F**. You can get wildly different drawings and still know the mean before seeing a single piece.

The equation alone can't prove the claim about the pink hexagon. Both nine-piece drawings give 4 × 9 − 1 − 32 = 3. Three endpoint coincidences could account for all three units. One endpoint coincidence and a triple crossing would work arithmetically too. To distinguish the two, I had to check which arrangements can actually produce each polygon.

## What happens in physical reality?

### Rocks remember some of the forces that broke them

Researchers studying [natural fragmentation](https://doi.org/10.1073/pnas.2001037117) counted corners on fragments and studied how the fragments meet. They compared patterns in nature with simulations of materials breaking under different stresses. They could distinguish families of fracture patterns using information that survives the loss of many geometric details.

Real cracks can stop at an earlier crack, branch, bend or leave a gap. Our straight cuts have to go all the way through. I would use this triangle experiment to test a reconstruction method on a case where we know the answers. I'd want a separate physical model and actual measurements before inferring the stress history of a rock.

### A number of sides can predict motion

In an ideal dry foam confined to a flat, two-dimensional surface, an interior bubble with five sides loses area. A seven-sided one gains area. A six-sided one has zero instantaneous net change in area from gas exchange. Its shape can still change.

The [von Neumann law](https://doi.org/10.1103/PhysRevE.103.012610) gives the area change per unit time as K × (sides − 6), with K a positive constant for the foam. The sides here are films between bubbles and can curve.

Why six? Trace the boundary of one bubble. Three films of equal tension meet at 120 degrees, so you turn 60 degrees at each junction. Six such turns account for the full 360 degrees. With five, the curved films have to supply the remaining 60 degrees of net turning. With seven they have to bend back by 60 degrees overall. Pressure differences across those curved films drive gas transfer. Under the model's assumptions, adding up the flows leaves a dependence on the number of sides. [The geometry behind the law](https://doi.org/10.1103/PhysRevLett.69.208) also tells you when the surface itself matters.

Then somebody actually did the experiment [on a dome](https://doi.org/10.1103/PhysRevE.86.021402). The six-sided bubbles grew at a rate that depended on their size. The number 6 stayed the same. The curvature of the world those bubbles lived in changed the prediction.

### Gluing the pieces can tell you what kind of surface you built

Suppose you glue pentagons and hexagons edge to edge into a closed shell with the topology of a sphere, three faces meeting at each vertex. How many pentagons do you need?

**Exactly twelve.** You can figure that out before deciding the lengths of any edges.

Euler's formula gives V − E + F = 2 for such a shell. Three edges meet at each vertex, so 3V = 2E. Every edge belongs to two faces, so the total side count is 2E. Together these give 6F − 2E = 12. Each pentagon contributes one to that difference and every hexagon contributes zero. The [carbon molecule C60](https://faculty.csbsju.edu/frioux/c60/BondingC60.pdf) has twelve pentagons and twenty hexagons. [The topology argument](https://fanchung.ucsd.edu/amer.pdf) applies to a whole family of cages.

That’s the connection I like best between cutting and gluing. In the triangle I can count sides and discover that three lines must have met. On a closed shell I can count sides and learn something about the surface they form. In a foam, under the right conditions, I can count sides and tell you which bubble will grow.

## How I verified the triangle result

I reused the [four-cut enumeration](counting-codes.md#four-cuts) and kept the list of interior crossing multiplicities for each possible arrangement. Every genuine drawing has a boundary order, pairing and crossing order included in that search. The search can initially allow impossible orders, so its 184 combinations of code and crossing list form an upper bound.

I then checked actual coordinates for all 184 combinations. One calculation clips the polygons using exact fractions. Another intersects the lines in pairs, grouping identical interior coordinates. I also checked the boundary claim for **333333446** against every candidate having that code. The eight endpoints occupy seven distinct noncorner positions. The only pair of cuts that doesn't meet inside must be the pair that shares a boundary endpoint.

The [text results](junctions.txt) use one digit per interior meeting in descending order. For example, **322** means one triple meeting and two pair crossings. **0** means no interior crossings. The coordinates in [junction-examples.json](junction-examples.json) use the same triangle and scale convention as the [counting experiment](counting-codes.md#check-it-yourself).

Run `python3 junctions.py` with assertions enabled in this folder. The [checker](junctions.py) uses [patterns.py](patterns.py), [four_cuts.py](four_cuts.py), [fifth_cut.py](fifth_cut.py) and the coordinates above. The program verifies both sets agree and prints the classifications.

↩ [Triangle chart](side-counts.md) · [Straight-cut atlas](README.md) · [A Triangle, 130 Ways](../a-triangle-130-ways.md)
