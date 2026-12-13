---
id: 390a15db-d395-4e1f-a15e-ec7d89bc6773
---

# Sensitivity to Parameter Changes

Lesson 19 showed a sensor or load can leave a loop settling in the wrong place. What if the plant itself changes?

## Before you start
<!-- bite: ddf592ef-f9f5-4516-9368-b72143fa1d75 -->

You should have read [[control-theory/19-steady-state-error-2|19 — Steady-State Error 2: Non-Unity Feedback and Disturbances]] and [[control-theory/18-steady-state-error-1|18 — Steady-State Error 1: Test Inputs and Error Constants]], and be able to write a unity-feedback closed loop $T = G/(1 + G)$.

After this lesson you will be able to:

1. define the sensitivity function $S$ and the complementary sensitivity $T$, and check $S + T = 1$;
2. predict, in percent, how a small plant change moves the closed loop;
3. say how that protection varies with frequency, and where it fails;
4. distinguish sensitivity to the plant from sensitivity to the sensor.

## What sensitivity to parameter changes is
<!-- bite: 8284a5f3-79a8-4f8b-9cd1-9bcb223baeda -->

Every model in this course has numbers in it — a gain, a time constant — and the real plant's numbers are never quite the modelled ones. They drift with temperature, wear and load. **Sensitivity** asks the practical question: if a plant parameter moves a little, how much does the closed-loop response move with it? The answer, in one line, is that feedback divides the damage by $1 + L$, where $L$ is the loop transfer function. This lesson gives that divisor a name, $S$, computes it at real frequencies, and finds where that protection runs out.

## Think of it like this
<!-- bite: d5231880-407c-4a51-8685-8c07f428f568 -->

You are steering a boat by a compass, correcting every few seconds. If the current strengthens a little, you are pushed a little further off course before your next correction — but because you keep correcting, the steady drift is far smaller than it would be if you set the tiller once and let go. That is feedback's bargain with uncertainty: it cannot stop the plant changing, but it keeps re-aiming, so the change shows up divided by how hard the loop is pushing back.

**Where the analogy stops working.** A correction only helps about things you can measure, and only at speeds you can react to. Push the boat correction too fast and you chase your own wake; in control terms, $S$ is small only where the loop gain is large, and near crossover it can exceed 1.

## Terms used in sensitivity
<!-- bite: 1357c871-a4f0-4612-a278-68dc2b52d5cb -->

1. **Parameter**: This is any number inside the plant model that could be wrong or could drift, such as a gain or a time constant. A change of $+20\%$ in a gain is a parameter change.
2. **Loop transfer function $L(s)$**: This is the gain round the whole loop, controller times plant (times sensor, if there is one). For the unity-feedback loop in this lesson, $L = G$.
3. **Sensitivity function $S(s)$**: This is also called the **sensitivity**. It is $S = 1/(1 + L)$: the factor by which feedback shrinks a plant's percentage change before it reaches the closed loop.

## More terms used in sensitivity
<!-- bite: c1b77ba6-c1f2-4b7c-8fe0-0e1d90121b9e -->

4. **Complementary sensitivity $T(s)$**: This is $T = L/(1 + L)$, the closed-loop transfer function itself for unity feedback. It is called "complementary" because $S + T = 1$ exactly, at every frequency.
5. **Relative sensitivity**: This is a percentage divided by a percentage: (change in closed loop)/(its nominal value), divided by (change in a parameter)/(its nominal value). For a plant parameter it equals $S$ times a plant-only factor worked out below.
6. **Nominal value**: This is the modelled value of a parameter before the drift. Sensitivity is always measured *about* a nominal.

## The two functions, derived
<!-- bite: 209254d9-3275-4665-8db3-d8cfa83803ee -->

In words first: $S$ measures the error signal's share of the reference, and $T$ the output's share, and the two shares add to the whole reference. For unity feedback with loop gain $L$:

$$T(s) = \frac{L(s)}{1 + L(s)}, \qquad S(s) = \frac{1}{1 + L(s)}, \qquad S(s) + T(s) = 1$$

Why $S$ is the sensitivity: differentiate $T$ with respect to $L$. Since $dT/dL = 1/(1 + L)^2$, the relative sensitivity of the closed loop to the loop gain is $(L/T)(dT/dL) = 1/(1 + L) = S$. So a plant gain that rises by, say, 10% moves the closed loop by about $S \times 10\%$. For a more general plant parameter $p$, the same chain rule gives $(p/T)(\partial T/\partial p) = S \cdot (p/G)(\partial G/\partial p)$: the loop factor $S$, times how much that parameter moves the plant itself.

And the sensor is different: with feedback $H$, $T = G/(1 + GH)$ reacts to a percentage change in $H$ by $-GH/(1 + GH)$ times it — at $H = 1$, simply $-T$ times it. Feedback protects you from the plant far more than from your own measuring stick. Worked example 4 puts numbers on that.

## Seeing the loop with its two functions
<!-- bite: 7ca6b307-ef8c-401c-9d1a-6a231437c1d2 -->

![Unity feedback loop with reference R through a summing point and a plant G depending on a parameter p to output C, labelled with T equals G over (1 plus G), S equals 1 over (1 plus G), and S plus T equals 1.](images/ct-w30-20-loop.svg)

Every worked example below is this loop, with $L = G$.

## Worked example 1: S and T at several frequencies
<!-- bite: c61754dd-9d6e-4e67-ab67-163f7351d2f6 -->

**Formula.** $S = 1/(1 + L)$, $T = L/(1 + L)$ with $L(j\omega) = 12/(3 + j\omega)$; magnitudes $|S|$, $|T|$; and $S + T = 1$ as complex numbers.

**Knowns:** $L(s) = 12/(s + 3)$.

**Want:** $|S|$ and $|T|$ at $\omega = 0, 3, 12, 30$ rad/s $= ?$

## Worked example 1 continued: S and T at several frequencies
<!-- bite: e8268519-6fc9-4a56-9c48-7f5fbd530649 -->

**Put in the values.** At $\omega = 0$: $L = 4$, so $|S| = 1/5 = \mathbf{0.20}$ and $|T| = 4/5 = \mathbf{0.80}$. At $\omega = 3$: $L = 2 - 2j$, giving $|S| = \mathbf{0.277}$, $|T| = \mathbf{0.784}$. At $\omega = 12$: $|S| = \mathbf{0.644}$, $|T| = \mathbf{0.625}$ — the magnitudes already add to more than 1, which is fine, because $S + T = 1$ holds for the complex numbers, not their sizes. At $\omega = 30$: $|S| = \mathbf{0.899}$, $|T| = \mathbf{0.358}$, heading for $|S| \to 1$, $|T| \to 0$ as the loop gain dies away. Large loop gain buys small sensitivity; high frequency buys none.

![Magnitudes of S in blue and T in red against frequency for L equals 12 over (s plus 3), starting at 0.20 and 0.80 at steady state and crossing over near 12 radians per second.](images/ct-w30-20-we1-st.svg)

## Worked example 2: open loop versus closed loop, in percent
<!-- bite: e63b1be8-68fd-4e7e-9f74-c30be814ddf4 -->

**Formula.** Exact finite change: recompute the transfer function with the new parameter. Derivative prediction: closed-loop percent change $\approx S \times$ plant percent change.

**Knowns:** unity-feedback plant with steady gain 4 (so $L(0) = 4$, $S(0) = 0.2$). The plant gain rises by 20%, from 4 to 4.8.

**Want:** the open-loop and closed-loop percentage changes $= ?$

## Worked example 2 continued: open loop versus closed loop, in percent
<!-- bite: c4ffcd7f-1538-4ba5-a0e7-22792b815702 -->

**Put in the values.** Open loop: $4 \to 4.8$ is **+20%** by construction. Closed loop nominal $4/5 = 0.800$; after the drift $4.8/5.8 = 0.828$, a change of $0.828/0.800 - 1 = \mathbf{+3.45\%}$. The derivative prediction was $S \times 20\% = 0.2 \times 20 = \mathbf{+4\%}$ — close, but not exact, because 20% is not a small change and $S$ itself moves as $L$ grows. Feedback shrank a 20% plant error to about 3.5%; the formula said "about 4%", which is all a local derivative should promise.

![Bar chart of percentage changes at steady state for a plant gain rising 20 percent: open loop plus 20 percent in grey, closed loop predicted plus 4 percent in orange and plus 3.45 percent exact in blue.](images/ct-w30-20-we2-percent.svg)

## Worked example 3: a time constant drifts instead of a gain
<!-- bite: 34f519e5-a660-4a90-bf3c-5ca7f7b0153e -->

**Formula.** Same loop, different parameter: plant $G(s) = 10/(\tau s + 1)$, evaluate magnitudes at $\omega = 2$ rad/s before and after $\tau$ rises from 2 s to 3 s (+50%).

**Knowns:** $\tau = 2 \to 3$ s; steady gain stays 10 (a time-constant change does not touch the steady value).

**Want:** $|G|$ and closed-loop $|T|$ at $\omega = 2$, before and after $= ?$

## Worked example 3 continued: a time constant drifts instead of a gain
<!-- bite: e175832c-c8c8-4ac6-acd2-39c643edd720 -->

**Put in the values.** Plant: $|G| = 10/\sqrt{1 + (2\tau)^2}$ falls from $10/\sqrt{17} = \mathbf{2.43}$ to $10/\sqrt{37} = \mathbf{1.64}$, a drop of **32.2%**. Closed loop $|T| = |G/(1 + G)|$ falls only from **0.854 to 0.798**, a drop of **6.6%**. The local sensitivity factor there is $|S| = 0.352$, which is why most of the plant's 32% never arrives — and the steady gain, hence the settled value, does not move at all.

![Grouped bars at omega equals 2 radians per second: plant magnitude falling from 2.43 to 1.64 as tau rises from 2 to 3 seconds, closed-loop magnitude falling only from 0.854 to 0.798.](images/ct-w30-20-we3-tau.svg)

## Worked example 4: sensitivity to the sensor: the sign flips
<!-- bite: 07a9da0e-d6e9-4c36-96ed-e6d78e978c91 -->

**Formula.** Closed loop $T = G/(1 + GH)$; relative sensitivity to $H$ is $-T$ at $H = 1$, so a $+10\%$ sensor error moves the output by about $-8\%$ when $T(0) = 0.8$.

**Knowns:** plant steady gain $G(0) = 4$; sensor drifts from $H = 1$ to $H = 1.1$ (it reads 10% high).

**Want:** the exact settled output before and after, and its percentage change $= ?$

## Worked example 4 continued: sensitivity to the sensor: the sign flips
<!-- bite: 858d70a5-5d5b-47dc-8ded-a3840a1ae0f4 -->

**Put in the values.** Before: $4/(1 + 4) = \mathbf{0.800}$. After: $4/(1 + 4 \times 1.1) = 4/5.4 = \mathbf{0.741}$. Change: $0.741/0.800 - 1 = \mathbf{-7.4\%}$ (the derivative guess was $-8\%$). Same loop that shrugged off a plant drift in worked example 2 now moves almost one-for-one with the sensor — and backwards. Where you measure is where you are honest; feedback cannot fix a lying ruler.

![Bar chart of closed-loop steady gain falling from 0.800 to 0.741 as the sensor gain rises from 1.0 to 1.1, a change of minus 7.4 percent.](images/ct-w30-20-we4-sensor.svg)

## Worked example 5: S + T = 1, and the peaking slip
<!-- bite: 751b18e2-fd9e-4c91-8e39-96dcf649b597 -->

**Formula.** $S + T = 1$ as complex numbers, at every frequency. Magnitudes $|S|$ and $|T|$ have no such duty to obey.

**Knowns:** $L(s) = 8/[s(s + 2)]$ evaluated at $\omega = 2$ rad/s, where $L(j2) = 8/[j2(2 + 2j)] = -1 - j$.

**Want:** $S$, $T$, their magnitudes, and the check $S + T = ?$

## Worked example 5 continued: S + T = 1, and the peaking slip
<!-- bite: 0c04dfd4-0515-4ba8-a4bd-41950689e2f2 -->

**Put in the values.** $1 + L = -j$, so $S = 1/(-j) = \mathbf{j}$ ($|S| = \mathbf{1.00}$) and $T = (-1 - j)/(-j) = 1 - j$ ($|T| = \mathbf{1.41}$). Sum: $j + (1 - j) = \mathbf{1}$, exactly. But $|S| + |T| = 2.41$: adding magnitudes is the slip, and $|T| > 1$ is real — near crossover this loop *amplifies* both disturbances and sensitivity, which is lesson 31's fundamental limit arriving early.

![Magnitudes of S and T against frequency for L equals 8 over s(s plus 2), with S passing 1.00 and T peaking at 1.41 near omega equals 2 radians per second, yet S plus T equals 1 exactly as complex numbers.](images/ct-w30-20-we5-peak.svg)

## Runnable check: S and T from the formula
<!-- bite: 7a78f06e-0a06-4617-9201-0ebf7ed74678 -->

Worked example 1 as code. Save as `sens_table.py` and run `python3 sens_table.py` from its folder — the only import is the built-in complex arithmetic:

```python
# sens_table.py — run: python3 sens_table.py
for w in (0, 3, 12, 30):
    L = 12 / (3 + 1j * w)          # loop gain at this frequency
    S = 1 / (1 + L)                # sensitivity function
    T = L / (1 + L)                # complementary sensitivity
    print(f"w={w:2d} |S|={abs(S):.3f} |T|={abs(T):.3f} S+T={S+T:.3f}")
```

You should see:

```text
w= 0 |S|=0.200 |T|=0.800 S+T=1.000+0.000j
w= 3 |S|=0.277 |T|=0.784 S+T=1.000-0.000j
w=12 |S|=0.644 |T|=0.625 S+T=1.000+0.000j
w=30 |S|=0.899 |T|=0.358 S+T=1.000+0.000j
```

The last column is the lesson in one line: at every frequency the complex numbers sum to 1, even where their magnitudes (worked example 5) plainly do not.

## Common pitfalls
<!-- bite: 28a07f19-4e27-473c-8a34-61f249e87878 -->

1. **Quoting a steady-state $S$ as if it held at every frequency.** Worked example 1: $S$ is 0.20 at steady state and 0.90 at $\omega = 30$. Sensitivity is a *function*, not a number.
2. **Adding magnitudes because $S + T = 1$.** The identity is complex: worked example 5 has $|S| = 1.00$ and $|T| = 1.41$ at the same frequency, summing (as complex numbers) to 1.
3. **Treating the derivative prediction as exact for big drifts.** Worked example 2: predicted +4%, exact +3.45% for a 20% plant change. Recompute exactly when the change is not small.

## Common pitfalls continued: frequencies and sensors
<!-- bite: c8f13154-8fdb-4a85-b85d-87fa89753850 -->

4. **Assuming feedback protects against the sensor too.** Worked example 4: a +10% sensor drift moved the output $-7.4\%$, nearly undiminished and with the opposite sign.
5. **Forgetting that an integrator forces $S(0) = 0$ only at zero frequency.** Loop gain is infinite at steady state and finite everywhere else; the protection is a low-frequency gift.
6. **Blaming the plant for a sensitivity problem the loop gain caused.** Near crossover $|S|$ and $|T|$ peak whatever the plant; that is a loop-shaping fact (lesson 31), not a modelling error.

## Limits: what sensitivity can and cannot promise
<!-- bite: 5f8ce374-26ff-40f6-b47e-2ef4dee4b001 -->

- **Small changes only, for the percentage rule.** $S$ is a derivative; finite drifts need the exact recomputation of worked example 2.
- **Protection lives where $|L|$ is large.** At high frequency $S \to 1$: the loop is simply not looking, and the plant's uncertainty arrives undiminished.
- **$S$ and $T$ cannot both be small at one frequency,** because they sum to 1 there. Suppressing plant uncertainty and suppressing sensor noise are opposite wishes at the same frequency.
- **Peaking is the price tag.** Where $|T|$ exceeds 1 near crossover, sensitivity and noise are *amplified*, not reduced (worked example 5).
- **A parameter list is a modelling choice.** Unnamed drifts are outside the calculation.

## Check your understanding
<!-- bite: 5f15e8eb-965e-4473-986b-ceeddd61c911 -->

Try each one before you open the answer.

1. <!-- q: mcq id="9f8f0679" -->
   At some frequency the loop gain is large, $|L| \gg 1$. What happens to the closed loop's sensitivity to a small plant change there?

   - [ ] It grows in proportion to $|L|$
   - [x] It shrinks, roughly like $1/|L|$
   - [ ] It is unchanged, because feedback cannot help
   - [ ] It becomes exactly zero at every such frequency

   <details><summary>Answer</summary>

   

   </details>

2. <!-- q: exact id="8c2c8e41" answer="0.2" -->
   A loop has $L(0) = 4$ at steady state. What is $S(0)$?

   <details><summary>Answer</summary>

   $S = 1/(1 + L) = 1/5 = \mathbf{0.2}$: a small plant change shows up at about a fifth of its open-loop size.

   </details>

3. <!-- q: exact id="58f76eec" answer="2" -->
   The plant gain rises by 10% (a small change). With $S(0) = 0.2$, roughly what percentage change does the closed loop (steady state) show?

   <details><summary>Answer</summary>

   Relative sensitivity $\approx S \times 10\% = 0.2 \times 10\% = \mathbf{2\%}$ (positive: the gain rose, so the output rises, a little).

   </details>

4. <!-- q: mcq id="2c42f237" -->
   Why can feedback not make both $|S|$ and $|T|$ small at the same frequency?

   - [ ] Loop gain cannot exceed 1
   - [x] Because $S + T = 1$ there: if one is small the other is near 1
   - [ ] Because the sensor always adds noise
   - [ ] Because $S$ is defined only at steady state

   <details><summary>Answer</summary>

   

   </details>

5. <!-- q: open id="13dd9844" -->
   Worked example 4 found that a sensor drift moves the output almost as much as the drift itself, while worked example 2 found a plant drift mostly shrugged off. Explain the difference in one or two sentences.

   <details><summary>Answer</summary>

   The plant is inside the loop: a plant change is corrected by the feedback action, shrinking its effect by $S = 1/(1+L)$. The sensor *defines* what the loop thinks the output is, so a sensor drift simply re-aims the loop at the wrong target (sensitivity $-T$, about $-0.8$ here) — there is nothing downstream to correct it.

   </details>

## Check your understanding: worked problems
<!-- bite: a61eb4ea-75f3-4adb-bd0e-3099ee9dddaf -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="18e67f28" answer="0.2" -->
   For $L(s) = 20/(s + 5)$, what is $|S|$ at steady state ($\omega = 0$)?

   <details><summary>Answer</summary>

   $L(0) = 20/5 = 4$, so $|S| = 1/(1 + 4) = \mathbf{0.20}$.

   </details>

2. <!-- q: exact id="1163821f" answer="2.857143" sigfigs="3" -->
   A unity-feedback plant has steady gain 5. Its gain rises 20%, to 6. What is the exact percentage change in the closed-loop steady gain?

   <details><summary>Answer</summary>

   Nominal closed gain $5/6 = 0.833$; after: $6/7 = 0.857$. Change $= 0.857/0.833 - 1 = \mathbf{2.857\%}$.

   </details>

3. <!-- q: exact id="e3731cf3" answer="-4.30622" sigfigs="3" -->
   Plant steady gain 9, sensor $H$ drifts from 1 to 1.05. What is the exact percentage change in the closed-loop steady gain?

   <details><summary>Answer</summary>

   Nominal $9/(1 + 9) = 0.900$; after: $9/(1 + 9 \times 1.05) = 9/10.45 = 0.861$. Change $= 0.861/0.900 - 1 = \mathbf{-4.31\%}$.

   </details>

4. <!-- q: exact id="0c92a48f" answer="1.414214" sigfigs="3" -->
   At one frequency $L = -1 - j$. What is $|T|$, where $T = L/(1 + L)$?

   <details><summary>Answer</summary>

   $T = (-1 - j)/(-j) = 1 - j$, so $|T| = \sqrt{2} = \mathbf{1.414}$ — greater than 1, so the loop amplifies there, even though $S + T = 1$ exactly.

   </details>

5. <!-- q: sketch id="dbb60340" -->
   Sketch $|S|$ and $|T|$ against frequency for $L(s) = 20/(s + 5)$, from steady state to high frequency. Mark both steady-state values.

   <details><summary>Answer</summary>

   ![Answer sketch with S magnitude starting at 0.20 and rising to 1 and T magnitude starting at 0.80 and falling to 0, for L equals 20 over (s plus 5).](images/ct-w30-20-sketch.svg)

   What to check:
   - At steady state $L(0) = 4$, so $|S| = 0.20$ and $|T| = 0.80$.
   - As frequency rises $|L|$ falls, so $|S|$ climbs toward 1 and $|T|$ falls toward 0.
   - The two curves cross where $|L| \approx 1$; do not draw them summing to 1 — that identity is for the complex numbers.

   </details>

## Before moving on
<!-- bite: a44f36dc-5373-40bb-9cb3-7bc595e171b8 -->

You can compute $S$ and $T$, predict percentage changes, and say where feedback stops protecting you. **Next:** [[control-theory/21-pid-control-1|21 — PID Control 1: The Three Terms]], which shapes the loop gain $L$ itself — and with it, exactly where $S$ is small.

## Related
<!-- bite: e453fd24-9d93-4b2f-b7b6-4d528db8e66b -->

- Previous: [[control-theory/19-steady-state-error-2|19 — Steady-State Error 2: Non-Unity Feedback and Disturbances]] — sensor and disturbance errors, whose steady-state behaviour is $S(0)$ and $T(0)$ in disguise.
- [[control-theory/18-steady-state-error-1|18 — Steady-State Error 1: Test Inputs and Error Constants]]: $S(0) = 0$ is the integrator's zero step error, restated.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: a6f49834-bfa1-494b-b60c-e7ab66a5fa64 -->

**Level:** Intermediate. **Covers:** parameter variation and system changes — the sensitivity function $S = 1/(1+L)$ and complementary sensitivity $T = L/(1+L)$ with $S + T = 1$, percentage predictions for plant gain, time-constant and sensor changes, frequency dependence and peaking, five formula-first worked examples each pictured, a runnable numeric check, pitfalls and limits, and a worked-problems set.

**Where it sits:** lesson 20 of 66, between steady-state error (19) and PID control (21).

Planned from the SSG 522 course outline in the [[old-unilag-systems-engineering/index|Old UNILAG Systems Engineering]] course guide. Numbers checked in `scripts/diagrams/control_wave30.py`; the runnable check was extracted and run with the output shown.
