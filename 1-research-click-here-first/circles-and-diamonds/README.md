# Circles and diamonds

This folder holds questions and answers about packing circles and diamonds (squares standing on one corner) and other polygons along the number line between 0 and 1 plus a program for zooming in on where each shape lands. The author of this repository asked the questions and an AI model (Claude) wrote the programs and the pages on 5 December 2026 and no other person has rechecked the pages.

- [microscope.html](microscope.html) is a program for a web browser that draws the circles or any polygon from 3 to 24 sides on a point or a flat side and lets a visitor pinch or press buttons to zoom in on the number line and tap a shape to read where the shape lands with its exact form.
- [packing-findings.md](packing-findings.md) shows that circles squeezed into the gaps reach every fraction in lowest terms while diamonds only reach fractions made by halving (so 1/3 never gets a diamond) and lists the fractions of the first five stages for both shapes.
- [pascal-links.md](pascal-links.md) shows two exact links between Pascal's triangle and the circle fractions (the slanted sums 1 1 2 3 5 8 along a zigzag path toward 0.618 and the count of odd entries on slanted lines that generates every circle fraction) and a looser resemblance for the diamonds.
- [picture.svg](picture.svg) is a drawing of the circles above the diamonds with the landing spots labeled.
- [polygon-findings.md](polygon-findings.md) tries the same squeeze with triangles and pentagons and hexagons and polygons with up to 96 sides (triangles land on halves like diamonds while pentagons land on golden ratio numbers such as (5 − √5)/10 and hexagons on fractions such as 3/10) and measures how much of each gap the shapes fill (squares 100% and triangles exactly 50% and hexagons about 91%).
- [stage-numbers.md](stage-numbers.md) adds and multiplies the fractions of each stage (tops that add to powers of 3 for circles and powers of 4 for diamonds and a typical factor that settles on 1/e for diamonds and 0.45275 for circles) and shows how multiplying the rows of Pascal's triangle leads to e.

The programs behind the pages sit in the folder boring-things/research-program-files/circles-diamonds-scripts.

The zooming program runs in a web browser at this address: https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/circles-and-diamonds/microscope.html
