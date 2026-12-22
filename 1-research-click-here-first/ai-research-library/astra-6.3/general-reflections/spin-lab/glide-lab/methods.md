# Möbius Glide Lab · How to reproduce the experiment

[Findings](README.md) · [Standalone lab](glide.html) · [Engine](engine.cjs) · [Replay](replay.cjs) · [Geometry](geometry.cjs) · [Mesh check](screen.py) · [Flight data](flight.csv) · [Contact data](contacts.csv)

## Run it

The standalone HTML has the calculation and viewer inside it. Download the raw file and open it in a modern browser. It uses a local Web Worker. No network connection or package installation is needed for the viewer.

For a numerical replay, put the two CSV files and the three CJS files in the same directory. In that directory, run the following with Node.js. The first command checks 13 selected runs against the recorded values. The second checks prescribed surfaces. The others replay the same empty-space impact at progressively smaller time steps, then change the spatial resolution.

```sh
node replay.cjs
node geometry.cjs
node replay.cjs banked 70
node replay.cjs banked 70 0.00125
node replay.cjs banked 70 0.000625
node replay.cjs banked 70 0.00125 92
```

Each data row is identified by group and zero-based id. For pairs the optional last argument is the number of intervals contributed per feed. For one strip it is the target spacing, for example `node replay.cjs explore 118 0.00125 0.066`. Runs with overrides skip the comparison with the original CSV. Near simultaneous contacts can be sensitive even to floating-point differences.

To inspect the terminal geometry run `node replay.cjs audit` in a fresh working directory containing those files. Then run `python screen.py` with Python 3 and NumPy. This replays the 13 one-sided explore cases at two steps and the three full-length one-sided banked cases at four resolutions each. A run with no cut produces no mesh. Single-case commands also write meshes when a loop closes. The screen reads every JSON in the local mesh directory.

## What the six presets load

**Long glide** uses grid 379. Grid 378 removes attraction. Grid 1588 gives the 370.8° sweep. **Curved exit** uses grid 1382. **Tip spiral** uses tip 163. **Cut a loop** uses explore 118. **Two feeds** uses joined 71. Its half-step counterpart is half 56. **Empty space** uses joined 10, with joined 9 as the unbanked comparison. Set incidence to 36° and bank to 28° for banked 70. The other full-length one-sided banked cases are 214 and 240.

## Data map

[flight.csv](flight.csv) has 3,064 rows. In grid, 2,304 launches use two rest lengths, eight positions, two local approach sides, four incidence angles, three steering angles and six attractions. Compare rows with the same inputs apart from A for the 384 matched weak-attraction tests. The tip group has 760 additional short-ribbon launches with a 16-unit time window. I searched for conspicuous examples, so the presets are selected demonstrations.

[contacts.csv](contacts.csv) has 3,106 rows. Feed contains the 864 regular single-feed tests. Explore contains 850 wider single-feed tests. For the 288 guided pairs use joined IDs 15 through 302. The corresponding half and wall IDs are smaller by 15. Half uses half the time step. Wall uses the untwisted cylinder. Joined IDs 0 through 14 are extra empty-space tests. Matched uses 72 unbanked empty-space controls, one for each set of launch inputs after removing the redundant attraction choices. Banked has 441 free-space trials with incidence 30° through 70° in 2° steps and roll 0° through 80° in 4° steps. Changing the surface changes the local launch frame. Some settings are equivalent under symmetry. No frequencies in this report estimate a population probability.

Count nonblank stitch.restLength values across the contact file to get 1,200. All are 4π to the precision stored. Blank hit.j means no eligible closure before the time limit. A one-sided candidate has boundaries = 1. For a pair hit.j > 74 keeps material from both feeds. Exactly 148 keeps everything at the standard spacing. The interactive display counts a join exactly on a cut as included. The two-feed material test here uses the strict inequality. The counts include all outcomes of the stated rule, even when the seam is awkward or the mesh intersects a surface. The separate geometry screen applies only to the cases specified above.

## Equations and units

Lengths use the radius R of the guide centerline. Speed uses incoming speed V. Time uses R/V. Set R = V = 1. The original fixed surface at azimuth u and transverse coordinate v has

```text
rho = 1 + v cos(u/2)
p = (rho cos u, rho sin u, v sin(u/2))
-0.44 <= v <= 0.44
```

The cylinder control uses p = (cos u, sin u, v). Position u, incidence inc, steering yaw and bank are in degrees in the files. The equations use radians. Incidence is measured from the local tangent plane. Steering rotates the approach within that plane. Side selects the local normal sign. Bank rolls the second strip around its velocity. The intended aim point can be preceded by a different encounter on the approach ray.

A strip consists of two rails of equal point masses, 0.12 apart, with transverse, longitudinal and diagonal damped springs. The spacing h is the rest length divided by the rounded interval count. Each axial spring uses k = 64/h² and damping 0.38 sqrt(k). Diagonals get half weight. A three-node second difference on each rail gives bending energy proportional to B/h⁴ times the squared difference, with additional bending damping. This is an extensible mass-spring approximation with shear resistance. It has no independent material torsion law. The integrator updates velocities, then positions, using dt = 0.0025 unless specified. Peak relative spring strain and sampled contact penetration are reported. The computation allows finite deformation.

At the edges and midpoint of each crossbar, estimate distance to the guide. The gap g is this distance minus 0.031. The repulsive acceleration for g < 0 is max(0, −24500g − 115 times normal speed), with regularized sliding friction proportional to mu. Subtract A times (1 − clamp(g/0.105, 0, 1)) in the outward normal direction. A is a short-range attraction scale in V²/R. The two rails share the middle sample. Rail beads at least three stations apart repel within 0.104. Different incoming strips have the same bead repulsion. All contact approximations are discrete.

Sweep is the largest unwrapped angular span in a single uninterrupted stay of the leading crossbar within the near-surface zone, including tests with A = 0. It does not require pressure against the surface. Released requires at least 21 post-clearance samples spaced about 0.025 apart. BendExit is one minus the ratio of end span to current centerline length at the first sample after final clearance. Turn is the signed unwrapped winding of the tip relative to the center projected perpendicular to the outgoing center-of-mass velocity. The grid’s largest center-position residual from straight post-release motion was under 1.4 × 10^-14 R among 1,396 classified releases. Joining is disabled in flight.csv.

The end-to-end registration test used gap ≤ 0.14, both cross-paired corner distances ≤ 0.15, width reversal error ≤ 25° and tangent mismatch ≤ 25° together. The largest normalized error is the score. No grid run reached match.score ≤ 1 at the sampled times. This test is deliberately different from the permissive contact rule below.

## Cutting and stitching

The hypothetical supply is represented by finite free incoming strips. It exerts no pulling force. In a pair each starts with 88 intervals of h = 2π/74. When eligible tips touch, cut off the last 14 intervals of each, retain 74 from each and weld the fronts. The common crossbar receives averaged velocities. Its position is adjusted to a single width and the displacement tapers to zero over eight intervals. The joined strip has 148 intervals. This sets the unstretched length independently of location, travel time or stretch. The instantaneous weld can add or remove energy. The discarded tails and the hypothetical supply are outside the later dynamics.

For a single feed, guide contact enables closure. For a spliced pair either new end can close, even in empty space. A tip bead must reach within 0.104 of a rail bead at least three intervals and at least 0.23 of material away. This approximates contact with the strip body at sampled stations. The nearest eligible bead wins within an end. The first end is checked first for simultaneous events. On a guide, a proposed bridge is rejected if any of 45 interior and side samples comes within 0.012 of the guide. This test is incomplete. A cut retains the portion from the closing tip through the struck station.

The default seam chooses the pairing with the smaller sum of squared corner distances. Width vectors more than 90° apart select crossed pairing. The alternative cornerLock keeps the first contacting beads together at final closure. The same two physical contacts can give different surfaces under these rules. The program adds an idealized panel and traces connected components of all mesh edges belonging to only one panel. For a rectangular band with these two possible end pairings, one boundary indicates Möbius topology and two indicate an ordinary annulus. That test alone says nothing about the surface intersecting itself. The connecting panel adds no material to our reported rest-length budget. No force calculation makes the seam smooth.

The guide is permanent. A completed loop is locked and the trial stops. It cannot reopen, collect another strip or prove it could survive subsequent relaxation. Testing a second generation of freely moving guides would require additional physics.

The optional mesh screen triangulates the final strip and uses 384 angular intervals on the guide. It checks strict transverse edge-through-triangle intersections in the final mesh and computes the closed centerline’s winding around the guide axis. It can miss grazing, coplanar and earlier intersections. Axis winding alone does not determine linking with the guide. Zero reported crossings is a limited check.

## Physical context

[Wolfram MathWorld on the Möbius strip](https://mathworld.wolfram.com/MoebiusStrip.html) gives the standard surface and its topology. [OpenStax on center-of-mass motion](https://openstax.org/books/university-physics-volume-1/pages/9-6-center-of-mass) explains the free-flight check. [CERN on the Higgs field](https://home.cern/science/physics/higgs-boson) describes the physical field. The cut, supply and seam rules in this experiment are conjectural additions. All launch counts and numerical values above come from this code.
