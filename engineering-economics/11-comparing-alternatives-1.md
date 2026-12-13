---
id: 0647795f-4a46-429e-908e-a61e1b469747
---

# Comparing Alternatives 1: Ground Rules, MARR and Present Worth

Two machines, different prices, different earnings — which one actually leaves you better off? Comparing alternatives means bringing every option's cash flows to the same point in time, at the same interest rate, so you can see which option is worth the most.

## Before you start
<!-- bite: 6718b370-7e31-4382-b239-df11bbb0bc04 -->

You should know the P/A and P/F factors from [[engineering-economics/06-interest-factors-1|Interest Factors 1]], and sunk cost from [[engineering-economics/02-cost-concepts-1|Cost Concepts 1]].

After this lesson you will be able to:

1. tell independent, mutually exclusive and contingent alternatives apart;
2. state the four ground rules for a fair comparison, and what the MARR is and what it depends on;
3. work out the present worth of a project and use it to accept, reject or choose.

## What comparing alternatives is
<!-- bite: 2edc102d-0ccb-4876-9607-6939de0ce110 -->

Now that every cash flow can be moved to one point in time, you can compare projects. This is step 4 of the seven decision steps in lesson 01.

There are several methods, and the next four lessons cover them: present worth, annual worth, future worth, rate of return, benefit-cost ratio and payback. The methods differ in how they put the answer (a naira value today, a naira value per year, or a percentage), but a correct analysis should lead to the same decision.

Before any method, you need to know what kind of choice you're making, the rules of a fair comparison, and the interest rate to use.

## Think of it like this
<!-- bite: 837e1498-0e35-4082-a5a9-c0d594e9a693 -->

Two tailors quote to sew the same uniform. One charges less upfront but needs stitching repairs every year; the other charges more now and runs trouble-free. Comparing the upfront prices alone would crown the wrong tailor. You lay both bills out year by year, bring every future repair cost to today's money, and only then compare totals. That is all present worth is — laying the bills side by side in today's naira.

**Where the analogy stops working.** Tailor bills end when the uniform does; project comparisons must also fix the *length* of the comparison and the rate used to bring money back. Change the life or the rate and the winner can change, which is why the ground rules come before any arithmetic.

## Terms used in comparing alternatives
<!-- bite: cde529e0-e24a-4012-ba16-a61a46256ee3 -->

1. **Independent alternatives**: These are alternatives that can each be accepted or rejected on their own, such as buying a house and buying a car.
2. **Mutually exclusive alternatives**: These are alternatives where choosing one rules out the others, such as solar power or a diesel generator for the same site.
3. **Contingent alternatives**: These are alternatives whose acceptance depends on another project going ahead first, such as battery storage that only makes sense with a solar installation.
4. **Planning horizon**: This is the common period over which mutually exclusive alternatives are compared, so each option is judged over the same span of time.
5. **MARR**: This is also called the hurdle rate, cut-off rate or required rate of return. It is the minimum attractive rate of return, the lowest rate an organisation will accept on an investment.
6. **Present worth (PW)**: This is every cash flow of a project converted to time 0 and added up. The net present worth (NPW) is inflows minus outflows at that point.

## Types of alternatives
<!-- bite: 07ad9495-e764-4cd8-a202-af12b772eb23 -->

- **Independent:** each can be accepted or rejected on its own, for example buying a house and buying a car.
- **Mutually exclusive:** choosing one rules out the others, for example solar power or a diesel generator, machine A or machine B.
- **Contingent:** acceptance depends on another project going ahead first, for example battery storage depends on a solar installation.

## Ground rules before any comparison
<!-- bite: 35f9b05b-6a52-4157-bc90-5d8419378eb7 -->

1. Compare mutually exclusive alternatives with each other.
2. Use the **same planning horizon** (the same useful life, or a common period).
3. Use one consistent interest rate, the MARR.
4. Use **relevant cash flows only**: future costs and benefits. Sunk costs are ignored (lesson 02).

Rule 2 is the one people forget. A machine that lasts 3 years and one that lasts 6 years can't be compared on present worth as they stand. Lesson 12 shows how annual worth gets round it.

## MARR (minimum attractive rate of return)
<!-- bite: 1448a86c-8c42-4eda-a9f5-d5692b56817d -->

MARR is the lowest rate of return you will accept on an investment. It is the benchmark every project is measured against. Other names: hurdle rate, cut-off rate, required rate of return. It depends on:

1. **Cost of capital:** what you pay for the money you borrow or use.
2. **Expected inflation:** the loss of purchasing power.
3. **Risk of the project:** higher risk means a higher MARR.
4. **Opportunity cost:** the return from the next best alternative.

Organisations set different MARRs. Government bodies and regulated utilities usually accept lower rates than competitive industrial firms. A cost-reduction proposal may need a lower rate than a research project, because its cash flows are more certain.

A one-sentence version for an exam: the MARR is the minimum rate of return an organisation will accept on an investment, set from its cost of capital, expected inflation, the project's risk and its opportunity cost, and every project is judged against it.

## The present worth (PW) method
<!-- bite: a4be292c-b8d5-47a6-a3a9-e9c36ccf7463 -->

Convert every cash flow to time 0 and add them up. The difference between the present worth of inflows and outflows is the **net present worth (NPW)**.

Each cash flow is divided by $(1+i)$ once for every year it is away, then everything is added. For a project with a first cost, equal yearly benefits and a salvage value, that becomes:

$$PW = \sum_{t=0}^{n} \frac{CF_t}{(1+i)^t} \qquad PW = -C_0 + A\,(P/A,i,n) + S\,(P/F,i,n)$$

$C_0$ is the first cost, $A$ the yearly net benefit (or cost), $S$ the salvage value and $n$ the life.

> **Correction:** your lecture 5 writes the salvage term as S(F/P, i, n). Salvage comes at the end and you want its present value, so it is S(P/F, i, n).

## Seeing the present worth formula
<!-- bite: 0bb21bfb-0e8d-446c-9231-e045d974622b -->

![Present worth formula on a fresh project: first cost 1,800,000 naira, benefits of 520,000 naira for 4 years and salvage 150,000 naira at 10 percent give a present worth of minus 49,218 naira today, so this project is rejected at that MARR](images/ee-lonely11-pw.svg)

The PW formula above with every term on its time line: first cost negative at 0, benefits with P/A, salvage with P/F — and a negative total, so reject.

## The PW decision rules
<!-- bite: 990e6dc4-84c3-4aa4-9570-dd2dbf7f819d -->

- **One project:** PW > 0 accept (it earns more than the MARR), PW < 0 reject, PW = 0 you are indifferent.
- **Several mutually exclusive projects:** if you measure benefits, pick the highest PW. If you measure only costs, pick the least negative PW (the lowest cost).

Why does PW > 0 mean it beats the MARR? Because you discounted at the MARR. A positive PW means the project gives back everything the MARR asks for, plus that much extra in today's money.

## Worked example 1: one project, accept or reject
<!-- bite: 13067d47-7be9-49f5-ab5b-e0d929c16ffe -->

**Formula.** $PW = -C_0 + A\,(P/A,i,n) + S\,(P/F,i,n)$.

**Knowns:** $C_0 = ₦2{,}500{,}000$, $A = ₦700{,}000$ a year for $n = 5$ years, $S = ₦300{,}000$, $i = \text{MARR} = 12\%$. **Want:** $PW = ?$

## Worked example 1 continued: discounting to today
<!-- bite: 229d8600-2a54-4b0f-92e1-59e3423464ca -->

**Put in the values:** $(P/A, 12\%, 5) = 3.60477620$ and $(P/F, 12\%, 5) = 0.56742686$, so

$$PW = -2{,}500{,}000 + 700{,}000 \times 3.60477620 + 300{,}000 \times 0.56742686 = \mathbf{₦193{,}571.40}$$

PW is positive, so **accept**: discounted at the 12% MARR, the project pays back its cost and leaves ₦193,571 of extra value in today's money.

![Present worth of a single machine at a 12 percent MARR: first cost of 2,500,000 naira at year 0, net benefits of 700,000 naira at the ends of years 1 to 5, salvage of 300,000 naira at year 5, giving a present worth of 193,571 naira today, so the project is accepted](images/ee-11-single-pw.svg)

## Worked example 2: Machine A or Machine B
<!-- bite: af7aa656-95a7-4368-a1bd-fb1d478a3eca -->

**Formula.** The same $PW = -C_0 + A\,(P/A,i,n)$ for each machine, over the same $n = 4$ years.

**Knowns (lecture 5):** Machine A: $C_0 = ₦3{,}000{,}000$, $A = ₦1{,}200{,}000$ a year. Machine B: $C_0 = ₦4{,}200{,}000$, $A = ₦1{,}700{,}000$ a year. MARR $= 10\%$. **Want:** $PW(A) = ?$ and $PW(B) = ?$

## Worked example 2 continued: both machines discounted
<!-- bite: e7255346-0552-42b7-9d56-3e96c45c31da -->

**Put in the values:** $(P/A, 10\%, 4) = 3.16986545$, so

- $PW(A) = -3{,}000{,}000 + 1{,}200{,}000 \times 3.16986545 = \mathbf{₦803{,}838.54}$
- $PW(B) = -4{,}200{,}000 + 1{,}700{,}000 \times 3.16986545 = \mathbf{₦1{,}188{,}771.26}$

(Your lecture's rounded table factor $3.1699$ gives ₦803,880 and ₦1,188,830 — the same answers to table rounding.)

PW(B) is bigger, so Machine B is preferred. Both lives are 4 years, so the comparison is fair.

## Seeing worked example 2
<!-- bite: 812fa80f-2ce3-4402-bbac-ca804cf701d4 -->

![Two mutually exclusive machines over 4 years at 10 percent on one shared naira scale: machine A costs 3,000,000 naira at year 0 and returns 1,200,000 naira a year, machine B costs 4,200,000 naira and returns 1,700,000 naira a year; with exact factors their present worths are 803,839 naira for A and 1,188,771 naira for B, so B is chosen](images/ee-11-machines-ab.svg)

## Worked example 3: benefits against costs, the dump truck
<!-- bite: b5f36138-723a-4f74-8650-bc1e5fcd39b0 -->

**Formula.** $NPW = PW(\text{benefits}) - PW(\text{costs})$, with $PW(\text{costs}) = C_0 + \text{yearly cost}\,(P/A,i,n) - S\,(P/F,i,n)$.

**Knowns (slides):** $i = 9\%$, $n = 10$; first cost $\$50{,}000$, operating cost $\$2{,}000$ a year, income $\$9{,}000$ a year, salvage $\$10{,}000$. $(P/A, 9\%, 10) = 6.41765770$, $(P/F, 9\%, 10) = 0.42241081$. **Want:** NPW $=?$ and the minimum yearly benefit $=?$

## Worked example 3 continued: benefits against costs
<!-- bite: 6b9e2657-3f67-4585-a053-8a7a26ae818b -->

**Put in the values:**

- PW of benefits $= 9{,}000 \times 6.41765770 = \$57{,}758.92$.
- PW of costs $= 50{,}000 + 2{,}000 \times 6.41765770 - 10{,}000 \times 0.42241081 = \$58{,}611.21$.
- $NPW = 57{,}758.92 - 58{,}611.21 = \mathbf{-\$852.29}$, so do **not** invest.

The minimum yearly benefit that makes NPW zero is $\frac{58{,}611.21}{6.41765770} = \mathbf{\$9{,}132.80}$ a year — the same rearrangement as worked example 4, next.

> **Correction:** the slides give $9,312.44. 58,612 ÷ 6.418 = $9,132.44 (two digits swapped), on the slides' rounded factors.

## Seeing worked example 3
<!-- bite: 2273716d-3c5c-46f3-8cb9-9d8a414a7a00 -->

![Dump truck present worths at 9 percent with exact factors: present worth of benefits 57,759 dollars against present worth of costs 58,611 dollars, a net present worth of minus 852 dollars, so the truck is not bought at a yearly benefit of 9,000 dollars; the break-even yearly benefit is 9,133 dollars](images/ee-11-dump-truck.svg)

## Worked example 4: rearranging PW = 0 for the minimum benefit
<!-- bite: 2b971251-de95-41c2-aeea-47245f91e82b -->

**Formula.** Set $PW = -C_0 + A\,(P/A,i,n) + S\,(P/F,i,n) = 0$ and rearrange for $A$: $A = \frac{C_0 - S\,(P/F,i,n)}{(P/A,i,n)}$.

**Knowns:** $C_0 = ₦800{,}000$, $S = ₦100{,}000$ at year 5, $i = 10\%$, $n = 5$. **Want:** the minimum yearly benefit $A = ?$

## Worked example 4 continued: solving for A
<!-- bite: ba486cc5-0d5e-4126-a328-96920427b849 -->

**Put in the values:** $(P/F, 10\%, 5) = 0.62092132$ and $(P/A, 10\%, 5) = 3.79078677$, so

$$A = \frac{800{,}000 - 100{,}000 \times 0.62092132}{3.79078677} = \frac{737{,}907.87}{3.79078677} = \mathbf{₦194{,}658.24}$$

Any yearly benefit above ₦194,658 makes PW positive; below it, reject. Note the salvage term *shrinks* what the yearly benefit must cover — forgetting it overstates the hurdle.

![Finding the minimum yearly benefit that makes present worth zero: first cost 800,000 naira, salvage 100,000 naira at year 5, interest 10 percent over 5 years, and the equal yearly benefit A of 194,658 naira found by rearranging the present worth formula to PW equals zero](images/ee-11-min-benefit.svg)

## Common pitfalls
<!-- bite: 24c1372a-be88-4ebf-ae7b-ac45d4da0bdf -->

1. **Comparing PWs over different lives.** PW is only fair over a common horizon. A 3-year and a 6-year machine need annual worth (next lesson), not two PWs side by side.
2. **Using the salvage term as S(F/P).** Salvage arrives at the end; you want its value *today*, so it is $S\,(P/F,i,n)$ — the correction in the PW formula bite.
3. **Letting a sunk cost into PW.** Money already spent is in both futures and cancels. Relevant future cash flows only (ground rule 4).
4. **Discounting each alternative at its own rate.** One consistent MARR for every option, or the comparison is rigged before it starts.
5. **Reading a negative cost-only PW as "reject everything".** When only costs are known and the job must be done, pick the least negative PW — the cheapest way to do a necessary job.
6. **Stopping at PW = 0 as failure.** Zero means the project exactly earns the MARR — indifferent, not a loss. The sign conventions only bite away from zero.

## The limit of present worth
<!-- bite: 14d9bdb4-07f6-4244-95f8-e73780e5f9ce -->

**Limit of PW:** it only compares fairly when the alternatives have the same life. For different lives, use annual worth.

That's the next lesson: annual worth turns everything into a naira amount per year, so a 3-year machine and a 6-year machine can finally be compared.

## Check your understanding
<!-- bite: fcc98eef-ad46-44c6-8660-917363fadad1 -->

Try each one before you open the answer.

1. <!-- q: mcq id="642a4ffa" -->
   A firm can install either a solar system or a diesel generator to power its site, but not both. What type of alternatives are these?

   - [ ] Independent
   - [x] Mutually exclusive
   - [ ] Contingent

   <details><summary>Answer</summary>

   Mutually exclusive: choosing one rules out the other.

   </details>

2. <!-- q: mcq id="a4a0a761" -->
   Which of these does the MARR NOT depend on?

   - [ ] The cost of capital
   - [ ] The project's risk
   - [ ] Expected inflation
   - [x] Money already spent on a feasibility study

   <details><summary>Answer</summary>

   Money already spent is a sunk cost and affects nothing. The MARR depends on the cost of capital, expected inflation, the project's risk and the opportunity cost.

   </details>

3. <!-- q: exact id="719109da" answer="276351.09" sigfigs="4" tolerance="60" -->
   A machine costs ₦2,000,000, gives a net benefit of ₦600,000 a year for 5 years, and has a salvage value of ₦200,000 at the end of year 5. The MARR is 12%, so (P/A, 12%, 5) = 3.6048 and (P/F, 12%, 5) = 0.5674. What is its present worth, in naira?

   <details><summary>Answer</summary>

   PW = −2,000,000 + 600,000 × 3.6048 + 200,000 × 0.5674 = −2,000,000 + 2,162,880 + 113,480 ≈ ₦276,350. It is positive, so accept: it earns more than 12%.

   </details>

4. <!-- q: mcq id="2e6e28dd" -->
   Two pumps do the same job for 4 years, and only their costs are known. At 10%, PW(pump X) = −₦1,475,480 and PW(pump Y) = −₦1,553,589. Which should be chosen?

   - [x] Pump X, the least negative PW
   - [ ] Pump Y, the bigger number
   - [ ] Neither, because both PWs are negative

   <details><summary>Answer</summary>

   Pump X. When you measure only costs, every PW is negative, and you pick the least negative one: the lowest cost. A negative PW doesn't mean reject here, because the job must be done anyway.

   </details>

5. <!-- q: exact id="8b578306" answer="12000" accept="12,000|₦12,000" tolerance="5" -->
   A project costs ₦50,000 and its yearly benefits run for 6 years. At the MARR, (P/A, i, 6) = 4.1667. What is the minimum yearly benefit that makes it worthwhile, in naira?

   <details><summary>Answer</summary>

   Set PW = 0: A × 4.1667 = 50,000, so A = 50,000 ÷ 4.1667 ≈ ₦12,000 a year.

   </details>

6. <!-- q: open id="a19dc9b4" -->
   Write a short note on the minimum attractive rate of return (MARR).

   <details><summary>Answer</summary>

   The MARR is the lowest rate of return an organisation will accept on an investment, and every project is judged against it. It is also called the hurdle rate, cut-off rate or required rate of return. It depends on the cost of capital, expected inflation, the risk of the project (higher risk, higher MARR) and the opportunity cost of the next best alternative. Organisations set different MARRs: government bodies and regulated utilities usually accept lower rates than competitive firms, and a more certain project (cost reduction) may need a lower rate than a risky one (research). A project is accepted when its PW at the MARR is positive, or its IRR is at least the MARR.

   </details>

## Check your understanding: worked problems
<!-- bite: ca6d0d23-4be0-4004-bdec-220030b41366 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="17a202d5" answer="50970" sigfigs="4" tolerance="20" accept="50,970|₦50,970" -->
   A machine costs ₦900,000 and gives a net benefit of ₦300,000 a year for 4 years, with no salvage value. The MARR is 10%, so $(P/A, 10\%, 4) = 3.1699$. What is its present worth, in naira?

   <details><summary>Answer</summary>

   $PW = -900{,}000 + 300{,}000 \times 3.1699 = -900{,}000 + 950{,}970 = \mathbf{₦50{,}970}$. Positive, so accept.

   </details>

2. <!-- q: mcq id="9bf1bbd3" -->
   Two mutually exclusive projects have present worths of ₦420,000 and ₦395,000 at the MARR, over the same life. Which should be chosen?

   - [ ] The ₦395,000 project, because it costs less to start
   - [x] The ₦420,000 project, because its net present worth is higher
   - [ ] Neither, because both are estimates
   - [ ] It cannot be decided without the cash flows

   <details><summary>Answer</summary>

   The ₦420,000 project. With equal lives and one MARR, the ranking is read straight off the PWs: highest PW wins.

   </details>

3. <!-- q: exact id="149b96a1" answer="171468" sigfigs="4" tolerance="20" -->
   A project costs ₦650,000, has no salvage value, and runs for 5 years. At the MARR, $(P/A, i, 5) = 3.7908$. What minimum equal yearly benefit makes its present worth zero, in naira?

   <details><summary>Answer</summary>

   Set $PW = 0$: $A \times 3.7908 = 650{,}000$, so $A = 650{,}000 \div 3.7908 \approx \mathbf{₦171{,}468}$ a year.

   </details>

4. <!-- q: mcq id="74ff4a90" -->
   Two pumps must do the same job for 5 years; only their costs are known. PW(pump A) = −₦820,000 and PW(pump B) = −₦865,000 at the MARR. Which pump should be chosen?

   - [x] Pump A, the least negative present worth
   - [ ] Pump B, because its present worth is a bigger number in size
   - [ ] Neither, because both present worths are negative

   <details><summary>Answer</summary>

   Pump A. For cost-only alternatives every PW is negative, and the least negative is the cheapest way to do the necessary job.

   </details>

## Before moving on
<!-- bite: b90f7f4f-5854-42f5-b572-df7a76f12f65 -->

You can classify alternatives, state the ground rules, explain the MARR, and accept or choose projects with present worth. **Next:** [[engineering-economics/12-comparing-alternatives-2|Comparing Alternatives 2]]: annual worth and future worth.

## Related
<!-- bite: 33b1fa41-94b7-4aae-8f9d-4247c7421783 -->

- Previous: [[engineering-economics/10-inflation-2|10 — Inflation 2]] — how inflation distorts the tax and values these comparisons use.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: 01ad0ce9-170e-4f82-b216-eaa050d2bf6e -->

**Level:** Beginner. **Covers:** types of alternatives, the four ground rules, the MARR, the present worth method and its decision rules, in four formula-first worked examples (a single-project accept/reject, the lecture's Machine A and B with exact factors, the slides' dump truck benefits-versus-costs with its correction, and rearranging PW = 0 for a minimum benefit), each pictured, with a pitfalls bite and a worked-problems quiz.

**Where it sits:** lesson 11 of 38, part 1 of 4 on comparing alternatives.

**Source:** the author's own GEG 501 note, section 6 (lecture 5 and the present worth slides).
