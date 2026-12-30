# Questions about cutting off digits against rounding

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. The numbers are measurements from the program cutting_checks.py in the folder boring-things/research-program-files/rounding-digits-scripts and the printed results sit beside the program. The facts about rounding are standard and the page claims no new result. The figures about the Vancouver Stock Exchange index come from published accounts found by a web search and were not computed. The idea that cut-off digits are safer to pass along is the author's idea and the advice in the last part is the chatbot's opinion. No other person has reviewed the page yet.

## Is it safer to cut off digits than to round?

For a number that gets written down and passed along the author's idea holds up. Cutting off keeps every shown digit a true digit of the original number so a reader can trust the shown digits as the start of the full sequence. Rounding can change the last digit and sometimes a whole chain of digits so a rounded number can stop matching the original.

- Pi starts 3.14159265 so cutting off at four decimal places gives 3.1415 and every digit there is a digit of pi. Rounding gives 3.1416 and the final 6 sits where pi has a 5.
- A cut-off number tells a reader where the true value sits: 3.1415 cut off means the true value lies from 3.1415 up to just under 3.1416.
- Cutting off in two steps gives the same result as cutting off once because 2.445 cut to 2.44 and then to 2.4 matches 2.445 cut straight to 2.4.
- One rounding can change every digit because 2.99996 rounded to three decimal places becomes 3.000 while cutting off at four places keeps 2.9999.
- Rounding in two steps can give a different answer than rounding once. With halves rounded up 2.445 rounds to 2.45 and then to 2.5 while 2.445 rounded straight to one decimal place gives 2.4.

## What happens when people retell a rounded number again and again?

The author pictured a chain where one person reads pi as 3.14159... and the next person rounds the number to 3.1416 and the next person rounds again to 3.142 and starts telling others that pi is 3.142. Each step in the pi chain happens to be a correct rounding of pi because rounding pi straight to three decimal places also gives 3.142. The damage happens when the label "rounded" falls off along the way: a listener who hears "pi is 3.142" and treats the digits as cut off will believe pi sits from 3.142 up to 3.143 and the real pi at 3.14159 sits outside that whole range.

A retold chain can also produce a rounded number that is simply wrong. The natural log of 2 (the power that e must be raised to so the result equals 2) starts 0.69314718.

- Rounding in steps from eight decimal places goes 0.6931472 then 0.693147 then 0.69315 then 0.6932.
- Rounding straight from the original to four places gives 0.6931 because the digits after 0.6931 are 4718 which is less than half a step.
- The 5 in 0.69315 was created by an earlier rounding and the false 5 then pushed the next rounding up.
- Pi and e and the square root of 2 and the golden ratio made it through the same chain from eight decimal places down to one decimal place with no mistake.

The three dots in 3.14159... signal that the digits were cut off and that the sequence continues. The signal only works when the dots are saved for cut-off digits because writing 3.1416... after rounding tells the reader that every shown digit is a true digit of pi.

## Can a later reader still round correctly from cut-off digits?

A later reader can always round correctly from cut-off digits when halves round up. The true value sits inside a known step just above the cut-off digits and no rounding boundary can fall inside that step because every rounding boundary lands exactly on the grid of the cut-off digits. A rounded number lacks that guarantee because a reader cannot tell whether the original sat above or below the shown digits.

The program tested 200000 random numbers with 20 decimal places. Each test shortened a number to between 2 and 8 places and then rounded again to fewer places:

- Rounding from cut-off digits matched rounding from the full original every time (0 misses).
- Rounding from already rounded digits missed 3900 times which is about 2 in 100.

## What is the cost of cutting off?

Cutting off always pushes a positive number down so the small errors pile up in one direction while rounding errors go up about as often as down and mostly cancel.

- In January 1982 a stock index at the Vancouver Stock Exchange started at 1000. After each trade the new value was cut off to three decimal places and the index changed about 3000 times a day. When people corrected the error in late November 1983 the index rose from 524.811 to 1098.892 which means the cutting off had wiped out more than half the true value.
- The program ran 600000 small random changes on a number starting at 1000 and shortened the number to three decimal places after every change. The exact value ended at 922.96 and the rounded version ended at 922.781 and the cut-off version ended at 653.955 because each cut threw away about half a thousandth on average.

A cut-off number can also sit almost a full step below the true value: 1.9999 cut off to no decimal places gives 1 while rounding gives 2.

## Is there a catch with cutting off?

Cutting off only gives true digits when the digits being cut are exact. Suppose a calculation gives 1.9999999 when the true answer is 2.0000001. Cutting off gives 1.9999 which is not the start of 2.0000. So a number that sits very close to a digit boundary needs many extra digits of work before anyone can be sure of the cut-off digits.

## Which is better: rounding or cutting off?

The chatbot's opinion is to cut off to keep and to round to show. A stored number needs every digit to be true so later people can work from the digits and a final answer needs to sit as close as possible to the true value for the one person reading the answer.

- Keep the full number or a long cut-off copy with three dots as the record.
- Never feed a shortened number back into the next calculation because that step is what wrecked the Vancouver index.
- Round only at the last moment for the person reading and label the number as rounded so nobody mistakes the digits for true digits.
- When an error in one direction could hurt someone shorten toward the safe side: a posted weight limit for a bridge gets shortened downward so the sign never claims more than the bridge can hold and the fuel for a trip gets pushed upward so a driver never runs out of fuel partway.
