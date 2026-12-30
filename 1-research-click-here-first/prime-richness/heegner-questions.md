# Questions about number systems where every number splits into primes one way

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The page continues the twenty-one earlier question pages in this folder (the last one is [collatz-loop-questions.md](collatz-loop-questions.md)). The numbers are measurements from the program heegner_checks.py in the folder boring-things/research-program-files/prime-richness-scripts/heegner-scripts and the printed results sit beside the program. The mathematics is standard and the page claims no new result. The proof that the list stops at 163 and the proof that one-way splitting forces the prime runs are standard results stated from memory. The parts on the square root of 163 and on 744 and 1728 answer later questions from the same day and the facts about the special function and its two simpler building blocks are standard results stated from memory and checked by the program. The parts on the leftover i and the closest near misses and 196884 and 10 × √5 answer still later questions and the facts about ball packing and the Monster symmetry group and the systems with two ways of splitting are stated from memory. The parts on spirals and on the arrow length 0.577 answer still later questions. No other person has reviewed the page yet.

## Where do the Heegner numbers come from?

There are exactly nine Heegner numbers: 1 and 2 and 3 and 7 and 11 and 19 and 43 and 67 and 163. Each one marks a number system where every number breaks into primes in just one way.

With ordinary whole numbers every number splits into primes in exactly one way so 60 is always 2 × 2 × 3 × 5. Mathematicians build bigger number systems by adding a new number such as the square root of −d and then ask whether splitting into primes still has only one answer.

- Adding the square root of −5 breaks the rule because 6 = 2 × 3 and also 6 = (1 + √−5) × (1 − √−5) and none of those four pieces can be broken further.
- Adding the square root of −163 keeps the rule because every number in that system still splits in exactly one way.

The program counted the essentially different splitting patterns for every d from 1 to 2000 with no repeated prime factor and found exactly one pattern for d = 1 and 2 and 3 and 7 and 11 and 19 and 43 and 67 and 163 and two or more patterns for every other d. As d grows the number of patterns tends to grow roughly like the square root of d so systems with one-way splitting get rarer and stop. The proof that 163 is truly the last one came in the middle of the 1900s after a long struggle.

## How do the Heegner numbers give prime-making formulas?

Each Heegner number d from 7 up gives the formula n × n + n + p with p = (d + 1) ÷ 4. Each formula makes primes for every n from 0 up to p − 2 and fails right after when the value becomes p × p:

- d = 7 gives n × n + n + 2 which is prime at n = 0 and fails at 4 = 2 × 2.
- d = 11 gives n × n + n + 3 which is prime for n = 0 to 1 and fails at 9 = 3 × 3.
- d = 19 gives n × n + n + 5 which is prime for n = 0 to 3 and fails at 25.
- d = 43 gives n × n + n + 11 which is prime for n = 0 to 9 and fails at 121.
- d = 67 gives n × n + n + 17 which is prime for n = 0 to 15 and fails at 289.
- d = 163 gives n × n + n + 41 which is prime for n = 0 to 39 and fails at 1681 = 41 × 41.

A small prime factor inside one of those values would force a second way of splitting numbers in the system with the square root of −d and one-way splitting forbids a second way. Since 163 is the largest Heegner number 41 is the largest p that gives such a perfect run so no formula of this shape beats 40 primes in a row.

## Why is e to the power (pi × √163) almost a whole number?

The program found e to the power (pi × √163) = 262537412640768743.99999999999925 which sits less than a trillionth away from the whole number 640320 × 640320 × 640320 + 744 = 262537412640768744. The smaller Heegner numbers do the same thing less sharply: for 67 the value misses a whole number by about 0.0000013 and for 43 by about 0.0002 and for 19 by about 0.22. The near misses come from the same one-way splitting property.

## Is the square root of 163 close to 12 for a reason?

The square root of 163 is 12.767 which sits closer to 13 than to 12. The square root lands near 12.8 for a simple reason: 163 = 4 × 41 − 1 so the square root of 163 sits just under the square root of 4 × 41 = 2 × the square root of 41 = 12.806. The page [powers-two-three.md](../two-and-four/powers-two-three.md) explains why the 41 in piano tuning and the 41 in n × n + n + 41 look like a coincidence.

## What is the source of 744 and 1728 and do they connect to −1/12 and the grid of trees?

The whole number 640320 × 640320 × 640320 + 744 grows out of a special function that equals −640320 × 640320 × 640320 at the point built from the square root of −163. The same special function equals 1728 = 12 × 12 × 12 at the point built from the square root of −1 which is the square grid of trees on the page [orchard-findings.md](../two-and-four/orchard-findings.md). The program traced the numbers back to their sources:

- The special function is built from two simpler functions whose first numbers are 240 and −504 and those numbers equal 2 divided by the zeta function at −3 (which is 1/120) and 2 divided by the zeta function at −5 (which is −1/252).
- 1728 = 3 × 240 + 2 × 504 so 1728 is built from the zeta values at −3 and −5.
- 744 = 3 × 240 + 24 where the 24 grows out of a piece of the function raised to the 24th power and 2 divided by the zeta value at −1 (which is −1/12) equals −24. So the −1/12 really does live inside 744 while 1728 is built from the next two values of the same zeta function.
- 640320 = 12 × 53360 and 744 = 12 × 62 but being a multiple of 12 alone is weak evidence because one whole number in every twelve is a multiple of 12. The prime factors of 640320 are 2 to the power 6 × 3 × 5 × 23 × 29.
- The two simpler functions are sums over every tree of a grid. Writing each tree's position as one number that holds both the across count and the up count (across + up × i where i is the square root of −1) the program summed 1 divided by that number to the 4th power over every tree within 400 steps of the middle and got 3.1512099. The same sum over only the visible trees times (1 + 1/2⁴ + 1/3⁴ + …) gave 3.1512106 and the exact value for the endless grid is 3.1512120. The match is the same stretching trick that gives 6/pi² as the share of visible trees because every tree is a visible tree stretched by a whole number.
- The square grid of trees has 8 symmetries (four quarter turns times a mirror flip) so the 12 in 1728 is not a count of the grid's symmetries. The 12 notes of a piano grow from stacking fifths and have no tie the chatbot knows of to the special function.

## How does the leftover i in the square root of −163 shrink the leftovers?

−163 = 163 × i² because i² = −1 so the square root of −163 is the square root of 163 × i = 12.767 × i with one leftover i (163 × i⁸ would just be +163 because i⁸ = 1). The special function uses e raised to the power (2 × pi × i × the point it is evaluated at) and at the point built from the square root of −163 the i in that formula meets the leftover i. i × i = −1 turns the spinning direction into a shrinking amount so the result is −e to the power (−pi × √163) = −0.0000000000000000038. The next piece of the special function is 196884 × 0.0000000000000000038 = 0.00000000000075 which matches the measured miss of e to the power (pi × √163) to ten digits.

## Is e to the power (pi × √163) the closest near miss of this kind?

The program measured e to the power (pi × √d) for every d from 1 to 10000 that is not a perfect square and 163 gives the closest miss:

- 163: misses a whole number by 0.00000000000075.
- 652 = 4 × 163: misses by 0.00000000016 because e to the power (pi × √652) is e to the power (pi × √163) squared and squaring the huge number stretches the miss.
- 1467 = 9 × 163: misses by 0.0000000099 because the value is e to the power (pi × √163) cubed.
- 58: misses by 0.00000018 and the nearest whole number is 396⁴ − 104. The system built on the square root of −58 has exactly two ways of splitting numbers into primes and as far as the chatbot knows a related special function still gives a whole number there.
- 2608 = 16 × 163: misses by 0.00000031 because the value is the 4th power of the 163 value.
- 67: misses by 0.0000013 because 67 is the next special number with one-way splitting.
- 4075 = 25 × 163 and 232 = 4 × 58: miss by 0.0000063 and 0.0000078 because each reuses the 163 or the 58 near miss.
- 37: misses by 0.000022 and the system built on the square root of −37 also has exactly two ways of splitting.
- 719 (0.000013) and 1169 (0.000039) sit in the range that luck alone produces among 10000 tries because random landings would put the closest chance miss near 0.00005.

The miss equals 196884 times the shrinking number e to the power (−pi × √d) only when the special function gives a whole number which needs one-way splitting and 163 is the largest number with one-way splitting so no larger d can use the cleanest form. Perfect squares were skipped because the square root of −(k × k) = k × i builds the same number system as the square root of −1 and e to the power (pi × k) is just e^pi = 23.1407 multiplied by itself k times. Among the perfect squares up to 10000 the closest miss is at 25 (0.00066) which is luck-sized. At d = 1 the shrinking number e to the power −pi = 0.043 is far too big to make the leftovers vanish so e^pi = 23.1407 lands nowhere near a whole number.

## What is the source of 196884?

The special function equals a grid function cubed divided by a piece raised to the 24th power.

- The grid function (the sum over every tree of 1 divided by (tree position)⁴ scaled so the recipe starts at 1) starts 1 + 240q + 2160q² + … where q is the shrinking number and 240 = 2 divided by the zeta value 1/120 at −3.
- Cubing gives 1 + 720q + 179280q² + … where 720 = 3 × 240 and 179280 = 3 × 2160 + 3 × 240 × 240.
- Dividing by the 24th power piece works like multiplying by 1/q × (1 + 24q + 324q² + …). The 24 ties to −1/12 because 24 = 2 × 12 and 324 counts the ways to break 2 into whole-number parts with each part painted in one of 24 colors: "2" alone gives 24 ways and "1 + 1" gives 24 × 25 ÷ 2 = 300 ways.
- Collecting the pieces gives 1/q + (720 + 24) + (179280 + 720 × 24 + 324) × q = 1/q + 744 + 196884q.
- As far as the chatbot knows 179280 + 17280 = 196560 is the number of balls that touch one ball in the densest packing of balls in 24 dimensions so 196884 = 196560 + 324. Also as far as the chatbot knows 196884 = 196883 + 1 where 196883 is the smallest number of dimensions in which the largest unusual symmetry group (nicknamed the Monster) can act and the next number in the recipe 21493760 = 21296876 + 196883 + 1. People noticed the match in 1978 and proved the link in 1992.

## Is 10 × √5 close to e^pi for a reason?

As far as the chatbot can tell no. 10 × √5 = 22.3607 and e^pi = 23.1407 so e^pi sits 3.5% higher. Among the numbers m × √n for whole numbers m up to 20 and n up to 100 (skipping perfect squares) the program found 21 expressions that land closer to e^pi (a few share the same value) such as 3 × √59 = 23.0434 and 7 × √11 = 23.2164. A much closer lookalike is e^pi − pi = 19.99909998 which sits within 0.0009 of 20 and as far as the chatbot knows has no known source.

## How does writing √−163 as √(163 × i²) relate to spirals and the zeta function?

i is a quarter turn around a circle and i² is a half turn that lands on −1 so −163 = 163 × i² and taking the square root halves the turn which gives √163 × i: a step 12.767 long pointing straight up. e raised to a number with an across part and an up part lands on a spiral because the across part sets how far from the center the point sits and the up part sets its angle while multiplying by i swaps those two jobs.

- The special function uses e raised to (2 × pi × i × the point) and the point for 163 is 1/2 + 6.38 × i. The across part 1/2 turns into a spin of half a turn (the minus sign) and the up part meets the extra i so i × i = −1 turns the spin into a shrink. The point ends up at 180 degrees and 0.0000000000000000038 from the center. Larger special numbers sit closer to the center: 0.0000011 for 19 and 0.0000000011 for 43 and 0.0000000000068 for 67.
- Each piece 1 ÷ n^s of the zeta function is an arrow whose length is 1 ÷ n to the across part of s and whose angle spins by the up part × the natural log of n. On the line where the across part is 1/2 the arrows shrink like 1 ÷ √n. At the first zero (up part 14.1347) the arrow for 2 has length 0.7071 and lands at 158.6 degrees after spinning 561.4 degrees and the arrow for 3 has length 0.5774 and lands at 190.3 degrees. As far as the chatbot knows the walk that flips every second arrow settles back at its start at every zero on the 1/2 line.
- In the zeta function the 1/2 shrinks and the up part spins while in the special function the extra i flips the roles. As far as the chatbot knows the two halves have different sources: the zeta 1/2 is the center of the mirror between s and 1 − s and the 1/2 at the 163 point is there because the whole numbers of the √−163 system include halves such as (1 + √−163) ÷ 2.

## Is the arrow length 0.577 the constant 0.5772?

The arrow length is 1 ÷ √3 = 0.577350 while the constant left over when the natural log of n is subtracted from 1 + 1/2 + … + 1/n is 0.577216 (the program got 0.6264 at n = 10 and 0.5822 at 100 and 0.5777 at 1000 and 0.5772162 at one million). The two differ by 0.00013 and as far as the chatbot knows no formula ties them so the match looks like a coincidence because the fraction 71/123 = 0.577236 lands six times closer. The constant does belong to the zeta function as the leftover next to its blow-up at 1 and it sits inside the 2.585 in the lamp brightness: 2.585 = pi × (2 × the constant + 2 × ln 2 + 3 × ln pi − 4 × ln 3.6256) where 3.6256 is the factorial-style function at 1/4.

## How does one-way splitting work with base 10?

Base 10 does not change which numbers are prime or how a number splits into primes because base 10 is only a way of writing numbers down with ten digit symbols. The splitting depends on the amounts themselves.

- Sixty is written 60 in base 10 and 111100 in base 2 and splits as 2 × 2 × 3 × 5 under both spellings.
- Seven is written 7 in base 10 and 111 in base 2 and stays prime under both spellings.

Base 10 does change digit patterns because the digits record how a number relates to powers of ten:

- A number divides by 3 when the digits add up to a multiple of 3 because 10 leaves a remainder of 1 when divided by 3.
- 1/7 repeats the six digits 142857 because ten has to be multiplied by itself six times before the result leaves a remainder of 1 when divided by 7.
- A fraction stops after a few digits exactly when the bottom number is built from 2s and 5s because 10 = 2 × 5.

Each number in the system with the square root of −d looks like a + b × √−d where a and b are ordinary whole numbers written in base 10 as usual. Each such number has a size called the norm which equals a × a + d × b × b and the norm of a product equals the product of the norms. So any piece of a number must have a norm that divides the norm of the whole number.

What happens to the number 10 itself:

- In the system with i (the square root of −1) the number 10 breaks further than 2 × 5 because 2 = (1 + i) × (1 − i) and 5 = (2 + i) × (2 − i) so 10 = (1 + i) × (1 − i) × (2 + i) × (2 − i). Since 1 is a Heegner number this longer split is the only split of 10 in the i system apart from swapping in factors such as −1 or i that act like the sign of a number.
- The split 5 = (2 + i) × (2 − i) is the same fact as 5 = 2 × 2 + 1 × 1 which is why primes that leave a remainder of 1 when divided by 4 are sums of two squares (13 = 2 × 2 + 3 × 3 and 17 = 1 × 1 + 4 × 4 and 29 = 2 × 2 + 5 × 5). A prime such as 3 or 7 that leaves a remainder of 3 stays unbroken in the i system and is not a sum of two squares.
- In the system with the square root of −10 the number 10 has two different splits because 10 = 2 × 5 and also 10 = −1 × √−10 × √−10. None of 2 or 5 or √−10 can be broken further there because a smaller piece would need a norm of 2 or 5 and a × a + 10 × b × b never equals 2 or 5 for whole numbers a and b. The same system gives 14 = 2 × 7 = (2 + √−10) × (2 − √−10) because 2 × 2 + 10 × 1 × 1 = 14.

## Does (x + 1) ÷ 4 turn primes into primes?

The recipe (x + 1) ÷ 4 does not turn primes into primes in general because for most prime inputs the result is a fraction or a whole number that is not prime.

- A prime that leaves a remainder of 1 when divided by 4 gives a fraction such as 1.5 from 5 and 3.5 from 13.
- A prime that leaves a remainder of 3 gives a whole number and most of those whole numbers are not prime: 23 gives 6 and 31 gives 8 and 47 gives 12 and 59 gives 15 and 83 gives 21.
- Of the 78498 primes below one million exactly 2310 give a prime result which is about 3 in 100.

The first six primes that give a prime result are 7 and 11 and 19 and 43 and 67 and 163 which are exactly the Heegner numbers from 7 up. The match breaks at the seventh: 211 gives 53 which is prime while 211 is not a Heegner number because n × n + n + 53 already fails at n = 1 with 55 = 5 × 11. The list then goes on with 283 giving 71 and 331 giving 83 and 523 giving 131. The chatbot knows no reason that would make the match last exactly six steps and guesses that the match is luck among small numbers.

The Heegner numbers are forced to give primes for two reasons:

- The formula n × n + n + p equals p itself at n = 0 and one-way splitting forces every value from n = 0 to n = p − 2 to be prime so p has to be prime.
- The input d is forced to be prime too because a d built from two different primes breaks one-way splitting every time. For d = 15 = 3 × 5 the result (15 + 1) ÷ 4 = 4 and in the system with √−15 the number 4 splits as 2 × 2 and also as ((1 + √−15) ÷ 2) × ((1 − √−15) ÷ 2). The number 2 cannot be broken further there because a piece of norm 2 would need a × a + 15 × b × b = 8 for whole numbers a and b and no whole numbers do that.
