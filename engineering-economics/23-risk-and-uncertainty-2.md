---
id: bf0d4be3-52df-4fc1-8a1d-f580e2ff82da
---

# Risk and Uncertainty 2: Measuring Risk

Two projects promise the same average profit — how do you tell which one is riskier? Risk is measured with three numbers: the expected value, the standard deviation and the coefficient of variation.

## Before you start
<!-- bite: c0c4ae1b-43ef-4186-96ec-268d812982d8 -->

You should know what risk is from [[engineering-economics/22-risk-and-uncertainty-1|Risk and Uncertainty 1]].

After this lesson you will be able to:

1. calculate the expected value of a set of outcomes;
2. calculate the variance and standard deviation, and explain why two bets with the same expected value can carry very different risk;
3. use the coefficient of variation to compare projects of different sizes, and describe the three attitudes to risk.

## What measuring risk means
<!-- bite: 342057ad-65c0-4063-9a59-0767a1ca7531 -->

Under risk you know the possible outcomes and their probabilities. That's a lot of information, but you can't compare five projects by staring at five lists of outcomes. You want a few numbers that sum each project up.

Two questions matter. On average, what do I get? And how far from that average could I land? The first is the expected value. The second is the standard deviation.

## Think of it like this
<!-- bite: 698a7049-cd21-4f99-b8d8-b7a07cdd44ab -->

Your test scores this term are 40, 90 and 60. Their average, about 63, tells you the level; how far each score strayed from 63 tells you the consistency. One classmate averages 63 in tight scores of 60–66, another swings between 20 and 100. Same average, very different risk for the final exam. Expected value is the first number, standard deviation the second, and the coefficient of variation puts the second per unit of the first so students of different levels can be compared.

**Where the analogy stops working.** Test scores repeat next term in a limited way; project outcomes are one-off draws from distributions, and the "average" may never be received at all. Expected value is a long-run average over many repetitions of the same bet — a single project's realized outcome will be one of its listed outcomes, never their average.

## Terms used in measuring risk
<!-- bite: 312e2a5d-ce8b-4979-bd97-7367e09dd7e7 -->

1. **Expected value ($\mu$)**: This is also called the mean. It is the probability-weighted average of outcomes: $E(x) = \sum x_i p_i$.
2. **Variance ($\sigma^2$)**: This is the probability-weighted average of squared distances from the mean: $\sigma^2 = \sum p_i (x_i - \mu)^2$.
3. **Standard deviation ($\sigma$)**: This is the square root of the variance, back in the same units as the outcomes: $\sigma = \sqrt{\sigma^2}$.
4. **Coefficient of variation (CV)**: This is spread per unit of expected return, $CV = \frac{\sigma}{\mu}$, for comparing projects of different sizes.
5. **Risk lover**: This is an attitude that prefers the gamble, accepting a payoff above the expected value for the chance of more.
6. **Risk neutral**: This is an attitude where only the expected value matters; payoff is judged against $\mu$ alone.
7. **Risk averse**: This is an attitude that prefers the certain outcome, accepting a payoff below the expected value to avoid the spread.

## Expected value (mean)
<!-- bite: 5f015a3d-4306-48c3-9f9e-5f757ef77b94 -->

The expected value is the weighted average of outcomes, with probabilities as weights. Multiply each outcome by its probability and add them up:

$$E(x) = \mu = \sum x_i p_i$$

**Worked example 1: expected value.** **Formula.** $E(x) = \sum x_i p_i$.

**Knowns:** recession profit $100$ with $p = 0.4$; no-recession profit $1{,}000$ with $p = 0.6$. **Want:** $E = ?$

## Worked example 1 continued: weighting the outcomes
<!-- bite: ca415c28-8b1c-496e-bc2b-e88d6d3f3f9d -->

**Put in the values:** $E = 0.4(100) + 0.6(1{,}000) = 40 + 600 = \mathbf{640}$.

![Expected value built from its parts: profit 100 with probability 0.4 contributes 40 and profit 1,000 with probability 0.6 contributes 600, totalling an expected value of 640 that is itself never actually received](images/ee-23-ev-contrib.svg)

Notice you never actually get 640. You get 100 or 1,000. The expected value is what you'd average if you could make the same bet many times.

## Variance and standard deviation
<!-- bite: d0eede99-bd8f-46ac-a460-bddc49c14f10 -->

Variance and standard deviation measure how far outcomes are spread around the mean. Two bets can have the same expected value but very different risk.

The variance is the probability-weighted average of the squared distance from the mean. The standard deviation is its square root, which puts it back in the same units as the outcomes:

$$\sigma^2 = \sum p_i (x_i - \mu)^2 \qquad \sigma = \sqrt{\sigma^2}$$

**Worked example 2: same mean, different spread.** **Formula.** $\sigma^2 = \sum p_i(x_i-\mu)^2$, $\sigma = \sqrt{\sigma^2}$.

**Knowns:** bet A pays $\pm 10$ equally; bet B pays $\pm 1{,}000$ equally. **Want:** each mean, variance and $\sigma$ $=?$

## Worked example 2 continued: squaring the distances
<!-- bite: 6e3a575f-7412-4f8c-9628-39b58aecbee6 -->

**Put in the values:** both means are $0$. Bet A: $\sigma^2 = 0.5(10)^2 + 0.5(-10)^2 = 100$, so $\sigma = \mathbf{10}$. Bet B: $\sigma^2 = 0.5(1000)^2 + 0.5(-1000)^2 = 1{,}000{,}000$, so $\sigma = \mathbf{1{,}000}$. Same expected value, utterly different risk — the second bet can ruin you, the first cannot.

![Same expected value, very different risk: a plus-or-minus 10 naira bet has standard deviation 10 naira, while a plus-or-minus 1,000 naira bet has standard deviation 1,000 naira, both with mean zero](images/ee-23-spread-bars.svg)

## Worked example 3: the recession bet's standard deviation
<!-- bite: 52ec6220-7b09-415f-bb69-74b7dc242220 -->

**Formula.** $\sigma^2 = \sum p_i(x_i-\mu)^2$ in a table — one row per outcome — then $\sigma = \sqrt{\sigma^2}$.

**Knowns:** take the recession example again: $100$ with probability $0.4$, $1{,}000$ with probability $0.6$, mean $\mu = 640$ from worked example 1. **Want:** $\sigma = ?$

## Worked example 3 continued: distances squared and weighted
<!-- bite: 75a6a356-d91c-40a4-806c-f8a158d5788d -->

1. Distances from the mean: 100 − 640 = −540, and 1,000 − 640 = 360.
2. Squared and weighted: 0.4 × 540² = 116,640, and 0.6 × 360² = 77,760.
3. Variance = 116,640 + 77,760 = 194,400.
4. σ = √194,400 ≈ **441**.

So the profit is 640 on average, but typically lands about 441 away from that. This step-by-step working was added for this lesson.

![The recession bet outcome by outcome: 100 naira with probability 0.4 and 1,000 naira with probability 0.6, with the expected value of 640 naira drawn as the dashed red line between them; the standard deviation of about 441 naira measures how far outcomes stray from it](images/ee-23-recession-dist.svg)

## Coefficient of variation (CV)
<!-- bite: 9d640354-122a-43a4-92bb-b540af3ee25d -->

Standard deviation alone can mislead when projects are different sizes. A ₦150,000 project naturally swings by more naira than a ₦100,000 one. The **coefficient of variation** compares risk when the expected values differ: it is the spread per unit of expected return.

$$CV = \frac{\sigma}{\mu}$$

**Worked example 4: coefficient of variation, plain case.** **Formula.** $CV = \frac{\sigma}{\mu}$.

**Knowns:** project A: $\mu = 100{,}000$, $\sigma = 30{,}000$; project B: $\mu = 150{,}000$, $\sigma = 40{,}000$. **Want:** each CV $=?$, and which is less risky per unit?

## Worked example 4 continued: dividing spread by mean
<!-- bite: 15b90bae-a448-4270-bb89-91af67bdf60b -->

**Put in the values:** $CV(A) = \frac{30{,}000}{100{,}000} = \mathbf{0.30}$ and $CV(B) = \frac{40{,}000}{150{,}000} = \mathbf{0.267}$. B has the bigger $\sigma$ but is **less risky per unit of return**.

![Coefficient of variation compares spread per unit of expected return: project A has mean 100,000 and standard deviation 30,000 for a CV of 0.30, project B has mean 150,000 and standard deviation 40,000 for a CV of 0.267, so B is less risky per unit of return despite its bigger standard deviation](images/ee-23-cv-bars.svg)

## Worked example 5: a fresh three-outcome bet, end to end
<!-- bite: 5c0855e1-684b-4a81-ad40-5ea5448496c3 -->

**Formula.** $E = \sum x_i p_i$, then $\sigma^2 = \sum p_i(x_i-\mu)^2$ row by row.

**Knowns:** profit (₦ thousand) $-50$ with $p=0.3$, $120$ with $p=0.5$, $300$ with $p=0.2$. **Want:** $\mu = ?$, $\sigma = ?$, $CV = ?$

**Put in the values:**

## Worked example 5 continued: row by row
<!-- bite: cdc182f0-ae88-4c15-a701-20e16fb4a5cc -->

| Outcome $x_i$ | $p_i$ | $x_i p_i$ | $x_i-\mu$ | $p_i(x_i-\mu)^2$ |
| --- | --- | --- | --- | --- |
| −50 | 0.3 | −15 | −155 | 7,207.5 |
| 120 | 0.5 | 60 | 15 | 112.5 |
| 300 | 0.2 | 60 | 195 | 7,605 |

$\mu = -15 + 60 + 60 = \mathbf{105}$ (₦ thousand). $\sigma^2 = 7{,}207.5 + 112.5 + 7{,}605 = 14{,}925$, so $\sigma = \sqrt{14{,}925} = \mathbf{122.17}$ and $CV = \frac{122.17}{105} = \mathbf{1.16}$. A CV above $1$ flags a bet whose typical swing exceeds its average gain — proceed only if the upside outcomes are genuinely live.

![A fresh three-outcome bet in thousands of naira: minus 50 with probability 0.3, 120 with probability 0.5 and 300 with probability 0.2, giving an expected value of 105 and a standard deviation of 122.17, drawn as outcome points with the mean marked](images/ee-23-fresh-dist.svg)

## Attitude to risk
<!-- bite: 6f23ac7e-21a6-4d25-a089-9f813d0c858c -->

Two people can look at the same numbers and choose differently, because they feel differently about risk.

- **Risk lover:** prefers the gamble, accepts a payoff above the expected value.
- **Risk averse:** prefers the certain outcome, the behaviour when the payoff is below the expected value.
- **Risk neutral:** payoff equals expected value, so only the expected value matters.

Most firms with a lot to lose are risk averse, which is why they accept a lower expected return for less spread. The next lesson puts all of this to work on a real choice: which pricing strategy should a firm pick?

## Common pitfalls
<!-- bite: 46f88f68-2df1-41ab-81aa-ca146cae49b8 -->

1. **Expecting to receive the expected value.** $\mu = 640$ in worked example 1 is never paid out; you get $100$ or $1{,}000$. EV is a long-run average, not a forecast of one draw.
2. **Comparing $\sigma$ across different-sized projects.** ₦40,000 of spread on a ₦150,000-mean project can be safer than ₦30,000 on a ₦100,000-mean one. Divide — that is CV (worked example 4).
3. **Forgetting to square, or forgetting the probabilities.** Variance needs both: $p_i(x_i-\mu)^2$ per row (worked example 5's table). Dropping either term invents a number.
4. **Using variance where standard deviation belongs.** $\sigma^2$ is in squared naira; $\sigma$ is in naira. Decisions and CV use $\sigma$.
5. **Treating CV as meaningful when $\mu \le 0$.** Dividing by a zero or negative mean produces nonsense signs. For loss-ish projects, compare $\sigma$ and the downside outcomes directly.
6. **Reading attitude off the numbers alone.** The same $(\mu, \sigma)$ pair is accepted by a risk lover and refused by a risk-averse manager, both rationally given their preferences (attitude bite).

## Limits: three numbers, not the whole distribution
<!-- bite: 81eab758-93bc-47a3-b0b8-d452ce251e10 -->

- **$\sigma$ treats upside and downside symmetrically.** A bet that can only surprise pleasantly and one that can only disappoint can share $\mu$ and $\sigma$. Skewness and worst cases need the outcome list, not just summaries.
- **Probabilities are estimates wearing exact clothes.** Every number here inherits the $p_i$'s quality (lesson 22). Sensitivity to the probabilities themselves is lesson 25's job.
- **EV assumes repetition or risk neutrality.** A one-off project that can bankrupt the firm should not be judged on its average alone, however precisely computed.

## Check your understanding
<!-- bite: fe969efa-8762-48a7-996e-c122776ea4bf -->

Try each one before you open the answer.

1. <!-- q: exact id="2e6e28df" answer="95" -->
   A project has a 30% chance of a profit of ₦200 million and a 70% chance of a profit of ₦50 million. What is its expected profit, in millions of naira?

   <details><summary>Answer</summary>

   E = 0.3 × 200 + 0.7 × 50 = 60 + 35 = ₦95 million.

   </details>

2. <!-- q: exact id="8b578307" answer="100" -->
   A bet pays ₦10 or ₦30 with equal probability (mean ₦20). What is its variance?

   <details><summary>Answer</summary>

   σ² = 0.5 × (10 − 20)² + 0.5 × (30 − 20)² = 0.5 × 100 + 0.5 × 100 = 100. The standard deviation is 10.

   </details>

3. <!-- q: mcq id="a19dc9b5" -->
   Project X has μ = ₦200,000 and σ = ₦50,000. Project Y has μ = ₦120,000 and σ = ₦36,000. Which is less risky per unit of return?

   - [x] X, with CV = 0.25
   - [ ] Y, with CV = 0.30
   - [ ] Y, because its standard deviation is smaller
   - [ ] They are equally risky

   <details><summary>Answer</summary>

   X. CV(X) = 50,000/200,000 = 0.25 and CV(Y) = 36,000/120,000 = 0.30. Y has the smaller σ, but X has less risk per naira of expected return.

   </details>

4. <!-- q: mcq id="997521d5" -->
   Two investments both have an expected return of 12%. One has a standard deviation of 2% and the other 9%. What does this tell you?

   - [ ] They are equally good, because the expected values are the same
   - [x] The second is riskier, because its outcomes are spread further from the mean
   - [ ] The second is better, because it can return more

   <details><summary>Answer</summary>

   The second is riskier. Same mean, but its outcomes are spread much further from it. A risk-averse investor would choose the first.

   </details>

5. <!-- q: mcq id="c8ef0f14" -->
   Offered a certain ₦45,000 or a 50-50 bet on ₦0 or ₦100,000 (expected value ₦50,000), a manager takes the certain ₦45,000. What is the manager's attitude to risk?

   - [ ] Risk lover
   - [x] Risk averse
   - [ ] Risk neutral

   <details><summary>Answer</summary>

   Risk averse: the manager prefers the certain outcome even though it is below the expected value of the gamble.

   </details>

6. <!-- q: exact id="06b6aa0d" answer="173.205" sigfigs="3" tolerance="0.5" -->
   A machine's yearly saving is ₦200 with probability 0.25 and ₦600 with probability 0.75. Its expected saving is ₦500. What is the standard deviation of the saving, in naira?

   <details><summary>Answer</summary>

   σ² = 0.25 × (200 − 500)² + 0.75 × (600 − 500)² = 22,500 + 7,500 = 30,000, so σ = √30,000 ≈ ₦173.

   </details>

## Check your understanding: worked problems
<!-- bite: 0001d664-ad6c-489f-8ba4-8cc4200949d0 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="ddd6bb64" answer="69" -->
   A project returns −₦30 million with probability $0.2$, ₦60 million with probability $0.5$, and ₦150 million with probability $0.3$. What is its expected profit, in millions of naira?

   <details><summary>Answer</summary>

   $E = 0.2(-30) + 0.5(60) + 0.3(150) = -6 + 30 + 45 = \mathbf{₦69}$ million.

   </details>

2. <!-- q: exact id="b1c2f06d" answer="40" -->
   A bet pays −₦20 or ₦60 with equal probability. Its mean is ₦20. What is its standard deviation, in naira?

   <details><summary>Answer</summary>

   $\sigma^2 = 0.5(-20-20)^2 + 0.5(60-20)^2 = 0.5(1600) + 0.5(1600) = 1600$, so $\sigma = \mathbf{₦40}$.

   </details>

3. <!-- q: exact id="0853fbe2" answer="0.3" sigfigs="2" accept="30%" -->
   A project has expected profit $\mu = ₦250{,}000$ and standard deviation $\sigma = ₦75{,}000$. What is its coefficient of variation?

   <details><summary>Answer</summary>

   $CV = \frac{\sigma}{\mu} = \frac{75{,}000}{250{,}000} = \mathbf{0.30}$.

   </details>

4. <!-- q: mcq id="7795a81d" -->
   Offered a certain ₦80,000 or a 50–50 bet on ₦0 or ₦200,000 (expected value ₦100,000), a manager takes the certain ₦80,000. What is the manager's attitude to risk?

   - [ ] Risk lover
   - [x] Risk averse
   - [ ] Risk neutral

   <details><summary>Answer</summary>

   Risk averse: the certain ₦80,000 is accepted although it is below the gamble's ₦100,000 expected value — the spread is being paid to disappear.

   </details>

## Before moving on
<!-- bite: 4d8d6122-3b47-41fa-860e-8be1c0d4e771 -->

You can calculate expected value, variance, standard deviation and the coefficient of variation, and describe the three attitudes to risk. **Next:** [[engineering-economics/24-risk-and-uncertainty-3|Risk and Uncertainty 3]]: making decisions under risk and under complete ignorance.

## Related
<!-- bite: 2c0eb4b5-0442-48bc-924d-5373071bd0a9 -->

- Previous: [[engineering-economics/22-risk-and-uncertainty-1|22 — Risk and Uncertainty 1]] — when probabilities exist to feed these measures.
- [[engineering-economics/index|Engineering economics map]]
- [[data-analysis/index|Data Analysis]]: mean, variance and standard deviation in general.

## About this lesson
<!-- bite: 0260818f-2460-4ae5-b0fa-e1ef64d1e58b -->

**Level:** Beginner. **Covers:** expected value, variance and standard deviation, the coefficient of variation, and attitudes to risk, in five formula-first worked examples (EV built from its probability parts, same-mean different-spread bets, the recession bet's $\sigma$ worked row by row, CV across project sizes, and a fresh three-outcome bet end to end), each pictured, with pitfalls and limits bites and a worked-problems quiz.

**Where it sits:** lesson 23 of 38, part 2 of 3 on risk and uncertainty.

**Source:** the author's own GEG 501 note, section 9. The step-by-step standard deviation of the recession example was added for this lesson.
