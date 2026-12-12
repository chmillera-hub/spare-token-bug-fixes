# Towers of powers near the ceiling and averaged estimates for logarithms and circles and balls

> **About this page:** One AI model (Claude) wrote this page on 12 December 2026 after the author of this repository asked about towers of powers where the base and the height follow the same counting number and what happens when a little extra is added to the base and about ways to estimate the natural logarithm and about inner and outer shapes around a circle and a ball. The numbers were made with the programs tower_and_shape_checks.py and ball_polyhedra.py in the folder boring-things/research-program-files/data-experiments-scripts with the printed results beside the programs. No other person has reviewed the page.

## The short answer

- **Towers that settle:** a tower of n copies of the base n ÷ (n − 1) peaks at 4 when n is 2 and then slides down toward 1 (1.551 at height 4 and 1.126 at height 10 and 1.001002 at height 1000) because the base shrinks toward 1 faster than the extra height builds the tower up.
- **Towers that explode:** adding 0.444668 to the same base puts every base just above the ceiling 1.444668 (which is e^(1/e)) so every tower from height 6 upward explodes. The tower stalls near e first and passes 50 at a level close to 3.2 times the square root of the height (level 101 for height 1000 and level 322 for height 10000 and level 1022 for height 100000).
- **The crawl at the ceiling:** a tower built from exactly 1.444668 creeps toward e and the gap shrinks like 2e divided by the height (the gap times the height reads 5.21 and 5.41 and 5.43 and 5.44 at heights 100 and 1000 and 10000 and 100000 while 2e is 5.437).
- **An averaged logarithm:** taking the 10000th root of x and the 10000th root of 1/x and multiplying their difference by 5000 gives the natural logarithm of 2 correct to nine decimal places while the one-sided version misses in the fifth decimal place.
- **Lopsided misses for circles and balls:** an inner polygon misses the area of a circle by almost exactly twice the miss of the outer polygon once the polygons have many sides. Flat-faced shapes around a ball show a similar lopsided pattern with a ratio that settles near 1.8 instead of 2.

## Towers where the base and the height follow the same number

Each tower below stacks n copies of its base and is evaluated from the top down.

- **Base n ÷ (n − 1):** 4 at height 2 and 2.106 at height 3 and 1.551 at height 4 and 1.351 at height 5 and 1.258 at height 6 and 1.126 at height 10 and 1.0556 at height 20 and 1.0102 at height 100 and 1.001002 at height 1000 and 1.00010002 at height 10000. Writing the base as 1 plus a small amount s puts the big towers very close to 1 + s + s².
- **Base n ÷ (n − 1) + 0.444668:** 8.89 at height 2 and 11.29 at height 3 and 17.35 at height 4 and 35.92 at height 5. Height 6 reaches 152.7 and height 7 reaches about 7140 and height 8 reaches about 761 billion and height 9 reaches a number with 233 digits. Height 10 reaches a number with about 366 million digits.
- **Two controlled versions that stay under the ceiling:** the base 1.444668 − 1 ÷ (n − 1) gives 1.572 at height 10 and 2.262 at height 100 and 2.702 at height 100000. The base 1 + 0.444668 × (n − 1) ÷ n gives 1.881 at height 10 and 2.401 at height 100 and 2.707 at height 100000. Both climb toward e without ever exploding because both bases stay under the ceiling.

An endless tower of a single base settles only when the base sits between 0.066 (which is e^(−e)) and 1.444668. A base just above the ceiling lingers near e in a slow bottleneck before slipping through. The stall length in these tests grew like the square root of the height because the extra amount above the ceiling was 1 ÷ (n − 1).

## Two recipes for the natural logarithm

- **One-sided recipe:** take the 10000th root of x and subtract 1 and multiply by 10000. For x = 2 the recipe gives 0.6931712 against the true 0.6931472 and for x = 10 the recipe gives 2.3028502 against the true 2.3025851. The recipe always lands a little high because the growth curve bends upward so the miss is close to (the true logarithm)² ÷ 20000.
- **Averaged recipe:** take the 10000th root of x and the 10000th root of 1/x and subtract the second from the first and multiply by 5000. The root above 1 runs long and the root below 1 runs short by nearly the same amount so averaging the two gaps cancels the bend. For x = 2 the recipe gives 0.693147181 against the true 0.693147181 and for x = 10 the recipe gives 2.302585113 against the true 2.302585093.

## Inner and outer shapes around a circle

The circle has radius 1 so its true area is π. The ratio below divides the inner polygon's miss by the outer polygon's miss.

- **Triangle:** ratio 0.90 so the plain average (miss 0.106) beats counting the outer shape twice (miss 0.756).
- **Square:** ratio 1.33.
- **Hexagon:** ratio 1.69.
- **Octagon:** ratio 1.82.
- **96 sides:** ratio 1.9987 so one inner plus two outer divided by 3 misses by only 0.0000005 while the plain average misses by 0.00056.
- **1000 sides:** ratio 1.99999 so the lopsided average misses by 0.00000000004.

The two-to-one ratio arrives because the inner polygon follows the sine curve while the outer polygon follows the tangent curve and the two curves bend by different amounts. Shapes with few sides are too chunky for that pattern to settle so a plain average works better for a triangle.

## Inner and outer shapes around a ball

The ball has radius 1 so its true volume is 4.18879. The inner shape joins evenly spread points with flat triangles and the outer shape uses flat faces that touch the ball at the same points.

- **12 points:** inner 2.536 and outer 5.550 with a miss ratio of 1.21
- **42 points:** inner 3.659 and outer 4.515 with a miss ratio of 1.62
- **162 points:** inner 4.047 and outer 4.269 with a miss ratio of 1.76
- **642 points:** inner 4.153 and outer 4.209 with a miss ratio of 1.80
- **2562 points:** inner 4.1797 and outer 4.1938 with a miss ratio of 1.81

The ratio creeps toward about 1.8 instead of 2 because the inner faces are triangles while the touching outer faces form six-sided patches that hug the ball differently. At 2562 points counting the outer shape twice cut the miss to 0.0003 while the plain average still missed by 0.002.

## What the tests leave open

The stall length of about 3.2 times the square root of the height was measured and not derived on this page. The ball ratio near 1.8 belongs to this one way of spreading points and placing touching faces so other point patterns could settle on other ratios.
