---
id: f0d3de4f-78a0-46c3-8dfc-e1271500ef5f
---

# Inflation 1: Inflation, Real Values and the Fisher Equation

Your salary rose by ₦10,000 this year — so are you better off? Inflation is a sustained increase in the general price level of goods and services over time, which reduces the purchasing power of money, and this lesson separates the bigger number from the genuinely better-off.

## Before you start
<!-- bite: 2bf67398-2db0-4050-892f-52a63551ca94 -->

You should know nominal and effective interest from [[engineering-economics/08-nominal-and-effective-interest|Nominal and Effective Interest]].

After this lesson you will be able to:

1. define inflation, work out an inflation rate, and name the three price indices and the types of inflation;
2. tell nominal values from real values, and convert one to the other;
3. use the Fisher equation to find a real interest rate, and know when the quick approximation is good enough.

## What inflation is
<!-- bite: 47f3b7d9-9742-4e5c-9270-72ffd7f7f452 -->

The factors so far assume prices stay steady. They don't. Remember that inflation is one of the four reasons money loses value over time (lesson 04)? This lesson gives it numbers.

**Inflation** is a **sustained increase** in the general price level of goods and services **over time**, which reduces the purchasing power of money. Both words matter: a one-off jump in one price is not inflation.

If the price of tomatoes doubles after a bad harvest, that's not inflation. If the price of almost everything rises month after month, that is.

## Think of it like this
<!-- bite: 0fcb0c9e-b0ae-47a8-9f94-5c1aab408161 -->

Imagine the naira is a ruler, and prices are lengths measured with it. Inflation does not make the table longer — it quietly shrinks the ruler. A salary of ₦60,000 sounds longer than ₦50,000, but if the ruler shrank by a fifth in between, the same table-top of goods is all you can still measure out. Real values are measurements taken with a ruler that has been corrected back to its original markings.

**Where the analogy stops working.** A shrunken ruler has one true length, but a price index is an average over millions of goods, weighted by a chosen basket. Change the basket and the "shrinkage" changes a little — which is why measuring inflation, next, needs an index and not just eyeballing the market.

## Terms used in inflation
<!-- bite: 4c0dda97-094b-49a1-8394-636ff22ad79d -->

1. **Inflation**: This is a sustained increase in the general price level of goods and services over time, which reduces the purchasing power of money. Both "sustained" and "general" matter.
2. **Price level ($P$)**: This is the absolute level of prices in an economy at a point in time.
3. **Consumer price index (CPI)**: This is the index of prices for a basket of consumer goods, used to measure inflation. The GDP deflator and the producer price index (PPI) are the other two common indices.
4. **Nominal value**: This is a value measured in current prices, ignoring inflation — a nominal wage or a nominal interest rate.
5. **Real value**: This is a value measured in constant prices, with inflation taken out: $\text{Real value} = \frac{\text{Nominal value}}{\text{Price index}}$.
6. **Fisher equation**: This is the link between nominal rate, real rate and inflation: $1 + i_{\text{nominal}} = (1 + i_{\text{real}})(1 + f)$.

## Measuring inflation
<!-- bite: 5de034fb-9aa1-441f-9e6f-72cc314b0ca4 -->

- **Price level (P)** is the absolute level of prices in an economy.
- **Inflation rate** is the percentage change in the price level from one period to the next:

$$\pi_t = \frac{P_t - P_{t-1}}{P_{t-1}} \times 100$$

- It is measured with three indices: the **consumer price index (CPI)**, the **GDP deflator** and the **producer price index (PPI)**.

**Example:** the CPI was 120 last year and is 132 this year. Inflation = (132 − 120)/120 × 100 = 10%.

## Seeing measuring inflation
<!-- bite: 53921e0e-c37e-48f9-9a2c-dc18fc865f83 -->

![Measuring inflation from the consumer price index: the index rises from 180 to 207, an increase of 27 on a base of 180, an inflation rate of 15 percent](images/ee-lonely09-pi.svg)

The measuring formula above, on fresh index values: $(207-180)/180 = 15\%$ — the change always divides by where the index started.

## Worked example 1: the inflation rate from an index — and falling prices
<!-- bite: 48474c91-67e1-4156-92ba-1194bed80218 -->

**Formula.** $\pi_t = \frac{P_t - P_{t-1}}{P_{t-1}} \times 100$: the change in the index, divided by where it started.

**Knowns:** CPI $P_{t-1} = 120$ last year, $P_t = 132$ this year. **Want:** $\pi_t = ?$

## Worked example 1 continued: rising and falling
<!-- bite: e9f93371-2531-491b-9045-c31ea265e630 -->

**Put in the values:** $\pi_t = \frac{132 - 120}{120} \times 100 = \frac{12}{120} \times 100 = \mathbf{10\%}$.

![Consumer price index rising from 120 last year to 132 this year: the increase of 12 on a base of 120 is an inflation rate of 10 percent](images/ee-09-price-index.svg)

The slip case runs the same formula downhill: if the index fell from $210$ to $199.5$, then $\pi_t = \frac{199.5 - 210}{210} \times 100 = \mathbf{-5\%}$ — deflation of $5\%$, a negative answer that is correct, not a mistake. Note the 12 in the first case is index *points*; the rate is $12$ **out of** $120$, which is why it is $10\%$ and not $12\%$.

## Types of inflation
<!-- bite: 595c095f-b362-43cd-b544-a6f1f278093b -->

1. **Demand-pull:** demand is greater than supply.
2. **Cost-push:** rising production costs push prices up.
3. **Built-in:** a wage-price spiral, where higher wages raise prices and higher prices raise wages.
4. **By speed** (slowest to fastest): creeping, walking, galloping, hyperinflation.

You'll see demand-pull again in lesson 33: when demand grows faster than supply, the equilibrium price rises.

## Nominal and real values
<!-- bite: 4692000b-7147-45f0-a156-b2f9a48277b2 -->

Once prices are rising, a bigger number isn't always more. So we need two kinds of value.

- **Nominal value** is measured in current prices and ignores inflation (nominal wage, nominal interest rate).
- **Real value** is measured in constant prices and accounts for inflation.

To get a real value, divide the nominal value by the price index (written as a ratio to the base year, so 1.2 means prices are 20% higher):

$$\text{Real value} = \frac{\text{Nominal value}}{\text{Price index}}$$

**Example:** your salary rose from ₦50,000 to ₦60,000, but prices rose 20% (index 1.2). Your real salary is 60,000 ÷ 1.2 = ₦50,000. You earn more naira but can buy exactly the same things.

## Worked example 2: stripping inflation out of a wage
<!-- bite: 8941a380-4e05-4786-b62f-47f6145a2113 -->

**Formula.** $\text{Real value} = \frac{\text{Nominal value}}{\text{Price index}}$, with the index written as a ratio to the base year.

**Knowns:** nominal wage ₦75,000 a month; price index $1.25$ (prices $25\%$ above the base year). **Want:** the real wage in base-year naira $=?$

**Put in the values:** $\text{Real wage} = \frac{75{,}000}{1.25} = \mathbf{₦60{,}000}$. Meaning: in what the money buys, the ₦75,000 today is a ₦60,000 wage — the other ₦15,000 of the number is inflation wearing a wage costume. The textbook example above ($60{,}000 \div 1.2 = ₦50{,}000$) is the identical division.

![Nominal wage of 75,000 naira against its real wage of 60,000 naira in base-year prices: dividing by the price index 1.25, prices 25 percent above the base year, removes the inflation part of the rise](images/ee-09-real-salary.svg)

## The real interest rate (Fisher equation)
<!-- bite: 4b732b34-5b37-425d-bee7-360baf912dca -->

The same idea applies to interest. The nominal rate has two parts: the real return and compensation for inflation. Growing by the nominal rate is the same as growing by the real rate and then by inflation:

$$1 + i_{nominal} = (1 + i_{real})(1 + f)$$

f is the inflation rate.

**Example (lecture 3):** nominal 12%, inflation 4%. $1.12 = (1 + i_{\text{real}})(1.04)$, so $i_{\text{real}} = 1.12/1.04 - 1 = 0.0769$, which is **7.69%**.

## Worked example 3: Fisher rearranged for the real rate
<!-- bite: da786c67-9242-43c4-859c-d801353c6ed3 -->

**Formula.** Start from $1 + i_{\text{nominal}} = (1 + i_{\text{real}})(1 + f)$ and rearrange for $i_{\text{real}}$: divide both sides by $(1+f)$, then subtract $1$: $i_{\text{real}} = \frac{1 + i_{\text{nominal}}}{1 + f} - 1$.

**Knowns:** $i_{\text{nominal}} = 12\%$, $f = 4\%$ (lecture 3). **Want:** $i_{\text{real}} = ?$

**Put in the values:** $i_{\text{real}} = \frac{1.12}{1.04} - 1 = 1.07692308 - 1 = \mathbf{0.0769}$, about $7.69\%$.

## Seeing worked example 3
<!-- bite: 608dc393-0ef5-4f55-a38e-e563348fc782 -->

![The Fisher equation as two steps of growth over one year: 1.00 naira grows by the real rate of 7.69 percent to 1.0769 naira, then by inflation of 4 percent to 1.12 naira, which is the nominal growth of 12 percent; nominal growth is real growth and inflation compounded together](images/ee-09-fisher-growth.svg)

Read the boxes left to right: ₦1.00 first grows for real, ₦1.00 → ₦1.0769, and only then does inflation stretch the ruler, ₦1.0769 → ₦1.12. The nominal $12\%$ is the two steps multiplied, not added — which is the whole point of the next example.

## The quick approximation
<!-- bite: b97d03d2-1ae4-4bc9-9493-48ae2fad8df5 -->

**Quick approximation:** $i_{\text{real}} \approx i_{\text{nominal}} - f$, and $i_{\text{nominal}} \approx i_{\text{real}} + f$.

With 15% nominal and 10% inflation, $i_{\text{real}}$ ≈ 5% (the exact answer is 4.55%). The approximation is fine when rates are small. With Nigerian inflation rates it can be well off, so in an exam use the exact form unless told otherwise.

## Worked example 4: building the nominal rate from real plus inflation
<!-- bite: ba81b055-dd94-4824-b9e7-2a380bdd2437 -->

**Formula.** Rearrange Fisher the other way: $1 + i_{\text{nominal}} = (1 + i_{\text{real}})(1 + f)$, then subtract $1$.

**Knowns:** wanted real return $i_{\text{real}} = 6\%$, expected inflation $f = 9\%$. **Want:** $i_{\text{nominal}} = ?$

**Put in the values:** $1 + i_{\text{nominal}} = 1.06 \times 1.09 = 1.1554$, so $i_{\text{nominal}} = 1.1554 - 1 = \mathbf{0.1554}$, or $15.54\%$.

The quick approximation would add them — $6\% + 9\% = 15\%$ — and miss by $0.54$ of a percentage point, which is the cross term $0.06 \times 0.09 = 0.0054$ that the next section names. At small rates the miss is trivia; at Nigerian rates it is money.

## Going the other way: the combined rate
<!-- bite: 8ccd71a2-fcc5-4622-a068-9bb57c24a628 -->

If a question asks for the combined rate going the other way (real plus inflation), multiply out the Fisher equation. The combined rate d is:

$$d = i + f + if$$

**Example (FE review):** the uninflated present worth of $2,000 in 2 years at i = 10% and f = 6% uses d = 0.10 + 0.06 + 0.006 = 0.166, so P = 2,000 × (1.166)^−2 = $1,471.

This matters because it lets you compare equipment cost across years, judge salaries, project fuel cost, and assess how maintenance cost grows.

Inflation doesn't only change what money buys. It also changes how much tax you pay, even when you're no richer. That's the next lesson.

## Seeing the combined rate
<!-- bite: cfb01e59-b57d-40a1-a6b5-cc23bfbeb01b -->

![Discounting with the combined rate on fresh figures: 800,000 naira in 2 years at a real rate of 10 percent and inflation of 8 percent uses the combined rate of 18.8 percent, giving a present worth of 566,836 naira today](images/ee-lonely09-combined.svg)

The combined rate $d = i + f + if$ at work: real 10% with inflation 8% compounds to 18.8%, and ₦800,000 in two years discounts back to ₦566,836 at it.

## Worked example 5: discounting with the combined rate
<!-- bite: 35d1cb34-85c5-4841-849f-4da9e96f64be -->

**Formula.** $d = i + f + if$, then discount as usual: $P = \frac{F}{(1+d)^n}$.

**Knowns:** $F = ₦500{,}000$ in $n = 3$ years, in today's prices; real rate $i = 10\%$, inflation $f = 6\%$. **Want:** $P = ?$

## Worked example 5 continued: discounting at the combined rate
<!-- bite: 1ce03424-728f-433b-9a42-a14bc3c1c369 -->

**Put in the values:** $d = 0.10 + 0.06 + 0.10 \times 0.06 = 0.166$, so $P = \frac{500{,}000}{1.166^3} = \frac{500{,}000}{1.58524230} = \mathbf{₦315{,}409.20}$.

![Discounting a real future amount with the combined rate: 500,000 naira in year 3 at a real rate of 10 percent and inflation of 6 percent uses the combined rate of 16.6 percent, giving a present worth of 315,409 naira today](images/ee-09-combined-discount.svg)

The FE-review example in the bite above ($2,000 at $i = 10\%$, $f = 6\%$, $n = 2$, $P = \$1{,}471$) is this identical calculation over two years instead of three. The rule that makes it valid: a real (constant-price) amount is discounted with the combined rate, which restores the inflation that constant prices took out — real flows with a real-only rate, or nominal flows with the combined rate, would each mismatch the pair.

## Common pitfalls
<!-- bite: 39aa56f4-cc5e-4f0c-b440-c61954cfbfc2 -->

1. **Subtracting when rates are large.** 25% nominal with 20% inflation is a real rate of 1.25/1.20 − 1 = 4.17%, not 5%.
2. **Calling a one-off price rise inflation.** Inflation is sustained and general.
3. **Mixing real and nominal.** Discount real cash flows with a real rate and nominal cash flows with a nominal rate, never one with the other.

## Common pitfalls continued
<!-- bite: 56e2c69c-f17e-4419-b6af-f335a8b9595a -->

4. **Reading index points as a percent.** A CPI move from $120$ to $132$ is $12$ points, but the inflation rate is $12 \div 120 = 10\%$ (worked example 1). The denominator is the starting index, always.
5. **Dividing by the index the wrong way round.** Real is nominal **divided by** the index ratio. Multiplying ₦75,000 by $1.25$ gives ₦93,750 — inflation added twice instead of removed once.
6. **Dropping the cross term $if$ in the combined rate.** $d = i + f + if$, not $i + f$. At $i = 25\%$ and $f = 20\%$ the cross term alone is $5$ percentage points — larger than many real returns.

## Limits: what an index cannot settle
<!-- bite: 29691045-62c5-4e65-b050-c138c2eabd53 -->

- **The basket is a choice, not a fact of nature.** CPI, the GDP deflator and PPI weight different goods, so they give different inflation rates for the same year. Named-rate questions in an exam will tell you which to use; real decisions should say which index they used.
- **Changing the base year changes the index level, not the rate.** Rebasing the CPI renumbers every value but leaves $\pi_t$ untouched — a $10\%$ inflation year stays $10\%$ whatever the base year is set to.
- **Fisher assumes one inflation rate for everything.** Your costs may inflate faster than the general basket (fuel, imported parts). The equation is exact for the $f$ you feed it; choosing that $f$ for a specific project is judgement, and lesson 10 shows inflation corrupting tax calculations even when everyone agrees on the rate.

## Check your understanding
<!-- bite: dd2aef45-8245-4091-ac38-abf356a0d3ad -->

Try each one before you open the answer.

1. <!-- q: exact id="ab5e584f" answer="10" accept="10%|0.1|0.10" -->
   A country's consumer price index was 250 last year and is 275 this year. What is the inflation rate, in percent?

   <details><summary>Answer</summary>

   (275 − 250)/250 × 100 = 25/250 × 100 = 10%.

   </details>

2. <!-- q: exact id="35ed42b8" answer="0.0550459" sigfigs="3" accept="5.50%|5.5%|5.50|5.5" -->
   A bank pays a nominal rate of 15% and inflation is 9%. Use the Fisher equation to find the real interest rate, as a decimal.

   <details><summary>Answer</summary>

   $1 + i_{\text{real}} = 1.15/1.09 = 1.0550$, so $i_{\text{real}} = 0.0550$, about 5.50%. (The quick approximation, 15% − 9% = 6%, is a little high.)

   </details>

3. <!-- q: exact id="0ea93ea3" answer="0.134" sigfigs="3" accept="13.4%|13.4" -->
   A firm wants a real return of 8%, and inflation is expected to be 5%. What nominal rate should it use, as a decimal?

   <details><summary>Answer</summary>

   1 + i_nominal = 1.08 × 1.05 = 1.134, so i_nominal = 0.134, which is 13.4%. (Or d = 0.08 + 0.05 + 0.08 × 0.05 = 0.134.)

   </details>

4. <!-- q: exact id="ee1fb51e" answer="80000" accept="80,000|₦80,000" -->
   A worker's nominal wage is ₦100,000 a month. The price index is 1.25 (prices are 25% above the base year). What is the real wage, in base-year naira?

   <details><summary>Answer</summary>

   Real value = nominal ÷ price index = 100,000 ÷ 1.25 = ₦80,000.

   </details>

5. <!-- q: mcq id="d1031a03" -->
   Workers win a big pay rise, firms raise prices to cover it, and workers then demand another pay rise. What type of inflation is this?

   - [ ] Demand-pull
   - [ ] Cost-push
   - [x] Built-in (wage-price spiral)
   - [ ] Hyperinflation

   <details><summary>Answer</summary>

   Built-in inflation: higher wages raise prices and higher prices raise wages, in a spiral.

   </details>

6. <!-- q: open id="0864f291" -->
   Why are both the words "sustained" and "general" needed in the definition of inflation?

   <details><summary>Answer</summary>

   "Sustained" means the rise continues over time, so a one-off jump is not inflation. "General" means it covers the price level of goods and services as a whole, so a rise in one price (like tomatoes after a bad harvest) is not inflation either. Inflation reduces the purchasing power of money only when most prices keep rising.

   </details>

## Check your understanding: worked problems
<!-- bite: 518353a6-ac12-454c-beb5-47e82854b0b3 -->

Work each one out on paper first, then type your answer.

1. <!-- q: exact id="9e3b006b" answer="6" accept="6%|0.06" -->
   A country's consumer price index was 300 last year and is 318 this year. What is the inflation rate, in percent?

   <details><summary>Answer</summary>

   $\pi = \frac{318 - 300}{300} \times 100 = \frac{18}{300} \times 100 = \mathbf{6\%}$.

   </details>

2. <!-- q: exact id="604d3a5a" answer="75000" accept="75,000|₦75,000" -->
   A worker's nominal wage is ₦90,000 a month. The price index is 1.2 (prices are 20% above the base year). What is the real wage, in base-year naira?

   <details><summary>Answer</summary>

   $\text{Real wage} = \frac{90{,}000}{1.2} = \mathbf{₦75{,}000}$.

   </details>

3. <!-- q: exact id="6019989a" answer="0.04918033" sigfigs="3" accept="4.92%|4.92" -->
   A bank pays a nominal rate of 28% and inflation is 22%. Use the Fisher equation to find the real interest rate, as a decimal. (Do not just subtract.)

   <details><summary>Answer</summary>

   $i_{\text{real}} = \frac{1.28}{1.22} - 1 = 1.04918033 - 1 = \mathbf{0.0492}$, about $4.92\%$. Subtracting would give $6\%$ — nearly a fifth too high at these rates.

   </details>

4. <!-- q: exact id="8168db16" answer="0.1655" sigfigs="3" accept="16.55%|16.55" -->
   A firm wants a real return of 5%, and inflation is expected to be 11%. What nominal rate should it use, as a decimal?

   <details><summary>Answer</summary>

   $1 + i_{\text{nominal}} = 1.05 \times 1.11 = 1.1655$, so $i_{\text{nominal}} = \mathbf{0.1655}$, or $16.55\%$ — the $11 + 5$ plus the $0.55$ cross term.

   </details>

## Before moving on
<!-- bite: f0f96b5d-c8a2-41fc-803f-47e1704210a7 -->

You can measure inflation, convert between nominal and real values, and use the Fisher equation both ways. **Next:** [[engineering-economics/10-inflation-2|Inflation 2]]: how inflation raises tax for people and companies.

## Related
<!-- bite: 73bd5509-1231-4901-af17-04787236a147 -->

- Previous: [[engineering-economics/08-nominal-and-effective-interest|08 — Nominal and Effective Interest]] — stated versus effective rates, the nominal side of Fisher.
- [[engineering-economics/index|Engineering economics map]]

## About this lesson
<!-- bite: 844048a6-f638-4d8e-9435-0f2259dde900 -->

**Level:** Beginner. **Covers:** the definition and measurement of inflation, the three price indices, the types of inflation, nominal and real values, the Fisher equation, its approximation, and the combined rate, in five formula-first worked examples (an inflation rate including a deflation case, stripping inflation from a wage, Fisher rearranged for the real rate, building a nominal rate from real plus inflation, and discounting with the combined rate), each pictured, with pitfalls extended to six, a limits bite, and a worked-problems quiz.

**Where it sits:** lesson 09 of 38, part 1 of 2 on inflation.

**Source:** the author's own GEG 501 note, section 5 (lecture 3 and the FE review slides). The CPI and salary examples were added for this lesson.
