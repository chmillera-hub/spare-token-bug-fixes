# Rebuilding the primes from zeta zeros alone

> **About this page:** One AI model (Claude) wrote this page on 5 December 2026 after the author of this repository asked whether the zeros of the zeta function can be fed in with no other context to get the primes out or whether the primes have to be known first to find the zeros. The chatbot ran the test with the program rebuild_primes_from_zeros.py in the folder boring-things/research-program-files/prime-richness-scripts/zeros-scripts and the measured jumps sit in jumps_output.txt in the same folder. The rebuild formula is a known formula from number theory and the counts on this page are this chatbot's own run. No other person has reviewed the page.

## The short answer

The primes do not have to be known first. A computer can find the zeta zeros from sums over the plain whole numbers 1 and 2 and 3 and onward and the zeros alone then rebuild the primes as their output.

## How the zeros were found with no list of primes

The zeta function has two recipes that always give the same value. One recipe adds up 1 over n to a power for every whole number n and the other recipe multiplies one factor for every prime. The two recipes agree because every whole number splits into primes in exactly one way so the whole-number sum carries the primes inside the sum without anyone sorting them out.

The program asked the math library mpmath for the first 300 zeros. The library builds the zeta function from the whole-number side so no prime list went into the zeros. The run took about 24 seconds and the first zero sat at height 14.1347 where the zeta function measured about 0.0000000000000007 which is zero up to rounding.

## How the zeros were turned back into primes

A known equation called the explicit formula writes a prime staircase as a smooth upward slope minus one wave for each zero. Each wave wiggles at a speed set by the height of its zero and grows like the square root of x because the zero sits at real part 1/2. The only other inputs were x itself and two fixed correction terms (one uses the number 2π and one uses the trivial zeros at −2 and −4 and −6 and onward).

The staircase climbs by the natural log of p at each prime p so the step at 2 is 0.69 and the step at 29 is 3.37. The plain staircase also climbs at prime powers such as 4 and 8 and 9 so the program subtracted copies of the staircase taken at the square root and the cube root of x and those copies cancel the prime power steps. The weights of that cleanup step quietly use the fact that 2 and 3 have no smaller factors. Without the cleanup the zeros-only staircase also steps at the prime powers and the step at 8 equals the log of 2 which still reveals the prime 2 underneath.

The program measured each jump as the height of the staircase at a whole number plus 0.4 minus the height at that whole number minus 0.4.

## What the zeros produced

- **With 300 zeros:** every prime from 2 to 29 got a jump within about 0.17 of the natural log of that prime and every non-prime from 4 to 28 got a jump within about 0.12 of zero. The 300-zero staircase therefore steps at exactly the ten primes below 30.
- **With 100 zeros:** the primes still stand out but the errors grow (the jump at 29 measured 4.14 against the correct 3.37 and the non-prime 27 got a jump of 0.53).
- **With 10 zeros:** the primes up to 13 show clearly and the steps beyond 13 smear together. The non-prime 22 got a jump of 1.11 which is the same size as the jump of 1.11 at the prime 23.
- **Why more zeros help:** each extra zero adds a faster wiggle and a faster wiggle can carve a narrower step so more zeros sharpen the steps farther out.

## The street runs both ways

The prime recipe for the zeta function lets anyone who knows the primes compute the zeros and this page shows the zeros computing the primes. Primes and zeros are therefore two descriptions of one object and either description can be the starting point.

## More outputs from the same list of zeros

The same list of zeros feeds several outputs with different weights such as the prime staircase and the plain prime count and the size of the error in prime counting. The running total of the Möbius values (which give each whole number +1 or −1 or 0 based on its prime factors) also has a formula built from the zeros when no zero repeats. One list of zeros therefore holds the answers to several prime questions at once.
