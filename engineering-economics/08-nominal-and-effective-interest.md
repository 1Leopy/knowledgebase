---
id: 3eec5625-1a15-4511-8072-c8fd0f4553f3
---

# Nominal and Effective Interest

A bank quotes you 12% a year — so why did you actually pay 12.68%? The nominal interest rate is the yearly rate a bank states, and the effective rate is what you really earn or pay once interest is compounded more than once a year.

## Before you start
<!-- bite: 74f75a0f-abbe-4981-adff-cfaa5b93dd43 -->

You should know compound interest and the P/A factor from [[engineering-economics/06-interest-factors-1|Interest Factors 1]].

After this lesson you will be able to:

1. convert a nominal rate to an effective rate, for monthly, daily and continuous compounding;
2. use the factors when the compounding period isn't a year;
3. work out the capitalized cost of a project with no end, including one whose equipment is replaced every few years.

## What nominal and effective interest are
<!-- bite: b547f4ea-aeff-48f1-807c-073eda7da878 -->

The factors in lessons 06 and 07 assume the interest rate matches the period (a yearly rate for yearly payments). This lesson fixes that assumption.

When interest is compounded more than once a year, the stated yearly rate (the **nominal rate**, r) is not what you really earn. The **effective rate** is.

Why? Say a bank quotes 12% a year, compounded monthly. It adds 1% every month. By February you're earning interest on January's interest. So by December you've earned a bit more than 12%.

## Think of it like this
<!-- bite: 0b3986d7-2991-4588-85e2-29b1158b9566 -->

You are paid ₦12,000 for a year of work either way: as one lump sum at Christmas, or as ₦1,000 at the end of every month. The total printed on the agreement is the same, but the monthly version lets you spend, save and earn a little on each ₦1,000 as it lands — so by December you are slightly better off, and the extra is not magic, just earlier money earning its keep. Compounding more often than once a year is exactly that: interest landing sooner begins earning interest sooner.

**Where the analogy stops working.** Wages arrive without growing themselves; interest compounds, so each early landing grows every remaining month. That compounding is why the effective rate always sits a little above the nominal one, and why the gap widens the more often interest is added.

## Terms used in nominal and effective interest
<!-- bite: 6c41c80a-52ab-4971-8eff-d580defebf5a -->

1. **Nominal rate ($r$)**: This is the stated yearly rate before compounding frequency is accounted for, such as "12% a year, compounded monthly".
2. **Effective rate ($i_{\text{eff}}$)**: This is the yearly rate you really earn or pay once compounding more than once a year is included: $i_{\text{eff}} = \left(1 + \frac{r}{m}\right)^m - 1$.
3. **Compounding periods per year ($m$)**: This is how often interest is added in a year — $m = 12$ for monthly, $m = 4$ for quarterly, $m = 365$ for daily.
4. **Capitalized cost**: This is the present sum that funds a cost forever, found as $P = \frac{A}{i}$ for a yearly cost $A$, or with the first cost added on top.
5. **Replacement cost ($C_R$)**: This is what each future replacement costs. With salvage value, $C_R$ is the original cost minus the salvage.

## The effective rate formula
<!-- bite: 6bea94fd-f099-410f-9ce0-2567fc81505d -->

The rate per period is $r/m$, and it is compounded $m$ times in the year. The effective rate is what that grows to in a year, minus the $1$ you started with:

$$i_{\text{eff}} = \left(1 + \frac{r}{m}\right)^{m} - 1$$

$m$ is the number of compounding periods per year.

- **Example (textbook):** 5.25% a year compounded daily ($m = 365$). $i_{\text{eff}} = (1 + 0.0525/365)^{365} - 1 = 0.0539$, so about **5.39%**.
- **Example:** 12% a year compounded monthly gives (1.01)^12 − 1 = 12.68%.

If $n$ is counted in the same periods as the rate per period, you can use the normal factors with $i = r/m$ and $n =$ number of periods. A 3-year loan at 12% compounded monthly uses $i = 1\%$ and $n = 36$.

## Seeing the effective rate formula
<!-- bite: 53d80ac6-c2bf-4633-a8be-aba37167544c -->

![Effective annual rate for a nominal 18 percent as compounding frequency rises: 18.00 percent yearly, about 19.25 percent quarterly, 19.56 percent monthly and about 19.72 percent daily and continuous, levelling off at the continuous limit](images/ee-lonely08-effective.svg)

The formula above, computed at five frequencies: the effective rate always sits above the nominal 18% and levels off as compounding becomes continuous.

## Worked example 1: nominal to effective, compounded monthly
<!-- bite: ed86871a-b37e-4699-9c39-0e9947ac81dd -->

**Formula.** $i_{\text{eff}} = \left(1 + \frac{r}{m}\right)^m - 1$.

**Knowns:** $r = 12\% = 0.12$ a year, compounded monthly, so $m = 12$ and $r/m = 0.01$. **Want:** $i_{\text{eff}} = ?$

**Put in the values:** $i_{\text{eff}} = (1 + 0.01)^{12} - 1 = 1.01^{12} - 1 = 0.12682503 = \mathbf{12.68\%}$. The stated 12% understates the year by $0.68$ of a percentage point, because February onward earns interest on January's interest.

## Worked example 2: compounded daily, and where the gain levels off
<!-- bite: 81778589-0c49-4108-97d5-7fc974c0cb06 -->

**Formula.** The same formula with a much larger $m$.

**Knowns:** $r = 5.25\% = 0.0525$ a year, compounded daily, $m = 365$. **Want:** $i_{\text{eff}} = ?$

## Worked example 2 continued: daily compounding
<!-- bite: 816e0e05-30d9-4335-9b00-f12f9375e627 -->

**Put in the values:** $i_{\text{eff}} = \left(1 + \frac{0.0525}{365}\right)^{365} - 1 = \mathbf{0.0539}$, about $5.39\%$.

![Effective annual rate for a nominal 12 percent a year as the number of compounding periods per year rises from 1 to 2, 4, 12 and 365 and finally continuous compounding: 12.0%, 12.4%, 12.6%, 12.7%, 12.7% and 12.7%, approximately; the rate rises quickly at first and then levels off at the continuous limit](images/ee-08-effective-bars.svg)

Read the bars for one fixed nominal rate, $12\%$: yearly compounding gives $12.0\%$, monthly $12.7\%$ (worked example 1's $12.68\%$), and daily and continuous both land at $12.7\%$ to one decimal. Compounding oftener always helps the earner a little, but the gain flattens fast — daily compounding buys almost nothing over monthly.

## Worked example 3: using a factor when the period is a month
<!-- bite: 16999b8e-f77b-4154-b8af-bc8310f0757f -->

**Formula.** Count everything in months: $A = P(A/P, i, n)$ with $i = r/m$ per month and $n =$ months.

**Knowns:** $P = ₦1{,}200{,}000$ borrowed today, $r = 12\%$ a year compounded monthly for 3 years, so $i = 0.12/12 = 1\%$ a month and $n = 36$ monthly payments. **Want:** the monthly payment $A = ?$

## Worked example 3 continued: the monthly payment
<!-- bite: 06bacb30-d1cf-4681-83c3-0abcb7c5de31 -->

**Put in the values:** $(A/P, 1\%, 36) = 0.03321431$, so $A = 1{,}200{,}000 \times 0.03321431 = \mathbf{₦39{,}857.17}$ a month. The yearly version of this question would use $i = 12\%$ and $n = 3$ and get a completely different, wrong payment — the period of $i$ and the count of $n$ must match.

![A 1,200,000 naira loan at 12 percent a year compounded monthly, repaid with 36 monthly payments of 39,857 naira: the rate per month is 1 percent and there are 36 payment periods, shown as small downward arrows at every month tick from month 1 to month 36](images/ee-08-monthly-loan.svg)

## Continuous compounding
<!-- bite: f75a6b8e-7a00-4878-8b47-4f7fcd9efde5 -->

What if the bank compounds every day, every hour, every second? As m becomes very large, compounding is continuous. The formulas become:

$$i_{eff} = e^{r} - 1 \qquad F = Pe^{rn} \qquad P = Fe^{-rn}$$

e is the number 2.71828… (the $e^x$ key on your calculator). For 10% compounded continuously, $i_{\text{eff}} = e^{0.1} - 1 = 10.52\%$, only a little more than monthly compounding would give.

## Worked example 4: growing a sum continuously
<!-- bite: 3273b6f0-cb3b-4026-ae7f-a3fc6e5e8b89 -->

**Formula.** $F = Pe^{rn}$ for continuous compounding at nominal rate $r$ over $n$ years.

**Knowns:** $P = ₦25{,}000$, $r = 6\% = 0.06$, $n = 4$. **Want:** $F = ?$

**Put in the values:** $F = 25{,}000 \times e^{0.06 \times 4} = 25{,}000 \times e^{0.24} = 25{,}000 \times 1.27124915 = \mathbf{₦31{,}781.23}$. Compounded only once a year at the same 6%, the sum would reach ₦31,562.48 — continuous compounding adds ₦218.75, the flattened-out top of worked example 2's bars.

![Growth of 25,000 naira at 6 percent over 4 years: continuous compounding reaches 31,781 naira at year 4, just above the 31,562 naira reached by compounding once a year, because interest is added at every moment instead of once a year](images/ee-08-continuous.svg)

## Capitalized cost: a project with no end
<!-- bite: 2ec0784a-cb8e-4024-bdb0-f3ffbda2d4b4 -->

Some things are meant to last forever: a bridge, a dam, a cemetery. For these, the P/A factor tends to 1/i as n grows. So the present sum that pays an annual cost A for ever without touching the principal is:

$$P = \frac{A}{i}$$

It makes sense: if you put P in the bank, the interest every year is P × i. Set that equal to A, and the interest pays the cost forever while P stays untouched.

**Example (FE review):** a cemetery plot costs $75 a year to maintain. At 6%, you must set aside 75 ÷ 0.06 = **$1,250**.

$\text{Capitalized cost} = \text{first cost} + \frac{A}{i}$ when there is also a first cost to buy the thing in the first place.

## Worked example 5: a fund that pays a yearly bill forever
<!-- bite: 97bbeefc-ee6c-4cd9-9146-bff57f03c549 -->

**Formula.** $P = \frac{A}{i}$: the interest on the fund each year, $P \times i$, must exactly pay the yearly cost $A$, forever, with the principal untouched.

**Knowns:** a yearly maintenance bill of $A = ₦450{,}000$ forever, $i = 9\% = 0.09$. **Want:** the fund to set aside today $=?$

**Put in the values:** $P = \frac{450{,}000}{0.09} = \mathbf{₦5{,}000{,}000}$. Check the meaning in words: $9\%$ of ₦5,000,000 is exactly ₦450,000 a year, so the interest pays the bill every year and ₦5,000,000 stays in the fund. The cemetery example above is the same division with $A = 75$ and $i = 6\%$.

![Capitalized cost of a yearly maintenance bill of 450,000 naira forever at 9 percent: setting aside 5,000,000 naira today earns exactly 450,000 naira of interest a year, shown for years 1 to 5 with the understanding that the five arrows repeat forever and the 5,000,000 principal is never touched](images/ee-08-capitalized.svg)

## Capitalized cost with replacement
<!-- bite: d67fa663-857d-4921-844c-a89d1ad9cb1f -->

For equipment that must be replaced every n years forever, you need the original cost plus enough money to fund every future replacement:

$$\text{Capitalized cost} = C_o + \frac{C_R}{(1+i)^n - 1}$$

**Example:** a pump costs ₦10,000, lasts 5 years, no salvage, i = 10%. Capitalized cost $= 10{,}000 + 10{,}000 \div (1.1^5 - 1) = 10{,}000 + 16{,}380 =$ **₦26,380**.

- If the operating cost is $R_{\text{op}}$ a year forever, add $R_{\text{op}} \div i$.
- If the item has salvage value, the replacement cost $C_R$ is the original cost minus salvage.

So ₦26,380 set aside today buys the first pump and pays for a new one every 5 years, forever.

## Worked example 6: capitalized cost when the machine is replaced forever
<!-- bite: c30b8f7a-6d46-4afb-8eb0-39840465e085 -->

**Formula.** $\text{Capitalized cost} = C_o + \frac{C_R}{(1+i)^n - 1}$, plus $\frac{R_{\text{op}}}{i}$ if yearly operating cost runs forever too.

**Knowns:** a pump costs $C_o = ₦10{,}000$, lasts $n = 5$ years with no salvage so $C_R = ₦10{,}000$, at $i = 10\%$. **Want:** capitalized cost $=?$

## Worked example 6 continued: funding every replacement
<!-- bite: 00bf9ac6-7fce-4deb-9a72-af3779c0b3ab -->

**Put in the values:** $\text{Capitalized cost} = 10{,}000 + \frac{10{,}000}{1.1^5 - 1} = 10{,}000 + \frac{10{,}000}{0.61051} = 10{,}000 + 16{,}379.75 = \mathbf{₦26{,}379.75}$. Meaning: ₦26,380 set aside today buys the first pump and pays for a new one every 5 years, forever — the second term is a present-worth-sized pile that funds every future replacement, not one replacement.

If the pump also costs $R_{\text{op}} = ₦3{,}000$ a year to run forever, add $\frac{3{,}000}{0.10} = ₦30{,}000$, giving ₦56,379.75 in all. The operating add-on and the replacement fund are separate piles answering separate questions.

![Capitalized cost with replacement: a 10,000 naira pump replaced every 5 years forever at 10 percent needs 26,380 naira set aside today; the downward arrows at years 0, 5 and 10 are the first three pumps, and the pattern repeats forever](images/ee-08-replacement.svg)

## Common pitfalls
<!-- bite: 13319fba-5df6-4e8d-abc8-b6d654d6b62a -->

1. **Using the nominal rate as if it were effective.** 12% compounded monthly is 12.68% a year, not 12%.
2. **Mixing periods.** If i is per month, n must be in months.
3. **Forgetting the first cost.** A/i only covers the yearly cost. Capitalized cost adds the first cost on top.

## Common pitfalls continued
<!-- bite: f3c03886-da69-4a64-b693-b6f525dc9d89 -->

4. **Using the nominal rate in a yearly factor for a monthly loan.** Worked example 3 gets ₦39,857 a month from $i = 1\%$, $n = 36$. The pair $i = 12\%$, $n = 3$ answers a yearly-payment question nobody asked.
5. **Charging full price for every replacement when there is salvage.** $C_R$ is the original cost **minus** salvage value. A ₦10,000 pump scrapped for ₦2,000 is an ₦8,000 replacement, not ₦10,000.
6. **Reporting $A/i$ as the whole capitalized cost of a machine.** $A/i$ funds the yearly bill only. The first pump (and every replacement fund) sits on top, as in worked example 6.

The rates in this lesson are all about interest. But there's another reason money loses value over time, and it's one every Nigerian already knows too well: prices keep rising. That's inflation, and it's next.

## Limits: forever is a long assumption
<!-- bite: b23dcded-1c6f-4f30-b40a-d8b027c6da3e -->

- **Capitalized cost divides by $i$, so small rate changes move it a lot.** Halving the rate doubles the fund. A "forever" cost valued at a guessed interest rate is only as solid as that guess — which is why sensitivity to $i$ is worth a sentence in any answer.
- **Continuous compounding is a limit, not a bank product.** No account adds interest every instant; the $e^{rn}$ formulas are the ceiling that frequent compounding approaches, useful for tidy modelling and for checking that daily compounding has nearly stopped gaining.
- **Forever assumes the cost itself never changes.** A bridge's maintenance bill in a century of rising prices will not stay ₦450,000. Capitalized cost answers the question as asked, at today's yearly figure; inflation, next lesson, is what happens to that figure.

## Check your understanding
<!-- bite: 337c570e-b534-4c36-9f29-90978d6018c3 -->

Try each one before you open the answer.

1. <!-- q: exact id="323658d5" answer="0.195618" sigfigs="3" accept="19.56%|19.6%|19.56" -->
   A loan has a nominal rate of 18% a year, compounded monthly. What is the effective annual rate, as a decimal?

   <details><summary>Answer</summary>

   $i_{\text{eff}} = (1 + 0.18/12)^{12} - 1 = 1.015^{12} - 1 = 0.1956$, about 19.56%.

   </details>

2. <!-- q: exact id="df9fde27" answer="0.0824322" sigfigs="3" accept="8.24%|8.24" -->
   A savings account pays 8% a year compounded quarterly. What is the effective annual rate, as a decimal?

   <details><summary>Answer</summary>

   $i_{\text{eff}} = (1 + 0.08/4)^4 - 1 = 1.02^4 - 1 = 0.0824$, about 8.24%.

   </details>

3. <!-- q: exact id="72693226" answer="14918.25" sigfigs="4" tolerance="5" -->
   ₦10,000 is invested at 8% a year compounded continuously for 5 years. What does it grow to, in naira?

   <details><summary>Answer</summary>

   $F = Pe^{rn} = 10{,}000 \times e^{0.08 \times 5} = 10{,}000 \times e^{0.4} = 10{,}000 \times 1.4918 \approx$ ₦14,918.

   </details>

4. <!-- q: exact id="9d4152bd" answer="2500000" accept="2,500,000|₦2,500,000" -->
   A town wants a fund that pays a bridge's maintenance of ₦200,000 a year forever, without touching the fund itself. At 8%, how much must it set aside, in naira?

   <details><summary>Answer</summary>

   P = A/i = 200,000 ÷ 0.08 = ₦2,500,000. The interest each year, 8% of 2,500,000, is exactly 200,000.

   </details>

5. <!-- q: exact id="8c070062" answer="81372.70" sigfigs="4" tolerance="5" -->
   A machine costs ₦50,000, lasts 10 years with no salvage, and must be replaced every 10 years forever. At 10%, what is its capitalized cost, in naira?

   <details><summary>Answer</summary>

   Capitalized cost $= 50{,}000 + 50{,}000 \div (1.1^{10} - 1) = 50{,}000 + 50{,}000 \div 1.5937 = 50{,}000 + 31{,}373 \approx$ ₦81,373.

   </details>

6. <!-- q: mcq id="04020a90" -->
   A 2-year loan is at 12% a year compounded monthly, with monthly payments. Which i and n should you use in the P/A factor?

   - [ ] i = 12%, n = 2
   - [ ] i = 12%, n = 24
   - [x] i = 1%, n = 24
   - [ ] i = 1%, n = 2

   <details><summary>Answer</summary>

   i = r/m = 12%/12 = 1% per month, and n = 24 months. The rate and n must be counted in the same periods.

   </details>

## Check your understanding: worked problems
<!-- bite: 60ac5da2-ae7f-4e21-8e07-adc00624f40a -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="056d8cdd" answer="0.10381289" sigfigs="3" accept="10.38%|10.38" -->
   A savings account pays a nominal rate of 10% a year, compounded quarterly. What is the effective annual rate, as a decimal?

   <details><summary>Answer</summary>

   $i_{\text{eff}} = \left(1 + \frac{0.10}{4}\right)^4 - 1 = 1.025^4 - 1 = \mathbf{0.1038}$, about 10.38%.

   </details>

2. <!-- q: exact id="5a1b027e" answer="32423.37" sigfigs="4" tolerance="5" -->
   You will receive ₦40,000 in 3 years, and money grows at 7% a year compounded continuously. What is that future sum worth today, in naira?

   <details><summary>Answer</summary>

   $P = Fe^{-rn} = 40{,}000 \times e^{-0.07 \times 3} = 40{,}000 \times e^{-0.21} \approx \mathbf{₦32{,}423}$.

   </details>

3. <!-- q: exact id="56d88216" answer="4285714.29" sigfigs="4" tolerance="20" -->
   A town wants a fund that pays a bridge's maintenance of ₦300,000 a year forever, without touching the fund itself. At 7%, how much must it set aside, in naira?

   <details><summary>Answer</summary>

   $P = \frac{A}{i} = \frac{300{,}000}{0.07} \approx \mathbf{₦4{,}285{,}714}$. The yearly interest on that fund is exactly the ₦300,000 bill.

   </details>

4. <!-- q: exact id="0274be5c" answer="28619.76" sigfigs="4" tolerance="5" -->
   A loan of ₦900,000 is at a nominal rate of 9% a year compounded monthly, repaid in 36 equal monthly payments. What is each payment, in naira?

   <details><summary>Answer</summary>

   Count in months: $i = 0.09/12 = 0.75\%$ a month, $n = 36$. $A = P(A/P, 0.75\%, 36) = 900{,}000 \times 0.03179973 \approx \mathbf{₦28{,}620}$ a month.

   </details>

## Before moving on
<!-- bite: d2128052-1b83-46e1-bf62-c4860a4383fa -->

You can convert nominal to effective rates, handle continuous compounding, and work out capitalized cost with and without replacement. **Next:** [[engineering-economics/09-inflation-1|Inflation 1]]: what inflation is, and how to separate real values from nominal ones.

## Related
<!-- bite: fa6a7c9b-6d43-4a74-9dc0-6b93eb254de0 -->

- Previous: [[engineering-economics/07-interest-factors-2|07 — Interest Factors 2]] — gradient factors and using the six factors this lesson re-times.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: b5379d6c-1986-4be8-bad7-98d9691bebb4 -->

**Level:** Beginner. **Covers:** nominal and effective interest, using factors with non-yearly periods, continuous compounding, capitalized cost, and capitalized cost with replacement, in six formula-first worked examples (monthly and daily nominal-to-effective conversions, a monthly-payment factor use, continuous growth, a perpetual fund, and capitalized cost with replacement plus operating cost), each pictured, with pitfalls extended to six, a limits bite, and a worked-problems quiz.

**Where it sits:** lesson 08 of 38, the last lesson on interest before inflation.

**Source:** the author's own GEG 501 note, sections 5 and 14.5.
