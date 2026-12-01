# Questions about number systems where every number splits into primes one way

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The page continues the twenty-one earlier question pages in this folder (the last one is [collatz-loop-questions.md](collatz-loop-questions.md)). The numbers are measurements from the program heegner_checks.py in the folder boring-things/research-program-files/prime-richness-scripts/heegner-scripts and the printed results sit beside the program. The mathematics is standard and the page claims no new result. The proof that the list stops at 163 and the proof that one-way splitting forces the prime runs are standard results stated from memory. The parts on the square root of 163 and on 744 and 1728 answer later questions from the same day and the facts about the special function and its two simpler building blocks are standard results stated from memory and checked by the program. No other person has reviewed the page yet.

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
