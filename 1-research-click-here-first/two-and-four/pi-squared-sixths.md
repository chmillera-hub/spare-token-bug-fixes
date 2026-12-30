# Questions about pi squared divided by 6

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program sixths_checks.py in the folder boring-things/research-program-files/two-and-four-scripts and the printed results sit beside the program. The mathematics is standard and the page claims no new result. The physics of very cold atoms and the 1978 result about the sum over cubes are stated from memory. The last three parts (pi squared over 8 times 4/3 and the gear picture and the factorials of the sine wave) answer later questions from the same day. The parts on the zeta function at −3 and at 3 and on the cycle of i and on pulling zeros apart answer still later questions and the wedge value 2.0008005 is a new measurement that the chatbot did not search for. The parts on the pull of the circle and on pi/6 and on a spectrum from pi²/6 to pi² answer later questions. The page about gravity and pi in the folder mobius-strip-picture-of-physics shows pi squared divided by 6 as the pull of an endless row of equal beads. No other person has reviewed the page yet.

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

## What does writing pi squared over 6 as pi squared over 8 × 4/3 say?

The rewrite splits every square into an odd family and an even family. The squares with odd sides 1 and 1/3 and 1/5 and so on fill pi squared over 8 = 1.2337. Every even square is an odd square shrunk by halving the side one or more times and each halving quarters the area so the whole collection equals the odd total × (1 + 1/4 + 1/16 + …) = the odd total × 4/3 and that 4/3 is the factor for the prime 2 in the prime product.

- pi squared over 8 × 4/3 = pi squared over 8 + pi squared over 24 so the added piece is a third of pi squared over 8 and not a second full pi squared over 8. That third is all the even squares together (sides 1/2 and 1/4 and 1/6 and so on) and the even squares make up exactly one quarter of the whole (the program measured 0.24999985 with one million terms).
- The layers go 1.2337 for the odd squares and then 0.3084 for the squares with sides 1/2 and 1/6 and 1/10 and then 0.0771 for sides 1/4 and 1/12 and 1/20 and then 0.0193. Each layer holds one quarter of the layer before and no square is counted twice because every whole number splits in one way into an odd part times a power of 2 (12 = 3 × 4 so the square with side 1/12 is the square with side 1/3 halved twice).
- pi squared over 8 is the area of a right triangle whose two short sides each measure pi/2 (a quarter turn) because (pi/2) × (pi/2) ÷ 2 = pi squared over 8.
- The odd squares are the recipe for a zigzag. A V shape repeating back and forth can be built from smooth waves turning at the odd speeds 1 and 3 and 5 with strengths 1 and 1/9 and 1/25 (times 4/pi) and at the bottom point of the V every wave lines up so the strengths have to add up to pi squared over 8. The program rebuilt the zigzag from 100000 waves and got 0.0000032 at the bottom point and 1.0000000 one unit away.
- Peeling off more primes lands on 8 and 9: all the squares give pi squared over 6 and removing the squares whose sides involve the prime 2 leaves pi squared over 8 and removing the prime 3 as well leaves pi squared over 9 = 1.0966 (the squares with sides 1 and 1/5 and 1/7 and 1/11 and so on). 6 = 2 × 3 while 8 = 2 cubed and 9 = 3 squared and 8 and 9 are the only two neighboring powers. The chatbot guesses the echo is a coincidence of small numbers. Peeling the prime 5 as well gives pi squared over 9 × 24/25 = 1.0528 with no clean bottom number. pi squared over 9 is the area of a square whose side is pi/3 (a sixth of a full turn).

## How do pi and the primes mesh like gears?

A written passage the author shared described the whole numbers as a circle unfolded to infinity and 6/pi² as the slice of a grid seen past the primes and called pi in the primes a hidden geometric gear. The gear picture can be made precise as two gear trains locked together by one axle.

- The first gear is a rolling circle. A wheel with a circumference of 1 rolling along the number line touches down with a chalk mark at 0 and 1 and 2 and every whole number so the whole numbers are the footprints of a turning circle. The sine wave records that turning and crosses zero at the footprints so the wave can be written as a product of factors (1 − x squared/n squared) and matching that product against the wave formula forces 1 + 1/4 + 1/9 + … to equal pi squared over 6. The pi is the wheel and the 6 is 1 × 2 × 3 from the cube term of the wave.
- The second gear train is the primes. The prime p acts as a gear with p teeth where a whole number lands on tooth 0 when p divides it and two random numbers both land on tooth 0 with a chance of 1/p². Gears whose tooth counts share no factor run through every combination of teeth before lining up again (a 2-tooth gear and a 3-tooth gear only both sit at tooth 0 again after 6 turns) so the prime gears act independently and the chances of not blocking multiply to 3/4 × 8/9 × 24/25 × … This never-sharing-a-factor idea is the same one that keeps a curve on a donut winding a power of 2 one way and a power of 3 the other as one single strand.
- The axle is the one-way splitting of every whole number into primes which makes the sum over the footprints of the rolling circle equal the product over the prime gears: pi squared over 6 = 1 ÷ (3/4 × 8/9 × 24/25 × …). Flipping gives 6/pi² as the chance that no prime gear blocks a pair of numbers.
- The orchard shows the same mesh: every tree is a visible tree stretched by a whole number and stretching by k spreads trees k² times thinner so the visible share is 6/pi². The program measured 60.793% on a grid 200000 trees wide and counted 1909776 visible trees inside a circle of radius 1000 against 6 × 1000² ÷ pi = 1909859.
- The gears mesh cleanly only in even dimensions. A flat orchard shows 6/pi² = 60.79% of the trees and an orchard filling a cube grid shows 83.19% which is 1 ÷ (1 + 1/8 + 1/27 + …) where 1 + 1/8 + 1/27 + … = 1.2020569 has no known formula with pi (as far as the chatbot knows a 1978 proof showed that the number is not a fraction while a link to pi is still unknown). A four-dimensional orchard shows 90/pi⁴ = 92.39% so pi returns. The footprints of the rolling circle sit in pairs at +n and −n so the sine product holds only x squared and x to the fourth and so on which lets the gear reach the sums over even powers and leaves the odd powers out of reach.

## Why does the cube term of the sine wave carry 1 × 2 × 3 and do the factorials go higher?

The factorials go higher: the sine wave is y − y³/(1 × 2 × 3) + y⁵/(1 × 2 × 3 × 4 × 5) − y⁷/(1 × 2 × … × 7) + … and every odd power gets its own factorial.

- The sine wave starts at 0 with a slope of 1 and the slope of the slope starts at 0 and the third slope (the slope of the slope of the slope) starts at −1 as the curve bends back down. Taking slopes of y³ three times turns y³ into 3y² and then 6y and then 6 = 1 × 2 × 3 because each slope step pulls the power down in front as a multiplier. So the cube term has to be −y³/6 to match the third slope of −1 and five slope steps build 1 × 2 × 3 × 4 × 5 = 120 for the fifth power term y⁵/120. The program added the terms at y = 1 and got 1 and then 0.833333 and 0.841667 and 0.841468 and 0.841471 which lands on the sine of 1 = 0.841471.
- Each factorial sets one even sum. The x squared spot uses the factorial of 3 and gives 1 + 1/4 + 1/9 + … = pi squared over 6 = 1.6449. The x to the fourth spot uses the factorial of 5 = 120 and gives 1 + 1/16 + 1/81 + … = (pi squared over 6) squared − 2 × pi⁴/120 = pi⁴/36 − pi⁴/60 = pi⁴/90 = 1.0823. The factorial of 7 = 5040 leads to the sum over sixth powers = pi⁶/945 = 1.0173 and the pattern continues with pi⁸/9450 = 1.0041 and pi¹⁰/93555 = 1.0010. The program confirmed all five with one million terms.
- The fractions 1/6 and −1/30 and 1/42 and −1/30 and 5/66 that sit inside the formulas for adding up powers such as 1² + 2² + 3² + … build these sums: each even sum equals the size of the matching fraction × (2 × pi) to the power of the even number ÷ (2 × the factorial of that even number). (1/6) × (2pi)² ÷ (2 × 2) = pi squared over 6 and (1/30) × (2pi)⁴ ÷ (2 × 24) = pi⁴/90 and (1/42) × (2pi)⁶ ÷ (2 × 720) = pi⁶/945. So the 6 in pi squared over 6 is the same 6 that sits under the formulas for adding powers and the famous −1/12 equals −(1/6) ÷ 2.
- The zeros of the wave sit in pairs at +n and −n so the product holds only even powers of x and each factorial lands on an even sum. The sum over the cubes 1 + 1/8 + 1/27 + … = 1.2020569 gets no factorial match and no known formula with pi.

## How are the zeta function at −3 and at 3 related?

The zeta function at −3 and at 3 are not mirror partners. The mirror rule ties the zeta function at each number s to the zeta function at 1 − s (the same rule that ties pi squared over 6 to −1/12) so −3 pairs with 4 and the zeta value 1/120 at −3 is the reflection of pi⁴/90 at 4. The partner of 3 is −2 and the mirror rule multiplies the zeta value at 3 by a wave factor that is exactly 0 at 3 so the reflection of 1.2020569 is 0 with no trace of 1.2020569 left:

- 2 and −1: pi squared over 6 reflects to −1/12.
- 4 and −3: pi⁴/90 reflects to 1/120.
- 6 and −5: pi⁶/945 reflects to −1/252.
- 3 and −2: 1.2020569 reflects to 0.
- 5 and −4: 1.0369278 reflects to 0.

The even steps get clean formulas with pi because their mirror images are plain fractions while the odd steps get no formula because their mirror images are blank zeros. The value at 3 is still precise (1.2020569031…) and as far as the chatbot knows a 1978 proof showed the value is not a fraction while nobody knows whether the value divided by pi cubed (0.0387681796) is a fraction. The value at 3 also shows up in a grid of trees because 1 divided by 1.2020569 = 83.19% is the share of trees seen from a tree spot inside a cube-shaped grid of trees.

## Do the odd zeta steps follow the cycle of i?

The odd zeta steps do follow the cycle of i. i to an even power lands on a plain number (i² = −1 and i⁴ = 1 and i⁶ = −1) while i to an odd power leaves a leftover i (i³ = −i and i⁵ = i). The wave factor in the mirror rule is exactly the part of i to the power s with no i in it so the wave factor is 1 or −1 at even steps and 0 at odd steps and the leftover i is what blanks the reflections at 3 and 5 and 7. The same split shows up on the number line because −1 = i² so 1 divided by (−n) to an odd power cancels 1 divided by n to that power in sums that run both ways along the number line.

A grid of trees follows the same cycle. A quarter turn multiplies every tree's position (written as across + up × i) by i and leaves the square grid unchanged so the sum of 1 divided by (tree position) to the power k equals itself times i to the power k and survives only when i to the power k is exactly 1. Within 300 steps the program found 3.1512 for the 4th power and 4.2558 for the 8th power and 3.9388 for the 12th power and 0 for the 3rd and 5th and 6th and 10th powers. The 6th power sum vanishes on the square grid even though i⁶ = −1 is a plain number because a square grid needs the full trip back to 1. The special function behind 640320³ + 744 on the page [heegner-questions.md](../prime-richness/heegner-questions.md) equals 1728 × A³ ÷ (A³ − B²) where A is built from the 4th power sum and B from the 6th power sum so the vanishing 6th power sum makes the special function exactly 1728 on the square grid. A triangle grid stays the same under a sixth turn so there the 6th power sum survives (5.8630) and the 4th power sum vanishes which makes the special function 0.

## Can a zero be pulled apart into something minus something?

Both kinds of zero above can be pulled apart into two equal piles that cancel.

- In the square grid the 6th power sum splits into the trees in the east and west wedges (+2.0008005) and the trees in the north and south wedges (−2.0008005) because a quarter turn swaps the two wedges and flips the sign. The 2 is the two nearest trees (one step east and one step west each add 1) and the 0.0008005 is what remains of +0.0350 from farther trees straight east or west and −0.0342 from slanted trees. The program got 2.000800496 within 300 steps and within 1000 steps and the chatbot does not know a short formula for the number. The nearest four trees alone give 1 + 1 − 1 − 1 = 0 and the four diagonal trees give leftover-i pieces i/8 + i/8 − i/8 − i/8 = 0 because each diagonal tree sits the square root of 2 away and the square root of 2 to the 6th power is 8.
- The zeta zero at −2 splits into the odd squares 1 + 9 + 25 + … minus the even squares 4 + 16 + 36 + … with each term damped by a number like 0.99 to the power n so the piles stay finite. At damping 0.99 the odd pile is 985050.0006 and the even pile is 985049.9994 and at damping 0.999 both piles are about 998500500 with a difference of 0.000125. The difference shrinks to zero from the positive side at about one eighth of the gap between the damping number and 1. The odd pile minus the even pile equals the whole sum minus twice the even pile which is (1 − 8) times the whole sum because the even numbers are the whole numbers doubled and doubling inside a square multiplies by 4 (so twice the even pile is 8 times the whole sum). So the zeta value at −2 is 0 divided by −7 = 0.
- The same split gives the other values: the first powers settle at 1/4 and 1/4 divided by (1 − 4) = −1/12 and the cubes settle at −1/8 and −1/8 divided by (1 − 16) = 1/120.

## How does the pull of the circle build the 1 × 2 × 3?

A point traveling around a circle at a steady speed draws the sine wave with its height. At first the height grows like the straight line x and the circle keeps pulling the point back toward the center with a pull equal to the height. Each layer of adding up divides by the next whole number:

- The pull grows like the line x (x ÷ 1).
- The speed lost adds up the pull which makes a triangle that is half a square (x² ÷ 2).
- The height lost adds up the speed lost which makes a corner pyramid equal to the base triangle times the height divided by 3 (x³ ÷ 2 ÷ 3 = x³ ÷ 6). Random sampling put the corner pyramid with three edges of length 1 at 0.1667 of the cube which is 1/6.

So the sine wave sags below the line x by about x³ ÷ (1 × 2 × 3). At x = 0.5 the gap is 0.02057 against 0.02083 and at x = 1 the gap is 0.15853 against 0.16667 and the next piece x⁵ ÷ 120 = x⁵ ÷ (1 × 2 × 3 × 4 × 5) brings the estimate to 0.15833. The sine wave also touches zero at every multiple of pi which lets the wave be written as (1 − x²/pi²) × (1 − x²/4pi²) × … and matching the x² piece of that product with the sag forces 1 + 1/4 + 1/9 + … = pi²/6. [sine-six-animation.html](sine-six-animation.html) in this folder steps through the picture.

## What is the source of the pi/6 inside pi × pi/6?

In the sine wave the two pi's travel together because the wave touches zero every pi steps and the formula for pi²/6 uses the squared distance to each zero while the 6 arrives separately as 1 × 2 × 3. The number pi/6 on its own still has meanings that touch pi²/6:

- pi/6 is the 30 degree angle whose sine is exactly 1/2. The middle numbers of Pascal's triangle (2 and 6 and 20 and 70 and 252) build the square of that angle: 1/(1 × 2) + 1/(4 × 6) + 1/(9 × 20) + 1/(16 × 70) + … = 0.548311 = 2 × (pi/6)². Three times that sum is 1.644934 = pi²/6 so 1 + 1/4 + 1/9 + … = 6 × (pi/6)². The Pascal version closes in much faster because the middle numbers of Pascal's triangle roughly quadruple at each step: after 4 terms the plain sum reaches 1.4236 while 3 × the Pascal sum already reaches 1.6443.
- A ball that just fits in a cube fills pi/6 = 52.36% of the cube so pi²/6 = pi × (the share of a cube filled by its ball). The chatbot knows no reason for pi²/6 to grow from that ball and treats the split as a lookalike. The page [ball-findings.md](ball-findings.md) explains the source of the 6 in pi/6 for the ball (6 = 2 × 3 from the three dimensions).
- In an endless row of lamps one step apart a spot one sixth of the way between two lamps receives pi² ÷ (the sine of pi/6)² = pi² ÷ (1/2)² = 4 × pi² = 39.48 units of light which is four times the light at the halfway spot.

## Is there a spectrum from pi²/6 to pi²?

An endless row of lamps one step apart walks from pi²/6 to pi² in three stops which turns the second pi in pi × (pi/6) into pi/3 and then into pi:

- Standing on a lamp spot (that lamp removed) and counting only the lamps on one side gives 1 + 1/4 + 1/9 + … = pi²/6 = 1.645.
- Counting both sides doubles the light to pi²/3 = 3.290 because the other side is a mirror copy.
- Sliding to the spot halfway between two lamps puts every lamp at a half-odd distance (1/2 and 3/2 and 5/2 and so on) so each side gives 4 × (1 + 1/9 + 1/25 + …) = 4 × pi²/8 = pi²/2 and both sides give exactly pi² = 9.8696.

At a fraction f of the way between two lamps the light is pi² ÷ (the sine of pi × f)² which falls to its lowest value of exactly pi² at the halfway spot because the sine reaches its top value of 1 at a half turn. So pi² is the floor of the whole row.

The grid of trees runs a spectrum the other way. The light from all lamps divided by the light from lamps in view is pi²/6 at a tree spot and pi²/8 at the middle of a square and pi²/8.44 at thirds and pi²/8.89 at quarters and pi²/9.36 at sixths and pi²/9.62 at twelfths and pi²/9.79 at thirtieths. The bottom number climbs toward pi² as fewer lines of trees pass through the spot and at a spot off every line the ratio reaches pi²/pi² = 1 because every lamp is in view.
