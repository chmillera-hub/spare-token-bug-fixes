# Family tree of math: what produces what and which ideas hold the most connections

> **About this page:** One AI model (Claude) wrote this page and the app family-tree.html in this folder on 12 December 2026 after the author of this repository asked for a web of math operations beside the web of famous constants and for bridges such as primes and Fibonacci and Pascal's triangle and for an app that shows which ideas produce which other ideas with a big web where bigger circles have more connections and a ranking with a separate section for constants that have zero known ties. No other person has reviewed the page or the app.

## The short answer

- **Six roots produce almost everything:** counting and polynomial equations and circle turning e^(iθ) and endless processes and repeated rules and space and shape.
- **The app holds 72 items and 133 ties:** tapping an item shows what produced it and what it produces and what it relates to with the equation behind each tie. A path finder traces the shortest chain of ties between any two items and a big web draws every item as a circle sized by its number of connections.
- **The most connected item is e^x with 11 ties:** next is the factorial and Γ(s) with 9 and then e and π and ln x and primes and Pascal's triangle and space and shape with 8 each.
- **Six constants have zero known ties to any other constant:** gamma and zeta(3) and the Catalan constant and the chaos constant and the continued fraction constant and the Fibonacci reciprocal sum 3.359886. Their only lines are the recipes that define them or limits.
- **The two halves of math look alike:** in the constants web and in the operations web a hub built on e and steady circle turning holds almost everything while the outsiders grow from repeated rules.

## The web of operations

Fifteen operations tie together through known exact identities and e^x sits at the center the same way e sits at the center of the constants web (see the page constant-web.md in this folder).

- **The circle-turning and growth core:** e^x and ln x undo each other. Sine and cosine grow out of e^(ix). Calculus joins because e^x is its own slope and the area under 1/x is ln x.
- **The endless builders:** infinite sums build e^x and sine and ln x term by term. Infinite products tie to sine through sin x = x(1 − x²/π²)(1 − x²/4π²)… and to the zeta function through a product over all primes. Continued fractions tie to e and phi and √2 through their patterns. Nested roots tie to cosine because √(2 + √(2 + √2)) = 2cos(π/16).
- **Special functions built on the core:** the factorial or gamma function Γ(s) ties to sine through Γ(s) × Γ(1 − s) = π ÷ sin(πs). The zeta function ties to Γ(s) through a mirror equation. The polylogarithm holds the zeta function at x = 1. The product logarithm W undoes x × e^x and gives every settling power tower its value. The averaging limit AGM computes π and ln x fast. The hypergeometric family holds e^x and ln x and sine and the polylogarithm as special cases.
- **The outsiders built from repeated rules:** repeated maps such as x → r × x × (1 − x) (which produce the chaos constant) and runaway growth and the busy beaver and cell rules and the Collatz rule (halve an even number and triple an odd number and add 1). Collatz-style rules and some cell rules can imitate any computer program which ties them to the busy beaver.

## Number families as bridges

- **Primes:** the zeta function equals a product over primes and the chance that two random whole numbers share no prime factor is 6 ÷ π² = 0.6079. Prime averages follow ln x while finding primes one by one uses a crossing-out rule so primes bridge the smooth half and the rule-based half.
- **Fibonacci:** neighbor ratios settle on phi and the Fibonacci rule grows by the answers of x² = x + 1.
- **Pascal's triangle:** shallow diagonals add to Fibonacci and the entries are factorial ratios and the rows count the pieces of triangles and cubes in every dimension.
- **Bernoulli numbers:** they give π formulas for every even power sum and nothing for odd ones which is exactly why zeta(2) ties to π and zeta(3) stands alone.
- **Harmonic numbers:** 1 + 1/2 + … + 1/n minus ln n settles on gamma so even gamma's home reaches gamma only through a limit.

## Lonely constants born from connected functions

Gamma is minus the slope of the gamma function at 1 and zeta(3) is the polylogarithm of order 3 at 1 and the Catalan constant is the imaginary part of the polylogarithm of order 2 at i. A function can be fully tied to the web while some special values of that function still stand alone which suggests the loneliness sits in the points where functions get evaluated rather than in the functions.

## How to use the app

Open family-tree.html in a browser. Pinch or tap the plus and minus buttons to zoom the big web and tap a circle to light up its ties. The ranking lists every item from most ties to fewest with exact equations shown solid and limits or shared rules shown faded. The page hidden-pathways.md in this folder lists every hidden connection in words.
