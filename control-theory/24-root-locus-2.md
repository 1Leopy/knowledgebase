---
id: 008ab218-7fbf-4ba3-9194-d4a3acc41add
---

# Root Locus 2: Test Points, Departure Angles and Positive Feedback

Lesson 23 sketched a locus from its marked points. Can you test any point you like, read off the gain that puts a pole there, and say which way a branch leaves a complex pole?

## Before you start
<!-- bite: 6de525a1-a43f-4a81-bb36-7095452eb142 -->

You should have read [[control-theory/23-root-locus-1|23 — Root Locus 1: Sketching the Locus]], and be able to sketch a locus with the basic rules.

After this lesson you will be able to:

1. test whether a point is on the root locus with the angle condition, measuring each vector's angle;
2. find the gain that puts a closed-loop pole at a given point;
3. compute the angle of departure from a complex pole, or arrival at a complex zero;
4. sketch the complementary root locus of a positive-feedback system.

## What testing points and departure angles are
<!-- bite: e630b634-7776-409d-87f7-76fabf38fd86 -->

The root locus lesson gave six rules. The course notes use nine steps; the extra ones are below: testing points by measuring vectors, the angle at which a branch leaves a complex pole, and finding the gain at a chosen point. Then a twist: the locus for positive feedback.

The nine steps, for reference: (1) poles, (2) zeros, (3) number of asymptotes $|n - m|$, (4) their angles, (5) their centroid, (6) real-axis segments, (7) departure and arrival angles, (8) breakaway and break-in points, (9) imaginary-axis crossings.

## Think of it like this
<!-- bite: 710f39e4-a517-47d4-9848-6f3d156b8aee -->

Imagine standing at a spot in a field with several flagpoles (poles) and markers (zeros). Point your arm at each one and note its compass direction. The spot is "on the locus" only if the directions to the markers minus the directions to the flagpoles add up to exactly 180°. And how far you are from each one says how much gain it takes to put a pole on that spot.

**Where the analogy stops working.** You measure directions *from* the flagpoles *to* you, not from you to them, which is easy to get backwards.

## Terms used in testing points
<!-- bite: 1be0ae49-1166-45c5-a504-695f09d6aea4 -->

1. **Test point**: This is any point in the $s$ plane that you check with the angle condition. If the angles from the poles and zeros to the point sum to $\pm 180°$, the point is on the locus.
2. **Angle of departure**: This is the direction a branch takes as it leaves a complex pole. It comes from the angle condition with that pole's own contribution left out, because that contribution is the unknown.
3. **Angle of arrival**: This is the direction from a complex zero to the locus point just before the branch arrives there. The branch travels into the zero heading the opposite way.
4. **Complementary locus**: This is the root locus of a positive-feedback loop, drawn with a $0°$ angle condition instead of $180°$. Its branches start at the poles just the same.

## Testing a point
<!-- bite: dc84dfe0-779e-4f5a-8d26-6fe955bd6358 -->

For $G(s)H(s) = K\dfrac{\prod(s + z_i)}{\prod(s + p_j)}$, each factor $(s + z_i)$ is a **vector from the zero at $-z_i$ to the point $s$**. The angle condition says $s$ is on the locus when

$$\sum \angle(s + z_i) - \sum \angle(s + p_j) = \pm180°(2k + 1)$$

with every angle measured from the positive real axis.

The course notes' example: is $s = -3 + 4j$ on the locus of $\dfrac{K(s + 1)}{s(s + 2)}$?

1. Zero at $-1$: vector $-2 + 4j$, angle 116.57°.
2. Pole at 0: vector $-3 + 4j$, angle 126.87°.
3. Pole at $-2$: vector $-1 + 4j$, angle 104.04°.

Sum: $116.57 - 126.87 - 104.04 = -114.34°$. Not $\pm180°$, so the point is **not** on the locus, and no gain will put a closed-loop pole there.

## Seeing the test
<!-- bite: f9d2ed2d-cb09-4a3b-b4f0-d0ee5381a9fd -->

![Testing s = -3 + 4j on the locus of K(s + 1)/(s(s + 2)): arrows from the zero at -1, angle 116.57 degrees, and from the poles at 0, 126.87, and -2, 104.04. 116.57 - 126.87 - 104.04 = -114.34 degrees, not 180, so the point is not on the locus.](images/sweep-rl-test-point.svg)

The three arrows of the worked test, drawn from the zero (circle) and the two poles (crosses) to the point. Zero angles count plus, pole angles minus, and the total is $-114.34°$. A point on the locus would give $\pm 180°$, so no gain puts a pole at $-3 + 4j$.

## Finding the gain at a point
<!-- bite: 1fd24508-1afe-4c7a-a392-4530d1c9a6c4 -->

For a point that *is* on the locus, the magnitude condition gives the gain that puts a closed-loop pole there:

$$K = \frac{\prod|s + p_j|}{\prod|s + z_i|} = \frac{\text{product of distances to the poles}}{\text{product of distances to the zeros}}$$

Worked: for $\dfrac{K}{s(s + 4)(s + 6)}$, the line of $\zeta = 0.358$ (30% overshoot) crosses the locus at $s = -1.006 + 2.627j$. The distances to the poles at $0$, $-4$ and $-6$ multiply to 63.2, so $K = 63.2$, with no zeros to divide by. This is the starting point of the lead design example in the next lesson.

## Seeing the gain from the distances
<!-- bite: 3e7c3785-0e3e-4043-b3fd-a7d868b2cc87 -->

![The locus of K/(s(s + 4)(s + 6)), grey, and the zeta = 0.358 line, dashed, crossing it at -1.006 + 2.627j. Lines from the poles at 0, -4 and -6 to that point have lengths 2.81, 3.98 and 5.64, and their product is K = 63.2.](images/sweep-rl-gain-at-point.svg)

The worked example, drawn. The grey dots are the locus, computed, and the dashed line is $\zeta = 0.358$; where they cross is the pole the design wants. Measure the three coloured lines from the poles to that point and multiply: $2.81 \times 3.98 \times 5.64 = 63.2$. With no zeros there is nothing to divide by, so $K = 63.2$.

## Departure and arrival angles
<!-- bite: f1bccfa0-75ff-4946-88bc-91e8b854548c -->

When a pole is complex, the locus doesn't leave it along the real axis. Its **angle of departure** comes from the angle condition applied to a point just next to the pole: everything else sees that point as if it were the pole itself. So

$$\theta_D = 180° + \sum\angle(\text{from zeros}) - \sum\angle(\text{from the other poles})$$

with the angles measured to the complex pole. The **angle of arrival** at a complex zero works the same way, with the roles of poles and zeros swapped and the sign flipped.

## Seeing a departure angle
<!-- bite: b989fee2-c6fe-43f9-8bb0-32730ecc378f -->

![The departure angle for K(s + 2)/(s² + 2s + 3): poles at -1 plus or minus 1.414j, zero at -2. From the zero to the upper pole the angle is 54.74 degrees; from the other pole, 90. The branch leaves at 180 + 54.74 - 90 = 144.74 degrees, up and to the left, and follows a circle of radius 1.73 round the zero.](images/sweep-rl-departure.svg)

The worked example in the next bite, drawn. The green arrow comes from the zero, the blue one from the other pole; the red arrow is the direction the branch leaves in, 144.74°. The grey dots are the true locus, computed: it leaves up and to the left, then swings round in a circle about the zero and comes down to the real axis.

## Worked: a departure angle
<!-- bite: 787f7080-fe8c-40da-ab98-8c8d576c0341 -->

$G(s)H(s) = \dfrac{K(s + 2)}{s^2 + 2s + 3}$, with poles at $-1 \pm j\sqrt2$ and a zero at $-2$. Find the departure angle from the upper pole.

1. From the zero at $-2$ to the pole: vector $1 + j\sqrt2$, angle 54.74°.
2. From the other pole, $-1 - j\sqrt2$, to this one: vector $2j\sqrt2$, straight up, angle 90°.
3. $\theta_D = 180° + 54.74° - 90° = 144.74°$.

The branch leaves the upper pole heading up and to the **left**, and curves round towards the zero, the classic circular arc for one zero and a complex pole pair.

## Positive feedback: the complementary locus
<!-- bite: 9fa1d6b0-f09c-48ac-ae06-6355e2e7dbd7 -->

With **positive** feedback the characteristic equation is $1 - KGH = 0$, so $KGH = +1$: the angle condition becomes **0°** instead of 180°. The rules change accordingly:

1. **Real axis**: a point is on the locus if the number of poles and zeros to its right is **even** (including zero).
2. **Asymptote angles**: $\dfrac{360°k}{n - m}$ instead of $\dfrac{180°(2k + 1)}{n - m}$. One asymptote always lies along the positive real axis.
3. **Departure angles**: use 0° in place of 180°.

Everything else (start at poles, end at zeros, centroid, symmetry) stays. Positive feedback appears in inner loops and some electronic circuits, and its locus usually heads into the right half plane: a positive-feedback loop with enough gain is unstable.

## Worked example 1: a point that is on the locus, and its gain
<!-- bite: 0276b69e-06b4-4c44-b90d-8083977384b2 -->

**Formula.** Angle condition: sum of zero angles minus sum of pole angles $= \pm 180°$; magnitude condition: $K = (\text{product of distances to the poles})/(\text{product of distances to the zeros})$.

**Knowns:** $G(s) = K/((s+1)(s+3))$, no zeros. Test point $s = -2 + 2j$.

**Want:** is the point on the locus, and what gain puts a closed-loop pole there $= ?$

## Worked example 1 continued: a point that is on the locus, and its gain
<!-- bite: 06a70a38-413f-40e7-b6e3-98a0d59deb45 -->

**Put in the values:** from the pole at $-1$ the arrow to $-2 + 2j$ is $-1 + 2j$, at $116.57°$ with length $\sqrt{5} = 2.236$; from the pole at $-3$ it is $1 + 2j$, at $63.43°$ with length $2.236$. Subtracting pole angles gives $-(116.57 + 63.43) = -180°$, so the point **is** on the locus. With no zeros, $K = 2.236 \times 2.236 = \mathbf{5.00}$. Same test as the lesson's opening example, opposite verdict: there the sum was $-114°$ and no gain worked.

![Testing s = -2 + 2j on the locus of K over (s+1)(s+3): arrows from the poles at -1 and -3 have angles 116.6 and 63.4 degrees summing to 180, lengths 2.236 each giving K = 5, and the locus is the vertical line through x = -2.](images/ct-w31-24-we1-test.svg)

## Worked example 2: departure angle at a complex pole
<!-- bite: e66c7fa9-4aad-4004-aed2-e614c23882fb -->

**Formula.** $\theta_D = 180° + \sum\angle(\text{from zeros}) - \sum\angle(\text{from the other poles})$, with every angle measured to the complex pole in question.

**Knowns:** $G(s) = K(s+4)/(s^2 + 4s + 13)$, with poles at $-2 \pm 3j$ and a zero at $-4$. Find where the branch leaves the upper pole $-2 + 3j$.

**Want:** the angle of departure $= ?$

## Worked example 2 continued: departure angle at a complex pole
<!-- bite: 54c72363-366c-464a-9578-cba22b3c0757 -->

**Put in the values:** from the zero at $-4$ to the pole the vector is $2 + 3j$, at $56.31°$. From the other pole at $-2 - 3j$ the vector is $6j$, straight up at $90°$. So $\theta_D = 180 + 56.31 - 90 = \mathbf{146.31°}$: the branch leaves heading up and to the left, then curves round towards the zero at $-4$, exactly as the computed locus in the picture does.

![The departure angle for K(s+4) over (s squared + 4s + 13): poles at -2 plus or minus 3j, zero at -4; the branch leaves the upper pole at 146.3 degrees, up and to the left, then curves towards the zero.](images/ct-w31-24-we2-departure.svg)

## Worked example 3: the complementary locus, with answers
<!-- bite: 7281712c-1678-4483-a155-431acd0cf39d -->

**Formula.** Positive feedback: $1 - KG(s) = 0$, so the angle condition is $0°$, real-axis points need an even count of poles and zeros to the right, and asymptote angles are $360°k/(n-m)$.

**Knowns:** $G(s) = K/((s+1)(s+3))$ in a positive-feedback loop. The characteristic equation is $(s+1)(s+3) - K = 0$, that is $(s+2)^2 = 1 + K$.

**Want:** where the branches go, and the gain at which the loop goes unstable $= ?$

## Worked example 3 continued: the complementary locus, with answers
<!-- bite: d670c529-5f56-4981-be6b-4709dbbb8f2f -->

**Put in the values:** the closed-loop poles are $s = -2 \pm \sqrt{1 + K}$, always real, so the complementary locus is just the real axis: right of $-1$ (zero poles to the right, even) and left of $-3$ (two to the right, even). At $K = 0$ the poles are at $-1$ and $-3$; at $K = 3$ the right branch reaches $\mathbf{0}$, and beyond that it is in the right half plane, so the loop is unstable for $K > 3$. The $0°$ asymptote lies along the positive real axis, which is where the right branch runs off to.

![The complementary root locus for positive feedback K over (s+1)(s+3): branches on the real axis at -2 plus or minus sqrt(1+K), the right branch crossing the origin at K = 3.](images/ct-w31-24-we3-positive.svg)

## Worked example 4: arrival angle at a complex zero
<!-- bite: 1698b0c3-fb98-4c6a-b5d6-29786f5608ed -->

**Formula.** At a point just before arrival at a zero, that zero's own angle is the unknown $\theta_A$ in the angle condition, so $\theta_A = 180° - \sum\angle(\text{from the other zeros}) + \sum\angle(\text{from the poles})$. The branch travels into the zero in the direction $\theta_A + 180°$.

**Knowns:** $G(s) = K(s^2 + 2s + 5)/((s+1)(s+3))$, with zeros at $-1 \pm 2j$ and poles at $-1$ and $-3$. Find the arrival at the upper zero $-1 + 2j$.

**Want:** the angle of arrival $= ?$

## Worked example 4 continued: arrival angle at a complex zero
<!-- bite: aa6fa910-b42d-4a33-9e72-d16119cbaf06 -->

**Put in the values:** from the pole at $-1$ to the zero the vector is $2j$, at $90°$; from the pole at $-3$ it is $2 + 2j$, at $45°$. From the other zero at $-1 - 2j$ it is $4j$, at $90°$. So $\theta_A = 180 - 90 + 90 + 45 = \mathbf{225°}$ (equivalently $-135°$): just before arrival the locus point sits down and to the left of the zero, and it travels into the zero heading $45°$, up and to the right. At $K = 100$ the computed pole is at $-1.010 + 1.990j$, down and to the left of the zero, as predicted.

![Near the zero -1+2j of K(s squared + 2s + 5) over (s+1)(s+3): the locus approaches from down and to the left, at -135 degrees from the zero, with the K = 100 pole marked just southwest of the zero.](images/ct-w31-24-we4-arrival.svg)

## Runnable check: test a point, name the gain
<!-- bite: 42c72460-f920-4879-80c4-3e92fda53d62 -->

Worked examples 1 and 2 as a script. Save as `test_point.py` and run `python3 test_point.py` — only `cmath` and `math` from the standard library:

```python
import cmath, math
def ang(z):
    return math.degrees(cmath.phase(z))
pt = -2 + 2j
a1, a2 = ang(pt + 1), ang(pt + 3)
print(f"pole -1 angle {a1:.2f} deg, pole -3 angle {a2:.2f} deg, sum {a1 + a2:.2f}")
print(f"K = |pt+1| x |pt+3| = {abs(pt + 1) * abs(pt + 3):.2f}")
up = -2 + 3j
print(f"departure: 180 + {ang(up + 4):.2f} - 90 = {180 + ang(up + 4) - 90:.2f} deg")
```

You should see:

```text
pole -1 angle 116.57 deg, pole -3 angle 63.43 deg, sum 180.00
K = |pt+1| x |pt+3| = 5.00
departure: 180 + 56.31 - 90 = 146.31 deg
```

Change `pt` to $-3 + 4j$ and the angle sum and your hand test from the lesson's opening example should agree that the point is not on that other locus.

## Common pitfalls
<!-- bite: 34ddc3b1-629a-42d4-82f1-64be22304cdf -->

1. **Measuring angles from the point to the poles.** Measure from each pole or zero *to* the point.
2. **Forgetting to subtract pole angles.** Zeros add, poles subtract.
3. **Including the pole itself in its departure-angle sum.** Use only the *other* poles.
4. **Using 180° for positive feedback.** The complementary locus uses 0°.
5. **Reporting the arrival direction backwards.** Worked example 4's angle, $-135°$, is from the zero to the approaching point; the branch itself travels into the zero heading $45°$.
6. **Testing a point with the magnitude condition first.** A point off the locus still has distances, and their product is a number, but no gain puts a pole there. Angle first, gain second.

## Limits: hand tests, exact points
<!-- bite: c05762e6-61f6-4f23-9de1-dcd1feb0b059 -->

- **The angle test is exact, the sketch between points is not.** A tested point and its gain are exact; departure angles are exact at the pole. The curve joining your marked points is still an estimate.
- **Complex poles need the other poles excluded.** The departure formula breaks if you include the pole itself, because its angle is the answer you are solving for.
- **Positive-feedback loci are usually short-lived.** They often head into the right half plane quickly (worked example 3 crosses at $K = 3$), so check the crossing gain before trusting any design built on one.

## Check your understanding
<!-- bite: f0b3cc56-cc65-4ce5-b1ad-e110b48367ef -->

Try each one before you open the answer.

1. <!-- q: mcq id="5c2e0b87" -->
   At a test point, the zero angles sum to 60° and the pole angles sum to 240°. Is the point on the root locus of a negative-feedback system?

   - [x] Yes: $60 - 240 = -180°$
   - [ ] No: the angles must sum to 0°
   - [ ] No: the pole angles must be smaller
   - [ ] It depends on the gain

   <details><summary>Answer</summary>

   $\sum$zero angles $-$ $\sum$pole angles $= -180°$, which satisfies the angle condition. The gain then comes from the magnitude condition.

   </details>

2. <!-- q: exact id="e8d41a96" answer="40" -->
   A point on the locus of $K/((s + 2)(s + 4))$ is at distance 5 from the pole at $-2$ and 8 from the pole at $-4$. What gain $K$ puts a closed-loop pole there?

   <details><summary>Answer</summary>

   $K = 5 \times 8 = 40$ (no zeros).

   </details>

3. <!-- q: exact id="0f6b9c34" answer="90" accept="90°" -->
   $G(s) = K/(s^2 + 2s + 2)$ has poles at $-1 \pm j$ and no zeros. What is the departure angle from the upper pole, in degrees?

   <details><summary>Answer</summary>

   The vector from the lower pole to the upper one points straight up, at 90°, and there are no zeros. So $\theta_D = 180° - 90° = 90°$: the branch leaves straight up, along the line $\text{Re}(s) = -1$.

   </details>

4. <!-- q: mcq id="a37e5d10" -->
   For positive feedback with poles at $0$ and $-3$ and no zeros, which real-axis points are on the complementary locus?

   - [ ] Between 0 and $-3$ only
   - [x] Right of 0, and left of $-3$
   - [ ] The whole real axis
   - [ ] None

   <details><summary>Answer</summary>

   An even number of poles must lie to the right: none right of 0 (zero is even), two left of $-3$.

   </details>

5. <!-- q: open id="6b9f2c45" -->
   Why does the departure angle from a complex pole exclude that pole's own contribution?

   <details><summary>Answer</summary>

   The angle from the pole to a point right next to it is exactly the departure direction we're solving for; it's the unknown, not a known term. Every other pole and zero is far away, so it sees the nearby point at the same angle as the pole itself.

   </details>

## Check your understanding: worked problems
<!-- bite: 631fcaf7-a5fe-4e60-ac9a-92a4cbf380f7 -->

Work each one on paper first, then check.

1. <!-- q: exact id="7589b004-cc53-4e6e-8673-98c0865a981a" answer="1.768" sigfigs="3" -->
   A point is at distance $2.236$ from each of the poles at $-2$ and $-4$, and at distance $2.828$ from a zero at $-1$. (The point is on the locus.) What gain $K$ puts a closed-loop pole there?

   <details><summary>Answer</summary>

   $K = (2.236 \times 2.236)/2.828 = \mathbf{1.77}$ — distances to the poles multiply, distances to the zeros divide.

   </details>

2. <!-- q: exact id="b1989ea4-7e8a-47b5-898e-4bbc4b00cb7a" answer="90" accept="90°" -->
   $G(s) = K/(s^2 + 4s + 8)$ has poles at $-2 \pm 2j$ and no zeros. What is the departure angle from the upper pole, in degrees?

   <details><summary>Answer</summary>

   From the lower pole the vector to the upper one points straight up ($90°$), and there are no zeros, so $\theta_D = 180 - 90 = \mathbf{90°}$: the branch leaves straight up.

   </details>

3. <!-- q: mcq id="faf9fb79-6afd-489b-8441-de8ede4f3df6" -->
   For positive feedback with poles at $-1$ and $-4$ and no zeros, which real-axis stretches are on the complementary locus?

   - [ ] Between $-1$ and $-4$ only
   - [x] Right of $-1$, and left of $-4$
   - [ ] Right of $-1$ only
   - [ ] The whole real axis

   <details><summary>Answer</summary>

   An even count must lie to the right: none right of $-1$, two left of $-4$. Between them the count is one, which is odd.

   </details>

4. <!-- q: sketch id="1d414b35-e054-41b5-b52c-71f5ae20546e" -->
   A loop $K(s+1)/(s^2 + 6s + 25)$ has poles at $-3 \pm 4j$ and a zero at $-1$. Work out the departure angle from the upper pole, then sketch the locus near that pole and the zero.

   <details><summary>Answer</summary>

   ![Answer locus sketch with poles at -3 plus or minus 4j and a zero at -1: the upper branch leaves at 206.6 degrees, down and to the left, curves round and comes back along the real axis to the zero.](images/ct-w31-24-quiz-departure.svg)

   What to check:
   - From the zero to the upper pole: vector $-2 + 4j$ at $116.57°$; from the other pole: $90°$.
   - $\theta_D = 180 + 116.57 - 90 = \mathbf{206.6°}$ ($-153.4°$): down and to the left, not up as in worked example 2.
   - The branch curves round and ends at the zero at $-1$; the other branch runs off to infinity at $180°$ (centroid $-5$).

   </details>

## Before moving on
<!-- bite: 5f6dec41-42c4-4b99-82c2-12ff96c9a12b -->

You can test points, find gains, compute departure angles and sketch a complementary locus. **Next:** [[control-theory/25-root-locus-design|25 — Design by Root Locus: Lead and Lag Compensators]], which bends the locus itself so the poles land where a specification needs them.

## Related
<!-- bite: 88a30cd1-4d5e-46f4-b5a8-df86d00f3e25 -->

- Previous: [[control-theory/23-root-locus-1|23 — Root Locus 1: Sketching the Locus]] — the first six rules this lesson extends.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: 45b297ee-ecff-4c9a-9421-4e472a1ef84b -->

**Level:** Intermediate. **Covers:** the nine sketching steps, testing a point with vectors, the magnitude condition for gain, departure and arrival angles, and the complementary root locus for positive feedback.

**Where it sits:** lesson 24 of 66, part 2 of 2 on the root locus, before design.

**Source:** the author's course notes, A. M. Hussein, *Control Engineering*, Benha University, chapter 10 (sections 2.1 to 3). Angles and gains checked in `scripts/diagrams/control_theory.py`.
