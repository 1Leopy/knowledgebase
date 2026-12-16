---
id: f3328dda-f284-444f-bc69-0f62c75e5b6b
---

# The MATLAB Environment

**The MATLAB environment is the desktop where you type in the Command Window, hold variables in the Workspace, save files in the Current Folder, and get help.**

## Before you start
<!-- bite: bc2a549e-44fc-48da-a6aa-3e35fbc0626a -->

[[languages/11-matlab/00-introduction|00 — Introduction to MATLAB]] said what MATLAB is for and what to have ready. No saved-file experience is needed yet, because files get their own lesson next and everything here is typed live.

After this lesson you will be able to:

1. Name the $5$ desktop places and say what each one holds.
2. Type a short tour in the Command Window and predict what the Workspace should hold afterwards.
3. Say what a trailing semicolon does, and what `ans` is.
4. Find help with `help`, `doc` and `lookfor`, recorded as fragments to check on your own machine.

Nothing here was run on the authoring machine: there is no MATLAB and no Octave on it, so every typed line below is a fragment and every result is what it should show, modelled in `scripts/diagrams/matlab_course.py`.

## What the MATLAB environment is
<!-- bite: 9466e823-65cc-4e47-8515-817fb2d0379b -->

But where do you actually type the maths, and where does it go when you are not looking at it? **A desktop of $5$ named places, each doing one job.** You type in the Command Window. The values you create live in the Workspace, listed by name so you can inspect them. Saved work lives as files in the Current Folder and is edited in the Editor. Plots open in a Figure window. Help sits one spelling away, so asking does not mean leaving.

## Think of it like this
<!-- bite: 1a892756-03cb-4a14-bf72-ea2cc11b3a33 -->

Think of one desk with everything already laid out. The calculator pad is where you tap numbers in. The sheet of paper beside it shows what you have worked out so far. The filing tray holds finished work kept for later, and a drawer of blank squared paper waits for the next drawing.

**Where the analogy stops working.** Paper keeps itself when you close the desk. Typed lines do not: the Workspace is live memory, and closing MATLAB empties it. Keeping work means saving a file, which is exactly the next lesson.

## Where we stopped
<!-- bite: 37b56d4e-2cd0-4d0a-b62e-b17e9786a0d6 -->

Nothing is saved yet. The thread from here is a small scratch area called `mtable/` on your own machine, holding snippets by name rather than one growing programme: the tour typing here, a `build_table` script and a `double_row` function next, an `analyse_table` programme after that, and a `curve_data` plot at the end. This lesson creates only the tour typing, and even that lives in the Command Window until a file saves it.

## Terms used in this lesson
<!-- bite: a9721077-306a-4304-9755-9d603a3fa20e -->

1. **Desktop**: The whole MATLAB window layout. It is the room all the other places sit in.
2. **Command Window**: The pane where you type one line at a time. Each line runs as soon as you finish it, and the prompt waiting for the next line is `>>`.
3. **Workspace**: The live list of variables currently held, shown by name and size. A variable you typed a minute ago is still here; one from yesterday, after closing and reopening, is not.
4. **Variable**: A name holding a value, such as `x` holding $5$ or `A` holding a table of numbers. Typing the name asks for the value; typing `x = 5` gives it one.

## Terms used in this lesson: the places work is kept
<!-- bite: 9dc2ad73-108d-4dcb-babc-51e0aa6fe4f5 -->

5. **Current Folder**: The folder MATLAB is working in right now. Saved files kept here are found by name when you ask for them.
6. **Editor**: The pane where saved files are written and changed. Typing in the Command Window runs a line once; typing in the Editor keeps the lines for reuse.
7. **Figure window**: The window a plot command opens its drawing in. Nothing appears there until a plot command asks for it.
8. **ans**: The automatic variable. A bare expression with no name on the left stores its answer in `ans`, and the next bare expression overwrites it.

## Step 1: look at the five places before typing anything
<!-- bite: 9ef4977c-2cde-4533-8f63-bb3bed975915 -->

Open MATLAB — or Octave, where the same tour runs in its own desktop — and find each place by eye before you type: Command Window, Workspace, Current Folder, Editor, Figure window. The Figure window may not be visible yet, because no plot has asked for it; that absence is normal, not a fault.

**Done when** you can point at the Command Window and the Workspace without hunting, and say which of the five places a finished file would live in.

## Step 2: type the tour, one line at a time
<!-- bite: 16fcb26a-ff08-4244-b960-8f3a34d6ef47 -->

Type each line in the Command Window and press Enter. Predict the Workspace contents before the last line, then compare:

```matlab
x = 5
y = x*2
A = [1 2 3; 4 5 6];
```

The first line should display `x = 5`. The second should display `y = 10`. The third should display nothing at all, and Step 4 explains why. The Workspace should then list `x`, `y` and `A`, with `A` sized $2$ by $3$ — $2$ rows, $3$ columns, $6$ numbers in all.

**Done when** the Workspace shows the three names, and you can say which line displayed nothing and why you expected that.

## Step 3: Command Window now, saved file later
<!-- bite: 2ba7d139-e6aa-426c-985d-b4b4cae77ba2 -->

Everything typed so far ran once and can be retyped, but it is not kept as a repeatable piece of work. Closing MATLAB loses the Workspace contents, semicolons and all. The gain of typing live is speed — a guess costs one line. The loss is that nothing survives to rerun, which is why saved files get the next lesson and the tour becomes a script there.

**Done when** you can say, in one sentence each, what the Command Window is good for and what a saved file is good for that the Command Window is not.

## Seeing the desktop map
<!-- bite: beda9d14-24e4-4079-adf7-2faa7fe019c0 -->

The five places and what flows between them, drawn as a labelled schematic (modelled, not a screenshot of any particular MATLAB release):

![The MATLAB desktop map: the Command Window takes typed lines with a double-greater prompt and a trailing semicolon suppressing the echo, the Workspace lists x is 5 y is 10 A is 2 by 3 and ans is 21, the Current Folder holds saved m files found by name, the Editor edits the build_table script and double_row function, and plot commands open a Figure window](images/mt-desktop.svg)

## Step 4: the semicolon, and the automatic ans
<!-- bite: cb2681c8-13fa-48fa-9912-11652f29fc5b -->

A trailing semicolon suppresses the display, not the storing. The `A = [1 2 3; 4 5 6];` line still creates `A`; it simply does not print it back. Without the semicolon the command window would should-display the whole table every time, which is noise when a programme builds ten tables.

A bare expression does the opposite job: type `3*7` with nothing on the left, and the answer $21$ lands in `ans` and is displayed under that name. `ans` is a convenience for one-off checks, never a place to keep a result you still need next week, because the next bare expression overwrites it.

**Done when** you can explain why the `A` line printed nothing yet `A` is in the Workspace, and what `ans` holds after the bare `3*7`.

## Step 5: ask for help from inside the room
<!-- bite: e06f3572-f71f-434f-ba40-c178b818ce73 -->

Three help spellings cover most needs, shown as fragments to check on your own machine:

```matlab
help plot
doc plot
lookfor eigenvalue
```

`help` prints a short text summary in the Command Window. `doc` opens the fuller reference page. `lookfor` searches by keyword words — you name what you want to do, not the function that does it. None of the three was run on the authoring machine, so treat the wording of any answer as your machine's to give.

**Done when** you have run one spelling for a word you actually need — `plot` is a good first one — and can say which of the three you would use to find a function whose name you do not know.

## Worked example 1: the tour trace
<!-- bite: db783bd1-d364-4af3-b943-a9f9b4526393 -->

The tour from Step 2 and Step 4, traced one line at a time (modelled state, written-not-run):

| Typed line | Should display | Workspace afterwards |
|---|---|---|
| `x = 5` | `x = 5` | `x` holds $5$ |
| `y = x*2` | `y = 10` | adds `y` holding $10$ |
| `A = [1 2 3; 4 5 6];` | nothing | adds `A`, $2$ by $3$ |
| `3*7` | `ans = 21` | adds `ans` holding $21$ |

Four lines typed, three displays, four variables held. The echo column is `True, True, False, True` in the model — the semicolon is the only line that stores silently.

## Worked example 2: which place answers this job?
<!-- bite: e6ad3687-1ce2-4799-8d23-fb8baac394fd -->

Three jobs land on the desk. Decide each one by naming its place:

1. "What is `x` worth right now, and what else am I holding?" — **The Workspace.** It lists every live variable by name and size.
2. "Try `x*3` once and see." — **The Command Window.** One line, runs at once, nothing kept unless you name the result.
3. "Keep these lines so I can rerun them tomorrow." — **A saved file in the Current Folder**, written in the Editor. That is the next lesson's job, not this one's.

**Answer:** look in the Workspace, try in the Command Window, keep in a file.

## Worked example 3: clearing names is not clearing the window
<!-- bite: 62fac3fa-f832-4359-89ee-9bdc824380ba -->

Two clearing spellings, fragments to check on your own machine, with modelled effects on the tour's Workspace of $4$ variables (`x`, `y`, `A`, `ans`):

1. `clc` — clears the Command Window text. Modelled Workspace change: none, still $4$ variables.
2. `clear y` — removes the named variable `y`. Modelled Workspace afterwards: `x`, `A`, `ans` — $3$ variables.
3. `clear` with no name — removes every variable. Modelled Workspace afterwards: empty.

**Answer:** the window and the Workspace are different places, cleared by different spellings. One tidy-up never implies the other.

## The MATLAB in this lesson
<!-- bite: fd74da4d-a242-49c6-8afd-a1d27613d45e -->

1. **The `>>` prompt**: shown when the Command Window is ready for the next line. A line typed becomes a variable or a display, immediately.
2. **Trailing semicolon**: stores without displaying. It is the difference between building quietly and printing every intermediate table.
3. **`ans`**: the automatic variable created by a bare expression such as `3*7`, overwritten by the next bare expression.
4. **`help`, `doc`, `lookfor`**: three fragment spellings for asking from inside — short text, full page, and keyword search by job rather than by name.
5. **`clc` and `clear`**: fragments that clear the window text and the variables respectively. Neither touches saved files.

## Common pitfalls and traps
<!-- bite: ee4f5254-3cd3-41ec-be8c-d4ee84917fe9 -->

1. **Expecting typed work to survive closing.** The Workspace is live memory. Without a saved file, the tour must be retyped tomorrow.
2. **Reading a silent line as a failed line.** `A = [1 2 3; 4 5 6];` prints nothing because of the semicolon, yet `A` is stored. Check the Workspace before retyping.
3. **Keeping answers in `ans`.** The next bare expression overwrites it. Name anything you still need.
4. **Clearing the wrong place.** `clc` empties the window text only; `clear` empties variables; neither deletes files in the Current Folder.
5. **Treating help fragments as recorded output.** `help`, `doc` and `lookfor` are spellings for your machine to answer. No answer text is promised here.

## Check your understanding
<!-- bite: 03ed5441-ea03-483d-a230-5e7d4fb6df75 -->

Try each one before you open the answer.

1. <!-- q: mcq id="92d73b2d" -->
   You want to know every variable currently held, with sizes. Which place answers?

   - [ ] The Editor, because saved lines are kept there
   - [x] The Workspace, because it lists live variables by name and size
   - [ ] The Figure window, because plots are drawn there

   <details><summary>Answer</summary>

   The Workspace. It is the live list — after the tour it should show `x`, `y`, `A` and `ans`.

   </details>

2. <!-- q: exact id="cfe60a5c" -->
   The desktop places named in this lesson are the Command Window, Workspace, Current Folder, Editor and Figure window. How many is that?

   <details><summary>Answer</summary>

   $5$ places — and the Figure window only appears once a plot command asks for it.

   </details>

3. <!-- q: gap id="4b41aaa8" answers="Workspace" -->
   A bare expression stores its answer under the automatic name `ans`, while every named value being held lives in the ___.

   <details><summary>Answer</summary>

   The Workspace. `x`, `y` and `A` after the tour are all there by name; `ans` is only the one-off shortcut.

   </details>

4. <!-- q: mcq id="0d1e3c28" -->
   What does the trailing semicolon in `A = [1 2 3; 4 5 6];` change?

   - [ ] It stops `A` being stored at all
   - [x] It stores `A` without displaying it
   - [ ] It clears the Workspace after storing

   <details><summary>Answer</summary>

   It stores `A` silently. The value is in the Workspace either way; only the echo is suppressed.

   </details>

5. <!-- q: open id="13930584" -->
   Why is typing a tour in the Command Window not a substitute for saving a file, even if every line ran correctly?

   <details><summary>Answer</summary>

   Model answer: the Workspace is live memory, emptied when MATLAB closes, so the typed lines are gone unless saved as a file in the Current Folder. The Command Window is good for one-line tries; only a saved file reruns tomorrow.

   </details>

6. <!-- q: exact id="9eda1d91" -->
   `A` holds the table `[1 2 3; 4 5 6]`, which is $2$ rows by $3$ columns. How many numbers does it hold?

   <details><summary>Answer</summary>

   $6$ numbers — $2 \times 3$, listed in the Workspace under the size $2$ by $3$.

   </details>

## Check your understanding: worked problems
<!-- bite: 489ddf08-cf79-4b98-ad4f-5705625401bd -->

1. <!-- q: exact id="b5abe5a1" answer="21" -->
   On a machine where `x = 7` then `y = x*3` are typed without semicolons, what value should `y` hold and display?

   <details><summary>Answer</summary>

   $21$. $7 \times 3 = 21$ — the same modelled product as the tour's bare `3*7`, here stored under the name `y`.

   </details>

2. <!-- q: exact id="b5ec2c2d" answer="24" -->
   A bare expression `4*6` is typed with no name on the left. What value should `ans` hold afterwards?

   <details><summary>Answer</summary>

   $24$, under the automatic name `ans` — and the next bare expression would overwrite it.

   </details>

3. <!-- q: mcq id="5655d809" -->
   The Workspace holds `x`, `y`, `A` and `ans` — $4$ variables. `clear y` is typed. What should the Workspace hold now?

   - [ ] Nothing — clearing one name empties all
   - [x] `x`, `A` and `ans` — $3$ variables
   - [ ] `x`, `y`, `A`, `ans` plus a cleared copy of `y`

   <details><summary>Answer</summary>

   $3$ variables. `clear y` removes only the named variable; `clc` would have cleared the window text instead and left all $4$.

   </details>

4. <!-- q: open id="3040ca8a" -->
   You need a function that shifts a curve sideways but do not know its name. Which help spelling fits, and what is it given?

   <details><summary>Answer</summary>

   Model answer: `lookfor`, given keyword words describing the job rather than a function name. `help` and `doc` both need a name you already know.

   </details>

## Practice — independent task
<!-- bite: 30e25424-4bc9-48fb-80a1-9122abadbf93 -->

1. In `mtable/` on your own machine — or on paper first, if no MATLAB or Octave is at hand — write your predicted Workspace contents after each tour line, including which lines should display nothing.
2. Then run the tour where you can, compare, and record the help spelling you chose in Step 5 with the exact first line your machine printed.

**Done when** your predictions name the $4$ held variables (`x`, `y`, `A`, `ans`) with the silent semicolon line explained, and you can point at all $5$ desktop places on your own machine — or write down plainly that no MATLAB or Octave is available to you yet.

## Tradeoffs, limits and extensions
<!-- bite: a0e42bfe-dc35-4a3a-8b8f-cfdfbc3f4df8 -->

Typing live buys speed and costs keeping: a one-line try is instant, and the shared Workspace makes every earlier value available to every later line — convenient, and exactly why stray variables from an old try can silently change a new result. Saved files, next lesson, trade that immediacy for reruns. Help fragments are deliberately unpinned here: wording differs by release, so the record that counts is the one your own machine printed, kept beside your predictions.

## Before moving on
<!-- bite: 7b0a763f-729a-455e-956e-8b54ca3d9262 -->

The five places are named, the tour typing is traced, a semicolon stores silently, `ans` is understood as the one-off shelf, and help is three fragments away. What none of that does is keep the lines: close MATLAB and the tour is gone.

**Next:** [[languages/11-matlab/02-m-files|02 — M-Files]] — because saved script and function files are how typed lines become work that reruns in the Current Folder.

## Related
<!-- bite: 1f4d8806-fda6-467e-a364-4ef7411659d1 -->

- [[languages/11-matlab/00-introduction|00 — Introduction to MATLAB]] — what MATLAB is for, before any typing
- [[languages/11-matlab/index|MATLAB]] — the subject page, with the route through all seven lessons

## About this lesson
<!-- bite: 89d30085-fdec-467f-b84d-ae5f2785cc72 -->

- **Not run yet:** no MATLAB and no Octave exist on the authoring machine (one bounded recheck: `which matlab octave` found nothing; `/usr/local/MATLAB` and `/opt/matlab*` do not exist; nothing was installed or downloaded), and numpy is absent, so the tour above is what it should display, modelled in pure Python in `scripts/diagrams/matlab_course.py` — workspace `x` $5$, `y` $10$, `A` $2$ by $3$, `ans` $21$, echoes on, on, off, on; $5$ panes; $3$ help fragments — asserted there before drawing, not observed MATLAB behaviour. Desktop layout details beyond the named places, and all help wording, are labelled fragments. A LIVE-style queue entry for this subject puts the first real MATLAB or Octave run of the tour first among lessons 01–04's risks.
- **Level:** Beginner. Lesson 01 of [[languages/11-matlab/index|MATLAB]]: the desktop, the Command Window and the Workspace, with variables and help.
- **Sources:** planned from the SSG 340 (Technical Computing Laboratory) outline in the [[old-unilag-systems-engineering/index|Old UNILAG Systems Engineering]] course guide.
