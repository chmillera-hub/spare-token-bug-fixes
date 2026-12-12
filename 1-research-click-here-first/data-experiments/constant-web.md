# A web of famous constants: which constants are tied together and which stand alone

> **About this page:** One AI model (Claude) wrote this page on 12 December 2026 after the author of this repository asked whether transcendental or irrational constants are algebraically independent and which famous constants have no known equation tying them to any other constant. The author asked for a table with a blue row of tied constants and a red row of untied constants under each constant and for a web diagram with a count of connections under each circle. The drawing sits in the file constant-web.html in this folder. No other person has reviewed the page.

## The short answer

- **Being transcendental does not make numbers independent:** e and e² are both transcendental but the equation y − x² = 0 ties them together because e² is e times e.
- **Ten famous constants form one connected web:** e and π and i and phi and √2 and ln 2 and omega and i^i and e^π and zeta(2) all link through known equations and nearly every link runs through e^(iπ) = −1 which describes steady turning around a circle.
- **Five famous constants stand alone:** gamma and zeta(3) and the Catalan constant and the chaos constant and the continued fraction constant have no known closed equation tying them to the web or to each other.
- **Sine and cosine add no new links:** cosine equals (e^(ix) + e^(−ix)) ÷ 2 so any tie made through cosine is already a tie through e and i.

## What algebraic independence means

A set of numbers is algebraically independent when no equation built from those numbers with whole-number coefficients (such as 3x²y − 5y + 7 = 0) holds true unless every coefficient is zero. In plain words no amount of adding and multiplying the numbers in whole-number amounts ever cancels out to exactly zero.

- **Easy dependent pairs:** e and e² are tied by y − x² = 0 and π and 2π are tied by y − 2x = 0 and √2 and √8 are tied by y − 2x = 0 because √8 is exactly 2√2.
- **Algebraic numbers never count:** i solves x² + 1 = 0 and phi solves x² − x − 1 = 0 and √2 solves x² − 2 = 0 so a set holding any of these numbers is never algebraically independent.
- **Proven independence:** if algebraic numbers cannot be tied together by whole-number sums then the powers of e built from those numbers are algebraically independent (so e and e^√2 are independent). π and e^π were proven algebraically independent in the 1990s.
- **Omega is transcendental:** if omega were algebraic then the rule above would make e^(−omega) transcendental but e^(−omega) equals omega so that would contradict itself.
- **Still open:** nobody has proven whether π and e are algebraically independent and nobody has even proven whether π + e is irrational. Nobody has proven gamma irrational. A famous unproven claim about exponentials (called Schanuel's conjecture by mathematicians) would settle many of these questions at once.

## Why Euler's equation does not make e and π algebraically dependent

The equation e^(iπ) = −1 raises e to a power that contains π. Algebraic independence only checks equations built by adding and multiplying so raising to a power that holds another constant falls outside those rules. So e and π could still be algebraically independent even though e^(iπ) = −1 ties them through powers.

## The constants and their ties

Each constant lists the constants tied to it by a known equation (blue in the drawing) and the constants with no known tie to it (red in the drawing). The count in brackets is the number of blue ties.

- **e = 2.718282 (8 ties):** tied to π and i and ln 2 and omega and phi and √2 and i^i and e^π through e^(iπ) = −1 and e^(ln 2) = 2 and omega × e^omega = 1 and phi = e^(iπ/5) + e^(−iπ/5) and √2 = e^(iπ/4) + e^(−iπ/4). No known tie to zeta(2) or gamma or zeta(3) or the Catalan constant or the chaos constant or the continued fraction constant.
- **π = 3.141593 (7 ties):** tied to e and i and phi and √2 and zeta(2) and i^i and e^π through e^(iπ) = −1 and phi = 2cos(π/5) and √2 = 2cos(π/4) and zeta(2) = π²/6 and i^i = e^(−π/2). No known tie to ln 2 or omega or the five lone constants.
- **i (6 ties):** tied to e and π and √2 and phi and i^i and e^π through i² = −1 and e^(iπ) = −1 and (1 + i)² = 2i (so the size of 1 + i is √2). No known tie to ln 2 or omega or zeta(2) or the five lone constants.
- **e^π = 23.140693 (4 ties):** tied to e and π and i and i^i because e^π = (−1)^(−i) = (i^i)^(−2).
- **i^i = 0.207880 (4 ties):** tied to e and π and i and e^π because i^i = e^(−π/2).
- **phi = 1.618034 (3 ties):** tied to e and π and i through phi = 2cos(π/5) and also tied to √5 through phi = (1 + √5)/2.
- **√2 = 1.414214 (3 ties):** tied to e and π and i through √2 = 2cos(π/4) and |1 + i| = √2.
- **ln 2 = 0.693147 (1 tie):** tied to e because e^(ln 2) = 2.
- **omega = 0.567143 (1 tie):** tied to e because omega × e^omega = 1.
- **zeta(2) = 1.644934 (1 tie):** tied to π because 1 + 1/4 + 1/9 + … = π²/6 and every sum over even powers ties to π the same way.
- **gamma = 0.577216 (0 ties):** only endless forms such as (1 + 1/2 + … + 1/n) − ln n. Gamma shares the double exponential curve e^(−e^(−x)) with omega (see the page omega-and-gamma.md in this folder) which is drawn as a dashed line because a shared curve is a real link but not an equation.
- **zeta(3) = 1.202057 (0 ties):** the sum 1 + 1/8 + 1/27 + … is proven irrational but no formula ties the sum to π the way the even sums tie to π.
- **Catalan constant = 0.915966 (0 ties):** the alternating sum 1 − 1/9 + 1/25 − 1/49 + … has not been proven irrational.
- **Chaos constant = 4.669202 (0 ties):** the speed-up of repeated doubling patterns as a system slides into chaos has not been proven irrational.
- **Continued fraction constant = 2.685452 (0 ties):** the typical average step size in the continued fraction of a random number.

## Why sine and cosine add nothing for the lone constants

- **Cosine already sits inside the web:** the ties from phi and √2 to e and π and i grow out of phi = 2cos(π/5) and √2 = 2cos(π/4). Drawing cosine as its own circle would add lines only to e and π and i.
- **Trigonometry touches the lone constants only through endless areas:** the Catalan constant equals the area under arctan(x) ÷ x from 0 to 1 and gamma equals the area under −e^(−x) × ln x from 0 to infinity. An endless area works like a definition rather than a closed equation so neither area counts as a tie.
- **Nodes that could add something new:** the gamma function (a smooth version of the factorial) links to π because its value at 1/2 is √π and touches gamma the constant because gamma equals minus the slope of the gamma function at 1. That slope works like a definition rather than an equation tying gamma to π. The zeta function holds zeta(2) and zeta(3) as two values of one function which shows the two sums are siblings while leaving zeta(3) without a tie to π.

## Best reading

The connected constants share one root which is turning around a circle at a steady speed. Gamma and zeta(3) grow from comparing stair-step sums with smooth curves and the chaos constant grows from repeated doubling so the lack of a link may reflect those different roots. None of these separations has been proven so a hidden formula could still turn up. My best guess is that any lone constant that gains a link will gain the link through a new kind of function because the circle-turning family has been searched for centuries without reaching any of the five.
