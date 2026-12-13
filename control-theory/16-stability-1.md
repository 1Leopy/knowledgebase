---
id: 8844a418-f95f-4fe1-ae7e-5029138a5078
---

# Stability 1: What Stability Means and Routh–Hurwitz

Every response so far has settled down. What stops the poles from being found directly — and how can stability be tested without solving for them at all?

## Before you start
<!-- bite: 131bb161-eecb-433f-860d-f2e5a3f71908 -->

You should have read [[control-theory/09-block-diagrams-1|09 — Block Diagrams 1: Connections and the Feedback Rule]], and know that the closed-loop poles are the roots of $1 + L(s) = 0$.

After this lesson you will be able to:

1. define BIBO stability and give the pole test for it;
2. say why marginal stability should be treated as unstable;
3. build a Routh array and count the right-half-plane roots;
4. find the range of gain that keeps a loop stable, and the gain and frequency where it starts to oscillate.

## What stability means
<!-- bite: a15f1623-3328-4a5d-8370-65955a83b94c -->

Hold a microphone too close to its speaker and it squeals, louder and louder. The sound from the speaker goes into the microphone, gets amplified, comes out louder, goes back in... That's an unstable loop: a small disturbance grows by itself.

The formal idea is **BIBO stability**, which stands for bounded input, bounded output: no input that stays within limits can ever make the output grow without limit. For a linear system that's the same as the pole rule from lesson 03:

$$\boxed{\text{Stable} \iff \text{every closed-loop pole has a negative real part}}$$

And remember **closed-loop**: the poles that matter are the roots of $1 + L(s) = 0$, not the plant's own poles. Feedback can steady an unstable plant (that's the point of it) and it can also shake a stable plant apart.

## Seeing feedback move the poles
<!-- bite: 897f89d0-07c6-451e-a0c6-c0b62ed5b136 -->

![Left: the plant 1/(s - 1) has a pole at +1, unstable alone; with a gain of 3 in a loop the closed-loop pole is at -2, stable. Right: the plant 1/(s + 1)³ has three poles at -1, stable alone; with a gain of 10 in a loop, two closed-loop poles move to 0.08 plus or minus 1.87 j, unstable. Grey crosses are the plant, dots the closed loop.](images/sweep-feedback-moves-poles.svg)

The grey crosses are the plant's own poles; the dots are the closed loop's, the roots of $1 + L(s) = 0$.

Left: $1/(s - 1)$ has its pole at $+1$ and runs away on its own. Close a loop with a gain of 3 and $s - 1 + 3 = 0$ puts the pole at $-2$: steadied.

Right: $1/(s+1)^3$ is stable on its own, three poles at $-1$. Close a loop with a gain of 10 and $(s+1)^3 + 10 = 0$ sends two poles to $0.08 \pm 1.87j$, across the line: shaken apart. Same idea, feedback, both ways.

## Think of it like this
<!-- bite: 14d10c91-a0c7-423c-ad4c-c068ecd4c06b -->

Put a marble in a bowl and nudge it: it rolls back and settles at the bottom. That's stable. Balance it on an upside-down bowl and nudge it: it rolls off and never comes back. Unstable. Put it on a flat table: nudged, it rolls a little way and stays. That's marginal.

**Where the analogy stops working.** A bowl's shape is fixed. In a feedback loop, turning up the controller's gain can quietly reshape the bowl into a hill, so the same plant goes from stable to unstable as you turn one knob. That's what this lesson and the next measure.

## Terms used in stability testing
<!-- bite: 7d416984-5a0a-4463-8643-88db3fc65256 -->

1. **BIBO stability**: This stands for bounded input, bounded output. It means no input that stays within limits can make the output grow without limit; for linear systems it is exactly "every closed-loop pole has a negative real part".
2. **Routh array**: This is the table built from a characteristic polynomial's coefficients. The number of sign changes down its first column equals the number of roots in the right half plane.
3. **Ultimate gain $K_u$**: This is the gain at which the loop oscillates steadily, poles exactly on the imaginary axis. It is the edge of the stable range.
4. **Gain margin**: This is how much the gain can grow before stability is lost, often quoted as the factor $K_u/K$ at the running gain.

## The three cases
<!-- bite: f9bcdf65-363f-4208-b4ed-9695ac9159ec -->

1. **All poles in the left half plane**: stable. Every term in the response decays.
2. **Any pole in the right half plane**: unstable. Some term grows without bound.
3. **Single poles on the imaginary axis, none on the right**: marginally stable. A wobble that neither grows nor dies.

Remember this one: **marginal stability is not "just barely stable"; treat it as unstable.** Two poles at the same point on the axis actually grow, and any real plant has enough model error that a pole "on" the axis is really somewhere unknown near it, possibly on the wrong side.

## Routh–Hurwitz: the free check first
<!-- bite: d57fac8d-37dd-414c-9d6c-b377c16fa657 -->

You can test stability **without finding the roots**, which matters because a polynomial of degree 5 or more has no formula for its roots. Write the characteristic polynomial as

$$a_n s^n + a_{n-1}s^{n-1} + \cdots + a_1 s + a_0 = 0$$

**The free check:** every coefficient must be present and have the same sign. A missing term or a sign change means unstable, and you can stop. It isn't enough on its own, though: from degree 3 up, all-positive coefficients can still hide a right-half-plane root.

## Seeing the free check's limit
<!-- bite: 5eccd532-a8f7-49bc-ba3e-7c4899541fb8 -->

![Three cubics. s³ + 3s² + 2s + 1: every coefficient positive, and stable, all roots on the left. s³ - s² + 2s + 3: a sign change, unstable at a glance, two roots on the right. s³ + s² + 2s + 8: passes the free check, but two roots sit on the right.](images/sweep-routh-free-check.svg)

Three cubics and where their roots really are. The middle one fails the free check (a minus sign), and sure enough two roots are on the right. The left one passes, and is stable. The right one also passes, every coefficient there and positive, yet two of its roots are on the right. So the free check can only ever say "unstable". When it says nothing, you need the full array below. (For a cubic that array comes down to one test, which the labels already use: $a_2a_1 > a_0$.)

## Worked example 1: the free check, and where it stops
<!-- bite: 8a33491d-85a9-4264-87ee-9178fc2413c3 -->

**Formula.** For a cubic $s^3 + a_2s^2 + a_1s + a_0$, stability needs every coefficient present and positive **and** $a_2a_1 > a_0$.

**Knowns:** (A) $s^3 + 5s^2 + 4s + 12$; (B) $s^3 + 5s^2 + 4s + 24$.

**Want:** stable or not, for each, and the furthest-right root's real part $= ?$

## Worked example 1 continued: the free check, and where it stops
<!-- bite: bafd889d-18c9-42d4-b248-f24a8b26e030 -->

**Put in the values.** Both pass the free check (all coefficients present and positive). A: $a_2a_1 = 20 > 12$, stable — furthest-right roots at $-0.15 \pm 1.59j$. B: $20 < 24$, so the cubic condition fails: roots at $+0.07 \pm 2.16j$, **unstable**. Same coefficients, one number changed by 12, opposite verdicts — which is why the free check alone is never the whole test from degree 3 up.

![Pole maps for s cubed plus 5 s squared plus 4 s plus 12 with all roots on the left, and the same polynomial with 24 instead of 12 with two roots on the right at 0.07 plus or minus 2.16j.](images/ct-w30-16-we1-cubics.svg)

## The Routh array
<!-- bite: 544aac77-2c9a-433e-b362-29c3c7b9ca29 -->

For the full test, build the **Routh array**. The first two rows are the coefficients, taken alternately. Each later row is built from the two rows above it by a cross-multiplication. For a cubic $s^3 + a_2 s^2 + a_1 s + a_0$:

| | first column | second column |
| --- | --- | --- |
| $s^3$ | 1 | $a_1$ |
| $s^2$ | $a_2$ | $a_0$ |
| $s^1$ | $b_1 = (a_2a_1 - a_0)/a_2$ | 0 |
| $s^0$ | $a_0$ | |

Then the rule, in words: **the number of sign changes down the first column equals the number of roots in the right half plane.** No sign changes, stable.

For a cubic that boils down to: stable when all coefficients are positive **and** $a_2a_1 > a_0$.

## Worked example 2: counting right-half-plane roots on a cubic
<!-- bite: 58464b24-5ebd-43fa-89ce-21a72fe667ae -->

**Formula.** First column of a cubic array: $1$, $a_2$, $(a_2a_1 - a_0)/a_2$, $a_0$. Count sign changes down it.

**Knowns:** $s^3 + 2s^2 + 3s + 10 = 0$.

**Want:** the first column, the sign-change count, and the verdict $= ?$

## Worked example 2 continued: counting right-half-plane roots on a cubic
<!-- bite: 8cd47926-6736-43cf-a277-fc1e45eb8dce -->

**Put in the values.** Entries: $1$; $2$; $(2 \times 3 - 10)/2 = -2$; $10$. Signs: $+, +, -, +$ — **two sign changes**, so **two roots in the right half plane** (in fact $0.22 \pm 2.01j$ and $-2.45$). The negative entry is the whole story: $a_2a_1 = 6 < a_0 = 10$.

![Bar chart of the Routh first column 1, 2, minus 2, 10 for s cubed plus 2 s squared plus 3 s plus 10, with two sign changes.](images/ct-w30-16-we2-routh.svg)

## Routh with the gain left in
<!-- bite: aea6bdf4-f9e2-418e-b428-25f45707564d -->

What makes Routh genuinely useful is leaving the gain $K$ as a letter. Take a motor position loop with a two-stage drive, $L(s) = K/(s(s+1)(s+2))$. Its characteristic equation is $s(s+1)(s+2) + K = 0$:

$$s^3 + 3s^2 + 2s + K = 0$$

| | first column | second column |
| --- | --- | --- |
| $s^3$ | 1 | 2 |
| $s^2$ | 3 | $K$ |
| $s^1$ | $(6 - K)/3$ | 0 |
| $s^0$ | $K$ | |

Before reading on, predict: for which $K$ are there no sign changes?

## Seeing the first column change sign
<!-- bite: 1a2f64c3-d3a2-4cca-b20b-004f8da5fce3 -->

![The Routh first column for s³ + 3s² + 2s + K as K grows: 1 and 3 stay put, K rises, and (6 - K)/3 falls, crossing zero at K = 6. All four are positive only for 0 < K < 6, the green band. K = 6 is the ultimate gain.](images/sweep-routh-column-k.svg)

Here is the answer, drawn. Each line is one entry of the first column as $K$ grows. Two of them don't care about $K$. The $s^0$ entry, $K$ itself, needs $K > 0$. The $s^1$ entry, $(6 - K)/3$, starts at 2 and falls, and goes negative past $K = 6$. Every line is above zero only in the green band.

## The stable range and the ultimate gain
<!-- bite: ba1b7d65-9fd8-431d-913e-d9b94e9ae9ad -->

The first column is $1,\ 3,\ (6-K)/3,\ K$. All positive needs $K > 0$ and $6 - K > 0$:

$$0 < K < 6$$

At $K = 6$ the $s^1$ row is all zero: the poles sit on the imaginary axis and the loop oscillates steadily. That gain is called the **ultimate gain** $K_u$. Remember it: Ziegler–Nichols tuning in lesson 22 starts from exactly this number. The row above gives the **auxiliary equation** $3s^2 + K = 0$, so $3s^2 + 6 = 0$ and $s = \pm j\sqrt{2}$. The loop oscillates at $\omega = 1.414$ rad/s, a period $T_u = 2\pi/1.414 = 4.44$ s.

So Routh gives these numbers on paper, without having to drive a real plant into oscillation. In lesson 22 you'll see that this is exactly what a PID tuning recipe needs.

## Seeing the three gains
<!-- bite: 057ee994-4d9f-4193-8d03-6e4f79b22ee4 -->

![The loop K/(s(s + 1)(s + 2)) after a unit step at three gains. K = 2: settles at 1. K = 6, the ultimate gain: rings for ever with a period of 4.44 s. K = 7: the swings grow.](images/sweep-routh-k-responses.svg)

The same loop at three gains, after a step. $K = 2$, inside the range, wobbles and settles at 1. $K = 6$, the ultimate gain, rings for ever: one swing every 4.44 s, the period Routh found on paper. $K = 7$, just past the edge, swings wider every time.

## Worked example 3: a stable gain range, with fresh numbers
<!-- bite: 9d7ac0a4-3aee-4a1b-8855-c62f326901de -->

**Formula.** For a cubic, keep every first-column entry positive: coefficients positive, and $a_2a_1 > a_0$ with the gain left as $K$.

**Knowns:** loop $L(s) = K/[s(s+2)(s+4)]$, characteristic equation $s(s+2)(s+4) + K = s^3 + 6s^2 + 8s + K = 0$.

**Want:** the stable range of $K$, the ultimate gain, and the oscillation frequency and period at the edge $= ?$

## Worked example 3 continued: a stable gain range, with fresh numbers
<!-- bite: cc88fee5-77e0-466f-b03e-2f301dd20c3a -->

**Put in the values.** First column: $1$, $6$, $(48 - K)/6$, $K$. All positive needs $K > 0$ and $K < 48$: **stable for $0 < K < 48$**. At $K_u = 48$ the $s^1$ row vanishes; the auxiliary row above, $6s^2 + 48 = 0$, gives $s = \pm j\sqrt{8}$, so $\omega = \mathbf{2.83}$ rad/s and period $T_u = 2\pi/2.83 = \mathbf{2.22}$ s. The picture shows all three regimes: $K = 24$ settles, $K = 48$ rings forever at that period, $K = 80$ grows.

![Step responses of K over s(s plus 2)(s plus 4) at K equals 24 settling, K equals 48 ringing steadily with period 2.22 seconds, and K equals 80 with growing swings leaving the frame.](images/ct-w30-16-we3-gain.svg)

## Stability isn't yes or no
<!-- bite: 29f90074-cf10-4207-a329-12dfe9963f45 -->

Knowing a loop is stable tells you surprisingly little. A pole at $-0.001$ is stable and takes over an hour to settle. A design that goes unstable if the plant gain rises 5% is stable *and useless*.

What you need is a **margin**: how much can the plant change before stability is lost? With the loop above, running at $K = 2$ leaves a factor of 3 before $K_u = 6$. That factor is called the **gain margin**.

Lesson 23 shows the poles moving as $K$ grows, which lets you see how close the loop is to the edge. The systematic answer, gain and phase margin read off a frequency plot, comes in lessons 27 and 29, and that's what working engineers design against.

## Runnable check: the first column as K grows
<!-- bite: de73294a-b207-40fd-a77e-e772fc8687ba -->

The cubic test of worked example 3 as a few lines of arithmetic. Save as `routh_k.py` and run `python3 routh_k.py` from its folder — no imports needed:

```python
# routh_k.py — run: python3 routh_k.py
for K in (24, 48, 80):
    first = [1, 6, (6 * 8 - K) / 6, K]   # s3, s2, s1, s0 entries
    signs = "".join("+" if v > 0 else ("-" if v < 0 else "0") for v in first)
    print(f"K={K:3d}  first column {first}  signs {signs}")
```

You should see:

```text
K= 24  first column [1, 6, 4.0, 24]  signs ++++
K= 48  first column [1, 6, 0.0, 48]  signs ++0+
K= 80  first column [1, 6, -5.333333333333333, 80]  signs ++-+
```

No sign changes at 24 (stable), a zero row at 48 (the ultimate gain), one sign change pair-hop at 80 (two roots on the right) — the array predicts the three curves in worked example 3 without solving anything.

## Worked example 4: reading a first column's signs (the counting slip)
<!-- bite: 2f76ce28-abb2-4a9a-a8cf-11c8858ee522 -->

**Formula.** Number of right-half-plane roots equals the number of sign *changes* down the first column.

**Knowns:** a first column reads $1, 3, -1, 4, -2$.

**Want:** how many roots are in the right half plane $= ?$

## Worked example 4 continued: reading a first column's signs (the counting slip)
<!-- bite: 8089bd6a-d58b-4280-9a95-bb04a94c9593 -->

**Put in the values.** Signs: $+, +, -, +, -$. Changes: $+ \to -$ (1), $- \to +$ (2), $+ \to -$ (3). So **3 roots in the right half plane**. Counting *negative entries* instead gives 2 — the slip this example exists for. Count the flips between neighbours, not the minus signs.

![Bar chart of a Routh first column 1, 3, minus 1, 4, minus 2 with red negative bars, showing three sign changes between neighbours.](images/ct-w30-16-we4-signs.svg)

## Common pitfalls
<!-- bite: 113f9774-960d-404b-b73a-710565c3f4b2 -->

1. **Testing the plant's poles instead of the closed loop's.** Stability is about the roots of $1 + L = 0$.
2. **Stopping at "all coefficients positive".** That's necessary, not sufficient, from degree 3 up.
3. **Calling marginal stability safe.** It isn't.
4. **Forgetting that an all-zero row means poles on the axis.** Use the row above it to find where.

5. **Counting minus signs instead of sign changes.** Worked example 4: $+, +, -, +, -$ has two minus signs but three changes, and changes are what count.
6. **Designing right up to $K_u$.** At the ultimate gain the loop rings forever; a working gain needs margin below it, which is the gain-margin idea at the end of this lesson.

## Limits: Routh counts, it does not locate (except at the edge)
<!-- bite: 386f6aee-9fc8-47da-919f-7024713811fc -->

- **Sign changes count roots, but do not locate them.** For root *positions* you still need the auxiliary polynomial (only at a zero row) or another method entirely, such as the root locus in lesson 23.

- **All-positive coefficients are necessary, not sufficient,** from degree 3 up — worked example 1's polynomial B passes that check and is unstable.

- **Marginal is a model statement, not a promise.** Poles "on" the axis in a model sit near it in the plant, possibly on the wrong side.

## Check your understanding
<!-- bite: 3d111e68-3486-45a4-914a-b38cbb148827 -->

Try each one before you open the answer.

1. <!-- q: mcq id="1a8e5f37" -->
   Which characteristic polynomial is certainly unstable, without building a Routh array?

   - [ ] $s^3 + 4s^2 + 5s + 2$
   - [x] $s^3 + 2s^2 - s + 6$
   - [ ] $s^2 + 3s + 7$
   - [ ] $s^4 + s^3 + 4s^2 + 2s + 1$

   <details><summary>Answer</summary>

   $s^3 + 2s^2 - s + 6$ has a coefficient with a different sign, which is enough to show a right-half-plane root.

   </details>

2. <!-- q: exact id="b3d06c42" answer="2" -->
   A Routh array's first column is $1,\ 4,\ -2,\ 5$. How many poles are in the right half plane?

   <details><summary>Answer</summary>

   Two sign changes: $4 \to -2$ and $-2 \to 5$. So two right-half-plane poles.

   </details>

3. <!-- q: exact id="7f2c91e0" answer="20" -->
   A loop has characteristic equation $s^3 + 4s^2 + 5s + K = 0$. What is the largest $K$ for which it is stable (the ultimate gain)?

   <details><summary>Answer</summary>

   For a cubic, stable needs $a_2a_1 > a_0$: $4 \times 5 > K$, so $K < 20$. The ultimate gain is 20.

   </details>

4. <!-- q: exact id="c5a8e2d1" answer="2.236" sigfigs="3" -->
   Same loop, $s^3 + 4s^2 + 5s + K = 0$, at $K = 20$. At what frequency $\omega$ (rad/s) does it oscillate?

   <details><summary>Answer</summary>

   Auxiliary equation from the $s^2$ row: $4s^2 + 20 = 0$, so $s = \pm j\sqrt{5}$ and $\omega = 2.24$ rad/s.

   </details>

5. <!-- q: open id="e96b0f24" -->
   A system has a single pair of poles exactly at $\pm 3j$ in the model. Why should an engineer treat it as unstable?

   <details><summary>Answer</summary>

   The model is never exact, so the real poles are somewhere near $\pm 3j$, possibly just inside the right half plane, where the oscillation grows. Even at best it never dies away, so any disturbance leaves a permanent wobble.

   </details>

## Check your understanding: worked problems
<!-- bite: b2062a88-468a-4061-a567-8840be6be282 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="00aadde3" answer="21" -->
   A loop has characteristic equation $s^3 + 3s^2 + 7s + K = 0$. What is its ultimate gain (the largest stable $K$)?

   <details><summary>Answer</summary>

   Cubic condition $a_2a_1 > a_0$: $3 \times 7 > K$, so $K_u = \mathbf{21}$.

   </details>

2. <!-- q: exact id="b2b8ba6b" answer="2" -->
   A Routh first column is $1, 5, -3, -1, 4$. How many poles are in the right half plane?

   <details><summary>Answer</summary>

   Signs $+, +, -, -, +$: changes at $+ \to -$ and $- \to +$ only, so **2**.

   </details>

3. <!-- q: exact id="a7ff8c22" answer="2.44949" sigfigs="3" -->
   For $s^3 + 4s^2 + 6s + K = 0$ at its ultimate gain $K = 24$, the auxiliary equation is $4s^2 + 24 = 0$. At what frequency does it oscillate, in rad/s?

   <details><summary>Answer</summary>

   $s^2 = -6$, so $\omega = \sqrt{6} = \mathbf{2.449}$ rad/s.

   </details>

4. <!-- q: exact id="0e83f9c1" answer="3" -->
   A loop's ultimate gain is $K_u = 48$ and it runs at $K = 16$. By what factor can the gain grow before stability is lost?

   <details><summary>Answer</summary>

   Factor $= K_u/K = 48/16 = \mathbf{3}$.

   </details>

5. <!-- q: sketch id="0ff07cdd" -->
   A loop has characteristic equation $s^3 + 7s^2 + 10s + K = 0$. Find its ultimate gain, then sketch its unit step response at that gain, marking the oscillation period.

   <details><summary>Answer</summary>

   ![Answer step response at the ultimate gain 70 ringing steadily with period 1.99 seconds and amplitude reaching about 1.9.](images/ct-w30-16-sketch.svg)

   What to check:
   - Ultimate gain: $7 \times 10 = 70$, so $K_u = 70$ (the $s^1$ row vanishes there).
   - Auxiliary equation $7s^2 + 70 = 0$ gives $\omega = \sqrt{10} \approx 3.16$ rad/s.
   - Period $T_u = 2\pi/3.16 \approx 1.99$ s: a steady ring that neither grows nor dies, at unit-step size.

   </details>

## Before moving on
<!-- bite: 52b585bc-cda7-4550-bed5-9e9466f0c46d -->

You can test stability with Routh and find the stable gain range and the ultimate gain. **Next:** [[control-theory/17-stability-2|17 — Stability 2: Routh's Special Cases and Stability Design]], which handles the two ways the Routh table can break, and uses it to design.

## Related
<!-- bite: fee6d490-963c-4a98-9f3a-1e30d6cabe08 -->
- Previous: [[control-theory/15-time-response-2|15 — Time Response 2: Dominant Poles, Delay and Step Tests]] — the responses whose settling this lesson tests for.

- [[control-theory/22-pid-control-2|22 — PID Control 2: Tuning and Implementation]]: the ultimate gain in Ziegler–Nichols.
- [[control-theory/57-lyapunov-stability-1|57 — Lyapunov Stability 1: What Stable Means]]: what stability means for nonlinear systems.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: 45978057-05e9-4a73-a753-e41bd38eb103 -->

**Level:** Intermediate. **Covers:** BIBO stability, the three pole cases, the Routh–Hurwitz test, the stable gain range and ultimate gain, and why stability needs a margin.

**Where it sits:** lesson 16 of 66, part 1 of 2 on stability.

**Source:** `[reference]`, assembled from standard control texts. The numbers are checked in `scripts/diagrams/control_theory.py`.
The new worked examples are pictured with `ct-w30-16-` images from `scripts/diagrams/control_wave30.py`, which asserts every first column, gain range and oscillation frequency before drawing.
