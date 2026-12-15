---
id: 814910d1-3c47-498d-b510-4f1e46a00551
---

# Introduction to Quartz

Quartz is a static site generator: it turns markdown notes into a website of pages, with no server and no database behind it.

## Before you start
<!-- bite: 447220f8-3e1f-4267-ba1a-28c3fd3efe20 -->

Nothing needs installing for this introduction. These are intermediate notes about one real site — this vault's publishing setup — so they assume you keep notes in markdown and can open a configuration file. Lesson 01 starts with what happens between a markdown file and a page on the internet, before any configuration is touched.

After this introduction you will be able to say what Quartz does and why every change needs a rebuild, sketch the stages a note passes through, and list the six notes in order.

## Think of it like this
<!-- bite: 7303b770-4c67-4e2e-b874-eedda8885aad -->

Think of Quartz as a printing press in a back room. Manuscripts — your markdown notes — go in at one end, are found, read and cleaned up, and come out at the other as finished pages. Nobody edits the printed copies; to change the book you change a manuscript and run the press again. Some jobs can only be done on one manuscript at a time, while others, like the index of links between pages, need every manuscript read first.

The analogy stops at the press room door. A printed page is fixed, but a Quartz page still carries interactive pieces that run in the reader's browser, from scripts the press bundled in.

## What Quartz is
<!-- bite: 923933ba-c372-43a3-8f38-9ae63e494095 -->

Quartz reads markdown, runs it through a chain of plugins, and writes finished web pages to an output folder. There is no server, no database and nothing dynamic in the output — the result is files. That is why it is fast, and why edits need a rebuild to be seen.

The build runs in stages — find the files, parse each one, filter out what should not be published, then assemble and write the pages — and a plugin can only do what its stage allows. Anything needing all the notes at once, such as backlinks or the graph view, waits for the final stage.

In the current major version, pieces such as the explorer, graph and search are separate installed packages, so when documentation is ambiguous you can read the shipped code. These notes are grounded in this site's actual configuration, not generic documentation.

## What you'll learn in this subject
<!-- bite: aa42691e-3d8b-47d3-be6e-31f0bcf4acf8 -->

Six notes, in order:

1. [[tools/quartz/01-how-quartz-works|How Quartz Works]] — the build pipeline, why some plugins must run at the final stage, and how the current version differs from older online tutorials.
2. [[tools/quartz/02-configuration|Configuration]] — the configuration file section by section, and why the transformation chain's order matters.
3. [[tools/quartz/03-theming-and-styling|Theming and Styling]] — the colour variables and what each drives, choices for long-form reading, and where styling goes.
4. [[tools/quartz/04-layout-and-components|Layout and Components]] — the slots a page is assembled from, groups, conditionals and per-page-type overrides.
5. [[tools/quartz/05-the-graph-view|The Graph View]] — every option, tuning for hundreds of notes, and the link-colour behaviour that can make a graph look broken.
6. [[tools/quartz/06-publishing-this-vault|Publishing This Vault]] — how this vault reaches the site, the automated publishing workflow, and the ways to keep a note off the site.

By the end you will have a themed site you understand end to end, from build to publishing.

## Check your understanding
<!-- bite: 7cb5f191-1e8f-4fb5-a346-ea3a45c1c14a -->

Try each one before you open the answer.

1. <!-- q: mcq id="b421f40f" -->
   You edit a note, rebuild nothing, and the site looks unchanged. Why?

   - [x] Quartz writes finished files, so the site only changes when it is rebuilt
   - [ ] The note was filtered out by the build
   - [ ] A server is caching the old page
   - [ ] The edit was made in the wrong folder

   <details><summary>Answer</summary>

   Quartz's output is files, with nothing updating pages live. Every change needs a rebuild.

   </details>

2. <!-- q: open id="68bbb588" -->
   In your own words, why must backlinks and the graph view wait until the final stage?

   <details><summary>Answer</summary>

   Model answer: parsing is per-file, so an early plugin sees one note at a time. Backlinks and the graph need every note at once, which exists only after parsing — so they run last, as emitters.

   </details>

3. <!-- q: gap id="7bd5561c" answers="static" -->
   Quartz reads markdown, runs it through plugins, and writes finished pages — it is a ___ site generator.

   <details><summary>Answer</summary>

   Static. The output is finished files, with no server or database behind the pages.

   </details>

## Before moving on
<!-- bite: 5170bac9-d74c-4453-ae0b-a0537b4e3d11 -->

Done when you can summarise this subject in your own words: what Quartz turns notes into, why rebuilding is always required, the stages in outline, and the six notes in order.

**Next:** [[tools/quartz/01-how-quartz-works|How Quartz Works]] — the build pipeline behind most "why isn't my change showing up" questions.

## Related
<!-- bite: 9d291697-e420-4c47-8a6a-81d450f48f2b -->

- [[tools/index|Tools]] — the parent section.
- [[tools/quartz/01-how-quartz-works|How Quartz Works]] — lesson 01, the pipeline this introduction points to.
- [[tools/quartz/index|Quartz]] — the subject index, including its known gaps.

## About this lesson
<!-- bite: 24cc5d79-eeff-4e0a-9464-7001c3ae54f3 -->

- **Level:** intermediate orientation. It covers what Quartz is, how these notes are grounded, and the route through all six; it installs nothing.
- **Sources:** the [[tools/quartz/index|Quartz subject index]] and lesson 01. Read this first, then lesson 01.
