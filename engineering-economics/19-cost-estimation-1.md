---
id: 4451bae5-96fe-4229-8e21-fa5b3eec8ab4
---

# Cost Estimation 1: Why Estimate, and Judgement-Based Methods

Before anyone builds anything, how do you know roughly what it will cost — and how wrong can that guess be? Cost estimation is the systematic process of forecasting the financial resources needed to complete a project, produce a product or deliver a service over its life cycle.

## Before you start
<!-- bite: dae91c71-e5c3-4f26-9a62-cefdd6e06bd5 -->

You should know the kinds of cost from [[engineering-economics/02-cost-concepts-1|Cost Concepts 1]], and have finished part 4.

After this lesson you will be able to:

1. define cost estimation, say what it is used for, and what poor estimates lead to;
2. list the costs a project estimate must cover, and the three things that decide which technique to use;
3. use expert judgement and analogy estimation, with their advantages and limits.

## What cost estimation is
<!-- bite: 45d9b315-2424-4a8d-b751-823bd19fb493 -->

Every method in parts 2 to 4 needs numbers for first cost, yearly cost and salvage value. Cost estimation is how you get those numbers, so a weak estimate makes the whole analysis meaningless.

You can do a perfect present worth calculation, but if the first cost you put in was a guess that's 40% too low, the answer is perfectly wrong. Garbage in, garbage out.

**Definition:** cost estimation is the systematic process of forecasting the financial resources needed to complete a project, produce a product or deliver a service over its life cycle.

## Think of it like this
<!-- bite: 589c8c2e-87c0-44b9-9862-90725ba8c3b7 -->

A builder asked for a rough price on a house he has not designed yet will not count every nail. He thinks of the last similar house on the same street, what it cost, and how this one differs — bigger plot, better finishes — and lands on a range. Early estimate, rough and honest about its roughness. Only when drawings exist does he count bolts. Cost estimation is that builder's judgement, systematised: rough methods early, detailed methods later, matching the precision to the stage.

**Where the analogy stops working.** A builder's memory can be biased by the last job that went wrong (or the client he wants to impress). Systematic estimation exists to discipline exactly that: state the method, show the similar projects behind it, and carry a range instead of a single hopeful number.

## Terms used in cost estimation
<!-- bite: 488593e3-9781-41cc-9d88-1213fca78cf3 -->

1. **Cost estimation**: This is the systematic process of forecasting the financial resources needed to complete a project, produce a product or deliver a service over its life cycle.
2. **Cost overrun**: This is actual cost coming in above the estimate. With project abandonment and inefficient resource use, it is one of the three results of poor estimates.
3. **Initial (capital) cost**: This is land, equipment, installation and commissioning — the spend before operation starts.
4. **Operating and maintenance (O&M) cost**: This is the yearly running spend: labour, energy and fuel, repairs and spare parts, insurance and administration.
5. **Expert judgement**: This is estimating from experienced engineers' or managers' knowledge of similar past work. Fast and cheap, but subjective.
6. **Analogy estimation**: This is also called comparative estimation: $\text{Estimated cost} = \text{cost of similar project} \times \text{adjustment factor}$, where the factor scales for how the new project differs.

## What it is used for, and what goes wrong
<!-- bite: 47874929-aa86-4be4-8fb0-26fe89454057 -->

**It is used for:** project feasibility analysis, capital budgeting, comparing alternative projects, pricing and bidding, and budget control and cost management.

**Poor estimates lead to:** cost overruns (actual cost above the estimate), project abandonment and inefficient use of resources.

Abandoned projects are a familiar sight on Nigerian roads: a half-built flyover, a hospital with no roof. Many of them started with an estimate that was far too low.

## Costs to estimate
<!-- bite: f30ab31e-7e5f-4178-86b8-8cc563d8f4fd -->

1. **Initial (capital) cost:** land, equipment, installation, commissioning.
2. **Operating and maintenance (O&M) cost:** labour, energy and fuel, repairs and spare parts, insurance, administration.
3. **Fixed vs variable cost** (lesson 02).
4. **Direct vs indirect cost** (lesson 02).

Which technique you use depends on the **project stage**, the **data available** and the **accuracy you need**. They range from simple judgement to quantitative methods.

At the idea stage you might only need "about ₦500 million". Before signing a contract you need every bolt counted. So there are three families of technique: qualitative (A), quantitative (B, lesson 20) and detailed (C, lesson 20).

## Seeing the technique choice
<!-- bite: b34cf490-7a48-4467-89f5-e03cc82cecbc -->

![Choosing a cost estimation technique from three questions: at the idea stage with little data use expert judgement, when a similar project was already built use analogy estimation, and when the design and data are detailed use the formula and detailed methods of the next lessons](images/ee-19-technique-choice.svg)

Stage, data and required accuracy pick the technique — never habit. The two judgement methods below are the idea-stage tools; lesson 20's formula methods take over once data exists.

## A1. Expert judgement
<!-- bite: d9175061-2054-473e-b188-36dc80855ccf -->

You rely on the experience and intuition of experts: consult experienced engineers or managers, use historical knowledge, and adjust for the situation.

**Example:** an engineer estimates a small water treatment plant at about ₦450M from similar past projects.

- **Advantages:** fast, cheap, useful when data is scarce.
- **Limits:** very subjective, prone to bias and optimism.

## Worked example 1: expert judgement as a range, not a number
<!-- bite: b03274ec-4c61-44a9-a532-28a5f585a8ae -->

**Formula.** Collect independent expert estimates, take the middle judgement as the working estimate, and keep the range as the honesty check.

**Knowns:** three experienced engineers estimate the same small water treatment plant at ₦380M, ₦450M and ₦520M. **Want:** the working estimate $=?$

**Put in the values:** the middle judgement is $\mathbf{₦450M}$ — also the range midpoint, $\frac{380 + 520}{2} = ₦450M$, which is the single figure in the A1 example above. But the $\pm ₦70M$ spread around it is the real information: at idea stage, quote "about ₦450M, plausibly ₦380–520M", not a false-precision ₦450,000,000.

![Three experts estimate the same water treatment plant at 380, 450 and 520 million naira: the middle judgement of 450 million naira, also the midpoint of the range 380 to 520, is the working estimate, while the spread itself warns how unsure the idea stage is](images/ee-19-experts.svg)

## A2. Analogy (comparative) estimation
<!-- bite: 1118a1ee-488c-464b-b69c-2458cd219731 -->

You estimate by comparing with similar completed projects. You take the cost of the similar project and scale it by how the new one differs:

$$\text{Estimated cost} = \text{Cost of similar project} \times \text{adjustment factor}$$

**Example:** a 5 km road cost ₦1M, so a 7 km road is estimated at 1M × 7/5 = ₦1.4M. The adjustment factor is 7/5.

- **Advantages:** simple, useful in early planning.
- **Limits:** accuracy depends on how similar the projects are, and it ignores technology change.

Both of these lean on someone's judgement. The next lesson's techniques replace judgement with formulas built from data, which makes them more objective.

> Your lecturer said the test on this topic is a combination of fill-in-the-gap and objective questions, so learn the definitions and formulas in lessons 19 to 21 word for word.

## Worked example 2: analogy scaling, fresh figures
<!-- bite: 1ace5b1e-d783-4bb3-9061-751ff7ec17f4 -->

**Formula.** $\text{Estimated cost} = \text{cost of similar project} \times \text{adjustment factor}$.

**Knowns:** a similar completed $6$ km road cost ₦18,000,000; the new road is $11$ km on similar ground. **Want:** the adjustment factor $=?$ and the estimate $=?$

## Worked example 2 continued: scaling to 11 km
<!-- bite: bd2526c2-2fe4-45a3-b202-e11925032b40 -->

**Put in the values:** adjustment factor $= \frac{11}{6}$, so estimate $= 18{,}000{,}000 \times \frac{11}{6} = \mathbf{₦33{,}000{,}000}$. The lesson's $5$ km at ₦1M scaled to $7$ km ($1\text{M} \times 7/5 = ₦1.4$M) is the identical multiplication with smaller numbers — and the identical weakness: it assumes cost grows in exact proportion to length, which lesson 20's capacity methods will question.

![Analogy estimation of a road: a similar completed 6 kilometre road cost 18,000,000 naira, so scaling by the adjustment factor 11 over 6 estimates the new 11 kilometre road at 33,000,000 naira](images/ee-19-analogy.svg)

## Worked example 3: choosing the technique, three traced cases
<!-- bite: b36f2bf4-949f-4fb7-b4e7-ead2fbe9f3fc -->

**Formula.** Stage + data + accuracy needed → technique (the flowchart above). Trace each case through the three questions:

1. **Idea stage, no similar project, rough figure needed for a feasibility note:** stage early, data scarce, accuracy low → **expert judgement**. Quote a range (worked example 1), not a point.
2. **A twin plant was built two years ago and its cost records survive; concept design exists:** stage early-mid, data = one good analogue, accuracy medium → **analogy estimation** with the adjustment factor, stated openly.
3. **Detailed design finished, bids being prepared, contract price needed:** stage late, data detailed, accuracy high → **detailed (bottom-up) estimation** from lesson 20. Judgement methods here would be negligence dressed as speed.

The technique is chosen by the questions, never by which answer the estimator hopes for — that ordering is the whole discipline of this lesson.

## Common pitfalls
<!-- bite: dc92dc88-7ef7-43a5-967d-8cbf2cbaa624 -->

1. **Quoting a judgement estimate as an exact figure.** "₦450M" from experts is a range midpoint (worked example 1). False precision invites contracts priced on a guess.
2. **Scaling by analogy without stating the factor.** The adjustment factor *is* the estimate's argument. Hide it and nobody can challenge the scaling.
3. **Assuming costs scale in exact proportion forever.** Worked example 2's length scaling is the simple textbook form; capacity methods in lesson 20 replace the straight proportion with an exponent precisely because doubling size rarely doubles cost.
4. **Estimating first cost only.** An estimate must cover initial cost *and* O&M over the life cycle (the costs list above). A cheap-to-buy, dear-to-run plant fails exactly here.
5. **Using detailed methods at idea stage (or judgement at contract stage).** Technique follows stage, data and accuracy. Both mismatches — invented detail early, vibes late — produce confident nonsense.
6. **Ignoring optimism bias in expert judgement.** Experts anchored on budgets they must meet low-ball systematically. Ranges and independent estimates (worked example 1) are the antidote.

## Limits: judgement methods know their place
<!-- bite: 8d92e269-e788-49a0-8d60-26f4cdb68e29 -->

- **Expert judgement is only as good as the experts and their independence.** Three estimates from one office that discussed already are one estimate wearing three hats.
- **Analogy depends on similarity it cannot verify.** Ground, prices, technology and standards all drift between the analogue and the new project; the single adjustment factor bundles every one of those drifts into one multiplier.
- **Both methods are idea-stage tools.** They buy speed before data exists, at the price of accuracy. Lesson 20 replaces them with formulas and detailed build-ups as soon as the project earns the data those methods need.

## Check your understanding
<!-- bite: d705e265-232f-4b12-94f4-db74379271c4 -->

Try each one before you open the answer.

1. <!-- q: gap id="0864f293" answers="forecasting;life cycle|lifecycle" -->
   Fill in the gaps. Cost estimation is the systematic process of ___ the financial resources needed to complete a project, produce a product or deliver a service over its ___.

   <details><summary>Answer</summary>

   Forecasting; life cycle.

   </details>

2. <!-- q: exact id="895d4fdb" answer="200" accept="₦200M|200M|₦200 million|200 million" -->
   A 4 km water pipeline cost ₦80 million. Using analogy estimation, what would a similar 10 km pipeline cost, in millions of naira?

   <details><summary>Answer</summary>

   80 × 10/4 = ₦200 million. The adjustment factor is 10/4 = 2.5.

   </details>

3. <!-- q: mcq id="b67854a8" -->
   Which three things decide which estimation technique you use?

   - [ ] The interest rate, the inflation rate and the tax rate
   - [x] The project stage, the data available and the accuracy you need
   - [ ] The client, the contractor and the consultant
   - [ ] The first cost, the salvage value and the life

   <details><summary>Answer</summary>

   The project stage, the data available and the accuracy you need.

   </details>

4. <!-- q: mcq id="950e5b94" -->
   A new type of plant has never been built before and there is almost no cost data. Which technique is most useful at the idea stage?

   - [x] Expert judgement
   - [ ] Detailed (bottom-up) estimation
   - [ ] Capacity factoring with a known exponent

   <details><summary>Answer</summary>

   Expert judgement: fast, cheap and useful when data is scarce. Detailed estimation needs a detailed design, and capacity factoring needs data on similar plants.

   </details>

5. <!-- q: mcq id="57a3ce7b" -->
   What is a cost overrun?

   - [ ] When a project finishes early
   - [x] When the actual cost is above the estimate
   - [ ] When the estimate includes a contingency
   - [ ] When the project is abandoned

   <details><summary>Answer</summary>

   A cost overrun is when the actual cost is above the estimate. It is one of the three results of poor estimates, with project abandonment and inefficient use of resources.

   </details>

6. <!-- q: open id="c8fcd474" -->
   Give one advantage and one limitation each of expert judgement and analogy estimation.

   <details><summary>Answer</summary>

   Expert judgement is fast, cheap and useful when data is scarce, but it is very subjective and prone to bias and optimism. Analogy estimation is simple and useful in early planning, but its accuracy depends on how similar the projects are, and it ignores technology change.

   </details>

## Check your understanding: worked problems
<!-- bite: 8254001e-bf4d-4d01-8d08-9c8ca1a7a929 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="4f0997b5" answer="24000000" accept="24,000,000|₦24M|24M" -->
   Three similar boreholes cost ₦9 million in total. Using analogy estimation by count, what would eight such boreholes cost, in naira?

   <details><summary>Answer</summary>

   Adjustment factor $= 8/3$: $9{,}000{,}000 \times \frac{8}{3} = \mathbf{₦24{,}000{,}000}$.

   </details>

2. <!-- q: exact id="c99ea371" answer="300000000" accept="300,000,000|₦300M|300M" -->
   A similar completed plant cost ₦250 million. The new plant needs an adjustment factor of $1.2$ for its larger capacity and site. What is the analogy estimate, in naira?

   <details><summary>Answer</summary>

   $\text{Estimate} = 250{,}000{,}000 \times 1.2 = \mathbf{₦300{,}000{,}000}$.

   </details>

3. <!-- q: mcq id="29f98b01" -->
   A project has a finished detailed design and is about to go to tender, so a contract-grade cost is needed. Which technique family fits this stage?

   - [ ] Expert judgement
   - [ ] Analogy estimation alone
   - [x] Detailed (bottom-up) estimation
   - [ ] A single-point guess with no range

   <details><summary>Answer</summary>

   Detailed (bottom-up) estimation: late stage, detailed data available, accuracy needed is high — see worked example 3, case 3. Judgement methods belong to the idea stage.

   </details>

## Before moving on
<!-- bite: 9561a3af-b1c8-4852-81f2-4b46ad6607ed -->

You can define cost estimation, list what it covers and what goes wrong, and use the two judgement-based techniques. **Next:** [[engineering-economics/20-cost-estimation-2|Cost Estimation 2]]: parametric, capacity and detailed estimates.

## Related
<!-- bite: 75fa2e38-19df-4b2c-bcbf-4ef0ddb33685 -->

- Previous: [[engineering-economics/18-depreciation-4|18 — Depreciation 4]] — depreciation, tax and cash flow, which assumed the cost numbers this lesson estimates.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: 008476ce-7d48-4ba1-a318-34db80d02c42 -->

**Level:** Beginner. **Covers:** the definition and uses of cost estimation, the effects of poor estimates, the costs to estimate, what decides the technique, expert judgement and analogy estimation, in three traced worked examples (expert judgement as a range with pictured estimates, analogy scaling on fresh road figures, and three technique-choice cases traced through stage/data/accuracy), with the technique-choice flowchart pictured, pitfalls and limits bites, and a worked-problems quiz.

**Where it sits:** lesson 19 of 38, part 1 of 3 on cost estimation.

**Source:** the author's own GEG 501 note, section 8.
