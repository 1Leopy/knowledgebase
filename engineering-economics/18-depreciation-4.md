---
id: efa7ed65-3d80-4da0-a3fe-0e82e206eaf5
---

# Depreciation 4: Depreciation, Tax and Cash Flow

How can a bookkeeping entry that moves no cash change a project's cash flow? Depreciation changes cash flow through tax: it is deducted before tax is worked out, so the firm pays less tax.

## Before you start
<!-- bite: be80b4e3-3275-4689-b4b8-78484c02362c -->

You should know the four depreciation methods from [[engineering-economics/16-depreciation-2|Depreciation 2]] and [[engineering-economics/17-depreciation-3|Depreciation 3]], and present worth from [[engineering-economics/11-comparing-alternatives-1|Comparing Alternatives 1]].

After this lesson you will be able to:

1. calculate the yearly tax saving from depreciation;
2. work out a project's annual after-tax cash flow from sales, expenses, depreciation and the tax rate;
3. explain how the depreciation method affects the timing of cash flow, the NPV and the tax liability.

## What depreciation does to tax
<!-- bite: a9f60f66-99fa-4b1b-8366-0431b7766d12 -->

Remember that depreciation is not a cash outflow (lesson 15)? It's a bookkeeping entry. So how can it change cash? Through tax.

- Expenses and depreciation are tax-deductible, revenues are taxed.
- So the yearly **tax saving from depreciation** = D × tax rate.

If a firm charges ₦1,000,000 of depreciation and the tax rate is 30%, its taxable profit is ₦1,000,000 lower, so it pays ₦300,000 less tax. That ₦300,000 is real money that stays in the firm.

## Think of it like this
<!-- bite: 1d0248cb-d04f-4401-88cf-3392e598ba19 -->

The government shares the cost of your machine, indirectly: every naira of depreciation you are allowed to deduct is a naira of profit the taxman cannot touch, so at a 30% tax rate he refunds you 30 kobo of tax for every naira charged. The machine was bought with your cash, but the tax saving trickles back as real cash each year the charge is claimed.

**Where the analogy stops working.** The "share" only arrives if there is taxable profit to deduct against. A firm making losses gets no cash saving that year — the allowance waits, and in present-value terms waiting is losing. That condition matters in the limits bite below.

## Terms used in depreciation and tax
<!-- bite: 4c69eaba-58fb-4115-a530-e062781e8e55 -->

1. **Tax saving from depreciation**: This is the tax the charge avoids: $D \times t$, where $D$ is the yearly depreciation and $t$ the tax rate.
2. **Gross profit (GP)**: This is sales minus cash expenses: $GP = S - E$.
3. **Net profit (NP)**: This is what remains after tax: $NP = (GP - D)(1-t)$.
4. **Cash flow (CF)**: This is net profit with depreciation added back, because it was never cash: $CF = NP + D = GP(1-t) + Dt$.
5. **Tax rate ($t$)**: This is the fraction of taxable profit paid as tax, written as a decimal such as $0.30$ for 30%.

## Worked example 1: the tax saving, fresh figures
<!-- bite: e015b689-1aa9-4990-8957-b0238e228764 -->

**Formula.** $\text{Tax saving} = D \times t$.

**Knowns:** yearly depreciation charge $D = ₦750{,}000$, tax rate $t = 35\%$. **Want:** yearly tax saving $=?$

**Put in the values:** $\text{Tax saving} = 750{,}000 \times 0.35 = \mathbf{₦262{,}500}$ a year. Taxable profit is ₦750,000 lower, so ₦262,500 less tax is paid — cash that stays in the firm, even though the ₦750,000 charge itself moved no cash.

![Tax saving from one year of depreciation: a charge of 750,000 naira deducted before tax at a 35 percent tax rate saves 262,500 naira of tax, real cash that stays in the firm even though the depreciation itself is not a cash outflow](images/ee-18-tax-saving.svg)

## Other tax points
<!-- bite: 09e82ae4-a38c-4c7a-919c-cbfee9c5e383 -->

- If you sell an asset for more than its book value, the difference is taxed.
- A tax credit is a one-time benefit that is subtracted from income tax.
- In inflation, depreciation on historical cost is understated, which overstates profit and tax (lesson 10).

## The annual cash flow formula
<!-- bite: 317753d8-e228-4bfd-94bd-133c23ed4812 -->

Here's how depreciation enters a project's cash flow. Gross profit is sales minus expenses. Depreciation reduces tax but is not a cash cost. So you subtract depreciation to work out the tax, then add it back to get the cash:

$$GP = S - E, \quad NP = (GP - D)(1 - t), \quad CF = NP + D = GP(1-t) + D\,t$$

S is sales, E expenses, D depreciation, t the tax rate, NP net profit and CF the cash flow.

The last form says it neatly: the cash flow is the after-tax gross profit plus the tax saving from depreciation, D × t.

## Seeing the annual cash flow formula
<!-- bite: f948b840-7064-48e6-9e8e-75befbc60873 -->

![Annual cash flow formula on fresh figures in example units: sales 800 less expenses 500 give gross profit 300, depreciation 100 at a 30 percent tax rate gives net profit 140, and cash flow is 240 after adding depreciation back, matching 300 times 0.7 plus 100 times 0.3](images/ee-lonely18-cf.svg)

The formula above in bars: gross profit 300 becomes cash flow 240 — tax takes its cut of the taxable part, and depreciation comes straight back as non-cash.

## Worked example 2: the annual cash flow, step by step
<!-- bite: c09641c3-d2f9-4bee-88ca-f7425184af17 -->

**Formula.** $GP = S - E$, $\text{Tax} = (GP-D)\,t$, $NP = (GP-D)(1-t)$, $CF = NP + D = GP(1-t) + D\,t$ — subtract depreciation to find the tax, add it back for the cash.

**Knowns:** sales $S = 500$, expenses $E = 300$, depreciation $D = 50$, tax rate $t = 30\%$ (lesson example units). **Want:** tax $=?$, $NP = ?$, $CF = ?$

## Worked example 2 continued: tax, net profit, cash
<!-- bite: 29d6751e-055a-4d4b-aacf-9f61f65233eb -->

**Put in the values:**

1. $GP = 500 - 300 = 200$; taxable profit $= 200 - 50 = 150$.
2. Tax $= 150 \times 0.3 = \mathbf{45}$.
3. $NP = 150 - 45 = \mathbf{105}$.
4. $CF = 105 + 50 = \mathbf{155}$.
5. Check by the compact form: $200 \times 0.7 + 50 \times 0.3 = 140 + 15 = 155$. ✓

The cash flow is higher when depreciation is claimed, because of the tax it saves. Without depreciation the firm would pay $200 \times 0.3 = 60$ in tax and keep only $140$.

## Seeing worked example 2
<!-- bite: 65be6564-585d-4633-b9ef-741873fc574f -->

![One year of after-tax cash flow in the lesson example units: gross profit 200 after sales 500 less expenses 300, taxable profit 150 after depreciation 50, tax 45, net profit 105, and cash flow 155 after adding depreciation back, which also equals 200 times 0.7 plus 50 times 0.3](images/ee-18-aftertax.svg)

## Worked example 3: why the method matters — timing
<!-- bite: 675af0be-10b7-478d-9fee-43821294cf55 -->

Every method writes off the same total, so every method saves the same total tax. But an accelerated method (DDB, SYD) brings the tax saving earlier, which has a higher present value.

**Formula.** Yearly tax saving $= D_t \times t$; its present worth at the MARR by discounting each year's saving (or $D(P/A)$ when $D$ is level).

**Knowns:** an asset costs ₦1,000,000, no salvage, 4-year life; tax rate $30\%$, MARR $10\%$. **Want:** PV of tax savings under straight line $=?$ and under SYD $=?$

## Worked example 3 continued: two savings streams valued
<!-- bite: f3d89db6-4730-4870-9e72-1a51ea9ecd2a -->

- **Straight line:** D = 250,000 a year, so the tax saving is 75,000 a year. PV = 75,000 × 3.1699 = **₦237,740**.
- **SYD:** D = 400,000, 300,000, 200,000, 100,000, so the tax savings are 120,000, 90,000, 60,000, 30,000. PV = 120,000/1.1 + 90,000/1.1² + 60,000/1.1³ + 30,000/1.1⁴ = **₦249,040**.

Both save ₦300,000 in total, but SYD's savings are worth about ₦11,300 more today. This example was added for this lesson.

![Yearly tax savings at 30 percent on a 1,000,000 naira asset over 4 years: straight line saves a flat 75,000 naira a year, while sum-of-the-years digits saves 120,000, 90,000, 60,000 and 30,000 naira; both total 300,000 naira, but the earlier SYD savings are worth 249,040 naira today against 237,740 naira for straight line at 10 percent](images/ee-18-timing.svg)

## Worked example 4: a fresh after-tax cash flow year
<!-- bite: 67b366f2-0554-46e6-a4b9-df622f633beb -->

**Formula.** $CF = GP(1-t) + D\,t$ with $GP = S - E$.

**Knowns:** sales $S = 900$, expenses $E = 520$, depreciation $D = 120$, tax rate $t = 25\%$. **Want:** $NP = ?$ and $CF = ?$ (example units).

**Put in the values:** $GP = 900 - 520 = 380$; taxable $= 380 - 120 = 260$, tax $= 65$; $NP = 260 \times 0.75 = \mathbf{195}$ (or $380 - 120 - 65$). Then $CF = 195 + 120 = \mathbf{315}$, checked by $380 \times 0.75 + 120 \times 0.25 = 285 + 30 = 315$. ✓

![A fresh after-tax cash flow year: sales 900 less expenses 520 give gross profit 380, depreciation 120 at a 25 percent tax rate gives net profit 195, and adding depreciation back gives a cash flow of 315, matching 380 times 0.75 plus 120 times 0.25](images/ee-18-fresh-cf.svg)

## How the method affects cash flow, NPV and tax
<!-- bite: a86a3134-4dce-443a-964e-15d52644447b -->

This is a 3-mark part of the 2025/2026 exam, so here it is in one place.

1. **Cash flow timing:** an accelerated method gives bigger deductions early, so tax is lower and cash flow is higher in the early years, and lower in the later years.
2. **Net present value:** the total tax saved is the same, but money received earlier is worth more, so an accelerated method gives a higher NPV.
3. **Tax liability:** total tax over the life is the same (if the tax rate doesn't change), but tax is deferred: less is paid early and more later. In effect the firm gets an interest-free loan from the government.

## Inflation in project cash flows
<!-- bite: c3f859a7-2215-4892-9a1f-eb3e0cc8d4ca -->

If a project's revenues and expenses both rise with inflation, you discount with the combined rate $(1 + i_{\text{comb}}) = (1 + i)(1 + f)$ (lesson 09). Depreciation is **not** inflated, because it is based on the original cost.

That's why mixing real and nominal values is dangerous. Use real cash flows with a real rate, or nominal cash flows with a nominal rate, and remember that depreciation's tax saving is fixed in nominal naira, so in real terms it shrinks each year.

That finishes depreciation. All of parts 3 and 4 assumed you already *had* numbers for first cost, yearly cost and salvage value. Part 5 is about where those numbers come from: cost estimation.

## Common pitfalls
<!-- bite: 010b6ef8-ab12-47cd-8df7-b78d4bf5893f -->

1. **Subtracting depreciation as if it were cash.** $D$ reduces *taxable* profit, then comes straight back in $CF = NP + D$. Leaving it out understates cash flow by the full charge.
2. **Applying tax to gross profit.** Tax is on $(GP - D)$, not on $GP$. Worked example 2's ₦45, not ₦60, is the tax bill.
3. **Adding the tax saving twice.** $CF = GP(1-t) + Dt$ already contains it. Adding $Dt$ again to a cash flow built from $NP + D$ double-counts the shield.
4. **Assuming the shield pays in loss years.** With no taxable profit, depreciation saves no tax that year. The timing examples all assume enough profit to absorb every charge.
5. **Inflating depreciation in forecasts.** $D$ stays on historical cost while revenues inflate; its real tax saving shrinks each year (the inflation bite below).
6. **Claiming different *totals* for different methods.** With a constant tax rate every method saves $t \times (FC-SV)$ in total. Methods differ in *timing* and present worth (worked example 3), never in the undiscounted total.

## Limits: the shield has conditions
<!-- bite: 1fa51ba6-a5d9-49b5-9e0e-e48d14fa5a2b -->

- **Constant tax rate assumed.** If $t$ changes over the life, accelerated methods no longer save the same total, and the timing comparison must be redone year by year.
- **Profit must exist to shelter.** Loss-making early years strand the deduction; carrying it forward delays the saving and cuts its present value — the opposite of the acceleration benefit.
- **Inflation erodes the shield.** $D$ is fixed in nominal naira on historical cost (lesson 10), so in real terms the ₦262,500-type saving of worked example 1 buys less each year. Nominal forecasts must keep $D$ nominal and discount nominal flows at the combined rate consistently.

## Check your understanding
<!-- bite: 71599502-989c-48d1-b7b2-40f7c930b813 -->

Try each one before you open the answer.

1. <!-- q: exact id="0ea93ea4" answer="600000" accept="600,000|₦600,000" -->
   A firm charges ₦2,000,000 of straight line depreciation a year, and the tax rate is 30%. What is the yearly tax saving from depreciation, in naira?

   <details><summary>Answer</summary>

   Tax saving = D × t = 2,000,000 × 0.30 = ₦600,000 a year.

   </details>

2. <!-- q: exact id="ee1fb51f" answer="275" -->
   A project has sales of 800, expenses of 450 and depreciation of 100 in a year. The tax rate is 30%. What is its after-tax cash flow for the year?

   <details><summary>Answer</summary>

   GP = 800 − 450 = 350. CF = GP(1 − t) + D × t = 350 × 0.7 + 100 × 0.3 = 245 + 30 = 275.

   </details>

3. <!-- q: exact id="d1031a04" answer="175" -->
   A project has sales of 800, expenses of 450 and depreciation of 100 in a year. The tax rate is 30%. What is its net profit after tax?

   <details><summary>Answer</summary>

   NP = (GP − D)(1 − t) = (350 − 100) × 0.7 = 175. Adding back depreciation gives the cash flow, 275.

   </details>

4. <!-- q: mcq id="0864f292" -->
   An asset costs ₦600,000 with a 3-year life and no salvage. The tax rate is 30% and the MARR is 12%. Straight line gives tax savings of ₦60,000 a year (PV ₦144,110). SYD gives ₦90,000, ₦60,000 and ₦30,000 (PV ₦149,542). Which statement is true?

   - [ ] SYD saves more tax in total
   - [x] Both save ₦180,000 in total, but SYD's savings have a higher present value
   - [ ] Straight line gives the higher NPV
   - [ ] The method makes no difference to NPV

   <details><summary>Answer</summary>

   Both save 600,000 × 0.3 = ₦180,000 in total. SYD saves more in the early years, and money earlier is worth more, so its PV is higher and the project's NPV is higher.

   </details>

5. <!-- q: mcq id="895d4fda" -->
   A project's revenues and expenses are forecast in nominal naira, rising with inflation. Which of these should NOT be inflated?

   - [ ] Revenues
   - [ ] Operating expenses
   - [x] Depreciation
   - [ ] Maintenance cost

   <details><summary>Answer</summary>

   Depreciation. It is based on the original cost, so it stays fixed in nominal naira.

   </details>

6. <!-- q: open id="b67854a7" -->
   Under inflation, why is consistency between real and nominal cash flows critical in project evaluation?

   <details><summary>Answer</summary>

   Nominal cash flows include inflation and real cash flows don't. If you discount nominal cash flows with a real rate, you count inflation as if it were real gain and overstate the NPV. If you discount real cash flows with a nominal rate, you take inflation off twice and understate the NPV. So real cash flows must go with a real rate and nominal cash flows with a nominal rate (linked by the Fisher equation). Depreciation needs care: it is fixed in nominal terms, so its tax saving loses real value as prices rise.

   </details>

## Check your understanding: worked problems
<!-- bite: b091690e-82f9-4927-91f4-5cf5ce9ce5de -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="dc3bc035" answer="540000" accept="540,000|₦540,000" -->
   A firm charges ₦1,800,000 of depreciation a year, and the tax rate is 30%. What is the yearly tax saving from depreciation, in naira?

   <details><summary>Answer</summary>

   $\text{Tax saving} = D \times t = 1{,}800{,}000 \times 0.30 = \mathbf{₦540{,}000}$ a year.

   </details>

2. <!-- q: exact id="48cde367" answer="350" -->
   A project has sales of 1,000, expenses of 600 and depreciation of 150 in a year. The tax rate is 20%. What is its after-tax cash flow for the year, in the same units?

   <details><summary>Answer</summary>

   $GP = 1{,}000 - 600 = 400$. $CF = GP(1-t) + D\,t = 400 \times 0.8 + 150 \times 0.2 = 320 + 30 = \mathbf{350}$.

   </details>

3. <!-- q: exact id="51768b25" answer="240" -->
   A project has sales of 700, expenses of 300 and depreciation of 80 in a year. The tax rate is 25%. What is its net profit after tax, in the same units?

   <details><summary>Answer</summary>

   $GP = 700 - 300 = 400$. $NP = (GP - D)(1-t) = (400 - 80) \times 0.75 = \mathbf{240}$. (Cash flow would add the 80 back: 320.)

   </details>

4. <!-- q: exact id="9b3a7ee1" answer="221893" sigfigs="4" tolerance="30" -->
   An asset costs ₦800,000, has no salvage value and a 4-year life, depreciated by straight line. The tax rate is 35% and the MARR is 10%, with $(P/A, 10\%, 4) = 3.1699$. What is the present worth of the yearly tax savings, in naira?

   <details><summary>Answer</summary>

   $D = 800{,}000 \div 4 = ₦200{,}000$; yearly saving $= 200{,}000 \times 0.35 = ₦70{,}000$. $PV = 70{,}000 \times 3.1699 \approx \mathbf{₦221{,}893}$.

   </details>

## Before moving on
<!-- bite: 173b79d0-f7df-49c8-ba0b-bde82f9d89dc -->

You can work out the tax saving from depreciation, build an after-tax cash flow, and explain how the method changes cash flow timing, NPV and tax. **Next:** [[engineering-economics/19-cost-estimation-1|Cost Estimation 1]]: where the numbers come from.

## Related
<!-- bite: 18e36e43-9b1d-4d20-8864-88fe02339dca -->

- Previous: [[engineering-economics/17-depreciation-3|17 — Depreciation 3]] — SYD, units of production and the other methods whose timing this lesson values.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: b6e3a9db-e1a8-4194-8c98-d7eebd49cdce -->

**Level:** Beginner to intermediate. **Covers:** the tax saving from depreciation, other tax points, the annual cash flow formula, the present value of tax savings by method, how the method affects cash flow, NPV and tax, and inflation in project cash flows, in four formula-first worked examples (a fresh tax-saving calculation, the lesson cash-flow year step by step, straight-line-versus-SYD timing valued today, and a fresh after-tax cash flow year), each pictured, with pitfalls and limits bites and a worked-problems quiz.

**Where it sits:** lesson 18 of 38, part 4 of 4 on depreciation, and the end of part 4.

**Source:** the author's own GEG 501 note, sections 7 and 14.5. The straight line and SYD tax-saving comparison, and the three-point answer on cash flow, NPV and tax, were added for this lesson.
