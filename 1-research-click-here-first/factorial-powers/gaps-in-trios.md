# Whole numbers that cannot be written as three powers or fewer

> **About this page:** An AI chatbot (Claude) ran this search on 30 November 2026 in a chat with the author of this repository and the author of this repository proposed both questions on the page (which numbers fail and how close each failing number gets with a small n added or subtracted). No other person has rechecked the search and the chatbot did not run a web search to check whether the lists are already published. The program files sit in boring-things/research-program-files/factorial-powers-scripts (gaps_search.py and gaps_nearest.py).

The rules match the page [trios-of-powers.md](trios-of-powers.md) because every base is 2 or more and every power is 2 or more and no power value is used twice (so 2² added a hundred times is not allowed). A search of every whole number up to 100 million found exactly 38 numbers that cannot be written as a sum of three or fewer such powers:

1 2 3 5 6 7 10 11 14 15 18 19 22 23 26 30
46 54 55 86 87 102 103 111 118 119 147 151 167
335 1391 1455 1607 1679 1775 1991
25887 26375

- Nothing fails between 26375 and 100 million and the chatbot's guess is that 26375 is the last failure because large numbers have so many cubes and higher powers below them that a failure would need every option to miss at once but the guess has no proof.
- Every failure from 151 upward leaves remainder 7 after division by 8 which is the form the proven three-square theorem blocks so three squares can never reach those numbers and each of those numbers also misses every combination that includes a cube or a higher power.
- Small numbers fail because few powers sit below them (only 4 and 8 and 9 and 16 and 25 and 27 sit under 30) and with no repeats allowed many small numbers have no combination that lands exactly. For example 30 fails because 4 + 25 = 29 and 4 + 8 + 16 = 28 both fall just short.
- Requiring exactly three powers (not one or two) adds 26 more failures for 64 in all with 26375 still the largest. The full list for exactly three is 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 22 23 24 25 26 27 30 31 32 34 35 36 41 43 46 54 55 58 59 64 86 87 91 96 102 103 111 118 119 128 130 147 151 167 223 335 1391 1455 1607 1679 1775 1991 25887 26375.

## How close each failing number gets

Every failing number from 7 upward sits 1 away from a number that works which means n is always +1 or −1 there. Each form below uses the fewest powers and then the smallest bases and both directions are shown when both tie:

1 = 2² − 3
2 = 2² − 2
3 = 2² − 1
5 = 2² + 1
6 = 2² + 2 or 2³ − 2
7 = 2³ − 1
10 = 3² + 1
11 = 2² + 2³ − 1
14 = 2² + 3² + 1
15 = 2⁴ − 1
18 = 2³ + 3² + 1
19 = 2² + 2⁴ − 1
22 = 2² + 2³ + 3² + 1
23 = 2³ + 2⁴ − 1
26 = 5² + 1 or 3³ − 1
30 = 2² + 5² + 1 or 2² + 3³ − 1
46 = 3² + 6² + 1 or 2² + 2⁴ + 3³ − 1
54 = 2² + 7² + 1
55 = 2³ + 2⁴ + 2⁵ − 1
86 = 2² + 3⁴ + 1
87 = 2³ + 2⁴ + 2⁶ − 1
102 = 2² + 2⁴ + 3⁴ + 1
103 = 2² + 10² − 1
111 = 2² + 5² + 3⁴ + 1 or 2⁴ + 2⁵ + 2⁶ − 1
118 = 6² + 3⁴ + 1
119 = 2² + 2⁴ + 10² − 1
147 = 5² + 11² + 1 or 3³ + 11² − 1
151 = 5² + 5³ + 1 or 3³ + 5³ − 1
167 = 3² + 2⁵ + 5³ + 1 or 2³ + 2⁵ + 2⁷ − 1
335 = 3³ + 2⁶ + 3⁵ + 1 or 2⁴ + 2⁶ + 2⁸ − 1
1391 = 6² + 5⁴ + 3⁶ + 1 or 5³ + 3⁵ + 2¹⁰ − 1
1455 = 10² + 5⁴ + 3⁶ + 1 or 5³ + 11³ − 1
1607 = 2⁵ + 3⁵ + 11³ + 1 or 2³ + 40² − 1
1679 = 2² + 7³ + 11³ + 1 or 2⁷ + 2⁸ + 6⁴ − 1
1775 = 5³ + 5⁴ + 2¹⁰ + 1 or 2⁴ + 2⁵ + 12³ − 1
1991 = 5³ + 29² + 2¹⁰ + 1 or 7³ + 5⁴ + 2¹⁰ − 1
25887 = 10³ + 21³ + 5⁶ + 1 or 92² + 132² − 1
26375 = 3⁶ + 21³ + 2¹⁴ + 1 or 2¹⁰ + 6⁵ + 26³ − 1

- The number 6 is the one failure past 3 that needs a step of 2 because both neighbors 5 and 7 also fail which leaves 4 and 8 as the nearest numbers that work.
- The forms with −1 often come out in pure powers of 2 because most large failures leave remainder 7 after division by 8 so adding 1 gives a multiple of 8 with few 1s in its binary digits (for example 335 + 1 = 336 = 256 + 64 + 16 which gives 335 = 2⁴ + 2⁶ + 2⁸ − 1).
- The last two failures 25887 and 26375 each have a working number on both sides which means the gaps in this world of three powers are single isolated numbers.
