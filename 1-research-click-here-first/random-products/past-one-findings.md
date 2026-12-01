# Questions about adding random numbers until the total passes 1

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program past_one_checks.py in the folder boring-things/research-program-files/random-products-scripts and the printed results sit beside the program. The facts are standard probability and the page claims no new result. No other person has reviewed the page yet.

Every random number on this page sits between 0 and 1 with every value equally likely.

## How many random numbers does it take on average for the total to reach 1 or more?

It takes e = 2.71828 numbers on average. The chance that the first n numbers still add up to less than 1 is exactly 1 divided by n! because the region where n numbers add up to less than 1 is a corner piece that takes up 1 part in n! of the full cube of possible values. The average count adds up those chances: 1 + 1 + 1/2 + 1/6 + 1/24 + … which is the series for e. The program ran one million trials and found an average count of 2.717034.

## What is the chance of needing exactly n numbers?

The chance of needing exactly n numbers is (n − 1) divided by n!. The program's shares from one million trials sit beside each formula value:

- 2 numbers: 1/2 (program 0.500467)
- 3 numbers: 1/3 (program 0.333465)
- 4 numbers: 1/8 (program 0.124517)
- 5 numbers: 1/30 (program 0.033289)
- 6 numbers: 1/144 (program 0.006854)
- 7 numbers: 1/840 (program 0.001219)

## Is the chance of needing six numbers the natural log of 2?

The chance of needing six numbers is 5/720 = 1/144 = 0.006944 which reads as 0.6944% and the natural log of 2 is 0.693147. The two agree only in the first two digits (0.69) so the match is a coincidence of digits and not a hidden link.

## How big is the total when the total first passes 1?

The final total averages e divided by 2 = 1.35914 and the program found 1.35959. Each random number averages 1/2 and the average count is e so the average total is e × 1/2. That shortcut works because the choice to stop depends only on the numbers already drawn and never peeks at the next number.
