# Questions about how fast formulas grow and how digit cycles relate to hard problems

> **About this page:** One AI model (Claude) wrote this page on 29 and 30 November 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The page continues the nineteen earlier question pages in this folder (the last one is [crossing-questions.md](crossing-questions.md)). The numbers are measurements from the program growth_checks.py in the folder boring-things/research-program-files/prime-richness-scripts/crossing-scripts and the printed results sit beside the program. The mathematics is standard and the page claims no new result. The orbit figures in the last part are standard published values stated from memory and were not computed. The idea of comparing digit cycles with the difficulty of problems is the author's idea and the three tier picture is the chatbot's framing of that idea. No other person has reviewed the page yet.

## Which grows faster: 2 to the power n or n to the power of the natural logarithm of n?

2 to the power n wins at every whole number n from 1 upward. Taking natural logarithms turns 2 to the power n into n × 0.693 which grows like a straight line and turns n to the power ln n into ln n × ln n which is a squared logarithm. The program compared both from n = 1 to 1000 in small steps and 2 to the power n came out bigger at every point. The two run closest near n = 3 to 5 where 2 to the power n is still about 2.4 times bigger (2 to the power 4 = 16 while 4 to the power ln 4 is about 6.8).

- At n = 10 the first is about 5 times bigger.
- At n = 20 the first is about 130 times bigger.
- At n = 100 the first has 31 digits and the second about 10 digits.

The exponent ln n keeps growing so n to the power ln n passes every fixed power of n: n × n near n = 7.4 and n × n × n near n = 20 and n to the power 10 near n = 22026. People who measure the work a problem takes call this middle rung quasi-polynomial.

## Where do ln(n!) and ln(n to the power n) fit?

- ln(n!) adds ln 1 + ln 2 + … + ln n and lands near n × ln n − n. At n = 1000 that shortcut gives 5907.8 against the true 5912.1.
- ln(n to the power n) is exactly n × ln n because the logarithm pulls the exponent down in front.
- The gap between the two is close to n − ½ × ln(2 × pi × n) which matches to three decimals at n = 100 (96.778) and at n = 1000 (995.627). So n to the power n is about e to the power n divided by the square root of 2 × pi × n times as big as n!.
- n × ln n and n to the power ln n touch at exactly one point which is n = e = 2.718. Writing t for ln n turns them into t × e to the power t and e to the power (t × t) and the two are equal only when t = 1.

The full ladder from slowest to fastest runs ln(n!) and then n × ln n and then n to the power ln n and then 2 to the power n and then n! (which passes 2 to the power n at n = 4 because 24 beats 16) and then n to the power n.

n! counts the orders of n different items and n to the power n counts the ways to fill n slots when each slot can take any of the n items. With 10 slots about 1 filling in 2756 uses all 10 items once each. Sorting n items by asking which of two items is bigger needs at least log base 2 of n! questions which is about n × log base 2 of n.

## How do digit cycles relate to how hard a problem is?

The last digits of any polynomial repeat in a cycle so a fixed amount of memory reproduces those digits forever. The primes have no digit cycle and a machine with a fixed amount of memory cannot read a number and say prime or not prime for every number. So a cycle goes with a finite description and the primes need resources that grow.

Three tiers sort the cases better than two:

- **A cycle.** A finite loop holds everything such as the six digits 142857 of 1 divided by 7.
- **A short recipe with growing work.** The digits of the square root of 2 and the list of primes never cycle yet a few lines of instructions produce every digit or every prime and each further one costs more work.
- **No recipe at all.** A sequence of fair coin flips has no description shorter than the sequence itself.

A polynomial through the 78498 primes below one million exists but needs degree 78497 so the formula is as large as the list and condenses nothing. A lack of cycles signals that a fixed lookup loop cannot solve a problem and does not by itself signal slowness: checking whether one number is prime is fast. The best delivery route through many stops is slow for a different reason which is the count of routes (181440 round trips for 10 cities and about 60 quadrillion for 20 cities). Precision enters that problem in the version where distances are straight lines on a map because comparing two routes means comparing two sums of square roots and how many digits are enough is an open question as far as the chatbot knows.

## Why is an exact circle or an exact straight line so rare?

A straight line is the one bend of exactly zero inside a continuous range of bends and a circular orbit is the one ellipse with a stretch of exactly zero. A dart thrown at a ruler has zero chance of landing on one named point so no accident can be counted on to produce an exact value. In the same way a number picked at random from the number line has digits that never cycle with a chance of 100 percent because the fractions with repeating digits take up no room among all numbers.

Exact shapes appear in nature when a process forces the special value: a string pulled tight goes straight because straight is the shortest path and a close moon settles into a near circle because tides keep draining the stretch of its orbit and a soap bubble becomes a sphere because the film shrinks to the smallest surface. Planet orbits are ellipses because an ellipse is the normal shape for one body circling another and a circle would need one exact speed aimed exactly sideways. Earth's orbit has a stretch of about 0.017 so Earth sits about 147 million kilometers from the Sun at the closest point and about 152 million at the farthest and the sunlight reaching Earth changes by about 7 percent over the year which keeps conditions for growing food steady.
