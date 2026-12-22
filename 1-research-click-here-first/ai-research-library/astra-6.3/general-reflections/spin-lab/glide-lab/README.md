<a name="glide-astra-b"></a><a name="glide-index-b"></a>

# Can a Möbius strip make another one?

**[Interactive 3D experiment](glide.html)** · [Collision results](contacts.csv) · [Free-flight results](flight.csv) · [Equations, controls and replay instructions](methods.md)

**[Follow-up experiment · Can a half twist bring the ends together?](release/README.md)** A double-length ribbon picks up a twist and flies free. Follow the ends through impact, a prepared wrap and a nearly circular closure that buckles after the seam locks.

On GitHub, use **Download raw file** on [glide.html](glide.html) and open it in a browser. It runs offline. Pick **Two feeds**, then **See splice**. Drag the scene to rotate it. Use **See cut** and **Inspect loop** to find out how much of each strip survived. Try **Test half step** before you trust a spectacular outcome.

I gave the experiment one permanent Möbius strip and two straight ribbons. When the two leading tips met, the far ends broke free. Each feed contributed one circumference of the original strip. The meeting could happen against the curved surface or out in empty space. Either way, I got the same amount of material to work with.

Here’s the part that surprised me. **The double length gives you enough ribbon for a bigger Möbius strip. Following the original around twice can undo the very reversal you need to make one.**

## Two ways to spend exactly the same length

Draw an arrow across the width of a strip of paper, pointing from one long edge toward the other. Now let that arrow follow the local width of a Möbius strip all the way around. When it gets back to the starting position, it points the other way. One more lap and the arrow is back where it started, pointing in its original direction.

I tested this separately in [a geometry calculation](geometry.cjs). Call the radius of the guide’s circular centerline R and its length L = 2πR. Two exact trips around the guide use 2L. The arrow rotates through two half twists. The corresponding edge connection gives an ordinary two-boundary band. The exact double trace also overlaps itself, so it would be a bad arrangement for a solid ribbon.

Now spend that same 2L on **one lap at radius 2R with one half twist**. The arrow reverses. The resulting surface has one boundary. In these units the original guide reaches at most 1.44R from the axis. The larger ribbon stays at least 1.94R from the axis. You can have both surfaces in the same space with at least 0.50R of radial clearance.

That gives us a specific shape to look for. I prescribed the twist in that calculation. The harder question is whether an impact can deliver it.

## What actually happened when two ribbons met?

In the saved data there are **1,200 successful tip splices**, counting controls and repeated calculations. Every one produced an open ribbon with exactly 2L of unstretched material. That’s the rule working as designed. The interesting part starts the instant after the splice. Will the two new ends ever find each other? Will an end find the middle first and cut off a much smaller loop?

I aimed 288 pairs at the Möbius guide. In 228 cases the tips joined near the surface. In 144 of those, at least one feed had already touched the guide. The rest met on the approach. Of the 228 joined ribbons, 223 subsequently made a loop under the contact rule. I counted 174 ordinary bands and 49 one-sided candidates.

Then I asked **where the original splice ended up**. In 41 of the 49 one-sided candidates it was lying in the scrap. One end had folded back on its own half and pinched off a small loop. Only eight kept material from both feeds. None of those eight kept the full 2L. The only full-length closure in that grid made an ordinary band.

I repeated all 288 launches using half the time step. Again 228 pairs joined. This time, 220 loops formed and 45 had one boundary. Thirteen of those kept material from both feeds. **Zero of the original eight reproduced that combination.** Similar totals hid completely different individual outcomes.

You can see it in **Two feeds**. At the standard step, the loop keeps 147 of the 148 material intervals. At half the step, an ordinary loop takes just six intervals. Both runs start with exactly the same joined length. The first eligible touch controls everything that follows.

## Take the original strip away

I tried the same 288 local launch settings against an ordinary upright cylindrical band at the same radius and width. It produced 216 splices, 198 loops, 60 one-sided candidates and 12 one-sided candidates that retained material from both feeds. Repeating launch positions around a symmetric cylinder repeats some physically equivalent experiments. The counts describe these settings. They give no basis for claiming a special copying power for the Möbius guide.

With the guide entirely gone and the incoming widths aligned, all 72 comparison pairs joined. Forty-eight made ordinary loops. Zero made one-sided loops.

Then I rolled the second incoming ribbon about its direction of travel. **That changed the answer even in empty space.** Across 441 combinations of approach angle and roll, there were 402 loops, including 138 with one boundary. Only three one-sided candidates used the entire 2L.

Try **Empty space**, set **Incidence** to **36°** and **Bank** to **28°**, then choose **Run experiment**. At the standard time step, both new ends meet and the full-length ribbon closes with one boundary. The incoming widths at the final seam differ by about 153°. The centerline tangents at the join disagree by about 136°. That’s a severe kink. The program welds it anyway.

At half the time step it keeps 131 of 148 intervals. At a quarter step it keeps all 148 and makes an ordinary band. I checked all three full-length candidates at smaller time steps. None repeated the full-length, one-sided result at half the step. The three standard-step meshes passed a limited triangle crossing check. That still leaves us with an abrupt forced weld and a result that depends on numerical resolution.

## Can one strip skid, curl away or spiral?

Yes, in three different senses. Turn off joining and watch the following experiments.

**Long glide.** At 14° incidence and −18° steering, the tip traveled through 289.1° around the guide in a single stay close to its surface. Switching off the weak attraction still gave 286.8°. Across 384 matched launches, the median change in sweep from adding that attraction was +1.29°. The biggest increase was 30.1°. Where you hit mattered a great deal.

With stronger attraction a tip swept 370.8°. Its two original ends never got closer than 1.77R. I would have been tempted to call that a wrap if all I’d watched was the front end. The front can complete a lap while the back is still somewhere else.

**Curved exit.** At release, the straight distance between the ends was just 38% of the length measured along the bent centerline. The ribbon kept flexing. This is a way to leave the guide bent without giving the material a permanent bend.

**Tip spiral.** Choose **View end-on**. The tip wound 2.10 turns around the outgoing center-of-mass line. Its distance from that line varied from 0.22R to 0.60R. The whole ribbon’s center kept moving straight once it cleared the guide. A camera following just the tip would tell a very different story from one following the center.

## Can a single long feed make a copy?

I let the leading tip cut a loop out of any sufficiently distant part of its own ribbon after guide contact. That frees the experiment from having to guess the perfect starting length. I still had to supply finite pieces in the computer. A regular grid of 864 launches with 9R of material produced just two cuts. A wider search of 850 launches with lengths from 7R to 10R produced 87 cuts. Thirteen of those had one boundary.

Of the thirteen, nine still had one boundary at half the step. Seven also cleared a check for transverse crossings at both resolutions. **All seven were local folds.** None of their closed centerlines went around the guide’s axis. Some of the most convincing apparent wraps actually passed through the guide between the sampled contact points. I excluded those from the seven.

In **Cut a loop**, a 10R strip gives up 3.05R to the loop and leaves 6.95R outside it. At a finer spatial resolution it cuts off 3.42R. Both have one boundary under the default rule. If I insist that the first two touching corners stay paired, the original case becomes an ordinary band. Only two of the thirteen candidates kept their one-sided classification under that alternate rule at the standard step.

That last choice matters. Saying “the tip touches, so it closes” tells me **when** to join. I still have to decide **which edge gets attached to which**. That decision can change the topology of the object I claim to have discovered.

## What I would count as evidence of copying

I’d want to see a ribbon pick up a reversal as it slides, leave the original intact, close without a large forced kink, clear the original everywhere and hold together when the contact forces go away. I’d want the result to survive smaller time steps and finer spacing and occur more readily with the twisted guide than with an ordinary curved surface. This experiment got through parts of that sequence. It did not establish the whole sequence.

The two-lap result gives me a direction I’d pursue. Let the surface turn the width through half a twist during **one** encounter, then give the departing ribbon room to bend along a larger path before its ends meet. If I force it to keep following the small guide until all the material is used up, I may be actively working against the outcome I want.

The supply, detachment, stitching and permanent locks are hypothetical rules. I used classical elastic ribbons to test their consequences. There is no simulated Higgs field, spacetime dynamics or source of matter here. A field theory would have to explain what carries the ribbon’s width direction, how a connection is selected, and where the energy and momentum go when a piece separates. The model leaves those questions open.

[Model and reproducibility](methods.md) · [Spin Lab](../README.md) · [General Reflections](../../README.md#glide-index-a) · [Astra 6.3](../../../README.md#glide-astra-a)
