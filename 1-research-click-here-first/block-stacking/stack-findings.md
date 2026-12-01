# Questions about stacking blocks past a table edge and how much weight the stack can carry

> **About this page:** One AI model (Claude) wrote this page on 29 and 30 November and 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers. The author started from a short video about the classic stack where each block sticks out 1 then 1/2 then 1/3 past the block under it and asked what changes when the steps are 1 then 1/4 then 1/9 instead and how much extra weight each stack can carry. Every number comes from the programs stacking_checks.py and counterweight_checks.py in the folder boring-things/research-program-files/block-stacking-scripts and the printed results sit beside the programs. The author asked later for the resting block to be glued to the top block so the resting block can work as a counterweight and the parts about glued counterweights cover that version. The balance rules are standard physics. The weight tables are measurements made for this page. No other person has reviewed the page yet.

Every block on this page is 2 units long and weighs 1. The top block sticks out 1 unit past the block under it and the next block sticks out by the next number in the list. A level holds when the combined balance point of everything above that level sits at or behind the outer edge of the block below.

## What does the stack look like when the steps follow 1 over n squared instead of 1 over n?

The stack turns into a short ledge sitting on an almost straight column.

- With steps 1 then 1/2 then 1/3 the top block keeps reaching farther as blocks get added because 1 + 1/2 + 1/3 grows forever. Twenty blocks reach 3.60 units past the table edge and 1000 blocks reach 7.49 units and one million blocks reach 14.39 units.
- With steps 1 then 1/4 then 1/9 the reach stops growing near 1.645 units because 1 + 1/4 + 1/9 adds up to pi × pi divided by 6. Twenty blocks reach 1.596 units and 1000 blocks reach 1.644 units.
- With halving steps 1 then 1/2 then 1/4 the reach stops near 2 units.

## Why is the 1 over n squared stack more stable?

In the 1 over n stack every block sticks out the most it possibly can. So at every level the balance point of the blocks above sits exactly on the edge of the block below and the stack holds with nothing to spare.

The squares rule shifts the block at level k by 1 over k × k which is just 1 over k of the allowed amount. So below the top the balance points sit safely inside the edges and deep in the stack each balance point sits almost a full unit behind the edge.

## How much extra weight fits on the top block?

The answer depends on where the middle of the weight sits. These numbers are for the 1 over n squared stack and come out the same for 20 blocks and for 1000 blocks.

- On the tip of the top block: no extra weight at all. Both rules start with a step of 1 so the top block already hangs exactly half off.
- A quarter unit in front of the middle of the top block: no extra weight at all for the same reason.
- On the middle of the top block: up to 2 block weights and after that the top two blocks tip over the edge of the third block.
- A quarter unit behind the middle: up to 10.5 block weights.
- Half a unit behind the middle: up to about 137 block weights.
- Three quarters of a unit behind the middle or on the back end: as heavy as anyone likes because the weight sits behind the edge of every block below.

The 1 over n stack cannot hold even a tiny extra weight anywhere on the top block because some lower level always sits exactly on an edge while the top block reaches out past that edge.

## When does a stack need a counterweight?

A rule that pushes blocks out farther than 1 over n needs help. With steps 1 over the square root of n and 2 blocks a counterweight of at least 1.414 block weights on the back end of the top block holds the stack. With 3 or more blocks no weight on the top block can save the stack because the back end of the top block already sits past the edges of the lower blocks so any weight there pushes those levels the wrong way.

## How heavy does a weight need to be to break off different parts of the stack?

The stack splits into three zones by where the middle of the weight sits measured from the table edge. These numbers are for the 1 over n squared stack with 30 blocks.

- **Behind the table edge.** Nothing ever tips however heavy the weight gets because every edge in the stack sits in front of the weight.
- **Between the table edge and the middle of the top block (0.61 units out).** Something tips at a definite weight and the closer the weight sits to the table edge the heavier the weight needs to be and the deeper the part that breaks away.
- **In front of the middle of the top block.** Any weight at all tips the top block.

The middle zone for 30 blocks:

- 0.05 units past the table edge: the top 22 blocks tip at 477.5 block weights.
- 0.1 units out: the top 13 blocks tip at 167.2.
- 0.15 units out: the top 9 blocks tip at 79.5.
- 0.2 units out: the top 7 blocks tip at 44.2.
- 0.3 units out: the top 4 blocks tip at 17.2.
- 0.4 units out: the top 3 blocks tip at 7.8.
- 0.5 units out: the top 2 blocks tip at 3.6.
- 0.6 units out: the top 2 blocks tip at 2.1.

Near the table edge halving the distance makes the needed weight roughly four times heavier: going from 0.2 to 0.1 units out raises the weight from 44.2 to 167.2 with 30 blocks and from 63.3 to 308.9 with 1000 blocks. That pattern is a reading of the numbers and not a proven rule.

The program on this folder measures the position from the middle of the top block and each tap of the back arrow moves the weight 0.1 units. The same zone with 25 blocks counted that way:

- On the middle (0.61 units past the table edge): the top 2 blocks tip at 2.0 block weights.
- 0.1 units behind the middle: the top 2 blocks tip at 3.3.
- 0.2 units behind: the top 3 blocks tip at 7.2.
- 0.3 units behind: the top 4 blocks tip at 15.5.
- 0.4 units behind: the top 6 blocks tip at 38.8.
- 0.5 units behind: the top 12 blocks tip at 136.9.
- 0.6 units behind (0.01 units past the table edge): all 25 blocks tip off the table together at about 3701.

## Does the whole stack ever tip off the table as one piece?

Tipping the whole stack off the table works like a seesaw resting on the table edge. The weight times its distance past the edge has to beat the stack's own weight times how far the stack's balance point sits behind the edge.

- For 20 blocks the balance point sits 0.82 units behind the edge so the whole stack needs about 16.4 divided by the distance.
- For 30 blocks the balance point sits 0.867 units behind the edge so the whole stack needs about 26.0 divided by the distance (260 block weights at 0.1 units out and 26 at 1 unit out).
- For 1000 blocks the balance point sits 0.993 units behind the edge so the whole stack needs about 992.5 divided by the distance.

In every case from 0.05 units out and beyond an upper part breaks off at a smaller weight than the whole stack needs so the whole stack does not go as one piece.

Adding blocks mostly strengthens the bottom of the stack. Going from 30 blocks to 1000 blocks moves the weight that breaks off the first part at 0.5 units out from 3.6 to 4.7 block weights and at 0.1 units out from 167.2 to 308.9 while the whole stack gets about 38 times harder to tip.

## What happens with a resting block on top instead of a small weight?

A resting block of any length counts as one weight whose balance point sits at the middle of the resting block. So the tables above hold for a resting block too as long as the middle of the resting block stays over the top block. Once the middle of the resting block passes the tip or the back end of the top block the resting block slides off by itself.

- A block 1 unit long with its front edge on the middle line of the top block of a 20 block squares stack tips the top 12 blocks at about 137 block weights while tipping all 20 blocks off the table as one piece would take about 171. With 1000 blocks the top 12 blocks still go first at the same weight while the whole stack would need about 6896.
- A block half a unit long in the same spot tips the top 3 blocks at 10.5 block weights and tipping all 20 blocks would take about 47.
- A block 5 units long weighing 1 rests safely with its middle on the middle line of the top block and any position farther forward tips the top block.

## What changes when the resting block is glued to the top block?

A loose resting block slides off once the middle of the resting block passes the tip or the back end of the top block. A glued block stays attached so the glued block can hang far behind the stack and pull the balance point of the upper levels backward like the back end of a seesaw. Gluing also opens a second way to fail: too much pull backward tips the top blocks backward off the back end of the block below. The program now checks every level in both directions. The bottom level only fails forward because the table reaches far back.

## Where can a glued counterweight sit on the 1 over n stack?

Every level of the classic 1 over n stack balances exactly on an edge with nothing on top so a glued counterweight has to pull every level backward without pulling the top block off the back end of the second block. For a glued block weighing 10 and moved in steps of 0.1 units the middle of the glued block may sit these distances behind the middle of the top block:

- 3 blocks: from 0.9 to 2.2 units behind (14 spots)
- 4 blocks: from 1.1 to 2.2 units behind (12 spots)
- 5 blocks: from 1.3 to 2.2 units behind (10 spots)
- 6 blocks: from 1.5 to 2.2 units behind (8 spots)
- 8 blocks: from 1.8 to 2.2 units behind (5 spots)
- 10 blocks: from 2.0 to 2.2 units behind (3 spots)
- 12 blocks: exactly 2.2 units behind (1 spot)
- 15 blocks and 20 blocks: no spot works

The back limit of 2.2 units stays the same for every stack because 2.3 units behind pulls the top block backward off the second block. The front limit moves back as blocks get added because each new block at the bottom needs the balance point pulled farther back. At 15 blocks the two limits cross and no spot is left.

## How much load can the tip carry with a glued counterweight?

A load hung at the tip of the top block pulls forward and a glued counterweight pulls backward so the two can cancel. The program searched glued blocks up to 20 units long and counterweights up to 100 block weights and loads up to 200 block weights (the search stopped at 200) and kept every level at least a small distance away from an edge:

- The 20 block 1 over n squared stack carries a load of 8 with a counterweight of just 1 on a glued block 20 units long whose middle sits 10.9 units behind the middle of the top block.
- The same stack carries a load of 35 with a counterweight of 5 in the same spot.
- The same stack carries a load of 200 (ten times the weight of the whole stack) with a counterweight of 85 whose middle sits 6.7 units behind.
- A 10 block 1 over n stack also reaches a load of 200 with a counterweight of 100 whose middle sits 7.9 units behind.
- A 20 block 1 over n stack reaches a load of only 1 because the stack already leans out 3.598 units and every level sits on an edge.

## Which glued counterweight examples does the program include?

The program has a row of buttons named "Glued counterweight examples". The program checked each example and measured the range of loads and the range of counterweights that keep the stack standing:

- **Counterweight on the 1 over n stack** (the starting example): 8 blocks with a glued block 5 units long weighing 10 whose middle sits 2 units behind the middle of the top block. The stack holds and stays standing while the glued block sits from 1.8 to 2.2 units behind.
- **Light weight on a long lever**: the 20 block 1 over n squared stack with a glued block 20 units long weighing 1 whose middle sits 10.9 units behind carries a load of 8. The load may range from 2.3 to 8.6 and the counterweight from 0.923 to 2.921.
- **Lever for a huge load**: the same lever weighing 85 with its middle 6.7 units behind carries a load of 200. The load may range from 132.5 to 335.3 because the heavy counterweight needs a heavy load to keep the top block from tipping backward.
- **Too much counterweight**: a glued block 5 units long weighing 30 whose middle sits 3 units behind pulls the top block backward off the second block. A load of at least 9.333 at the tip brings the stack back into balance.
- **Knife edge balance**: 4 blocks with steps of 1 over the square root of n lean out 2.784 units and a glued block 6.5 units long weighing 1 whose middle sits 4 units behind holds them with a balance point sitting exactly on an edge. The counterweight may only weigh from 0.969 to 1.000.
- **Counterweight for a tip load**: the 20 block 1 over n squared stack with a glued block 6 units long weighing 9 whose middle sits 3.9 units behind carries a load of 10. The load may range from 5.033 to 22.95 and the counterweight from 3.544 to 16.842.
- **Counterweight saves a stretched stack**: 3 blocks with steps of 1 over the square root of n lean out 2.284 units (the 1 over n rule reaches only 1.833 units with 3 blocks) and fall with no help. A glued block 4 units long whose middle sits 2.9 units behind holds them when the glued block weighs from 0.71 to 2.222.
- **1 over n stack with a load**: the 20 block 1 over n stack with a glued block 10 units long weighing 1 whose middle sits 5.3 units behind carries a load of 0.5. The load may range from 0.433 to 0.751 and the counterweight from 0.666 to 1.061.

## Where is the program?

[stack-program.html](stack-program.html) runs in a web browser at https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/block-stacking/stack-program.html and lets a visitor pick the rule and the number of blocks with plus and minus buttons and set a small weight or a resting block on the top block and press Play to watch whether the stack holds. A switch marks the resting block as glued or loose and a plus and minus button sets a load at the tip of the top block. The program opens on the glued counterweight example with 8 blocks. A bar under the drawing says "Testing every level from the table up" while the program checks the levels and then says whether the stack holds or falls forward or falls backward. Small marks show the balance point of each level: green has room to spare and gold sits exactly on an edge and red sits past an edge. A strip at the top of the drawing lists every setting so a screenshot carries the settings with the picture.
