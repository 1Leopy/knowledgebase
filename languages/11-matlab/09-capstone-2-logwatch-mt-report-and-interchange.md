---
id: dacda289-43c6-40df-acec-bc237e09b868
---

# Capstone 2: Logwatch-MT — Report and Interchange

**Logwatch-MT's ranked table leaves the Workspace as text here: written out, read back, and compared entry by entry.**

## Before you start
<!-- bite: c165b073-62ca-44d7-962a-8d9592b8b992 -->

You should have [[languages/11-matlab/08-capstone-1-logwatch-mt-parse-and-aggregate|08 — Capstone 1: Logwatch-MT]] on paper: $7$ valid entries totalling $400$ bytes, the ranked $5$ by $2$ counts-and-bytes table headed by `/menu` at $250$ bytes. You also need the interchange shapes from [[languages/11-matlab/06-connecting-to-external-applications|06 — Connecting to External Applications]]: text rows written across with a new line between them, exact decimals surviving, and $\frac{1}{3}$ rounded to `0.33` losing $\frac{1}{300}$ at the writing step.

After this lesson you will be able to:

1. Write the ranked table out as five comma-separated text lines, exactly.
2. Read the text back in the model and prove entry-by-entry equality with the original.
3. State which share fractions survive text exactly, and compute the loss for rounded values.
4. Read the write and read spellings as labelled fragments, with no run claimed.

Nothing here was run on the authoring machine: every `writematrix` and `readmatrix` spelling is a labelled fragment, and the round trip below was computed end to end in pure Python with exact `Fraction` decimals in `scripts/diagrams/matlab_course.py`, asserted there and labelled modelled-not-MATLAB. The filling-in — the file names and the write call on your own machine — is left to you by contract.

## What the report stage is
<!-- bite: 7fab05d8-b4a2-4aa7-8c5c-617396e4bd5e -->

Capstone 1 ended with a ranked table held in memory and nowhere for it to go. But what does a programme do with a finished aggregate? **It hands the table to whoever reads next.** That hand-over is interchange: rows out as plain comma-separated text any program can split and parse, then read back in and compared against the original, entry by entry and in size. Where the text carries a value exactly, the round trip is exact. Where the text was forced to round, the loss is measurable — and in this lesson it is measured, in fractions, before any reader ever runs.

## Think of it like this
<!-- bite: 09282ce6-d945-4810-8c20-f95e976c2234 -->

Think of the ranked table as a typed sheet passed through a hatch. The typist writes each row across the page, commas between entries, a fresh line per row. Anyone on the other side copies the sheet back into their own notebook and the two notebooks are compared cell by cell. If the typist squeezed a value to fit the column width, the copy is faithful to the squeeze — the damage was done at the typing desk, not at the hatch.

**Where the analogy stops working.** Paper typists copy characters; text interchange must also survive being split on commas and parsed back into numbers. A value written with too few decimal places cannot be recovered by any reader, however careful — the missing digits were destroyed at the writing step, which is why this lesson counts the loss in fractions.

## Where we stopped
<!-- bite: 2eb25f64-feb4-4b25-a29d-21cba85073f6 -->

The logwatch-mt programme stands at the end of Capstone 1: parse and aggregate fragments composed, ranked table modelled, nothing written out yet. This lesson adds its middle stage, `report_text`, written-not-run: the ranked table out as text and back in, with shares carried exactly where they terminate and losses named where they do not. Still an assembly on paper from the snippet thread — the interchange snippet `share_table` gathered into the capstone — and still no run claimed on this machine.

## Terms used in this lesson
<!-- bite: cf37e536-8b19-4418-ac02-0cb2b136b295 -->

1. **Report text**: The ranked table written as comma-separated values (CSV): one row per line, a comma between neighbouring entries, a new line between rows.
2. **Round trip**: Writing data out and reading it back, then comparing. Exact when the read-back equals the original, entry for entry, size included.
3. **Exact decimal**: A fraction whose decimal text parses back to the same fraction: `0.625` for $\frac{5}{8}$, `1.25` for $\frac{5}{4}$.
4. **Rounding loss**: The signed difference between a fraction and its rounded text parsed back. For $\frac{1}{3}$ as `0.33` the loss is $\frac{1}{300}$, destroyed at writing.

## Terms used in this lesson: writing and reading back
<!-- bite: 5c83f9da-4551-4a71-92ba-f3221d7b17be -->

5. **Write step**: The moment values become characters. Whatever rounding happens, happens here; the file is faithful to what was written.
6. **Read step**: Splitting each line on its commas and parsing the pieces back into numbers. Faithful to the text it is given, never to the value hoped for.
7. **Share**: A path's fraction of the $400$ bytes, exact as a fraction: menu $\frac{5}{8}$, beans $\frac{1}{5}$, orders $\frac{1}{10}$, missing $\frac{3}{40}$, salad $0$.
8. **Fragment**: A command spelling shown for your machine to answer. `writematrix` and `readmatrix` are fragments here; their text arithmetic is modelled below.

## Step 1: the report contract
<!-- bite: e59fae28-e522-4ee6-96bf-f2f030b7f3bb -->

The ranked $5$ by $2$ integer table from Capstone 1, written out row by row. Each row takes one line; each line carries count first, then bytes, a comma between them and nothing else:

```text
3,250
1,80
1,40
1,30
1,0
```

That is the whole contract for the integer table: five lines, ten entries, no header, no decoration. The paths ride along in a companion text with the same rows — `/menu,3,250` first — traced in Worked example 1. File names and the write call on your machine are the filling-in; the text above is what any honest write should produce, modelled here.

**Done when** you can write the five lines from the ranked table without looking, and say what the read-back comparison checks (every entry, and the $5$ by $2$ size).

## Step 1 continued: the write and read fragments
<!-- bite: 422fd2d3-2d83-45d0-b64f-66710f73e586 -->

The middle stage as labelled fragments, composing the interchange snippet from the conversion course — written-not-run:

```matlab
% report_text.m: the ranked table out as text, and back in (fragments)
% writematrix(ranked, 'logwatch-mt.csv');   % fragment: write the 5 by 2 table
% back = readmatrix('logwatch-mt.csv');     % fragment: parse the text back
% isequal(back, ranked)                     % fragment shape: compare whole tables
```

Read each line for its contract, not as a run. The write should produce exactly the five lines of Step 1. The read should split each line on its comma and rebuild the $5$ by $2$ table. The comparison should say equal, entry for entry. All three behaviours were computed in the model; the spellings are for your machine to answer.

**Done when** each spelling is named with its job, and you can say why no line here is reported as observed file output.

## Seeing the interchange flow
<!-- bite: 4012892f-30b5-442d-bf0b-8659b4c5fb13 -->

The round trip, drawn from the model — a labelled-modelled schematic computed in `matlab_course.py`, not a capture of any file transfer:

![Labelled modelled capstone interchange flow computed in Python not run in MATLAB: the ranked 5 by 2 integer table writes as five comma separated lines 3 comma 250 then 1 comma 80 and so on, reading the text back rebuilds the same table entry for entry, terminating shares such as five eighths as 0.625 round trip exactly while one third written as 0.33 loses one three hundredth at the writing step, with writematrix and readmatrix spellings as labelled fragments](images/mt-capstone-interchange.svg)

Read the warning node last: it is the lesson in miniature. Text keeps what was written exactly; rounding at the writing desk is the only thief.

## Step 2: read back, compare, then count the losses
<!-- bite: 0b1c64b1-a4e2-4d9b-b800-4fa70fc52125 -->

**Read back.** Split line $1$ on its comma: $3$, then $250$. Lines $2$ to $5$ give $1, 80$; $1, 40$; $1, 30$; $1, 0$. Compare against the ranked table: ten entries, all equal, size $5$ by $2$ both ways. The integer round trip is exact — Worked example 1 shows every comparison.

**Then the fractions.** Shares written as terminating decimals parse back exactly, as the next step shows. Shares squeezed to two places do not, and the difference between the fraction and its read-back is computable exactly. Both directions are asserted in the model with `Fraction` parsing, so "equal" and "lost $\frac{1}{300}$" mean exactly those things.

**Done when** you can read the five lines back into the table by hand and state the two outcomes: integers exact, rounded fractions lossy by a named amount.

## Step 2 continued: exact shares, rounded losses
<!-- bite: 83db7657-d048-4908-b2f6-53f86f9914f3 -->

The five shares of the $400$ bytes, written exactly: menu $\frac{5}{8}$ as `0.625`; beans $\frac{1}{5}$ as `0.2`; orders $\frac{1}{10}$ as `0.1`; missing $\frac{3}{40}$ as `0.075`; salad $0$ as `0`. Each parses back to its fraction — loss $0$ for all five, asserted in the model. Terminating decimals are exact because the text carries every digit the fraction needs.

Rounded values carry a signed loss instead. $\frac{1}{3}$ to two places is `0.33`, loss $\frac{1}{300}$. $\frac{1}{6}$ to two places is `0.17`, read back $\frac{1}{300}$ high. And the capstone's own menu count share, $\frac{3}{7}$ of the valid entries, to two places is `0.43`, off by $\frac{1}{700}$. Worked example 2 computes each loss one subtraction at a time.

**Done when** you can name a share that survives text exactly and one that does not, with its loss as a fraction.

## Worked example 1: the integer table, out and back
<!-- bite: 77c7a7b9-0fcd-426f-84c1-3ca689be0084 -->

**What we know:** the ranked matrix $\begin{bmatrix} 3 & 250 \\ 1 & 80 \\ 1 & 40 \\ 1 & 30 \\ 1 & 0 \end{bmatrix}$, size $5$ by $2$. **What we want:** the exact text, and the read-back compared entry by entry.

Write row $1$: $3$, comma, $250$ — the line `3,250`. New line. Row $2$: `1,80`. Row $3$: `1,40`. Row $4$: `1,30`. Row $5$: `1,0`.

Read back and compare: $(1,1)$: $3 = 3$; $(1,2)$: $250 = 250$; $(2,1)$: $1 = 1$; $(2,2)$: $80 = 80$; $(3,1)$: $1 = 1$; $(3,2)$: $40 = 40$; $(4,1)$: $1 = 1$; $(4,2)$: $30 = 30$; $(5,1)$: $1 = 1$; $(5,2)$: $0 = 0$. Sizes $5$ by $2$ both ways.

**Answer:** exact round trip, all ten entries. Computed in the model, not observed from a MATLAB file.

## Worked example 1 continued: paths and exact shares
<!-- bite: 24bbb9bf-d7da-4d2b-ada5-e90b0a368ae6 -->

**The path text** rides in the same shape, one row per line: `/menu,3,250`, then `/beans,1,80`, `/orders,1,40`, `/missing,1,30`, `/salad,1,0`. Splitting each line on its two commas rebuilds the five rows — path text, count and bytes all equal to the ranked table's companions. Asserted in the model as string rows.

**The exact shares:** parse `0.625` as a fraction: $\frac{625}{1000}$, reducing to $\frac{5}{8}$. Parse `0.2`: $\frac{1}{5}$. Parse `0.1`: $\frac{1}{10}$. Parse `0.075`: $\frac{75}{1000} = \frac{3}{40}$. Parse `0`: $0$. All five equal their fractions; total loss $0$.

**Answer:** integers, paths and terminating shares all round-trip exactly — losses live only where rounding happened.

## Worked example 2: three rounded losses, computed exactly
<!-- bite: ed9490e3-f1b8-4055-ad6e-b4b37c2decf0 -->

**The carried third.** $\frac{1}{3}$ as `0.33` parses to $\frac{33}{100}$. Loss, over a common denominator of $300$: $\frac{1}{3} - \frac{33}{100} = \frac{100}{300} - \frac{99}{300} = \frac{1}{300}$.

**The fresh sixth.** $\frac{1}{6}$ as `0.17` parses to $\frac{17}{100}$. Difference: $\frac{1}{6} - \frac{17}{100} = \frac{50}{300} - \frac{51}{300} = -\frac{1}{300}$ — the read-back sits $\frac{1}{300}$ high.

**The capstone's own count share.** Menu holds $\frac{3}{7}$ of the valid entries ($3$ of $7$). As `0.43` it parses to $\frac{43}{100}$. Difference over $700$: $\frac{3}{7} - \frac{43}{100} = \frac{300}{700} - \frac{301}{700} = -\frac{1}{700}$.

**Answer:** three losses, each destroyed at its writing step, each named exactly: $+\frac{1}{300}$, $-\frac{1}{300}$, $-\frac{1}{700}$. Computed in Python with exact fractions, not MATLAB output.

## The MATLAB in this lesson
<!-- bite: df57c829-1ddc-4069-b7a7-7e1f71dbe3b1 -->

1. **Text rows out** (fragment spelling `writematrix`): the ranked $5$ by $2$ table as five comma-separated lines — modelled end to end, from `3,250` to `1,0`.
2. **Text rows in** (fragment spelling `readmatrix`): split on commas, rebuild the table, compare entry by entry and in size — modelled equal, ten entries.
3. **Exact shares**: $\frac{5}{8}$, $\frac{1}{5}$, $\frac{1}{10}$, $\frac{3}{40}$, $0$ written as `0.625`, `0.2`, `0.1`, `0.075`, `0` — each parses back exactly, loss $0$.
4. **Rounding losses**: $\frac{1}{3}$ losing $\frac{1}{300}$ at two places; $\frac{1}{6}$ reading back high by $\frac{1}{300}$; $\frac{3}{7}$ off by $\frac{1}{700}$ — all computed in Python, labelled modelled.

## Common pitfalls and traps
<!-- bite: 24a7f4fd-ac74-4618-8114-512e3e6e4681 -->

1. **Blaming the read-back for a writing loss.** `0.33` reads back faithfully as $\frac{33}{100}$; the $\frac{1}{300}$ was destroyed when $\frac{1}{3}$ was squeezed into text. Compare against what was written, not what was hoped.
2. **Losing the shape in the text.** Five rows make five lines. A table written without its row breaks comes back as one long row — count lines as carefully as entries, and compare sizes, not just entries.
3. **Rounding the integer table.** Counts and bytes are integers written in full, `250` and not `2.5e2`-style shortcuts in this contract. Exactness here was free; do not spend it.

## Common pitfalls and traps: shares and spellings
<!-- bite: 8d1e697e-819c-41e0-af3a-34174a04c5c0 -->

4. **Assuming shares survive because integers did.** The share $\frac{3}{7}$ is not a terminating decimal: squeezed to `0.43` it loses $\frac{1}{700}$ while every integer in the same file survives untouched. Exactness is per value, not per file.
5. **Expecting text to carry names and sizes.** The text carries characters only: commas and new lines are the whole structure. Sizes come from counting lines and entries on the way back in.
6. **Quoting fragment spellings as a file run.** `writematrix` and `readmatrix` are labelled fragments here. The asserted facts are the modelled text lines and their exact losses; the real file is your machine's to produce.

## Check your understanding
<!-- bite: 9906e131-f950-491f-a7ed-07c93fda209d -->

Try each one before you open the answer.

1. <!-- q: mcq id="75fcc8f8" -->
   The ranked $5$ by $2$ integer table is written as comma-separated text. What should the file contain?

   - [ ] One line of ten entries, counts and bytes interleaved down the columns
   - [x] Five lines — `3,250`, `1,80`, `1,40`, `1,30`, `1,0` — one row per line
   - [ ] Five lines with the paths folded into the numbers

   <details><summary>Answer</summary>

   Five lines, one row each, count first. Text interchange writes rows across with a new line between them — the modelled trace in Worked example 1.

   </details>

2. <!-- q: exact id="638588f0" answer="0" -->
   Menu's share $\frac{5}{8}$ is written exactly as `0.625` and parsed back. How much is lost?

   <details><summary>Answer</summary>

   $0$ lost — `0.625` parses to $\frac{625}{1000} = \frac{5}{8}$ exactly, like the other four terminating shares.

   </details>

3. <!-- q: gap id="0e7a20e8" answers="writing" -->
   A rounded value loses its difference at the ___ step, before any reading happens.

   <details><summary>Answer</summary>

   The writing step. The read-back is a faithful copy of the text; $\frac{1}{300}$ was destroyed when $\frac{1}{3}$ became `0.33`.

   </details>

4. <!-- q: mcq id="a0edca5f" -->
   Which share survives a text round trip written exactly, losing nothing?

   - [x] $\frac{3}{40}$ written as `0.075`
   - [ ] $\frac{3}{7}$ written as `0.43`
   - [ ] $\frac{1}{3}$ written as `0.33`

   <details><summary>Answer</summary>

   $\frac{3}{40}$ as `0.075` parses back to $\frac{75}{1000} = \frac{3}{40}$. The other two are roundings, losing $\frac{1}{700}$ and $\frac{1}{300}$ respectively.

   </details>

5. <!-- q: open id="baf90684" -->
   Why is an exact integer round trip not enough evidence that the whole report survived?

   <details><summary>Answer</summary>

   Model answer: exactness is per value. The integer counts and bytes all survive, but a non-terminating share such as $\frac{3}{7}$ squeezed to `0.43` loses $\frac{1}{700}$ in the same file. Each column must be judged by whether its text carries the value exactly.

   </details>

6. <!-- q: exact id="64cd7670" answer="0.33" -->
   $\frac{1}{3}$ is written to two decimal places. What text results?

   <details><summary>Answer</summary>

   `0.33`, parsing back as $\frac{33}{100}$ — a loss of $\frac{1}{300}$ against the original, destroyed at the writing step.

   </details>

## Check your understanding: worked problems
<!-- bite: 6fd8779c-3d9e-4055-ae83-ce5b64f7634b -->

1. <!-- q: mcq id="7e28e091" -->
   $\frac{1}{6}$ is written rounded to two decimal places as `0.17` and read back. What does it parse as, and by how much is the read-back off?

   - [ ] $\frac{17}{100}$, off by $\frac{1}{300}$ low
   - [x] $\frac{17}{100}$, off by $\frac{1}{300}$ high — the difference $\frac{1}{6} - \frac{17}{100}$ is $-\frac{1}{300}$
   - [ ] $\frac{1}{6}$ exactly, text being lossless

   <details><summary>Answer</summary>

   $\frac{17}{100}$, high by $\frac{1}{300}$: $\frac{50}{300} - \frac{51}{300} = -\frac{1}{300}$. Computed exactly in the model.

   </details>

2. <!-- q: exact id="70b2fdcd" answer="5" -->
   The ranked integer table has $5$ rows. How many text lines should its write produce?

   <details><summary>Answer</summary>

   $5$ lines — one per row: `3,250` through `1,0`. Counting lines is part of comparing sizes on the way back.

   </details>

3. <!-- q: exact id="29a50de9" answer="0" -->
   Missing's share $\frac{3}{40}$ is written exactly as `0.075` and parsed back. How much is lost?

   <details><summary>Answer</summary>

   $0$ lost — `0.075` parses to $\frac{75}{1000} = \frac{3}{40}$ exactly. Loss comes from rounding, not from text itself.

   </details>

4. <!-- q: open id="c5591fb4" -->
   Menu's count share is $\frac{3}{7}$ of the valid entries. It is written as `0.43`. Compute the loss exactly, over a common denominator, and state where it was destroyed.

   <details><summary>Answer</summary>

   Model answer: `0.43` parses to $\frac{43}{100}$. Over $700$: $\frac{3}{7} - \frac{43}{100} = \frac{300}{700} - \frac{301}{700} = -\frac{1}{700}$ — the read-back sits $\frac{1}{700}$ high. Destroyed at the writing step, when $\frac{3}{7}$ was squeezed to two places.

   </details>

## Practice — independent task
<!-- bite: 1971495e-e113-41ba-9dcb-ba5e7da01590 -->

1. Write the report stage as named `.m` fragments in your folder, with the five modelled text lines written as a comment above the write line. Predict the read-back comparison before running anywhere.
2. Then run the write and read where MATLAB is available and diff the file against your comment. Where no machine is available, keep the modelled comparison as the record. Finally, write one exact share and one rounded share by hand and state each loss before checking.

**Done when** the five lines `3,250` to `1,0` are written down with the ten-entry comparison, the five exact shares parse back with loss $0$, and the three rounded losses $+\frac{1}{300}$, $-\frac{1}{300}$ and $-\frac{1}{700}$ are stated with their common-denominator workings — every file claim still labelled fragment until your own run upgrades it.

## Tradeoffs, limits and extensions
<!-- bite: 0f325376-b4c7-4fb2-80a7-dd0880ee467a -->

Text trades fidelity for reach: anyone can read it, and rounding is the price, paid at the writing step where it can be controlled by writing enough places — the terminating shares here pay nothing at all. The binary shape from the interchange lesson trades reach for fidelity and stays a named alternative, opaque to other programs. This lesson asserts only what pure Python could compute honestly — the modelled text lines, the exact shares and their losses — and leaves the file itself a fragment for a machine where MATLAB runs. Extensions such as headers, wider decimal places, or a second reader in Python build on the same per-value exactness rule.

## Before moving on
<!-- bite: 5614ae86-f160-4e69-bc0c-52f45192c42f -->

The ranked table crossed the boundary and came back checked: five text lines out, ten entries back equal, terminating shares exact, three rounded losses named in fractions — and every spelling still labelled a fragment, every number modelled.

**Next:** [[languages/11-matlab/10-capstone-3-logwatch-mt-fit-and-plot|10 — Capstone 3: Logwatch-MT]] — because a report that only repeats the aggregate still takes the numbers at face value: the final capstone lesson fits a line to modelled points by solving its normal equations exactly, plots the fit against its points, and closes the programme.

## Related
<!-- bite: 8bff6326-2cd5-4671-8075-b69285839165 -->

- [[languages/11-matlab/08-capstone-1-logwatch-mt-parse-and-aggregate|08 — Capstone 1: Logwatch-MT]] — the ranked table this report writes out
- [[languages/11-matlab/06-connecting-to-external-applications|06 — Connecting to External Applications]] — the interchange shapes and the carried $\frac{1}{300}$ loss
- [[languages/11-matlab/index|MATLAB]] — the subject page, with the route through all ten lessons

## About this lesson
<!-- bite: 7cb53a54-30a5-4323-84e5-bcd761ec14f4 -->

- **Not run yet:** no MATLAB, no Octave, no numpy and no sympy exist on the authoring machine (one bounded recheck: `which matlab octave` found nothing; `python3 -c "import numpy"` and `python3 -c "import sympy"` both fail; nothing was installed or downloaded), so every programme above is written-not-run ("should display/return" in spirit, labelled fragments in form) and the interchange numbers were computed in pure Python with exact `Fraction` decimals and asserted in `scripts/diagrams/matlab_course.py` — ranked text `3,250` / `1,80` / `1,40` / `1,30` / `1,0` round-tripping to the $5$ by $2$ original, path rows `/menu,3,250` to `/salad,1,0`, shares $\frac{5}{8}, \frac{1}{5}, \frac{1}{10}, \frac{3}{40}, 0$ exact as `0.625`, `0.2`, `0.1`, `0.075`, `0`, losses $\frac{1}{3}$ losing $\frac{1}{300}$, $\frac{1}{6}$ off by $-\frac{1}{300}$, $\frac{3}{7}$ off by $-\frac{1}{700}$ — asserted there before drawing, computed in Python, not MATLAB output. The interchange picture was drawn with the script's graph flowchart from that modelled data; `writematrix` and `readmatrix` spellings are fragments, and no file write or read is claimed anywhere. A LIVE-style queue entry for this subject puts the first real MATLAB or Octave run of these fragments first among the risks, ahead of any external-programme check.
- **Level:** Advanced. Capstone 2 of 3 in [[languages/11-matlab/index|MATLAB]]: the ranked aggregate written out, read back and accounted for, under the subject's `[reference]` modelling honesty.
- **Sources:** planned from the SSG 340 (Technical Computing Laboratory) outline in the [[old-unilag-systems-engineering/index|Old UNILAG Systems Engineering]] course guide.
