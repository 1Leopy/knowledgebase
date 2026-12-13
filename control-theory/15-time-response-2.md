---
id: 57b35b19-1574-48d1-a572-56c1be2e24e6
---

# Time Response 2: Dominant Poles, Delay and Step Tests

Lesson 14's formulas were exact for perfect first- and second-order systems. When can they still be trusted on a real plant with more poles — and what ruins them completely?

## Before you start
<!-- bite: 78a404c3-ac10-4229-ab28-4be176c3291d -->

You should have read [[control-theory/14-time-response-1|14 — Time Response 1: First- and Second-Order Systems]], and be able to work out overshoot and settling time from $\zeta$ and $\omega_n$.

After this lesson you will be able to:

1. decide when a high-order system can be treated as second order;
2. explain why delay is so harmful, estimate its effect with the Padé approximation, and list where delay comes from;
3. read a first-order-plus-dead-time model off a step test, and judge how hard the plant is to control.

## What dominant poles, delay and step tests are
<!-- bite: 53e463dc-4034-4c89-9db0-82f09ad75821 -->

Lesson 14's formulas are for perfect first- and second-order systems. Real plants have more poles than that, so the first question is when the formulas still work. The second is the enemy hiding in every real loop: delay. And the third is practical: how to get a model from a measured response when you can't derive one.

## Think of it like this
<!-- bite: 6bbaf73e-2e7e-47cc-8852-079bb47ec343 -->

You're in a shower with a slow tap. You turn it hotter and nothing happens, so you turn it more. Then both turns arrive at once and you're scalded, so you turn it cold, and the same thing happens the other way. The tap isn't the problem; the delay between turning and feeling is.

**Where the analogy stops working.** In the shower you eventually learn to wait. A controller only waits if it was designed to, and the only cure for delay is a slower loop or a model that predicts what the delayed output will be.

## Terms used in dominant poles, delay and step tests
<!-- bite: 07aecb1d-c734-455a-a12d-309cea89052b -->

1. **Dominant poles**: These are the poles closest to the imaginary axis. They die out slowest, so they shape most of the response.
2. **Dead time $\theta$**: This is also called the **delay**. It is the flat gap at the start of a step response before anything moves.
3. **Padé approximation**: This is a polynomial stand-in for a delay, $(1 - sT/2)/(1 + sT/2)$ for $e^{-sT}$. It is exact at steady state and close at low frequency, and wrong at high frequency.
4. **First-order-plus-dead-time model**: This is also written $Ke^{-\theta s}/(\tau s + 1)$. It is the three-number model read off a step test: gain $K$, dead time $\theta$, time constant $\tau$.

## Dominant poles
<!-- bite: db13cde3-5b89-422a-a374-3112262723bb -->

Here is the approximation that makes classical design work: **poles far to the left die out fast and barely matter; the response is dominated by the poles closest to the imaginary axis.**

Rule of thumb: if the other poles are at least **five times further left** than the dominant pair, treat the system as second order and use lesson 14's formulas.

## Dominant poles: an example
<!-- bite: 98db8c31-9255-47d7-abbc-bd0fba85e9e1 -->

Here is a pair at $-0.5 \pm 0.87j$, alone and with a third pole added at two different places.

![Step responses of a second-order system with poles at minus 0.5 plus or minus 0.87j, alone, with an extra pole at minus 5, and with an extra pole at minus 1. The pole at minus 5 barely changes the curve; the pole at minus 1 slows it noticeably and cuts the overshoot.](images/ct-dominant-poles.svg)

The extra pole at $-5$ is ten times further left than the pair's real part ($-0.5$), and the curve hardly changes. The one at $-1$ is only twice as far, and it slows the response and cuts the overshoot. This is the first thing to check when a system doesn't behave as designed: a neglected pole or an unmodelled delay has crept close enough to matter.

## Worked example 1: when a third pole may be ignored
<!-- bite: 93c1b2fb-d2f2-46e1-9601-44e75c231bc6 -->

**Formula.** If every other pole is at least five times further left than the dominant pair's real part, treat the system as second order.

**Knowns:** dominant pair $-1 \pm 1.7j$ (real part $-1$). Variant A adds a pole at $-8$; variant B adds one at $-3$ instead.

**Want:** for each variant, may the pair's formulas be used, and how much does the peak move $= ?$

## Worked example 1 continued: when a third pole may be ignored
<!-- bite: b7b88140-64cd-4309-a3ad-b262a789e553 -->

**Put in the values.** Variant A: $|-8|/|-1| = 8$, more than five times, so yes — simulated peak moves from **1.158** (pair alone) to **1.152**, a change under 1%. Variant B: ratio 3, below the rule, so no — peak falls to **1.118** and the peak comes later. The rule of thumb is doing real work: 8 times is invisible, 3 times is not.

![Step responses of poles at minus 1 plus or minus 1.7j alone peaking at 1.158, with an extra pole at minus 8 peaking at 1.152, and with an extra pole at minus 3 peaking at 1.118.](images/ct-w30-15-we1-dom.svg)

## Time delay
<!-- bite: fc5795aa-a20e-46d3-984a-1a1b253bda9d -->

A pure delay of $T$ seconds has transfer function

$$G_{delay}(s) = e^{-sT}$$

It doesn't change how big a signal is at any frequency, but it shifts it later, and the faster the signal wobbles, the bigger that shift is as a fraction of a wobble. Lesson 27 shows this is exactly what eats a loop's safety margin, while giving nothing back.

For analysis, $e^{-sT}$ is often replaced by a ratio of polynomials, the **Padé approximation**:

$$e^{-sT} \approx \frac{1 - sT/2}{1 + sT/2}$$

Look at the numerator: a zero at $s = +2/T$, in the right half plane. So delay behaves like the wrong-way plants of lesson 03, with the same speed limit.

## Worked example 2: the Padé zero of a delay
<!-- bite: 3068b6e1-6620-47fa-b40f-2b385f3f8f52 -->

**Formula.** $e^{-sT} \approx (1 - sT/2)/(1 + sT/2)$: a pole at $-2/T$ and a zero at $+2/T$.

**Knowns:** delay $T = 0.4$ s.

**Want:** the Padé pole and zero, and the phase of each form at $\omega = 2.5$ rad/s $= ?$

## Worked example 2 continued: the Padé zero of a delay
<!-- bite: 53bf5130-1fd3-4f9f-b50c-095c7c5f16c1 -->

**Put in the values.** Pole $-2/0.4 = \mathbf{-5}$, zero $+2/0.4 = \mathbf{+5}$ — in the right half plane, like the wrong-way plants of lesson 03. Phase at $\omega = 2.5$: true delay $-\omega T = -1.0$ rad $= \mathbf{-57.3°}$; Padé $-2\tan^{-1}(\omega T/2) = -2\tan^{-1}(0.5) = \mathbf{-53.1°}$. Close at this frequency, which is the point of the approximation; the slip is to place the zero on the left by habit.

![Phase against frequency for a true 0.4 second delay falling linearly and its Pade form flattening away, marked minus 57.3 degrees and minus 53.1 degrees at 2.5 radians per second.](images/ct-w30-15-we2-pade.svg)

## Where delay comes from
<!-- bite: e8a2a48b-ce47-42ac-a00d-ff36eb6aaee7 -->

All of these count, and they add up:

1. **Transport**: fluid travelling down a pipe, material on a conveyor.
2. **Sensors**: processing and filtering take time.
3. **Computation**: the controller takes time to calculate.
4. **Sampling**: a digital controller holds each command for one sample period, an average delay of half a sample. → [[control-theory/48-digital-control-1|48 — Digital Control 1: Sampling and the z-Transform]]
5. **Networks**: messages between parts of a distributed system.

Delay is why cloud autoscaling oscillates: new servers take minutes to boot, so the controller keeps adding more while the first batch is still starting. The classic remedy is the **Smith predictor**: use a model to predict what the delayed output *will* be and control against the prediction. It works well when the delay is known and steady, and badly when it isn't.

## Reading a real step test
<!-- bite: 5fdca932-1d60-4a4e-9c37-029cc37483f0 -->

This is the practical skill: getting a model from data. Step the input of an unknown plant and record the output.

![A step test of a process with gain 2, dead time 3 seconds and time constant 10 seconds: the output stays flat for 3 seconds, then rises; the steepest tangent crosses the starting level at 3 seconds and the final value at 13 seconds, and the output settles at 2.](images/ct-step-test.svg)

## Reading the step test: the numbers
<!-- bite: 552d9895-8a99-4318-bd6f-392a4ebd92e6 -->

From that picture, read off three numbers:

1. **Dead time $\theta$**: the flat bit before anything happens. Here 3 s.
2. **Time constant $\tau$**: draw the steepest tangent; from where it leaves the start level to where it meets the final value is $\tau$. Here $13 - 3 = 10$ s.
3. **Gain $K$**: final change divided by step size. Here 2.
4. For an oscillating response, overshoot gives $\zeta$ (lesson 14's table) and the wobble period gives $\omega_d$.

That gives $G(s) = 2e^{-3s}/(10s + 1)$, enough to design a controller. This is what Ziegler–Nichols tuning does (lesson 22).

**The ratio $\theta/\tau$ is the most useful number** from the test: below about 0.2 the loop is easy; above about 1 it's genuinely hard, and no PID tuning will make it fast. Here it is 0.3.

## Worked example 3: a step test, read off with fresh numbers
<!-- bite: 78e7a4a2-f83f-42ed-a71f-a304e10d1afd -->

**Formula.** $K = $ output change / input step; $\theta = $ length of the flat start; $\tau = $ where the steepest tangent meets the final value, minus $\theta$.

**Knowns:** input steps by 4 units; output stays flat for 2 s, its steepest tangent meets the final value at 9 s, and it settles 12 units higher.

**Want:** $K$, $\theta$, $\tau$, the model, and $\theta/\tau = ?$

## Worked example 3 continued: a step test, read off with fresh numbers
<!-- bite: e04c9045-930c-48f3-9d5d-661a7e10643c -->

**Put in the values.** $K = 12/4 = \mathbf{3}$; $\theta = \mathbf{2}$ s; $\tau = 9 - 2 = \mathbf{7}$ s. Model: $G(s) = \mathbf{3e^{-2s}/(7s + 1)}$. Difficulty ratio $\theta/\tau = 2/7 = \mathbf{0.286}$ — moderate: controllable, but speed is already capped by the delay.

![Step test with input step 4 and output settling at 12 after a flat 2 seconds, tangent meeting the top at 9 seconds, giving gain 3, dead time 2 and time constant 7.](images/ct-w30-15-we3-step.svg)

## Runnable check: simulate that step test
<!-- bite: b5ac0b17-0d99-4d3b-85c2-23b306ca6b22 -->

The same plant, $3e^{-2s}/(7s + 1)$, stepped by 4, as explicit steps. Save as `step_test.py` and run `python3 step_test.py` from its folder — no imports needed:

```python
# step_test.py — run: python3 step_test.py
theta, tau, K, step = 2.0, 7.0, 3.0, 4.0
for t in range(0, 31, 2):
    if t in (0, 2, 4, 6, 8, 10, 20, 30):
        y = 0.0 if t < theta else K * step * (1 - 2.718281828 ** (-(t - theta) / tau))
        print(f"t={t:2d} s  y={y:5.2f}")
```

You should see:

```text
t= 0 s  y= 0.00
t= 2 s  y= 0.00
t= 4 s  y= 2.98
t= 6 s  y= 5.22
t= 8 s  y= 6.91
t=10 s  y= 8.17
t=20 s  y=11.08
t=30 s  y=11.78
```

At $t = 2 + 7 = 9$ s it has covered 63% of 12, about 7.6 — the tangent construction in worked example 3, recovered from the simulation.

## Worked example 4: zeta and omega_n from an oscillating trace
<!-- bite: 2816bd83-a4f5-4bcf-ba72-12b25ec3f3ac -->

**Formula.** From overshoot fraction $M_p$: $\zeta = -\ln M_p / \sqrt{\pi^2 + (\ln M_p)^2}$. From peak time: $\omega_d = \pi/t_p$, then $\omega_n = \omega_d/\sqrt{1-\zeta^2}$.

**Knowns:** a step response peaks at 1.25 (25% overshoot) at $t_p = 1.2$ s, then settles at 1.

**Want:** $\zeta$, $\omega_d$ and $\omega_n = ?$

## Worked example 4 continued: zeta and omega_n from an oscillating trace
<!-- bite: 94cf46d7-93b5-47eb-b60d-cc1761fe0de7 -->

**Put in the values.** $\ln 0.25 = -1.386$, so $\zeta = 1.386/\sqrt{9.870 + 1.922} = 1.386/3.433 = \mathbf{0.404}$. $\omega_d = \pi/1.2 = \mathbf{2.62}$ rad/s. $\omega_n = 2.62/\sqrt{1 - 0.404^2} = 2.62/0.915 = \mathbf{2.86}$ rad/s. The slip is to read $\omega_d$ off as $\omega_n$: lesson 14's table separates them by that square root.

![Oscillating step response peaking at 1.25 at 1.2 seconds, giving damping ratio 0.404 and natural frequency 2.86 radians per second.](images/ct-w30-15-we4-osc.svg)

## Common pitfalls
<!-- bite: 7d27d4a4-cfc0-4e5a-990c-d93b9ee367c2 -->

1. **Applying second-order formulas when a third pole is close.** Check the five-times rule first.
2. **Ignoring small delays.** Sensor filtering plus computing plus sampling adds up, and it all costs margin.
3. **Measuring $\tau$ from $t = 0$.** Measure it from the end of the dead time.

4. **Judging difficulty from $\theta$ alone.** A 2 s dead time with a 40 s time constant is easy; the ratio $\theta/\tau$ is the number that matters.
5. **Trusting the Padé form at high frequency.** Its phase flattens toward $-180°$ while a true delay keeps falling; use it near the frequencies you care about.
6. **Reading $\tau$ from $t = 0$ on a delayed trace.** Worked example 3: $9 - 2 = 7$ s, not 9 s. The subtraction is the whole method.

## Limits: approximations with addresses
<!-- bite: 18e631a9-0958-4aca-95da-f57554b54712 -->

- **The five-times rule is a rule of thumb, not a theorem.** Worked example 1 shows the peak barely moving at 8 times and visibly moving at 3; near the boundary, simulate.

- **Padé is a low-frequency stand-in.** It matches a delay's phase well below about $1/T$ and increasingly badly above it.

- **A step-test model is local.** $K$, $\theta$ and $\tau$ belong to the operating point and step size used; a much bigger step on a nonlinear plant gives different numbers.

## Check your understanding
<!-- bite: 063b914e-de7f-4dcc-aaee-1e77ed5274d3 -->

Try each one before you open the answer.

1. <!-- q: mcq id="f3a9c021" -->
   A system has poles at $-1 \pm 2j$ and $-12$. Can you use second-order formulas from the pair?

   - [x] Yes: $-12$ is more than five times further left than $-1$
   - [ ] No: any third pole breaks the formulas
   - [ ] No: the third pole is real
   - [ ] Only if the third pole is on the imaginary axis

   <details><summary>Answer</summary>

   Yes. The pair's real part is $-1$, and $-12$ is twelve times further left, so it dies away quickly and the pair dominates.

   </details>

2. <!-- q: gap id="7e0b2d94" answers="5;12;3" -->
   A step test: the output stays flat for 5 s, the steepest tangent meets the final value at 17 s, and a step of 2 units moves the output by 6 units. The dead time is ___ s, the time constant is ___ s and the gain is ___.

   <details><summary>Answer</summary>

   Dead time 5 s; time constant $17 - 5 = 12$ s; gain $6/2 = 3$.

   </details>

3. <!-- q: exact id="b6f2e8a1" answer="20" -->
   A loop has a pure delay of 0.1 s. Using the Padé approximation $e^{-sT} \approx (1 - sT/2)/(1 + sT/2)$, where is the right-half-plane zero?

   <details><summary>Answer</summary>

   At $s = 2/T = 20$. That zero caps the loop's speed, like any right-half-plane zero.

   </details>

4. <!-- q: mcq id="5d0a7c39" -->
   A step test gives dead time 8 s and time constant 6 s. How hard is this plant to control?

   - [ ] Easy: $\theta/\tau$ is below 0.2
   - [ ] Moderate: $\theta/\tau$ is about 0.5
   - [x] Hard: $\theta/\tau$ is above 1, and no PID tuning will make it fast
   - [ ] It can't be judged from a step test

   <details><summary>Answer</summary>

   $\theta/\tau = 8/6 = 1.33$, above 1: delay-dominated and genuinely hard.

   </details>

## Check your understanding: worked problems
<!-- bite: 8f1d3db6-297f-4935-a490-366d3fd34313 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="5ec261ce" answer="7.5" -->
   A dominant pair has real part $-2$. An extra pole sits at $-15$. What is the ratio of the extra pole's distance to the pair's real part, and does it pass the five-times rule?

   <details><summary>Answer</summary>

   Ratio $= 15/2 = \mathbf{7.5}$, which is more than five times, so the pair's formulas may be used.

   </details>

2. <!-- q: exact id="119eca84" answer="8" -->
   A loop has a pure delay of $T = 0.25$ s. Using the Padé approximation, where is its right-half-plane zero?

   <details><summary>Answer</summary>

   Zero at $s = 2/T = 2/0.25 = \mathbf{8}$, in the right half plane.

   </details>

3. <!-- q: gap id="1b0a6cc5" answers="4;7;5" -->
   A step test: output flat for 4 s, steepest tangent meets the final value at 11 s, an input step of 2 moves the output by 10. Dead time ___ s, time constant ___ s, gain ___.

   <details><summary>Answer</summary>

   Dead time 4 s; $\tau = 11 - 4 = 7$ s; $K = 10/2 = 5$. Note $\tau$ starts when the tangent leaves the flat part, not at $t = 0$.

   </details>

4. <!-- q: exact id="e8dd02d5" answer="0.5" -->
   A step test gives dead time $\theta = 3$ s and time constant $\tau = 6$ s. What is $\theta/\tau$?

   <details><summary>Answer</summary>

   $\theta/\tau = 3/6 = \mathbf{0.5}$ — neither the easy case (below about 0.2) nor the hard one (above about 1).

   </details>

5. <!-- q: sketch id="c6f1461a" -->
   Sketch the step response of $G(s) = 1.5e^{-4s}/(6s + 1)$ to an input step of 2 from rest. Mark the flat start, the time it reaches 63% of its final value, and the final value.

   <details><summary>Answer</summary>

   ![Answer step response flat for 4 seconds then rising with time constant 6 seconds to a final value of 3, passing 1.90 at 10 seconds.](images/ct-w30-15-sketch.svg)

   What to check:
   - Flat at zero until $t = 4$ s: the dead time comes first.
   - Final value $= 1.5 \times 2 = 3$.
   - 63% of 3 is 1.90, reached one time constant after the delay, at $t = 4 + 6 = 10$ s, not at 6 s.

   </details>

## Before moving on
<!-- bite: aafad689-04a2-4e02-86ea-1fe9206c37e9 -->

You can check the dominant-pole rule, cost a delay and fit a model to a step test. **Next:** [[control-theory/16-stability-1|16 — Stability 1: What Stability Means and Routh–Hurwitz]]. Every response so far has settled down. Raise the gain far enough and it won't: the next lesson says exactly when a loop goes unstable, and how to check before it happens.

## Related
<!-- bite: c0956efa-ed97-4488-b589-3365178a3f40 -->
- Previous: [[control-theory/14-time-response-1|14 — Time Response 1: First- and Second-Order Systems]] — the formulas this lesson stretches to real plants.

- [[control-theory/27-frequency-response-2|27 — Frequency Response 2: Loop Shaping, Bandwidth and Margins]]: delay and phase margin.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: a256fd5f-fc54-4505-90e6-6a37f183183a -->

**Level:** Intermediate. **Covers:** dominant poles, time delay and the Padé approximation, and reading a first-order-plus-dead-time model from a step test.

**Where it sits:** lesson 15 of 66, part 2 of 2 on time response.

**Source:** `[reference]`, assembled from standard control texts. Diagrams and numbers from `scripts/diagrams/control_theory.py`.
The new worked examples are pictured with `ct-w30-15-` images from `scripts/diagrams/control_wave30.py`, which asserts every ratio, zero and step-test number before drawing.
