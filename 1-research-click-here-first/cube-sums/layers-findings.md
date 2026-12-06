# Layers built around one cube

> **About this page:** One AI model (Claude) wrote this page on 5 December 2026 after the author of this repository asked for the number pattern when one cube gets surrounded by a layer of cubes and then another layer and so on (the author remembered 8 for the first layer and something like 18 for the next). The counts were made with the program layers_around_a_cube.py in the folder boring-things/research-program-files/cube-sums-scripts which counts every spot directly and compares the counts with a formula. No other person has reviewed the page.

## The short answer

The count depends on how each new piece has to touch the old ones. The 8 is the flat ring around one square and the 18 is the second layer when the build is solid and pieces only touch face to face.

## Flat layers that touch sides and corners

- **Layers:** 8 then 16 then 24 then 32 then 40 then 48 because ring number k holds 8 × k squares. Each side of a ring is 2 squares longer than the side of the ring inside it.
- **Running totals:** 1 then 9 then 25 then 49 then 81 which are the odd numbers squared because the shape stays a square 1 then 3 then 5 then 7 then 9 wide.

## Flat layers that touch sides only

- **Layers:** 4 then 8 then 12 then 16 then 20 then 24 because ring number k holds 4 × k squares and the shape grows into a diamond.
- **Running totals:** 1 then 5 then 13 then 25 then 41 then 61.

## Solid layers that touch faces and edges and corners

- **Layers:** 26 then 98 then 218 then 386 then 602 then 866 because shell number k holds 24 × k² + 2 cubes.
- **Running totals:** 1 then 27 then 125 then 343 then 729 which are the odd numbers cubed because the shape stays a cube 1 then 3 then 5 then 7 then 9 wide.

## Solid layers that touch faces only

- **Layers:** 6 then 18 then 38 then 66 then 102 then 146 because layer number k holds 4 × k² + 2 cubes. The 18 the author remembered is the second layer of this rule.
- **The shape:** the build grows into a solid diamond shaped like two square pyramids joined at their bases because new cubes only spread straight out from faces and never fill the corners directly.
- **Running totals:** 1 then 7 then 25 then 63 then 129 then 231 so the third total matches the 25 of the flat square rule.

## A pattern across the four rules

Both solid rules end in + 2 (24 × k² + 2 and 4 × k² + 2) while both flat rules have no leftover term (8 × k and 4 × k). Allowing corner contact multiplies the flat layers by 2 and the solid layers by about 6 for large k.
