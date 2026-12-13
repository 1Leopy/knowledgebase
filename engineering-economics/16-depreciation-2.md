---
id: 85158af1-98dc-4d2b-8593-7543f0a030b4
---

# Depreciation 2: Straight Line and Declining Balance

Same machine, same total write-off — why do the yearly charges differ so much? Straight line depreciation writes off the same amount every year, while declining balance charges most in the early years.

## Before you start
<!-- bite: 8ea77d79-0522-4008-86a5-9399ff2ef0b1 -->

You should know first cost, salvage value and book value from [[engineering-economics/15-depreciation-1|Depreciation 1]].

After this lesson you will be able to:

1. calculate straight line depreciation and build its book value table;
2. calculate declining balance and double declining balance depreciation year by year;
3. apply the rule that book value never falls below salvage value.

## What the depreciation methods are
<!-- bite: b534459f-e4b5-483c-8770-003f6fc99698 -->

There are three groups: **time-based** (straight line), **usage-based** (units of production) and **accelerated** (declining balance, sum-of-years digits). Every method writes off the same total, FC − SV, but at a different pace.

Think of eating a pot of jollof over five days. You can eat the same amount each day (straight line), or eat a lot on day 1 and less each day after (accelerated). Either way the pot is empty on day 5. The total doesn't change, only the pace.

This lesson covers straight line and declining balance. Lesson 17 covers the rest.

## Think of it like this
<!-- bite: 75957cb1-df28-47ee-9619-85b8fbfc0530 -->

Slice a loaf evenly for five days of sandwiches — that is straight line: same slice, same charge, every year. A hot bowl of soup cooling on the table loses heat fastest at the start, when it is hottest, and slower as it approaches room temperature — that is declining balance: the charge is a fixed percentage of what is left, so it shrinks as the book value shrinks.

**Where the analogy stops working.** Soup stops cooling at room temperature; book value stops at salvage value, by rule, not by physics. And a loaf sliced evenly is gone in five days either way — every method here writes off exactly $FC - SV$ in total, only the pace differs.

## Terms used in depreciation methods
<!-- bite: de78514e-1bfd-4922-9c8c-74aaedc6f50a -->

1. **Straight line depreciation ($D$)**: This is the equal yearly charge $D = \frac{FC - SV}{n}$ — the depreciable amount shared evenly over the life $n$.
2. **Declining balance rate ($k$)**: This is the fixed percentage charged on the opening book value each year: $D_t = k \times BV_{t-1}$.
3. **Double declining balance (DDB)**: This is declining balance with $k = \frac{2}{n}$, double the straight-line rate $1/n$. It is not $k = 1/n$.
4. **Book value ($BV_t$)**: This is the first cost minus depreciation charged so far: $BV_t = BV_{t-1} - D_t$.
5. **Salvage value floor**: This is the rule that book value never falls below salvage value $SV$. In the year the formula would cross it, only charge down to $SV$.

## 1. Straight line (SL)
<!-- bite: 7cdcb3e2-88d6-4e48-9b32-f8a15dc9a79c -->

Equal depreciation every year. You take the depreciable amount and share it equally over the life:

$$D = \frac{FC - SV}{n}$$

**Worked example 1: straight line, plain case.** **Knowns (lecture 6):** $FC = ₦5{,}000{,}000$, $SV = ₦500{,}000$, $n = 5$. **Want:** $D = ?$

**Put in the values:** $D = \frac{5{,}000{,}000 - 500{,}000}{5} = \frac{4{,}500{,}000}{5} = \mathbf{₦900{,}000}$ a year. The slip case with no salvage is identical with $SV = 0$: FC ₦6,000,000 over 6 years gives $D = 6{,}000{,}000 \div 6 = ₦1{,}000{,}000$ a year — the formula does not need a salvage value to work, it needs the *difference*.
## Seeing straight line depreciation
<!-- bite: fa6a39b9-837d-41da-9942-9dd87057e7ff -->

![Straight line book value on a fresh asset costing 9,000,000 naira with salvage value 1,000,000 naira over 8 years: a yearly charge of 1,000,000 naira brings the book value down in equal steps to exactly the salvage value](images/ee-lonely16-sl.svg)

The formula above as steps: equal yearly charges of ₦1,000,000 walk the book value down to salvage, never below it.

## 1. Straight line (SL) continued: two more cases
<!-- bite: 4c8fd187-a40b-4bf8-8529-95309f0c8dcb -->

- **Lecture 3 example:** P = ₦2,000,000, S = ₦200,000, n = 5. D = (2,000,000 − 200,000)/5 = ₦360,000 a year.
- **FE review:** cost $9,000, life 10 years, salvage $200. D = 8,800/10 = $880 a year, so book value after 3 years is 9,000 − 3 × 880 = $6,360.

> **Correction:** the FE review slides type "9000 − (3)($800) = $6,360". The yearly depreciation is $880, so it is 9,000 − 3 × 880. The answer is right; the typed number is wrong.

## Worked example 2: straight line book value table
<!-- bite: cfaae56c-9ad7-4556-a63b-a996c6c286ef -->

**Formula.** $D = \frac{FC-SV}{n}$ each year; book value falls by $D$ a year until it reaches $SV$.

**Knowns (lecture 6 class work):** installed cost $FC = ₦12{,}000{,}000$, $SV = ₦2{,}000{,}000$, $n = 5$. **Want:** $D = ?$ and the book value each year $=?$

## Worked example 2 continued: the five steps down
<!-- bite: c6ae7e97-14b8-4b46-9105-f09cdaaf3027 -->

**Put in the values:** $D = \frac{12{,}000{,}000 - 2{,}000{,}000}{5} = \mathbf{₦2{,}000{,}000}$ a year.

| Year | Depreciation | Accumulated | Book value |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 12,000,000 |
| 1 | 2,000,000 | 2,000,000 | 10,000,000 |
| 2 | 2,000,000 | 4,000,000 | 8,000,000 |
| 3 | 2,000,000 | 6,000,000 | 6,000,000 |
| 4 | 2,000,000 | 8,000,000 | 4,000,000 |
| 5 | 2,000,000 | 10,000,000 | 2,000,000 |

Notice the book value ends exactly at the salvage value.

## Seeing worked example 2
<!-- bite: ae9ecc38-0924-4bb2-9967-dfe70ca9cf57 -->

![Straight line book value of a 12 million naira asset with salvage value 2 million naira over 5 years: depreciation of 2 million naira a year brings the book value down in equal steps from 12 million to exactly the 2 million salvage value](images/ee-16-sl-bv.svg)

## 2. Declining balance (DB) and double declining balance (DDB)
<!-- bite: 424199ab-08a8-420c-8626-0888719e7b1d -->

Depreciation is highest in the early years and falls over time, because each year you take a fixed percentage of the **book value** at the start of the year. The new book value is the old one minus that year's charge:

$$D_t = k \times BV_{t-1} \qquad BV_t = BV_{t-1} - D_t$$

- For plain declining balance, k is the rate given in the question.
- For **double declining balance**, k = 2/n (double the straight-line rate). If a question says "use the double declining rate", use k = 2/n.
- It is popular for tax purposes because it gives bigger deductions early.

> **Correction:** one page of your lecture 6 writes k = 1/n. For double declining balance k = 2/n, and your own later page and example (k = 0.4 for n = 5) use 2/n.

## The salvage value floor
<!-- bite: 9598358d-78bf-4df1-9134-2b8eca8c64a3 -->

Salvage value is not used in the declining balance formula, but book value must **never fall below salvage value**. In the year it would, only depreciate down to the salvage value.

This is the rule students forget, so keep it in front of you while you work the next two examples.

## Worked example 3: double declining balance
<!-- bite: 89e7e144-a00a-4641-93e7-6f35ba1a2925 -->

**Formula.** $D_t = k \times BV_{t-1}$ with $k = 2/n$, applied to each year's *opening* book value.

**Knowns (lecture 6, DDB):** $FC = ₦8{,}500{,}000$, $n = 5$, $SV = ₦500{,}000$, so $k = 2/5 = 0.4$. **Want:** each year's charge and closing book value $=?$

## Worked example 3 continued: year by year at k = 0.4
<!-- bite: 00bf6aee-f43c-4610-91e8-35092eaa3b56 -->

| Year | Depreciation (0.4 × opening BV) | Closing book value |
| --- | --- | --- |
| 1 | 3,400,000 | 5,100,000 |
| 2 | 2,040,000 | 3,060,000 |
| 3 | 1,224,000 | 1,836,000 |
| 4 | 734,400 | 1,101,600 |
| 5 | 440,640 | 660,960 |

Book value after year 5 (660,960) is still above salvage value (500,000), so no adjustment is needed.

![Double declining balance charges at k equals 0.4 on an asset costing 8,500,000 naira: charges of 3,400,000, 2,040,000, 1,224,000, 734,400 and 440,640 naira over 5 years, falling each year as the rate is applied to the shrinking book value](images/ee-16-ddb-charges.svg)

## Worked example 4: when the salvage floor bites
<!-- bite: 49ac32f4-c9f1-4d19-acb4-5565076b8093 -->

Here the salvage floor does matter. **Formula.** $D_t = \min(k \times BV_{t-1},\ BV_{t-1} - SV)$: the formula charge, but never below the salvage floor.

**Knowns:** generator $FC = ₦6{,}000{,}000$, $n = 4$, $SV = ₦600{,}000$, so $k = 2/4 = 0.5$. **Want:** charges with the floor applied $=?$

## Worked example 4 continued: the year the floor bites
<!-- bite: 1349e584-89f1-4ac4-b39f-252dde3f8afe -->

| Year | Opening BV | 0.5 × opening BV | Depreciation charged | Closing BV |
| --- | --- | --- | --- | --- |
| 1 | 6,000,000 | 3,000,000 | 3,000,000 | 3,000,000 |
| 2 | 3,000,000 | 1,500,000 | 1,500,000 | 1,500,000 |
| 3 | 1,500,000 | 750,000 | 750,000 | 750,000 |
| 4 | 750,000 | 375,000 | **150,000** | 600,000 |

In year 4 the formula says 375,000, which would leave 375,000, below the salvage value. So you only charge 750,000 − 600,000 = 150,000. The total is 5,400,000 = FC − SV, as it must be. This example was added for this lesson; lesson 17 uses the same generator for the other methods.

## Seeing worked example 4
<!-- bite: 91dfcd33-773f-467b-9ff1-3a42d8e47ce9 -->

![Double declining balance at k equals 0.5 on a 6,000,000 naira generator with salvage value 600,000 naira: charges of 3,000,000, 1,500,000 and 750,000 naira, then in year 4 only 150,000 naira instead of the formula 375,000 naira, because the book value must not fall below the salvage floor](images/ee-16-floor-charges.svg)

## Common pitfalls
<!-- bite: 6509bbca-b77d-4991-a4d4-c35798aeb7c3 -->

1. **Subtracting salvage in DDB.** The DDB charge is k × opening book value. Salvage is only the floor.
2. **Applying k to the first cost every year.** That's straight line in disguise. DDB applies k to the *opening book value* of each year.
3. **Using k = 1/n for DDB.** Double declining is 2/n.

## Common pitfalls continued
<!-- bite: af5df933-b98b-4701-bffb-be8d8bc3cd50 -->

4. **Charging again after the floor is reached.** Once book value equals salvage value, later years charge $0$ — as in quiz question 4 of lesson 17's family and worked example 4's year 4 stopping the formula. The floor ends the schedule, however many years remain on paper.
5. **Applying DDB to (FC − SV) like straight line.** DDB never uses salvage in the charge formula; $k$ hits the *opening book value*. Salvage appears only as the floor.
6. **Rounding k early.** $k = 2/7 = 0.285714…$ truncated to $0.29$ moves every later charge. Keep the fraction $2/n$ until the final naira.

## Limits: pace choices, not value discoveries
<!-- bite: 1bc35bb2-f38f-4af7-8e87-014aa3d27b39 -->

- **Plain DDB may never reach salvage value.** Worked example 3 ends at ₦660,960 against a ₦500,000 salvage — the geometric tail needs either the floor rule (worked example 4) or a switch to straight line (as MACRS does in lesson 17). Pure DDB alone does not finish the job.
- **Straight line ignores usage and timing.** An idle machine and a hammered machine depreciate identically by time. Lesson 17's units-of-production method exists for exactly that blindness.
- **Neither method measures market value.** Both are allocation conventions over an estimated life. The tax value of choosing pace is lesson 18; the value of the asset itself is a market question neither formula answers.

## Check your understanding
<!-- bite: bfbe7763-add4-4949-b420-6d38521ac5ad -->

Try each one before you open the answer.

1. <!-- q: exact id="f2c30902" answer="1000000" accept="1,000,000|₦1,000,000" -->
   A machine costs ₦9,000,000, has a salvage value of ₦1,000,000 and a life of 8 years. What is its straight line depreciation each year, in naira?

   <details><summary>Answer</summary>

   D = (9,000,000 − 1,000,000) ÷ 8 = ₦1,000,000 a year.

   </details>

2. <!-- q: exact id="55d176db" answer="6000000" accept="6,000,000|₦6,000,000" -->
   A machine costs ₦9,000,000, has a salvage value of ₦1,000,000 and a life of 8 years, depreciated by straight line. What is its book value after 3 years, in naira?

   <details><summary>Answer</summary>

   D = 1,000,000 a year, so BV = 9,000,000 − 3 × 1,000,000 = ₦6,000,000.

   </details>

3. <!-- q: gap id="399ef903" answers="4000000|4,000,000;2400000|2,400,000;2160000|2,160,000" -->
   An asset costs ₦10,000,000 with a 5-year life and is depreciated by double declining balance. Fill in the gaps, in naira. Depreciation in year 1 is ___, depreciation in year 2 is ___, and the book value at the end of year 3 is ___.

   <details><summary>Answer</summary>

   k = 2/5 = 0.4.
   - Year 1: 0.4 × 10,000,000 = 4,000,000, BV 6,000,000.
   - Year 2: 0.4 × 6,000,000 = 2,400,000, BV 3,600,000.
   - Year 3: 0.4 × 3,600,000 = 1,440,000, BV 2,160,000.

   </details>

4. <!-- q: exact id="323658d6" answer="200000" accept="200,000|₦200,000" -->
   An asset costs ₦4,000,000, has a 4-year life and a salvage value of ₦800,000, and is depreciated by double declining balance. After year 2 its book value is ₦1,000,000. How much depreciation is charged in year 3, in naira?

   <details><summary>Answer</summary>

   k = 0.5, so the formula gives 0.5 × 1,000,000 = 500,000, which would leave 500,000, below the ₦800,000 salvage value. So only 1,000,000 − 800,000 = ₦200,000 is charged, and nothing in year 4.

   </details>

5. <!-- q: mcq id="df9fde28" -->
   Why is double declining balance popular for tax purposes?

   - [ ] It writes off more in total than straight line
   - [x] It gives bigger deductions in the early years
   - [ ] It ignores the salvage value completely
   - [ ] It doesn't need the asset's life

   <details><summary>Answer</summary>

   It gives bigger deductions early. The total written off is the same (FC − SV), but bigger early deductions mean the tax saving comes sooner, which is worth more today.

   </details>

## Check your understanding: worked problems
<!-- bite: 2b2eed3e-4a06-46a3-8888-a9a1531a9006 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="b4cd96e8" answer="1000000" accept="1,000,000|₦1,000,000" -->
   A machine costs ₦7,200,000, has a salvage value of ₦1,200,000 and a life of 6 years, depreciated by straight line. What is its yearly charge, in naira?

   <details><summary>Answer</summary>

   $D = \frac{7{,}200{,}000 - 1{,}200{,}000}{6} = \mathbf{₦1{,}000{,}000}$ a year.

   </details>

2. <!-- q: exact id="acd543e6" answer="4114285.71" sigfigs="4" tolerance="20" -->
   A machine costs ₦8,400,000, has a salvage value of ₦900,000 and a life of 7 years, depreciated by straight line. What is its book value after 4 years, in naira?

   <details><summary>Answer</summary>

   $D = \frac{8{,}400{,}000 - 900{,}000}{7} = ₦1{,}071{,}428.57$, so $BV = 8{,}400{,}000 - 4 \times 1{,}071{,}428.57 \approx \mathbf{₦4{,}114{,}286}$.

   </details>

3. <!-- q: exact id="90f967a0" answer="1200000" accept="1,200,000|₦1,200,000" -->
   An asset costs ₦5,000,000 with a 5-year life and no salvage value, depreciated by double declining balance. What is the depreciation charge in year 2, in naira?

   <details><summary>Answer</summary>

   $k = 2/5 = 0.4$. Year 1: $0.4 \times 5{,}000{,}000 = ₦2{,}000{,}000$, book value ₦3,000,000. Year 2: $0.4 \times 3{,}000{,}000 = \mathbf{₦1{,}200{,}000}$.

   </details>

4. <!-- q: exact id="5e92e9e0" answer="150000" accept="150,000|₦150,000" -->
   An asset costs ₦3,000,000, has a salvage value of ₦600,000 and a 4-year life, depreciated by double declining balance. Its book value after year 2 is ₦750,000. How much is charged in year 3, in naira?

   <details><summary>Answer</summary>

   $k = 0.5$, formula charge $0.5 \times 750{,}000 = ₦375{,}000$ would leave ₦375,000 — below the ₦600,000 floor. So only $750{,}000 - 600{,}000 = \mathbf{₦150{,}000}$ is charged, and book value stops at salvage in year 3.

   </details>

## Before moving on
<!-- bite: b28eea0b-4cd0-49b1-be7c-63f1243e6ad0 -->

You can depreciate by straight line and by declining balance, and you can apply the salvage floor. **Next:** [[engineering-economics/17-depreciation-3|Depreciation 3]]: sum-of-the-years digits, units of production and the other methods.

## Related
<!-- bite: 668b14b3-c6bf-4ad0-8ff7-92d3d0792faa -->

- Previous: [[engineering-economics/15-depreciation-1|15 — Depreciation 1]] — what depreciation is and the terms these methods compute with.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: d9605132-f318-4955-afed-aa373145adc3 -->

**Level:** Beginner. **Covers:** the three groups of method, straight line and declining/double declining balance with the salvage floor, in four formula-first worked examples (straight line plain and zero-salvage cases, the ₦12m book-value table pictured as steps, the lecture DDB table with its falling charges charted, and the generator where the floor caps year 4), with pitfalls extended to six, a limits bite, and a worked-problems quiz.

**Where it sits:** lesson 16 of 38, part 2 of 4 on depreciation.

**Source:** the author's own GEG 501 note, section 7 (lectures 3 and 6 and the FE review slides). The generator DDB example was added for this lesson and is checked by `scripts/diagrams/engineering_economics.py`.
