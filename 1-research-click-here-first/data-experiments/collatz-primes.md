# The Collatz rule and the primes: how adding 1 scrambles prime building blocks

> **About this page:** One AI model (Claude) wrote this page on 12 December 2026 after the author of this repository asked whether the Collatz rule connects to the primes and whether multiplying by 3 and adding 1 transforms one set of primes into another (for example 3 × 3 = 9 and 9 + 1 = 10 = 2 × 5 where the prime sum grows from 6 to 7). The numbers were made with the programs collatz_steps.c and prime_sums.c and prime_scramble.py in the folder boring-things/research-program-files/data-experiments-scripts with the printed results beside the programs. No other person has reviewed the page.

## The short answer

- **No deep proven link ties the Collatz rule to the primes:** the real connection is that the rule is built from the two smallest primes 2 and 3 and swapping 3 for the next prime 5 breaks the rule.
- **Collatz paths do not treat primes differently:** odd primes up to one million take 136.41 steps on average to reach 1 while odd non-primes take 137.82.
- **Adding 1 wipes out every prime a number had:** a number and the next number never share a prime factor so each 3n + 1 step throws away the old primes and draws new ones.
- **The prime sum growing by exactly 1 is rare:** below one million the sum of the prime factors grows by exactly 1 after adding 1 only 149 times.

## The Collatz rule as a race between 2 and 3

The rule halves an even number and triples an odd number and adds 1. Every halving divides by the prime 2 and every tripling multiplies by the prime 3. A loop other than 4 → 2 → 1 would need a power of 2 to land extremely close to a power of 3 and how close those powers can get depends on fractions near ln 3 ÷ ln 2 = 1.58496.

## Swapping 3 for 5 breaks the rule

- **A new loop appears:** the rule multiply by 5 and add 1 runs 13 → 66 → 33 → 166 → 83 → 416 → 208 → 104 → 52 → 26 → 13 and loops forever without reaching 1. Starting at 5 falls into the same loop.
- **Some paths climb away:** starting at 7 the 5x + 1 rule climbs past 273416 within 40 steps and keeps rising.
- **The reason:** each odd step multiplies by about 5 and each halving divides by 2 so growth beats shrinking on average. With 3 the average shrink of about 3/4 every two steps pulls numbers down so the Collatz rule sits on a knife edge that only the prime 3 balances.

## Prime starting numbers

For every odd starting number from 3 up to one million the 78497 odd primes took 136.41 steps on average and the 421502 odd non-primes took 137.82. The 1 percent gap probably reflects primes thinning out as numbers grow so primes sit slightly more often among smaller starting numbers which usually need fewer steps. That explanation was not tested separately.

## How adding 1 scrambles prime building blocks

If a prime divided both n and n + 1 the prime would also divide their difference which is 1 and no prime divides 1. So 3n + 1 shares none of the primes of 3n.

- **Powers of 3 plus 1:** 3 + 1 = 4 = 2 × 2 and 9 + 1 = 10 = 2 × 5 and 27 + 1 = 28 = 2 × 2 × 7 and 81 + 1 = 82 = 2 × 41 and 243 + 1 = 244 = 2 × 2 × 61 and 729 + 1 = 730 = 2 × 5 × 73 and 2187 + 1 = 2188 = 2 × 2 × 547 and 6561 + 1 = 6562 = 2 × 17 × 193. The only steady pattern is the 2s: one 2 always and exactly two 2s when the power of 3 is odd.
- **The Collatz path from 27:** 27 = 3 × 3 × 3 gives 82 = 2 × 41 which leaves 41. Then 124 = 2 × 2 × 31 leaves 31 and 94 = 2 × 47 leaves 47 and 142 = 2 × 71 leaves 71 and 214 = 2 × 107 leaves 107 and 322 = 2 × 7 × 23 leaves 161 = 7 × 23.
- **The one clean swap of pure 2s for pure 3s:** 8 and 9 are the only two whole-number powers sitting right next to each other because 2 × 2 × 2 + 1 = 3 × 3 (a proven result).
- **Why this matters:** multiplying is easy to follow through primes and adding is easy to follow through sizes but nobody has a good way to follow what adding does to primes. The Collatz rule makes the two take turns so a proof would likely need a new way to follow primes across the plus 1 step.

## Does the prime sum grow by exactly 1

The author noticed that 9 = 3 × 3 has a prime sum of 6 and 10 = 2 × 5 has a prime sum of 7.

- **Powers of 3 break the pattern quickly:** the prime sum changes by 1 from 3 to 4 and by 1 from 9 to 10 and by 2 from 27 to 28 and by 31 from 81 to 82 and by 530 from 2187 to 2188 and by 1163 from 59049 to 59050.
- **The rare cases:** below one million the prime sum grows by exactly 1 only 149 times. The first starting numbers are 2 and 3 and 4 and 9 and 20 and 24 and 98 and 170 and 1104 and 1274. For example 20 = 2 × 2 × 5 sums to 9 and 21 = 3 × 7 sums to 10 while 98 = 2 × 7 × 7 sums to 16 and 99 = 3 × 3 × 11 sums to 17.
- **Why the cases cluster among small numbers:** small numbers can only be built from small primes so both sums stay close while larger neighbors usually include one big new prime that swamps the sum.
- **A coincidence that dissolved:** neighbors with exactly equal prime sums (such as 5 and 6 or 8 and 9 or 15 and 16) also showed up 149 times below one million. Up to ten million the two counts drift apart to 497 for a growth of exactly 1 and 523 for equal sums so the matching 149 was a coincidence of the one million cutoff.

## Best reading

The Collatz rule and the primes share a kind of behavior rather than an equation because both look random up close and follow steady averages from far away. In the app family-tree.html in this folder the link would be a dashed line through repeated rules rather than a solid tie.
