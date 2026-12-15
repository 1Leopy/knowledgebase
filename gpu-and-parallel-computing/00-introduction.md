---
id: a1456fc9-54de-4164-90c2-6fa8467bf615
---

# Introduction to GPU and Parallel Computing

A graphics processing unit is a processor built to do thousands of simple calculations at the same time, and parallel computing is splitting work so many processors can do it at once.

## Before you start
<!-- bite: 7c9fd3f6-b459-40e8-a58a-6198f54544ed -->

Solid programming is the starting point the index asks for, together with [[computer-architecture/index|Computer Architecture]], especially [[computer-architecture/09-the-memory-hierarchy|the memory hierarchy]]. The notes should be read in order: the first two are the ideas, the next three write and tune code, the sixth diagnoses speed, and the seventh uses many such processors together. Later work expects access to a graphics processing unit; this introduction itself needs none.

After this introduction you will be able to:

1. say, in your own words, why splitting work became the main way to get more speed;
2. explain why fast parallel work is not automatic, without mistaking this page for a lesson in the idea;
3. name the seven lessons in the route and the practice material the index lists after them.

## Think of it like this
<!-- bite: 150c1043-cb57-4aa6-b35d-d2753b0d9264 -->

Think of preparing food for a large gathering. One skilled cook can only chop so fast, however talented. A room full of helpers can each prepare one vegetable in parallel, and the meal arrives far sooner, provided everyone has ingredients, clear instructions and somewhere to put the finished work.

**Where the analogy stops working.** Helpers can each do a different task and improvise; parallel processors mostly do the same small calculation on many pieces of data, must be fed data in the order they can use, and gain nothing from the part of a job that must stay sequential. Moving data to and from the workers can cost more than the work itself.

## What graphics processing units and parallel computing are
<!-- bite: dc95fa06-e970-40ac-b8c7-71147008b93b -->

The index contrasts an ordinary processor, with a few clever cores each working through one task quickly, with a graphics processing unit, which has thousands of simpler ones. It was built to draw graphics, where millions of pixels each need the same small calculation; training artificial intelligence models turned out to be the same kind of work, vast amounts of identical arithmetic, which is why these processors now power almost all of that training.

Getting speed from one is not automatic. Much of the time the bottleneck is moving data to and from memory, not calculating. This introduction is orientation only: it does not teach why parallelism arose, which is the first lesson, and it only maps the route.

## What you'll learn in this subject
<!-- bite: 3ff07e82-3946-4391-bd9d-12fe5abbaab4 -->

The route is seven lessons in order. It opens with **Why Parallelism** and **GPU Architecture**, covering why processors stopped getting faster in the old way, how such a processor is organised, and when it is the wrong tool. Then **The Programming Model** and **Parallel Patterns** write the work and its standard building blocks, and **Memory and Data Movement** arranges data so the processor can read it quickly.

**Performance and the Roofline** diagnoses whether code is limited by calculation or by memory, and **Distributed and Multi-GPU** closes the route with training across many such processors and serving models at scale. The index also lists practice exercises and solutions after the notes.

## Check your understanding
<!-- bite: 9db689d8-7652-4fcd-8180-41a2d33fe8c6 -->

Try each one before you open the answer.

1. <!-- q: mcq id="922fdc76" -->
   What is a graphics processing unit built to do, in this subject's terms?

   - [x] Do thousands of simple calculations at the same time
   - [ ] Do one clever calculation at a time, as slowly as possible
   - [ ] Store programs permanently without memory
   - [ ] Replace every other kind of processor for every job

   <details><summary>Answer</summary>

   The first answer. Its thousands of simpler cores suit work where the same small calculation must be done on huge amounts of data, and they are the wrong tool for some other jobs.

   </details>

2. <!-- q: open id="bd56aa3a" -->
   In your own words, why does parallel speed not come automatically when work is split?

   <details><summary>Answer</summary>

   Model answer: some work must remain sequential, and data still has to reach the processors and results come back. If moving data or waiting dominates, adding workers does not speed the job up and can even make it slower.

   </details>

3. <!-- q: gap id="ebcef182" answers="parallel;memory" -->
   Splitting work so many processors can act at once is ___ computing, and its common bottleneck is moving data to and from ___.

   <details><summary>Answer</summary>

   Parallel computing, limited often by memory. The subject's route therefore spends as much effort on data movement and diagnosis as on the calculations themselves.

   </details>

## Before moving on
<!-- bite: fdd725b7-b197-40bd-801f-1c7cb2654e7f -->

Done when you can summarise the subject in your own words as doing the same small calculation on vast data at once, and can name why data movement decides whether that actually pays.

**Next:** [[gpu-and-parallel-computing/01-why-parallelism|Why Parallelism]]. That lesson explains why the old road to speed ended; this introduction only showed where the subject goes from there.

## Related
<!-- bite: 514b3fce-ace0-489a-b69f-42029440e3c7 -->

- [[gpu-and-parallel-computing/index|GPU and Parallel Computing index]]
- [[gpu-and-parallel-computing/01-why-parallelism|Why Parallelism]]

## About this lesson
<!-- bite: ccfa2acf-0379-431c-b28f-dd10a76f00e3 -->

**Level:** introductory orientation, for a reader with solid programming. **Covers:** what the subject is about, why the bottleneck is so often memory rather than calculation, and the seven-lesson route plus practice listed in the index. Orientation only; it teaches no first topic.

**Sources:** the subject index for the definition, prerequisites, route and practice material, and the first lesson's title and place at the head of the route.
