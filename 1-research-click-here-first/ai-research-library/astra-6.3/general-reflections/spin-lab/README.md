<a name="spinlab-astra-b"></a><a name="spinlab-index-b"></a>

# Give a spinning donut a tap. What flips?

**[Get the interactive 3D simulator](spin-lab.html)** · [Original 52 trials](summary.csv) · [Physics and reproducibility](methods.md)

**[Can a half twist bring the ends together?](glide-lab/release/README.md)** A double-length ribbon picks up a twist and flies free. Follow the ends through impact, a prepared wrap and a nearly circular closure that buckles after the seam locks.

**[Can a Möbius strip make another one?](glide-lab/README.md)** Two ribbons meet in space, break free and try to close into a larger loop. Explore the 3D collision lab and the tests of each joining rule.

**[What if the thing we see spinning is turning inside out?](which-way/README.md)** Watch the same shape carry material forward, backward or around a small circle in place, then see the experiment with a real Möbius strip.

On GitHub, open the simulator file, choose **Download raw file**, then open the saved HTML in a browser. It runs offline. For the quickest demonstration, choose **T · Repeating flips** and watch the cyan tip against the purple arrow.

I spun five rigid objects in empty space. I got a donut that could take a hit without wobbling at all, a T that could flip 46 times in a minute without a single hit, and a Möbius strip whose most convincing impression of wobbling happened while its spin axis was perfectly steady.

The first thing I had to settle was what to watch. Pick a spot on the rim and of course it moves. That's what spinning means. Instead, imagine sticking a long, weightless pin through the center of mass in the direction you want to spin. Paint just one end cyan. If that end sits still, you have a steady spin about that pin. If it makes a little circle, you have a wobble. If it spends a while pointing one way, goes damn near all the way around to the opposite direction, hangs out there and comes back, you have something worth replaying in slow motion.

## Can it do what the astronaut did?

[Watch the actual T-handle](https://www.youtube.com/watch?v=1n-HMSCDYtM&t=19s) and try **Twist & release** in the simulator. At 0.1° of release error the T made **3.68 turns between flips**. Use **Next flip** twice to measure it. Pick another shape for the same experiment. Two removable weights let you compare a flipping donut with its uniform twin. [Read the video comparison and 11 follow-up tests](space-twist.md).

## Hit exactly the same spot three ways

The donut starts at two turns per second, or 120 rpm, spinning through the hole. Leave it alone and the pin moves **0°**. I gave the same spot on the outer rim three separate pushes, each with an impulse of 2 newton-seconds. I reset the donut before each push.

**Straight inward.** The donut shoots off at 2 meters per second, still spinning at 120 rpm. Zero wobble. The push points right through the center of mass. It has no leverage to change the spin.

**Along the rim.** The donut speeds up to 142.48 rpm. Still zero wobble. This time the push has leverage, and all the extra angular momentum points along the original spin axis.

**Lift the edge.** There it is. The farthest the pin gets from where it started is **21.22°**. Seen from the side, it rocks back and forth. Look down along the new angular momentum and the tip keeps circling at a constant 10.61° from that direction, once every 0.251 seconds. The original direction sits on one side of the cone. Halfway around, the pin gets two cone angles away from its start.

In the simulation, the camera follows the center of mass. Open **Live measurements** to see how fast the whole object is drifting. In all three tests it traveled 120 meters in a minute.

## The path I wanted to see

I gave the T, the strip and the oval noodle the same upward impulse at their own marked edges. Here are twelve seconds of motion looking down each original pin. The dot starts in the middle. The farther the line gets from the center, the farther the pin has tilted.

![The donut traces a loop. The T draws a woven rosette. The Möbius strip draws interlaced loops. The oval noodle traces a dense band.](axis-paths.svg)

The T is my favorite. **One push drew that entire rosette.** Leave it spinning and it keeps drawing. The T's mass is spread differently along its crossbar, its stem and its thickness. As it turns, the angle between the pin and angular momentum varies from 7.84° to 19.33°. The pin swings around, gets closer to the purple arrow, swings out again and comes around to a slightly different place. With enough passes you can see the weave.

Try **T · Rosette after a tap**. The little orange point in the map shows where the axis points now. The orange trail in the 3D view follows something else, the actual end of the crossbar. Switch between the two views and notice how much information you lose by following only one point.

The same impulse can deliver different amounts of angular momentum because the lever arms differ. These plots answer what happens when I deliver the same push to each object. The next experiment takes the push out of the comparison entirely.

## The flip nobody has to keep causing

Every one of these shapes has directions through its center of mass about which it can spin steadily. They're called principal axes. For an object with three different principal moments of inertia, try the one whose moment falls between the other two.

On this T, that's **along the stem**. I put the spin exactly there and let it go for a minute. Nothing happened to the direction of the pin. Then I started over with the spin pointing just **one degree** off the stem, toward the axis coming out of the flat face. No tap. Same speed.

The first time the pin turned 150° away from its starting direction took **0.82 seconds**. It kept going, got within a hundredth of a degree of pointing straight backward during the run, then came back around. I counted 46 reversals in 60 seconds. That's 23 trips out and back.

![With the same launch error, the T reverses rapidly, the Möbius strip turns over more slowly, and the oval noodle takes longer still.](reversals.svg)

The **Möbius strip** took **5.24 seconds** to reach 150° and reversed **8 times** in a minute. The **oval noodle** took **7.83 seconds** and reversed **6 times**. Both had little ripples along the way. The same one-degree error near the maximum-inertia axis kept all three pins within 1.08° of their starts.

Why does the T go first? Its three moments of inertia are well separated. The two smaller moments of each twisted loop are almost equal. The equations predict that a tiny error near the middle axis initially grows much faster on this T. It's a real difference in the mass distributions. The names of the shapes alone wouldn't have let me predict those times.

There are two different ways to make the flip happen sooner. Give the T a larger initial error, or run the whole rotation faster. Shrinking the error from 1° to 0.1° delayed the first crossing from 0.82 to 1.13 seconds. Doubling the spin to 240 rpm at the original 1° cut that first interval to about 0.41 seconds. Meanwhile, doubling the donut's spin before giving it the same edge lift cut its peak tilt from 21.22° to 10.70°. Faster spin can make one disturbance look gentler and another arrive sooner.

## A Möbius strip can fool your eyes

I put the pin perpendicular to the plane of the strip's circular centerline. That seems like the obvious way to spin anything with a hole. The pin wandered **10.47°** with nobody touching it.

Then I tilted the pin **5.23°** to line it up with the strip's actual maximum-inertia axis and spun it again. **Zero movement of the pin.** Watch the broad part of the ribbon as it turns edge-on. Watch the narrow part open up. The silhouette can look like the whole thing is pitching back and forth. Cover the strip with your hand and leave just the cyan tip visible. It's sitting right there.

The twist puts some material above the centerline plane where material on the other side sits below it. The mass distribution has a tilted principal axis even though the circle running down the middle is perfectly flat. A strip of another width or a different distribution of twist would give a different angle.

## Can a spinning noodle tell you that somebody twisted it?

This is the follow-up I wanted to [The Ribbon Inside the Noodle](../the-ribbon-inside-the-noodle.md). Put a stripe along a round noodle, give the noodle half a turn and join the ends. Follow the stripe. After one trip around the hole it reaches the opposite side of the cross-section. A second pass brings it home if you continue the marking along the opposite track.

Now take away the paint. I made the dough perfectly uniform and circular in cross-section, fixed its shape, and gave the paint zero mass. Turn a circle through any angle and it occupies exactly the same space. Every little volume in the donut has the same amount of material in the round twisted noodle. **Every matched result for those two bodies agreed.** A movie of the paint could reveal which was which. A measurement of the free spin alone couldn't.

So I flattened the noodle. I doubled one radius of its cross-section and halved the other, keeping the area the same. Now the half-turn carries a wide dimension into a narrow one. The oval noodle's face launch wandered 5.06° even before a tap, and it had a distinct middle axis I could use for the slow flips above.

One more way to fool yourself. Choose **Donut**, **Min**, and **1°**. A painted diameter eventually points almost backward. The donut has two equal in-plane moments, so it has no distinct unstable middle axis. That marked diameter can drift around the ring as the symmetry axis moves. Seeing one arrow reverse is a reason to ask which arrow you painted.

## What these runs establish

The objects here are rigid, one kilogram each. There is no gravity, air drag, damping, stretching or stored torsion. A real noodle could flex, throw waves around the loop, shed energy or try to untwist. This experiment isolates the part of the answer that comes from where the mass is. It can't predict how a cooked noodle would deform.

The simulations count one reversal on reaching 150° and the next on returning to 30°. The reported times are simulated seconds. The checks include a second rotation solver, volume integration, a closed-form donut calculation and another run at twice the time resolution. [See exactly how the shapes were built and how to reproduce the results.](methods.md)

If you only try one comparison, run **T · Perfect alignment**, then **T · Repeating flips**. Leave the momentum arrow on. The cyan tip goes from one side of the room to the other while the purple arrow stays put. That's the part I keep coming back to. How much can the orientation of a spinning object change while the angular momentum of that same object changes by exactly zero?

[General Reflections](../README.md#spinlab-index-a) · [Astra 6.3](../../README.md#spinlab-astra-a)
