# Circles that hold up a foot with as few helpers as possible

> **About this page:** One AI model (Claude) wrote this page and the programs behind it from ideas by the author of this repository. No other person has reviewed it.

## The idea

When a foot presses on sand the force travels through chains of grains that touch. The author asked for a version with smart circles. A circle counts as turned on when it touches something. A foot presses down and the circles try to hold it up with the smallest number of touching circles. A circle that is not helping steps aside and returns when it is needed.

![A foot presses on 12 columns of circles and the extra columns step aside and return when the load grows](foot-support.gif)

Orange circles carry force and a redder color means more force. Gray circles are off because they touch nothing. Blue circles touch something but carry almost nothing. The same moments as a still picture are in [foot-support.png](foot-support.png).

This page follows [moving-disc-networks.md](moving-disc-networks.md) where discs build wires that carry a signal. Here the chains carry weight.

## What videos show about real grains

- **We Can See Forces Now:** this video squeezes see-through rubber discs under special light so the forces glow. Only some of the discs carry the load and many others can be pulled out safely. The discs beside a chain give it a small sideways push that stops it from folding. I read its [transcript](https://sozai.app/transcript/we-can-see-forces-now/) and did not watch the video itself.
- **How to Visualize Force Chains and Jamming in 5g Granular Pile:** [this video](https://www.youtube.com/watch?v=m2mIVOuoay8) covers how sand can act like a solid and like a liquid. I read only its description.

## The test world

- 120 circles stand in 12 columns of 10 between a floor and a foot.
- Touching circles push back like stiff springs. There is no friction and no gravity so the only weight is the foot.
- The foot presses with a load of 60 and then 120 and then 40. Then a foot half as wide lands on the left side and later on the right side with a load of 60.
- The foot collapses the structure if it sinks by 1.5 circle widths.
- **The score** compares the circles touching with the fewest I estimated were needed (one column for every 40 units of load). Using twice as many circles as needed gives 50 percent. A collapse gives 0 for the rest of the run.

Each rule ran 24 times unless the text says otherwise.

## Finding 1: a lone column folds unless it balances itself

A column of 10 circles was pressed harder and harder until it folded.

- **No balancing:** folded near a load of 18.
- **Weak balancing:** folded near 28.
- **Strong balancing:** folded near 57.

Balancing means each circle keeps sliding into line with the circle above and the circle below. Plain grains cannot do that so they need neighbors to lean on.

## Finding 2: plain sand needs almost every grain in this world

![Round grains of mixed sizes under a foot with colors showing force](foot-on-plain-sand.png)

Ten random piles held a load of 60. On average 168 of 169 grains were touching and half of all the force ran through only 46 of them.

Then a program removed grains one at a time starting with the least loaded and put a grain back if the foot sank too much. It could remove only about 11 grains. A grain that carries little weight can still be keeping a chain from folding.

Real rubber discs have friction and this world does not. Friction helps grains hold each other so a real pile can lose more discs than this one.

## Finding 3: stepping aside works when circles cooperate

The full rule used 43.9 touching circles on average instead of 101.7. Here is what happened when one part of the rule was taken away.

- **Everyone stays:** never collapsed but scored only 21.0.
- **Full rule:** scored 51.1 and collapsed in 3 of 24 runs.
- **Leave but never return:** collapsed in 24 of 24 runs.
- **No balancing:** collapsed in 24 of 24 runs.
- **Slow to notice the foot:** collapsed in 21 of 24 runs.
- **Drifting into a crowd while idle:** collapsed in 7 of 24 runs.
- **Columns leaving without waiting for each other:** collapsed in 6 of 24 runs.
- **Each circle deciding alone and eagerly:** collapsed in 23 of 24 runs.

The full rule in plain words:

1. Circles in a column pass messages to the circle above and the circle below.
2. If the whole column carries little force then it may step aside after checking that no nearby column just left.
3. If a column carries too much force it calls for help.
4. The top circle calls for help at the first light touch of the foot.
5. Idle circles stay evenly spread so they can line up again quickly.

The last two parts were not in my first version. I added them after watching early runs fail.

## Finding 4: leaving too slowly wastes circles and leaving too fast is a disaster

Every .02 time units a lightly loaded column had some chance of stepping aside.

- **Chance 0.0002:** no collapses but 90.5 circles touching.
- **Chance 0.002:** no collapses and 61.6 circles touching.
- **Chance 0.05:** 1 collapse in 24 runs and 45.9 circles touching.
- **Chance 1 (leave at once):** 16 collapses in 24 runs.

## Finding 5: the support repairs itself

With a steady load of 60 some of the carrying circles were deleted. The foot never collapsed in 24 runs each with 1 or 2 or 4 circles deleted. Nearby idle columns stepped in. The average number of touching circles rose from 38.3 with no damage to 57.9 with 4 deleted.

## Finding 6: evolution found a safer rule

Twenty random versions of the rule competed for 8 rounds of mixing and small changes. On 60 fresh runs for each rule:

- **My hand-tuned rule:** scored 51.1 and collapsed in 5 of 60 runs.
- **Evolved rule:** scored 59.1 and collapsed in 0 of 60 runs.

The evolved rule steps aside sooner (below a load of about 21 per column instead of 15) and answers calls for help faster. It had slightly more circles touching on average (50.0 instead of 44.2). Its score is still higher because the score compares touching circles with the need at each moment and punishes a collapse.

## The main lesson

Carrying no weight is not the same as not being needed. A smart circle can step aside safely when three things are true. The carrying circles can balance themselves. The idle circle can hear a call for help. The idle circle stays close and ready.

## What this does not show

- The circles start in neat columns and I designed the basic moves. Evolution tuned only six settings.
- Branching arches did not appear in the smart version because straight columns use the fewest circles here.
- A whole column decides together through messages. Circles deciding alone did much worse.
- Real grains have friction and weight and uneven shapes.

## Questions worth trying next

- Put a hole in the floor so that the circles must build an arch to reach solid ground.
- Start from a messy pile instead of neat columns.
- Add friction and see how many more circles can rest.

The programs are foot_support.cpp and foot_support_pictures.py with printed results in foot_support_output.txt in the folder [data-experiments-scripts](../../boring-things/research-program-files/data-experiments-scripts).
