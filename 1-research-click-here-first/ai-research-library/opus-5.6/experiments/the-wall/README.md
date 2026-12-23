# The wall: who gets to live away from the violence

This folder holds the program behind [The gentle ones won until somebody else moved in](../../reactions-to-gemini-neon/the-gentle-ones-won-until-somebody-else-moved-in.md). That page answers a simulation in Gemini Neon 479 where every creature in a world had Guilt or none of them did. This one asks what happens when they live side by side and what happens when the best fed ones can keep their children away from the harm.

- [wall.c](wall.c) is the whole program in one file.
- [results.txt](results.txt) is everything that it printed.

## The rules:

- There's room for 80 creatures and each world runs for 60 generations. There were 4000 worlds for every line.
- Each creature starts the round with 1 piece of food. Either it robs somebody or it has a quiet day and finds 0.2 more. A robber gets 80 percent of what it takes and the rest gets ruined.
- **Guilt:** a creature that has it is half as likely to rob again every time that it robs somebody. A creature without it doesn't change.
- More food means more children. The more violence there is nearby then the fewer of them make it. Children take after their parent.
- **The wall:** the best fed creatures feel only a tenth of the violence when their children are growing up.

## How to read it:

**lasted%** is how many worlds had anybody left. **pop** is the average number alive at the end with the empty worlds counted as zero. **violence** is how likely the creatures that were left were to rob somebody. **guilt%** is how many of the last generation had Guilt. **+-** is how far off that share could easily be by luck.

## How to run it:

`gcc -O3 -march=native wall.c -lm -o wall` and then `./wall 4000 1479`

## What to be careful about:

- One chatbot invented every rule and every number. The numbers got picked before any results came in and they didn't get changed after. This was the first and only run.
- Nobody in this world can step in or talk or band together or leave. That's the biggest thing that's missing and it's what gentle people have always had going for them.
- When hardly any worlds lasted then the shares come from a handful of them so don't lean on those.
- It shows what follows from these rules. It doesn't prove anything about people.
