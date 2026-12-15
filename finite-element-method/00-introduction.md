---
id: a4bd2757-72fe-4b44-8c52-2146fa08faab
---

# Introduction to Finite Element Method

The finite element method is solving for the stresses, movements or temperatures in a complex part by splitting it into many small simple pieces and solving them together. This introduction orients you to that idea and to the planned route, while being clear that the lessons themselves are still to be written.

## Before you start
<!-- bite: 585fbe7e-1051-4129-bc32-865c5cee5b5c -->

This introduction is the first item in the subject, so no earlier lesson here is needed before it. The preparation is modest: be comfortable with understanding a complicated shape part by part, and following steps in order. If you have spent time with [[continuum-mechanics/index|Continuum Mechanics]], that neighbour subject may help, but it is not required here.

After this lesson you will be able to:

- say what the finite element method does, in one plain sentence;
- name the small pieces and joining points the planned opening introduces;
- describe the planned order, from simple elements to larger, time-varying and heated problems;
- state honestly that the lessons after this introduction are stubs for now.

Read this introduction first, then stop and try the check near the end before moving on.

## Think of it like this
<!-- bite: 770fabfe-cbae-4342-a758-3f35a1db108e -->

Think of a mosaic on a wall. Viewed from across the room it looks like one smooth picture, but up close it is many small tiles, each simple, joined edge to edge. You understand the whole picture better by looking at the tiles and how they meet than by staring at the surface as if it were seamless.

Where the analogy stops working is that tiles in a mosaic mostly sit still, while the pieces in this method must be solved together so that movements, stresses or temperatures agree where they join. The joining is the work, not just the cutting. This subject is planned to teach that joining step by step, starting with the simplest elements.

## What the finite element method is
<!-- bite: 613fef0a-6c76-4109-a65f-5a0ab0522d91 -->

The subject index defines the method as solving for stresses, movements or temperatures in a complex part by splitting it into many small simple pieces and solving them together. Three kinds of answer are named there — stresses, movements and temperatures — and the planned route visits each kind.

The planned opening introduces elements, nodes, the stiffness matrix and the steps of every analysis. Elements are the small pieces and nodes are where they join. Truss and beam elements follow, each with its stiffness matrix. Later lessons assemble larger structures under steady loads, recast time-varying problems as systems of ordinary differential equations, study vibration, and take up temperature fields. A final planned lesson is titled with a named analysis programme; this introduction claims nothing about it beyond the index line.

This introduction does not say which problems the method suits best, because the index does not. It claims only that the subject is planned around splitting a complex part and solving the pieces together.

## What you'll learn in this subject
<!-- bite: 2db66052-68cd-466e-b6cc-b91d933a1974 -->

The planned route has nine lessons after this introduction, and at the time of writing each one is a stub marked Coming soon. Read the list as a map of intent, not as finished teaching. Simple elements come before assembled structures, and steady problems before time-varying ones.

1. **What the Finite Element Method Is** (planned) — elements, nodes, the stiffness matrix and the steps of every analysis.
2. **Truss Elements** (planned) — the bar element and solving a truss by hand.
3. **Beam Elements** (planned) — the beam element and its stiffness matrix.
4. **Rigid Elements in an Elastic Environment** (planned) — modelling stiff parts joined to flexible ones.
5. **Static Analysis of Complex Structures** (planned) — assembling and solving a large structure under steady loads.
6. **Systems of ODEs in a Finite Element Formulation** (planned) — how time-varying problems become a system of ordinary differential equations.
7. **Dynamic Analysis of Complex Structures** (planned) — vibration, natural frequencies and response over time.
8. **Finite Element Analysis of Heat Transfer** (planned) — temperature fields by finite elements.
9. **NASTRAN** (planned) — setting up and running an analysis in the programme named in that title.

Done properly, that route takes you from the steps of every analysis, through simple elements solved by hand, to large, moving and heated problems. Until the stubs are written, treat each step as a planned destination rather than a lesson you can study today.

## Check your understanding
<!-- bite: 03581859-a615-417d-9a9e-52a399abb3ff -->

Try each one before you open the answer.

1. <!-- q: mcq id="1a02a729" -->
   An engineer splits a complex part into many small simple pieces, solves them together, and reads off stresses, movements or temperatures. Which method is described?

   - [x] The finite element method, because it solves the pieces of a complex part together
   - [ ] Time study, because it times a job
   - [ ] Forecasting, because it predicts future demand

   <details><summary>Answer</summary>

   The finite element method. The index definition is splitting a complex part into small pieces and solving them together.

   </details>

2. <!-- q: gap id="f11a5dd3" answers="nodes" -->
   In the planned opening lesson, the small pieces are elements and the points where they join are named ___.

   <details><summary>Answer</summary>

   Nodes. The opening lesson is planned around elements, nodes, the stiffness matrix and the steps of every analysis.

   </details>

3. <!-- q: open id="19bbe730" -->
   In your own words, why must a reader treat the nine-lesson route as a plan rather than as finished teaching they can start today?

   <details><summary>Answer</summary>

   Model answer: every lesson after this introduction is currently a stub marked Coming soon. The index gives the intended order and topics, planned from a course outline, but the lessons have not been written yet. This introduction also claims nothing about the named programme in the final title beyond the index line.

   </details>

## Before moving on
<!-- bite: c1a699a9-284e-4eb9-8729-6ef7f6e7add3 -->

Done when you can summarise, in your own words, what the method does, name the nine planned steps in order, and state honestly that those lessons are stubs for now rather than finished material.

**Next:** [[finite-element-method/01-what-the-finite-element-method-is|01 — What the Finite Element Method Is]] — because elements, nodes, the stiffness matrix and the steps of every analysis are the planned starting point before any element type, even though that lesson is presently a stub showing the intent.

## Related
<!-- bite: b229335d-5b7d-4389-8aff-8685d71bf462 -->

- [[finite-element-method/index|Finite Element Method]] — the subject map with the planned route.
- [[finite-element-method/01-what-the-finite-element-method-is|01 — What the Finite Element Method Is]] — the first planned lesson after this introduction.

## About this lesson
<!-- bite: c09f43f3-3c86-45af-a31f-67800564af96 -->

**Level:** Beginner orientation. **Covers:** what the finite element method is, the planned nine-lesson route and its stub status, and what to read first. It teaches no first topic, solves nothing and sets up no programme. **Sources:** the Finite Element Method subject index, planned on 2026-12-05 from the SSG 533 outline in the [[old-unilag-systems-engineering/index|Old UNILAG Systems Engineering]] course guide, and lesson 01 in this subject. Orientation only; the route is planned.
