---
id: 12f681af-d4ee-4fa9-95b6-ea44451e8b05
---

# Steady-State Error 1: Test Inputs and Error Constants

Lesson 17 could design a loop that stays stable. But a stable loop can still settle in the wrong place — where exactly, and what decides it?

## Before you start
<!-- bite: bfa7513f-f81f-4ea6-9551-5e4615ece7c7 -->

You should have read [[control-theory/15-time-response-2|15 — Time Response 2: Dominant Poles, Delay and Step Tests]], and know the final value theorem: $\lim_{t\to\infty}f(t) = \lim_{s\to0}sF(s)$ for a stable system. You should be able to check that a loop is stable ([[control-theory/16-stability-1|16 — Stability 1: What Stability Means and Routh–Hurwitz]]), because the final value theorem only works on a stable loop.

After this lesson you will be able to:

1. name the standard test inputs and their transforms;
2. compute the position, velocity and acceleration error constants $K_p$, $K_v$ and $K_a$;
3. find the steady-state error for a step, ramp or parabola from the system type;
4. choose a gain to meet a steady-state error specification.

## What steady-state error is
<!-- bite: 233103b9-5549-4326-abb2-3f37430416f5 -->

Does the output actually reach the reference? For a unity-feedback loop with loop gain $L(s)$, the error left once everything settles is

$$e_{ss} = \lim_{s\to 0} \frac{s\,R(s)}{1 + L(s)}$$

The answer depends on the loop's **type**: the number of integrators ($1/s$ factors) in $L(s)$. For a step of size 1, $R(s) = 1/s$, and the formula becomes $e_{ss} = 1/(1 + L(0))$. With no integrator, $L(0)$ is a finite number called the **position constant** $K_p$, and some error is always left.

## Seeing the gap
<!-- bite: e9403bc9-f633-4f15-ba80-3340bb82bd76 -->

![A unit step reference, dashed. With loop gain L = 2/(s + 1), no integrator, the output settles at 2/3, leaving an error of 1/3. With L = 2/(s(s + 1)), one integrator, the output wobbles but ends exactly at 1.](images/sweep-sse-type0-type1.svg)

Two loops given the same unit step. The orange one, $L = 2/(s + 1)$, has no integrator: $L(0) = 2$, so it stops $1/(1 + 2) = 1/3$ short, and stays there. The blue one, $L = 2/(s(s + 1))$, has an integrator: it wobbles on the way, but it ends exactly on the line. That one $1/s$ is the whole difference.

## Think of it like this
<!-- bite: cabc3eaf-f586-40f5-97e4-c52159be61db -->

Ask a friend to walk beside you. If you stand still, they can stop exactly next to you. If you walk steadily, a lazy friend lags a little behind, always the same distance. If you keep speeding up, they fall further and further behind. How far behind they end up depends on what you do (the input) and how quick they are to catch up (the system).

**Where the analogy stops working.** A friend can decide to try harder. A control loop's ability to keep up is fixed by its structure: specifically, by how many integrators it contains.

## Terms used in steady-state error
<!-- bite: aa022bb3-1eac-4281-9a48-550db41d0a64 -->

1. **Steady-state error $e_{ss}$**: This is the gap left between reference and output once the response has settled. It is defined only for a stable loop.
2. **System type**: This is the number of integrators, meaning poles at the origin, in the loop transfer function $L(s)$. Each one removes steady-state error for one more kind of input.
3. **Position constant $K_p$**: This is $L(0)$, the loop gain at steady state. A unit step then leaves $e_{ss} = 1/(1 + K_p)$.
4. **Velocity constant $K_v$** and **acceleration constant $K_a$**: These are the finite limits $\lim sL(s)$ and $\lim s^2L(s)$. A unit ramp leaves $1/K_v$; a unit parabola leaves $1/K_a$.
5. **Final value theorem**: This is the rule $\lim_{t\to\infty} f(t) = \lim_{s\to 0} sF(s)$. It needs every closed-loop pole in the left half plane, or it returns a meaningless number.

## Test inputs
<!-- bite: 25f55ea1-d6b2-478c-95fc-df840f6a54db -->

Real inputs are messy, so systems are judged on simple **test signals** (chapter 7 of the course notes):

1. **Step**, $r(t) = 1$, $R(s) = 1/s$: a sudden change of setpoint.
2. **Ramp**, $r(t) = t$, $R(s) = 1/s^2$: a steadily moving target, like tracking a satellite.
3. **Parabola**, $r(t) = \tfrac12t^2$, $R(s) = 1/s^3$: a steadily accelerating target.
4. **Impulse**, $R(s) = 1$: a sudden shock. **Sinusoid**: used in frequency response (lesson 26).

The response to any of them has two parts: the **natural (transient)** part, which dies away if the system is stable, and the **forced (steady-state)** part, which remains. This lesson is about the forced part.

## The car's missing 1.82 m/s
<!-- bite: 41ce72c1-ca51-4e8b-9450-5abf74375777 -->

Now the cruise control. The loop gain is the controller times the plant: $L(s) = 500 \times 1/(1000s + 50)$. There's no integrator, so it is type 0, and

$$K_p = L(0) = 500/50 = 10, \qquad e_{ss} = \frac{1}{1 + 10} = \frac{1}{11}$$

For a 20 m/s reference that's $20/11 = 1.82$ m/s short: exactly the 18.18 m/s from lesson 01.

![The cruise control under proportional control, rising from rest towards 18.18 metres per second and staying there, 1.82 metres per second below the 20 metre per second reference.](images/ct-car-offset.svg)

Raising the gain shrinks the gap but never removes it: with gain 5000, $K_p = 100$ and the car is still 0.2 m/s short. To remove it, the loop needs an integrator.

## Worked example 1: a position constant and a scaled step
<!-- bite: 5bacbbba-6658-4085-9523-162a27d8b499 -->

**Formula.** Type 0: $K_p = L(0)$, and a step of size $A$ leaves $e_{ss} = A/(1 + K_p)$.

**Knowns:** $G(s) = 40/(s + 4)$ with unity feedback, so $L = G$.

**Want:** $K_p$, and $e_{ss}$ for a unit step and for a step of 5 $= ?$

## Worked example 1 continued: a position constant and a scaled step
<!-- bite: 8102fd89-7357-49c4-adc3-c62613919ded -->

**Put in the values.** $K_p = 40/4 = \mathbf{10}$. Unit step: $e_{ss} = 1/11 = \mathbf{0.091}$ (output settles at 0.909). Step of 5: $e_{ss} = 5/11 = \mathbf{0.455}$ (settles at 4.545). Forgetting the input's size — pitfall 2 in the list below — understates the second answer fivefold.

![Step responses of the closed loop 40 over (s plus 44), a unit step settling at 0.909 and a step of 5 settling at 4.55.](images/ct-w30-18-we1-kp.svg)

## The integrator table
<!-- bite: e254a6cd-f1d3-4345-bf34-88918684c294 -->

How the error depends on type, for each kind of input:

| Type | Step | Ramp | Parabola |
| --- | --- | --- | --- |
| 0 (no integrator) | $1/(1+K_p)$ | ∞ | ∞ |
| 1 (one integrator) | **0** | $1/K_v$ | ∞ |
| 2 (two integrators) | **0** | **0** | $1/K_a$ |

Here $K_v = \lim_{s\to0} sL(s)$ and $K_a = \lim_{s\to0} s^2L(s)$.

In words: **each integrator in the loop removes the steady-state error for one more kind of input.** That is precisely why the **I** in PID kills the car's offset: it adds an integrator, making the loop type 1. → [[control-theory/21-pid-control-1|21 — PID Control 1: The Three Terms]]

And it doesn't matter where the integrator comes from. A motor's *position* loop is naturally type 1, because speed integrates into position, so a plain gain gives zero position error. A motor's *speed* loop, like our car, is type 0 and needs the I term.

## The three error constants
<!-- bite: 95197302-ba42-40a2-ac2e-007c6b43dfe5 -->

For a unity-feedback system with forward transfer function $G(s)$, the error is $E = R/(1 + G)$, and by the final value theorem

$$e_{ss} = \lim_{s\to0}\frac{sR(s)}{1 + G(s)}$$

Put in each test input and one constant appears each time:

1. **Step**: $e_{ss} = \dfrac{1}{1 + K_p}$, with the **position constant** $K_p = \lim_{s\to0}G(s)$.
2. **Ramp**: $e_{ss} = \dfrac{1}{K_v}$, with the **velocity constant** $K_v = \lim_{s\to0}sG(s)$.
3. **Parabola**: $e_{ss} = \dfrac{1}{K_a}$, with the **acceleration constant** $K_a = \lim_{s\to0}s^2G(s)$.

The **type** of the system is the number of poles of $G$ at the origin, $n$ in $G = K\prod(s + z_i)/\big(s^n\prod(s + p_j)\big)$. A type-0 system has a finite $K_p$ and $K_v = K_a = 0$; type 1 has $K_p = \infty$ and a finite $K_v$; type 2 has $K_p = K_v = \infty$ and a finite $K_a$. That's the table above, derived.

## Seeing one system under three inputs
<!-- bite: 95ac4871-914b-4a65-a963-1638d3f055b4 -->

![One type-1 system, G = 10/(s(s + 2)), K_v = 5, under the three test inputs: dashed red reference, blue output. Step: the error goes to 0. Ramp t: the output runs parallel, 0.2 behind. Parabola t²/2: the output falls further and further behind.](images/sweep-sse-three-inputs.svg)

One type-1 system, $G = 10/(s(s + 2))$, so $K_p = \infty$, $K_v = 10/2 = 5$ and $K_a = 0$. Under a step it ends exactly on the line. Under a ramp it settles into running parallel, a steady $1/K_v = 0.2$ behind. Under a parabola the gap keeps opening. That's the type-1 row of the table, one column per picture.

## Worked example 2: a velocity constant and ramp errors
<!-- bite: 45a4a879-8607-405c-8240-15c1e96b0dec -->

**Formula.** Type 1: $K_v = \lim_{s\to0} sL(s)$, and a ramp of slope $A$ leaves $e_{ss} = A/K_v$.

**Knowns:** $L(s) = 24/[s(s + 3)]$.

**Want:** the type, $K_v$, and $e_{ss}$ for ramps of slope 1 and slope 3 $= ?$

## Worked example 2 continued: a velocity constant and ramp errors
<!-- bite: a7993cfe-672e-48b8-afac-eebb69970c0c -->

**Put in the values.** One integrator: type 1, so step error is 0. $K_v = 24/3 = \mathbf{8}$. Ramp $t$: $e_{ss} = 1/8 = \mathbf{0.125}$, a constant lag. Ramp $3t$: $e_{ss} = 3/8 = \mathbf{0.375}$. The output runs parallel to the ramp, behind by exactly that much — the picture shows both pairs.

![Ramp tracking for a type 1 loop with velocity constant 8, a unit ramp lagged by 0.125 and a slope 3 ramp lagged by 0.375.](images/ct-w30-18-we2-kv.svg)

## Worked example 3: an acceleration constant (and the half in t squared over 2)
<!-- bite: 4a59a641-46da-4d2b-b787-29a46f0f055f -->

**Formula.** Type 2: $K_a = \lim_{s\to0} s^2L(s)$; a unit parabola $\tfrac12t^2$ leaves $e_{ss} = 1/K_a$.

**Knowns:** $L(s) = 36(s + 3)/[s^2(s + 6)]$ — the zero at $-3$ is what stabilises this loop, so the final value theorem applies.

**Want:** $K_a$, and $e_{ss}$ for $\tfrac12t^2$ and for $2t^2 = ?$

## Worked example 3 continued: an acceleration constant (and the half in t squared over 2)
<!-- bite: 6d1f37fb-a323-4ac5-b283-5a27fa33377e -->

**Put in the values.** $K_a = 36 \times 3/6 = \mathbf{18}$. Unit parabola: $e_{ss} = 1/18 = \mathbf{0.056}$. And $2t^2$ is *four* unit parabolas ($4 \times \tfrac12t^2$), so $e_{ss} = 4/18 = \mathbf{0.222}$. Reading $2t^2$ as if it were the unit parabola is the classic factor-of-four slip; the half is doing work.

![Parabola tracking for a type 2 loop with acceleration constant 18, the half t squared input lagged by 0.056 and the 2 t squared input lagged by 0.222.](images/ct-w30-18-we3-ka.svg)

## Worked: three inputs, one system
<!-- bite: 01240129-5261-403d-9e8a-787d0a866680 -->

The course notes' example 1: $G(s) = \dfrac{120(s + 2)}{(s + 3)(s + 4)}$, unity feedback. Find the error for inputs $5u(t)$, $5t\,u(t)$ and $5t^2u(t)$. Predict the type first.

No pole at the origin: type 0. So $K_p = \dfrac{120 \times 2}{3 \times 4} = 20$, $K_v = 0$, $K_a = 0$.

1. **Step of 5**: $e_{ss} = \dfrac{5}{1 + 20} = 0.238$.
2. **Ramp $5t$**: $e_{ss} = 5/K_v = \infty$. The output falls further and further behind.
3. **$5t^2$**: that's $10 \times \tfrac12t^2$, so $e_{ss} = 10/K_a = \infty$.

Always check stability first: the final value theorem only applies to a stable closed loop.

## Designing a gain for an error specification
<!-- bite: a49bbadc-9e8a-4a34-bb53-374da923293c -->

Turn it round: choose the gain to meet a required error. For $G(s) = \dfrac{K(s + 5)}{s(s + 6)(s + 7)(s + 8)}$ (type 1), find $K$ for a ramp error of 0.1.

$$K_v = \lim_{s\to0}sG(s) = \frac{5K}{6 \times 7 \times 8} = \frac{5K}{336}, \qquad e_{ss} = \frac{1}{K_v} = 0.1 \;\Rightarrow\; K_v = 10 \;\Rightarrow\; K = 672$$

Then check that $K = 672$ keeps the closed loop stable (Routh, lesson 16), since a high gain bought for accuracy may cost stability.

## Seeing the designed gain
<!-- bite: 62374be2-b39d-40d3-92de-2a351d332a5a -->

![With K = 672, the error between a ramp and the output of G = K(s + 5)/(s(s + 6)(s + 7)(s + 8)) settles at 0.1. Routh first column 1, 21, 98, 288, 3360: all positive, so the high gain is still stable.](images/sweep-sse-gain-design.svg)

The design, simulated: ramp in, and the gap between ramp and output. It swings at first, then settles at exactly 0.1, the specification. And the stability check passes: the closed loop's Routh first column is 1, 21, 98, 288, 3360, all positive.

## Worked example 4: designing a gain for a ramp specification
<!-- bite: 52defdab-1333-4b53-9f2d-55045fe4be58 -->

**Formula.** Work backwards: required lag gives required $K_v$, and $K_v$ gives $K$. Then check stability (lesson 16) before believing it.

**Knowns:** $G(s) = K(s + 2)/[s(s + 3)(s + 5)]$ (type 1); required ramp lag $e_{ss} = 0.2$ for a unit ramp.

**Want:** $K$, and confirmation the loop is still stable $= ?$

## Worked example 4 continued: designing a gain for a ramp specification
<!-- bite: ae0cde2c-7dbc-4299-8170-31d070265f06 -->

**Put in the values.** $e_{ss} = 1/K_v = 0.2$ needs $K_v = 5$. Also $K_v = \lim sG = 2K/(3 \times 5) = 2K/15$, so $K = 5 \times 15/2 = \mathbf{37.5}$. Check: characteristic $s^3 + 8s^2 + (15 + K)s + 2K = 0$ becomes $s^3 + 8s^2 + 52.5s + 75$, and $8 \times 52.5 = 420 > 75$ — **stable**, and the simulated ramp error settles at exactly 0.2. An accuracy spec that fails this check is a different design problem, not a bigger gain.

![Ramp error for the designed gain K equals 37.5 on K(s plus 2) over s(s plus 3)(s plus 5), settling at the specified 0.2.](images/ct-w30-18-we4-design.svg)

## Common pitfalls
<!-- bite: 59ebc332-8334-4e3b-aae8-d80a063c320d -->

1. **Using the final value theorem on an unstable loop.** It gives a number that means nothing.
2. **Forgetting the input's size.** A step of 5 gives five times the unit-step error.
3. **Mistaking $t^2$ for the unit parabola.** The unit parabola is $\tfrac12t^2$.
4. **Expecting more gain to remove a type-0 step error.** It only shrinks it; an integrator removes it.

5. **Designing the gain for accuracy and never checking stability.** Worked example 4 passes its Routh check ($420 > 75$); a gain that meets the error spec but fails Routh meets nothing.
6. **Confusing type with order.** Type counts only poles at the origin. $K(s+2)/[s(s+3)(s+5)]$ is fourth order but type 1, and it is the type row that sets the error.

## Limits: settled values on a stable loop only
<!-- bite: bb40d00a-e901-46e3-9dc0-e003be026d61 -->

- **Every formula here needs a stable closed loop first.** The final value theorem on an unstable loop returns a number with no meaning.

- **Error constants are steady-frequency facts.** $K_p$, $K_v$ and $K_a$ say where the response ends (or how it lags), not how it gets there.

- **Infinity in the table means finite-time tracking, not magic.** A type 1 loop's zero step error still arrives through a transient that may overshoot.

## Check your understanding
<!-- bite: aecd41c1-ae0f-4a5f-991b-0d26dd7778b7 -->

Try each one before you open the answer.

1. <!-- q: exact id="2c7f81e5" answer="0.2" accept="1/5|20%" -->
   A type-0 loop has $L(0) = 4$. What fraction of a unit step is left as steady-state error?

   <details><summary>Answer</summary>

   $1/(1 + 4) = 0.2$.

   </details>

2. <!-- q: exact id="a85d4e10" answer="0.25" accept="1/4" -->
   A type-1 loop has $L(s) = 8/(s(s + 2))$. What is its steady-state error to a unit ramp?

   <details><summary>Answer</summary>

   $K_v = \lim_{s\to0} sL(s) = 8/2 = 4$, so $e_{ss} = 1/K_v = 0.25$.

   </details>

3. <!-- q: open id="c09d6a3b" -->
   Why does a motor position loop need no I term to reach its target exactly, while a motor speed loop does?

   <details><summary>Answer</summary>

   Position is the integral of speed, so the position loop already contains an integrator: it is type 1 and has zero steady-state error to a step. The speed loop has no natural integrator, so it is type 0 and keeps an offset unless the controller adds one.

   </details>

4. <!-- q: exact id="8f1c3b52" answer="0.5" accept="1/2" -->
   $G(s) = \dfrac{10}{s^2(s + 5)}$ with unity feedback. On its own this loop is unstable, so assume a compensator has stabilised it without changing $K_a$. What is the steady-state error to a unit parabola $\tfrac12t^2$?

   <details><summary>Answer</summary>

   Type 2, $K_a = \lim s^2G = 10/5 = 2$, so $e_{ss} = 1/K_a = 0.5$.

   </details>

5. <!-- q: exact id="d4a07e96" answer="80" -->
   $G(s) = \dfrac{K}{s(s + 4)}$ with unity feedback. What $K$ gives a steady-state error of 0.05 to a unit ramp?

   <details><summary>Answer</summary>

   $K_v = K/4$ and $e_{ss} = 1/K_v = 0.05$, so $K_v = 20$ and $K = 80$.

   </details>

## Check your understanding: worked problems
<!-- bite: c64ff55f-7304-43a9-8e8f-bc01ff17ffd8 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="1136a5bb" answer="0.142857" sigfigs="3" -->
   $G(s) = 36/(s + 6)$ with unity feedback (type 0). What is the steady-state error to a unit step?

   <details><summary>Answer</summary>

   $K_p = 36/6 = 6$, so $e_{ss} = 1/(1 + 6) = 1/7 = \mathbf{0.143}$.

   </details>

2. <!-- q: exact id="3b92bd16" answer="0.333333" sigfigs="3" -->
   $L(s) = 30/[s(s + 5)]$ with unity feedback. What is the error to a ramp of slope 2?

   <details><summary>Answer</summary>

   $K_v = 30/5 = 6$, so $e_{ss} = 2/K_v = 2/6 = \mathbf{0.333}$.

   </details>

3. <!-- q: exact id="355107cb" answer="0.05" -->
   $G(s) = 40(s + 2)/[s^2(s + 4)]$ (assume stabilised, with $K_a$ unchanged). What is the error to a unit parabola $\tfrac12t^2$?

   <details><summary>Answer</summary>

   $K_a = 40 \times 2/4 = 20$, so $e_{ss} = 1/20 = \mathbf{0.05}$ — not $1/40$; the zero at $-2$ contributes its factor of 2.

   </details>

4. <!-- q: exact id="cd72ab77" answer="50" -->
   $G(s) = K/[s(s + 5)]$ with unity feedback. What $K$ gives a ramp error of 0.1 to a unit ramp?

   <details><summary>Answer</summary>

   $K_v = K/5$ and $1/K_v = 0.1$ give $K_v = 10$, so $K = \mathbf{50}$. (Then check Routh, as in worked example 4.)

   </details>

5. <!-- q: sketch id="466f83d2" -->
   Sketch the response of the type 1 loop $G(s) = 20/[s(s + 4)]$ to a ramp input $2t$. Mark the steady lag between input and output.

   <details><summary>Answer</summary>

   ![Answer ramp tracking with velocity constant 5, the ramp 2t lagged constantly by 0.4.](images/ct-w30-18-sketch.svg)

   What to check:
   - $K_v = 20/4 = 5$, so the lag is $2/5 = 0.4$.
   - Input and output end up as parallel lines, output 0.4 *below* the ramp for good.
   - The lag is constant, not growing: that is the type 1 row of the table.

   </details>

## Before moving on
<!-- bite: 595e4f3d-e671-4228-9551-ca7a883d6586 -->

You can compute any of the three error constants and design a gain for an accuracy spec. **Next:** [[control-theory/19-steady-state-error-2|19 — Steady-State Error 2: Non-Unity Feedback and Disturbances]], which drops both the unity-feedback and the no-disturbance assumptions.

## Related
<!-- bite: e746495b-e29c-4143-ae41-26d95b8c1e1b -->
- Previous: [[control-theory/17-stability-2|17 — Stability 2: Routh's Special Cases and Stability Design]] — the stability check every error formula here assumes first.

- [[control-theory/21-pid-control-1|21 — PID Control 1: The Three Terms]]: the I term that adds an integrator.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: 760065d5-33c2-4c75-8996-5e64bc3f37b9 -->

**Level:** Intermediate. **Covers:** test inputs, natural and forced response, the final value theorem for error, $K_p$, $K_v$ and $K_a$, system type, a worked three-input example, and gain design for an error spec.

**Where it sits:** lesson 18 of 66, part 1 of 2 on steady-state error.

**Source:** the author's course notes, A. M. Hussein, *Control Engineering*, Benha University, chapters 7 (introduction) and 8 (sections 1 to 3, example 1); gain design after N. S. Nise. Numbers checked in `scripts/diagrams/control_theory.py`.
The new worked examples are pictured with `ct-w30-18-` images from `scripts/diagrams/control_wave30.py`, which asserts every $K_p$, $K_v$, $K_a$ and designed gain before drawing.
