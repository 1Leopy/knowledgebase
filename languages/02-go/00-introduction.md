---
id: 63b03fad-a4e7-401d-aaea-c7a406ff9e1c
---

# Introduction to Go

**Go is a small, simple programming language made at Google for building servers and tools.**

## Before you start
<!-- bite: 1c4a0fd3-5dbd-4aa9-be19-e7988a9370a8 -->

You need the shared programming ideas first: variables, loops, functions and similar basics. [[programming-fundamentals/index|Programming Fundamentals]] teaches those, and this subject assumes them rather than repeating them.

After this lesson you will be able to:

- say in your own words what Go is for;
- name the route through this subject, from the language itself to concurrency, testing and performance;
- say what kinds of programs you will be writing along that route;
- say what to have ready before lesson 01 sets up the tools.

Read in order. Nothing here needs code, and nothing installs anything.

## What Go is
<!-- bite: 618da38c-43e0-4b92-bc60-99cca176cdc1 -->

Go is quick to learn and easy to read, even when someone else wrote the code.

Go's design idea is simplicity bought on purpose. It accepts less expressiveness than larger languages in exchange for code of a manageable size, very fast building of programs, and one fixed formatting style that everybody uses. The concurrency point is just as plain: in Go you write blocking code and it scales anyway, because many tasks can run at the same time without splitting every library into separate waiting and non-waiting versions.

That shape suits network services, command-line tools and infrastructure software, where deployment has to stay simple and many connections have to be handled at the same time. It is deliberately not a language for heavy generic abstraction, graphical applications, or rich domain models built on inheritance. Lesson 01 names the deliberate omissions in full: no exceptions, with errors returned as ordinary values instead, and no inheritance, with composition and interfaces instead.

## Think of it like this
<!-- bite: c028b51b-66d8-449e-af7d-32699d5ac4d4 -->

Think of one small workbench where every tool is laid out in the same place, in every workshop, every time. You do not wander looking for the familiar tool, and you do not argue about where things belong. A good part of Go is the same bet: keep the language small and the habits fixed, so code written by a stranger is still easy to find your way around at three in the morning.

The analogy stops at doing many things at once. A workbench does not run several jobs at the same time, and it cannot explain Go's way of handling waiting and concurrent work. That is a later part of the route, not something a picture on a bench can carry.

## The key ideas, before you start
<!-- bite: bc892887-694f-4b0a-8cad-0fcd800b0266 -->

Five ideas carry the whole subject. You don't need to remember them yet; each one gets its own lesson, named in brackets.

1. **Go is small on purpose.** It has few keywords and one standard formatting, so most Go code reads alike (lesson 02).
2. **A type meets an interface just by having its methods.** Nothing is declared; if it has the right methods, it fits (lesson 04).
3. **Errors are values you check.** A function hands back an error beside its result, and the caller decides what to do (lesson 05).
4. **Goroutines and channels.** A goroutine is a cheap function running alongside the others, and channels pass values safely between them (lessons 06 and 07).
5. **Context carries deadlines and cancelling.** It travels through every call, so slow work stops when the caller has given up (lesson 08).

## What you'll learn in this subject
<!-- bite: 509a0cff-1885-48ff-8302-82d9882eb7e1 -->

The route moves from the language, to getting things wrong safely, to concurrency, and then to working with Go day to day:

- **The language:** [[languages/02-go/01-why-go-and-the-toolchain|Why Go, and the Toolchain]]; [[languages/02-go/02-language-fundamentals|Language Fundamentals]]; [[languages/02-go/03-composite-types|Composite Types]]; [[languages/02-go/04-methods-and-interfaces|Methods and Interfaces]].
- **Getting things wrong safely:** [[languages/02-go/05-errors|Errors]].
- **Concurrency, the reason people choose Go:** [[languages/02-go/06-goroutines-and-channels|Goroutines and Channels]]; [[languages/02-go/07-concurrency-patterns|Concurrency Patterns]]; [[languages/02-go/08-context|Context]].
- **The rest of the language:** [[languages/02-go/09-generics|Generics]]; [[languages/02-go/10-the-standard-library|The Standard Library]].
- **Working with it:** [[languages/02-go/11-testing-and-benchmarking|Testing and Benchmarking]]; [[languages/02-go/12-modules-and-project-layout|Modules and Project Layout]]; [[languages/02-go/13-performance-and-runtime|Performance and the Runtime]].

By the end, the programs in view are the kind Go is chosen for: servers that handle many connections, tools for infrastructure, and services whose code a whole team must keep readable.

## Check your understanding
<!-- bite: 69865ea8-5b90-4d95-bc5a-66efc2455d97 -->

Try each one before you open the answer.

1. <!-- q: mcq id="b307bf65" -->
   What is Go mainly chosen for?
   - [x] Servers and tools that stay simple to build and read
   - [ ] Graphical applications with rich class hierarchies
   - [ ] Maximum expressiveness above all else

   <details><summary>Answer</summary>

   Servers and tools. Go trades expressiveness for a small language, fast builds and code a stranger can read.

   </details>

2. <!-- q: open id="574ffc93" -->
   In your own words, what does Go give up, and what does it get in return?

   <details><summary>Answer</summary>

   Model answer: Go gives up some expressiveness, including familiar features such as exceptions and inheritance. In return it aims for a small language that is fast to build, easy to read at scale, and workable when many engineers share one codebase.

   </details>

3. <!-- q: gap id="04cccb5e" answers="blocking;goroutines" -->
   In Go you write ___ code and it scales anyway, because concurrent tasks are carried by ___.

   <details><summary>Answer</summary>

   Blocking code, with goroutines carrying the concurrent tasks.

   </details>

## Before moving on
<!-- bite: 726cfa3e-0cc5-46ff-8813-4814f47dd96a -->

**Done when** you can say, in your own words and without looking: what Go is for, the route through this subject in its main groups, and the kinds of programs you will write. You should also be able to say what lesson 01 will add next.

**Next:** [[languages/02-go/01-why-go-and-the-toolchain|Why Go, and the Toolchain]]. It explains the design goals behind Go, names what Go deliberately leaves out, and sets up the single tool that replaces a whole pile of separate tools elsewhere.

## Related
<!-- bite: e6d78017-c950-47be-aaff-63444aef13cb -->

- [[languages/index|Languages]] — every language course, and which language suits which work.
- [[languages/02-go/01-why-go-and-the-toolchain|Why Go, and the Toolchain]] — the next lesson: design goals, omissions and setup.

## About this lesson
<!-- bite: 06570b3e-1def-4dfb-8ab5-5b969cc355e0 -->

**Level:** Beginner. **Covers:** what Go is, what it is for, and the route through this subject. **Sources:** the Go subject index and lesson 01.
