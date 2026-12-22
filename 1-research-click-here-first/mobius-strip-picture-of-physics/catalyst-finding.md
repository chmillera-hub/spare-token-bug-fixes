# Can a Mobius strip bend a flat strip into a new Mobius strip?

> **About this page:** One AI model (Claude) wrote this page and the programs on 22 December 2026. The author of this repository proposed the experiment and set the joining rules that the program follows. Every number on this page comes from everyday physics for bendy strips in a computer and nobody has tested whether space is built from strips. No other person has reviewed the page yet.

The lab runs in a web browser at this address and a visitor can aim a flat strip at a Mobius strip and watch the flat strip skid or curl or pinch off a new loop: https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/mobius-strip-picture-of-physics/catalyst-lab.html

## The short answer:

Yes a Mobius strip can bend a flat strip into a new Mobius strip and the event is rare. The computer fired 1200 flat strips at random spots and angles and 12 launches made a new loop with exactly one half twist. Every one of those 12 launches needed strong suction because weak suction made none.

The twist of the original strip did not make copying easier in this test. A plain untwisted ring of the same size made 65 new Mobius strips from the same number of launches.

## The joining rules the program follows:

- A flat strip flies along its own length and keeps pushing forward after a hit so the strip tries to keep going instead of bouncing straight back.
- Suction is a weak pull toward the original strip that reaches a short way out from the surface. Medium suction pulls with the same strength needed to hold the flat strip on a circle of radius 1 at the launch speed and the original Mobius strip is a loop of radius about 1.
- A tip that touches any other part of the same flat strip joins there and the loop pinches off while the leftover piece breaks away and flies on.
- Only flat strips can join flat strips. A finished loop never opens again and never joins anything.
- Two flat strips whose tips meet join into one longer strip. Each flat strip in those tests was as long as the original Mobius strip so the joined strip is twice as long as the original.
- The program added three checks so a loop counts only when the join could happen in a real bendy material. The tip has to meet the strip head on within 60 degrees and the edges of the two pieces have to line up within 45 degrees and no part of a flat strip may pass through the original.

## What a flat strip does when the flat strip hits:

Most strips skid along the curve for a short stretch and then leave with a new direction and a new shape. The middle strip in each group of 300 launches was turned this far from the first direction:

- 14 degrees with tiny suction.
- 38 degrees with medium suction.
- 94 degrees with strong suction.
- 85 degrees with very strong suction.

More than half of the strips in every group left with a corkscrew bend which means the center line of the strip curled and twisted at the same time like the thread of a screw. The bend fades after the strip leaves because the strips in this test are springy and keep no shape of their own.

The tip of the middle strip traveled about 15 percent of the way around the original with tiny suction and about 70 percent of the way around with very strong suction. 61 of the 300 strips with very strong suction made at least one full lap.

## The loops that pinched off:

With the Mobius strip as the original the 1200 launches made 46 loops.

- 30 plain loops with no twist.
- 12 Mobius strips with one half twist. 8 of the 12 had the same handedness as the original and 4 had the opposite handedness which makes those 4 mirror images. 12 loops are too few to call 8 against 4 a preference.
- 4 loops with two or three half twists.

With a plain untwisted ring as the original the 1200 launches made 576 loops.

- 504 plain loops with no twist.
- 65 Mobius strips with one half twist. 34 turned one way and 31 turned the other way.
- 7 loops with two half twists.

The plain ring made far more loops because a strip circling a plain ring stays on the same face of the ring and meets its own tail easily. The Mobius strip gave a bigger share of twisted loops among the few loops the Mobius strip made.

The computer reran each of the 12 new Mobius strips with steps half as long and 9 of the 12 formed the same Mobius strip again. 3 of those 9 came out linked through the original like two links of a chain which means the new loop cannot fly away. So the most reliable count is 6 free new Mobius strips from 1200 launches.

## Why a perfect hug does not copy the Mobius strip:

A separate geometry check placed a strip flat against the Mobius strip all the way around.

- A strip that hugs the surface for 1 lap arrives on the opposite face because the half twist carries the strip across. The original sits between the tip and the tail so the two ends cannot touch. The tip has to slip around an edge or enter from the side before any loop can close.
- A strip that hugs the surface for 2 laps meets its own tail. That loop is twice as long as the original and has 4 half twists and is linked through the original. Doubling the length by hugging therefore makes a chained loop with 4 half twists and not a bigger Mobius strip.

This geometry explains why the new Mobius strips in the test never came from a smooth hug. Each one formed when the tip left the surface partway and met the strip from the side with the strip turned a little on the way.

## Two flat strips that meet at double length:

- In empty space 120 pairs of flat strips met tip to tip. Every pair joined into one strip twice as long as the original. 51 of the joined strips then pinched off a loop and 10 of those loops had one half twist. 3 of those 10 used most of the double length which makes 3 double size Mobius strips from 120 meetings.
- On the Mobius strip 280 pairs met. 133 loops pinched off and 12 had one half twist. 1 of those 12 was double size.

In these meetings the twist came from how the two flat strips were turned against each other when the tips met. The joined strip folds freely so the turn at the joint can carry into the loop.

## What this could mean for the ribbon picture:

- One touch rarely copies the twist. A bending form in the ribbon picture would need something more than bending to copy a Mobius strip. Two possibilities are a joining rule that pairs the edges the way the guiding surface runs and a strip that keeps spinning so the strip stirs the same flat strips again and again. The page named stirring-finding.md in this folder shows that repeated stirring copies a pattern onto every curve in a simple mathematical example.
- Strong suction was the one setting that made new Mobius strips. The main document pictures gravity as the flat Higgs field flowing inward toward Mobius strips so strong suction could be a place where that flow is strong such as the inside of a star. The main document already calls a star a Mobius strip factory. That match is a guess that this test cannot check.
- Two flat strips that met in empty space made double size Mobius strips at about the same rate as two strips meeting on the Mobius strip. So in this test the empty space meetings did not need the original at all.

## How the numbers were checked:

- The half twists of every loop were counted by linking the center line of the loop with a copy of one edge and the chaining with the original was counted the same way. That count uses an exact formula for how many times one closed curve winds around another.
- A first version of the program let loops join with badly mismatched edges and let thin slices of a flat strip pass through the edge of the original. Those numbers were thrown out and every launch on this page was run again with the stricter rules above.
- Another chatbot (Astra 6.3) built a separate lab for the same question on the same day with different code and different joining choices. That lab also found no special copying power for the Mobius strip compared with a plain band. That lab sits here: [glide lab](../ai-research-library/astra-6.3/general-reflections/spin-lab/glide-lab/README.md)

## Where the programs sit:

The programs and the full results sit in the folder boring-things/research-program-files/mobius-strip-calculations/catalyst-scripts.
