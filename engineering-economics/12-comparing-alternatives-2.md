---
id: 754d128b-f43d-45fe-940d-575722413e4a
---

# Comparing Alternatives 2: Annual Worth and Future Worth

One machine lasts 3 years, the other 6 — how do you compare them fairly? The annual worth method turns every cash flow into an equal amount per year, and the future worth method moves every cash flow to the end of the project.

## Before you start
<!-- bite: d9eb59a9-27c7-47e5-9d74-49ebaa5dbe58 -->

You should know the present worth method from [[engineering-economics/11-comparing-alternatives-1|Comparing Alternatives 1]], and the A/P and A/F factors from [[engineering-economics/06-interest-factors-1|Interest Factors 1]].

After this lesson you will be able to:

1. calculate annual worth (AW), also called equivalent annual cost (EAC), from a project's cash flows or from its PW;
2. compare alternatives with different lives using annual worth;
3. solve a lease-or-buy break-even, and calculate future worth.

## What annual worth is
<!-- bite: 27bf4d28-db77-4d83-b13f-239b0931175d -->

Remember the limit of present worth? It only compares fairly when the alternatives have the same life. Annual worth fixes that.

Convert everything to an equal yearly amount over the project life. It is handy when lives differ, because you compare cost per year.

Think of it like comparing two phone plans: one is ₦30,000 for 3 months, the other ₦100,000 for a year. You don't compare 30,000 with 100,000. You compare the cost per month. Annual worth does the same for projects.

## Think of it like this
<!-- bite: b480cfd7-4502-48e4-b856-38b87cb519f2 -->

Hiring a taxi by the trip and owning a car both get you to work, but one bill arrives per trip and the other arrives as a big purchase plus small running costs. To choose, you work out what ownership really costs *per trip* — purchase spread over trips, plus fuel each trip. Annual worth does that for machines: it spreads the first cost over the years of service, so a 3-year pump and a 6-year pump can be compared per year of service, like cost per trip.

**Where the analogy stops working.** A taxi trip is identical every time, but a machine's yearly benefit is spread evenly by the method even when real savings wobble year to year. And comparing per year quietly assumes the shorter-lived machine is replaced by an identical one — the repeatability assumption the limits bite below names.

## Terms used in annual and future worth
<!-- bite: 14c4e58e-5b92-4933-98f6-13a4f9d94916 -->

1. **Annual worth (AW)**: This is every cash flow of a project turned into one equal amount per year over its life: $AW = PW\,(A/P,i,n)$.
2. **Equivalent annual cost (EAC)**: This is annual worth used on costs only — the equal yearly cost of owning and running an alternative. Lower EAC wins.
3. **Future worth (FW)**: This is every cash flow moved to the end of the project: $FW = PW\,(F/P,i,n)$. The ranking is the same as PW, seen from the end.
4. **Repeatability assumption**: This is the assumption, needed when lives differ, that the shorter-lived alternative will be replaced by an identical one, so cost-per-year comparisons stay fair.

## The annual worth formula
<!-- bite: 631b6a0e-b0a8-4a60-8684-b04b0e6b9a4b -->

You can get annual worth two ways. Spread the PW over the life with the capital recovery factor, or convert each part straight to a yearly amount:

$$AW = PW\,(A/P,i,n) \qquad AW = -C_0\,(A/P,i,n) + A + S\,(A/F,i,n)$$

The first cost is spread back over the life with A/P, the yearly amount stays as it is, and the salvage is turned into a yearly saving with A/F.

AW > 0 means a yearly profit over the life of the machine.

## Seeing the annual worth formula
<!-- bite: 91899b5c-1895-4610-b319-9ed4065f159c -->

![Annual worth formula on a fresh project: first cost 3,000,000 naira spread with A/P, yearly benefit 800,000 naira kept, salvage 250,000 naira turned into a yearly saving with A/F, giving an annual worth of 49,557 naira a year at 10 percent over 5 years](images/ee-lonely12-aw.svg)

The AW formula above, term by term on one time line: A/P spreads the cost, A/F saves the salvage yearly, and the benefit passes through untouched.

## Worked example 1: Machine A or Machine B again, by annual worth
<!-- bite: 274aa9ca-e25b-4651-8022-3a74603b3b0d -->

**Formula.** $AW = -C_0\,(A/P,i,n) + A$ (no salvage here): spread the first cost back over the life, add the yearly benefit.

**Knowns:** same machines as lesson 11 — A: $C_0 = ₦3{,}000{,}000$, $A = ₦1{,}200{,}000$ a year; B: $C_0 = ₦4{,}200{,}000$, $A = ₦1{,}700{,}000$ a year; both $n = 4$, $i = 10\%$. **Want:** $AW(A) = ?$ and $AW(B) = ?$

## Worked example 1 continued: spreading with A/P
<!-- bite: 157736e7-2cdb-4d3b-9c18-8c4e656460c5 -->

**Put in the values:** $(A/P, 10\%, 4) = 0.31547084$, so

- $AW(A) = -3{,}000{,}000 \times 0.31547084 + 1{,}200{,}000 = \mathbf{₦253{,}587.59}$ a year
- $AW(B) = -4{,}200{,}000 \times 0.31547084 + 1{,}700{,}000 = \mathbf{₦375{,}022.62}$ a year

(Your lecture's rounded factor $0.3155$ gives ₦253,500 and ₦374,900.) B is still preferred — AW is PW spread evenly, here by dividing by $(P/A,10\%,4)$, so it must agree with PW when lives are equal.

![Annual worths of machines A and B over 4 years at 10 percent with exact factors: A earns 253,587 naira a year and B earns 375,022 naira a year, so B is preferred, exactly as present worth ranked them](images/ee-12-aw-ab.svg)

## Worked example 2: from PW to AW
<!-- bite: 1ce36395-a6ea-4ce9-ae92-cfe9652716d7 -->

**Formula.** First $PW = -C_0 + A\,(P/A,i,n) + S\,(P/F,i,n)$, then $AW = PW\,(A/P,i,n)$.

**Knowns (textbook):** $C_0 = 40{,}000$, $A = 10{,}000$ a year for $n = 10$ years, $S = 5{,}000$, $i = 15\%$. **Want:** $PW = ?$ then $AW = ?$

## Worked example 2 continued: PW first, then AW
<!-- bite: 43fb52ba-678b-4803-8a23-9db3b8b86af7 -->

**Put in the values:** $(P/A, 15\%, 10) = 5.01876881$ and $(P/F, 15\%, 10) = 0.24718471$, so $PW = -40{,}000 + 50{,}187.69 + 1{,}235.92 = \mathbf{11{,}423.61}$. Then $(A/P, 15\%, 10) = 0.19925207$, so $AW = 11{,}423.61 \times 0.19925207 = \mathbf{2{,}276.43}$ a year. (The textbook's rounded factors give PW 11,424 and AW 2,277.) AW is positive, so accept. This is the same machine as question 6 in the practice booklet, so you've now seen the method for it.

![Textbook machine over 10 years at 15 percent: first cost 40,000 at year 0, yearly benefit 10,000 at the ends of years 1 to 10 and salvage 5,000 at year 10; its present worth is 11,424 with exact factors, and spreading that present worth over 10 years gives an annual worth of about 2,276 a year](images/ee-12-textbook-pw.svg)

## Worked example 3: different lives, where annual worth wins
<!-- bite: 72379da3-d59e-4d42-82ba-0c0b395a3e69 -->

Here is the case PW can't handle. **Formula.** For cost-only alternatives, $EAC = C_0\,(A/P,i,n) + \text{yearly cost}$, and a salvage value would come off as $-\,S\,(A/F,i,n)$ because it reduces the yearly cost.

**Knowns:** Pump X: $C_0 = ₦10{,}000$, $n = 3$, running cost ₦2,000 a year. Pump Y: $C_0 = ₦16{,}000$, $n = 6$, running cost ₦1,500 a year. MARR $10\%$, no salvage either side. **Want:** $EAC(X) = ?$ and $EAC(Y) = ?$

## Worked example 3 continued: cost per year
<!-- bite: fcae9f94-8f4e-4fb4-ba9b-7fc5c0b95ef6 -->

**Put in the values:** $(A/P, 10\%, 3) = 0.40211480$ and $(A/P, 10\%, 6) = 0.22960738$, so

- $EAC(X) = 10{,}000 \times 0.40211480 + 2{,}000 = \mathbf{₦6{,}021.15}$ a year
- $EAC(Y) = 16{,}000 \times 0.22960738 + 1{,}500 = \mathbf{₦5{,}173.72}$ a year

Y costs less per year, so choose Y — even though Y's first cost is bigger. (This assumes X would be replaced by an identical pump after 3 years, which is the usual assumption.) This example was added for this lesson.

![Equivalent annual cost of two pumps with different lives at 10 percent: pump X costs 6,021 naira a year over its 3-year life, pump Y costs 5,174 naira a year over its 6-year life, so Y is cheaper per year and is chosen](images/ee-12-pumps-eac.svg)

## Worked example 4: lease or buy, a break-even with interest
<!-- bite: 6c0f66c0-1319-4b87-8c4b-77b8e70c009d -->

**Formula.** Write each option as an equivalent annual cost in the usage $x$, then set them equal and solve.

**Knowns (FE review):** leasing costs $\$0.15$ per km. Buying: first cost $\$5{,}000$, 3-year life, salvage $\$1{,}200$, running cost $\$0.04$ per km, insurance $\$500$ a year, $i = 10\%$. **Want:** the break-even usage $x = ?$ km a year.

## Worked example 4 continued: setting the EACs equal
<!-- bite: a9b3a2d0-7b6a-4242-9677-0cb51a494861 -->

**Put in the values:** $(A/P, 10\%, 3) = 0.40211480$ and $(A/F, 10\%, 3) = 0.30211480$.

1. $EAC(\text{buy}) = 0.04x + 500 + 5{,}000 \times 0.40211480 - 1{,}200 \times 0.30211480 = 0.04x + 2{,}148.04$.
2. $EAC(\text{lease}) = 0.15x$.
3. Set them equal: $0.15x = 0.04x + 2{,}148.04$, so $0.11x = 2{,}148.04$ and $x = \mathbf{19{,}528}$ km a year to break even.

Drive more than that and buying is cheaper; below it, leasing wins — the crossing point in the picture. The same idea, without interest, comes back in break-even analysis (lesson 27).

## Seeing worked example 4
<!-- bite: 9f1c6c63-5ebb-45c1-afb3-509faa5470a1 -->

![Lease-or-buy break-even at 10 percent: leasing costs 0.15 dollars per kilometre while buying costs 0.04 dollars per kilometre plus a fixed equivalent annual cost of about 2,148 dollars a year; the lines cross at about 19,528 kilometres a year](images/ee-12-lease-buy.svg)

## Worked example 5: annual worth straight from the cash flows, with salvage
<!-- bite: b942b4e4-45a5-445a-86ab-2c020e26895e -->

**Formula.** $AW = -C_0\,(A/P,i,n) + A + S\,(A/F,i,n)$: spread the first cost with A/P, keep the yearly amount, and turn salvage into a yearly saving with A/F.

**Knowns:** $C_0 = ₦4{,}000{,}000$, $A = ₦900{,}000$ a year for $n = 6$ years, $S = ₦400{,}000$, $i = 10\%$. **Want:** $AW = ?$

## Worked example 5 continued: first cost spread, salvage saved
<!-- bite: 33559bb8-5196-4076-8b0f-c0c2cec93606 -->

**Put in the values:** $(A/P, 10\%, 6) = 0.22960738$ and $(A/F, 10\%, 6) = 0.12960738$, so

$$AW = -4{,}000{,}000 \times 0.22960738 + 900{,}000 + 400{,}000 \times 0.12960738 = \mathbf{₦33{,}413.43} \text{ a year}$$

A small positive yearly profit — accept, though barely: one bad year of benefits would erase it. Note the salvage contributes only ₦51,843 a year of that AW; spreading ₦400,000 at the end over 6 years shrinks it properly.

![Annual worth built straight from the cash flows: first cost 4,000,000 naira, yearly net benefit 900,000 naira for 6 years and salvage 400,000 naira at year 6 at 10 percent give an annual worth of 33,413 naira a year, a small positive yearly profit](images/ee-12-fresh-aw.svg)

## Future worth (FW)
<!-- bite: df5b559c-adab-47ac-8634-ebbb751bdd21 -->

Same idea as PW, but every cash flow is moved to the **end** of the project:

$$FW = PW\,(F/P, i, n)$$

The decision rule is the same: FW > 0 accept, and the highest FW wins. Use it when you care about the value at the end, for example how much a savings plan will be worth at retirement.

## Worked example 6: future worth of Machine B
<!-- bite: 99a2f154-6c67-436f-b186-a4558d21a3b3 -->

**Knowns:** $PW(B) = ₦1{,}188{,}771.26$ from lesson 11 (exact factors), $i = 10\%$, $n = 4$. **Want:** $FW = ?$

**Put in the values:** $FW = 1{,}188{,}771.26 \times (F/P, 10\%, 4) = 1{,}188{,}771.26 \times 1.4641 = \mathbf{₦1{,}740{,}480}$ at the end of year 4. (The rounded-factor PW of ₦1,188,830 gives ₦1,740,566.)

![Future worth of machine B at the end of year 4: its present worth of 1,188,771 naira grown forward at 10 percent for 4 years is a future worth of 1,740,480 naira, the same decision as present worth and annual worth seen from the end of the project](images/ee-12-fw-b.svg)

PW, AW and FW all give the same ranking because each is the others multiplied by a positive factor. The next method is different: it gives the answer as a percentage, and that brings a few traps.

## Common pitfalls
<!-- bite: ed5d3097-f128-4a3f-8dd8-31b253b05b12 -->

1. **Spreading salvage with A/P instead of A/F.** Salvage is a future sum turned into a yearly saving: $S\,(A/F,i,n)$ (worked example 5). A/P is for spreading a present cost.
2. **Comparing EACs computed at different rates or over different jobs.** EAC is only comparable for the same job at the same MARR.
3. **Forgetting the repeatability assumption.** Saying "Y costs less per year" (worked example 3) silently assumes X is replaced identically at year 3. If no replacement will be bought, the comparison itself changes.
4. **Setting lease and buy equal with different usage units.** Both EACs must be in the same $x$ — kilometres a year in worked example 4 — before you solve.
5. **Reading AW > 0 as "big profit".** Worked example 5's ₦33,413 a year on a ₦4,000,000 machine is barely positive. Size matters alongside sign.
6. **Expecting FW to disagree with PW.** FW is PW times a positive factor; rankings cannot change. If yours did, an arithmetic slip did it.

## Limits: what annual worth assumes
<!-- bite: 08c52d31-daa0-4275-9985-4c193948ce83 -->

- **Repeatability is an assumption, not a fact.** Different-lives EAC comparisons need the shorter asset replaced like-for-like, at the same cost, forever. Technology change usually breaks that — which is a reason to state the assumption, not to abandon the method.
- **Even yearly amounts are a model.** AW spreads lumpy real savings into a level yearly figure. Two projects with the same AW can have very different year-by-year cash risk.
- **FW inherits PW's rate.** Moving everything to the end does not remove the MARR choice; it only changes the date on the answer.

## Check your understanding
<!-- bite: bb79d846-9caa-4a44-9840-811327f7cbab -->

Try each one before you open the answer.

1. <!-- q: exact id="9f1ab858" answer="76662.48" sigfigs="4" tolerance="60" -->
   A machine costs ₦2,000,000, gives a net benefit of ₦600,000 a year for 5 years, and has a salvage value of ₦200,000 at the end of year 5. The MARR is 12%, so (A/P, 12%, 5) = 0.2774 and (A/F, 12%, 5) = 0.1574. What is its annual worth, in naira?

   <details><summary>Answer</summary>

   AW = −2,000,000 × 0.2774 + 600,000 + 200,000 × 0.1574 = −554,800 + 600,000 + 31,480 ≈ ₦76,680 a year (₦76,662 with exact factors). Positive, so accept.

   </details>

2. <!-- q: exact id="b14cb3ab" answer="5400" accept="5,400|₦5,400" tolerance="5" -->
   A project has a present worth of ₦20,000 over a 5-year life. At the MARR, (A/P, i, 5) = 0.2700. What is its annual worth, in naira?

   <details><summary>Answer</summary>

   AW = PW × (A/P) = 20,000 × 0.2700 = ₦5,400 a year.

   </details>

3. <!-- q: mcq id="e94ccd4a" -->
   Machine P lasts 4 years and Machine Q lasts 7 years. Both do the same job. Which method compares them most directly?

   - [ ] Present worth over each machine's own life
   - [x] Annual worth (equivalent annual cost)
   - [ ] Payback period
   - [ ] Adding up each machine's costs

   <details><summary>Answer</summary>

   Annual worth. It compares cost per year, so different lives don't matter. Present worth over different lives is not a fair comparison.

   </details>

4. <!-- q: exact id="9751df9c" answer="19386.67" sigfigs="3" tolerance="20" -->
   Leasing a van costs ₦0.20 per km. Buying one gives an equivalent annual cost of 0.05x + 2,908, where x is km a year. How many km a year make the two equal?

   <details><summary>Answer</summary>

   0.20x = 0.05x + 2,908, so 0.15x = 2,908 and x ≈ 19,387 km a year. Drive more than that and buying is cheaper.

   </details>

5. <!-- q: mcq id="12ec1dc6" -->
   At 10%, Project S has PW = ₦500,000 and Project T has PW = ₦650,000, both over 4 years. Which has the higher future worth at the end of year 4?

   - [ ] Project S
   - [x] Project T
   - [ ] You can't tell without the cash flows

   <details><summary>Answer</summary>

   Project T. FW = PW × (F/P, 10%, 4), the same positive factor for both, so the ranking doesn't change.

   </details>

## Check your understanding: worked problems
<!-- bite: 9d7c134f-532b-41e8-b5e0-3f8e867229d3 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="dc31ea90" answer="8265.6" sigfigs="4" tolerance="5" -->
   A project has a present worth of ₦36,000 over a 6-year life. At the MARR, $(A/P, i, 6) = 0.2296$. What is its annual worth, in naira?

   <details><summary>Answer</summary>

   $AW = PW \times (A/P) = 36{,}000 \times 0.2296 = \mathbf{₦8{,}265.60}$ a year.

   </details>

2. <!-- q: exact id="f48b0ebf" answer="366025" sigfigs="4" tolerance="30" -->
   A project's present worth is ₦250,000 over a 4-year life. At 10%, $(F/P, 10\%, 4) = 1.4641$. What is its future worth at the end of year 4, in naira?

   <details><summary>Answer</summary>

   $FW = PW \times (F/P) = 250{,}000 \times 1.4641 = \mathbf{₦366{,}025}$.

   </details>

3. <!-- q: exact id="0a57885b" answer="8022" accept="8,022|₦8,022" -->
   Two pumps do the same job. Pump X: first cost ₦24,000, 4-year life, running cost ₦3,000 a year. Pump Y: first cost ₦30,000, 8-year life, running cost ₦2,400 a year. At 10%, $(A/P, 10\%, 4) = 0.3155$ and $(A/P, 10\%, 8) = 0.1874$. What is pump Y's equivalent annual cost, in naira?

   <details><summary>Answer</summary>

   $EAC(Y) = 30{,}000 \times 0.1874 + 2{,}400 = 5{,}622 + 2{,}400 = \mathbf{₦8{,}022}$ a year — below X's $24{,}000 \times 0.3155 + 3{,}000 = ₦10{,}572$, so Y is cheaper per year despite the bigger first cost.

   </details>

4. <!-- q: exact id="76d0612a" answer="20000" accept="20,000" -->
   Leasing a truck costs ₦0.25 per km. Buying one gives an equivalent annual cost of $0.08x + 3{,}400$, where $x$ is km a year. How many km a year make the two equal?

   <details><summary>Answer</summary>

   $0.25x = 0.08x + 3{,}400$, so $0.17x = 3{,}400$ and $x = \mathbf{20{,}000}$ km a year. Drive more and buying is cheaper.

   </details>

## Before moving on
<!-- bite: d60d6448-299f-440d-afc6-42ad6669063b -->

You can calculate annual worth and future worth, compare machines with different lives, and solve a lease-or-buy break-even. **Next:** [[engineering-economics/13-comparing-alternatives-3|Comparing Alternatives 3]]: the internal rate of return.

## Related
<!-- bite: bb3660b6-6666-4113-bc19-322bfb905a76 -->

- Previous: [[engineering-economics/11-comparing-alternatives-1|11 — Comparing Alternatives 1]] — present worth and the MARR that annual worth spreads.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: 04d3b441-d431-4424-8eb9-afbfb824c169 -->

**Level:** Beginner. **Covers:** annual worth (equivalent annual cost) and future worth, in six formula-first worked examples (Machines A and B by AW with exact factors, PW-to-AW on the textbook machine, different-lives pumps, the FE lease-or-buy break-even, a fresh AW-with-salvage case, and Machine B's future worth), each pictured, with pitfalls and limits bites and a worked-problems quiz.

**Where it sits:** lesson 12 of 38, part 2 of 4 on comparing alternatives.

**Source:** the author's own GEG 501 note, section 6. The different-lives pump example and the Machine B future worth were added for this lesson.
