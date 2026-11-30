# Each factorial from 0! to 25! written as two powers added together

> **About this page:** An AI chatbot (Claude) ran this search on 30 November 2026 in a chat with the author of this repository and the author of this repository proposed the question and the ranking rule (smaller bases win so 3⁶ would beat 6³). No other person has rechecked the search and the chatbot did not run a web search to check whether the list is already published. The program files sit in boring-things/research-program-files/factorial-powers-scripts (pairs_small_base_search.py and pairs_cube_search.c).

The question asks for x! = a^p + b^q where every base is a positive whole number and every power is 2 or more. The winning pair for each factorial is the pair with the smallest largest base. The search covered every possible pair for every factorial from 0! to 25! which means a line that says "no pair" has no pair at all under these rules.

0! = 1 has no pair
1! = 1 has no pair
2! = 1² + 1²
3! = 6 has no pair
4! = 2³ + 2⁴
5! = 120 has no pair
6! = 12² + 24²
7! has no pair
8! has no pair
9! = 6⁷ + 288²
10! through 18! have no pair
19! = 132480³ + 345427200²
20! has no pair
21! = 2769984³ + 5462360064² (a second pair 2173500³ + 6389296200² loses because the second square base is larger)
22! through 25! have no pair

- 4! = 2³ + 2⁴ joins the all-twos family on the page [all-twos.md](all-twos.md) because 24 = 8 + 16 uses base 2 twice with the neighboring powers 3 and 4.
- 9! = 6⁷ + 288² echoes another list because 288² = 82944 is also the n in 13! + 82944 = 78912² on the page [nearest-powers.md](nearest-powers.md) and the chatbot found no reason that ties 9! to 13! so the echo looks like a coincidence.
- 0! and 1! fail because the smallest sum of two positive powers is 1² + 1² = 2 while a base of 0 would give 0² + 1² = 1.

## Why most factorials from 7! upward have no pair

A whole number is a sum of two squares only when every prime that leaves remainder 3 after division by 4 appears an even number of times among the factors of the number. For every factorial from 7! to 25! at least one such prime (3 or 7 or 11 or 19 or 23) appears an odd number of times (for example 7 appears exactly once in 7! through 13!) which rules out two squares and forces any pair to use a cube or a higher power. Pairs with cubes are rare because cubes are spread far apart which explains why 19! and 21! are the only large factorials with a pair.

The search checked every pair with a smaller base up to 1000000 and then checked every cube base up to the cube root of x! for 20! through 25! with a C program. That covers every remaining case because two squares are already ruled out and a fifth or higher power with a base over 1000000 is larger than 25!.
