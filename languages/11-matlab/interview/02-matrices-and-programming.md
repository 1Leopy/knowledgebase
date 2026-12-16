---
id: 173698e0-88d9-4814-8cf8-49762e9bc9ca
kind: interview-bank
---

# MATLAB Interview Questions: Matrices and Programming

This file is the screening round for the core object: matrices, indexing, operators and control flow, traced on fresh numbers. Every value below was computed by a pure-Python model with MATLAB semantics encoded explicitly — $1$-based indices, column-major linear order — and asserted in `scripts/diagrams/matlab_course.py`. Programmes are labelled fragments, written-not-run: say "should give" and "modelled", because no MATLAB or Octave ran on the recording machine, and claiming otherwise ends the interview worse than any wrong index.

## Indexing

### Column-major linear indexing
<!-- q: interview id="27def9d1" level="intermediate" hot="2" -->

With $D = \begin{bmatrix} 7 & 2 & 9 \\ 4 & 11 & 3 \end{bmatrix}$, what should $D(3)$ give under a single linear index, and why is it not $9$?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Linear indexing walks down each column first: column $1$ is $7, 4$, then column $2$ is $2, 11$, then column $3$ is $9, 3$.
- The modelled linear list is $[7\ 4\ 2\ 11\ 9\ 3]$, so position $3$ is $2$ — the top of column $2$.
- $9$ sits at row $1$, column $3$, which is linear position $5$, not $3$: reading across the top row is the trap.
- Two-number indices stay $1$-based and positional: $D(1,1)$ is $7$ and $D(2,3)$ is $3$ in the same model.

```matlab
% Fragment shape, written-not-run; indices modelled in the diagram script.
D = [7 2 9; 4 11 3];   % 2 by 3, modelled
D(3)                   % should give 2: down column 1 (7, 4), then column 2 starts
```

**Follow-up:** Where does $9$ live in linear order, and which two-part index names it directly?

**Detail worth adding:** $9$ is linear position $5$, and $D(1,3)$ names it in one step. The column-major walk is the storage order, so $D(:)$ and the walk agree by construction ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

### End-relative indexing
<!-- q: interview id="6ca3aa50" level="intermediate" hot="2" -->

On the same $D$, predict `D(end)`, `D(end-1)`, `D(end-2)`, `D(2,end)` and `D(1,end)` before running anything.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `end` means the last one along its dimension: on a single linear index it is the last entry down the last column.
- Modelled linear list $[7\ 4\ 2\ 11\ 9\ 3]$: `D(end)` should give $3$, `D(end-1)` should give $9$, `D(end-2)` should give $11$.
- In two-part form, `end` adapts per dimension: `D(2,end)` is row $2$ of the last column, $3$; `D(1,end)` is row $1$ of the last column, $9$.
- The two routes agree where they should: `D(end)` and `D(2,end)` both land on $3$ by different counting.

```matlab
% Fragments, written-not-run; every value modelled-not-MATLAB.
% D(end) = 3    D(end-1) = 9    D(end-2) = 11
% D(2,end) = 3  D(1,end) = 9    (all modelled)
```

**Follow-up:** Why is `D(end-1)` $9$ here, while `D(2,end)` is $3$ — are the two `end`s the same?

**Detail worth adding:** No: a lone `end` counts in linear order, while a second-position `end` counts columns. Naming the dimension `end` sits in is the whole skill, and the modelled values above pin both meanings at once ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

### Colon generation, including empty
<!-- q: interview id="c3d3a7ec" level="intermediate" hot="2" -->

Predict the lengths and values of `3:3:15`, `10:-2:2`, `1:3:10` and `2:4:1`. What makes the last one special?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `3:3:15` steps by $3$ from $3$: $[3\ 6\ 9\ 12\ 15]$, length $5$.
- `10:-2:2` falls by $2$: $[10\ 8\ 6\ 4\ 2]$, length $5$ — direction lives in the step's sign.
- `1:3:10` stops at the last value not past $10$: $[1\ 4\ 7\ 10]$, length $4$.
- `2:4:1` steps away from its end, so it is empty: length $0$, silently — no error, and downstream code computes over nothing unless lengths are checked.

```matlab
% Fragments, written-not-run; ranges and lengths modelled in the script.
a = 3:3:15;    % should give [3 6 9 12 15], length 5
b = 10:-2:2;   % should give [10 8 6 4 2], length 5
c = 1:3:10;    % should give [1 4 7 10], length 4
e = 2:4:1;     % should give empty [], length 0, modelled
```

**Follow-up:** Omitting the step in `1:5` — what step is assumed?

**Detail worth adding:** Step $1$. The colon rule is one rule with three parts — start included, step applied, stop at the last value not past the end — and the empty case is that rule working, not failing ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

### Logical indexing counts
<!-- q: interview id="15c2a5ac" level="intermediate" hot="2" -->

With $w = [-2\ 6\ 0\ 12\ 6]$, what should `w(w > 0)`, `w(w >= 6)` and `w(w < 0)` give, and how many does the first keep?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- A comparison builds a same-size true/false mask; selecting keeps entries where the test passes, in stored order.
- `w(w > 0)` should give $[6\ 12\ 6]$: $-2$ fails, $0$ fails the strict test, the survivors keep their places.
- `w(w >= 6)` should also give $[6\ 12\ 6]$ here — same three, for a different reason at the $0$.
- `w(w < 0)` should give $[-2]$ alone, and the first selection keeps $3$ entries, countable as `sum(w > 0)`.

```matlab
% Fragment shape, written-not-run; selections modelled-not-MATLAB.
w = [-2 6 0 12 6];
pos = w(w > 0)     % should give [6 12 6]
neg = w(w < 0)     % should give [-2]
```

**Follow-up:** Why must the mask and the data share a size?

**Detail worth adding:** Selection pairs positions, one mask entry per data entry — the same same-size rule as the element-wise operators. A mismatched mask has nowhere honest to apply ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

## Operators and control flow

### Matrix product against element-wise
<!-- q: interview id="89b18a5a" level="intermediate" hot="2" -->

With $A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}$ and $C = \begin{bmatrix} 2 & 1 \\ 1 & 0 \\ 0 & 3 \end{bmatrix}$, distinguish `A*C` from element-wise multiplication on this data.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `A*C` is the matrix product: inner sizes $3$ and $3$ agree, output is $2$ by $2$, each entry a row dotted with a column.
- Modelled: row $1$ gives $1 \times 2 + 2 \times 1 + 3 \times 0 = 4$ and $1 \times 1 + 2 \times 0 + 3 \times 3 = 10$; row $2$ gives $13$ and $22$. So `A*C` should give $\begin{bmatrix} 4 & 10 \\ 13 & 22 \end{bmatrix}$ — the batch-1 product shape $[4\ 5;\ 10\ 11]$, with fresh numbers.
- Element-wise `.*` pairs positions instead: `A .* 2` should double every entry, and `A .* [1 2 3; 2 1 2]` should give $\begin{bmatrix} 1 & 4 & 9 \\ 8 & 5 & 12 \end{bmatrix}$, same-size or scalar only.
- A $1$ by $2$ row against the $2$ by $3$ table stops by the size rule: the dot means "pair the positions up", and unpaired positions refuse.

```matlab
% Fragments, written-not-run; products modelled in the diagram script.
A = [1 2 3; 4 5 6];
C = [2 1; 1 0; 0 3];
P = A*C;        % should give [4 10; 13 22]
E = A.*2;       % should give [2 4 6; 8 10 12]
```

**Follow-up:** Why does `A * 2` hide the distinction until it bites?

**Detail worth adding:** Scaling by a scalar coincides under both rules, so the wrong operator appears to work. Non-scalar tables arrive, sizes refuse, and the modelled mismatch is the early warning ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

### Transpose against conjugate transpose
<!-- q: interview id="91ac2b4e" level="advanced" hot="1" -->

With $z = [2+3i\ \ 5-4i]$, what should `z.'` give, what should `z'` give, and when do the two agree?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `z.'` is the plain transpose: rows become columns, imaginary parts untouched — modelled $[2+3i;\ 5-4i]$.
- `z'` additionally conjugates: modelled $[2-3i;\ 5+4i]$, same flip, both imaginary signs reversed.
- On plain real tables the two answers coincide, which is why the distinction sleeps until complex data wakes it.
- The dotted form is the safe default when you mean flip-only; reach for `'` only when conjugation is the point.

```matlab
% Fragment shapes, written-not-run; both transposes modelled.
z = [2+3i 5-4i];
zt = z.';    % should give [2+3i; 5-4i]
zc = z';     % should give [2-3i; 5+4i]
```

**Follow-up:** A colleague's real-data code uses `'` everywhere and never breaks. What is the latent bug?

**Detail worth adding:** The first complex input silently conjugates where a flip was meant. The fix is one dot: `.'` never touches imaginary parts, by the rule this subject teaches first ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

### A for-loop trace
<!-- q: interview id="b129af89" level="beginner" hot="1" -->

Trace a `for` sum over $w = [-2\ 6\ 0\ 12\ 6]$: what is the running total after each visit, and the final total?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `for t = w` visits each entry once, in order: $-2$, then $6$, then $0$, then $12$, then $6$.
- Running totals, one addition at a time: $-2$; then $-2 + 6 = 4$; then $4 + 0 = 4$; then $4 + 12 = 16$; then $16 + 6 = 22$.
- Final modelled total: $22$ — the `analyse_table` shape from the course, on fresh readings.
- The one-call whole-table spelling `sum(w)` replaces the loop where a plain sum is all that is wanted; loops earn their place for genuinely sequential accumulation.

```matlab
% Fragment shape, written-not-run; trace modelled-not-MATLAB.
w = [-2 6 0 12 6];
total = 0;
for t = w
    total = total + t;
end
% modelled totals: -2, 4, 4, 16, 22
```

**Follow-up:** When do you keep the loop instead of the one call?

**Detail worth adding:** When each step depends on the last — a running state that changes what the next step does. A plain sum has no such dependency, so the loop spells out what `sum` says in one line ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

### A while-loop trace
<!-- q: interview id="93af9e16" level="intermediate" hot="1" -->

Starting at $n = 48$, a loop halves $n$ while $n > 1$. How many steps, where does it land, and what makes this loop shape safe?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Each pass replaces $n$ by $n / 2$: $48 \to 24 \to 12 \to 6 \to 3 \to \frac{3}{2} \to \frac{3}{4}$.
- That is $6$ modelled halvings, landing below $1$ at $\frac{3}{4}$, where the test turns false and the loop exits.
- Safety is the visible step toward false: halving walks toward the exit on every pass.
- A test that never moves — adding $1$ while testing above $1$, say — loops forever; every `while` needs its walk named before it runs.

```matlab
% Fragment shape, written-not-run; steps modelled in Fractions.
n = 48;
steps = 0;
while n > 1
    n = n/2;
    steps = steps + 1;
end
% modelled: 6 steps, ending at 3/4
```

**Follow-up:** Why model this one in fractions instead of decimals?

**Detail worth adding:** Because $\frac{3}{2}$ and $\frac{3}{4}$ are exact, the landing is provable by hand: six halvings divide $48$ by $64$. Exactness removes the "close enough" argument at the exit test ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

### Conditions pick one branch
<!-- q: interview id="a1a21cf1" level="beginner" hot="1" -->

Under the rule "pass at $50$ or above", which branch do scores $62$ and $35$ take, and how many branches run?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `if` / `elseif` / `else` picks exactly one branch: the first true test wins, the rest never run.
- $62 \geq 50$ is true, so $62$ takes the pass branch — modelled as `"pass"`.
- $35 \geq 50$ is false, so $35$ falls through to the other branch — modelled as `"resit"`.
- The boundary belongs to the test as written: $50$ itself passes under "at $50$ or above", stated in the course rule.

```matlab
% Fragment shape, written-not-run; branches modelled-not-MATLAB.
score = 62;
if score >= 50
    band = "pass";
else
    band = "resit";
end
% modelled: 62 -> pass, 35 -> resit
```

**Follow-up:** What breaks if the branches both assign `band` by accident through their own names?

**Detail worth adding:** Nothing stops the run — MATLAB happily holds both spellings — but the reader after you now hunts a variable that was never meant to exist. One branch, one name, stated in the course trace ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

## Traps worth naming unprompted

### Counting from one, not zero
<!-- q: interview id="d7d5c403" level="beginner" hot="2" -->

A candidate ports $0$-based habits and asks for `D(0,1)`. What is wrong, and what is the first cell called?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Indices count from $1$: row $1$, column $1$ is the first cell, holding $7$ in the fresh $D$ above.
- There is no row or column $0$: `D(0,1)` names nothing and is an error shape, not the cell before the first.
- The trap is imported instinct from $0$-based languages; MATLAB's rule is uniform, scalars included as $1$ by $1$.
- Saying sizes and first positions out loud — $D$ is $2$ by $3$, first cell $(1,1)$ — prevents most of it.

**Follow-up:** Does the same counting start apply to a lone linear index?

**Detail worth adding:** Yes: linear position $1$ is the first entry down column $1$. One-based counting is the single convention every index form in this subject shares ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

### Growing an array in a loop
<!-- q: interview id="4730a5ca" level="intermediate" hot="1" -->

A loop appends $10$, $20$, $30$, $40$ one at a time starting empty. What lengths does the growing array pass through, and what is claimed — and not claimed — about cost?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Modelled lengths after each append: $1$, then $2$, then $3$, then $4$ — the array holds $[10\ 20\ 30\ 40]$ at the end, $4$ appends in all.
- Preallocating the $4$ slots up front fixes the size at $4$ from the start; growing discovers it one length at a time.
- What this subject claims is the count: lengths $1, 2, 3, 4$, modelled, nothing measured.
- What it does not claim is a timing: no machine ran this, so any cost statement is labelled shape only, never a measured speedup.

```matlab
% Fragment shape, written-not-run; lengths modelled, cost not measured.
grown = [];
for v = [10 20 30 40]
    grown(end+1) = v;   % fragment spelling; modelled lengths 1, 2, 3, 4
end
```

**Follow-up:** Why is "growing is slow" the wrong answer on this machine?

**Detail worth adding:** Because no run exists here to measure it. The honest interview answer separates the modelled count (lengths $1$ to $4$) from the unmeasured cost, and says what a real run on your machine would need to show ([[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]]).

**Revise:** [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]].

</details>

## Related
<!-- bite: 8b48cd59-7df5-4738-9f40-c60352baefb7 -->

- [[languages/11-matlab/interview/index|MATLAB interview prep]] — how this bank fits the round
- [[languages/11-matlab/03-programming-in-matlab|03 — Programming in MATLAB]] — matrices, operators, ranges and control flow
- [[languages/11-matlab/08-capstone-1-logwatch-mt-parse-and-aggregate|08 — Capstone 1: Logwatch-MT]] — these shapes assembled into one programme
- [[languages/11-matlab/index|MATLAB]] — the subject page, with the route through all ten lessons
