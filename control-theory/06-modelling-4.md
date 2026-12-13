---
id: 2eb5b75c-8a2a-4576-9fc5-98efe345b5b7
---

# Modelling 4: Rotational Systems, Gears and the DC Motor

Rotating systems follow the same laws as straight-line ones, with torque, angle and inertia, and gears and a DC motor complete the plant.

## Before you start
<!-- bite: fa8d9adb-2b7e-45fb-86a3-4d68bcd8d650 -->

You should have read [[control-theory/05-modelling-3|05 — Modelling 3: Translational Mechanical Systems]].

After this lesson you will be able to:

1. write the torque laws for inertia, torsional springs and rotational dampers;
2. find the transfer function of a two-inertia system;
3. use the gear relations and reflect inertia and damping through a gear train;
4. model a DC motor, find its constants from its torque-speed curve, and get its transfer function.

## What this lesson covers
<!-- bite: 2f4ec753-dc6c-40f7-8151-36e385b345fc -->

The classic control plant is a motor turning a load through gears: an antenna, a robot joint, a printer head. The textbook's opening picture is an antenna azimuth position control system. Everything in this lesson builds up to that plant's transfer function: rotational elements, then gears, then the motor itself.

## Think of it like this
<!-- bite: def4a847-4461-4d45-b7b6-901586d715b5 -->

A spinning playground roundabout is hard to start and hard to stop: that's inertia. Fix it to the ground with a twisted rubber band and it springs back: a torsional spring. Drag your foot on the ground and it slows: a damper. A bicycle's gears let your legs turn slowly with big force while the wheel spins fast with small force.

**Where the analogy stops working.** On a bike you feel the gears change the effort. In a model, the gears also change how heavy the load *looks* from the motor: a big load behind a big gear reduction feels light, by the square of the ratio.

## The rotational elements
<!-- bite: 8bcfeac0-8843-471a-877e-63c67b24b9b2 -->

| Element | Torque law | In $s$ |
| --- | --- | --- |
| Inertia $J$ | $T = J\ddot\theta$ | $Js^2$ |
| Torsional spring $K$ | $T = K(\theta_1 - \theta_2)$ | $K$ |
| Rotational damper $B$ | $T = B(\dot\theta_1 - \dot\theta_2)$ | $Bs$ |

Newton's law for rotation: the sum of torques equals $J$ times the angular acceleration. $K$ is in N·m/rad and $B$ in N·m·s/rad. The method is the same as in Modelling 3: one equation per angle, each spring and damper using the difference of its ends.

## A two-inertia system
<!-- bite: 913d59cb-7409-426f-aae1-7abcaea36ab6 -->

The textbook's example 6: torque $T$ drives inertia $J_1$ (damper $B_1$ to ground), joined by a shaft of stiffness $K$ to inertia $J_2$ (damper $B_2$ to ground).

At $\theta_1$: $T = (J_1s^2 + B_1s + K)\theta_1 - K\theta_2$

At $\theta_2$: $0 = -K\theta_1 + (J_2s^2 + B_2s + K)\theta_2$

Cramer's rule, or substitution, gives

$$\frac{\theta_2(s)}{T(s)} = \frac{K}{(J_1s^2 + B_1s + K)(J_2s^2 + B_2s + K) - K^2}$$

The same shape as the two-mass system: diagonal terms collect everything at a node, the shared shaft appears off the diagonal.

## Seeing the two inertias
<!-- bite: af5cde7a-2b0e-4daa-aafd-0cf369ea8d9c -->

![The two-inertia system: torque T turns inertia J1, which has a damper B1 to ground; a shaft of stiffness K joins it to inertia J2, which has a damper B2 to ground. The angles are theta1 and theta2, and the shaft twists by theta1 minus theta2.](images/sweep-two-inertia.svg)

The same picture as the two masses in lesson 05, turned on its side. Each disk has its own angle, so there are two equations. The shaft is a torsional spring: it twists by $\theta_1 - \theta_2$, so $K$ touches both disks and is the one thing off the diagonal.

## Gears
<!-- bite: e57f0855-89c6-47fb-bb56-00c9bb79b154 -->

A gear with $N_1$ teeth drives one with $N_2$ teeth. The teeth that pass each other are equal in number, so $N_1\theta_1 = N_2\theta_2$. And an ideal gear stores no energy, so the work in equals the work out, $T_1\theta_1 = T_2\theta_2$. Together:

$$\frac{\theta_2}{\theta_1} = \frac{N_1}{N_2} = \frac{T_1}{T_2}$$

A small gear driving a big one ($N_1 < N_2$) **slows the output and multiplies its torque**. Each meshing pair reverses the direction of rotation, so an even number of gears in a line reverses the output and an odd number doesn't.

## Seeing the gears turn
<!-- bite: 5bd76b4a-dbec-4684-a643-818cc9dda881 -->

![A small gear with N1 = 25 teeth drives a big one with N2 = 100. One full turn of the small gear, 360 degrees, turns the big one 90 degrees the other way, and a 1 N·m torque in becomes 4 N·m out. Work in equals work out: 1 × 360 = 4 × 90.](images/sweep-gears.svg)

The small gear has 25 teeth, the big one 100. Turn the small gear once round (360°) and 25 teeth pass; on the big gear, 25 teeth is a quarter of the way round, so it turns 90°, and the other way. Put in 1 N·m and get out 4 N·m. Nothing is lost: $1 \times 360 = 4 \times 90$.

## Reflecting through gears
<!-- bite: 4b81e5c8-e066-4223-a2df-df4e362108f8 -->

A motor sees the load through the gears. Moving an inertia or damper from the load side to the motor side, it gets multiplied by the **square** of the gear ratio:

$$J_{at\ motor} = J_{load}\left(\frac{N_1}{N_2}\right)^2, \qquad B_{at\ motor} = B_{load}\left(\frac{N_1}{N_2}\right)^2$$

(The square appears because the gears scale both the angle and the torque.) Worked: a motor with $J_m = 0.5$ kg·m² drives an 8 kg·m² load with 4 N·m·s/rad of damping through gears with $N_1 = 25$, $N_2 = 100$. Then

$$J_{eq} = 0.5 + 8 \times (1/4)^2 = 1, \qquad B_{eq} = 4 \times (1/4)^2 = 0.25$$

The heavy load looks like half a unit of inertia to the motor. That's why motors drive loads through big gear reductions.

## Seeing the load folded in
<!-- bite: ef0428e3-b0dc-464c-ada4-b1d520013c3c -->

![Top: a motor with Jm = 0.5 drives, through 25:100 gears, a load of J = 8 and B = 4. Bottom: what the motor feels with the gears taken away: the load shrinks by (25/100)² = 1/16, so J_eq = 0.5 + 8/16 = 1 and B_eq = 4/16 = 0.25.](images/sweep-gear-reflect.svg)

Top: the real machine, motor, gears and load. Bottom: the same machine as the motor feels it, with the gears folded away. Every load number is divided by $4^2 = 16$ on the way through. So a load 16 times heavier than the motor ends up feeling the same as the motor's own $0.5$ kg·m², and the total is 1.

## The DC motor's equations
<!-- bite: 43f8bcfb-0509-4445-b705-efa2f9654fee -->

A DC motor turns current into torque and, while spinning, generates a voltage that opposes the supply (the **back emf**). With armature resistance $R_a$, inductance $L_a$, constant field:

1. **Torque**: $T_m = K_ti_a$, where $K_t$ is the **torque constant**.
2. **Back emf**: $e_b = K_b\omega_m$, where $K_b$ is the **back-emf constant**.
3. **Electrical**: $e_a = R_ai_a + L_a\,di_a/dt + e_b$.
4. **Mechanical**: $T_m = J\ddot\theta_m + B\dot\theta_m$ (plus any load torque).

In SI units, an ideal motor has $K_t = K_b$. Usually $L_a$ is small, and neglecting it, the transfer function from armature voltage to shaft angle is

$$\frac{\theta_m(s)}{E_a(s)} = \frac{K_t/(R_aJ)}{s\left(s + \dfrac{1}{J}\left(B + \dfrac{K_tK_b}{R_a}\right)\right)}$$

Notice $K_tK_b/R_a$ adds to $B$: **the back emf acts like extra damping.**

## Seeing the motor's two halves
<!-- bite: 2ac1ce9b-3474-4722-849e-6d27ca86b71b -->

![Left, electrical: the armature voltage e_a drives current i_a through R_a and L_a against the back emf e_b = K_b omega. Right, mechanical: the current makes torque T_m = K_t i_a, which turns inertia J against damping B.](images/sweep-dc-motor.svg)

The motor is a circuit on the left and a spinning shaft on the right, joined by two constants. Current makes torque ($K_t$, left to right). Spinning makes a voltage that opposes the supply ($K_b$, right to left). Follow the loop round: faster spin, bigger $e_b$, less voltage left for $R_a$, less current, less torque. The motor brakes itself, which is why $K_tK_b/R_a$ shows up as extra damping.

## The motor's constants from its curve
<!-- bite: ba6e9947-7b1f-415b-ba33-f85f2de02285 -->

At steady state, the motor's torque-speed curve is a straight line, and its two ends give both constants (the textbook's method):

1. **Stall** (speed 0, torque $T_{st}$): $e_a = R_aT_{st}/K_t$, so $K_t = R_aT_{st}/e_a$.
2. **No load** (torque 0, speed $\omega_{nL}$): $e_a = K_b\omega_{nL}$, so $K_b = e_a/\omega_{nL}$.

Worked: at $e_a = 100$ V a motor has no-load speed 50 rad/s and stall torque 100 N·m, with $R_a = 2$ Ω. Then $K_b = 100/50 = 2$ and $K_t = 2 \times 100/100 = 2$, equal, as they should be.

## Seeing the torque-speed line
<!-- bite: 8ff92427-e517-48c7-b0e1-e5946ceef7a7 -->

![The torque-speed line at e_a = 100 V: stall torque 100 N·m at zero speed, no-load speed 50 rad/s at zero torque. The stall end gives K_t = 2 × 100/100 = 2, the no-load end K_b = 100/50 = 2. In between, T = 100 minus 2 omega.](images/sweep-torque-speed.svg)

The worked motor's line. The red end (stalled, not turning) has no back emf, so all 100 V drive current through $R_a$: that gives $K_t$. The green end (no load) makes no torque, so no current flows and the back emf equals the supply: that gives $K_b$. Every point in between is a load the motor can hold: at 25 rad/s it gives 50 N·m.

## Putting it together
<!-- bite: 21bb2b60-58c0-44f2-b916-c746c7d5bc22 -->

That motor drives the geared load from before, so $J = 1$ and $B = 0.25$ at the motor. Predict before reading on: what's $\theta_L/E_a$?

$$\frac{1}{J}\left(B + \frac{K_tK_b}{R_a}\right) = 0.25 + 2 = 2.25, \qquad \frac{K_t}{R_aJ} = 1$$

$$\frac{\theta_m}{E_a} = \frac{1}{s(s + 2.25)}, \qquad \frac{\theta_L}{E_a} = \frac{1}{4} \cdot \frac{1}{s(s + 2.25)} = \frac{0.25}{s(s + 2.25)}$$

A pole at the origin (angle is the integral of speed: type 1, lesson 18) and one at $-2.25$. That's the standard position-control plant you'll meet in almost every later example.

## The geared motor as a block diagram
<!-- bite: bf250300-2991-42c8-a60f-e666924547e9 -->

Here is the same plant drawn block by block, so you can see where each constant sits.

![Block diagram of the geared DC motor: armature voltage minus back emf, divided by the armature resistance, gives current; times Kt gives torque; through 1 over (J s + B) gives speed; integrating gives the motor angle, which the gear ratio N1 over N2 turns into the load angle; speed times Kb feeds back as the back emf.](images/ct-dc-motor.svg)

## Worked example 1: a two-inertia system whose angle never settles
<!-- bite: 0c4bdbc1-ab4a-4a37-910b-f507de575d6e -->

**Formula.** $\dfrac{\theta_2}{T} = \dfrac{K}{(J_1s^2 + B_1s + K)(J_2s^2 + B_2s + K) - K^2}$ from the node equations above.

**Knowns:** $J_1 = 2$, $J_2 = 4$ kg·m², $B_1 = 1$, $B_2 = 2$ N·m·s/rad to ground, shaft $K = 20$ N·m/rad, and a steady torque $T = 10$ N·m on $J_1$.

**Want:** $\theta_2/T$ and the behaviour of $\theta_2$ $= ?$

## Worked example 1 continued: a two-inertia system whose angle never settles
<!-- bite: 951cce2f-e1fc-4855-b2e2-5425abbeca02 -->


**Put in the values:** diagonals $2s^2 + s + 20$ and $4s^2 + 2s + 20$, so

$$\frac{\theta_2}{T} = \frac{20}{8s^4 + 8s^3 + 122s^2 + 60s}$$

Look at the denominator: **there is no constant term**, so $s = 0$ is a pole. That is the slip case to spot before calculating anything: with no torsional spring anchoring either disk to ground, a steady torque does not give a steady angle — the pair eventually turns at a steady _speed_ (the dampers set it) and the angle ramps forever. Simulated, $\theta_2$ reaches about **26.6 rad at 10 s** and is still rising. A DC-gain question here has answer "infinite, because the angle integrates the speed", and saying so is the correct working, not a failure to finish.

## Seeing the two-inertia ramp
<!-- bite: 6c3ea749-a53e-48fd-b231-9a49e495f402 -->

![A two-inertia system with J1 equals 2 and J2 equals 4 joined by a shaft of stiffness 20, dampers 1 and 2 to ground, driven by a steady torque of 10 newton metres at J1. Theta2 over T is 20 over (8 s to the fourth plus 8 s cubed plus 122 s squared plus 60 s). The denominator has no constant term, a pole at the origin, so theta2 does not settle: it ramps, reaching about 26.6 radians at 10 seconds and still rising.](images/sweep-w29-06-two-inertia.svg)

## Worked example 2: reflecting a heavy load through 15:60 gears
<!-- bite: e057884e-6d9f-40bf-aa4b-0d3de43a1df9 -->

**Formula.** $J_{at\ motor} = J_{load}(N_1/N_2)^2$ and $B_{at\ motor} = B_{load}(N_1/N_2)^2$; add the motor's own $J_m$.

**Knowns:** $N_1 = 15$, $N_2 = 60$, load $J_{load} = 32$ kg·m² with $B_{load} = 8$ N·m·s/rad, motor $J_m = 1$ kg·m².

**Want:** the equivalent inertia and damping at the motor $= ?$

## Worked example 2 continued: reflecting a heavy load through 15:60 gears
<!-- bite: 05778bed-eb6e-4b91-b7a8-d2b3613d52ec -->


**Put in the values:** ratio $= 15/60 = 1/4$, squared $= 1/16$. $J_{eq} = 1 + 32/16 = \mathbf{3}$ kg·m² and $B_{eq} = 8/16 = \mathbf{0.5}$ N·m·s/rad. The slip: reflecting by the ratio itself (not squared) would claim $1 + 8 = 9$, three times too heavy — the square appears because gears scale angle _and_ torque.

![A load of J equals 32 and B equals 8 behind 15 to 60 gears, ratio one quarter, on a motor with Jm equals 1. Reflected through the gears by the square of the ratio, the load looks like J equals 2 and B equals 0.5 at the motor, so the motor feels Jeq equals 3 and Beq equals 0.5.](images/sweep-w29-06-reflect.svg)

## Worked example 3: both motor constants from one torque–speed line
<!-- bite: 98dce383-4faa-47a2-9248-9f1bb786114f -->

**Formula.** Stall end: $K_t = R_aT_{st}/e_a$. No-load end: $K_b = e_a/\omega_{nL}$. The line between them is straight.

**Knowns:** at $e_a = 60$ V the no-load speed is $\omega_{nL} = 40$ rad/s, the stall torque is $T_{st} = 45$ N·m, and $R_a = 2$ Ω.

**Want:** $K_b$, $K_t$, and the torque available at 20 rad/s $= ?$

## Worked example 3 continued: both motor constants from one torque–speed line
<!-- bite: 439251c3-6898-4772-8fae-9226333fcd32 -->


**Put in the values:** $K_b = 60/40 = \mathbf{1.5}$ V·s/rad. $K_t = 2 \times 45/60 = \mathbf{1.5}$ N·m/A — equal, as an ideal SI motor requires; if your two numbers disagree, suspect a units slip (revolutions per minute against radians per second is the usual one). The line runs from $(0, 45)$ to $(40, 0)$, so at $\omega = 20$ rad/s it gives $45 - 45 \times 20/40 = \mathbf{22.5}$ N·m.

![The torque-speed line at 60 volts: stall torque 45 newton metres at zero speed, no-load speed 40 radians per second at zero torque. The stall end gives Kt equals 1.5 and the no-load end Kb equals 1.5. In between, at 20 radians per second, the motor holds 22.5 newton metres.](images/sweep-w29-06-torque-speed.svg)

## Worked example 4: the geared motor's speed, end to end
<!-- bite: 9374445e-6d70-4746-8686-f60a73e3facb -->

**Formula.** $\dfrac{\theta_m}{E_a} = \dfrac{K_t/(R_aJ)}{s\,(s + (B + K_tK_b/R_a)/J)}$ with the reflected $J$ and $B$ from worked example 2; load angle is the motor angle times $N_1/N_2$.

**Knowns:** $K_t = K_b = 1.5$, $R_a = 2$ Ω, $J_{eq} = 3$, $B_{eq} = 0.5$, gears 15:60, and $e_a = 60$ V.

**Want:** $\theta_m/E_a$, $\theta_L/E_a$, and the two steady speeds $= ?$

## Worked example 4 continued: the geared motor's speed, end to end
<!-- bite: 7f10b5b2-9d81-4b51-8ca2-f84ee21e8df9 -->


**Put in the values:** $(B + K_tK_b/R_a)/J = (0.5 + 2.25/2)/3 = 1.625/3 = \mathbf{0.542}$, and $K_t/(R_aJ) = 1.5/6 = \mathbf{0.25}$, so $\theta_m/E_a = 0.25/(s(s + 0.542))$ and $\theta_L/E_a = \mathbf{0.0625/(s(s + 0.542))}$. Speed is the derivative, so $\omega_m/E_a = 0.25/(s + 0.542)$: at 60 V the motor settles at $0.25 \times 60/0.542 = \mathbf{27.7}$ rad/s, and the load, a quarter of that, at $\mathbf{6.9}$ rad/s. The origin pole again says the _angles_ ramp; the speeds are what settle.

![The geared motor of the worked examples at 60 volts: motor inertia 3, damping 0.5, Kt equals Kb equals 1.5, Ra equals 2, gears 15 to 60. The motor angle transfer function is 0.25 over (s (s plus 0.542)). The motor speed settles at 27.7 radians per second and the load speed, a quarter of it, at 6.9 radians per second.](images/sweep-w29-06-motor-speeds.svg)

## Common pitfalls
<!-- bite: 66ba7a85-b127-4502-8ab2-bcb795298781 -->

1. **Reflecting by the ratio, not its square.** Inertia and damping scale by $(N_1/N_2)^2$.
2. **Inverting the gear ratio.** $\theta_2/\theta_1 = N_1/N_2$: the output turns less when it has more teeth.
3. **Forgetting the back emf.** It's the motor's built-in feedback and adds damping $K_tK_b/R_a$.
4. **Treating $K_t$ and $K_b$ as unrelated.** In SI units they're equal for an ideal motor.
5. **Expecting a steady angle from a steady torque.** With no spring to ground the angle integrates the speed (worked examples 1 and 4): ask for the steady _speed_ instead, or the answer really is a ramp.
6. **Mixing revolutions per minute with radians per second in $K_b$.** $K_b$ in V·s/rad needs $\omega$ in rad/s; a no-load speed quoted in rpm must be converted ($\times 2\pi/60$) before dividing into $e_a$.

## Check your understanding
<!-- bite: 4b8d5b35-23ad-4a15-984b-1c083f15959a -->

Try each one before you open the answer.

1. <!-- q: exact id="6b1d9e20" answer="0.33333" accept="1/3" sigfigs="3" -->
   A 20-tooth gear drives a 60-tooth gear. What is $\theta_2/\theta_1$?

   <details><summary>Answer</summary>

   $N_1/N_2 = 20/60 = 1/3$. The output turns a third as far, with three times the torque.

   </details>

2. <!-- q: exact id="c4a8f371" answer="1" -->
   A 9 kg·m² load sits behind that same 20:60 gear pair. What inertia does the motor see, in kg·m²?

   <details><summary>Answer</summary>

   $9 \times (20/60)^2 = 9/9 = 1$.

   </details>

3. <!-- q: exact id="2f9e5b06" answer="3" -->
   At 120 V, a DC motor's no-load speed is 40 rad/s. What is $K_b$, in V·s/rad?

   <details><summary>Answer</summary>

   $K_b = e_a/\omega_{nL} = 120/40 = 3$.

   </details>

4. <!-- q: mcq id="8d3c1a47" -->
   In $\theta_m/E_a = \dfrac{K_t/(R_aJ)}{s(s + (B + K_tK_b/R_a)/J)}$, what does the term $K_tK_b/R_a$ represent?

   - [ ] The motor's inertia
   - [x] Extra damping from the back emf
   - [ ] The gear ratio
   - [ ] The armature inductance

   <details><summary>Answer</summary>

   The back emf opposes the supply in proportion to speed, so the current, and therefore the torque, fall as speed rises: exactly what a damper does.

   </details>

5. <!-- q: open id="e0b6a83d" -->
   Why do motors usually drive heavy loads through a large gear reduction, judging by how inertia is reflected?

   <details><summary>Answer</summary>

   A load's inertia appears at the motor multiplied by $(N_1/N_2)^2$. With a 1:10 reduction, the load looks 100 times lighter, so a small, fast motor can accelerate it, while the gears also multiply the motor's torque at the load.

   </details>

## Limits: ideal gears, an ideal motor
<!-- bite: 205d01df-b27c-4f7b-b803-135181d8458c -->

- **Ideal gears transmit all the power.** Real backlash, friction and tooth compliance add dead zones and extra poles the reflection formulas ignore.
- **Armature inductance was neglected.** It matters for fast current changes (high electrical bandwidth); lesson 21's filtered derivative is one place it returns.
- **$K_t = K_b$ is an ideal-motor identity.** Saturation, brush drops and heating move the real constants, and stall is a brief condition, not an operating point — a stalled motor at full voltage overheats.

## Check your understanding: worked problems
<!-- bite: 92460bbb-ea10-4eba-923d-77762087b088 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="76f92ad9" answer="0.2" sigfigs="2" -->
   A 12-tooth gear drives a 60-tooth gear. What is $\theta_2/\theta_1$?

   <details><summary>Answer</summary>

   $N_1/N_2 = 12/60 = \mathbf{0.20}$. The output turns a fifth as far, with five times the torque.

   </details>

2. <!-- q: exact id="e7862248" answer="2" -->
   A 50 kg·m² load sits behind that same 12:60 gear pair. What inertia does the motor see from the load alone, in kg·m²?

   <details><summary>Answer</summary>

   $50 \times (12/60)^2 = 50/25 = \mathbf{2}$ kg·m².

   </details>

3. <!-- q: exact id="2af8a916" answer="2.5" sigfigs="2" -->
   At 100 V, a DC motor's no-load speed is 40 rad/s. What is $K_b$, in V·s/rad?

   <details><summary>Answer</summary>

   $K_b = e_a/\omega_{nL} = 100/40 = \mathbf{2.5}$ V·s/rad.

   </details>

4. <!-- q: exact id="07851c99" answer="50" sigfigs="2" -->
   That motor ($K_b = 2.5$, and $K_t = K_b$ in SI) has $R_a = 5$ Ω. What is its stall torque at 100 V, in N·m?

   <details><summary>Answer</summary>

   Rearrange $K_t = R_aT_{st}/e_a$: $T_{st} = K_te_a/R_a = 2.5 \times 100/5 = \mathbf{50}$ N·m. (Equivalently: stall current $100/5 = 20$ A times $K_t = 2.5$.)

   </details>

5. <!-- q: mcq id="b77dcf13" -->
   A geared motor's angle transfer function is $\theta_L/E_a = 0.0625/(s(s + 0.542))$. What happens to $\theta_L$ under a steady voltage?

   - [ ] It settles to a constant angle
   - [x] It ramps without limit (the pole at the origin integrates the steady speed)
   - [ ] It oscillates forever
   - [ ] It decays to zero

   <details><summary>Answer</summary>

   It ramps: the $s$ in the denominator is an integrator, so a settled speed means a forever-growing angle — worked example 4's load speed of 6.9 rad/s, written as an angle.

   </details>

## Before moving on
<!-- bite: 47abc184-19c7-4205-98a7-53037d87a551 -->

You can model rotational systems, gears and a DC motor. **Next:** [[control-theory/07-modelling-5|07 — Modelling 5: Linearisation and System Identification]], which deals with plants that aren't linear, and plants whose models you have to measure.

## Related
<!-- bite: 0cfcafd8-7f11-47b6-a3f2-c3f7b95b2e7c -->

- Previous: [[control-theory/05-modelling-3|05 — Modelling 3: Translational Mechanical Systems]] — the same node equations, turned through ninety degrees.
- [[robotics/03-actuators-and-motion|Robotics: Actuators and Motion]]
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: a90c2e8b-6203-4007-abca-fd46a2db5f76 -->

**Level:** Intermediate. **Covers:** rotational elements, a two-inertia system, gear relations and reflected impedances, DC motor equations, motor constants from the torque-speed curve, and the geared motor's transfer function.

**Where it sits:** lesson 6 of 58, part 4 of the modelling lessons.

**Source:** the author's course notes, A. M. Hussein, *Control Engineering*, Benha University, chapter 6 (sections 5 and 7, examples 6, 10 and 13). Numbers and the original diagrams from `scripts/diagrams/control_theory.py`; new worked-example pictures and their numbers from `scripts/diagrams/control_sweep.py`.
