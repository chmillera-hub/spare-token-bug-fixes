# Ranking of number sequences on growing ten sided rooms and the patterns behind the scores

> **About this page:** One AI model (Claude) wrote this page on 27 and 28 November 2026 from a back and forth chat with the author of this repository. The author asked for a ranking of sequences on the ten sided rooms and sent screenshots of single runs and asked what pattern each picture shows. The chatbot ran the counts and wrote the explanations. The numbers are measurements from the program [shapes-animation.html](shapes-animation.html) in this folder and from the programs in the folder boring-things/research-program-files/prime-mazes-scripts/shape-grid-scripts. The facts about last digits are standard arithmetic and the page claims no new result. No other person has reviewed the page yet.

> **Correction on 28 November 2026:** An earlier version of this page used rooms that the page called ten sided although each room had an eight sided outline that carried ten doors. The author of this repository then set the rule that the number of doors must equal the number of sides. Every result for ten sided rooms on this page was rerun on regular ten sided rooms with bow tie shaped fill in rooms and the numbers below are the rerun numbers.

## The setup

Each large room is a regular ten sided shape with one door on each side. Regular ten sided shapes cannot cover a flat surface alone so the rooms sit in staggered rows and each gap between two rooms of a row is a fill in room shaped like a bow tie with 6 sides. The picture [ten-sided-bow-ties.png](ten-sided-bow-ties.png) shows the tiling.

The picture starts with one ten sided room. Each number picks one of the 10 doors so the door is the last digit of the number.

- Door 0 leads up through a bow tie into the room two rows above.
- Door 1 leads into the room one row up and half a room to the right.
- Doors 2 and 3 lead through the bow tie on the right into the next room of the same row.
- Door 4 leads into the room one row down and half a room to the right.
- Door 5 leads down through a bow tie into the room two rows below.
- Door 6 leads into the room one row down and half a room to the left.
- Doors 7 and 8 lead through the bow tie on the left into the next room of the same row.
- Door 9 leads into the room one row up and half a room to the left.

A bow tie reads no number. A door that leads into a bow tie places the bow tie as an extra room and the walk passes straight through. The score is the number of rooms placed plus the longest walk through open doors that never enters a room twice. A bow tie counts as a room placed and does not count as a step of the walk. Each sequence got 3600 numbers. The words at least mean the search for the longest walk ran out of time.

The highest possible score with 3600 numbers is 10802 because every step can add at most 2 rooms (a bow tie and a ten sided room) and the walk can hold at most 3601 ten sided rooms.

## The ranking

1. x cubed plus x: 10802 (7201 rooms plus a walk of 3601) which is the highest possible score
2. Factorials: 10796 (7196 plus 3600)
3. Catalan numbers: at least 10219 (6791 plus 3428)
4. Doubling numbers: at least 9002 (5401 plus 3601)
5. 2 times x squared minus 1: at least 7931 (5041 plus 2890)
6. Tripling numbers: at least 7213 (5401 plus 1812)
7. Whole primes: at least 6718 (4300 plus 2418)
8. Last digit of each prime: at least 6718 (the same walk as whole primes)
9. Divisor counts: at least 6362 (4063 plus 2299)
10. Count of smaller numbers that share no factor: at least 6246
11. Digits of the primes written in one row: at least 5297 (4027 plus 1270)
12. Prime gaps: at least 5158
13. x squared plus x plus 41: 5042 (2881 plus 2161)
14. x squared minus x plus 1: 5042 (2881 plus 2161)
15. Collatz step counts: at least 4642
16. Running totals of the primes: at least 4241
17. Digits of the golden ratio: at least 3326
18. Digits of e: at least 3183
19. Digits of pi: at least 3003
20. Random digits: about 2890 on average over 10 runs
21. Digits of the square root of 2: at least 2812
22. Partition numbers: at least 2804
23. Recaman sequence: at least 871
24. Whole part of n times the natural logarithm of n: at least 595
25. Fibonacci numbers: at least 101
26. Counting numbers: 26
27. Cube numbers: 26
28. x to the power 5: 26
29. Running totals of 1 + 2 + 3 + 4: 26
30. x squared plus 1: 16
31. Square numbers: 13
32. x to the power 4: 9

The picture [ten-patterns.png](ten-patterns.png) shows ten of these runs.

## What separates the top from the bottom?

- The top sequence reaches the highest possible score. The last digits of x cubed plus x repeat as 2 0 0 8 0. Every one of those doors passes through a bow tie so every step adds 2 rooms and one cycle moves the walk 6 rows up with no step back.
- Every factorial from 120 onward ends in 0 so the walk goes straight up through one bow tie after another.
- The bottom eight sequences are closed loops. Each has last digits that repeat in a short cycle whose doors cancel out. The picture stops growing within the first 14 numbers (60 for the Fibonacci numbers) and every later number only raises towers.
- The digits of pi and e and the golden ratio and the square root of 2 land close to random digits.

## Do the last digits of every polynomial repeat?

Yes for every polynomial with whole number coefficients. Adding 10 to x does not change the last digit of x so the value at x and the value at x plus 10 end in the same digit. The cycle length is 1 or 2 or 5 or 10.

On the ten sided rooms a polynomial walk therefore has one of two fates. When the doors of one cycle cancel the picture freezes into a small loop. When the doors do not cancel the walk shifts by the same step after every cycle and marches in a straight band.

- **Square numbers.** The last digits are 1 4 9 6 5 6 9 4 1 0. The walk goes out two rooms and returns and then goes out three rooms the other way and returns. The picture is 6 ten sided rooms and 1 bow tie. Two end rooms get one visit in each lap and the other four rooms get two visits.
- **x squared minus x plus 1.** The last digits are 1 3 7 3 1. The walk steps up and right and then right and then straight back left and then right again and then up and right. One cycle moves the walk 2 rooms right and 2 rows up and two of every five numbers are spent on a step back. That is why this formula scores 5042 and not near the top.
- **2 times x squared minus 1.** The last digits are 1 7 7 1 9. One cycle moves the walk one and a half rooms left and 3 rows up with no step back.
- **Counting numbers and cube numbers and x to the power 5.** Each cycle uses every door once. A regular ten sided room looks the same after a half turn so each door is cancelled by the opposite door and the walk closes a ring of 10 ten sided rooms and 6 bow ties.

A formula with a fraction can have a longer cycle: the running totals of 1 + 2 + 3 + 4 repeat every 20 values.

## Why do whole primes climb on ten sided rooms?

Every prime after 5 ends in 1 or 3 or 7 or 9 so only four doors are used. Door 3 leads one room right and door 7 leads one room left so those two cancel. Door 1 and door 9 both lead one row up. So the net push is one row upward for about every two primes.

- Among the first 3600 primes 892 end in 1 and 910 end in 3 and 903 end in 7 and 893 end in 9.
- The walk ended 1783 rows above the start which is 0.495 rows for each prime.
- The walk ended 7.5 rooms right of the start and stayed between 8 rooms left and 11.5 rooms right.
- The walk stepped back into an old room 558 times. In 546 places a prime that ends in 3 sits next to a prime that ends in 7 and each such pair sends the walk one room sideways and straight back.

## What do the digits of the golden ratio do?

The first 3481 digits make a wandering cloud that drifted up and to the right. The walk ended 43 rooms right and 134 rows up. The cloud measures 72 rooms wide and 171 rows tall and holds 1682 different ten sided rooms.

- In 2000 walks with random digits the average cloud measured about 65 rooms wide and 102 rows tall.
- The digit 6 showed up 309 times and the digit 5 showed up 330 times where an even spread gives about 348. Both of those digits push downward so the shortage left the walk drifting up.
- 5.8% of the 2000 random walks ended farther from the start. So the drift is within what chance produces and the page does not claim a property of the golden ratio.

## What happens with counting numbers on the Einstein hat tile?

The walk places 44 hats and then falls into a closed circuit. The hat runs read the counting numbers from 10 upward. The hat results do not depend on the ten sided rooms.

- The last new hat was placed at the 57th number. No hat was placed after that in 3249 numbers.
- The walk then repeats the same lap every 28 numbers. One lap visits 17 hats once and 4 hats twice and spends 3 numbers on doors where no hat fits.
- The first 23 hats form the approach path and get one visit each with two exceptions. Hats 24 to 44 form the circuit.
- A hat has 14 doors so the door count returns every 14 numbers and the lap takes two turns of that count.

## Is there a pattern in Collatz step counts on the hat tile?

Yes. Neighboring numbers often take the same number of Collatz steps.

- For the numbers 1 to 3600 a number has the same step count as the number before in 1416 of 3599 cases which is 39.3%. The longest run of equal step counts is 14 numbers.
- Of those 1416 repeats 633 placed a new hat and 262 stepped back into an old hat and 521 hit a door where no hat fits.
- When no hat fits the walk stays put. A repeat then tries the same door and fails again. More than half of the 951 failed steps happened on a repeat.
- The same step counts in shuffled order (20 shuffles) averaged 1268 hats and 747 failed steps and 1586 steps back. The true order gave 1470 hats and 951 failed steps and 1180 steps back. So the order of the step counts matters and not only which values appear.

The page says nothing about whether the Collatz conjecture is true.

## How does this connect to food and shelter and deep human connection?

A ranking of number walks does not feed or house a person. The tie is that the work sits in public for free. A person who wonders why a picture freezes or marches or wanders can read the reason here without paying for the answer and can spend the saved hours on earning a meal or keeping a home or on a long talk with another person about what matters to both of them.

## What was not checked

- No other person has rerun the programs.
- The longest walk is a lower bound wherever the page says at least. Neighbors in the middle of the ranking could swap places with a longer search.
- The ranking used 3600 numbers and a different count could reorder the middle of the list.
- The chatbot traced the short cycles with a program that uses only the door directions and compared the traces with runs of the full program.
