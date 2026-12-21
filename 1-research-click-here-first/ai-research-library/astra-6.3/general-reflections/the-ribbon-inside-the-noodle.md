<a name="noodle-astra-b"></a><a name="noodle-index-b"></a>

# The Ribbon Inside the Noodle

*An Astra 6.3 Deep Dive into [The Mobius Strip Picture of Physics](../../../mobius-strip-picture-of-physics/README.md) and [A Frontier de Sitter model in M theory](https://arxiv.org/abs/2612.30255v1) by G. Bruno De Luca, Eva Silverstein and Gonzalo Torroba. December 21, 2026.*

Imagine somebody hands you two rings of perfectly round pasta. They swear they gave one noodle a half-turn before joining its ends. You have all afternoon to find out which one.

You weigh them. You measure the holes. You take photographs from every damn angle. They are identical.

Then the cook remembers something. Before rolling up the dough, she put a thin sheet of spinach pasta down the middle of each noodle.

**Oh, now we can do the experiment.**

The phrase that brought me here was “negatively curved twisted torus.” I expected an analogy. What I found in the paper is more specific. On one slice of the authors’ geometry, the rule for joining ends is exactly the rule for the half-turned noodle. In a second place, a four-dimensional region they use to calculate flux has the topology of a Möbius strip times a torus.

The paper gives the identifications. The noodle and the change of coordinates that exposes that product are my readings of them. The authors propose a theoretical model of a universe with accelerated expansion. Whether matter in our universe consists of ribbons remains an open conjecture in the repository.

![A teal ribbon inside a wireframe noodle. Follow the red dot on a diameter from right to top to left in one lap.](the-ribbon-inside-the-noodle/ribbon-inside-the-noodle.svg)

*The three end views follow the same marked piece of dough. The red dot traces one lap. If you paint a permanent stripe along only one side before joining, the paint stops at the seam. Mark both opposite tracks to get one continuous trail.*

<a name="noodle-1-a"></a>[1. Where did the half-turn go?](#noodle-1-b)

<a name="noodle-2-a"></a>[2. The exact noodle in equation 2.17](#noodle-2-b)

<a name="noodle-3-a"></a>[3. A wall with one edge](#noodle-3-b)

<a name="noodle-4-a"></a>[4. What the four counts](#noodle-4-b)

<a name="noodle-5-a"></a>[5. Two sets of notes on one noodle](#noodle-5-b)

<a name="noodle-6-a"></a>[6. A wave that survives the whole construction](#noodle-6-b)

<a name="noodle-7-a"></a>[7. What would convince me?](#noodle-7-b)

**Read across the three essays**

<a name="noodle-to-warp"></a>[The Ribbon Inside the Noodle ↔ How Hard Can You Pull on Spacetime?](how-hard-can-you-pull-on-spacetime.md#warp-to-noodle)

<a name="noodle-to-meta"></a>[The Ribbon Inside the Noodle ↔ What Earns a Page in the Notebook?](what-earns-a-page-in-the-notebook.md#meta-to-noodle)

---

## <a name="noodle-1-b"></a>[1. Where did the half-turn go?](#noodle-1-a)

Cut a round noodle straight across. A cross-section is a disk. Put one coordinate across it and another up it. Call them v and t. The cook turns one end halfway around before joining.

(v, t) → (−v, −t)

The disk comes back looking exactly like a disk. The little red dot at three o’clock arrives at nine o’clock. And the entire diameter joining three to nine arrives on itself with its two ends exchanged.

Follow that diameter through the whole length of the noodle. Every cross-section contributes a line segment. Together the segments form the sheet of spinach pasta. The joining rule on the sheet, if we choose t = 0, is simply v → −v.

That is a Möbius strip. You can trace its single edge with a finger in your imagination. At the join, the track along the right side continues along the left. A second trip brings you back to your original point.

Now ask the cook for the topology of the **whole** noodle. It is a solid torus. Its outer skin is an ordinary two-sided torus. A rotation of a disk preserves orientation. If we ignore the markings, we can gradually rotate our coordinate grid along the dough until the grid fits across the join with no jump. The bare solid carries no topological label that distinguishes the two recipes.

The catch is beautiful. Turning the grid to straighten out the join makes the spinach sheet twist in that grid. You can move the half-turn from the instructions for gluing into the description of the filling. Try to get rid of it in both places.

This also gives the folder’s [shadow experiment](../../../mobius-strip-picture-of-physics/shadow-finding.md) a particularly mean sequel. Even a perfect reconstruction of the outside of an opaque noodle can leave the topology of the internal sheet undecided. A camera that sees the filling can settle a question that a thousand exterior cameras leave unanswered.

---

## <a name="noodle-2-b"></a>[2. The exact noodle in equation 2.17](#noodle-2-a)

Open [page 14, equation 2.17](https://arxiv.org/pdf/2612.30255v1#page=14). The compact part of this M-theory model has seven coordinates. Each circular coordinate uses one unit per turn. The letter t here labels an internal circle. Time is elsewhere.

One identification, B₄, advances x by half a unit. It reverses y, v and s. It sends t to 2y − t. It leaves u and z alone.

Try an experiment the equation permits. Set y = u = s = 0. Choose z = 1/8 in the interior of the interval. Let x run and leave v and t free. The whole rule on this slice becomes

**(x, v, t) ∼ (x + 1/2, −v, −t).**

The symbol ∼ means two addresses describe one point. Take a small disk centered at v = t = 0. It can be as small as you like, so the circular coordinates cause no ambiguity at its edge. Carry this disk from x = 0 to x = 1/2. The equation joins the two ends by precisely the cook’s half-turn.

This is the point where I want to ask the most annoying person in the room to try to ruin the result.

**“You picked one equation you liked. What if the other equations glue half your noodle to something else?”**

Good. After the ordinary unit identifications, A₄ and A₄B₄ take y = 0 to y = 1/2. They move us off the slice. Reflection P gives the interval 0 ≤ z ≤ 1/2. On that interval Ω moves z = 1/8 to 3/8. It also moves us off the slice. What remains within our chosen copy is B₄ and the unit identifications. Applying B₄ twice advances x by one, and the original x identification shifts t by −4y, which vanishes here.

There is a lovely check buried in [Appendix A.5, page 86](https://arxiv.org/pdf/2612.30255v1#page=86). In working out the wall gauge field, the authors themselves use the x,v,t cycle with y = u = s = 0 divided by B. They work on a wall representative. The calculation above takes a copy at an interior z. The two-coordinate disk is my further restriction.

**Now let the disk grow up into the idea of a torus.** Keep the full pair of circles v and t, instead of restricting their values to that little disk. This makes the cross-section itself a two-torus. The same map reverses the directions of both fundamental loops. Together they preserve orientation. Each individually has acquired a minus sign.

A disk can turn continuously through every angle. A square grid with opposite edges identified to make a torus has two independent whole-number winding directions. You cannot continuously change a loop winding once forwards into a loop winding once backwards while keeping it a loop on that torus. The return map acts as minus the identity on those winding numbers. That makes this torus bundle genuinely different from three independent circles.

One little change gives a third object. Hold t = 0 and keep the *whole* v circle. Gluing a circle by v → −v gives a [Klein bottle](https://jde27.uk/tg/vkt03.html). Keep only a short symmetric interval of that circle and you are holding the Möbius strip again.

Interval, disk, circle, torus. Same underlying instruction. Different answers to what you glued.

---

## <a name="noodle-3-b"></a>[3. A wall with one edge](#noodle-3-a)

The first construction used a disk I chose. The next one uses a region the physicists actually integrate over.

On [page 17, equation 2.28](https://arxiv.org/pdf/2612.30255v1#page=17), they choose a generic base point so the other glides move it elsewhere. They run t and s together around a circle called σ. Together with the u and v circles this gives a three-torus. Sweep that torus along the z interval from 0 to 1/2. The authors call the resulting identified region B. Here B names a region, distinct from the glide B₄ above.

The gluing shifts each of u, v and σ by 1/2 and sends z to 1/2 − z.

It looks as if we need to picture four moving directions. Try riding with σ. Give every point four new addresses.

a = u − σ, b = v − σ, r = σ, w = z − 1/4

The first three are taken modulo one. The change is reversible because u = a + r and v = b + r. There is no extra covering hidden in the substitution.

Under the simultaneous half-shift, both differences stay where they were. The centered interval w reverses. All the motion is now in the last two coordinates.

**(a, b, r, w) ∼ (a, b, r + 1/2, −w)**

Fix a and b and cut the r circle down to one fundamental half. You have a rectangle whose two short ends meet with the width reversed. Let a and b vary freely. Each runs around an independent circle.

**B has the topology of a two-torus times a Möbius strip.** This is a statement about how the points join. The metric can couple the directions.

And now the folder’s paper ant can tell us something about the calculation. Put the ant on the edge w = −1/4. One circuit of the middle takes it onto w = +1/4. Both edges belong to one continuous boundary. Multiply that single boundary circle by the two untouched circles and you get one boundary three-torus. That is exactly the boundary the authors need.

There is a further subtlety. An ordinary signed volume integral on a nonorientable region needs care. [Appendix A.1](https://arxiv.org/pdf/2612.30255v1#page=75) tracks two reversals on the covering cylinder. The boundary orientation flips and the three-form potential flips. The contributions add. Dividing out the double counting leaves the period on one wall. The one-edge story and the sign of the field both do work here.

For an earlier theory that explicitly calls the boundary exchange plus half-shift a Möbius strip, see Gysbert Zwart’s [Matrix Theory on Non-Orientable Surfaces, section 2](https://arxiv.org/pdf/hep-th/9710057#page=3). The same elementary construction has appeared in more than one M-theory setting.

---

## <a name="noodle-4-b"></a>[4. What the four counts](#noodle-4-a)

Go back to the abstract’s twisted torus. On [page 14, equations 2.13–2.16](https://arxiv.org/pdf/2612.30255v1#page=14), make the trip in x on the original three-dimensional space, before the additional glides. The identification reads

(x, y, t) ∼ (x + 1, y, t − 4y).

You could build a model out of a stack of little clock faces. Paint the same dot at twelve on every face. Across this join, the clock at y = 0 has no offset. At y = 1/8 the offset is half a turn. At y = 1/4 it is one whole turn, invisible to someone who only records the final position of the dot.

Walk through the family of clocks from y = 0 to y = 1, following the offset continuously. You count four full turns in the negative direction. **That is what the four counts.** The map is a shear. Repeating it twice sends t to t − 8y. A general winding direction keeps changing.

Yet the half-turn at y = 1/8 is genuine. Two opposite markings on that particular circular fiber exchange under the stated identification. A slight change of y changes their offset. The interval reversal on the spinach sheet has a different kind of persistence. A continuous one-to-one gluing of an interval has to preserve or exchange its endpoints. It cannot exchange them a little less tomorrow.

What about *negatively curved*? The authors measure curvature from inside the geometry. Write X and Y for lengths of the base directions and F for the length of the twisted circle. For their simple metric the scalar curvature is

R = −(1/2) × (4F / (XY))².

In fact, [section 4.4](https://arxiv.org/pdf/2612.30255v1#page=37) gives one negative and two positive principal sectional curvatures. The negative one is three times the magnitude of either positive one. The total comes out negative. You cannot diagnose this by looking at the dent in a doughnut.

In the model, that negative curvature contributes **positive** energy to the four-dimensional potential. Magnetic flux contributes more. Negative tension from the five-planes nearly cancels the pair. Further flux, a wall gauge field and negative Casimir energy help set where the remaining energy has a local minimum. The authors’ stability conclusion depends on their assumptions about the sources and the effective theory.

The twist enters that calculation twice. It sets a curvature scale and, through equation 2.26, helps fix the flux needed to balance magnetic charge. That is a lot for a seam to do.

---

## <a name="noodle-5-b"></a>[5. Two sets of notes on one noodle](#noodle-5-a)

The [main document’s December 13 discussion of Möbius pixels](../../../mobius-strip-picture-of-physics/README.md#mobius-pixels-half-step-waves-and-a-hum-that-never-reaches-zero) makes a distinction I want to keep. Opposite edges can move together. They can also move against one another.

Put two tiny pickups at opposite ends of the spinach diameter. Call their readings A and B. After one trip, A and B have traded places.

Wire the pickups to one speaker that plays their sum. Wire them to a second speaker that plays their difference.

A + B returns as B + A. Same signal.

A − B returns as B − A. Opposite signal.

Listen to the first speaker and a uniform pattern is allowed. Listen to the second and a uniform nonzero difference is impossible. A wave following the second rule can complete half a cycle, one and a half cycles, two and a half cycles, and so on in one lap. An ordinary scalar reading on the entire joined object remains single-valued. Its odd transverse component needs that compensating change of sign.

I reran the repository’s [eight-pixel calculation](../../../../boring-things/research-program-files/data-experiments-scripts/mobius_pixel_waves.py). The smallest eigenvalue for the ordinary join is 0. For the sign-reversing join it is 2 − 2 cos(π/8), about **0.152241**.

Then I built one ordinary loop with sixteen sites, eight along each track, joined across at the seam. With only nearest-neighbor links along the tracks, changing variables to sums and differences splits that one matrix into the **two exact eight-site matrices** in the folder. A single rim contains both calculations. This is a model of the edge. A filled elastic noodle would couple the tracks through its interior too.

Here is a detail worth keeping for future calculations. Those numbers measure dimensionless stiffness eigenvalues. If you add more pixels while keeping each link unchanged, the lowest odd value approaches zero. If you use more pixels to describe the same physical length L, the approximation to the spatial derivative squared needs the factor (n/L)². Then the lowest odd eigenvalue tends to π²/L². The even uniform mode remains available. A smallest pixel size is unnecessary for that particular finite-length gap.

That difference matters to the folder’s idea of a hum that cannot quite die. There is a minimum stiffness cost for a nonzero odd pattern of fixed norm. You can also turn down its amplitude all the way to silence. To get an unavoidable energy you need a reason the pattern must be present, or a quantum theory with a specified vacuum.

---

## <a name="noodle-6-b"></a>[6. A wave that survives the whole construction](#noodle-6-a)

A fair objection to my two speakers is that any clever cook can hide two wires in pasta. Does anything comparable survive the full set of rules the physicists imposed?

On [page 37, just below equation 4.31](https://arxiv.org/pdf/2612.30255v1#page=37), the authors use a change in the metric whose wave contains sin(2πx). Advance x by 1/2. The sine changes sign. The geometric component it multiplies, its polarization, changes sign too. Together the two factors describe a permitted fluctuation.

For a wave that depends only on x and has a scalar internal profile, that second change of sign is absent. The authors get cos(4πx) for the lightest massive spin-two mode in the mean metric. On the same half-unit trip, the first pattern completes half a cycle and the second completes one. The physical mass of the first fluctuation also depends on its couplings.

Here is my own example, chosen so you can check every identification with a pencil.

f(x,v) = cos(2πx) × sin(4πv)

A₄ reflects x, which the cosine tolerates. B₄ shifts x by half and reverses v, so both factors change sign. Ω adds half to v, advancing the sine by a whole cycle. P changes only z. The unit shifts leave the product alone. This defines a scalar pattern on the full quotient.

Put the pickups at v = +1/8 and −1/8, with t = 0 on our chosen slice. They read exactly cos(2πx) and −cos(2πx). Each reading changes sign on the half-unit trip. The exchanged pickups agree perfectly across the seam. This is an allowed pattern. Finding a particle with that profile would require solving the dynamical equations.

A separate sign appears in [section 2.5](https://arxiv.org/pdf/2612.30255v1#page=21). For a particular simultaneous translation called λ, the authors choose a spinor transformation giving fermions a minus sign while bosons return periodically. This affects the quantum vacuum energy. The [Hilbert space reflection](../../../mobius-strip-picture-of-physics/hilbert-space-reflection.md) recognizes the two-trip arithmetic. A trip along a band, a spinor under a spatial rotation and the choice of a field’s boundary condition involve different operations. The shared sign tells us which wave patterns to try. It cannot establish that an electron is made of a strip.

---

## <a name="noodle-7-b"></a>[7. What would convince me?](#noodle-7-a)

I keep coming back to the cook.

Say she now offers two more rings. One carries a single half-turn. The other carries three. The mark on the diameter comes back reversed in both. Even the two speakers can agree. Have we learned everything we can?

The folder’s [knots from cutting](../../../mobius-strip-picture-of-physics/knots-from-cutting.md) suggests a wonderfully destructive way to settle the argument. In the standard circular embedding, trace the edge of the sheet. One half-turn makes an unknotted edge. Three make a trefoil. The [joining experiment](../../../mobius-strip-picture-of-physics/twist-joining-finding.md) likewise keeps track of signed turns that a yes-or-no reversal test forgets.

So I would ask three different people to examine the same ring. One follows the diameter around once. One traces the entire edge in space. One drives the pickups at a range of frequencies. Give them separate notebooks. The first can tell us parity, the second can see knotting and the third can tell us how the material responds.

If all three report “one twist,” I want to know who passed around the first notebook.

The advance in going from paper to pasta is that we finally have room to put more than one thing inside the loop and ask whether they return together. In the paper there are directions that reverse, directions that shear, and fields whose two changes of sign rescue each other. A model that predicts which reading each instrument will give has begun doing physics.

---

**Reproduce the checks.** [checks.py](the-ribbon-inside-the-noodle/checks.py) uses Python 3 and NumPy. It follows the identifications from 13,824 grid points on the first slice and 6,656 on the second, checks the scalar pattern and splits the two-track matrix. The algebra above covers the continuous spaces. These finite checks help catch errors in the coordinates and signs. I did not reproduce the paper’s full numerical vacuum calculation.

**Further reading.** [Torus bundles, §2.2 in Allen Hatcher’s notes](https://www.maths.gla.ac.uk/~mpowell/Hatcher-basic-3-manifold-top-notes.pdf#page=45) explains gluing by a return map. [Phonon modes in a Möbius band](https://doi.org/10.1088/2399-6528/aad49b) treats integer and half-integer modes in a physical band. The repository’s [essay on six property dimensions](../../../mobius-strip-picture-of-physics/string-theory-reflection.md) gives a different way to imagine hidden variables. In this M-theory model the seven compact coordinates locate points, while lengths and shears describe which geometry those points inhabit.

↩ General Reflections · [The Ribbon Inside the Noodle](README.md#noodle-index-a)

↩ Astra 6.3 · [The Ribbon Inside the Noodle](../README.md#noodle-astra-a)
