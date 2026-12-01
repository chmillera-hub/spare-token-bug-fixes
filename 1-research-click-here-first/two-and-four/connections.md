# Connections between 2 and 4 and 16 and e

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program connection_checks.py in the folder boring-things/research-program-files/two-and-four-scripts and the printed results sit beside the program. The mathematics is standard and the page claims no new result. The facts that a program did not check are marked as stated from memory. No other person has reviewed the page yet.

## Where does the power of 2 that makes a number match the square root of the number?

The author noticed that the power of 2 that makes 5 (2.3219) sits close to the square root of 5 (2.2361). The two match at exactly two numbers:

- At 4 the power of 2 that makes 4 is 2 and the square root of 4 is also 2.
- At 16 the power of 2 that makes 16 is 4 and the square root of 16 is also 4.
- Between 4 and 16 the power of 2 stays slightly bigger which is why 5 gives 2.3219 against 2.2361. The biggest gap sits at 8.33 where the power of 2 beats the square root by 0.172.
- Below 4 the square root wins because the power of 2 that makes a small number is small (the power of 2 that makes 1 is 0 while the square root of 1 is 1).
- Above 16 the square root wins for good because square roots outgrow the powers of 2 that make a number (at 100 the square root is 10 while the power of 2 is 6.64).

e does not mark a match for base 2. e shows up when the base changes: a bigger base than 2 slides the two matches at 4 and 16 toward each other because a bigger base needs smaller powers. At the base 2.0871 (which is e to the power 2/e) the two curves stop crossing and touch once and the touching point is where the square root equals exactly e (the number e squared = 7.389). With any bigger base the square root wins everywhere.

## Which connections tie 2 to 4?

Adding and multiplying and powers:

- 2 + 2 = 2 × 2 = 2 to the power 2 = 4 and 2 is the only whole number where adding the number to itself and multiplying the number by itself and raising the number to its own power all give the same answer (the program checked 1 to 1000).
- 2 to the power 4 = 4 to the power 2 = 16 and 2 and 4 are the only pair of different whole numbers that swap powers like that (the program checked every pair up to 200).
- Halving 4 twice gives 4 then 2 then 1 which is the loop at the end of the Collatz rule.
- 2 sits below e = 2.718 and 4 sits above e.

Primes:

- 2 is the only even prime and 4 = 2 × 2 is the smallest number that is not prime so 4 is the first number that only 2 crosses off in the prime sieve.
- 4 is the only number that is not prime and does not divide the product of all smaller numbers: 1 × 2 × 3 = 6 is not a multiple of 4 because 4 needs two copies of 2 and 6 holds only one copy (the program checked every number up to 2000).
- A prime is a sum of two squares exactly when the prime is 2 or leaves a remainder of 1 when divided by 4 (5 = 1 + 4 and 13 = 4 + 9 work while 3 and 7 and 11 do not).
- Every whole number is a sum of four squares while two squares cover only some numbers (stated from memory).
- 4 = 2 + 2 is the first even number that is a sum of two primes which is where the unproven guess that every even number above 2 is a sum of two primes starts.

Number systems:

- The powers of i (the square root of −1) run i then −1 then −i then 1 and then repeat so the cycle has 4 steps because squaring i gives −1 and squaring −1 gives back 1.
- Number systems where division works exist in 1 and 2 and 4 and 8 dimensions: complex numbers live in 2 dimensions and quaternions in 4 (stated from memory).
- 2 binary digits make 4 different values and 4 binary digits make 16 = 2 to the power 4 = 4 to the power 2 different values which is one digit of base 16.

The physical world:

- Doubling the distance from a light spreads the light over 4 times the area so the light looks a quarter as bright because the surface of a sphere grows with the square of the size.
- Doubling the side of a square multiplies the area by 4.
- DNA has 2 strands and 4 letters and each letter carries exactly 2 bits of information because 4 = 2 to the power 2.
- Two coin flips give 4 outcomes and two octaves up multiply the frequency of a note by 4.

## Why does 2 pair with 4 and not with 5?

Base 10 plays no part in the connections above because every connection is about amounts and holds in every base. In base 2 the number 2 is written 10 and 4 is written 100 and the first fact reads 10 + 10 = 10 × 10 = 100.

Almost every connection traces back to 2 + 2 = 2 × 2. For any other whole number above 0 adding the number to itself gives a different answer than multiplying the number by itself because a + a = a × a only when a = 2. So 4 is the one spot where adding and multiplying and powers meet and any place in math or physics that mixes doubling with squaring lands on 4. Small numbers also get extra jobs because there are only a few small numbers to go around: 2 is the smallest prime and the smallest base for counting and 4 is the first square after 1.

The number 5 has the partner 25 (5 squared) but 5 + 5 = 10 while 5 × 5 = 25 so the coincidences do not stack up. Base 10 gives 5 a special link with 2 because 10 = 2 × 5: 1/2 = 0.5 and 1/5 = 0.2 swap digits and 1/4 = 0.25 and 1/25 = 0.04 swap too because 4 × 25 = 100 and 2 to the power 10 = 1024 sits close to 10 to the power 3. Those links between 2 and 5 vanish in other bases while the links between 2 and 4 survive in every base.

## How is e spaced between 2 and 4?

e is not at the exact middle by adding or by multiplying:

- The adding middle of 2 and 4 is 3 and e sits 36% of the way from 2 to 4 by adding.
- The multiplying middle is the square root of 8 = 2.828 and e sits 44% of the way from 2 to 4 on a multiplying scale.

The spacing grows out of compound interest. Picture $1 earning 100% interest over one year:

- Paid once the dollar becomes $2. Paid in two halves the dollar becomes 1.5 × 1.5 = $2.25. Paid monthly $2.613 and daily $2.7146 and every instant e. So (1 + 1/n) to the power n climbs toward e from below and starts at 2.
- The same growth with one extra payment period (1 + 1/n) to the power (n + 1) slides down toward e from above and starts at 4 and then gives 3.375 and 3.160 and then 2.831 for monthly payments and 2.722 for daily payments.
- The two numbers from the same n always swap powers: 2 and 4 then 9/4 and 27/8 then 64/27 and 256/81. The program checked that each pair gives the same value both ways up to n = one million.
- The two partners differ by the factor 1 + 1/n which for n = 1 is the doubling from 2 to 4 so each pair is spaced by a multiplying step that shrinks toward 1 as the pairs close in on e.
- The shared value of each swapping pair goes 2 to the power 4 = 16 then 15.44 then 15.30 and closes in on e to the power e = 15.154.

e is not the exact middle because the x-th root of x makes a lopsided hill. The square root of 2 and the fourth root of 4 are the same number 1.41421 which is why 2 and 4 swap. The x-th root of x climbs from 1 at x = 1 to a peak of 1.44467 at x = e and then sinks back toward 1 very slowly so 2 and 4 sit at equal height on a hill whose top is at e. The hill rises quickly on the left and slopes gently on the right so the right partner sits farther from the top: 2 is 0.718 below e while 4 is 1.282 above.

## What is the source of the fractions that approach e from above?

The fractions that slide down toward e are (n + 1)/n raised to the power n + 1:

- 2/1 squared = 4
- 3/2 cubed = 27/8 = 3.375
- 4/3 to the power 4 = 256/81 = 3.16049
- 5/4 to the power 5 = 3125/1024 = 3.05176
- 6/5 to the power 6 = 46656/15625 = 2.98598
- 7/6 to the power 7 = 823543/279936 = 2.94190

The partners from below use one power less: 2 and 9/4 and 64/27 and 625/256 and 7776/3125 and 117649/46656.

The fractions above e are losses turned upside down. Picture a value that loses 1/2 of what remains twice: 1/2 × 1/2 = 1/4 stays and flipping 1/4 gives 4. Losing 1/3 of what remains three times leaves 2/3 × 2/3 × 2/3 = 8/27 and flipping 8/27 gives 27/8. Losing 1/4 four times leaves 81/256 and flipping gives 256/81. Spreading a full loss over more and more equal steps leaves 1/e of the value at the end so the flipped fractions close in on e from above.

The reason e always sits between each pair is an area. The natural log of (n + 1)/n is the area under the curve 1 over x from n to n + 1 and that area sits between a short rectangle of height 1/(n + 1) and a tall rectangle of height 1/n (for n = 1 the area 0.69315 sits between 0.5 and 1). Multiplying the area by n gives a number below 1 so the lower fraction sits below e and multiplying the area by n + 1 gives a number above 1 so the upper fraction sits above e.

Both fractions close in slowly: the upper fraction sits about e/(2n) above e (0.1125 above e for monthly payments against e/24 = 0.1133). Using the power n + 1/2 in place of n + 1 lands between the two partners and closes in far faster: the error shrinks to about e/(12 × n × n) (0.0015 for monthly payments and 0.0000017 for daily payments). The first step of that faster sequence is (1 + 1/1) to the power 1.5 = 2.828 which is the multiplying middle of 2 and 4.

A different family of fractions also squeezes e from both sides: the best fractions for e with small bottoms go 3 then 8/3 then 11/4 then 19/7 then 87/32 then 106/39 then 193/71 and so on and switch between above e and below e at every step. The fractions above e in that family are 3 and 11/4 = 2.75 and 87/32 = 2.71875 and 193/71 = 2.71831.

## What happens with n + 2 or n + 3 in place of n + 1?

Every shift still lands on e in the end because (1 + 1/n) to the power (n + k) equals (1 + 1/n) to the power n times (1 + 1/n) to the power k and the second factor shrinks to 1 as n grows. The shift k decides the starting point and the side and the speed:

- n + 1 goes 4 then 27/8 = 3.375 then 256/81 = 3.160 and sits about 0.5 × e/n above e.
- n + 2 goes 8 then 81/16 = 5.063 then 1024/243 = 4.214 then 15625/4096 = 3.815 and still reads 2.72236 at n = 1000 which is about 1.5 × e/n above e.
- n + 3 goes 16 then 243/32 = 7.594 then 4096/729 = 5.619 and sits about 2.5 × e/n above e. The first step 16 is the shared swap value of 2 and 4.
- n + 5 starts at 64 and sits about 4.5 × e/n above e.
- The first step doubles with each extra shift because the first step is 2 to the power (k + 1) and each extra shift adds about one more e/n of distance: at n = 1000 the n + 1 version sits 0.00136 above e and the n + 2 version 0.00408 above and the n + 3 version 0.0068 above.

The side flips at a shift of one half:

- Shifts below one half climb toward e from below: n + 0 goes 2 then 2.25 then 2.370 and sits about 0.5 × e/n below e and n − 1 goes 1 then 1.5 then 1.778 and sits about 1.5 × e/n below e.
- A shift of exactly one half lands closest because the distance shrinks like e/(12 × n × n) which is the fast in-between power from the part on fractions above e.
- The distance is about (k − 1/2) × e/n so the shifts mirror around one half: n + 1 and n + 0 sit the same distance from e on opposite sides and n + 2 and n − 1 do too at about 1.5 × e/n.
- The program found every shift of one half or more sliding steadily downward and every shift below one half climbing steadily upward for every n up to 2000.

Only the versions with shifts 0 and 1 swap powers. At n = 10 the n and n + 1 versions give 15.1699 both ways while the n and n + 2 versions give 19.9104 one way and 19.4242 the other way. The swap needs (n + gap)/n to equal ((n + 1)/n) to the power of the gap and that only works for a gap of 1: with a gap of 2 the left side is (n + 2)/n while the right side is (n + 1) squared over n squared which is bigger by 1/(n × n).

## What is 4 divided by e?

4 divided by e = 1.4715 measures the distance from e to 4 by multiplying because 4 is 1.4715 times e. The adding distance is 4 − e = 1.282. On the other side e divided by 2 = 1.3591 so e is 1.3591 times 2. The two steps multiply to exactly 2 because (e ÷ 2) × (4 ÷ e) = 4 ÷ 2 and the two e's cancel. The first step is smaller than the second step which matches e sitting closer to 2 on a multiplying scale. The number e/2 = 1.3591 is also the average total when random numbers between 0 and 1 get added until the total passes 1 (see the folder random-products).

## Which root of 2 or 4 gives e?

The 0.6931th root of 2 equals e and the 1.3863th root of 4 equals e and those root numbers are the natural logs of 2 and 4. The natural log of a number is the power of e that makes the number so taking that root undoes the power and lands back on e. Every number above 0 apart from 1 has such a root: the 2.3026th root of 10 equals e and the 2.7726th root of 16 equals e. A root number below 1 raises the number because a root is a power flipped upside down so the 0.6931th root of 2 is 2 to the power 1.4427.

Three numbers near 1.44 sit close together: 1 divided by the natural log of 2 = 1.44270 and the e-th root of e = 1.44467 (the top of the hill above) and the cube root of 3 = 1.44225. The chatbot knows of no rule that ties the three together and guesses that the closeness is luck among small numbers.

## Why is e/2 close to the natural log of 4 and why is 4 ln 2 close to e?

e/2 = 1.3591 sits 2% below the natural log of 4 = 1.3863. Doubling both gives e = 2.7183 against 4 × the natural log of 2 = 2.7726 which is the natural log of 16. Raising e to both gives e to the power e = 15.154 against 16. So the closeness is the same fact as the swap value 16 of the pair 2 and 4 sitting close to the swap value e to the power e where the swapping pairs meet. The natural log of each pair's swap value creeps down toward e: 2.7726 for 2 and 4 then 2.7369 for 9/4 and 27/8 then 2.7277 then 2.7239 then 2.7190 for monthly payments and 2.71828 for daily payments.

Two opposite pulls nearly cancel inside 4 ln 2:

- The natural log of x divided by x makes the same lopsided hill in natural logs and 2 and 4 sit at the same height 0.34657 because ln 2 ÷ 2 = ln 4 ÷ 4. The top sits at e with a height of 1 ÷ e = 0.36788.
- 4 ln 2 = (2 × 4) × 0.34657 and e = (e × e) × 0.36788.
- The product 2 × 4 = 8 is 8.27% bigger than e × e = 7.389 because the multiplying middle of 2 and 4 (2.828) sits above e.
- The height 0.34657 is 5.79% lower than the top because 2 and 4 sit on the slopes.
- 1.0827 × 0.9421 = 1.0200 which leaves the 2% gap and for every later swapping pair both pulls shrink together.

The same closeness shows up in other forms because each form is the same comparison rescaled: the natural log of 2 = 0.6931 against e/4 = 0.6796 and 2 against e to the power (e/4) = 1.9730 and 4 against e to the power (e/2) = 3.8928 and 16 against e to the power e = 15.154.
