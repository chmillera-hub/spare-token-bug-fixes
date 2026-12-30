# Questions about seeing trees and lamps in a grid

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program orchard_checks.py in the folder boring-things/research-program-files/two-and-four-scripts and the printed results sit beside the program. The rule for the share of visible trees from a spot that sits a fraction of the way between trees was worked out in the chat and checked against measurements and the chatbot did not search for whether the rule is already published. The facts about real tree trunks and about the dark night sky are stated from memory. The last part (1 + 1/2 + 1/3 + … as lamps) answers a later question from the same day. The parts on how the count of visible trees grows and on the best tree spot in a square grid and on the gap between the best spot and the center also answer later questions from the same day and the chatbot did not search for whether the best spot pattern is already published. The part on the trees inside 640320³ + 744 answers a later question from the same day. The parts on pi² in the lamp light and the brightest tree spot and gravity and the drum skin answer still later questions and the shortfall of 3.581 and the ladder of estimates are new measurements that the chatbot did not search for. [orchard-program.html](orchard-program.html) in this folder draws the grid and lets a visitor pick a spot and a grid size. No other person has reviewed the page yet.

Picture a tree (or a lamp) at every whole-number point of a flat grid and a person standing somewhere in the grid. A tree hides when the person and a closer tree and the tree itself sit on one straight line.

## Is the closest tree on each line of sight a prime?

The closest tree on a line of sight usually does not sit at a prime. Seen from a tree spot the first tree on a line is the tree whose two counts share no factor so the tree 4 across and 9 up is visible even though neither 4 nor 9 is prime (4 = 2 × 2 and 9 = 3 × 3 share no prime). Primes show up in two other places:

- The reason a tree hides is always a prime that divides both counts. The tree 2 across and 3 up blocks the tree 4 across and 6 up (both counts divisible by 2) and the tree 6 across and 9 up (both counts divisible by 3). To find the tree that blocks a hidden tree divide both counts by the biggest factor that the counts share: the tree 12 across and 18 up shares the factor 6 so the tree 2 across and 3 up blocks it and 5 trees stand in front of it on that line.
- Rows at prime distances are the clearest rows. In a row at a prime height every tree is visible apart from the trees at multiples of that prime across: row 7 shows 6 of its first 7 trees (86%) and row 11 shows 10 of its first 11 (91%). Rows built from many small primes are the most blocked: row 6 shows 2 of 6 (33%) and row 30 shows 8 of 30 (27%) and row 210 shows 48 of 210 (23%) and row 2310 shows 480 of 2310 (21%).

## What does the pattern look like from the center of the grid?

- A plus sign and an X through the person stay empty apart from the nearest tree in each of the eight directions because every tree farther out on a straight row or a diagonal hides behind the nearest one.
- Along any simple slope such as 1 up for every 2 across the first tree is visible and every later tree on that line is hidden so the hidden trees line up into faint streets that all point back at the person.
- Rows at a prime distance from the person look almost full while rows at 6 or 12 look lacy.
- The pattern repeats eight times around the person because flipping left for right or up for down or swapping across for up never changes whether two counts share a factor.
- In a 25 by 25 grid the person sees 368 of 624 trees (59.0%) and the share settles toward 6/pi² = 60.8% as the grid grows.

## Where should a person stand to see the most trees?

Standing exactly on a tree spot (with that tree removed) is the worst place and a spot off every line through two trees sees every tree. The program measured these shares within 300 steps of each spot:

- On a tree spot: 60.8% which is 6/pi².
- In the middle of a square or in the middle of the gap between two neighboring trees: 81.1% which is 8/pi².
- A third of the way in: 85.5%.
- A quarter of the way in on both sides: 90.1%.
- Fifths: 90.2%.
- A sixth of the way in on both sides: 94.8%.
- Sevenths: 92.6% and tenths: 96.6% and twelfths: 97.5% and thirtieths: 99.2%.
- A spot whose offsets have huge prime bottom numbers (such as 1/1009 across and 2/1013 up): 100% of the trees within 150 steps.

From the middle of a square every tree sits a half-odd number of steps away in each direction (doubling the distances gives two odd numbers) so the prime 2 can never hide anything and only the odd primes hide trees. The visible share becomes 6/pi² ÷ 3/4 = 8/pi² which is the flipped form of the sum of the odd squares 1 + 1/9 + 1/25 + … = pi²/8.

A tree hides behind another only when the person and both trees sit on one straight line. Every line through two trees has a slope that is a simple fraction such as 2/3 so a person standing at offsets that no fraction slope can join to a tree spot (for example the square root of 2 across and the square root of 3 up) has no line through two trees and sees every tree. Almost every spot in the grid is such a spot. Real trunks have width and as far as the chatbot knows an endless orchard of trunks with radius r blocks every line of sight within a distance of roughly 1 divided by r so with real trees the view ends at a finite distance from any spot.

## What is the source of each percentage?

- On a tree spot a tree hides exactly when some prime divides both counts. The chance that a prime p divides both counts is 1/p² so the chance that no prime does is (1 − 1/4) × (1 − 1/9) × (1 − 1/25) × … = 6/pi². Another way to see the same number: every tree is a visible tree stretched by a whole number k and stretching by k spreads the trees k² times thinner so all the trees equal the visible trees × (1 + 1/4 + 1/9 + …) which forces the visible share to be 1 ÷ (pi²/6).
- From a spot that sits a fraction with bottom number d of the way between trees the grid points on each line of sight sit at evenly spaced steps and only some steps land on a real tree so the first real tree on a line can sit at the 1st or 2nd step or any step up to d − 1. A tree whose shared factor is smaller than d still counts as first on its line.
- The rule: visible share = 6/pi² × (1 + 1/2² + … + 1/(d − 1)² skipping any number that shares a prime with d) ÷ (the product of (1 − 1/p²) over the primes p that divide d). Halves give 6/pi² × 1 ÷ 3/4 = 8/pi² = 81.06% and thirds give 6/pi² × (1 + 1/4) ÷ 8/9 = 135/(16 × pi²) = 85.49% and quarters give 6/pi² × (1 + 1/9) ÷ 3/4 = 80/(9 × pi²) = 90.06% and sixths give 6/pi² × (1 + 1/25) ÷ (3/4 × 8/9) = 234/(25 × pi²) = 94.84%. The program matched the rule to within 0.0001 for every spot it measured.
- Every percentage is a fraction times 1/pi² and no e appears because nothing grows by compounding. As d grows the starting piece of the squares sum approaches pi²/6 and cancels the 6/pi² in front so the share climbs toward 100%.
- A spot at sixths (94.8%) beats a spot at sevenths (92.6%) even though 7 is bigger than 6 because the primes 2 and 3 can never hide anything from a sixths spot while from a sevenths spot the primes 2 and 3 still hide trees. This mirrors the rows: prime rows are the clearest rows while the primes inside the position of the person lose their power to block.

## Does the count of visible trees grow predictably with the grid?

The count grows predictably in the long run and wobbles a little along the way. With the person in the middle of a square grid of N by N trees the count settles toward 6/pi² × the number of trees when N is odd (the person stands on the middle tree spot with that tree removed) and toward 8/pi² × the number of trees when N is even (the person stands in the middle of the middle square). The program counted these:

- 11 by 11: 80 of 120 trees visible while the rule predicts 73.
- 21 by 21: 256 of 440 trees visible while the rule predicts 267.
- 101 by 101: 6192 of 10200 trees visible while the rule predicts 6201.
- 1001 by 1001: 608928 of 1002000 trees visible while the rule predicts 609143 so the miss is 0.02% of the trees.
- 4000 by 4000: 12965164 of 16000000 trees visible while the rule predicts 12969112 so the miss is 0.025% of the trees.
- 4001 by 4001: 9732704 of 16008000 trees visible while the rule predicts 9731697 so the miss is 0.006% of the trees.

The miss as a share of the trees shrinks as the grid grows because the miss counted in trees grows much more slowly than the number of trees. Doubling the side roughly multiplies the visible count by 4 because the number of trees multiplies by 4 and the visible share stays near the same fraction. The miss jumps between too many and too few from one size to the next because whether the trees near the edge share a factor with the distance from the person depends on the exact side length.

## Which tree spot in a square grid sees the most trees?

In a square grid with a person standing on a tree spot (with that tree removed) the center is often not the best spot. The program checked every tree spot in every square grid from 2 by 2 to 61 by 61 and these are some of the results:

- 7 by 7: the best spots see 34 trees and sit where the distances to each pair of facing walls are 1 and 5 steps or 3 and 3 steps while the center sees 32.
- 11 by 11: the best spots see 80 trees and the center ties for best with spots at 1 and 9 steps or 3 and 7 steps.
- 21 by 21: the best spots see 282 trees at 1 and 19 steps or 7 and 13 steps while the center sees 256.
- 41 by 41: the best spots see 1050 trees at 11 and 29 steps or 17 and 23 steps while the center sees 1024.
- 61 by 61: the best spots see 2311 trees at 13 and 47 steps or 19 and 41 steps while the center sees 2224.

The two distances to a pair of facing walls always add up to the side minus 1. In every odd grid from 5 by 5 to 61 by 61 each best wall distance is 1 or a prime apart from tied best spots at 9 steps (9 = 3 × 3) in the 11 by 11 and 23 by 23 and 29 by 29 grids. The center ties for best in the 11 and 23 and 27 and 35 and 39 and 47 and 59 grids where the steps from the center to a wall are the primes 5 and 11 and 13 and 17 and 19 and 23 and 29 while the primes 2 and 3 and 7 give no tie (the 5 by 5 and 7 by 7 and 15 by 15 grids). In an even grid the two wall distances add up to an odd number so one distance must be even and the middle of the grid sits between four trees where the prime 2 can never hide a tree. The middle between four trees sees more trees than every tree spot in every even grid from 2 by 2 to 60 by 60 apart from a tie in the 4 by 4 grid. These patterns were found by measurement and the chatbot has no proof and no reason for the prime pattern. The Best spot finder mode in [orchard-program.html](orchard-program.html) shows a best tree spot and the middle side by side for every grid size from 2 by 2 to 41 by 41.

## What happens to the gap between the best spot and the center as the grid grows?

In odd grids the share seen from the best tree spot and the share seen from the center tree spot both settle toward 6/pi² = 60.79% so the gap as a share of the trees shrinks toward 0: 5.9% of the trees in the 21 by 21 grid and 0.96% in the 101 by 101 grid and 0.13% in the 1001 by 1001 grid and 0.066% in the 2001 by 2001 grid. The gap counted in trees still grows (26 trees at 21 by 21 and 1346 at 1001 by 1001 and 2642 at 2001 by 2001) with wobbles along the way but the number of trees grows with the side squared which is much faster. Both shares settle at 6/pi² because from any tree spot a tree hides exactly when the two distances share a prime and as far as the chatbot knows the share of distance pairs that share no prime in a big block is 6/pi² wherever the block sits.

In even grids the middle between four trees settles toward 8/pi² = 81.06% while the best tree spot still settles toward 6/pi² so the gap settles toward 8/pi² − 6/pi² = 2/pi² = 20.26% of the trees: 20.34% at 20 by 20 and 19.02% at 100 by 100 and 20.21% at 1000 by 1000 and 20.25% at 2000 by 2000.

## What is the total brightness if the trees are lamps?

Count each lamp as 1 divided by the distance squared so 1 unit is the brightness of one lamp seen from 1 step away.

- In an endless grid the total has no limit. The number of lamps in a thin ring around the person grows with the circumference of the ring (2 × pi × the distance) while the light of each lamp fades with the distance squared so each ring adds 2 × pi ÷ distance for each step of width and the total grows like 2 × pi × the natural log of the reach. Every doubling of the reach adds the same 2 × pi × ln 2 = 4.355 units.
- On a lamp spot (with that lamp switched off) the lamps within 10 steps give 17.08 units and within 100 steps 31.52 and within 1000 steps 45.99 and within 3000 steps 52.89. Each total equals 2 × pi × ln(reach) + 2.585 and the 2.585 matches the constant pi × (2 × 0.5772 + 2 × ln 2 + 3 × ln pi − 4 × ln 3.6256) = 2.58498 where 0.5772 is how far 1 + 1/2 + … + 1/N sits above the natural log of N and 3.6256 is the value of the smooth factorial curve at 1/4 (the program computed the constant from that formula).
- The middle of a square is exactly 2 × pi × ln 2 = 4.355 units brighter than a switched-off lamp spot at every reach (2 × pi × ln(reach) + 6.940) because the half-odd points seen from the middle of a square can be rebuilt from two copies of the plain grid (one shrunk and turned 45 degrees and one scaled) which leaves exactly one extra doubling ring.
- Close to a lamp the nearest lamp dominates because 1 ÷ distance² grows fast: standing 0.1 steps from a lamp gives 100 units from that lamp alone (146.05 in total with a reach of 1000). Among spots where no lamp stands the middle of a square is the dimmest (50.34 against 54.70 for a spot a quarter of the way in on both sides with a reach of 1000).
- If lamps block each other the way trees block sight the total from a lamp spot becomes (12 ÷ pi) × ln(reach) + 3.749 and each doubling adds 2.648 units which is 60.8% of 4.355 (the 6/pi² share again).
- With lamps filling space in three directions each shell around the person adds about 4 × pi for each step of thickness so the total grows in step with the reach itself. As far as the chatbot knows that is the core of the old puzzle about why the night sky is dark if stars fill endless space and the usual answer is that the universe has a finite age so light from very far away has not arrived yet.

## How does the brightness change with the size of a square grid of lamps?

A grid with an even number of lamps per side puts the person in the middle of the center square between four lamps. A grid with an odd number per side puts the person on the center lamp spot with that lamp switched off. The first number is the total with no blocking and the second number is the total when only the first lamp on each line shines on the person.

Middle of the center square (even sides):

- 2 by 2: 8.00 and 8.00
- 4 by 4: 12.09 and 11.20
- 6 by 6: 14.58 and 13.37
- 8 by 8: 16.37 and 15.00
- 10 by 10: 17.76 and 15.93
- 20 by 20: 22.10 and 19.71
- 40 by 40: 26.46 and 23.11
- 100 by 100: 32.21 and 27.81
- 200 by 200: 36.57 and 31.38
- 1000 by 1000: 46.68 and 39.56
- 2000 by 2000: 51.03 and 43.09

Center lamp spot with that lamp switched off (odd sides):

- 3 by 3: 6.00 and 6.00
- 5 by 5: 9.10 and 7.60
- 7 by 7: 11.18 and 9.02
- 9 by 9: 12.75 and 9.81
- 11 by 11: 14.00 and 10.82
- 21 by 21: 18.05 and 13.05
- 41 by 41: 22.26 and 15.71
- 101 by 101: 27.92 and 19.15
- 201 by 201: 32.24 and 21.76
- 1001 by 1001: 42.33 and 27.91
- 2001 by 2001: 46.68 and 30.56

The even-sided totals settle onto 2 × pi × ln(side) + 3.276 and the odd-sided totals settle onto 2 × pi × ln(side) − 1.079 so the gap between the two spots is 4.355 = 2 × pi × ln 2. Going from 4 lamps to four million lamps raises the total only from 8 to 51 because every lamp added far away is very dim.

The 2 by 2 grid beats the 3 by 3 grid even with fewer lamps because closeness wins. In the 2 by 2 grid the middle sits 0.707 steps from each of the four lamps (half the diagonal of a 1 by 1 square) so each lamp gives 1 ÷ 0.5 = 2 units and four lamps give 8. In the 3 by 3 grid the four lamps straight across sit 1 step away and give 1 unit each and the four corner lamps sit 1.414 steps away and give 0.5 each which adds up to 6.

Blocking takes less light from the middle of a square because the four nearest lamps and most of the close ones stay visible: at 1000 by 1000 the person keeps 85% of the light while 81% of the lamps stay visible. From a lamp spot blocking takes more light because every straight row and diagonal beyond the first lamp goes dark: at 1001 by 1001 the person keeps 66% of the light while 61% of the lamps stay visible. The share of light kept beats the share of lamps kept because the blocked lamps sit farther away and give less light.

## Could 1/2 + 1/3 + 1/4 + … hide squares of square roots with a picture in geometry?

1/n = 1/(the square root of n) squared so 1 + 1/2 + 1/3 + 1/4 + … is the total brightness of lamps placed at distances 1 and the square root of 2 and the square root of 3 and so on.

- The square-root spiral glues right triangles one after another with an outer side of 1: the first triangle has short sides 1 and 1 so the long side is the square root of 2 and the next triangle uses the square root of 2 and 1 so the long side is the square root of 3 and so on around. A lamp on each corner of the spiral sits exactly the square root of n from the center so the brightness of those lamps adds up to 1 + 1/2 + 1/3 + … which grows forever like the natural log of the count plus 0.5772 (1 + 1/2 + … + 1/1000000 = 14.3927). 16 triangles turn the spiral 351.2 degrees and reach the square root of 17 = 4.1231.
- The grid of lamps hides the same sum. A lamp a steps across and b steps up sits at the square root of (a squared + b squared) so the brightness of that lamp is 1/n with n = a squared + b squared and the total of the grid equals (the number of ways to write n as a sum of two squares) × 1/n added over every n. 5 can be written as a sum of two squares 8 ways (1 and 2 with plus and minus signs in either order) so 1/5 counts 8 times while 3 cannot be written that way so 1/3 is missing.
- On average a number can be written pi ways (the program found 3.1416 for the numbers up to 10000) so the total of the grid is close to pi × (1 + 1/2 + … + 1/reach squared) which is why lamp brightness grows like 2 × pi × the natural log of the reach. With a reach of 100 the total of the grid is 31.5202 which equals the sum of ways divided by n exactly while pi × (1 + 1/2 + … + 1/10000) = 30.7487.
- A straight row of lamps at distances 1 and 2 and 3 gives the squares sum pi squared over 6 = 1.6449 which settles on a final value while lamps on the square-root spiral give 1 + 1/2 + 1/3 + … which grows forever and the full grid gives the same growing sum weighted by the sum-of-two-squares counts. Those counts equal 4 × (the divisors with remainder 1 − the divisors with remainder 3 after dividing by 4) so the primes that leave remainder 1 after dividing by 4 decide how many lamps sit at each distance.

## Do the trees show up inside the near whole number 640320³ + 744?

The trees do show up. The functions behind the near whole number e to the power (pi × √163) are sums over every tree of a square grid and each sum splits into the same sum over the visible trees times 1 + 1/2^k + 1/3^k + … by the same stretching trick that gives the 6/pi² share. The square grid of trees is also the exact grid where the special function behind the near whole number equals 1728 = 12 × 12 × 12. The page [heegner-questions.md](../prime-richness/heegner-questions.md) has the measured numbers.

## Where does pi squared hide in the lamp light?

Every hidden lamp is a lamp in view pushed k times farther out on the same line so its light is 1/k² as strong. Each lamp in view therefore brings along 1 + 1/4 + 1/9 + … = pi²/6 = 1.645 of its own light and the light from all lamps should be 1.645 times the light from lamps in view. In a square grid the copies of lamps near the edge land outside the grid so the all-lamps total stays short of 1.645 × the in-view total by a fixed amount (3.415 at a reach of 10 steps and 3.588 at 20 and close to 3.581 from 320 steps on). Comparing only the light added by doubling the reach cancels that fixed shortfall so 6 × (all-lamps light added ÷ in-view light added) closes in on pi²:

- reach 10 to 20 steps: 9.4798
- reach 20 to 40 steps: 10.0177
- reach 40 to 80 steps: 9.7552
- reach 80 to 160 steps: 9.8779
- reach 160 to 320 steps: 9.8450
- reach 320 to 640 steps: 9.8811
- reach 640 to 1280 steps: 9.8611
- reach 1280 to 2560 steps: 9.8700
- reach 2560 to 5120 steps (a grid of 10241 by 10241 lamps): 9.8684 against pi² = 9.8696

From the middle of a square the doubled copies never hide anything because the prime 2 can never hide a tree there so the light from all lamps grows pi²/8 times faster than the light from lamps in view. 8 × that growth ratio gave 10.2409 and then 9.6671 and 9.9196 and 9.8380 and 9.8976 and 9.8553 and 9.8730 from 20 by 20 up to 2560 by 2560. The Best spot finder in [orchard-program.html](orchard-program.html) has a box that shows the ladder one doubling at a time and [lamp-copies-animation.html](lamp-copies-animation.html) steps through the idea one line of sight at a time.

## Which tree spot gets the most light?

In the 21 by 21 grid the center gets the most light from all lamps (18.05). Counting only the lamps in view the brightest tree spot moves one step off center to the spot 9 and 11 steps from the walls (13.18 against 13.05 at the center) because the center loses whole rows of lamps hidden behind its nearest neighbors while a spot one step over keeps more of its close lamps in view. The light map in the program shades every tree spot on one shared scale so the map for lamps in view always looks dimmer than the map for all lamps.

## Could gravity equal to pi squared show up in the lamps?

These are creative pictures and not physics claims. As far as the chatbot knows gravity sits near pi squared because the meter was first proposed as the length of a pendulum that takes one second per swing which turns half a circle per second so (pi per second)² × 1 length = pi² (that length is 0.99362 of the meter of today).

- An endless row of lamps one step apart gives exactly pi² = 9.8696 units of light at the spot halfway between two lamps (9.6698 from the lamps within 10 steps each way and 9.8676 within 1000). A spot a fraction of the way between two lamps gets pi² ÷ (the sine of pi × that fraction)² so a third of the way gives 13.1595 and a quarter gives 19.7392 and the halfway spot is the dimmest spot on the row. The pendulum meter also lands on a half (half a turn per second) and both pi² values grow from the sine wave at its top. Real pulls from opposite sides cancel at a midpoint so this picture needs a pull that adds as an amount the way light does.
- Gravity passes through matter so gravity acts like the light from all lamps while sight acts like the light from lamps in view. In that metaphor pi² = 6 × how much faster the all-lamps light grows than the in-view light where 6 = 1 × 2 × 3 from the sine wave.
- Counting only lamps in view multiplies the long-range growth of the light by exactly 6/pi² which would be the factor if a pull were partly blocked by matter in between. As far as the chatbot knows no experiment has found gravity being blocked that way.

## How do the lamps match sand patterns on a vibrating drum skin?

The lamp at m across and n up matches the vibration of a square drum skin clamped at its edges with m bumps across and n bumps up and the pitch of that vibration rises with the lamp's distance from the corner (the square root of m² + n²). Sand sprinkled on the skin collects on the lines that stay still.

- A hidden lamp is a tiled copy: the pattern with 2 across and 4 up is the pattern with 1 across and 2 up shrunk into a 2 by 2 grid of tiles with the bumps flipping up and down from tile to tile (the program found no difference in size between the two). So the lamps in view are the patterns that are not a tiling of a smaller pattern and 6/pi² = 60.8% of all patterns are like that.
- A line of sight is a family of overtones: 1 and 2 then 2 and 4 then 3 and 6 vibrate in one direction at 1 and 2 and 3 times the base pitch like the overtones of a guitar string.
- A string pulled up at its middle and let go rings each odd overtone k at 1/k² the strength of the base note and each even overtone at zero because the middle is a still point for the even overtones. The odd overtones add up to exactly the height of the pull because 1 + 1/9 + 1/25 + … = pi²/8 (the program got 1.233699 against 1.233701) which is the same pi²/8 as the middle of a square in the grid of trees.
- Lamps at the same distance vibrate at the same pitch so the drum can ring them together. 1 and 2 with 2 and 1 share the square root of 5 and mixing them turns two crossing sand lines into one diagonal line. 1 and 7 with 5 and 5 with 7 and 1 share the square root of 50 while 1 and 8 with 4 and 7 with 7 and 4 with 8 and 1 share the square root of 65. How many lamps share a distance depends on the primes that leave remainder 1 after dividing by 4.
- As far as the chatbot knows the classic sand demo uses a stiff metal plate with free edges which follows a messier equation so real plate figures only roughly match these drum skin patterns.

## Which seed equation places lamps so the most light reaches the observer?

A fair contest needs two limits or else the best answer would be to pile every lamp right next to the observer. The program lamp_layout_checks.py (in the scripts folder) held every layout to 1 lamp per unit of area with no lamp closer than 1 step to the observer and built each layout out to a reach of 30 steps (about 2800 lamps). The middle of a square in the square grid breaks the second limit because its four nearest lamps sit only 0.707 away.

With very thin lamps that block only lamps on exactly the same line of sight:

- Square grid seen from a tree spot: 60.4% of lamps in view and 16.72 units of light from lamps in view.
- Triangle grid seen from a lamp spot: 60.9% in view and 16.64 units.
- Spiral turning 120 degrees for each new lamp: 0.1% in view and 1.88 units because the lamps fall into 3 straight spokes and each spoke hides behind its first lamp.
- Spiral turning 137.5 degrees for each new lamp: 5.1% in view and 11.63 units because 137.5 degrees is exactly 55/144 of a full turn so the lamps fall into 144 spokes.
- Spiral turning by the golden angle 137.508 degrees: 100% in view and 20.90 units because no two lamps ever share a direction.
- Random scatter: also 100% in view (23.46 units) but a random layout is not a seed equation and leaves clumps and empty patches.

The seed equation places lamp number n at distance √(1 + n ÷ pi) from the observer and at angle n × 137.508 degrees. The square root keeps the crowding even at 1 lamp per unit of area and the golden angle keeps every lamp on its own line of sight. The golden angle is 360 degrees × (1 − 1 ÷ 1.618) and the golden ratio 1.618 is the number that is the most stubborn to approximate with a fraction so no two turns ever line up. Any fraction of a turn makes spokes and an angle close to a fraction makes near-spokes which is the same near miss idea behind the big 23 in the chain of whole numbers for the power of 2 that makes 3. As far as I know sunflower seeds and pinecone scales follow the same turning angle because the angle spreads each new seed into the biggest open gap.

Lamps with real width change the picture because a wide lamp also blocks lamps that sit almost behind it the same way tree trunks end the view in a real forest. With lamps 0.05 wide the golden spiral still sends 67% of its own total light from lamps in view against 63% for the square grid and 59% for the random scatter. The square grid then delivers more light in view in total (15.20 units against 14.02 for the golden spiral) because the square grid sets four lamps at a distance of exactly 1 while the first lamp of the spiral sits at 1.15. So the big win of the golden angle (100% in view against about 60%) holds only for very thin lamps.

## How would a row of lamps add up to the golden ratio?

The chain of whole numbers is a recipe that peels a number apart one whole number at a time: write down the whole number part and flip the leftover piece upside down (divide 1 by it) and repeat with the new number. For the golden ratio 1.61803 the whole number part is 1 and the leftover 0.61803 flips to 1.61803 again so the chain reads 1 1 1 1 1 forever. For the power of 2 that makes 3 (1.58496) the chain wanders: 1 then 1 then 1 then 2 then 2 then 3 then 1 then 5 then 2 then 23. A big whole number in the chain marks a fraction that lands unusually close which means a near miss while a chain of all 1s means no fraction ever lands unusually close.

- A row of lamps on one side of the observer at distances 1 then 1.618 then 2.618 then 4.236 then 6.854 (each lamp 1.618 times farther than the lamp before) gives a total light of exactly 1.618 which is the golden ratio itself. Each lamp sends 1/1.618² = 0.382 of the light of the lamp before (1 then 0.382 then 0.146 then 0.056) and a list where each piece is 0.382 times the piece before adds up to 1 ÷ (1 − 0.382) = 1 ÷ 0.618 = 1.618 because the golden ratio has the property 1.618 × 1.618 = 1.618 + 1. The program added 200 lamps and got 1.618033988749895 which matches the golden ratio to every printed digit.
- In the endless row with lamps one step apart a spot a fraction of the way between two lamps receives pi² ÷ (the sine of pi × that fraction)². A tenth of the way between two lamps the light is (2 × pi × 1.618)² = 103.36 because the sine of 18 degrees is exactly 1 ÷ (2 × 1.618). Three tenths of the way between two lamps the light is (2 × pi ÷ 1.618)² = 15.08 because the sine of 54 degrees is exactly 1.618 ÷ 2. The 18 degree and 54 degree angles belong to the five-pointed star which is why the golden ratio shows up at exactly those two spots.

## Does the golden angle of about 137.5 degrees match the 137 of physics?

As far as I know there is no link. The golden angle is 137.508 degrees and the physics number is 1 ÷ 0.0072974 = 137.036 so the two differ by 0.47 (about a third of a percent).

- The golden angle changes with the units because the golden angle is 0.381966 of a full turn and that share becomes 137.508 in degrees (360 to a turn which is a choice handed down from ancient astronomers) and 2.39996 in radians (2 × pi to a turn) and 152.786 in gradians (400 to a turn which some surveyors use). So the 137 in the golden angle is a units accident the same way gravity close to pi² only works with meters and seconds.
- The physics number does not change with units because 1 ÷ 137.036 is a pure number that sets how strongly electrons and light pull on each other. In the simplest old picture of a hydrogen atom the electron circles the center at about 1/137 of the speed of light. The number is measured to about ten digits (137.035999…) and as far as I know nobody has a formula that predicts the number from simpler numbers. Golden ratio formulas have been proposed but none has been accepted because the proposals match only three or four digits while the measurement holds ten.
- A creative guess labeled as a guess: the job of the golden angle is to never line up so each new seed lands in the biggest open gap while 1/137 is small so an electron couples to light only weakly. A picture could ask whether a weak coupling keeps an orbiting electron from locking into repeating patterns with the light around the electron the way a golden turn keeps seeds from forming spokes. No evidence supports that picture so the shared 137 looks like a coincidence of the 360 degree circle unless someone finds a version of the golden angle that works out to 137.036 with no units involved.
