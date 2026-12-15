---
id: 02aa3eb8-0b21-4fcd-aa17-3beeb8bafb08
---

# Introduction to Programming Fundamentals

**Programming is writing instructions that a computer follows, step by step.**

This short lesson is only a map. It says what a program is, why a computer with no judgement makes precision the whole game, and what route this subject takes. This course is for someone who has never written code. Nothing is set up and no code is written here, and no language need be picked first.

## Before you start
<!-- bite: 284d14e0-e1d2-409c-a2b6-5e69df6adf13 -->

No earlier subject in this vault is required. The index presents this as the starting course for a reader who has never written code, and says to read its notes in order and slowly because each one builds on the one before. A place to write and run code arrives in its own early lesson, so nothing needs to be installed for this orientation.

After this lesson you will be able to:

- say in your own words what a program is and why a machine does exactly what was written, even when that is wrong;
- name the core route in order, from what a program is through planning and choosing what to build next;
- say what the later bridging lessons and the practice material are for;
- explain what to do when something goes wrong, instead of changing lines at random.

Reading about programming is not practising it; the notes become a skill in the practice that follows them.

## Think of it like this
<!-- bite: 1e2719f2-60d4-40c3-b047-39015d2abffe -->

Think of giving directions to a tireless helper with no common sense. A person would handle an empty list or a badly typed number and ask about anything odd. The helper does none of that; it does exactly what you wrote.

Where the analogy stops working: a helper can be asked a question and can notice ambiguity. A computer cannot, and a program can run perfectly while computing the wrong answer. Making implicit steps explicit is the core skill taught here.

## What Programming Fundamentals is
<!-- bite: 7dc6f56c-9470-4149-8fa2-bf5a6087d0b2 -->

Programming fundamentals is the set of ideas that stay the same whichever language you later learn properly. A program is a sequence of instructions precise enough for a machine with no understanding to follow and produce a useful result. Languages exist because writing the machine's own tiny operations directly would be unreadable and tied to one processor family, so humans write in a notation with a mechanical translation down to what the processor runs. Every language is therefore a bargain between ease of expression and a translation step.

From that fact, everything in the route follows. Strict grammar and readable error messages follow from no judgement. Names for values, decisions, repetition, collections, and reusable packaged steps follow from completeness. A method for finding mistakes, and planning on paper before typing, follow from the fact that complete instructions can still be wrong.

The subject shows the same idea in more than one language so only the surface looks different, and what you learn carries over to the next language.

## What you'll learn in this subject
<!-- bite: a3979e54-83ba-495c-9605-87e3d1e2456d -->

The route, in the order the index presents it:

1. **What a Program Actually Is** — instructions for something with no judgement, and why that fact explains every bug.
2. **Languages and the Translation Problem** — why so many languages, and picking a first one quickly.
3. **Where Code Gets Written** — the programs you write code in, the terminal, and trying a line instantly instead of guessing.
4. **Syntax and the Shape of a Statement** — grammar rules, why strict, and reading error messages.
5. **Variables and Types** — giving names to values, the kinds of values there are, and a common trap with copying.
6. **Control Flow** — making decisions and repeating steps.
7. **Collections** — keeping many values together, and choosing the right container.
8. **Functions** — packaging steps under a name so you can reuse them and stop thinking about their insides.
9. **Recursion and the Call Stack** — a function that calls itself, and how the computer keeps track of where it is.
10. **Errors and Debugging** — the kinds of mistakes, and a method for finding bugs that beats changing lines until it works.
11. **Planning Before You Type** — breaking a problem into steps on paper before writing code.
12. **Choosing What to Build Next** — leaving endless tutorials, and where to go next.

Once the core feels comfortable, three bridging lessons follow on objects and classes, programming paradigms, and how types work underneath, then practice exercises and worked solutions.

## Check your understanding
<!-- bite: 5ef39ef3-2c40-4bc8-8d75-1b16b6e102db -->

Try each one before you open the answer.

1. <!-- q: mcq id="90f34861" -->
   A program runs without complaint but gives the wrong answer. On this subject's account, what most likely happened?
   - [x] The computer did exactly what was written, and what was written did not match what was meant
   - [ ] The computer understood the intention and chose a different one
   - [ ] The computer refused to follow any instruction it judged wrong

   <details><summary>Answer</summary>

   The computer did exactly what was written. It has no inference or judgement, so a gap between what was meant and what was said is almost every bug.

   </details>

2. <!-- q: open id="8f742374" -->
   In your own words, why does this subject spend so much of its route on the same ideas before asking you to learn a language properly?

   <details><summary>Answer</summary>

   Model answer: variables, decisions, repetition, collections, and reusable packaged steps are the same in every language, so learning the ideas first means a later language is mostly a new surface over a model you already hold. It also prevents stalling on picking the perfect first language.

   </details>

3. <!-- q: gap id="1f0c8958" answers="judgement" -->
   A program is a sequence of instructions precise enough that a machine with no ___ can follow it.

   <details><summary>Answer</summary>

   Judgement. The machine executes what is written and never infers what was meant.

   </details>

## Before moving on
<!-- bite: 52325d33-cef5-4497-8114-39d4294bcfde -->

Done when you can summarise in your own words, without looking: what a program is, why the machine's lack of judgement explains both strict grammar and wrong answers that still run, the core route in order, and the bridging lessons and practice that follow it.

**Next:** [[programming-fundamentals/01-what-a-program-actually-is|What a Program Actually Is]]. It explains instructions for a machine with no judgement, and why the gap between meant and said is where bugs live.

## Related
<!-- bite: 41e96c93-2aec-46aa-b636-c36c98f8d08b -->

- [[programming-fundamentals/index|Programming Fundamentals]] — the subject index, with the full route, its key ideas, and where to go after it.
- [[programming-fundamentals/01-what-a-program-actually-is|What a Program Actually Is]] — the first lesson: no understanding, and what that explains.

## About this lesson
<!-- bite: b36d32c5-a855-4196-bee3-2e816ea27f48 -->

**Level:** Beginner. **Covers:** Orientation only: what programming is, why precision matters to a machine with no judgement, and the core, bridging, and practice route through this subject. Nothing is installed and no code is written here. **Sources:** the Programming Fundamentals subject index and its first lesson, What a Program Actually Is.
