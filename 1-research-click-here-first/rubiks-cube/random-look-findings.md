# Cubes that look random but sit close to solved

> **About this page:** One AI model (Claude) wrote this page on 5 December 2026 after the author of this repository asked whether any Rubik's Cube patterns look random but need among the smallest numbers of moves to solve. The chatbot wrote a cube simulator and ran the tests with the programs in the folder boring-things/research-program-files/rubiks-cube-scripts and the printed results sit beside the programs. No other person has reviewed the page.

![Four unfolded cubes: a five-move cube and a random cube that both look scrambled and a checkerboard and a superflip that both look orderly](nets.svg)

## The short answer

Yes. Some cubes only 5 moves from solved look as scrambled as a fully random cube and the reverse also happens because the superflip looks neat and orderly yet needs 20 moves which is the most any position needs.

## How the test worked

- **Checking the simulator:** the program counted every position within 5 moves of solved and got 1 then 18 then 243 then 3240 then 43239 then 574908 positions at distances 0 through 5. Those counts match the published counts exactly so the moves are modeled correctly. A half turn counts as one move here which is the usual counting rule.
- **Measuring how scrambled a cube looks:** the program measured two things the eye picks up. The first is how many stickers still match the center color of their own face (a random cube averages 8 of 48). The second is how many side by side sticker pairs share a color (a random cube averages 12 of 72). A cube counts as typical-looking when both numbers sit within one usual spread of the random averages (2.85 stickers and 3.37 pairs).

## What the test found

- **4 moves is too few:** not one of the 43239 positions exactly 4 moves away looks as scrambled as a typical random cube on both measures because four turns leave too many same-colored clumps.
- **5 moves can be enough:** 2472 of the 574908 positions exactly 5 moves away (0.43%) sit in the typical random range on both measures. Of those 288 also have no repeated rows or columns on any face. The first cube in the drawing is one of them. The moves R D U L R make the cube from solved and the moves R′ L′ U′ D′ R′ solve the cube and the table of distances confirms that no shorter solution exists.
- **Short scrambles usually still look tidier:** after 7 random moves the average cube still had about 11.5 stickers matching their centers and 22.5 matching neighbor pairs compared with 8 and 12 for a random cube. Random-looking short positions exist but are rare.
- **A random cube is much farther away:** a randomly scrambled cube most likely needs 18 moves (about 67% of the time) or 17 moves (about 27% of the time).

## The reverse surprise

The checkerboard pattern and the superflip both scored 24 matching stickers and 0 matching neighbor pairs so the two look equally orderly by these measures. The checkerboard sits 6 moves from solved while the superflip sits 20 moves away and the superflip was the first position proven to need 20 moves.

## Why the look does not match the distance

A single face turn moves 20 of the 54 stickers so five well-chosen turns can disturb almost every sticker and make a cube look random. The number of moves needed depends on how the pieces are tied together underneath and not on how messy the colors look. Checking the true distance of a cube therefore takes an exhaustive search and not a glance.

## Background: how solving time grows with bigger cubes

The author also asked how the time to solve grows for bigger and bigger cubes. Published results give the picture below.

- **Finding some solution grows gently:** the reduction method (solve the big center patches and pair up the edge strips and then finish like a 3x3) works on cubes of any size. The worst-case number of moves for a cube with n layers grows like n² divided by log n so doubling the layers roughly quadruples the moves.
- **Computers handle gigantic cubes:** a software engineer's program solved a virtual cube with 32768 layers on each side and about 6.4 billion stickers in about 2706 hours.
- **Finding the shortest solution explodes:** proving that every standard 3x3 position needs 20 moves or fewer took about 35 years of donated computer time and optimally solving a cube with n layers was proven to belong to a family of problems (NP-complete) where checking an answer is quick but no quick way to find the best answer is known.

Sources for the background section: [worst-case moves for n layers](https://arxiv.org/abs/1106.5736) and [the 32768-layer virtual cube](https://vice.com/en/article/watch-a-computer-solve-a-virtual-rubiks-cube-the-size-of-a-skyscraper) and [twenty moves for the 3x3](https://cube20.org/).
