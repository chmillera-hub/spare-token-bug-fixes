# One twist, then the T keeps turning over

[Run Spin Lab offline](spin-lab.html) · [See the original YouTube demonstration](https://www.youtube.com/watch?v=1n-HMSCDYtM&t=19s) · [See the 11 test results](comparison.csv)

I wanted to know whether I could get the rhythm of that T-handle in space just by changing how I let it go. I kept the shape, the speed and the physics from the first experiment. I reduced the release error from 1° to 0.1°. That took the T from **2.48 turns between flips to 3.68**.

## Watch the stem

In the second release in [Dancing T-handle in zero-g, HD](https://www.youtube.com/watch?v=1n-HMSCDYtM&t=19s), the narrow stem points roughly right in the preview around 0:24, left around 0:26 and right again around 0:29. Follow the stem as the whole handle moves away from the panel. The end facing forward keeps changing.

The player stalled during this check. I could inspect the time-stamped YouTube previews and a reproduced still in [the paper analyzing this exact video](https://materias.df.uba.ar/mca2023c1/files/2023/06/Peterson-Schwalm-Eulers-rigid-rotators-Jacobi-elliptic-functions-and-the-Dzhanibekov-or-tennis-racket-effect-2021.pdf). The estimate of roughly three or four rotations between reversals comes from the paper's introduction. Section IV explains why the hardware's unknown mass distribution and release conditions limit a quantitative fit. [Journal record](https://doi.org/10.1119/10.0003372).

The new setting demonstrates one way to reproduce that rhythm. I chose the release error after checking the published range. A match to that range can't tell us the actual release angle, rpm or moments of inertia of the hardware.

## What to try

Open **Twist & release** and choose **T-bar**. The simulation starts just after release. The T drifts along the original stem axis at an illustrative 0.25 m/s. The camera travels with its center of mass. The purple arrow marks angular momentum. The cyan tip points from the stem toward the crossbar. Leave both visible.

Press **Next flip**. The simulation advances under its own equations until the cyan axis passes 90° to angular momentum, then pauses. Press **Play** to see the stem come around. Press **Next flip** again. The display reports the interval between two successive sideways positions and how many turns the crossbar made in between. The first interval from the initial pose to a sideways position is shorter, since this model starts near the middle of a steady-looking stretch.

For a control, set **Initial misalignment** to 0°. An exactly aligned middle-axis spin can stay there indefinitely in these ideal equations. Put the tiny error back. Watch how long it takes to become visible. Under **Free setup**, try the same error about Max. The T stays close to its starting axis.

## Now trade the T for another shape

The same 120 rpm, 0.1° release produced very different intervals. Times here run from the midpoint of one flip to the midpoint of the next. The turn count follows a fixed transverse direction around angular momentum. On the T that direction runs along the crossbar.

**T-bar** took 1.91 seconds, or 3.68 turns. **Möbius strip** took 13.27 seconds, or 26.07 turns. **Oval noodle** took 22.39 seconds, or 44.30 turns. The slow turns are easy to miss in a short clip. Use the same Next flip button to find them.

The circular donut and round twisted noodle presented an interesting problem. A rotation about any diameter of one uniform ring has the same moment of inertia as a rotation about any other diameter. There is no distinct middle moment. So I tried something you can undo with one switch.

**Move 160 grams of the ring's mass into two opposite weights.** The loop now weighs 840 grams. Each attached sphere weighs 80 grams. The center of mass stays put. The total is still one kilogram. The two spheres sit on the x diameter. Spin nearly around the y diameter, perpendicular to the line joining the weights. That axis now has the middle moment of inertia.

Both weighted rings flipped after **4.30 turns between midpoints**, about 2.25 seconds. Each reached 27 reversals in a minute. Turn **Two opposite rim weights** off and repeat. Neither uniform control reached 150° in that minute. A painted diameter can still drift over longer periods. The diagnostic here is the distinct middle moment and the resulting instability.

The surprising thing about the painted half-twist is that it makes no difference in either paired test. The donut and the round noodle behave alike with the weights off. They also behave alike with the weights on. The effect follows the mass.

## How I checked it

The [batch runner](compare.cjs) uses the same free-rotation equations as the original 52 trials. There is no programmed flip, repeated torque, hand contact or simulation of screw threads. An optional tap breaks the uninterrupted measurement. Restart to measure another free flight.

For each weighted loop, two uniform solid spheres of radius 0.18 m are rigidly attached at x = ±1.40 m. Their surfaces touch the original outer rim at radius 1.22 m. In kg·m² the resulting moments are 0.4474836, 0.7610836 and 1.1861656. I used the parallel-axis theorem, with the sphere term 2mr²/5 on every axis and the extra md² on the two perpendicular axes.

For each flip midpoint I interpolated the zero crossing of the marked pole's dot product with the angular momentum direction. I projected the minimum-inertia axis onto the plane perpendicular to angular momentum and accumulated its signed azimuth over time. Turns are the change in that angle divided by 2π. The separate reversal counter retains the original alternating 150° and 30° thresholds measured from the launch pin. You can therefore pause mid-flip before the counter advances. Simulation time is independent of playback speed.

A second calculation uses conservation of energy and angular momentum to reduce the motion to one integral for elapsed time and another for azimuth. For ordered moments A < B < C, the launch rates in principal coordinates are (0, b, c). Set the middle angular velocity component to b cos θ. Then

```text
P = B(C−B) / [A(C−A)]
Q = B(B−A) / [C(C−A)]
ω₁² = P b² sin² θ
ω₃² = c² + Q b² sin² θ
dt/dθ = B / [(C−A) sqrt(P) ω₃]
dφ/dt = (2K − A ω₁²) / [L (1 − A² ω₁²/L²)]
```

Here K is rotational energy and L is angular momentum magnitude. The middle pole is perpendicular to angular momentum when its angular velocity component vanishes. Integrating from 0 to π/2 and doubling gives the interval from one midpoint to the next. The [independent calculation](check-cadence.py) checks the first midpoint, mean interval and mean turns for the seven distinct-axis runs with nonzero release error. It agreed within 0.00001 seconds and 0.00001 turns. Doubling the numerical rate from 960 to 1,920 steps per second preserved the reversal totals in all 11 runs.

To reproduce, save the simulator, runner and independent check together. Use Node.js and Python with SciPy. The runner writes or replaces comparison.csv in the same directory.

```sh
node compare.cjs
python3 check-cadence.py
```

[Original 52 experiments](README.md) · [Geometry and solver details](methods.md)
