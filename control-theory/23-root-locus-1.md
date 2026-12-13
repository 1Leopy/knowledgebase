---
id: 44592aa0-6c0a-47ed-9aec-525107421eb4
---

# Root Locus 1: Sketching the Locus

Lesson 22 showed that raising the gain eventually makes a loop oscillate. Before you raise it, can you see where every closed-loop pole will travel — and which gain sends it over the edge?

## Before you start
<!-- bite: cfb43218-2a85-4691-9de8-37e7b996acba -->

You should have read [[control-theory/16-stability-1|16 — Stability 1: What Stability Means and Routh–Hurwitz]], and be able to read speed and damping off a pole's position ([[control-theory/14-time-response-1|14 — Time Response 1: First- and Second-Order Systems]]).

After this lesson you will be able to:

1. state the angle and magnitude conditions, and say which one draws the locus;
2. sketch a root locus by hand with six rules;
3. read from a locus how the response changes as the gain rises;
4. explain why cancelling an unstable pole with a controller zero is dangerous.

## What the root locus is
<!-- bite: 1237faa4-0817-426d-a97e-654ac98ed29b -->

Lesson 16 found that the loop $L(s) = K/(s(s+1)(s+2))$ is stable for $0 < K < 6$. But it said nothing about *how* the response changes on the way: is $K = 1$ sluggish? Is $K = 4$ wobbly? The root locus answers that with one picture: the path of every closed-loop pole as $K$ goes from 0 to infinity.

The closed-loop poles are the roots of $1 + KG(s)H(s) = 0$, which is the same as $KG(s)H(s) = -1$. A complex number equals $-1$ when its size is 1 and its angle is 180°, so that one equation splits in two:

$$\text{Magnitude: } |KGH| = 1 \qquad\qquad \text{Angle: } \angle GH = 180° \pm 360°k$$

The angle condition alone decides the *shape* of the locus, because it doesn't involve $K$. The magnitude condition then says which gain puts a pole at a given point on it. That split is what makes drawing it by hand possible.

## Seeing the two conditions
<!-- bite: f30a7e0c-86c2-44dc-8744-34f5a04efbcf -->

![For L = K/(s(s + 1)(s + 2)) at the point s = j1.414: arrows from the poles at 0, -1 and -2 have angles 90, 54.7 and 35.3 degrees, adding to 180, so the point is on the locus; their lengths 1.414, 1.732 and 2.449 multiply to 6, so K = 6 puts a pole there.](images/sweep-rl-conditions.svg)

Both conditions checked at one point, $s = j1.414$, where lesson 16 said the loop starts to oscillate. Each factor $s - p$ is an arrow from a pole to the point. The angle condition: the three angles add to exactly 180°, so the point is on the locus. The magnitude condition: the three lengths multiply to 6, so $K = 6$ puts a closed-loop pole there. That's the ultimate gain $K_u = 6$ from Routh, found a second way.

## Think of it like this
<!-- bite: 3e85af48-495f-4220-b912-96b960a2a759 -->

Imagine three toy cars parked on a map, each one a pole. Turning up the gain is like slowly pressing a single pedal that drives all three at once along set roads. Some roads run off to safety on the left; some bend towards the cliff edge on the right. The root locus is the road map, and the gain tells you how far along each road the cars are.

**Where the analogy stops working.** Real roads don't care about the pedal. Here the roads themselves come from the plant, and adding a controller with its own poles and zeros redraws the roads, which is exactly how compensators are designed.

## Terms used in root locus sketching
<!-- bite: ad96e384-db67-4745-8451-c3debc2c7c8b -->

1. **Root locus**: This is the set of paths that the closed-loop poles follow, one path per pole, as the gain $K$ increases from 0 to infinity.
2. **Branch**: This is one pole's path. It starts at an open-loop pole and ends at an open-loop zero, or runs off to infinity when there are more poles than zeros.
3. **Centroid**: This is the point on the real axis where all the asymptotes cross. It is the sum of the poles minus the sum of the zeros, divided by the numbers of poles minus zeros.
4. **Asymptote**: This is the straight line a branch follows far from the origin. The angles come from counting how many branches go to infinity.
5. **Breakaway point**: This is the point where two branches meet on the real axis and leave it together, turning from two real poles into a complex pair (or the reverse).
6. **Ultimate gain**: This is the gain $K_u$ at which the locus crosses the imaginary axis and the loop starts to oscillate on its own.

## The six rules: where branches go
<!-- bite: 17f39113-318c-4432-962d-35aafe7eb3d6 -->

Enough to sketch a locus by hand, which is still the fastest way to understand a design. Here $n$ is the number of open-loop poles and $m$ the number of zeros.

1. **Start and end.** Branches start at the open-loop **poles** (at $K = 0$) and end at the open-loop **zeros** (as $K \to \infty$). There are $n$ branches, and $n - m$ of them go off to infinity.
2. **The real axis.** A point on the real axis is on the locus if the number of real poles and zeros **to its right** is odd.
3. **Asymptotes.** The $n - m$ branches going to infinity follow straight lines at angles $180°(2k+1)/(n-m)$, all starting from the **centroid** on the real axis:

$$\sigma_a = \frac{\sum \text{poles} - \sum \text{zeros}}{n - m}$$

## Seeing the first rules
<!-- bite: f3438a2d-88e4-4c10-871f-6c0485044b16 -->

![The first rules on K/(s(s + 1)(s + 2)): three poles, no zeros, three branches to infinity. The real axis is on the locus where an odd number of poles lie to the right: between 0 and -1, and left of -2, drawn thick. Asymptotes at 60, 180 and 300 degrees leave from the centroid at -1. Grey dots are the true locus.](images/sweep-rl-rules.svg)

Rules 1 to 3 on our loop. Three poles and no zeros, so three branches, all going to infinity. Rule 2 marks the real axis: count the poles to the right of a point; odd means on the locus (thick red), even means off. Rule 3 gives the dashed asymptotes from the centroid $(0 - 1 - 2)/3 = -1$, at 60°, 180° and 300°. The grey dots are the real locus, computed: the two upper and lower branches lean onto the asymptotes, just as the rules say.

## The six rules: special points
<!-- bite: 6707d4f3-1f20-422e-b761-52f63dd21612 -->

4. **Breakaway points.** Where branches leave the real axis. Write $K$ in terms of $s$ from the characteristic equation and solve $dK/ds = 0$.
5. **Imaginary-axis crossings.** Where the loop goes unstable. Find them with Routh: this gives $K_u$ and the crossing frequency.
6. **Symmetry.** The locus is a mirror image about the real axis, because complex poles come in conjugate pairs.

## Drawing our loop's locus
<!-- bite: 6fdb3d4b-d916-41e4-8aed-78b280b2b8be -->

Apply the rules to $L = K/(s(s+1)(s+2))$, one at a time, and watch the picture build up. In each picture the new piece is orange.

**Step 1: poles and zeros.** Three poles, at $0$, $-1$ and $-2$, and no zeros. So there are three branches, and since there are no zeros to end at, all three go off to infinity.

![Step 1 of the root locus of K over s(s+1)(s+2): the three poles at 0, minus 1 and minus 2 marked as crosses on the real axis.](images/ct-rl-step-1.svg)

## Drawing the locus: real-axis segments
<!-- bite: 0fef1b96-152b-4def-b555-779a2ca6f657 -->

**Step 2.** A point on the real axis is on the locus when an odd number of poles and zeros lie to its right. Before reading on, predict which stretches qualify.

Between 0 and $-1$ there is one pole to the right: on the locus. Between $-1$ and $-2$ there are two: off. Left of $-2$ there are three: on, all the way to $-\infty$.

![Step 2: the real-axis segments of the locus, from 0 to minus 1 and from minus 2 leftwards, drawn thick in orange; the stretch between minus 1 and minus 2 is not on the locus.](images/ct-rl-step-2.svg)

## Drawing the locus: asymptotes
<!-- bite: 5759e0ac-79e1-47eb-90ba-747d54433952 -->

**Step 3.** Three branches go to infinity, so there are three asymptotes, at $180°(2k+1)/3$: $60°$, $180°$ and $-60°$. They all start from the centroid, $(0 - 1 - 2)/3 = -1$.

The $180°$ asymptote lies along the negative real axis, which is the segment from $-2$ leftwards we already have. The other two are new.

![Step 3: the two asymptotes at plus and minus 60 degrees from the centroid at minus 1, drawn as dashed orange lines.](images/ct-rl-step-3.svg)

## Drawing the locus: the breakaway point
<!-- bite: 6f7354aa-eb5b-4f7c-8e8a-0097d700753f -->

**Step 4.** The segment between 0 and $-1$ has a branch coming from each end, so they must meet and leave the axis somewhere between. Write $K$ from the characteristic equation, $K = -(s^3 + 3s^2 + 2s)$, and set $dK/ds = -(3s^2 + 6s + 2) = 0$.

That gives $s = -0.423$ and $s = -1.577$. Only $-0.423$ is on a locus segment, so that's the **breakaway point**, at $K = 0.385$. There the two branches turn and leave, one upwards and one downwards.

![Step 4: the breakaway point at minus 0.423, with arrows showing the two branches leaving the real axis upwards and downwards.](images/ct-rl-step-4.svg)

## Drawing the locus: crossing the imaginary axis
<!-- bite: 977a8852-4331-449b-ae69-835aee5270e8 -->

**Step 5.** Where do the branches cross into the right half plane? Lesson 16's Routh test found it: at $K = 6$, at $s = \pm j1.414$. Those two points pin down where the loop goes unstable.

![Step 5: the imaginary-axis crossings at plus and minus 1.414j, marked as orange dots, which the branches reach at K = 6.](images/ct-rl-step-5.svg)

## Drawing the locus: joining it up
<!-- bite: 0bd50120-a940-435d-940e-3963622af391 -->

**Step 6.** Now join the pieces. From the breakaway point, the two branches curve away from the axis, pass through $\pm j1.414$, and bend towards the $\pm60°$ asymptotes. The third branch runs left from $-2$ along the real axis. The locus is symmetric about the real axis, as every locus is.

![Step 6: the finished root locus of K over s(s+1)(s+2): one branch runs left from minus 2; two branches leave the real axis at minus 0.423, cross the imaginary axis at plus and minus 1.414j when K is 6, and follow the 60 degree asymptotes from minus 1.](images/ct-rl-step-6.svg)

## Reading a locus
<!-- bite: 7d976e14-7ab6-4207-a225-71ea8bad4b68 -->

Follow the two branches that start at 0 and $-1$, and you have the typical story:

1. **Low gain:** the poles are real and one is near the axis, so the response is sluggish with no overshoot.
2. **At the breakaway** ($K = 0.385$), they meet and become a complex pair: faster, starting to overshoot.
3. **Higher gain:** they curve towards the imaginary axis, so $\zeta$ falls: more overshoot, less damping.
4. **At $K = 6$** they cross, and the loop oscillates; beyond it, it diverges.

That one picture explains the whole $K_p$ row of the PID tuning table: higher gain is faster, overshoots more, and is less stable. The locus is *why*.

Compare our car from lesson 09. It has one pole, so its locus is a single branch running left from $-0.05$ forever: a first-order loop can't go unstable from gain alone. Real cars can, because of delay, which lesson 27 handles.

## Pole–zero cancellation: a warning
<!-- bite: bb070c77-a36e-43ac-a6e4-05f0ce9910e2 -->

The locus offers a tempting move: put a controller zero exactly on a bad plant pole to cancel it. Don't rely on it.

1. **It never cancels exactly.** Your model of the pole is approximate, so a tiny pole–zero pair survives where the real pole is.
2. **If the cancelled pole is unstable, the system is still unstable.** The pole is still there; you've only hidden it from the output. Inside, a state grows without limit while the output looks perfect, until something saturates or breaks. This is the most dangerous mistake in classical design, and lesson 38 gives it a name: the mode has become unobservable.
3. **Cancelling a stable, well-damped, well-known pole is fine.** Lag design does it on purpose. Cancelling anything near the imaginary axis or in the right half plane is not.

## Worked example 1: sketching a fresh locus by the six rules
<!-- bite: a2aa574d-5660-4ac7-9922-18f66e10548d -->

**Formula.** Centroid $\sigma_a = (\sum\text{poles} - \sum\text{zeros})/(n-m)$; asymptote angles $180°(2k+1)/(n-m)$; breakaway from $dK/ds = 0$ with $K$ written from the characteristic equation; crossing from Routh (lesson 16).

**Knowns:** $G(s) = K/(s(s+2)(s+5))$, unity feedback, so poles at $0, -2, -5$ and no zeros ($n = 3$, $m = 0$).

**Want:** the centroid, the asymptote angles, the real-axis segments, the breakaway point and the crossing $= ?$

## Worked example 1 continued: sketching a fresh locus by the six rules
<!-- bite: c28de687-12b3-4d0f-8fa7-a20cbfc90952 -->

**Put in the values:** centroid $= (0 - 2 - 5)/3 = \mathbf{-2.33}$, and three asymptotes at $60°$, $180°$ and $300°$ ($-60°$). The real axis is on the locus between $0$ and $-2$ (one pole to the right) and left of $-5$ (three to the right). For the breakaway, $K = -(s^3 + 7s^2 + 10s)$, so $dK/ds = -(3s^2 + 14s + 10) = 0$ gives $s = -0.880$ and $s = -3.786$. Only $-0.880$ sits on a locus segment, at $K = \mathbf{4.06}$; the other root gives a negative gain, so it is rejected. Routh on $s^3 + 7s^2 + 10s + K$ gives the crossing at $K_u = \mathbf{70}$, at $s = \pm j\sqrt{10} = \pm j3.162$. The picture shows the computed locus through all of it.

![Root locus of K over s(s+2)(s+5): branches from 0 and -2 meet at the breakaway -0.880, cross the imaginary axis at plus and minus 3.162j when K is 70, and bend onto 60 degree asymptotes from the centroid -2.33.](images/ct-w31-23-we1-sketch.svg)

## Worked example 2: the two conditions at one point
<!-- bite: 4067216f-60fc-4906-a500-6e4faf7d8be8 -->

**Formula.** Angle condition: zero angles minus pole angles $= \pm 180°$; magnitude condition: $K = (\text{product of distances to the poles})/(\text{product of distances to the zeros})$.

**Knowns:** $G(s) = K/(s(s+2)(s+7))$, no zeros. Test point $s = j3.742$ (that is, $j\sqrt{14}$).

**Want:** is the point on the locus, and if so, at what gain $= ?$

## Worked example 2 continued: the two conditions at one point
<!-- bite: 639716d7-d6d4-48ad-b327-a7e1d89a25cd -->

**Put in the values:** the arrows from the poles at $0$, $-2$ and $-7$ to $j3.742$ make angles $90°$, $61.87°$ and $28.13°$, totalling exactly $180°$, so the point **is** on the locus. Their lengths are $3.742$, $4.243$ and $7.937$, and $3.742 \times 4.243 \times 7.937 = \mathbf{126}$, so $K = 126$ puts a closed-loop pole there. Routh agrees that $K_u = 126$ here, at $\omega = \sqrt{14}$: the angle test found the crossing without any algebra.

![The angle and magnitude conditions at the point 3.742j on K over s(s+2)(s+7): arrows from the poles at 0, -2 and -7 have angles 90, 61.9 and 28.1 degrees summing to 180, and lengths 3.742, 4.243 and 7.937 multiplying to K = 126.](images/ct-w31-23-we2-conditions.svg)

## Worked example 3: adding a zero pulls the locus left
<!-- bite: c9cd5638-e56c-4977-9403-4718d5449e86 -->

**Formula.** Adding a zero changes $n - m$, so it moves the centroid and the asymptote angles; a branch now ends at the zero. Stability for all gains can be checked with Routh (lesson 16).

**Knowns:** our loop $K/(s(s+1)(s+2))$, now with a compensator zero added: $K(s+3)/(s(s+1)(s+2))$. Poles at $0, -1, -2$, one zero at $-3$, so $n - m = 2$.

**Want:** the new centroid and asymptotes, the breakaway, and whether any gain destabilises it $= ?$

## Worked example 3 continued: adding a zero pulls the locus left
<!-- bite: 9baa096c-3d8c-492d-8976-71eba7cf58b6 -->

**Put in the values:** centroid $= ((0 - 1 - 2) - (-3))/2 = \mathbf{0}$, and two asymptotes at $\pm 90°$, the vertical line through the origin. One branch runs from $-2$ to the zero at $-3$ and stops; the other two leave the real axis at the breakaway $s = \mathbf{-0.468}$ (at $K = 0.151$). The characteristic equation is $s^3 + 3s^2 + (2 + K)s + 3K$, and Routh needs $3(2 + K) > 3K$, which is true for every $K > 0$: **stable for all gains**, where the original loop went unstable at $K = 6$. One added zero has bent the whole locus back to safety.

![The root locus of K/(s(s+1)(s+2)) in grey and with a zero at -3 in blue: the blue locus has vertical asymptotes from the centroid 0, a breakaway at -0.468, and a branch ending at the zero -3.](images/ct-w31-23-we3-zero.svg)

## Worked example 4: adding a pole bends every branch
<!-- bite: d22ff4d9-0188-4e2d-ba59-ebd391016ab8 -->

**Formula.** Same six rules with $n = 4$, $m = 0$: centroid $= (\sum\text{poles})/4$, four asymptotes, and the crossing found by substituting $s = j\omega$ into the characteristic equation and setting both parts to zero.

**Knowns:** our loop with one extra pole: $K/(s(s+1)(s+2)(s+4))$. Characteristic equation $s^4 + 7s^3 + 14s^2 + 8s + K = 0$.

**Want:** the centroid, the asymptote angles, and the crossing gain and frequency $= ?$

## Worked example 4 continued: adding a pole bends every branch
<!-- bite: 07431296-5c0d-4469-8ef8-fa34b9852402 -->

**Put in the values:** centroid $= (0 - 1 - 2 - 4)/4 = \mathbf{-1.75}$, asymptotes at $45°$, $135°$, $225°$ and $315°$. On the imaginary axis the characteristic equation splits into a real part $\omega^4 - 14\omega^2 + K = 0$ and an imaginary part $-7\omega^3 + 8\omega = 0$, which gives $\omega^2 = 8/7$, so $\omega = \mathbf{1.069}$ rad/s and then $K = 14\omega^2 - \omega^4 = \mathbf{14.7}$. The original loop crossed at $K = 6$ and $1.414$ rad/s; the extra pole has moved both numbers and added a fourth branch that starts at $-4$.

![The root locus of K/(s(s+1)(s+2)) in grey and with an added pole at -4 in blue: four branches, asymptotes at 45, 135, 225 and 315 degrees from -1.75, crossing the imaginary axis at 1.069j when K is 14.7.](images/ct-w31-23-we4-pole.svg)

## Runnable check: breakaway and angles in numbers
<!-- bite: 91a956ba-283b-4c42-b77b-b725498a1e7b -->

The breakaway calculation of worked example 1, and the angle sum of worked example 2, as a short script. Save as `locus_check.py` and run `python3 locus_check.py` from the folder containing it — only the standard `math` import is used:

```python
import math
# breakaway for K/(s(s+2)(s+5)): K = -(s^3+7s^2+10s), dK/ds = -(3s^2+14s+10)
disc = math.sqrt(14 * 14 - 4 * 3 * 10)
for s in [(-14 + disc) / 6, (-14 - disc) / 6]:
    print(f"s = {s:.3f}  K = {-(s**3 + 7*s**2 + 10*s):.2f}")
print("on the locus segment (0 to -2): only s = -0.880, K = 4.06")
w = math.sqrt(14)
angs = [math.degrees(math.atan2(w, 0 - p)) if p == 0 else math.degrees(math.atan2(w, -p)) for p in (0, -2, -7)]
print("angles at j3.742:", [round(a, 1) for a in angs], "sum", round(sum(angs), 1))
```

You should see:

```text
s = -0.880  K = 4.06
s = -3.786  K = -8.21
on the locus segment (0 to -2): only s = -0.880, K = 4.06
angles at j3.742: [90.0, 61.9, 28.1] sum 180.0
```

The second root, $s = -3.786$ at $K = -8.21$, is the slip case in numbers: the derivative found it, but a negative gain and a point off every locus segment mean it is not a breakaway point.

## Common pitfalls
<!-- bite: 5e3829cb-064e-4045-9796-ba7201078c32 -->

1. **Counting poles and zeros to the left on the real axis.** The rule counts those to the *right*.
2. **Putting the centroid at the average of the poles only.** Subtract the zeros, and divide by $n - m$.
3. **Accepting every root of $dK/ds = 0$.** Only roots on the locus are breakaway points.
4. **Cancelling a right-half-plane pole.** It hides the instability; it doesn't remove it.
5. **Accepting a breakaway root with a negative gain.** Worked example 1's second root, $s = -3.786$, gives $K = -8.21$. Only roots on a locus segment at a positive gain count.
6. **Adding the zeros in the centroid.** The formula subtracts them: in worked example 3, $((0 - 1 - 2) - (-3))/2 = 0$, not $-3$. A sign slip here moves every asymptote the wrong way.

## Limits: what a hand sketch can and cannot promise
<!-- bite: 23157438-8c6a-41ac-906e-f61a323f0bb5 -->

- **The sketch is exact at its marked points, approximate between them.** The centroid, asymptotes, breakaway and crossings are computed exactly; the curve joining them is drawn smoothly and can be a little off in between. Compute a locus with a script, as the pictures here do, when the in-between shape matters.
- **The rules assume a rational loop.** A pure delay has no poles and zeros to count, so its locus cannot be sketched this way; lesson 27 handles delay in the frequency domain instead.
- **Positive feedback flips the rules.** Everything here is for the usual negative feedback; the complementary locus of lesson 24 uses an even count and different asymptote angles.

## Check your understanding
<!-- bite: 99c5e44f-d241-4bf4-890c-51135f60a842 -->

Try each one before you open the answer.

1. <!-- q: mcq id="4c7e1a95" -->
   An open-loop transfer function has poles at $0, -2, -5$ and no zeros. Which real-axis stretches are on the root locus?

   - [x] Between 0 and $-2$, and left of $-5$
   - [ ] Between $-2$ and $-5$ only
   - [ ] Right of 0, and between $-2$ and $-5$
   - [ ] The whole negative real axis

   <details><summary>Answer</summary>

   A point is on the locus when an odd number of poles and zeros lie to its right: one between 0 and $-2$, three left of $-5$. Between $-2$ and $-5$ there are two, which is even.

   </details>

2. <!-- q: exact id="9d1f6b28" answer="-2.333" accept="−2.333|-7/3|−7/3" sigfigs="3" -->
   Same loop: poles at $0, -2, -5$, no zeros. Where is the centroid of the asymptotes?

   <details><summary>Answer</summary>

   $(0 - 2 - 5)/3 = -7/3 = -2.33$.

   </details>

3. <!-- q: gap id="e8a20c57" answers="60;180" -->
   A loop with three poles and no zeros has asymptotes at $\pm$ ___° and at ___°.

   <details><summary>Answer</summary>

   $180°(2k+1)/3$ gives $60°$, $180°$ and $300° = -60°$.

   </details>

4. <!-- q: mcq id="3b5d8e60" -->
   A designer adds a compensator zero at $s = -1.5$ to a loop. What happens to the root locus?

   - [x] It is pulled to the left, making the loop more stable
   - [ ] It is pushed to the right, making the loop less stable
   - [ ] Nothing changes; zeros don't affect the locus
   - [ ] It becomes symmetric about the imaginary axis

   <details><summary>Answer</summary>

   Adding a zero pulls the locus left. This is what a lead compensator uses.

   </details>

5. <!-- q: open id="70c4e9a2" -->
   A plant has a pole at $s = +1$. A controller with a zero at exactly $s = +1$ makes the closed-loop output look perfectly stable in simulation. Why is this design unsafe?

   <details><summary>Answer</summary>

   The unstable pole is only hidden from the output, not removed, and the real pole is never exactly at $+1$. An internal state still grows like $e^{t}$, so it eventually saturates an actuator or breaks something, even though the output looked fine.

   </details>

## Check your understanding: worked problems
<!-- bite: 902bd924-14f0-4605-ac85-a9e153513103 -->

Work each one out on paper first, then check.

1. <!-- q: exact id="7d4b8e30-ad51-4ece-a08f-520ab5280220" answer="-4" -->
   A loop has poles at $0, -1, -4, -9$ and one zero at $-2$. Where is the centroid of its asymptotes?

   <details><summary>Answer</summary>

   $\sigma_a = ((0 - 1 - 4 - 9) - (-2))/(4 - 1) = -12/3 = \mathbf{-4}$.

   </details>

2. <!-- q: exact id="da99ef3b-a826-4218-bac3-b3de9df3eac9" answer="-0.451" sigfigs="3" -->
   For $K/(s(s+1)(s+3))$, $K$ written from the characteristic equation is $-(s^3 + 4s^2 + 3s)$. Find the breakaway point on the segment between $0$ and $-1$.

   <details><summary>Answer</summary>

   $dK/ds = -(3s^2 + 8s + 3) = 0$ gives $s = -0.451$ and $s = -2.215$. Only $\mathbf{-0.451}$ is on that segment (at $K = 0.631$); the other root lies between $-1$ and $-3$, where the locus is not.

   </details>

3. <!-- q: exact id="5692d377-576b-4422-9a03-e9059d71cf8e" answer="-90" accept="-90|-90°" -->
   A loop has a zero at $-2$ and poles at $0$ and $-4$. At the point $s = -2 + 3j$, the zero angle is $90°$ and the pole angles are $123.69°$ and $56.31°$. What is the total in the angle condition, and is the point on the locus?

   <details><summary>Answer</summary>

   $90 - 123.69 - 56.31 = \mathbf{-90°}$, not $\pm 180°$, so the point is **not** on the locus and no gain puts a pole there.

   </details>

4. <!-- q: sketch id="9a750116-bd43-4fc4-8f2b-1084fae3e2c5" -->
   Sketch the root locus of $K(s+6)/(s(s+2)(s+4))$. Mark the poles, the zero, the centroid and the asymptotes, and say which branch ends at the zero.

   <details><summary>Answer</summary>

   ![Answer root locus with poles at 0, -2 and -4, a zero at -6, centroid at 0 and vertical asymptotes: one branch runs from -2 to the zero, the other two leave near the origin along the vertical asymptotes.](images/ct-w31-23-quiz-sketch.svg)

   What to check:
   - Centroid $((0 - 2 - 4) - (-6))/(3 - 1) = 0$, with $n - m = 2$ branches to infinity at $\pm 90°$.
   - Real-axis segments: between $0$ and $-2$ (one pole and zero-count to the right is odd) and between $-4$ and $-6$ (three to the right).
   - The branch starting at $-2$ runs left along the real axis and ends at the zero $-6$; the branches from $0$ and $-4$ meet near $-0.7$ and leave vertically.

   </details>

## Before moving on
<!-- bite: 198961f9-6b1a-4c52-8ac5-f54b23afbf55 -->

You can sketch a locus and read the response off it. **Next:** [[control-theory/24-root-locus-2|24 — Root Locus 2: Test Points, Departure Angles and Positive Feedback]], which adds the remaining sketching steps.

## Related
<!-- bite: 1861934f-657c-4c2b-82b5-9e40b04038d4 -->

- Previous: [[control-theory/22-pid-control-2|22 — PID Control 2: Tuning in Practice]] — this lesson draws the pole movement that hand tuning only feels.
- [[control-theory/39-pole-placement|39 — Pole Placement]]: putting every pole exactly where you want with state feedback.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: 95ccff5b-551d-4d9f-a647-c14634e9ef1a -->

**Level:** Intermediate. **Covers:** the angle and magnitude conditions, the six sketching rules, reading a locus, and the danger of pole–zero cancellation.

**Where it sits:** lesson 23 of 66, part 1 of 2 on the root locus.

**Source:** `[reference]`, assembled from standard control texts. The locus is computed and drawn by `scripts/diagrams/control_theory.py`, which also checks the breakaway and crossing points.
