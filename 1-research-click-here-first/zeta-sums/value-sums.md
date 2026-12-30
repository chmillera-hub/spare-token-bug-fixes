# Adding up all the zeta values

> **About this page:** One AI model (Claude) wrote this page on 5 December 2026 after the author of this repository asked what value is reached by adding up all of the Riemann zeta function values. The identities on this page are known results in number theory and the numbers were rechecked with the program value_sums.py in the folder boring-things/research-program-files/zeta-sums-scripts with the printed results in value_sums_output.txt beside it. No other person has reviewed the page.

## The short answer

Adding the values themselves (zeta(2) + zeta(3) + zeta(4) and onward) grows forever because every value is a little more than 1. Subtracting 1 from each value first leaves pieces that add up to exactly 1.

## What the computer measured

- **The leftovers:** zeta(2) is about 1.645 and zeta(3) is about 1.202 so the leftovers start at about 0.645 and 0.202. The running total of the leftovers reached 0.999 by zeta(10) and the whole infinite sum came out to 1.0 to twenty digits.
- **The plain values:** adding zeta(2) through zeta(100) gave 100.0 and adding zeta(2) through zeta(1000) gave 1000.0. Adding zeta(2) through zeta(N) means N − 1 ones plus leftovers that total nearly 1 so the plain sum lands almost exactly on N.
- **Why the list starts at 2:** zeta(1) is the sum 1 + 1/2 + 1/3 + 1/4 and onward which grows without end so zeta(1) has no finite value to add.

## Why the leftovers add to exactly 1

- **Writing out the leftovers:** each leftover zeta(n) − 1 equals 1/2ⁿ + 1/3ⁿ + 1/4ⁿ and onward. Picture all of the leftover rows stacked on top of each other.
- **Adding down the columns:** the column for 2 holds 1/4 + 1/8 + 1/16 and onward which adds to 1/2. The column for 3 holds 1/9 + 1/27 + 1/81 and onward which adds to 1/6. The column for any whole number k adds to 1/(k − 1) − 1/k.
- **Everything cancels:** the column totals become (1 − 1/2) + (1/2 − 1/3) + (1/3 − 1/4) and onward so every fraction cancels the next one and only the very first 1 is left. Mathematicians call this kind of sum telescoping because the sum collapses like a folding telescope.

## Related sums that land on clean numbers

- **Even and odd:** the leftovers of the even values zeta(2) + zeta(4) + zeta(6) add to exactly 3/4 and the leftovers of the odd values zeta(3) + zeta(5) + zeta(7) add to exactly 1/4 which together make the full 1.
- **Alternating signs:** flipping the sign of every other leftover gives exactly 1/2.
- **Dividing by n:** dividing each leftover by its own n before adding gives 1 − 0.5772 where 0.5772 is the constant that measures how far the sum 1 + 1/2 + 1/3 drifts from the natural log.
- **The first value:** zeta(2) equals π²/6 which is the flipped version of 6/π². The number 6/π² measures how often two random whole numbers share no common factor.
