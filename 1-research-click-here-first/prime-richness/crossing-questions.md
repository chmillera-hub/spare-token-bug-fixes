# Questions about primes as sums and how much the primes overlap when crossing out numbers

> **About this page:** One AI model (Claude) wrote this page on 28 and 29 November 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The page continues the eighteen earlier question pages in this folder (the last one is [sqrt-level-questions.md](sqrt-level-questions.md)). The numbers are measurements from the program crossing_checks.py in the folder boring-things/research-program-files/prime-richness-scripts/crossing-scripts and the printed results sit beside the program. The mathematics is standard and the page claims no new result. No other person has reviewed the page yet.

## Which primes are the sum of two squares?

A prime is the sum of two squares exactly when the prime is 2 or the prime leaves a remainder of 1 after dividing by 4. So 5 = 1 + 4 and 13 = 4 + 9 and 17 = 1 + 16 and 29 = 4 + 25 and 37 = 1 + 36 and 41 = 16 + 25 work while 3 and 7 and 11 and 19 and 23 and 31 fail.

The failing half ties to digit cycles. The remainder of a square after dividing by 4 follows a cycle of length 2: an even number squared leaves 0 and an odd number squared leaves 1. Two squares added together leave 0 or 1 or 2 and never 3 so a prime that leaves 3 is shut out before any search begins. The working half needs a longer proof that starts from a whole number whose square plus 1 is a multiple of the prime (2 × 2 + 1 = 5 and 5 × 5 + 1 = 26 = 2 × 13) and shrinks that multiple down to the prime itself. Each prime that works has exactly one pair of squares apart from swapping the order.

## How often is the running total of the primes also a prime?

The running totals are 2 and then 2 + 3 = 5 and then 2 + 3 + 5 = 10 and onward. The program counted the prime totals among the first million running totals.

- First 100 totals: 10 are prime.
- First 1000 totals: 76 are prime.
- First 10000 totals: 593 are prime.
- First 100000 totals: 4444 are prime.
- First 1000000 totals: 36303 are prime which is about 3.6 percent.

The first prime totals come after 1 and 2 and 4 and 6 and 12 and 14 and 60 and 64 primes (2 and 5 and 17 and 41 and 197 and 281 and 7699 and 8893).

After the first step a total that uses an odd count of primes is even because 2 is the one even prime. So only the totals at even steps can be prime. Treating each of those totals as an ordinary odd number of the same size gives a chance of 2 divided by the natural logarithm of the total. That prediction gives 4446 for the first 100000 totals against the true 4444 and 36540 for the first million against the true 36303. The prediction says the prime totals never run out but as far as the chatbot knows nobody has proven that.

## Which primes are the divisor sum of some number?

The divisor sum of a number adds up every whole number that divides it. The divisors of 16 are 1 and 2 and 4 and 8 and 16 which add to 31 and the divisors of 25 are 1 and 5 and 25 which also add to 31.

A divisor sum can be prime only when the starting number is a power of one prime because a starting number built from two different primes has a divisor sum that splits into two factors. The program checked every prime power whose divisor sum stays below one trillion.

- 4730 primes below one trillion are the divisor sum of some number.
- Just one of them has two starting numbers and that prime is 31.
- Below 1000 the primes that are divisor sums are 3 and 7 and 13 and 31 and 127 and 307 so most primes such as 5 and 11 and 17 are the divisor sum of nothing.

The divisor sum of 16 is 11111 when counting in twos and the divisor sum of 25 is 111 when counting in fives. So 31 is a string of ones in two counting systems at once which is extremely rare. That 31 is the only odd prime with two starting numbers is a widely expected guess and not a proven fact as far as the chatbot knows.

## Which numbers are the divisor sum of the most starting numbers?

Numbers that are not prime can collect many starting numbers. The program counted every number up to 20 million. Each number in this list has more starting numbers than every smaller number.

- 12 has 2 (6 and 11).
- 24 has 3.
- 72 has 5 (30 and 46 and 51 and 55 and 71).
- 168 has 6.
- 360 has 9.
- 720 has 15.
- 1440 has 21.
- 10080 has 58.
- 40320 has 111.
- 362880 has 382.
- 3628800 has 1195.
- 14515200 has 2437.

The record numbers carry many divisors and several are products of the counting numbers (24 = 1 × 2 × 3 × 4 and 40320 is the product of 1 through 8 and 3628800 is the product of 1 through 10). About 83.3 percent of the numbers up to 20 million are the divisor sum of nothing.

## Does the 6 in the formula for the sum of squares relate to 2 and 3 crossing out most numbers?

The sum 1 + 4 + 9 + … + n × n equals n × (n + 1) × (2n + 1) ÷ 6 and the division always comes out whole for the same reason that 2 and 3 cross out two thirds of all numbers.

- One of n and n + 1 is always even because every second number is a multiple of 2.
- One of n and n + 1 and 2n + 1 is always a multiple of 3 because every third number is a multiple of 3 (when n leaves a remainder of 1 after dividing by 3 the number 2n + 1 is the multiple).

The 6 first appears for a picture reason: six copies of the stepped pyramid with layers of 1 and 4 and 9 blocks fill a box n by n + 1 by 2n + 1.

The running totals of higher powers have their own denominators. Fourth powers divide by 30 = 2 × 3 × 5 and sixth powers by 42 = 2 × 3 × 7 and tenth powers by 66 = 2 × 3 × 11 and twelfth powers by 2730 = 2 × 3 × 5 × 7 × 13. A known theorem gives the rule: a prime shows up when that prime minus 1 divides the even power. The primes 2 and 3 show up in every one because 2 minus 1 = 1 and 3 minus 1 = 2 divide every even number. The same 1/6 also gives the −1/12 for 1 + 2 + 3 + … because −1/12 is −1/2 of 1/6.

## What share of all numbers does each pair of primes cross out alone?

A pair p and q crosses out (p + q − 1) out of every p × q numbers because the multiples of p × q get crossed out by both primes and count once.

- 2 and 3: 66.67 percent.
- 5 and 7: 31.43 percent.
- 11 and 13: 16.08 percent.
- 17 and 19: 10.84 percent.
- 23 and 29: 7.65 percent.
- 31 and 37: 5.84 percent.
- 41 and 43: 4.71 percent.
- 47 and 53: 3.97 percent.
- 59 and 61: 3.31 percent.
- 67 and 71: 2.88 percent.

A count of every number up to one million matched each share to two decimal places. With the pairs working in order the new share and the share left uncrossed run 66.67 new and 33.33 left for 2 and 3 then 10.48 new and 22.86 left for 5 and 7 then 3.68 new and 19.18 left for 11 and 13 and so on down to 0.38 new and 12.78 left after 67 and 71.

## How much of each prime's work was already done by smaller primes?

The share of a prime's multiples already crossed out by smaller primes equals the share of all numbers that the smaller primes crossed out.

- 3: 50.00 percent because every other multiple of 3 is even.
- 5: 66.67 percent.
- 7: 73.33 percent.
- 11: 77.14 percent.
- 13: 79.22 percent.
- 23: 82.90 percent.
- 47: 85.83 percent.
- 97: 87.84 percent.

The first number a prime crosses out that no smaller prime already got is the prime times itself because every smaller multiple has a smaller factor. Crossing out the multiples of every prime up to 1000 among the numbers up to one million made 2197839 marks on 921501 different numbers so 58.1 percent of the marks landed on numbers already crossed out. The most marked numbers got 7 marks and the first is 510510 = 2 × 3 × 5 × 7 × 11 × 13 × 17.

## Which primes overlap the least when crossing out numbers?

Every pair of different primes overlaps exactly at the rate that chance predicts from their sizes. Being a multiple of 5 and being a multiple of 7 are independent because all 35 combinations of the two remainders show up once in every stretch of 35 numbers. Counts up to one million: 2 and 3 both hit 166666 numbers against 166666.7 predicted and 5 and 7 both hit 28571 against 28571.4 and 89 and 97 both hit 115 against 115.8.

Crossing numbers that share a factor overlap more than chance by exactly the largest shared factor: 4 and 6 overlap twice as much as chance and 9 and 15 overlap three times as much while 4 and 9 overlap at chance. So the primes are already the most efficient crossers possible.

The total number of marks does not depend on the order of the primes and neither does the set of numbers crossed out. Changing the order only changes which prime gets labeled as the one doing repeat work: with 2 first the prime 3 looks half wasted and with 3 first the prime 2 looks one third wasted.
