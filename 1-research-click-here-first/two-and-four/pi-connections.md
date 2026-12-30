# Connections between 2 and 4 and 16 and pi

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The question is the author's question and the answers are the chatbot's answers shortened. The numbers are measurements from the program pi_checks.py in the folder boring-things/research-program-files/two-and-four-scripts and the printed results sit beside the program. The mathematics is standard and the page claims no new result. The history (the ancient Egyptian rule and the year of the base 16 formula) and the zigzag puzzle are stated from memory. The companion page [connections.md](connections.md) in this folder covers 2 and 4 and 16 and e. No other person has reviewed the page yet.

## What ties pi to 2 and 4 and 16?

The biggest surprise: the fraction 256/81 that slides down toward e (the third step of (1 + 1/n) to the power (n + 1)) is also the value of pi written down in ancient Egypt.

## Circles and turns

- A full turn is 2 × pi and a quarter turn is pi/2 so halves and quarters of a turn give 2 and 4 their links to pi.
- The 4-step cycle of i (the square root of −1) is four quarter turns: e to the power (i × pi/2) equals i so i to the power 4 equals 1 because four quarter turns make one full turn.
- The surface of a sphere is 4 × pi × the radius squared which is exactly 4 flat circles of the same radius.
- A circle inside a square fills pi/4 = 78.5% of the square so 4 × the share of random dots landing inside the circle estimates pi.
- A staircase line that hugs a circle 1 unit wide keeps a total length of 4 however fine the steps get while the circle itself measures pi so a length can jump when a zigzag gets squeezed into a curve.
- The ancient Egyptian value of pi was 256/81 = 3.16049 from a rule that a circle 9 units wide has the same area as a square with sides of 8 units. The fraction 256/81 equals (4/3) to the power 4 which is the third fraction sliding down toward e and 256 = 16 × 16. The same fraction sits 0.0189 above pi and 0.4422 above e.

## Sums and products built with 2 and 4 and 16

- pi/4 = 1 − 1/3 + 1/5 − 1/7 + … and the signs follow remainders after dividing by 4: odd numbers with remainder 1 get a plus and odd numbers with remainder 3 get a minus. One million terms gave 3.1415917 after multiplying by 4.
- The signs have a reason. The number of ways to write a number as a sum of two squares (counting order and signs) equals 4 × (the count of divisors with remainder 1 after dividing by 4 − the count of divisors with remainder 3) and the program confirmed that rule for every number from 1 to 1000 (5 has 8 ways and 25 has 12 ways and 65 has 16 ways). On average a number has pi ways because the dots with x × x + y × y up to N fill a circle of area pi × N (the program counted 3.141549 × N dots at N = one million). Averaging the divisor rule gives 4 × (1 − 1/3 + 1/5 − …) = pi so the quarter pi sum and the primes that are sums of two squares grow out of the same counting.
- pi/2 = (4/3) × (16/15) × (36/35) × … where each factor is 4 × n × n divided by (4 × n × n − 1). One million factors gave 3.1415919 after multiplying by 2.
- An old formula for computing pi by hand reads pi = 16 × arctan(1/5) − 4 × arctan(1/239).
- pi in base 16 reads 3.243F6A8885A3… and a formula found in 1995 builds pi from powers of 1/16 with the numbers 4 and 2 inside: pi = the sum over k of (1/16 to the power k) × (4/(8k + 1) − 2/(8k + 4) − 1/(8k + 5) − 1/(8k + 6)). The formula lets anyone compute a single base 16 digit far out without computing the digits before it and each base 16 digit holds 4 binary digits.
- The sum of 1 over the squares 1 + 1/4 + 1/9 + 1/16 + … equals pi squared divided by 6 and the even squares give exactly one quarter of the total because 1 divided by (2k) squared equals 1/4 × 1 divided by k squared.

## pi on the same hill as 2 and 4 and e

- The x-th root of x makes a lopsided hill with the peak 1.44467 at e. 2 and 4 sit at the same height 1.41421 and pi sits on the right slope at 1.43962 between 4 and the peak. Since e sits at the top e to the power pi = 23.1407 beats pi to the power e = 22.4592.
- pi has a swap partner on the left slope at 2.3822 because 2.3822 to the power pi = pi to the power 2.3822 = 15.2862. That shared value sits between 16 (the shared value of 2 and 4) and e to the power e = 15.154 because pi sits between e and 4.
- The factorial of one half equals the square root of pi divided by 2 = 0.886227.
- n factorial is about the square root of (2 × pi × n) × (n/e) to the power n which puts 2 and pi and e in one formula: for 10 the estimate gives 3598696 against the true 3628800.

## Chance and the physical world

- A needle as long as the gap between parallel floor lines crosses a line with a chance of 2/pi = 63.66%.
- Two random whole numbers share no common factor with a chance of 6 divided by pi squared = 60.79%.
- A pendulum 1 meter long takes about 2.0064 seconds for a full back-and-forth swing because the swing time is 2 × pi × the square root of (length divided by gravity) and gravity of 9.81 sits close to pi squared = 9.87.

## Why do the links to pi feel different from the links to e?

e ties to 2 and 4 through growth because compound interest squeezes e between 2 and 4 and the later swapping pairs. pi ties to 2 and 4 through turning because a circle splits into 2 halves and 4 quarter turns and remainders after dividing by 4 decide how dots fall inside a circle. The Egyptian fraction 256/81 is the one spot where the two families touch.
