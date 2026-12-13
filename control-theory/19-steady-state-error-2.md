---
id: 5898cbf7-cf77-4aff-b6c9-1b0ed8304001
---

# Steady-State Error 2: Non-Unity Feedback and Disturbances

Lesson 18 assumed the sensor feeds the output back perfectly and nothing else pushes the plant. What changes when the sensor lies a little — or a load pushes back?

## Before you start
<!-- bite: b5d70650-79bf-4dbd-a15a-2c8f810c3684 -->

You should have read [[control-theory/18-steady-state-error-1|18 — Steady-State Error 1: Test Inputs and Error Constants]] and [[control-theory/11-block-diagrams-3|11 — Block Diagrams 3: Multiple Inputs and Disturbances]] (disturbance inputs).

After this lesson you will be able to:

1. define the error of a non-unity feedback system and convert it to an equivalent unity-feedback system;
2. compute its steady-state error, including a negative one;
3. find the steady-state error caused by a step disturbance;
4. say which part of the loop must hold the gain or integrator to reject a disturbance.

## What non-unity feedback and disturbances do
<!-- bite: 2ba4b75d-e759-4de7-b66e-139f7f560465 -->

Lesson Steady-State Error 1 assumed unity feedback ($H = 1$) and a reference as the only input. Real loops break both: sensors have their own dynamics and gains, so $H \ne 1$, and disturbances act on the plant. This lesson extends the error calculation to both.

## Think of it like this
<!-- bite: b27e2bc8-1884-4d88-a8f6-d071f46bed6a -->

You're steering a boat towards a buoy using a compass that reads a few degrees off. You'll faithfully steer to where the compass says the buoy is, and miss the real one. A non-unity feedback path is like that compass. And a side current pushing the boat is a disturbance: how much it pushes you off depends on how hard you steer back, and on where your steering acts.

**Where the analogy stops working.** A compass error is a fixed offset. A feedback path $H(s)$ can also change with frequency, so it shapes the transient as well as the final value.

## Terms used in non-unity feedback and disturbances
<!-- bite: 25e7aaf0-0785-49cb-94d1-785f823e54c4 -->

1. **True error**: This is $E = R - C$, reference minus actual output. It is what you care about, and it is not always the signal fed into the comparison.
2. **Actuating signal**: This is $R - HC$, reference minus what the sensor reports. The error constants of lesson 18 are defined for loops where this equals the true error, which needs $H = 1$.
3. **Equivalent unity-feedback path $G_e$**: This is a made-up forward path $G/(1 + GH - G)$ whose unity-feedback loop has the same closed-loop response as yours. Its error constants give the true error.
4. **Disturbance error $e_D$**: This is the steady offset a step disturbance leaves. To shrink it you grow the controller's steady gain, $\lim_{s\to0} G_1(s)$, before the disturbance entry point.

## The error with non-unity feedback
<!-- bite: ba7aa4e8-740b-41fb-a075-20095578dd56 -->

With forward path $G$ and feedback $H$, the actuating signal is $R - HC$, but the **error** we care about is still $E = R - C$: how far the output is from what we asked for. To use the error constants, rewrite the loop as unity feedback with an equivalent forward path $G_e$ chosen so that the closed loop is unchanged:

$$\frac{G_e}{1 + G_e} = \frac{G}{1 + GH} \quad\Longrightarrow\quad G_e(s) = \frac{G(s)}{1 + G(s)H(s) - G(s)}$$

Then find $K_p$, $K_v$ or $K_a$ from $G_e$ as before.

## Seeing the equivalent loop
<!-- bite: a7b6e1a8-bd43-4fb4-b1c5-445ad2819431 -->

![Top: the real loop, forward path G and sensor H in the feedback. Bottom: a unity-feedback loop with the equivalent forward path G_e = G/(1 + GH - G). Same closed-loop response; because the bottom loop has unity feedback, the error constants apply to G_e.](images/sweep-nonunity-equiv.svg)

Top: the loop you have, with the sensor $H$ in the feedback path. Bottom: a made-up loop with plain unity feedback and $G_e$ in front. The two give the same $C/R$, but only in the bottom one is the signal fed into the comparison the real output, so only there is "reference minus what's fed back" the true error. That's why the error constants are taken from $G_e$.

## Worked example 1: a constant sensor gain: the positive-error case
<!-- bite: 83988a6c-7fc3-4457-8502-f208a08a078b -->

**Formula.** Closed-loop DC gain is $G(0)/[1 + G(0)H]$; true error is $1 - C/R$ for a unit step. Cross-check with $G_e(0) = G(0)/[1 + G(0)H - G(0)]$ and $e_{ss} = 1/[1 + G_e(0)]$.

**Knowns:** $G(s) = 20/(s + 4)$, constant sensor $H = 2$, unit step.

**Want:** the settled output, the true error, and the $G_e$ cross-check $= ?$

## Worked example 1 continued: a constant sensor gain: the positive-error case
<!-- bite: 9c5162be-bbbc-4b64-909e-5340f7ab3bcc -->

**Put in the values.** $G(0) = 5$. Settled output $C = 5/(1 + 5 \times 2) = 5/11 = \mathbf{0.455}$, so $e_{ss} = 1 - 0.455 = \mathbf{0.545}$. Cross-check: $G_e(0) = 5/(1 + 10 - 5) = 5/6$, and $1/(1 + 5/6) = 6/11 = 0.545$. Same answer both ways — the sensor over-reports by 2, so the loop stops with the output barely half of what was asked.

![Step response of G equals 20 over (s plus 4) with sensor gain 2, settling at 0.455 against a unit reference for an error of 0.545.](images/ct-w30-19-we1-nonunity.svg)

## Worked: a negative error
<!-- bite: e69b3e2f-193f-4bc1-b8c9-0e3d7acdbff4 -->

$G(s) = \dfrac{100}{s(s + 10)}$ with $H(s) = \dfrac{1}{s + 5}$, and a unit step. First check stability: $1 + GH = 0$ gives $s^3 + 15s^2 + 50s + 100 = 0$, and Routh's cubic test $15 \times 50 > 100$ passes.

$$G_e = \frac{100(s + 5)}{s^3 + 15s^2 - 50s - 400}$$

This is type 0, with $K_p = G_e(0) = 500/(-400) = -1.25$, so

$$e_{ss} = \frac{1}{1 + K_p} = \frac{1}{-0.25} = -4$$

A negative error means the output settles **above** the reference: at 5 for a reference of 1. Predict why: the feedback path has DC gain $H(0) = 0.2$, so the loop "sees" only a fifth of the output, and keeps pushing until that fifth matches the reference.

## Seeing the output settle at 5
<!-- bite: fd7d5c2f-6146-438f-a79d-691f40a3c937 -->

![The loop G = 100/(s(s + 10)) with sensor H = 1/(s + 5), after a unit step: the output settles at 5, not 1, so the error is 1 - 5 = -4. The sensor passes only 0.2 of the output back.](images/sweep-negative-error.svg)

The worked loop, simulated. The output overshoots a little and settles at 5, four above the reference: that's $e_{ss} = -4$. The orange note on the right is the reason: the sensor's DC gain is $H(0) = 1/5 = 0.2$, and the loop is happy once $0.2 \times 5 = 1$ matches the reference.

## Worked example 2: a dynamic sensor: the negative-error case, with fresh numbers
<!-- bite: 89345e58-4655-48b6-80e8-feb092cf4382 -->

**Formula.** With an integrator in $G$, the loop drives $HC$ to $R$ in steady state, so $C$ settles at $1/H(0)$ and the error is $1 - 1/H(0)$ for a unit step.

**Knowns:** $G(s) = 60/[s(s + 6)]$, sensor $H(s) = 1/(s + 4)$, unit step. (Stability first: $1 + GH = 0$ gives $s^3 + 10s^2 + 24s + 60$, and $10 \times 24 > 60$.)

**Want:** $H(0)$, the settled output, and $e_{ss} = ?$

## Worked example 2 continued: a dynamic sensor: the negative-error case, with fresh numbers
<!-- bite: f8e89bbf-b633-4ba1-a237-2a7cbc6942a9 -->

**Put in the values.** $H(0) = 1/4 = \mathbf{0.25}$: the sensor passes back only a quarter of the output. The loop is satisfied when $0.25C = 1$, i.e. $C = \mathbf{4}$, so $e_{ss} = 1 - 4 = \mathbf{-3}$. Negative error, positive overshoot for good: the output settles *above* the reference, exactly as the worked example below found with different numbers.

![Step response of G equals 60 over s(s plus 6) with sensor 1 over (s plus 4), settling at 4 against a unit reference for an error of minus 3.](images/ct-w30-19-we2-neg.svg)

## Errors caused by disturbances
<!-- bite: 28dc6bf4-014b-4399-ac48-44c83b8f132f -->

With a controller $G_1$ and plant $G_2$, and a disturbance $D$ added between them, Block Diagrams 3 gave $C = \dfrac{G_1G_2R + G_2D}{1 + G_1G_2}$. The error $E = R - C$ is then

$$E(s) = \frac{1}{1 + G_1G_2}R(s) - \frac{G_2}{1 + G_1G_2}D(s)$$

For a unit-step disturbance alone, the final value theorem gives

$$e_D = -\frac{1}{\displaystyle\lim_{s\to0}\frac{1}{G_2(s)} + \lim_{s\to0}G_1(s)}$$

In words: **to make the disturbance's error small, make the controller's DC gain large, or the plant's DC gain small.** An integrator in the *controller* makes $\lim G_1 = \infty$ and removes the disturbance error entirely; an integrator in the plant doesn't help in the same way.

## Seeing where the disturbance enters
<!-- bite: 4087f452-78b0-42f6-81a8-5a22b5d7596f -->

![The error R - C goes through the controller G1; the disturbance D is added between controller and plant; the sum goes through the plant G2 to C, which is fed back.](images/sweep-disturbance-loop.svg)

The disturbance $D$ comes in between the controller and the plant, like a hill pushing on a car. The controller only sees the error, so it can only fight $D$ after $D$ has moved the output. How hard it can fight in steady state is $G_1$ at $s = 0$, which is why $\lim G_1$ sits in the bottom of $e_D$.

## Worked: a disturbance on a position loop
<!-- bite: f430c2d2-c5f7-44b8-8300-4ccee12f9980 -->

$G_1 = 1000$ (a proportional controller) and $G_2 = \dfrac{1}{s(s + 25)}$. The plant has an integrator, so $\lim 1/G_2 = 0$, and

$$e_D = -\frac{1}{0 + 1000} = -0.001$$

A unit-step load pushes the output 0.001 off its target for good. Raise the gain to 10000 and it's 0.0001; give the controller an integrator and it's zero.

## Seeing the load pushed off
<!-- bite: f96c57f6-d4a4-4ac6-ad2a-b7510d17b6bd -->

![A unit-step load on the position loop G2 = 1/(s(s + 25)), output in thousandths. G1 = 1000: pushed 0.001 off for good. G1 = 10000: 0.0001. G1 = 1000(1 + 1/s), with an integrator: the push is worked off to zero.](images/sweep-disturbance-response.svg)

The three controllers from the worked example, each hit by the same unit-step load (output in thousandths). Gain 1000 (orange) gets knocked to 0.001 and stays there. Gain 10000 (blue) only gets knocked to 0.0001. The green one adds an integrator, $G_1 = 1000(1 + 1/s)$: it gets knocked just as hard at first, then keeps pushing until the output is back at zero.

## Worked example 3: a step disturbance through a proportional controller
<!-- bite: fb456865-e6cb-4a3f-8abf-78fa0a429490 -->

**Formula.** For a unit-step disturbance entering between controller $G_1$ and plant $G_2$: $e_D = -1/[1/G_2(0) + G_1(0)]$ (with an integrator in $G_1$, $e_D = 0$).

**Knowns:** $G_1 = 200$ (proportional), $G_2 = 3/(s + 5)$.

**Want:** $e_D$ $= ?$

## Worked example 3 continued: a step disturbance through a proportional controller
<!-- bite: c5ff4f23-1bed-4ffb-9efb-dd06a771090b -->

**Put in the values.** $1/G_2(0) = 5/3 = 1.67$, so $e_D = -1/(1.67 + 200) = -1/201.67 = \mathbf{-0.00496}$. In words: a unit load pushes the output $+0.00496$ off target, permanently. The minus sign is the error's sign ($r - c$), not a mistake.

![Load-only response with proportional controller gain 200 and plant 3 over (s plus 5), settling at 0.00496 for a unit step load.](images/ct-w30-19-we3-dist.svg)

## Worked example 4: where the integrator must sit (the placement slip)
<!-- bite: 223c8bc8-fc4f-42fb-93ae-01fa71de8a60 -->

**Formula.** Same $e_D$ formula. It rewards a large $\lim G_1$ — gain *before* the disturbance enters — and ignores an integrator after it.

**Knowns:** plant $G_2 = 3/(s + 5)$, unit-step load. Controller A: $G_1 = 200(1 + 1/s)$ (integrator in the controller). Controller B: $G_1 = 200$ but plant $G_2 = 3/[s(s + 5)]$ (integrator in the plant).

**Want:** $e_D$ for A and for B $= ?$

## Worked example 4 continued: where the integrator must sit (the placement slip)
<!-- bite: 1a21c021-caec-4d47-9bff-c962241c0181 -->

**Put in the values.** A: $\lim G_1 = \infty$, so $e_D = \mathbf{0}$ — the integrator keeps pushing until the load's offset is worked off. B: $1/G_2(0) = 0$ but $G_1(0) = 200$, so $e_D = -1/200 = \mathbf{-0.005}$, a permanent offset. Same word "integrator", opposite results: placement relative to the disturbance entry is everything.

![Load-only responses: with an integrator in the controller the offset decays to zero, with an integrator in the plant instead it settles at 0.005.](images/ct-w30-19-we4-place.svg)

## Common pitfalls
<!-- bite: 17ae1b96-0cff-4da7-8b44-b0d45ffe6b59 -->

1. **Using $G$ instead of $G_e$** for a non-unity loop.
2. **Reading a negative error as a mistake.** It means the output overshoots the reference for good.
3. **Putting the integrator in the wrong place.** It must sit before the disturbance enters to reject it.
4. **Skipping the stability check.** The final value theorem needs a stable loop.

5. **Using $G(0)$ where $G_e(0)$ belongs, once turned round.** Worked example 1 computes the error both ways ($0.545$); if your two routes disagree, the $G_e$ route is the one to trust.
6. **Reading $e_D < 0$ as an error in the algebra.** It means the disturbance pushed the output *up*; $e = r - c$ is negative whenever $c$ ends above $r$.

## Limits: errors are loop-shape facts
<!-- bite: fb490fd2-4244-4478-ad5a-38980f4cb06d -->

- **$G_e$ equivalence is exact, but only for the loop drawn.** Move the disturbance entry point and every "$\lim G_1$" conclusion moves with it.

- **A sensor with dynamics shapes the transient too.** $H(s)$ is not just a DC gain; lesson 27's frequency view is where that bites.

- **Disturbance rejection bought with controller gain spends stability margin,** exactly as lesson 22's tuning trades warn. There is no free steady-state accuracy.

## Check your understanding
<!-- bite: 3b4f60dd-6ec2-46fa-9aa5-9e45949f525e -->

Try each one before you open the answer.

1. <!-- q: exact id="2e9b7f40" answer="0.52381" accept="11/21" sigfigs="3" -->
   A loop has $G(s) = 10/(s + 1)$ and a constant feedback gain $H = 2$. What is the steady-state error $R - C$ to a unit step?

   <details><summary>Answer</summary>

   $C/R = 10/(s + 21)$, so $C$ settles at $10/21$ and $e_{ss} = 1 - 10/21 = 11/21 = 0.524$. With $G_e = 10/(s + 11)$: $1/(1 + 10/11) = 11/21$ too.

   </details>

2. <!-- q: exact id="a6c34d18" answer="-0.019231" accept="−0.019231|-1/52|−1/52" sigfigs="3" -->
   A controller $G_1 = 50$ drives a plant $G_2 = 2/(s + 4)$. What steady-state error does a unit-step disturbance (entering between them) cause?

   <details><summary>Answer</summary>

   $e_D = -1/(1/G_2(0) + G_1(0)) = -1/(2 + 50) = -0.0192$.

   </details>

3. <!-- q: mcq id="7d0f5b29" -->
   Where must an integrator be placed to remove the steady-state error caused by a step disturbance entering just before the plant?

   - [x] In the controller, before the disturbance enters
   - [ ] In the plant, after the disturbance enters
   - [ ] In the feedback path
   - [ ] Anywhere in the loop

   <details><summary>Answer</summary>

   In the controller: it makes $\lim G_1 = \infty$, so $e_D = 0$.

   </details>

4. <!-- q: gap id="f3b8e061" answers="above|higher|over" -->
   A negative steady-state error means the output settles ___ the reference.

   <details><summary>Answer</summary>

   Above. $e = r - c < 0$ means $c > r$.

   </details>

5. <!-- q: open id="49e1c7a6" -->
   Why is the equivalent forward path $G_e = G/(1 + GH - G)$ needed for a non-unity feedback loop?

   <details><summary>Answer</summary>

   The error constants are defined for unity feedback, where the actuating signal equals the true error $R - C$. With $H \ne 1$ they differ. $G_e$ is the forward path of a unity-feedback loop with the same closed-loop transfer function, so its error constants give the true error.

   </details>

## Check your understanding: worked problems
<!-- bite: df333a37-c649-4172-b60f-710bb1385e5b -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="edec8ad4" answer="0.545455" sigfigs="3" -->
   A loop has $G(s) = 15/(s + 3)$ and constant feedback $H = 2$. What is the true steady-state error $R - C$ to a unit step?

   <details><summary>Answer</summary>

   $G(0) = 5$, settled $C = 5/(1 + 10) = 5/11$, so $e_{ss} = 1 - 5/11 = 6/11 = \mathbf{0.545}$.

   </details>

2. <!-- q: exact id="23154ea6" answer="-0.009804" sigfigs="3" -->
   A controller $G_1 = 100$ drives a plant $G_2 = 2/(s + 4)$. What steady-state error does a unit-step disturbance entering between them cause?

   <details><summary>Answer</summary>

   $e_D = -1/[1/G_2(0) + G_1] = -1/[2 + 100] = -1/102 = \mathbf{-0.00980}$.

   </details>

3. <!-- q: exact id="654f6d1d" answer="-0.333333" sigfigs="3" -->
   $G(s) = 20/(s + 5)$ with constant $H = 0.5$. Find $G_e(0)$ and hence the true error to a unit step.

   <details><summary>Answer</summary>

   $G(0) = 4$; $G_e(0) = 4/(1 + 2 - 4) = -4$; $e_{ss} = 1/(1 - 4) = -1/3 = \mathbf{-0.333}$. Negative: the loop under-reports, so the output settles above the reference.

   </details>

4. <!-- q: exact id="57e19b4b" answer="0" -->
   A controller is $G_1 = 100(1 + 2/s)$ and the plant is $G_2 = 2/(s + 4)$ (a disturbance enters between them). What steady-state error does a unit-step disturbance cause?

   <details><summary>Answer</summary>

   $\lim_{s\to0} G_1(s) = \infty$ (the integrator), so $e_D = -1/\infty = \mathbf{0}$. The integrator sits before the disturbance entry — that placement is what earns the zero.

   </details>

5. <!-- q: sketch id="308548ff" -->
   Sketch the unit step response of the loop $G(s) = 12/(s + 3)$ with constant sensor $H = 3$ in the feedback. Mark where it settles.

   <details><summary>Answer</summary>

   ![Answer step response of G equals 12 over (s plus 3) with sensor gain 3 settling at 0.308 against a unit reference.](images/ct-w30-19-sketch.svg)

   What to check:
   - Settled value: $G(0) = 4$, so $C = 4/(1 + 4 \times 3) = 4/13 \approx 0.308$.
   - True error $= 1 - 0.308 = 0.692$, positive: the sensor over-reads by 3, so the loop stops early.
   - Shape is first-order-like (one closed-loop pole at $-39$): fast rise, no overshoot.

   </details>

## Before moving on
<!-- bite: b134ebd3-9a14-4641-8096-b615b3527f0f -->

You can find the steady-state error of any linear loop, from any input. **Next:** [[control-theory/20-sensitivity-to-parameter-changes|20 — Sensitivity to Parameter Changes]], which asks what happens when the plant's own numbers drift instead of the sensor's.

## Related
<!-- bite: b298409c-cf5c-4700-9e24-ace5c70112ac -->
- Previous: [[control-theory/18-steady-state-error-1|18 — Steady-State Error 1: Test Inputs and Error Constants]] — the unity-feedback formulas this lesson extends.

- [[control-theory/11-block-diagrams-3|11 — Block Diagrams 3: Multiple Inputs and Disturbances]]: disturbance transfer functions.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: c983581d-abfd-46ce-af0b-98732aa8ff4b -->

**Level:** Intermediate. **Covers:** error in non-unity feedback, the equivalent unity-feedback system, a negative error, disturbance-induced error, and where integrators must sit.

**Where it sits:** lesson 19 of 66, part 2 of 2 on steady-state error.

**Source:** the author's course notes, A. M. Hussein, *Control Engineering*, Benha University, chapter 8 (section 4 and the disturbance objective); worked examples after N. S. Nise. Numbers checked in `scripts/diagrams/control_theory.py`.
The new worked examples are pictured with `ct-w30-19-` images from `scripts/diagrams/control_wave30.py`, which asserts every $G_e$, settled value and disturbance error before drawing.
