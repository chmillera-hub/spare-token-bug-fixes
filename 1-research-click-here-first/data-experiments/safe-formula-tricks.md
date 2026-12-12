# Tricks that keep formulas from breaking when every variable stays positive

> **About this page:** One AI model (Claude) wrote this page on 12 December 2026 after the author of this repository asked which changes keep equations away from division by zero and other undefined values such as adding 1 beneath a division or inside a natural logarithm when the variables can only be positive. The author then asked the same question for variables that can be negative as well as positive and asked about a tiny epsilon in place of the 1 and about square roots under a division such as 1 ÷ √(x² + ε²) and then about choosing a balanced epsilon and about graphs of the epsilon curves on both sides of zero and about placing epsilon outside the square root. The page lists well known techniques and the epsilon numbers were checked with the program epsilon_checks.py in the folder boring-things/research-program-files/data-experiments-scripts with the printed results beside the program. No other person has reviewed the page.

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
- **Distance to a hovering point:** √(x² + ε²) is the straight-line distance from the spot x on a number line to a point floating at height ε above zero. That distance never reaches zero because the floating point sits off the line so 1 ÷ √(x² + ε²) never divides by zero.
- **The sign:** the rounded version gives the same value for x and −x so the rounded version copies 1 ÷ |x| rather than 1 ÷ x. Multiplying by x gives x ÷ √(x² + ε²) which keeps the sign and runs smoothly between −1 and 1.
- **Angles:** 1 ÷ √(1 + x²) equals the cosine of the angle whose tangent is x. So the rounded version with epsilon equal to 1 measures how flat a line of slope x lies.
- **A logarithm safe for every real number:** the area under 1 ÷ √(1 + x²) from 0 to x equals ln(x + √(1 + x²)). That logarithm accepts every real x because x + √(1 + x²) stays positive even for negative x. The logarithm also keeps the sign of x and grows like ln(2x) far from zero.

## Choosing a balanced epsilon

The author asked where the balance sits between an epsilon small enough to leave most numbers alone and an epsilon large enough to keep the spike near zero from growing enormous. The balance depends on the size of the numbers that matter so the most useful rule ties epsilon to the smallest distance from zero that still matters (called x_min here).

- **Epsilon equal to x_min:** the rounded formula 1 ÷ √(x² + ε²) misses 1 ÷ |x| by 29 percent at x_min so the formula is too blurred where the answer matters.
- **Epsilon equal to one tenth of x_min:** the miss at x_min shrinks to 0.5 percent and the peak at zero stays only ten times bigger than 1 ÷ x_min. This is the best general rule found here.
- **Epsilon equal to one hundredth of x_min:** the miss shrinks to 0.005 percent but the peak grows another ten times taller.
- **A unit-free version:** dividing x by its typical size s and then using epsilon = 0.1 gives 1 ÷ √(x² + (s ÷ 10)²) which works the same in meters or millimeters because the ratio decides everything.
- **Why a plus one often feels right:** counts and prices and ages are usually whole numbers bigger than 1 so a plus one is already a small fraction of almost every value and matches the one-tenth rule in those cases.

## Epsilon sizes on a computer

- **10^(−12) as a default:** on an ordinary 16-digit computer number epsilon = 10^(−12) left 1 ÷ √(x² + ε²) exactly equal to 1 ÷ x for every x of 0.0001 or bigger because ε² = 10^(−24) rounds away next to x². At x = 0.00001 the answer drifted in the 15th digit and at x = 0.00000001 the answer drifted by 5 parts in a billion. The peak at zero is 10^12 which the computer stores easily.
- **Why 10^(−15) is usually too small:** the rounding size for numbers near 1 is about 2 × 10^(−16) so an epsilon of 10^(−15) sits close to rounding noise and the spike of 10^15 can swamp any sum the spike feeds into.
- **Where infinity returns for the squared formula:** epsilon = 10^(−100) still gives a storable peak of 10^100 and epsilon = 10^(−154) is about the last fully safe size. At 10^(−160) the peak came out as 1.0000056 × 10^160 because ε² fell into a low-precision zone. At 10^(−162) and below ε² rounds to exactly zero so the formula divides by zero and returns infinity.
- **Common choices:** 16-digit programs often use epsilons from 10^(−12) to 10^(−8) where 10^(−8) is about the square root of the rounding size and is the usual choice for estimating slopes. Shorter 7-digit numbers in graphics and AI programs use epsilons near 10^(−8) to 10^(−5) because their rounding size is about 10^(−7).

## What the epsilon curves look like on both sides of zero

The numbers below were printed by the program epsilon_checks.py which lists every curve from x = −3 to x = 3.

- **The rounded version 1 ÷ √(x² + ε²):** each curve is a mirror-image hill that stays above zero on both sides with a peak of 1 ÷ ε at zero (10 for ε = 0.1 and 4 for ε = 0.25 and 2 for ε = 0.5 and 1 for ε = 1). This version copies 1 ÷ |x| and suits quantities where only the distance matters such as the pull between two stars.
- **The sign-keeping version x ÷ (x² + ε²):** each curve stays in the top-right and bottom-left quadrants like 1 ÷ x does but passes smoothly through the center point where x is 0 and the value is 0 instead of jumping from minus infinity to plus infinity. Each curve peaks at 1 ÷ (2ε) when x = ε and dips to the matching negative value when x = −ε. This version suits quantities where direction matters such as a push left versus a push right.
- **Faithfulness:** with ε = 0.1 both versions stay within about 1 percent of the original once x sits a full unit from zero on either side. With ε = 1 the curves still sit about 5 to 10 percent off the original at x = ±3.

## Epsilon outside the square root versus inside

The author asked whether epsilon belongs at the very end just before dividing which gives 1 ÷ (√(x²) + ε) = 1 ÷ (|x| + ε). Both placements avoid division by zero and both peak at 1 ÷ ε.

- **Accuracy away from zero:** at x = 10ε the outside version misses 1 ÷ |x| by 9.1 percent while the inside version 1 ÷ √(x² + ε²) misses by only 0.5 percent. At x = 100ε the outside version still misses by 1 percent while the inside version misses by 0.005 percent. The inside version wins because ε² gets swamped by x² much faster than ε gets swamped by |x|.
- **Smoothness:** the inside version makes a rounded hilltop while the outside version makes a sharp point at zero because |x| has a corner there. The sharp point matters when a later step needs the slope of the curve.
- **Simplicity:** the outside version is easier to write and reason about because the outside version is just the size of x plus a small number.
- **Squaring epsilon:** 1 ÷ √(x² + ε) with an unsquared epsilon also works but peaks at 1 ÷ √ε so ε = 10^(−12) unsquared behaves like ε = 10^(−6) squared. Squaring epsilon keeps epsilon on the same scale as x.
- **Huge inputs:** squaring x overflows once x passes about 10^154 so programs use the absolute value directly for the outside version and a built-in function usually called hypot for the inside version. The check program shows hypot handling x = 10^200 while plain squaring returns infinity.
- **Keeping the sign:** sign(x) ÷ (|x| + ε) keeps the sign but leaps from −1 ÷ ε to +1 ÷ ε at zero while x ÷ (x² + ε²) passes smoothly through zero.

## The cost of each trick

Each shift produces a different function so ln(1 + x) differs from ln x and the difference matters most for small x. When the exact original formula matters the safer path keeps the original formula and checks the inputs first so the formula only runs where the original stays defined.
