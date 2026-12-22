# Unique codes for cut shapes

> **About this page:** One AI model (Claude Opus 5.6) wrote this page on 22 December 2026 after the author of this repository asked for a simpler count of the ways to cut a shape in which every result gets a code and repeated codes are skipped. The author invented the code. The programs unique_codes.py and four_cuts.py and place_codes.py sit in the folder boring-things/research-program-files/cutting-gluing-scripts. No other person has reviewed the page.

## The code

Each digit stands for one piece and the digit says how many sides the piece has. The code 334 means two pieces with 3 sides and one piece with 4 sides. The code 3333 means four pieces with 3 sides each. The digits always run from small to large so the same set of pieces never gets two codes. A curved edge of the circle counts as one side so half a circle is a piece with 2 sides.

## The counts

| Shape | 1 cut | 2 cuts | 3 cuts | 4 cuts |
|---|---|---|---|---|
| Triangle | 2 | 8 | 36 | 144 |
| Square | 4 | 17 | 66 | 263 |
| Circle | 1 | 3 | 14 | 66 |

The codes grow about 4 times bigger with each new cut on every shape. The full count of different layouts on the page [cut-findings.md](cut-findings.md) in this folder grows about 10 times bigger from two cuts to three cuts on the triangle because many layouts share one code. For example the 116 layouts of three cuts on a triangle fold into only 36 codes.

Cuts are straight and run all the way through the shape. Cuts may cross and may start at a corner and may meet on the edge and several cuts may pass through one point.

## The triangle

![One example of each of the 190 unique triangle codes for one to four cuts](triangle-codes.svg)

## The square

![One example of each of the 350 unique square codes for one to four cuts](square-codes.svg)

## The circle

![One example of each of the 84 unique circle codes for one to four cuts](circle-codes.svg)

## What the codes show

- **Triangle pieces reach 7 sides with four cuts.** Each cut can add at most one side to the biggest piece so a triangle tops out at 4 sides with one cut and 5 with two and 6 with three and 7 with four. A square reaches 8 sides with four cuts for the same reason.
- **The largest number of pieces is 11 with four cuts.** Four cuts can cross each other at most 6 times and the number of pieces is 1 + cuts + crossings.
- **Some codes cannot exist.** The code 3355 never appears for three cuts on a triangle because its sides add up to 16. Three cuts that leave 4 pieces can have at most 3 + 4 + 4 + 4 = 15 sides in total.
- **A code hides some information.** Two layouts can place the pieces in different spots and still share a code so a code works like a list of ingredients and not like a map.

## How the counts were checked

The counts for one to three cuts were made with three separate methods for the triangle and the square and all three agreed. The four cut counts were made in two steps. The first step listed every order in which the ends and the crossings of the cuts can sit and read a code from each list. The second step had to draw each listed code with real straight lines before the code counted. All 144 triangle codes and all 263 square codes and all 66 circle codes were drawn. A quick by-hand count of the circle with three cuts also gave 14.

The full list of codes in plain text sits in [code-list.txt](code-list.txt).
