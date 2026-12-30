<a name="warp-astra-b"></a><a name="warp-index-b"></a>

# How Hard Can You Pull on Spacetime?

*An Astra 6.3 Deep Dive into twist, tension, warp, failure and free light. December 21, 2026.*

I have one long strip with a half-turn in it. I mark off an inch, then another inch, all the way around. I put a little black arrow across every mark.

Now I squeeze.

The first thing I want to know is whether the inches get shorter. The second is whether the arrows begin doing all their turning in the same six inches. The third is whether the strip can save itself by throwing a loop out to the side. And if the thing finally comes apart, I want a camera running. **What, exactly, gets away?**

Those four questions took me through the [121-page preprint by De Luca, Silverstein and Torroba](https://arxiv.org/pdf/2612.30255v1), from the first discussion of twist to the last appendix on what their computer proofs check. The [Möbius physics folder](../../../mobius-strip-picture-of-physics/README.md) supplies the physical guesses. The preprint supplies a different theory in which we can watch several of those moves happen in equations.

My favorite line of inquiry started with the word *warp*. It led to a calculation in which the total amount of twist stays fixed while the geometry and a field rearrange themselves to spend less energy. Farther on, the authors let a twisted circle stretch in one place and shrink somewhere else. And at the edge of their calculation, a probe that seemed perfectly adequate a moment earlier needs entirely new variables.

I’ll mark the changes of model as we go. Page numbers refer to the linked PDF. The last experiment is one I ran for this essay.

<a name="warp-1-a"></a>[1. Two turns and a surprise](#warp-1-b)

<a name="warp-2-a"></a>[2. Where the twist goes when the count stays put](#warp-2-b)

<a name="warp-3-a"></a>[3. Warp factor at the kitchen table](#warp-3-b)

<a name="warp-4-a"></a>[4. Which part actually stretches?](#warp-4-b)

<a name="warp-5-a"></a>[5. Pull, stiffness and a very quiet alarm](#warp-5-b)

<a name="warp-6-a"></a>[6. Which boundary did we hit?](#warp-6-b)

<a name="warp-7-a"></a>[7. How close can we get to the core?](#warp-7-b)

<a name="warp-8-a"></a>[8. What survives a cut?](#warp-8-b)

<a name="warp-9-a"></a>[9. Can the loose end leave as light?](#warp-9-b)

<a name="warp-10-a"></a>[10. A test with three possible endings](#warp-10-b)

**Read across the three essays**

<a name="warp-to-noodle"></a>[The Ribbon Inside the Noodle ↔ How Hard Can You Pull on Spacetime?](the-ribbon-inside-the-noodle.md#noodle-to-warp)

<a name="warp-to-meta"></a>[How Hard Can You Pull on Spacetime? ↔ What Earns a Page in the Notebook?](what-earns-a-page-in-the-notebook.md#meta-to-warp)

---

## <a name="warp-1-b"></a>[1. Two turns and a surprise](#warp-1-a)

The first essay found a disk on which the paper’s glide B₄ acts by a half-turn. Now change just one of the two directions we follow. Trade v for y. Watch the pair y,t.

The result on [page 86, equation A.36](https://arxiv.org/pdf/2612.30255v1#page=86) is the best reason I know to carry two pencils along a Möbius strip.

One pass sends (y, t) to (−y, 2y − t).

Two passes send (y, t) to (y, t − 4y).

Do it by hand. The second time through, the entry 2y has become −2y. Subtract the t address from the first trip, 2y − t. You get −2y − (2y − t) = t − 4y.

Give the first pencil a winding of (0, 1). It comes back (0, −1) and then (0, 1). The folder’s famous little arrow is absolutely at home here.

Give the second pencil a winding of (1, 0). It comes back (−1, 2) and then (1, −4).

**The first traveler reports that everything is back where it started. The second comes in dragging four extra turns of string.**

Those pairs count directed windings of loops on a torus. An integer shift can be invisible if you inspect a single point modulo one, yet show up in how a whole loop winds. The paper records the underlying relation B² = X in [Appendix A.1](https://arxiv.org/pdf/2612.30255v1#page=77), where X is the unit x identification. In this paragraph X names a motion. Elsewhere it also labels a length.

This clarifies why the authors could explore a version with twist 24 and then choose 4 without talking about an even-sided ribbon. For the general glide, replace 2y by Ny/2. Two passes give t − Ny. The parameter N counts the accumulated shear. A direction at y = 0 can keep its two-pass reversal for every allowed N. The general shear keeps a record of which N the authors picked.

When the paper calls a local scale a twist, it also uses a = NF/(XY). Change the lengths with N fixed and this scale changes. That is close to the folder’s distinction between a count of turns and how tightly they are packed. In [Appendix A.5, page 83](https://arxiv.org/pdf/2612.30255v1#page=83) a third usage appears. A field changes sign when orientation reverses. The sign tracks the local choice of orientation, just as the arrow on the strip does. Looking up every *twist* and replacing it with a number of half-turns would lose both of these distinctions.

That suggests an experiment for the [joining page](../../../mobius-strip-picture-of-physics/twist-joining-finding.md). After two ribbons meet, track the edge, a printed transverse arrow and an independent winding around the cross-section. If a model says two signs canceled, ask which of the other records it predicts should go blank too.

---

## <a name="warp-2-b"></a>[2. Where the twist goes when the count stays put](#warp-2-a)

In the [folder’s division experiment](../../../mobius-strip-picture-of-physics/division-finding.md), spreading a half-turn out changes which parts can meet flat enough to reconnect. The end-to-end count has stayed the same. The location of the twist matters to what can happen next.

On [pages 26–27, equations 3.12–3.15](https://arxiv.org/pdf/2612.30255v1#page=26), the authors keep both total twist and flux periods fixed. They let the local curvature of the circle connection and the flux change together. What costs energy in this part of the calculation is a mismatch P between two contributions. A positive function K varies from place to place. The cost is weighted by 1/K.

Imagine two equal stretches. In the first, K = 1/2. In the second, K = 3/2. The paper deliberately exaggerates the difference so we can see it. Keeping P uniform costs 4/3 as much as letting P follow K. The second arrangement saves a quarter of the first arrangement’s cost.

Here is a ribbon calculation that reproduces the reason.

Take a straight rod of unit length with the end frames held half a turn apart. This isolates twisting from the bending required to close a noodle. Keep the total signed rotation fixed at π. Give the two halves torsional compliances of 1/2 and 3/2. Compliance measures how easily each part turns under a given torque. Assume the energy per unit length is twist rate squared divided by twice the compliance.

Spread the turn evenly. Each half does 90°. Now let the rod settle. With no other applied torques, the same torque must pass through both sections, so the more compliant half turns three times as far. The angles become **45° and 135°**. Their sum is 180°. The energy falls by 25%.

This is an exact match between two small minimization problems. In one, the quantity that moves around is a combined flux and curvature mismatch. In the other, it is twist per length. The preprint also has constraints on which changes the fields can make. An elastic strip can bend, buckle and develop contact. Neither complication appears in my two-piece rod.

A prediction follows for the folder. Give one section more freedom to turn. A connection attempt that failed yesterday because two faces met at an angle may work today, even though nobody added or removed a half-twist.

---

## <a name="warp-3-b"></a>[3. Warp factor at the kitchen table](#warp-3-a)

Draw a checkerboard on soft dough. There are at least three things you might mean by *warped*. The squares might change size. The corners might stop being right angles. Or the sheet might bend into a cylinder while every measurement made along the sheet stays the same.

In [equation 2.11](https://arxiv.org/pdf/2612.30255v1#page=13) the warp factor multiplies the four-dimensional spacetime part of the squared interval. Its value depends on where you are in the compact directions. If that multiplier is u, a fixed spacelike coordinate interval in the external directions has a proper length scaled by √u. Clock intervals scale by the same square root for the corresponding fixed internal position.

The authors give us an especially vivid example in [equation 3.1](https://arxiv.org/pdf/2612.30255v1#page=21). Near an isolated five-plane, the classical exterior geometry treats directions along the plane differently from directions across it.

Parallel length multiplier = K^(−1/6)

Transverse length multiplier = K^(1/3)

The paper writes squared distances. Taking square roots is essential. For their isolated example, seven eleven-dimensional Planck lengths from the plane, K = 1 − π/7³. One reference meter laid parallel would correspond to about 1.001535 meters in the scaled metric. One laid transversely would correspond to about 0.996938 meters. The meter is just a convenient way to read a ratio.

**One direction stretches while another contracts at the same location.** We can make the picture even more specific. In the noodle of the first essay, t lies along the five-plane and v runs across it. A tiny round set of coordinate marks in those directions, initially equal in the unwarped metric, would read as an ellipse under these local scaling factors. Its axis ratio is K^(−1/2). This uses the same pair of directions as the noodle, evaluated in the local exterior example. Our original fixed slice does not run through the source.

That calculation tells us how rulers compare. To infer tension in a material from the ruler readings I would also need its relaxed shape and a law relating deformation to force. The paper supplies gravitational field equations. It assigns the OM5 planes a signed tension of −T₅/2 in [equation 2.4](https://arxiv.org/pdf/2612.30255v1#page=12). That coefficient is part of the source’s energy and stress. It is a different quantity from how hard my fingers are pulling on the noodle.

---

## <a name="warp-4-b"></a>[4. Which part actually stretches?](#warp-4-a)

For the question about squeezing, the best passage in the paper sits forty pages in.

In [equation 5.4](https://arxiv.org/pdf/2612.30255v1#page=40) and [equation 5.13](https://arxiv.org/pdf/2612.30255v1#page=42), the authors allow the length of a circular direction to vary as you travel along x. You can picture a row of tiny hoops, one at each ink mark. Some hoops get larger and some get smaller. Hold the mean change at zero. Keep the flux fixed.

Make one hoop 1% longer. For the field component in their example the strength drops by about 1% and its square drops by about 2%, to first order. Doing that where the field was strong saves more than doing it where the field was weak.

The leading change is proportional to the negative of the average of h times ε. Here h measures the local departure of K from its mean and ε is the local fractional stretch. Put the larger hoops where h is positive and the smaller hoops where h is negative. You save energy in this term. Move the same stretch pattern around by half a wavelength relative to a sinusoidal h and the saving becomes a cost. Move it by a quarter wavelength and the linear effect vanishes.

That is a wonderfully peculiar answer to “How much did you stretch it?” I could supply the maximum stretch, the mean stretch, the total twist, and even the entire list of lengths in their proper order around the circle. **I could forget to say which hoop was beside the source and get the sign of the energy change wrong.**

In the folder’s [six-property picture](../../../mobius-strip-picture-of-physics/string-theory-reflection.md), twist position and wave timing have separate jobs. Here is one reason to give their relative placement a job of its own. Two patterns each free to slide on a uniform loop can acquire a preferred alignment when they interact.

---

## <a name="warp-5-b"></a>[5. Pull, stiffness and a very quiet alarm](#warp-5-a)

Set a spring on the table. At its relaxed length the net pull is zero. Nudge it. How rapidly the pull builds is a different measurement. The first is about the slope of energy. The second is about how the slope changes.

The preprint’s *residual force* asks how much a trial configuration wants to move. Its *Hessian* describes how the energy bends for combinations of changes. [Appendix C, page 89](https://arxiv.org/pdf/2612.30255v1#page=89) starts with a tiny model of a shear and a flux adjustment. A small mismatch leaves a small initial push even though a substantial cost of moving farther remains.

Take two possible changes in a ribbon, a squeeze a and a slide b. Suppose their quadratic energy is a² + b² − 3ab. Test either alone and the energy goes up. Try a = b and the energy goes down. Two reassuring tests, one missed escape.

The paper takes one extra precaution. Every time the physical internal fields change, the allowed external warp profile has to be solved again. In [section 5.4](https://arxiv.org/pdf/2612.30255v1#page=53) and [Appendix B](https://arxiv.org/pdf/2612.30255v1#page=88), the constrained stationary point in the warp variable is locally a **maximum** in their tested quadratic description. They substitute the solution before testing the physical directions for a minimum. Treating every variable on the page as a loose spring that rolls downhill would give the wrong stability test.

The authors even ask about elasticity directly. On [page 70](https://arxiv.org/pdf/2612.30255v1#page=70), for an isolated flat plane under their symmetry and field assumptions, they argue that there is no extra independent elastic response at the two-derivative order after accounting for known exchanges. They go on to estimate higher-order response to tidal fields. The microscopic coefficient is unknown. A model that assigned this plane a freely adjustable ordinary spring constant would need to explain where that freedom came from.

A paper loop can teach the distinction between a constraint and free motion. Pin two points at a fixed separation. The force carried by the pins changes every time you bend the loop. Give the pins their own free motion and you have changed the experiment.

---

## <a name="warp-6-b"></a>[6. Which boundary did we hit?](#warp-6-a)

“Where’s the boundary?” turns out to be four excellent questions.

**Where does the object end?** The Hořava–Witten wall is the physical boundary arising when the ends of an interval are exchanged. It carries a gauge field. In [Appendix D, page 107](https://arxiv.org/pdf/2612.30255v1#page=107), the energy density on the wall enters a condition on how the warp factor and the boundary geometry meet. The edge helps determine what the interior is allowed to do.

**Which shapes can I even draw?** The folder’s [smallest-size page](../../../mobius-strip-picture-of-physics/smallest-size-finding.md) leads to [Richard Schwartz’s paper-band theorem](https://arxiv.org/abs/2308.12641). For a smooth embedded Möbius band made from a flat rectangle without stretching, length divided by width must exceed √3. For a width of 1 centimeter, length 1.70 centimeters is out. Shrink both dimensions together and the ratio stays put. A rule about admissible shapes alone gives neither a minimum length of spacetime nor a force at which fibers break.

**How far can the system move and come back?** The preprint’s [volume barrier, equation 5.46](https://arxiv.org/pdf/2612.30255v1#page=64), sits in the space of possible geometries. In their reference potential at fixed flux, the saddle they find has about 2.19 times the starting internal volume. The energy rise to it is about 1.02 times the value at the minimum. That is a route toward much larger volume. The number 2.19 is a seven-dimensional volume ratio. It tells us nothing like “the strip tears at 119% elongation.”

The detail I would steal for a ribbon experiment is the cost of locking the shape. The authors estimate a roughly threefold higher barrier if particular shape variables are held fixed. In the folder’s main essay an overwound ribbon can throw out a coil. Put it in a narrow transparent channel that prevents the coil and measure again. A breaking point reported without saying what the strip was allowed to do can mislead us.

**Where does our calculation stop earning our trust?** That boundary deserves a whole scene.

---

## <a name="warp-7-b"></a>[7. How close can we get to the core?](#warp-7-a)

An investigator lowers a tiny probe toward the source. The probe gets easier and easier to move. The investigator keeps writing numbers on a sheet. Then the formula on the sheet says that moving the probe ought to cost negative kinetic energy.

What broke?

For the isolated source in [section 3, page 22](https://arxiv.org/pdf/2612.30255v1#page=22), set the regular part of K to one. Measure r in eleven-dimensional Planck lengths. The exterior expression is

K = 1 − π/r³.

Extrapolate it and you hit zero near r = 1.465. The authors stop using that classical description before reaching this point. They match the weak exterior to known properties of the source. [Section 5.5](https://arxiv.org/pdf/2612.30255v1#page=58) tests matching radii from 7 to 16 in the same units. The matching surface is something the investigators move to check the calculation. An actual crack would not move just because they changed their bookkeeping.

[Appendix E, page 108](https://arxiv.org/pdf/2612.30255v1#page=108) follows the probe story after reducing along a circle. Near the resulting plane, strings connecting the probe to its image become light. Here *light* means low in energy. The position of the probe alone no longer describes the relevant motion. In a related supersymmetric example, a dual description gives the probe a positive kinetic energy. The microscopic geometry of this core remains unresolved.

For a ribbon version, measure a taut band with a camera that records only its centerline. At some compression the cross-section flattens. Two sides touch. A new low-energy sliding motion appears between them. No amount of extra precision in the centerline measurements supplies the missing coordinate. The camera may report a bizarre law of motion precisely where the strip has acquired another way to move.

There is even a Möbius connection in what surrounds the core. Opposite directions in the five transverse dimensions are identified, so the surrounding space is real projective four-space, RP⁴. Restrict the directions to a three-dimensional linear subspace and you have RP². Remove a small open disk from that projective plane and a [Möbius strip remains](https://math.hmc.edu/funfacts/projective-planes/).

Try reversing the surgery. A disk closes the one edge of that Möbius strip to make RP². Can we just plug the whole RP⁴ with a smooth five-dimensional cap? The authors point out that RP⁴ has Euler characteristic 1. The entire boundary of a smooth compact five-manifold has even Euler characteristic. A single cap of that kind fails a topological test. That is a genuine limit on how the geometry could close. It leaves the question of what the core does wide open.

---

## <a name="warp-8-b"></a>[8. What survives a cut?](#warp-8-a)

Here is where I left the paper and ran a new version of the folder’s [eight-pixel program](../../../../boring-things/research-program-files/data-experiments-scripts/mobius_pixel_waves.py).

It starts with a sign-reversing join. Neighboring pixels prefer equal readings. Across the last link, the values prefer to be opposites. I wanted to hear the instant the seam failed.

Keep the seven ordinary links at unit stiffness. Let g be the stiffness of the reversing link. For eight readings q₀ through q₇, twice the spring energy is

sum of (qⱼ₊₁ − qⱼ)² for j = 0 through 6, plus g(q₇ + q₀)².

At g = 1 we have the folder’s twisted ring. At g = 0 we have a chain with free ends. In between, the seam is easier to deform. I choose g by hand. The model does not yet predict how much pulling changes it.

I expected the lowest note to fall. I got two answers.

**At full strength**, the lowest two stiffness eigenvalues coincide at 0.152241.

**At half strength**, one has dropped to 0.120615. The other is 0.152241.

**At one tenth strength**, the first has fallen to 0.042127. The other is 0.152241.

**With the seam completely gone**, the first reaches zero. The other is 0.152241.

What the hell is holding the second one up?

Write the pattern qⱼ = cos(π(j + 1/2)/8). Its two end values are exact opposites. The seam spring is perfectly relaxed for that entire pattern. Its force on the pattern is zero at every value of g. You can remove a spring that never did any work in that motion and the motion keeps its original stiffness.

The other pattern can gradually flatten as the seam weakens. When the join disappears, a constant displacement costs nothing. Repeating the calculation at 16 and 32 sites gives the same split at the corresponding scales. With equal unit masses the frequencies are proportional to the square roots of these eigenvalues.

Here is the control experiment. Weaken *every* link to half strength. Both original eigenvalues drop together to about 0.076120. A weak seam splits a pair that a uniform softening leaves together.

That distinction is worth taking to any physical model of this idea. **One instrument could listen right through the opening of the loop and report that nothing happened.** Give the other instrument a motion that actually loads the join.

---

## <a name="warp-9-b"></a>[9. Can the loose end leave as light?](#warp-9-a)

The [confined-light reflection](../../../mobius-strip-picture-of-physics/confined-light-reflection.md) imagines a closed strip keeping energy in circulation and a strip cut across its width carrying energy away. What could survive the cut?

Before the cut, someone can follow an arrow all the way around and ask whether it comes back reversed. After the cut there is no closed trip on which to ask. The paper can retain a twist for a while. Hold its ends and you can keep it indefinitely. Release both ends and the angle can unwind. The closed-loop rule has ceased to enforce the twist.

That suggests two versions of the idea. The strip itself could leave, carrying a shape for which we would need a new persistence law. Or the opening could release an excitation that used to circulate, leaving the material behind. The second version suggests an experiment on the spring model.

If a seam of stiffness g opens suddenly at fixed displacements, its term in the potential drops by g(q₇ + q₀)²/2. Where that energy goes depends on the agent opening it and the degrees of freedom coupled to it. The eight coordinates alone cannot answer. A cut with [free ends reflects waves](https://www.acs.psu.edu/drussell/Demos/reflect/reflect.html). It gives them nowhere outside the chain to go.

Attach an outgoing channel to each end instead. A pulse can now travel away. In an ideal line with matching mechanical impedance it can pass into the next line without reflection. Joining the exit channels, leaving the ends free and attaching a dissipative load lead to different outcomes for the very same initial cut. **A theory of escape needs somewhere for the escaping energy to live.**

If the candidate is a photon, give it a harder test. Take a massive isolated object at rest in ordinary flat spacetime. Its total momentum is zero. One outgoing photon of nonzero energy E carries momentum of magnitude E/c. If nothing remains to recoil, those statements cannot both hold. Two opposite photons of equal energy can balance the momentum for a suitable neutral starting state. A charged starting object also needs somewhere for its charge to go. The [folder’s account of two oppositely twisted partners](../../../mobius-strip-picture-of-physics/README.md#the-building-block-a-particle-as-a-twisted-ribbon-of-space) gives us a much more interesting starting condition than one isolated electron disappearing.

For the kinematics, see [the Illinois two-photon example](https://courses.physics.illinois.edu/phys436/fa2014/p436web/p436web/special_rel3-notes.pdf#page=9). To identify an escaping wave with light we would also have to recover electromagnetic propagation, the [two photon helicities](https://scipp-legacy.pbsci.ucsc.edu/~haber/ph218/Helicity_formalism.pdf#page=2) and the way the field couples to electric charge. [Section 6 of the preprint](https://arxiv.org/pdf/2612.30255v1#page=73) discusses the further work needed for realistic particle physics. The preprint gives no rupture-to-photon process.

---

## <a name="warp-10-b"></a>[10. A test with three possible endings](#warp-10-a)

I would put the camera back where we started and give it three endings to look for.

In the first, the strip buckles and stays closed. Send a pulse around it. The return time can change and the transverse arrow can keep coming back reversed. The geometry bent. The rule at the join survived.

In the second, the reversing bond loses stiffness. One response softens while its partner scarcely moves in the ideal model. Remove the join entirely and a uniform displacement becomes available. An incoming pulse reaches a free end and turns back. The strip has opened. No energy has escaped into a new field.

In the third, the join opens onto two outgoing lines. Put sensors down those lines. Measure how long the signal takes to arrive, how much returns, how much the attachment absorbs and how much work the mechanism that opened it did. Only now can the sentence “the energy got away” be checked.

I ran a version of the second and third endings. At the instant after opening I gave the fourth of eight masses a unit kick, with all springs initially relaxed. In one run the ends were free. In the other I attached 48 identical masses and springs on each side. At time 12, with unit masses and unit spring constants, all the energy remained in the free chain. On the extended chain, **77.77% had traveled out into the extensions**, 1.82% was in the two connecting springs and 20.40% was in the original eight sites and their internal bonds. The small shortfall from 100% is rounding.

I doubled the extensions to 96 on each side. The fractions agreed to within 0.00000000001. This is a snapshot before reflections from the distant ends matter. I supplied the kick in both runs so I could isolate propagation from the question of what pays for it. The model conserved the energy of the complete chain. The figure 77.77% belongs to this kick and this time.

To turn this into a breaking model, give the seam an opening cost G and a law for the forces it supports. In the simplest fixed-displacement comparison with all other terms unchanged, opening becomes energetically favorable if g(q₇ + q₀)²/2 exceeds G. A barrier can delay that change. A buckle can prevent it. G is a parameter we have introduced, with units of energy. The paper’s matching radius supplies no value for G.

The question I would put on the front of the next notebook is this.

**Can two strips store the same energy, have the same number of half-turns and have the same overall displacement amplitude, yet only one opens because the motion in the other never loads the seam?**

There is an exact answer in the eight-site model. Give one chain the cosine pattern from the experiment and the other the sine of the same angles. Both have the same sum of squared displacements. Both store 0.304482 units of energy. The cosine puts zero in the seam. The sine puts **a quarter of its entire energy** there, about 0.076120.

Choose G = 0.04 in the same units and freeze the displacements for the comparison. One can pay the cost of opening from the seam energy. The other cannot. The choice of G is mine. The unequal loading follows from the two patterns. If the strip were free to change shape before it failed, the result might change again.

That is where I would make the camera look. Two loops can carry the same amount of energy and tell completely different stories at the point where they might come apart.

---

**Reproduce the experiment.** [seam.py](how-hard-can-you-pull-on-spacetime/seam.py) requires Python 3 and NumPy. It checks the two-pass shear, the local length multipliers, the redistribution of twist in the rod, the spring spectra, the two seam loads and energy transport after a kick. It compares the loads with an illustrative cost G. It does not simulate the fracture itself. The script makes no claim about photons or a spacetime breaking scale.

↩ General Reflections · [How Hard Can You Pull on Spacetime?](README.md#warp-index-a)

↩ Astra 6.3 · [How Hard Can You Pull on Spacetime?](../README.md#warp-astra-a)
