---
id: c9e40556-b632-49c4-81f0-398ef1cc7cf3
---

# PID Control 1: The Three Terms

Lesson 20 showed feedback hides plant changes only where the loop gain is large. How do you shape that loop gain — deliberately, with three terms?

## Before you start
<!-- bite: a9e5f682-ece4-46e3-86c1-b28a6adda023 -->

You should have read [[control-theory/19-steady-state-error-2|19 — Steady-State Error 2: Non-Unity Feedback and Disturbances]], especially steady-state error and system type ([[control-theory/18-steady-state-error-1|18 — Steady-State Error 1: Test Inputs and Error Constants]]).

After this lesson you will be able to:

1. write the PID law and say what each of the three terms responds to;
2. explain why P alone leaves an offset and why I removes it;
3. describe integral windup, recognise its symptoms, and name three fixes;
4. explain why D is filtered and taken from the measurement, and when to leave it out.

Lesson 20's sensitivity picture is the reason the gains below are worth choosing well: loop gain is protection, and PID is how you place it.

## What PID control is
<!-- bite: 4c9a58b5-1862-458a-a7ab-a405e1377892 -->

Something like 95% of the control loops in industry are PID, and most of them are badly tuned. It's the controller you'll actually build.

The rule turns the error $e = r - y$ into a push $u$ by adding three terms:

$$u(t) = K_p e(t) + K_i \int_0^t e(\tau)\,d\tau + K_d \frac{de(t)}{dt}$$

1. **P, proportional**: responds to the error **now**. The main driving effort.
2. **I, integral**: responds to the error **built up over the past**. Removes the leftover offset.
3. **D, derivative**: responds to how fast the error is **changing**. Adds damping, like looking ahead.

A useful way to hold it: **P is the present, I is the past, D is the future.** In the Laplace domain the controller is $C(s) = K_p + K_i/s + K_d s$.

## Seeing the three terms
<!-- bite: 5e95fd90-2a53-4993-90f1-15e98933583a -->

![One error curve, e(t) = 2 e^(-t/2), read at t = 2 s. P uses the error now, 0.736; I uses the area under the curve so far, 2.528, shaded; D uses the slope now, -0.368, the dashed tangent. With Kp = 1, Ki = 0.5 and Kd = 1 the bars add to a push of 1.632.](images/sweep-pid-terms.svg)

One error curve, $e(t) = 2e^{-t/2}$, and the three terms read off it at $t = 2$ s. P looks at the height now: 0.736. I looks at the shaded area, everything that has built up since the start: 2.528. D looks at the slope of the dashed tangent: $-0.368$, the error is shrinking.

With $K_p = 1$, $K_i = 0.5$ and $K_d = 1$ the bars on the right are the three contributions: $0.736 + 1.264 - 0.368 = 1.632$. D is negative because the error is already falling, so it eases off the push before the error reaches zero.

## Think of it like this
<!-- bite: 46fefe18-3578-4229-8d4a-1bd7edb109d7 -->

You're filling a bucket to a line with a hose. **P**: the further below the line, the more you open the tap. **I**: if it's been below the line for ages, you open it a bit more each second, because clearly something's slowing you down. **D**: if the water is rising fast, you start closing the tap early so you don't overflow.

**Where the analogy stops working.** You'd stop "opening more each second" once the tap is fully open. A naive PID doesn't know the tap has a limit, keeps adding, and overflows badly later. That bug is called windup, and it's this lesson's most important part.

## Terms used in PID control
<!-- bite: acd6a2dd-bf77-418b-a88a-d6ab737ec001 -->

1. **Error $e$**: This is reference minus measurement, $e = r - y$. Every PID term is built from it, or from the measurement directly.
2. **Proportional band**: This is $PB = 100/K_p$ percent. It is the same knob as $K_p$, turned upside down: a 25% band means $K_p = 4$.
3. **Integral windup**: This is the integral building up uselessly while the actuator is saturated at its limit. Its symptom is a long overshoot after the output reaches the setpoint.
4. **Anti-windup**: This is any of the fixes that stop or unwind that build-up: conditional integration (clamping), back-calculation, or integral limits.
5. **Derivative kick**: This is the spike in $u$ when a setpoint *step* is differentiated. The fix is differentiating the measurement $-dy/dt$ instead of the error.
6. **Filtered derivative**: This is $K_ds/(1 + s/N)$, a derivative that stops growing above a corner frequency. Without it, sensor noise is amplified without limit.

## Worked example 1: the three terms at one instant
<!-- bite: fcc76fb7-a12f-4bbf-bd8f-e25867a27892 -->

**Formula.** $u = K_pe + K_i\int e\,dt + K_d\,de/dt$ (with $K_d$ on the measurement, $-K_d\,dy/dt$; here the slope given is $de/dt$ itself).

**Knowns:** at this instant $e = 1.5$, the error area built up so far is $\int e\,dt = 4.0$, and $de/dt = -0.3$. Gains: $K_p = 2$, $K_i = 0.5$, $K_d = 3$.

**Want:** each term's contribution and the total push $u = ?$

## Worked example 1 continued: the three terms at one instant
<!-- bite: 16b32d49-cb92-4901-8c7a-ea9837947e8c -->

**Put in the values.** P: $2 \times 1.5 = \mathbf{+3.0}$. I: $0.5 \times 4.0 = \mathbf{+2.0}$. D: $3 \times (-0.3) = \mathbf{-0.9}$ (negative: the error is already shrinking, so D eases off early). Total $u = 3.0 + 2.0 - 0.9 = \mathbf{4.1}$. If any term surprises you, it is usually D's sign.

![Bar chart of one PID push split into proportional plus 3.0, integral plus 2.0, derivative minus 0.9 and total 4.1.](images/ct-w30-21-we1-terms.svg)

## Proportional
<!-- bite: 1dff33e0-19ab-4819-aea6-56bc52d4f46f -->

$u = K_p e$: the bigger the error, the harder the push. Raising $K_p$ raises the loop gain, so the response is faster and the offset smaller. It has two failures.

**It leaves an offset.** This is our cruise control. If the error were zero, P would push zero, but the car needs 1000 N to hold 20 m/s against drag. So the error settles wherever $K_p e$ gives the force needed: 1.82 m/s with $K_p = 500$. Raising $K_p$ shrinks it but never removes it (lesson 18).

**It goes unstable at high gain.** On most real plants, keep raising $K_p$ and the loop starts to oscillate, then diverge. The gain where steady oscillation starts is the **ultimate gain** $K_u$, the basis of Ziegler–Nichols tuning (lesson 22).

Process engineers often quote the **proportional band**, $PB = 100/K_p$ percent instead. It is the same knob, turned upside down.

## Worked example 2: proportional offset: smaller, never zero
<!-- bite: 98f89c18-f77c-46ea-9d39-ccbb67a480d1 -->

**Formula.** Holding the plant needs a push $u_{hold}$; P-only control supplies it as $K_pe_{ss}$, so $e_{ss} = u_{hold}/K_p$.

**Knowns:** the plant needs a steady push of 80 units to hold its target. Try $K_p = 16$, then 80, then 800.

**Want:** the offset in each case $= ?$

## Worked example 2 continued: proportional offset: smaller, never zero
<!-- bite: c65e5dd2-3222-4ab8-acaa-abba1b57e866 -->

**Put in the values.** $K_p = 16$: $80/16 = \mathbf{5}$. $K_p = 80$: $\mathbf{1}$. $K_p = 800$: $\mathbf{0.1}$. Fivefold gains shrink the offset fivefold and never remove it — only the integrator, which keeps pushing at zero error, earns the zero (lesson 18's type-1 row).

![Bar chart of steady error against proportional gain for a plant needing a push of 80, showing errors 5, 1 and 0.1 at gains 16, 80 and 800.](images/ct-w30-21-we2-offset.svg)

## Integral
<!-- bite: 64e95800-e082-4d24-a458-3abed63b7f22 -->

$u = K_i \int e\,dt$: **it accumulates.** As long as any error is left, the integral keeps growing, so the push keeps rising until the error is gone. That's what kills the car's offset: the $1/s$ adds an integrator, making the loop type 1 (lesson 18).

![The cruise control from rest to 20 metres per second: proportional control alone settles at 18.18, while adding integral action brings the speed to exactly 20.](images/ct-car-p-vs-pi.svg)

It isn't free. **An integrator adds 90° of phase lag at every frequency**, and lag eats stability margin, so integral action always makes a loop less stable. Too much $K_i$ gives a slow hunting around the setpoint. And it responds to history: after a disturbance the integral must unwind, which is why an I-heavy loop overshoots on the way back.

## Integral windup: the classic bug
<!-- bite: a3bfd60d-e238-4468-80e8-60c7153b0f34 -->

If you implement one thing correctly, make it this.

The actuator saturates: the valve is fully open, the engine is at full force. But the error is still large, so the integrator keeps adding, building a number that means nothing, because the push can't go any higher.

Then the output finally reaches the setpoint. The error changes sign, but the integral is now huge, so the controller **holds the actuator at its limit well past the setpoint** while the integral slowly unwinds.

## Worked example 3: windup counted in units, before it is seen
<!-- bite: a8a8f9b3-2de0-4aba-bff6-48f28de18207 -->

**Formula.** While saturated, the integral contribution grows at $K_ie$ per second, whatever the actuator does.

**Knowns:** $K_i = 0.4$, error pinned at $e = 2$ while the actuator sits at its limit for 5 s. Afterwards the error flips to $-2$.

**Want:** the useless excess built up, and how long it takes to unwind $= ?$

## Worked example 3 continued: windup counted in units, before it is seen
<!-- bite: dab89af0-764a-4b94-acc2-6e79143ba160 -->

**Put in the values.** Growth rate $0.4 \times 2 = 0.8$ units/s, so excess $= 0.8 \times 5 = \mathbf{4.0}$ units of push the actuator never delivered. Unwinding at error $-2$ removes 0.8/s, taking **5 s** — during which the controller keeps demanding past-limit push. That is the overshoot in the car picture below, counted before it is simulated.

![Triangle plot of integral excess rising at 0.8 per second to 4.0 over five saturated seconds, then unwinding over the next five seconds.](images/ct-w30-21-we3-windup.svg)

## Windup in the car
<!-- bite: 5e3f6c35-1ada-40ba-97a4-ee397c711e46 -->

Here is the car's PI controller with the engine limited to 3000 N, run with and without a fix.

![The car accelerating from rest to 20 metres per second with the engine limited to 3000 newtons. With anti-windup it peaks at 20.23 metres per second; without anti-windup the integral builds up while the engine is at its limit and the car overshoots to 27.81 metres per second.](images/ct-windup.svg)

The symptom: big overshoot, and a long, unexplained delay before the controller responds to anything.

## Three fixes for windup
<!-- bite: b508e558-e2c0-4ce0-b4ca-885a6f26b839 -->

1. **Conditional integration (clamping).** Stop integrating whenever the output is saturated. Simplest, and usually enough.
2. **Back-calculation.** Feed the gap between what was commanded and what the actuator actually did back into the integrator, so it unwinds by itself.
3. **Integral limits.** Clamp the integral term to a fixed range. Crude, but easy to reason about.

Remember this one: **every real PID needs anti-windup.** A textbook PID without it will misbehave the first time it hits a limit, and it will hit a limit. In the car above, clamping cut the overshoot from 7.8 m/s to 0.23 m/s, with the same gains.

## Derivative
<!-- bite: b8c423c2-6f62-415d-a107-7bca0a0b50c0 -->

$u = K_d\,de/dt$ responds to how fast the error is changing, so it acts before the error is large. It adds damping: less overshoot, quicker settling, and extra stability margin, which lets you run a higher $K_p$ than you otherwise could.

It also has three problems, which is why D is often left at zero.

**Noise.** Differentiating multiplies each frequency by $\omega$, so fast sensor noise gets amplified hugely. On a noisy sensor, D is worse than useless. The fix is a **filtered derivative**, which stops differentiating above a corner frequency:

$$D(s) = \frac{K_d s}{1 + s/N}$$

with $N$ typically 8 to 20 times the loop's speed. Every practical PID filters its D term.

## Seeing why D is filtered
<!-- bite: dd6e0310-db41-4330-a831-4765b9da66a4 -->

![Top: a measurement, a slow 0.5 rad/s signal with 40 rad/s noise of size 0.02, barely visible. Middle: its plain derivative, where the noise grows to 0.8 and swamps the signal. Bottom: the filtered derivative with N = 4, where the signal comes through at 0.496 and the noise is cut to 0.08.](images/sweep-d-noise.svg)

Top: a measurement that looks clean. Riding on the slow wave is noise of size 0.02 at 40 rad/s, so small you can barely see it. Middle: its derivative. Differentiating multiplies each part by its frequency, so the slow wave becomes $0.5 \times 1 = 0.5$ but the noise becomes $40 \times 0.02 = 0.8$, bigger than the signal you wanted. Bottom: the filtered derivative with $N = 4$. The slow wave is almost untouched (0.496), and the noise is cut tenfold, to 0.08.

## Worked example 4: what a filtered derivative does to signal and noise
<!-- bite: 901054ea-dfce-41ce-9ef7-eaa725cd763b -->

**Formula.** Filtered derivative $|D(j\omega)| = K_d\omega/\sqrt{1 + (\omega/N)^2}$, against an unfiltered $K_d\omega$.

**Knowns:** $K_d = 2$, $N = 10$. Signal at $\omega = 2$ rad/s with amplitude 1; noise at $\omega = 100$ rad/s with amplitude 0.02.

**Want:** the filtered gain at both frequencies, and the noise amplitude out, filtered and plain $= ?$

## Worked example 4 continued: what a filtered derivative does to signal and noise
<!-- bite: f081bf20-17c4-496a-bd86-00248afe401b -->

**Put in the values.** Signal: $|D| = 4/\sqrt{1.04} = \mathbf{3.92}$ (plain would be 4.0 — barely touched). Noise: $|D| = 200/\sqrt{101} = \mathbf{19.9}$, so 0.02 of noise becomes **0.40** out, against $0.02 \times 200 = \mathbf{4.0}$ unfiltered. Tenfold noise reduction for a 2% signal change: that trade is the whole reason the filter exists, and $N$ between 8 and 20 is where it pays best.

![Magnitude against frequency for a filtered derivative with Kd equals 2 and N equals 10 flattening at 20, against a plain derivative rising linearly to 200 at omega equals 100.](images/ct-w30-21-we4-filter.svg)

## Derivative: kick and dead time
<!-- bite: f33343d9-653e-45b3-9a22-95862733fd7b -->

**Derivative kick.** A sudden setpoint change makes $de/dt$ momentarily infinite, and the output spikes. The fix is to differentiate the **measurement** instead. Since $e = r - y$ and $r$ is usually constant, $\dot{e} = -\dot{y}$ almost always:

$$u = K_p e + K_i \int e\,dt - K_d \frac{dy}{dt}$$

Note the minus sign. This is what you should write by default: it handles disturbances exactly the same and removes the kick.

**Dead time.** If the plant has a long delay, the derivative reacts to old news. Most process-control loops run PI, with no D, for exactly this reason.

So D earns its place on a clean sensor with a plant that wobbles, like the suspension. On the car, a first-order plant that can't wobble, it has nothing to do.

## Seeing derivative kick
<!-- bite: 8a02cfe1-535a-4d74-bd03-cfee2319029f -->

![The setpoint steps from 0 to 1 at t = 1 s on the plant 1/(s + 1)², with Kp = 2, Ki = 1, Kd = 1, computed every 0.01 s. Differentiating the error, red, the push spikes to 102 for one step. Differentiating the measurement, blue, it starts at Kp = 2.](images/sweep-d-kick.svg)

The same controller twice, on the plant $1/(s+1)^2$, computed every 0.01 s like a real one. At $t = 1$ s the setpoint jumps from 0 to 1. Red differentiates the error: the error jumped by 1 in one 0.01 s step, so the D term fires $1/0.01 = 100$, and the push spikes to 102. That's the kick, a hammer blow to the actuator. Blue differentiates the measurement, which can't jump, so its push starts at a calm $K_p \times 1 = 2$.

## Worked example 5: derivative kick, counted
<!-- bite: 266e596d-e073-4fb3-968d-83d0e0fd3a76 -->

**Formula.** In discrete code, a setpoint jump $\Delta r$ in one sample $\Delta t$ gives $de/dt \approx \Delta r/\Delta t$.

**Knowns:** setpoint jumps by 3 units in one 0.05 s sample; $K_d = 1.5$.

**Want:** the D-term spike if the error is differentiated, and if the measurement is $= ?$

## Worked example 5 continued: derivative kick, counted
<!-- bite: d37ed3d0-819c-4546-96e1-fc00ae405580 -->

**Put in the values.** On the error: $1.5 \times 3/0.05 = \mathbf{90}$ units of push for one sample — a hammer blow, against a proportional term of only $K_p \times 3$ (9 units at $K_p = 3$). On the measurement: the measurement cannot jump, so the term is **0** at that instant. Same controller, same gains, one term's input changed.

![Bar chart comparing a derivative-on-error spike of 90 units for one sample after a setpoint jump of 3, with zero for derivative-on-measurement and a proportional term of 9 for scale.](images/ct-w30-21-we5-kick.svg)

## Common pitfalls
<!-- bite: 66bf2081-307b-4a5f-b2e9-ce4fbd612b53 -->

1. **Expecting P to remove an offset.** Only an integrator does.
2. **Shipping a PID without anti-windup.** It will overshoot badly the first time the actuator saturates.
3. **Differentiating the error.** Use the measurement, and filter it.
4. **Adding D to a noisy or delay-heavy loop.** It makes things worse; use PI.
5. **Treating the terms as independent.** Adding I costs stability, which may force a lower $K_p$.

6. **Tuning the terms one at a time and stopping.** Adding I costs phase margin and may force $K_p$ down; the knobs interact, which is why lesson 22 tunes them as a set.

## Limits: three terms, three jobs, one loop
<!-- bite: a40a045d-2d1c-49f1-867c-bae5d7dcaef3 -->

- **P shrinks offset; only I removes it; D removes neither.** Any tuning that asks a term for another term's job will disappoint.

- **Every term's help is frequency-shaped.** I helps at low frequency and lags at high; D helps mid-range and amplifies noise above it (worked example 4).

- **Anti-windup is not optional garnish.** Worked example 3's 4 units of excess exist in every saturating loop that lacks one.

## Check your understanding
<!-- bite: efa70c05-1512-4f60-aae4-1f50b680c0b9 -->

Try each one before you open the answer.

1. <!-- q: mcq id="8f2a6c31" -->
   A heater under P-only control always settles 1.5 °C below the setpoint. What removes the offset?

   - [ ] Doubling $K_p$
   - [x] Adding an integral term
   - [ ] Adding a derivative term
   - [ ] Filtering the sensor

   <details><summary>Answer</summary>

   An integral term. More $K_p$ only shrinks the offset; the integrator keeps pushing until the error is exactly zero.

   </details>

2. <!-- q: exact id="d61c7b08" answer="25" accept="25%" -->
   A controller has $K_p = 4$. What is its proportional band, in percent?

   <details><summary>Answer</summary>

   $PB = 100/K_p = 25\%$.

   </details>

3. <!-- q: mcq id="2b95e4d7" -->
   A tank level loop overshoots hugely after the inlet valve has been fully open for a long time, then takes ages to respond. What is the most likely cause?

   - [ ] Derivative kick
   - [x] Integral windup
   - [ ] Too little proportional gain
   - [ ] Sensor noise

   <details><summary>Answer</summary>

   Integral windup. While the valve was at its limit the integral kept growing, and it must unwind before the controller can close the valve.

   </details>

4. <!-- q: gap id="5a0e9f72" answers="measurement|output|y;filtered|filter" -->
   To avoid derivative kick, take the D term from the ___ instead of the error, and to stop it amplifying noise, it must be ___.

   <details><summary>Answer</summary>

   From the measurement (the output $y$), and filtered.

   </details>

5. <!-- q: open id="c2e8d4a6" -->
   Why do most process-control loops, such as temperature in a large tank, use PI rather than PID?

   <details><summary>Answer</summary>

   They have long dead times and noisy measurements. The derivative would react to old, noisy information, adding jitter without useful damping, so D is left at zero.

   </details>

## Check your understanding: worked problems
<!-- bite: 46f2f005-2703-4623-9e67-1c12e9616e88 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="8db62743" answer="8" -->
   At one instant $e = 2$, $\int e\,dt = 3$, $de/dt = -0.5$, with $K_p = 3$, $K_i = 1$, $K_d = 2$. What is $u$?

   <details><summary>Answer</summary>

   $u = 3 \times 2 + 1 \times 3 + 2 \times (-0.5) = 6 + 3 - 1 = \mathbf{8}$.

   </details>

2. <!-- q: exact id="3d12c799" answer="5" -->
   A plant needs a steady push of 60 units to hold target. With P-only control at $K_p = 12$, what is the steady error?

   <details><summary>Answer</summary>

   $e_{ss} = 60/12 = \mathbf{5}$. Raising $K_p$ would shrink it; only an integrator removes it.

   </details>

3. <!-- q: exact id="26465cb2" answer="6" -->
   While saturated, $K_i = 0.5$ and $e = 3$ for 4 s. How much integral excess (in push units) builds up?

   <details><summary>Answer</summary>

   Rate $0.5 \times 3 = 1.5$/s for 4 s: $1.5 \times 4 = \mathbf{6}$ units.

   </details>

4. <!-- q: exact id="0152583f" answer="10.6066" sigfigs="3" -->
   A filtered derivative has $K_d = 3$, $N = 5$. What is $|D(j\omega)|$ at $\omega = 5$ rad/s?

   <details><summary>Answer</summary>

   $|D| = (3 \times 5)/\sqrt{1 + (5/5)^2} = 15/\sqrt{2} = \mathbf{10.6}$ (plain derivative would also give 15 here; the filter's win grows with $\omega$).

   </details>

5. <!-- q: sketch id="d79c6837" -->
   Sketch $e(t) = 3e^{-t/3}$ and, at $t = 3$ s, mark: the error value, the tangent slope, and the shaded area under the curve from 0 to 3 s. Then compute $u$ there for $K_p = 2$, $K_i = 0.25$, $K_d = 2$.

   <details><summary>Answer</summary>

   ![Answer sketch of e equals 3 exp(-t over 3) with the tangent at t equals 3 seconds, area 5.69 under the curve, and error 1.10 at that instant.](images/ct-w30-21-sketch.svg)

   What to check:
   - At $t = 3$: $e = 3e^{-1} \approx 1.10$.
   - Tangent slope $de/dt = -e^{-1} \approx -0.368$.
   - Area $\int_0^3 e\,dt = 9(1 - e^{-1}) \approx 5.69$.
   - $u = 2(1.10) + 0.25(5.69) + 2(-0.368) \approx 2.21 + 1.42 - 0.74 = 2.89$.

   </details>

## Before moving on
<!-- bite: aa83a372-1a25-4790-9596-6c454c49a4c3 -->

You can say what each term does, explain windup and its fixes, and say when to drop D. **Next:** [[control-theory/22-pid-control-2|22 — PID Control 2: Tuning and Implementation]], which picks the three gains and turns the law into code that works on a real controller.

## Related
<!-- bite: df9931ca-7d33-45e4-b2c1-aa44ed60437a -->
- Previous: [[control-theory/20-sensitivity-to-parameter-changes|20 — Sensitivity to Parameter Changes]] — why shaping loop gain is worth three terms.

- [[control-theory/18-steady-state-error-1|18 — Steady-State Error 1: Test Inputs and Error Constants]]: the steady-state error the I term removes.
- [[control-theory/27-frequency-response-2|27 — Frequency Response 2: Loop Shaping, Bandwidth and Margins]]: what I and D do to phase.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: ba84af2b-62ff-46e5-a1db-87fb0fda235e -->

**Level:** Intermediate. **Covers:** the PID law, what P, I and D each do, integral windup and its fixes, the filtered derivative, and derivative on measurement, worked on the cruise control.

**Where it sits:** lesson 21 of 66, part 1 of 2 on PID control.

**Source:** `[reference]`, assembled from standard control texts. Diagrams and numbers from `scripts/diagrams/control_theory.py`, which simulates the same controller as lesson 22's program.
The new worked examples are pictured with `ct-w30-21-` images from `scripts/diagrams/control_wave30.py`, which asserts every term, offset, windup excess and filter gain before drawing.
