# One moving surface, many material histories

[Read the deep dive](README.md) · [Run the visual comparison](https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/ai-research-library/astra-6.3/general-reflections/spin-lab/which-way/motion.html) · [Offline HTML](motion.html) · [Numerical check](check.py) · [Results](motion-checks.csv)

## Why the shapes agree

I used the thin middle surface of the [original animation](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/f8a99f594c1c0baf780249f6778bdfc5db10ee59/1-research-click-here-first/spinning-shapes/inside-out-mobius.html). Its centerline radius R is 1.05. The distance W from the centerline to the edge is 0.46. The rendering adds a little thickness. The calculations below use a sheet of zero thickness. I prescribe its motion and track the mass attached to it.

Give every point a permanent label (u, v). At the start, u measures angle around the ring and v measures signed distance across the width, from −W to W. At the join, (u + 2π, v) is the same material label as (u, −v). Keep u unwrapped during calculations to avoid accidentally putting a tracked particle on the other edge.

Let a be the angle advanced by the *pattern*. All angles in the equations are in radians. Choose a constant k, the ratio of material orbital speed to pattern speed, both measured as angles per unit time.

```text
position around the ring      φ = u + k a
tilt relative to local radius h = u/2 + (k − 1) a/2
distance from central axis    ρ = R + v cos(h)

x = ρ cos(φ)
y = ρ sin(φ)
z = v sin(h)
```

A rigid rotation has k = 1. A roll at fixed stations has k = 0. An equal and opposite orbit has k = −1. In the first case the tilt of a labeled slice never changes relative to its own outward radius. In the last case it rolls through a full negative turn per pattern lap.

**Eliminate u.** At any given location φ around the ring, h = (φ − a)/2. The material speed k has vanished. At that location all the solutions cover the same width interval. As u ranges over a lap, φ does too. The sign change at the seam only swaps the ends of that interval. This proves equality of the entire occupied surface for every instant.

It also proves the limit of the claim. If a fixed marker reports u as well as φ, the information about k comes right back. Equally, if you prescribe rigidity, the rolling motions fail the distance test below. The animation's exact equality concerns the ideal continuous geometry. A renderer may introduce tiny mesh, lighting or sampling differences.

## What the movie leaves undetermined

At an interior point on a smooth surface, a sequence of shapes determines how fast the surface moves locally perpendicular to itself. Motion along the surface can leave the shape unchanged. This is the local distinction used in [descriptions of moving interfaces](https://www.iue.tuwien.ac.at/phd/sheikholeslami/node8.html). On a Möbius strip choose a normal locally. Reversing the sign convention leaves the physical normal component unchanged.

Here's a direct check. Call the position at fixed spatial angle φ, width v and phase a the vector F(φ, v, a). Write Ω for the pattern rate, da/dt. A particle has dφ/dt = k Ω. By the chain rule its velocity is

```text
V = Ω ∂F/∂a + k Ω ∂F/∂φ
```

For two choices of k, the difference is a multiple of ∂F/∂φ. That vector lies along the surface. Even at v = ±W it runs along the boundary, so the edge itself gives no extra clue here. Nothing in this argument would let a ribbon flow through a fixed boundary sideways.

This is one instance of an inverse problem. Knowing the occupied points in space doesn't supply the correspondence between points at successive times. Mechanical restrictions on the material, a measured density field, a reliable tracer or velocity data can narrow the possibilities. A bright reflection can move as the surface tilts. It needn't follow a particle.

## What the energy counts

For the numbers here take M = 1 and Ω = 1 in consistent model units. I distribute mass uniformly in the initial labels, with dm = M du dv / (4πW). Each slice of a given angular width carries the same mass. This choice keeps the center of mass at the origin. The mass per unit of physical surface area can vary as the strip stretches. A real uniform sheet cut and bent into shape could have a different distribution.

The orbital speed is k Ω ρ. The radial and vertical velocities are the two components of a local roll with speed |v (k − 1) Ω/2|. These directions are perpendicular. Averaging over the labels gives mean v² = W²/3 and mean ρ² = R² + W²/6.

```text
A = R² + W²/6
B = W²/12

axial angular momentum   Lz = M Ω k A
kinetic energy            K = M Ω² [k² A + (k − 1)² B] / 2
```

For the rigid motion, Lz = +1.137767 and K = 0.568883. For a roll in place, Lz = 0 and K = 0.008817. For the reverse orbit, Lz = −1.137767 and K = 0.604150. The energy ratio for spin versus pure roll before rounding is A/B = 64.523629… . These are model outputs. The sign of Lz follows directly from each point's orbital direction for any positive mass distribution about this fixed axis because dLz = ρ² k Ω dm.

**Could there still be angular momentum pointing sideways?** Yes. For this mass model the sideways terms from the pure roll cancel around the loop. The roll contribution in each slice is proportional to its local tangential unit vector after averaging across the width, with the same coefficient at every angle. Those unit vectors sum to zero. The spin contribution, however, contains a correlation between height and distance from the axis. Integrating gives

```text
L sideways = −M Ω k B (−sin(a), cos(a), 0)
```

So in this example even the perfectly regular rigid spin about the illustrated axis generally needs a torque to keep that axis fixed. The sideways vector turns along with the pattern. A freely released rigid object would follow its own inertia tensor and initial angular momentum. The [free-rotation simulator](../README.md) solves that different question. The light-driven experiment has its own material response, energy input and contacts.

K excludes elastic energy, heat, support hardware, and the work needed to produce the deformation. An energy ratio between two prescribed velocity fields cannot tell us how much power two real machines would draw.

## How much does the edge stretch?

The [earlier geometry check](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/f8a99f594c1c0baf780249f6778bdfc5db10ee59/boring-things/research-program-files/spinning-shapes-scripts/tap-lab-scripts/same_shape_check.py) correctly gives the radius ratio 1.51 / 0.59 ≈ 2.56. Its last line uses that as the stretch of a small edge segment. There's a correction because the edge also changes height or radial position along a slice-to-slice step.

For a small increment du along a material line of fixed v, the circumferential displacement is ρ du. The width direction also tilts by du/2, adding a perpendicular displacement of magnitude |v| du/2. The local length per radian is therefore

```text
ds/du = sqrt(ρ² + v²/4)
```

For the same short edge segment moving between its inward and outward extremes, the ratio is

```text
sqrt((R + W)² + W²/4) / sqrt((R − W)² + W²/4) = 2.41204376…
```

A direct finite-segment check gives the same result. This is the ratio of the longest and shortest lengths in the ideal motion. It doesn't specify the relaxed length of a fabricated strip. The special inside-out motion here would be impossible for a sheet that preserved every material distance. Other flexible bands can take different paths through space.

## Reproduce the check

Download [check.py](check.py) and run `python check.py` with Python 3 and NumPy installed. The script writes [motion-checks.csv](motion-checks.csv) beside itself. Each row corresponds to one of 41 values of k from −1 to +1 in steps of 0.05. The visual comparison uses the same equations and range.

At each of 97 phases across two laps I sampled 128 angles and six weighted points across the width. That gives 3,054,336 three-dimensional comparisons. One construction rotates the initial Cartesian ribbon rigidly. The other evaluates each moving label directly. I compare the moving point (u, v) with the rigid point labeled (u + (k − 1)a, v) because those are the points that should coincide. Matching identical labels instead would compare the very trajectories we expect to differ.

I checked the seam and center of mass separately. I estimated material velocities by a central difference with a phase step of 0.00001 at fixed labels, then summed position cross velocity and squared speed with mass weights. The largest distance residual was about 8.01 × 10^−15. The largest absolute discrepancies in Lz and K were below 1.5 × 10^−10 in model units. The CSV gives the predicted values and maximum residuals separately.

For a deliberate failure, leave the stations fixed and use a roll rate of 0.4 times the pattern rate in place of 0.5. At phase 2 radians the outermost radius at the widest station falls short by about 0.00917. The script also checks that a rolling edge mark swaps sides at one lap and comes back after two. These tests verify the specified geometry and mechanics calculations. They make no prediction about which motion an unforced piece of matter will choose.

[Back to the essay](README.md)
