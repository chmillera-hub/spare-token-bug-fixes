# The omega constant and the gamma constant: why two constants sit only 0.0101 apart

> **About this page:** One AI model (Claude) wrote this page on 12 December 2026 after the author of this repository asked what the endless tower of 1/e equals and what the crossing of e^x and 1/x means and why that crossing value sits so close to the gamma constant. The numbers were made with the program omega_and_root_towers.py in the folder boring-things/research-program-files/data-experiments-scripts with the printed results beside the program. No other person has reviewed the page.

## The short answer

- **The omega constant is 0.567143:** the endless tower of 1/e settles there and the curves e^x and 1/x cross there because both questions reduce to x × e^x = 1.
- **The gamma constant is 0.577216:** gamma is the gap left between the sum 1 + 1/2 + 1/3 + … + 1/n and the natural logarithm of n as n grows forever.
- **Both constants live on one curve:** omega is where the double exponential curve y = e^(−e^(−x)) crosses the line y = x and gamma is the average of the spread of chances that the same curve describes.
- **The gap is pinned between two provable walls:** omega < gamma < omega + 0.0101 and finite sums prove both walls.
- **No simple exact formula turned up:** a whole number relation search found no formula tying the two constants together with whole numbers up to 100000.

## What the omega constant is

The endless tower of 1/e must satisfy (1/e)^T = T which is the same as e^(−T) = T. Multiplying e^x = 1/x by x gives x × e^x = 1 which is the same equation. So the tower of 1/e and the crossing of e^x with 1/x land on one number 0.567143.

- The natural log of omega is −0.567143 which means omega is the one number whose natural log is its own mirror image across zero.
- e^omega is 1.763223 which is exactly 1 ÷ omega.
- Equations that mix a plain x with e^x cannot be solved by ordinary algebra because no step pulls x out of both places at once. Mathematicians defined the product logarithm to undo x × e^x the same way the natural log undoes e^x and omega is the product logarithm of 1.
- The product logarithm appears in the levels of medicines that the liver clears at a capped speed and in the color where a hot object glows brightest and in currents through a one-way electric valve called a diode and in every endless tower that settles.

## The shared curve

- **Omega on the curve:** the tower of 1/e repeats the step t → e^(−t). Doing that step twice gives e^(−e^(−t)) which is the double exponential curve so the tower's resting value also rests on that curve. The curve at omega gives back exactly 0.567143.
- **Gamma on the curve:** the double exponential curve describes the chances for the biggest value among many random waits such as the highest flood across many years. The average of that biggest value is 0.577216 which matched gamma to sixteen digits in the check.
- **The gentle middle stretch:** the curve rises with a slope of only 0.32 near omega so the curve barely moves across that stretch. The curve at gamma gives 0.570376 which sits between the two constants.

## Three exact facts that explain the closeness

- **The closeness equals one question:** the curve x × e^x always rises and equals 1 only at omega so gamma sits above omega exactly when gamma × e^gamma sits above 1. The check gives gamma × e^gamma = 1.028063 which misses 1 by under 3 percent. Dividing that miss by the steepness of x × e^x near 0.57 predicts a gap of 0.00999 while the true gap is 0.01007. So asking why gamma sits near omega is the same as asking why e^gamma sits near 1 ÷ gamma.
- **The gap is a near tie between two areas:** gamma minus omega equals the area above the double exponential curve to the right of omega minus the area under the curve to the left of omega. The right area is 0.495878 and the left area is 0.485806 so the gap of 0.010072 is what survives when two areas near one half almost cancel. That near tie means omega almost splits the spread of chances into balanced halves which is what an average does.
- **Gamma sits inside the zigzag of the tower of 1/e:** starting the tower of 1/e at gamma gives 0.5614595 then 0.570376 then 0.5653128 then 0.5681824 then 0.5665543 which zigzag inward toward omega.

## The provable walls around the gap

- **Lower wall:** the running value 1 + 1/2 + … + 1/n − ln(n + 1) always climbs toward gamma. At n = 49 that running value reaches 0.5671823 which already beats omega at 0.5671433 so a sum of 49 fractions proves gamma sits above omega.
- **Upper wall:** the running value 1 + 1/2 + … + 1/n − ln n always slides down toward gamma. At n = 18100 that running value drops to 0.5772433 which sits below omega + 0.0101 so a finite sum proves the gap stays under 0.0101.

## The search for an exact formula

An integer relation search hunts for whole numbers a and b and c that make a × gamma + b × omega + c exactly zero. At 30 digits of precision the search found nothing with whole numbers up to 100000. Adding ln 2 or π or e or gamma × omega to the search also found nothing. An empty search does not prove that no formula exists but the empty search rules out any simple formula built from those familiar pieces.

## Best reading

The shared curve and the near tie between the two areas are exact and explain the closeness. Nothing found here forces those two areas to nearly tie so the 0.0101 gap looks like the curve's own shape placing omega near the balance point by chance. A deeper identity would need to explain why gamma × e^gamma lands within 3 percent of 1 and no such explanation turned up in this search.
