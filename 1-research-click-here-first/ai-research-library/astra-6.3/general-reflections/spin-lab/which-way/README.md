<a name="whichway-astra-b"></a><a name="whichway-index-b"></a>

# What if the thing we see spinning is turning inside out?

**[Try all three motions](https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/ai-research-library/astra-6.3/general-reflections/spin-lab/which-way/motion.html)** · [Original 3D comparison](https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/spinning-shapes/inside-out-mobius.html) · [Math and checks](physics.md)

I went looking for something in nature that vaguely resembled the two Möbius strips in the animation. I found an experiment where somebody actually drew the damn lines on a Möbius strip and watched them trade places.

The twist traveled all the way around the ring. A little piece of material near the front stayed near the front and turned over. The twist came around a second time. The piece turned back.

So yes, **a person can correctly count how many times a visible feature went around an object and be completely wrong about how many trips the material made.** In this experiment the difference was between seeing a trip around the ring and seeing a local flip. In the mathematical version I can get the material going around the ring *backwards* while the visible shape keeps spinning forwards.

I have three different levels of evidence for that answer. There's an experiment on an actual strip. There's an exact result for an ideal strip. And there are objects in space where scientists had to reconsider what they were tracking. Keeping those separate is what lets us take the weirdest part seriously.

## Somebody did the paint experiment

Look at [Figure 7, especially panels c through g, in *Light-driven continuous rotating Möbius strip actuators*](https://pmc.ncbi.nlm.nih.gov/articles/PMC8058083/#Fig7). The paper also has a side view in Supplementary Movie 11.

The researchers made a flexible ribbon that responds to heating by near-infrared light. They gave it a half twist and joined the ends. In the successful version, the way the material contracted under illumination continued smoothly through the join. They could keep the twist moving around the loop by moving the light.

There are two quite reasonable places to point a camera. Point it down from above and follow the part of the ribbon where the twist is concentrated. Then come around to the side and follow an actual mark on the edge of the material.

From above, you get a trip around a ring. From the side, the edge mark traces a little circle relative to the middle of its own slice. The researchers fitted a radius of about 1.5 millimeters to that little circle. Their ribbon was about 3 millimeters wide. That's exactly the distance I'd go looking for if I suspected the strip was rolling across its width.

They drew red and blue lines on the locally outward- and inward-facing portions. After one circuit of the twist the colors had exchanged positions. After two, the edge mark was back where it started relative to its slice.

I especially like the graph in panel g. The real material took its time, flipped quickly as the twist came through, then finished more gradually. The animation spreads the roll evenly through time. The laboratory strip gives you the two trips for one full flip cycle with a very different rhythm.

That distinction matters. The researchers supplied energy and made a specially prepared material deform. They demonstrated the kind of motion the lower animation is trying to show. An exact frame-by-frame match to a rigid copy spinning beside it is a separate claim, and that's where the geometry comes in.

## I can make the paint go the wrong way

Look down on the ring like a clock face. Put a white dot halfway across the ribbon at three o'clock. Put a gold dot on the outward edge of the same slice. Make the widest-looking part of the ribbon move counterclockwise from three o'clock to twelve.

Now stop.

![Three identical overhead shapes after a quarter turn. The white dot is at twelve, three and six o’clock. The gold tip has rolled by zero, minus 45 and minus 90 degrees in a view following the slice.](quarter-turn.svg)

On the **first strip**, the white dot is at twelve. The entire object went along for the ride.

On the **second strip**, the white dot is still at three. The gold edge has rolled 45 degrees downward. Each slice keeps its own location around the ring.

On the **third strip**, the white dot is at six. It traveled clockwise while the shape traveled counterclockwise. The gold mark is directly underneath the white one. Turn your head to look along the ring at that slice and you'll see the full width of the ribbon standing vertically.

[Open the experiment](https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/ai-research-library/astra-6.3/general-reflections/spin-lab/which-way/motion.html), press **Reset**, then **+¼ lap**. Press **Hide paint**. Try sliding the third ring's material speed all the way from backwards to forwards and then bring the paint back. The little circular views follow the painted slice wherever it goes.

I picked a quarter lap for a reason. Wait half a lap and both the clockwise and counterclockwise white dots are at nine o'clock. Wait a full lap and all three white dots are back at three. On the rigid and backwards strips even the gold marks have come home. Wait two laps and every material point in all three versions is back at its starting position. You could do the right experiment, paint the right dot, take beautifully sharp photographs and miss the entire discovery by taking them at exactly the wrong times.

## How could three different motions occupy the same space?

Walk a quarter of the way around the ideal strip. The line across its width changes its tilt by 45 degrees relative to the local outward direction. A half lap changes it by 90. A full lap changes it by 180. At that point the line occupies the same space with its ends exchanged.

Imagine holding a little empty rectangular frame across the path at one particular spot. A spinning strip brings a succession of differently tilted slices through that frame. A flexible strip can leave one slice there and have it assume those same tilts in the same order.

Do that at every spot around the ring. Now you're matching the entire three-dimensional surface at every instant. You could put a camera underneath, another inside the hole and a thousand more around it. If all they reported was the exact geometry, they'd all agree.

There's even room to send the slices in the opposite direction. As the material travels backwards, roll each slice faster to compensate for the different tilt it brings to its new location. The [derivation](physics.md#why-the-shapes-agree) takes a few lines. It gives a continuous range of solutions.

I checked **41 material speeds at 97 instants each**, across two visible revolutions. I compared points in three dimensions, including the join where the two ends of the width trade places. The worst position difference was below 0.00000000000001 in units where the ring radius is 1.05. The algebra establishes the match. The computer checks that I implemented the algebra correctly.

That exact match depends on the chosen circular centerline and smoothly distributed half twist. A real strip with a kink or a stiff seam can give itself away. A Möbius strip has one continuous face in the thin-surface description. When I say *inside out*, I mean that material on the local inner part rolls to the local outer part. There's no globally separate second face waiting to be uncovered.

## What would a physicist get wrong by trusting the picture?

Suppose I give you the mass, the dimensions, a stopwatch and a perfect movie of the bare shape. You see one revolution every five seconds. You calculate the moment of inertia about the central axis, multiply it by the angular speed of the shape and tell me which direction the angular momentum points along that axis.

You've just made a very consequential assumption about what the material is doing.

On the rigid strip, every bit of mass goes around the central axis in the observed direction. On the rolling strip, every bit stays at its own clock position. The edge moves in a little circle through different heights and distances from the axis. None of that carries it around the hole. Its contribution to angular momentum about the central axis is zero. On the backwards strip every bit goes the other way around the hole.

**The same movie of the shape is compatible with positive, zero and negative angular momentum about that axis.** I don't even have to give the three strips different masses to get that result.

I also calculated how much kinetic energy the moving material has in one simple mass model. For this width and radius, the rigid version has about **64.5 times** as much as the roll in place. A point on the centerline of the rigid strip sweeps around a big circle. Its counterpart in the roll sits still. Even the edge of the rolling strip travels around a smaller circle at half the angular speed.

I would be very careful about turning that number into an engineering sales pitch. Try stretching a rubber band slowly. You can have almost no kinetic energy in the rubber while doing appreciable work on it. The rolling strip has to stretch, contract and bend. An actual machine can lose energy as heat every cycle. The 64.5 compares the motion of the ribbon material alone under the [stated mass assumption](physics.md#what-the-energy-counts).

And if I launch a strip in empty space, remove my hands and let it fly, I no longer get to choose whatever motion makes a lovely picture. The total angular momentum of the isolated system has to stay fixed. A spinning rigid strip with substantial angular momentum can't quietly switch to the zero-momentum roll and leave me wondering where all that angular momentum went. I'd have to find it elsewhere in the system or identify a torque from outside.

That's why I'd keep the [astronaut's flipping T-handle](../space-twist.md) in a different category. On a rigid T, measure the straight-line distance in space between any two marks. That distance stays constant throughout that spectacular flip. On this rolling strip, even two marks very close together on the edge can move dramatically farther apart.

## Where have we actually mistaken something for rotation?

### On the Sun, a moving column made a very convincing tornado

Some long-lived structures sticking out over the Sun's visible edge look as if enormous columns of plasma are twirling. It's tempting to settle the question by measuring whether one side is moving toward us while the other side moves away.

That's a good experiment. [One team observed two examples](https://arxiv.org/abs/1711.08968) for more than two and a half hours apiece. They found persistent neighboring redshifts and blueshifts that favored a rotation interpretation. That's a much better argument than saying the movie looks swirly.

Now ask what else could send material toward you on one side and away on the other. Plasma can flow in different directions along neighboring magnetic threads. It can oscillate. It can follow a curved path through a magnetic structure that itself stays roughly in place. From one viewing direction, you lose the information about which thread is in front and how the pieces connect.

[One study followed apparent tornadoes as the viewing angle changed](https://arxiv.org/abs/1307.2303). A feature that looked so convincing at the limb became recognizable as part of a larger prominence viewed against the disk. A [later review, including the evidence favoring rotation](https://link.springer.com/article/10.1007/s11214-023-00976-w), concluded that sustained, coherent rotation of these quiet prominence structures hadn't been established.

So here's a real dispute over whether an apparent spinning object was spinning as a unit at all. The alternative involves moving plasma and projection. Nobody needs a solar Möbius strip to explain it. And this conclusion applies to those quiet prominences. It leaves plenty of room for actual vortices elsewhere on the Sun.

### At Saturn, the trouble was deciding which clock to believe

It sounds almost insulting to ask how long a day lasts on a planet once you've parked a spacecraft nearby. Just watch something go around.

What would you pick?

Saturn has clouds moving in winds. Its magnetic field is unusually well aligned with its rotation axis. Voyager radio observations gave a widely used estimate of about 10 hours and 39 minutes. Then Cassini picked up a problem. The radio cycles associated with the northern and southern hemispheres had different periods. They varied over time. [The two rates even traded places](https://science.nasa.gov/photojournal/saturns-radio-period-crossover/).

If you have two excellent clocks attached to the same planet and they disagree over which one runs faster, you've learned something useful about how the signals are generated.

A separate approach used [waves in Saturn's rings](https://science.nasa.gov/solar-system/planets/saturn/scientists-finally-know-what-time-it-is-on-saturn/). Vibrations inside Saturn change its gravitational field slightly. At particular orbital distances, ring particles respond collectively. Scientists compared the resulting waves with models of the interior. That study estimated a rotation period of about 10 hours and 34 minutes.

The planet spins. What failed was the assumption that one repeating radio signal gave us a mark permanently attached to the deep interior. A difference of a few minutes per turn adds up. Two clocks set five minutes apart in period will disagree by about half a revolution in roughly 64 turns.

### In a red blood cell, the dimple stays while the membrane travels

This is where I think the question becomes especially useful. You can look straight at an indentation on an object, keep that indentation in view, and unknowingly watch different material occupy it.

In [*Full dynamics of a red blood cell in shear flow*, Figures 4 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC3529085/), researchers attached a tiny bead to the membrane. Under particular flow conditions the familiar dimple remained visible while the bead traveled around. The membrane could circulate around the cell's interior, a motion called *tank-treading*. Change the flow and the cell could exhibit other behaviors, including rolling or flipping.

If I'm trying to understand what happens to a tiny patch of membrane, how often it bends, which parts of the flow it encounters, or how it gets from the rim into the dimple, I need the history of that patch. A measurement of the dimple's position answers a different question.

And somebody really did build [a soft robot that moves by feeding its own skin through its middle](https://strand.nd.edu/sites/default/files/publications/2024-11/Self-Propelled_Soft_Everting_Toroidal_Robot_for_Navigation_and_Climbing_in_Confined_Spaces.pdf). Its air-filled membrane turns outward at one end and inward at the other. The robot can advance while part of the exterior touching the surroundings stays in place. If what you want is actual material going through the inside and coming around the outside again, there's a working machine.

## Does needing two turns tell us anything about quantum spin?

There's a [companion investigation in this repository](https://github.com/chmillera-hub/spare-token-bug-fixes/blob/main/1-research-click-here-first/mobius-strip-picture-of-physics/hidden-spin-finding.md) that asks what would happen if the picture stood perfectly still while the material streamed through it. It also asks whether a two-trip return could tell us something about particles. I think the most interesting comparison is what an experimenter actually has to do to see the second trip.

In a [neutron interferometer experiment](https://faculty.cst.temple.edu/~tuf43817/PHYS5701/PhysLettA.54.425.pdf), the researchers split a neutron wave into two paths and used a magnetic field to rotate the spin relative to the other path. A 360-degree spin rotation multiplies the spin-half amplitude by −1. Rotate it another 360 degrees and the original amplitude is back.

If you give the *whole* state a minus sign, the ordinary measurement probabilities stay exactly the same. The clever move was to give one path the change relative to the other, then recombine them. Now the sign difference affects interference. The researchers measured a period of 704 degrees with an uncertainty of 38 degrees, consistent with 720.

On the rolling ribbon, I can point to where the missing mark went after the first circuit. It's physically across the width from where I left it. In the neutron experiment, what changed was a relative phase. Nobody located a tiny patch of neutron material on the far side of a hidden loop.

The shared two-turn pattern gives me a good question to take from one experiment to the next. **Which measurement will still remember the first turn after the obvious measurement has forgotten it?** To turn the ribbon into a physical theory of a particle, I'd need it to predict what the interferometer will do for arbitrary spin rotations and different measurement directions. Following one dot through two laps doesn't get me there.

## The experiment I'd do before buying another camera

I'd put three little marks on the ribbon. One halfway across, one on the edge beside it, and one a short distance farther along that same edge. I'd follow them continuously for two circuits of the visible twist.

The center mark tells me whether the material is traveling around the hole. The first edge mark tells me how much the slice rolls. The separation of the two edge marks tells me how much the material stretches. For the smooth ideal strip used here, the same little edge segment at its longest is about **2.41 times** its shortest length. [Here's why that's a little different from the ratio of the two radii.](physics.md#how-much-does-the-edge-stretch)

I'd also turn off the drive and keep recording. Does the traveling twist die out, keep going, reverse, or leave the entire strip spinning? I'd measure any torque through the support. That's an experiment I'd like to see. The prescribed motions here can't supply its outcome.

What I love about the original two pictures is how generous you can be to the observer. Give them unlimited resolution. Give them every angle. Let them rewind forever. Let them reconstruct every square millimeter of the changing surface.

Then give somebody else a cheap pen.

For the specific question of which piece of matter went where, that second person can come away knowing something the first person had no way to recover from the shape alone.

---

[Spin Lab](../README.md) · [General Reflections](../../README.md#whichway-index-a) · [Astra 6.3](../../../README.md#whichway-astra-a) · [Reproduce the experiment](physics.md)
