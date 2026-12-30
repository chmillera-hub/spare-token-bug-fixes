# How to reproduce Spin Lab

[Read the experiment](README.md) · [Simulator source](spin-lab.html) · [Trial results](summary.csv) · [Mass properties](properties.csv) · [Solver checkpoints](checks.csv)

The following describes the original five uniform bodies and 52 trials. The [space station comparison](space-twist.md) adds 11 trials, including the optional weighted loops, and explains the separate 90° timing measurement.

## Run it

For an interactive session download [spin-lab.html](spin-lab.html) and open it in a modern browser. Everything runs locally. The controls labeled Face, Min, Middle and Max select a body direction through the center of mass. The camera follows that center without rotating with the object. Dragging the camera changes only the view.

To reproduce the study, put that HTML file, [run.cjs](run.cjs), [verify.py](verify.py) and [plots.py](plots.py) together in a folder. Use a current Node.js installation and Python 3 with NumPy and SciPy for the independent checks. Run these commands in the folder. They regenerate the CSVs and figures, overwriting files with those names.

```sh
node run.cjs
python3 verify.py
python3 plots.py
```

The runner reads the physics script from the local HTML file. Use a trusted copy of that file. The plotting script uses only the Python standard library. The 120 Hz series for the first 12 seconds of the 13 plotted or comparison cases is regenerated locally as `traces.csv`. Its pole vectors use the inertial frame aligned with the principal axes at launch. The plotting code transforms them into the geometry frame for the face-launch maps.

For the convergence test, run `node run.cjs 1920` in a second copy of the folder and compare its summary against the default 960-step-per-second results. No random initial conditions.

## Five uniform solids

Lengths are in meters. Each body has mass 1 kg. Uniform density is chosen separately for each shape. Colors, stripes, arrows and paths have no mass.

**T-bar.** The crossbar is a box 3 × 0.46 × 0.38 centered at the origin. The stem is a box 0.46 × 1.30 × 0.38 centered at (0, −0.88, 0). They share a face patch without overlapping volume. I combined their centroidal inertia tensors with the parallel-axis theorem. The minimum, middle and maximum directions are x along the bar, y along the stem and z through the face.

**Loops.** The centerline is a circle of radius 1 in the xy plane. Each section lies in a radial-vertical plane. Start with coordinates (u,v) in the section. At angle t around the loop set h = t/2 for the twisted bodies and h = 0 for the donut. The following coordinates define the solid before recentering.

```text
rho = 1 + u cos(h) − v sin(h)
x = rho cos(t)
y = rho sin(t)
z = u sin(h) + v cos(h)
dV = rho du dv dt
```

The donut and round noodle have circular sections of radius 0.22. The oval noodle has elliptical semiaxes 0.44 and 0.11. The thickened Möbius ribbon has a rectangular section with half-width 0.54 and half-thickness 0.032. Its mid-surface is a Möbius strip. The solid has a finite thickness and an ordinary exterior surface. The round noodle's two painted tracks join across the seam. Changing the paint leaves its tensor unchanged.

For the half-turn loops let A and B be the area means of u² and v². For an ellipse they equal the squared semiaxes divided by 4. For a rectangle they equal the squared half-dimensions divided by 3. Let p = A+B and d = (A−B)/2. With the one-meter radius and one-kilogram mass fixed, integrating the volume element above gives the following numerical values in SI units.

```text
center = (d/2, 0, 0)
Ixx = 1/2 + 5p/4
Iyy = Ixx − d²/4
Izz = 1 + 3p/2 − d²/4
Iyz = Izy = −d
Ixy = Ixz = 0
```

For example, the section average of rho² is 1 + p/2 + d cos(t). Multiplying by cos(t) and averaging around the circle gives the center's x component d/2. The yz product involves two powers of rho, one from y and one from the volume element. Its average is d, which enters the inertia tensor with a minus sign. This is why the principal axes rotate. The circular case has d = 0 and also describes the untwisted donut.

The code diagonalizes the yz block. The maximum axis is (0, −sin β, cos β) where β = atan2(2d, Izz−Iyy)/2. For the twisted noncircular sections the middle axis is x. Face always selects the original z direction through the center of mass. The term face describes the loop's reference plane even where the strip itself turns edge-on.

## What varied

Each run lasts 60 simulated seconds. The default launch speed is 120 rpm. All five bodies get eight trials each. These are the perpendicular launch (`square`), the same launch with one of three impulses (`center`, `tangent`, `lift`), a 240 rpm lift (`fast_lift`), an exact maximum-axis launch (`largest`), and 1° errors near minimum and maximum (`near_smallest`, `near_largest`). The three bodies with distinct moments each get four further launches near the middle axis. Those use 0°, 1° and 0.1° at 120 rpm, then 1° at 240 rpm. Total 5 × 8 + 3 × 4 = 52.

The initial angular velocity has magnitude 2π rpm / 60. Tilt the velocity from the nominated axis toward the maximum principal axis for minimum and middle launches, toward the minimum for maximum launches, or toward geometric x for a Face launch. The measured pin stays attached to the nominated axis. Corrections to the launch direction affect angular velocity only.

For the single-tap trials, apply a 2 N·s impulse at time zero after setting the initial spin. The point on the T is (1.5, 0, 0) in the original geometry frame. Each loop uses (1+a, 0, 0), where a is its radial half-width at t = 0. Subtract the center of mass to get the lever arm r. Lift points along geometric +z. Inward points along −r. Tangential points along the unit vector parallel to z cross r. The direction rotates with the body for interactive taps.

```text
change in center velocity = J / mass
change in angular momentum about center = r × J
change in angular velocity in principal coordinates = I⁻¹ (r × J)
```

J is the impulse vector. Position and orientation are continuous across a tap. The idealization ignores contact time. The simulator tracks translation separately, so a push through the center is visible in the drift readout even when the camera follows it.

## How motion and reversals are measured

The state contains a unit quaternion q mapping principal coordinates to inertial coordinates and the angular velocity w in principal coordinates. Between impulses the equations are

```text
dw/dt = I⁻¹ ((I w) × w)
dq/dt = (1/2) q ⊗ (0, w)
```

Here ⊗ denotes quaternion multiplication. The solver uses fourth-order Runge–Kutta and normalizes q after each step. The browser shortens the step for fast rotation. The batch runner uses a fixed step. The free-flight reference values are angular momentum L = R(q) I w and rotational energy K = w · I w / 2. They are reset immediately after each external impulse.

For a selected unit direction n in the body, the marked pole is R(q)n. Departure is its angle to the original n. Cone angle is its angle to the fixed post-impulse L. The maximum departure and minimum and maximum cone angles use all simulation steps. Reversals alternate between reaching 150° and returning to 30°. The first time column records the first sampled 150° crossing. Blank means none within the minute. This convention measures a substantial reorientation, without requiring a numerically exact 180° or counting every small wiggle near 90°.

The path map uses azimuth about the launch direction and radial distance proportional to departure in degrees. The donut's exact spatial cone is circular. This map centered on its initial pole can distort that circle slightly. At exactly 180° azimuth is undefined, so read the time plot for near-antipodal passages. An ornate trace alone does not establish chaos.

## Cross-checks

**Geometry.** An independent volume quadrature in verify.py samples each box or swept section and builds the inertia tensor from its weighted covariance. Across all five bodies, the absolute discrepancies from the rounded published center coordinates and principal moments were below 3 × 10⁻¹² in their respective SI units.

**Dynamics.** A second solver integrates a rotation matrix with angular momentum held fixed, using adaptive DOP853. It shares the starting angular velocities and tabulated moments, independently of the quaternion stepping rule. The comparison covers the perpendicular and lifted launches on all five bodies and the three near-middle 1° tests, at 0, 0.25, 1, 5 and 12 seconds. The largest orientation difference was about 0.0000011°. This checks those samples, not every instant of all 52 minutes.

**Conservation.** Over all default runs, the largest relative error in rotational energy was below 4.8 × 10⁻⁹. The largest magnitude of the change in the angular momentum vector divided by its initial magnitude was below 7.8 × 10⁻⁸.

**Time step.** Doubling the rate to 1,920 steps per second preserved every reversal count. The largest change in first crossing time was 0.000521 s or less and the largest change in peak departure was under 0.001°.

**Closed-form check.** For the donut the axial moment is 1.0363 kg·m² and the transverse moment is 0.53025 kg·m². The rim lift adds 2 × 1.22 = 2.44 N·m·s perpendicular to the original angular momentum. The predicted cone half-angle is atan(2.44 / (1.0363 × 4π)) = 10.612326°. The maximum excursion is twice that value. The precession period is 2π × 0.53025 / |L| = 0.25146 s. The measured peak agrees within 0.000001°.

For three distinct moments I1 < I2 < I3, linearizing the angular velocity equations about rotation at speed Ω on the middle axis gives early exponential growth rate Ω sqrt((I2−I1)(I3−I2)/(I1 I3)). At 120 rpm this is about 7.67 per second for the T, 0.77 for the strip and 0.39 for the oval. This local rate helps explain the ordering. The large swings and reported times come from the full nonlinear integration.

## Mechanics references

[Free symmetric rotor](https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Variational_Principles_in_Classical_Mechanics_%28Cline%29/13%3A_Rigid-body_Rotation/13.20%3A_Torque-free_rotation_of_an_inertially-symmetric_rigid_rotor) covers the cone and its precession rate. [Stability of free asymmetric rotation](https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Variational_Principles_in_Classical_Mechanics_%28Cline%29/13%3A_Rigid-body_Rotation/13.22%3A_Stability_of_torque-free_rotation_of_an_asymmetric_body) develops the principal-axis stability argument. [Angular impulse about a reference point](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Introductory_Dynamics%3A_2D_Kinematics_and_Kinetics_of_Point_Masses_and_Rigid_Bodies_%28Steeneken%29/03%3A_Rigid_Body_Dynamics/12%3A_Angular_Impulse_and_Angular_Momentum/12.02%3A_Choosing_a_convenient_reference_point) explains the choice of center of mass. The dimensions, runs, measurements and plots in this folder are from this experiment.

[Back to the findings](README.md)
