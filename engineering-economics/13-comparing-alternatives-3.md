---
id: be7b5f8b-407a-448d-be09-8bac63c6d89d
---

# Comparing Alternatives 3: Rate of Return

What percentage does this project actually earn, on the money still tied up in it? The internal rate of return (IRR) is the interest rate that makes a project's present worth exactly zero, so it tells you the percentage return the project earns.

## Before you start
<!-- bite: 10dcce36-6e37-41de-ae2b-abe6d3c9bc76 -->

You should know present worth from [[engineering-economics/11-comparing-alternatives-1|Comparing Alternatives 1]].

After this lesson you will be able to:

1. define the MARR, IRR and ERR, and state the IRR decision rule;
2. find an IRR by trial and error, and close in on it with linear interpolation;
3. explain why IRR can disagree with PW for mutually exclusive projects, and use incremental IRR instead.

## What the rate of return is
<!-- bite: 4b5c5649-3a46-4e7d-8e48-0b63d33eadae -->

PW, AW and FW give the answer in naira. Managers often want a percentage instead: "this project earns 18%". That's the rate of return.

Three rates appear in these problems:

- **MARR:** the minimum acceptable rate (lesson 11).
- **Internal rate of return (IRR):** the interest rate that makes the present worth of the project equal to zero. It is the return earned on the money still unrecovered in the project.
- **External rate of return (ERR):** the return you could realistically earn on money outside the project. It is usually set equal to the MARR.

Rule: **accept if IRR ≥ MARR**.

## Think of it like this
<!-- bite: 8411d459-be37-4352-b91d-9bdcb78a158e -->

A savings account pays you a percentage for locking money away. IRR asks the same question of a project, without assuming any percentage in advance: at what rate would the project's own inflows exactly repay what was put in, interest included? Try a rate that is too high and the discounted inflows fall short; too low and they overflow. The rate where they balance exactly is the project's own earnings rate, like the interest rate a bank would have to offer to break even with the project.

**Where the analogy stops working.** A bank pays its rate on the full balance from day one. A project's inflows arrive over years, so its IRR is earned only on money not yet recovered — the balance shrinks as inflows land. And unlike a bank rate, a project's IRRs are not always unique, nor do they rank different-sized projects fairly. Both traps have bites below.

## Terms used in rates of return
<!-- bite: 10f74ee1-f643-4760-8b80-2b50e438d5b5 -->

1. **MARR**: This is the minimum attractive rate of return from lesson 11 — the benchmark rate from cost of capital, inflation, risk and opportunity cost.
2. **Internal rate of return (IRR)**: This is the interest rate that makes the present worth of the project exactly zero: $PW(IRR) = 0$. Accept when $IRR \ge MARR$.
3. **External rate of return (ERR)**: This is the return realistically earned on money outside the project — usually set equal to the MARR. It is not needed for the hand methods in this lesson.
4. **Incremental IRR**: This is the IRR of the *difference* between two projects' cash flows (bigger minus smaller). If it beats the MARR, the extra investment is worth it.

## Why PW = 0 gives the project's own rate
<!-- bite: 4af074c9-f817-45f8-834d-4314679705f7 -->

Think about what PW = 0 means. Discount the cash flows at some rate and the benefits exactly pay back the cost, with nothing left over. So that rate is precisely what the project earns.

The higher the rate you discount at, the smaller the PW. So PW falls as the rate rises, and crosses zero at the IRR.

![Present worth of a 500 naira investment returning 300, 300 and 200 plotted against the interest rate from 0 to 40 percent: the curve falls from 300 at 0 percent and crosses zero at about 30 percent, which is the internal rate of return, with the 15 percent target rate marked to its left](images/ee-irr-pw-curve.svg)

## Worked example 1: finding IRR by trial and error
<!-- bite: 356e3935-7903-4b63-a2ca-08aa9f142e81 -->

**Formula.** Find the rate $i$ with $PW(i) = -500 + \frac{300}{(1+i)} + \frac{300}{(1+i)^2} + \frac{200}{(1+i)^3} = 0$, by trying rates until the returns' present worth equals the ₦500 invested.

**Knowns (slides):** invest ₦500, receive ₦300 in year 1, ₦300 in year 2 and ₦200 in year 3. Desired return (MARR) $15\%$. **Want:** the trial rate where PW of returns $= 500$, i.e. the IRR $=?$

## Worked example 1 continued: the three trials
<!-- bite: b6fe9632-9ca9-474c-bca8-2c0d262b9832 -->

| Trial rate | PW of the returns | Compare with 500 |
| --- | --- | --- |
| 10% | 273 + 248 + 150 = 671 | too high, try a bigger rate |
| 20% | 250 + 208 + 116 = 574 | too high |
| 30% | 231 + 178 + 91 = 500 | equal, so IRR = 30% |

IRR of 30% is above the 15% target, so accept. That's the point where the curve in the picture crosses zero.

> **Correction:** the slide shows 272 + 247 + 156 = 669 for the 10% row, but the third term should be about 150 and the sum is 671. The IRR of 30% does not change. At 30% the sum is 499, which rounds to 500.

## Worked example 2: closing in by linear interpolation
<!-- bite: 21f0f5b4-c52e-4319-a143-8352666e0f0d -->

The slide example lands exactly on a round number. Most don't. When one trial rate gives a positive PW and the next gives a negative PW, the IRR lies between them, and you estimate it by drawing a straight line between the two points:

$$IRR \approx i_1 + (i_2 - i_1)\frac{PW_1}{PW_1 - PW_2}$$

**Knowns:** invest ₦1,000, receive ₦400 a year for 3 years. **Want:** $IRR = ?$ by interpolation between trial rates $9\%$ and $10\%$.

1. At 9%: PW = −1,000 + 400 × 2.53129 = +12.5.
2. At 10%: PW = −1,000 + 400 × 2.48685 = −5.3.
3. IRR ≈ 9 + (10 − 9) × 12.5 / (12.5 + 5.3) = 9 + 0.70 = **9.70%**.

Keep the two trial rates close (1 or 2 points apart), because the real curve bends and the straight line is only an estimate. This interpolation example was added for this lesson; the 2025/2026 exam asks for exactly this.

## Seeing the interpolation line
<!-- bite: 89950720-0d1c-4e52-93df-f67668ca150b -->

![Interpolation on a fresh project investing 3,000 naira for three yearly returns of 1,200 naira: present worth is plus 37.55 naira at 9 percent and minus 67.54 naira at 11 percent, so the straight line between the trials crosses zero at about 9.71 percent](images/ee-lonely13-interp.svg)

The interpolation formula above is this straight line between two trial present worths, read where it crosses zero — the orange segment, not the blue curve.

## Worked example 3: interpolation on a fresh project
<!-- bite: 2d629b56-7a8d-46df-b359-6e428fc2fd89 -->

**Formula.** $PW(i) = -2{,}000 + 900\,(P/A,i,3) = 0$, solved by interpolation: $IRR \approx i_1 + (i_2-i_1)\frac{PW_1}{PW_1-PW_2}$.

**Knowns:** invest ₦2,000 today, receive ₦900 at the end of each of years 1 to 3. Trial at $15\%$: $PW = -2{,}000 + 900 \times 2.283225 = +₦54.90$. Trial at $17\%$: $PW = -2{,}000 + 900 \times 2.209585 = -₦11.37$. **Want:** $IRR = ?$

## Worked example 3 continued: interpolating to zero
<!-- bite: 599bf51d-0af7-4112-b8fa-74ba45478fff -->

**Put in the values:**

$$IRR \approx 15 + (17-15) \times \frac{54.90}{54.90 - (-11.37)} = 15 + 2 \times \frac{54.90}{66.27} = \mathbf{16.66\%}$$

![Present worth of investing 2,000 naira to receive 900 naira a year for 3 years: at 15 percent the present worth is plus 54.90 naira and at 17 percent it is minus 11.37 naira, so the straight line between the two trial points crosses zero at about 16.66 percent, the interpolated internal rate of return](images/ee-13-pw-interp.svg)

The orange segment is the straight line doing the work; the blue curve is the true PW falling through the same two points. They cross zero within a whisker of each other because the trials are only $2$ points apart — widen the bracket and the straight line cuts the corner more visibly.

## Caution 1: IRR can rank projects wrongly
<!-- bite: d987aa28-1f12-46d1-8a50-d52fbe76cb99 -->

Ranking mutually exclusive projects by IRR alone can disagree with PW, FW and AW. The consistent method is **incremental IRR**: start with the cheaper acceptable project, then check the extra investment (the difference in cash flows) against the MARR. If the extra return is above the MARR, the bigger project is better.

Why do they disagree? IRR is a percentage, so it ignores *size*. Earning 30% on ₦1,000 gives you less money than earning 25% on ₦2,000.

## Worked example 4: incremental IRR
<!-- bite: af38d8b5-e4df-4b45-80e6-180bc8ab8cfe -->

**Formula.** $PW(i) = -C_0 + \frac{C_1}{1+i} = 0$ for each project; for the choice, form the difference project (B − A) and find *its* IRR.

**Knowns:** MARR $10\%$. Project A costs ₦1,000, returns ₦1,300 after one year. Project B costs ₦2,000, returns ₦2,500 after one year. **Want:** each IRR, each PW at 10%, and the incremental IRR $=?$

## Worked example 4 continued: three rates compared
<!-- bite: 618b78bd-3bc9-4c57-b42b-3a588ef29593 -->

**Put in the values:**

- IRR(A): $\frac{1{,}300}{1,\!000} - 1 = \mathbf{30\%}$. IRR(B): $\frac{2{,}500}{2{,}000} - 1 = \mathbf{25\%}$. By IRR alone, A looks better.
- PW at 10%: $PW(A) = \frac{1{,}300}{1.1} - 1{,}000 = ₦181.82$; $PW(B) = \frac{2{,}500}{1.1} - 2{,}000 = ₦272.73$. By PW, **B** is better.
- Incremental (B − A): extra cost ₦1,000, extra return ₦1,200, so incremental IRR $= \frac{1{,}200}{1{,}000} - 1 = \mathbf{20\%}$. That is above the 10% MARR, so the extra investment is worth it, and B wins.

## Seeing worked example 4
<!-- bite: 04b9002c-6120-4ca6-8bc4-7bc92ba6c55e -->

![Present worths at a 10 percent MARR for two one-year projects: project A, costing 1,000 naira and returning 1,300 naira, has a present worth of 182 naira, while project B, costing 2,000 naira and returning 2,500 naira, has a present worth of 273 naira, so B adds more money despite its lower percentage return](images/ee-13-incremental-bars.svg)

Incremental IRR agrees with PW. This example was added for this lesson.

## Caution 2: more than one sign change
<!-- bite: 500914f2-3f85-4fd0-9987-732e3776b7cd -->

Cash flows with more than one sign change can give several rates that make PW zero. A simple investment has just one sign change (minus to plus), so it has one true IRR.

A project that costs money at the start, earns for years, then costs a lot again at the end (say, to clean up a mine) changes sign twice and can have two IRRs. Use PW for those.

IRR is a percentage. The next lesson's main method, the benefit-cost ratio, is a ratio, and it's the one governments use for roads and bridges.

## Common pitfalls
<!-- bite: 5b3360fb-59c1-4be5-8753-6ee5228e2025 -->

1. **Ranking mutually exclusive projects by IRR alone.** IRR ignores size (worked example 4). Use incremental IRR, or check PW — they agree when done properly.
2. **Wide interpolation brackets.** The straight line between trials $10$ points apart cuts a bending curve badly. Keep trials $1$–$2$ points apart, as in worked examples 2 and 3.
3. **Forgetting the reinvestment assumption.** IRR implicitly reinvests inflows at the IRR itself; PW reinvests at the MARR. With very different rates the rankings can part company for timing reasons too.
4. **Accepting on IRR ≥ MARR when PW at the MARR is negative.** They cannot both hold for a normal one-sign-change project; if they seem to, a trial arithmetic slip is hiding somewhere.
5. **Hunting for *the* IRR of a multi-sign-change project.** A cleanup cost at the end can create two IRRs (Caution 2). Report the PW verdict for those, not a coin-flip rate.
6. **Comparing IRR with a bank deposit rate instead of the MARR.** The hurdle is the MARR — cost of capital, inflation, risk and opportunity cost together — not the savings-account rate.

## Limits: a percentage is not a valuation
<!-- bite: 78c511f2-0515-4e3b-8d2e-bce635dcc680 -->

- **IRR is scale-blind.** 30% on ₦1,000 is less money than 25% on ₦2,000 (worked example 4). Percentages rank efficiency; PW ranks added wealth. When money is not scarce, wealth is usually the question.
- **Interpolation estimates, it does not solve.** Worked example 3's $16.66\%$ against the true $16.65\%$ is close because the bracket is narrow. State "approximately" whenever you interpolate.
- **ERR exists for a reason.** If inflows cannot realistically be reinvested at a very high IRR, the external rate (usually the MARR) is the honest reinvestment assumption — PW at the MARR quietly assumes exactly that.

## Check your understanding
<!-- bite: 7eda51d8-2d73-40ac-90fd-3435433f3a92 -->

Try each one before you open the answer.

1. <!-- q: gap id="8dfcb9a6" answers="zero|0;MARR|minimum attractive rate of return" -->
   Fill in the gaps. The internal rate of return is the interest rate that makes the present worth of a project equal to ___. A project is accepted if its IRR is at least the ___.

   <details><summary>Answer</summary>

   Zero; the MARR. Accept if IRR ≥ MARR.

   </details>

2. <!-- q: exact id="c6199c0e" answer="13.08" sigfigs="3" tolerance="0.05" accept="13.08%|13.1%" -->
   A project's PW is +₦28.06 at 12% and −₦24.01 at 14%. Estimate its IRR by linear interpolation, in percent.

   <details><summary>Answer</summary>

   IRR ≈ 12 + (14 − 12) × 28.06 / (28.06 + 24.01) = 12 + 2 × 0.539 = 13.08%.

   </details>

3. <!-- q: mcq id="7f42ac41" -->
   A project costs ₦800 and returns ₦400, ₦400 and ₦400 over three years. At 20%, the PW of the returns is ₦843. At 25% it is ₦781. What can you say about the IRR?

   - [ ] It is below 20%
   - [x] It is between 20% and 25%
   - [ ] It is above 25%
   - [ ] It is exactly 25%

   <details><summary>Answer</summary>

   Between 20% and 25%. At 20% the returns are worth more than the ₦800 cost (PW positive), and at 25% they are worth less (PW negative), so PW crosses zero in between.

   </details>

4. <!-- q: mcq id="f4d3543e" -->
   MARR is 12%. Project X costs ₦1,000 with IRR 28%. Project Y costs ₦3,000 with IRR 22%. The extra ₦2,000 of investment in Y has an incremental IRR of 19%. Which project should be chosen if they are mutually exclusive?

   - [ ] X, because its IRR is higher
   - [x] Y, because the incremental IRR is above the MARR
   - [ ] Neither

   <details><summary>Answer</summary>

   Y. Both are acceptable, and the extra ₦2,000 earns 19%, which beats the 12% MARR, so the bigger project adds value. Ranking by IRR alone would wrongly pick X.

   </details>

5. <!-- q: open id="010fb6df" -->
   Briefly explain why IRR and PW may sometimes give conflicting rankings for mutually exclusive projects. (A 3-mark part of the 2025/2026 exam.)

   <details><summary>Answer</summary>

   IRR is a percentage, so it ignores the size of the investment: a small project can have a high IRR but add less money than a bigger project with a lower IRR. PW measures the actual naira value added at the MARR, so it can rank them the other way. The timing of cash flows also matters, because IRR assumes money is reinvested at the IRR, while PW assumes the MARR. Cash flows with more than one sign change can give several IRRs. The consistent method is incremental IRR: check the extra investment against the MARR, which agrees with PW.

   </details>

## Check your understanding: worked problems
<!-- bite: 7231ae50-0bf4-4338-94e8-20072cec9d2b -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="0ef98aa2" answer="20" sigfigs="2" accept="20%|0.2" -->
   A project costs ₦900 and returns ₦1,080 after one year. What is its internal rate of return, in percent?

   <details><summary>Answer</summary>

   $PW = 0$: $\frac{1{,}080}{1+i} = 900$, so $1+i = 1{,}080/900 = 1.20$ and $IRR = \mathbf{20\%}$.

   </details>

2. <!-- q: exact id="2544a369" answer="9.5" sigfigs="2" tolerance="0.05" accept="9.5%" -->
   A project's present worth is +₦60 at 8% and −₦20 at 10%. Estimate its IRR by linear interpolation, in percent.

   <details><summary>Answer</summary>

   $IRR \approx 8 + (10-8) \times \frac{60}{60+20} = 8 + 2 \times 0.75 = \mathbf{9.5\%}$.

   </details>

3. <!-- q: mcq id="c6fb5e2e" -->
   A project's IRR is 8% and its MARR is 12%. What is the correct decision on this single project?

   - [x] Reject it: its return is below the minimum acceptable rate
   - [ ] Accept it: any positive return is worth having
   - [ ] Accept it: IRR below MARR only matters for ranking

   <details><summary>Answer</summary>

   Reject. For a single project, accept only if $IRR \ge MARR$; $8\% < 12\%$ fails, and its PW at 12% would be negative.

   </details>

4. <!-- q: exact id="dc6aa5f8" answer="30" sigfigs="2" accept="30%|0.3" -->
   Moving from project A to project B costs an extra ₦1,500 and returns an extra ₦1,950 after one year. What is the incremental IRR of the extra investment, in percent?

   <details><summary>Answer</summary>

   Incremental IRR $= \frac{1{,}950}{1{,}500} - 1 = \mathbf{30\%}$ — compare that with the MARR, not with either project's own IRR.

   </details>

## Before moving on
<!-- bite: 95b0e226-e6c2-4b7f-81df-5822c53ccdb7 -->

You can define IRR, find it by trial and interpolation, and use incremental IRR to choose between projects. **Next:** [[engineering-economics/14-comparing-alternatives-4|Comparing Alternatives 4]]: benefit-cost ratio, payback, and choosing a method.

## Related
<!-- bite: d3408f04-add1-4b48-b65b-7ddc29fab5d6 -->

- Previous: [[engineering-economics/12-comparing-alternatives-2|12 — Comparing Alternatives 2]] — annual and future worth, the naira answers IRR turns into a percentage.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: 19bdd4b5-8e9e-4de8-b6bc-cdc73bc7c2ee -->

**Level:** Beginner to intermediate. **Covers:** MARR, IRR and ERR, the IRR rule, and multiple sign changes, in four formula-first worked examples (trial and error on the slides' example with its correction, linear interpolation on the ₦1,000/₦400 case, a fresh interpolation bracketed at 15–17% pictured on its PW curve, and incremental IRR with PW bars), with pitfalls and limits bites and a worked-problems quiz.

**Where it sits:** lesson 13 of 38, part 3 of 4 on comparing alternatives.

**Source:** the author's own GEG 501 note, section 6. The interpolation and incremental IRR examples were added for this lesson, and the curve comes from `scripts/diagrams/engineering_economics.py`.
