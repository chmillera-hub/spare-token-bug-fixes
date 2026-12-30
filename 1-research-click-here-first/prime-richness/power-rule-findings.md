# The power rule n × x^(n−1) and primes

> **About this page:** One AI model (Claude) wrote this page on 5 December 2026 after the author of this repository asked whether the simple derivative n × x^(n−1) of x^n ever produces primes when the primes are put in and whether sums of those values land on primes or anything else interesting. The author also pointed out that a base such as e needs rounding because the values are never whole numbers. The counts were made with the programs power_rule_primes.py and base_two_minus_one.py and case_65537.py in the folder boring-things/research-program-files/prime-richness-scripts/power-rule-scripts and the printed results sit beside the programs. No other person has reviewed the page.

## Two ways to read the question

- **The prime as the base:** n × p^(n−1) where p is a prime and n runs over the whole numbers. This value is also the arithmetic derivative of p^n.
- **The prime as the exponent:** p × b^(p−1) where p is a prime and the base b varies (2 and 3 and 10 and e and π and the golden ratio and the square root of 2). This value is the ordinary derivative of b^p.

## Why the whole-number versions are never prime

- **The prime as the exponent:** p × b^(p−1) has p as a factor and b as a factor so for any whole base of 2 or more the value is a product of two numbers bigger than 1. Bases 2 through 12 with every prime up to 300 gave 682 values and 0 primes.
- **The prime as the base:** n × p^(n−1) is divisible by p and bigger than p whenever n is at least 2 and n = 1 gives 1. The 15 primes up to 50 with every n up to 60 gave 0 primes.
- **Sums:** every term contains the base as a factor so every running total over primes is a multiple of the base. Sums in bases 2 and 3 and 5 and 7 and 10 gave 0 primes up to p = 1000.

## Pattern one: a decimal that spells the primes until twin primes fuse

Add up x^p over every prime p and take the power-rule derivative and plug in one tenth. Each prime p then lands as a block of digits that ends at decimal place p − 1 and the decimal reads 0.2 3 0 5 0 7 00 11 13 00 17 19 00 23 0000 29 31 and keeps spelling every prime cleanly up to 97.

The clean spelling breaks at 101 and 103. Each of those needs three decimal places and the two sit only two places apart so the shared place adds 1 + 1 and the decimal reads 10203. The pair 107 and 109 fuses the same way into 10809.

Two neighboring primes collide whenever the gap between them is smaller than the number of digits they have. Up through the four-digit primes only twin primes (gap 2) collide and the first five collisions were all twin pairs: 101 and 103 then 107 and 109 then 137 and 139 then 149 and 151 then 179 and 181. The derivative decimal therefore works as a twin-prime detector in that range.

## Pattern two: the remainder always hands back the prime

Take p × b^(p−1) and divide by p². The remainder was exactly p in all 16461 tested cases (bases 2 through 100 and primes up to 1000 wherever the base is not a multiple of the prime). A classic theorem explains the result because b^(p−1) leaves remainder 1 when divided by p so p times that number leaves remainder p when divided by p². The derivative of b^p therefore always carries its prime exponent in the remainder.

## Pattern three: base 2 minus 1 and the exponents 3 5 17 257

- **The hits:** p × 2^(p−1) − 1 was prime for p = 2 and 3 and 5 and 17 and 257 among the primes up to 1000. Four of those (3 and 5 and 17 and 257) are one more than a power of 2 whose exponent is itself a power of 2 (2 + 1 and 4 + 1 and 16 + 1 and 256 + 1).
- **Only prime n works:** a scan of every whole n up to 4000 found 23 hits. Among the n of the form 2^m + 1 the hits were exactly the n that are prime (2 and 3 and 5 and 17 and 257) while composite forms such as 9 and 33 and 65 and 129 all failed.
- **The binary picture:** for n = 2^m + 1 the number written in binary is a 1 then m zeros then 2^m ones. For n = 17 the number is 1 then 0000 then sixteen 1s.
- **Dodging small factors:** these numbers had no prime factor below 1000 in 5 of the 11 tested cases while the share for odd n overall is about 15% so the shape seems to dodge small factors more often. This page does not work out why.
- **Where the streak ends:** the next case n = 65537 has the factor 16267 so the streak stops there.
- **Plus 1 instead of minus 1:** p × 2^(p−1) + 1 was prime for p = 2 and 3 and 7 and 67.

## Pattern four: irrational bases split into two kinds

- **e and π act like random numbers:** rounding p × e^(p−1) gave primes at p = 2 (2e is about 5.44 which rounds to 5) and p = 29 against a random-number expectation of about 2.2. Rounding p × π^(p−1) gave a prime only at p = 5 (5π⁴ is about 487.05 which rounds to 487) against an expectation of about 2.0.
- **The square root of 2 is secretly whole:** for odd primes p − 1 is even so the square root of 2 raised to p − 1 is an exact power of 2. No rounding happens and the value keeps the factor p so the value is never prime. The only prime was at p = 2 where 2√2 is about 2.83 and rounds to 3.
- **The golden ratio is secretly whole too:** powers of the golden ratio land within a shrinking hair of the whole numbers 2 1 3 4 7 11 18 29 47 and onward where each number is the sum of the two before. Rounding p times the golden ratio raised to p − 1 gave exactly p times one of those whole numbers for every prime from 7 to 997 so none of those values can be prime.

## Sums with the prime as the base

The sum of n × 2^(n−1) for n from 1 to N collapses to (N − 1) × 2^N + 1 because the sum of the derivatives equals the derivative of the sum. That formula was prime for N = 2 and 3 and 7 and 27 and 51 and 55 and 81 among the N up to 600. The same sum with base 3 was prime for N = 2 and 5 and 9 and 134 and 185 and 541 and with base 5 for N = 2 and 9 and 10 and 37 while base 7 gave no primes up to N = 600.
