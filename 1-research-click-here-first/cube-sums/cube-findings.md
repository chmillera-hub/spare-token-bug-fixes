# Questions about adding cubes together and the leftover pieces

> **About this page:** One AI model (Claude) wrote this page on 30 November 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers. Every number comes from the programs cube_checks.py and cube_boxes.c in the folder boring-things/research-program-files/cube-sums-scripts and the printed results sit beside the programs. The facts that the first cubes add up to a square and that two whole cubes never add up to a whole cube are standard mathematics. The searches for the boxes closest to a cube are measurements made for this page and the chatbot did not check whether someone published the same lists before. No other person has reviewed the page yet.

Every cube on this page is built from small unit cubes called pieces. A cube with side 3 holds 3 × 3 × 3 = 27 pieces.

## What happens when the cubes with sides 1 and 2 and 3 and onward are added together?

The pieces always make a flat square one piece thick and never a bigger cube after the first step. The total of the first n cubes equals (1 + 2 + … + n) × (1 + 2 + … + n).

- 1 + 8 = 9 which is a 3 by 3 square.
- 1 + 8 + 27 = 36 which is a 6 by 6 square.
- 1 + 8 + 27 + 64 = 100 which is a 10 by 10 square.

The reason is that a cube with side 4 can be sliced into 4 flat slabs of 4 by 4 pieces. Those slabs fit around two sides of the square built from the smaller cubes like an L shaped border. So each new cube adds one border and the result stays a square.

Here is the nearest cube for the first totals. A plus sign means pieces left over after building the cube below the total and a minus sign means pieces missing from the cube above the total.

- Cubes 1 to 2 hold 9 pieces: the cube with side 2 leaves 1 piece over.
- Cubes 1 to 3 hold 36 pieces: the cube with side 3 leaves 9 pieces over.
- Cubes 1 to 4 hold 100 pieces: the cube with side 5 is 25 pieces short.
- Cubes 1 to 5 hold 225 pieces: the cube with side 6 leaves 9 pieces over.
- Cubes 1 to 10 hold 3025 pieces: the cube with side 14 leaves 281 pieces over.
- Cubes 1 to 19 hold 36100 pieces: the cube with side 33 leaves 163 pieces over.
- Cubes 1 to 20 hold 44100 pieces: the cube with side 35 leaves 1225 pieces over.

The 9 leftover pieces for cubes 1 to 5 are exactly the first two cubes 1 + 8 because the cubes with sides 3 and 4 and 5 fit together into a cube with side 6 (27 + 64 + 125 = 216).

A square number is a cube only when the side of the square is itself a cube. So the total from 1 would need 1 + 2 + … + n to be a cube and a proven result says that happens only when n is 1. The program agreed for every n up to 100000.

## Do some runs of cubes add up to an exact cube?

Yes when the run starts partway up. These runs start below side 60 and end below side 200.

- Sides 3 to 5 make a cube with side 6.
- Sides 11 to 14 make a cube with side 20.
- Sides 3 to 22 make a cube with side 40.
- Sides 6 to 30 make a cube with side 60.
- Sides 15 to 34 make a cube with side 70.
- Sides 6 to 69 make a cube with side 180.
- Sides 11 to 109 make a cube with side 330.
- Sides 34 to 158 make a cube with side 540.

## Can two cubes add up to a cube with no leftover pieces?

No. Two whole cubes never add up to a whole cube and the same holds for every power above 2. The case of cubes was proven centuries ago and the full theorem for every power was finished in 1994. The program checked every pair of cubes with sides up to 600 and found no pair that adds up to a cube.

Flat squares behave differently. A 3 by 3 square and a 4 by 4 square hold 9 + 16 = 25 tiles which rebuild into a 5 by 5 square. That fact is why a triangle with sides 3 and 4 and 5 has a square corner.

The outline of the proof for cubes goes like this. Suppose some pair of cubes did fit perfectly. The proof shows how to use that fit to build a smaller pair that also fits and then a smaller pair again forever. Whole numbers cannot shrink forever because they would reach 1 and stop so the first perfect fit could never have existed.

## Can three cubes add up to a cube?

Yes. These are the first few with sides below 30.

- Sides 3 and 4 and 5 make a cube with side 6 (27 + 64 + 125 = 216).
- Sides 1 and 6 and 8 make a cube with side 9 (1 + 216 + 512 = 729).
- Sides 6 and 8 and 10 make a cube with side 12.
- Sides 3 and 10 and 18 make a cube with side 19.
- Sides 4 and 17 and 22 make a cube with side 25.
- Sides 7 and 14 and 17 make a cube with side 20.
- Sides 11 and 15 and 27 make a cube with side 29.

## How close can two cubes get to a cube?

As close as one single piece and that happens infinitely often. Two recipes give a new example for every whole number t.

**One piece left over.** A cube with side 9 × t⁴ plus a cube with side 9 × t³ + 1 holds exactly one piece more than a cube with side 9 × t⁴ + 3 × t.

- t = 1 gives sides 9 and 10 against side 12 (1729 = 1728 + 1).
- t = 2 gives sides 144 and 73 against side 150.
- t = 3 gives sides 729 and 244 against side 738.
- t = 5 gives sides 5625 and 1126 against side 5640.

**One piece short.** A cube with side 9 × t³ − 1 plus a cube with side 9 × t⁴ − 3 × t holds exactly one piece less than a cube with side 9 × t⁴.

- t = 1 gives sides 8 and 6 against side 9 (728 = 729 − 1).
- t = 2 gives sides 71 and 138 against side 144.
- t = 3 gives sides 242 and 720 against side 729.

Multiplied out each recipe leaves a formula in t with powers up to t¹². Such a formula can equal zero at no more than 12 values of t unless the formula is zero everywhere. The program checked both recipes at every t from 1 to 2000 and found exact agreement each time so both recipes hold for every whole number t.

The program also listed every pair with sides from 2 to 2999 that misses a cube by exactly one piece. There are 21 such pairs. The recipes give some of them and others stand alone such as sides 64 and 94 against side 103 (one over) and sides 135 and 138 against side 172 (one short) and sides 334 and 438 against side 495 (one over) and sides 1938 and 2820 against side 3097 (one short).

The near miss with sides 6 and 8 and the three cube fit with sides 1 and 6 and 8 are the same fact because the missing piece is a cube with side 1. The number 1729 is also 1 + 1728 so 1729 is the smallest number that splits into two cubes in two different ways.

## Which leftover sizes show up and which never show up?

The program checked every pair with sides from 2 to 999 and compared the total with the nearest cube bigger than both cubes in the pair so a small cube resting beside a big cube does not count.

- Exactly 1 missing: 8 pairs and the first is sides 6 and 8 against side 9.
- Exactly 1 left over: 6 pairs and the first is sides 9 and 10 against side 12.
- Exactly 2 missing: 5 pairs and the first is sides 5 and 6 against side 7 (341 = 343 − 2).
- Exactly 3 left over: 1 pair which is sides 4 and 4 against side 5 (128 = 125 + 3).
- Exactly 6 missing: 3 pairs and the first is sides 43 and 58 against side 65.
- Exactly 7 left over: 2 pairs and the first is sides 32 and 104 against side 105.
- Exactly 9 missing: 1 pair which is sides 52 and 216 against side 217.

Some gaps can never happen. Every whole cube divided by 9 leaves a remainder of 0 or 1 or 8. So two cubes minus a third cube leave a remainder between minus 3 and plus 3 after dividing by 9. That rules out a gap of 4 or 5 or 13 or 14 or 22 or 23 and so on forever whether the pieces are missing or left over. The search found none of those gaps.

Other gaps did not show up in the search without being ruled out such as exactly 2 left over and exactly 3 missing and exactly 6 left over. Those gaps might appear with bigger cubes.

Doubling every side multiplies every volume by 8 so the gap gets multiplied by 8 too. Sides 6 and 8 miss side 9 by 1 piece so sides 12 and 16 miss side 18 by exactly 8 pieces.

## What if the pieces may form a box with rectangular sides?

Then a box with no leftover always exists because the total of two cubes always splits as (a + b) × (a × a − a × b + b × b) where a and b are the two sides. So the pieces always fit into a slab one piece thick.

- Sides 2 and 3 hold 35 pieces which is a slab 5 by 7.
- Sides 3 and 4 hold 91 pieces which is a slab 7 by 13.

Since a + b always divides the total the total of two cubes is never a prime number except 1 + 1 = 2. Two squares behave differently because 1 + 4 = 5 is prime.

A box with every side at least 2 needs the total to break into at least three prime factors counting repeats. Sides 9 and 10 hold 1729 pieces which is a box 7 by 13 by 19. Sides 2 and 3 hold 35 = 5 × 7 pieces which has only two prime factors so the flat slab is the best box possible. Among all 19900 pairs with sides up to 199 the program found 1320 pairs (about 6.6 percent) whose total has only two prime factors.

## Which pairs make the box closest to a cube?

The score of a box is the longest side divided by the shortest side so a perfect cube would score exactly 1. For each pair the program picks the box with the lowest score and on a tie the box with less outside surface. Here are the 435 pairs with different sides from 1 to 30.

**Top 15:**

1. Sides 9 and 27 make 27 by 27 by 28 with score 1.037.
2. Sides 18 and 24 make 26 by 27 by 28 with score 1.077.
3. Sides 14 and 16 make 18 by 19 by 20 with score 1.111.
4. Sides 4 and 8 make 8 by 8 by 9 with score 1.125.
5. Sides 8 and 16 make 16 by 16 by 18 with score 1.125.
6. Sides 12 and 24 make 24 by 24 by 27 with score 1.125.
7. Sides 16 and 20 make 21 by 24 by 24 with score 1.143.
8. Sides 12 and 18 make 18 by 20 by 21 with score 1.167.
9. Sides 8 and 28 make 26 by 27 by 32 with score 1.231.
10. Sides 11 and 13 make 14 by 14 by 18 with score 1.286.
11. Sides 22 and 26 make 28 by 28 by 36 with score 1.286.
12. Sides 19 and 29 make 28 by 31 by 36 with score 1.286.
13. Sides 18 and 27 make 27 by 27 by 35 with score 1.296.
14. Sides 6 and 18 make 16 by 18 by 21 with score 1.312.
15. Sides 6 and 30 make 27 by 28 by 36 with score 1.333.

**Bottom 10:**

426. Sides 9 and 28 make 1 by 37 by 613 with score 613.
427. Sides 19 and 28 make 1 by 47 by 613 with score 613.
428. Sides 14 and 29 make 1 by 43 by 631 with score 631.
429. Sides 18 and 29 make 1 by 47 by 643 with score 643.
430. Sides 8 and 29 make 1 by 37 by 673 with score 673.
431. Sides 11 and 30 make 1 by 41 by 691 with score 691.
432. Sides 3 and 28 make 1 by 31 by 709 with score 709.
433. Sides 25 and 28 make 1 by 53 by 709 with score 709.
434. Sides 7 and 30 make 1 by 37 by 739 with score 739.
435. Sides 2 and 29 make 1 by 31 by 787 with score 787.

No pair ever falls to a single row 1 by 1 by N because a + b always divides the total. The bottom pairs all have a total equal to a + b times one big prime such as 31 × 787 for sides 2 and 29 so the pieces have no way to regroup into three similar sides. The top pairs have totals packed with small prime factors such as 19656 = 2 × 2 × 2 × 3 × 3 × 3 × 7 × 13 for sides 18 and 24 which regroups into 26 by 27 by 28.

## Does a deeper search with bigger cubes find boxes even closer to a cube?

Yes and the scores keep creeping toward 1 without ever reaching 1. The program cube_boxes.c checked all 12497500 pairs with different sides up to 5000.

**Closest boxes overall:**

- Sides 3738 and 4578 make 5291 by 5292 by 5292 with score 1.000189.
- Sides 289 and 4913 make 4913 by 4913 by 4914 with score 1.000204.
- Sides 256 and 4096 make 4096 by 4096 by 4097 with score 1.000244.
- Sides 2394 and 3654 make 3968 by 3969 by 3969 with score 1.000252.
- Sides 1988 and 3304 make 3528 by 3528 by 3529 with score 1.000283.
- Sides 2375 and 2755 make 3249 by 3249 by 3250 with score 1.000308.

**A family that gets as close as anyone wants:**

When the small cube has side t × t and the big cube has side t × t × t the small cube holds exactly enough pieces to cover one face of the big cube in a single layer. So the two cubes make a box one layer taller than a cube: 4 and 8 make 8 by 8 by 9 and 25 and 125 make 125 by 125 by 126 and 289 and 4913 make 4913 by 4913 by 4914. The score of that box is 1 + 1 divided by t × t × t so bigger t always gets closer to 1. A score of exactly 1 would be a true cube which the theorem rules out.

**Pairs whose sides share no common factor:**

Many of the closest boxes come from scaled copies of smaller pairs (doubling both sides doubles every side of the box and keeps the score). The pairs whose two sides share no common factor are the ones that are new each time.

- Sides 3397 and 3923 make 4634 by 4635 by 4636 with score 1.000432 which is three sides in a row.
- Sides 1391 and 1681 make 1952 by 1952 by 1953 with score 1.000512 which is a cube with one extra layer.
- Sides 649 and 1847 make 1872 by 1874 by 1874 with score 1.001068.
- Sides 1099 and 3125 make 3168 by 3169 by 3172 with score 1.001263.
- Sides 361 and 2285 make 2286 by 2289 by 2289 with score 1.001312.

**Boxes whose sides differ by at most 1 or 2:**

A box whose longest and shortest sides differ by 1 is as close to a cube as a box can be without being a cube. Up to side 5000 the program found 35 pairs that make such a box. Sixteen of them come from the family above and only one pair has sides with no common factor: 1391 and 1681 make 1952 by 1952 by 1953. A box whose sides differ by exactly 2 came from 53 more pairs and apart from the tiny pair 1 and 2 (1 by 3 by 3) the pairs with no common factor are sides 11 and 37 (36 by 38 by 38) and 61 and 179 (180 by 182 by 182) and 103 and 347 (349 by 350 by 351) and 166 and 197 (229 by 231 by 231) and 649 and 1847 (1872 by 1874 by 1874) and 3397 and 3923 (4634 by 4635 by 4636).

**How the scores spread out:**

Of the 12497500 pairs up to side 5000:

- 2874 pairs score 1.01 or less.
- 7832 pairs score above 1.01 and up to 1.02.
- 53341 pairs score above 1.02 and up to 1.05.
- 146756 pairs score above 1.05 and up to 1.1.
- 498526 pairs score above 1.1 and up to 1.25.
- 705103 pairs score above 1.25 and up to 1.5.
- 1257052 pairs score above 1.5 and up to 2.
- 9826016 pairs score above 2 which is about 78.6 percent of all pairs.

So a box close to a cube is rare and depends on the total splitting into many small prime factors.
