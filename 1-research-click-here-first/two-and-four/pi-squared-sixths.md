# Questions about pi squared divided by 6

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program sixths_checks.py in the folder boring-things/research-program-files/two-and-four-scripts and the printed results sit beside the program. The mathematics is standard and the page claims no new result. The physics of very cold atoms is stated from memory. The page about gravity and pi in the folder mobius-strip-picture-of-physics shows pi squared divided by 6 as the pull of an endless row of equal beads. No other person has reviewed the page yet.

## How does pi squared divided by 6 connect to the primes and to a square cut into six pieces?

The picture of a square cut into six pieces holds exactly. Squares with sides 1 and 1/2 and 1/3 and 1/4 and so on have areas 1 and 1/4 and 1/9 and 1/16 and all of them together cover pi squared divided by 6 = 1.6449. A square with side pi has area pi squared = 9.8696 so cutting that square into 6 equal pieces gives pieces of 1.6449 each and all the shrinking squares together match one of those six pieces in area (the square shapes would not tile the piece perfectly).

The primes enter through the flipped number 6 divided by pi squared:

- Pick two random whole numbers. The chance that both are divisible by 2 is 1/4 so the chance that 2 does not divide both is 3/4 and for 3 the chance is 1 − 1/9 = 8/9. Every prime p gives 1 − 1/p squared and the primes act independently so the chance that no prime divides both numbers is 3/4 × 8/9 × 24/25 × 48/49 × … = 6 divided by pi squared = 60.79%. Flipping that product upside down gives the prime product for pi squared divided by 6.
- Picture trees planted at every point of a square grid while a person stands at one corner. The person sees the tree that sits x steps across and y steps up only when x and y share no factor because a shared factor puts another tree exactly in the line of sight in front. In a 2000 by 2000 orchard the program found 60.83% of the trees visible against 6 divided by pi squared = 60.79%.
- The same 60.79% holds for whole numbers with no repeated prime factor (30 = 2 × 3 × 5 counts while 12 = 2 × 2 × 3 does not) and the program counted 60.79% among the numbers up to one million.

## Where does the 6 grow from?

The sine wave stretched by pi crosses zero at every whole number so the sine wave can be written as a product with one factor (1 − x squared/n squared) for each whole number n. The sine wave also has the formula sine of y = y − y cubed/6 + … and matching the two forms makes the sum of 1/n squared equal pi squared divided by 6. The 6 is 1 × 2 × 3 (the factorial of 3 that sits under the cube term of the sine wave) and the pi squared grows from the zeros sitting at pi times each whole number. The program checked the matching at a tiny x and got 1.644934.

A circle with area pi squared divided by 6 has a radius of the square root of (pi/6) = 0.7236 and a circle with area pi squared has a radius of the square root of pi = 1.7725 which also equals the total area under the bell curve e to the power (−x squared). The chatbot knows of no special meaning for the circle with area pi squared divided by 6 itself while the square cut in six and the orchard carry the prime meaning.

## How do the zeta function at 3/2 and at 1/2 relate to 3/2 and to 4/3 × 9/8?

The zeta function at a power s means 1 + 1/2 to the power s + 1/3 to the power s + … and at the power 2 the sum gives pi squared divided by 6.

- The first two factors of the prime product at the power 2 are 4/3 (from the prime 2) and 9/8 (from the prime 3) and the two multiply to exactly 3/2 because 4 × 9 = 36 and 3 × 8 = 24. That 3/2 is the running product after the first two primes and not the zeta function at the power 3/2 so the two share the number 3/2 by small-number luck.
- The zeta function at 3/2 is 1 + 1/2.828 + 1/5.196 + 1/8 + … = 2.6124 where 2 to the power 1.5 = 2.828 is the multiplying middle of 2 and 4. The prime product climbs slowly: 1.5469 after the prime 2 and 1.9156 after 3 and 2.1037 after 5 and 2.5933 after the primes below 1000 and 2.6120 after the primes below one million. As far as the chatbot knows 2.612 sets the point where a cloud of very cold atoms of a certain kind piles into one shared lowest energy state (2.612 atoms per cube whose side is the quantum wavelength of the atoms).
- The plain sum at 1/2 (1 + 1/√2 + 1/√3 + …) grows forever: 5.021 after 10 terms and 18.59 after 100 terms and 198.5 after 10000 terms. The value −1.4604 for the zeta function at 1/2 grows out of the mirror rule which extends the zeta function to every power by connecting the value at s to the value at 1 − s. The mirror line sits at 1/2 because 1/2 is the only point that lands on itself and the zeros on the page half-dial-questions.md in the folder prime-richness sit on that line.
- The mirror rule ties 3/2 to −1/2: the zeta function at −1/2 equals −(the zeta function at 3/2) divided by (4 × pi) = −0.20789 where 4 × pi is the surface of a sphere and the mirror step uses the factorial of one half = the square root of pi divided by 2 = 0.88623.
- The mirror rule ties 2 to −1: the zeta function at −1 equals −(pi squared/6) divided by (2 × pi squared) = −1/12 so the famous −1/12 attached to 1 + 2 + 3 + … is the mirror image of pi squared divided by 6 through the line at 1/2.

## How many terms of 1 + 1/4 + 1/9 + … fill each sixth?

The whole sum fills only one of the six pieces of the square with side pi and fills that piece completely only after infinitely many terms. Inside that piece (area 1.6449) each sixth has area 0.2742:

- The first square (area 1) fills the first three sixths at once and part of the fourth.
- The second square (area 1/4) finishes the fourth sixth because the running total reaches 1.25 against 1.0966 needed.
- The third and fourth squares finish the fifth sixth because the running total reaches 1.4236 against 1.3708 needed.
- The last sixth never fills completely: the piece is 90% full after 6 terms and 99% full after 61 terms and 99.9% full after 608 terms. After n terms the empty part is about 1/n because the squares after term n add up close to the area under the curve 1/x squared from n outward which is exactly 1/n.

Squares with six times the area (side 2.449/n) fill all six pieces with the same rhythm: the first square (area 6) covers 3.65 pieces and the second square finishes the fourth piece and the third and fourth squares finish the fifth piece. The sixth piece is 19.27% full after 4 terms and 65.29% after 10 terms and 96.37% after 100 terms and 99.64% after 1000 terms because the empty part is about 6/n.

Squares with sides 2 and 2/3 and 2/5 and 2/7 and so on (2 divided by each odd number) with each square used twice fill the whole square with side pi exactly: 2 × (4 + 4/9 + 4/25 + …) = pi squared = 9.8696.
