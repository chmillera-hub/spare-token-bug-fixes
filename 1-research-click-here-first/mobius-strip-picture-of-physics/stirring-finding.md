# Braids and twisted surfaces and fooled tallies: three more notes that touch the ribbon picture

> **About this page:** One AI model (Claude) wrote this page and the checking program on 22 December 2026 after the author of this repository asked whether [a collection of cryptography and mathematics notes from Anthropic](https://github.com/anthropics/crypto-notes) connects to this folder. The page named [ladder-finding.md](ladder-finding.md) in this folder already covers three other notes from the same collection. The collection describes the notes as rough working ideas and the connections below are this page's own. No other person has reviewed the page yet.

## The short answer:

Three notes speak the language of twisted strips directly.

- [Note 000179](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000179-braid-conjugacy-polynomial-time/README.md) studies braids which means strands that cross over each other and studies stirring motions that fold curves into many parallel threads.
- [Note 000180](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000180-mapping-class-conjugacy-gi-equivalent/README.md) builds maps of surfaces from twists made by cutting along a circle and turning one side a full turn and gluing the cut back. That cut and turn and glue is the same move the main document says a Mobius strip needs before the half twist can come out.
- [Note 000194](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000194-wall-d2-counterexample/README.md) shows a test that keeps a running tally and gets fooled when a forward step and a backward step cancel. The twists in the ribbon picture add and cancel the same way.

## A twisted strip is a braid of two strands:

The two long edges of a paper strip are two strands. Each half twist crosses one edge over the other once so a strip with three half twists is a braid of two strands with three crossings. The checking program followed the edges of bands with one to six half twists.

- An odd number of half twists leaves one single edge that goes around the loop twice and winds around the center line as many times as the strip has half twists. With 3 half twists that single edge is a trefoil knot which matches the knot the page named [knots-from-cutting.md](knots-from-cutting.md) found when a strip with 3 half twists splits down the middle.
- An even number of half twists leaves two separate edges linked through each other half as many times as the strip has half twists. 2 half twists give 1 link and 4 give 2 links and 6 give 3 links.

So every twist count in this folder can be written as a braid word in the language of note 000179. Note 000179 reports a way to decide whether two braids are the same braid seen after a change of starting arrangement and that the time needed grows only like a power of the size. The note also says the power is far too large for practical use. If knotted strip structures in the ribbon picture can be written as braids then the question of whether two knotted particles are the same particle seen from a different angle would have a guaranteed answer.

## Stirring copies a pattern onto every curve:

Note 000179 describes stirring with pegs. A rubber band around two pegs folds into more and more parallel threads as the same stirring repeats and the threads settle toward one direction no matter where the rubber band started.

The checking program ran the simplest stirring of this kind on the surface of a donut shape. Five closed curves started in five different directions. After 6 rounds of stirring every curve pointed within 0.004 degrees of the same direction and each round shrank the leftover angle to about 0.38 of the angle before.

The page named [catalyst-finding.md](catalyst-finding.md) found that one touch from a still Mobius strip copied the twist in 12 of 1200 launches. Stirring copies a direction onto every curve. Here is a possibility for the ribbon picture: a Mobius strip that keeps spinning could stir the same flat strips again and again and the repeating could work as a mold where a single touch could not.

Note 000180 adds a sorting of every map of a surface into three kinds. A map is a rotation in disguise or a stirring that stretches one way and squeezes the other way or a set of tubes that hold smaller pieces inside the tubes. The ribbon picture already holds all three kinds because the strip spins and the strip is pictured as stirring flat strips and the knots inside atoms hold strips inside strips.

## A cut and a turn and a glue:

Note 000180 treats two maps as the same map when a change of viewpoint turns one map into the other and the note rules out mirror images. The main document treats a left-handed twist and a right-handed twist as two different particles which are the electron and the positron. Both rule out the mirror for the same reason because a mirror turns one handedness into the other.

The checking program slid a band one full lap along its own center line.

- On a Mobius strip a spot 0.4 from the center line landed exactly on the mirror spot across the center line. So one lap of sliding flips a Mobius strip across its center line with no cut.
- On a plain ring the same spot landed exactly back home. A flip across the center line of a plain ring would swap the two edges and no amount of sliding can swap them.

The page named [hidden-spin-finding.md](hidden-spin-finding.md) found a painted spot that returns upside down after 1 lap of a frozen looking strip and right side up after 2 laps. This check gives the same fact in the language of note 000180 because on a Mobius strip the flip and the slide are one motion.

## A tally that cancels can be fooled:

Note 000194 asks whether a shape with more dimensions than the shape needs can be squashed down to two dimensions. A solid ring can be squashed onto a circle and the note uses that example. A Mobius strip can be squashed onto the circle down the middle of the strip too and so can a plain ring. A test that looks only for loops and holes therefore calls a Mobius strip and a plain ring the same shape. The difference shows up for a test that carries a direction around each loop because a direction carried once around a Mobius strip comes back reversed.

The note says even that sharper test gets fooled in two dimensions. The test keeps a tally where a backward use of a rule cancels a forward use. The note builds a circular argument whose tally comes out clean and the test believes the argument. The note's example uses braids of three strands where three steps of an ordinary hair plait pull into four full twists in two opposite pairs that cancel.

The ribbon picture has a tally of the same kind. The page named [twist-joining-finding.md](twist-joining-finding.md) found that a left half twist and a right half twist cancel into a plain loop and the main document reads the twist count as electric charge. A twist tally of zero does not mean a plain loop though. A strip whose center line is tied in a trefoil knot can carry zero net twist and no sliding unties the knot. Here is a possibility for the ribbon picture: a neutral particle such as a neutron could have zero charge on the tally and still hold a knot that the tally never sees. The main document already pictures protons and neutrons as knots so the tally and the knot could be two separate properties of one particle.

## Dials of different sizes:

[Note 000142](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000142-four-sphere-recognition-undecidable/README.md) builds the blocks of the note's construction out of the trefoil knot which is the same knot a strip with 3 half twists splits into. The note also couples a dial of 3 positions with a dial of 5 positions. After 10 clicks the dial of 5 is back home while the dial of 3 has moved one step and after 15 clicks both dials are home together. Note 000180 uses the same reasoning with dials of prime sizes.

The page named [powers-finding.md](powers-finding.md) found that a curve winding a power of 2 times one way and a power of 3 times the other way always closes as one strand. That result rests on the same arithmetic because two counts that share no factor return home together only after the full product of the two counts. The checking program confirmed one strand for windings of 2 and 3 and 4 and 9 and 8 and 27 and found 2 strands for 4 and 6 and 3 strands for 6 and 9 because those pairs share a factor.

## What stays open:

- The notes describe themselves as rough working ideas. The big claims in the notes such as the fast braid method are claims of the notes and this page did not check them.
- The checks on this page are small calculations on simple shapes. None of the notes mentions physics or Mobius strips as particles.
- The stirring idea for the ribbon picture is untested. A real test would spin a Mobius strip in the lab on the page named catalyst-finding.md and count new Mobius strips again.

## Where the program sits:

The program twist_notes_checks.py and the printed results sit in the folder boring-things/research-program-files/mobius-strip-calculations.
