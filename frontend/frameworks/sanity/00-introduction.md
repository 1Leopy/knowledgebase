---
id: 6891023b-6fc3-4abf-ad94-45692237327b
---

# Introduction to Sanity

Sanity is a headless content management system: a hosted place where people write and manage a website's content, separate from the website's code, which fetches that content when it needs it.

## Before you start
<!-- bite: 4e2ee930-77cb-4f9f-b32c-1dd87491f9de -->

The next lesson, 01 — Installing and Setting Up Sanity, is planned around creating a project and a dataset, running the Studio locally, keeping an API token out of the browser, and fetching a first document from a script. This introduction creates none of that; it only names what to have ready before that lesson: somewhere to work on the project, and the understanding that tokens stay out of browser-facing code.

After this introduction you will be able to:

- say what Sanity is for, in your own words;
- name the route through this subject, from setting up to visual editing;
- say what you will build: a modelled content store an app can fetch from;
- know what to ready before lesson 01.

No separate preparation is needed for this lesson itself. Read the Sanity subject index if you want the full lesson list, and the content-modelling material it points to if you have never modelled content before.

## Think of it like this
<!-- bite: 755e1756-4b51-46d3-aaa6-c1aed12ecdc6 -->

Think of a restaurant's stores, separate from its dining room. Editors stock and label the shelves — today's special, the story about the chef, a photograph of a dish. The website is the dining room that brings items out and arranges them for guests. The same stock can be served in a new dining room without restocking the shelves.

**Where the analogy stops working.** Stock on a shelf is finished goods. Sanity content is structured documents described by a schema you write, which also becomes the form editors fill in — so what goes on the shelf is shaped by your design, not just bought in.

## What Sanity is
<!-- bite: c2f0ec91-658c-40c0-9835-1d4386403d6c -->

Sanity is a hosted document store whose schema is written in JavaScript and generates its own admin interface, the Studio. It has no opinion about presentation — that split is what "headless" means — and your app fetches content with Sanity's own query language, GROQ.

It exists so that the people who write a site's content do not have to edit the site's code, and so an app is not tied to one presentation: the same content can be fetched by a website today and another application tomorrow. Three consequences follow, and the index names them: the schema is at once validation, the editor's form and the only documentation a non-technical editor will ever read; its required-field rule is enforced by the Studio, not the data store, so fetched content still needs guarding; and query performance lives in asking for only the shape you need.

Sanity is the implementation. The framework-agnostic half — what a headless content system is for, and how to model content — lives in the core material the index links to. Sanity is usually paired with [[frontend/frameworks/next/index|Next.js]], which has its own lesson here.

## What you'll learn in this subject
<!-- bite: dad26ccf-a16b-4023-9148-f10928db7b71 -->

The route, taken from the subject index, is six lessons:

- **01 — Installing and Setting Up Sanity:** creating a project and a dataset, running the Studio locally, an API token kept out of the browser, and a first document fetched from a script. Still a stub.
- **02 — The Sanity Model:** projects, datasets and the dated API version, schemas written in JavaScript, caching flags, singletons by convention, what the required-field rule does and does not enforce, and the embedded Studio.
- **03 — GROQ:** the three parts of every query, following references as its joining story, asking for the right shape as the optimisation, parameters versus injection, conditional filters, counting and paging.
- **04 — Portable Text and Images:** why rich text is not stored as markup, the block structure behind it, the choices for turning it into a page, image references and cropping, and building image addresses.
- **05 — Sanity in a Next.js App:** fetching from Next.js, caching by tag, refreshing a page when an editor publishes, and typed queries in components. Still a stub.
- **06 — Previews and Visual Editing:** draft mode, editing a page while seeing it, and keeping drafts out of the public site. Still a stub.

By the end you will be able to model a site's content in Sanity, fetch exactly the shape an app needs, and let editors publish a page that refreshes itself.

## Check your understanding
<!-- bite: 7be6fad0-3df0-4079-a490-d3cb9ef68b0d -->

Try each one before you open the answer.

1. <!-- q: mcq id="2a2fdb15" -->
   What does "headless" mean for Sanity, in the index's terms?

   - [x] It stores and serves content separately, with no opinion about presentation
   - [ ] It runs without any server at all
   - [ ] It has no interface for editors

   <details><summary>Answer</summary>

   It has no opinion about presentation. Sanity is a hosted document store separate from the website's code; the app fetches content and presents it.

   </details>

2. <!-- q: open id="84fcd9d5" -->
   In your own words, why is the schema more than a list of fields?

   <details><summary>Answer</summary>

   Because one schema is three things at once: validation, the editor's form in the Studio, and the only documentation a non-technical editor will ever read. A missing description is an instruction never delivered.

   </details>

3. <!-- q: gap id="02cb263e" answers="GROQ" -->
   An app fetches Sanity content with queries written in Sanity's own query language, ___.

   <details><summary>Answer</summary>

   GROQ. Its projection — the shape you ask for — is where query performance lives, so asking for less is the optimisation.

   </details>

## Before moving on
<!-- bite: 84a9593f-0061-439d-b9af-a013e5ad3623 -->

**Done when** you can summarise this subject in your own words: what Sanity is for, why content is kept separate from presentation, the route from setting up to visual editing, and the content store you will model and fetch from.

**Next:** [[frontend/frameworks/sanity/01-installing-and-setting-up-sanity|01 — Installing and Setting Up Sanity]] creates the project and dataset. That lesson is still a stub, so expect a planned lesson there rather than a written one.

## Related
<!-- bite: ea9f2298-fd36-4536-8ffd-97c479500d1f -->

- [[frontend/frameworks/index|All frontend frameworks]] · [[frontend/frameworks/sanity/index|Sanity subject index]]
- [[frontend/frameworks/sanity/01-installing-and-setting-up-sanity|01 — Installing and Setting Up Sanity]]
- [[frontend/frameworks/next/index|Next.js]]: the framework Sanity is usually paired with

## About this lesson
<!-- bite: 860a5ad4-7152-4843-ba7e-6ac7c168f5eb -->

**Level:** beginner orientation. **Covers:** what Sanity is, why the content-and-presentation split exists, and the route through this subject only — it creates nothing and fetches nothing. **Sources:** the [[frontend/frameworks/sanity/index|Sanity subject index]] for the definition, the one-idea summary and the lesson route, and the planned 01 stub for what to ready before it.
