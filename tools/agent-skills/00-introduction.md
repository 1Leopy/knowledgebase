---
id: 18630534-f72c-4ce7-b34a-5ddc45bc7695
---

# Introduction to Agent Skills

An agent skill is a reusable instruction file that tells a coding agent how to handle a particular kind of task, so you write the instructions once instead of explaining them every session.

## Before you start
<!-- bite: 8b5d5a36-3932-4c01-9179-c71a2cbb8163 -->

Nothing needs installing for this introduction. The one lesson assumes you have used an AI coding assistant and can edit a plain text file such as a markdown note. It introduces the skill file format as it goes, so no earlier reading is required.

After this introduction you will be able to say what a skill is and where it lives, explain in outline how an agent chooses among skills, and name what you will have made by the end of the lesson.

## Think of it like this
<!-- bite: a4a09aa1-2e1b-48c4-98ce-cbb2943492c0 -->

Think of a row of labelled folders in a filing cabinet. Each label says what is inside and when to reach for it, without opening the folder. A librarian glances at every label, picks the one folder that fits your request, and only then reads everything inside. A skill works the same way: the agent reads the short structured header of every installed skill up front, and loads the full instructions only when a header says it matches your task.

The analogy stops at the label. A librarian can read a smudged label and guess. This header is machine-read in a strict format, so a small punctuation slip can make it unreadable — and the folder is never opened at all.

## What agent skills are
<!-- bite: e76e1a69-cde6-4459-b87f-cb54a48dbdcc -->

An agent skill is a folder containing a file named `SKILL.md`: a markdown file with a YAML frontmatter block on top and instructions below it. The frontmatter is a contract, not decoration. Its name must match its folder, and its description is the only thing the agent sees before deciding whether to load the skill — so the description must say what the skill covers and the situations that should trigger it. A description that covers the content but not the trigger produces a skill that never loads.

Below the header is ordinary markdown, loaded in full once selected. Skills hold standing preferences, project workflows and review checklists, kept in version control rather than re-explained each session, and one canonical copy can be linked into each client's skills folder.

The failure this subject centres on is quiet: a skill that silently does not load, usually because an unquoted colon in a prose description breaks the header. The lesson shows how to spot that and check a whole set of skills at once.

## What you'll learn in this subject
<!-- bite: a21875a6-7cdb-448e-a695-7e2fd174173b -->

This is a small subject with a single lesson:

1. [[tools/agent-skills/01-skill-files-and-frontmatter|Skill Files and Their Frontmatter]] — the file format, the header contract, the unquoted-colon bug, and how to validate a whole skills directory at once.

By its end you will have a working skill file of your own — correctly headed, with a description that routes to it — and a way to check that every skill you keep still parses.

Its index is honest about what is not covered yet: several skills applying at once without contradicting each other, and testing that a skill actually fires when intended.

## Check your understanding
<!-- bite: 34cf995d-a64e-4165-af5b-b99ddefd3fbd -->

Try each one before you open the answer.

1. <!-- q: mcq id="985a0146" -->
   When does an agent read the full instructions inside a skill file?

   - [ ] At the start of every session, for every installed skill
   - [x] Only when the skill's description looks relevant to the task
   - [ ] Only when you open the file yourself
   - [ ] Never — the agent only ever reads the header

   <details><summary>Answer</summary>

   Headers are read up front for every skill. The body loads only when the description looks relevant to your task.

   </details>

2. <!-- q: open id="bd1be771" -->
   In your own words, why can a skill with excellent instructions still never run?

   <details><summary>Answer</summary>

   Model answer: the agent decides from the description alone. If it does not name the triggering situation — or a punctuation slip makes the header unreadable — the skill is never selected.

   </details>

3. <!-- q: gap id="83ccaac6" answers="description" -->
   The field an agent reads before deciding to load a skill is its ___ .

   <details><summary>Answer</summary>

   Description — the routing string. The name must match the folder, but the description says when to load the skill.

   </details>

## Before moving on
<!-- bite: 0b175901-7a2f-4c91-a8de-a7105d46695f -->

Done when you can summarise this subject in your own words: what a skill file is, how the agent chooses among them, the quiet failure to watch for, and the single lesson that follows.

**Next:** [[tools/agent-skills/01-skill-files-and-frontmatter|Skill Files and Their Frontmatter]] — the format and the bug that stops a skill loading.

## Related
<!-- bite: 1510807b-302d-4f94-bc81-e71c48746783 -->

- [[tools/index|Tools]] — the parent section.
- [[tools/agent-skills/01-skill-files-and-frontmatter|Skill Files and Their Frontmatter]] — the one lesson in this subject.
- [[tools/agent-skills/index|Agent Skills]] — the subject index, including its known gaps.

## About this lesson
<!-- bite: 632a0b85-e3a9-4287-ab3b-5f0980fd8350 -->

- **Level:** orientation only. It covers what skills are, how small this subject is, and what you will have made; it installs nothing.
- **Sources:** the [[tools/agent-skills/index|Agent Skills index]] and the lesson itself. Read this first, then the lesson.
