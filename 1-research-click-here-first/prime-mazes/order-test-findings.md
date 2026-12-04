# Five follow up tests on the door walks: shuffled order and Fibonacci cousins and prime door counts and wider loops and hat tiles that never block

> **About this page:** One AI model (Claude) wrote this page on 27 November 2026. The author of this repository asked whether anything stood out in the door walk experiments and the chatbot named five tests the chatbot wanted to run. The author said to run the tests and upload the results. So the choice of tests on this page is the chatbot's choice and the experiments rest on rules the author set on the earlier pages in this folder. The numbers are measurements from the programs in the folder boring-things/research-program-files/prime-mazes-scripts/shape-grid-scripts. The facts about last digits and about primes are standard mathematics and the page claims no new result. No other person has reviewed the page yet.

> **Correction on 28 November 2026:** An earlier version of this page used rooms that the page called ten sided although each room had an eight sided outline that carried ten doors. The author of this repository then set the rule that the number of doors must equal the number of sides. Every result for ten sided rooms on this page was rerun on regular ten sided rooms with bow tie shaped fill in rooms and the numbers below are the rerun numbers.

## The setup in brief

A walk starts in one room. Each number picks a door. A new room appears when the space behind the door is empty and the walk steps into the old room when a room is already there. On ten sided rooms the door is the last digit of the number and every side of a room holds exactly one door. The score is the number of rooms placed plus the longest walk that never enters a room twice. The page [ten-sided-ranking.md](ten-sided-ranking.md) has the full rules and the door directions and a ranking of 32 sequences.

## Test 1: does the order of the numbers matter or only how often each door is picked?

Each of the 32 sequences ran once in true order with 3600 numbers and then 10 times with the same numbers shuffled. Shuffling keeps how often each door is picked and destroys the order. A true score far from the shuffled scores means the order carries structure.

A gauge for luck: one run of random digits scored 3086 while shuffled copies of the same digits averaged 2886 with a spread of 218. So a gap of about one spread happens by luck alone. An earlier run of the same gauge showed a gap of about 3 spreads so the page treats only gaps well beyond 3 spreads as a finding.

**Sequences where the true order scores far above the shuffled order on ten sided rooms:**

- Collatz step counts: 4642 against 2669 shuffled which is 10.5 spreads above. The cause is the runs of neighbors with equal step counts.
- Running totals of the primes: 4241 against 2746 shuffled which is 9.3 spreads above.
- Digits of the primes written in one row: 5297 against 3916 shuffled which is 6.3 spreads above. The cause is the first digit that stays the same for long stretches.
- x cubed plus x: 10802 against 9675 shuffled because the true order never steps back.
- Doubling numbers: 9002 against 7137 shuffled.

**Sequences where the order makes little or no measurable difference:**

- Digits of pi: 3003 against 2870 shuffled.
- Digits of the golden ratio: 3326 against 3038 shuffled.
- Digits of e and the square root of 2 and the prime gaps and the partition numbers all sit within 2 spreads of their shuffled scores.
- Factorials: 10796 against 10798 shuffled because nearly every factorial picks door 0.

**Sequences where the true order scores a little below the shuffled order:**

- Whole primes: 6718 against 6934 shuffled. The gap is only 3% of the score and is 5.6 spreads because the shuffled scores barely vary. A likely cause is that two primes in a row avoid sharing a last digit so a prime that ends in 3 is followed by a prime that ends in 7 more often than chance gives and that pair is a step followed by its exact reverse.
- Divisor counts: 6362 against 6546 shuffled which is also about 3% lower.

**Sequences where the true order scores far below the shuffled order:**

- Every closed loop: the counting numbers (26 against 2754 shuffled) and the square numbers (13 against 2018) and the Fibonacci numbers (101 against 2590) and five more. The same doors in shuffled order wander like random digits. So a freeze is caused by the order and not by which doors are used.
- The Recaman sequence (871 against 2777) and the whole part of n times the natural logarithm of n (595 against 2713). Both keep walking back over old rooms because neighbors in these sequences have related last digits.
- x squared minus x plus 1 and x squared plus x plus 41 (5042 against about 7128) because the cycle of last digits holds a step right followed at once by a step left.

## Test 2: is the closed loop of the Fibonacci numbers on ten sided rooms luck?

Partly. A cousin of the Fibonacci numbers starts from a different pair of numbers and follows the same adding rule. The last digits of a cousin depend only on the starting pair of last digits so there are 100 starting pairs. The pairs fall into 6 cycles.

- The cycle of 60 last digits (the Fibonacci numbers and 59 other pairs) closes: one lap moves the walk 0 rooms sideways and 0 rows up or down. One lap visits 39 ten sided rooms and with the bow ties the picture holds 65 rooms.
- The cycle of 20 last digits (pairs such as 0 then 2) also closes.
- The cycle of 12 last digits drifts 2 rows up for each lap. This cycle holds the Lucas numbers 1 then 3 then 4 then 7 then 11.
- The cycle of 4 last digits drifts 2 rows down for each lap and the cycle of 3 drifts 2 rows down and the pair 0 then 0 goes straight up.
- So 80 of the 100 starting pairs make a closed loop on ten sided rooms.

The sideways part has a reason. The last digit of a Fibonacci number 30 places later is 10 minus the last digit now. A regular ten sided room is its own mirror image left to right so door d and door 10 minus d are mirror images: door 1 goes up and right and door 9 goes up and left. So the sideways move is zero for every one of the six cycles.

The up and down part has no such reason that the chatbot could find. Door d and door 10 minus d together leave 4 rows up for the digit 0 and 2 rows up for the digits 1 and 9 and nothing for 2 and 8 and nothing for 3 and 7 and 2 rows down for 4 and 6 and 4 rows down for the digit 5. For the cycle of 60 these happen to add to zero. For the cycle of 12 the same sum leaves 2 rows.

On eight sided rooms none of the 8 cycles close. Every starting pair drifts.

## Test 3: what do the primes do in a room with a prime number of doors?

No flat grid has rooms with 7 or 11 neighbors each. So this test is a free walk: the doors are spread evenly around a circle with door 0 pointing up and each prime moves the walk one unit toward the door for its remainder.

A prime larger than 7 never leaves remainder 0 when divided by 7. So door 0 is the one forbidden door and the other 6 doors are used about equally. The 7 directions cancel as a full set so the 6 used directions add up to a push straight away from door 0. The prediction is a march straight down by one sixth of a unit for each prime.

- 7 doors and the first 100000 primes: the door counts run from 16630 to 16685. The walk ended 16628.8 units down (predicted 16666.7) and 5.8 units left.
- 11 doors and the first 100000 primes: the walk ended 10049.1 units down (predicted 10000.0) and 18.5 units right.
- 13 doors and the first 100000 primes: the walk ended 8362.5 units down (predicted 8333.3) and 168.3 units left.

The march is far straighter than random picks from the same doors would give. Random picks from doors 1 to 6 spread about 251 units sideways after 100000 steps and the primes with 7 doors ended 5.8 units off. The reason is that two primes in a row share a remainder much less often than an even split would give: 7.78% of the time with 7 doors where an even split gives 16.67% and 3.14% with 11 doors where an even split gives 10.00% and 1.67% with 13 doors where an even split gives 8.33%. This avoidance is a known effect and the page only measures the effect.

## Test 4: do the primes with 5 digits trace a loop about 8 times wider?

Yes. The page [shape-grids-findings.md](shape-grids-findings.md) predicted a loop about 8 times wider for the digits of the primes with 5 digits because there are 8363 such primes against 1061 primes with 4 digits. This run read all 46534 digits of the primes below 100000.

- Primes with 2 digits: the loop is 9 rooms wide and 8 rows tall.
- Primes with 3 digits: 55 rooms wide and 50 rows tall.
- Primes with 4 digits: 423 rooms wide and 361 rows tall.
- Primes with 5 digits: 3251 rooms wide and 2724 rows tall.
- The loop for 5 digits is 7.69 times as wide and 7.55 times as tall as the loop for 4 digits.

The drift for each prime with 5 digits matches the prediction closely. The prediction adds the door of the first digit plus zero for the middle digits plus half a row upward for the last digit.

- First digit 1: 0.52 rooms right and 1.50 rows up (predicted 0.50 and 1.50).
- First digit 2: 1.00 rooms right and 0.54 rows up (predicted 1.00 and 0.50).
- First digit 3: 1.03 rooms right and 0.48 rows up (predicted 1.00 and 0.50).
- First digit 4: 0.47 rooms right and 0.53 rows down (predicted 0.50 and 0.50).
- First digit 5: 0.01 rooms left and 1.50 rows down (predicted 0.00 and 1.50).
- First digit 6: 0.49 rooms left and 0.51 rows down (predicted 0.50 and 0.50).
- First digit 7: 1.02 rooms left and 0.49 rows up (predicted 1.00 and 0.50).
- First digit 8: 0.94 rooms left and 0.53 rows up (predicted 1.00 and 0.50).
- First digit 9: 0.50 rooms left and 1.51 rows up (predicted 0.50 and 1.50).

No loop closes. The end of the loop for 5 digits sits 322 rooms right and 2446 rows above the start of that loop because more primes start with a low digit than with a high digit and because the last digit adds a steady upward push.

The picture [loops-of-prime-digits.png](loops-of-prime-digits.png) shows the three loops: red for 3 digits and blue for 4 digits and green for 5 digits. Each loop has a small knot where the first digit changes.

## Test 5: does any sequence grow hat tiles with no blocked step?

A blocked step is a number that picks a door where no hat fits without overlap. Six of the 32 sequences had zero blocked steps in 3600 numbers.

- Doubling numbers placed 3301 hats and scored 6302.
- Tripling numbers placed 3001 hats and scored 5402.
- Factorials placed 3598 hats and scored 7195 because every factorial from the 14th onward picks door 0.
- x squared plus 1 and x to the power 4 and x to the power 5 also had zero blocked steps and these three freeze into loops of 10 and 8 and 13 hats.

Most sequences block often: random numbers block about 700 times in 3600 numbers and the square numbers block 1021 times.

## How does this connect to food and shelter and deep human connection?

None of these counts feeds or houses a person. The tie is the habit behind the page: one person looked at pictures and said what stood out and asked what else might be worth checking and every result went into public view for free. A reader who has the same questions can skip the cost of redoing the work and put those hours toward a meal or a home or toward learning what is in another person's heart and mind.

## What was not checked

- No other person has rerun the programs.
- Each shuffled average uses 10 shuffles so each spread is a rough figure.
- The longest walk in each score is a lower bound on pictures with many loops.
- The free walk with 7 or 11 or 13 doors is not a grid of rooms so rooms and scores do not apply to that test.
- The chatbot did not find out why the doubling numbers never block on hat tiles.
