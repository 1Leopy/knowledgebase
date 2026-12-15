---
id: f3de1b76-fff8-4636-badb-7f29f8ace8d3
---

# Introduction to civetweb

**civetweb is a tiny web server for C that you add as one header and one source file.** That smallness is its purpose: a device or desktop app needing a small web page or API, where a larger server would be too much. Orientation here, setup next. This lesson installs nothing; its job is to say what this subject is about, what you will be learning, and what comes next.

## Before you start
<!-- bite: 6ff6f68c-b3a8-433e-b784-570b7f05d72e -->

You need the host language and a basic backend picture, and no new software for this lesson:

- Enough [[languages/04-c/index|the C course]] to follow C code without the language becoming the puzzle.
- A sense of what a backend does from [[backend/index|the backend course]]: storing data, applying rules, answering requests. Part 1 revisits those jobs in this subject's terms.

After this lesson you will be able to say what civetweb is for, name the planned route below, say what the subject plans to build, and say what to ready before 001. That lesson — still a stub, its description taken from the index — will cover the C toolchain, an editor and curl, the planned project, and Docker with the PostgreSQL image, each with a check that it works.

## Think of it like this
<!-- bite: 40341965-9042-4ec4-b800-8f2a2813f912 -->

Think of a small appliance you screw into an existing machine to give it one new ability, such as showing a status page. It arrives compact, comes with clear fitting instructions, and does its one job without taking over the whole machine.

The analogy stops at the fitting. civetweb is software inside your program, not hardware, and embedding it small does not settle how your own routes or rules are designed. It only carries the index's claim: one header, one source file, small on purpose.

## What civetweb is
<!-- bite: ed881638-985f-4ae3-98c6-be5339536742 -->

The index places civetweb where embedding matters. It is what you reach for when a device or desktop app needs a small web page or API, and it is common in firmware — the built-in software inside a device. Adding it means including one header file (the file other code reads to know what is available) and one source file (the file holding the implementation), rather than adopting a large framework around your whole program.

Tiny is therefore a design statement, not a missing feature list. The subject still plans the same growing backend route as the other frameworks, which is a different scale from the embedded uses the index describes — keep both pictures in mind as you read it.

## What you'll learn in this subject
<!-- bite: a85295d8-4c34-4378-95b4-f9ff694f5461 -->

The subject index lays out a planned route, and most stops there are still marked as still to write, so read this as a map rather than a promise that each lesson is finished:

Getting set up first, then Part 1, the core backend: its opening topic, routing, middleware, structuring the app, wiring dependencies, checking input, shaping errors, storing data, and transactions. Part 2, designing the API properly: listing records, indexes, versioning, and documentation. Part 3, who can do what: proving who a caller is, deciding what they may do, guarding the app, safe repeated calls, and testing. Part 4, what real products need: payments, background jobs, caching, short links, and live updates. Part 5, other ways to talk. Part 6, more than one service. Part 7, production: observing the running system, load testing, configuration, and deployment.

Across that route the index plans one growing build: a food-ordering API, called Mama Put in the lesson list, with a well-designed REST interface, payments and webhooks, background jobs, a live kitchen screen, and a second service for notifications, then testing, observing and deploying it. REST is a style for designing web addresses and requests. That build is the plan the stubs describe — this introduction does not claim it already exists.

## Check your understanding
<!-- bite: 0dca4906-77a4-439d-8292-a34274c2dc9a -->

Try each one before you open the answer.

1. <!-- q: mcq id="0b52d724" -->
   How does the index say civetweb is added?

   - [x] As one header file and one source file
   - [ ] As a whole new programming language
   - [ ] Only by replacing the device firmware

   <details><summary>Answer</summary>

   As one header file and one source file. That is this introduction's own claim, in the words used above.

   </details>

2. <!-- q: gap id="05e0c6e1" answers="firmware" -->
   civetweb is common in ___, the built-in software inside a device.

   <details><summary>Answer</summary>

   firmware. The blank is filled from the description given in this lesson.

   </details>

3. <!-- q: open id="084a6049" -->
   In your own words, when is civetweb the right reach, in the index's telling?

   <details><summary>Answer</summary>

   When a device or desktop app needs a small web page or API and a tiny embedded server fits better than a larger framework. Its one-header, one-source-file shape is the point.

   </details>

## Before moving on
<!-- bite: 87276b04-2bfe-4776-99aa-f55162a2a485 -->

**Done when** you can describe civetweb in your own words, name the planned route, and say what the subject plans to build.

**Next:** [[backend/frameworks/civetweb/01-getting-set-up/001-installing-and-setting-up-civetweb|001 — Installing and Setting Up civetweb]], the plan until that lesson is written — read its index description as the plan, not a walkthrough.

## Related
<!-- bite: af4089bc-95bd-4d2d-a56b-2a45d3f36dc9 -->

- [[backend/frameworks/index|All frameworks]]
- [[backend/frameworks/civetweb/01-getting-set-up/001-installing-and-setting-up-civetweb|001 — Installing and Setting Up civetweb]]

## About this lesson
<!-- bite: 245dd16b-b16d-4bf5-a625-2e3c6ebe8e13 -->

**Level:** introductory orientation, assuming the host language and a basic backend picture. **Covers:** what civetweb is and the planned route only — no installs, commands or code. **Sources:** the [[backend/frameworks/civetweb/index|subject index]] and its 001 stub. Where lessons are still to write, this lesson says so.
