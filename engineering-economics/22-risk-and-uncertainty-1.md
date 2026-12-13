---
id: cb0a731d-2193-4d50-8232-31a666b1f535
---

# Risk and Uncertainty 1: What They Are and the Five Categories

A coin toss and a brand-new battery factory are both unknown futures — so why is only one of them risk? Risk is when the outcome is unknown but its probabilities are known or can be estimated, and uncertainty is when even the probabilities are unknown.

## Before you start
<!-- bite: 085b5777-58e1-4a23-946e-fc8440611a9b -->

You should have finished part 5, ending with [[engineering-economics/21-cost-estimation-3|Cost Estimation 3]].

After this lesson you will be able to:

1. tell risk from uncertainty, with examples, and describe decisions under certainty, risk and uncertainty;
2. describe the five categories of risk in engineering economics, with their causes and examples;
3. explain how each category affects economic decisions.

## What risk and uncertainty are
<!-- bite: ba991fe9-4364-4fc1-ba5f-ad6cc14301e7 -->

All the earlier lessons used estimated numbers as if they were certain. In reality the future is not certain, so this part shows how to deal with that.

Think about two bets. In the first, I toss a fair coin: heads you win ₦1,000, tails you lose ₦1,000. You don't know what will happen, but you know the chances: 50-50. In the second, I ask you to bet on whether a brand-new kind of battery factory in a new country will make a profit. You have no idea of the chances at all. The first is risk. The second is uncertainty.

## Think of it like this
<!-- bite: a79292f1-555f-4357-9820-f87e1c901623 -->

Driving the usual Lagos route at rush hour, you do not know today's travel time — but twenty years of your own trips say it is usually 90 minutes, sometimes 3 hours. Unknown outcome, known pattern: that is risk. Driving a brand-new route through an unfamiliar town for the first time, you know neither the time nor how wrong your guess could be: that is uncertainty. The difference is not fear; it is whether history hands you probabilities.

**Where the analogy stops working.** Traffic history is abundant and yours; project probabilities often come from other people's records in other places. Risk tools (next lesson) trust those probabilities as if they were yours — a leap the analogy hides.

## Terms used in risk and uncertainty
<!-- bite: 4d750848-1a57-4a19-be19-94ac49592164 -->

1. **Risk**: This is a situation where the outcome is unknown but each outcome's probability is known or can be estimated from data, such as failure records or market data.
2. **Uncertainty**: This is a situation where the outcome is unknown *and* the probabilities are also unknown, because there is no history or the situation is new.
3. **Certainty**: This is the decision condition where alternatives and outcomes are all known. It is rare in real projects.
4. **Partial ignorance**: This is uncertainty where you can still assign subjective probabilities — your best-guess odds — which turns the problem into a risk problem.
5. **Complete ignorance**: This is uncertainty where you cannot assign even subjective probabilities, so the special decision rules of lesson 24 are needed.
6. **Five risk categories**: These are market, technical, financial, regulatory or political, and environmental risks — defined with causes and effects below.

## Risk vs uncertainty
<!-- bite: 73180f51-b725-42dd-bbed-e518393f31dc -->

- **Risk:** the outcome is unknown, but the probability of each outcome is **known or can be estimated**, because there is data (historical records, failure records, market data). Example: steel price has a 40% chance of rising and 60% of falling; a generator has a 10% chance of needing extra repairs each year. A fair coin and the stock market are the textbook examples.
- **Uncertainty:** the outcome is unknown and the **probability is also unknown**, because there is no history or the situation is new. Example: a brand-new technology, a sudden government policy, a plant in a region with no weather records.

> **Correction:** in one place (section 5.4) the textbook unit defines uncertainty the opposite way, as "probabilities known". That contradicts its own section 5.2 and your lecture. Use the definitions above.

## Worked example 1: classifying two futures, traced
<!-- bite: d4b548b3-b7fd-47e8-87e7-c69159572e1b -->

**Formula.** Two questions, in order: are outcomes known? If not, can probabilities be estimated from data?

**Knowns:** (a) a generator has a $10\%$ chance of needing extra repairs each year, from ten years of maintenance records. (b) a first-of-its-kind plant in a region with no weather records. **Want:** certainty, risk or uncertainty for each $=?$

## Worked example 1 continued: classifying both futures
<!-- bite: b42293f8-5225-4580-86e0-7ad40789952a -->

**Put in the values:** (a) outcomes unknown (breakdown or not), probabilities estimable from records $\Rightarrow$ **risk** — expected value and standard deviation (lesson 23) apply. (b) outcomes unknown and no records exist to estimate from $\Rightarrow$ **uncertainty** — subjective probabilities (partial ignorance) or lesson 24's rules (complete ignorance). Neither is certainty: in neither case is the outcome known in advance.

![Sorting a decision into certainty, risk or uncertainty with two questions: are the outcomes known, which is certainty, and can probabilities be estimated from data, which is risk; if not, it is uncertainty, handled by subjective probabilities under partial ignorance or by the five rules of lesson 24 under complete ignorance](images/ee-22-decision-lanes.svg)

## Certainty, risk and uncertainty
<!-- bite: 36960a22-ef17-4240-8379-efa5f2aa1270 -->

Decisions can be made under three conditions:

1. **Certainty:** you know the alternatives and outcomes. This is rare.
2. **Risk:** you know the probabilities.
3. **Uncertainty:** you don't.

Uncertainty comes in two forms. With **partial ignorance** you can assign subjective probabilities (your best guess at the odds), so it becomes a risk problem. With **complete ignorance** you cannot, so you need the special decision rules in lesson 24.

## The five categories of risk: what they are
<!-- bite: 846cfc8e-c105-4771-bcca-8420765a7370 -->

| Risk | What it is | Typical causes |
| --- | --- | --- |
| Market | Uncertainty from changes in market prices of inputs, outputs or materials | Global supply and demand changes, exchange rates, commodity cycles, inflation shocks, supply chain disruption |
| Technical | Failure of technology, equipment or design | Poor design or testing, manufacturing defects, ageing equipment, poor maintenance, operating conditions different from design |
| Financial | Changes in financial conditions that affect cost or returns | Interest rate changes, exchange rate swings, inflation shocks, loan repayment changes, tighter credit |
| Regulatory or political | Changes in laws or government rules | New tax laws, sudden bans, licensing rules, import duty changes |
| Environmental | Natural events or conditions that affect performance or safety | Extreme weather, flooding, drought, erosion, disasters, climate variability |

## The five categories: engineering examples
<!-- bite: 7530ae24-c39f-476b-9152-989f73f58ca1 -->

- **Market:** steel price rise makes construction dearer; diesel price changes affect running cost; an oil price crash cuts a refinery's revenue.
- **Technical:** a machine that keeps breaking down; a new solar inverter that underperforms; unexpected corrosion in a water plant.
- **Financial:** borrowing cost jumps from 12% to 18%; a company that borrows in dollars sees the naira fall.
- **Regulatory or political:** subsidy removal sharply raises fuel cost; new import tariff on foreign machinery; new building codes force redesign.
- **Environmental:** flooding damages equipment or delays work; high temperature reduces solar panel and turbine efficiency.

## Worked example 2: assigning five scenarios to the five categories
<!-- bite: 849f1b7b-cd7a-4b10-8839-40d0acdfa0b8 -->

**Formula.** For each scenario ask: what moved — a price, the machine's behaviour, money conditions, a government rule, or nature?

**Knowns:** five project shocks. **Want:** the category of each $=?$

**Put in the values:**

## Worked example 2 continued: assigning each scenario
<!-- bite: 6c16da2a-ab20-48f1-a7c6-8fe7242970b9 -->

| Scenario | Category | Why |
| --- | --- | --- |
| Diesel price jumps $40\%$ | Market | An input price moved |
| New inverter delivers half its rated output | Technical | Equipment underperforms its design |
| Borrowing rate rises $12\% \to 18\%$ | Financial | Cost of money changed |
| Import duty imposed on plant machinery | Regulatory | A government rule changed |
| Floodwater closes the site for six weeks | Environmental | A natural event stops work |

![The five categories of risk in engineering economics side by side: market risk from input and output prices, technical risk from failures, financial risk from interest and exchange rates, regulatory or political risk from government actions, and environmental risk from natural events](images/ee-22-categories.svg)

Categories can overlap — a subsidy removal (regulatory) shows up as a fuel-price jump (market) — so name the *source* first, then its market symptoms.

## How each category affects economic decisions
<!-- bite: 31b08a42-a679-4e95-8489-314ed45ff0a6 -->

- **Market:** changes cost estimates and operating cost projections, and can turn a good project into a bad one or the reverse.
- **Technical:** unpredictable repairs and downtime, lower output, shorter equipment life, higher replacement cost.
- **Financial:** lower profitability, some projects become unaffordable, loan schedules change, long-term projections become less certain.
- **Regulatory:** higher operating and legal cost, delays or stalls, redesign or retrofit.
- **Environmental:** higher insurance and repair cost, delays, unexpected replacement, less reliable projections.

Other risk types in the textbook unit: business, inflation, interest rate, credit, liquidity, derivative, cultural, currency and government policy risk.

Knowing the kinds of risk is step one. Step two is putting a number on how risky a project is, and that's the next lesson.

## Worked example 3: a market-risk shock priced into present worth
<!-- bite: 2bf26743-7055-4bd0-8081-56b81a42dc17 -->

**Formula.** Extra cost's present worth $=$ yearly extra cost $\times (P/A,i,n)$.

**Knowns:** a diesel-price rise (market risk, worked example 2) lifts a plant's running cost from ₦2,000,000 to ₦2,800,000 a year for the remaining $n = 5$ years at $i = 10\%$. **Want:** the shock's present-worth damage $=?$

## Worked example 3 continued: pricing the shock
<!-- bite: 02223ef0-caa7-44e9-bd76-a0327889da9e -->

**Put in the values:** extra yearly cost $= 2{,}800{,}000 - 2{,}000{,}000 = ₦800{,}000$. Damage $= 800{,}000 \times (P/A,10\%,5) = 800{,}000 \times 3.79078677 = \mathbf{₦3{,}032{,}629.42}$. A project whose PW cushion was under about ₦3.03 million flips from accept to reject on this shock alone — sensitivity analysis (lesson 25) formalises exactly this test.

![A market-risk effect traced into money: diesel price rises push a plant running cost from 2,000,000 naira to 2,800,000 naira a year, and the extra 800,000 naira a year over 5 years at 10 percent is worth 3,032,629 naira in present worth](images/ee-22-diesel-effect.svg)

## Common pitfalls
<!-- bite: 0b1b3fb1-f8b0-4e86-bc08-4e56d6312f5b -->

1. **Calling every unknown a risk.** Without estimable probabilities it is uncertainty, however familiar the words feel. The classification decides which tools are legal (worked example 1).
2. **Reversing the textbook's one wrong definition.** Section 5.4 of the unit swaps the definitions; the correction box above is the version your lecture uses. Probabilities known $\Rightarrow$ risk.
3. **Treating category labels as exclusive.** Subsidy removal is regulatory in source, market in symptoms (worked example 2). Overlapping categories are normal; forced single labels mislead.
## Common pitfalls continued: categories and certainty
<!-- bite: 11e1df78-507a-482e-99cb-1e197df150a4 -->

4. **Assuming certainty because a number was typed.** Earlier lessons' single-value PW assumed certainty for convenience. The estimate being printed does not make the future known.
5. **Assigning probabilities and calling it risk without data.** Guessed odds are *subjective probabilities under partial ignorance* — legitimate, but label them as guesses, not records.
6. **Ignoring political/regulatory risk in Nigerian projects.** Subsidy removal, tariffs and sudden bans are lecture-grade examples, not theory. They belong in the category list, not in a footnote.

## Limits: classification is a modelling choice
<!-- bite: 93743552-820d-491e-8694-486acb020bb1 -->

- **Risk and uncertainty are about your data, not the world.** The same pump failure is risk to a firm with records and uncertainty to one without. Borrowed probabilities import someone else's history — check it resembles yours.
- **Categories leak.** Exchange-rate moves are financial in source and market in effect; floods (environmental) cause technical failures. Effects-based grouping often matters more for decisions than source-based labels.
- **Complete ignorance is rarer than claimed.** Most "unknown odds" problems admit defensible subjective probabilities; reaching for lesson 24's rules first skips the cheaper partial-ignorance route.

## Check your understanding
<!-- bite: b0f3a48e-4603-4ca8-ac7c-540e150ff867 -->

Try each one before you open the answer.

1. <!-- q: mcq id="57a3ce7d" -->
   A water company has 20 years of pump failure records and estimates a 5% chance a pump fails in any year. Is this a situation of risk or uncertainty?

   - [x] Risk, because the probability can be estimated from data
   - [ ] Uncertainty, because the failure might not happen
   - [ ] Certainty, because the records are complete

   <details><summary>Answer</summary>

   Risk. The outcome is unknown, but the probability can be estimated from historical failure records.

   </details>

2. <!-- q: mcq id="c8fcd476" -->
   A firm plans to build the first plant of its kind in a region with no weather records, using a technology never used commercially. Which condition is this?

   - [ ] Certainty
   - [ ] Risk
   - [x] Uncertainty

   <details><summary>Answer</summary>

   Uncertainty: the outcome is unknown and so is the probability, because the situation is new and there is no history.

   </details>

3. <!-- q: mcq id="642a4ffc" -->
   A Nigerian firm borrows in US dollars to buy a plant, and the naira falls sharply against the dollar. Which category of risk is this?

   - [ ] Market
   - [ ] Technical
   - [x] Financial
   - [ ] Environmental

   <details><summary>Answer</summary>

   Financial risk: a change in financial conditions (the exchange rate) that raises the cost of repaying the loan.

   </details>

4. <!-- q: mcq id="a4a0a763" -->
   The government removes the fuel subsidy and a factory's running cost doubles. Which category of risk is this?

   - [ ] Market
   - [x] Regulatory or political
   - [ ] Technical
   - [ ] Environmental

   <details><summary>Answer</summary>

   Regulatory or political: a change in government rules. Subsidy removal is the lecture's own example.

   </details>

5. <!-- q: gap id="719109db" answers="partial;complete" -->
   Fill in the gaps. Under ___ ignorance you can assign subjective probabilities, so the problem becomes one of risk. Under ___ ignorance you cannot, so you need special decision rules.

   <details><summary>Answer</summary>

   Partial; complete.

   </details>

6. <!-- q: open id="2e6e28de" -->
   Write a short note on risk and uncertainty in engineering economic analysis.

   <details><summary>Answer</summary>

   Engineering economic analysis uses estimates of the future, which is not certain. Under risk, the outcome is unknown but the probability of each outcome is known or can be estimated from data (failure records, market data), so tools like expected value and standard deviation can be used. Under uncertainty, the probabilities are also unknown (new technology, sudden policy), so special rules such as maximin, maximax, Laplace and minimax regret are used, unless subjective probabilities can be assigned (partial ignorance). The five categories of risk are market, technical, financial, regulatory or political, and environmental; each can raise cost, delay a project or turn a good project into a bad one. Risk is managed by insurance, hedging, diversification and adjusting for risk (for example a higher MARR or a contingency), and tested with sensitivity analysis.

   </details>

## Check your understanding: worked problems
<!-- bite: 0a7e33a1-ab7a-4981-bbba-6f2a4cc427e3 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="7613f491" answer="1584950" accept="1,584,950|₦1,584,950" tolerance="10" -->
   A price shock adds ₦500,000 a year to a project's running cost for 4 years. At 10%, $(P/A, 10\%, 4) = 3.1699$. What is the present-worth damage of the shock, in naira?

   <details><summary>Answer</summary>

   $500{,}000 \times 3.1699 = \mathbf{₦1{,}584{,}950}$.

   </details>

2. <!-- q: mcq id="c54103c2" -->
   A drought cuts hydroelectric output for a whole season. Which category of risk is this?

   - [ ] Market
   - [ ] Technical
   - [ ] Financial
   - [x] Environmental

   <details><summary>Answer</summary>

   Environmental: a natural condition (drought) reducing performance. It may *cause* financial strain, but its source is environmental.

   </details>

3. <!-- q: mcq id="be875c8e" -->
   A manager facing a brand-new product judges its success chance at about 60% from instinct and similar launches elsewhere, with no firm records. Which condition is this?

   - [ ] Certainty
   - [ ] Complete ignorance
   - [x] Partial ignorance — subjective probabilities, so it can be treated as a risk problem
   - [ ] Risk, because the 60% came from records

   <details><summary>Answer</summary>

   Partial ignorance: probabilities are only subjective guesses, but assigning them (60/40) converts the problem into a risk problem with expected-value tools — honestly labelled as guesses.

   </details>

## Before moving on
<!-- bite: 41117bde-edf2-49cb-bab6-69d217a5ef3b -->

You can tell risk from uncertainty, name the five categories of risk with examples, and explain their effects. **Next:** [[engineering-economics/23-risk-and-uncertainty-2|Risk and Uncertainty 2]]: measuring risk.

## Related
<!-- bite: d810be84-c46d-4c69-94a4-219253871fe0 -->

- Previous: [[engineering-economics/21-cost-estimation-3|21 — Cost Estimation 3]] — estimation errors and scope creep, the uncertainty this part now names.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: 84d19627-ad99-40f9-8081-f390778ad3fc -->

**Level:** Beginner. **Covers:** risk and uncertainty, decisions under certainty, risk and uncertainty, partial and complete ignorance, and the five categories of risk with causes, examples and effects, in three traced worked examples (classifying two futures with the decision flowchart pictured, assigning five scenarios to the five categories, and pricing a market-risk shock at ₦3,032,629 of present worth), with pitfalls and limits bites and a worked-problems set.

**Where it sits:** lesson 22 of 38, part 1 of 3 on risk and uncertainty.

**Source:** the author's own GEG 501 note, section 9 (lecture and textbook unit 5), with a correction from section 15 of the note.
