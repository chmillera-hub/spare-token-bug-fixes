# A ladder of 355 numbers and the near misses and the 163 family found along the way

> **About this page:** One AI model (Claude) wrote this page and the app number-ladder.html in this folder on 12 December 2026 after the author of this repository asked for every constant from the math conversations ranked from largest to smallest with −1/12 included and then asked to add about 100 physics constants and the whole numbers behind the 163 near miss (744 and 640320 and 196883 and the nine special numbers) and asked whether the prime breakups of 744 and 720 and 240 hide a pattern. The math values were computed at 40 digits with the program number_ladder_math.py and the physics values were read from the 2022 recommended table with the program number_ladder_physics.py in the folder boring-things/research-program-files/data-experiments-scripts. No other person has reviewed the page or the app.

## The short answer

- **The ladder holds 264 rungs:** 93 math constants and outcomes from the conversations and 103 physics constants and 33 whole numbers from the 163 family and 15 statistics numbers and 7 population growth numbers and 13 biology numbers and 60 numbers from the author's golden ratio notes (such as √5 ÷ 2 = 1.1180339887 and the author's dark phi 1.6618950039 which answers x² − x − 0.1 = 1). The top rung is the Planck temperature 1.416784 × 10^32 K and the bottom rung is the electron's charge-to-mass value −1.7588 × 10^11 C/kg. Physics values with units change rank when the units change so their order is for fun rather than meaning.
- **The closest pure-number neighbors:** the area under arctan from 0 to 1 and twice the exponential integral at 1 sit 0.013 percent apart and gamma and 1/√3 sit 0.023 percent apart.
- **744 = 24 × 31 and the 30 inside it is not a coincidence:** 744 = 720 + 24 where 720 = 3 × 240 and 240 = 8 × 30 grows out of the Bernoulli number −1/30 while 24 = 4 ÷ (1/6) grows out of the Bernoulli number 1/6.
- **The 163 near miss is explained to the last digit:** e^(π√163) = 640320³ + 744 − 196884 ÷ e^(π√163) + … and the term 196884 ÷ e^(π√163) = 0.0000000000007499274 matches the miss exactly.

## How the app works

The page ranked-numbers.md in this folder lists every rung in plain text. Open number-ladder.html in a browser. Every rung shows its value and name and a one-line reason it is included. Tapping a rung opens its full note and the next larger and next smaller rungs with the gap to each. Largest first and Smallest first flip the order and tap chips filter by group (circle turning and growth and towers and primes and zeta and geometry and repeated rules and the 163 family and four physics groups). A dot plot stacks every value between −2 and 5 on a number line and a list ranks the closest neighboring pairs among numbers without units.

## Near misses found in this exploration

The page ranked-numbers.md in this folder opens with 45 near-miss records (11 of them gathered from a public list of almost integers and rechecked at 320 digits) ranked from tightest to loosest. The tightest pure coincidences include π⁴ + π⁵ against e⁶ (0.0000044 percent apart) and (9² + 19²/22)^(1/4) against π (0.000000032 percent) and e^π − π against 20 (0.0045 percent). The author found π/2 − γ = 0.9935807 which lands 0.64 percent below 1 as another view of the crowd of constants near 0.57. The tightest pure coincidence found by research is (e^π − ln 3) ÷ ln 2 − 4/5 which misses 31 by 0.000000011 percent and the tightest simple stand-in for gamma is (10/81) × (11 − 2√10) at 0.000047 percent. A search of about 17 million combinations of constants already on the list found nothing tighter than π⁴ + π⁵ ≈ e⁶ which matches what chance alone predicts for that many tries.

- **zeta(2) and the 90 percent z value:** 1 + 1/4 + 1/9 + … = π²/6 = 1.644934067 and the bell curve cutoff that holds 90 percent of the area is 1.644853627 so the two differ by 0.0000804 which is 0.0049 percent. This is the closest pure-number pair on the ladder and as far as known a coincidence.
- **The arctan area and twice the exponential integral:** π/4 − (ln 2)/2 = 0.4388245731 and 2 × E1(1) = 0.4387678688 differ by 0.0000567 which is about 1 part in 7700. E1(1) is the positive area under e^(−x) × ln x from 1 to infinity. A whole-number relation search with π and ln 2 and gamma and 1 found no formula with whole numbers up to 10000.
- **gamma and 1/√3:** 0.5772157 and 0.5773503 differ by 0.000135 which means 1/gamma = 1.7324547 sits 0.0004 above √3 = 1.7320508.
- **1/gamma and e − 1:** 1.7324547 against 1.7182818 which is a 0.82 percent miss.
- **Twice the exponential integral and the tower of i:** 0.4387679 against the real part 0.4382829 of the point the endless tower of i spirals into.
- **1 + 2 × E1(1) and the tower ceiling:** 1.4387679 against e^(1/e) = 1.4446679 which is a 0.41 percent miss. The tower at the ceiling base creeps toward e rather than settling on 1.4446679 (after 200000 levels it read 2.7182546).
- **The deuteron and two protons:** the deuteron-proton mass ratio 1.99900750 sits 0.05 percent below 2 because the energy binding a proton and neutron carries away a little mass.

## One curve that holds omega and gamma

The curve e^(−x) × ln x has total signed area −gamma from 0 to infinity and peaks exactly at x = 1/omega = 1.7632228 with height omega × e^(−1/omega) = 0.0972601. The peak sits there because the slope is zero where ln x = 1/x and setting x = e^u turns that into u = e^(−u) which is the endless tower of 1/e again. The gap between the two constants can be written in one line as gamma − omega = −∫₀^∞ e^(−x) ln x dx − W(1) = 0.0100724 where W is the product logarithm. The Gompertz constant e × E1(1) = 0.5963474 from growth curves lives on the same curve.

## The 163 family

- **The near misses shrink as the special number grows:** e^(π√43) misses 960³ + 744 = 884736744 by 0.00022 and e^(π√67) misses 5280³ + 744 = 147197952744 by 0.0000013 and e^(π√163) misses 640320³ + 744 = 262537412640768744 by 0.00000000000075.
- **Why the miss is so small:** a special symmetry function called the j-function takes whole-number values at a few special points and its formula there reads 640320³ = e^(π√163) − 744 + 196884 × e^(−π√163) − … so the miss equals the first shrinking correction.
- **The nine special numbers:** 1 and 2 and 3 and 7 and 11 and 19 and 43 and 67 and 163 are the only d where number systems built with √(−d) split into primes one way. 163 is the largest so its miss is the smallest.
- **640320 builds π:** a formula from 1988 adds about 14 correct digits of π with each term. One term gives π ≈ 426880 × √10005 ÷ 13591409 correct to 13 decimal places. Two terms give π ≈ 933933089234092032000 × √10005 ÷ 29735444608353174286057 correct to 27 decimal places. The root is √10005 because 640320 = 64 × 10005. Every recent record calculation of π has used this formula.
- **196884 = 196883 + 1:** 196883 is the smallest number of directions needed to describe the largest exceptional symmetry pattern called the monster group and the link was proven in 1992. Also 744 = 3 × 248 where 248 is the number of directions of another famous symmetry pattern which is a known curiosity rather than a proven link.
- **The j-function and ball packing:** the j-function is the cube of a function that starts 1 + 240q + … divided by a function that starts q − 24q² + …. The 240 is the number of balls that can touch one ball in eight dimensions and subtracting 720 copies of the bottom function from the cube of the top function gives 1 + 0q + 196560q² + … where 196560 is the touching number in twenty-four dimensions. Those functions were the tools that proved the best packings in eight and twenty-four dimensions in 2016.

## The prime breakups of 744 and its pieces

- 24 = 2 × 2 × 2 × 3 and 240 = 2 × 2 × 2 × 2 × 3 × 5 = 24 × 10 and 720 = 2 × 2 × 2 × 2 × 3 × 3 × 5 = 24 × 30 and 744 = 2 × 2 × 2 × 3 × 31 = 24 × 31.
- **The author's observation:** removing the shared 2 × 2 × 2 × 3 from 720 leaves 2 × 3 × 5 = 30 and adding the extra 24 turns that 30 into 31 because 744 = 24 × (30 + 1).
- **Why the 30 is not a coincidence:** the 240 is −8 ÷ (−1/30) where −1/30 is the fourth Bernoulli number. The 24 is 4 ÷ (1/6) where 1/6 is the second Bernoulli number which also gives zeta(2) = π²/6 and the stretched sum 1 + 2 + 3 + … = −1/12.
- **What is a coincidence:** 31 happening to be prime. Adding 1 to a product of primes always gives a number sharing none of those primes but the result need not be prime (2 × 3 × 5 × 7 × 11 × 13 + 1 = 30031 = 59 × 509).
- **A cousin of gamma in method:** in 1 + 1/2 + … + 1/n = ln n + gamma + 1/(2n) − … and in 640320³ = e^(π√163) − 744 + 196884 × e^(−π√163) − … a discrete thing equals a smooth part plus a constant offset plus shrinking corrections. Gamma and 744 play the same role in two different bridges.

## How many decimal places matter

The highest accuracy navigation calculations at the NASA Jet Propulsion Laboratory use π = 3.141592653589793 which is 15 decimal places. Moving the decimal point 15 places to the right gives about 3.14 quadrillion so the error is about 1 part in 3 quadrillion which matches measuring the distance from Earth to the Sun to within the width of a hair. Each extra digit shrinks the error ten times so seven digits against thirteen digits hides a shrink of a million times (from about paper thickness on a mile to below the size of an atom). Extra digits rarely matter for measuring the world. They matter for processes that multiply or double over and over (compounding and weather and chaos) and for deciding whether two numbers are truly equal which is where near-miss hunting lives.

## Trying to beat the records by searching

The programs number_ladder_pair_search.py and number_ladder_triple_search.py combined pure math constants from the ladder with times and divide and plus and minus and powers and compared every result with every number on the ladder and every whole number up to 100 which made about 17 million comparisons with exact identities skipped. The best finds were √5 ÷ 4 + the real part of the tower of i against the share of a bell curve within three spreads (0.0000274 percent apart) and the supergolden ratio ÷ ((1 + √3) ÷ 2)² against π ÷ 4 (0.000116 percent) and the plastic ratio + the tower of 3^(1/3) − 1/2 against the bronze ratio (0.000151 percent) and the lemniscate constant × e^π ÷ e^(1/e) against 42 (0.000293 percent). None beat π⁴ + π⁵ ≈ e⁶ because chance alone predicts a best miss near 0.000006 percent for that many tries. A near miss impresses in proportion to how few symbols it uses compared with how tight it is which is why π⁴ + π⁵ ≈ e⁶ stays famous.

## Near misses gathered by research

A public list of almost integers supplied 11 more records which were each recomputed at 320 digits. The tightest overall is the sum of floor(n × tanh π) ÷ 10^n which copies 1/81 for 268 decimal places because tanh π = 0.9963 sits close to 1. Next are e^(π√652) and the nested cosine cos(π cos(π cos(ln(π + 20)))) which lands within 3.9 × 10^−35 of −1 because each cosine squares the leftover from e^π − π ≈ 20. The tightest pure coincidence is (e^π − ln 3) ÷ ln 2 − 4/5 against 31 and close behind are 163 ÷ ln 163 against 32 and 35 × √π × ln 2 against 43. The near miss (1782¹² + 1841¹²)^(1/12) against 1922 can never be exact because the twelfth-power version of a² + b² = c² was proven impossible in 1995.
