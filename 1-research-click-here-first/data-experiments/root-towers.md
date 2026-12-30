# Towers built from n to the power 1/n and the values that hold a tower at exactly n

> **About this page:** One AI model (Claude) wrote this page on 12 December 2026 after the author of this repository asked what happens to a tower of powers built from the base n^(1/n) when the tower is n levels tall and what single swapped value would hold the tower at exactly n. The numbers were made with the program omega_and_root_towers.py in the folder boring-things/research-program-files/data-experiments-scripts with the printed results beside the program. No other person has reviewed the page.

## The short answer

- **The stacking test:** an endless tower that settles on a value T must satisfy base^T = T because stacking one more copy of the base on top changes nothing. The base n^(1/n) passes that test for T = n because (n^(1/n))^n = n.
- **Endless towers land on n only from 1/e up to e:** past e the base n^(1/n) has a second smaller partner that also passes the stacking test and the tower climbs from below and stops at that smaller partner first. For example 4^(1/4) equals √2 so the endless tower of 4^(1/4) settles on 2 and never reaches 4.
- **Towers exactly n levels tall peak near n = 3:** the tower value rises to 1.861 at n = 3 and then slides toward 1 because the base n^(1/n) flattens toward 1 as n grows.
- **One swapped level can hold the tower at n:** every untouched level passes the value n straight down so a swapped value x at any level only needs x^(tower above x) = n which means x = n^(1/tower above x).

## Towers of n^(1/n) that are n levels tall

Each tower below is built from the top down so each level raises the base to the value below it.

- n = 2: the base is 1.414214 and the tower is 1.632527.
- n = 3: the base is 1.442250 and the tower is 1.860808 which is the highest value in the list.
- n = 4: the base is 1.414214 and the tower is 1.840911.
- n = 5: the base is 1.379730 and the tower is 1.729428.
- n = 6: the base is 1.348006 and the tower is 1.617369.
- n = 8: the base is 1.296840 and the tower is 1.462318.
- n = 10: the base is 1.258925 and the tower is 1.371285.
- n = 20: the base is 1.161586 and the tower is 1.196236.
- n = 50: the base is 1.081383 and the tower is 1.088933.
- n = 100: the base is 1.047129 and the tower is 1.049519.
- n = 1000: the base is 1.006932 and the tower is 1.006980.
- n = 10000: the base is 1.000921 and the tower is 1.000922.

The small towers fall short of n because two or three levels give the tower too few steps to climb all the way up. The big towers slide toward 1 because a base barely above 1 builds a tower barely above 1. From n = 8 upward the tower with n levels matches the endless tower to four or more decimals because a base near 1 settles within a few dozen levels.

## The bottom value that holds each tower at n

The bottom base x must satisfy x^T = n where T is the tower of n − 1 copies of n^(1/n) above the bottom so x = n^(1/T).

- n = 2: the bottom must be 1.6325.
- n = 3: the bottom must be 1.9114.
- n = 4: the bottom must be 2.1974.
- n = 5: the bottom must be 2.5747.
- n = 6: the bottom must be 3.0431.
- n = 8: the bottom must be 4.1467.
- n = 10: the bottom must be 5.3610.
- n = 20: the bottom must be 12.2350.
- n = 50: the bottom must be 36.3258.
- n = 100: the bottom must be 80.4701.
- n = 1000: the bottom must be 953.2449.
- n = 10000: the bottom must be 9915.4896.

The bottom dips to about half of n near n = 10 because the tower above still sits near 1.37 and a power of 1.37 boosts the bottom a lot. The bottom climbs back toward n for big towers because the tower above sits barely above 1 and a number raised to a power near 1 stays almost itself.

## The swap value needed at each level

Level 1 is the bottom and the top level is level n. Any value at or above the listed swap value keeps the tower at n or above because every base sits above 1 so raising one entry raises every level below it.

- **Height 4 with base √2:** level 1 needs 2.1974 and level 2 needs 2.3377 and level 3 needs 2.6651 and level 4 at the top needs 4.
- **Height 10 with base 1.258925:** levels 1 through 5 need about 5.36 because the tower above each of those levels has already settled near 1.371. Level 6 needs 5.3838 and level 7 needs 5.4343 and level 8 needs 5.6021 and level 9 needs 6.2277 and level 10 at the top needs 10.

The swap value climbs near the top because a short tower above means a small exponent so the swapped value itself must be bigger to reach n.

## Holding n from the top

Putting n at the very top of the tower keeps every level at exactly n because (n^(1/n))^n = n hands n to each level below. For n larger than e that balance sits on a knife edge because the tiniest rounding error pushes the tower down toward the smaller partner or up toward infinity. In the checks a tower of height 20 drifted to 20.00007 and a tower of height 50 overflowed past what the computer can store.

## Famous endless towers for comparison

- **Base √2:** the tower settles on 2 because (√2)^2 = 2. The number 4 also passes the stacking test but the tower stops at 2 first.
- **Base e^(1/e) = 1.444668:** the tower creeps toward e because e^(1/e) raised to the power e leaves e. This base is the ceiling where the two partner numbers merge into one.
- **Base 3^(1/3) = 1.442250:** the tower settles on 2.478053 instead of 3 because 2.478053 is the lower partner.
- **Base 1/e:** the tower settles on 0.567143 which is the omega constant described on the page omega-and-gamma.md in this folder.
- **Base (1/e)^e = 0.065988:** the tower creeps very slowly toward 1/e (0.3707 after 100000 steps) because this base is the floor where settling barely still works.
- **Base 1/16:** the tower never settles and flips between 1/4 and 1/2 forever because the square root of 1/16 is 1/4 and the fourth root of 1/16 is 1/2.
- **Base i:** the tower spirals inward to the point 0.438283 + 0.360592i because each imaginary power turns the value around a circle and shrinks the value a little.

## Stacks of square roots

- √(2 + √(2 + √(2 + …))) settles on 2 because 2 = √(2 + 2).
- √(1 + √(1 + √(1 + …))) settles on the golden ratio 1.618034 because the golden ratio squared equals the golden ratio plus 1.
- √(2√(2√(2…))) settles on 2 because the exponents 1/2 + 1/4 + 1/8 and so on add up to exactly 1.

## The endless tower of i up close

The author asked what happens with an endless tower of the imaginary unit i^i^i^….

- **The resting point:** the tower settles on 0.4382829 + 0.3605925i because a settled tower z must satisfy i^z = z and the product logarithm gives z = W(−iπ/2) ÷ (−iπ/2) = 0.438282936727 + 0.360592471871i which matched the running tower exactly.
- **The first levels:** one level is 0 + 1i and two levels give i^i = 0.2079 which is real because i^i = e^(−π/2). Three levels give 0.9472 + 0.3208i and four give 0.0501 + 0.6021i and five give 0.3872 + 0.0305i.
- **Why the tower spirals:** raising i to a power turns the value around a circle as well as changing its size because i = e^(iπ/2) is a quarter turn. The gap to the resting point shrinks by about 28 percent every three levels so the points circle inward and sit within about 0.01 of the resting point by level 40.
- **A near miss inside the answer:** the resting point sits 0.5675552 from zero at an angle of 39.45 degrees which lands 0.073 percent from omega = 0.5671433. The tower of 1/e settles exactly on omega while the tower of i settles at almost the same distance in a different direction which is a coincidence as far as known.
