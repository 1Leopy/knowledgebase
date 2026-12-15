---
id: 1cda7c39-ffb0-4323-895e-1e90b5ba51c3
---

# Introduction to Building a Server in C

**A C backend is a web server written in C, and this subject is the version with no framework at all.** You build almost everything yourself — accepting connections, reading requests, sending responses. This introduction explains why you would do that deliberately. This lesson installs nothing; its job is to say what this subject is about, what you will be learning, and what comes next.

## Before you start
<!-- bite: 421360db-3b20-4d75-bfcd-9c7a79d2cf7b -->

You need the host language and a basic backend picture, and no new software for this lesson:

- Enough [[languages/04-c/index|the C course]] to follow C code without the language becoming the puzzle.
- A sense of what a backend does from [[backend/index|the backend course]]: storing data, applying rules, answering requests. Part 1 revisits those jobs in this subject's terms.

After this lesson you will be able to say what building a server in C yourself is for, name the planned route below, say what the subject plans to build, and say what to ready before 001. That lesson — still a stub, its description taken from the index — will cover the C toolchain, an editor and curl, the planned project, and Docker with the PostgreSQL image, each with a check that it works.

## Think of it like this
<!-- bite: a5792dc5-597c-4fd4-8087-0a26d3d5f6e5 -->

Think of wiring a house's plumbing and lights yourself instead of moving into a finished home. You run pipes, fit switches, and learn where every wire goes because your hands put it there. Afterwards, a tap in any other house makes more sense.

The analogy stops at the toolbox. A C server is a program, not a house, and its pipes carry requests and responses. It only supports the index's point: building nearly everything yourself is rarely sensible, but reveals hidden framework work.

## What building it yourself is
<!-- bite: 29d0d7ff-0e63-4d79-8fd5-337b88fd8e64 -->

The index says this is rarely the right choice for a normal app, and valuable precisely for that reason: building one shows what every other framework does for you. C has no runtime here, so how the server juggles many connections — its concurrency model — is whatever you build: a process or thread per connection, a thread pool, or a single-threaded event loop that checks what needs attention, deals with it, and goes round again.

The index adds that other runtimes rest on loops like these, so writing one should make systems you use afterwards less mysterious, and show why blocking — sitting waiting instead of moving on — inside a handler is catastrophic.

## What you'll learn in this subject
<!-- bite: d336e8fb-2ad9-428f-af93-a5411c28fae1 -->

The subject index lays out a planned route, and most stops there are still marked as still to write, so read this as a map rather than a promise that each lesson is finished:

Getting set up first, then Part 1, the core backend: its opening topic, routing, middleware, structuring the app, wiring dependencies, checking input, shaping errors, storing data, and transactions. Part 2, designing the API properly: listing records, indexes, versioning, and documentation. Part 3, who can do what: proving who a caller is, deciding what they may do, guarding the app, safe repeated calls, and testing. Part 4, what real products need: payments, background jobs, caching, short links, and live updates. Part 5, other ways to talk. Part 6, more than one service. Part 7, production: observing the running system, load testing, configuration, and deployment.

Across that route the index plans one growing build: a food-ordering API, called Mama Put in the lesson list, with a well-designed REST interface, payments and webhooks, background jobs, a live kitchen screen, and a second service for notifications, then testing, observing and deploying it. REST is a style for designing web addresses and requests. That build is the plan the stubs describe — this introduction does not claim it already exists.

## Check your understanding
<!-- bite: 387d2c33-6be9-4b0e-a3f3-dc5d7dd799a7 -->

Try each one before you open the answer.

1. <!-- q: mcq id="f5a0b414" -->
   Why, according to the index, build a server in C with no framework?

   - [x] It shows what every other framework is doing for you
   - [ ] It is usually fastest for a normal app
   - [ ] C removes the need for a database

   <details><summary>Answer</summary>

   It shows what every other framework is doing for you. That is this introduction's own claim, in the words used above.

   </details>

2. <!-- q: gap id="65c236ed" answers="everything" -->
   Here there is no framework at all, so you build almost ___ yourself.

   <details><summary>Answer</summary>

   everything. The blank is filled from the description given in this lesson.

   </details>

3. <!-- q: open id="e5051138" -->
   In your own words, why is the concurrency model described as whatever you build?

   <details><summary>Answer</summary>

   C provides no built-in runtime to decide how connections are handled, so the programmer chooses and builds the approach — threads, a thread pool, or an event loop — instead of inheriting one.

   </details>

## Before moving on
<!-- bite: a28b1577-22a2-43d7-8df7-f260c0587c5f -->

**Done when** you can describe building a server in C yourself in your own words, name the planned route, and say what the subject plans to build.

**Next:** [[backend/frameworks/c-sockets/01-getting-set-up/001-installing-and-setting-up-c-sockets|001 — Installing and Setting Up C]], the plan until that lesson is written — read its index description as the plan, not a walkthrough.

## Related
<!-- bite: 169bee4b-2b88-4048-84c7-62501656fe0b -->

- [[backend/frameworks/index|All frameworks]]
- [[backend/frameworks/c-sockets/01-getting-set-up/001-installing-and-setting-up-c-sockets|001 — Installing and Setting Up C]]

## About this lesson
<!-- bite: f243e86d-a60c-4b76-8bf4-76838e277384 -->

**Level:** introductory orientation, assuming the host language and a basic backend picture. **Covers:** what building a server in C yourself is and the planned route only — no installs, commands or code. **Sources:** the [[backend/frameworks/c-sockets/index|subject index]] and its 001 stub. Where lessons are still to write, this lesson says so.
