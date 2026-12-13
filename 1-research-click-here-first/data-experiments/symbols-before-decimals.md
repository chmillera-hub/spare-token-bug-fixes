# Symbols before decimals: why rounding in the middle of a calculation drifts and how fewer rounded steps fix it

> **About this page:** One AI model (Claude) wrote this page on 12 and 13 December 2026 after the author of this repository asked whether base 10 is a low-resolution way to describe the universe and asked for examples of staying in exact symbols until the last step and asked whether a calculation could be rearranged so each decimal gets used once instead of many times. The numbers were made with the program symbols_and_rounding.py in the folder boring-things/research-program-files/data-experiments-scripts with the printed results beside the program. The author's own write-up on the same ideas sits in the page ratio-locked-reality.md in the folder mobius-strip-picture-of-physics. No other person has reviewed the page.

## The short answer

- **Every decimal that stops misses numbers like √3 and π:** a stopping decimal is a fraction in disguise and no fraction equals √3 or π so the decimal lands beside the true value. Each added digit shrinks the miss about ten times so the miss never reaches zero.
- **No base fixes the problem:** every whole-number base writes √3 and π with endless digits. Changing the base changes which numbers look clean (base 3 writes 1/3 as 0.1 but writes 1/2 with endless digits). Base phi writes the golden ratio as 10 and still writes every whole number with finitely many digits.
- **Symbols work like an infinite-resolution base:** √3 and π and e and phi each count as one exact symbol and algebra combines them without blurring. The safest habit keeps symbols through every step and turns the final answer into decimals once at the end.
- **Fewer rounded steps means less error:** every rounded step adds a little error and some steps magnify the error so rewriting a calculation to use fewer rounded steps or steps that cannot magnify error gives more accurate answers.

## Decimal artifacts next to exact symbolic answers

- **Adding tenths:** 1/10 + 2/10 = 3/10 exactly while a computer gives 0.1 + 0.2 = 0.30000000000000004 because the computer stores numbers in base 2 where 1/10 has endless digits.
- **The sine of π:** sin π = 0 exactly while the computer gives 0.00000000000000012246 because π was cut off after 15 decimals.
- **Euler's equation:** e^(iπ) = −1 exactly while π rounded to 3.14159 gives −0.9999999999965 + 0.0000026536i.
- **The golden ratio's own rule:** phi² − phi − 1 = 0 exactly while phi rounded to 1.618 gives −0.000076 which makes phi look like it breaks its own rule.
- **Square roots that combine:** √2 × √8 = 4 exactly while the computer gives 4.000000000000001.
- **Silver ratio powers:** (1 + √2)^10 = 3363 + 2378√2 exactly and (1 + √2)^10 + (1 − √2)^10 = 6726 exactly while the decimal 6725.99985 hides why the value nearly lands on a whole number.
- **Squaring a rounded root:** (√3)^20 = 59049 exactly while 1.732^20 gives 59014.37 which is off by about 35 because the small miss in 1.732 was multiplied by itself 20 times.

## Rewriting calculations so fewer rounded steps can drift

- **Adding 0.1 ten million times:** ten million separate roundings give 999999.9998389754 while a careful summing method that tracks the leftover from each addition gives exactly 1000000 and the symbolic rewrite 0.1 × 10000000 is one step.
- **A polynomial near its root:** (x − 1)^10 at x = 1.01 equals 1 × 10^−20. The same polynomial multiplied out into 11 terms gives 0.000000000000011 which is about a million times too big because huge terms cancel and leave rounding noise. Nested evaluation that uses one multiply and one add per term still gives −0.00000000000000089. Keeping the factored form gives the right answer because only one subtraction happens.
- **The logarithm of 1 plus a tiny number:** computing 1 + 0.0000000001 first gives 1.0000000827 × 10^−10 which is wrong in the eighth digit while a one-step function that never forms 1 + x gives 9.9999999995 × 10^−11.
- **Compound growth:** (1 + 0.000000001) raised to the billionth power gives 2.71828205 which is wrong from the seventh digit while the same quantity through the one-step logarithm and one exponential gives 2.718281827.
- **The spread of four numbers near a billion:** the one-pass formula (average of the squares minus the square of the average) gives 0 while subtracting the average first gives the correct 22.5.
- **The quadratic formula with a tiny answer:** x² − 100000000x + 1 = 0 gives 0.00000000745 through the usual formula (wrong by 25 percent) while the rearranged form 2 ÷ (100000000 + √(100000000² − 4)) gives 0.00000001.

## General ways to collapse error sources

- Simplify with symbols before computing (√3 × √3 = 3) so risky decimals never enter.
- Compute each repeated quantity once and reuse the result so one rounding replaces many.
- Build powers with fewer multiplications (x^20 needs 5 multiplications instead of 19).
- Rearrange to avoid subtracting nearly equal numbers.
- Use one-step functions for tiny inputs instead of adding them to 1 first.
- Combine a multiply and an add into one rounding (most modern chips have an instruction for a × b + c with a single rounding).
- Delay division by putting fractions over one denominator so several roundings merge into one.

## Where research could still help

Programs already exist that rewrite formulas automatically to reduce rounding error (a research tool called Herbie searches algebraically equal forms of a formula) and computer algebra systems keep symbols exact until the final output. The open frontier is that the best rewrite depends on which inputs a formula will actually see and the space of equal forms of a large physics or engineering calculation is enormous. An AI that searches that space and checks each rewrite with a symbolic verifier could find rewrites no person has tried. Areas that run huge chains of rounded steps include long weather and climate simulations and orbit calculations over millions of years and large simulations of particles and fluids and the training of AI models themselves (which now often use very short numbers with only a few significant digits to save time and energy). Fewer or safer rounded steps in those chains could mean longer reliable forecasts and less wasted computing.
