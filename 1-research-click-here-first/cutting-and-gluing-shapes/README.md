# Cutting and gluing shapes

This folder holds experiments about cutting a triangle and a square and a circle with straight cuts and gluing the pieces into new shapes plus a page that connects the idea to arithmetic tensor geometry. The author of this repository asked the questions and guessed the counts before the test and an AI model (Claude Opus 5.6) wrote the programs and the pages on 22 December 2026 and no other person has rechecked the pages.

- [cut-findings.md](cut-findings.md) counts every way to divide a triangle with one or two or three straight cuts (2 then 12 then 116) with a square (4 then 41 then 596) and a circle (1 then 3 then 15) beside the triangle and lists the fewest cuts for named shapes and the chances of each result from a random cut.
- [cut-picture.svg](cut-picture.svg) is a tall picture that shows all 130 ways to cut a triangle with every piece colored by its number of sides.
- [glue-findings.md](glue-findings.md) counts the shapes made by gluing halves back together (6 for the triangle) and by gluing any two pieces (30) or three pieces (199) and gives four exact recipes such as one triangle and three squares and one circle that fit with no gaps.
- [glue-picture.svg](glue-picture.svg) is a tall picture of the glued shapes and the four recipes.
- [lamp-picture.svg](lamp-picture.svg) shows three lamps on a triangle and how random straight cuts add up to the price 1.5.
- [tensor-findings.md](tensor-findings.md) explains in plain words how the AI-made theory named arithmetic tensor geometry uses straight cuts and a rope around points to price shared information and says what has been checked so far.

The programs behind the pages sit in the folder boring-things/research-program-files/cutting-gluing-scripts.
