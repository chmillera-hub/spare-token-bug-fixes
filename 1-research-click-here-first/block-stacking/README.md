# Block stacking

This folder holds questions and answers about stacking blocks so the pile leans out past a table edge and a program that shows the stack holding or tipping. The author of this repository asked the questions and set the rules for the program and an AI model (Claude) wrote the program and the page on 29 and 30 November 2026 and no other person has rechecked the page.

- [stack-findings.md](stack-findings.md) compares the classic stack with steps 1 then 1/2 then 1/3 (reach grows forever and the stack can carry no extra weight) against steps 1 then 1/4 then 1/9 (reach stops near 1.645 units and the stack can carry weight) and gives the weight that breaks off each part of the stack for weights placed at different distances past the table edge and the seesaw rule for tipping the whole stack off the table.
- [stack-program.html](stack-program.html) is a program for a web browser with large buttons: pick a rule and a number of blocks and set a small weight or a resting block of any length on the top block and press Play to see whether the stack holds (Pause and Reset buttons and a fall that takes 5 seconds by default).

The program runs at this address: https://chmillera-hub.github.io/spare-token-bug-fixes/1-research-click-here-first/block-stacking/stack-program.html

The checking program sits in the folder boring-things/research-program-files/block-stacking-scripts.
