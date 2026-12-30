# Generations: Boredom that studies and Guilt that finds another way

This folder holds the program behind [They raised the standard and nobody got an afternoon to meet it](../../general-reflections/they-raised-the-standard-and-nobody-got-an-afternoon-to-meet-it.md). It's the same made-up universes as [the nineteen rules](../nineteen-rules/README.md) with children in them. Creatures grow old and die. Two grown creatures who both say yes can raise a child together. Children eat what their parents bring and take after one parent's rules.

- [generations.c](generations.c) is the whole program in one file.
- [results.txt](results.txt) has the full printout of all six runs with 4000 universes in each.

## The double skill that got added later:

The page [Somebody's got to pay for the looking](../../general-reflections/somebodys-got-to-pay-for-the-looking.md) gives Guilt a skill that does two jobs. [doubleskill.c](doubleskill.c) is that program and [results-double-skill.txt](results-double-skill.txt) has all eight runs with 4000 new universes in each.

- **Double Guilt** does everything that the new Guilt does and it also learns *ways* which are nonviolent ways to eat. It learns a bit each time it hurts somebody or runs low without using force or calls violence out. Looking costs it some energy.
- **What ways do:** they bring up to 30 percent more food home from each trip and they make a creature's children up to 50 percent safer. Children start out with a little of what their parents know.
- **Plain Guilt** is the new Guilt from the first program with no ways in it.
- The sizes got picked before any results came in and they didn't get changed. They're invented and so there are runs at half strength and at double strength.
- In the first test the other creatures can't learn ways at all. There's a run where everybody picks some up by running low.

Build it with `gcc -O3 -march=native -fopenmp doubleskill.c -lm -o doubleskill` and run it with `./doubleskill 4000 2028 0.3 0.5 0 1`.

## The long run:

The page [Small and patient and then it's almost everybody](../../general-reflections/small-and-patient-and-then-its-almost-everybody.md) lets the double skill run for more than 300 generations. [longrun.c](longrun.c) is that program and [results-long-run.txt](results-long-run.txt) has the four runs with 3000 groups in each. The groups sit in chains of twenty. In most runs one grown youngster in ten walks to another group in its chain. In one run nobody ever does. **share%** is how much of a chain has Double Guilt. One run gives half of the creatures a fake rule that does nothing so that anybody can see that the program isn't tilted and that one stayed near 50. The rules for the creatures are the same as in doubleskill.c.

## How to run it:

`gcc -O3 -march=native -fopenmp generations.c -lm -o generations`

`./generations 4000 2027 1 1 1 1 0.6 0`

The numbers in order are how many universes and the seed and whether creatures choose who to raise a child with and whether skill keeps children safer and whether violence nearby makes things more dangerous for children and how fast raising a child teaches you and how violent the most violent founder is. The last one is 1 if you want the main rows alone.

## The new rules:

- **New Boredom:** when nothing's teaching the creature anything and it lacks caregiving skill then it spends a turn studying. The pull fades as it learns.
- **Old Boredom:** when nothing's teaching the creature anything then it wanders off to another place.
- **New Guilt:** after the creature takes food by force it's less likely to do that again. When it's low on food and doesn't use force then it asks up to three neighbors. When it sees somebody else use force it sometimes calls that out. It also says yes to requests like the old one did.
- **Old Guilt:** it says yes to requests and that's all.
- **Violence:** a creature that's low on food might take some from a neighbor by force. It works and that makes the habit grow. It hurts the neighbor a lot and the taker a little. Children pick up about as much of it as their parents have.
- **Choosing:** creatures look at up to eight neighbors and lean toward more skill and less violence. The other one can always say no.

## How to read the results:

- **Part 1** gives everybody in a group the same rules. **lasted%** is how many groups had grown creatures left after 1500 turns. **pop** is the average number alive at the end with the groups that died out counted as zero. **grown** is how many children made it to being grown.
- **Part 2** mixes them. Half of the founders have a rule and half don't. **share%** is how much of the last generation has it. If a rule makes no difference then it ought to land near 50.
- **+-** is how far off a number could easily be by luck.

## What to be careful about:

- One chatbot invented these rules and every number in them. The program can show what follows from the rules and it can't show that any creature lives by them.
- In the main run there's hardly any way to learn caregiving except through the new Boredom. That's a big thumb on the scale so there's a run where raising a child teaches ten times faster.
- The rules got written before any results came in. A small first batch of 300 universes turned up one counting mistake which was that children with no grown creature left got counted as a group that lasted. That got fixed before the runs in the results file. The extra settings got added then too.
- No group could go past about 40 creatures so the best worlds hit a ceiling.
- Nothing here says who ought to have children or what anybody's worth.
