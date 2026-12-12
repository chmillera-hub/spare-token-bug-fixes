# Tricks that keep formulas from breaking when every variable stays positive

> **About this page:** One AI model (Claude) wrote this page on 12 December 2026 after the author of this repository asked which changes keep equations away from division by zero and other undefined values such as adding 1 beneath a division or inside a natural logarithm when the variables can only be positive. The author then asked the same question for variables that can be negative as well as positive and asked about a tiny epsilon in place of the 1 and about the softened inverse 1 ÷ √(x² + ε²).and asked about a tiny epsilon in place of the 1 and about square roots under a division. The page lists well known techniques and needed no program. No other person has reviewed the page.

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

## Using a tiny epsilon instead of 1

The author suggested a tiny number called epsilon in place of the 1. No smallest epsilon exists because between zero and any positive number sits a smaller positive number so any positive epsilon avoids the singularity and the choice depends on the problem.

- **Division for either sign:** 1 ÷ (x² + ε²) never divides by zero because the bottom stays at ε² or more.
- **Division that keeps the sign:** x ÷ (x² + ε²) matches 1 ÷ x almost exactly once x sits a few epsilons away from zero and peaks at 1 ÷ (2ε) when x = ε.
- **Logarithms:** ½ × ln(x² + ε²) matches ln |x| away from zero and bottoms out at ln ε instead of plunging to minus infinity.
- **Absolute value:** √(x² + ε²) differs from |x| by at most ε and stays above zero.
- **Why x + ε alone fails:** x + ε equals zero when x equals −ε so the square inside x² + ε² is what blocks every negative value.
- **Choosing epsilon:** a smaller epsilon matches the original formula more closely but makes a taller spike near zero (an epsilon of one millionth lets x ÷ (x² + ε²) reach five hundred thousand) while a larger epsilon keeps the spike low but blurs the formula around zero. A common choice sizes epsilon to the smallest difference that matters in the problem such as the precision of a measurement.
- **Computer limits:** an ordinary computer number cannot store a positive value below about 5 × 10^(−324) and dividing 1 by anything below about 5.6 × 10^(−309) overflows to infinity. Programs often pick an epsilon near 10^(−12) because that sits safely above the computer rounding size of about 2 × 10^(−16).

## Square roots under a division

The author asked about 1 ÷ √(1 + x) in place of 1 ÷ x.

- **For positive x:** 1 ÷ √(1 + x) never divides by zero and equals 1 at x = 0. Far from zero the curve shrinks like 1 ÷ √x which fades more slowly than 1 ÷ x.
- **For negative x:** 1 ÷ √(1 + x) breaks at x = −1 because the bottom reaches zero and breaks below −1 because the square root of a negative number is not a real number. So this version helps only when x stays above −1.
- **The version that works for every real x:** 1 ÷ √(x² + ε²) never breaks because x² + ε² stays positive. Far from zero this version matches 1 ÷ |x| closely and near zero the curve flattens into a rounded top of height 1 ÷ ε.
- **Where the rounded version appears:** computer simulations of stars and galaxies replace the pull 1 ÷ distance with 1 ÷ √(distance² + ε²) so two stars that pass very close together do not fling each other off at infinite speed.

## A tiny epsilon in place of the 1

The author suggested a tiny positive number called epsilon in place of the 1. Any positive epsilon avoids the singularity because no smallest positive number exists which means epsilon gets chosen to suit the problem rather than found.

- **Division:** 1 ÷ (x² + ε²) never divides by zero because the bottom stays at ε² or more.
- **Division that keeps the sign:** x ÷ (x² + ε²) matches 1 ÷ x almost exactly once x sits a few epsilons away from zero and peaks at 1 ÷ (2ε) when x = ε.
- **Logarithms:** ½ × ln(x² + ε²) matches ln |x| away from zero and bottoms out at ln ε instead of plunging toward minus infinity.
- **Absolute value:** √(x² + ε²) differs from |x| by at most ε and stays above zero.
- **Why x + ε fails for negative numbers:** x + ε equals zero when x equals −ε so the square inside x² + ε² is what blocks every negative value.
- **Choosing epsilon:** a smaller epsilon matches the original formula more closely but raises the spike near zero because the peak grows like 1 ÷ ε. A common choice sizes epsilon to the smallest difference that matters such as the precision of a measurement.
- **Computer limits:** an ordinary computer number cannot store a positive value below about 5 × 10^(−324) and dividing 1 by anything below about 5.6 × 10^(−309) overflows to infinity. Programs often use an epsilon near 10^(−12) because that size sits between the computer's rounding size of about 2 × 10^(−16) and everyday measurement sizes.

## The softened inverse 1 ÷ √(x² + ε²)

The author asked about 1 ÷ (1 + x²)^(1/2) and the epsilon version 1 ÷ (x² + ε²)^(1/2) in place of 1 ÷ x.

- **Distance to a hovering point:** √(x² + ε²) is the straight-line distance from the spot x on a number line to a point floating at height ε above zero. That distance never reaches zero because the floating point sits off the line so 1 ÷ √(x² + ε²) never divides by zero.
- **Matching 1 ÷ |x| far away:** once x sits many epsilons from zero the ε² barely changes the square root so the softened inverse matches 1 ÷ |x|. Near zero the softened inverse levels off at a peak of 1 ÷ ε instead of shooting to infinity.
- **The sign:** the softened inverse gives the same value for x and −x so the softened inverse copies 1 ÷ |x| rather than 1 ÷ x. Multiplying by x gives x ÷ √(x² + ε²) which keeps the sign and runs smoothly between −1 and 1.
- **Physics simulations:** programs that follow stars and galaxies under gravity use the softened inverse for the pull between two stars. A plain 1 ÷ distance would send two stars that pass very close into an infinite pull and wreck the simulation so a small softening length plays the role of epsilon.
- **Angles:** 1 ÷ √(1 + x²) equals the cosine of the angle whose tangent is x. So the softened inverse with epsilon equal to 1 measures how flat a line of slope x lies.
- **A logarithm safe for every real number:** the area under 1 ÷ √(1 + x²) from 0 to x equals ln(x + √(1 + x²)). That logarithm accepts every real x because x + √(1 + x²) stays positive even for negative x. The logarithm also keeps the sign of x and grows like ln(2x) far from zero.

## The cost of each trick

Each shift produces a different function so ln(1 + x) differs from ln x and the difference matters most for small x. When the exact original formula matters the safer path keeps the original formula and checks the inputs first so the formula only runs where the original stays defined.
