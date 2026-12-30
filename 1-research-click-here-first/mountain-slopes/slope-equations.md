# Equations for the shape of a mountain side

> **About this page:** One AI model (Claude) wrote this page on 6 and 7 December 2026 after the author of this repository asked whether mountain slopes are exponential up to the top or even steeper or some other slope and then asked what equation estimates the shape (the author guessed something like −x² + n). The joined equation for the top and the middle was checked against a step-by-step numerical sum with the program in the folder boring-things/research-program-files/mountain-slopes-scripts with the printed results beside the program. The landslide angle and the Fuji summit angle are taken from the sources linked at the bottom. No other person has reviewed the page.

## The short answer

Most mountain sides are not exponential all the way up. A typical mountain side has a rounded top shaped like −x² + n and a straight middle near the steepest angle that broken rock holds (about 30 to 35 degrees) and a flared base where rivers flatten out. Volcano cones sit closest to the exponential picture because a volcano cone steepens the whole way up from the base and only straightens near the summit.

## The rounded top is −x² + n

The height of a soil-covered hilltop is close to h = H − (E ÷ 2D) × x² where H is the summit height and x is the distance walked from the summit and E is how fast the ground wears down and D is how fast soil creeps on gentle ground.

- **Why x shows up:** The soil creeping past a spot has to carry all the soil worn off the ground between the summit and that spot so the amount of moving soil grows in step with x.
- **Why the slope grows in step with x:** Creeping soil moves faster on steeper ground so the slope at distance x has to be (E ÷ D) × x to carry that growing load.
- **Why x² and the ½:** Adding up a slope that grows in step with distance works like finding the area of a triangle which is half of base times height so the total drop is half of (E ÷ D) × x × x.

## The straight middle is a line

The middle of a steep mountain side is close to a straight line h = n − 0.6 × x because broken rock and loose ground hold an angle near 31 degrees and a 31-degree slope drops about 0.6 meters for every meter walked sideways. In fast-rising ranges a slope steeper than about 30 degrees sheds rock through landslides much faster than a gentler slope so a rising range sheds more rock instead of growing steeper sides.

## One equation for the top and the middle

A pure −x² curve keeps getting steeper forever so the full shape needs a curve that starts as −x² and then bends into the straight line. Geologists fit real hillsides with a creep rule where creep speed = D × slope ÷ (1 − (slope ÷ S)²) and S is the steepest slope loose ground can hold. The creep speed in that rule shoots toward infinity as the slope nears S so the slope can never pass S.

- **The slope:** Solving the rule gives the slope at distance x as (S² ÷ 2ax) × (√(1 + (2ax ÷ S)²) − 1) where a = E ÷ D.
- **The height:** Adding up that slope gives h = H − (S² ÷ 2a) × (√(1 + u²) − 1 − ln((1 + √(1 + u²)) ÷ 2)) where u = 2ax ÷ S.
- **Near the summit:** The slope is almost exactly a × x so the top matches −x² + n.
- **Far from the summit:** The slope settles at S so the sides match the straight line.
- **The check:** With S = 0.6 and a = 0.5 the formula and a step-by-step numerical sum both give a drop of 0.200573024284 at x = 1 and 1.579620077115 at x = 4. The plain parabola gives 0.25 and 4 at the same spots so the bend toward a straight line is already large by x = 4.

## The flared base is roughly a logarithm

River channels near the base roughly follow slope = c ÷ √A where A is the land area draining into the channel and c is a number set by the rock and the rain. The draining area grows roughly like the square of the distance along the river so the slope shrinks roughly like c ÷ distance. Adding up a slope of c ÷ distance gives a logarithm so the base roughly follows h = n − c × ln(distance) which flattens more and more slowly the farther the river runs.

## Volcano cones sit closest to an exponential

A simple curve that matches the concave shape of a volcano cone such as Fuji is h = H × e^(−k × r) where r is the distance from the summit and k sets how fast the height drops so the height falls by the same fraction for every equal step outward. The curve is steepest right at the summit where the slope equals H × k and gets gentler forever moving outward. Read walking inward from the base the same curve is exponential growth. Loose ash and rock cannot hold an angle much past about 30 degrees so the steepening stops near the summit. Fuji shows that ceiling because the summit angle measures about 117 to 124 degrees which leaves each side near the top at roughly 28 to 31 degrees above flat ground.

## Glaciers carve slopes steeper than the ceiling

Glaciers scoop bowl-shaped hollows into the sides of a peak. When bowls eat into one peak from three or four sides the leftover rock is a sharp pyramid like the Matterhorn with faces close to cliffs. Solid unbroken rock can stand much steeper than loose debris because the rock holds together as one piece while debris slides grain by grain.

## Sources

- [Landslides linked to plate tectonics create the steepest mountain terrain (University of Washington)](https://www.washington.edu/news/2012/05/30/landslides-linked-to-plate-tectonics-create-the-steepest-mountain-terrain/)
- [Threshold hillslope angles near 30 to 40 degrees (NSF public access paper)](https://par.nsf.gov/servlets/purl/10356786)
- [Concave-upward profiles of composite volcanoes (Encyclopedia of Volcanoes chapter)](https://booksite.elsevier.com/9780126431407/netscape4/Contents/Chapt43_04.htm)
- [Summit angle of Mt. Fuji (Japan Geoscience Union 2003)](https://www2.jpgu.org/meeting/2003/pdf/j035/j035-p005_e.pdf)
