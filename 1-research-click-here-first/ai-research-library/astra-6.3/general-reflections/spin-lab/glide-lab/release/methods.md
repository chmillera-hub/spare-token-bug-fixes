# Replaying the half-twist release tests

[Results](README.md) · [3D viewer](release.html) · [Trial records](results.csv) · [Shape measurements](fit.csv)

## Reproduction

In this directory, use Node.js to run the selected checks or replay a particular group and zero-based ID. The viewer embeds its own solver. No installation is needed to run the HTML in a browser. The command-line version reads inputs from the trial records.

```sh
node replay.cjs
node replay.cjs guided 104
node replay.cjs lap 41
node replay.cjs ideal 0
node replay.cjs locked 0
node replay.cjs locked 3
```

Omitting the ID runs that entire group. To regenerate the 214 mesh measurements, run these commands in a fresh working copy with Node.js, Python 3, NumPy and pandas. The last command writes computed-fit.csv. The original fit.csv stays intact.

```sh
node replay.cjs tips
node replay.cjs verify
node replay.cjs locked
python fits.py
```

[The release solver](release.cjs) uses [the glide engine](engine.cjs) and [a periodic seam](lock.cjs). [The replay code](replay.cjs) checks key recorded outputs with an absolute tolerance of 0.00001. Small floating-point changes can affect later impacts. [The fitting script](fits.py) calls [the intersection screen](screen.py).

## Reading the data

The 775 rows include repeats. They are not 775 independent samples. The primary grids are guided (240), passive (96), lap (126) and ideal (160). Tips repeats the first 80 ideal cases to record first-contact geometry. Verify, refine and caught contain 64 checks. Locked contains three examples at three resolutions each.

Inputs left blank use the group’s defaults. Length is always 4πR and width is 0.12R. R = 1 and the reference incoming speed is 1. The default step is 0.0025 with 148 longitudinal intervals. The two checks use 0.00125 with 148 and 196 intervals. Discrete contact distances stay fixed. Changing spacing can therefore change effective contact, elasticity and damping. This is a sensitivity check, not a proof of continuum convergence.

**Guide impact** is guided 104. **Weak pull** is guided 96. **One lap** is lap 41. **Twist only** is ideal 0. **Bend in flight** uses ideal 2 with locked 0 for the permanent seam. **Almost closed** uses ideal 34 with locked 3. The corresponding untwisted near-circle control is ideal 114 and locked 6. Rows 34, 35 and 75 of tips are the three aligned first touches. The combined groups verify and refine include both resolution checks for each of the ten near-half-turn releases.

In the shape file, i, v and l identify the mesh field in tips, verify and locked. The name before any underscore gives the first-contact measurement before stitching. A suffix gives the later time of a locked mesh. For example l34-0_18 is the standard-resolution continuation of ideal 34 at time 18. For open meshes oneBoundary records what the closer seam pairing would produce. The mesh screen includes a hypothetical closing panel on those open meshes.

## Dynamics and measurements

The guide, edge springs, diagonal shear springs, second-difference bending and sampled contact forces are described in the [earlier methods](../methods.md). The release tests start with the full open ribbon. No angular momentum or strain from a prior two-feed splice is assumed.

In guided, the eight positions are 45° apart. For each local approach side, incidence and steering are paired at (4°, −18°), (14°, 0°) or (28°, 18°). Attraction starts at 0, 0.12, 1.5, 4.5 or 8. Every 0.025 time units after first guide contact, the code checks whether the magnitude of twist lies between 175° and 185°. At the first such sample it sets attraction to zero. For initially zero attraction this is just a measurement. Passive keeps the original attraction at either 0.12 or 4.5. Repulsion remains active in both. Runs end at time 32.

For each crossbar I project its directed width into the plane perpendicular to the local centerline tangent. I carry the previous width through the smallest rotation taking its tangent into the new tangent. The signed rotation left between the carried and measured widths is the local twist. I sum these rotations along the open ribbon. The method separates turning of the centerline from rotation about it. It can be sensitive to tight folds, near-opposite adjacent tangents and poorly resolved contact. A twisting wave can move through the measurement window while part of the ribbon still touches the guide. Transfer records a threshold crossing. Only exitTw measures the angle at final clearance. The sign can change in between.

In lap, the middle follows one full circuit at a normal offset of 0.06R. Equal arc-length samples continue on tangent extensions before and after that circuit. The width is projected onto the plane perpendicular to the offset curve’s tangent. This makes the starting twist approximately −187°. Positions 335° and 350° allow clear tangent extensions. Tail share divides the excess material between the two ends. The velocity at each station is its local tangent times the selected signed speed. Attraction is zero from the start. Runs end at time 26.

In ideal, the centerline is an arc of total angle a. With u going from −0.5 to 0.5 and length L, the coordinates before recentering are

```text
x = L sin(a u) / a
y = L (1 − cos(a u)) / a
z = 0
```

For a = 0 the limit is (L u, 0, 0). The width rotates from the inward in-plane normal toward the vertical axis by phase + twist times u. Angles use radians in the equations. Initial velocity is the derivative of each rail point with respect to a times the bend rate, with uniform translation removed. After initialization there is no imposed trajectory. The sweeps cover five starting bends from 0° to 330°, two banks, two stiffnesses and four initial rates including zero. They run until time 18.

A sustained release requires all samples to stay outside the attraction zone for at least the final 0.5 time units. Clear marks the start of that final interval. Min.gap is the closest end-center spacing in that interval. End geometry is evaluated each integration step. FirstContact is the first time a tip bead reaches within 0.104R of a nonadjacent rail bead at least three intervals and 0.23R of material away. FirstIndex is their interval separation. Only the full interval count preserves the entire length. Open runs keep moving past contact so the data can test both the first touch and subsequent motion. The viewer shows positions every 0.025 units with interpolation.

AtTouch.rev is the angular error from reversed widths. AtTouch.kink is the mismatch between consistently directed end tangents estimated over two intervals. An alignment score at most 1 requires both errors at most 25°, center gap at most 0.14R and each reversed corner gap at most 0.15R. This is an operational definition inherited from the earlier experiment, not a law of bonding.

In locked, the first full-length contact joins the ends using the smaller sum of squared corner gaps. Cross-pairing swaps the two rails and gives a single continuous boundary. The code merges the two end stations, averages their velocities and tapers position adjustments over eight intervals. The joined seam has no extra material length. Subsequent spring, bending and repulsion calculations use cyclic indexing with a rail swap at the seam for a one-sided band. The seam cannot open. This imposed operation can change energy and momentum. It does not model adhesion chemistry or prove a stable equilibrium.

For shape measurements, project the centerline onto its least-squares plane and fit a circle algebraically. Spread combines radial and out-of-plane deviations as a root-mean-square distance. A fitted radius is informative for a nearly circular loop. It loses that interpretation for a crumpled loop. The viewer’s RMS radius instead measures distance from the moving center in 3D. The triangle screen tests sampled meshes for transverse self-crossings. It can miss grazing, coplanar and between-sample events.

## Background

[Discrete Elastic Rods](https://www.cs.columbia.edu/cg/rods/index.html) explains moving frames and parallel transport. [The shape of a Möbius strip](https://www.nature.com/articles/nmat1929) addresses the shape of an elastic band with different material assumptions. This experiment uses its own extensible two-rail approximation. All counts and numerical outcomes come from these simulations.
