# Questions about spinning flat shapes into solid shapes and leaving imprints on flat paper

> **About this page:** One AI model (Claude) wrote this page on 29 and 30 November 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers. The author proposed every experiment on this page: spinning a flat shape around a center line and a flat circle traveling around a smaller circle while leaving copies of its outline and gaps between the copies set by lists such as the digits of pi or the square numbers. The shapes made by spinning are standard geometry. The counts in the last two parts come from the program spacing_checks.py in the folder boring-things/research-program-files/spinning-shapes-scripts and the printed results sit beside the program. No other person has reviewed the page yet.

## What solid shape does a flat shape make when the flat shape spins around a center line?

- A circle that never touches the center line makes a ring shaped like a donut which is called a torus. The hole stays open because every point of the circle stays away from the line during the whole spin.
- A half circle with its flat edge lying on the center line makes a sphere because every point on the curved edge sits the same distance from the middle of the flat edge and the spin never changes that distance.
- A circle that crosses the center line makes an apple shape with a dimple at the top and the bottom because the part of the circle on the far side of the line sweeps through the same space as the near part.
- A square with one side lying on the center line makes a solid cylinder like a soup can.
- A square spun at a distance from the line makes a thick ring like a metal washer.
- A right triangle with one leg standing on the center line makes a cone because the slanted edge moves closer to the line as the edge rises.

## What shape makes a Mobius strip?

A straight line spun around the center line while the line turns upside down once makes a Mobius strip. The end of the strip meets the start with the top edge joined to the bottom edge so the two faces become one face. The program colors one side of every surface orange and the other side blue and on the Mobius strip the orange runs straight into the blue at the join without crossing any edge.

A line that turns all the way around once makes a twisted band that still has two separate sides because the line ends the trip right side up again.

A triangle that turns one third of a full turn during the spin makes a ring whose three flat faces join into one long face. Someone walking along one face would cross all three faces and go around the ring three times before returning to the start.

## Can spinning make a cube?

No. Every slice cut straight across a spun shape is a circle because every point of the flat shape travels on a circle around the center line. A cube has square slices so a cube needs a different motion which is sliding a square along a straight path by a length equal to the side of the square. A square that turns while sliding makes a twisted column like a drill bit.

## Why does a pile of flat circle outlines look like a donut?

Picture a big circle drawn on paper next to a small circle. The big circle travels around the small circle and leaves a copy of its outline every few steps.

- The inner and outer edges of the pile look solid because near those edges every outline runs almost alongside the edge so dozens of lines crowd into a thin band.
- The middle of the ring looks rounded because the outlines cross each other there at steep angles which forms a mesh that the eye reads as the curved top of a tube.
- Tilting the paper squashes every circle into an oval and the eye reads squashed circles as round things seen at a slant so the ring of ovals looks like a donut resting on a table.

The flat pile has no real thickness. Standing each circle upright like a thin slice of a real donut gives the true outline of a solid donut and the program shows both side by side.

A circle spinning in place like a coin gets drawn narrower as the circle turns edge on. The narrow ovals stacked together look like the lines on a globe that run from pole to pole so the eye sees a ball.

## What happens when the traveling shape also spins on its own middle?

The number of points on the outer edge of the pile follows a simple rule: count how many turns the shape makes relative to the small circle during one trip and multiply by the number of arms or corners of the shape.

- A plus sign that turns once backward while traveling once forward turns twice relative to the small circle. Two turns times four arms gives 8 points.
- A triangle that turns twice backward turns three times relative to the small circle. Three turns times three corners gives 9 points.
- An oval that turns three times forward turns twice relative to the small circle because one turn gets used up by the trip itself. Two turns times two long ends gives 4 bulges.

A coin rolled all the way around an equal coin turns twice and not once because the trip around the center adds one turn on top of the turn from rolling. A marker line drawn inside the moving circle makes the extra turn easy to see.

## What happens when a list of numbers sets the gaps between imprints?

Each number in a list says how many units the shape travels before leaving the next imprint. One trip around the small circle holds 360 units so one unit equals one degree. The digits of pi 3 then 1 then 4 leave imprints after 3 units and then 1 more unit and then 4 more units. A list stops at 500 imprints or when a number in the list passes 5000. Every step is a whole number of units so imprints can land only on the 360 whole unit marks and the fill counts how many of those marks hold at least one imprint.

- Digits of pi: 271 of 360 marks.
- Digits of e: 271 marks.
- Digits of the square root of 2: 271 marks.
- Digits of the golden ratio: 280 marks.
- Random digits from the program: 281 marks.
- Prime numbers: 268 marks.
- Digits of 1 divided by 81: 267 marks.
- Digits of 1 divided by 7: 240 marks.
- Digits of 1 divided by 13: 160 marks.
- Counting numbers: 96 marks.
- Triangle numbers: 72 marks from 99 imprints.
- Square numbers: 62 marks from 70 imprints (71 × 71 is the first square above 5000).
- Odd numbers: 36 marks.
- Fibonacci numbers: 19 marks from 19 imprints.
- Doubling: 13 marks from 13 imprints.
- Cube numbers: 12 marks from 17 imprints.

Three groups show up.

- The digits of pi and e and the square root of 2 fill almost the same share as random digits. With 2000 imprints the digits of pi fill all 360 marks.
- A repeating fraction gets locked out of some marks forever. The digits 1 4 2 8 5 7 of 1 divided by 7 add up to 27 in each cycle and 27 and 360 share the factor 9 so the shifting group of six imprints can reach just 240 of the 360 marks no matter how many imprints get added.
- Lists built from a polynomial get trapped too. The odd numbers add up to running totals 1 then 4 then 9 then 16 which are the square numbers and the remainders of the squares after dividing by 360 repeat in a cycle the same way the last digits of the squares repeat. So the odd numbers reach just 36 marks and a run of 200000 odd numbers never added a 37th mark. The square numbers can reach at most 216 marks and the counting numbers at most 96 marks even with endless lists.

The primes fill almost the same share as the digits of pi even though the prime steps grow into the thousands and the shape travels more than 2000 trips around.

## Why did one circle sit alone in the drawing for the square numbers?

With the cutoff raised to 10000 the square numbers give 100 imprints. The program counts marks clockwise from the right side of the small circle and imprint number n lands at the running total 1 + 4 + 9 + … + n × n which equals n × (n + 1) × (2n + 1) ÷ 6.

- Imprint 85 lands at 208335 units which is 578 full trips plus 255 units so imprint 85 sits on mark 255 just left of the top.
- The nearest other imprints sit on mark 229 (imprint 73) and mark 230 (imprint 84) which are 25 units back and on mark 270 (imprint 67) which is 15 units ahead. The empty stretch from mark 230 to mark 255 is the widest gap in the drawing.

Two reasons leave that stretch empty.

- **A permanent block.** The running totals of the squares divided by 5 leave remainders that repeat every 10 numbers as 1 0 4 0 0 1 0 4 0 0 and a remainder of 2 or 3 never shows up. Since 360 is a multiple of 5 a mark leaves the same remainder as the running total that lands there. So no mark ending in 2 or 3 or 7 or 8 can ever be hit which blocks 144 of the 360 marks forever. Inside the empty stretch that blocks marks 232 and 233 and 237 and 238 and 242 and 243 and 247 and 248 and 252 and 253.
- **Timing.** The other marks in the stretch do get reached but later than imprint 100. Mark 234 waits until imprint 108 and mark 240 until imprint 144 and mark 239 until imprint 1438.

The marks repeat every 2160 imprints so 100 imprints show less than 5 percent of the full cycle. Over one full cycle the 216 reachable marks get hit between 6 and 18 times each: marks ending in 0 or 5 get 18 hits and the others get 6 because a 0 shows up six times in each group of 10 remainders while a 1 and a 4 show up twice each. The lonely mark 255 is one of the busiest marks over the long run. The full cycle is also a mirror image of itself from top to bottom so mark 255 and its mirror mark 105 both get 18 hits.

## Where is the program?

[spin-program.html](spin-program.html) runs in a web browser at https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/spinning-shapes/spin-program.html and has two tabs. The tab for solid shapes spins or slides a flat shape with an adjustable twist and has twelve ready made examples such as the torus and the sphere and the Mobius strip and the cube. The tab for flat paper sends one of 15 flat shapes around a small circle and leaves imprints with even spacing or spacing set by one of 16 number lists and has a speed control and a pause button and a strip at the top of the drawing that lists every setting so a screenshot carries the settings with the picture.
