# Questions about turns of the arrow of i and the numbers near 0.577

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program turn_checks.py in the folder boring-things/research-program-files/two-and-four-scripts and the printed results sit beside the program. No other person has reviewed the page yet.

## What does 30 degrees times 60 degrees do?

Adding and multiplying do two different jobs with angles because turning one arrow after another adds the angles while multiplying the angle amounts themselves gives an area.

- Turning 30 degrees and then 60 degrees lands at 30 + 60 = 90 degrees which points straight up. On the circle of i multiplying two arrows adds their angles so the 30 degree arrow times the 60 degree arrow equals the 90 degree arrow which is i itself (the same rule behind i × i = −1 because 90 + 90 = 180 degrees lands on −1).
- Multiplying the angle amounts (pi/6 × pi/3 = pi²/18 = 0.5483) gives a plain number and not an arrow because an angle times an angle is no longer an angle. On a map of two spins (the across direction is where a first spinning arrow stops and the up direction is where a second spinning arrow stops) the whole map measures 2 × pi by 2 × pi = 4 × pi² and the 30 degree by 60 degree patch covers pi²/18 which is exactly 1/72 of the map. Spinning two arrows at random therefore gives a 1 in 72 chance that the first stops inside its first 30 degrees and the second stops inside its first 60 degrees.
- 30 degrees and 60 degrees always add to 90 degrees because 30 degrees is the angle whose sine is 1/2 and 60 degrees is the angle whose cosine is 1/2. Two angles that add to 90 degrees give the biggest product when both are 45 degrees (pi/4 × pi/4 = pi²/16 = 0.6169) so 30 × 60 written as pi²/18 = 0.5483 sits a little below the top value.

## What are the 30 degree arrow and the 60 degree arrow as numbers?

Each arrow on the circle of i is a cosine part plus a sine part times i which can also be written as e to the power (i × the angle) with the angle measured in turns of pi.

- The 30 degree arrow (pi/6) is 0.8660 + 0.5 × i because the cosine of 30 degrees is √3/2 = 0.8660 and the sine of 30 degrees is 1/2.
- The 60 degree arrow (pi/3) is 0.5 + 0.8660 × i because the cosine and the sine swap places.
- Multiplying the two arrows gives (√3/2 + i/2) × (1/2 + i × √3/2) = √3/4 + i × 3/4 + i × 1/4 + i² × √3/4 = i because i² = −1 makes the plain parts cancel (√3/4 − √3/4 = 0) while the i parts add to exactly 1 (3/4 + 1/4). The program measured 0.0000000000000002 + 1 × i which is i once rounding is allowed for.
- Written with pi the product reads i = e^(i × pi/2) = e^(i × pi/6) × e^(i × pi/3) because pi/6 + pi/3 = pi/2.
- The 30 degree arrow multiplied by itself three times also gives i because 30 + 30 + 30 = 90 degrees while twelve copies of the 30 degree arrow or six copies of the 60 degree arrow make a full turn back to 1.

## Does pi²/18 equal i?

No because the 90 degrees in i is made by adding the two angles and not from multiplying them. The program checked four ways to combine 30 degrees and 60 degrees:

- Adding the angles inside the arrows gives e^(i × pi/6) × e^(i × pi/3) = e^(i × pi/2) = i.
- Multiplying the plain angle amounts gives pi/6 × pi/3 = pi²/18 = 0.5483 which is a plain number with no direction (the area of the 30 degree by 60 degree patch on the map of two spins).
- Multiplying the turning amounts with their i's included gives (i × pi/6) × (i × pi/3) = −pi²/18 = −0.5483 because the two i's multiply to −1. Raising e to that power gives e^(−pi²/18) = 0.5779 which shrinks a length and does not turn anything (spin times spin turned into shrink).
- Using pi²/18 as an angle points the arrow at 0.8534 + 0.5212 × i. That angle works out to exactly 10 × pi = 31.4159 degrees (pi²/18 radians times 180/pi degrees in each radian) while landing on i would need an angle of pi/2 = 1.5708 which is almost three times larger.

## How does pi/2 − 1 relate to the numbers near 0.57?

pi/2 − 1 = 0.5708 is the gap between the straight line and the sine wave after exactly a quarter turn because at 90 degrees the straight line has reached pi/2 = 1.5708 while the sine wave has only reached its top at 1. The same 0.5708 is twice the sliver between a quarter circle of radius 1 and the triangle inside it because 2 × (pi/4 − 1/2) = pi/2 − 1.

Four numbers from the chat land inside a window only 0.0071 wide:

- 0.5708 = pi/2 − 1 (the sine wave's gap below the straight line after a quarter turn).
- 0.5772 (the staircase leftover between 1 + 1/2 + 1/3 + … and the natural log).
- 0.5774 = 1/√3 (the slope of a 30 degree line and the length of the zeta arrow for 3 at the first zero).
- 0.5779 = e^(−pi²/18) (two spins multiplied into a shrink).

Swapping pi/2 for i changes the meaning because i is the arrow and pi/2 is the angle the arrow points at measured as the distance walked around the circle:

- i − 1 is the straight arrow from 1 to i with length √2 = 1.4142 while pi/2 − 1 compares the curved walk from 1 to i (1.5708) with the radius 1 and the curved walk is longer than the straight path by pi/2 − √2 = 0.1566.
- Dropping the i from the angle turns a spin into a stretch or a shrink: e^(pi/2) = 4.8105 and e^(−pi/2) = 0.2079 and the 0.2079 is exactly i raised to the power i.

## Is there a connection between e^(−pi²/18) and the staircase leftover and 1/√3?

As far as I know none of the three are connected even though 1/√3 sits only 0.000135 above the staircase leftover and e^(−pi²/18) sits only 0.000575 above 1/√3.

- The closest match between e^(−pi²/18) and 1/√3 turns out to be a hidden near miss: taking the natural log of 1/√3 gives −(ln 3)/2 = −0.5493 while −pi²/18 = −0.5483 and multiplying both by −18 turns the match into pi² = 9.8696 against 9 × ln 3 = 9.8875 which differ by only 0.18%. That is one more coincidence like gravity being close to pi² and no reason behind it is known to me.
- The program tested how crowded the area near 0.5773 is by trying five simple shapes of number (the square root of a fraction and e^(−pi² × a fraction) and pi × a fraction and the natural log of a fraction and e^(−a fraction)) with fractions built from whole numbers up to 30. Only three values landed within 0.0007 of 0.5773: e^(−11/20) = 0.57695 and √(1/3) = 0.57735 and e^(−pi²/18) = 0.57792. That count is about what luck predicts for a window that narrow so all three closeness matches look like lookalikes (the staircase leftover landing next to 1/√3 included).

## What happens when pi is isolated from i = e^(i × pi/2)?

The question reads two ways and both give an answer.

- Isolating pi: taking the natural log of both sides gives ln i = i × pi/2 so pi = 2 × ln(i) ÷ i = −2 × i × ln(i). The formula is true but goes in a circle because ln i already holds pi inside it. The log of i has many values because i can be reached by walking extra full turns around the circle before stopping at 90 degrees and each extra turn adds 4 × pi to the answer: the program measured pi with no extra turns and 5 × pi and 9 × pi and 13 × pi with one and two and three extra turns and −3 × pi and −7 × pi with one and two turns backward.
- Treating i as the unknown: the equation x = e^(x × pi/2) has no plain number answer because e^(x × pi/2) always stays above x on the number line. The exact answers x = i and x = −i both work because −i = e^(−i × pi/2) is the same quarter turn the other way. Infinitely many more answers exist and each one has a plain part and an i part in mirror pairs: 1.0213 ± 4.8684 × i and 1.3995 ± 8.9007 × i and 1.6340 ± 12.9199 × i and more beyond those (each one checked to at least 19 decimal places with a known function that undoes x × e^x). The i parts climb by about 4 each time which echoes the 4 × pi steps in the first reading because both grow out of winding extra full turns around the circle.
