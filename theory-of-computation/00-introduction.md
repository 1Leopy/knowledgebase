---
id: cf2a8240-babf-4093-ad6f-392228d361ae
---

# Introduction to Theory of Computation

**Theory of computation asks two questions: what can a computer solve at all, and what can it solve quickly?**

This short lesson is only a map. It says why those two questions matter to working programmers, and what route this subject takes through simple imaginary machines. Nothing is proved here. Some problems are impossible for any computer, however powerful, and others are possible but too slow for big inputs.

## Before you start
<!-- bite: 34d63f3f-64d0-4f38-8cb9-3b5ed14c7001 -->

The index asks for [[mathematics/02-discrete-math/index|Discrete Mathematics]] first, especially logic, proof, and sets, and says plainly that this course is mostly proofs. It also says to read strictly in order, because the early notes climb from simple machines to more powerful ones, the middle notes reach the most powerful machine and its limits, and the late notes turn to speed.

After this lesson you will be able to:

- say in your own words what the two founding questions of the subject are;
- explain, in one sentence each, why impossible and too slow are different problems with different responses;
- name the machine ladder the route climbs, and what extra memory each step adds;
- explain why simply reading proofs is not enough, and what kind of practice the subject demands.

Reading a proof is not producing one; its practice section is built around proving things from scratch.

## Think of it like this
<!-- bite: f53bcee5-47dd-4419-86d2-8f3de18e2102 -->

Think of asking what different kinds of workers can, in principle, do. A worker with no memory beyond their current state of mind can follow simple patterns. Give that worker a stack of notes to push and pop, and they can match things that nest, the way brackets nest. Give a worker unlimited memory and unlimited time, and they can carry out any method that can be carried out at all.

Where the analogy stops working: real workers improvise, while these machines are defined so precisely that their limits can be proved. Once a problem needs more memory than a simple machine has, no rephrasing will make it succeed.

## What Theory of Computation is
<!-- bite: 66527aeb-8276-4bdc-a8a5-41f04874e211 -->

Theory of computation studies computability and complexity by treating every problem as a set of strings that a machine must recognise or reject. That reframing lets different machines be compared by which sets they can handle, and it makes the central insight visible: the amount of memory a problem needs tells you which tool it needs. A machine with only its current state recognises some patterns and no more. A machine with a stack can match nesting. A machine with unlimited memory stands for every real computer, and even it meets problems it cannot solve.

The limits are the practical payoff. No program can inspect every other program and correctly say whether it will stop, which explains why every code checker must sometimes be wrong. Separately, knowing early that a solvable problem has no known fast exact method lets you choose a good-enough practical method promptly.

The subject also explains everyday frustrations, such as why a pattern tool cannot fully check a nested document language, and ends with randomness, quantum machines, and proofs that reveal a truth while hiding everything else.

## What you'll learn in this subject
<!-- bite: d9dab0d1-a2c4-4cbf-80d5-5422b389bcc7 -->

The route, in the order the index presents it and to be read strictly in order:

1. **What Computation Is** — problems as sets of strings, the ladder of machine types, and why every programming language can compute the same things.
2. **Finite Automata** — machines with no memory beyond their current state, what pattern matching really is, and how a badly written pattern can freeze a server.
3. **Regular Languages** — what those machines can and cannot recognise, including a proof about a nested document language.
4. **Context-Free Languages** — grammars and stack machines that can match nested brackets, and how programming languages are parsed.
5. **Turing Machines** — the simplest model that can do anything a computer can, and how one machine can run any other.
6. **Decidability** — the problems no program can solve, beginning with whether a program will stop, and why checkers must sometimes be wrong.
7. **Complexity Classes** — the standard classes for fast enough against slow, what completeness in the harder class means, and what to do in practice when your problem is one.
8. **Beyond P vs NP** — algorithms that use randomness, what quantum machines mean for encryption, and proofs that reveal nothing but their truth.

After the eight lessons, the index presents practice exercises and worked solutions, including proofs built from scratch rather than merely read.

## Check your understanding
<!-- bite: c98ab2bc-6dea-4e46-b286-cd1ee7ad665a -->

Try each one before you open the answer.

1. <!-- q: mcq id="b2dc41f5" -->
   A problem is proven impossible for any computer. What is the practical response this subject teaches?
   - [x] Change the problem, since no method, however powerful, can solve it as stated
   - [ ] Wait for a faster machine and try the same exact method
   - [ ] Accept a good-enough approximate answer as the only option

   <details><summary>Answer</summary>

   Change the problem. Impossible and too slow are different: for impossible there is no exact method at all, while for too slow settling for a good-enough answer can be the right move.

   </details>

2. <!-- q: open id="fadfad5a" -->
   In your own words, why does the amount of memory a machine has decide which problems it can recognise?

   <details><summary>Answer</summary>

   Model answer: recognising a pattern often means remembering something about what has been seen, such as how many openings are still unclosed. With no memory beyond the current state that information is lost, a stack restores it for nesting, and unlimited memory removes the limit altogether.

   </details>

3. <!-- q: gap id="320d1d36" answers="stack" -->
   To match brackets nested to any depth, a machine needs at least a ___: a parser, not a simple pattern tool.

   <details><summary>Answer</summary>

   Stack. Each opening can be pushed and later matched by popping, which a stateless pattern cannot imitate at arbitrary depth.

   </details>

## Before moving on
<!-- bite: ac3b0896-e258-4709-9679-585fdce4a7a9 -->

Done when you can summarise in your own words, without looking: the two founding questions, the ladder from stateless machines through stack machines to unlimited memory, why some problems cannot be solved at all, why others are merely too slow, and the eight-lesson route in order.

**Next:** [[theory-of-computation/01-what-computation-is|What Computation Is]]. It treats problems as sets of strings and lays out the ladder of machines, the architecture of the whole subject.

## Related
<!-- bite: d9ce8f3e-af77-4379-97c8-eacd917d3298 -->

- [[theory-of-computation/index|Theory of Computation]] — the subject index, with the full strictly ordered route and its practice material.
- [[theory-of-computation/01-what-computation-is|What Computation Is]] — the first lesson: the founding question, and problems reframed as sets of strings.

## About this lesson
<!-- bite: b9d051cc-00cc-4dec-a214-086242ea55b8 -->

**Level:** Intermediate, building on discrete mathematics. **Covers:** Orientation only: what the subject asks, why its limits matter to working programmers, and the machine ladder and eight-lesson route. No proof is attempted and no machine is built here. **Sources:** the Theory of Computation subject index and its first lesson, What Computation Is.
