---
id: 61be6e8d-ddd9-46e7-b3fc-9ff329e66123
kind: interview-bank
---

# MATLAB Interview Questions: Visualisation, Toolboxes and Symbolic

The last round tests reach and honesty: data computed before it is drawn, toolbox verbs that only exist where the toolbox does, text that round-trips exactly or not at all, and symbols kept alive until numbers enter last. Every number here was computed in pure Python — fractions where decimals would lie — and asserted in `scripts/diagrams/matlab_course.py`. Plot, toolbox, interchange and symbolic spellings are labelled fragments; pictures are labelled modelled, not MATLAB figures. A candidate who says "modelled, not observed" unprompted is answering half of every question in this file.

## Plotting computed data

### Plot the data you computed
<!-- q: interview id="f634c13e" level="intermediate" hot="2" -->

With $x = 0:1:4$ and $y = x.^2$, what points should a line plot join? Add the held line $3x+1$: where does it cross the curve?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Compute first, draw second: $x$ is $[0\ 1\ 2\ 3\ 4]$ and $y = x.^2$ is $[0\ 1\ 4\ 9\ 16]$, five points paired in order.
- Rows must match in length and pair position by position, or the drawing stops by rule — check lengths before blaming the command.
- The held line $3x+1$ is $[1\ 4\ 7\ 10\ 13]$: at $x = 3$ the curve $9$ sits below the line $10$, and at $x = 4$ the curve $16$ sits above the line $13$.
- So the crossing lies between $x = 3$ and $x = 4$ — read off computed pairs, in a picture labelled modelled, not a captured MATLAB figure.

```matlab
% Fragments, written-not-run; data computed in the model, picture modelled.
x = 0:1:4;
y = x.^2;          % should give [0 1 4 9 16]
figure             % fragment: fresh sheet
plot(x, y)         % fragment: joins the five modelled points
hold on            % fragment: keep the axes for a second series
plot(x, 3*x + 1)   % fragment: should give [1 4 7 10 13]
hold off
```

**Follow-up:** Without `hold on`, what does the figure show after the second plot?

**Detail worth adding:** Only the straight line: without `hold`, the second `plot` replaces the first series on the same axes. One spelling is the whole difference between a replaced sheet and a shared axes ([[languages/11-matlab/04-visualisation|04 — Visualisation]]).

**Revise:** [[languages/11-matlab/04-visualisation|04 — Visualisation]].

</details>

### Hold, replace and panels
<!-- q: interview id="e1bc1988" level="intermediate" hot="1" -->

Distinguish a figure, its axes, `hold`, and `subplot(2, 2, k)`. How many panels, and which panel is $k = 3$?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- A figure window is the fresh sheet; axes are the ruled area on it, with scales of their own.
- `hold on` keeps the current axes so the next plot adds a line; `hold off` restores replace-on-next-plot.
- `subplot(2, 2, k)` splits one figure into $2 \times 2 = 4$ axes areas and activates panel $k$, numbered across the rows.
- Panel $3$ of $2$ by $2$ is bottom-left, not top-right beside panel $2$: each following plot lands only in the active panel.

```matlab
% Fragment shapes, written-not-run; counts stated as rules, modelled.
subplot(2, 2, 1)   % fragment: top-left of 4 panels
plot(x, y)         % fragment: lands in panel 1 only
subplot(2, 2, 3)   % fragment: bottom-left, numbered across rows
```

**Follow-up:** Each panel autoscales alone. What does that cost the reader?

**Detail worth adding:** Equal-looking heights can hide unequal ranges, because every panel sets its own scales. Side-by-side comparison is bought with per-panel scale-reading — state that limit beside any multi-panel figure ([[languages/11-matlab/04-visualisation|04 — Visualisation]]).

**Revise:** [[languages/11-matlab/04-visualisation|04 — Visualisation]].

</details>

## Toolboxes: reach, honestly

### A toolbox must be there
<!-- q: interview id="9606d0a8" level="beginner" hot="2" -->

A toolbox command stops with an unknown-function shape on a machine. Core MATLAB is fine. What is the honest reading, and what do you check first?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- A toolbox is an add-on collection for one job — signals, control, images, the adjacent symbolic family — sitting on the core language.
- It only exists where it was installed, licensed where licensing applies, and placed where MATLAB can find it by name.
- Absence stops its commands before any arithmetic: the bench is fine, the case simply is not there.
- So first check presence and findability on your machine, not the data, not the spelling, not the core install.

```matlab
% Fragment shape only, written-not-run: the verb belongs to a toolbox.
% y = conv(s, h);   % fragment: needs the Signal Processing toolbox present
```

**Follow-up:** Why is a missing toolbox a kinder failure than a wrong answer?

**Detail worth adding:** It stops loudly at the door instead of returning plausible numbers from the wrong tool. The lesson's discipline — arithmetic modelled by hand underneath every fragment — is what makes that loud stop useful rather than mysterious ([[languages/11-matlab/05-toolboxes|05 — Toolboxes]]).

**Revise:** [[languages/11-matlab/05-toolboxes|05 — Toolboxes]].

</details>

### Convolution, carried and fresh
<!-- q: interview id="8404069b" level="intermediate" hot="2" -->

Trace, product by product, the full convolution of $[1\ 2\ 3\ 4]$ with $[1\ 2\ 1]$, and state the total check. Then do the fresh $[2\ 5]$ with $[3\ 1]$.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Rule first: at each output position, multiply the overlapping entries and add the products; output length is signal length plus kernel length minus $1$.
- Carried trace: lengths $4$ and $3$ give $6$ outputs, $[1\ 4\ 8\ 12\ 11\ 4]$ — lone ends included, each built one product and one addition at a time.
- Total check: signal sums to $10$, kernel sums to $4$, product $40$; the output sums to $1 + 4 + 8 + 12 + 11 + 4 = 40$. Modelled arithmetic, not a toolbox's word.
- Fresh kernel $[3\ 1]$ on $[2\ 5]$: $2 \times 3 = 6$; then $2 \times 1 + 5 \times 3 = 2 + 15 = 17$; then $5 \times 1 = 5$ — $[6\ 17\ 5]$, length $3$, totals $7 \times 4 = 28$ both ways.

```matlab
% Fragment spelling, written-not-run; every product modelled in Python.
s = [1 2 3 4];
h = [1 2 1];
y = conv(s, h);   % fragment: modelled [1 4 8 12 11 4]
% fresh: conv([2 5], [3 1]) modelled [6 17 5]
```

**Follow-up:** The carried kernel $[1\ 2\ 1]$ looks the same forwards and backwards. What does it hide?

**Detail worth adding:** Kernel direction. The asymmetric fresh kernel $[3\ 1]$ exposes order; the symmetric $[1\ 2\ 1]$ conceals it, which is why the worked problems deliberately use one that does not. The averaging kernel $[\frac{1}{2}\ \frac{1}{2}]$ on $[2\ 4\ 6]$ and the difference kernel $[1\ -1]$ on $[3\ 5\ 4\ 9]$ are the same rule with other weights — modelled $[1\ 3\ 5\ 3]$ and $[3\ 2\ -1\ 5\ -9]$ ([[languages/11-matlab/05-toolboxes|05 — Toolboxes]]).

**Revise:** [[languages/11-matlab/05-toolboxes|05 — Toolboxes]].

</details>

### Averaging and difference kernels
<!-- q: interview id="cbc56470" level="intermediate" hot="1" -->

Same rule, other weights: convolve $[2\ 4\ 6]$ with $[\frac{1}{2}\ \frac{1}{2}]$, and $[3\ 5\ 4\ 9]$ with $[1\ -1]$. What should each give, and what does each kernel mean?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Averaging kernel $[\frac{1}{2}\ \frac{1}{2}]$ on $[2\ 4\ 6]$, exact fractions: $2 \times \frac{1}{2} = 1$; then $1 + 2 = 3$; then $2 + 3 = 5$; then $3$ — modelled $[1\ 3\ 5\ 3]$, length $3 + 2 - 1 = 4$.
- Interior outputs are neighbour averages; the lone ends are halved single entries — the full-convolution ends again, not a trimmed average.
- Difference kernel $[1\ -1]$ on $[3\ 5\ 4\ 9]$: $3$; then $-3 + 5 = 2$; then $-5 + 4 = -1$; then $-4 + 9 = 5$; then $-9$ — modelled $[3\ 2\ -1\ 5\ -9]$.
- Interior entries are the successive gaps $5 - 3$, $4 - 5$, $9 - 4$ wearing the convolution's two lone ends — weights decide meaning, the sliding rule never changes.

```matlab
% Fragment spellings, written-not-run; both traces modelled in Python.
% conv([2 4 6], [1/2 1/2])   % fragment: modelled [1 3 5 3]
% conv([3 5 4 9], [1 -1])    % fragment: modelled [3 2 -1 5 -9]
```

**Follow-up:** Why do both outputs keep their lone ends instead of dropping to the interior?

**Detail worth adding:** Because full convolution counts every overlap position, lengths $m + n - 1$ — $4$ and $5$ here. Trimming to interior-only is a different contract, and naming which one a `conv` fragment promises is the honest answer ([[languages/11-matlab/05-toolboxes|05 — Toolboxes]]).

**Revise:** [[languages/11-matlab/05-toolboxes|05 — Toolboxes]].

</details>

### Transfer values and poles
<!-- q: interview id="e42b6165" level="intermediate" hot="1" -->

For $G(s) = \frac{1}{s+4}$, give the value at $s = 0$ and the pole. How does the carried $\frac{1}{s+2}$ differ?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Substitute one step at a time: at $s = 0$ the denominator is $0 + 4 = 4$, so $G(0) = \frac{1}{4}$.
- The pole is where the denominator vanishes: $s + 4 = 0$, so $s = -4$, and the shape has no finite value there.
- A pole is a place to avoid; a value is an answer to a question — confusing them is the named trap.
- Carried shape $\frac{1}{s+2}$: value $\frac{1}{2}$ at $s = 0$, pole $-2$ — same rule, fresh shift.

```matlab
% Fragment spelling only, written-not-run; values exact Fractions, modelled.
% G = tf(1, [1 4]);   % fragment: 1/(s+4), pole at -4, value at 0 is 1/4
```

**Follow-up:** Why evaluate at a chosen input at all, instead of trusting the shape's look?

**Detail worth adding:** Because evaluation is substitution with the arithmetic shown: $\frac{1}{4}$ at $s = 0$ is checkable by hand in one line, while the pole $-4$ is the same denominator read backwards. Two readings of one fraction, both exact ([[languages/11-matlab/05-toolboxes|05 — Toolboxes]]).

**Revise:** [[languages/11-matlab/05-toolboxes|05 — Toolboxes]].

</details>

### Image fragments over a computed cut
<!-- q: interview id="2874c2c7" level="intermediate" hot="1" -->

No image file exists on the authoring machine. What can honestly be claimed about `imread` and `imshow`, and what is asserted instead?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `imread` and `imshow` are labelled fragments: read-in and show spellings for a machine carrying the toolbox and a real file.
- Nothing was read or displayed here, so no captured picture and no scaling claim is made.
- What is asserted is the arithmetic underneath: a threshold cut, strictly above bright.
- On the fresh row $[10\ 250]$ cut at $128$: $10$ stays dark, $250$ goes bright — pattern dark–bright, bright count $1$, modelled. The carried $2$ by $2$ grid leaves its bottom row bright, $2$ of $4$ cells.

```matlab
% Fragments only, written-not-run: no file was read on this machine.
% img = imread('sample.png');   % fragment: your file, your toolbox
% imshow(img)                   % fragment: your window
% modelled cut only: [10 250] at 128 -> dark, bright
```

**Follow-up:** A candidate shows a glossy rendered picture as evidence. What is wrong with it here?

**Detail worth adding:** Provenance, again: no toolbox exists on the recording machine, so any rendering would be invented. The grid and its cut are the honest object; the rendering is left to your machine ([[languages/11-matlab/05-toolboxes|05 — Toolboxes]]).

**Revise:** [[languages/11-matlab/05-toolboxes|05 — Toolboxes]].

</details>

## Interchange and symbols

### Round trips: exact and rounded
<!-- q: interview id="f469ae1d" level="intermediate" hot="2" -->

A table crosses as comma-separated text and comes back. Which values survive exactly — $\frac{1}{8}$ as `0.125`, $\frac{5}{4}$ as `1.25`, $\frac{1}{3}$ as `0.33` — and what is lost for the last?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Text interchange (comma-separated values, CSV): one row per line, commas between entries; the round trip compares entry by entry and in size.
- Written exactly, values survive: $\frac{1}{8}$ as `0.125` parses back to $\frac{1}{8}$, loss $0$; $\frac{5}{4}$ as `1.25` likewise, loss $0$ — checked with exact fractions, so "equal" means equal.
- Rounded values do not: $\frac{1}{3}$ written as `0.33` parses as $\frac{33}{100}$, and $\frac{1}{3} - \frac{33}{100} = \frac{100}{300} - \frac{99}{300} = \frac{1}{300}$ is lost at the writing step.
- Fresh rounding the same way: $\frac{1}{6}$ as `0.17` reads back high by $\frac{1}{300}$ — $\frac{1}{6} - \frac{17}{100} = -\frac{1}{300}$. The read-back is faithful to what was written; the loss happened when the value was squeezed into text.

```matlab
% Fragment spellings, written-not-run; text and losses modelled exactly.
% writematrix(A, 'table.csv');   % fragment: rows as comma-separated lines
% B = readmatrix('table.csv');   % fragment: parse back, compare entrywise
```

**Follow-up:** A colleague's script must read a value of $\frac{1}{3}$ and the original matters. Which shape fits?

**Detail worth adding:** Text interchange — anyone can split and parse it — with the warning travelling with the data: write enough decimal places, because squeezing to two places destroys $\frac{1}{300}$ before any reader runs. The binary shape is MATLAB-faithful but opaque to the colleague ([[languages/11-matlab/06-connecting-to-external-applications|06 — Connecting to External Applications]]).

**Revise:** [[languages/11-matlab/06-connecting-to-external-applications|06 — Connecting to External Applications]].

</details>

### Symbolic expand, differentiate, solve — fresh
<!-- q: interview id="55176e4e" level="intermediate" hot="2" -->

Work $(x+2)(x+4)$ end to end: expand, differentiate, integrate back, and solve. Then say what $(x-2)(x+5)$ and $(3x+1)(x+2)$ give.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Expand product by product: $x \times x = x^2$; then $x \times 4 = 4x$; then $2 \times x = 2x$; then $2 \times 4 = 8$ — together $x^2 + 4x + 2x + 8$, collected $x^2 + 6x + 8$, coefficients $[8\ 6\ 1]$ low-to-high.
- Differentiate term by term: $x^2$ gives $2x$, $6x$ gives $6$, $8$ drops away — result $2x + 6$, coefficients $[6\ 2]$.
- Integrate back with the constant set to $0$ as stated: $\frac{1}{3}x^3 + 3x^2 + 8x$, and differentiating it returns $x^2 + 6x + 8$ exactly — the round trip checked, not trusted.
- Solve by the factors: $x + 2 = 0$ gives $x = -2$, $x + 4 = 0$ gives $x = -4$, each verified by substitution; at $x = 3$ the value is $9 + 18 + 8 = 35$, and at $x = 0$ it is the constant $8$.
- Fresh companions: $(x-2)(x+5)$ expands to $x^2 + 3x - 10$ with roots $2$ and $-5$; $(3x+1)(x+2)$ expands to $3x^2 + 7x + 2$ with roots $-\frac{1}{3}$ and $-2$.

```matlab
% Fragment spellings only, written-not-run; traces computed in Python.
% syms x                 % fragment: declare the letter
% f = (x + 2)*(x + 4);   % fragment: factored form held as a formula
% expand(f)              % fragment: modelled x^2 + 6x + 8
% diff(f)                % fragment: modelled 2x + 6
% solve(f)               % fragment: modelled roots -2 and -4
```

**Follow-up:** Why collect $4x + 2x$ as its own line instead of writing the answer directly?

**Detail worth adding:** Because four products are not the answer — $x^2 + 4x + 2x + 8$ still owns two separate $x$ terms. One operation per line is what makes an expansion checkable by someone who was not in the room ([[languages/11-matlab/07-symbolic-maths|07 — Symbolic Maths]]).

**Revise:** [[languages/11-matlab/07-symbolic-maths|07 — Symbolic Maths]].

</details>

### The numeric-versus-symbolic honesty line
<!-- q: interview id="33a61c23" level="advanced" hot="2" -->

Your symbolic traces are exact fractions. Why label them "computed in Python, not MATLAB output" anyway — what would make them MATLAB output?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Exactness is not provenance: a correct trace computed in Python is still not something a symbolic toolbox produced.
- No MATLAB, no Octave, no numpy and no sympy exist on the recording machine — one bounded recheck, nothing installed — so no toolbox ran and nothing was observed.
- MATLAB output would mean a named toolbox, on a named machine, at a recorded version, actually executing the spelling and returning the value to quote.
- Until that run exists, in a LIVE-style queue for this subject, every symbolic spelling stays a labelled fragment and every result a modelled trace — numbers alone never substitute early for the recipe.

```matlab
% Fragment shapes for a machine carrying the Symbolic Math toolbox.
% syms x, expand, diff, int, solve: spellings only here, runs queued.
```

**Follow-up:** What single event upgrades a modelled trace to observed output?

**Detail worth adding:** A real run: install MATLAB or Octave, record the version, run the fragment, and replace "should return" with what it returned — correcting the lesson wherever the run disagrees. That queue note sits in every About section of this subject, first real run first ([[languages/11-matlab/07-symbolic-maths|07 — Symbolic Maths]]).

**Revise:** [[languages/11-matlab/07-symbolic-maths|07 — Symbolic Maths]].

</details>

## Related
<!-- bite: a20d0278-2f94-421f-acf7-01b6539d46c8 -->

- [[languages/11-matlab/interview/index|MATLAB interview prep]] — how this bank fits the round
- [[languages/11-matlab/04-visualisation|04 — Visualisation]] — computed data, hold and panels
- [[languages/11-matlab/05-toolboxes|05 — Toolboxes]] — convolution, transfer shapes and image cuts
- [[languages/11-matlab/06-connecting-to-external-applications|06 — Connecting to External Applications]] — round trips and their losses
- [[languages/11-matlab/07-symbolic-maths|07 — Symbolic Maths]] — expand, differentiate, integrate, solve
