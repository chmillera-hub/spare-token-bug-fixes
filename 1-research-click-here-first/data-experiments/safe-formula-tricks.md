# Tricks that keep formulas from breaking when every variable stays positive

> **About this page:** One AI model (Claude) wrote this page on 12 December 2026 after the author of this repository asked which changes keep equations away from division by zero and other undefined values such as adding 1 beneath a division or inside a natural logarithm when the variables can only be positive. The author then asked the same question for variables that can be negative as well as positive. The page lists well known techniques and needed no program. No other person has reviewed the page.

## The short answer

Every trick here keeps denominators and logarithm inputs safely above zero and keeps exponents from growing without limit. Each trick changes the formula a little so the trade is a small loss of exactness in exchange for a formula that never breaks.

## Shifting the danger point away

- **Plus one under a division:** 1 ÷ (1 + x) keeps the bottom at 1 or more so the value stays between 0 and 1 for every positive x.
- **Plus one inside a logarithm:** ln(1 + x) keeps the input at 1 or more so the output starts at 0 instead of plunging toward minus infinity near zero. The value of ln(1 + x) is almost exactly x when x is tiny so small values pass through nearly unchanged.
- **A chosen scale inside the shift:** ln(1 + x ÷ c) or 1 ÷ (c + x) with a chosen number c decides where the shift starts to matter because a plain plus one can swamp a variable measured in tiny units such as 0.001.

## Swapping a breaking function for a calm cousin

- **Arctangent instead of tangent:** the tangent shoots to infinity at quarter turns while the arctangent glides between 0 and a quarter turn for positive inputs.
- **Squares on the bottom:** 1 ÷ (1 + x²) stays between 0 and 1 and smooth everywhere which is why bell-like curves in physics and statistics use this shape.
- **A ratio of a sum:** x ÷ (x + y) stays between 0 and 1 and never divides by zero while at least one variable stays positive.
- **Sine of x divided by x:** the value approaches 1 as x shrinks toward zero so defining the value at zero as 1 fills the hole.
- **x to the power x:** the value approaches 1 as x shrinks toward zero so defining 0^0 as 1 fills that hole too.

## Taming growth that explodes

- **Logarithms of products:** ln(a × b) = ln a + ln b turns towering products into modest sums so a computer avoids overflowing.
- **The soft ramp:** ln(1 + e^x) behaves like x for big x and like a tiny positive number for very negative x so the soft ramp never reaches zero and never jumps.
- **Decay instead of growth:** e^(−x) stays between 0 and 1 for positive x which is why the endless tower of 1/e settles while the endless tower of e explodes.
- **Capped tower bases:** a tower base between e^(−e) and e^(1/e) guarantees an endless tower settles because those two numbers are the floor and the ceiling described on the page tower-findings.md in this folder.

## When variables can be negative as well as positive

The author pointed out that a plain plus one fails once a variable can go negative because 1 + x equals zero when x is −1. The fix is building every denominator and every logarithm input from pieces that can never drop below zero such as squares and exponentials and then adding a positive number.

- **Squares on the bottom:** 1 ÷ (1 + x²) never divides by zero for any real x because x² is never negative so the bottom stays at 1 or more.
- **Keeping the sign with a square on the bottom:** x ÷ (x² + c) with a small positive c behaves like 1 ÷ x far from zero but passes smoothly through zero instead of blowing up. The sign of the answer still follows the sign of x.
- **Squeezing any number into a safe range:** x ÷ (1 + |x|) and x ÷ √(1 + x²) send every real number into the range between −1 and 1 so nothing downstream ever sees an infinite input.
- **Exponentials on the bottom:** 1 ÷ (1 + e^(−x)) never divides by zero because e^(−x) stays positive for every real x. That S-shaped curve runs between 0 and 1 for all inputs.
- **Logarithms for any real input:** ln(1 + x²) accepts every real x because 1 + x² stays at 1 or more. A version that keeps the sign is sign(x) × ln(1 + |x|) which acts like x near zero and like a logarithm far from zero on both sides.
- **A smooth absolute value:** √(x² + c) with a small positive c stays above zero and has no sharp corner at zero so the smooth absolute value can sit safely under a division or inside a logarithm.
- **Square roots for any real input:** √(1 + x²) accepts every real x for the same reason as ln(1 + x²).
- **Allowing imaginary numbers:** if imaginary numbers are welcome then the logarithm of a negative number is defined because ln(−a) = ln a + iπ for positive a. The square root of a negative number is defined too because √(−a) = i√a. Division by zero stays undefined even with imaginary numbers so the square or exponential tricks still apply there.

The universal recipe is a positive constant plus a square or an exponential or an absolute value because each of those three pieces stays at zero or above for every real input. The cost is that a square throws away the sign so the formulas above that keep the sign multiply by x or by sign(x) afterward.

## The cost of each trick

Each shift produces a different function so ln(1 + x) differs from ln x and the difference matters most for small x. When the exact original formula matters the safer path keeps the original formula and checks the inputs first so the formula only runs where the original stays defined.
