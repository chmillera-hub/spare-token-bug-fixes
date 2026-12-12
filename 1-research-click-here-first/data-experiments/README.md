# Data experiments

This folder holds small number experiments such as comparisons and counts built on top of well-known facts whose results a quick search does not turn up. Some results may look meaningful and some may be nothing more than random chance but either way the results save the next curious person a few minutes of running the same experiment. The author of this repository asked the questions and an AI model (Claude) wrote the programs and the pages and no other person has rechecked the pages.

- [letter-frequency.md](letter-frequency.md) compares the order of English letters from most common to least common with plain ABC order (the letters move 182 spots in total and H and X and Z never move while B and T trade places 18 spots apart) and compares the order from counting running text with the order from counting dictionary words (only 56 spots apart which no random shuffle in 200 thousand tries matched).
- [tower-findings.md](tower-findings.md) follows towers of powers whose base and height share the same number (n copies of n ÷ (n − 1) slide toward 1 while adding 0.444668 to the base makes every tower from height 6 upward explode after a stall near e) and measures an averaged recipe for the natural logarithm that is correct to nine decimals and compares inner and outer shapes around a circle (misses settle into a two to one ratio) and around a ball (a ratio near 1.8).

The programs sit in the folder boring-things/research-program-files/data-experiments-scripts.
