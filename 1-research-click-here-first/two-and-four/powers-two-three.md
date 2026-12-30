# Powers of 2 against powers of 3 in pi and e and music

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The question is the author's question and the answers are the chatbot's answers shortened. The numbers are measurements from the program powers_checks.py in the folder boring-things/research-program-files/two-and-four-scripts and the printed results sit beside the program. The mathematics is standard and the page claims no new result. The history (the 2002 proof and the old tunings) is stated from memory. The part on other pairs of numbers and the three parts after it answer later questions from the same day. The chance estimate for the 12 fifth near miss treats each stack of fifths as a separate random landing which is only a rough model and the sea level gravity at each latitude uses a standard formula typed in from memory. The companion pages [connections.md](connections.md) and [pi-connections.md](pi-connections.md) in this folder cover 2 and 4 and 16 with e and with pi. No other person has reviewed the page yet.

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

## Do 3 to the power 12 and 2 to the power 19 ever come that close again?

Twelve pure fifths overshoot seven octaves by 23.46 cents (a cent is one hundredth of a piano half step) and stacks of fifths keep landing near stacks of octaves forever without ever landing exactly. The program checked every stack from 1 to 200000 fifths and these stacks each set a new record for closeness:

- 12 fifths against 7 octaves land 23.46 cents sharp (3 to the power 12 over 2 to the power 19 = 1.01364).
- 41 fifths against 24 octaves land 19.84 cents flat so 41 fifths fall a little short where 12 fifths overshoot.
- 53 fifths against 31 octaves land 3.615 cents sharp which is about 6.5 times closer than 12 fifths.
- 306 fifths against 179 octaves land 1.770 cents flat.
- 665 fifths against 389 octaves land 0.0756 cents sharp which is about 310 times closer than 12 fifths.
- 15601 fifths miss by 0.0315 cents and later records at 31867 and 79335 and 111202 fifths shrink the miss until 190537 fifths miss by only 0.00011 cents.

The near miss at 12 is mild luck and not a one-time event. Among the first 10000 stacks 390 land within 23.46 cents of a whole number of octaves (3.90%) which matches the 3.91% expected if the landing spots were spread evenly around the octave. Treating each stack as a separate roll the first 12 stacks would have roughly a 38% chance of at least one landing that close so the 12 fifth near miss is about as surprising as rolling a 1 or a 2 on a six-sided die. The truly unusual near miss is 665 fifths: the chain of whole numbers that builds the power of 2 that makes 3 (1.58496) reads 1 1 1 2 2 3 1 5 2 23 2 2 1 1 55 and the big 23 right after 665 means no closer stack shows up until 15601 fifths which is about 23 × 665.

A keyboard with 12 equal steps per octave makes each fifth 1.955 cents narrow because the 23.46 cent overshoot gets spread across 12 fifths. With 41 equal steps each fifth would be 0.484 cents wide and with 53 equal steps each fifth would be only 0.068 cents narrow.

## Is the 41 in the tuning list the same 41 as in n × n + n + 41?

The two 41s look like a coincidence because each one grows from a different source.

- The 41 in the tuning list grows from the chain of whole numbers that builds 1.58496: 41 = 3 × 12 + 5 because the 3 in the chain says to stack three loops of 12 fifths plus one loop of 5 fifths.
- The 41 in n × n + n + 41 grows from 163 = 4 × 41 − 1 and 163 is the largest of the nine special numbers on the page [heegner-questions.md](../prime-richness/heegner-questions.md) where every number splits into primes one way. The same rule gives n × n + n + 17 with 16 primes in a row from 67 = 4 × 17 − 1 and n × n + n + 11 with 10 in a row from 43 and n × n + n + 5 with 4 in a row from 19 while n × n + n + 13 gives only 1 prime because 51 = 4 × 13 − 1 is not special.
- The tuning records 1 2 5 12 41 53 306 665 and the prime-run numbers 2 3 5 11 17 41 share 2 and 5 and 41. Both lists hold many small numbers so a few shared small numbers are expected and 12 and 53 and 306 and 665 never show up as prime-run numbers while 3 and 11 and 17 never show up as tuning records.
- The square root of 163 is 12.767 which sits closer to 13 than to 12. The square root lands near 12.8 because 163 = 4 × 41 − 1 puts the square root of 163 just under 2 × the square root of 41 = 12.806.
- 163 = 12 squared + 19 and 19/12 is the fraction behind the 12 note piano which looks striking. The match looks like a coincidence because every number sits some amount above a square and the other big special numbers give nothing from the tuning list: 67 = 8 squared + 3 and 43 = 6 squared + 7 and neither 3/8 nor 7/6 shows up among the best fractions 3/2 and 8/5 and 19/12 and 65/41 and 84/53.

## Is the Egyptian pi as close to pi as gravity is to pi squared?

The two gaps nearly match. The Egyptian value 256/81 sits 0.602% above pi and pi squared sits 0.642% above the standard gravity of 9.80665 meters per second squared. Gravity at sea level grows from 9.780 at the equator to 9.832 at the poles so the gap between pi squared and gravity shrinks toward the poles and the two gaps match exactly at a sea level gravity of 9.81058 which happens near latitude 49.9 degrees. The gravity gap has a known source because pi squared falls out of the formula for a pendulum that ticks once per second and the meter was first proposed as the length of such a pendulum (the page [gravity-pi-reflection.md](../mobius-strip-picture-of-physics/gravity-pi-reflection.md) covers that story). The Egyptian gap is a ratio of powers of 2 and 3 with no pendulum inside so the near match of the two gaps looks like a coincidence.
