---
id: c394c972-b83b-42a1-aee5-30e5b80a1e12
---

# Introduction to Chi

**Chi is a small router for Go that adds route groups and shared middleware to the standard library, and changes nothing else.** This subject builds a backend the Chi way: orientation here, setup next, then the planned route below. This lesson installs nothing; its job is to say what this subject is about, what you will be learning, and what comes next.

## Before you start
<!-- bite: d82eca3f-f698-47ad-bd92-d3a738196071 -->

You need the host language and a basic backend picture, and no new software for this lesson:

- Enough [[languages/02-go/index|the Go course]] to follow Go code without the language becoming the puzzle.
- A sense of what a backend does from [[backend/index|the backend course]]: storing data, applying rules, answering requests. Part 1 revisits those jobs in this subject's terms.

After this lesson you will be able to say what Chi is for, name the planned route below, say what the subject plans to build, and say what to ready before 001. That lesson — still a stub, its description taken from the index — will cover the Go toolchain, an editor and curl, the planned project, and Docker with the PostgreSQL image, each with a check that it works.

## Think of it like this
<!-- bite: 64c1ff59-6b64-44b8-8bae-09144fbfa710 -->

Think of adding labelled signposts and rope barriers inside a building you already own. Signs show visitors which corridor leads where, and a barrier at one doorway can check everyone passing through it. The building's rooms and doors stay exactly as they were.

The analogy stops at the walls. Chi does not rebuild your server, store your data or write your handlers; it only directs requests and shares steps between routes. That smallness is the claim, and also the limit.

## What Chi is
<!-- bite: 02657582-8f13-4134-9df2-6636d3c42de8 -->

A router is the part that looks at a request's address and sends it to the right code. The index stresses how small Chi's change is: its handlers and middleware are ordinary `net/http` types — Go's standard web types — so you can add Chi to a standard-library server, or take it out again, without rewriting a single handler. Shared middleware, for example a check every route in a group needs, can then be attached to a group once.

That restraint is the subject's point. You choose Chi for grouping and sharing, while the rest of your server keeps the shape Go already gave it. The index presents Gin, not Chi, as the batteries-included alternative in Go.

## What you'll learn in this subject
<!-- bite: d05a2c15-9109-4eac-9ba1-75db843e93c6 -->

The subject index lays out a planned route, and most stops there are still marked as still to write, so read this as a map rather than a promise that each lesson is finished:

Getting set up first, then Part 1, the core backend: its opening topic, routing, middleware, structuring the app, wiring dependencies, checking input, shaping errors, storing data, and transactions. Part 2, designing the API properly: listing records, indexes, versioning, and documentation. Part 3, who can do what: proving who a caller is, deciding what they may do, guarding the app, safe repeated calls, and testing. Part 4, what real products need: payments, background jobs, caching, short links, and live updates. Part 5, other ways to talk. Part 6, more than one service. Part 7, production: observing the running system, load testing, configuration, and deployment.

Across that route the index plans one growing build: a food-ordering API, called Mama Put in the lesson list, with a well-designed REST interface, payments and webhooks, background jobs, a live kitchen screen, and a second service for notifications, then testing, observing and deploying it. REST is a style for designing web addresses and requests. That build is the plan the stubs describe — this introduction does not claim it already exists.

## Check your understanding
<!-- bite: 35a69ec6-00ca-41a7-bb54-82008e851167 -->

Try each one before you open the answer.

1. <!-- q: mcq id="0bc96eda" -->
   What does the index say you can do without rewriting a handler?

   - [x] Add Chi to a standard-library server, or take it out again
   - [ ] Replace Go with another language
   - [ ] Delete every route group

   <details><summary>Answer</summary>

   Add Chi to a standard-library server, or take it out again. That is this introduction's own claim, in the words used above.

   </details>

2. <!-- q: gap id="78d33eba" answers="middleware" -->
   Chi adds route groups and shared ___ to the standard library, and changes nothing else.

   <details><summary>Answer</summary>

   middleware. The blank is filled from the description given in this lesson.

   </details>

3. <!-- q: open id="88d66a0d" -->
   In your own words, what is Chi for, and what is it deliberately not doing?

   <details><summary>Answer</summary>

   Chi organises requests into route groups and lets middleware be shared across a group, using ordinary standard web types. It deliberately changes nothing else, so handlers keep working if Chi is removed.

   </details>

## Before moving on
<!-- bite: 89ffa03e-0794-4f97-8dca-2018b8813bba -->

**Done when** you can describe Chi in your own words, name the planned route, and say what the subject plans to build.

**Next:** [[backend/frameworks/chi/01-getting-set-up/001-installing-and-setting-up-chi|001 — Installing and Setting Up Chi]], the plan until that lesson is written — read its index description as the plan, not a walkthrough.

## Related
<!-- bite: 05f27bfb-f7a5-4165-a194-9054604edda7 -->

- [[backend/frameworks/index|All frameworks]]
- [[backend/frameworks/chi/01-getting-set-up/001-installing-and-setting-up-chi|001 — Installing and Setting Up Chi]]

## About this lesson
<!-- bite: ed803156-025c-42c1-8525-11b00a37da70 -->

**Level:** introductory orientation, assuming the host language and a basic backend picture. **Covers:** what Chi is and the planned route only — no installs, commands or code. **Sources:** the [[backend/frameworks/chi/index|subject index]] and its 001 stub. Where lessons are still to write, this lesson says so.
