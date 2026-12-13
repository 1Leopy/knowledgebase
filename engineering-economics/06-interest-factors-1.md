---
id: 4c0031d1-263f-44d4-bc8d-96bfb086fb3f
---

# Interest Factors 1: The Six Factors

What is ₦200,000 a year for 4 years worth today? An interest factor is a ready-made number that converts money from one point in time to another, so you don't redo the compound interest sum every time.

## Before you start
<!-- bite: f3ef2267-e8fc-48fc-9142-5c6b1065e6ef -->

You should know compound interest, $F = P(1+i)^n$, from [[engineering-economics/05-time-value-of-money-2|Time Value of Money 2]].

After this lesson you will be able to:

1. read and write factor notation like F = P(F/P, i, n);
2. give the formula and use of each of the six main factors, and spot the three inverse pairs;
3. work all six kinds of problem, and say what each answer means.

## What interest factors are
<!-- bite: 2cf8129b-f44c-456d-a886-ad7821785b66 -->

Remember the two-plan example at the end of the last lesson? To find the present value of ₦1,000 a year for 5 years you had to add five separate present values. The formulas from the last lesson get repeated in almost every problem, so engineers turn them into **factors** you can read from a table or compute once.

Each factor converts money from one point in time to another. The name reads "find the first, given the second": P/F means present given future.

## Think of it like this
<!-- bite: 6bd98f84-cd75-4155-b4d5-be14bd767264 -->

A tailor keeps a conversion chart pinned by the cutting table: inches on one side, centimetres on the other, so nobody re-measures the same sleeve twice. Interest factors are that chart for money through time. "₦500,000 in 3 years at 10%" is one measurement; the factor $0.7513$ converts it to today the way the chart converts inches to centimetres — read it off, multiply, done.

**Where the analogy stops working.** A conversion chart is fixed, but a factor moves with the interest rate and the number of periods: change $i$ or $n$ and you need a different row. And unlike length, money conversions have a direction that matters — P/F and F/P are reciprocals, and picking the wrong way round converts proudly in the wrong direction.

## Terms used in interest factors
<!-- bite: 8d499630-60e8-4b04-bf14-0b7a04fe996a -->

$F = P(F/P, i, n)$ means $F$ equals $P$ times the F/P factor at interest rate $i$ for $n$ periods.

The letters always mean the same things:

1. **P** is a present sum, at time 0.
2. **F** is a future sum, at the end of period n.
3. **A** is an equal payment at the end of each period, from period 1 to period n. A string of equal payments like this is called an **annuity**.
4. **i** is the interest rate per period.
5. **n** is the number of periods.

## The six main factors
<!-- bite: 1eb6aae1-87c1-48da-8adf-dc4f338e37d0 -->

| Factor | Name | Formula | Use it to find |
| --- | --- | --- | --- |
| $P/F$ | Present worth (single payment) | $\dfrac{1}{(1+i)^n}$ | Today's value of one future amount |
| $F/P$ | Future worth (compound amount) | $(1+i)^n$ | Future value of one present amount |
| $P/A$ | Present worth of annuity | $\dfrac{(1+i)^n - 1}{i(1+i)^n}$ | Today's value of equal yearly amounts |
| $A/P$ | Capital recovery | $\dfrac{i(1+i)^n}{(1+i)^n - 1}$ | Equal yearly amount from a present sum |
| $F/A$ | Future worth of annuity | $\dfrac{(1+i)^n - 1}{i}$ | Future value of equal yearly deposits |
| $A/F$ | Sinking fund | $\dfrac{i}{(1+i)^n - 1}$ | Equal yearly amount needed to reach a future sum |

## The three pairs
<!-- bite: e5af3e35-e315-410a-80ae-eefaac682a0c -->

Notice the pairs. P/F and F/P are inverses of each other. P/A and A/P are inverses. F/A and A/F are inverses. So if you know one, the other is 1 divided by it.

Also, $A/P = A/F + i$, which is a useful check. At 10% for 5 years, $A/P = 0.2638$ and $A/F = 0.1638$, and $0.1638 + 0.10 = 0.2638$.

> **Correction:** the 2019 material writes the capital recovery factor once with $(1-i)^n - 1$. It should be $(1+i)^n - 1$, as in the table.

Always say what the answer means. Your lecturer stressed that interpretation is the most important part. The six lecture examples now follow one at a time, formula first, each with its time line.

## Worked example 1: P/F, one future sum brought back today
<!-- bite: 7fe3a3c5-50a0-4a73-b8b1-ad1595e73725 -->

**Formula.** $P = F(P/F, i, n)$ where $(P/F, i, n) = \frac{1}{(1+i)^n}$: find the present sum, given the future sum.

**Knowns:** $F = ₦500{,}000$, $i = 10\%$, $n = 3$. **Want:** $P = ?$

**Put in the values:** $(P/F, 10\%, 3) = \frac{1}{1.1^3} = 0.7513148$, so $P = 500{,}000 \times 0.7513148 = \mathbf{₦375{,}657.40}$ (a table rounded to $0.7513$ gives ₦375,650). Meaning: ₦375,657 invested today grows to ₦500,000 in 3 years.

![Present worth of a single payment: 500,000 naira payable at the end of year 3 is worth 375,657 naira today at 10 percent, the P/F factor applied to one future amount](images/ee-06-pf.svg)

## Worked example 2: F/P, one present sum grown forward
<!-- bite: a961e671-9917-4e97-b46a-85dd0ef3df57 -->

**Formula.** $F = P(F/P, i, n)$ where $(F/P, i, n) = (1+i)^n$: find the future sum, given the present sum — the exact inverse of worked example 1.

**Knowns:** $P = ₦500{,}000$, $i = 8\%$, $n = 5$. **Want:** $F = ?$

**Put in the values:** $(F/P, 8\%, 5) = 1.08^5 = 1.46932808$, so $F = 500{,}000 \times 1.46932808 = \mathbf{₦734{,}664.04}$ (the rounded table factor $1.4693$ gives ₦734,650). Meaning: ₦500,000 today becomes ₦734,664 in 5 years at 8%.

![Future worth of a single payment: 500,000 naira invested today at 8 percent grows to 734,664 naira at the end of year 5, the F/P factor applied to one present amount](images/ee-06-fp.svg)

## Worked example 3: P/A, equal yearly savings valued today
<!-- bite: 0f7b96ca-e8b6-45b3-a7ce-23dd17c89515 -->

**Formula.** $P = A(P/A, i, n)$ where $(P/A, i, n) = \frac{(1+i)^n - 1}{i(1+i)^n}$: find the present sum, given a string of equal end-of-year amounts.

**Knowns:** $A = ₦200{,}000$ at the end of each of years 1 to 4, $i = 10\%$, $n = 4$. **Want:** $P = ?$

**Put in the values:** $(P/A, 10\%, 4) = 3.16986545$, so $P = 200{,}000 \times 3.16986545 = \mathbf{₦633{,}973.09}$ (the rounded table factor $3.1699$ gives ₦633,980). Meaning: 4 years of ₦200,000 savings are worth ₦633,973 today.

![Present worth of an annuity: savings of 200,000 naira at the end of each of years 1 to 4 are worth 633,973 naira today at 10 percent, the P/A factor applied to four equal yearly amounts](images/ee-06-pa.svg)

## Worked example 4: A/P, the yearly repayment on a loan
<!-- bite: 7427ac29-5ad2-4696-ab90-1688f68fc0f4 -->

**Formula.** $A = P(A/P, i, n)$ where $(A/P, i, n) = \frac{i(1+i)^n}{(1+i)^n - 1}$: find the equal yearly amount, given a present sum — the inverse of P/A.

**Knowns:** $P = ₦1{,}000{,}000$ borrowed today, $i = 10\%$, $n = 5$ end-of-year repayments. **Want:** $A = ?$

**Put in the values:** $(A/P, 10\%, 5) = 0.26379748$, so $A = 1{,}000{,}000 \times 0.26379748 = \mathbf{₦263{,}797.48}$ a year for 5 years (the rounded factor $0.2638$ gives ₦263,800). Meaning: five payments of ₦263,797 exactly repay the ₦1,000,000 plus interest on the declining balance — which is why the payments total more than the loan.

![Capital recovery on a loan: 1,000,000 naira borrowed today at 10 percent is repaid with five equal end-of-year payments of 263,797 naira, the A/P factor applied to one present amount](images/ee-06-ap.svg)

## Worked example 5: F/A, yearly deposits accumulated
<!-- bite: 119ab999-bb2a-4243-8279-c70c6486f24a -->

**Formula.** $F = A(F/A, i, n)$ where $(F/A, i, n) = \frac{(1+i)^n - 1}{i}$: find the future sum, given equal end-of-year deposits.

**Knowns:** $A = ₦100{,}000$ at the end of each of years 1 to 4, $i = 10\%$, $n = 4$. **Want:** $F = ?$

**Put in the values:** $(F/A, 10\%, 4) = 4.641$, so $F = 100{,}000 \times 4.641 = \mathbf{₦464{,}100}$. Meaning: ₦400,000 deposited becomes ₦464,100 — the extra ₦64,100 is interest earned on the deposits already banked.

![Future worth of an annuity: saving 100,000 naira at the end of each of years 1 to 4 at 10 percent accumulates to 464,100 naira at the end of year 4, the F/A factor applied to four equal deposits](images/ee-06-fa.svg)

## Worked example 6: A/F, saving up to a target
<!-- bite: aad21389-333c-464f-8327-0bd03c2c2cbf -->

**Formula.** $A = F(A/F, i, n)$ where $(A/F, i, n) = \frac{i}{(1+i)^n - 1}$: find the equal yearly deposit, given a future target — the inverse of F/A, and the sinking-fund factor.

**Knowns:** $F = ₦1{,}000{,}000$ needed at the end of year 5, $i = 10\%$, $n = 5$. **Want:** $A = ?$

**Put in the values:** $(A/F, 10\%, 5) = 0.16379748$, so $A = 1{,}000{,}000 \times 0.16379748 = \mathbf{₦163{,}797.48}$ a year (the rounded factor $0.1638$ gives ₦163,800). Meaning: five deposits of ₦163,797 grow to the ₦1,000,000 target. This is how a sinking fund or replacement reserve works.

![Sinking fund: to have 1,000,000 naira at the end of year 5 at 10 percent, save 163,797 naira at the end of each of years 1 to 5; the deposits are drawn downward and the 1,000,000 target upward at year 5, the A/F factor applied to one future amount](images/ee-06-af.svg)

## Worked example 7: deposits at the start of each year, the slip case
<!-- bite: 2e668161-90d9-4a62-816b-b761fd66a8c7 -->

**Formula.** The factors assume payments at the **end** of each period. A payment at the start earns one extra year of interest, so: $\text{start-of-period } F = \text{ordinary } F \times (1+i)$.

**Knowns:** deposit ₦50,000 at the **start** of each year for 4 years (times $0$, $1$, $2$ and $3$) at $i = 10\%$. **Want:** the amount at the end of year 4 $=?$

## Worked example 7 continued: shifting one year earlier
<!-- bite: 3241201f-bbd7-4966-b0de-9231b3f035f3 -->

**Put in the values:** as end-of-year deposits the total would be $50{,}000 \times (F/A, 10\%, 4) = 50{,}000 \times 4.641 = ₦232{,}050$. Shifting every deposit one year earlier multiplies by $1.10$: $232{,}050 \times 1.10 = \mathbf{₦255{,}255}$. Using F/A unshifted here understates the answer by exactly one year of interest on the whole fund — the most common timing slip with these factors.

![Payments at the start of each year: depositing 50,000 naira at the starts of years 1 to 4, shown at years 0 to 3, at 10 percent is worth 255,255 naira at the end of year 4, which is the ordinary end-of-year total of 232,050 multiplied by 1.1 because every deposit earns one extra year of interest](images/ee-06-beginning.svg)

## When to use each one
<!-- bite: 1cb9edd3-5333-4b40-affc-a844db38e94e -->

- **P/A and A/P** go together when you work with loans, mortgage payments, installments, lease payments, subscriptions or yearly maintenance fees. Engineers use annuities to compare projects that have yearly costs.
- **F/A and A/F** are for saving up to a future cost: replacement funds, reserve funds, sinking funds.
- **P/F and F/P** are for single amounts.

A quick way to pick: ask "what do I have, and what do I want?" Have a loan today and want the yearly payment? That's A given P, so A/P.

## Common pitfalls
<!-- bite: 64855d30-5378-4f85-8b97-c047c3c84924 -->

1. **Using P/F for an annuity.** A string of equal payments needs P/A. The 2019 material makes this slip once in its notation.
2. **Putting the first payment at time 0.** The A in these factors starts at the end of period 1. If a payment is at time 0, handle it separately.
3. **Stopping at the number.** Say what it means: "₦375,657 invested today grows to ₦500,000 in 3 years."

## Common pitfalls continued
<!-- bite: 092a0d12-15a6-44d9-8e60-9745b3032bfc -->

4. **Reading a factor backwards.** $P/F$ and $F/P$ are reciprocals: multiplying by $0.7513$ when you needed $1.331$ (worked examples 1 and 2 at one rate) moves money the wrong way through time with great confidence.
5. **Reaching for A/P when you need A/F.** Repaying a loan today is capital recovery (A/P); saving up to a future target is a sinking fund (A/F). The check $A/P = A/F + i$ separates them: A/P is always the bigger factor, by exactly $i$.
6. **Mixing rounded table factors mid-calculation.** ₦633,980 from a rounded $3.1699$ and ₦633,973 from the exact formula are the same answer wearing different rounding. Pick exact or table, say which, and stay with it inside one question.

These six factors handle payments that stay the same every year. But maintenance usually rises as a machine gets older. The next lesson handles costs that grow by the same amount each year.

## Limits: what six factors assume
<!-- bite: a3e2d92b-7856-4413-ac12-e7ac92608b2b -->

- **Equal payments, end of period, constant rate.** Every factor in the table assumes the payment $A$ never changes, lands at the end of each period, and the rate $i$ never moves. Worked example 7 shows the first assumption breaking; lesson 07 handles payments that grow; lesson 08 handles rates that compound more often than yearly.
- **One period means one period.** The $i$ in a factor must be the rate for the same period the payments arrive in. Lesson 08 converts when they disagree.
- **A factor is a sum in disguise.** Behind every P/A is the five-payment addition of lesson 05. When a payment lands at time 0, or two different amounts share a year, put the disguise aside and move each flow on its own.

## Check your understanding
<!-- bite: 1094ed77-59d2-4015-8a8b-a14e813237db -->

Try each one before you open the answer.

1. <!-- q: mcq id="4cf9ef9d" -->
   A company must replace a facility in 15 years and wants to put away an equal amount at the end of each year to pay for it. Which factor gives the yearly amount?

   - [ ] P/A
   - [ ] A/P
   - [x] A/F
   - [ ] F/P

   <details><summary>Answer</summary>

   A/F, the sinking fund factor: an equal yearly amount (A) needed to reach a future sum (F).

   </details>

2. <!-- q: exact id="47e4878d" answer="190655.42" sigfigs="4" tolerance="30" -->
   What is ₦300,000 payable in 4 years worth today, at 12% compounded annually? Give your answer in naira.

   <details><summary>Answer</summary>

   P/F = 1/1.12^4 = 0.6355, so P = 300,000 × 0.6355 ≈ ₦190,655. Meaning: about ₦190,655 invested today at 12% grows to ₦300,000 in 4 years.

   </details>

3. <!-- q: exact id="2bc31109" answer="554819.46" sigfigs="4" tolerance="60" -->
   A firm borrows ₦2,000,000 at 12%, to be repaid in 5 equal end-of-year payments. What is each payment, in naira?

   <details><summary>Answer</summary>

   A/P at 12% for 5 years = 0.12(1.12)^5 / [(1.12)^5 − 1] = 0.2774. A = 2,000,000 × 0.2774 ≈ ₦554,819 a year.

   </details>

4. <!-- q: exact id="75bea45a" answer="366796.45" sigfigs="4" tolerance="30" -->
   You save ₦50,000 at the end of every year for 6 years at 8% compounded annually. How much do you have at the end of year 6, in naira?

   <details><summary>Answer</summary>

   F/A at 8% for 6 years = (1.08^6 − 1)/0.08 = 7.3359. F = 50,000 × 7.3359 ≈ ₦366,796.

   </details>

5. <!-- q: exact id="f4cae847" answer="0.1638" sigfigs="3" -->
   At 10% for 5 years, the capital recovery factor A/P is 0.2638. Use the relationship between A/P and A/F to find the sinking fund factor A/F.

   <details><summary>Answer</summary>

   A/P = A/F + i, so A/F = 0.2638 − 0.10 = 0.1638.

   </details>

6. <!-- q: gap id="e4740875" answers="P/A;F/A;F/P" -->
   Fill in the gaps with the inverse of each factor. A/P is the inverse of ___. A/F is the inverse of ___. P/F is the inverse of ___.

   <details><summary>Answer</summary>

   A/P and P/A, A/F and F/A, P/F and F/P.

   </details>

## Check your understanding: worked problems
<!-- bite: 96becd15-74f9-4427-85d8-21e61bf8f5cf -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="f8ba83d7" answer="504990.78" sigfigs="4" tolerance="30" -->
   What does ₦400,000 grow to at 6% compounded annually in 4 years, in naira?

   <details><summary>Answer</summary>

   $F = P(F/P, 6\%, 4) = 400{,}000 \times 1.26247696 \approx \mathbf{₦504{,}991}$.

   </details>

2. <!-- q: exact id="6a8df6ba" answer="336443.89" sigfigs="4" tolerance="30" -->
   A project saves ₦75,000 at the end of each year for 6 years. At 9%, what are the savings worth today, in naira?

   <details><summary>Answer</summary>

   $P = A(P/A, 9\%, 6) = 75{,}000 \times 4.48591859 \approx \mathbf{₦336{,}444}$. Meaning: six ₦75,000 savings are worth ₦336,444 today.

   </details>

3. <!-- q: exact id="73228254" answer="106335.83" sigfigs="4" tolerance="10" -->
   A firm needs ₦800,000 at the end of year 6 for a replacement. At 9%, how much must it deposit at the end of every year, in naira?

   <details><summary>Answer</summary>

   $A = F(A/F, 9\%, 6) = 800{,}000 \times 0.13291979 \approx \mathbf{₦106{,}336}$ a year — the sinking-fund factor, because a future target is given and the yearly deposit is wanted.

   </details>

4. <!-- q: exact id="0512e568" answer="463002.99" sigfigs="4" tolerance="30" -->
   A firm borrows ₦1,500,000 at 9%, to be repaid in 4 equal end-of-year payments. What is each payment, in naira?

   <details><summary>Answer</summary>

   $A = P(A/P, 9\%, 4) = 1{,}500{,}000 \times 0.30866868 \approx \mathbf{₦463{,}003}$ a year.

   </details>

## Before moving on
<!-- bite: 92610006-20c4-43bb-8768-8a1c92e0d1a4 -->

You can write factor notation, pick the right factor for a problem, and interpret the answer. **Next:** [[engineering-economics/07-interest-factors-2|Interest Factors 2]]: gradient series, and the practical side of using factors.

## Related
<!-- bite: 20f87f53-8a22-474e-8169-4c85e378fc54 -->

- Previous: [[engineering-economics/05-time-value-of-money-2|05 — Time Value of Money 2]] — compounding and equivalence, the sums these factors shorten.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: bdf425b6-78d8-4469-b47c-c59d4e91ad9e -->

**Level:** Beginner. **Covers:** factor notation, the six factors and their formulas, the inverse pairs and the $A/P = A/F + i$ check, and the lecture's six worked examples rebuilt as seven formula-first examples (one per factor, each pictured on a time line, plus a start-of-period deposits slip case), with pitfalls extended to six, a limits bite, and a worked-problems quiz.

**Where it sits:** lesson 06 of 38, part 1 of 2 on interest factors.

**Source:** the author's own GEG 501 note, section 4 (lecture 4), with corrections from section 15 of the note.
