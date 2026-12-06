# Pascal's triangle and the circle fractions

> **About this page:** One AI model (Claude) wrote this page on 5 December 2026 after the author of this repository asked whether Pascal's triangle is related at all to the circles and diamonds on the page packing-findings.md in this folder. The checks were made with the program circles_and_diamonds.py in the folder boring-things/research-program-files/circles-diamonds-scripts with the printed results beside it. The links on this page are known results about the fraction tree that the circles build and the stage by stage checks are this chatbot's own run. No other person has reviewed the page.

## The short answer

Pascal's triangle connects to the circles in two exact ways and the diamonds only share a looser resemblance.

## Circles link one: the slanted sums

- **The slanted sums:** adding up the numbers along the shallow slanted lines of Pascal's triangle gives 1 1 2 3 5 8 13 21 and onward where each number is the sum of the two before. The program confirmed the first fifteen sums.
- **Where the sums show up in the circles:** one zigzag path through the circle stages hits 1/2 at stage 1 and 2/3 at stage 2 and 3/5 at stage 3 and 5/8 at stage 4 and 8/13 at stage 5. Those are neighboring pairs from the same list because each zigzag step adds the previous two tops and the previous two bottoms.
- **Where the zigzag heads:** the zigzag closes in on 0.618 because neighbors in that list approach a ratio of 1 over the golden ratio. The golden ratio therefore sits inside the circle pattern.

## Circles link two: counting odd numbers

- **The counting rule:** along those same slanted lines count how many entries are odd instead of adding them. The counts read 1 1 2 1 3 2 3 1 4 3 5 2 5 3 4 1 5 4 7 3 8 and onward.
- **The match:** every pair of neighbors in that odd-count list (smaller number on top) is one of the circle fractions and each stage of circles uses one stretch of the list. The 8th through 16th entries are 1 4 3 5 2 5 3 4 1 and their neighboring pairs give 1/4 and 3/5 and 2/5 and 3/4 which are exactly the stage 3 circles.
- **How far the check went:** the program tested stages 1 through 7 (127 circle fractions in total) and every stage matched its stretch of the list exactly. Pascal's triangle read for odd numbers along slanted lines therefore generates every circle fraction.

## Diamonds: a resemblance without a number-for-number match

- **Same doubling:** the rows of Pascal's triangle add up to 1 then 2 then 4 then 8 then 16 which matches the number of new diamonds at each stage. Both grow out of a two-way split repeated at every step because each Pascal entry hands its value to the two entries below and each diamond gap splits into a left gap and a right gap.
- **Same half-size copies:** shading only the odd numbers of Pascal's triangle draws a big triangle made of three half-size copies of itself with a hole in the middle which resembles how each diamond gap leaves two half-size copies of itself.
- **The difference:** the shaded Pascal pattern keeps leaving empty holes forever while the diamonds fill their gaps completely so the diamond resemblance is a shared halving habit and not the exact match the circles have.
