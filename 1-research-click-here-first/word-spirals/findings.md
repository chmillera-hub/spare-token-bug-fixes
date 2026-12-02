# Words hidden in spirals and shuffled grids

> **About this page:** One AI model (Claude) wrote this page on 1 December 2026 from a back and forth chat with the author of this repository. The questions are the author's questions with the wording tidied and the answers are the chatbot's answers shortened. Every count on this page was measured with the final word list with the program in this folder (program.html) or with the search program in the folder boring-things/research-program-files/word-spirals-scripts and the record grids and the final word list sit beside the search program. The names that were left out of the word list were picked by hand after a check against two public dictionary lists so a different reviewer could draw a few lines differently. No other person has reviewed the page yet.

## How are the grids built?

Every grid is a square of letters with an odd side (15 by 15 and 21 by 21 and 31 by 31 and 41 by 41) and words are read in straight lines in all 8 directions.

- An alphabet spiral puts a chosen letter in the center square and runs the alphabet outward in a square spiral (right then up then left then down with longer and longer runs) and starts over at A after Z.
- A shuffled letter grid uses exactly the same letters as the alphabet spiral that starts at A and mixes them into random squares so every letter keeps the same count (every letter from A to Z appears the same number of times give or take one because the number of squares does not split evenly by 26).
- A number code spiral runs the numbers 0 through 9 outward in the same square spiral and reads each number as a letter by the shape of the number: 0 is O and 1 is I or L and 2 is N and 3 is M and 4 is A or R and 5 is S and 6 is G and 7 is T and 8 is B and 9 is P.
- A shuffled number grid uses exactly the same numbers as the number code spiral that starts at 0 and mixes them into random squares.

## Which words count?

A word counts when the word sits among the 10000 most common English words in the free word frequency list called wordfreq and passes every filter below which leaves 8483 words (8139 of them with 4 or more letters).

- Crude words and sexual words and the names of specific medications and numbing substances are left out so the program suits general audiences.
- Three-letter words must sit in a public dictionary word list printed in 1934 so short forms such as abc and omg are left out.
- Words of 4 or more letters were checked against that same list and a second public dictionary list and every word missing from both lists or found only with a capital letter was reviewed by hand.
- One-letter and two-letter words are taken only from a short list of everyday words (a and i and am and an and as and at and be and by and do and go and he and hi and if and in and is and it and me and my and no and of and oh and on and or and ox and so and to and up and us and we).
- Names of people and places and brands and abbreviations (such as asap and nasa and aka) and words written without their apostrophe (such as dont and cant) are left out so the list works like a Scrabble dictionary limited to common words. The common word list holds those entries because the list counts how often each string of letters gets written and the count cannot tell a full word apart from a name or an abbreviation (asap showed up on the center row of a number spiral and led to this filter).

The number code can write 634 of the 8483 words and those 634 words make 624 different strings of numbers because some strings spell more than one word (such as print and paint).

## Can two words share a square?

The program offers both rules and opens with "No sharing" because words piled on the same squares made the pictures too crowded to read.

- With sharing allowed every word lights up once at the copy closest to the center square.
- With no sharing every square can belong to only one word: the program picks the longest words first (because long words are the rarest) and among words of the same length the copy closest to the center square and then the most common word and a word whose closest copy runs into a taken square moves to the next closest copy that is still free.
- Shuffled letters number 1 at 41 by 41 holds 207 words on 436 squares with sharing allowed and 130 words on 387 squares with no sharing so the no sharing rule drops 77 words (about 37%) while the lit area shrinks by only 49 squares because most of the dropped words were sitting on squares that other words already covered.
- Sharing lets one line hold many words at once: in the number code spiral with 0 in the center square at 15 by 15 one diagonal of five squares (5 9 1 1 7) spells split and lips and lip and lit and it and i because each 1 can read as I or L.
- Searching all 8 directions turns many lines into two words read forward and backward on the same squares (top and pot and tip and pit and tap and pat and on and no in that same spiral).

## How do the spirals compare with shuffled grids?

Shuffled grids light up more squares than any alphabet spiral and the gap grows with the grid. Each line below gives the squares lit with no sharing for words of any length and then for words of 4 or more letters (shuffle averages over 20 shuffles at 15 and 21 and over 5 shuffles at 31 and 41 and the best spiral out of all 26 center letters).

- 15 by 15: shuffles averaged 77 and 9 squares while the best spirals lit 73 (Y in the center) and 16 (T in the center).
- 21 by 21: shuffles averaged 142 and 21 squares while the best spirals lit 108 and 20.
- 31 by 31: shuffles averaged 261 and 55 squares while the best spirals lit 133 and 24.
- 41 by 41: shuffles averaged 400 and 84 squares while the best spirals lit 140 and 24.

The spirals stop gaining words as the grid grows because far from the center a long line that crosses the rings of the spiral steps through the alphabet by jumps that grow by 8 from one ring to the next and among the common words of 4 or more letters only navy fits that pattern (N to A is a jump of 13 and A to V is a jump of 21 and V to Y is a jump of 3 and 13 then 21 then 29 match after removing full runs of 26). A shuffled grid keeps gaining words as it grows because every new line is a fresh random string of letters.

In the number code spiral at 15 by 15 the center number 4 lights the most squares for words of any length (83) and the center number 9 lights the most for words of 4 or more letters (14) while shuffled number grids averaged 123 and 44 squares. The number code letters pack much tighter than the full alphabet because only 12 letters are used and two of the numbers can each read as two letters.

## What are the records when a computer search may place the letters anywhere?

The search keeps the letter counts equal (exactly the letters of a shuffled grid) and moves the letters around to light up as many squares as possible under the no sharing rule. Each record below is the best grid the search reached in its time limit so a longer search could beat any of these numbers and each one is a record found so far and not a proven maximum.

Records with the full alphabet for words of any length:

- 15 by 15: 203 of 225 squares lit (90.2%) with 53 words against a shuffle average of 77.
- 21 by 21: 382 of 441 squares lit (86.6%) with 100 words against a shuffle average of 142.
- 31 by 31: 789 of 961 squares lit (82.1%) with 200 words against a shuffle average of 261.
- 41 by 41: 1306 of 1681 squares lit (77.7%) with 337 words against a shuffle average of 400.

Records with the full alphabet for words of 4 or more letters:

- 15 by 15: 193 of 225 squares lit (85.8%) with 42 words against a shuffle average of 9.
- 21 by 21: 360 of 441 squares lit (81.6%) with 78 words against a shuffle average of 21.
- 31 by 31: 738 of 961 squares lit (76.8%) with 158 words against a shuffle average of 55.
- 41 by 41: 1201 of 1681 squares lit (71.4%) with 259 words against a shuffle average of 84.

Records with the number code letters for words of any length:

- 15 by 15: all 225 squares lit (100%) with 63 words against a shuffle average of 123 so every square of the grid belongs to a word.
- 21 by 21: 405 of 441 squares lit (91.8%) with 108 words against a shuffle average of 211.
- 31 by 31: 782 of 961 squares lit (81.4%) with 194 words against a shuffle average of 392.
- 41 by 41: 1206 of 1681 squares lit (71.7%) with 283 words against a shuffle average of 568.

Records with the number code letters for words of 4 or more letters:

- 15 by 15: 215 of 225 squares lit (95.6%) with 44 words against a shuffle average of 44.
- 21 by 21: 386 of 441 squares lit (87.5%) with 81 words against a shuffle average of 85.
- 31 by 31: 738 of 961 squares lit (76.8%) with 152 words against a shuffle average of 192.
- 41 by 41: 1168 of 1681 squares lit (69.5%) with 233 words against a shuffle average of 327.

## Why do the records drop as the grids grow?

- Each word lights up only once so a big grid runs short of words for its rare letters: in the 41 by 41 grid every letter appears 64 or 65 times while the word list holds only 65 words with a Z and 85 words with a Q and 99 words with a J and 177 words with an X so many squares holding those letters stay dark.
- The number code letters run short even sooner because only 624 different strings of numbers spell words and the 41 by 41 record already uses 283 of those strings.
- The search had less time for each square in the bigger grids: the full alphabet search tried about 4.4 million swaps on the 15 by 15 grid for words of any length and about 1.4 million swaps on the 41 by 41 grid which holds over seven times as many squares.

## How does the search work?

The search starts from a random shuffle and swaps two squares at a time and keeps a swap whenever the count of lit squares goes up and sometimes keeps a swap that lowers the count (more often early on and less often near the end) so the search can climb out of dead ends. Most swaps pick a dark square first because a dark square is where a new word could go. The search scores every grid with exactly the same rule as the program (longest words first and then the copy closest to the center and then the most common word) and the program's own count matched the search's count on every record grid. The full alphabet searches ran for 150 and 240 and 420 and 600 seconds on the four grid sizes and the number code searches ran for 150 and 240 and 300 and 420 seconds.

## What can a visitor do in the program?

The program draws two copies of the same grid side by side (words of any length on the left and words of 4 or more letters on the right) and every word gets its own colored outline with a matching colored dot on its word button. Tapping a word button shows that word alone. The panel titles show the count of words and squares lit and the percent of the grid. The spiral kinds draw a faint line along the order the spiral was filled and switch between a plain and a gray background each time the spiral starts over (at every A in the alphabet spiral and at every 0 in the number code spiral). The number grids open with the letter forms showing and a square inside a word shows the letter that word needs while a square outside every word shows I for 1 and A for 4. The kinds "Best arrangement" and "Best number arrangement" show the record grids above.

Play it at https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/word-spirals/program.html
