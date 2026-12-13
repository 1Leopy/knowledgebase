---
id: d8d1bbda-6540-462d-8b70-8fe3beec80af
---

# Depreciation 3: Sum-of-the-Years Digits, Units of Production and Others

Why should year 1 of a machine's life carry four times the depreciation of its last year? Sum-of-the-years digits charges a shrinking fraction each year, and units of production charges by how much the asset is used.

## Before you start
<!-- bite: 9fc271c0-ee4e-4075-8789-8a2df1ff8ef4 -->

You should know straight line and double declining balance from [[engineering-economics/16-depreciation-2|Depreciation 2]].

After this lesson you will be able to:

1. depreciate an asset by sum-of-the-years digits (SYD) and check the total;
2. depreciate an asset by units of production;
3. describe ACRS, MACRS and sinking-fund depreciation, use the accumulated depreciation and book value relationships, and compare how fast the methods write an asset off.

## What sum-of-the-years digits is
<!-- bite: 34a193b5-0e0d-46d5-901e-803f23f9a362 -->

Remember that declining balance is accelerated: it charges most in the early years. SYD is another accelerated method, but it reaches the salvage value exactly, with no floor rule needed.

Write the digits of the life, add them, and charge each year a fraction using the remaining life. For a 4-year life, the digits are 4, 3, 2, 1, which add to 10. So year 1 gets 4/10 of the depreciable amount, year 2 gets 3/10, and so on.

## Think of it like this
<!-- bite: 0baff49e-10c8-4ee5-b5fc-c631fdc0a9f8 -->

Cut a rope into pieces named by the years left: the first cut gets the longest piece, the next a shorter one, until the last year takes the smallest sliver. SYD does that to the depreciable amount — fractions $4/10$, $3/10$, $2/10$, $1/10$ for a 4-year life — so the pieces shrink steadily and land exactly on empty at the end, with no floor rule needed afterwards.

**Where the analogy stops working.** A rope is cut once; SYD charges are recomputed from the fraction each year, but the total is fixed at $FC - SV$ from the start. And unlike DDB's percentage-of-what-remains, SYD's fractions are chosen in advance — the pace is planned, not geometric.

## Terms used in the other depreciation methods
<!-- bite: f6114570-e837-48cc-8ab6-46ea4d251cc8 -->

1. **Sum of the years' digits (SYD)**: This is $1 + 2 + \dots + n = \frac{n(n+1)}{2}$, the denominator every SYD fraction shares.
2. **Remaining life (RF)**: This is the numerator for a year: $n$ in year 1, $n-1$ in year 2, down to $1$ in the last year. $D_t = \frac{RF}{SYD}(FC-SV)$.
3. **Units of production**: This is depreciation by use: $\text{per unit} = \frac{FC-SV}{\text{total expected units}}$, times units produced in the year.
4. **ACRS**: This is the Accelerated Cost Recovery System from the FE review slides — yearly charge $=$ cost $\times$ a table factor, salvage ignored.
5. **MACRS**: This is the US legal successor to ACRS: starts with double declining balance, switches to straight line, half-year rule, salvage not subtracted.
6. **Accumulated depreciation (AD)**: This is the running total charged so far, $AD(t) = AD(t-1) + D(t)$, and book value is $BV(t) = FC - AD(t)$ under every method.

## The sum-of-the-years digits formula
<!-- bite: 25324d2d-9355-4be8-b631-747addaf828f -->

The sum of the digits from 1 to n is n(n + 1)/2. Each year's charge is the remaining life over that sum, times the depreciable amount:

$$SYD = \frac{n(n+1)}{2} \qquad D_t = \frac{RF}{SYD}\,(FC - SV)$$

RF is the remaining life at the start of the year (n for year 1, n−1 for year 2, and so on).

## Seeing the sum-of-the-years digits formula
<!-- bite: ab2796e1-938a-413e-a10f-19afcb0da12f -->

![Sum-of-the-years digits charges on a fresh 3,600,000 naira asset with salvage 600,000 naira over 6 years: digits sum to 21, so charges are fractions 6/21 down to 1/21 of 3,000,000 naira, from 857,143 naira down to 142,857 naira](images/ee-lonely17-syd.svg)

The SYD formula above with its shrinking fractions made visible: $6/21, 5/21, \dots, 1/21$ of the depreciable amount, largest first.

## Worked example 1: the generator by SYD
<!-- bite: cbc0c85f-e94b-48b2-9324-293fcd6c4f97 -->

**Formula.** $D_t = \frac{RF}{SYD}(FC-SV)$ with $SYD = \frac{n(n+1)}{2}$.

**Knowns (lecture 6):** $FC = ₦6{,}000{,}000$, $SV = ₦600{,}000$, $n = 4$. **Want:** each year's charge $=?$

## Worked example 1 continued: fractions 4/10 to 1/10
<!-- bite: 2d55c324-6c79-4c24-8c1a-9673dc52a5d6 -->

**Put in the values:** depreciable base $= 6{,}000{,}000 - 600{,}000 = 5{,}400{,}000$ and $SYD = 4 \times 5 / 2 = 10$:

| Year | RF | Fraction | Depreciation |
| --- | --- | --- | --- |
| 1 | 4 | 4/10 | 2,160,000 |
| 2 | 3 | 3/10 | 1,620,000 |
| 3 | 2 | 2/10 | 1,080,000 |
| 4 | 1 | 1/10 | 540,000 |

The total is 5,400,000, which equals $FC - SV$. Always use this as your check.

## Seeing worked example 1
<!-- bite: 4e93f284-f11d-4c05-b1af-a24dd2999bc5 -->

![Sum-of-the-years digits charges on a 6,000,000 naira generator with salvage 600,000 naira over 4 years: fractions 4/10, 3/10, 2/10 and 1/10 of the 5,400,000 naira depreciable amount give charges of 2,160,000, 1,620,000, 1,080,000 and 540,000 naira](images/ee-17-syd-charges.svg)

## Worked example 2: SYD on a five-year asset, fresh figures
<!-- bite: b34c98bb-0752-4f7e-a1e9-e70cbc2a4cf7 -->

**Formula.** The same $D_t = \frac{RF}{SYD}(FC-SV)$, now with $n = 5$.

**Knowns:** $FC = ₦2{,}500{,}000$, $SV = ₦500{,}000$, $n = 5$. **Want:** $SYD = ?$ and each charge $=?$

## Worked example 2 continued: five shrinking fractions
<!-- bite: 4b11059e-ae47-4b30-930f-5595c6bce10a -->

**Put in the values:** depreciable amount $= 2{,}000{,}000$ and $SYD = 5 \times 6 / 2 = 15$. Charges: year 1 $\frac{5}{15} \times 2{,}000{,}000 = \mathbf{₦666{,}666.67}$; year 2 $\frac{4}{15} \times 2{,}000{,}000 = ₦533{,}333.33$; year 3 $\frac{3}{15} \times 2{,}000{,}000 = ₦400{,}000$; year 4 $\frac{2}{15} \times 2{,}000{,}000 = ₦266{,}666.67$; year 5 $\frac{1}{15} \times 2{,}000{,}000 = ₦133{,}333.33$. Sum check: $666{,}666.67 + 533{,}333.33 + 400{,}000 + 266{,}666.67 + 133{,}333.33 = ₦2{,}000{,}000 = FC - SV$. ✓

![Sum-of-the-years digits on a 2,500,000 naira asset with salvage 500,000 naira over 5 years: the digits sum to 15, so charges are 5/15, 4/15, 3/15, 2/15 and 1/15 of 2,000,000 naira, namely 666,667, 533,333, 400,000, 266,667 and 133,333 naira](images/ee-17-syd-fresh.svg)

## Units of production (usage-based)
<!-- bite: e1cef63f-3145-42d4-aba4-1b323008a580 -->

Depreciation follows how much the asset is used, not time. A machine that sits idle all year hardly wears out, so why charge it the same as a machine that ran day and night?

You find the depreciation for each unit of output, then multiply by the units produced that year:

$$\text{Depreciation per unit} = \frac{FC - SV}{\text{total expected units}} \qquad D_t = \text{per unit} \times \text{units produced in year } t$$

## Worked example 3: units of production
<!-- bite: e795178b-159d-4c7e-8500-bf1c648515fb -->

**Formula.** $\text{Per unit} = \frac{FC-SV}{\text{total expected units}}$, then $D_t = \text{per unit} \times \text{units produced in year } t$.

**Knowns (class exercise, lecture 6):** $FC = ₦15{,}000{,}000$, $SV = ₦3{,}000{,}000$, expected output $120{,}000$ units; actual output $20{,}000$, $30{,}000$, $25{,}000$ in years 1–3. **Want:** each year's charge $=?$ and book value after year 3 $=?$

## Worked example 3 continued: charging by output
<!-- bite: 6e356567-6e70-4886-8867-bdff064e14e8 -->

- Per unit = 12,000,000 ÷ 120,000 = ₦100
- Year 1: 20,000 × 100 = ₦2,000,000
- Year 2: 30,000 × 100 = ₦3,000,000
- Year 3: 25,000 × 100 = ₦2,500,000
- Book value after year 3 = 15,000,000 − 7,500,000 = **₦7,500,000**

(The cost was hard to read in your lecture note. A classmate's note shows ₦15,000,000, which is what I used. If your question paper says another figure, change the first cost and redo the per-unit depreciation.)

![Units-of-production depreciation on a 15,000,000 naira machine at 100 naira per unit: output of 20,000 units charges 2,000,000 naira in year 1, 30,000 units charges 3,000,000 naira in year 2 and 25,000 units charges 2,500,000 naira in year 3, following use rather than time](images/ee-17-units.svg)

## Other methods: ACRS, MACRS and sinking fund
<!-- bite: 849b0b06-06bd-4bd7-b229-bcdfbef823db -->

- **ACRS:** the Accelerated Cost Recovery System (used in the FE review slides) takes the depreciation each year as cost times a table factor, and ignores salvage value. Example: cost $9,000 with factors 0.10, 0.18, 0.144 gives $900, $1,620 and $1,296, so book value after 3 years is $5,184. Compare with $6,360 under straight line (lesson 16).
- **MACRS:** a legal depreciation method used in the USA. It starts with double declining balance and switches to straight line, uses the half-year rule, and does not subtract salvage. In your course the main methods are straight line, double declining balance, sum-of-the-years digits and units of production.
- **Sinking-fund depreciation:** the yearly charge is the amount you would deposit each year to build up (original value − salvage value) by the end of the life. It uses the A/F factor from lesson 06: D = (FC − SV)(A/F, i, n).

## Worked example 4: sinking-fund depreciation
<!-- bite: bbe81689-2268-46d9-b7ed-d8d5d9640174 -->

**Formula.** $D = (FC - SV)\,(A/F, i, n)$: the deposit that, invested at $i$ each year, builds up exactly $FC - SV$ by the end of the life.

**Knowns:** $FC = ₦3{,}000{,}000$, $SV = ₦300{,}000$, $n = 6$, $i = 8\%$. **Want:** the yearly sinking-fund charge $D = ?$

**Put in the values:** $(A/F, 8\%, 6) = 0.13631539$, so $D = 2{,}700{,}000 \times 0.13631539 = \mathbf{₦368{,}051.54}$ a year. Six deposits of ₦368,052 at 8% accumulate to the ₦2,700,000 depreciable amount — the charge is smaller than straight line's ₦450,000 because the deposits themselves earn interest.

![Sinking-fund depreciation on an asset with depreciable amount 2,700,000 naira over 6 years at 8 percent: a yearly charge of 368,052 naira, deposited at 8 percent, builds up to exactly 2,700,000 naira by the end of year 6](images/ee-17-sinking.svg)

## Handy relationships
<!-- bite: 3cc318f3-cb26-4803-ad61-ff56289cc09d -->

Two lines that hold for every method:

- Accumulated depreciation (AD) at year t = AD(t−1) + D(t).
- Book value at year t = BV(t−1) − D(t) = FC − AD(t).

## Comparing the methods on one asset
<!-- bite: e078558d-8d41-4cfb-8e4b-1a2acf1ab9c3 -->

Here is the same generator (₦6,000,000, salvage ₦600,000, 4 years) by three methods. Straight line charges ₦1,350,000 every year. SYD's book values are 3.84, 2.22, 1.14 and 0.6 million. DDB's are 3.0, 1.5, 0.75 and 0.6 million (from lesson 16).

![Book value of a 6 million naira generator over 4 years under straight line, sum-of-the-years digits and double declining balance: all three start at 6 million and end at the 600,000 salvage value, but double declining balance falls fastest, sum-of-the-years digits next, and straight line falls in a straight line](images/ee-book-value-methods.svg)

All three end at the same place, ₦600,000. The accelerated methods just get there faster. Why would a firm want that? Because depreciation cuts tax, and a tax saving today is worth more than one later. That's the next lesson.

## Common pitfalls
<!-- bite: 79727ea2-510d-445a-a979-5477e964f49f -->

1. **Using the year number instead of remaining life.** Year 2 of a 5-year asset has $RF = 4$, not $2$. The numerator counts *down* from $n$; the denominator is $n(n+1)/2$.
2. **Applying SYD fractions to FC instead of FC − SV.** Every fraction multiplies the depreciable amount. On the full first cost the total overshoots by exactly $SV$.
3. **Charging units-of-production by calendar year.** An idle year charges $0$ under this method, however disappointing that looks in the accounts. Use follows output, not time.
4. **Guessing total expected units casually.** The per-unit rate is only as good as the lifetime total. Halve the expected total and every year's charge doubles.
5. **Subtracting salvage under ACRS/MACRS.** Those systems ignore salvage by design (and MACRS switches DDB→straight line with a half-year rule). Bringing $SV$ in double-adjusts.
6. **Forgetting sinking-fund charges earn interest.** The deposit is $(FC-SV)(A/F,i,n)$, smaller than straight line precisely because deposits accumulate. Using $1/n$ instead computes straight line under a new name.

## Limits: pace, use and foreign tax law
<!-- bite: 7b5fc515-5270-4c6e-a3d7-ed6f70717172 -->

- **SYD's pace is arithmetic, not physical.** Fractions $5/15, 4/15, \dots$ front-load depreciation by construction; nothing about the asset's actual wear follows $n, n-1, \dots$. It reaches salvage exactly, which DDB needed a floor to do — that tidiness is its real selling point.
- **Units-of-production needs a trustworthy lifetime total.** Where output is genuinely measurable (hours, kilometres, units) it is the most honest method here; where it is guessed, it manufactures precision.
- **ACRS/MACRS are United States tax law.** The FE-review slides use them, but Nigerian tax depreciation follows its own rules and rates. In an exam, use the method the question names; do not import MACRS tables unasked.

## Check your understanding
<!-- bite: 6ffaaaa5-d77a-42ea-8351-44cedd11af87 -->

Try each one before you open the answer.

1. <!-- q: exact id="72693227" answer="15" -->
   An asset has a useful life of 5 years. What is the sum of the years' digits?

   <details><summary>Answer</summary>

   SYD = n(n + 1)/2 = 5 × 6/2 = 15 (or 5 + 4 + 3 + 2 + 1).

   </details>

2. <!-- q: gap id="9d4152be" answers="500000|500,000;300000|300,000" -->
   A machine costs ₦1,600,000, has a salvage value of ₦100,000 and a life of 5 years. It is depreciated by sum-of-the-years digits. Fill in the gaps, in naira. Depreciation in year 1 is ___ and in year 3 is ___.

   <details><summary>Answer</summary>

   Depreciable base = 1,500,000 and SYD = 15.
   - Year 1: 5/15 × 1,500,000 = 500,000.
   - Year 3: remaining life at the start of year 3 is 3, so 3/15 × 1,500,000 = 300,000.

   </details>

3. <!-- q: exact id="8c070063" answer="1500000" accept="1,500,000|₦1,500,000" -->
   A compressor costs ₦8,000,000, has a salvage value of ₦500,000 and is expected to run 150,000 hours in its life. This year it ran 30,000 hours. What is this year's units-of-production depreciation, in naira?

   <details><summary>Answer</summary>

   Per hour = (8,000,000 − 500,000) ÷ 150,000 = ₦50. This year: 30,000 × 50 = ₦1,500,000.

   </details>

4. <!-- q: mcq id="04020a91" -->
   Which depreciation method ignores salvage value and uses a factor from a table each year?

   - [ ] Straight line
   - [ ] Sum-of-the-years digits
   - [x] ACRS
   - [ ] Units of production

   <details><summary>Answer</summary>

   ACRS (the Accelerated Cost Recovery System). MACRS, its US successor, also ignores salvage.

   </details>

5. <!-- q: exact id="ab5e584e" answer="163797.48" sigfigs="4" tolerance="100" -->
   An asset costs ₦1,000,000 with no salvage value and a 5-year life. Using sinking-fund depreciation at 10%, with (A/F, 10%, 5) = 0.1638, what is the yearly charge, in naira?

   <details><summary>Answer</summary>

   D = (FC − SV)(A/F) = 1,000,000 × 0.1638 = ₦163,800 a year (₦163,797 with the exact factor). Deposited every year at 10%, it builds up exactly ₦1,000,000 by year 5.

   </details>

6. <!-- q: mcq id="35ed42b9" -->
   Two firms buy identical machines. One uses straight line, the other sum-of-the-years digits, with the same life and salvage value. Which statement is true?

   - [ ] SYD writes off more in total
   - [x] Both write off the same total, but SYD writes off more in the early years
   - [ ] Straight line writes off more in the early years
   - [ ] SYD ends below the salvage value

   <details><summary>Answer</summary>

   Both write off FC − SV in total. SYD is accelerated, so more of it comes in the early years.

   </details>

## Check your understanding: worked problems
<!-- bite: 28ba3f8c-b8f6-4176-bdf7-a2854d90a191 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="8bb678f7" answer="28" -->
   An asset has a useful life of 7 years. What is the sum of the years' digits?

   <details><summary>Answer</summary>

   $SYD = \frac{n(n+1)}{2} = \frac{7 \times 8}{2} = \mathbf{28}$ (or $7+6+5+4+3+2+1$).

   </details>

2. <!-- q: exact id="8cc4a673" answer="714285.71" sigfigs="4" tolerance="10" -->
   A machine costs ₦3,600,000, has a salvage value of ₦600,000 and a life of 6 years, depreciated by sum-of-the-years digits. What is the depreciation charge in year 2, in naira?

   <details><summary>Answer</summary>

   Depreciable amount $= 3{,}000{,}000$ and $SYD = 21$. Year 2 has $RF = 5$: $D_2 = \frac{5}{21} \times 3{,}000{,}000 \approx \mathbf{₦714{,}286}$.

   </details>

3. <!-- q: exact id="e636aa96" answer="40" accept="₦40" -->
   A machine costs ₦9,000,000, has a salvage value of ₦1,000,000 and is expected to produce 200,000 units in its life, depreciated by units of production. What is the depreciation per unit, in naira?

   <details><summary>Answer</summary>

   $\text{Per unit} = \frac{9{,}000{,}000 - 1{,}000{,}000}{200{,}000} = \mathbf{₦40}$ per unit.

   </details>

## Before moving on
<!-- bite: 40d3e7fe-047b-495d-ba5b-f2088d05d8ed -->

You can depreciate by SYD and units of production, describe ACRS, MACRS and sinking-fund depreciation, and compare the pace of the methods. **Next:** [[engineering-economics/18-depreciation-4|Depreciation 4]]: depreciation, tax and cash flow.

## Related
<!-- bite: 6659c3db-20d5-4f9c-92ce-87eb8b8c2389 -->

- Previous: [[engineering-economics/16-depreciation-2|16 — Depreciation 2]] — straight line and double declining balance that SYD and sinking-fund are compared against.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: c8a4ca13-28fd-4a83-b4a6-355f1b4f9469 -->

**Level:** Beginner. **Covers:** sum-of-the-years digits, units of production, ACRS, MACRS and sinking-fund depreciation, and the accumulated depreciation/book value relationships, in four formula-first worked examples (SYD on the lecture generator and on a fresh 5-year asset, units of production on the class exercise, and sinking-fund depreciation), each pictured — including the existing three-method comparison chart — with pitfalls and limits bites and a worked-problems quiz.

**Where it sits:** lesson 17 of 38, part 3 of 4 on depreciation.

**Source:** the author's own GEG 501 note, sections 7 and 14.5. The picture and its numbers come from `scripts/diagrams/engineering_economics.py`.
