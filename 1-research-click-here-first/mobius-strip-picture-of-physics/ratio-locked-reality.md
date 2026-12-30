# Ratio-Locked Reality, Symbolic Computation & The Limits of Base-10

## 1. The Firm-Axle Axiom: Outlawing Zero and Infinity
If a physical system is governed by an unbroken fixed ratio:

$$\frac{L}{W} = k$$

then both extremes of the number line turn mathematically illegal:
* **Zero is outlawed:** Setting $L = 0$ and $W = 0$ produces $\frac{0}{0}$, which is undefined and breaks the rule. In calculus, the limit $\lim_{x \to 0} \frac{y}{x} = k$ leaves a literal hole (removable discontinuity) right at $x = 0$.
* **Infinity is outlawed:** Stretching to $\frac{\infty}{\infty}$ is equally indeterminate. Like a mechanical gear ratio on a firm axle, both gears must have real, finite, countable teeth—zero teeth or infinite teeth snap the axle.

### Physics Parallels (UV- and IR-Finiteness)
Because a pure ratio is scale-invariant, forbidding literal zero does not stop variables from shrinking arbitrarily close to zero. Physics eliminates singularities completely by pairing a **relational lock** with a **firm minimum floor**:
* **Heisenberg Uncertainty:** $\Delta x \cdot \Delta p \ge \frac{\hbar}{2}$ locks the product above zero, preventing electrons from spiraling into the atomic nucleus at $r = 0$.
* **Special Relativity:** The Lorentz factor $\gamma = \frac{1}{\sqrt{1 - \frac{v^2}{c^2}}}$ prevents massive objects from reaching $v = c$ and dividing by zero.
* **Planck Length Floor:** Combining $c$, $\hbar$, and $G$ yields $\ell_P = \sqrt{\frac{\hbar G}{c^3}} \approx 1.616 \times 10^{-35}\text{ m}$. Trying to measure anything smaller packs enough energy into that space to form a microscopic black hole, slamming an event horizon shut.
* **Born-Infeld Electrodynamics:** Caps maximum electric field strength to smooth out the infinite self-energy of a point-charge electron.

---

## 2. The Asymmetrical Bound: $(\sqrt{3}, \infty)$
For a smooth, non-self-intersecting paper Möbius strip, mathematician Richard Schwartz proved in 2023 that the length-to-width ratio must strictly satisfy:

$$\frac{L}{W} \in (\sqrt{3}, \infty)$$

This creates an asymmetrical cosmic rule set:
* **Firm Survival Floor:** Drop to $\sqrt{3}$ and the strip collapses flat; go below it and the geometry tears. The universe can never shrink to zero or erase itself.
* **Unbounded Expansion (Potential vs. Actual Infinity):** There is no upper ceiling. The strip can stretch forever—matching an eternally expanding universe—while still banning *actual* infinity, because at every real moment in time the ratio must remain a finite, writable fraction.

---

## 3. Discrete Gear Teeth vs. The Cosmic Troll of $\sqrt{3}$
* **The Discrete View:** If $L$ and $W$ are built out of finite, indivisible units (like Planck-length ticks), then $\frac{L}{W}$ is guaranteed to be a rational number. Irrational numbers turn into useful approximations rather than physical objects, and imaginary numbers serve only as bookkeeping for 2D rotations (echoing physicist Nicolas Gisin's argument against infinite-precision real numbers in nature).
* **The Exact-Rule View:** Conversely, if the true underlying law of nature is strictly $\frac{L}{W} = \sqrt{3}$, then **every decimal representation of it is wrong**. Base-10 is a lossy, low-pixel display driver built around human fingers. Chasing $\sqrt{3}$ with decimals chops off an infinite tail of precision, whereas the algebraic rule $L^2 = 3W^2$ is tiny, exact, and lossless.
* **No Perfect Base:** Even an infinite integer base cannot terminate irrational numbers, and switching to an irrational base (like base-$\sqrt{3}$) breaks ordinary whole numbers into infinite strings.

---

## 4. Staying in Symbols: Why Mid-Calculation Decimals Lie
The only way to preserve 100% precision is **lazy evaluation**—keeping math strictly symbolic and only rendering to base-10 at the very last step. Converting to decimals in the middle breaks hidden cancellations and creates illusions:

1. **Nested Radical Collapse:** Evaluating $\sqrt{2 + \sqrt{3}} - \sqrt{2 - \sqrt{3}}$ with decimals gives a messy approximation ($\approx 1.4141$). Squaring it symbolically cancels the $\sqrt{3}$ terms and reveals the exact value: $\sqrt{2}$.
2. **The Golden Ratio Illusion:** Plugging $\phi \approx 1.618$ into $\phi^{12} + \phi^{-12}$ yields roughly $321.92$. Staying symbolic cancels every $\sqrt{5}$ term, revealing the exact integer **$322$**.
3. **Catastrophic Cancellation:** In $\sqrt{10^{16} + 1} - 10^8$, standard 64-bit floating-point math rounds $10^{16} + 1$ down to $10^{16}$ and outputs **$0$**, erasing the entire signal. Multiplying symbolically by the conjugate yields $\frac{1}{\sqrt{10^{16} + 1} + 10^8} \approx 5 \times 10^{-9}$.
4. **The Reverse Lie (Ramanujan's Constant):** A 12-digit calculator renders $e^{\pi\sqrt{163}}$ as the exact integer $262537412640768744$, hiding the fact that it is transcendental and misses the integer by roughly $7.5 \times 10^{-13}$.

---

## 5. Collapsing Decimal Operations to Minimize Error
Every floating-point operation injects rounding dust. Numerical analysis and automated AI rewriters restructure equations to touch decimals as few times as possible:

* **Horner's Method:** Rewriting $ax^4 + bx^3 + cx^2 + dx + e$ as $(((ax + b)x + c)x + d)x + e$ drops the calculation from 10 multiplications down to **4**, cutting out 6 rounding steps.
* **Delaying Division:** Combining $\frac{a}{b} + \frac{c}{d} + \frac{e}{f}$ into $\frac{adf + cbf + ebd}{bdf}$ replaces three separate division rounding errors with **one** at the very end.
* **Fused Multiply-Add (FMA):** Hardware-level CPU/GPU instructions compute $a \cdot b + c$ with a single final rounding step instead of two.
* **Automated & AI Rewriters:** Tools like **Herbie**—and modern AI models paired with symbolic verifiers—automatically search through algebraically equivalent forms of a formula to cancel unstable terms and minimize decimal rounding error.