---
id: 1fb50aa9-611a-41a5-8b8f-295e6e5ba7e9
---

# Time Value of Money 1: Why Money Has Time Value

Would you rather have ₦100,000 today or ₦100,000 in one year? You would take it today — and the time value of money is the idea that a naira today is worth more than a naira in the future, so money at different times can't be added up directly.

## Before you start
<!-- bite: 2fe39fdf-cbee-48ed-b208-532232b626e1 -->

You should have read [[engineering-economics/03-cost-concepts-2|Cost Concepts 2]].

After this lesson you will be able to:

1. give the four reasons a naira today is worth more than a naira in the future;
2. define present value, future value, discounting, compounding and cash flow;
3. draw a cash flow diagram for a simple loan, following the conventions.

## What the time value of money is
<!-- bite: 6276757f-3724-4143-987e-bb9317500d4d -->

Costs and benefits in a project happen at different times, so you cannot add them up directly. Time value of money gives you the rules to bring them to the same point in time first. Everything after this lesson depends on it.

**Core idea:** a naira today is worth more than a naira in the future. It is like "a bird in the hand is worth ten in the bush".

If someone offers you ₦100,000 today or ₦100,000 in one year, you'd take it today, no long thing. This lesson explains why, and the next one puts numbers on how much more it's worth.

## Think of it like this
<!-- bite: 96b563b9-5804-4eef-9ed4-8f7bfdd03f7c -->

Plant a seed today and you can eat from the tree years later; plant it next year and the tree — and the fruit — arrive a year later too. Money behaves the same way: a naira in your hand today can be planted, in a savings account or a project, and grow. The same naira promised next year has had no time to grow, and by the time it arrives prices may have risen meanwhile.

**Where the analogy stops working.** A tree grows by nature; money only grows if something earns a return on it, and the rate of that growth is the next lesson's whole subject. The picture explains why timing matters — it does not tell you how much more today is worth.

## Four reasons money has time value
<!-- bite: 5d698c69-7c15-43e7-9c67-9cff61519900 -->

1. **Interest:** money today can be invested to earn a return.
2. **Inflation:** prices rise, so the same naira buys less later.
3. **Opportunity cost:** money locked in one project cannot be used elsewhere.
4. **Risk:** future cash flows are uncertain, while what you hold today is certain.

So the value of money depends on time. Interest is simply the rent paid for using someone's money.

Notice opportunity cost from lesson 02 showing up again. Each of the four reasons gets its own lessons later: interest in lessons 05 to 08, inflation in 09 and 10, risk in 22 to 25.

## Terms used in the time value of money
<!-- bite: c5aeff19-cda0-4509-9baf-8e2f40dc8189 -->

1. **Present value (PV or P):** This is what a future sum is worth today.
2. **Future value (FV or F):** This is what a present sum will grow to when invested.
3. **Discounting:** This is converting future cash flows to present value. You move money *back* in time.
4. **Compounding:** This is projecting present money into the future. You move money *forward* in time.
5. **Cash flows:** These are the series of inflows (benefits) and outflows (costs) over time.
6. **Salvage value:** This is what you get when you sell the equipment at the end of its life — an inflow at the end, drawn as its own arrow.

## The cash flows in a project
<!-- bite: f5f46a33-13d7-484d-9f05-f7f2c2cc3c00 -->

A project's money movements fall into these groups:

- **First cost:** the cost to build or buy and install.
- **Operations and maintenance (O&M):** yearly costs like power, labour and minor repairs.
- **Salvage value:** what you get when you sell the equipment at the end.
- **Revenues:** yearly receipts from sales.
- **Overhaul:** a big expense during the asset's life.

To see all of these at a glance, engineers draw them on a time line.

## The cash flow diagram
<!-- bite: 6d8eb3e8-1074-4c4b-bd06-7bd82b279db0 -->

A **cash flow diagram** draws a project's cash flows on a time line. Rules:

- Draw a horizontal line divided into periods. A downward arrow is a cost, an upward arrow is a benefit, drawn to scale.
- The end of period t is the same point as the start of period t+1.
- Rent, lease and insurance are usually start-of-period flows. O&M, salvage, revenue and overhaul are end-of-period flows.
- Time 0 is your choice (when you analyse, when funding is approved, or when construction starts).
- One person's outflow is another person's inflow.
- Show two cash flows in the same year separately, so each links back to the problem statement.

## Example: a two-year loan
<!-- bite: 9137439d-df92-4a4a-a373-1dc7b4d888d4 -->

**Formula.** Interest for a year is charged on what is still owed at the start of that year: $\text{interest} = i \times \text{balance owed}$, and each repayment here is half the principal plus that year's interest.

**Knowns:** borrow ₦1,000 at $i = 8\%$; repay half the principal at the end of year 1 and the other half at the end of year 2. **Want:** the cash flow at the end of year 1 $=?$ and at the end of year 2 $=?$, from the borrower's side.

**Put in the values:** year 1 interest $= 0.08 \times 1{,}000 = 80$, so the year-1 repayment is $500 + 80 = \mathbf{580}$. Only ₦500 is still owed in year 2, so year 2 interest $= 0.08 \times 500 = 40$, and the year-2 repayment is $500 + 40 = \mathbf{540}$.

| Year | Cash flow |
| --- | --- |
| 0 | +1,000 |
| 1 | −580 (500 principal + 80 interest) |
| 2 | −540 (500 principal + 40 interest) |

The interest falls in year 2 because you only owe ₦500 by then: 8% of 500 is 40.

## Drawing the loan
<!-- bite: 7b1b6c45-3700-451e-bdc2-a4c0ab8783ff -->

Here is the same loan as a cash flow diagram, from the borrower's side. The ₦1,000 you receive is an upward arrow at time 0. Each repayment is a downward arrow at the end of its year.

![Cash flow diagram of a 1,000 naira loan at 8 percent from the borrower's side: an upward arrow of 1,000 at year 0, a downward arrow of 580 at year 1 and a downward arrow of 540 at year 2](images/ee-cash-flow-loan.svg)

From the bank's side every arrow flips: one person's outflow is another person's inflow.

## Worked example 2: a fresh loan, same rule
<!-- bite: d63a09e8-664b-4cea-9e13-ef4dda73d5db -->

**Formula.** The same rule: interest on the balance still owed, plus half the principal each year.

**Knowns:** borrow ₦4,000 at $i = 6\%$; repay half the principal at the end of each year. **Want:** the year-1 and year-2 repayments, from the borrower's side $=?$

**Put in the values:** year 1 interest $= 0.06 \times 4{,}000 = 240$, repayment $= 2{,}000 + 240 = \mathbf{2{,}240}$ downward. Year 2 still owes ₦2,000, interest $= 0.06 \times 2{,}000 = 120$, repayment $= 2{,}000 + 120 = \mathbf{2{,}120}$ downward. Notice the same fall as the ₦1,000 loan: the second year's interest is charged on half as much.

![Cash flow diagram of a 4,000 naira loan at 6 percent from the borrower side: an upward arrow of 4,000 at year 0, a downward repayment of 2,240 at the end of year 1 (half the principal plus interest on the full 4,000) and a downward repayment of 2,120 at the end of year 2 (half the principal plus interest on the 2,000 still owed)](images/ee-04-loan-fresh.svg)

## Worked example 3: the same loan, the other chair
<!-- bite: 7b3921da-2fe7-4da2-83e5-52633d68a78a -->

**Knowns:** the ₦4,000 loan at 6% from worked example 2, now drawn from the lender's side. **Want:** every arrow $=?$

**Put in the values:** nothing arithmetical changes — $2{,}240$ and $2{,}120$ stay the same amounts — but every arrow flips. The lender's ₦4,000 at year 0 goes **down** (money out), and the repayments come **up** at the ends of years 1 and 2. One person's outflow is another person's inflow; a diagram without a stated side is only half drawn.

![The same 4,000 naira loan at 6 percent drawn from the lender side: a downward arrow of 4,000 at year 0 when the money leaves the bank, and upward arrows of 2,240 at the end of year 1 and 2,120 at the end of year 2 when the repayments come back; every arrow is the opposite way round from the borrower side](images/ee-04-lender-side.svg)

## Worked example 4: start-of-period rent, end-of-period revenue
<!-- bite: 4f62d016-c9cf-4ba4-a618-3dc2ede5131b -->

**Formula.** Placement first, arithmetic second: rent, lease and insurance sit at the **start** of each period; operations, maintenance, revenue and salvage sit at the **end**.

**Knowns:** rent of ₦120,000 a year is paid on the first day of each year for 3 years; revenue of ₦250,000 arrives at the end of each year. **Want:** where each arrow goes $=?$

## Worked example 4 continued: placing the arrows
<!-- bite: 5d658302-4607-4ae4-82a8-1f381b4c42ce -->

**Put in the values:** rent arrows sit at years $0$, $1$ and $2$ — the starts of years 1, 2 and 3 — pointing down. Revenue arrows sit at years $1$, $2$ and $3$ — the ends — pointing up. The two rows use one scale, so ₦250,000 towers over ₦120,000 exactly as it should. Putting the rent at years $1$, $2$ and $3$ would move every payment a full year later and change its value; the next lessons price that difference.

![Start-of-period and end-of-period flows on one project: rent of 120,000 a year is paid at the start of each year, so its downward arrows sit at years 0, 1 and 2, while revenue of 250,000 a year arrives at the end of each year, so its upward arrows sit at years 1, 2 and 3; the two rows use the same naira scale](images/ee-04-timing.svg)

## Common pitfalls
<!-- bite: b25c7a1f-8692-4fbf-90ef-0d2b75b4424d -->

1. **Adding money from different years.** ₦1,000 now and ₦1,120 in two years can't be added as if they were the same kind of naira. Bring them to one time first.
2. **Arrow direction.** Down is a cost, up is a benefit, and it depends on whose side you're drawing.
3. **Putting a yearly O&M cost at the start of the year.** Unless the question says otherwise, O&M, revenue and salvage sit at the end of the period.

## Common pitfalls continued
<!-- bite: c345678b-7043-45f4-92fa-c1a60ebedb48 -->

4. **Charging year-2 interest on the original loan.** In worked examples 1 and 2 the second year owes only half the principal, so its interest halves. Interest is on the balance still owed.
5. **Flipping sides halfway through one diagram.** Pick borrower or lender (or owner) and stay there. Worked example 3 is the same loan drawn twice, not one diagram with mixed arrows.
6. **Merging two flows in the same year into one arrow.** Salvage of ₦5,000 beside earnings of ₦20,000 at year 3 stays as its own arrow, so each amount can be traced back to the problem statement.

We know *why* money has time value. Next lesson, interest tells us *how much*: simple interest, compound interest, and what it means for two sums to be equivalent.

## Limits: what a cash flow diagram cannot show
<!-- bite: 161a73c0-f380-4d8a-b446-8b5d532d44b3 -->

- **A diagram shows amounts and timing, not worth.** ₦2,240 at year 1 and ₦2,120 at year 2 are drawn to scale, but the picture alone does not say what either is worth today. That conversion is lessons 05 to 08.
- **Arrow heights are only as honest as their scale.** The two rows in worked example 4 share one scale deliberately. Two diagrams drawn at different scales, compared side by side, will lie to your eyes even when every number is right.
- **Tax, inflation and risk are not drawn.** A diagram built from pre-tax cash flows at steady prices is a first sketch of a project, not the project. Inflation gets its numbers in lessons 09 and 10, risk in lessons 22 to 25.

## Check your understanding
<!-- bite: 7edd26f9-1334-4744-bba5-64ede3b17a56 -->

Try each one before you open the answer.

1. <!-- q: mcq id="a2ac4af6" -->
   Which of these is NOT one of the four reasons a naira today is worth more than a naira in the future?

   - [ ] Interest
   - [ ] Inflation
   - [ ] Risk
   - [x] Depreciation

   <details><summary>Answer</summary>

   Depreciation. The four reasons are interest, inflation, opportunity cost and risk.

   </details>

2. <!-- q: gap id="6e38e159" answers="discounting;compounding" -->
   Fill in the gaps. Converting future cash flows to present value is called ___. Projecting present money into the future is called ___.

   <details><summary>Answer</summary>

   Discounting moves money back to the present. Compounding moves it forward into the future.

   </details>

3. <!-- q: exact id="1b13256e" answer="-1200" accept="1200|-₦1,200|₦1,200|-1,200|1,200" -->
   You borrow ₦2,000 at 10%. At the end of year 1 you repay half the principal plus that year's interest. What is your cash flow at the end of year 1, in naira, as a signed number from your side?

   <details><summary>Answer</summary>

   −1,200: 1,000 of principal plus 10% of 2,000 = 200 interest. It is an outflow for you, so it is negative.

   </details>

4. <!-- q: exact id="ef1f6725" answer="-1100" accept="1100|-1,100|1,100" -->
   You borrow ₦2,000 at 10%. You repay half the principal plus interest at the end of year 1, and the other half plus interest at the end of year 2. What is your cash flow at the end of year 2, in naira, as a signed number from your side?

   <details><summary>Answer</summary>

   −1,100: the last 1,000 of principal plus 10% of the 1,000 still owed = 100 interest.

   </details>

5. <!-- q: sketch id="5308a1b7" -->
   A machine costs ₦50,000 at time 0, earns ₦20,000 at the end of each of years 1 to 3, and is sold for ₦5,000 at the end of year 3. Draw its cash flow diagram from the owner's side.

   <details><summary>Answer</summary>

   ![Cash flow diagram of a 50,000 naira machine: a downward arrow of 50,000 at year 0, upward arrows of 20,000 at years 1, 2 and 3, and a separate upward arrow of 5,000 salvage at year 3](images/ee-cash-flow-machine.svg)

   What to check:
   - a horizontal time line marked 0, 1, 2, 3;
   - one downward arrow of 50,000 at time 0 (a cost);
   - upward arrows of 20,000 at the ends of years 1, 2 and 3;
   - the 5,000 salvage drawn as its own upward arrow at year 3, not added to the 20,000.

   </details>

6. <!-- q: open id="78f8cef6" -->
   Why can't you add up a project's costs and benefits directly when they happen in different years?

   <details><summary>Answer</summary>

   Because a naira at one time is not worth the same as a naira at another. Money today can earn interest, inflation reduces what money buys later, money locked in one project has an opportunity cost, and future cash flows are uncertain. So the cash flows must first be brought to the same point in time (discounted or compounded) before they can be added or compared.

   </details>

## Check your understanding: worked problems
<!-- bite: d859575b-16d1-4a4d-a535-b3aa36c12b7c -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="00277417" answer="-3300" accept="3300|-3,300|3,300" -->
   You borrow ₦6,000 at 5%. At the end of year 1 you repay half the principal plus that year's interest. From your side, what is your cash flow at the end of year 1, in naira, as a signed number?

   <details><summary>Answer</summary>

   Interest $= 0.05 \times 6{,}000 = 300$; repayment $= 3{,}000 + 300 = 3{,}300$ out, so $\mathbf{-3{,}300}$.

   </details>

2. <!-- q: exact id="5c3de643" answer="-3150" accept="3150|-3,150|3,150" -->
   You borrow ₦6,000 at 5% and repay half the principal plus interest at the end of year 1, and the other half plus interest at the end of year 2. From your side, what is your cash flow at the end of year 2, in naira, as a signed number?

   <details><summary>Answer</summary>

   Only ₦3,000 is still owed, so interest $= 0.05 \times 3{,}000 = 150$; repayment $= 3{,}000 + 150 = 3{,}150$ out, so $\mathbf{-3{,}150}$.

   </details>

3. <!-- q: mcq id="851ec814" -->
   An insurance premium of ₦80,000 is paid on 1 January every year for a 3-year project that starts at time 0 on 1 January. Where do its arrows belong on the cash flow diagram?

   - [x] At the start of each period: years 0, 1 and 2, pointing down
   - [ ] At the end of each period: years 1, 2 and 3, pointing down
   - [ ] All three payments combined at year 3

   <details><summary>Answer</summary>

   At the start of each period — years 0, 1 and 2 — because insurance (like rent and leases) is a start-of-period flow, and the first payment is due at time 0 itself.

   </details>

4. <!-- q: sketch id="4c31a18f" -->
   A pump costs ₦36,000 at time 0, earns ₦15,000 at the end of each of years 1 to 3, and is sold for ₦4,000 at the end of year 3. Draw its cash flow diagram from the owner's side.

   <details><summary>Answer</summary>

   ![Cash flow diagram of a pump costing 36,000 naira at time 0: a downward arrow of 36,000 at year 0, upward arrows of 15,000 at the ends of years 1, 2 and 3, and a separate upward arrow of 4,000 salvage at the end of year 3, drawn beside the year-3 earnings rather than added to them](images/ee-04-pump-sketch.svg)

   What to check:
   - a horizontal time line marked 0, 1, 2, 3;
   - one downward arrow of 36,000 at time 0 (a cost);
   - upward arrows of 15,000 at the ends of years 1, 2 and 3;
   - the 4,000 salvage drawn as its own upward arrow at year 3, not added to the 15,000.

   </details>

## Before moving on
<!-- bite: 1f798ed2-768a-4e8d-903f-83dfc7cf6634 -->

You can explain why money has time value, use the key terms, and draw a cash flow diagram. **Next:** [[engineering-economics/05-time-value-of-money-2|Time Value of Money 2]]: simple interest, compound interest and equivalence.

## Related
<!-- bite: e6856c9c-b9bd-4f67-af4d-bdde3935837b -->

- Previous: [[engineering-economics/03-cost-concepts-2|03 — Cost Concepts 2]] — the cost types and cost sheet that cash flows are built from.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: 0e8337bb-ccea-4125-8c9e-1197d96c110c -->

**Level:** Beginner. **Covers:** the core idea of time value, its four reasons, the key terms, the kinds of project cash flow, the cash flow diagram conventions and worked examples (the ₦1,000 loan, a fresh ₦4,000 loan, the same loan from the lender's side, and start- versus end-of-period placement), each pictured, with pitfalls extended to six, a limits bite, and a worked-problems quiz including a fresh pump sketch.

**Where it sits:** lesson 04 of 38, part 1 of 2 on the time value of money.

**Source:** the author's own GEG 501 note, section 3. The diagrams come from `scripts/diagrams/engineering_economics.py`.
