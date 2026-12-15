---
id: 1e3a819f-4022-4afa-9c8d-0bbf4a34c0eb
---

# Introduction to Ulfius

Ulfius is a C framework for building REST APIs, built on top of libmicrohttpd.

## Before you start
<!-- bite: c8d701e0-4cbf-4a19-9a46-b8b54003b63e -->

This subject lives in C: the index links [[languages/04-c/index|the C course]]. Read this introduction from that course, not instead of it. Nothing needs installing to read it.

Lesson 001 is still to write; when it arrives it will cover the toolchain, editor and curl, the Mama Put project, and the PostgreSQL image, each checked. Until then, this lesson is the map.

One caution travels with every C subject here: before shipping any C server, read the sockets subject's lesson on parsing HTTP safely. A warning for later, not a gate for this introduction.

After this introduction you will be able to:

1. Say in your own words what Ulfius is and what it sits on.
2. Name the parts it adds over its underlying library.
3. Explain why the index calls it the closest thing C has to a normal REST framework.
4. Describe the planned route, and name the next step, 001.

## Think of it like this
<!-- bite: 03d2a3e0-010c-4834-b30e-9f5ed818f3bf -->

Think of libmicrohttpd as an empty shop unit with a serving hatch in the wall: someone arrives, a bell rings, and you step to the hatch. Useful, but the unit is bare. Ulfius is the shopfitting that goes into that unit — labelled doors for each kind of customer, a counter form for orders written in JSON, and a chain of helpers who pass each customer along until the right door.

The fitters never touch the walls. Ulfius is built on top of libmicrohttpd, so the hatch and the bell underneath are still the library's; what changes is everything a customer meets above the counter.

Where the analogy stops: fittings do not serve anyone by themselves. Routes, JSON handling and the callback chain are still code you write and wire. The fitting makes the unit feel normal; it does not run the shop.

## What Ulfius is
<!-- bite: 219670d9-7061-4f3a-8e8e-9871d2b607c7 -->

The subject index calls Ulfius a C framework for building REST APIs, built on top of libmicrohttpd. Its reason to exist is a gap: the library underneath adds an HTTP server to a C program and calls one callback per request, and leaves the rest to you. Ulfius adds the parts that library leaves out — routes with path parameters, JSON, and a chain of callbacks that works like middleware.

That is why the index claims Ulfius is the closest thing C has to a normal REST framework: named route parameters, JSON data, and a chain each request passes through — the usual REST shape, brought to C.

When is Ulfius chosen, then? When the backend is in C, the work is a REST API, and you want those normal framework parts present rather than assembling every one yourself around a bare server library. If the underlying library's smallness is exactly what you want, the neighbouring libmicrohttpd subject is that smaller starting point — Ulfius is the fuller one built over it.

## What you'll learn in this subject
<!-- bite: 6e7fb810-9151-435f-b82c-2e4401e5332c -->

The index lays out one long build — a food-ordering API, built step by step the Ulfius way, in the same order as every framework subject. Each planned lesson ends with the project so far and explains the C it used.

Read this route as a plan: 001 and most stops after it are still to write. Only the titles are fixed so far.

- **Getting set up** — 001 (still to write): toolchain, editor and curl, the Mama Put project, and the PostgreSQL image, each checked.
- **Part 1: the core backend** — Ulfius itself, routing, middleware, structuring a Ulfius app, validation, errors, data.
- **Part 2: designing the API properly** — listing and filtering, indexes, versioning, API documentation.
- **Part 3: who can do what** — authentication, authorisation, security, idempotency, testing.
- **Part 4: what real products need** — payments and webhooks, background jobs, caching, short links, real-time.
- **Part 5: other ways to talk** — GraphQL, a second service over gRPC and events, a server for AI assistants.
- **Part 6: more than one service** — splitting services, brokers, safe service-to-service calling, gateway, sagas, CQRS.
- **Part 7: production** — observability, profiling, load testing, production configuration, scaling, deployment.

## Check your understanding
<!-- bite: 7fafa619-059d-4652-b98d-7fc993af1656 -->

Try each one before you open the answer.

1. <!-- q: mcq id="4fe25c76" -->
   What does Ulfius sit on top of, and why does that matter for what it adds?

   - [x] libmicrohttpd, which adds the HTTP server but leaves routes, JSON and the callback chain to be added
   - [ ] Nothing; it replaces the need for any HTTP server at all
   - [ ] A database, which supplies the routes and request handling
   - [ ] The C language itself, with no library underneath

   <details><summary>Answer</summary>

   libmicrohttpd, which calls your callback per request. Ulfius adds routes, JSON and the callback chain on top.

   </details>

2. <!-- q: gap id="c5f93e9f" answers="REST" -->
   Ulfius is a C framework for building ___ APIs, with routes and JSON added over its library.

   <details><summary>Answer</summary>

   REST — the index's "closest thing C has to a normal REST framework".

   </details>

3. <!-- q: open id="841f1e6a" -->
   In your own words: why would a C programmer choose Ulfius over starting from the bare library underneath it?

   <details><summary>Answer</summary>

   The normal REST parts are already there: routes with path parameters, JSON, and a middleware-style chain — the parts libmicrohttpd leaves out.

   </details>

## Before moving on
<!-- bite: d76fdb9c-03d0-4c80-b892-82a7a521cdb2 -->

**Done when** you can summarise this introduction in your own words: what Ulfius is, the library underneath it, the parts it adds, and that the subject route is a plan whose lessons are still to write.

**Next:** [[backend/frameworks/ulfius/01-getting-set-up/001-installing-and-setting-up-ulfius|001 — Installing and Setting Up Ulfius]]. That lesson is still to write; when it arrives it will cover the toolchain, the project and the database image, each with a check that it works.

## Related
<!-- bite: 41996418-42e3-42bd-9b10-8cca924ef6d1 -->

- [[backend/frameworks/index|All frameworks]]
- [[backend/frameworks/ulfius/01-getting-set-up/001-installing-and-setting-up-ulfius|001 — Installing and Setting Up Ulfius]]

## About this lesson
<!-- bite: 770d5eeb-5afc-4855-b3bc-ef86c953aac4 -->

- **Level:** introductory, orientation only. It teaches no Ulfius yet and installs nothing.
- **Covers:** what Ulfius is, what it adds over libmicrohttpd, and the planned route of this subject from its index.
- **Sources:** the Ulfius subject index and the title and description of its 001 lesson there. No versions, commands or lesson content beyond those titles are claimed here.
