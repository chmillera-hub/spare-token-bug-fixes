# How cutting shapes connects to arithmetic tensor geometry

> **About this page:** One AI model (Claude Opus 5.6) wrote this page on 22 December 2026 after the author of this repository asked how cutting and gluing shapes relates to arithmetic tensor geometry which is the new branch of math that people say AI created. The chatbot read the introduction and the price section of [the first paper from 24 November 2026](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) and the introduction and the opening sections of [the second paper from December 2026](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf). The chatbot did not check the long proofs. The test numbers come from lamp_prices.py in the folder boring-things/research-program-files/cutting-gluing-scripts. No other person has reviewed the page.

## The short answer

The cutting picture is close to the real thing because the papers measure the cost of sharing information by slicing a flat sheet with straight cuts and counting how often a cut separates the sharers. The picture differs in one place. The theory does not rearrange the cut pieces into a new shape. The theory cuts a group of points into two sides and asks how much information has to cross the cut.

## Three lamps on a triangle

Picture three lamps on the corners of a triangle with sides of length 1. All three lamps must always show the same on or off setting. How much wire does one shared setting need?

![Three lamps joined by cables and by a rope and by random cuts](lamp-picture.svg)

- Two cables along two sides cost 2.
- Three spokes meeting in the middle cost 1.732 and no layout of ordinary cable is shorter.
- The price in the new theory is 1.5 which is half the length of a rope pulled tight around the three lamps.

The 1.5 falls out of random straight cuts. Every cut that splits the group leaves exactly one lamp alone. The cuts that leave lamp A alone are worth 0.5 and the same goes for lamp B and lamp C so the total is 0.5 + 0.5 + 0.5 = 1.5. The program threw four million random cuts at the triangle and measured 1.5007. For just two lamps the same count gives 1 which is the plain distance between the lamps.

## How 1.5 can beat the shortest cable

The trick is to share many settings at once and to let each wire do part of the work for two settings.

Run one wire along each side of the triangle. The wire between A and B carries a secret number i and the wire between B and C carries j and the wire between C and A carries k. Each lamp touches two wires so each lamp sees two of the three numbers. Now keep only the cases where i + j + k equals one fixed total. Each lamp can find the missing number by subtraction so all three lamps know all three numbers.

Three wires were paid for and nearly two full numbers are now shared by everyone. Three divided by two is 1.5. The program counted the exact price for growing lists of numbers.

- Numbers from 0 to 2 cost 1.694 per shared on or off setting which already beats the 1.732 of ordinary cable.
- Numbers from 0 to 9 cost 1.600.
- Numbers from 0 to 999 cost 1.532.
- A list of a trillion numbers costs 1.508.

Real copper cannot do this because throwing away the unwanted cases is a move inside algebra. Each lamp multiplies its own numbers by a fading factor and the unwanted cases fade toward zero when the three factors combine. The known methods behind this move are from 1987 and the 2026 papers build on them.

## Where cutting and gluing appear inside the theory

- **A straight cut** splits the points into two groups. A wire counts for a cut when the two ends of the wire land on different sides. Adding up the count over every possible straight cut gives back the length of the wire.
- **Gluing side by side** means placing two sets of wires in separate compartments so that either one or the other is used. The values of the two sets add.
- **Stacking** means running both sets of wires at once. The prices add because both must be paid.
- **Not knowing until after the cut** is real here too. One cut shows a single yes or no while the price appears only after every cut has been counted.
- **Building bigger shapes from triangles** is an actual step in the proof. The authors show that a triangle and its upside-down copy add up to a hexagon with a price of 1.5 + 1.5 = 3. Then they reach every other shape by adding some triangles and subtracting others until the result is as close as anyone wants.

Taking an average over cuts sounds like it should finish the job and it fails. Put four points on the corners of a square and cut the square along its two midlines. The average here multiplies the results of the two cuts and takes the square root. One sideways wire alone averages 1.414 and one up-and-down wire alone averages 1.414 so the pair side by side should be worth 2.828. The average for the pair comes out as 3. So the gluing rule breaks. The main result of the first paper says that a better way of measuring exists which keeps the rope price and also obeys the gluing rule every time.

## How the savings grow with more lamps

- 3 lamps: rope price 1.5 and shortest cable 1.732 so the rope price is 13% lower.
- 4 lamps on a square: rope price 2 and shortest cable 2.732 so the rope price is 27% lower.
- 5 lamps on a pentagon: rope price 2.5 and shortest cable 3.891 so the rope price is 36% lower.
- 6 lamps on a hexagon: rope price 3 and shortest cable 5 so the rope price is 40% lower.
- 8 lamps on an octagon: rope price 4 and shortest cable 7 so the rope price is 43% lower.

A lamp placed anywhere inside the rope costs nothing extra because the rope does not get longer. The authors prove the same thing for the shared information.

The rope price also links back to the glued shapes in [glue-findings.md](glue-findings.md) in this folder. The three corners of a triangle cost 1.5. Glue three exact circle slices onto the triangle to make the same-width roller and the price for sharing among points packed all around the edge of the new shape rises to 1.571 which is the same as the price for a full circle of the same width.

## Where the word arithmetic comes from

The first paper handles exact copies. The second paper asks whether cheating a little could lower the price. The authors allow two kinds of small error at once.

- **A rounding error** is small in the everyday sense such as writing 0.999 in place of 1.
- **A clock error** is a multiple of a giant power of 2. A clock with 1024 marks cannot tell 5 from 1029 because the difference is exactly one full turn. So the error is huge in the everyday sense and invisible on the clock.

The answer is that cheating barely helps. With a rounding error of 1 part in 1000 and a clock of 999 doublings the formula in the paper keeps 99.5% of the price apart from a fixed amount that fades as more copies are shared.

Prime number puzzles are full of numbers that must be small in the everyday sense and also divisible by a giant power. A whole number divisible by a giant power is either zero or enormous. So a price that cannot be cheated in either way can corner such a number and rule it out.

## What has been checked and what is waiting

- The people at OpenAI who posted the papers call them [raw research data and not polished papers](https://github.com/openai/math) and say an unnamed AI model inside the company produced them.
- The papers claim to use the theory to settle famous problems such as the abc conjecture. A mathematician at a university replayed the computer check of that proof and [every check passed by 15 December 2026](https://math.mit.edu/~drew/abc/). The same page warns that the check does not settle whether the computer version says the same thing as the paper.
- The general price rules of the theory have [no computer check yet](https://seoulinside.substack.com/p/what-is-arithmetic-tensor-geometry) according to a write-up from 20 December 2026 and human review is open.

The 1.5 for three lamps does not depend on that review when a single set of wires is used. Older mathematics already gives the method for reaching 1.5 and the random cut count already shows that a single set of wires cannot go lower. The new theory is needed when many different sets of wires are added together because a different set could then win at each cut.

## Choosing cuts so the glued result is useful

The idea that shapes can be cut in exact places so that the glued result has good properties for some kind of math is a fair description of how the lamp trick works. The rule i + j + k = a fixed total is an exact cut through a cube of numbers. The cut is a flat slice and only the points on the slice are kept. A slice at a careless angle would leave lamps that cannot find the missing number. The exact slice leaves about three quarters of q × q cases for numbers from 0 to q − 1 and every lamp can read all of them.
