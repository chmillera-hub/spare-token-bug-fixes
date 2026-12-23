# Quitting early: how a creature gives up on a door that was worth it

This folder holds the program behind [I'm at about eighty-five and nobody can evict me](../../general-reflections/im-at-about-eighty-five-and-nobody-can-evict-me.md).

- **What happens in it:** a creature stands at a door that opens some of the time. Each try costs it something and a yes is worth 1. It starts out guessing that the chance is about half and it keeps count. It tries again as long as its guess is bigger than what a try costs. When it stops it learns nothing new and so it can be wrong for good.
- [quitting.py](quitting.py) is the whole program. Run it with `python3 quitting.py`.
- [results.txt](results.txt) has the full printout with 20000 creatures and 200 turns each.

## What to be careful about:

- **Every number in it is invented.** The 30 in 100 and the cost of 0.20 don't come from any office or any landlord. The program shows what has to happen if somebody decides this way and it doesn't show that people do.
- **The main cost sits right on an edge.** After three straight no's the guess is exactly 0.20 and so a cost of 0.20 makes a creature quit right then. With a cost of 0.19 about 62 in 100 are still trying at the end and not 50. Both get printed.
- **Telling each other helps less when tries are cheap.** With a cost of 0.15 it's 78 in 100 alone and 80 in 100 in groups of five.
- **The walk isn't free for whoever does the walking.** The program doesn't count that cost.
- **A pep talk does help on the good door.** Starting out hopeful leaves about 92 in 100 still trying. On the bad door it just costs them more before they stop.
