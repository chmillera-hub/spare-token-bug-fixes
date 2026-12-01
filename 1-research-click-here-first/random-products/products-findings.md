# Questions about multiplying random fractions again and again

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program products_checks.py in the folder boring-things/research-program-files/random-products-scripts and the printed results sit beside the program. The facts are standard probability and the page claims no new result. No other person has reviewed the page yet.

Every random number on this page sits between 0 and 1 with every value equally likely.

## If a coin decides which of two random numbers goes on top does the product stay near 1?

The product does not settle near 1. Each step multiplies by a ratio such as 0.3 divided by 0.8 or 0.8 divided by 0.3 and taking the natural log turns the product into a running total of up and down steps of random size. That running total is a random walk with no lean so the middle of all the outcomes stays at 1 while a typical outcome wanders farther and farther from 1 in both directions.

- After 100 steps the program found an average natural log of 0.049 across 20000 runs (no lean) and a spread of 14.08 which matches the square root of 2 × 100 = 14.14.
- Only 13.06% of the runs ended within a factor of 10 of 1 and 49.65% ended below 1.
- So after 100 steps a typical product sits near e to the power 14 (about 1.2 million) or near 1 divided by that number.

The spread grows like the square root of 2 × n because each step adds the natural log of one random number and takes away the natural log of another and each of those logs has a spread of 1.

## What if the smaller number always goes on top?

The smaller of two random numbers divided by the larger turns out to be a plain random number between 0 and 1. The program checked 400000 such ratios and found an average of 0.5006 with each tenth from 0 to 1 holding about 10% of the ratios. So the product becomes a product of plain random numbers and each factor takes about 1 away from the natural log on average which means the product shrinks like e to the power −n.

- After 100 steps the average natural log was −100.08 with a spread of 9.99 and the middle outcome was −99.74 which sits close to the formula −(n − 1/3) = −99.67.
- With the bigger number always on top everything runs in reverse: the average natural log after 100 steps was +100.04 so the product grows like e to the power n (about 2.69 × 10 to the power 43 after 100 steps).
- With whole numbers from 1 to 100 in place of random fractions and the smaller number on top the product loses 0.4148 decimal digits per step on average. Plain random fractions lose 0.4343 digits per step which is 1 divided by the natural log of 10.

## Does the product ever reach exactly zero or infinity?

In exact mathematics no finite number of steps reaches exactly 0 because every factor sits above 0 and no finite number of steps reaches infinity because every factor is finite. The product heads toward 0 (or toward infinity with the bigger number on top) without arriving. A computer is different because a 64-bit computer number runs out of room near 5 × 10 to the power −324 and then becomes exactly 0. In the program the smaller-on-top product hit exactly 0 after a middle value of 747 steps (the fewest was 651 and the most was 846 across 2000 runs).

## How fast is the shrinking compared with 1 over n squared?

The smaller-on-top product shrinks like e to the power −n which beats every power of n. After 100 steps e to the power −100 is about 3.7 × 10 to the power −44 while 1 divided by 100 squared is only 0.0001. The coin version grows or shrinks like e to the power of plus or minus the square root of 2 × n which is slower than e to the power n and still eventually faster than any power of n.

## Is the random product an infinite product that settles on a final value?

An infinite product settles on a final value only when the factors approach 1 fast enough. The random factors never approach 1 so the random products never settle.

- Multiplying 1 + 1/k for k from 1 to N gives exactly N + 1 (11 and then 101 and then 1001) so the product grows forever even though the factors approach 1.
- Multiplying 1 + 1/k² settles at sinh(pi) divided by pi = 3.676078 and the program reached 3.676041 at N = 100000.
- With a fair coin choosing 1 + 1/k or 1 − 1/k for each k from 2 upward the product settles on a final value that differs from run to run. One run read 0.7464 and 0.7223 and 0.7174 and 0.7186 at k = 1000 and 10000 and 100000 and one million. The random signs cancel the slow 1/k part and the leftover acts like 1/k² which settles.

## Which equations describe these random products?

- With a coin deciding the top the natural log of the product follows a bell curve centered at 0 with a spread of the square root of 2 × n so the product itself follows the shape called log-normal.
- With the smaller number on top the natural log of the product is minus a sum of n amounts that each average 1 so the natural log follows the shape called the gamma distribution with an average of −n and a spread of the square root of n. The middle product sits near e to the power −(n − 1/3).
