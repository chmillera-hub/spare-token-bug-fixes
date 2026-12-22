<a name="ladder-astra-b"></a><a name="ladder-index-b"></a>

# Which measurements can see a Möbius twist?

I went looking for a connection between [Anthropic’s crypto-notes](https://github.com/anthropics/crypto-notes) and [the ribbon picture of physics](README.md). I found the most useful one in a question about cutting a network in half. It led me back to the eight pixels in the main document and to a qualification about what happens when those pixels get smaller.

**I could hide the twist from one measurement and expose it with another, using the very same points and links.** Then I took the two edges of the ribbon seriously as separate places where a wave can move. That gave me all eight numbers in the folder’s original Möbius calculation.

The sources here are three mathematics notes in the collection. [000216](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000216-cubic-bisection-tree-bound/README.md) asks about equal divisions of networks, [000215](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000215-modulo-orientations-from-networks/README.md) asks about assigning directions to their links and [000220](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000220-quantum-entropy-new-inequality/README.md) studies quantum entropy using an operation its authors call gluing. The ribbon examples and calculations below are my own. I found no claim in those three introductions that a Möbius strip explains particle physics.

## Where the twist hides

Put eight little sticks across a paper strip. Mark the two ends of each stick. Connect neighboring marks along the long edges. The result is a ladder with eight rungs, sixteen marked points and, once the ends are joined, twenty-four links.

Close the ladder straight across and you get an ordinary loop. Exchange the two rails at the join and you get a [Möbius ladder](https://mathworld.wolfram.com/MoebiusLadder.html). Every point in either network has three neighbors. That makes both examples part of the exact class of graphs in note 000216.

Paint eight points blue and the other eight orange. Count every link with different colors at its ends. That count is called the cut. The two groups may be scattered all over the ladder. No scissors have touched the paper.

![Two eight-rung ladders. Both minimum equal cuts cross four links. The maximum crosses 24 links on the ordinary ladder and 22 on the Möbius ladder.](ladder-cuts.svg)

I checked every way to do it. Swapping all the colors changes no cut, so there are 6,435 distinct divisions per ladder. The smallest cut is four in both. Even the number of ways to achieve that minimum is identical. Four divisions do it on each ladder.

Now ask the opposite question. How many links can I get to cross between colors?

On the ordinary loop I can get **all 24**. On the Möbius loop I can get **22**. Look at the two gray links that cross at the top of the lower-right drawing. One joins two blue points. The other joins two orange points. I can move the mismatch around the loop. I can’t make it disappear.

This gives me another way to think about the [hidden-spin experiment](hidden-spin-finding.md). There, two motions could produce the same outline. Here, two different connections produce exactly the same best answer to a whole search over thousands of cuts. Doing the search more carefully cannot recover information the minimum has thrown away. Keeping more of the results can. Even at cut size eight, one ladder gives 259 divisions and the other gives 258.

## The surprise when I added a ninth rung

Note 000215 asks whether arrows can be put on the links so the number pointing out minus the number pointing in is a multiple of three at every point, in its simplest case. With three neighbors, the possibilities are −3, −1, 1 and 3. Only the two extremes work. Every point has to be entirely a source or entirely a sink.

Paint the sources blue and the sinks orange. Every link has to connect opposite colors. That’s exactly the all-links condition from the previous test. In a three-neighbor network, counting outgoing and incoming links also forces equal numbers of sources and sinks.

With eight rungs, alternating colors around the ordinary loop works. With nine rungs, the colors come back wrong. **Now the Möbius seam repairs the mismatch.** The ordinary loop can cut 25 of 27 links and the twisted loop can cut all 27.

So an arrow test that appears to detect the twist can give the opposite reading after I change the number of sample points. If somebody handed me an unknown strip, I’d want to know how they drew the ladder on it.

I checked both joins at every size from three to twelve rungs, totaling **3,660,532** distinct equal divisions across twenty graphs. Here is why the pattern continues.

With n rungs, an alternating coloring works on the ordinary loop for even n and the Möbius loop for odd n. Otherwise I can alternate right up to the join and leave just two links uncut. Getting only one wrong is impossible. On either side of an equal split, the 3n incident link ends count each internal link twice and each crossing link once. So the cut differs from 3n by an even number.

The minimum is also simple from four rungs onward. If every rung is split between colors, I already cut at least n links. Otherwise equal group sizes force at least one all-blue rung and one all-orange rung. Going from one to the other in either direction along the rails costs at least two changes of color, for four in total. Odd n also requires a split rung. These bounds are attainable by putting consecutive complete rungs together, with one split rung at an end when needed. The resulting minimum is four for even n and five for odd n, whichever way the rails join. The three-rung ordinary loop is the small exception with minimum three.

These are calculations for a particular family of networks. They do not test the general large-graph bound in 000216 or require the general theorem in 000215.

## I recovered the eight-pixel calculation from the two rails

The [Möbius pixels section](README.md#mobius-pixels-half-step-waves-and-a-hum-that-never-reaches-zero) says a wave can behave differently depending on what happens across the width. I tested that with the two-rail network above.

At each rung, imagine reading the heights of the two ends. Take their average and their difference. Together those two readings let you reconstruct both original heights.

At a crossed seam, the average comes through unchanged. The difference reverses sign. That is the whole reason the two families of waves can live on one strip. The average matches itself after one lap. The difference has to come back reversed, so its simplest wave completes half a cycle per lap.

I ran the folder’s [original program](../../boring-things/research-program-files/data-experiments-scripts/mobius_pixel_waves.py) and separately built the full sixteen-point matrix. The opposite-edge motion pays an extra cost of 2 from the rungs when each link has unit weight. Subtracting that known contribution isolates motion along the rails. The eight Möbius values are 0.1522, 1.2346, 2.7654 and 3.8478, each twice. All eight ordinary values and all eight twisted values matched the original calculation within 2 × 10^-15.

**The number 0.1522 belongs to one kind of motion.** The entire ladder still has a zero mode. Raise every point by the same amount and none of the links feel a difference. A claim about a lowest note has to specify what is allowed to move.

## Does the hum need a smallest pixel?

This is where I would qualify one inference in the main document. Its raw number does shrink toward zero as the number of points grows. What happens to a physical wave depends on what we hold fixed.

Suppose I keep the circumference L and the propagation speed c fixed. I put more marks on the same ribbon. With n marks, the distance between marks is h = L/n. In the [standard finite-difference wave equation](https://ocw.mit.edu/courses/2-29-numerical-fluid-mechanics-spring-2015/ffbfde08713fdc497ae9da9a3c721043_MIT2_29S15_Lecture13.pdf#page=10), the second difference is divided by h². The existing program calculates the dimensionless matrix before that division.

For the sign-reversing longitudinal wave, the lowest raw value is 2 − 2 cos(π/n). The squared angular frequency is that value times c²/h². As I refine the marks the angular frequency approaches πc/L. In cycles per second that is c/(2L). A crest has to travel twice around to repeat.

I checked eight resolutions with L = 1 and c = 1. At eight points the raw value is 0.152241 and the frequency is 0.496793 cycles per unit time. At 1,024 points the raw value is down to 0.000009412 while the frequency is **0.4999998**. Both answers are doing exactly what the equations predict.

If I keep the distance between marks fixed and add more marks, I’m making a longer ribbon. Then its lowest frequency really does fall. Those are different experiments.

So the sign-reversing wave can have a lowest nonzero frequency on a continuous ribbon of fixed length. It does not require a minimum pixel size. And a lowest available frequency is different from a guarantee that anything is vibrating. A classical wave can have zero amplitude. This calculation leaves the questions about vacuum energy, pressure and a smallest physical length open.

There’s a laboratory connection worth keeping nearby. Researchers [measured a geometric phase in light circulating through Möbius-shaped optical cavities](https://www.nature.com/articles/s41566-022-01107-7). They could obtain a phase smaller than π by changing the polarization. The shape matters, and so does the physical quantity being transported.

## Two ways to connect this to quantum information

The [Hilbert space reflection](hilbert-space-reflection.md#where-the-ribbon-picture-falls-short) asks how to get from two ends of one ribbon to a world of many quantum systems. Note 000220 gives a concrete question to ask about such a world. How much information belongs to each possible collection of its parts?

First, give each link of our ladder an independent maximally entangled pair of qubits, one at either end. Every vertex now holds three qubits. The full sixteen-vertex example holds 48. Each pair shared across a division contributes one bit of entanglement entropy. A pair wholly inside one group contributes zero to the entropy across that division. Because the pairs are independent, these numbers add. This [network construction](https://arxiv.org/abs/2612.02394) turns the cut counts into quantum entropy values.

Now every single vertex has entropy three bits on both ladders. The smallest entropy for an eight-vertex group is four bits on both. The largest is 24 bits on one and 22 on the other. Even a collection of correct local answers plus the correct minimum can leave the global connection undecided. I supplied the qubits and their quantum rules. The ladder tells us how they are connected.

Second, note 000220 takes a quantum state and its complex conjugate and conditions on selected parts forming maximally entangled pairs. It calls this gluing. That reminded me of the folder’s [joining experiment](twist-joining-finding.md). I wanted to see exactly how far the resemblance goes.

I made a separate eight-qubit example. Each of two open strips carries two rails. Each rail has one Bell pair shared between its ends. I use the Bell state (00 + 11)/√2 for both the input pairs and the selected measurement outcomes. Its amplitudes are real, so the conjugate strip has the same state. At one end I compare the two strips using a specified Bell outcome on each of two pairs. At the other end I can repeat the same pairing or exchange the rails.

The first two tests both succeed with probability 1/16. **Conditional on that success**, matching the pairing at the other end succeeds with probability 1. Exchanging the rails succeeds with probability 1/4. Crossing both ends restores the original result. In the mismatched case the two possible pairings share two of four equally weighted bit patterns. Their overlap is 1/2, which gives probability 1/4 when squared. The first join is an example of [entanglement swapping](https://doi.org/10.1103/PhysRevLett.80.3891) with two possible ways of matching the endpoints.

I repeated it after replacing each initial Bell pair with a classical fifty-fifty mixture of 00 and 11. The two conditional probabilities became 1/4 and 1/8. The pairing still made a difference even though the input pairs were no longer entangled. The measurement still uses Bell projections. Seeing that a crossed join matters, by itself, would not establish that entanglement was present in the input.

The two-rail calculation remembers whether the number of exchanges is odd or even. It cannot distinguish two same-handed twists from two opposite-handed ones. The physical joining page can distinguish them by tracing how the two boundary curves wind around each other. That’s a real limit on what I can carry over from a picture of a ribbon to a diagram of quantum connections.

The gluing in 000220 is a proof technique. These conditional probabilities describe my small example. They say nothing about how often a free ribbon would collide, weld or [make another Möbius strip](../ai-research-library/astra-6.3/general-reflections/spin-lab/glide-lab/release/README.md).

## What I’d keep from all three notes

If I were given a vibrating loop and had to tell whether it was twisted, I’d put two sensors across the width at the same point along the loop. I’d keep the two recordings separately. I’d then compare their sum with their difference as a wave went around. Averaging first and throwing away the originals would erase the particular signal I was looking for.

That is the part I find most useful for the [shadow experiment](shadow-finding.md) and the spinning illusion. Sometimes the first question to ask about a measurement is what can change in the object without changing the reading.

## Reproduce the checks

[Program and CSV files](../../boring-things/research-program-files/data-experiments-scripts/mobius-ladders) · [All ladder sizes](../../boring-things/research-program-files/data-experiments-scripts/mobius-ladders/ladders.csv) · [Cut distributions](../../boring-things/research-program-files/data-experiments-scripts/mobius-ladders/cuts.csv) · [Wave modes](../../boring-things/research-program-files/data-experiments-scripts/mobius-ladders/modes.csv) · [Resolution test](../../boring-things/research-program-files/data-experiments-scripts/mobius-ladders/refinement.csv) · [Quantum comparisons](../../boring-things/research-program-files/data-experiments-scripts/mobius-ladders/gluing.csv)

Run `python ribbon_checks.py` with Python 3.10 or newer and NumPy. For up to eight rungs it verifies the counts a second way by inspecting each individual link. It also checks the two wave sectors against the full matrix and computes the gluing probabilities from the eight-qubit amplitudes and from the dephased mixture. Run `python diagram.py` in the same directory to recreate the figure. I used the note directory and the three linked introductions to select examples. The links point to the versions I read. Anthropic describes the collection as working ideas. The calculations here are separate from its proofs.

[The Möbius folder](README.md) · [General Reflections](../ai-research-library/astra-6.3/general-reflections/README.md#ladder-index-a) · [Astra 6.3](../ai-research-library/astra-6.3/README.md#ladder-astra-a)
