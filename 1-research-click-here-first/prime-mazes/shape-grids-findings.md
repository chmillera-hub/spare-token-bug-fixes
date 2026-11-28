# Questions about door mazes on other shapes of room and on pictures that grow

> **About this page:** One AI model (Claude) wrote this page on 27 November 2026 from a back and forth chat with the author of this repository. The author proposed every test and every rule on this page: hexagon rooms in place of square rooms and counting numbers on both shapes and other shapes of room and the Einstein hat tile and pictures that grow from one room and squares that read no numbers and towers that show visits. The chatbot wrote the programs and ran the counts. The numbers are measurements from the program [shapes-animation.html](shapes-animation.html) in this folder and from the programs in the folder boring-things/research-program-files/prime-mazes-scripts/shape-grid-scripts. The outline of the hat tile is the published shape and the page claims no new result about the hat tile. No other person has reviewed the page or the programs yet.

> **Correction on 28 November 2026:** An earlier version of this page used rooms that the page called ten sided although each room had an eight sided outline that carried ten doors. The author of this repository then set the rule that the number of doors must equal the number of sides. Every result for ten sided rooms on this page was rerun on regular ten sided rooms with bow tie shaped fill in rooms and the numbers below are the rerun numbers.

## The rule that every test shares

Each room reads one number and opens one door. The doors of a room are counted clockwise starting from the door that points most nearly north. The count goes around again when the number is larger than the number of doors so a 7 in a room with 6 doors opens door 1.

The three part score is the same score as on the square grid pages in this folder: the size of the largest region of connected rooms plus the number of rooms on the longest walk that never visits a room twice plus 1 point for each outside door where a player could enter and walk through to the opposite side of the grid.

## What changes when the rooms are hexagons?

The program [hexagon-animation.html](hexagon-animation.html) draws the same maze with hexagons. A hexagon has 6 doors so the digits 0 and 6 open the same door and so do 1 and 7 and 2 and 8 and 3 and 9. The digits 4 and 5 each have a door to themselves. The digits of pi on a hexagon grid of size 12 scored 45 of 336.

The pictures [pi-small-grids.png](pi-small-grids.png) and [pi-large-grids.png](pi-large-grids.png) show the digits of pi on squares and on hexagons side by side for four grid sizes.

## How many kinds of pattern do the counting numbers make?

The counting numbers 1 2 3 4 make exactly as many kinds of pattern as a room has doors.

- On hexagons there are 6 kinds. The kind depends on the remainder when the length of a row is divided by 6.
- On squares there are 4 kinds. The kind depends on the remainder when the length of a row is divided by 4.
- The kinds fall into three families on both shapes. A row length that is a multiple of the number of doors gives vertical bands because every room in a column opens the same door. A row length that is one more or one less than a multiple gives diagonal bands because the door shifts by one from each row to the next. Every other row length gives small closed tiles.

The pictures [small-hexagons-counting.png](small-hexagons-counting.png) and [large-hexagons-counting.png](large-hexagons-counting.png) show hexagon grids of sizes 12 to 17 and 30 to 35. The pictures [counting-on-small-squares.png](counting-on-small-squares.png) and [counting-on-large-squares.png](counting-on-large-squares.png) show square grids of sizes 12 to 15 and 32 to 35.

## Do hexagons score higher than squares on random digits?

Yes in most trials. A hexagon grid beat a square grid of the same size in 63% to 83% of trials with random digits across grid sizes from 12 to 60 when both were scored as a percentage of the highest possible score. One likely reason is that a room with more doors has more neighbors to join.

## Which other shapes of room were tried?

The program [shapes-animation.html](shapes-animation.html) switches between seven shapes.

- Triangles with 3 doors.
- Squares with 4 doors.
- Five sided rooms with 5 doors in the pattern known as the Cairo tiling.
- Hexagons with 6 doors.
- Eight sided rooms with squares between them.
- Ten sided rooms with bow tie rooms between them. Each large room is a regular ten sided shape with one door on each side. Regular ten sided shapes cannot cover a flat surface alone so the rooms sit in staggered rows and each gap between two rooms of a row is a fill in room shaped like a bow tie with 6 sides and 6 doors. The picture [ten-sided-bow-ties.png](ten-sided-bow-ties.png) shows the tiling.
- The Einstein hat tile with 13 sides. One side is twice as long as the short sides and holds two doors so a hat has 14 doors.

Average scores for random digits at grid size 12 as a percentage of the highest possible score (400 runs each with every room reading a digit): triangles 9.0% and squares 10.4% and five sided rooms 10.9% and hexagons 11.5% and the eight sided mix 14.0% and the ten sided mix 11.9%. The picture [six-grids-pi.png](six-grids-pi.png) shows the digits of pi on the six grids.

## What happens when the picture grows from one room?

The author proposed a second mode. The picture starts with one room. Each number picks a door of the room where the walk stands. A new room appears behind the door when the space is empty and the walk steps into the new room. When an old room already sits behind the door the door opens and the walk steps into the old room.

For the hat tile a new hat can often sit against a door in several ways. The number divided by 14 with the remainder dropped picks one way from the list of ways that do not overlap any hat. A step where no hat fits leaves the picture unchanged. The program checked that every hat covers exactly 8 small kites and that no two hats overlap in every run.

Findings from 3600 numbers unless a line says otherwise:

- Counting numbers freeze on every shape tried because the doors get picked in clockwise order which walks the path around a small circle. The picture stops at 4 rooms on triangles and 4 on squares and 5 on five sided rooms and 6 on hexagons and 44 on hat tiles.
- Whole primes on squares make a flat line of 34 rooms because every prime after 2 is odd so only the east door and the west door get picked.
- Whole primes on hexagons never step back because every prime after 3 leaves a remainder of 1 or 5 when divided by 6 and both of those doors point upward. The result is 3599 rooms in one thin zigzag column.
- Prime gaps on squares make a straight vertical line of 683 rooms because every gap after the first is even.
- Prime gaps on hexagons stay inside a strip 7 units wide and 650 units tall. A likely reason is that a gap with remainder 2 and a gap with remainder 4 must take turns.
- Digits of pi and random digits make wandering clusters with many loops on every shape.
- Whole primes on hat tiles grow a long ribbon of 1863 hats and 927 of those hats are mirrored. The chatbot did not work out why the ribbon leans one way.
- Prime gaps on hat tiles make a thin chain of 2328 hats and only 117 of those hats are mirrored.

The picture [growing-rooms.png](growing-rooms.png) shows twelve growing pictures after 900 numbers each.

## What should happen to the fill in rooms between the large rooms?

The eight sided grid has squares between the large rooms and the ten sided grid has bow tie rooms between the large rooms. The author tried four rules and both kinds of fill in room follow the same rules. Every score in this section is on a grid of size 12 which holds 113 rooms on the eight sided grid and 120 rooms on the ten sided grid with 64 large rooms on each.

- **Fill in rooms read numbers like any room.** Digits of pi scored 31 of 258 on the eight sided grid and 91 of 286 on the ten sided grid. Random digits averaged 14.0% and 12.0% over 100 runs.
- **Fill in rooms read no numbers and start with every door open.** The whole grid is one region before the first number is read so two of the three score parts stop measuring anything. The picture [open-fill-in-rooms.png](open-fill-in-rooms.png) shows this rule.
- **Fill in rooms read no numbers and start with every door closed.** The scores drop because the fill in rooms stop opening doors. Random digits averaged 6.0% and 4.7%.
- **Fill in rooms read no numbers and a fill in room disappears when a large room picks a door into that room.** A fill in room that has disappeared keeps every door open. The scores land in a middle range that still differs from one sequence to the next. The picture [disappearing-fill-in-rooms.png](disappearing-fill-in-rooms.png) shows the digits of pi on both grids under this rule.

The author then set one more rule for the longest walk: a fill in room that reads no numbers is not a step of the walk. A walk passes from one large room straight to another large room when a fill in room joins the two rooms. The highest possible score is then 209 on the eight sided grid (113 rooms plus 64 large rooms plus 32 outside doors) and 230 on the ten sided grid (120 rooms plus 64 large rooms plus 46 outside doors).

Scores under the disappearing rule with the walk rule (each score is a lower bound because the search for the longest walk ran out of time):

- Digits of pi: 132 of 209 on the eight sided grid and 140 of 230 on the ten sided grid.
- Digits of the primes written in one row: 157 of 209 and 148 of 230.
- Whole primes: 169 of 209 and 82 of 230. The ten sided score is low because primes end in 1 or 3 or 7 or 9 and only doors 3 and 7 lead into a bow tie on that grid.
- Counting numbers: 156 of 209 and 182 of 230.
- Prime gaps: 47 of 209 and 166 of 230. The eight sided score is low because even numbers pick only the straight doors on that grid so no square ever disappears.
- Random digits averaged 63.0% on the eight sided grid and 65.5% on the ten sided grid over 100 runs each.

## Which new number sequences were added?

The program offers 25 more sequences: seven polynomial formulas and the terms of sums such as the Fibonacci numbers and the factorials and the Catalan numbers and the partition numbers plus Collatz step counts and divisor counts and the Recaman sequence and the digits of e and of the square root of 2 and of the golden ratio. A term too large for the program to hold exactly is replaced by the remainder after dividing by 10090080 because that remainder picks the same door in a room with any number of doors from 1 to 16.

- x squared on a square grid makes clean vertical stripes because a square number leaves a remainder of 0 or 1 when divided by 4.
- A formula whose values are all odd (such as x squared plus x plus 41) freezes at 2 or 3 rooms on growing squares and never steps back on growing hexagons.
- A formula with many even values (such as x squared) does the reverse: one straight line of 3601 squares and a freeze at 4 rooms on hexagons.
- Fibonacci numbers on growing squares make one flat line of 2401 rooms because the remainders of the Fibonacci numbers repeat in a short cycle.
- Collatz step counts on growing squares make a web of thin corridors with 2340 rooms.
- The Recaman sequence on growing hexagons makes a compact cluster of 203 rooms because the walk keeps stepping back into old rooms.

The picture [new-sequences.png](new-sequences.png) shows ten of these runs.

## How are repeat visits shown?

A room in a growing picture can be visited many times. The author asked for stacks and for a view like a landscape. The stacks view draws one more outline for each visit. The landscape view tilts the picture and draws each room as a tower whose height is the number of visits. A number on top shows the true count once a stack stops rising. In 1600 terms of the Recaman sequence on hexagons the most visited room was visited 52 times. The picture [visit-towers.png](visit-towers.png) shows eight runs.

## How is a growing picture scored?

The author set the score of a growing picture as the largest region plus the longest walk with no extra points for a room that was visited more than once. The largest region is the largest group of rooms joined through open doors. The longest walk is the longest route through open doors that never enters a room twice and the program draws that route as a red line. A square that reads no numbers counts as a room of the region and does not count as a step of the walk.

- In every growing run the largest region equaled the number of rooms placed because each new room appears through a door that opens at that same moment. So the region part measures how many different rooms a sequence reached.
- Whole primes on hexagons with 3600 numbers scored exactly 7198 which is 3599 rooms plus a walk of 3599 rooms because the picture is one chain with no branches.
- Digits of pi on hexagons with 3600 numbers scored at least 3441 which is 2114 rooms plus a walk of at least 1327 rooms.
- Digits of pi on hat tiles with 3600 pairs of digits scored at least 1730 which is 1329 rooms plus a walk of at least 401 rooms.
- Counting numbers on ten sided rooms scored exactly 26 which is 16 rooms plus a walk of 10 rooms.

The program also lets a reader pinch a growing picture with two fingers to zoom in up to 40 times and drag the picture with one finger. The program opens on the ten sided rooms in growing mode with the landscape view.

## Which sequences walk in a closed loop?

Some sequences return to the starting room again and again so the picture stops growing and only the towers rise.

- **Counting numbers.** The walk returns to the start after every 4 numbers on squares and every 6 on hexagons and every 8 on eight sided rooms and every 10 on ten sided rooms. The reason is that each of these rooms looks the same after a half turn. One lap picks every door once so each step is cancelled by the step through the opposite door. On ten sided rooms the ring holds 10 ten sided rooms and 6 bow ties.
- **Running totals of 1 + 2 + 3 + 4.** The last digits of the totals repeat every 20 numbers and the walk on ten sided rooms is back at the start after every 20 numbers. The picture is a cluster of 11 ten sided rooms and 4 bow ties.
- **Fibonacci numbers on ten sided rooms.** The last digits of the Fibonacci numbers repeat every 60 numbers which is a known fact. The walk is back at the start after every 60 numbers so the picture stays at 65 rooms (39 ten sided rooms and 26 bow ties) and 138 open doors from 60 numbers up to 3600 numbers. The most visited room had 4 visits after 60 numbers and 240 visits after 3600 numbers. The page [order-test-findings.md](order-test-findings.md) shows why the sideways part of the lap cancels. On eight sided rooms the same numbers drift by a fixed diagonal step every 60 numbers and never close (4205 rooms after 3600 numbers).

## What pattern do the digits of the primes make on ten sided rooms?

The digits of the primes written in one row make loops inside loops. The cause is the first digit. Every prime in a long stretch starts with the same digit so the walk is pushed through the same door once for each prime until the first digit changes. The ten doors are numbered clockwise so a rising first digit turns the push around the clock.

With 3600 digits the small loop is the primes with 3 digits and the large arc is the primes with 4 digits up to 7499. Measured drift for each prime with 4 digits:

- First digit 1 (135 primes): 0.51 rooms right and 1.59 rows up.
- First digit 2 (127 primes): 0.98 rooms right and 0.46 rows up.
- First digit 3 (120 primes): 1.05 rooms right and 0.47 rows up.
- First digit 4 (119 primes): 0.60 rooms right and 0.50 rows down.
- First digit 5 (114 primes): 0.03 rooms left and 1.53 rows down.
- First digit 6 (117 primes): 0.53 rooms left and 0.48 rows down.

A prediction matched closely. The prediction adds the door of the first digit plus zero for the middle digits (all ten doors cancel on average) plus half a row upward for the last digit (the doors 1 and 3 and 7 and 9 average to half a row up). The prediction gives 0.50 rooms right and 1.50 rows up for first digit 1 and 0.50 rooms right and 0.50 rows down for first digit 4.

The second digit does the same on a smaller scale because about ten primes in a row share a second digit. By the same reasoning the primes with 5 digits should trace a loop about 8 times wider. The page [order-test-findings.md](order-test-findings.md) ran that test and measured 7.69 times as wide.

The loops come from how primes are written in base ten. Any list of rising numbers written in one row would curl in a similar way.

## Why do whole primes climb straight up on hexagons?

Every prime after 3 leaves a remainder of 1 or 5 when divided by 6. A prime with remainder 1 picks the upper right door of a hexagon and a prime with remainder 5 picks the upper left door. Both doors point upward so the walk climbs one row for each prime and never turns back.

The sideways position is a running tally of the two kinds of prime.

- Among the first 3600 primes there are 1787 with remainder 1 and 1811 with remainder 5.
- The walk ended 24 steps left of the start and never went more than 33 steps left and never crossed to the right of the start.
- The primes picked the same door twice in a row 40.1% of the time. A fair coin would give 50%. The extra switching makes the path a tight zigzag.

Both the small lead of remainder 5 and the avoidance of repeats are known effects in the study of primes. The page [random-questions.md](../prime-richness/random-questions.md) measures the same two effects on a circle.

## What happens when a room reads the first digits of a running total or of a fraction?

The author asked for the sum 1 + 1/2 + 1/3 + 1/4 with only the first digits of each step used to pick the door. The program has two such choices and a menu for how many digits to read. Every run below is on growing ten sided rooms with 3600 steps.

**Running totals.** Each step adds one more term and reads the first digits of the total as one whole number. With 3 digits the totals 1 and 1.5 and 1.8333 and 2.0833 become 100 and 150 and 183 and 208.

- 1 digit: a few straight lines that each run about 2.7 times longer than the one before because the first digit changes at steps 4 and 11 and 31 and 83 and 227 and 616 and 1674. Each of those is about e times the one before since the total grows like the natural logarithm of the step number. The score is 10358 with no step back.
- 2 digits: a clean spiral where each loop is about 2.7 times larger than the loop inside. One trip around the ten doors takes the total up by exactly 1. The score is 9317 with 2 steps back.
- 3 digits: tightly packed loops that each grow by about 1.1 times. The score is at least 7817.
- 4 and 5 and 6 digits: a dense cluster and then curls and straight runs because the last digit read jumps several doors at each step until the terms shrink. The scores are at least 782 and 978 and 1934.

**Each fraction read alone.** The author then asked for each fraction 1/n read alone so that 1/3 reads as 3 or 33 or 333 and 1/4 reads as 2 or 25 or 250. A second menu sets where the digits start.

- Starting at the first digit that is not zero with 1 digit: a chain of straight lines that grows ten times longer in each round because the first digit falls from 9 to 1 as n climbs from 11 to 100 and the same fall repeats from 101 to 1000. The score is at least 8498.
- Starting at the first digit that is not zero with 2 digits: three nested spirals where each is a ten times larger copy of the one before. The score is at least 6782 with 43 steps back.
- Starting at the first digit that is not zero with 3 and 4 and 6 digits: overlapping nests and then wandering clusters. The scores are at least 3405 and 973 and 2793.
- Starting right after the decimal point: once n passes 10 for 1 digit or 100 for 2 digits or 1000 for 3 digits every fraction reads as 0 so the walk goes straight up. The scores are 10794 and 10736 and at least 10144. With 4 digits the cutoff is 10000 which is past the end of the run so the picture is a growing spiral with a score of at least 9316.

The pictures [running-total-digits.png](running-total-digits.png) and [fraction-digits.png](fraction-digits.png) show these runs.

## What else did the program gain?

- A list of finished growing walks at the bottom of the page. Each entry shows a small copy of the finished picture and the score and the settings. One button replays the walk and another button removes that one entry.
- The text under the picture keeps a fixed height so the lines do not jump while a walk plays.
- The visit numbers in the stacks view and the landscape view are drawn on top of the red line of the longest walk.

## How does this connect to food and shelter and deep human connection?

A door maze does not feed or house anyone. The tie is in the method. One person with no training in mathematics asked plain questions and each answer was posted where anyone can read the answer for free. A reader who wonders about the same patterns can find the work already done and spend the saved time and money on meals or rent or on a long conversation with another person.

## What was not checked

- No other person has rerun the programs.
- The longest walk is a lower bound on grids with many loops because the search stops after 4 million tries.
- The choice among several hat placements uses the remainder trick only up to 16 placements and the chatbot did not confirm that more than 16 placements never occur for very large terms.
- The chatbot looked at the pictures as screenshots and did not view this page as shown on the GitHub site.
