# Moving disc networks: temporary wires made by touching

> **About this page:** One AI model (Claude) wrote this page and the programs behind it from ideas by the author of this repository. No other person has reviewed it.

## The idea

Press a foot into sand and the weight travels through branching chains of grains that touch each other. The author asked what would happen if every grain could think and move. Each grain would decide to join a chain or stay back or leave and rejoin later. Two grains are connected when they touch so the network can rewire itself at any moment.

This page tests that idea in a small simulated world of flat discs.

![Gray discs gather into a blue wire and an orange wire and then let go and build different wires](moving-disc-networks.gif)

Blue and orange discs are working in a wire. Gray discs are idle. The gray rings are posts that nobody is asking for right now. The same moments as a still picture are in [moving-disc-networks.png](moving-disc-networks.png).

## Does this already exist?

Parts of it do. I searched briefly and did not find this exact mix of parts so there may be closer matches.

- **Robot grains:** researchers have built round units that roll and stick together with magnets so a pile of them can form shapes and split and rearrange ([Granulobot paper](https://arxiv.org/abs/2304.03125)).
- **Liquid brains:** some scientists use this name for thinking systems whose parts move around and have no lasting connections. Ant colonies and immune cells are two examples ([liquid brains and solid brains](https://pubmed.ncbi.nlm.nih.gov/31006374/)).

## The test world

- A square 40 units wide holds 60 discs of radius 1 and 6 fixed posts.
- Two pairs of posts ask for a wire at the same time. After 400 steps the old wires let go and two new pairs ask.
- Each wire grows from both of its ends. The last disc in a growing wire calls out the next open spot and nearby idle discs decide whether to go.
- **The score** is the share of time that a requested wire is complete and is not touching the other wire. A perfect 100 percent is impossible because building takes time.

Most rows average 60 separate runs.

## Finding 1: purpose matters far more than luck

- Discs wandering at random scored 0.0 percent.
- Every disc rushing to every opening scored 67.9 percent.
- A rule I wrote by hand (the nearest two discs go and the rest keep away) scored 68.3 percent. That is no better than rushing.
- A rule that evolved by itself scored 86.0 percent and finished a wire in about 55 steps instead of 124.

The evolved rule started as 24 random rules. The best 8 were kept each round and mixed and slightly changed for 30 rounds. The winning rule sends about 7 discs toward each opening and barely wiggles and never keeps away. On 200 fresh runs it scored 86.5 percent against 68.0 for my rule.

## Finding 2: staying back helps when the crowd is dense

With 60 or 130 discs the idle discs did not cause trouble so keeping away gained nothing. With 250 discs the picture flipped.

- **Evolved rule:** 69.7 percent because idle discs accidentally touched both wires 20.8 percent of the time and joined them together.
- **Evolved rule plus idle discs keeping away:** 87.1 percent with accidental joining down to 0.5 percent.
- **Everyone rushing:** 49.6 percent.

So "I am not needed here and I will stay back" is a useful decision in a packed space.

## Finding 3: a few extra discs are enough

The two wires used about 19 discs on average. The score was 36.7 percent with 20 discs and 75.2 percent with 30 and 84.9 percent with 40. Going from 40 to 130 discs added less than 3 points.

Hearing distance had a similar cutoff. Discs that could hear a call from 5 units away scored 30.9 percent. Hearing from 8 units scored 83.8 percent and hearing farther than 12 units added nothing. Local hearing was enough and no disc needed to hear the whole world.

## Finding 4: disc sizes

One disc can touch more neighbors when it is bigger. A disc can touch 6 discs of its own size. A disc twice as wide can touch 9 of the small ones and a disc 5 times as wide can touch 18.

Each comparison below uses the same total amount of disc material.

**Plenty of material:**

- 60 small discs (radius 1): 86.0 percent
- 28 small discs and 8 big ones (radius 2): 86.6 percent
- 15 big discs: 70.2 percent

**Scarce material:**

- 43 tiny discs (radius 0.75): 80.1 percent
- 24 small discs: 58.8 percent
- 12 small discs and 3 big ones: 36.1 percent
- 6 big discs: 14.8 percent

Mixing sizes worked about as well as small discs alone when there was plenty. When material was scarce the smallest discs won because the same material stretches into a longer wire. These wires have no branches so the extra contact points of a big disc were not put to use here. A network with many branches might favor big discs as hubs.

## Finding 5: the wires heal

Discs were deleted from finished wires at step 200. The numbers show how often a wire was working.

- **1 disc deleted:** dropped to 57.1 percent and returned to 96.9 percent after 40 steps.
- **3 discs deleted:** dropped to 21.1 percent and returned to 96.7 percent after 80 steps.
- **6 discs deleted:** dropped to 3.5 percent and returned to 89.4 percent after 80 steps and 99.9 percent by the end.

Nobody told the discs about the damage. An open end simply called for help again.

## Finding 6: following a neighbor helps when things move slowly

Here the posts drifted around while the wires tried to hold on. Discs with a follow pull stay snug against their wire neighbors.

- **Slow drift (0.01 per step):** 80.7 percent with the follow pull and 64.4 without it.
- **Medium drift (0.03 per step):** 40.0 percent with it and 34.4 without it. That gap is small enough to be partly luck.
- **Fast drift (0.06 or more):** no clear difference.

A disc can move 0.3 per step so even fairly slow posts were too much for these wires.

## Finding 7: flat wires cannot cross but 3D wires can

There are 45 ways to ask for two separate pairs out of 6 posts. In 15 of them the straight wires cross. Discs cannot pass through each other so crossing wires in a flat world end up touching. The flat score for crossing requests was 1.0 percent.

In a 3D world with 90 spheres the two wires can pass at different heights. The flat world's best rule failed there with only 2.0 percent. Sending one sphere at a time to each opening raised the 3D score to 69.0 percent. The likely reason is that a group of spheres jams around the opening in 3D but I did not test the cause directly. Either way the best rule depends on the world it evolved in.

## Finding 8: discs with math inside

Each disc can also do a small piece of math to a number passing through it. Then the order of touching decides the answer. Here are three discs (add 1 and double and square) with the number 3 going in:

- add 1 then double then square: 64
- double then add 1 then square: 49
- double then square then add 1: 37
- add 1 then square then double: 32
- square then add 1 then double: 20
- square then double then add 1: 19

With 8 different math discs and wires up to 5 discs long there are 8800 possible wires. They make 2731 different calculations. A small pile of movable discs can act like thousands of different little machines.

Discs can also search for a calculation nobody spelled out. The system gets a score for how close its answers are to the wanted answers. One disc at a time joins or leaves or swaps places. Changes that raise the score are kept and changes that lower it are sometimes kept early on. Over 200 hidden targets the middle number of tries was 245 against 1585 for blind guessing. The score method was faster on 159 of the 200.

This part only simulated the order of the discs and not their movement.

## Compared with fixed wires

Three fixed wires that never touch each other need 24 discs and already satisfy 30 percent of the flat requests that do not cross. Moving discs satisfied all of those requests with about 19 discs working at a time and 86.0 percent of the time. The price is a short wait while each wire builds. Fixed wires win when the same connection is needed all the time. Moving wires win when the needed connections keep changing.

## What this does not show

- The posts call for wires and the basic growing method was written by hand. Only the five settings of the rule evolved.
- A growing end knows where the other end is. Real grains would need some signal such as a smell or a light to know that.
- The world has no weight or friction so these chains carry a signal and not the force of a foot. The page [foot-support-circles.md](foot-support-circles.md) tests chains that carry a foot.
- The math discs and the moving discs were tested separately.

## Questions worth trying next

- Put the math inside the moving discs so the network has to build the right calculation by touching.
- Let each disc evolve its own rule so some turn into builders and others into repairers.
- Ask for branching networks and see whether big discs turn into hubs.

The programs are moving_disc_networks.cpp and moving_disc_logic.py and moving_disc_pictures.py with their printed results in the folder [data-experiments-scripts](../../boring-things/research-program-files/data-experiments-scripts).
