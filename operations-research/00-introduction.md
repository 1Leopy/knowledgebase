---
id: 98115231-0c5a-4fc0-b9c7-dd305a9f78d2
---

# Introduction to Operations Research

Operations research is using mathematics to choose the best available decision when money, time, people or materials are limited.

## Before you start
<!-- bite: 5e6bde74-2b4b-46f8-b17e-da6fdd1c04fe -->

This orientation needs nothing beyond ordinary decision-making. For the lessons that follow, the subject index asks for school algebra, some basic probability, and enough experience to run a script. The [[mathematics/index|Mathematics]] index is the route to the algebra and probability underneath, and [[languages/06-python/index|Python]] is the programming route named for running work later.

After this introduction you will be able to:

1. say, in your own words, what kind of problem operations research deals with;
2. describe the route through the subject without mistaking this orientation for the first lesson;
3. name which later lessons are still stubs, so you do not plan around material that is not written yet.

## Think of it like this
<!-- bite: cf5f7d51-11c6-4fb8-b4c0-f1ca22efb30d -->

Think of planning a journey with a fixed amount of money and a fixed number of hours. You must choose what to do, in what order, and what to leave out. Writing those choices and limits down makes it easier to compare whole plans instead of guessing one step at a time.

**Where the analogy stops working.** A journey can often be rearranged by looking at a short list of options. Operations research problems may have thousands of interacting choices, limits that change together, and uncertain outcomes. The point of the subject is to describe such a decision carefully enough that a method, rather than a quick impression, can find a good or best choice.

## What operations research is
<!-- bite: a111e6ef-fb9f-43d2-a0c0-cb0b93663d28 -->

The subject index puts the idea plainly: work out the best decision under limited resources. The recurring shape is a choice to describe, a goal to judge that choice by, and limits that the choice must respect. Naming those parts in words, with units, comes before any solver or formula; most later lessons are different ways of handling different shapes of choice, limit and uncertainty.

This introduction is subject orientation only. It does not teach the first lesson's topic, which is what operations research is. The first lesson introduces the field and its project steps; this page merely places that lesson at the start of the route and shows where the rest of the subject goes.

## What you'll learn in this subject
<!-- bite: fc26f871-ce18-4299-b89d-2d53a53c82c9 -->

The route in the index begins with **What Operations Research Is**, then builds linear programming in order through **Formulating Linear Programs**, **The Geometry of Linear Programs**, **The Simplex Method**, and **Duality and Sensitivity**.

After that core, the index groups other kinds of decision: **Network Models**, **Integer Programming**, **Dynamic Programming**, **Nonlinear Optimisation**, **Heuristics and Metaheuristics**. The uncertainty group then covers **Decision Analysis and Game Theory**, **Queueing Theory**, **Inventory Models**, and **Simulation**.

Five titles in the current index are marked as coming soon and are stubs at present: **Direct Search and the Complex Method**, **Separable Programming**, **SUMT**, **The Analytic Hierarchy Process**, and **Decision Support Systems**. They are named here only so the map is honest. Plan your study around the written lessons; treat those five as planned, not available. The index also lists a projects page for hands-on work after the route.

## Check your understanding
<!-- bite: c1277dee-ed42-4506-9e2e-6585d4eba124 -->

Try each one before you open the answer.

1. <!-- q: mcq id="bb60175c" -->
   Which sentence best describes operations research as this subject presents it?

   - [x] Using mathematics to make the best decision when resources are limited
   - [ ] Guessing quickly and defending the guess afterwards
   - [ ] Replacing every decision maker with a computer program
   - [ ] Keeping a record of decisions after they have been made

   <details><summary>Answer</summary>

   The first sentence. The subject is about modelling a decision — what is to be chosen, what goal it is judged by, and what limits it must obey — so a method can find a good or best choice.

   </details>

2. <!-- q: open id="c3c32266" -->
   In your own words, what three parts does a decision need before mathematics can help with it?

   <details><summary>Answer</summary>

   Model answer: what is being decided, how a finished choice will be scored, and what limits that choice must not break. In the subject's words these are the decision variables, the objective, and the constraints.

   </details>

3. <!-- q: gap id="19bbf8a1" answers="variables;constraints|limits" -->
   A solvable model needs decision ___, an objective to judge the result by, and ___ that the choice must obey.

   <details><summary>Answer</summary>

   Decision variables and constraints. The blanks name the first and third parts of the model; the objective is the scored goal between them.

   </details>

## Before moving on
<!-- bite: 98bd6a3b-f3fb-4e50-8d17-06db55aa4a83 -->

Done when you can summarise this subject in your own words as decision-making with limited resources, name the broad route from linear programming to uncertainty, and say which five listed lessons are not written yet.

**Next:** [[operations-research/01-what-operations-research-is|What Operations Research Is]]. That lesson begins the subject proper; this introduction only pointed at the door.

## Related
<!-- bite: 318dd726-add3-47e2-a36c-92bfb19ff067 -->

- [[operations-research/index|Operations Research index]]
- [[operations-research/01-what-operations-research-is|What Operations Research Is]]

## About this lesson
<!-- bite: 007242d0-afc7-4646-8714-c45e53582f55 -->

**Level:** introductory orientation. **Covers:** what this subject is about and the route through it, taken from the subject index and the first lesson's title and opening. It teaches no first topic and contains no worked lesson material.

**Sources:** the subject index, including its list of coming-soon stubs and its statement of prerequisites, and the first lesson in the subject. The first lesson notes that it was assembled from standard textbooks and solver documentation.
