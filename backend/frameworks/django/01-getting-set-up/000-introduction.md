---
id: da78153b-be1b-40e9-8b65-fb3cc7f7d354
---

# Introduction to Django

**Django is a Python framework for building full web applications, and it comes with nearly everything.** This subject teaches building a backend the Django way: orientation here, setup next, then the planned route below. This lesson installs nothing; its job is to say what this subject is about, what you will be learning, and what comes next.

## Before you start
<!-- bite: 1cd097c4-7454-417f-a727-60c99d529da7 -->

You need the host language and a basic backend picture, and no new software for this lesson:

- Enough [[languages/06-python/index|the Python course]] to follow Python code without the language becoming the puzzle.
- A sense of what a backend does from [[backend/index|the backend course]]: storing data, applying rules, answering requests. Part 1 revisits those jobs in this subject's terms.

After this lesson you will be able to say what Django is for, name the planned route below, say what the subject plans to build, and say what to ready before 001. That lesson — still a stub, its description taken from the index — will cover the Python toolchain, an editor and curl, the planned project, and Docker with the PostgreSQL image, each with a check that it works.

## Think of it like this
<!-- bite: 381da09c-09de-48dc-8cc0-43b69e32909e -->

Think of moving into a furnished flat. Beds, kitchen equipment and storage are already there, arranged sensibly, so you can live there almost immediately. Your freedom is choosing what to bring and how to arrange your own things within rooms that already exist.

The analogy stops at the walls. Django's provided parts shape how code is organised, and working with that grain is a real trade, not just moving furniture. It only carries the index's claim: much is provided, and you build in its way.

## What Django is
<!-- bite: a3395fc2-c6a8-4df1-b2ec-30d388b0197b -->

The index lists the furnished parts: its own ORM for the database — ORM means object-relational mapping, code that connects database tables to program objects — plus migrations, which are recorded steps for changing the database shape, user accounts, and an admin site generated from your models. You get a lot without writing it, and in return you build things the Django way.

Its concurrency model, in the index's words, is WSGI, blocking, with async support arriving piece by piece. WSGI is Python's standard interface between web server and app; blocking means handling one job while waiting, rather than moving on. The index also warns that its fat-model convention can tie logic to the database: productive when small, painful when large.

## What you'll learn in this subject
<!-- bite: 838e5e7e-b2dc-45cb-a50d-f50f5f44d03c -->

The subject index lays out a planned route, and most stops there are still marked as still to write, so read this as a map rather than a promise that each lesson is finished:

Getting set up first, then Part 1, the core backend: its opening topic, routing, middleware, structuring the app, wiring dependencies, checking input, shaping errors, storing data, and transactions. Part 2, designing the API properly: listing records, indexes, versioning, and documentation. Part 3, who can do what: proving who a caller is, deciding what they may do, guarding the app, safe repeated calls, and testing. Part 4, what real products need: payments, background jobs, caching, short links, and live updates. Part 5, other ways to talk. Part 6, more than one service. Part 7, production: observing the running system, load testing, configuration, and deployment.

Across that route the index plans one growing build: a food-ordering API, called Mama Put in the lesson list, with a well-designed REST interface, payments and webhooks, background jobs, a live kitchen screen, and a second service for notifications, then testing, observing and deploying it. REST is a style for designing web addresses and requests. That build is the plan the stubs describe — this introduction does not claim it already exists.

## Check your understanding
<!-- bite: 1e7eb020-d7cf-499d-b320-ef717599a1d1 -->

Try each one before you open the answer.

1. <!-- q: mcq id="ccc900cc" -->
   Which list matches the index's provided parts?

   - [x] Its own ORM, migrations, user accounts and a generated admin site
   - [ ] Only a router, nothing else
   - [ ] Only the Python language itself

   <details><summary>Answer</summary>

   Its own ORM, migrations, user accounts and a generated admin site. That is this introduction's own claim, in the words used above.

   </details>

2. <!-- q: gap id="c775c329" answers="Django" -->
   You get a lot without writing it, and in return you build things the ___ way.

   <details><summary>Answer</summary>

   Django. The blank is filled from the description given in this lesson.

   </details>

3. <!-- q: open id="fd109839" -->
   In your own words, what is the trade Django asks of you, on the index's account?

   <details><summary>Answer</summary>

   Much of a full web application is provided, so you write less of it yourself. In return your code follows Django's conventions, including tying logic closely to its models — helpful at small scale, harder as the app grows.

   </details>

## Before moving on
<!-- bite: 0b0eb057-4bee-402f-881c-019c5d5c963c -->

**Done when** you can describe Django in your own words, name the planned route, and say what the subject plans to build.

**Next:** [[backend/frameworks/django/01-getting-set-up/001-installing-and-setting-up-django|001 — Installing and Setting Up Django]], the plan until that lesson is written — read its index description as the plan, not a walkthrough.

## Related
<!-- bite: d7849dc0-bb18-47c2-8ce2-c68553f1cdcb -->

- [[backend/frameworks/index|All frameworks]]
- [[backend/frameworks/django/01-getting-set-up/001-installing-and-setting-up-django|001 — Installing and Setting Up Django]]

## About this lesson
<!-- bite: 8247b8e1-e13b-4998-8f8a-06ea24eaef4d -->

**Level:** introductory orientation, assuming the host language and a basic backend picture. **Covers:** what Django is and the planned route only — no installs, commands or code. **Sources:** the [[backend/frameworks/django/index|subject index]] and its 001 stub. Where lessons are still to write, this lesson says so.
