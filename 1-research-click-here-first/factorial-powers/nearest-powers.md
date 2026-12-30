# The nearest perfect power to each factorial from 0! to 25!

> **About this page:** An AI chatbot (Claude) computed every number on this page on 30 November 2026 in a chat with the author of this repository and the author of this repository proposed each version of the question (positive n first and then any power and then negative n). No other person has rechecked the numbers and the chatbot did not run a web search to check whether the lists are already published. The program files sit in boring-things/research-program-files/factorial-powers-scripts (nearest_power_above.py and nearest_power_both_sides.py).

## Smallest positive n that makes x! + n a perfect square

0! + 3 = 2²
1! + 3 = 2²
2! + 2 = 2²
3! + 3 = 3²
4! + 1 = 5²
5! + 1 = 11²
6! + 9 = 27²
7! + 1 = 71²
8! + 81 = 201²
9! + 729 = 603²
10! + 225 = 1905²
11! + 324 = 6318²
12! + 39169 = 21887²
13! + 82944 = 78912²
14! + 176400 = 295260²
15! + 215296 = 1143536²
16! + 3444736 = 4574144²
17! + 26167684 = 18859678²
18! + 114349225 = 80014835²
19! + 255004929 = 348776577²
20! + 1158920361 = 1559776269²
21! + 11638526761 = 7147792819²
22! + 42128246889 = 33526120083²
23! + 191052974116 = 160785623546²
24! + 97216010329 = 787685471323²
25! + 2430400258225 = 3938427356615²

Ranking the same lines from the smallest n to the largest mostly follows the order of x because bigger factorials sit where squares are spaced farther apart. Two places break the order which are 9! (n = 729 ranks below 10! and 11!) and 24! (a smaller n than 23!) because each factorial lands at an essentially random spot between two neighboring squares.

## A streak where n is itself a perfect square

For every x from 4 to 16 except 12 the smallest n is itself a perfect square (1 and 1 and 9 and 1 and 81 and 729 and 225 and 324 and then 288² and 420² and 464² and 1856²). A perfect-square n = k² means x! splits into two factors that differ by exactly 2k such as 8! = 192 × 210 which gives 8! + 9² = 201² because 201 sits halfway between 192 and 210.

Small factorials are packed with divisors which makes two factors near the square root of x! likely to sit close together and in that case the next square above x! is exactly the square of the midpoint between those factors. The streak breaks for good at 17! (every x from 17 to 25 has a non-square smallest n) because keeping the streak would need two factors within roughly the fourth root of x! of each other and divisors stop clustering that tightly as factorials grow. The value n = 1 is the extreme end of the same streak because n = 1 needs two factors exactly 2 apart.

## Allowing any whole-number power of 2 or more

A power of 1 is left out because a power of 1 would make every number a perfect power and n = 1 would win for every factorial. Allowing cubes and higher powers changes the list in only two places:

3! + 2 = 2³ (n drops from 3 to 2 because 8 sits closer above 6 than the square 9)
6! + 9 = 3⁶ (n stays 9 but 729 is 27² and 9³ and 3⁶ at once)

Every other line stays a square because cubes and higher powers spread out far faster than squares so the nearest perfect power above a large factorial is almost always a square.

For 8! the number 81 cannot drop lower under any power because the nearest perfect power of each kind above 40320 sits much farther away: squares need n = 81 (201² = 40401) while cubes need n = 2555 (35³ = 42875) and fourth powers need n = 10305 (15⁴ = 50625) and fifth powers need n = 18729 (9⁵ = 59049) and sixth powers need n = 6336 (6⁶ = 46656) and seventh powers need n = 37805 (5⁷ = 78125) and the next higher powers need n = 25216 (4⁸ = 2¹⁶ = 65536).

## Allowing negative n (the n closest to zero)

0! + 0 = 1²
1! + 0 = 1²
2! − 1 = 1²
3! + 2 = 2³ (tied with 3! − 2 = 2²)
4! + 1 = 5²
5! + 1 = 11²
6! + 9 = 3⁶
7! + 1 = 71²
8! + 81 = 201²
9! − 476 = 602²
10! + 225 = 1905²
11! + 324 = 6318²
12! − 4604 = 21886²
13! + 82944 = 78912²
14! + 176400 = 295260²
15! + 215296 = 1143536²
16! + 3444736 = 4574144²
17! − 11551671 = 18859677²
18! − 45680444 = 80014834²
19! + 255004929 = 348776577²
20! + 1158920361 = 1559776269²
21! − 2657058876 = 7147792818²
22! − 24923993276 = 33526120082²
23! − 130518272975 = 160785623545²
24! + 97216010329 = 787685471323²
25! + 2430400258225 = 3938427356615²

- Negative n helps for ten factorials and the biggest gains are at 9! (476 beats 729) and 12! (4604 beats 39169).
- No factorial past 1! can reach n = 0 because a prime between x/2 and x appears exactly once in x! and a perfect power of any kind needs every prime to appear a matching number of times (a multiple of 2 or 3 and so on). That makes n = 1 or n = −1 the best possible result from 2! upward which means 2! − 1 = 1² and 4! + 1 = 5² and 5! + 1 = 11² and 7! + 1 = 71² sit at the closest possible spot.
- From 9! to 25! the sign of n splits seven negative and ten positive because each factorial lands either in the upper half or the lower half of the gap between two squares in a way that behaves close to random.
