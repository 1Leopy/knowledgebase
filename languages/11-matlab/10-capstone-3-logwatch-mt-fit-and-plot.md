---
id: df1244b5-d7dd-4423-b577-9f1addd92ea1
---

# Capstone 3: Logwatch-MT — Fit, Plot and Finish

**Logwatch-MT closes with a fitted line: exact fractions, balanced residuals, and a labelled modelled plot.**

## Before you start
<!-- bite: 6ff2c8ae-0f1c-49a3-976b-e334544a3e4a -->

You should have [[languages/11-matlab/09-capstone-2-logwatch-mt-report-and-interchange|09 — Capstone 2: Logwatch-MT]] complete: the ranked table written out as five text lines and read back exact, with shares and losses accounted in fractions. You also need the symbolic moves from [[languages/11-matlab/07-symbolic-maths|07 — Symbolic Maths]] — expand, differentiate, integrate and solve a small polynomial with the letter kept alive — and the computed-curve discipline from [[languages/11-matlab/04-visualisation|04 — Visualisation]]: data computed first, drawn second, lengths matching.

After this lesson you will be able to:

1. State the fit contract: four modelled points, one line $y = ax + b$, solved by its normal equations.
2. Build the five sums $n$, $\sum x$, $\sum y$, $\sum x^2$ and $\sum xy$ one addition at a time.
3. Solve for $a = \frac{19}{10}$ and $b = \frac{29}{10}$ in exact fractions, and verify both normal equations.
4. Read residuals off the fit, predict at $x = 4$, and plot points against fitted line honestly.

Nothing here was run on the authoring machine: there is no MATLAB, no Octave, no numpy and no sympy there, so every `syms`, `solve` and `plot` spelling is a labelled fragment, and every number below was computed by a pure-Python model in `scripts/diagrams/matlab_course.py`, asserted there with exact `Fraction` arithmetic and labelled modelled-not-MATLAB. The filling-in — the symbolic solve call on your own machine — is left to you by contract; the arithmetic it must reproduce is given in full.

## What the fit stage is
<!-- bite: 78977ba5-eaca-403a-a8df-15a016a8d90a -->

The report repeated the aggregate faithfully. But what does a programme do next with numbers it trusts? **It summarises them further — here, by a line.** Four modelled points, $(0, 3)$, $(1, 5)$, $(2, 6)$ and $(3, 9)$, are supplied by the capstone spec as fit exercise data — stated openly: they are spec-supplied points for this stage, not a recount of the seven log lines. A straight line $y = ax + b$ is fitted to them by the least-squares rule: choose the slope $a$ and intercept $b$ so the residuals between points and line balance. The solving is symbolic work in the lesson-07 shape, done with the letter kept and fractions exact, and the plotting is the lesson-04 shape: computed pairs first, picture second.

## Think of it like this
<!-- bite: 78152ea5-ec8a-43ad-9e8c-0a323c60d612 -->

Think of laying a ruler across four nails hammered into a board. The ruler cannot touch every nail — the nails are not in a straight row — so you turn it until the nails it misses sit as evenly above and below as they can: nudging the ruler one way helps the nails on one side and hurts the others, and the settled position is where the misses balance. That balancing is the whole fit.

**Where the analogy stops working.** A hand-turned ruler settles by eye. The least-squares ruler settles by rule: two equations in the two unknowns $a$ and $b$, built from five sums, solvable exactly. Eye and rule can disagree, and the rule is the one you can check line by line — which is why this lesson solves it in fractions instead of nudging anything.

## Where we stopped
<!-- bite: a94ffa55-902a-4b33-988f-5ff9981bd47c -->

The logwatch-mt programme stands at the end of Capstone 2: parse, aggregate and report fragments composed, the ranked table modelled out as text and back, still nothing run. This lesson is its last stage, `fit_and_plot`, written-not-run: a symbolic fit over the four spec-supplied points and a computed plot of points against fitted line. With it the three capstone lessons gather the named-snippet thread — tour, `build_table` and `double_row` with `stats2`, `analyse_table`, `curve_data`, `toolbox_trace`, `share_table`, `symbolic_trace` — into one independent assembly, and the subject's beast phase closes.

## Terms used in this lesson
<!-- bite: fae85427-5da3-4508-bf57-56b66a9844c6 -->

1. **Fit point**: One $(x, y)$ pair the line is fitted to. The spec supplies four: $(0, 3)$, $(1, 5)$, $(2, 6)$, $(3, 9)$.
2. **Fitted line**: The line $y = ax + b$ the fit solves for, with slope $a$ and intercept $b$ as exact fractions $\frac{19}{10}$ and $\frac{29}{10}$.
3. **Prediction**: The fitted line's value at a chosen $x$: substituting into $y = ax + b$, numbers entering last as usual.
4. **Residual**: A point's $y$ minus its prediction. The four residuals here are $\frac{1}{10}$, $\frac{1}{5}$, $-\frac{7}{10}$ and $\frac{2}{5}$.

## Terms used in this lesson: the equations that settle the ruler
<!-- bite: a53d6d40-0197-4acc-b607-1ecf8af1a709 -->

5. **Normal equations**: The pair of equations the least-squares fit must satisfy, built from the sums $n$, $\sum x$, $\sum y$, $\sum x^2$ and $\sum xy$. Solving them gives $a$ and $b$.
6. **Sum of $x$ values**: $\sum x$, the $x$ column added up: here $0 + 1 + 2 + 3 = 6$. The other sums are built the same way, one addition at a time.
7. **Sum of cross products**: $\sum xy$, each $x$ multiplied by its paired $y$, then added: here $44$.
8. **Balance check**: The residuals of a least-squares fit sum to $0$ — the ruler settled where the misses cancel. Asserted exactly in the model, usable as a hand check.

## Step 1: the points, and the symbolic fragment
<!-- bite: b769fd0c-f9f7-446f-a9f9-c9da301c4c3f -->

The four spec-supplied points, as a table and as paired rows — the lesson-04 shape, compute first:

| $x$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|
| $y$ | $3$ | $5$ | $6$ | $9$ |

**Done when** the four points stand in a table and you can say why they are labelled spec-supplied rather than counted from the log.

## Step 1 continued: the symbolic fragment
<!-- bite: 4d11c2eb-4d3e-47f3-8445-0f9a10b264dc -->

As fragments for your machine, written-not-run, in the lesson-07 spelling shape:

```matlab
% fit_and_plot.m: points first, solve second, plot last (fragments)
% xs = [0 1 2 3];  ys = [3 5 6 9];   % fragment shape: spec-supplied points
% syms a b                           % fragment: slope and intercept as letters
% solve(...)                         % fragment: normal equations, Step 2 below
```

The letters $a$ and $b$ stay symbolic until the equations settle them, exactly as $x$ stayed a letter in the symbolic lesson. On your machine the solve spelling is yours to fill; the values it should return are $a = \frac{19}{10}$ and $b = \frac{29}{10}$, modelled in exact fractions below.

**Done when** each spelling is named as a fragment, and you can name the two letters the solve must return and the values it should return for them.

## Seeing the fit
<!-- bite: deadea4b-0963-43c8-b910-ed8364e89b40 -->

Points against fitted line, drawn from the model — a labelled-modelled plot computed in `matlab_course.py`, **not** a MATLAB figure and not a capture of any plot window:

![Labelled modelled symbolic fit plot computed in Python not a MATLAB figure: four modelled points at x 0 1 2 3 with y 3 5 6 9 in red, the least squares fit line y equals nineteen tenths x plus twenty nine tenths in blue passing through predicted values 2.9 and 4.8 and 6.7 and 8.6 near the points, extending to 10.5 at x equals 4 marked by a blue dot, residuals balancing above and below the line](images/mt-capstone-fit.svg)

Read the gaps, not just the line: the point at $x = 2$ sits furthest below its prediction, and the line rises past every point's neighbourhood without touching most of them — a fit, not a join-the-dots.

## Step 2: build the five sums
<!-- bite: 83432fb8-c5f2-4a31-988c-59f04a4e36bf -->

The normal equations need five sums. Each is built one addition at a time, over the table in Step 1:

- $n = 4$ — four points.
- $\sum x$: $0 + 1 = 1$; then $1 + 2 = 3$; then $3 + 3 = 6$.
- $\sum y$: $3 + 5 = 8$; then $8 + 6 = 14$; then $14 + 9 = 23$.
- $\sum x^2$: the squares are $0$, $1$, $4$, $9$ — then $0 + 1 = 1$; $1 + 4 = 5$; $5 + 9 = 14$.
- $\sum xy$: the cross products are $0 \times 3 = 0$, $1 \times 5 = 5$, $2 \times 6 = 12$, $3 \times 9 = 27$ — then $0 + 5 = 5$; $5 + 12 = 17$; $17 + 27 = 44$.

**Done when** all five sums stand written — $4$, $6$, $23$, $14$, $44$ — each built by additions you can point at, and you can say which sum pairs each $x$ with its own $y$.

## Step 2 continued: solve the normal equations
<!-- bite: cb002746-9207-41fa-ac04-fdd8bd26c90f -->

The two normal equations, with the sums substituted — the formula first, then the values, one operation per line:

- $a \cdot \sum x + b \cdot n = \sum y$ becomes $6a + 4b = 23$.
- $a \cdot \sum x^2 + b \cdot \sum x = \sum xy$ becomes $14a + 6b = 44$.

Solve by the determinant shape from the standard two-equation method. The determinant: $n \cdot \sum x^2 = 4 \times 14 = 56$; then $\sum x \cdot \sum x = 6 \times 6 = 36$; then $56 - 36 = 20$.

Slope: $n \cdot \sum xy = 4 \times 44 = 176$; then $\sum x \cdot \sum y = 6 \times 23 = 138$; then $176 - 138 = 38$; then $a = \frac{38}{20} = \frac{19}{10}$.

Intercept: $a \cdot \sum x = \frac{19}{10} \times 6 = \frac{114}{10} = \frac{57}{5}$; then $\sum y - a \sum x = 23 - \frac{57}{5} = \frac{115}{5} - \frac{57}{5} = \frac{58}{5}$; then $b = \frac{58}{5} \div 4 = \frac{29}{10}$.

**Done when** $a = \frac{19}{10}$ and $b = \frac{29}{10}$ stand derived, each line one operation, and you can say which two equations they came from.

## Step 3: predictions, residuals, and one step past the points
<!-- bite: 365789b3-b13f-4659-9611-39c70586bc4c -->

Predictions from $y = \frac{19}{10}x + \frac{29}{10}$, one substitution at a time: at $x = 0$, $\frac{29}{10}$; at $x = 1$, $\frac{19}{10} + \frac{29}{10} = \frac{48}{10} = \frac{24}{5}$; at $x = 2$, $\frac{38}{10} + \frac{29}{10} = \frac{67}{10}$; at $x = 3$, $\frac{57}{10} + \frac{29}{10} = \frac{86}{10} = \frac{43}{5}$.

Residuals, point minus prediction: $3 - \frac{29}{10} = \frac{1}{10}$; $5 - \frac{24}{5} = \frac{1}{5}$; $6 - \frac{67}{10} = -\frac{7}{10}$; $9 - \frac{43}{5} = \frac{2}{5}$. In tenths: $1 + 2 - 7 + 4 = 0$ — the balance check passes, the ruler settled.

One step past the points: at $x = 4$, $a \cdot 4 = \frac{76}{10}$, then $\frac{76}{10} + \frac{29}{10} = \frac{105}{10} = \frac{21}{2}$. The picture's blue dot past the last red point is this prediction — an extension of the line, labelled as such, not a fifth point.

**Done when** the four predictions and four residuals stand written, their tenths sum to $0$ under your hand, and the $x = 4$ prediction $\frac{21}{2}$ is named as a prediction, not a point.

## Worked example 1: the sums and the solve, end to end
<!-- bite: c7e8ffe1-3a6d-4d63-b4f9-9c0d1b44f929 -->

**What we know:** points $(0, 3)$, $(1, 5)$, $(2, 6)$, $(3, 9)$. **What we want:** $a$ and $b$ with $\sum x = ?$, $\sum y = ?$, $\sum x^2 = ?$, $\sum xy = ?$ answered first.

Sums, built in Step 2: $n = 4$, $\sum x = 6$, $\sum y = 23$, $\sum x^2 = 14$, $\sum xy = 44$.

Equations: $6a + 4b = 23$ and $14a + 6b = 44$. Determinant $20$, as traced: $4 \times 14 = 56$, $56 - 36 = 20$.

Slope numerator: $4 \times 44 = 176$, $6 \times 23 = 138$, $176 - 138 = 38$, so $a = \frac{38}{20} = \frac{19}{10}$. Intercept: $\frac{19}{10} \times 6 = \frac{57}{5}$; $23 - \frac{57}{5} = \frac{58}{5}$; $\frac{58}{5} \div 4 = \frac{29}{10}$.

**Answer:** $a = \frac{19}{10}$, $b = \frac{29}{10}$ — computed in Python with exact fractions, the `solve` spelling a fragment, not MATLAB output.

## Worked example 1 continued: verify by substitution
<!-- bite: 1f2366c4-f32b-45c2-92b8-c8e330320316 -->

A solved pair is worth nothing until it satisfies the equations it came from. Substitute back, one multiplication per line:

- First equation: $a \cdot \sum x = \frac{19}{10} \times 6 = \frac{57}{5}$; then $b \cdot n = \frac{29}{10} \times 4 = \frac{58}{5}$; then $\frac{57}{5} + \frac{58}{5} = \frac{115}{5} = 23$ — which is $\sum y$. Agrees.
- Second equation: $a \cdot \sum x^2 = \frac{19}{10} \times 14 = \frac{133}{5}$; then $b \cdot \sum x = \frac{29}{10} \times 6 = \frac{87}{5}$; then $\frac{133}{5} + \frac{87}{5} = \frac{220}{5} = 44$ — which is $\sum xy$. Agrees.

**Answer:** both normal equations hold exactly with $a = \frac{19}{10}$, $b = \frac{29}{10}$ — the modelled solve verified, no toolbox consulted.

## Worked example 2: predictions, residuals and the balance
<!-- bite: c5800daf-713c-4b25-86a1-e6ae621b3e51 -->

| $x$ | $y$ | Prediction | Residual |
|---|---|---|---|
| $0$ | $3$ | $\frac{29}{10}$ | $\frac{1}{10}$ |
| $1$ | $5$ | $\frac{24}{5}$ | $\frac{1}{5}$ |
| $2$ | $6$ | $\frac{67}{10}$ | $-\frac{7}{10}$ |
| $3$ | $9$ | $\frac{43}{5}$ | $\frac{2}{5}$ |

Balance, one addition at a time in tenths: $\frac{1}{10} + \frac{2}{10} = \frac{3}{10}$; then $\frac{3}{10} - \frac{7}{10} = -\frac{4}{10}$; then $-\frac{4}{10} + \frac{4}{10} = 0$.

And the extension: prediction at $x = 4$ is $\frac{21}{2}$, the blue dot past the points in the picture — while the fitted line evaluated as a polynomial $[b\ a]$ at $x = 2$ returns $\frac{67}{10}$, agreeing with the table row.

**Answer:** residuals balance to $0$, predictions match the picture, and $\frac{21}{2}$ waits at $x = 4$ as a prediction — all computed in Python, labelled modelled.

## Worked example 3: the symbolic check polynomial
<!-- bite: a94b466a-ad4d-4ece-92b0-7a550b0d858d -->

The fit used the symbolic lesson's discipline on a line. One fresh polynomial checks the same discipline whole: expand $(x+2)(x+4)$.

Four products: $x \times x = x^2$; then $x \times 4 = 4x$; then $2 \times x = 2x$; then $2 \times 4 = 8$. Together: $x^2 + 4x + 2x + 8$. Collected: $x^2 + 6x + 8$, coefficients $[8\ 6\ 1]$.

Differentiate term by term: $x^2$ gives $2x$; $6x$ gives $6$; $8$ drops — result $2x + 6$. Integrate back with the constant set to $0$: $\frac{1}{3}x^3 + 3x^2 + 8x$, and differentiating that returns $x^2 + 6x + 8$ exactly.

Solve by the factors: $x + 2 = 0$ gives $x = -2$; $x + 4 = 0$ gives $x = -4$. Verify $x = 3$ by substitution instead: $9 + 18 + 8 = 35$ — the value, not a root, one numeric answer from the symbolic recipe.

**Answer:** expand, differentiate, integrate back, solve — the lesson-07 moves, exact in fractions, computed in Python and labelled as such, never dressed as toolbox output.

## The MATLAB in this lesson
<!-- bite: dac4925f-d2c8-4fd1-9a1c-5b3b51fd04fe -->

1. **Paired rows first** (fragment shape): `xs` and `ys` of matching length $4$ — the plot lesson's same-length rule, applied before any drawing.
2. **Symbolic letters** (fragment spellings `syms`, `solve`): $a$ and $b$ kept symbolic until the normal equations settle them — modelled coefficients $\frac{19}{10}$ and $\frac{29}{10}$, exact in Python.
3. **The five sums**: $n = 4$, $\sum x = 6$, $\sum y = 23$, $\sum x^2 = 14$, $\sum xy = 44$ — each built one addition at a time, asserted in the model.
4. **Computed plot** (fragment spellings `figure`, `plot`, `hold`): points $[3\ 5\ 6\ 9]$ against predictions $\frac{29}{10}, \frac{24}{5}, \frac{67}{10}, \frac{43}{5}$, extended to $\frac{21}{2}$ at $x = 4$ — drawn here as a labelled modelled picture, not a MATLAB figure.

## Common pitfalls and traps
<!-- bite: 6c6f8376-b5bc-45b3-8167-609abd954ff9 -->

1. **Joining the points and calling it a fit.** A line through $(0, 3)$ and $(3, 9)$ is not the least-squares line; the fit balances residuals, it does not visit points. The picture shows the gaps on purpose.
2. **Quoting decimals where fractions were exact.** $\frac{19}{10}$ and $\frac{29}{10}$ terminate, so decimals tempt — but the verification in Worked example 1 is exact in fifths. Decimal answers that merely look right cannot be substituted back cleanly.
3. **Treating the $x = 4$ prediction as a fifth point.** $\frac{21}{2}$ is the line extended, blue in the picture, not a nail in the board. Predictions past the points carry no residual and no balance.

## Common pitfalls and traps: sums, balance and provenance
<!-- bite: 34b9d661-22fd-4ef1-9576-326e84a61c7c -->

4. **Skipping a sum's intermediate additions.** $\sum xy = 44$ is $0$, $5$, $12$, $27$ accumulated one at a time. A single jump from table to $44$ hides the slip that the balance check later has to find.
5. **Ignoring a non-zero residual sum.** Residuals here sum to $0$ in tenths: $1 + 2 - 7 + 4$. A fit whose residuals do not balance has not solved the normal equations, whatever the plot looks like.
6. **Presenting the Python solve as toolbox output.** Every value here is a modelled trace in exact fractions on a machine with no MATLAB, no Octave and no sympy. The honesty line of the symbolic lesson applies to the capstone's close exactly as it applied at its opening.

## Check your understanding
<!-- bite: b6509b6f-c602-4531-9f62-af06d1ef9abf -->

Try each one before you open the answer.

1. <!-- q: mcq id="20b72120" -->
   The fit points are described as spec-supplied. What does that honestly mean?

   - [ ] They were counted from the seven log lines
   - [x] The capstone spec supplies them as exercise data for the fit stage, not as a recount of the fixture
   - [ ] They were measured by a MATLAB run

   <details><summary>Answer</summary>

   The second. $(0, 3)$, $(1, 5)$, $(2, 6)$, $(3, 9)$ are given by the contract for this stage; the log's totals ($7$ entries, $400$ bytes) are a separate, earlier claim.

   </details>

2. <!-- q: exact id="3cfe5ae0" answer="44" -->
   Cross products for the four points are $0$, $5$, $12$ and $27$. What is $\sum xy$?

   <details><summary>Answer</summary>

   $44$ — $0 + 5 = 5$; $5 + 12 = 17$; $17 + 27 = 44$, built one addition at a time.

   </details>

3. <!-- q: gap id="aee32026" answers="residual" -->
   A point's $y$ minus the fitted line's prediction at its $x$ is its ___.

   <details><summary>Answer</summary>

   Its residual. The four here are $\frac{1}{10}$, $\frac{1}{5}$, $-\frac{7}{10}$ and $\frac{2}{5}$ — and they sum to $0$.

   </details>

4. <!-- q: mcq id="a4cd78db" -->
   What are the fitted slope and intercept, exactly?

   - [ ] Slope $2$, intercept $3$ — the line through the first and last points
   - [x] Slope $\frac{19}{10}$, intercept $\frac{29}{10}$ — both normal equations verified
   - [ ] Slope $\frac{29}{10}$, intercept $\frac{19}{10}$ — the coefficients swapped

   <details><summary>Answer</summary>

   Slope $a = \frac{19}{10}$, intercept $b = \frac{29}{10}$. Determinant $20$; numerator $38$ over $20$ for the slope — neither the join-the-dots line nor the swapped pair.

   </details>

5. <!-- q: open id="7384462c" -->
   Why does the residuals summing to $0$ count as a check on the solve, rather than a coincidence?

   <details><summary>Answer</summary>

   Model answer: a least-squares fit settles where the misses balance — points above the line cancel points below it. Here the tenths $1 + 2 - 7 + 4$ cancel exactly, which the substituted-back normal equations in Worked example 1 confirm independently. A non-zero sum would mean the equations were not solved.

   </details>

6. <!-- q: exact id="dc01d512" answer="21/2" accept="10.5" -->
   What prediction should the fitted line give at $x = 4$, one step past the points?

   <details><summary>Answer</summary>

   $\frac{21}{2}$ — $a \times 4 = \frac{76}{10}$, then $\frac{76}{10} + \frac{29}{10} = \frac{105}{10} = \frac{21}{2}$. A prediction, not a fifth point.

   </details>

## Check your understanding: worked problems
<!-- bite: 4282b043-c76a-4214-9d10-56f18c2fd199 -->

1. <!-- q: exact id="aa29df71" answer="23" -->
   The $y$ values are $3$, $5$, $6$, $9$. Building one addition at a time, what is $\sum y$?

   <details><summary>Answer</summary>

   $23$ — $3 + 5 = 8$; $8 + 6 = 14$; $14 + 9 = 23$.

   </details>

2. <!-- q: exact id="2c849aec" answer="14" -->
   The $x$ values are $0$, $1$, $2$, $3$ with squares $0$, $1$, $4$, $9$. What is $\sum x^2$?

   <details><summary>Answer</summary>

   $14$ — $0 + 1 = 1$; $1 + 4 = 5$; $5 + 9 = 14$.

   </details>

3. <!-- q: mcq id="f2b806b8" -->
   Predictions at $x = 0, 1, 2, 3$ are $\frac{29}{10}$, $\frac{24}{5}$, $\frac{67}{10}$, $\frac{43}{5}$. Which residual is the largest in magnitude, and what is it?

   - [ ] $\frac{1}{10}$ at $x = 0$
   - [x] $-\frac{7}{10}$ at $x = 2$ — the point $6$ sits furthest below its prediction $\frac{67}{10}$
   - [ ] $\frac{2}{5}$ at $x = 3$

   <details><summary>Answer</summary>

   $-\frac{7}{10}$ at $x = 2$: $6 - \frac{67}{10} = -\frac{7}{10}$, seven tenths against the others' one, two and four tenths.

   </details>

4. <!-- q: open id="1ed9d96c" -->
   Verify the second normal equation by substitution: with $a = \frac{19}{10}$, $b = \frac{29}{10}$, $\sum x^2 = 14$ and $\sum x = 6$, show the left side reaches $\sum xy = 44$, one operation per line.

   <details><summary>Answer</summary>

   Model answer: $a \cdot \sum x^2 = \frac{19}{10} \times 14 = \frac{133}{5}$; then $b \cdot \sum x = \frac{29}{10} \times 6 = \frac{87}{5}$; then $\frac{133}{5} + \frac{87}{5} = \frac{220}{5} = 44$, which is $\sum xy$. Exact fractions, computed in Python — the modelled verification, not a toolbox claim.

   </details>

## Practice — independent task
<!-- bite: cc6723de-f6e2-40b4-9081-34c805544a48 -->

1. Write `fit_and_plot.m` as named fragments in your folder: paired rows first, symbolic letters second, solve third, plot last — with the four points and the five sums written as comments above the solve line.
2. Then work the sums and the solve on paper before running anywhere, predict the four predictions, the four residuals and the $x = 4$ prediction, and only then run the fragments where a Symbolic Math toolbox and a figure window exist. Where no machine is available, keep the hand traces as the record.

**Done when** the five sums $4, 6, 23, 14, 44$ stand built addition by addition, $a = \frac{19}{10}$ and $b = \frac{29}{10}$ satisfy both normal equations by substitution, the residuals balance to $0$ in tenths, the prediction at $x = 4$ reads $\frac{21}{2}$ labelled a prediction — and every symbolic and plot spelling in your file stays marked fragment until your own run upgrades it.

## Tradeoffs, limits and extensions
<!-- bite: 97aa4f71-0693-42df-8008-df32bc776cef -->

The exact-fraction solve trades brevity for checkability: every coefficient can be substituted back and every residual accounted for, at the price of fractions where a decimal tool would print digits and move on. A line is also a deliberately modest summary — it balances the four points without visiting most of them, and the $x = 4$ prediction extends that modesty past the data, where no residual can discipline it. Extensions for a machine carrying the toolbox — fitting the ranked bytes themselves, drawing the run's own figure — reuse the same sums-first, solve-second, plot-last order; what does not change is the provenance rule: modelled until run, run only where a versioned machine actually runs it.

## Before moving on
<!-- bite: 86132e6b-b4fe-4dc8-a23c-9e57a71344b2 -->

The capstone closes assembled: parsed and aggregated to $400$ bytes, reported out as exact text, fitted by a line solved in exact fractions, and plotted against its points as a labelled modelled picture — every stage a fragment over an asserted Python model, no run claimed anywhere.

**Next:** [[languages/11-matlab/interview/index|MATLAB interview prep]] — the spoken form of this whole subject, environment through capstone, rehearsed question by question. Beyond it, [[languages/projects|Languages — Projects]] gathers the language builds for the next step, and the first real MATLAB or Octave run of these fragments — queued in About below — remains the honest upgrade still owed.

## Related
<!-- bite: b7d88669-dc4c-4248-bcd4-0cc60459bd82 -->

- [[languages/11-matlab/09-capstone-2-logwatch-mt-report-and-interchange|09 — Capstone 2: Logwatch-MT]] — the report stage this fit follows
- [[languages/11-matlab/07-symbolic-maths|07 — Symbolic Maths]] — expand, differentiate, integrate and solve, the moves reused here
- [[languages/11-matlab/04-visualisation|04 — Visualisation]] — computed data before drawing, the plot discipline used here
- [[languages/11-matlab/interview/index|MATLAB interview prep]] — this subject spoken aloud, capstone included
- [[languages/11-matlab/index|MATLAB]] — the subject page, with the route through all ten lessons

## About this lesson
<!-- bite: 630e447e-6811-4f97-8f11-d7c24cf3ad8f -->

- **Not run yet:** no MATLAB, no Octave, no numpy and no sympy exist on the authoring machine (one bounded recheck: `which matlab octave` found nothing; `python3 -c "import numpy"` and `python3 -c "import sympy"` both fail; nothing was installed or downloaded), so every programme above is written-not-run ("should display/return" in spirit, labelled fragments in form) and every fit number was computed by a pure-Python model with exact `Fraction` arithmetic asserted in `scripts/diagrams/matlab_course.py` — spec points $(0, 3)$, $(1, 5)$, $(2, 6)$, $(3, 9)$ with sums $n = 4$, $\sum x = 6$, $\sum y = 23$, $\sum x^2 = 14$, $\sum xy = 44$, determinant $20$, slope $\frac{19}{10}$, intercept $\frac{29}{10}$, predictions $\frac{29}{10}, \frac{24}{5}, \frac{67}{10}, \frac{43}{5}$, residuals $\frac{1}{10}, \frac{1}{5}, -\frac{7}{10}, \frac{2}{5}$ summing to $0$, prediction $\frac{21}{2}$ at $x = 4$, and check polynomial $(x+2)(x+4)$ expanding to $[8\ 6\ 1]$ with derivative $[6\ 2]$, integral $[0\ 8\ 3\ \frac{1}{3}]$ (constant $0$) differentiating back exactly, roots $-2$ and $-4$, value $35$ at $x = 3$ — asserted there before drawing, computed in Python, not MATLAB output. The fit picture was drawn with the script's `Svg` primitives from those modelled points and predictions, labelled modelled-not-MATLAB in text, alt text and script; `syms`, `solve`, `figure`, `plot` and `hold` spellings are fragments. **Extraction:** no MATLAB extraction run is claimed — there is no interpreter to extract with. What was extracted and re-verified is the modelled trace: the numbers in the fences of Capstone lessons 08–10 were re-checked by re-running the pure-Python models in `scripts/diagrams/matlab_course.py`, whose asserts pass on the current text — that, and only that, is the extraction verdict available without an interpreter. A LIVE-style queue entry for this subject puts the first real MATLAB or Octave run of these fragments first among the risks, ahead of any Symbolic Math toolbox check.
- **Level:** Advanced. Capstone 3 of 3 in [[languages/11-matlab/index|MATLAB]]: the independent assembly closes — fit, plot and finish gathered from the named-snippet thread, under the subject's `[reference]` modelling honesty.
- **Sources:** planned from the SSG 340 (Technical Computing Laboratory) outline in the [[old-unilag-systems-engineering/index|Old UNILAG Systems Engineering]] course guide.
