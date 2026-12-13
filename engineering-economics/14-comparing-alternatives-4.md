---
id: be90db6b-61ab-4e57-9b4b-40cdeb44862f
---

# Comparing Alternatives 4: Benefit-Cost Ratio, Payback and Choosing a Method

For every naira a road costs, how many naira of benefit do citizens get back? The benefit-cost ratio divides a project's discounted benefits by its discounted costs, and the payback period counts the years it takes to get the first cost back.

## Before you start
<!-- bite: f299e406-2a56-4065-a131-2037fb7a80b8 -->

You should know present worth and IRR from [[engineering-economics/11-comparing-alternatives-1|Comparing Alternatives 1]] and [[engineering-economics/13-comparing-alternatives-3|Comparing Alternatives 3]].

After this lesson you will be able to:

1. calculate a benefit-cost ratio (BCR) and use it to accept a project or choose between two;
2. calculate simple and discounted payback, return on investment and payout time, and say what each ignores;
3. pick the right comparison method for a question.

## What the benefit-cost ratio is
<!-- bite: af1870e4-ee76-4abb-a587-53df859cfce1 -->

The BCR is common for public projects such as roads, bridges and water supply. A government doesn't sell a road, so it doesn't earn a "return" in the usual sense. Instead it asks: for every naira we spend, how many naira of benefit do citizens get?

You divide the present value of the benefits by the present value of the costs:

$$BCR = \frac{PV(B)}{PV(C)}$$

- BCR > 1: accept. BCR < 1: reject. BCR = 1: break even, neither profit nor loss.
- Equivalent test: B − C ≥ 0.

## Seeing the benefit-cost ratio
<!-- bite: 639421cb-79c9-4603-b1f1-1d50774a7c41 -->

![Benefit-cost ratio on fresh figures: present value of benefits 27 billion naira against present value of costs 15 billion naira, a ratio of 1.8, so every naira of cost returns 1.80 naira of benefit](images/ee-lonely14-bcr.svg)

The ratio above, pictured: divide the green bar by the red bar — 27 over 15 is 1.8, comfortably above the accept line at 1.

## Think of it like this
<!-- bite: 2b38f46c-b098-470b-a70e-ed8a10983bdd -->

A town pays ₦12 billion to build a road. Nobody will sell tickets at a gate to repay it, so there is no "profit" in the shop sense. Instead the town asks: for every naira spent, how many naira of benefit — in time saved, accidents avoided, goods reaching market — come back? The benefit-cost ratio is that answer in one number: ₦1.50 of benefit per ₦1 of cost means the road earns its keep in value, even though no cash arrives at a till.

**Where the analogy stops working.** Road benefits are estimates, not till receipts: hours saved multiplied by a guessed value of time. The ratio is only as honest as those benefit estimates, which is why the pitfalls below matter more here than for a machine with sales invoices.

## Terms used in benefit-cost and payback
<!-- bite: 9aefbcc6-2168-444f-84b1-b9bc4532f6c5 -->

1. **Benefit-cost ratio (BCR)**: This is present value of benefits divided by present value of costs, $BCR = \frac{PV(B)}{PV(C)}$. Accept when BCR $> 1$.
2. **Incremental BCR**: This is the extra benefit divided by the extra cost of moving to the bigger project. Above $1$, the extra spending adds value.
3. **Payback period**: This is the years needed for cash inflows to recover the first cost. With equal yearly inflows, $\text{Payback} = \frac{\text{first cost}}{\text{yearly inflow}}$.
4. **Discounted payback**: This is payback worked on discounted inflows, so it is always at least as long as simple payback. Discounted cash flow rate of return (DCFROR) is the same rate as IRR.
5. **Return on investment (ROI)**: This is also called the accounting rate of return: $\text{ROI} = \frac{\text{annual profit}}{\text{fixed capital}} \times 100$. It ignores the time value of money.
6. **Payout time**: This is payback including start-up cost: $\frac{\text{fixed capital} + \text{start-up cost}}{\text{annual cash flow}}$.

## Worked example 1: the road project's ratio
<!-- bite: e2b86d16-d6ea-4fff-80f8-a772daf8d199 -->

**Formula.** $BCR = \frac{PV(B)}{PV(C)}$; accept when BCR $> 1$, equivalently $PV(B) - PV(C) > 0$.

**Knowns:** a road project has $PV(B) = ₦18$bn and $PV(C) = ₦12$bn. **Want:** $BCR = ?$

**Put in the values:** $BCR = \frac{18}{12} = \mathbf{1.5}$, so **accept**. Meaning: every ₦1 spent returns ₦1.50 in benefits.

> **Correction:** your lecture 5 writes this as "₦1.50k". It is a ratio: ₦1.50 of benefit per ₦1 of cost.

![Benefit-cost ratio of a road project: present value of benefits 18 billion naira against present value of costs 12 billion naira, a ratio of 1.5, so every naira spent returns 1.50 naira of benefit and the project is accepted](images/ee-14-bcr-road.svg)

## Worked example 2: capitalized benefits against capitalized costs
<!-- bite: 3c1ae84b-96de-494b-8dd1-c0209dd53e8e -->

**Formula.** The same test with capitalized values (lesson 08's $A/i$): $B - C$ with $C = $ first cost $+$ capitalized annual cost, and $BCR = \frac{B}{C}$.

**Knowns (FE review):** first cost $\$40$M, capitalized perpetual annual cost $\$12$M, capitalized benefit $\$49$M, no residual value. **Want:** $B - C = ?$ and $BCR = ?$

**Put in the values:** $C = 40 + 12 = \$52$M, so $B - C = 49 - 52 = \mathbf{-\$3M}$ and $BCR = \frac{49}{52} = \mathbf{0.94}$. Below $1$, so **do not undertake it** — the perpetual road costs more, in present value, than the benefits it can ever return.

![A capitalized public project that fails the benefit-cost test: capitalized benefits of 49 million dollars against capitalized costs of 52 million dollars, being 40 million first cost plus 12 million capitalized perpetual annual cost, a benefit-cost ratio of 0.94 and a net of minus 3 million dollars](images/ee-14-bcr-cap.svg)

## Worked example 3: choosing between projects by BCR — and incrementally
<!-- bite: b24192b9-c785-4eda-8699-5df130a1c056 -->

**Formula.** Each project's $BCR = \frac{PV(B)}{PV(C)}$; the incremental step is $BCR_{\text{incr}} = \frac{\Delta PV(B)}{\Delta PV(C)}$ from the smaller project to the bigger.

**Knowns (lecture 5):** mutually exclusive A: $PV(B) = 15$, $PV(C) = 10$. B: $PV(B) = 20$, $PV(C) = 14$. **Want:** both BCRs $=?$ and the incremental BCR $=?$

## Worked example 3 continued: the incremental step
<!-- bite: 43167d71-cd3e-4125-86d3-c4f8283e34cb -->

**Put in the values:** $BCR(A) = \frac{15}{10} = \mathbf{1.50}$ and $BCR(B) = \frac{20}{14} = \mathbf{1.43}$. Both acceptable. Your lecture picks A because it has the highest BCR. Incrementally: extra benefit $= 20 - 15 = 5$, extra cost $= 14 - 10 = 4$, so $BCR_{\text{incr}} = \frac{5}{4} = \mathbf{1.25}$.

## Seeing worked example 3
<!-- bite: 99d9cf14-b9a7-4a79-b4b0-7775be0181b8 -->

![Two mutually exclusive projects and the extra step between them: A has a benefit-cost ratio of 1.50, B has 1.43, but the incremental step from A to B brings 5 more benefit for 4 more cost, an incremental ratio of 1.25 above 1, so the extra spending adds value when money is not limited](images/ee-14-bcr-mutex.svg)

> **Caution (general knowledge, not from your notes):** choosing by the highest BCR alone can mislead, for the same reason as IRR in lesson 13. The incremental ratio above is $1.25 > 1$, so B adds value if money is not limited. If your exam asks you to pick "the highest BCR", follow the lecture. If it asks for the best use of money, check the incremental BCR too.

## Payback period
<!-- bite: aec11e0e-ed07-4c67-8e02-3ba3fc001422 -->

The payback period is the time needed for the cash inflows to recover the first cost. With equal yearly inflows it is just a division:

$$\text{Payback} = \frac{\text{first cost}}{\text{yearly inflow}}$$

It is simple and shows how fast you get your money back, but it ignores what happens after payback.

The **discounted payback** does the same after discounting each inflow, so it is always longer. Example from the SFPE chapter: undiscounted, sprinklers were said to pay back in 4 to 7 years, but after discounting at 10% the payback was 5 to 11 years.

The **discounted break-even period** is the same idea: the time for the cumulative *discounted* cash flow to reach zero.

## Worked example 4: payback, simple and discounted, on uneven inflows
<!-- bite: f3deb04e-6ccf-4d94-81f9-d6ae08ac229e -->

**Formula.** Simple payback: the year cumulative inflow reaches the first cost (interpolate inside the crossing year). Discounted payback: the same on discounted inflows, $CF_t/(1+i)^t$.

**Knowns:** first cost ₦480,000; inflows ₦150,000, ₦180,000, ₦200,000, ₦220,000 at the ends of years 1–4; $i = 10\%$ for the discounted version. **Want:** simple payback $=?$ and discounted payback $=?$

## Worked example 4 continued: when cumulative crosses zero
<!-- bite: 7dba2b53-9bfc-43c0-828c-7ec1214b83b0 -->

**Put in the values:** cumulative inflows run $150{,}000$, $330{,}000$, $530{,}000$ — crossing ₦480,000 during year 3: simple payback $= 2 + \frac{480{,}000-330{,}000}{200{,}000} = \mathbf{2.75}$ years. Discounted inflows are $136{,}364$, $148{,}760$, $150{,}263$, $150{,}263$; cumulative discounted runs $-480{,}000$, $-343{,}636$, $-194{,}876$, $-44{,}613$, $+105{,}650$ — crossing during year 4: discounted payback $= 3 + \frac{44{,}613}{150{,}263} \approx \mathbf{3.30}$ years. Discounting stretches payback by over half a year here, exactly as the sprinkler example in the bite above warns.

![Cumulative cash flow for a 480,000 naira machine bringing in 150,000, 180,000, 200,000 and 220,000 naira over 4 years: undiscounted, the cumulative line crosses zero at 2.75 years, the simple payback; discounted at 10 percent it crosses at about 3.30 years, the discounted payback](images/ee-14-payback.svg)

## More profitability measures
<!-- bite: 48b349d0-f723-480a-b64c-a6b187310124 -->

These come from your "TVM and other stuff" note.

- **Return on investment (ROI)** = annual profit ÷ fixed capital × 100. For example, a profit of ₦20 million a year on ₦100 million is 20%. It ignores the time value of money.
- **Payout (payback) time** = (fixed capital + start-up cost) ÷ annual cash flow. It ignores interest and anything after the payback point.
- **Discounted cash flow rate of return (DCFROR)** is the same as IRR: the rate that makes NPV zero. It is not the bank rate. Compare it with a required return that is higher than the bank rate, because a business carries risk and effort.
- **NPV** = present value of the cash flows minus the investment. A positive NPV means the project earns more than leaving the money in the bank at the chosen rate.

The two criteria that fully recognise the timing of cash flows are NPV and IRR. ROI (the accounting rate of return) and payback do not.

## Worked example 5: ROI and payout time
<!-- bite: 5c445607-81cf-4fb6-8f84-2f6ec44f424f -->

**Formula.** $\text{ROI} = \frac{\text{annual profit}}{\text{fixed capital}} \times 100$ and $\text{payout time} = \frac{\text{fixed capital} + \text{start-up cost}}{\text{annual cash flow}}$.

**Knowns:** fixed capital ₦120 million, start-up cost ₦20 million, annual profit ₦21 million, annual cash flow ₦35 million. **Want:** ROI $=?$ and payout time $=?$

## Worked example 5 continued: two quick ratios
<!-- bite: dbd2fe9d-0760-4285-9771-9ac7fed6fe0a -->

**Put in the values:** $\text{ROI} = \frac{21}{120} \times 100 = \mathbf{17.5\%}$ and $\text{payout} = \frac{120 + 20}{35} = \mathbf{4}$ years. Both ignore the time value of money — ROI uses accounting profit, payout uses undiscounted cash — so treat them as quick screens, not verdicts (see the guide below).

![Return on investment and payout time for a plant with fixed capital 120 million naira and start-up cost 20 million naira: annual profit of 21 million naira is a return on investment of 17.5 percent, and with annual cash flow of 35 million naira the payout time is 140 divided by 35, four years](images/ee-14-roi.svg)

## Quick guide: which method?
<!-- bite: f2a2b7b4-a50d-4e9d-be94-eadbc3622ee2 -->

| Method | Answer is | Accept if | Best when |
| --- | --- | --- | --- |
| PW or NPW | A naira value today | PW > 0, pick the highest | Same lives |
| AW or EAC | A naira value per year | AW > 0, pick the highest (or the lowest cost) | Different lives |
| FW | A naira value at the end | FW > 0 | You care about value at the end |
| IRR | A percentage | IRR ≥ MARR | You want a rate (use incremental IRR to rank) |
| BCR | A ratio | BCR > 1 | Public projects |
| Payback | Years | Short enough | A quick screen only |

That finishes comparing alternatives. All these methods used cash flows. Part 4 is about something that isn't a cash flow at all, but still changes the cash: depreciation.

## Common pitfalls
<!-- bite: 0d078f05-e0d0-4542-9c93-42e07e7733ae -->

1. **Picking the highest BCR for mutually exclusive projects without checking the increment.** Worked example 3: A's $1.50$ beats B's $1.43$, yet the extra step earns $1.25$. Follow the lecture when it asks for highest BCR; check incremental when money is not limited.
## Common pitfalls continued: ratios and payback slips
<!-- bite: 40977a77-ea22-483c-84b0-73a655bb7984 -->

2. **Treating BCR = 1.5 as "₦1.50k" or ₦1.50 billion.** It is a pure ratio — ₦1.50 of benefit per ₦1 of cost (worked example 1's correction).
3. **Accepting on simple payback alone.** Payback ignores everything after the crossing year and all discounting. A project can pay back in 2 years and then lose money for a decade.
4. **Forgetting discounted payback is longer.** Undiscounted inflows cross first (worked example 4: 2.75 vs 3.30 years). Reporting the simple figure as "the payback" overstates speed.
5. **Mixing ROI's profit with payout's cash flow.** ROI divides *accounting profit* by fixed capital; payout divides capital plus start-up by *cash flow*. Swapping them manufactures a wrong percent.
6. **Ranking different-life projects by FW without adjusting.** FW is at each project's own end date; unlike AW it does not fix unequal lives.

## Limits: quick screens and honest ratios
<!-- bite: 20a4c6fe-9745-4d6f-a1d0-db30b6269970 -->

- **Payback answers "how fast", never "how much".** It is a liquidity screen. Two projects with identical payback can differ wildly in total PW, and payback cannot tell them apart.
- **BCR inherits its benefit estimates.** For roads and bridges the numerator is valued time, safety and access — judgement numbers. A BCR of $1.5$ built on soft benefits deserves less trust than $1.1$ built on toll receipts.
- **ROI and payout ignore timing by construction.** That is their speed and their flaw. The two criteria that fully recognise timing remain NPV (PW) and IRR, as the guide above says.

## Check your understanding
<!-- bite: 7a1ce664-e26a-4892-b7a6-732810f3a913 -->

Try each one before you open the answer.

1. <!-- q: exact id="a2ac4af7" answer="0.75" accept="3/4" -->
   A water supply scheme has a present value of benefits of ₦9 billion and a present value of costs of ₦12 billion. What is its benefit-cost ratio?

   <details><summary>Answer</summary>

   BCR = 9 ÷ 12 = 0.75. It is below 1, so reject: each ₦1 spent returns only 75 kobo of benefit.

   </details>

2. <!-- q: exact id="6e38e15a" answer="1.5" accept="1.50" -->
   Two bridge designs are mutually exclusive. Design P has PV(B) = 30 and PV(C) = 20. Design Q has PV(B) = 39 and PV(C) = 26. What is the incremental BCR of moving from P to Q?

   <details><summary>Answer</summary>

   Extra benefit = 39 − 30 = 9. Extra cost = 26 − 20 = 6. Incremental BCR = 9 ÷ 6 = 1.5. It is above 1, so the extra spending on Q adds value. (Both designs have a BCR of exactly 1.5 on their own.)

   </details>

3. <!-- q: exact id="1b13256f" answer="5" accept="5 years" -->
   A machine costs ₦300,000 and brings in ₦60,000 a year. What is its simple payback period, in years?

   <details><summary>Answer</summary>

   300,000 ÷ 60,000 = 5 years.

   </details>

4. <!-- q: mcq id="ef1f6726" -->
   A project costs ₦200,000 and brings in ₦50,000 at the end of each year. Its simple payback is 4 years. At 10%, the cumulative discounted cash flow is −₦10,461 after year 5 and +₦17,763 after year 6. What is its discounted payback?

   - [ ] 4 years
   - [ ] Between 4 and 5 years
   - [x] Between 5 and 6 years
   - [ ] More than 6 years

   <details><summary>Answer</summary>

   Between 5 and 6 years: the cumulative discounted cash flow turns positive during year 6. Discounted payback is always longer than simple payback.

   </details>

5. <!-- q: mcq id="5308a1b8" -->
   Which two criteria fully recognise the timing of cash flows?

   - [ ] Payback period and accounting rate of return
   - [x] Net present value and internal rate of return
   - [ ] Return on investment and payback period
   - [ ] Accounting rate of return and net present value

   <details><summary>Answer</summary>

   NPV and IRR. Payback and the accounting rate of return (ROI) ignore the time value of money.

   </details>

6. <!-- q: exact id="78f8cef7" answer="15" accept="15%" -->
   A plant needs ₦80 million of fixed capital and makes an annual profit of ₦12 million. What is its return on investment, in percent?

   <details><summary>Answer</summary>

   ROI = 12 ÷ 80 × 100 = 15%. It ignores the time value of money.

   </details>

## Check your understanding: worked problems
<!-- bite: f5a2a5fc-6b29-4e19-8bc0-f4ef15495522 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="1c25c0c1" answer="1.375" sigfigs="3" accept="1.38" -->
   A scheme has a present value of benefits of ₦22 billion and a present value of costs of ₦16 billion. What is its benefit-cost ratio?

   <details><summary>Answer</summary>

   $BCR = \frac{22}{16} = \mathbf{1.375}$ — above $1$, so accept on the ratio test.

   </details>

2. <!-- q: exact id="ebce6ad1" answer="3" accept="3 years" -->
   A machine costs ₦540,000 and brings in ₦180,000 at the end of every year. What is its simple payback period, in years?

   <details><summary>Answer</summary>

   $\text{Payback} = \frac{540{,}000}{180{,}000} = \mathbf{3}$ years.

   </details>

3. <!-- q: exact id="b46d12d5" answer="15" accept="15%" -->
   A plant needs ₦60 million of fixed capital and makes an annual profit of ₦9 million. What is its return on investment, in percent?

   <details><summary>Answer</summary>

   $\text{ROI} = \frac{9}{60} \times 100 = \mathbf{15\%}$.

   </details>

4. <!-- q: mcq id="4bb41c97" -->
   A project's simple payback is 3 years. Its inflows discounted at the MARR take longer to recover the first cost. What can you say about its discounted payback period?

   - [ ] It is shorter than 3 years
   - [x] It is longer than 3 years
   - [ ] It is exactly 3 years
   - [ ] It cannot be worked out from simple payback

   <details><summary>Answer</summary>

   Longer than 3 years. Discounting shrinks every inflow, so the cumulative discounted line crosses zero later — worked example 4's 2.75 becoming 3.30 years.

   </details>

## Before moving on
<!-- bite: 6c8f1e8e-d0ca-4723-90d5-e77bc50581ed -->

You can use the BCR (and its incremental form), payback, discounted payback, ROI and payout time, and pick the right method. **Next:** [[engineering-economics/15-depreciation-1|Depreciation 1]]: what depreciation is and why we calculate it.

## Related
<!-- bite: 52dd4a4a-2d2c-442f-a3eb-fe295e3f0180 -->

- Previous: [[engineering-economics/13-comparing-alternatives-3|13 — Comparing Alternatives 3]] — IRR and incremental IRR, the percentage cousin of incremental BCR.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: b17001e6-8a40-4f94-bc10-96e3e4608eff -->

**Level:** Beginner. **Covers:** the benefit-cost ratio, incremental BCR, payback and discounted payback, ROI, payout time, DCFROR, NPV, and choosing a method, in five formula-first worked examples (the road BCR, a capitalized BCR rejection, mutually exclusive BCRs with the incremental step, uneven-inflow payback simple and discounted, and ROI/payout), each pictured, with pitfalls and limits bites and a worked-problems quiz.

**Where it sits:** lesson 14 of 38, part 4 of 4 on comparing alternatives.

**Source:** the author's own GEG 501 note, sections 6 and 14.5. The incremental BCR caution is general knowledge, not from the lecture materials.
