# Questions about loops in the Collatz rule and patterns that fail only at huge numbers

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The page continues the twenty earlier question pages in this folder (the last one is [growth-questions.md](growth-questions.md)). The numbers are measurements from the programs collatz_checks.py and counterexample_checks.py in the folder boring-things/research-program-files/prime-richness-scripts/collatz-loop-scripts and the printed results sit beside the programs. The mathematics is standard and the page claims no new result. The facts marked as stated from memory were not computed. No other person has reviewed the page yet.

## What would a loop in the Collatz rule look like besides 4 then 2 then 1?

The Collatz rule halves an even number and turns an odd number n into 3 × n + 1. A loop that starts at n and uses k tripling steps and m halving steps must land back on n so the start has to satisfy n × (2 to the power m − 3 to the power k) = S where S is a whole number built from the positions of the tripling steps. So a loop start is n = S divided by (2 to the power m − 3 to the power k).

- For the known loop 1 then 4 then 2 the counts are k = 1 and m = 2 and S = 1 so n = 1 divided by (4 − 3) = 1.
- A second loop of positive numbers needs 2 to the power m to sit just above 3 to the power k so the bottom of the fraction stays small enough for n to be a whole number. The program listed the record close pairs: 2 to the power 8 divided by 3 to the power 5 = 1.0535 and 2 to the power 27 divided by 3 to the power 17 = 1.0393 and 2 to the power 46 divided by 3 to the power 29 = 1.0253 and 2 to the power 65 divided by 3 to the power 41 = 1.0115 and the records keep shrinking up to 2 to the power 485 divided by 3 to the power 306 = 1.00102. Each closer pair forces a longer loop with a larger start which is one reason no second loop has turned up.
- The program followed every start from 1 to 1000000 and every path reached 1. The longest path below one million starts at 837799 and takes 524 steps. As far as the chatbot knows checks by other people have reached about 2 to the power 68 with no loop and no runaway path found.

## Do loops show up in cousins of the Collatz rule?

Loops show up right away in close cousins of the rule which shows what a loop would look like:

- The same rule on negative numbers has three loops among the starts from −1 to −10000: −1 then −2 and −5 then −14 then −7 then −20 then −10 and an 18 step loop that starts at −17 and runs −17 −50 −25 −74 −37 −110 −55 −164 −82 −41 −122 −61 −182 −91 −272 −136 −68 −34. For the −5 loop the counts are k = 2 and m = 3 so the bottom of the fraction is 8 − 9 = −1 and the start is 5 divided by −1 = −5.
- The rule 3 × n − 1 on positive numbers gives the same three loops with the signs flipped: 1 then 2 and 5 then 14 then 7 then 20 then 10 and the 18 step loop from 17.
- The rule 5 × n + 1 gives three loops among the starts from 1 to 2000: 1 6 3 16 8 4 2 and 13 66 33 166 83 416 208 104 52 26 and 17 86 43 216 108 54 27 136 68 34. Another 1743 of those 2000 starts passed 10 to the power 15 without looping. Under 5 × n + 1 an odd step multiplies by about 5 and is always followed by a halving and a path meets about one more halving for each odd step so the trio multiplies by about 5 × 1/2 × 1/2 = 5/4 and most paths climb away. Under 3 × n + 1 the same trio multiplies by about 3/4 so paths drift down.

## What are famous patterns that held for a long time and then failed?

The program rechecked these failures:

- n × n + n + 41 is prime for every n from 0 to 39 and fails at n = 40 with 1681 = 41 × 41.
- 2 to the power (2 to the power k) plus 1 gives the primes 3 and 5 and 17 and 257 and 65537 for k = 0 to 4 and a guess from the 1600s said every number of this kind is prime. The next one at k = 5 is 4294967297 = 641 × 6700417.
- Among the primes from 3 upward the primes that leave a remainder of 3 when divided by 4 stay ahead of the primes that leave a remainder of 1 until 26861 where the remainder 1 primes first lead 1473 to 1472.
- The prime pieces of x to the power n minus 1 (the cyclotomic polynomials) use only the coefficients 0 and 1 and −1 for every n up to 104 and the first −2 appears at n = 105.
- A guess said a fifth power needs at least five fifth powers to add up to the fifth power. The guess fails because 27 to the power 5 + 84 to the power 5 + 110 to the power 5 + 133 to the power 5 = 144 to the power 5 = 61917364224. The same guess for fourth powers fails because 95800 to the power 4 + 217519 to the power 4 + 414560 to the power 4 = 422481 to the power 4.
- n to the power 17 + 9 and (n + 1) to the power 17 + 9 share no common factor for every n the program tried from 1 to 20000. Published work says the first n with a common factor is the 52 digit number 8424432925592889329288197322308900672459420460792433. The program confirmed the common factor at that n and did not confirm that no smaller n works.
- 1 + 1141 × y × y is never a perfect square for any y from 1 up to a 26 digit number. The program found the smallest y = 30693385322765657197397208 with the method of continued fractions.

Stated from memory and not computed:

- At least half of the numbers from 2 up to n have an odd count of prime factors (counted with repeats) for every n below 906150257 and the pattern first fails at n = 906150257.
- The count of primes stays below the standard smooth estimate called the logarithmic integral for every number anyone has checked and still the order flips somewhere below about 10 to the power 316.
- Give each number a score of 0 when a prime factor repeats and otherwise +1 for an even count of prime factors and −1 for an odd count. A guess said the running total of the scores never grows bigger in size than the square root of n. The guess has been disproved even though no exact failing n is known.
