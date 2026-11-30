# Factorials written as three or more powers added together

> **About this page:** An AI chatbot (Claude) ran every search on this page on 30 November 2026 in a chat with the author of this repository and the author of this repository proposed the rules (no base of 1 and no power of 1 and no power used twice). No other person has rechecked the numbers and the chatbot did not run a web search to check whether the results are already published. The program files sit in boring-things/research-program-files/factorial-powers-scripts (binary_power_count.py and trios_examples_small.py and trios_examples_large.py and trios_test_to_300.py).

Under those rules every factorial from 4! upward can be written as a sum of powers while 0! and 1! and 2! fail because each is smaller than the smallest allowed power (2² = 4) and 3! = 6 fails because 4 is the only allowed power under 6 and the leftover 2 is not a power.

## The lowest possible base works every time: base 2

Every factorial from 4! upward is divisible by 4 which means the binary digits of the factorial hold a 0 in the ones place and the twos place so every 1 in the binary digits stands for a power of 2 with an exponent of 2 or more. Binary never uses a power twice which means each factorial is already a sum of different powers of 2:

4! = 2³ + 2⁴
5! = 2³ + 2⁴ + 2⁵ + 2⁶
6! = 2⁴ + 2⁶ + 2⁷ + 2⁹
7! = 2⁴ + 2⁵ + 2⁷ + 2⁸ + 2⁹ + 2¹²

Base 2 is the smallest base allowed so no other sum can beat these on base but the number of terms grows (10! needs 11 powers of 2 and 15! needs 18 and 25! needs 30).

## The fewest powers for each factorial

One power is impossible because no factorial past 1! is a perfect power and two powers work only for 4! and 6! and 9! and 19! and 21! (see [pairs-of-powers.md](pairs-of-powers.md)). Every other factorial from 5! to 25! takes exactly three powers. The examples below show one form each and the chatbot did not search for the smallest bases among the three-power forms:

4! = 2³ + 2⁴
5! = 2² + 4² + 10²
6! = 12² + 24²
7! = 12² + 36² + 60²
8! = 80² + 104² + 152²
9! = 6⁷ + 288²
10! = 64² + 336² + 152³
11! = 3088² + 3616² + 4160²
12! = 246² + 854² + 782³
13! = 29600² + 45536² + 57248²
14! = 103040² + 170464² + 217952²
15! = 587680² + 660160² + 725600²
16! = 2350720² + 2640640² + 2902400²
17! = 9144192² + 10888320² + 12390144²
18! = 43895040² + 46195968² + 48389376²
19! = 132480³ + 345427200²
20! = 803509760² + 900536320² + 988083200²
21! = 2769984³ + 5462360064²
22! = 18050782720² + 19356304384² + 20579199488²
23! = 44396715520² + 92829604352² + 123545995264²
24! = 340474135552² + 545628520960² + 59137216³
25! = 488218499072² + 3178439259648² + 172918208³

The proven three-square theorem says a whole number is a sum of three squares unless the number becomes 7 more than a multiple of 8 after every factor of 4 is divided out. The factorials 10! and 12! and 24! and 25! land on that blocked form which is why their three-power forms swap one square for a cube.

## Every factorial from 4! to 300! needs three powers or fewer

A second search found a form with three powers or fewer for every factorial from 4! to 300! and none needed a fourth power. The answer has to say "or fewer" because no three different allowed powers add to 4! = 24 (the allowed powers under 24 are 4 and 8 and 9 and 16) while two powers work (2³ + 2⁴).

Up to 300! the factorials that land on the blocked form for three squares are 10 and 12 and 24 and 25 and 48 and 49 and 54 and 60 and 78 and 91 and 96 and 97 and 107 and 114 and 120 and 121 and 142 and 151 and 167 and 170 and 172 and 180 and 192 and 193 and 212 and 222 and 226 and 238 and 240 and 241 and 246 and 252 and 270 and 279 (34 factorials in all) and every one of them worked as two squares plus a cube.

The blocked factorials come in neighbor pairs such as 24 and 25 and 48 and 49 and 96 and 97 and 120 and 121 and 192 and 193 and 240 and 241 because in each pair the second number leaves remainder 1 after division by 8. Multiplying by a number with remainder 1 leaves the remainder after division by 8 unchanged and the next factorial is the previous factorial times that number so a blocked factorial passes the block on to the next factorial.

## The chatbot's guess for all factorials

The chatbot's guess is that every factorial from 4! upward can be written as three powers or fewer and the guess rests on counting rather than on a proof. The three-square theorem already covers every factorial that avoids the blocked form. For a blocked factorial a huge number of cubes sit below the factorial and each cube subtracted leaves a remainder with a small but real chance of being two squares added together so the expected number of working forms grows far beyond the number of atoms in the universe. The chatbot does not know of a theorem that rules out every one of those chances failing at once which is why the claim stays a guess.

The page [gaps-in-trios.md](gaps-in-trios.md) lists every whole number up to 100 million that cannot be written as three powers or fewer and the largest one found is 26375. Every factorial from 8! upward is bigger than 26375 (8! = 40320) and the smaller factorials 4! and 5! and 6! and 7! (24 and 120 and 720 and 5040) are not on that list which means the guess above holds for every factorial if 26375 really is the last number that fails.
