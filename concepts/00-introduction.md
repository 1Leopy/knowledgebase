---
id: c1acea0d-91e1-470a-9336-4f572674318e
---

# Introduction to Concepts

Concepts are the habits and ideas that make code easy to read, test and change, whatever you are building and whichever language you use. Code that merely works today is not the finish line, because someone, often you in six months, will have to read it, fix it and add to it. This introduction installs nothing and teaches no habit yet. It puts you on the map before the first lesson.

## Before you start
<!-- bite: 0b5ba6a7-b5fb-480b-8cb8-5faa32d127e9 -->

You should be able to write small programs first. [[programming-fundamentals/index|Programming Fundamentals]] is that starting point. You do not need a design pattern before you start, because this subject teaches best practices first and patterns after them.

After this introduction you will be able to:

- say what this subject is for, in your own words;
- name the best-practices group and the design-patterns group;
- say why best practices come before patterns;
- know what kind of outcome to expect from the subject.

## Think of it like this
<!-- bite: 41ea53e8-70a8-4a8a-b5df-21821a993fef -->

Think of a shared workshop where tools are cleaned, labelled and put back in the same place after every use. The next person can find what they need fast, see at once what is missing, and add their own work without tripping over yours. The habits are boring on their own. Together they are what makes the workshop usable by more than one person.

**Where the analogy stops working:** a workshop mostly stays the same, while code changes under you as requirements move. Tidying is therefore not a one-off chore here. A proven design is also not a rule to apply everywhere: using one where the problem it solves is not actually in front of you is its own kind of mess.

## What concepts are
<!-- bite: 93e17033-4246-4aea-b646-7d7857dca215 -->

These are the habits and ideas that experienced developers use so that code stays readable and changeable. One group teaches best practices: writing clear code, testing it, shaping a proposed change so a teammate can review it, writing documentation that lasts, and keeping parts of a program from depending too much on each other's insides. The other group teaches design patterns, which are proven designs for problems that come up again and again, grouped by the kind of problem they solve.

Some lessons in this subject are folder lessons, with their material kept together in one folder. The reading order is what matters, not the shape of the file. Read best practices before design patterns: they are simpler, and the patterns build on them.

## What you'll learn in this subject
<!-- bite: efd57750-969e-469b-a751-d06398806a13 -->

The route, taken from the subject index, is:

1. **Clean Code**, **Habits That Make Change Easier**, **Testing Fundamentals** and **PR Structure**: write code for the next reader, keep each change reviewable, and know which kind of test answers which question.
2. **Documentation Practices**, **Coupling and Cohesion**, **SOLID Principles** and **Data Migrations**: write things down where they last, untangle parts that know too much about each other, and move data between systems without losing it.
3. **Creational Patterns**, **Structural Patterns** and **Behavioral Patterns**: proven ways to create objects, fit pieces together, and let parts communicate, each for a recognisable kind of problem.

By the end you will be able to write code other people can read and change easily, recognise a common pattern when one helps, and say when one would be overkill.

## Check your understanding
<!-- bite: 3cb8e6b4-007b-433f-a02f-97a764d86d04 -->

Try each one before you open the answer.

1. <!-- q: mcq id="5b1e1613" -->
   What is a design pattern for, in this subject?
   - [x] A proven design for a problem that comes up again and again, used when that problem is actually in front of you
   - [ ] A rule you should apply everywhere, whether or not the problem is there
   - [ ] A naming scheme for files in a project

   <details><summary>Answer</summary>

   A pattern is a tool, not a goal. This subject teaches you to reach for one when the problem it solves is present, and to leave it alone when it is not.

   </details>

2. <!-- q: gap id="61f89494" answers="read" -->
   Most of a developer's time goes on reading and changing code that already exists, so the first habit is to write code for the next person who has to ___ it.

   <details><summary>Answer</summary>

   Read. The next reader usually has less context than you had, and often that reader is you a few months later.

   </details>

3. <!-- q: open id="46725fd6" -->
   In your own words, why does this subject teach best practices before design patterns?

   <details><summary>Answer</summary>

   Model answer: best practices are simpler habits that make code readable, testable and loosely joined. Patterns build on that ground, so you can recognise the problem a pattern solves instead of copying a shape you do not yet need.

   </details>

## Before moving on
<!-- bite: 85102a93-92d2-4a30-9c21-64e4520c6d1a -->

**Done when** you can summarise this subject in your own words: the habits it teaches, the two groups in order, and when a pattern earns its place.

**Next:** [[concepts/01-best-practices/01-clean-code/index|Clean Code]] is the first lesson by the index reading order, and it starts with writing code for the reader.

## Related
<!-- bite: c56f7bac-44b5-4b4a-a1af-060009bd8908 -->

- [[concepts/index|Concepts]] — the subject index, with the full reading order.
- [[concepts/01-best-practices/01-clean-code/index|Clean Code]] — the first lesson after this introduction.

## About this lesson
<!-- bite: 3e0c2b55-4ebf-4cdd-ba7a-074390e22f4c -->

**Level:** beginner orientation. **Covers:** what concepts are, the best-practices and design-patterns groups, and their order. It teaches no habit and sets nothing up. **Sources:** the [[concepts/index|subject index]] for the definition and route, and [[concepts/01-best-practices/01-clean-code/index|Clean Code]] for what the first lesson assumes.
