# The nineteen rules in made-up universes

This folder holds the toy behind the page [Somebody sent the robot an order to go to sleep](../../general-reflections/somebody-sent-the-robot-an-order-to-go-to-sleep.md). The toy takes the nineteen emotions in [The Emotional Framework](../../../../emotional-framework/emotional-framework.md) and turns each one into a small rule that a creature with no feelings could follow. Then it drops ten creatures at a time into thousands of random universes and counts how many turns they last out of 1000.

- [creatures.c](creatures.c) is the whole program in one file.
- [results.txt](results.txt) has the full printout of the four final runs with 4000 universes in each.

## How to run it:

`gcc -O3 -march=native creatures.c -lm -o creatures`

`./creatures 4000 2026 1 0`

The first number is how many universes. The second is the seed that picks them. The third is 1 if every plan goes past the whole family and 0 if the loudest need wins. The last one is 0 for the plain version. It's 1 if neighbors who stick around make the food go further and 2 if being alone too long wears a creature down on top of that.

## What each emotion turned into:

- **Hunger:** a signal that gets stronger as the food runs low.
- **Tiredness:** a signal to rest that grows with work. A tired creature gathers less.
- **Wellness:** a signal to stop and heal when it's hurt.
- **Fear:** stay away from places that have hurt you and stay further away when you're hurt already.
- **Frugality:** put the extra in a pantry and gather more when the pantry's thin.
- **Efficiency:** count what a trip costs before you go.
- **Doubt:** never get so sure of an old lesson that a new one can't change it.
- **Boredom:** go look somewhere else once nothing surprises you.
- **Humor:** learn twice as fast from a surprise that didn't hurt anybody.
- **Impulsivity:** once in a while just go someplace at random.
- **Anger:** a need gets louder the longer it's been waiting.
- **Overwhelm:** say no to a request when you're running low yourself.
- **Annoyance:** notice who keeps taking and never gives and quit saying yes to him.
- **Loneliness:** go visit somebody and trade what you know and ask for food when you're nearly out.
- **Embarrassment:** ask once and ask somebody who can spare it.
- **Guilt:** say yes when somebody who's nearly out asks for food.
- **Love:** bonds fade slower and gifts are bigger and you help a friend who's nearly out before she asks.
- **Sadness:** when a friend dies then everybody who was close to him learns that the place is dangerous.
- **Happiness:** stop when everybody in the family's taken care of.

## How to read the results:

- **life** is the average number of turns out of 1000 and **alive** is how many were left at the end.
- **change** is the difference from having all nineteen. A minus sign means that taking that one out made things worse.
- **+-** is how far off the change could easily be by luck. If the change is smaller than that number then don't make anything of it.
- **worse** and **betr** are how many universes in a hundred went more than 10 turns worse or better.
- The last five columns show the change in the quarter of the universes that were the poorest or the most dangerous or the most seasonal or the ones where laws changed the most or the ones with the most takers.
- **MAP LAWLESS** means that every place gets new laws every turn. **TOTAL LAWLESS** means that whatever a creature tries to do turns into something random. **NO LAWS AT ALL** means that the pantry empties every turn as well and nobody can hand food to anybody.

## What to be careful about:

- One chatbot wrote these rules from nineteen paragraphs that say a lot more than the rules do. Somebody else would've written different ones and gotten different numbers.
- The rules got changed a few times on an earlier batch of 2000 universes. In the first versions the loudest need won and the creatures did better without Hunger. The 4000 universes in the final runs use a new seed.
- The whole family version also looks one step ahead and the loudest need version doesn't. So the 60 turns between them can't all be credited to asking the whole family.
- The takers never run out of food because the program says so. It isn't a finding.
- Sadness and Happiness hardly ever got to do anything so this doesn't test them.
- None of this says how long a person will live or how anybody ought to feel.
