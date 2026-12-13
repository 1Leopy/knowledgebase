---
id: 035220ab-a0f6-4302-8971-6c5be78e4a38
---

# Time Response 1: First- and Second-Order Systems

Lesson 13 can now hand you any transfer function from a graph. What does that transfer function actually do over time when its input steps?

## Before you start
<!-- bite: 327dfa10-0e42-4cc9-b757-067734ae76f7 -->

You should have read [[control-theory/09-block-diagrams-1|09 — Block Diagrams 1: Connections and the Feedback Rule]], and know the standard first-order form $K/(\tau s + 1)$ and second-order form with $\omega_n$ and $\zeta$.

After this lesson you will be able to:

1. sketch a first-order step response from its time constant, and give its settling time;
2. say what $\omega_n$ and $\zeta$ each do, and name the four kinds of second-order response;
3. read speed and damping off a pole's position in the s-plane;
4. calculate overshoot, peak time, rise time and settling time from $\zeta$ and $\omega_n$.

## What time response is
<!-- bite: f77706f9-ea16-4df5-a8e5-50e14f9a1ba0 -->

When you set the air conditioner to a new temperature, how fast the room gets there, and whether it overshoots, is the room's **time response**. Engineers test it with a **step**: change the input suddenly from one value to another and hold it, then watch the output.

Lesson 07 showed that most plants are first order (like the car's speed) or second order (like its suspension). This lesson shows what each one's step response looks like, and gives the handful of numbers engineers write in a specification.

## Think of it like this
<!-- bite: 4a42caf5-1be7-43ed-99fc-1f3a3996b0cf -->

Push a heavy shopping trolley with a steady force. It speeds up quickly at first, then more and more slowly, until drag balances your push. That's first order: it creeps up to its final value and never passes it.

Now push down on a car's bonnet and let go. It bounces up, past where it rests, back down, and settles. That's second order: it can overshoot and wobble, and how much depends on its shock absorbers.

**Where the analogy stops working.** A trolley and a bonnet each have one obvious behaviour. A second-order system can be tuned to anything from a lazy creep to wild bouncing, depending on one number, the damping ratio.

## Terms used in time response
<!-- bite: 9c529ceb-f4de-4b8a-8f81-6597e8205330 -->

1. **Time constant $\tau$**: This is how many seconds a first-order system needs to cover about 63% of its final change. A bigger $\tau$ is a slower system.
2. **Settling time $t_s$**: This is how long until the response stays within a chosen band of its final value, usually 2% or 5%. Say which band you mean.
3. **Overshoot $M_p$**: This is how far past the final value the response peaks, written as a fraction of that final value. A first-order system has none.
4. **Peak time $t_p$** and **rise time $t_r$**: Peak time is when the highest point occurs; rise time is the time to climb most of the way, here from 10% to 90%.
5. **Damped frequency $\omega_d$**: This is the frequency of the wobble you actually see. It is slower than the natural frequency $\omega_n$, because $\omega_d = \omega_n\sqrt{1-\zeta^2}$.

## First-order systems
<!-- bite: fec105cf-33dd-44de-9157-6477742377c9 -->

A first-order plant $G(s) = K/(\tau s + 1)$, given a step of size 1, responds with:

$$y(t) = K\left(1 - e^{-t/\tau}\right)$$

In words: it starts at zero, moves fastest at the start, and closes the remaining gap by the same fraction in every time constant. After one $\tau$ it has covered 63% of the way, after two 86%, after three 95%, after four 98%.

## The car's first-order response
<!-- bite: b0f08734-ec78-48ae-a377-0f41dd3badb4 -->

Our car has $\tau = 20$ s. Step the engine force to 1000 N and the speed climbs towards 20 m/s: 12.6 m/s at 20 s, 19.6 m/s at 80 s.

![The car's speed after a step of 1000 newtons, rising towards 20 metres per second, reaching 63 percent at 20 seconds, 86 percent at 40, 95 percent at 60 and 98 percent at 80.](images/ct-first-order.svg)

Remember this one: **settling time ≈ $4\tau$**. A first-order system can never overshoot, which is why heaters and simple circuits are so calm, and so slow.

## Worked example 1: a first-order step, with fresh numbers
<!-- bite: 867a06da-f4cf-4aec-ab7f-83d5ddf9915c -->

**Formula.** For $G(s) = K/(\tau s + 1)$ under a unit step, $y(t) = K(1 - e^{-t/\tau})$; settling time is about $4\tau$.

**Knowns:** $K = 3$, $\tau = 4$ s, unit step.

**Want:** $y(4)$, $y(12)$ and the settling time $= ?$

## Worked example 1 continued: a first-order step, with fresh numbers
<!-- bite: 3a8baa22-c64b-4777-a727-8682b7784fe1 -->

**Put in the values.** At one time constant, $y(4) = 3(1 - e^{-1}) = 3 \times 0.632 = \mathbf{1.90}$. At three, $y(12) = 3(1 - e^{-3}) = 3 \times 0.950 = \mathbf{2.85}$. Settling: $4\tau = \mathbf{16}$ s, where it is within 2% of 3. The plain case first: no overshoot is possible at any $K$ or $\tau$.

![Step response of 3 over (4s plus 1) rising to 3, passing 1.90 at 4 seconds and 2.85 at 12 seconds.](images/ct-w30-14-we1-first.svg)

## Forced and natural response
<!-- bite: bc01ef7d-9757-4cac-983e-baa9132567e6 -->

Every step response has two parts. Take $T(s) = \dfrac{s + 2}{s + 5}$, with a zero at $-2$ and a pole at $-5$ (the course notes' first example). With a unit step, partial fractions give

$$C(s) = \frac{s + 2}{s(s + 5)} = \frac{0.4}{s} + \frac{0.6}{s + 5} \quad\Longrightarrow\quad c(t) = 0.4 + 0.6e^{-5t}$$

The constant 0.4 comes from the input's pole at $s = 0$: the **forced** (steady-state) response. The decaying term comes from the system's own pole at $-5$: the **natural** (transient) response. Poles decide the natural response's shape; zeros and the input decide how much of each term appears.

## Worked example 2: forced and natural parts, split by hand
<!-- bite: 46632bcd-02e2-401a-9d3c-b6e2cfdce6eb -->

**Formula.** With a unit step, $C(s) = G(s)/s$ splits by partial fractions into a $1/s$ term (forced, from the input pole) and pole terms (natural).

**Knowns:** $T(s) = (s + 3)/(s + 6)$, unit step, so $C(s) = (s + 3)/[s(s + 6)]$.

**Want:** the two terms, and $c(t) = ?$

## Worked example 2 continued: forced and natural parts, split by hand
<!-- bite: e732ab44-7162-4eb8-9461-5ee4a723cdeb -->

**Put in the values.** Cover-up: the $1/s$ coefficient is $(0 + 3)/(0 + 6) = 0.5$; the $1/(s + 6)$ coefficient is $(-6 + 3)/(-6) = 0.5$. So $C(s) = 0.5/s + 0.5/(s + 6)$ and $c(t) = \mathbf{0.5 + 0.5e^{-6t}}$. This is the slip-friendly case: the output *starts* at 1.0 and falls to 0.5, because the zero at $-3$ lets it jump at $t = 0$ before the pole at $-6$ takes over.

![Step response of (s plus 3) over (s plus 6), starting at 1 and falling to the forced value 0.5 as the natural term dies away.](images/ct-w30-14-we2-forced.svg)

## Reading a first-order step response
<!-- bite: 687cc1d9-0b09-4b3d-8932-9f9c0b84b2e0 -->

The course notes' test: a first-order system $K/(Ts + 1)$ is stepped, and its output settles at 0.72. So $K = 0.72$. The time constant is when the output reaches 63.2% of that: $0.632 \times 0.72 = 0.455$, which the plot shows at $T = 0.13$ s. Then the settling time is $4T = 0.52$ s, and the transfer function is $\dfrac{0.72}{0.13s + 1} = \dfrac{5.54}{s + 7.69}$.

## Worked example 3: reading a model off a first-order plot
<!-- bite: 935214a3-e31c-4d9f-8f58-f529dee3fdd7 -->

**Formula.** Settled value is $K$; the time constant is where the curve reaches 63.2% of $K$; $G(s) = K/(\tau s + 1)$.

**Knowns:** a plotted step response settles at 6 and reaches $0.632 \times 6 = 3.79$ at $t = 2.5$ s.

**Want:** $K$, $\tau$, the transfer function and settling time $= ?$

## Worked example 3 continued: reading a model off a first-order plot
<!-- bite: 382f82b8-cd7c-4f53-84cf-362c6d533bc0 -->

**Put in the values.** $K = \mathbf{6}$. That 63.2% point is one time constant in, so $\tau = \mathbf{2.5}$ s. Hence $G(s) = 6/(2.5s + 1) = \mathbf{2.4/(s + 0.4)}$, and settling time $4\tau = \mathbf{10}$ s. Reading the 63% point *from the start of the rise* matters here only because there is no dead time; lesson 15 adds one.

![A first-order step response settling at 6, passing 3.79 at 2.5 seconds, which reads off a time constant of 2.5 seconds.](images/ct-w30-14-we5-read.svg)

## Second-order systems: the two numbers
<!-- bite: e40d93cc-cf88-40fa-a4e5-f6b79f046ac0 -->

The second-order form has two numbers, and they do completely different jobs:

$$G(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$

1. **Natural frequency $\omega_n$**: This says how *fast*. Double it and the whole response happens in half the time.
2. **Damping ratio $\zeta$**: This says what *shape*: how much it overshoots and wobbles.

Back to the suspension from lesson 03, $m\ddot{x} + c\dot{x} + kx = F$. Divide by $m$ and match the form: $\omega_n = \sqrt{k/m}$ and $\zeta = c/(2\sqrt{km})$. With $m = 250$ kg, $k = 16000$ N/m and $c = 2000$ N·s/m:

$$\omega_n = \sqrt{16000/250} = 8 \text{ rad/s}, \qquad \zeta = \frac{2000}{2\sqrt{16000 \times 250}} = 0.5$$

## Seeing the natural frequency set the speed
<!-- bite: 3597f111-cb40-4ecc-98b4-5cd71758de58 -->

![Three second-order step responses, all with damping ratio 0.5, so all overshoot by the same 16 percent; with natural frequency 4, 8 and 16 rad/s they peak at 0.91, 0.45 and 0.23 s. Doubling omega_n halves every time.](images/sweep-wn-speed.svg)

Three systems with the same $\zeta = 0.5$ and three values of $\omega_n$. Look at the shape first: every curve climbs to the same 1.163 and dips back the same way. That's $\zeta$'s job, and $\zeta$ hasn't changed. Now look at the times: the peaks come at 0.91 s, 0.45 s and 0.23 s. Each doubling of $\omega_n$ halves them. The blue curve, $\omega_n = 8$, is the suspension.

## Second-order systems: the four shapes
<!-- bite: 8eb021ba-d27f-4e8c-8f32-5ab51b9489e6 -->

The poles are at $s = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$, and $\zeta$ decides which kind of response you get:

1. **$\zeta = 0$, undamped**: poles on the imaginary axis. It oscillates forever.
2. **$0 < \zeta < 1$, underdamped**: a complex pair. It overshoots, then settles.
3. **$\zeta = 1$, critically damped**: two equal real poles. Fastest with no overshoot.
4. **$\zeta > 1$, overdamped**: two different real poles. Slow, no overshoot.

## Seeing the four shapes
<!-- bite: 38deb9af-1f14-48ea-b50d-d754aaf0a244 -->

Here are five damping ratios with the same natural frequency, so only the shape changes.

![Step responses of a second-order system with the same natural frequency and damping ratios 0.2, 0.5, 0.7, 1 and 2: 0.2 rings for a long time, 0.5 overshoots by 16 percent, 0.7 overshoots by under 5 percent, 1 has no overshoot, and 2 is sluggish.](images/ct-second-order-zetas.svg)

Remember this one: **$\zeta \approx 0.7$ is the classic design target**: about 5% overshoot, quick settling, good robustness. And a surprise: $\zeta = 1$ never overshoots, but it is slower to get close. It is within 5% of the target after $4.7/\omega_n$ seconds, against $2.9/\omega_n$ for $\zeta = 0.7$.

## Reading the poles
<!-- bite: 6a4bf68b-f8ad-4672-8976-2123a832db14 -->

A pole's position in the s-plane carries both numbers, and once you can read it, pole placement (lesson 39) becomes intuitive.

![A complex pole drawn in the s-plane: its distance from the origin is the natural frequency, the angle theta from the negative real axis has cosine equal to the damping ratio, its horizontal distance from the imaginary axis is zeta times omega n, which sets the decay rate, and its height is the damped frequency.](images/ct-pole-geometry.svg)

## What each distance means
<!-- bite: e10f6e75-9e28-4374-92f9-e83578717057 -->

Each measurement on that picture is one of the numbers from the formula:

1. **Distance from the origin** is $\omega_n$: speed.
2. **Angle from the negative real axis** is $\theta = \cos^{-1}\zeta$: damping.
3. **Horizontal distance** is $\zeta\omega_n$: how fast the wobble dies, which sets settling time.
4. **Height** is $\omega_d = \omega_n\sqrt{1-\zeta^2}$: how fast it wobbles.

So: move a pole **left** and it settles faster; move it **towards the real axis** and it overshoots less. That's the whole vocabulary of placing poles.

## Step response specifications
<!-- bite: e21046c4-7c4a-4c3a-8417-1580e32c0025 -->

These are the numbers you design against, for an underdamped second-order system:

$$M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}} \qquad t_s \approx \frac{4}{\zeta\omega_n} \qquad t_r \approx \frac{1.8}{\omega_n} \qquad t_p = \frac{\pi}{\omega_d}$$

1. **Delay time $t_d$**: when the response first reaches 50% of its final value.
2. **Overshoot $M_p$**: how far past the final value it goes, as a fraction.
3. **Settling time $t_s$**: when it stays within 2% of the final value.
4. **Rise time $t_r$**: from 10% to 90% of the final value.
5. **Peak time $t_p$**: when it reaches its highest point.

The overshoot table is worth carrying in your head:

| $\zeta$ | 0.3 | 0.5 | 0.7 | 0.8 | 1.0 |
| --- | --- | --- | --- | --- | --- |
| overshoot | 37% | 16% | 4.6% | 1.5% | 0% |

## The suspension, worked
<!-- bite: 530f5c0e-7d68-47d7-a1bd-e08a097f316a -->

Predict before reading: with $\omega_n = 8$ rad/s and $\zeta = 0.5$, how much does the suspension overshoot, and when does it settle?

1. Overshoot: $M_p = e^{-\pi(0.5)/\sqrt{0.75}} = e^{-1.814} = 0.163$, so **16.3%**.
2. Damped frequency: $\omega_d = 8\sqrt{0.75} = 6.93$ rad/s, so peak time $t_p = \pi/6.93 = 0.45$ s.
3. Settling time: $t_s \approx 4/(0.5 \times 8) = 1.0$ s.
4. Rise time: $t_r \approx 1.8/8 = 0.23$ s.

![The suspension's step response, normalised to a final value of 1: it peaks at 1.163 at 0.45 seconds and stays within 2 percent of 1 from about 1 second on.](images/ct-suspension-step.svg)

## Two results that shape design
<!-- bite: e10af613-5088-4da7-9b50-1ee739ead29c -->

Look at the formulas again, because two facts fall out of them:

1. **Overshoot depends only on $\zeta$**, not on $\omega_n$. So set $\zeta$ to meet the overshoot spec, then set $\omega_n$ to meet the speed spec. The two requirements separate, which is unusually convenient.
2. **Settling time depends on $\zeta\omega_n$**, the pole's real part. That's why "move the poles left" means "settle faster".

But real plants are higher than second order, and they rarely settle exactly where you want. The next lesson handles both.

## Worked example 4: second-order specifications, worked
<!-- bite: cbb95207-5506-411b-86b9-8579e1c2f1ad -->

**Formula.** $M_p = e^{-\pi\zeta/\sqrt{1-\zeta^2}}$, $t_p = \pi/\omega_d$, $\omega_d = \omega_n\sqrt{1-\zeta^2}$, $t_s \approx 4/(\zeta\omega_n)$, $t_r \approx 1.8/\omega_n$.

**Knowns:** $\zeta = 0.3$, $\omega_n = 6$ rad/s.

**Want:** $M_p$, $t_p$, $t_s$ and $t_r = ?$

## Worked example 4 continued: second-order specifications, worked
<!-- bite: aaf481e5-82df-43bd-93bf-deef69331a06 -->

**Rearrange first:** $\sqrt{1 - \zeta^2} = \sqrt{0.91} = 0.954$, so $\omega_d = 6 \times 0.954 = \mathbf{5.72}$ rad/s.

**Put in the values.** $M_p = e^{-\pi(0.3)/0.954} = e^{-0.988} = \mathbf{0.372}$ (37.2% overshoot, peak 1.372). $t_p = \pi/5.72 = \mathbf{0.55}$ s. $t_s \approx 4/(0.3 \times 6) = \mathbf{2.22}$ s. $t_r \approx 1.8/6 = \mathbf{0.30}$ s. Light damping rings a lot: compare $\zeta = 0.5$ in the lesson's suspension, at 16%.

![Step response with damping ratio 0.3 and natural frequency 6, peaking at 1.372 at 0.55 seconds and settling near 2.22 seconds.](images/ct-w30-14-we3-specs.svg)

## Worked example 5: reading omega_n and zeta off a pole pair
<!-- bite: 44154468-1444-4cc4-9a16-5b3729375a26 -->

**Formula.** For poles $-\zeta\omega_n \pm j\omega_d$: distance from origin is $\omega_n$, height is $\omega_d$, horizontal distance is $\zeta\omega_n$; then use worked example 4's formulas.

**Knowns:** poles at $-2 \pm 3j$.

**Want:** $\omega_n$, $\zeta$, overshoot and settling time $= ?$

## Worked example 5 continued: reading omega_n and zeta off a pole pair
<!-- bite: 96048c8c-e54e-4f31-a803-45eb50637260 -->

**Put in the values.** $\omega_n = \sqrt{2^2 + 3^2} = \sqrt{13} = \mathbf{3.61}$ rad/s. $\zeta = 2/3.61 = \mathbf{0.555}$, so $\sqrt{1 - \zeta^2} = 0.832$ and $M_p = e^{-\pi(0.555)/0.832} = e^{-2.095} = \mathbf{0.123}$ (12.3%). Settling needs only the real part: $t_s \approx 4/2 = \mathbf{2}$ s. Move these poles left and $t_s$ falls; move them toward the real axis and overshoot falls — the two knobs of the pole picture.

![Poles at minus 2 plus or minus 3j in the left half plane, distance 3.61 from the origin as omega n, horizontal distance 2 as zeta omega n.](images/ct-w30-14-we4-pole.svg)

## Common pitfalls
<!-- bite: 27997734-2cb9-458c-b21f-b75ac3d0cbd1 -->

1. **Using the second-order formulas on a first-order plant.** A first-order plant can't overshoot; there is no $\zeta$.
2. **Thinking $\zeta = 1$ is fastest.** It's fastest *without overshoot*; $\zeta = 0.7$ rises sooner and gets within 5% sooner.
3. **Forgetting the formulas are approximate.** $t_s$ and $t_r$ are rules of thumb; only $M_p$ and $t_p$ are exact, and only for a pure second-order system with no zeros.
4. **Mixing up $\omega_n$ and $\omega_d$.** The wobble you see is at $\omega_d$, which is slower than $\omega_n$.


5. **Using $\omega_n$ where $\omega_d$ belongs.** Peak time uses the wobble frequency you see, $\omega_d = \omega_n\sqrt{1-\zeta^2}$, which is always slower.
6. **Quoting $t_s$ and $t_r$ as exact.** They are rules of thumb for a pure second-order system with no zeros; $M_p$ and $t_p$ are the exact ones.

## Limits: two formulas, honestly labelled
<!-- bite: 5ab5dba1-86f0-46ff-ad0f-acf85e420ef1 -->

- **The second-order numbers assume the standard form with no zeros.** A zero nearby (worked example 2) changes the peaks the formulas predict.

- **$t_s \approx 4/(\zeta\omega_n)$ is an envelope estimate.** The real 2% settling time depends on where the wobble happens to cross the band.

- **Percentages need a band.** "Settled" at 2% and at 5% are different times; the first-order $4\tau$ rule is the 2% one.

## Check your understanding
<!-- bite: c6c8d3c1-3db2-4b0d-b304-01f4e16278e8 -->

Try each one before you open the answer.

1. <!-- q: exact id="4e8a1f60" answer="20" -->
   An oven heats like a first-order system with time constant 5 minutes. Roughly how many minutes until it settles within 2%?

   <details><summary>Answer</summary>

   $4\tau = 20$ minutes.

   </details>

2. <!-- q: exact id="b7d3c290" answer="0.9502" sigfigs="2" -->
   A first-order system with time constant 3 s gets a step at $t = 0$. What fraction of its final value has it reached at $t = 9$ s?

   <details><summary>Answer</summary>

   Three time constants: $1 - e^{-3} = 0.950$, so 95%.

   </details>

3. <!-- q: mcq id="0c6e47ab" -->
   A second-order system has $\zeta = 1.5$. What does its step response look like?

   - [ ] It oscillates forever
   - [ ] It overshoots, then settles
   - [ ] It rises as fast as possible without overshoot
   - [x] It rises slowly with no overshoot

   <details><summary>Answer</summary>

   $\zeta > 1$ is overdamped: two real poles, slow, no overshoot.

   </details>

4. <!-- q: exact id="91f5d2c8" answer="0.2538" sigfigs="2" -->
   A system has $\zeta = 0.4$ and $\omega_n = 5$ rad/s. What is its overshoot $M_p$, as a fraction?

   <details><summary>Answer</summary>

   $M_p = e^{-\pi(0.4)/\sqrt{0.84}} = e^{-1.371} = 0.254$, so about 25%.

   </details>

5. <!-- q: exact id="6ad0e3f1" answer="2" -->
   Same system: $\zeta = 0.4$, $\omega_n = 5$ rad/s. Roughly how many seconds is its 2% settling time?

   <details><summary>Answer</summary>

   $t_s \approx 4/(\zeta\omega_n) = 4/2 = 2$ s.

   </details>

6. <!-- q: open id="e2b4a817" -->
   A designer needs less overshoot but the same settling time. Using the pole geometry, which way should the poles move?

   <details><summary>Answer</summary>

   Settling time depends on the real part $\zeta\omega_n$, so keep the horizontal distance from the imaginary axis the same. Less overshoot needs a larger $\zeta$, a smaller angle from the negative real axis, so move the poles straight towards the real axis (reduce the height $\omega_d$).

   </details>

## Check your understanding: worked problems
<!-- bite: 21742391-4a42-452a-bca8-5ebbbebf6f88 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="793d8b77" answer="3.1606" sigfigs="3" -->
   A first-order system has $K = 5$ and $\tau = 2$ s. After a unit step, what is $y$ at $t = 2$ s?

   <details><summary>Answer</summary>

   $y(2) = 5(1 - e^{-1}) = 5 \times 0.632 = \mathbf{3.16}$ — one time constant in, 63.2% of the way.

   </details>

2. <!-- q: exact id="bbda34bc" answer="0.09478" sigfigs="2" -->
   A second-order system has $\zeta = 0.6$. What is its fractional overshoot $M_p$?

   <details><summary>Answer</summary>

   $M_p = e^{-\pi(0.6)/\sqrt{1 - 0.36}} = e^{-\pi(0.6)/0.8} = e^{-2.356} = \mathbf{0.0948}$, about 9.5%.

   </details>

3. <!-- q: gap id="e0bed252" answers="5;0.6" -->
   Poles sit at $-3 \pm 4j$. The natural frequency $\omega_n$ is ___ rad/s and the damping ratio $\zeta$ is ___.

   <details><summary>Answer</summary>

   $\omega_n = \sqrt{3^2 + 4^2} = 5$; $\zeta = 3/5 = 0.6$.

   </details>

4. <!-- q: sketch id="ad6fe873" -->
   Sketch the unit step response of a second-order system with $\zeta = 0.4$ and $\omega_n = 5$ rad/s. Mark the peak value, the peak time and the approximate settling time ($t_s \approx 4/(\zeta\omega_n)$).

   <details><summary>Answer</summary>

   ![Answer step response with damping ratio 0.4 and natural frequency 5, peaking at 1.254 at 0.69 seconds and settling near 2 seconds.](images/ct-w30-14-sketch.svg)

   What to check:
   - Overshoot $M_p = e^{-\pi(0.4)/\sqrt{0.84}} \approx 0.254$, so the peak is about 1.254, not 1.4.
   - $\omega_d = 5\sqrt{0.84} \approx 4.58$, so peak time $t_p = \pi/4.58 \approx 0.69$ s.
   - Settling time $t_s \approx 4/(0.4 \times 5) = 2$ s, after which it stays near 1.

   </details>

## Before moving on
<!-- bite: 8e70c61c-d44e-4d20-bb76-d271d46eecf2 -->

You can sketch first- and second-order step responses and calculate the four specifications. **Next:** [[control-theory/15-time-response-2|15 — Time Response 2: Dominant Poles, Delay and Step Tests]], which deals with higher-order plants, delay, and getting a model from a step test.

## Related
<!-- bite: 10eeb856-c904-4c16-bd1f-070ef0b67ec5 -->
- Previous: [[control-theory/13-signal-flow-graphs-2|13 — Signal Flow Graphs 2: Mason's Gain Formula]] — where these transfer functions were read off.

- [[control-theory/03-modelling-1|03 — Modelling 1: From Physics to Transfer Functions]]: where poles come from.
- [[control-theory/23-root-locus-1|23 — Root Locus 1: Sketching the Locus]]: moving poles on purpose.
- [[control-theory/index|Control theory map]]

## About this lesson
<!-- bite: cb768dda-af6e-4bf3-a1b8-35eda31d73ae -->

**Level:** Intermediate. **Covers:** forced and natural response, first-order step responses, the time constant and reading one from a plot, second-order systems and their four shapes, reading poles, and the step specifications, worked on the car and its suspension.

**Where it sits:** lesson 14 of 66, part 1 of 2 on time response.

**Source:** `[reference]` and the author's course notes (A. M. Hussein, *Control Engineering*, Benha University, chapter 7). Diagrams and numbers from `scripts/diagrams/control_theory.py`.

The new worked examples are pictured with `ct-w30-14-` images from `scripts/diagrams/control_wave30.py`, which asserts every step-response number before drawing.
