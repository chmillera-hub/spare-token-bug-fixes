# Adding and multiplying the stage fractions

> **About this page:** One AI model (Claude) wrote this page on 5 December 2026 after the author of this repository asked what happens when the new fractions at each stage of the circles and diamonds are added up or multiplied together and whether a sum of the stage products behaves like e = 1 + 1 + 1/2 + 1/6 and onward. The author guessed that the stage sums would grow forever and the stage products would shrink toward zero and both guesses held. The numbers were made with the program circles_and_diamonds.py in the folder boring-things/research-program-files/circles-diamonds-scripts with the printed results beside it. No other person has reviewed the page.

## Plain sums and products of each stage

- **Sums:** the fractions of each stage add up to exactly half the number of fractions in the stage so the totals go 0.5 then 1 then 2 then 4 then 8 for both circles and diamonds. Every fraction such as 1/3 has a mirror partner such as 2/3 and each mirror pair adds to exactly 1.
- **Products:** the stage 20 circle fractions multiplied together give about 10 to the power −180432 and the stage 20 diamonds give about 10 to the power −227695 so both crash toward zero.

## Tops and bottoms added separately give powers of 3 and 4

- **Circles:** the tops of each stage add to 1 then 3 then 9 then 27 then 81 and the bottoms add to 2 then 6 then 18 then 54 then 162 so both totals triple at every stage. Every fraction already on the line lends its top and bottom to the new fraction on its left and the new fraction on its right so each round reuses the existing totals twice on top of keeping them once.
- **Diamonds:** the tops add to 1 then 4 then 16 then 64 and the bottoms add to 2 then 8 then 32 then 128 so both totals quadruple at every stage. The number of diamonds doubles and the bottom number of each diamond also doubles.

## The typical factor settles on a fixed number

The typical factor of a stage is the single number that gives the same product when multiplied by itself once for every fraction in the stage.

- **Diamonds:** the typical factor settles on 0.367879 which is exactly 1 divided by e. The diamonds spread evenly across 0 to 1 and the average natural log of evenly spread numbers between 0 and 1 is exactly −1.
- **Circles:** the typical factor settles near 0.45275 (0.452746 by stage 20) which is bigger than the diamond number. The circles creep toward 0 slowly (1/2 then 1/3 then 1/4) while the diamonds race toward 0 (1/2 then 1/4 then 1/8) so the circles have fewer tiny factors dragging the product down. A quick check against simple formulas did not match 0.45275 to any known constant.

## Adding up the stage products

Each stage gets one number made by multiplying all of its new fractions together and those stage numbers are then added up.

- **Circles:** the stage numbers are 1/2 then 2/9 then 9/200 then 9/4802 then about 0.0000033 and the total settles on about 0.7690997279.
- **Diamonds:** the stage numbers are 1/2 then 3/16 then 105/4096 then about 0.00047 and the total settles on about 0.7136068779.
- **Why neither total is e:** the bottom numbers of e grow by one more whole-number factor at each step while the number of fractions in a circle or diamond stage doubles. Each stage product is roughly the previous product squared so the terms shrink far faster than the terms of e and both totals stop growing after about five stages. Starting each sum with an extra 1 the way e starts gives about 1.76910 and 1.71361.

## Pascal's triangle multiplied row by row

- **Row products:** multiplying the entries in each row of Pascal's triangle gives 1 then 1 then 2 then 9 then 96 then 2500 then 162000 and onward.
- **The e-like sum:** adding 1 over each row product gives 1 + 1 + 1/2 + 1/9 + 1/96 + 1/2500 and onward. The first three terms are exactly the first three terms of e and the later terms are smaller (9 against 6 and 96 against 24) so the sum settles on about 2.62193 which is a little below e at 2.71828.
- **The exact e pattern:** multiply each row product by the product two rows above it and divide by the square of the product in between. That ratio equals (1 + 1/n) multiplied by itself n times which is the compound-interest formula that closes in on e. The program measured 2 then 2.25 then 2.37 and 2.6916 at row 50 and confirmed the exact equality for every row up to 59.

So adding mostly gives growth patterns (doubling and tripling and quadrupling) while multiplying gives the hidden constants: e from Pascal's triangle and 1/e from the diamonds and 0.45275 from the circles.
