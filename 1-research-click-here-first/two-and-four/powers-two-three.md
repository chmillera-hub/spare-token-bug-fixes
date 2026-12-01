# Powers of 2 against powers of 3 in pi and e and music

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The question is the author's question and the answers are the chatbot's answers shortened. The numbers are measurements from the program powers_checks.py in the folder boring-things/research-program-files/two-and-four-scripts and the printed results sit beside the program. The mathematics is standard and the page claims no new result. The history (the 2002 proof and the old tunings) is stated from memory. The last part (other pairs of numbers) answers a later question from the same day. The companion pages [connections.md](connections.md) and [pi-connections.md](pi-connections.md) in this folder cover 2 and 4 and 16 with e and with pi. No other person has reviewed the page yet.

## How do powers of 2 and powers of 3 relate to 256/81 and e and pi and 2 and 4 and 16?

256/81 is a power of 2 over a power of 3 (2 to the power 8 over 3 to the power 4) and powers of 2 measured against powers of 3 tie together the Egyptian value of pi and the e squeeze and the Collatz loops and musical scales and the start of a famous pi formula.

## The Egyptian value is built from the only neighboring powers

- 256/81 = 2 to the power 8 over 3 to the power 4 = (4/3) to the power 4 = (16/9) squared so 256 is at once 2 to the power 8 and 4 to the power 4 and 16 squared while 81 is 3 to the power 4 and 9 squared.
- The Egyptian rule matched a square with sides of 8 = 2 cubed to a circle 9 = 3 squared units wide so the Egyptian value of pi is 4 × (8/9) squared.
- 8 and 9 are the only two perfect powers above 1 (squares and cubes and higher powers of whole numbers) that sit right next to each other. A proof of that fact was finished in 2002 and the program found no other neighboring pair up to one trillion.

## The e squeeze uses only 2 and 3 at the start

- The pairs that squeeze e for n = 2 and n = 3 are 9/4 and 27/8 and then 64/27 and 256/81 which use only 2 and 3 because n and n + 1 there are 2 and 3 or 3 and 4 = 2 × 2. The pair for n = 1 is 2 and 4 which uses only 2 and from n = 4 onward the prime 5 enters through 5/4.
- 3 sits just to the right of e on the hill made by the x-th root of x and the swap partner of 3 is 2.4781 because 2.4781 to the power 3 = 3 to the power 2.4781 = 15.2171. So the shared values line up in order: e to the power e = 15.1543 and then 3 at 15.2171 and then pi at 15.2862 and then 2 and 4 at 16.

## Music builds the same fractions from fourths and fifths

- A perfect fifth is the ratio 3/2 and a perfect fourth is 4/3 and a fifth stacked on a fourth makes an octave because 3/2 × 4/3 = 2.
- Stacking four fourths gives (4/3) to the power 4 = 256/81 which is the Egyptian value of pi.
- Stacking four fifths gives (3/2) to the power 4 = 81/16 = 5.0625 which is also the step for n = 2 of (1 + 1/n) to the power (n + 2) on the page connections.md.
- 256/81 × 81/16 = 16 because four fourths plus four fifths make four octaves and four octaves multiply the frequency of a note by 2 to the power 4 = 16.

## Powers of 2 chasing powers of 3 in the Collatz rule and in piano tuning

- A power of 2 never equals a power of 3 apart from 1 because powers of 2 are even and powers of 3 are odd which is the one-way splitting of whole numbers into primes.
- 2 to the power 8 over 3 to the power 5 = 256/243 = 1.0535 is the first record close pair on the page about Collatz loops (a loop needs a power of 2 just above a power of 3) and the same fraction is the small half step in the old tuning built from pure fifths.
- Twelve pure fifths overshoot seven octaves by 3 to the power 12 over 2 to the power 19 = 1.01364 so a piano tuned with pure fifths cannot close the circle of notes and tuners spread that 1.36% across the 12 notes.
- Both problems use the best fractions for the power of 2 that makes 3 (1.58496): 3/2 and then 8/5 and then 19/12 and then 65/41 and then 84/53 and then 485/306. The 12 notes of the piano octave grow out of 19/12 and the Collatz records 2 to the power 65 over 3 to the power 41 and 2 to the power 485 over 3 to the power 306 grow out of 65/41 and 485/306.

## pi squared over 6 opens with a fourth and a whole tone

The sum 1 + 1/4 + 1/9 + 1/16 + … = pi squared over 6 also equals a product with one factor for each prime: (4/3) × (9/8) × (25/24) × (49/48) × … The prime 2 gives 4/3 which is a perfect fourth and the prime 3 gives 9/8 which is a whole tone and together 4/3 × 9/8 = 3/2 which is a perfect fifth. The running product goes 1.33333 and then 1.5 and then 1.5625 and every prime below 200000 brings the product to 1.644933 against pi squared over 6 = 1.644934.

## Why do 2 and 3 keep showing up?

2 and 3 are the two smallest primes so every fraction built from them alone sits on a grid where the powers never meet and the interesting spots are the near misses: 8 next to 9 and 256 next to 243 and 2 to the power 19 next to 3 to the power 12. Those near misses decide the Egyptian pi and the musical commas and the Collatz near loops.

## Do the powers of other pairs of numbers ever meet?

The powers of any two different primes never meet so 2 and 7 never meet and neither do 2 and 5 or 3 and 5 because a power of 2 holds only 2s and a power of 7 holds only 7s and the one-way splitting into primes never lets the two lists match. The general rule: the powers of two whole numbers meet exactly when both numbers are powers of one shared smaller number.

- Some numbers built from more than one prime never meet either: 6 and 12 never meet because a power of 6 holds as many 2s as 3s while a power of 12 holds twice as many 2s as 3s.
- Among the numbers from 2 to 30 the program found these meetings: 2 meets 4 and 8 and 16 and 3 meets 9 and 27 and 4 and 8 meet at 64 and 5 meets 25 and 8 and 16 meet at 4096 and 9 and 27 meet at 729. Every one of these pairs is built from one shared smaller number and the program confirmed the rule for every pair up to 30.
- Every pair that never meets has its own endless ladder of near misses grown from the best fractions for the power that turns one number into the other. For 2 and 5: 2 to the power 7 = 128 against 5 to the power 3 = 125 (1.024 which is also why 2 to the power 10 = 1024 sits close to 1000 and why three pure musical major thirds of 5/4 fall short of an octave by exactly 128/125) and then 2 to the power 65 against 5 to the power 28 (0.99035) and 2 to the power 137 against 5 to the power 59 (1.00434). For 2 and 7: 2 to the power 14 = 16384 against 7 to the power 5 = 16807 (0.97483) and then 2 to the power 73 against 7 to the power 26 (1.00610) and 2 to the power 306 against 7 to the power 109 (0.99883). For 3 and 5: 27 against 25 (1.08) and then 3 to the power 63 against 5 to the power 43 (1.00677). For 3 and 7: 3 to the power 62 against 7 to the power 35 (1.00713) and 3 to the power 271 against 7 to the power 153 (0.99968).
- In plain gaps 8 and 9 sit 1 apart (the only neighboring powers) and 25 and 27 sit 2 apart and 125 and 128 sit 3 apart.
- A curve on a donut that winds a power of 2 times one way and a power of 7 times the other also closes as one single strand because the two counts share no factor while a curve winding 4 times one way and 8 times the other splits into 4 separate loops because 4 and 8 share the factor 4. So any two primes give the same endless family of one-strand knots as 2 and 3.
