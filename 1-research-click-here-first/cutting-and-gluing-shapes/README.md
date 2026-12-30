# Cutting and gluing shapes

This folder holds experiments about cutting a triangle and a square and a circle with straight cuts and gluing the pieces into new shapes plus a page that connects the idea to arithmetic tensor geometry. The author of this repository asked the questions and guessed the counts before the test and an AI model (Claude Opus 5.6) wrote the programs and the pages on 22 December 2026 and no other person has rechecked the pages.

- [circle-codes.svg](circle-codes.svg) and [square-codes.svg](square-codes.svg) and [triangle-codes.svg](triangle-codes.svg) are tall pictures that show one example of every unique code for one to four cuts.
- [code-list.txt](code-list.txt) lists every unique code as plain text.
- [cut-findings.md](cut-findings.md) counts every way to divide a triangle with one or two or three straight cuts (2 then 12 then 116) with a square (4 then 41 then 596) and a circle (1 then 3 then 15) beside the triangle and lists the fewest cuts for named shapes and the chances of each result from a random cut.
- [cut-picture.svg](cut-picture.svg) is a tall picture that shows all 130 ways to cut a triangle with every piece colored by its number of sides.
- [glue-findings.md](glue-findings.md) counts the shapes made by gluing halves back together (6 for the triangle) and by gluing any two pieces (30) or three pieces (199) and gives four exact recipes such as one triangle and three squares and one circle that fit with no gaps.
- [glue-picture.svg](glue-picture.svg) is a tall picture of the glued shapes and the four recipes.
- [lamp-picture.svg](lamp-picture.svg) shows three lamps on a triangle and how random straight cuts add up to the price 1.5.
- [real-uses.md](real-uses.md) explains where the cutting rule shows up in physical reality (random cuts pull the average piece toward 4 sides on a flat sheet and 6 faces in a solid block and broken rocks average out the same way) and says which parts are only a neat fact.
- [tensor-findings.md](tensor-findings.md) explains in plain words how the AI-made theory named arithmetic tensor geometry uses straight cuts and a rope around points to price shared information and says what has been checked so far.
- [unique-codes.md](unique-codes.md) gives each result a code such as 334 (two pieces with 3 sides and one with 4) and counts only the unique codes which gives 2 then 8 then 36 then 144 for a triangle with one to four cuts.

The programs behind the pages sit in the folder boring-things/research-program-files/cutting-gluing-scripts.
