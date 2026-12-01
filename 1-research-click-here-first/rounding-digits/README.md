# Rounding digits

This folder holds questions and answers about shortening a number by cutting off the extra digits or by rounding the last digit. The author of this repository asked the questions and an AI model (Claude) ran the tests and wrote the pages on 1 December 2026 and no other person has rechecked the pages.

- [cutting-findings.md](cutting-findings.md) compares cutting off digits with rounding: cut-off digits always stay true digits of the original number and a later reader can still round correctly from them (0 misses in 200000 tests) while rounding an already rounded number missed about 2 times in 100 and a retold chain turns ln 2 = 0.69314718 into 0.6932 when the correct four place value is 0.6931 and a stock index that was cut off after every trade fell to less than half the true value.
- [halves-findings.md](halves-findings.md) measures the lean that builds up when exact halves always round up or always round down (one twentieth of a step per rounding when one digit gets dropped) and shows how sending each exact half to the even neighbor removes the lean.
- [network-findings.md](network-findings.md) explains how neural networks round numbers stored with only about 3 significant digits and how the people who build the networks keep rounding errors from piling up (a 32-bit running total and a 32-bit master copy of every weight and random rounding) with test results.

The checking programs sit in the folder boring-things/research-program-files/rounding-digits-scripts.
