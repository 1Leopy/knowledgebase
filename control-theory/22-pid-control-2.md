---
id: 0029b1a1-d040-4066-ac06-45630d93eb0f
---

# PID Control 2: Tuning and Implementation

Lesson 21 said what each PID term does, but not what numbers to put in. How do you choose the three gains — and turn the law into code that survives real hardware?

## Before you start
<!-- bite: 58f2c56d-58a1-4acd-a53a-4390b117ea31 -->

You should have read [[control-theory/21-pid-control-1|21 — PID Control 1: The Three Terms]], and be able to read dead time, time constant and gain off a step test ([[control-theory/15-time-response-2|15 — Time Response 2: Dominant Poles, Delay and Step Tests]]). You need Python 3 for the worked example; no libraries.

After this lesson you will be able to:

1. tune a loop by hand, and with the Ziegler–Nichols and lambda recipes;
2. say why Ziegler–Nichols is only a starting point;
3. write a discrete PID with anti-windup, a filtered derivative on the measurement and setpoint weighting, and run it on a simulated plant;
4. explain cascade control and when PID isn't enough.

## What PID tuning and implementation are
<!-- bite: 1237d04b-046d-4596-b528-88bacb86c089 -->

Lesson 21 said what each term does. Now the two practical questions: what numbers to put in, and how to write the code. Both matter equally. A well-tuned PID with no anti-windup still overshoots wildly, and perfect code with bad gains still oscillates. We'll finish by running the car's controller as a real program.

## Think of it like this
<!-- bite: 6aca066c-3b3e-4ab7-bdb7-a4e02ca469ef -->

Tuning a PID is like adjusting a shower with three knobs: one for how hard you react, one for how patient you are, one for how much you look ahead. There are recipes that get you close quickly, then you nudge each knob and watch.

**Where the analogy stops working.** In a shower the knobs barely affect each other. In a PID they do: more I usually means you need less P, and the recipes only know the plant through two or three numbers, so they are a starting point, never the answer.

## Terms used in tuning and implementation
<!-- bite: 45846fca-fbe6-4074-9f15-260e6af6eae8 -->

1. **Ultimate period $T_u$**: This is the oscillation period at the ultimate gain $K_u$, when the loop rings steadily. It is measured by raising gain until sustained oscillation starts.
2. **Integral time $T_i$** and **derivative time $T_d$**: These are times, with $K_i = K_p/T_i$ and $K_d = K_pT_d$. Recipes quote gains in this form; code usually wants $K_i$ and $K_d$ directly.
3. **Lambda $\lambda$**: This is the closed-loop time constant you *ask for* in lambda tuning, in seconds. Bigger $\lambda$, slower and calmer loop.
4. **Cascade control**: This is two loops, one inside the other: the outer loop's output is the inner loop's setpoint. The inner loop must be 5 to 10 times faster.
5. **Setpoint weighting $\beta$**: This multiplies only the reference in the proportional term, $K_p(\beta r - y)$. Lower $\beta$ softens setpoint steps without touching disturbance response.
6. **Bumpless transfer**: This is switching manual-to-automatic (or changing gains) without a jump in the output, by setting the integral state to match.

## What each knob does
<!-- bite: 31ac06a3-3195-4545-b6a6-e528def5d10a -->

These are trends, not guarantees, because the terms interact:

| Increase | Rise time | Overshoot | Settling | Offset | Stability |
| --- | --- | --- | --- | --- | --- |
| $K_p$ | faster | worse | small change | smaller | worse |
| $K_i$ | faster | worse | worse | **removed** | worse |
| $K_d$ | small change | better | better | none | better |

## Tuning by hand
<!-- bite: 70e2d9a8-f4dd-4b8a-ad8e-a93a511f549c -->

The method to use when you can experiment on the plant:

1. Set $K_i = 0$ and $K_d = 0$.
2. Raise $K_p$ until the loop oscillates steadily. Note that gain: it's $K_u$.
3. Halve it. You now have a stable P controller with an offset.
4. Add $K_i$, raising it until the offset goes away quickly enough. Too much and it hunts slowly.
5. Add $K_d$ only if you need less overshoot and the sensor is clean. Back off when the output gets jittery.
6. **Test against a disturbance, not just a setpoint change.** They are different problems, and a loop tuned for one can be poor at the other.

## Ziegler–Nichols: two recipes
<!-- bite: 775ceaeb-e065-49dc-95d9-eccce2ee11e2 -->

The classic recipes, from 1942. Here $T_i$ and $T_d$ are times, with $K_i = K_p/T_i$ and $K_d = K_pT_d$.

**Closed loop.** Find $K_u$ and the oscillation period $T_u$ as in step 2 above:

| Controller | $K_p$ | $T_i$ | $T_d$ |
| --- | --- | --- | --- |
| P | $0.5K_u$ | | |
| PI | $0.45K_u$ | $T_u/1.2$ | |
| PID | $0.6K_u$ | $T_u/2$ | $T_u/8$ |

**Open loop.** From a step test, read gain $K$, dead time $\theta$ and time constant $\tau$:

| Controller | $K_p$ | $T_i$ | $T_d$ |
| --- | --- | --- | --- |
| P | $\tau/(K\theta)$ | | |
| PI | $0.9\tau/(K\theta)$ | $3.3\theta$ | |
| PID | $1.2\tau/(K\theta)$ | $2\theta$ | $0.5\theta$ |

## Ziegler–Nichols: worked, and its warning
<!-- bite: 2f690431-216f-4263-ace8-8cef312985d5 -->

Take lesson 15's step test: $K = 2$, $\theta = 3$ s, $\tau = 10$ s. Predict the PID gains before reading on.

$K_p = 1.2 \times 10/(2 \times 3) = 2$, $T_i = 2 \times 3 = 6$ s, $T_d = 0.5 \times 3 = 1.5$ s. So $K_i = 2/6 = 0.33$ and $K_d = 2 \times 1.5 = 3$.

Remember this one: **Ziegler–Nichols is aggressive.** It aims for each oscillation peak to be a quarter of the last, which means roughly 25% overshoot and thin stability margins. Treat it as a starting point: halve the gain, then tune from there. And never run the closed-loop test on anything where steady oscillation is dangerous.

For plants with a lot of dead time ($\theta/\tau > 0.3$), the **Cohen–Coon** recipe does better.

## Worked example 1: Ziegler-Nichols from a step test, fresh numbers
<!-- bite: e5d36995-07a9-4b2b-bd88-fad7645cac61 -->

**Formula.** Open-loop PID: $K_p = 1.2\tau/(K\theta)$, $T_i = 2\theta$, $T_d = 0.5\theta$; then $K_i = K_p/T_i$, $K_d = K_pT_d$.

**Knowns:** step test: plant gain $K = 1.5$, dead time $\theta = 2$ s, time constant $\tau = 12$ s.

**Want:** the PI and PID gains $= ?$

## Worked example 1 continued: Ziegler-Nichols from a step test, fresh numbers
<!-- bite: d5cf079d-cf72-4cc2-8ac4-cd56010f8277 -->

**Put in the values.** PID: $K_p = 1.2 \times 12/(1.5 \times 2) = 14.4/3 = \mathbf{4.8}$; $T_i = \mathbf{4}$ s so $K_i = 4.8/4 = \mathbf{1.2}$; $T_d = \mathbf{1}$ s so $K_d = 4.8 \times 1 = \mathbf{4.8}$. (PI row, for comparison: $K_p = 0.9\tau/(K\theta) = \mathbf{3.6}$, $T_i = 3.3\theta = \mathbf{6.6}$ s, $K_i = \mathbf{0.55}$.) Remember the warning below: these are starting gains, typically halved before use.

![Bar chart of Ziegler-Nichols open-loop gains for K equals 1.5, theta equals 2 and tau equals 12, showing PI Kp 3.6 and PID Kp 4.8, Ki 1.2 and Kd 4.8.](images/ct-w30-22-we1-znopen.svg)

## Worked example 2: Ziegler-Nichols from the ultimate gain
<!-- bite: a58fe340-afb2-4097-9a2f-173ff35f617b -->

**Formula.** Closed-loop PID: $K_p = 0.6K_u$, $T_i = T_u/2$, $T_d = T_u/8$; then $K_i = K_p/T_i$, $K_d = K_pT_d$.

**Knowns:** steadily oscillating loop at $K_u = 12$ with period $T_u = 6$ s.

**Want:** the PI and PID gains $= ?$

## Worked example 2 continued: Ziegler-Nichols from the ultimate gain
<!-- bite: cc9ff394-dee2-420e-8bc3-ae691a2f63c1 -->

**Put in the values.** PID: $K_p = 0.6 \times 12 = \mathbf{7.2}$; $T_i = 6/2 = \mathbf{3}$ s, $K_i = 7.2/3 = \mathbf{2.4}$; $T_d = 6/8 = \mathbf{0.75}$ s, $K_d = 7.2 \times 0.75 = \mathbf{5.4}$. PI row: $K_p = 0.45 \times 12 = \mathbf{5.4}$, $T_i = 6/1.2 = \mathbf{5}$ s, $K_i = 5.4/5 = \mathbf{1.08}$. Never run this identification test on a plant where steady oscillation is dangerous — that caveat is part of the recipe.

![Bar chart of Ziegler-Nichols closed-loop gains for ultimate gain 12 and period 6 seconds, showing PI Kp 5.4 and PID Kp 7.2, Ki 2.4 and Kd 5.4.](images/ct-w30-22-we2-znclosed.svg)

## Lambda tuning
<!-- bite: 0a8a0b2b-846c-4ddf-ba09-38c33925aa79 -->

What modern process control actually uses. You choose the closed-loop time constant $\lambda$ you want, and the gains follow from the model. For a first-order-plus-dead-time plant:

$$K_p = \frac{\tau}{K(\lambda + \theta)}, \qquad T_i = \tau$$

Same plant, asking for $\lambda = 6$ s: $K_p = 10/(2 \times 9) = 0.56$ and $T_i = 10$ s. Much gentler than Ziegler–Nichols.

The appeal is that $\lambda$ means something physical: "I want this loop to settle in about 30 seconds" instead of a bare number. A larger $\lambda$ is slower and more robust. When you have a model, this is the recommended default.

## Worked example 3: lambda tuning: choosing the speed you ask for
<!-- bite: 188ac3db-cd38-4951-9c16-a07b50b14ed3 -->

**Formula.** $K_p = \tau/[K(\lambda + \theta)]$, $T_i = \tau$, so $K_i = K_p/\tau$.

**Knowns:** plant $K = 3$, $\theta = 2$ s, $\tau = 15$ s. Compare asking for $\lambda = 3$ s against $\lambda = 8$ s.

**Want:** $K_p$ (and $K_i$) for each $\lambda = ?$

## Worked example 3 continued: lambda tuning: choosing the speed you ask for
<!-- bite: 2fc75e0b-61e0-4855-903e-d897e14b20a0 -->

**Put in the values.** $\lambda = 8$: $K_p = 15/[3 \times (8 + 2)] = 15/30 = \mathbf{0.5}$, $K_i = 0.5/15 = \mathbf{0.033}$. $\lambda = 3$: $K_p = 15/[3 \times 5] = \mathbf{1.0}$, twice as aggressive. The slip is choosing $\lambda$ smaller than the dead time and expecting speed: the delay caps what any tuning can ask for, and $\lambda$ below $\theta$ mostly buys overshoot.

![Curve of lambda-tuning Kp equals 15 over 3(lambda plus 2) falling from 1.0 at lambda equals 3 seconds to 0.5 at lambda equals 8 seconds.](images/ct-w30-22-we3-lambda.svg)

## Seeing lambda against Ziegler–Nichols
<!-- bite: f1ccfa35-4c45-4704-aadc-dc0d8404deaf -->

![The plant 2e^(-3s)/(10s + 1) after a unit setpoint step. Ziegler-Nichols PID, Kp = 2, Ti = 6 s, Td = 1.5 s: 49 percent overshoot and ringing. Lambda PI with lambda = 6 s, Kp = 0.56, Ti = 10 s: a smooth rise with no overshoot, within 2 percent by 24 s.](images/sweep-lambda-vs-zn.svg)

Both tunings on the same plant, simulated. The Ziegler–Nichols gains (red) shoot up to 1.49 and ring before settling. That's even more than the "roughly 25%" warning: the recipe aims for swings that die quickly, and a setpoint step on this plant overshoots by more. The lambda PI (green) rises smoothly, never overshoots, and is within 2% by 24 s. Slower to start, calmer all the way.

## Setpoint weighting
<!-- bite: c7119227-976e-4aa4-9bde-2d3cf4d932f3 -->

One more knob, because following the setpoint and rejecting disturbances want different tunings:

$$u = K_p(\beta r - y) + K_i\int(r - y)\,dt - K_d\frac{dy}{dt}$$

$\beta$ is between 0 and 1. With $\beta = 1$ this is the standard PID; with $\beta = 0$ the P term only sees the measurement. Tune the gains for disturbance rejection (usually what matters), then lower $\beta$ to soften the setpoint response, without retuning anything.

## Seeing β at work
<!-- bite: a7546286-cc3e-4235-a60d-b42e466e0763 -->

![The Ziegler-Nichols PID with three values of beta. Setpoint step at 0 s, a load pushing the plant down at 60 s. Beta = 1: 49 percent overshoot; 0.5: 10 percent; 0: 5 percent. After 60 s the three curves lie on top of each other, a dip of 0.13 for every beta.](images/sweep-setpoint-weighting.svg)

The aggressive Ziegler–Nichols gains, kept as they are, with three values of $\beta$. Before 60 s, the setpoint step: $\beta = 1$ overshoots by 49%, $\beta = 0.5$ by 10%, $\beta = 0$ by 5%. At 60 s a load knocks the output down, and from there the three curves are one: the same dip of 0.13 and the same recovery. $\beta$ only softened the setpoint response, which is exactly what it's for.

## Worked example 4: setpoint weighting at one instant
<!-- bite: 6da7226c-0ec5-445b-a765-e0c0da0c41be -->

**Formula.** $u = K_p(\beta r - y) + K_i\int e\,dt - K_d\,dy/dt$. Only the $K_p$ term sees $\beta$.

**Knowns:** $K_p = 4$, $r = 10$, $y = 0$ at the instant of a setpoint step, integral contribution already $+6$, derivative contribution 0.

**Want:** $u$ for $\beta = 1$, $0.5$ and $0 = ?$

## Worked example 4 continued: setpoint weighting at one instant
<!-- bite: be1259ee-6ac5-43b2-83b3-01c114537813 -->

**Put in the values.** $\beta = 1$: $4(10 - 0) + 6 = \mathbf{46}$. $\beta = 0.5$: $4(5 - 0) + 6 = \mathbf{26}$. $\beta = 0$: $4(0 - 0) + 6 = \mathbf{6}$. The integral term — the disturbance-fighting part — is untouched; only the setpoint kick is softened, which is exactly the trade $\beta$ exists to make.

![Bar chart of total push u for setpoint weighting beta equals 1, 0.5 and 0 with Kp equals 4, r equals 10, y equals 0 and integral contribution 6, showing totals 46, 26 and 6.](images/ct-w30-22-we4-beta.svg)

## Implementation: the car as a program
<!-- bite: 419176b0-550b-473c-8018-3805ca42bc1a -->

Here is a complete discrete PID with every fix applied, running on the car: 1000 kg, drag 50 N per m/s, engine limited to 0 to 3000 N, sampled every 0.1 s. Save it as `pid_car.py` in any folder and run `python3 pid_car.py` from that folder. It runs the same controller twice, with and without anti-windup.

```python
"""A discrete PID speed controller on the car, with and without anti-windup.

Run:  python3 pid_car.py
The car: mass 1000 kg, drag 50 N per m/s, engine force limited to 0..3000 N.
"""
M, B = 1000.0, 50.0          # car mass (kg) and drag (N per m/s)
U_MIN, U_MAX = 0.0, 3000.0   # engine force limits (N)
DT = 0.1                     # controller sample time (s)


class PID:
    def __init__(self, kp, ki, kd, beta=1.0, alpha=0.8, anti_windup=True):
        self.kp, self.ki, self.kd, self.beta, self.alpha = kp, ki, kd, beta, alpha
        self.anti_windup = anti_windup
        self.integral = 0.0          # the I term, in newtons
        self.prev_y = None           # last measurement, for the D term
        self.d_filt = 0.0            # filtered rate of change of the measurement

    def update(self, r, y):
        e = r - y
        p = self.kp * (self.beta * r - y)                  # P, with setpoint weighting
        self.integral += self.ki * e * DT                   # I
        dy = 0.0 if self.prev_y is None else (y - self.prev_y) / DT
        self.d_filt = self.alpha * self.d_filt + (1 - self.alpha) * dy
        d = -self.kd * self.d_filt                          # D on the measurement: note the minus
        self.prev_y = y
        u = p + self.integral + d
        u_sat = min(max(u, U_MIN), U_MAX)
        if self.anti_windup and u != u_sat:
            self.integral -= self.ki * e * DT               # undo this sample's integration
        return u_sat


def run(ctrl, r=20.0, t_end=40.0):
    v, t, peak, log = 0.0, 0.0, 0.0, {}
    for k in range(int(t_end / DT) + 1):
        t = k * DT
        if k % 50 == 0:
            log[round(t)] = v
        u = ctrl.update(r, v)
        v += DT * (u - B * v) / M            # the plant: m dv/dt = u - b v (Euler step)
        peak = max(peak, v)
    return peak, log


for name, aw in (('with anti-windup', True), ('without anti-windup', False)):
    peak, log = run(PID(kp=500, ki=100, kd=0, anti_windup=aw))
    print(f'{name}: peak {peak:.2f} m/s')
    print('  t (s): ' + ' '.join(f'{t:>5}' for t in log))
    print('  v    : ' + ' '.join(f'{v:5.2f}' for v in log.values()))
```

## Implementation: what it prints
<!-- bite: d40b5a7b-5073-4f9f-9e06-7050410c268a -->

The output, which you should get exactly, since nothing in it is random:

```text
with anti-windup: peak 20.23 m/s
  t (s):     0     5    10    15    20    25    30    35    40
  v    :  0.00 13.30 19.52 20.23 20.11 20.03 20.00 20.00 20.00
without anti-windup: peak 27.81 m/s
  t (s):     0     5    10    15    20    25    30    35    40
  v    :  0.00 13.30 23.65 26.88 22.42 20.45 20.02 19.98 19.99
```

Both runs are identical for the first 5 s, because the engine is at its 3000 N limit either way. Then they split: the wound-up integral carries the second car to 27.81 m/s. The simulation uses a simple Euler step for the plant, which is fine at this sample time; it isn't a model of a real car's engine.

## The details that matter in real code
<!-- bite: eaaa2741-5c99-464c-9ec7-54dc64c7835e -->

In order of how often they're got wrong:

1. **A fixed sample time.** The `DT` in the integral and derivative must match reality. Use a timer interrupt or a real-time loop, not `sleep()` in a while loop. If the time step really varies, measure it and use the measured value.
2. **Sample fast enough.** Roughly 10 to 20 samples per rise time. Too slow adds delay; too fast makes the derivative noisy. → [[control-theory/48-digital-control-1|48 — Digital Control 1: Sampling and the z-Transform]]
3. **Bumpless transfer.** Switching from manual to automatic, or changing gains live, must not jump the output. Set the integral so the new output equals the current one.
4. **Physical units.** Keep gains in real units (newtons per m/s), so wrong values look wrong.

There's also the **velocity form**: compute the *change* in output each sample and let the actuator accumulate it. It has no integral state to wind up, and bumpless transfer comes free, so PLCs use it to drive valves and stepper motors.

## Cascade control
<!-- bite: d136de38-5fe9-45f2-beee-9501e1f87def -->

When one loop isn't enough, the most useful next step is two loops, one inside the other. The outer loop controls what you care about, and its output becomes the **setpoint of the inner loop**, which controls something faster, closer to the actuator.

![Cascade control: the outer controller compares the reference with the slow measured output and sends a setpoint to the inner controller, which compares it with a fast inner measurement and drives the actuator and plant.](images/ct-cascade.svg)

## Cascade control: the rules
<!-- bite: 8420c493-5ba1-4b88-806b-9ef263f0856a -->

A robot joint is the standard example: position loop outside, commanding a speed; speed loop inside, commanding a motor current; current loop innermost. → [[robotics/index|Robotics]]

1. **The inner loop must be 5 to 10 times faster**, or the loops fight.
2. **Tune the inner loop first**, with the outer loop off, then close the outer loop around it.
3. The payoff: **the inner loop kills disturbances before they reach the outer one.**

## When PID isn't enough
<!-- bite: 0e47d336-ad35-47c4-8373-038f3d0293cd -->

PID is remarkable value for three numbers, but it has limits:

1. **Long dead time**: use a Smith predictor or model predictive control.
2. **Strongly coupled inputs and outputs**: loops fight each other. → [[control-theory/33-state-space-1|33 — State Space 1: States and the State Equation]] and LQR
3. **Hard limits on states**, not just inputs: model predictive control. → [[control-theory/47-lqg-and-mpc|47 — LQG and MPC]]
4. **Strong nonlinearity** across the operating range: gain scheduling.
5. **A right-half-plane zero**: it caps the speed no matter how you tune (lesson 03).

But start with PID. The usual failure isn't that PID was too weak; it's that it was tuned badly, written without anti-windup, or differentiating a noisy signal.

## Common pitfalls
<!-- bite: efcc35ad-7c25-409c-9cfb-c1cb9cd160b8 -->

1. **Using Ziegler–Nichols gains as final.** They give about 25% overshoot; halve and refine.
2. **Testing only setpoint changes.** Most loops spend their life rejecting disturbances.
3. **Sleeping instead of timing.** A wandering sample time changes your gains every sample.
4. **Closing the outer cascade loop first.** Inner first, always.

5. **Asking lambda smaller than the dead time.** Worked example 3: $\lambda = 3$ s with $\theta = 2$ s already doubles the gain of $\lambda = 8$ s for speed the delay will not deliver.
6. **Tuning on setpoint steps only, then wondering about loads.** Worked example 4's lesson: $\beta$ separates the two problems — tune for disturbances, soften the setpoint.

## Limits: recipes are starting points
<!-- bite: d3cb4059-5181-4ac3-8b79-8f454446e531 -->

- **Ziegler-Nichols aims aggressive on purpose** (quarter-decay, roughly 25% overshoot); treat its gains as a first guess to halve and refine, never a final answer.

- **Lambda tuning trusts the model.** Its calmness comes from $K$, $\theta$, $\tau$ being right; a wrong step-test model shifts the asked-for speed.

- **The car program is a model of a controller, not of a car.** Its Euler plant step and fixed sample time are teaching simplifications; real sample times jitter, which is why the details bite above insists on measured timing.

## Check your understanding
<!-- bite: 054cf9da-ee47-40c7-9439-0628d55cce12 -->

Try each one before you open the answer.

1. <!-- q: exact id="0d4b7e19" answer="4" -->
   A step test gives $K = 1.5$, $\theta = 2$ s, $\tau = 10$ s. What is the Ziegler–Nichols open-loop PID gain $K_p$?

   <details><summary>Answer</summary>

   $K_p = 1.2\tau/(K\theta) = 12/3 = 4$. If you got 3, you used the PI factor 0.9 instead of 1.2.

   </details>

2. <!-- q: exact id="e7c3a5f2" answer="5" -->
   Closed-loop Ziegler–Nichols: a loop oscillates steadily at $K_u = 8$ with period $T_u = 10$ s. What is the PID integral time $T_i$, in seconds?

   <details><summary>Answer</summary>

   $T_i = T_u/2 = 5$ s. (And $K_p = 0.6 \times 8 = 4.8$, $T_d = 10/8 = 1.25$ s.)

   </details>

3. <!-- q: exact id="a3f8c6d0" answer="0.5" accept="1/2" -->
   Lambda tuning on a plant with $K = 4$, $\theta = 1$ s, $\tau = 10$ s, asking for $\lambda = 4$ s. What is $K_p$?

   <details><summary>Answer</summary>

   $K_p = \tau/(K(\lambda + \theta)) = 10/(4 \times 5) = 0.5$, with $T_i = 10$ s.

   </details>

4. <!-- q: mcq id="6b1e2d94" -->
   In a cascade loop on a heat exchanger, which loop should be tuned first?

   - [x] The inner (fast) loop, with the outer loop off
   - [ ] The outer (slow) loop, with the inner loop off
   - [ ] Both at the same time
   - [ ] Whichever has the larger gain

   <details><summary>Answer</summary>

   The inner loop first. The outer loop's plant includes the closed inner loop, so it can only be tuned once the inner loop is working.

   </details>

5. <!-- q: open id="94e0c7b3" -->
   In the car program, the two runs are identical for the first 5 seconds and then split. Explain why.

   <details><summary>Answer</summary>

   For the first 5 s the error is so large that the controller asks for more than 3000 N, so the engine is at its limit in both runs and the car accelerates the same way. Meanwhile the run without anti-windup keeps adding to its integral. When the speed nears 20 m/s, that oversized integral keeps the engine pushing hard, and that car overshoots to 27.81 m/s.

   </details>

## Check your understanding: worked problems
<!-- bite: 7ba54aa5-2e59-47f6-be49-b02997fb5d2b -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="d3001896" answer="2.25" -->
   A step test gives $K = 2$, $\theta = 3$ s, $\tau = 15$ s. What is the Ziegler-Nichols open-loop **PI** gain $K_p$?

   <details><summary>Answer</summary>

   $K_p = 0.9\tau/(K\theta) = 0.9 \times 15/(2 \times 3) = 13.5/6 = \mathbf{2.25}$. (The PID factor 1.2 would give 3.0 — a common slip.)

   </details>

2. <!-- q: exact id="1f443539" answer="1.5" -->
   Closed-loop Ziegler-Nichols: $K_u = 10$, $T_u = 8$ s. For the PID row, what is $K_i$ (with $K_p = 6$, $T_i = 4$ s)?

   <details><summary>Answer</summary>

   $K_p = 0.6 \times 10 = 6$; $T_i = T_u/2 = 4$ s; $K_i = K_p/T_i = 6/4 = \mathbf{1.5}$.

   </details>

3. <!-- q: exact id="569fbc31" answer="1.25" -->
   Lambda tuning on $K = 2$, $\theta = 2$ s, $\tau = 20$ s, asking for $\lambda = 6$ s. What is $K_p$?

   <details><summary>Answer</summary>

   $K_p = \tau/[K(\lambda + \theta)] = 20/[2 \times 8] = \mathbf{1.25}$, with $T_i = 20$ s.

   </details>

4. <!-- q: exact id="4e2b91cd" answer="14" -->
   Setpoint weighting: $K_p = 5$, $r = 8$, $y = 2$, integral contribution $+4$, derivative contribution 0, and $\beta = 0.5$. What is $u$?

   <details><summary>Answer</summary>

   $u = K_p(\beta r - y) + 4 = 5(4 - 2) + 4 = 10 + 4 = \mathbf{14}$. At $\beta = 1$ it would be $5(8 - 2) + 4 = 34$.

   </details>

5. <!-- q: sketch id="cb31772e" -->
   Sketch the expected shape (not exact numbers) of a lambda-tuned PI response to a unit setpoint step on a plant with dead time $\theta = 2$ s, when $\lambda = 8$ s was asked for. Mark the dead time and the 63% point.

   <details><summary>Answer</summary>

   ![Answer sketch of a lambda tuning target shape, flat for 2 seconds then rising as 1 minus exp(-(t minus 2) over 8) with no overshoot, reaching 0.632 at 10 seconds.](images/ct-w30-22-sketch.svg)

   What to check:
   - Flat at zero until $t = \theta = 2$ s: no tuning moves output before the delay.
   - Then a smooth rise with no overshoot, the lambda PI target shape $1 - e^{-(t-2)/8}$.
   - 63% of the step (0.632) at $t = 2 + 8 = 10$ s; settled (98%) near $t = 2 + 4\times8 = 34$ s.

   </details>

## Practice: tune the car yourself
<!-- bite: 5f230c3e-50c8-4ce8-a9c0-32eb47e01aeb -->

Using the program above, with anti-windup on:

1. Set `ki=0` and find, by trial, the smallest `kp` that gets within 0.5 m/s of 20 at $t = 40$ s. (Predict first from lesson 18: you need $1/(1 + K_p/50) \times 20 < 0.5$.)
2. Restore `ki=100` and try `kd=200` with `beta=1`, then `beta=0`. Watch the peak.
3. Change the engine limit to 1500 N. Does anti-windup still matter more or less?

**Done when:** you can predict, before running, whether a change raises or lowers the peak, and you're right at least four times out of five.

## Before moving on
<!-- bite: 31b306d6-63ea-4c6a-a29c-a4b61db0c3d1 -->

You can tune a PID by hand and by recipe, and you've run one with every practical fix. **Next:** [[control-theory/23-root-locus-1|23 — Root Locus 1: Sketching the Locus]]. Tuning showed that raising $K_p$ makes the loop oscillate and then go unstable. Root locus draws why: it shows the closed-loop poles moving as the gain changes.

## Related
<!-- bite: cb765446-7529-4fb3-8c9b-fd94b2a23b71 -->
- Previous: [[control-theory/21-pid-control-1|21 — PID Control 1: The Three Terms]] — what each gain tuned here actually does.

- [[control-theory/48-digital-control-1|48 — Digital Control 1: Sampling and the z-Transform]]: sampling the controller properly.
- [[control-theory/projects|Projects]]: tune a PID on a simulated plant with dead time.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: 10ff12d2-3a77-48a9-9099-ae3b5a047443 -->

**Level:** Intermediate. **Covers:** the knob table, hand tuning, Ziegler–Nichols, lambda tuning, setpoint weighting, a complete discrete PID program, the real-code details, cascade control and PID's limits.

**Where it sits:** lesson 22 of 66, part 2 of 2 on PID control.

**Source:** `[reference]`, assembled from standard control texts. The program was run as shown; its output and lesson 21's figures come from the same controller in `scripts/diagrams/control_theory.py`.
The new worked examples are pictured with `ct-w30-22-` images from `scripts/diagrams/control_wave30.py`, which asserts every Ziegler-Nichols, lambda and weighting number before drawing.
