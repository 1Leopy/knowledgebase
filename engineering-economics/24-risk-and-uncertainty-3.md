---
id: e5912c11-a485-41a0-b7c3-cd75781a643c
---

# Risk and Uncertainty 3: Decisions Under Risk and Ignorance

Highest average, safest worst case, least regret — why do the rules disagree? Decision rules are ways of choosing a strategy from a payoff table, with or without knowing the probabilities.

## Before you start
<!-- bite: adfabbf0-3cd7-482b-b2d6-15565795c09f -->

You should know expected value and standard deviation from [[engineering-economics/23-risk-and-uncertainty-2|Risk and Uncertainty 2]].

After this lesson you will be able to:

1. read a payoff table, and choose a strategy under risk with expected value and standard deviation;
2. apply the Laplace, Wald (maximin), maximax, Savage (minimax regret) and Hurwicz rules under complete ignorance;
3. name the four ways to manage risk.

## What a payoff table is
<!-- bite: f6c8c483-6ab5-4cce-94e6-f74c97ad70dc -->

A **payoff table** lists your strategies down the side and the possible states of the world across the top. Each cell is what you'd get if you chose that strategy and that state happened.

The whole lesson uses one example. A firm chooses between three pricing strategies. The payoffs are rates of return (%) in three states of the economy.

| Strategy | Expansion | Stability | Contraction |
| --- | --- | --- | --- |
| Raise price | 25 | 15 | −10 |
| No change | 15 | 20 | −5 |
| Lower price | 15 | 0 | 5 |

## Think of it like this
<!-- bite: 301778a9-8aaf-4fe3-be5c-9025d1a637a4 -->

Choosing between two routes to work when it might rain: one route is always slow but never floods, the other is fast unless it floods badly. A payoff table is that choice written down — strategies down the side, possible weathers across the top, your payoff in every cell. The five rules below are five tempers for reading such a table: average everything, guard the worst case, chase the best, minimise regret, or blend optimism with caution.

**Where the analogy stops working.** Weather presents two states; payoff tables present the states someone bothered to imagine. A rule can only choose among listed strategies against listed states — an unlisted flood embarrasses all five rules equally.

## Terms used in decision rules
<!-- bite: a74b58b6-328d-416e-9f72-d4331cd5a8a0 -->

1. **Payoff table**: This is the grid of strategies (rows) against states of the world (columns), each cell the return if that strategy meets that state.
2. **Laplace rule**: This assumes all states equally likely under complete ignorance and picks the best average payoff.
3. **Wald rule (maximin)**: This picks the strategy whose *worst* payoff is best — the most pessimistic, risk-averse rule.
4. **Maximax rule**: This picks the strategy whose *best* payoff is best — the most optimistic rule.
5. **Savage rule (minimax regret)**: This builds regret $=$ best payoff in the state minus your payoff, then picks the smallest maximum regret.
6. **Hurwicz rule**: This scores each strategy $\alpha \times \text{best} + (1-\alpha) \times \text{worst}$, with optimism index $\alpha$ between $0$ (maximin) and $1$ (maximax).

## Worked example 1: deciding under risk, with probabilities
<!-- bite: 6bf21602-2a3d-406a-ae69-b553975f78fc -->

**Formula.** $E = \sum x_i p_i$ per strategy (lesson 23), with $\sigma$ alongside.

**Knowns:** under risk the firm knows the probabilities: $35\%$ expansion, $50\%$ stability, $15\%$ contraction, on the payoff table above. **Want:** each strategy's mean and $\sigma$ $=?$

## Worked example 1 continued: means and spreads
<!-- bite: 3b41ee33-388a-41ff-aed5-704da0b3b14b -->

| Strategy | Mean | Std dev |
| --- | --- | --- |
| Raise price | 14.75 | 11.34 |
| No change | 14.5 | 8.5 |
| Lower price | 6.0 | 6.8 |

For example, Raise price: $0.35 \times 25 + 0.5 \times 15 + 0.15 \times (-10) = 8.75 + 7.5 - 1.5 = 14.75$.

![Expected returns under risk with probabilities 0.35, 0.50 and 0.15: Raise price 14.75 percent, No change 14.5 percent and Lower price 6.0 percent, with Raise price also carrying the widest spread](images/ee-24-means-bars.svg)

## Deciding under risk: reading the result
<!-- bite: fcc33509-842f-44a0-aee8-a597213712d0 -->

So which strategy wins under risk? Raise price has the highest expected return, but it also has the highest spread, and expected value ignores the manager's attitude to risk. A risk-averse manager might take No change: almost the same mean, much less spread.

> **Correction:** your handout shows 9.5 and 9.86 for "No change". Those two numbers are wrong. The mean is 14.5 and the standard deviation is about 8.5. The other two rows are right.

## Worked example 2: Laplace under complete ignorance
<!-- bite: 61aaae1c-5b27-440c-a063-b853e2e93495 -->

Now suppose the firm has no idea of the probabilities. Under complete ignorance there are four rules, all on the same payoff table.

**Formula.** Laplace average $= \frac{\text{sum of the strategy's payoffs}}{\text{number of states}}$.

**Knowns:** the pricing payoff table, probabilities unknown. **Want:** each Laplace average $=?$

## Worked example 2 continued: averaging each row
<!-- bite: cff8ee82-5174-4ce3-8811-ecd257e7cdef -->

- Raise price = (25 + 15 − 10)/3 = 10.
- No change = (15 + 20 − 5)/3 = 10.
- Lower price = (15 + 0 + 5)/3 = 6.67.

Raise and No change tie, so choose **No change** because its spread is smaller (σ 10.80 against 14.72, taking the three states as equally likely).

> **Correction:** the handout simply says "No change is chosen". It is a tie on the average, and No change wins on lower spread.

![Laplace averages under complete ignorance, all states equally likely: Raise price and No change tie at 10 percent, Lower price averages 6.67 percent, and the tie is broken for No change by its smaller spread, 10.80 against 14.72](images/ee-24-laplace-bars.svg)

## Worked example 3: Wald (maximin) and maximax, the two extremes
<!-- bite: b5afac57-f0a7-40f9-b63d-595635d0a20f -->

**Formula.** Wald: $\max(\text{each strategy's worst payoff})$. Maximax: $\max(\text{each strategy's best payoff})$.

**Knowns:** the pricing payoff table, probabilities unknown. **Want:** both extreme choices $=?$

## Worked example 3 continued: worst and best cases
<!-- bite: b909146e-8345-4276-8d83-d7866aefeb82 -->

**Put in the values:** worst payoffs are Raise $-10$, No change $-5$, Lower $0$ — best worst is $0$, so Wald chooses **Lower price** (very pessimistic, risk-averse). Best payoffs are $25$, $20$, $15$ — best best is $25$, so maximax chooses **Raise price** (very optimistic, for risk lovers).

![Each pricing strategy drawn from its worst payoff to its best: Raise price spans minus 10 to 25 percent, No change minus 5 to 20, and Lower price 0 to 15; Wald maximin picks Lower price for the best worst case, 0, while maximax picks Raise price for the best best case, 25](images/ee-24-range-chart.svg)

Maximin asks "what's the worst that can happen?" and maximax asks "what's the best?". They're the two extremes, and they pick opposite strategies here.

## Worked example 4: Savage (minimax regret)
<!-- bite: 1f6b86ab-a1a9-4605-b010-cfd0df38993d -->

**Regret** is the gap between a payoff and the best payoff in that state: how much you'd kick yourself for not choosing the best strategy. Build a regret table, take each strategy's largest regret, and choose the smallest of those.

**Formula.** $\text{Regret}_{ij} = \text{best payoff in state } j - \text{payoff}_{ij}$; choose $\min_i(\max_j \text{regret}_{ij})$.

The best payoffs are 25 (expansion), 20 (stability) and 5 (contraction).

## Worked example 4 continued: building the regret table
<!-- bite: 0910c8fd-1718-49c2-adf1-2d90f624994b -->

| Strategy | Expansion | Stability | Contraction | Max regret |
| --- | --- | --- | --- | --- |
| Raise price | 0 | 5 | 15 | 15 |
| No change | 10 | 0 | 10 | **10** |
| Lower price | 10 | 20 | 0 | 20 |

## Seeing worked example 4
<!-- bite: 006559a3-3937-43b6-9689-141fac9b6772 -->

![Maximum regret under the Savage rule: Raise price risks a worst regret of 15, No change 10 and Lower price 20, so No change is chosen for the smallest maximum regret](images/ee-24-regret-bars.svg)

Choose **No change**. Savage is neither too optimistic nor too pessimistic, so it suits long-term capital projects where you want a satisfactory return with moderate risk.

> **Correction:** the handout gives Lower price a contraction regret of 10. It is 0, because the best payoff in contraction is 5 and Lower price earns 5. Its maximum regret is still 20, so No change is still the Savage choice.

## Worked example 5: Hurwicz, between the extremes
<!-- bite: 9f683ef7-e2e5-4618-b8e4-03df1b13a8ab -->

**Hurwicz** (general knowledge, the handout only names it) is a blend of the two extremes. Pick an optimism index α between 0 and 1 and score each strategy as α × best + (1 − α) × worst.

α = 1 is maximax and α = 0 is maximin. The handout notes that maximax and maximin are the two extreme cases of Hurwicz.

## Worked example 5 continued: scoring at α = 0.6
<!-- bite: 2bd53cf1-8311-4a95-a3ff-5b779ae04249 -->

With α = 0.6: Raise price = 0.6 × 25 + 0.4 × (−10) = 11, No change = 0.6 × 20 + 0.4 × (−5) = 10, Lower price = 0.6 × 15 + 0.4 × 0 = 9. So Raise price, for a fairly optimistic manager. (This α = 0.6 working was added for this lesson.)

![Hurwicz scores with optimism index 0.6 on the pricing strategies: Raise price scores 11, No change 10 and Lower price 9, so a fairly optimistic manager chooses Raise price](images/ee-24-hurwicz-bars.svg)

No rule suits every situation. Pick the one that fits the circumstances and the organisation's attitude to risk.

## Four ways to manage risk
<!-- bite: f1a96b97-cc6b-4063-b1cb-76d81e3b88bb -->

1. **Insurance:** transfer the risk through a policy.
2. **Hedging:** offset an expected loss with an expected profit from another contract.
3. **Diversification:** spread money over several investments so each carries less risk.
4. **Adjusting for risk:** make a provision (such as a contingency allowance or a higher MARR) to offset the expected loss. This connects back to the MARR in lesson 11 and to contingency in lesson 21.

All these rules need probabilities or a full payoff table. There's a simpler test that needs neither, and it's the most used of all: sensitivity analysis.

## Common pitfalls
<!-- bite: 8735daa5-9268-46c3-9350-6d5b645c5ede -->

1. **Using ignorance rules when probabilities exist.** Wald and maximax throw away known probabilities. If the firm knows $35/50/15$, expected value (worked example 1) is the honest tool.
2. **Breaking a Laplace tie by coin flip.** Worked example 2 ties at $10$; the spread ($\sigma$ 10.80 vs 14.72) is the stated tiebreak. Ties deserve a second criterion, not a shrug.
3. **Confusing maximax with "best average".** Maximax looks only at each row's maximum (worked example 3, right-hand dots). A strategy mediocre everywhere but brilliant once wins maximax and nothing else.
## Common pitfalls continued: rules misused
<!-- bite: 609aa094-0221-4980-aea7-f5d67504804c -->

4. **Building regret against the wrong column bests.** Regret is per *state*: best payoff in that column minus yours. The handout's Lower-price contraction regret correction (worked example 4) is exactly this slip.
5. **Treating the Hurwicz $\alpha$ as measured.** $\alpha = 0.6$ is a stated temperament, not data. Report the $\alpha$ with the answer, or the score looks objective.
6. **Forgetting attitudes when rule and manager disagree.** A risk-averse board handed a maximax answer (worked example 3) will not fund it. Match the rule to the organisation, then compute.

## Limits: five tempers, one table
<!-- bite: cc9afcdf-2510-4a17-ae4e-bc9a3d34db33 -->

- **Every rule inherits the table's imagination.** Strategies and states not listed cannot be chosen or hedged. The payoff table's completeness matters more than the rule applied to it.
- **Laplace's equal likelihood is an assumption dressed as neutrality.** With three states it invents $1/3$ each; with four states, $1/4$. The answer moves with the slicing.
- **Regret depends on the menu.** Add a fourth strategy and column bests — hence every regret — can change the Savage winner without any payoff changing.

## Check your understanding
<!-- bite: 10e24fda-113e-4601-bc36-789c22465837 -->

Try each one before you open the answer. Every question uses this payoff table (returns in %):

| Plant size | Boom | Normal | Slump |
| --- | --- | --- | --- |
| Big | 40 | 20 | −15 |
| Medium | 25 | 18 | 0 |
| Small | 12 | 10 | 6 |

1. <!-- q: mcq id="9f1ab859" -->
   Plant sizes and their returns (%) are: Big 40 boom, 20 normal, −15 slump; Medium 25, 18, 0; Small 12, 10, 6. Which plant does the Wald (maximin) rule choose?

   - [ ] Big
   - [ ] Medium
   - [x] Small

   <details><summary>Answer</summary>

   Small. The worst payoffs are −15, 0 and 6, and the best of those is 6.

   </details>

2. <!-- q: mcq id="b14cb3ac" -->
   Plant sizes and their returns (%) are: Big 40 boom, 20 normal, −15 slump; Medium 25, 18, 0; Small 12, 10, 6. Which plant does the maximax rule choose?

   - [x] Big
   - [ ] Medium
   - [ ] Small

   <details><summary>Answer</summary>

   Big. The best payoffs are 40, 25 and 12, and the best of those is 40.

   </details>

3. <!-- q: gap id="e94ccd4b" answers="21;15;28;Medium|medium" -->
   Plant sizes and their returns (%) are: Big 40 boom, 20 normal, −15 slump; Medium 25, 18, 0; Small 12, 10, 6. Fill in the gaps for the Savage rule. The maximum regret of Big is ___, of Medium is ___, of Small is ___, so the rule chooses ___.

   <details><summary>Answer</summary>

   The best payoffs per state are 40, 20 and 6.
   - Big: regrets 0, 0, 21, max 21.
   - Medium: regrets 15, 2, 6, max 15.
   - Small: regrets 28, 10, 0, max 28.
   The smallest maximum regret is 15, so Medium.

   </details>

4. <!-- q: exact id="9751df9d" answer="19" -->
   Plant sizes and their returns (%) are: Big 40 boom, 20 normal, −15 slump; Medium 25, 18, 0; Small 12, 10, 6. The probabilities are 30% boom, 50% normal and 20% slump. What is the expected return of the Big plant, in percent?

   <details><summary>Answer</summary>

   0.3 × 40 + 0.5 × 20 + 0.2 × (−15) = 12 + 10 − 3 = 19%. (Medium gives 16.5% and Small 9.8%.)

   </details>

5. <!-- q: exact id="12ec1dc7" answer="18" -->
   Plant sizes and their returns (%) are: Big 40 boom, 20 normal, −15 slump; Medium 25, 18, 0; Small 12, 10, 6. Using the Hurwicz rule with optimism index α = 0.6, what is the Big plant's score?

   <details><summary>Answer</summary>

   α × best + (1 − α) × worst = 0.6 × 40 + 0.4 × (−15) = 24 − 6 = 18. (Medium scores 15 and Small 9.6, so Big is chosen.)

   </details>

6. <!-- q: mcq id="8dfcb9a7" -->
   A firm buys fuel on a contract that fixes next year's price, so a price rise won't hurt it. Which way of managing risk is this?

   - [ ] Insurance
   - [x] Hedging
   - [ ] Diversification
   - [ ] Adjusting for risk

   <details><summary>Answer</summary>

   Hedging: a contract that offsets an expected loss (a fuel price rise) with a gain on the contract.

   </details>

## Check your understanding: worked problems
<!-- bite: dcedddbb-9e00-4d34-ac97-683c49e69a29 -->

Work each one out on paper first, then type your answer. Each question carries its own payoffs.

1. <!-- q: exact id="ddd3d9a4" answer="11.67" sigfigs="3" tolerance="0.05" -->
   A strategy returns $30\%$, $-5\%$ and $10\%$ in three states, probabilities unknown. What is its Laplace average, in percent?

   <details><summary>Answer</summary>

   $\frac{30 + (-5) + 10}{3} = \frac{35}{3} \approx \mathbf{11.67\%}$.

   </details>

2. <!-- q: exact id="6a1090ac" answer="8" -->
   Using the Hurwicz rule with optimism index $\alpha = 0.4$, a strategy's best payoff is $50\%$ and its worst is $-20\%$. What is its Hurwicz score, in percent?

   <details><summary>Answer</summary>

   $0.4 \times 50 + 0.6 \times (-20) = 20 - 12 = \mathbf{8\%}$.

   </details>

3. <!-- q: mcq id="e2d41b9d" -->
   Two strategies pay, in states A and B: X pays $20$ in A and $0$ in B; Y pays $12$ in A and $10$ in B. Which does the Savage (minimax regret) rule choose?

   - [ ] X, because its best payoff is highest
   - [x] Y, because its maximum regret (8) is smaller than X's (10)
   - [ ] X, by the Laplace average

   <details><summary>Answer</summary>

   Y. Column bests are $20$ (A) and $10$ (B). Regrets: X is $0, 10$ (max $10$); Y is $8, 0$ (max $8$). Smallest maximum regret wins, so Y.

   </details>

## Before moving on
<!-- bite: 7d56efd9-b05f-462c-8a82-5d91ab07cc3b -->

You can choose a strategy under risk and under complete ignorance with five rules, and name the four ways to manage risk. **Next:** [[engineering-economics/25-sensitivity-analysis|Sensitivity Analysis]]: which estimate, if wrong, would change your decision.

## Related
<!-- bite: d5c2dbdf-7c8d-4ebe-b08d-709ded481806 -->

- Previous: [[engineering-economics/23-risk-and-uncertainty-2|23 — Risk and Uncertainty 2]] — expected value and spread, the under-risk half of this lesson.
- [[engineering-economics/index|Engineering economics map]]
- [[operations-research/index|Operations Research]]: decision analysis in more depth.

## About this lesson
<!-- bite: 67206bbf-4634-4b1a-89ff-bc7d6234b798 -->

**Level:** Beginner to intermediate. **Covers:** payoff tables, decisions under risk, the Laplace, Wald, maximax, Savage and Hurwicz rules, and the four ways to manage risk, in five formula-first worked examples (expected values under known probabilities, Laplace with its tie broken by spread, Wald/maximax extremes charted worst-to-best, Savage regret, and Hurwicz at $\alpha = 0.6$), each pictured, with three handout corrections preserved, pitfalls and limits bites, and a worked-problems quiz.

**Where it sits:** lesson 24 of 38, part 3 of 3 on risk and uncertainty.

**Source:** the author's own GEG 501 note, section 9 (textbook unit 5). The Hurwicz formula is general knowledge. The Laplace standard deviations are 10.80 and 14.72, slightly different from the note's 10.79 and 14.71, which were rounding slips; they are checked by `scripts/diagrams/engineering_economics.py`.
