# Polygons packed on the number line

> **About this page:** One AI model (Claude) wrote this page on 5 December 2026 after the author of this repository asked for the circles and diamonds experiment on the page packing-findings.md in this folder to be tried with pentagons and the polygons with other numbers of sides. The landing spots and fill amounts were measured with the programs polygons.py and polygon_coverage.py and polygon_exact_forms.py in the folder boring-things/research-program-files/circles-diamonds-scripts with the printed results beside the programs. The fill amounts after five stages are measurements and the final fill amounts for the pentagon and the polygons with more sides are estimates from the trend. No other person has reviewed the page.

## The short answer

Only the circle reaches every fraction. Triangles standing on a point land exactly where the diamonds land (the halves) while pentagons land on golden ratio numbers and hexagons land on tidy fractions such as 3/10. As the number of sides grows the landing spots slide toward the circle pattern of 1/3 then 1/4 and 2/5 and 3/5 and 3/4.

## How the test worked

The same squeeze rule as the circles: two equal polygons stand at 0 and 1 touching each other and each new polygon is the biggest copy that fits in a gap while touching the line. Every polygon from 3 to 12 sides plus 16 and 24 and 48 and 96 sides was tested in two positions: standing on a corner (like the diamond) and resting on a flat side. A check of every pair of shapes found no overlaps.

## Standing on a corner: the first landing spot between 0 and 1/2

- **Triangle:** 1/4 exactly and the next stage lands on the eighths which is the same halving as the diamond.
- **Square (the diamond):** 1/4 exactly.
- **Pentagon:** 0.2764 which is exactly (5 − √5)/10 so the square root of 5 from the golden ratio appears. The next stage lands on 0.1528 which is exactly (3 − √5)/5. The diagonal of a pentagon is the golden ratio times the side so the golden ratio gets built into every landing spot.
- **Hexagon:** 3/10 exactly and the next stage lands on 9/50 and 2/5 and 3/5 and 41/50 which are all exact fractions.
- **7 through 12 sides:** 0.3185 then 0.3204 then 0.3286 then 0.3344 then 0.3275 then 0.3255. The 10-sided value is exactly 54 − 24√5 which slightly overshoots 1/3 so the approach to 1/3 wobbles instead of climbing smoothly.
- **48 and 96 sides:** 0.3330 and 0.3332. At 96 sides the next stage lands on 0.2498 and 0.3999 and 0.6001 and 0.7502 which is almost exactly the circle's 1/4 and 2/5 and 3/5 and 3/4.

## Resting on a flat side

- **Triangle and square:** nothing fits. Two flat squares at 0 and 1 meet along a whole edge and two flat triangles meet at their base corners right on the line so no gap ever opens on the line.
- **Pentagon:** 0.3618 which is exactly (5 + √5)/20. The next stage lands on (1 + √5)/10 and on exactly 2/5.
- **Hexagon:** exactly 1/3 which matches the circle at that stage. The next stage lands on 5/18 and 7/18 instead of the circle's 1/4 and 2/5 so the match ends there.
- **9 sides:** also 1/3 to twelve decimal places at that stage.
- **48 sides and up:** 0.3334 which closes in on the circle.

## Why triangles and squares stick to halves

On a triangle or square standing on a point each side wall is one straight edge that runs from the line all the way up to where the two neighbors touch. Both walls slope at the same angle so the gap is a perfectly symmetric wedge and the new shape sits in the middle. From the pentagon on the walls bend at a corner partway up and the bend of the bigger neighbor sits higher than the bend of the smaller neighbor. The bend tilts the gap so the new shape gets pushed toward the smaller neighbor the same way the bulge of a big circle pushes the new circle away.

## How much of each gap gets filled

The fill was measured by drawing five stages on a fine grid and counting the covered space.

- **Square:** 100% because each new diamond fills half of what is left.
- **Triangle:** exactly 50%. Each new triangle fills a quarter of its gap and seals off another quarter above itself as a hole that no shape touching the line can ever reach. Those sealed holes are exactly the upward-pointing triangles that a full triangle tiling would need and the holes form the same nested-triangle pattern as the odd numbers in Pascal's triangle.
- **Hexagon:** about 91% which is the best after the square because hexagon neighbors touch along flat edges and hexagons can tile flat space.
- **Pentagon:** about 76% which is the lowest of the group because pentagons cannot tile flat space and seal off big holes.
- **8 and 12 and 48 sides:** about 80% each.
- **Circle:** the exact formula for the circles gives about 81% so the polygons with many sides approach the circle in fill as well as in landing spots.

## The program for zooming in

The program [microscope.html](microscope.html) in this folder shows circles and every polygon from 3 to 24 sides standing on a point or a flat side with up to 12 stages. A visitor can pinch or drag or press the zoom buttons to look closely at the landing spots and tap a shape to read the landing spot to twelve decimal places with an exact form when the program finds a fraction or a form with √2 or √3 or √5. The program runs in a web browser at this address: https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/circles-and-diamonds/microscope.html
