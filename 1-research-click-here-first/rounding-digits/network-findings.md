# Questions about rounding inside neural networks

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program network_checks.py in the folder boring-things/research-program-files/rounding-digits-scripts which copies the 16-bit number format inside an ordinary computer and the printed results sit beside the program. The descriptions of how chips and training programs handle rounding are standard practice stated from memory and specific chips may differ. The page claims no new result. No other person has reviewed the page yet.

## Do neural networks cut off digits or round?

Neural networks almost always round to the nearest value and almost never cut off because inside a long calculation cutting off builds up error much faster than rounding does. Cutting off never changes a stored number such as pi when people retell pi. Inside a calculation every step makes a new number with new extra digits and cutting off throws those new digits away in the same direction every time so the losses add up.

## How fast does each kind of error grow?

The program started a total at 1000 and applied one million random changes between −1 and 1 and shortened the total to three decimal places after every change.

- With cutting off the error was −0.0512 after 100 steps and −0.4937 after 1000 steps and −4.989 after 10000 steps and −49.90 after 100000 steps and −472.69 after one million steps. The error grows ten times whenever the number of steps grows ten times.
- With rounding (halves sent to the even neighbor) the error was −0.0042 after 100 steps and −0.0117 after 1000 steps and −0.0151 after 10000 steps and +0.0099 after 100000 steps and −0.0737 after one million steps. The pushes go up about as often as down and mostly cancel so the error grows only roughly like the square root of the number of steps.

## How many digits do neural networks keep?

Many networks store numbers in a 16-bit format called bfloat16 which keeps 8 significant binary digits (about 3 significant decimal digits) so the chips can move and multiply numbers faster. Between 1 and 2 the numbers the format can hold sit 0.0078125 apart. So 1.9999 rounds to 2.0 while cutting off gives 1.9921875.

## How do the people who build neural networks keep rounding errors from piling up?

- **Ties go to the even neighbor.** Chips that follow the common number standard round to the nearest value and send a number sitting exactly halfway to the neighbor ending in an even binary digit so exact halves go up half the time and down half the time.
- **Sums happen in a bigger container.** The chips multiply in 16 bits but add the products in a 32-bit running total that keeps about 7 significant digits and round only once at the end. In the program a 16-bit running total of 100000 random numbers between 0 and 1 got stuck at 256 with rounding and at 129 with cutting off because each new number became too small to move the total. With random rounding the 16-bit total reached 48896 and a 32-bit total reached 49948.52 against the exact 49948.79.
- **Training keeps a 32-bit master copy of every weight.** Each learning step changes a weight by a tiny amount that would vanish in 16 bits. In the program adding 0.0001 to a weight of 1.0 ten thousand times in 16 bits left the weight at exactly 1.0 with rounding and with cutting off while a 32-bit copy reached 2.00017 against the exact 2.
- **Random rounding.** A value 30 percent of the way to the next step rounds up 30 percent of the time so the error averages out to zero and tiny updates survive on average. In the program random rounding brought the same weight to 2.047. As far as the chatbot knows some AI chips build random rounding into the hardware.
- **Scaling tiny numbers up first.** Training programs multiply very small learning signals by a large factor before storing the signals in 16 bits so the signals do not fall to zero and then divide the factor back out.
- **Shrinking a finished model with care.** When people squeeze a trained model to 8 or 4 bits some methods choose up or down for each weight so the errors cancel across a whole row of weights and other methods nudge the weights not yet shortened to make up for the error that the already shortened weights introduced.

## Where does cutting off still fit?

Cutting off still fits stored records such as the digits of pi that get passed from person to person because every cut-off digit stays a true digit and a later reader can round correctly from cut-off digits (see [cutting-findings.md](cutting-findings.md) in this folder for the test of 200000 numbers). Inside a calculation rounding to the nearest value plus a bigger container for sums is what keeps the error small.
