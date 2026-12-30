# What does a Mobius strip sound like when the strip spins in water and what happens with a whole grid of them?

> **About this page:** One AI model (Claude) wrote this page and the programs on 26 December 2026. The author of this repository proposed both experiments and asked whether many spinning Mobius strips could add up to a magnetic field. The numbers come from everyday rules for water and air and magnets worked out in a computer. No real strip was spun in real water for this page and nobody has shown that real magnets are built from Mobius strips. No other person has reviewed the page yet.

The lab runs in a web browser at this address and a visitor can spin 1 to 25 strips and look at the ripples or the swirl or the magnetic field and turn on the hum as sound: https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/mobius-strip-picture-of-physics/hum-lab.html

## The short answer:

- One spinning Mobius strip sends out one push and one pull per turn. The strip hums a note equal to the spin speed so 100 turns per second gives a 100 hertz hum.
- A grid of strips spinning in step does add up. 16 strips made a far away ripple about 16 times as strong as one strip.
- The ripples are not what makes the lasting field. A ripple pushes and then pulls so the average over a full turn is zero for any number of strips.
- A second thing adds up at the same time. Each strip drags the fluid around in a steady swirl and the swirls of a whole grid join. A map of how the water spins matched a map of a real magnetic field with a score of 0.95 out of 1.

So the idea of many spinning strips adding up to a magnetic field works in this test as long as the steady swirl does the adding and not the waves.

A control test on the page named [ripple-control-finding.md](ripple-control-finding.md) spun plain loops and wavy loops and smooth balls and lumpy balls the same way. The control found that neither the hum nor the match with a magnetic field is special to Mobius strips because wavy loops hum too and smooth balls match a magnetic field even better.

## Why a spinning Mobius strip hums:

A Mobius strip is lopsided. The strip lies flat on one side of the loop and stands on edge on the opposite side because the half twist turns the strip slowly on the way around. The standing part sweeps past a listener once per turn and shoves the water and then the flat part slides by and the water falls back.

A plain ring is the same all the way around. A plain ring slides through perfectly smooth water without shoving any water aside so the ring made no ripple at all in the test.

The number of half twists sets the number of pulses per turn:

- 0 half twists made 0 pulses.
- 1 half twist made 1 pulse per turn.
- 2 half twists made 2 pulses per turn.
- 3 half twists made 3 pulses per turn.
- The count kept matching all the way to 6 half twists which is as far as the test went.

A listener who knows the spin speed could count the half twists by ear without ever seeing the strip. The first pulse count carried 86 percent of the ripple for the Mobius strip and most of the rest was a quieter note one octave higher.

The Mobius strip is also the loudest twisted band far away. At 50 turns per second the strip with 1 half twist came out at 29 decibels and 2 half twists came out at 24 and 3 half twists came out at 11 and 4 half twists came out at minus 4. The Mobius strip is the odd one because the pushes on opposite sides do not balance so the whole strip shoves the air sideways. Bands with more half twists push on opposite sides evenly and most of the push cancels.

## What different speeds do:

These numbers are for a strip with a loop about 10 centimeters across in air heard from 1 meter away and perfectly smooth air.

- 5 turns per second gives a 5 hertz flutter at minus 31 decibels which no person could hear.
- 20 turns per second gives a 20 hertz note at 5 decibels which sits at the bottom edge of human hearing and is far too quiet to hear.
- 100 turns per second gives a 100 hertz hum at 47 decibels which is about as loud as a quiet room.
- 200 turns per second gives a 200 hertz hum at 65 decibels which is about as loud as talking.

Doubling the spin speed raises the note by one octave and makes the pressure 8 times stronger. In water the pressure is about 190 times stronger than in air at the same spin speed because water is about 830 times heavier than air and carries sound about 4 times faster.

These loudness numbers are probably too low. The sticky fluid test found a sideways shove 11 to 17 times stronger than the smooth test because friction grabs the lopsided strip too. The note stayed the same in both tests and only the loudness changed.

## Three motions that look alike and do not sound alike:

An earlier page named [hidden-spin-finding.md](hidden-spin-finding.md) showed that a spinning strip and a strip rolling inside out in place look exactly the same. The water gives a new way to tell the two apart.

- Smooth water cannot tell the two apart. The push on the water matched within 0.03 percent.
- Sticky water can tell the two apart. The spinning strip dragged the water beside the strip at 30 percent of the edge speed. The strip rolling in place dragged the water at 0.3 percent which is almost nothing.
- A strip that slides along its own track keeps a frozen shape. That strip was nearly silent with a ripple about 30 times weaker than the spinning strip and dragged the water at 22 percent of the edge speed.

## A grid of strips and the ripples:

All strips lie in one plane and spin at 50 turns per second in air.

- 4 strips in step made a ripple 4 times as strong as one strip.
- 16 strips in step made a ripple 15.8 times as strong.
- 256 strips in step made a ripple 214 times as strong. The number falls short of 256 because the grid is so wide that ripples from the far side arrive a little late.
- 16 strips started at random angles made a ripple about 4 times as strong because the pushes of some strips cancel the pulls of others.
- 256 strips started at random angles made a ripple about 16 times as strong.
- 16 strips with slightly uneven speeds drifted in and out of step and the hum swelled and faded between almost silent and 16 times as strong.

The choir picture in the main document fits this part of the test. Strips humming in step add up fully and strips humming out of step mostly cancel.

## A grid of strips and the lasting field:

A fridge magnet holds steady. The pull does not flip back and forth so a ripple cannot be the source because a ripple spends half of the time pushing and half of the time pulling.

The swirl does hold steady. A simulation of 16 strips in a thick syrup measured how much the syrup spins at every spot. A separate calculation gave each strip an even coat of electric charge and used the standard rule for the magnetic field around moving charge. The two maps were then compared spot by spot where 1 means a perfect match and 0 means no match.

- One strip alone scored 0.96.
- 16 strips spinning the same way scored 0.95.
- 16 strips spinning the same way and started at random angles scored 0.94.
- 16 strips in a checkerboard with every other strip spinning backward scored 0.96.

![Four square maps. The top pair shows 16 red spots for the spin of the water beside 16 matching red spots for the magnetic field. The bottom pair shows red and blue spots in a checkerboard for both.](hum-grid.png)

The match is not luck. The slow flow of a thick fluid and the magnetic field of a steady current follow the same equation with different names. The spinning edge of the strip plays the part of the electric current and the spin of the water plays the part of the magnetic field. The match is less than perfect because a flow at normal speed also carries some of the swirl along with the moving water and a magnetic field does not do that.

The starting angle of the strips made almost no difference to the swirl even though the starting angle decides whether the ripples add or cancel. What matters for the swirl is the direction of the spin.

- When all 16 strips spun the same way the small swirls between neighbors canceled and one big swirl ran around the outside of the grid at 36 percent of the edge speed.
- When every other strip spun backward the swirl around the outside was zero.

Iron follows the same pattern. Physicists trace the magnetism of iron mostly to the spin of electrons. Plain iron has patches of electrons pointing in mixed directions so the fields cancel and magnetized iron has most of the patches pointing the same way so the fields add.

One flat layer has a surprise. Far away the field grew in step with the number of strips so 256 strips made a field 256 times as strong. Right above the middle of the flat grid the field got weaker as the grid grew and settled near 70 percent of one strip alone because the field of each neighbor points down where the field returns. Stacking layers fixed the problem. 16 layers of a 4 by 4 grid made the field above the middle 1.8 times as strong as one layer. A strong magnet needs strips stacked in depth and not only spread out flat.

## Why the magnetic push goes sideways:

The question that started this page was why a magnetic force points sideways to the magnetic field. Spinning strips give a way to picture the answer.

The arrow of a magnetic field marks the line that something spins around. A toy top has the same kind of arrow because the arrow points along the stick of the top while everything that moves goes around the stick. Nothing in the top moves along the arrow. A push from a spin can therefore land sideways to the arrow.

The test placed a spinning strip in a steady wind blowing at 0.4 times the edge speed.

- With no spin the wind pushed the strip straight back and the sideways push was zero.
- With spin the strip was also pushed sideways. The sideways push was about 40 percent as strong as the push straight back.
- Spinning the other way flipped the sideways push to the opposite side with exactly the same strength.
- A plain ring was pushed sideways as well so the sideways push comes from the spin and not from the half twist.

The sideways push pointed across the wind and across the spin line at the same time. A moving electric charge in a magnetic field gets pushed across the direction of travel and across the field in the same way. Ball players use the same push to curve a ball.

The half twist added one thing the plain ring did not have. The Mobius strip was also pushed along the spin line like a propeller and the direction flipped with the spin. In smooth water the direction also flipped for a strip twisted the other way like a mirror image.

## Do two humming strips pull each other together?

The main document pictures two things humming the same note drifting together. Two strips spinning side by side in smooth water gave a mixed answer.

- Two strips spinning in step pushed each other away.
- Two strips half a turn out of step pulled each other together with about twice that strength.
- The pull dropped to about a twenty-fifth of the strength when the strips moved from 3.3 to 4.5 apart. The strips are about 3 wide so the pull only matters when the strips nearly touch.

So humming the same note can pull or push and the timing decides which one happens. In the thick syrup the corner strips of a grid that all spun the same way were pushed outward a little and dragged around the grid by the big swirl.

## What real experiments have seen:

- Researchers floated magnetic discs about a millimeter wide on a liquid and spun the discs with a turning magnet. The spinning discs [pushed each other away through the liquid](https://doi.org/10.1038/35016528) and settled into regular patterns.
- Researchers dropped Mobius bands with three half twists into a fluid and [the bands turned as the bands sank](https://arxiv.org/abs/2402.13017v1). Falling makes the band turn and the test on this page shows the reverse where turning makes the band push along the spin line.

A search did not turn up a measurement of the hum of a spinning Mobius strip. The pulse count would be an easy thing to test with a 3D printed strip on a motor and a phone microphone because the prediction is one pulse per turn for 1 half twist and two pulses per turn for 2 half twists.

## What this means for strips as building blocks of magnets:

A strip that spins has a problem. If the strip carries electric charge then the field points 1.7 degrees off the spin line because the strip is lopsided and that tilt swings around once per turn. A swinging magnetic field sends out light waves or radio waves and carries energy away. A magnet on a fridge does not glow and does not run down.

A strip that slides along its own track does not have the problem. The shape stays frozen so nothing swings and the water stayed nearly silent and the swirl stayed. If the building blocks of magnets were Mobius strips then the frozen sliding kind fits a steady magnet better than the kind that spins like a frisbee.

Magnetic waves do exist and light is one of them. Those waves appear when a magnet or an electric charge shakes. A steady magnet makes a steady field without waves. Light waves also wiggle sideways to the direction of travel while sound in water pushes and pulls along the direction of travel so a hum in water is not a copy of light.

## How the tests were checked:

- The slippery water program was tested on a flat disc pushed face first because the exact answer is known. The program gave 2.98 and then 2.84 and then 2.78 with finer and finer pieces and the exact answer is 2.67. Cutting the strip into finer pieces lowered the strength of the hum by 5 percent and the trend points to about 8 percent so the ripple strengths on this page run slightly high. The number of pulses did not change.
- The two programs work in completely different ways and both found the same pulse count for 0 and 1 and 2 and 3 half twists.
- The plain ring gave zero ripple and zero sideways shove in both programs which is what a perfectly even shape has to give.
- Running the strip at half speed in the sticky fluid gave nearly the same pattern.

## What stays open:

- The sticky fluid was closer to syrup than to water. A hand sized strip spinning fast in real water would leave behind messy whirlpools and the hum would carry extra noise that this test cannot show.
- The strips were perfectly stiff. A paper or rubber strip would bend and ring with notes of its own.
- The grid loudness test added up the ripples of separate strips and did not include how each strip changes the flow around the next strip.

The programs and printed results are in the folder boring-things/research-program-files/mobius-strip-calculations/hum-scripts.
