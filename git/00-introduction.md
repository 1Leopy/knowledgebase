---
id: c1a3545c-8820-43ad-b78e-7e1a904e7f23
---

# Introduction to Git

Git is a tool that keeps the full history of your code, so you can see every change ever made and go back to any earlier version. Each save is a snapshot of all your files at that moment, and Git remembers what every file looked like then, who changed it and why. This introduction installs nothing and changes no files. It puts you on the map before the first lesson, and it leaves the reading order exactly as the index has it.

## Before you start
<!-- bite: b2e044e7-39be-4a71-a495-8571a5df2c0c -->

Nothing from this subject is assumed. You need a small project of your own to practise on as the lessons go, and the lessons use a plain text menu project so you are learning Git and not a programming language at the same time. [[programming-fundamentals/index|Programming Fundamentals]] is a useful companion if the project you practise on is code you wrote yourself.

As a hand-off only: the first lesson looks at how Git works, and the setup lesson after it is where working setup is taught. This introduction moves neither of them. It only names that order so you are not surprised by it.

After this introduction you will be able to:

- say what Git is for, in your own words;
- name the groups of the route in order;
- say which lesson comes first and which lesson teaches setup;
- know the one rule the index puts before anything else: never rewrite history that someone else may already have downloaded.

## Think of it like this
<!-- bite: 1ab7aec2-5986-4c78-aca8-866e471b7038 -->

Think of a dated photo album of one folder on a shelf. Every time you save work, Git takes a fresh photograph of the whole folder, labels it with who changed what and why, and shelves it in order. To see an earlier state, you open the earlier photograph. To try a risky idea, you start a second album from the same photograph and compare the two later.

**Where the analogy stops working:** photographs cannot merge. Two people can change the same page in two albums, and Git must help you combine both versions and read the clashes honestly. That combining, and knowing when it is safe, is most of what this subject teaches after the basics.

## What Git is
<!-- bite: 5d939ed5-3ca2-4d09-ac0d-9916a2ad3a23 -->

Git is a version control tool: it stores snapshots called commits, remembers the line of snapshots that leads to the present, and lets several people work on the same code at the same time and combine their work safely. Without it, people end up with folders of final versions that multiply and confuse. With it, every change has a place in one history, and almost any mistake made on your own computer can be undone.

Most people only ever learn a few favourite operations and panic at the rest. This subject explains what Git is actually doing underneath, because once you can picture snapshots, labels and combined lines of work, the confusing parts stop being confusing. The lessons work through one small practice project, a food stall menu kept as plain text, so every idea is done on something real.

## What you'll learn in this subject
<!-- bite: 027743c3-5002-4a2e-a8d5-be22fdbd00ba -->

Read in order. The reading order is unchanged, including its known quirk: how Git works comes first, and setup follows it. The route falls into these groups:

- **The Basics**: **How Git Actually Works**, **Configuration and Setup**, **The Three Trees** and **Branching**.
- **Combining Work**: **Merging**, **Rebasing**, **Merge vs Rebase** and **Remotes and Collaboration**.
- **Looking Back and Fixing Mistakes**: **Investigating History**, **Undoing Things** and **Tags and Versioning**.
- **Working with a Team**: **Conventions and Hygiene**, **Branching Strategies**, **GitHub as a Platform, and Git in CI** and **The GitHub CLI**.
- **Occasional Tools**: **Power Tools** and **Hooks and Signing**.

By the end you will be able to save snapshots with messages people can read, work on a separate line without breaking the main code, combine work with other people, find who changed a line and why, and undo almost any mistake.

## Check your understanding
<!-- bite: c28c0744-ce18-47aa-a4dd-ada1179037f4 -->

Try each one before you open the answer.

1. <!-- q: mcq id="6e6af89f" -->
   What is a commit, in this subject?
   - [x] A snapshot of every file at that moment, which Git stores and points back to
   - [ ] A list of only the lines that changed, with nothing else remembered
   - [ ] A copy of the whole project sent to a website

   <details><summary>Answer</summary>

   A commit is a snapshot of every file. Git works out the differences when you ask for them, which is why undoing and branching can be so fast.

   </details>

2. <!-- q: gap id="bc9fefbb" answers="commit" -->
   A branch is just a label pointing at a ___, so making one is instant and costs almost nothing.

   <details><summary>Answer</summary>

   Commit. Because a branch is only a label, you can make separate lines of work freely and abandon one that does not work out.

   </details>

3. <!-- q: open id="9b5b623d" -->
   In your own words, in what order do the first two lessons come, and what does each one do?

   <details><summary>Answer</summary>

   Model answer: lesson 01, How Git Actually Works, comes first and shows what Git stores when you save. Lesson 02, Configuration and Setup, follows it and teaches getting Git working. This introduction does not move setup earlier.

   </details>

## Before moving on
<!-- bite: 9455580e-7781-47bc-8850-c12737f6457b -->

**Done when** you can summarise Git in your own words: snapshots and history, the groups of the route in order, and why the first two lessons stay in their present order.

**Next:** [[git/01-how-git-works|How Git Actually Works]] is the first lesson by the index, exactly as listed.

## Related
<!-- bite: 98209db3-78fb-4316-ae69-39588e9a606f -->

- [[git/index|Git & Version Control]] — the subject index, with the full reading order.
- [[git/01-how-git-works|How Git Actually Works]] — the first lesson after this introduction.

## About this lesson
<!-- bite: b9ff09b3-5ab6-4140-aeef-975cb90b5823 -->

**Level:** beginner orientation. **Covers:** what Git is for, the route groups, and the unchanged order of the first two lessons. It installs nothing, saves nothing, and teaches no first topic. **Sources:** the [[git/index|subject index]] for the definition, route and practice project, and [[git/01-how-git-works|How Git Actually Works]] for the opening lesson it hands you to.
