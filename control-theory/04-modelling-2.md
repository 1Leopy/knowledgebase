---
id: 126ae950-2150-427e-be0f-b8415c8ae56d
---

# Modelling 2: Transfer Functions of Electrical Circuits

Electrical circuits get their transfer functions straight from impedances: each component becomes an expression in $s$, and circuit rules you already know do the rest.

## Before you start
<!-- bite: 82b492bf-20df-473a-84ed-01a7810da005 -->

You should have read [[control-theory/03-modelling-1|03 — Modelling 1: From Physics to Transfer Functions]], and know Ohm's law and Kirchhoff's voltage law (the voltages around a loop add to zero).

After this lesson you will be able to:

1. write the impedance of a resistor, inductor and capacitor in $s$;
2. find a circuit's transfer function with a voltage divider or mesh analysis and Cramer's rule;
3. find the transfer function of inverting and non-inverting op-amp circuits;
4. explain loading, and why two cascaded RC stages aren't two RC transfer functions multiplied.

## What this lesson covers
<!-- bite: c9e10d86-c978-43af-abd1-932a81e5f416 -->

Lesson 03 built the car's transfer function from a differential equation. For circuits there's a quicker road: write each component as an **impedance** in $s$, and treat it like a resistor. Then voltage dividers, loop equations and op-amp formulas give the transfer function directly, with no differential equation in sight.

## Think of it like this
<!-- bite: 1fc4b386-1400-4d6d-a77c-e24efc67e36d -->

A water pipe resists flow the same whether the water is steady or sloshing. A narrow pipe with a heavy flywheel pump resists sloshing more than steady flow; a stretchy balloon in the line passes sloshing easily but blocks steady flow. Impedance is a component's resistance that depends on how fast the signal wiggles, and $s$ stands for that wiggle speed.

**Where the analogy stops working.** Pipes don't shift the timing of the flow. Impedances do: an inductor or capacitor delays the current relative to the voltage, which is why impedances are complex numbers, not just bigger or smaller resistances.

## Impedances
<!-- bite: 3cc02f80-2f27-4415-b4bd-f26b581762eb -->

Starting from rest, Laplace turns each component's law into "voltage = impedance × current":

| Component | Law in time | Impedance $Z(s) = V(s)/I(s)$ |
| --- | --- | --- |
| Resistor $R$ | $v = Ri$ | $R$ |
| Inductor $L$ | $v = L\,di/dt$ | $Ls$ |
| Capacitor $C$ | $i = C\,dv/dt$ | $1/(Cs)$ |

Impedances in **series add**; in **parallel**, their reciprocals add. From here, every rule for resistors works.

## The RLC circuit
<!-- bite: 7c8028eb-5863-4d0b-ba65-e08406a19f3a -->

A source $V$ drives $R$, $L$ and $C$ in series; the output is the capacitor voltage $V_C$. The current is $I = V/(Ls + R + 1/(Cs))$, and $V_C = I/(Cs)$. Divide:

$$\frac{V_C(s)}{V(s)} = \frac{1/(Cs)}{Ls + R + 1/(Cs)} = \frac{1}{LCs^2 + RCs + 1}$$

That's the voltage divider rule, $V_{out}/V_{in} = Z_{out}/Z_{total}$, and it matches lesson 03's differential equation.

With $L = 1$ H, $C = 0.25$ F and $R = 1$ Ω: $\dfrac{1}{0.25s^2 + 0.25s + 1} = \dfrac{4}{s^2 + s + 4}$. So $\omega_n = 2$ rad/s and $\zeta = 1/(2 \times 2) = 0.25$: a wobbly circuit, 44% overshoot (lesson 14).

## Seeing the RLC circuit ring
<!-- bite: aaabe349-2693-4145-84d5-907f976e5606 -->

![Left: the series RLC circuit with R = 1 ohm, L = 1 H and C = 0.25 F, output V_C across the capacitor, V_C/V = 4/(s² + s + 4). Right: after a 1 V step, V_C overshoots to 1.44 V at 1.62 s, 44 percent over, then rings down to 1 V.](images/sweep-rlc-step.svg)

Left: the circuit, with the output taken across the capacitor. Right: what $V_C$ does when the source jumps to 1 V. With $\zeta = 0.25$ there is little damping, so the voltage shoots up to 1.44 V at 1.62 s, 44% past where it ends up, and rings a few times before settling at 1 V. The final value is 1 V because, once the current stops, there is no voltage across $R$ or $L$, so the capacitor holds all of it: the transfer function at $s = 0$ is $4/4 = 1$.

## Mesh analysis: two loops
<!-- bite: c4620982-786a-433b-8287-ad4aaf6e13d1 -->

When the circuit has more than one loop, write Kirchhoff's voltage law for each **mesh current**, and solve the equations with **Cramer's rule**. Take the circuit from the textbook's example 2 (Nise's example 2.10): a source $V$, resistor $R_1$ and inductor $L$ in loop 1; the inductor shared with loop 2, which also has $R_2$ and $C$.

1. Loop 1: $(R_1 + Ls)I_1 - LsI_2 = V$.
2. Loop 2: $-LsI_1 + \left(Ls + R_2 + \dfrac{1}{Cs}\right)I_2 = 0$.

The shared inductor appears in both, with a minus sign off the diagonal. In matrix form, $\begin{bmatrix}R_1 + Ls & -Ls \\ -Ls & Ls + R_2 + 1/(Cs)\end{bmatrix}\begin{bmatrix}I_1 \\ I_2\end{bmatrix} = \begin{bmatrix}V \\ 0\end{bmatrix}$.

## Mesh analysis: Cramer's rule
<!-- bite: 6132cf59-5944-47ba-82b7-ee9ddac4b54c -->

Cramer's rule: replace column 2 of the matrix by the right-hand side, take the determinant, and divide by the matrix's own determinant $\Delta$:

$$I_2 = \frac{\begin{vmatrix}R_1 + Ls & V \\ -Ls & 0\end{vmatrix}}{\Delta} = \frac{LsV}{\Delta}$$

With every component equal to 1 ($R_1 = R_2 = 1$ Ω, $L = 1$ H, $C = 1$ F), $\Delta = (1 + s)(s + 1 + 1/s) - s^2 = (2s^2 + 2s + 1)/s$. Predict before reading on: what's $I_2/V$?

$$\frac{I_2(s)}{V(s)} = \frac{s}{\Delta} = \frac{s^2}{2s^2 + 2s + 1}$$

Two zeros at the origin: the capacitor blocks steady current, so $I_2$ settles to zero after a step.

## Seeing the two loops
<!-- bite: 434b32fb-08c5-400b-8e34-93aaa9934451 -->

![Left: the two-loop circuit with every part equal to 1: loop 1 holds the source V, R1 and the shared inductor L; loop 2 holds L, R2 and C; mesh currents I1 and I2 go clockwise. Right: after a 1 V step, I2 jumps to 0.5 A, swings to -0.104 A at 3.14 s, and settles to zero.](images/sweep-mesh-current.svg)

Left: the circuit, with each loop's mesh current drawn as a clockwise arrow. The inductor sits in both loops, which is why $-Ls$ appears off the diagonal of the matrix.

Right: $I_2$ after the source steps to 1 V. At the first instant the inductor blocks any sudden change in its current and the capacitor acts like a plain wire, so the 1 V sees $R_1$ and $R_2$ in series: $I_2$ jumps to $1/(1 + 1) = 0.5$ A. Then the capacitor charges up, $I_2$ swings a little negative (to $-0.104$ A at 3.14 s) and settles to zero. That is the two zeros at the origin from the bite above, seen in time: a capacitor in the loop means no steady current.

## Op-amps
<!-- bite: bd51adc9-ad0f-4a36-b0b5-4baf096d0fbb -->

An **operational amplifier** has huge gain, draws almost no input current, and in negative feedback keeps its two inputs at the same voltage. Those facts give two formulas, with input impedance $Z_1$ and feedback impedance $Z_2$:

1. **Inverting**: $\dfrac{V_o}{V_i} = -\dfrac{Z_2}{Z_1}$.
2. **Non-inverting**: $\dfrac{V_o}{V_i} = 1 + \dfrac{Z_2}{Z_1}$.

Op-amps are how analogue controllers are built. Put a resistor $R_2$ in series with a capacitor $C$ as the feedback impedance of an inverting amplifier with input resistor $R_1$: $Z_2 = R_2 + 1/(Cs)$, so

$$\frac{V_o}{V_i} = -\frac{R_2 + 1/(Cs)}{R_1} = -\left(\frac{R_2}{R_1} + \frac{1}{R_1Cs}\right)$$

A **PI controller** (lesson 21), with $K_p = R_2/R_1$ and $K_i = 1/(R_1C)$, and a sign flip a second inverter removes.

## Seeing the op-amp PI controller
<!-- bite: 517fe0cf-4e0f-43b1-a7ab-6fa79f5c11ee -->

![Left: an inverting op-amp with input resistor R1 = 10 kilohm and feedback R2 = 20 kilohm in series with C = 100 microfarad, so Kp = 2 and Ki = 1 per second. Right: for a 1 V step error, the output (sign flipped back) jumps to 2 V, then climbs by 1 V every second, reaching 6 V at 4 s.](images/sweep-opamp-pi.svg)

Take $R_1 = 10$ kΩ, $R_2 = 20$ kΩ and $C = 100$ μF. Then $K_p = R_2/R_1 = 2$ and $K_i = 1/(R_1C) = 1/(10\,000 \times 0.0001) = 1$ per second.

Right: what the circuit puts out when its input jumps to 1 V and stays there (after a second inverter removes the minus sign). The resistor $R_2$ gives the jump: $K_p \times 1 = 2$ V at once. The capacitor keeps charging, which adds $K_i \times 1 = 1$ V every second: 6 V at 4 s. A jump plus a climb is exactly what a PI controller does, built from three parts.

## Loading: why stages don't just multiply
<!-- bite: 87395b41-25f8-41c1-a2f0-5ddd6800af85 -->

Two identical RC low-pass stages in a row, each $1/(RCs + 1)$. Is the whole thing $1/(RCs + 1)^2$? Predict, then check.

No. The second stage draws current from the first, changing the first stage's output: the stages **load** each other. Writing the two mesh equations properly, with $R = C = 1$:

$$\frac{V_o}{V_i} = \frac{1}{s^2 + 3s + 1}, \qquad \text{not} \quad \frac{1}{(s+1)^2} = \frac{1}{s^2 + 2s + 1}$$

The poles move from $-1, -1$ to $-0.38$ and $-2.62$. Remember this one: **block diagrams multiply blocks in series only when each block's output isn't affected by what it feeds.** Put a buffer (a non-inverting op-amp with gain 1) between the stages and the product becomes exact.

## Seeing loading slow the circuit
<!-- bite: a0acf433-9974-4401-9625-381aa5db68ad -->

![Left: two RC stages in a row, with the second stage drawing current from the first. Right: the real response 1/(s² + 3s + 1) reaches half way at 2.22 s; the product of two separate stages, 1/(s + 1)², would reach it at 1.68 s.](images/sweep-loading.svg)

Left: the two stages, $R = 1$ Ω and $C = 1$ F each. The purple arrow is the problem: the second stage pulls current through the first resistor, so the first capacitor charges more slowly than it would on its own.

Right: both step responses. The dashed grey curve is the wrong answer, $1/(s+1)^2$, which gets half way at 1.68 s. The blue curve is the real circuit, $1/(s^2 + 3s + 1)$, which needs 2.22 s. The slow pole at $-0.38$ is the one that drags it out.

## Worked example 1: output across the resistor — a high-pass in disguise
<!-- bite: 2081ee06-0249-4987-b309-b3387d3b02b1 -->

**Formula.** Voltage divider with the output across $R$: $\dfrac{V_R}{V_i} = \dfrac{R}{R + 1/(Cs)} = \dfrac{RCs}{RCs + 1}$.

**Knowns:** $R = 2$ kΩ and $C = 100$ μF in series, input a 5 V step. **Want:** the transfer function, the time constant, and the output at one time constant $= ?$

## Worked example 1 continued: output across the resistor — a high-pass in disguise
<!-- bite: 5dfd0664-9f9a-4009-b6fc-27d743742fb0 -->


**Put in the values:** $RC = 2000 \times 100 \times 10^{-6} = \mathbf{0.2}$ s — note the slip this invites: kilohms times microfarads is milliseconds, so $2 \times 100 = 200$ ms $= 0.2$ s, not 200,000 of anything. So $V_R/V_i = \mathbf{0.2s/(0.2s + 1)}$, with a zero at the origin: DC gain is **0**, because the capacitor charges up and blocks the steady input. For a 5 V step the resistor initially takes the whole jump, then the capacitor takes over: $v_R = 5e^{-5t}$, which is $\mathbf{1.84}$ V at $t = RC = 0.2$ s and nearly zero by 1 s. Same two components as a low-pass, opposite output terminal, opposite character.

![A series RC circuit with R equals 2 kilohm and C equals 100 microfarad, time constant 0.2 seconds, output taken across the resistor. A 5 volt step appears across the resistor at once, then decays, reaching 1.84 volts at 0.2 seconds and almost zero by 1 second. The capacitor blocks the steady signal, so the DC gain is zero.](images/sweep-w29-04-rc-highpass.svg)

## Worked example 2: a non-inverting PI circuit, no sign flip to undo
<!-- bite: 7f5ab2b4-69a5-45a3-92da-c1abb8f8199a -->

**Formula.** Non-inverting gain $\dfrac{V_o}{V_i} = 1 + \dfrac{Z_2}{Z_1}$ with $Z_2 = R_2 + 1/(Cs)$ and $Z_1 = R_1$: $\dfrac{V_o}{V_i} = \left(1 + \dfrac{R_2}{R_1}\right) + \dfrac{1}{R_1Cs}$.

**Knowns:** $R_1 = 10$ kΩ, $R_2 = 10$ kΩ, $C = 100$ μF. **Want:** the gains $K_p$ and $K_i$, and the output 4 s after a 1 V step $= ?$

## Worked example 2 continued: a non-inverting PI circuit, no sign flip to undo
<!-- bite: 2dbe37fa-ecd8-4a50-808f-3b0ad75cef5c -->


**Put in the values:** $K_p = 1 + 10/10 = \mathbf{2}$ and $K_i = 1/(R_1C) = 1/(10\,000 \times 0.0001) = \mathbf{1}$ per second, so $V_o/V_i = 2 + 1/s$. The 1 V step jumps the output to $2 \times 1 = \mathbf{2}$ V at once (the resistor $R_2$ path), then the capacitor path climbs at $1 \times 1 = 1$ V per second: $\mathbf{6}$ V at 4 s. Unlike the inverting PI above, there is no minus sign for a second amplifier to remove — the price is that the $+1$ from the non-inverting formula is baked into $K_p$, so $K_p$ can never fall below 1 with passive $R_2$.

![A non-inverting op-amp PI circuit with R1 equals 10 kilohm, feedback of R2 equals 10 kilohm in series with C equals 100 microfarad. Its gain is 2 plus 1 over s. For a 1 volt step the output jumps to 2 volts at once and then climbs by 1 volt every second, reaching 6 volts at 4 seconds, with no sign flip.](images/sweep-w29-04-noninverting.svg)

## Worked example 3: loading, with fresh component values
<!-- bite: e7cb1c7d-af13-4f58-b1aa-eefbf870d53b -->

**Formula.** Two identical directly-coupled RC stages: write both node equations (as in "Loading" above) to get $V_o/V_i = 1/(R^2C^2s^2 + 3RCs + 1)$. The product of the single-stage functions would be $1/(RCs + 1)^2$.

**Knowns:** $R = 2$ Ω and $C = 1$ F in each stage. **Want:** both transfer functions, the real poles, and each one's half-way time $= ?$

## Worked example 3 continued: loading, with fresh component values
<!-- bite: d6e09616-ed3a-451d-aa09-f8be4259babe -->


**Put in the values:** $RC = 2$, so the real circuit is $\mathbf{1/(4s^2 + 6s + 1)}$ with poles $(-6 \pm \sqrt{20})/8 = \mathbf{-0.19}$ and $\mathbf{-1.31}$. The product of singles claims $1/(4s^2 + 4s + 1)$, double pole at $-0.5$. Step both: the product reaches half way at **3.36 s**, the real (loaded) circuit at **4.45 s**. Loading again dragged a pole toward the origin — here to $-0.19$ — and the response with it. Fresh numbers, same lesson: never multiply blocks whose output is being pulled by what they drive.

![Two cascaded RC stages with R equals 2 ohm and C equals 1 farad each. The real circuit is 1 over (4 s squared plus 6 s plus 1), poles at minus 0.19 and minus 1.31, reaching half way at 4.45 seconds. The wrong product of two separate stages would reach half way at 3.36 seconds.](images/sweep-w29-04-loaded.svg)

## Worked example 4: mesh analysis with nothing equal to 1
<!-- bite: d65addb4-1e11-4fbb-a738-1def9df5294c -->

**Formula.** Mesh equations $\begin{bmatrix}R_1 + Ls & -Ls \\ -Ls & Ls + R_2 + 1/(Cs)\end{bmatrix}\begin{bmatrix}I_1 \\ I_2\end{bmatrix} = \begin{bmatrix}V \\ 0\end{bmatrix}$, then Cramer's rule for $I_2$, multiplying top and bottom by $s$ to clear the $1/(Cs)$.

**Knowns:** $R_1 = 2$ Ω, $R_2 = 1$ Ω, $L = 1$ H (shared), $C = 0.5$ F. **Want:** $I_2/V = ?$ and its poles $= ?$

## Worked example 4 continued: mesh analysis with nothing equal to 1
<!-- bite: aab2bcff-8d1f-4d5d-9895-5471d442b1b3 -->


**Put in the values:** $\Delta \cdot s = (2 + s)(s^2 + s + 2) - s^3 = \mathbf{3s^2 + 4s + 4}$, and Cramer's rule gives $I_2/V = Ls/\Delta = \mathbf{s^2/(3s^2 + 4s + 4)}$. The poles solve $3s^2 + 4s + 4 = 0$: $s = \mathbf{-0.67 \pm 0.94j}$, a damped ring. And the $s^2$ numerator still says what the all-ones example said: $I_2$ settles to zero for a step, because the capacitor in loop 2 blocks steady current.

![Mesh analysis on a two-loop circuit with R1 equals 2 ohm, a shared inductor L equals 1 henry, R2 equals 1 ohm and C equals 0.5 farad. Mesh currents I1 and I2 both go clockwise. The determinant times s is 3 s squared plus 4 s plus 4, so I2 over V equals s squared over (3 s squared plus 4 s plus 4), poles at minus 0.67 plus or minus 0.94j.](images/sweep-w29-04-mesh.svg)

## Common pitfalls
<!-- bite: 80a6e726-7fe8-4789-ab71-eb298c94c25f -->

1. **Forgetting impedance of a capacitor is $1/(Cs)$.** Not $Cs$.
2. **Dropping the minus sign on shared components** in mesh equations.
3. **Multiplying loaded stages.** Write the full circuit equations or add a buffer.
4. **Forgetting the inverting amplifier's minus sign.**
5. **Unit slips in $RC$ and $R_1C$.** kΩ × μF = ms, and $1/(RC)$ needs seconds: $R_1 = 10$ kΩ with $C = 100$ μF gives $K_i = 1$, not 1000 (worked example 2).
6. **Believing an ideal op-amp's ramp forever.** Worked example 2's output climbs without limit on paper; a real amplifier saturates at its supply rails within seconds. The transfer function describes the circuit only while it is unsaturated.

## Check your understanding
<!-- bite: 758697f4-53f3-49f5-ac6b-e2d2bd9e4b0c -->

Try each one before you open the answer.

1. <!-- q: mcq id="5f3b9c20" -->
   A resistor $R$ and capacitor $C$ are in series, and the output is taken across the resistor. What is $V_R/V_i$?

   - [ ] $1/(RCs + 1)$
   - [x] $RCs/(RCs + 1)$
   - [ ] $RCs$
   - [ ] $1/(RCs)$

   <details><summary>Answer</summary>

   Voltage divider: $R/(R + 1/(Cs)) = RCs/(RCs + 1)$, a high-pass filter.

   </details>

2. <!-- q: exact id="a9d27e41" answer="0.5" accept="1/2" -->
   A series RLC circuit has $L = 1$ H, $C = 1$ F and $R = 1$ Ω, with the output across $C$: $1/(s^2 + s + 1)$. What is its damping ratio?

   <details><summary>Answer</summary>

   $\omega_n = 1$ and $2\zeta\omega_n = 1$, so $\zeta = 0.5$.

   </details>

3. <!-- q: exact id="0c6e8b13" answer="-5" accept="−5" -->
   An inverting op-amp has a 10 kΩ input resistor and a 50 kΩ feedback resistor. What is its gain?

   <details><summary>Answer</summary>

   $-Z_2/Z_1 = -50/10 = -5$.

   </details>

4. <!-- q: gap id="e1b47d96" answers="4;10" -->
   A PI controller is built as an inverting op-amp with input resistor $R_1 = 25$ kΩ and feedback $R_2 = 100$ kΩ in series with $C = 4$ μF. Its gains are $K_p = $ ___ and $K_i = 1/(R_1C) = $ ___ per second.

   <details><summary>Answer</summary>

   $K_p = 100/25 = 4$; $K_i = 1/(25000 \times 4 \times 10^{-6}) = 10$.

   </details>

5. <!-- q: open id="7d20c3a5" -->
   Why isn't the transfer function of two cascaded RC stages equal to the product of the two single-stage transfer functions?

   <details><summary>Answer</summary>

   The second stage draws current from the first, so the first stage's output voltage is lower than it would be unloaded. Its single-stage transfer function assumed nothing was connected. Multiplying blocks is only valid when each output is unaffected by what it drives, for example with a buffer amplifier between them.

   </details>

## Limits: ideal components, real circuits
<!-- bite: 19ee46c3-b946-42b5-8305-62a459cf54b8 -->

- **Ideal $L$ and $C$ have no losses.** Real inductors have winding resistance and capacitors leak; at low frequencies and long times those move the poles this lesson computes.
- **Op-amps saturate and slew.** The gain formulas hold only inside the supply rails and below the slew-rate limit — check the output a worked example predicts against both.
- **Loading cuts both ways.** A stage that must drive a heavy load is not described by its unloaded transfer function, whether the load is a second RC stage or the next system in the chain.

## Check your understanding: worked problems
<!-- bite: 877adadc-1108-418a-b20a-271998cd1248 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="1efc7e49" answer="0.5" sigfigs="2" -->
   A series RC circuit has $R = 5$ kΩ and $C = 100$ μF, output across the capacitor. What is its time constant, in seconds?

   <details><summary>Answer</summary>

   $RC = 5000 \times 100 \times 10^{-6} = \mathbf{0.50}$ s.

   </details>

2. <!-- q: exact id="48694f5e" answer="0" -->
   For that same circuit (output across the capacitor), what is the DC gain $V_o/V_i$ at $s = 0$?

   <details><summary>Answer</summary>

   $V_o/V_i = 1/(RCs + 1)$ across the capacitor, so at $s = 0$ the gain is $\mathbf{1}$: once charging stops there is no current, hence no drop across $R$, and the capacitor holds the whole input. (Across the _resistor_ the same circuit's gain $RCs/(RCs + 1)$ would be 0 at DC — worked example 1.)

   </details>

3. <!-- q: exact id="f4776b0c" answer="4" -->
   A non-inverting op-amp has $R_1 = 20$ kΩ and a feedback resistor $R_2 = 60$ kΩ (no capacitor). What is its gain?

   <details><summary>Answer</summary>

   $1 + Z_2/Z_1 = 1 + 60/20 = \mathbf{4}$.

   </details>

4. <!-- q: gap id="3a6df3b1" answers="4;2" -->
   An inverting PI op-amp has $R_1 = 50$ kΩ, feedback $R_2 = 200$ kΩ in series with $C = 10$ μF. Its $K_p = $ ___ and $K_i = $ ___ per second.

   <details><summary>Answer</summary>

   $K_p = 200/50 = \mathbf{4}$; $K_i = 1/(50\,000 \times 10 \times 10^{-6}) = 1/0.5 = \mathbf{2}$ per second.

   </details>

5. <!-- q: mcq id="cc39a480" -->
   Two identical RC low-pass stages ($R = C = 1$) are connected directly, output across the second capacitor. What is the true transfer function?

   - [ ] $1/(s + 1)^2$
   - [x] $1/(s^2 + 3s + 1)$
   - [ ] $1/(s^2 + s + 1)$
   - [ ] $1/(2s + 1)$

   <details><summary>Answer</summary>

   $1/(s^2 + 3s + 1)$: the second stage loads the first, so the product of single-stage functions is wrong (worked example 3 shows the same effect with $R = 2$).

   </details>

## Before moving on
<!-- bite: 8b350e63-7c4e-4333-8b7f-af7d590a2cc0 -->

You can find any linear circuit's transfer function from impedances. **Next:** [[control-theory/05-modelling-3|05 — Modelling 3: Translational Mechanical Systems]], the same idea for masses, springs and dampers.

## Related
<!-- bite: faebc59a-c3a9-4e8f-909b-f73f194b7e87 -->

- Previous: [[control-theory/03-modelling-1|03 — Modelling 1: From Physics to Transfer Functions]] — the same algebra from a differential equation; impedances here skip the equation.
- [[hardware/01-electricity|Hardware: Electricity]]
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: 027f0ba7-bea3-44aa-8fe0-749906c0569e -->

**Level:** Intermediate. **Covers:** impedances, the voltage divider and the RLC circuit, mesh analysis with Cramer's rule, inverting and non-inverting op-amps, an op-amp PI controller, and loading.

**Where it sits:** lesson 4 of 58, part 2 of the modelling lessons.

**Source:** the author's course notes, A. M. Hussein, *Control Engineering*, Benha University: chapter 3 (sections 2 and 3, examples 1 to 4) and chapter 6 (section 6); worked circuits after N. S. Nise, *Control Systems Engineering*. Numbers checked in `scripts/diagrams/control_theory.py`; new worked-example pictures and their numbers from `scripts/diagrams/control_sweep.py`.
