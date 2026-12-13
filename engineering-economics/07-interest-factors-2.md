---
id: 8a521a85-fcab-4fb7-87bc-fc4d88628a73
---

# Interest Factors 2: Gradient Series and Using the Factors

What if every year's bill is exactly ₦10,000 more than the year before? A gradient series is a cash flow that grows by the same amount every period, like a maintenance bill that rises ₦10,000 a year as a machine ages.

## Before you start
<!-- bite: 55417c12-3285-4ed0-bb12-f599357e9c8b -->

You should know the six factors, especially P/A, from [[engineering-economics/06-interest-factors-1|Interest Factors 1]].

After this lesson you will be able to:

1. recognise a gradient series and find its G;
2. convert a gradient into an equal yearly amount with A/G, and into a present value with P/G;
3. use tables, calculators and spreadsheets for factors, combine factors, and handle payments at the start of a period.

## What a gradient series is
<!-- bite: e792fa27-ea64-4ddb-9421-469fee777b3d -->

The six factors in the last lesson all assume the payment A is the same every year. Real costs often aren't. A generator's maintenance might be ₦50,000 in year 1, ₦60,000 in year 2, ₦70,000 in year 3, because old machines need more care.

In a gradient series the cash flow **increases by a constant amount G every period**, starting from the second year (for example maintenance cost rising ₦10k, ₦20k, ₦30k, so G = ₦10k). It suits rising maintenance, labour or utility cost.

So a rising cost is split into two parts: a **base amount** that stays the same every year (₦50,000 here), plus the **gradient** that starts at zero in year 1 and grows by G each year after.

## Think of it like this
<!-- bite: d13abca6-9069-42cd-908c-23fcf90514f6 -->

Climb a staircase one step at a time: every step up is the same height above the one before, never a jump, never two steps at once. A gradient series is that staircase made of money. The first step — year 1 — sits at ground level with no gradient part at all; each later year stands exactly $G$ higher than the year before it.

**Where the analogy stops working.** Staircase steps only go up, but a gradient can also run downhill: a cost that falls by the same amount every year is a negative gradient, and the same factors handle it with a minus sign (worked example 5). Real maintenance, sadly, rarely takes the downhill option unprompted.

## Terms used in gradient series
<!-- bite: 08fb15d6-aaaa-4b87-bb95-0664f6a9b66b -->

1. **Gradient ($G$)**: This is the constant amount the cash flow increases by every period, starting from the second year. A rise of ₦10,000 a year means $G = ₦10{,}000$.
2. **Base amount**: This is the part that stays the same every year, equal to the year-1 amount. It is handled as an ordinary annuity from lesson 06.
3. **Gradient factor $A/G$**: This converts the gradient $G$ alone into an equal yearly amount: multiply $G$ by $(A/G, i, n)$, then add the base.
4. **Gradient factor $P/G$**: This converts the gradient $G$ alone into a present value: multiply $G$ by $(P/G, i, n)$, then add the base's present value.

## The gradient factors
<!-- bite: 45ae5e93-fecf-4207-8c6d-a5b1429b710d -->

There are two gradient factors. A/G turns the gradient into an equal yearly amount, and P/G turns it into a present value:

$$(A/G, i, n) = \frac{1}{i} - \frac{n}{(1+i)^n - 1} \qquad (P/G, i, n) = \frac{(1+i)^n - 1 - ni}{i^2 (1+i)^n}$$

If there is also a base amount, handle it as an ordinary annuity and add the gradient part:

- $\text{equal yearly amount} = \text{base} + G \times (A/G, i, n)$;
- $\text{present value} = \text{base} \times (P/A, i, n) + G \times (P/G, i, n)$.

## Worked example 1: spotting the base and the gradient
<!-- bite: 03e626e8-9a54-4c88-b189-ae325aa3c353 -->

**Formula.** Year $t$ amount $=$ base $+\ (t-1)G$: in year 1 the gradient part is $0 \times G$, in year 2 it is $G$, in year 3 it is $2G$.

**Knowns:** a cost is ₦34,000 in year 1 and rises by the same amount every year for 4 years. **Want:** the base $=?$, $G = ?$, and the year-4 amount $=?$

**Put in the values:** the base is the year-1 amount, ₦34,000. The yearly rise is given as the same ₦6,000, so $G = \mathbf{₦6{,}000}$. Year 4 is $34{,}000 + 3 \times 6{,}000 = \mathbf{₦52{,}000}$ — the amounts run 34,000, 40,000, 46,000, 52,000.

![A cost of 34,000 naira in year 1 rising by 6,000 naira a year: yearly amounts of 34,000, 40,000, 46,000 and 52,000 naira over 4 years, so the base amount is 34,000 naira and the gradient G is 6,000 naira](images/ee-07-identify.svg)

## Worked example 2: A/G turns rising bills into a flat yearly amount
<!-- bite: 5fd176f1-b4ae-484c-b67b-612091fe18ea -->

A generator's maintenance is ₦50,000 in year 1 and rises by ₦10,000 every year for 5 years (50k, 60k, 70k, 80k, 90k). The interest rate is 10%.

**Formula.** $\text{equal yearly amount} = \text{base} + G \times (A/G, i, n)$.

**Knowns:** base ₦50,000, $G = ₦10{,}000$, $i = 10\%$, $n = 5$, $(A/G, 10\%, 5) = 1.8101$. **Want:** the equal yearly amount $=?$

## Worked example 2 continued: the flat amount
<!-- bite: 59e7b67e-4c72-444c-b29c-c15db1cfa3ba -->

**Put in the values:** $50{,}000 + 10{,}000 \times 1.8101 = \mathbf{₦68{,}101}$ a year. Meaning: paying the rising bills is the same, at 10%, as paying a flat ₦68,101 every year — the dashed line across the staircase below.

![A rising maintenance cost split into a flat base of 50,000 naira every year, in blue, plus a gradient of 0, 10,000, 20,000, 30,000 and 40,000 naira in orange: the yearly totals are 50,000, 60,000, 70,000, 80,000 and 90,000 naira, and the dashed line at 68,101 naira is the equal yearly amount with the same worth at 10 percent](images/ee-07-gradient-split.svg)

## Worked example 3: P/G values the same rising bills today
<!-- bite: 68d7338f-4b1f-4810-8a8e-c9a2a1eb3529 -->

**Formula.** $\text{present value} = \text{base} \times (P/A, i, n) + G \times (P/G, i, n)$.

**Knowns:** the same generator bills as worked example 2: base ₦50,000, $G = ₦10{,}000$, $i = 10\%$, $n = 5$, $(P/A, 10\%, 5) = 3.7908$, $(P/G, 10\%, 5) = 6.8618$. **Want:** present value $=?$

## Worked example 3 continued: adding base and gradient parts
<!-- bite: 323b919a-079c-4bd7-839c-1f2c485b9d60 -->

**Put in the values:** $50{,}000 \times 3.7908 + 10{,}000 \times 6.8618 = 189{,}539 + 68{,}618 = \mathbf{₦258{,}157}$. Meaning: setting aside ₦258,157 today pays exactly those five rising bills. Adding up the five bills one by one with P/F gives the same ₦258,157, which is a good check. This is the method you need for the practice booklet's bridge question, where fuel savings rise by a fixed amount each year.

![Present worth of the rising maintenance bills: payments of 50,000, 60,000, 70,000, 80,000 and 90,000 naira at the ends of years 1 to 5 are worth 258,157 naira today at 10 percent, found as the base annuity plus the gradient part](images/ee-07-gradient-present.svg)

## Worked example 4: a pure gradient with no base at all
<!-- bite: e4d9fed9-cc5a-44bc-8cc3-93870ff94faa -->

**Formula.** With no base, present value is just the gradient part: $P = G \times (P/G, i, n)$.

**Knowns:** a cost is ₦0 in year 1, then rises by $G = ₦8{,}000$ a year: 0, 8,000, 16,000, 24,000, 32,000 over 5 years, at $i = 10\%$, $(P/G, 10\%, 5) = 6.8618$. **Want:** $P = ?$

**Put in the values:** $P = 8{,}000 \times 6.8618 = \mathbf{₦54{,}894.41}$. The slip this case catches is inventing a base: the year-1 amount here is $0$, so there is no ordinary annuity to add — P/G alone carries the whole series.

![A pure gradient series with no base amount: nothing in year 1, then 8,000, 16,000, 24,000 and 32,000 naira in years 2 to 5, worth 54,894 naira today at 10 percent](images/ee-07-gradient-pure.svg)

## Worked example 5: a falling gradient, the downhill case
<!-- bite: 11667bf8-021e-44ab-b0e0-5d2b766ca6be -->

**Formula.** The same split with a negative gradient: year $t$ amount $=$ base $+\ (t-1)G$ with $G < 0$, and $\text{equal yearly amount} = \text{base} + G \times (A/G, i, n)$.

**Knowns:** a cost starts at ₦90,000 in year 1 and **falls** by ₦10,000 a year for 5 years (90k, 80k, 70k, 60k, 50k), at $i = 10\%$, $(A/G, 10\%, 5) = 1.8101$. **Want:** the equal yearly amount $=?$

## Worked example 5 continued: the negative gradient
<!-- bite: 6ce80e8e-8714-45bb-b4d1-53964b224054 -->

**Put in the values:** base $= ₦90{,}000$ and $G = -₦10{,}000$, so the equal yearly amount is $90{,}000 + (-10{,}000) \times 1.8101 = 90{,}000 - 18{,}101 = \mathbf{₦71{,}899}$. The minus sign is the whole lesson of this case: run the same formula with $G = +₦10{,}000$ and you would describe a rising cost that this series never has.

![A falling gradient series: costs of 90,000, 80,000, 70,000, 60,000 and 50,000 naira in years 1 to 5, a base of 90,000 with a gradient of minus 10,000 a year; at 10 percent the equal yearly amount is 71,899 naira, because the A/G factor is simply multiplied by a negative gradient](images/ee-07-gradient-declining.svg)

## Worked example 6: combining factors to reach a future worth
<!-- bite: 27b9cfb8-b7ba-4c60-b635-91aa71a8840b -->

**Formula.** $(F/G, i, n) = (P/G, i, n) \times (F/P, i, n)$: move the gradient to time 0 first, then carry that single sum forward to the end.

**Knowns:** the pure gradient of worked example 4 ($G = ₦8{,}000$, $i = 10\%$, $n = 5$), whose present value is ₦54,894.41. **Want:** its value at the end of year 5 $=?$

**Put in the values:** $F = 54{,}894.41 \times (F/P, 10\%, 5) = 54{,}894.41 \times 1.61051 = \mathbf{₦88{,}408}$. Meaning: letting the five gradient payments accumulate at 10% leaves ₦88,408 at year 5 — the same answer as growing each payment separately, reached in two factor steps instead of five.

![Future worth of a pure gradient series: amounts of 0, 8,000, 16,000, 24,000 and 32,000 naira at the ends of years 1 to 5 at 10 percent accumulate to 88,408 naira at the end of year 5, found by moving the gradient to today with P/G and then forward with F/P](images/ee-07-gradient-future.svg)

## Using the factors
<!-- bite: a646946d-f46d-4f60-b00b-50a26b3919f2 -->

- You can use an interest table, a calculator or a spreadsheet. In a spreadsheet: `P = PV(i, n, A, F)`, `F = FV(i, n, A, P)`, `i = RATE(n, A, P, F)`.
- Small differences between table and formula answers are normal. Do not worry about exact digits.
- Factors can be combined. For example (F/G) = (P/G)(F/P): move the gradient to time 0, then forward to the end.

Combining works because each factor is just a step in time. P/G takes the gradient to time 0, and F/P takes that single amount to the end.

## Payments at the start or end of a period
<!-- bite: 1973cc45-5a55-443e-8906-e6da3eec2de8 -->

Unless the question says otherwise, payments are made at the **end** of each period (even if the bill arrives on the first of the month). If the first payment is made at the start, the payments are different, so check the question. A start-of-period string is the end-of-period answer shifted one year earlier — multiply a future worth by $(1+i)$, or divide a present worth by $(1+i)$, exactly as in worked example 7 of [[engineering-economics/06-interest-factors-1|Interest Factors 1]].

Interest and payment periods are assumed annual, and the interest rate is assumed constant.

The factors in lessons 06 and 07 also assume the interest is compounded once per period, matching the payments. When a bank compounds monthly but quotes a yearly rate, that assumption breaks, and that's the next lesson.

## Common pitfalls
<!-- bite: f0631b68-03ae-40e6-b55f-3e08964a1790 -->

1. **Starting the gradient in year 1.** The gradient is zero in year 1, G in year 2, 2G in year 3. The year-1 amount is the base.
2. **Forgetting the base.** A/G and P/G only handle the growing part. Add the base as an ordinary annuity.
3. **Mixing table and formula values in one answer.** Pick one and stay with it. Small differences are fine, but say which you used.

## Common pitfalls continued
<!-- bite: 8c8cc083-84e0-464b-b644-3d1f914ca83d -->

4. **Running A/G or P/G over the whole bill including the base.** The gradient factors touch only the growing part. The base goes through P/A or stands as itself, and the two results are added.
5. **Starting the gradient one year late or one year early.** ₦0, $G$, $2G$ … is the pattern. A series whose first payment is already $G$ has a base of $G$ hiding inside it — split it out before reaching for P/G.
6. **Dropping the minus sign on a falling series.** Worked example 5 falls by ₦10,000 a year, so $G = -₦10{,}000$. Writing $G = ₦10{,}000$ turns a shrinking cost into a growing one and moves the answer by twice the gradient part.

## Limits: a straight staircase in a crooked world
<!-- bite: ed4b2392-e77a-4b01-84f9-4666a740361b -->

- **Real rises are rarely exactly constant.** Maintenance climbs in jumps — a part replaced one year, nothing the next. The gradient model fits the trend; for lumpy costs, move each year's amount with P/F as in lesson 05 instead.
- **A falling gradient cannot fall forever.** Extend worked example 5 two more years and the series goes through zero into negative costs, which no bill does. The negative-$G$ case is valid only while the amounts stay meaningful.
- **Combining factors inherits every assumption twice.** $(F/G) = (P/G)(F/P)$ still assumes end-of-period payments and one constant rate throughout. It is a shortcut for the arithmetic, not an escape from those assumptions.

## Check your understanding
<!-- bite: b79ab06f-b0de-4848-8be2-ad006944a39f -->

Try each one before you open the answer.

1. <!-- q: exact id="0646e875" answer="5000" accept="5,000|₦5,000" -->
   A pump's repair cost is ₦20,000 in year 1, ₦25,000 in year 2, ₦30,000 in year 3 and ₦35,000 in year 4. What is the gradient G, in naira?

   <details><summary>Answer</summary>

   G = ₦5,000, the constant amount the cost rises by each year. The base is ₦20,000.

   </details>

2. <!-- q: exact id="2ef1eec4" answer="27019.8" sigfigs="4" tolerance="5" -->
   A pump's repair cost is ₦20,000 in year 1 and rises by ₦5,000 every year for 4 years. At 8%, (A/G, 8%, 4) = 1.4040. What equal yearly amount is the same as these rising costs, in naira?

   <details><summary>Answer</summary>

   Equal yearly amount = base + G × (A/G) = 20,000 + 5,000 × 1.4040 ≈ ₦27,020 a year.

   </details>

3. <!-- q: exact id="f2c30901" answer="23250.46" sigfigs="4" tolerance="5" -->
   A cost has no base amount: it is ₦0 in year 1, ₦5,000 in year 2, ₦10,000 in year 3 and ₦15,000 in year 4. At 8%, (P/G, 8%, 4) = 4.6501. What is its present value, in naira?

   <details><summary>Answer</summary>

   P = G × (P/G) = 5,000 × 4.6501 ≈ ₦23,250. You can check it with P/F: 5,000/1.08² + 10,000/1.08³ + 15,000/1.08⁴ ≈ 23,250.

   </details>

4. <!-- q: mcq id="55d176da" -->
   In a gradient series with a base of ₦40,000 and G = ₦8,000, what is the cash flow in year 3?

   - [ ] ₦48,000
   - [x] ₦56,000
   - [ ] ₦64,000
   - [ ] ₦24,000

   <details><summary>Answer</summary>

   ₦56,000. The gradient is 0 in year 1, G in year 2 and 2G in year 3, so year 3 is 40,000 + 2 × 8,000 = ₦56,000.

   </details>

5. <!-- q: mcq id="399ef902" -->
   A question says "a maintenance fee of ₦100,000 is paid every year for 5 years" and says nothing about timing. When should you assume each payment is made?

   - [ ] At the start of each year
   - [x] At the end of each year
   - [ ] In the middle of each year

   <details><summary>Answer</summary>

   At the end of each year, unless the question says otherwise. Maintenance is an end-of-period flow, and the factors assume end-of-period payments.

   </details>

## Check your understanding: worked problems
<!-- bite: 20e93224-4aad-4528-bb01-119da8dd111b -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="c11bf5d6" answer="6000" accept="6,000|₦6,000" -->
   A machine's yearly service cost is ₦28,000 in year 1 and ₦46,000 in year 4, rising by the same amount each year. What is the gradient $G$, in naira?

   <details><summary>Answer</summary>

   The rise spans 3 steps: $G = (46{,}000 - 28{,}000) \div 3 = \mathbf{₦6{,}000}$.

   </details>

2. <!-- q: exact id="d47ad6e2" answer="42797.38" sigfigs="4" tolerance="5" -->
   A cost is ₦30,000 in year 1 and rises by ₦7,000 every year for 5 years. At 9%, $(A/G, 9\%, 5) = 1.8282$. What equal yearly amount is the same as these rising costs, in naira?

   <details><summary>Answer</summary>

   $\text{Equal yearly amount} = 30{,}000 + 7{,}000 \times 1.8282 \approx \mathbf{₦42{,}797}$.

   </details>

3. <!-- q: exact id="992f1ad8" answer="27067.94" sigfigs="4" tolerance="5" -->
   A cost has no base amount: it is ₦0 in year 1 and rises by ₦6,000 every year for 4 years. At 9%, $(P/G, 9\%, 4) = 4.5113$. What is its present value, in naira?

   <details><summary>Answer</summary>

   $P = G \times (P/G) = 6{,}000 \times 4.5113 \approx \mathbf{₦27{,}068}$ — P/G alone, because there is no base annuity to add.

   </details>

4. <!-- q: exact id="5645482f" answer="36000" accept="36,000" -->
   A contract's yearly fee has a base of ₦18,000 and a gradient of ₦4,500 a year. What is the fee in year 5, in naira?

   <details><summary>Answer</summary>

   Year 5 carries four gradient steps: $18{,}000 + 4 \times 4{,}500 = \mathbf{₦36{,}000}$.

   </details>

## Before moving on
<!-- bite: 7f003454-c878-4b8a-b151-ee626967452a -->

You can split a rising cost into a base and a gradient, convert it with A/G and P/G, and use factors from tables or a spreadsheet. **Next:** [[engineering-economics/08-nominal-and-effective-interest|Nominal and Effective Interest]]: when interest is compounded more than once a year.

## Related
<!-- bite: 4b9a0257-ee1c-40d2-bab7-1ba2fc19e4d2 -->

- Previous: [[engineering-economics/06-interest-factors-1|06 — Interest Factors 1]] — the six factors, including P/A for the base amount.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: 7c5fabe9-1814-4ec2-95af-935e4881648b -->

**Level:** Beginner. **Covers:** gradient series, the A/G and P/G factors, tables and spreadsheets, combining factors, and payments at the start or end of a period, in six formula-first worked examples (spotting base and $G$, A/G and P/G on the rising-maintenance case, a pure gradient with no base, a falling negative gradient, and combining P/G with F/P to a future worth), each pictured, with pitfalls extended to six, a limits bite, and a worked-problems quiz.

**Where it sits:** lesson 07 of 38, part 2 of 2 on interest factors.

**Source:** the author's own GEG 501 note, sections 4 and 14.5. The rising-maintenance example was added for this lesson, and its numbers are checked by `scripts/diagrams/engineering_economics.py` and `scripts/diagrams/engineering_economics_sweep.py`.
