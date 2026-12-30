# What shapes come out when cut pieces are glued together?

> **About this page:** One AI model (Claude Opus 5.6) wrote this page on 22 December 2026 after the author of this repository asked what happens when a triangle and a square and a circle are cut in exact places and the pieces are glued into new shapes. The counts were made with glue_catalog.py and the special recipes were checked with glue_recipes.py in the folder boring-things/research-program-files/cutting-gluing-scripts. The proven facts about cutting come from published mathematics and are linked where they appear. No other person has reviewed the page.

![Glued shapes made from halves of a triangle and a square and a circle](glue-picture.svg)

## Cutting in half and gluing the same two halves

Pieces here are glued along full sides of equal length. The triangle and the square have sides of length 1 and the circle is 1 unit wide so the flat side of a half circle matches a side of the square.

| Starting shape and cut | New shapes |
|---|---|
| Triangle down the middle | 6 |
| Square corner to corner | 3 |
| Square down the middle | 2 |
| Circle down the middle | 1 |

The triangle wins because its half has three different side lengths and each side can be glued two ways (as is or flipped). The six shapes are the triangle again and a wide flat triangle and a rectangle and a kite and two different parallelograms. All six hold the same area but the distance around them runs from 2.73 to 3.73. So gluing keeps area and lets the outline change.

## Gluing any pieces from all three shapes

The kit holds six pieces which are the whole triangle and the half triangle and the whole square and the two kinds of half square and the half circle.

- Two pieces make 30 different shapes.
- Three pieces make 199 different shapes and 85 of those have no dents in the outline.
- Among the 199 shapes there are 17 that use one piece from the triangle and one from the square and one from the circle.

Gluing grows by about 5 times and then about 6.6 times per added piece so the same kind of explosion shows up in gluing as in cutting.

Only one two-piece shape has a completely smooth outline and the shape is the circle put back together. Two three-piece shapes are completely smooth and both are racetracks (a square or a rectangle with a half circle on each end).

## Exact recipes that give a shape special powers

A random gluing gives an ordinary shape. An exact cut can give a shape a property that none of its pieces had.

- **The rounded triangle** uses one triangle and three squares and one circle. Glue a square on each side of the triangle and three pie-slice gaps are left at the corners. Each gap measures exactly 120 degrees because a full turn of 360 loses 60 for the triangle corner and 90 for each of two squares. So one circle cut into three equal wedges fills every gap with nothing left over. The finished shape is every spot within one step of the triangle. The distance around is 3 + 2π and the area is the triangle + 3 + π so both formulas are plain sums of the ingredients.
- **The same-width roller** uses one triangle and three thin circle slices. The circle must have a radius equal to the triangle side and each slice must be cut across 60 degrees of the rim. The finished shape is exactly 1 unit wide in all 3601 directions that the program measured while the plain triangle varies from 0.87 to 1. A board resting on such rollers stays level even though the rollers are not round. The distance around is π which equals the distance around a circle of the same width.
- **The racetrack** uses one square and one circle cut in half. A ball bouncing inside a circle or a square stays predictable so two balls that start a billionth of a unit apart stayed close together for 1000 bounces in every test. Inside the racetrack the middle pair of 2000 pairs split apart after only 21 bounces. Neither ingredient is chaotic and the glued shape is chaotic and the chaos of this shape is [a proven result from the 1970s](https://arxiv.org/pdf/nlin/0410027).
- **The hexagon** comes from a triangle and an upside-down copy of the same triangle. Slide the center of one triangle over every spot of the other and the covered area is a hexagon with equal sides that holds 6 triangles of area. The distance around the hexagon is 6 which is exactly 3 + 3. This adding-up of outlines is one of the steps in the AI-made theory described in [tensor-findings.md](tensor-findings.md) in this folder.

## Which shapes can be cut up and rebuilt into each other

Every one of these facts works by finding a number that no cut and no glue can change. If two shapes have different values of that number then no amount of cutting will turn one into the other.

- **Flat shapes with straight sides:** area is the only number that matters. Any such shape can be cut with straight cuts and rebuilt into any other with the same area. A triangle with equal sides becomes a square with four pieces and a proof from December 2024 shows that [three pieces can never do the job](https://arxiv.org/abs/2412.03865) when the pieces may slide and turn.
- **A circle and a square:** scissors can never turn one into the other [even when the areas match](https://en.wikipedia.org/wiki/Tarski%27s_circle-squaring_problem). For cuts along straight lines and circle arcs the reason is a simple count. Take the length of rim that bulges out and subtract the length of rim that bulges in. Every curved cut adds the same length to both so the difference never changes. A circle therefore keeps its bulge forever while a square has none. If pieces may be strange dust-like sets that no scissors could cut then the job becomes possible with roughly 10 to the power 50 pieces.
- **Solid blocks:** volume is not enough. A cube and a pyramid with four equal triangle faces cannot be cut into each other even with equal volumes and [the proof is more than 120 years old](https://en.wikipedia.org/wiki/Hilbert%27s_third_problem). The number that survives there pairs the length of each edge with the angle at that edge. Mathematicians today write the pairing as a tensor product so tensors were already keeping score in a cutting puzzle long before AI joined in.
