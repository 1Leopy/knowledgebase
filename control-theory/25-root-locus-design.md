---
id: a42eea37-3fdd-40b2-87bc-dfe5cabe098c
---

# Design by Root Locus: Lead and Lag Compensators

Lesson 24 let you test any point and name its gain. But what if the pole your specification needs is not on any locus at all — can a compensator bend the locus to reach it?

## Before you start
<!-- bite: 435d2d2c-bf73-4997-bbdd-0ee0a4ad3605 -->

You should have read [[control-theory/24-root-locus-2|24 — Root Locus 2: Test Points, Departure Angles and Positive Feedback]], and be able to turn an overshoot and settling time into a target pole ([[control-theory/14-time-response-1|14 — Time Response 1: First- and Second-Order Systems]]).

After this lesson you will be able to:

1. explain what adding a pole or a zero does to the root locus;
2. design a lead compensator by the angle-deficiency method;
3. design a lag compensator to improve steady-state error without disturbing the transient;
4. name the op-amp realisations of PI, PD, PID, lead and lag.

## What design by root locus is
<!-- bite: 8c263dbf-af85-4c8d-93b7-fe3679c10561 -->

Turning the gain moves the closed-loop poles only **along** the locus. If the specification needs a pole at a point B that isn't on the locus, no gain will do: at the right overshoot you can only get the settling time of point A, on the locus. The fix is to **reshape the locus** by adding a **compensator** $G_c(s)$, whose own poles and zeros bend the branches so they pass through B.

Compensators come in three families:

1. **Lead compensator**, a practical PD: improves the transient.
2. **Lag compensator**, a practical PI: improves the steady-state error.
3. **Lag-lead compensator**, a practical PID: both.

## Think of it like this
<!-- bite: 89bb6a40-35a1-48eb-b7ce-e84bc16a08f7 -->

The root locus is a set of railway tracks the poles must ride. If the station you want isn't on the tracks, turning the throttle (the gain) won't get you there. A compensator is a track-laying crew: it bends the line so it runs through your station.

**Where the analogy stops working.** Laying track somewhere never affects the rest of the railway. Adding a pole or zero reshapes *every* branch a little, so after designing you must check the other poles too.

## Terms used in compensator design
<!-- bite: 0abc0528-5ef1-46e7-b092-9a3b99ad38ad -->

1. **Compensator**: This is an extra transfer function $G_c(s)$ put in the loop whose own poles and zeros reshape the root locus.
2. **Desired pole**: This is the closed-loop pole the specification asks for, found from the overshoot and settling time (lesson 14). It is also called the design point.
3. **Angle deficiency**: This is how many degrees of extra angle a compensator must add at the desired pole so that the total reaches $180°$.
4. **Lead compensator**: This is a compensator whose zero is nearer the origin than its pole. It adds positive angle at the design point and pulls the locus left.
5. **Lag compensator**: This is a compensator whose pole and zero sit close together near the origin. It hardly moves the locus at the dominant poles but multiplies the low-frequency gain.
6. **Velocity error constant $K_v$**: This is the number that sets the steady error to a ramp input (lesson 18). A lag compensator raises it by its zero-to-pole ratio.

## What adding poles and zeros does
<!-- bite: 19810acd-8d95-49e8-ac6d-3439099917f1 -->

1. **Adding a pole** pulls the locus to the **right**: less stable, slower settling. The closer to the origin, the stronger the effect. An integrator (a pole at the origin) is the extreme: it raises the system type and kills steady-state error, at a cost in stability.
2. **Adding a zero** pulls the locus to the **left**: more stable, faster. A system that goes unstable at high gain can become stable for every gain once a zero is added. Physically, a zero is derivative action.

Remember this one: **a lead compensator uses its zero to pull the locus left; a lag compensator uses a pole-zero pair near the origin to raise the low-frequency gain while hardly moving the locus.**

## The lead compensator
<!-- bite: b4828af7-bf5a-4374-b352-c0bcd17a2479 -->

$$G_c(s) = K_c\frac{s + z_c}{s + p_c}, \qquad |z_c| < |p_c|$$

The zero is nearer the origin than the pole: the zero "leads". Its net angle at a point above the real axis is positive, which is what the design uses. Built with an op-amp and two RC pairs, $G_c = \dfrac{C_1}{C_2}\cdot\dfrac{s + 1/(R_1C_1)}{s + 1/(R_2C_2)}$ with $R_1C_1 > R_2C_2$.

**The procedure:**

1. From the specification, find the desired dominant pole $s_d$.
2. Compute the angle of the uncompensated $G$ at $s_d$. If it isn't $-180°$, the shortfall is the **angle deficiency** $\theta_c$ the compensator must add.
3. Choose the zero, and place the pole so that (zero's angle) $-$ (pole's angle) $= \theta_c$ at $s_d$.
4. Find the gain from the magnitude condition, and check the other closed-loop poles.

## Seeing why a lead leads
<!-- bite: 9b9751fa-e5a8-43b5-aafc-0519523b23a9 -->

![A lead compensator's zero at -3 and pole at -12. From the point -2 + 4j, the arrow from the zero is steep, 75.96 degrees, and the arrow from the pole is shallow, 21.80. Zero angles add and pole angles subtract, so the compensator adds 54.16 degrees there.](images/sweep-lead-angle.svg)

A lead with its zero at $-3$ and pole at $-12$, seen from a point above the axis. The zero is nearer, so its arrow is steep (75.96°); the pole is far, so its arrow is shallow (21.80°). Zero angles add and pole angles subtract, so the pair adds 54.16° at that point. That positive angle is what pulls the locus over to the left.

## Lead design worked: the setup
<!-- bite: 9d1d06cb-0d19-4f2d-bc63-7b3ddfb09c16 -->

First example: $G(s) = \dfrac{K}{s(s + 4)(s + 6)}$, unity feedback. Halve the settling time while keeping 30% overshoot.

1. 30% overshoot needs $\zeta = 0.358$. Along that line, the locus is crossed at $s = -1.006 + 2.627j$ ($\omega_n = 2.81$), with $K = 63.2$ (Root Locus 2). Settling time: $4/(0.358 \times 2.81) = 3.97$ s.
2. Halving it needs $\zeta\omega_n$ doubled at the same $\zeta$: $\omega_n = 5.63$, so the target is $s_d = -2.014 + 5.255j$.

Before reading on: is $s_d$ on the uncompensated locus?

## Lead design worked: the angles
<!-- bite: c961d31b-1d42-4122-8456-9713c94c0b15 -->

At $s_d$, the angles from the poles at $0$, $-4$ and $-6$ sum (with minus signs) to $-233.08°$. The locus needs $-180°$, so the compensator must add

$$\theta_c = -180° - (-233.08°) = 53.08°$$

No: $s_d$ isn't on the locus; a 53° lead is needed.

1. **Choose the zero** at $-5$. From $-5$ to $s_d$, the angle is 60.4°.
2. **Place the pole** so its angle is $60.4° - 53.08° = 7.3°$: the pole sits at $-42.97$.
3. **Gain**: the magnitude condition at $s_d$ gives $K = 1425$ for $\dfrac{K(s + 5)}{s(s + 4)(s + 6)(s + 42.97)}$.

Step 4's check matters here. The closed loop now has four poles: the designed pair at $-2.01 \pm 5.26j$, one at $-43.8$ (far to the left, so negligible), and one at $-5.13$, which sits almost on the compensator's zero at $-5$, so the two nearly cancel. The dominant pair stays in charge, and the settling time halves at about the same overshoot; a simulation confirms the small differences.

## Seeing the lead design
<!-- bite: 9f15a422-6b35-41fb-99e7-f3ff02e1d33e -->

![Left: the uncompensated locus, grey, crosses the zeta = 0.358 line at -1.006 + 2.627j; the target -2.014 + 5.255j is off it. With the lead (s + 5)/(s + 42.97) the new locus, blue, passes through the target. Right: step responses. Uncompensated, K = 63.2: 28 percent over, settled by 4.0 s. Compensated, K = 1425: 31 percent over, settled by 2.0 s.](images/sweep-lead-design.svg)

Left: both loci, computed. The grey one (no compensator) crosses the dashed $\zeta = 0.358$ line at "before", and never comes near the red target. Adding the zero at $-5$ and pole at $-42.97$ bends it into the blue one, which runs straight through the target.

Right: the check the last step asked for, as step responses. Before: 28% over, settled (within 2%) by 4.0 s. With the lead: 31% over, settled by 2.0 s. The settling time halved, and the overshoot stayed close to the 30% asked for.

## The bisector method
<!-- bite: f9133ede-4627-443b-b066-568dcafe17f5 -->

The zero at $-5$ above was a free choice, and any zero with a matching pole meets the angle condition. A second example uses the **bisector method** to choose: at the design point $P$, draw the line to the origin and the horizontal line through $P$; bisect the angle between them; then mark lines at $\pm\theta_c/2$ either side of the bisector. Where they hit the real axis are the zero and the pole. It gives the largest $z_c/p_c$ ratio (the gentlest compensator). In their example ($\zeta = 0.5$, $\omega_n = 3$), it put the zero at $-1.94$ and the pole at $-4.65$.

## The lag compensator
<!-- bite: 599b646c-effe-446c-ba77-e5e0619321d7 -->

$$G_c(s) = K_c\frac{s + 1/T}{s + 1/(\beta T)}, \qquad \beta > 1$$

Use it when the **transient is already fine but the steady-state error isn't**. Put the pole and zero close together and near the origin: their angle contribution at the dominant poles is tiny (aim for under about 5°), so the locus there barely moves, but at $s = 0$ the compensator multiplies the gain by $\beta$. So $K_v$ (or $K_p$) goes up by $\beta$.

## Seeing the lag pair
<!-- bite: 367eb497-dae3-4739-8c63-d668ecb0c038 -->

![The lag pair from the worked example below, zoomed to the origin: zero at -0.053, pole at -0.0056. From the dominant pole at -0.331 + 0.586j the two arrows are nearly parallel and add only -3.7 degrees, so the locus barely moves. At s = 0 the pair multiplies the gain by 0.053/0.0056 = 9.4.](images/sweep-lag-pair.svg)

This uses the numbers from the worked example below. The pair sits right next to the origin, the zero at $-0.053$ and the pole at $-0.0056$. Seen from the dominant pole, far away, the two arrows are almost parallel, so their angles nearly cancel: only $-3.7°$ is left, and the locus there hardly moves. But at $s = 0$ the compensator is $0.053/0.0056 = 9.4$: the low-frequency gain, and with it $K_v$, goes up more than ninefold.

## Lag design worked
<!-- bite: 66ae4d05-e8b5-412c-b668-e8967a0495b0 -->

A third example: $G(s) = \dfrac{K}{s(s + 1)(s + 2)}$. At $\zeta = 0.491$ the dominant poles sit at $-0.331 \pm 0.586j$, with $K = 1.06$, so $K_v = 1.06/2 = 0.53$. The specification wants $K_v = 5$.

1. **Ratio**: $\beta = 5/0.53 = 9.43$.
2. **Place the pair near the origin**: with $T = 18.9$, the zero is at $1/T = 0.053$ and the pole at $1/(\beta T) = 0.0056$.
3. **Check the angle**: at the dominant pole, the pair adds only $-3.7°$, so the locus hardly moves.
4. **Retune the gain**: at the same $\zeta$, the gain comes out $K_c \approx 0.97$ of the original.

The transient is almost unchanged, and the ramp error is nearly ten times smaller.

## Seeing the lag on a ramp
<!-- bite: ea524942-3f49-42a4-9514-ad472bfa90bb -->

![The ramp error without the lag, grey, settles at 1/0.53 = 1.89. With the lag, blue, K_v = 4.87 and the error ends at 0.21, about nine times smaller; the slow lag pole at -0.0056 makes the last part of the drop take a few hundred seconds.](images/sweep-lag-ramp.svg)

Both loops following a ramp, and the gap between ramp and output. Without the lag (grey) the gap settles at $1/K_v = 1.89$. With the lag (blue), $K_v = 4.87$ and the gap ends at 0.21, about nine times smaller. One honest cost shows: the lag's pole at $-0.0056$ is very slow, so the last part of the drop creeps in over a couple of hundred seconds.

## Worked example 1: a lead design from an angle deficiency
<!-- bite: 089387d0-538a-4b91-944d-55778e13be7d -->

**Formula.** Deficiency $\theta_c = \sum\angle(\text{from plant poles at } s_d) - 180°$; the compensator must then satisfy $\angle(\text{from its zero}) - \angle(\text{from its pole}) = \theta_c$ at $s_d$, and the gain follows from the magnitude condition over all poles and zeros.

**Knowns:** $G(s) = K/(s(s+2)(s+8))$, unity feedback. The specification wants a dominant pole at $s_d = -2 + 4j$ (about $21\%$ overshoot from $\zeta = 0.447$, settling near $2$ s).

**Want:** the deficiency, a zero and pole that supply it, the total gain, and the other closed-loop poles $= ?$

## Worked example 1 continued: a lead design from an angle deficiency
<!-- bite: f30024cf-4b44-4e82-9257-a79cddf522c1 -->

**Put in the values:** angles from the poles at $0$, $-2$ and $-8$ to $s_d$ are $116.57°$, $90.00°$ and $33.69°$, totalling $240.26°$, so $\theta_c = \mathbf{60.26°}$. Choose the zero at $-3$: its angle at $s_d$ is $75.96°$, so the pole's angle must be $75.96 - 60.26 = 15.71°$, which places the pole at $\mathbf{-16.22}$ (its distance along the real axis is $4/\tan 15.71° = 14.22$ from $-2$). The magnitude condition over the four poles and one zero gives $K = \mathbf{462}$. The compensated closed loop has the designed pair at $-2 \pm 4j$ plus poles at $-3.75$ and $-18.47$: both far left of the design point, so the dominant pair still rules the response, as the picture shows.

![Lead design for K over s(s+2)(s+8) with target -2+4j: the uncompensated locus in grey misses the target, the compensated locus in blue with zero at -3 and pole at -16.2 passes through it at total gain 462.](images/ct-w31-25-we1-lead.svg)

## Worked example 2: a lag design that leaves the transient alone
<!-- bite: b27cf8bb-951d-485e-9357-7e191254a56b -->

**Formula.** Ratio $\beta = K_v\text{(wanted)}/K_v\text{(present)}$; place the zero at $1/T$ and the pole at $1/(\beta T)$ near the origin; check that the pair's net angle at the dominant pole is only a few degrees.

**Knowns:** $G(s) = K/(s(s+1)(s+3))$. On the $\zeta = 0.5$ line the locus is crossed at $s_d = -0.375 + 0.650j$ ($\omega_n = 0.75$) with $K = 1.83$, so $K_v = K/3 = 0.609$. The specification wants $K_v = 3$ with the same transient.

**Want:** $\beta$, the lag pair, the angle it adds at $s_d$, and the new dominant poles $= ?$

## Worked example 2 continued: a lag design that leaves the transient alone
<!-- bite: 3c184a35-5aac-4127-8e71-cbbb52a1c858 -->

**Put in the values:** $\beta = 3/0.609 = \mathbf{4.92}$. Choose $T = 20$: zero at $1/T = \mathbf{0.05}$, pole at $1/(\beta T) = \mathbf{0.0102}$. At $s_d$ the zero's angle minus the pole's angle is only $\mathbf{-2.74°}$, well under the $5°$ rule of thumb, so the locus at the dominant poles barely moves. With the gain left at $K = 1.83$ the new dominant pair is $-0.355 \pm 0.632j$ ($\zeta = 0.49$, against $0.50$ before), and $K_v$ becomes $3.0$ at low frequency: the ramp error drops fivefold while the step response is nearly unchanged. The price, visible in the picture's slow tail, is the extra pole near $-0.054$.

![Lag design on K/(s(s+1)(s+3)): the lag zero at -0.05 and pole at -0.0102 sit at the origin, add only -2.7 degrees at the dominant pair -0.375+0.650j, and multiply the velocity error constant by 4.92.](images/ct-w31-25-we2-lag.svg)

## Worked example 3: what one added pole costs
<!-- bite: c6d969e3-bacc-46b3-8adb-33ca9af65c0f -->

**Formula.** Routh (lesson 16) on each characteristic equation; asymptotes from the centroid rule of lesson 23.

**Knowns:** a first-order loop $K/(s(s+2))$, which is stable for every $K > 0$ (its characteristic equation is $s^2 + 2s + K$). Now add one pole: $K/(s(s+2)(s+6))$, characteristic equation $s^3 + 8s^2 + 12s + K$.

**Want:** the new centroid and asymptotes, and the gain where stability is now lost $= ?$

## Worked example 3 continued: what one added pole costs
<!-- bite: 9589a21f-1244-406a-b380-0a317def521c -->

**Put in the values:** the centroid moves from $-1$ (two vertical asymptotes) to $(0 - 2 - 6)/3 = \mathbf{-2.67}$ with three asymptotes at $60°$, $180°$ and $300°$. Routh needs $8 \times 12 > K$, so the loop now goes unstable at $\mathbf{K = 96}$, crossing at $\omega = \sqrt{12} = \mathbf{3.464}$ rad/s. A loop that could not be made unstable by gain alone now can: that is the cost side of adding a pole, balanced against the steady-state benefit of an integrator in lesson 23's warning.

![Adding a pole at -6 to K/(s(s+2)): the two-pole locus in grey has vertical asymptotes, the three-pole locus in blue has asymptotes at 60, 180 and 300 degrees from -2.67 and crosses the imaginary axis at 3.464j when K is 96.](images/ct-w31-25-we3-pole.svg)

## Runnable check: deficiency and lag ratio
<!-- bite: a0d106c9-a4b7-4c7e-86b8-ed8b77fe2dfc -->

The first steps of worked examples 1 and 2 as a script. Save as `compensator_check.py` and run `python3 compensator_check.py` — only `cmath` and `math` again:

```python
import cmath, math
def ang(z):
    return math.degrees(cmath.phase(z))
sd = -2 + 4j
total = sum(ang(sd - p) for p in (0, -2, -8))
print(f"uncompensated angle at sd: {-total:.2f} deg, deficiency {total - 180:.2f} deg")
print(f"zero at -3 angle {ang(sd + 3):.2f} deg, so pole angle needed {ang(sd + 3) - (total - 180):.2f} deg")
beta = 3 / 0.609375
print(f"lag example: beta = {beta:.2f} for Kv 0.61 -> 3.0")
```

You should see:

```text
uncompensated angle at sd: -240.26 deg, deficiency 60.26 deg
zero at -3 angle 75.96 deg, so pole angle needed 15.71 deg
lag example: beta = 4.92 for Kv 0.61 -> 3.0
```

Move the chosen zero and the pole angle line moves with it: that one line, $\theta_p = \theta_z - \theta_c$, is the whole lead placement step.

## Common pitfalls
<!-- bite: e28c226a-83a5-4c57-9507-58a43f5831b8 -->

1. **Forgetting to check the third pole.** A compensator adds a closed-loop pole; make sure it doesn't dominate.
2. **Putting a lag pair far from the origin.** It then changes the transient too.
3. **Expecting a lead to fix steady-state error.** That's the lag's job.
4. **Choosing the lead's zero on top of a plant pole.** That's pole-zero cancellation; it's fine only for a well-known stable pole.
5. **Forgetting the lag pair's slow pole.** Worked example 2's extra pole at $-0.054$ leaves a long, small tail in the response even though the dominant pair hardly moved; check all four poles, not just the designed pair.
6. **Expecting an added pole to be free.** Worked example 3: one added pole turned an always-stable loop into one unstable past $K = 96$. Every pole you add must be paid for in angle.

## Limits: designs on a model
<!-- bite: 2d5aeb2a-f12a-4078-a999-09bda27d53c8 -->

- **The other poles are part of the design.** Both worked examples needed a check of the poles the compensator added; a far-away pole is harmless, a near one can take over the response.
- **Lead poles far away ask a lot of hardware.** Worked example 1's pole at $-16.22$ against a zero at $-3$ is a ratio of about $5$; much larger ratios amplify noise and are hard to build faithfully. The lesson's opening lead used a ratio near $8.6$ ($-5$ against $-42.97$), which is already aggressive.
- **Lag tails are slow by construction.** A pole at $-0.0102$ means a time constant near $100$ s; the steady-state benefit arrives gradually, as the ramp picture in this lesson shows.

## Check your understanding
<!-- bite: 2610c6ca-21f6-4bb0-99e5-82fa147ddad8 -->

Try each one before you open the answer.

1. <!-- q: exact id="4e0a9d53" answer="30" accept="30°" -->
   At a desired pole, the uncompensated $G$ has angle $-210°$. How many degrees of lead must a compensator add?

   <details><summary>Answer</summary>

   $\theta_c = -180 - (-210) = 30°$.

   </details>

2. <!-- q: exact id="b7f15c28" answer="10" -->
   A system's transient is fine but its $K_v = 2$; the specification needs $K_v = 20$. What ratio $\beta$ must a lag compensator give?

   <details><summary>Answer</summary>

   $\beta = 20/2 = 10$.

   </details>

3. <!-- q: mcq id="2c8e6f71" -->
   Which compensator is a lead compensator?

   - [x] $(s + 2)/(s + 10)$
   - [ ] $(s + 0.1)/(s + 0.01)$
   - [ ] $(s + 10)/(s + 2)$
   - [ ] $1/(s + 5)$

   <details><summary>Answer</summary>

   A lead has its zero nearer the origin than its pole: $(s + 2)/(s + 10)$. $(s + 0.1)/(s + 0.01)$ is a lag; $(s + 10)/(s + 2)$ has the pole nearer, so it's a lag too, but not placed near the origin.

   </details>

4. <!-- q: mcq id="9d4b0e36" -->
   Why are a lag compensator's pole and zero placed close together near the origin?

   - [x] So they add almost no angle at the dominant poles, but still multiply the low-frequency gain by $\beta$
   - [ ] So they cancel each other completely
   - [ ] So they speed up the transient
   - [ ] So they add a lot of phase lead

   <details><summary>Answer</summary>

   Close together, their angles nearly cancel at the dominant poles, so the transient barely changes; at $s = 0$ their ratio is still $\beta$, boosting $K_v$ or $K_p$.

   </details>

5. <!-- q: open id="51e7c0a9" -->
   A designer wants 20% overshoot and a settling time half the current one. Why can't a gain change alone achieve it on a typical plant?

   <details><summary>Answer</summary>

   The overshoot fixes $\zeta$, so the poles must lie on one line through the origin; the gain only moves them along the root locus, which crosses that line at one point with one settling time. A faster settling time at the same $\zeta$ needs a point further out on the line, which isn't on the locus, so the locus itself must be reshaped with a compensator.

   </details>

## Check your understanding: worked problems
<!-- bite: 680dffb4-3a44-4f0e-aeeb-e87cf8904547 -->

Work each one on paper first, then check.

1. <!-- q: exact id="38967649-935f-4e0e-a69c-dd68d3eea076" answer="45" accept="45°" -->
   At a desired pole the uncompensated loop angle is $-225°$. How many degrees of lead must a compensator add?

   <details><summary>Answer</summary>

   $\theta_c = -180 - (-225) = \mathbf{45°}$.

   </details>

2. <!-- q: exact id="e22fbee1-4442-483f-8a4c-e083252630c6" answer="5" -->
   A loop's velocity error constant is $K_v = 0.8$ and the specification needs $K_v = 4$. What lag ratio $\beta$ is required?

   <details><summary>Answer</summary>

   $\beta = 4/0.8 = \mathbf{5}$ — the lag pair multiplies the low-frequency gain by $5$.

   </details>

3. <!-- q: exact id="88fa5ae7-6d72-4e94-86d5-f98fbf69eab5" answer="62.6" sigfigs="3" -->
   A lead compensator has its zero at $-2$ and its pole at $-20$. At the point $s_d = -1 + 3j$ the zero's angle is $71.57°$ and the pole's angle is $8.97°$. How many degrees of lead does the pair add there?

   <details><summary>Answer</summary>

   $71.57 - 8.97 = \mathbf{62.6°}$ of lead at that point, which is why the locus there is pulled left.

   </details>

4. <!-- q: mcq id="832d67ab-ffb9-4305-8ee5-9653e9fdf468" -->
   A type-1 loop is stable for every gain. A designer adds a pole at $-6$ with no zero. What happens?

   - [ ] Nothing: added poles never affect stability
   - [x] The loop can now go unstable at a finite gain, as in worked example 3
   - [ ] The steady-state error to a ramp becomes zero
   - [ ] The loop becomes type 0

   <details><summary>Answer</summary>

   The extra pole adds phase lag and a third asymptote: $K/(s(s+2)(s+6))$ goes unstable at $K = 96$, where the two-pole loop never did.

   </details>

## Before moving on
<!-- bite: 976c1bd0-3cad-4b9e-9dc6-ce8e591d59b7 -->

You can design lead and lag compensators on the root locus. **Next:** [[control-theory/26-frequency-response-1|26 — Frequency Response 1: Bode Plots]], a second way of looking at the same loops.

**Optional detour:** [[control-theory/25a-robust-design-with-the-root-locus|25a — Optional: Robust Design with the Root Locus]] checks that a design still works when the plant drifts.

## Related
<!-- bite: 29a038c4-11ce-47a5-9a82-eb63b9db6eb1 -->

- Previous: [[control-theory/24-root-locus-2|24 — Root Locus 2: Test Points, Departure Angles and Positive Feedback]] — the angle tests this design procedure uses at every step.
- [[control-theory/21-pid-control-1|21 — PID Control 1: The Three Terms]]: lead as filtered PD, lag as approximate PI.
- [[control-theory/04-modelling-2|04 — Modelling 2: Transfer Functions of Electrical Circuits]]: op-amp compensators.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: 3c449967-316b-41ee-8b37-b3e2de547627 -->

**Level:** Intermediate. **Covers:** the effects of added poles and zeros, lead and lag compensators, the angle-deficiency design procedure, a full lead design, the bisector method, and a full lag design.

**Where it sits:** lesson 25 of 66, the design lesson after the two root locus lessons.

**Source:** the author's course notes, A. M. Hussein, *Control Engineering*, Benha University, chapter 11 (sections 1 to 4, examples 1 and 2), with the lead example after N. S. Nise and the lag example after K. Ogata. Every angle, pole and gain is checked in `scripts/diagrams/control_theory.py`.
