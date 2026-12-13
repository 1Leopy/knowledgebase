---
id: 34f83494-722a-499e-a7a8-cb3d2da11eb7
---

# Time Value of Money 2: Simple Interest, Compound Interest and Equivalence

Is ₦5,000 paid in yearly pieces really the same as ₦5,000 today? Simple and compound interest are the two ways of working out how money grows over time, and equivalence uses them to compare sums paid at different times.

## Before you start
<!-- bite: 08720254-6840-4346-ba49-eb5e24ff81e7 -->

You should know present value, future value, discounting and compounding from [[engineering-economics/04-time-value-of-money-1|Time Value of Money 1]].

After this lesson you will be able to:

1. calculate simple interest and the amount it grows to;
2. calculate a future value and a present value with compound interest;
3. explain economic equivalence, and use it to compare two payment plans.

## What simple and compound interest are
<!-- bite: b2aa73c1-986b-4ea2-a14f-eeac153d9b63 -->

Remember that interest is the rent paid for using someone's money? The question now is what the rent is charged *on*.

- With **simple interest**, it is charged on the original sum only.
- With **compound interest**, it is charged on the original sum and on the interest already earned.

That small difference grows big over many years. We do simple interest first because it's easier, then compound interest, which is the one engineers actually use.

## Think of it like this
<!-- bite: 375541e1-f576-411d-a03f-60e968fff268 -->

You lend a friend ₦10,000 and agree he pays you ₦1,000 for the use of it, every year, worked out on the original ₦10,000 each time. That is simple interest: the rent never grows, however long the loan runs. Compound interest is the stricter friend who says: this year's ₦1,000 of interest stays in the pot, so next year you pay rent on ₦11,000. Over two years the difference is small; over twenty it is most of the money.

**Where the analogy stops working.** Real lenders do not stay friendly: interest is usually added to the balance, which is compounding, and simple interest survives mainly in short, old-fashioned arrangements. Engineers use compound interest for almost everything, which is why the rest of this lesson is about it.

## Terms used in interest
<!-- bite: 33f91507-682c-4c7e-8cae-cf8e6237f257 -->

1. **Principal ($P$)**: This is the original sum of money at the start, before any interest.
2. **Interest ($I$)**: This is the rent paid for using money, worked out from the principal, the rate and the time.
3. **Interest rate ($i$)**: This is the rate charged per period, written as a decimal in calculations — $8\%$ becomes $0.08$.
4. **Periods ($n$)**: This is the number of interest periods, such as years.
5. **Future value ($F$)**: This is what a present sum grows to after $n$ periods of interest.
6. **Equivalence**: This means two cash flows at different times have the same value once both are converted to one common time, at a stated interest rate.

## Simple interest
<!-- bite: 04ab67d3-1214-4ccf-a0c2-862b499065ef -->

Interest is worked out on the original principal only. The interest is the principal times the rate times the number of periods, and the amount at the end is the principal plus that interest:

$$I = P \times i \times n \qquad F = P(1 + in)$$

P is the principal, i the rate per period, n the number of periods.

**Worked example 1: simple interest, plain case.** **Formula:** $I = P \times i \times n$ and $F = P(1 + in)$. **Knowns:** $P = ₦200{,}000$, $i = 5\% = 0.05$, $n = 4$. **Want:** $I = ?$ and $F = ?$

**Put in the values:** $I = 200{,}000 \times 0.05 \times 4 = \mathbf{₦40{,}000}$, so $F = P + I = 200{,}000 + 40{,}000 = \mathbf{₦240{,}000}$. Each year adds the same ₦10,000, because the interest is worked out on the original ₦200,000 every year.

Simple interest is rarely used in engineering economics because real investments do not behave this way. For example, bonds pay more than keeping money in the bank, so people do not leave money idle.

## Seeing simple interest
<!-- bite: cf88791c-87ef-4a7b-baa8-c850e67bcaa4 -->

![Simple interest stack for 100,000 naira at 10 percent simple for 5 years: the 100,000 naira principal plus five equal years of 10,000 naira interest, totalling 150,000 naira, interest always worked out on the original principal](images/ee-lonely05-simple.svg)

Five identical interest layers — that sameness is simple interest: each year's ₦10,000 is worked out on the original ₦100,000 only.

## Compound interest
<!-- bite: 55aab284-f6bd-4bfa-a1dc-d0b9634d87dd -->

Interest is earned on the principal **and** on interest already earned. This is how money grows in reality, so almost every analysis uses it. It is used for loans, mortgages, equipment leasing, and for how savings and costs grow.

Each year the amount is multiplied by (1 + i). After n years it has been multiplied n times. Going the other way, you divide:

$$F = P(1+i)^n \qquad P = \frac{F}{(1+i)^n}$$

## Seeing compound interest
<!-- bite: 4f55204d-0849-412e-bb37-de38854072e9 -->

![Compound growth of a fresh single sum: 200,000 naira invested today at 9 percent compounded annually grows to 259,006 naira at the end of year 3, each year multiplying the whole balance including interest already earned](images/ee-lonely05-compound.svg)

The two formulas above are this diagram read both ways: forward multiplies by $(1+i)^n$ each year, backward divides by it.

## Compound interest examples
<!-- bite: 8409f0d1-e5da-47f4-bd60-1d6760bac9ba -->

- ₦500,000 at 8% for 5 years: F = 500,000 × (1.08)^5 = ₦734,664.04.
- $100 at 9% for 2 years: F = 100 × (1.09)^2 = $118.81, so the interest earned is $18.81 (simple interest would give only $18).
- A loan of ₦1,000,000 at 10% for 5 years: if nothing is repaid until the end, you owe $1{,}000{,}000 \times 1.1^5 =$ ₦1,610,510.

Look at the $100 example. The extra 81 cents is interest earned on the first year's interest. Over 2 years it's small, but over 20 years it's most of the money.

## Worked example 2: growing a single sum forward
<!-- bite: 5bd1f34f-876e-46e3-905d-9d816aa4a8c4 -->

**Formula.** $F = P(1+i)^n$: each year the amount is multiplied by $(1+i)$, $n$ times.

**Knowns:** $P = ₦250{,}000$, $i = 9\% = 0.09$, $n = 4$. **Want:** $F = ?$

**Put in the values:** $F = 250{,}000 \times (1.09)^4 = 250{,}000 \times 1.41158161 = \mathbf{₦352{,}895.40}$.

![Single-payment future worth: 250,000 naira invested today at 9 percent compounded annually grows to 352,895 naira at the end of year 4, shown as a downward investment arrow at year 0 and an upward amount arrow at year 4](images/ee-05-future-worth.svg)

The growth earns ₦102,895.40 of interest, of which the part earned on earlier interest is the slip case in worked example 4.

## Worked example 3: bringing a future sum back today
<!-- bite: d7890034-5d49-4d1b-8439-55182764fab0 -->

**Formula.** The same growth run backwards: $P = \frac{F}{(1+i)^n}$.

**Knowns:** $F = ₦360{,}000$ receivable in $n = 3$ years, $i = 12\% = 0.12$. **Want:** $P = ?$

**Put in the values:** $P = \frac{360{,}000}{(1.12)^3} = \frac{360{,}000}{1.404928} = \mathbf{₦256{,}240.89}$.

![Single-payment present worth: 360,000 naira receivable at the end of year 3 is worth 256,241 naira today at 12 percent compounded annually, shown as an upward arrow of 360,000 at year 3 with its present worth marked at year 0](images/ee-05-present-worth.svg)

Meaning: ₦256,240.89 invested today at 12% grows to exactly ₦360,000 in 3 years — forward and backward are the same multiplication, undone.

## Worked example 4: the extra interest compounding earns
<!-- bite: 825a6223-4449-4c37-b7e5-07c3677d287d -->

**Formula.** Compare $F = P(1+i)^n$ with $F = P(1+in)$ on the same money, then subtract the interests.

**Knowns:** $P = ₦80{,}000$, $i = 10\%$, $n = 3$. **Want:** compound interest minus simple interest $= ?$

## Worked example 4 continued: subtracting the interests
<!-- bite: 51acbbbb-3486-41f1-bfa6-69fc7fa9788c -->

**Put in the values:** compound $F = 80{,}000 \times 1.1^3 = ₦106{,}480$, so compound interest is $106{,}480 - 80{,}000 = ₦26{,}480$. Simple interest is $80{,}000 \times 0.10 \times 3 = ₦24{,}000$. The difference is $26{,}480 - 24{,}000 = \mathbf{₦2{,}480}$ — interest earned on interest, which simple interest never earns.

![Growth of 100,000 naira at 10 percent over 5 years under simple interest, a straight line reaching 150,000, and compound interest, a curve reaching 161,051 naira; the two lines agree at year 0 and at year 1, then compound pulls ahead because interest earns interest](images/ee-05-growth-compare.svg)

The picture uses ₦100,000 at 10% so the bend is easy to see: the lines part company after year 1, and the gap between them is exactly this extra interest.

## Economic equivalence
<!-- bite: e6e4cda3-8441-4942-a386-f8f288823241 -->

Cash flows at different times are equivalent if they have the same value once converted to a common time. For example, ₦100k today may be equivalent to ₦140k in 4 years, depending on the interest rate. Equivalence depends on the interest rate.

How you use it to compare two plans:

1. Convert plan 1 to one value at one point in time.
2. Convert plan 2 to one value at the same point, with the same interest rate.
3. Compare the two values.

## Example: two payment plans
<!-- bite: 5b0da66e-e928-40b7-a685-b2ee58203e4b -->

**Worked example 5: two plans, equal totals, different values (slides).** Plan 1 pays ₦1,000 a year for 5 years (total 5,000). Plan 2 pays ₦5,000 now (total 5,000).

**Formula.** Bring Plan 1 to today one payment at a time: $P = \sum_t \frac{1{,}000}{(1+i)^t}$, with $i = 10\%$.

**Knowns:** five payments of ₦1,000 at the ends of years 1 to 5; one payment of ₦5,000 at time 0. **Want:** Plan 1's present value $=?$, to compare with ₦5,000.

## Worked example 5 continued: adding the five present values
<!-- bite: 7940109f-3efc-44c0-9516-6bb8778edd3d -->

**Put in the values:**

| Payment | Present value |
| --- | --- |
| Year 1 | $1{,}000 / 1.1 = 909.09$ |
| Year 2 | $1{,}000 / 1.1^2 = 826.45$ |
| Year 3 | $1{,}000 / 1.1^3 = 751.31$ |
| Year 4 | $1{,}000 / 1.1^4 = 683.01$ |
| Year 5 | $1{,}000 / 1.1^5 = 620.92$ |

Plan 1's present value is $909.09 + 826.45 + 751.31 + 683.01 + 620.92 = \mathbf{₦3{,}790.79}$, against Plan 2's ₦5,000 today — so Plan 2 is better, even though the totals are equal.

Where did the textbook's 3.791 come from? It is that same sum packed into one number: $3{,}790.79 \div 1{,}000$. Working the five payments out every time is slow, so engineers pack the whole string into a single **factor**. That is exactly what the next lesson is about.

## Seeing worked example 5
<!-- bite: 2abfbf47-4e1e-4b9c-bcf6-db51f622e2fc -->

![Two payment plans at 10 percent on the same naira scale: plan A pays 1,000 naira at the end of each of years 1 to 5, five small upward arrows totalling 5,000, while plan B pays 5,000 naira now at year 0; brought back to today, plan A is worth 3,791 naira, so plan B is worth more even though both plans pay 5,000 in total](images/ee-05-equivalence-plans.svg)

Drawn to one scale, Plan A's five arrows are each a fifth of Plan B's single arrow — and discounted, they are worth even less than that fifth each.

## Common pitfalls
<!-- bite: 931b35c3-39c2-4f81-b1c6-35190f8a036a -->

1. **Using simple interest when the question says compounded.** "Compounded annually" means F = P(1 + i)^n.
2. **Comparing totals instead of values.** Plan 1 and plan 2 both total ₦5,000, but they are not worth the same. Always convert to one time first.
3. **Forgetting the interest rate.** Two sums are only equivalent at a stated rate. Change the rate and they stop being equivalent.

## Common pitfalls continued
<!-- bite: 32d4e519-5502-47c7-95c2-4ddaedc73f36 -->

4. **Feeding the percent in as 8 instead of 0.08.** $(1 + 8)^n$ is not 8% growth; it is ninefold growth. Always convert $i$ and $r$ to decimals before they touch a formula.
5. **Counting periods from the wrong year.** ₦1,000 at the end of year 5 is discounted over $n = 5$ periods, not 4 and not 6. Count the arrows back to time 0.
6. **Comparing equivalence at two different rates or two different times.** Equivalence is always "at this rate, at this time". Change either and the answer is a different question.

## Limits: what simple-versus-compound leaves out
<!-- bite: 3623999c-ca86-4162-a92f-e614d302ae6b -->

- **Both formulas assume the rate never changes and nothing is taken out.** Real accounts credit and debit along the way; the irregular cash flows behind lessons 11 to 13 need each flow moved separately, as worked example 5 does payment by payment.
- **The five-payment sum here is done by hand on purpose.** From the next lesson, strings of equal payments collapse into one factor — but the factor is only the sum in disguise, and an annuity that starts at time 0 (lesson 06) breaks the disguise.
- **Equivalence is not fairness.** Two plans can be equivalent at 10% and the "worse" one can still be the safer, simpler or more honest choice. The number answers one question: what is it worth, at this rate, today?

## Check your understanding
<!-- bite: 01573908-b3a3-41a0-8c3e-12fc7ccd9a89 -->

Try each one before you open the answer.

1. <!-- q: exact id="8ca86501" answer="27000" accept="27,000" -->
   ₦150,000 is invested at 6% simple interest for 3 years. How much interest is earned, in naira?

   <details><summary>Answer</summary>

   I = P × i × n = 150,000 × 0.06 × 3 = ₦27,000.

   </details>

2. <!-- q: exact id="1a457f0e" answer="280985.6" sigfigs="5" tolerance="1" -->
   ₦200,000 is invested at 12% compounded annually for 3 years. What does it grow to, in naira?

   <details><summary>Answer</summary>

   F = 200,000 × (1.12)^3 = 200,000 × 1.404928 = ₦280,985.60.

   </details>

3. <!-- q: exact id="39f5a41d" answer="500" -->
   ₦50,000 is invested at 10% for 2 years. How much more interest does compound interest earn than simple interest, in naira?

   <details><summary>Answer</summary>

   Compound: 50,000 × 1.1² − 50,000 = 60,500 − 50,000 = 10,500. Simple: 50,000 × 0.1 × 2 = 10,000. The difference is ₦500, which is the interest earned on the first year's ₦5,000 of interest.

   </details>

4. <!-- q: exact id="cc6cb019" answer="661157.02" sigfigs="5" tolerance="1" -->
   You will receive ₦800,000 in 2 years. At 10% compounded annually, what is it worth today, in naira?

   <details><summary>Answer</summary>

   P = F/(1 + i)^n = 800,000 / 1.1² = 800,000 / 1.21 = ₦661,157.02.

   </details>

5. <!-- q: mcq id="f1aacb5a" -->
   At 10%, the present value of ₦2,000 a year for 3 years is ₦4,973.70. Plan A pays ₦2,000 a year for 3 years. Plan B pays ₦5,000 now. Which plan is worth more to the person receiving it?

   - [ ] Plan A, because it pays ₦6,000 in total
   - [x] Plan B, because ₦5,000 now is more than Plan A's present value of ₦4,973.70
   - [ ] They are equivalent, because both are about ₦5,000

   <details><summary>Answer</summary>

   Plan B. Compare values at one time, not totals. At time 0 Plan A is worth ₦4,973.70 and Plan B is worth ₦5,000.

   </details>

6. <!-- q: open id="73445924" -->
   Why is compound interest used almost everywhere in engineering economics instead of simple interest?

   <details><summary>Answer</summary>

   Because compound interest is how money really grows: interest is earned on the principal and on the interest already earned. Real investments don't behave like simple interest, because people don't leave earned interest idle; they reinvest it (for example in bonds, which pay more than a bank account). Loans, mortgages, leasing, savings and growing costs all follow compound interest.

   </details>

## Check your understanding: worked problems
<!-- bite: 9192ef9f-4c1a-48c5-87b0-922b6a98d596 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="045b7394" answer="330763.43" sigfigs="4" tolerance="5" -->
   You will receive ₦450,000 in 4 years. At 8% compounded annually, what is it worth today, in naira?

   <details><summary>Answer</summary>

   $P = \frac{F}{(1+i)^n} = \frac{450{,}000}{1.08^4} = \frac{450{,}000}{1.36048896} \approx \mathbf{₦330{,}763}$.

   </details>

2. <!-- q: exact id="27245262" answer="91878.23" sigfigs="4" tolerance="5" -->
   ₦75,000 is invested at 7% compounded annually for 3 years. What does it grow to, in naira?

   <details><summary>Answer</summary>

   $F = P(1+i)^n = 75{,}000 \times 1.07^3 = 75{,}000 \times 1.225043 \approx \mathbf{₦91{,}878}$.

   </details>

3. <!-- q: exact id="f893441a" answer="7260" -->
   ₦60,000 is invested at 10% compounded annually. How much interest is earned in year 3 alone, in naira?

   <details><summary>Answer</summary>

   The balance entering year 3 is $60{,}000 \times 1.1^2 = ₦72{,}600$, so year-3 interest is $0.10 \times 72{,}600 = \mathbf{₦7{,}260}$ — more than the ₦6,000 a simple-interest year on the original ₦60,000 would pay, because year 3 earns interest on two years of earlier interest as well.

   </details>

4. <!-- q: mcq id="6a8df6ba" -->
   At 10%, Plan A pays ₦3,000 a year for 3 years (present value ₦7,460.56) and Plan B pays ₦7,400 now. Which plan is worth more today to the person receiving it?

   - [x] Plan A, because its present value ₦7,460.56 is more than ₦7,400
   - [ ] Plan B, because its present value is ₦7,400 with no waiting
   - [ ] They are equivalent, because ₦7,400 and ₦7,460.56 are about the same

   <details><summary>Answer</summary>

   Plan A. Equivalence is judged at one time and one rate: at time 0, Plan A is worth ₦7,460.56 and Plan B ₦7,400, so A is worth more — by ₦60.56, not by the ₦1,600 gap between the undiscounted totals.

   </details>

## Before moving on
<!-- bite: c79b880c-c431-44f5-a007-712775311b81 -->

You can work out simple and compound interest, move a sum forward and back in time, and compare two plans by converting them to one time. **Next:** [[engineering-economics/06-interest-factors-1|Interest Factors 1]]: the six factors that do these conversions in one step.

## Related
<!-- bite: 99f97407-80da-4457-9455-42ea5a478080 -->

- Previous: [[engineering-economics/04-time-value-of-money-1|04 — Time Value of Money 1]] — why money at different times cannot be added directly.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: dbb564ae-eb77-4e53-b94a-af9f02ba9f28 -->

**Level:** Beginner. **Covers:** simple interest, compound interest and economic equivalence in five formula-first worked examples (simple interest, a single sum grown forward, a future sum brought back today, the extra interest compounding earns, and the slides' two-plan equivalence sum payment by payment), each pictured, with pitfalls extended to six, a limits bite, and a worked-problems quiz.

**Where it sits:** lesson 05 of 38, part 2 of 2 on the time value of money.

**Source:** the author's own GEG 501 note, section 3.
