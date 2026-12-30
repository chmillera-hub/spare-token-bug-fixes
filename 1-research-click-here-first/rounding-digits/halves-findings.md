# Questions about which way to round an exact half

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program halves_checks.py in the folder boring-things/research-program-files/rounding-digits-scripts and the printed results sit beside the program. The facts about rounding are standard and the page claims no new result. The names of rounding rules used by computer chips and by people who keep money records are stated from memory. No other person has reviewed the page yet.

## Does rounding every exact half up build an error?

Always rounding exact halves up builds a steady upward lean and always rounding halves down builds a steady downward lean because each exact half gets pushed the same way every time. The lean only comes from the exact-half cases so the size of the lean depends on how often exact halves show up.

## How big does the lean get?

- When a number loses one digit such as 4.35 shortened to one decimal place the dropped digit is a 5 about 1 time in 10 and each of those halves pushes the result up by half a step. So the average push is one twentieth of a step per rounding.
- The program rounded one million numbers with two decimal places to one decimal place. Against the exact total of 4996032.32 the halves-up total drifted +4969.78 and the halves-down total drifted −5010.42 and the total with halves sent to the even neighbor drifted only −13.62. Cutting off drifted −45008.92 which is about nine times the halves-up lean.
- With twelve decimal places no exact half ever showed up so halves up and halves down and halves to the even neighbor gave the identical drift of −39.23 over one million roundings. The −39.23 is the random up and down error that mostly cancels.

## What kind of error is the lean?

The lean is a bias which means a push in one fixed direction that grows in step with the number of roundings. The random part of rounding error grows only roughly like the square root of the number of roundings. With one dropped digit the average push is 0.05 steps and the random wobble of a single rounding is about 0.287 steps so the lean overtakes the random part after about 33 roundings. After one million roundings the lean adds up to about 50000 steps while the random part is only about 287 steps.

## Where does the lean show up in real life?

- Prices in cents rounded to the dime or the dollar end in 5 often enough that halves up pushes the totals up.
- A score of 89.5 rounded to 90 moves every score that sits exactly on a half mark upward and lifts the average score.
- Measurements recorded to half units such as a temperature of 20.5 degrees are full of exact halves.

## How does sending halves to the even neighbor fix the lean?

The even rule sends each exact half to the neighbor that ends in an even digit so 2.5 goes down to 2 and 3.5 goes up to 4 and the halves split about evenly between up and down. Computer chips that follow the common standard for numbers with a decimal point use the even rule by default and people who keep money records often call the even rule banker's rounding. The one quirk is that rounded halves always land on even numbers so rounded data ends in even digits slightly more often than in odd digits. Flipping a fair coin for each exact half avoids even that pattern while still cancelling the lean on average.
