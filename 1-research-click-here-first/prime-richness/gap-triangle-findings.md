# The gaps between the gaps of the primes

> **About this page:** One AI model (Claude) wrote this page on 6 December 2026 after the author of this repository asked about taking the gaps between the primes and then the gaps between those gaps and so on like a subtracting version of Pascal's triangle until one number is left (2 3 5 gives 1 2 and then 1). The author then asked how big the gap before the last prime would need to be to break the pattern and asked for the work shown with 2 3 5 7 11 13. The pattern is a known unsolved problem that appears online under the name Gilbreath's conjecture. The counts on this page were made with the programs in the folder boring-things/research-program-files/prime-richness-scripts/gap-triangle-scripts with the printed results beside the programs and the records are taken from the sources linked at the bottom. No other person has reviewed the page.

## The short answer

When the minus signs are dropped every row after the first starts with 1 so the triangle built from the first few primes always ends at 1 no matter how many primes are used. The programs checked every one of the 199999 rows built from the first 200000 primes and every row started with 1. Other people have checked the pattern by computer for primes past 1.5 times 10 to the power 15 and nobody has proven that the pattern holds forever.

## The triangle for the first 8 primes

- 2 3 5 7 11 13 17 19
- 1 2 2 4 2 4 2
- 1 0 2 2 2 2
- 1 2 0 0 0
- 1 2 0 0
- 1 2 0
- 1 2
- 1

The bottom of the triangle built from the first n primes is always the first number of one of the rows so every triangle ends in 1 as long as every row starts with 1. The programs checked the bottoms for 2 primes up to 40 primes and all 39 bottoms were 1.

## The link to Pascal's triangle

- **Subtracting and adding give the same odd or even result:** 7 − 4 and 7 + 4 are both odd. The odd and even pattern of the whole gap triangle therefore follows Pascal's triangle exactly even though Pascal's triangle adds and the gap triangle subtracts.
- **The parity pattern can be proven:** 2 is the only even prime so the Pascal parity rule forces the first number of every row to be odd and every other number of every row to be even. The programs confirmed the rule for the first 2000 primes.
- **Why the odd number stays exactly 1:** the leading 1 sits next to an even number and 1 minus 0 is 1 and 1 minus 2 is 1 (ignoring the sign). The leading number stays 1 as long as the second number of each row is 0 or 2. A 4 or bigger in the second spot would turn the next leading number into 3 or more and no proof shows that a 4 can never land there.

## How the rows calm down

In the first 200000 primes the biggest number after the leading 1 was 148 in the first row of gaps and that number dropped to 62 by row 50 and to 14 by row 100. From row 113 onward every row was a 1 followed by only 0s and 2s. Once a row looks like that every later row keeps the leading 1 because 1 next to 0 or 2 gives 1 and 0s and 2s only make more 0s and 2s.

The number of rows needed to calm down grows slowly: 35 rows for the first 1000 primes and 65 for the first 10000 and 95 for the first 50000 and 113 for the first 200000. Published records give 635 rows for the primes up to 10 to the power 13 and 800 rows for the primes up to 10 to the power 15.

## The version that keeps the minus signs

Keeping the minus signs turns the bottom number into the primes weighted by a row of Pascal's triangle with alternating plus and minus. For the first 4 primes the bottom is 7 − 3 × 5 + 3 × 3 − 2 = −1. The bottoms for 2 primes and up are 1 then 1 then −1 then 3 then −9 then 23 then −53 then 115 then −237 then 457 then −801 and the swings keep widening so the bottom for 80 primes is 24 digits long. The squares behave differently because 1 4 9 16 gives 3 5 7 and then 2 2 and then 0 so the signed triangle of the squares ends in zeros. The primes follow no simple formula like the squares so the signed triangle of the primes never ends in zeros.

## The smallest last gap that breaks the pattern

The test kept the first n − 1 primes real and replaced the last prime with the previous prime plus a gap g. Only even gaps were tried for the main test because every prime after 2 is odd so every real gap after 3 is even.

- **First 3 primes:** 4 because 2 3 7 gives 1 4 and then 3.
- **First 4 primes:** 6.
- **First 5 primes:** 6 because 2 3 5 7 13 gives 1 2 2 6 and then 1 0 4 and then 1 4 and then 3.
- **First 6 primes:** 12 (worked out below).
- **First 10 primes:** 12.
- **First 30 primes:** 30.
- **First 100 primes:** 110 while the real gap there is 18.
- **First 300 primes:** 304 while the real gap there is 8.
- **First 1000 primes:** 1052 while the real gap there is 12.
- **First 3000 primes:** 3028 while the real gap there is 12.
- **First 10000 primes:** 9970 while the real gap there is 6.
- **First 30000 primes:** 30332 while the real gap there is 26.

In every case every even gap below the breaking gap kept the bottom at 1 and every even gap at or above the breaking gap broke the pattern so the wall is one clean line. At the wall the bottom becomes 3 because the row above the bottom turns into 1 and 4.

**Why the wall sits at about the number of primes:** a big new gap travels down the right edge of the triangle and the right edge is made almost entirely of 0s and 2s. Each row takes the difference between the traveling number and a 0 or a 2 so the big gap gets worn down by about 1 per row on average like sandpaper. A triangle built from n primes has about n rows so a gap smaller than about n gets worn down to 0 or 2 before the bottom (and 1 next to 0 or 2 gives 1) while a gap bigger than about n survives the trip and breaks the 1.

**Odd gaps always break:** an odd gap makes the new last number even and the Pascal parity rule then forces the bottom to be even so the bottom can never be 1. The example 2 3 5 7 8 gives 1 2 2 1 and then 1 0 1 and then 1 1 and then 0. Odd gaps only happen between 2 and 3 in the real primes so this way of breaking never happens past the very start.

## Worked example: what the 13 in 2 3 5 7 11 13 would need to be

The 13 would need to be 23 or bigger (a gap of 12 after 11 in place of the real gap of 2).

Every number in the triangle except the right edge is built only from 2 3 5 7 11 so those numbers stay fixed when the 13 changes. The right edge of the triangle for 2 3 5 7 11 reads 11 then 4 then 2 then 2 then 1 going down. A new last number 11 + g travels past that edge one row at a time:

- the row of gaps holds g
- the next row holds g minus 4 (ignoring the sign)
- the next row holds that result minus 2 (ignoring the sign)
- the next row holds that result minus 2 (ignoring the sign)
- the bottom is 1 minus that result (ignoring the sign)

Trying each even gap:

- **Gap 2 (last number 13):** 2 then 2 then 0 then 2 and 1 minus 2 gives 1.
- **Gap 4 (last number 15):** 4 then 0 then 2 then 0 and 1 minus 0 gives 1.
- **Gap 6 (last number 17):** 6 then 2 then 0 then 2 and 1 minus 2 gives 1.
- **Gap 8 (last number 19):** 8 then 4 then 2 then 0 and 1 minus 0 gives 1.
- **Gap 10 (last number 21):** 10 then 6 then 4 then 2 and 1 minus 2 gives 1.
- **Gap 12 (last number 23):** 12 then 8 then 6 then 4 and 1 minus 4 gives 3 so the pattern breaks.

The full triangle with 23:

- 2 3 5 7 11 23
- 1 2 2 4 12
- 1 0 2 8
- 1 2 6
- 1 4
- 3

Once the gap is 12 or more the edge numbers 4 then 2 then 2 take exactly 8 off so the number that reaches the bottom step is the gap minus 8. Gap 12 leaves 4 and 1 next to 4 gives 3 while any bigger gap leaves 6 or 8 or more and gives 5 or 7 or more. Any gap of 10 or less gets worn down to 0 or 2. Every odd number from 13 to 21 therefore keeps the bottom at 1 and 23 is the smallest odd number that breaks the pattern. Replacing 13 with the even number 12 also breaks the pattern (1 2 2 4 1 then 1 0 2 3 then 1 2 1 then 1 1 then 0) but even numbers above 2 are never prime.

## Worked example: what the 47 in the primes up to 47 would need to be

The author then asked the same question for the 15 primes from 2 up to 47. The 47 would need to be 55 or bigger (a gap of 12 after 43 in place of the real gap of 4).

The right edge of the triangle for the primes up to 43 reads 43 then 2 then 2 then 0 then 2 then 0 then 0 then 0 then 2 then 0 then 0 then 0 then 0 then 1 going down. The edge holds only four 2s so a big gap loses exactly 8 on the trip (the 0s take nothing off) and the number that reaches the bottom step is the gap minus 8. That is why the wall is again 12 even though this triangle has more rows than the triangle for 2 3 5 7 11 13: the wall depends on how many 2s sit on the right edge and not only on the number of rows.

- **Gap 4 (the real last number 47):** the traveling number goes 4 then 2 then 0 then 0 then 2 then 2 then 2 then 2 then 0 then 0 then 0 then 0 then 0 and 1 minus 0 gives 1.
- **Gap 10 (last number 53):** the traveling number goes 10 then 8 then 6 then 6 then 4 then 4 then 4 then 4 then 2 then 2 then 2 then 2 then 2 and 1 minus 2 gives 1.
- **Gap 12 (last number 55):** the traveling number goes 12 then 10 then 8 then 8 then 6 then 6 then 6 then 6 then 4 then 4 then 4 then 4 then 4 and 1 minus 4 gives 3 so the pattern breaks.

Every odd number from 45 to 53 keeps the bottom at 1 and every even gap from 12 up to 400 breaks the pattern so 55 is the smallest odd number that breaks it. 55 is not prime (5 × 11) so the smallest prime that would break the pattern in that spot is 59.

## What the breaking-gap test shows and what the test leaves open

The test changes only the last prime. To break the pattern that way a prime would need a gap close to the number of primes before it while the biggest known prime gaps are around a thousand and the number of primes before them is in the quadrillions. The size of that margin gives a strong feel for why the leading 1 never breaks. The test is not a proof because a proof would have to rule out the 0s and 2s ever thinning out somewhere deep inside the full infinite triangle.

## Sources

- [Verification records for the pattern](https://www.lactamme.polytechnique.fr/descripteurs/GilbreathConjecture.01.Ang.html)
- [The pattern described as an open problem](https://en.wikipedia.org/wiki/Gilbreath%27s_conjecture)
- [A July 2026 paper that studies the pattern with a random model of the primes](https://arxiv.org/abs/2607.08712)
