# Using each digit from 1 to 9 exactly once to build every number

> **About this page:** An AI chatbot (Claude) ran this search on 30 November 2026 from a puzzle that the author of this repository proposed. No other person has rechecked the search but a separate exact calculator recomputed every example below and every example matched its number and used each digit from 1 to 9 exactly once. The program files sit in boring-things/research-program-files/digit-building-scripts.

The rules give a hand of nine digits (one each of 1 and 2 and 3 and 4 and 5 and 6 and 7 and 8 and 9) and every equation must use all nine digits exactly once. The digits may be joined with addition and subtraction and multiplication and division and exponents (stacked exponents too) and parentheses and factorials and the original digits may be glued into longer numbers in any order (such as 96 or 31).

## Result: every number from 1 to at least 8000000

The search found an expression for every whole number from 1 to 8000000 and found no gap anywhere in that range which means the true record is higher than 8000000. The search stopped at 8000000 because each extra million took several more minutes of computing and nothing in the results hinted at a nearby ceiling.

The search could not try every possible expression because nine digits allow far too many. The program first built every value (up to 10^9) that each group of four digits or fewer can make and every value that each group of five digits can make. Then the program joined each group of five digits with the other four digits by adding and subtracting and multiplying and dividing and taking powers. A search that also joined groups of six and three digits or seven and two digits would find even more numbers which means every gap a smaller search finds is only a gap for that search.

Earlier passes with less joining showed how the reach grows with effort because joining each group of five digits with small values (between −30 and 30) from the other four digits reached every number to 579202 and widening the small values to the range from −300 to 300 reached every number to 2736394 and the full joining reached past 8000000.

## Examples

Each example below uses each digit from 1 to 9 exactly once. The program picked the first form that the program found so some small numbers come out in long roundabout forms.

- 1 = 1 × ((5 + 4)! − (2 × 3)!) + 8 + 6! − 7 − 9!
- 2 = 2 + (5 + 4)! − (3!)! − 1 + 8 + 6! − 7 − 9!
- 3 = 2 + 1 × ((5 + 4)! − (3!)!) + 8 + 6! − 7 − 9!
- 10 = 2 + 5^(4! ÷ 3!) − 1 + 7 × (8 − 96)
- 100 = 2 + (3!)! − 5! ÷ 4! − 1 + 7 × (8 − 96)
- 1000 = 4 + 52 × 31 + 7 × (8 − 96)
- 2026 = 2 + 5! × (1 + 4! − 3) + 7 × (8 − 96)
- 10000 = 4! + (3!)! × (15 − 2) − 7 × (8 − 96)
- 28403 = 8! + 9 × 76 − (1 + 5 × (4 + 3)! ÷ 2)
- 100000 = 2 × 4! × (1 + 5! + (3!)!) + (9! − 7!) ÷ 6 − 8
- 579203 = (41 + 5! × 3!)^2 − (7! ÷ 6! − 89)
- 1000000 = 5! × (4! − 3!)^(2 + 1) + 8! × 67 ÷ 9
- 2736395 = 3 × (4^5 − 1)^2 + 8 − 7! × 6! ÷ 9
- 5000000 = (1 − 3) × (2 × 5)^4 × (6 − (9 − 7)^8)
- 7654321 = 21 × (5 + 4)! − 3! − (9 × 6! − 7 − 8!)
- 7999999 = (2 − 31 × 45) × (9 + 8 − (7! + 6!))
- 8000000 = 1 × 4 × 5^(2 + 3) × 8! × (7! + 6!) ÷ 9!
