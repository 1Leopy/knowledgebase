---
id: 1774959e-2511-4319-9777-862ca1ed886c
---

# Introduction to How Computers Work

A computer is a machine made of billions of tiny electrical switches, and this subject shows how switching electricity on and off adds up to apps, games and websites. Most programming courses never explain how one leads to the other, so the machine stays a mystery that just runs your code. This introduction builds no circuit and installs nothing. It puts you on the map before the first lesson.

## Before you start
<!-- bite: def1a131-e3aa-46f6-bb2f-a8954d4fc501 -->

You need basic arithmetic, basic algebra, and comfort reading a short program. That is all. No electronics and no physics beyond secondary school are assumed, and no equipment is needed, because exercises are done on paper or in a free logic simulator. [[programming-fundamentals/index|Programming Fundamentals]] is the companion for reading programs, and [[mathematics/index|Mathematics]] is where other maths topics are linked when lessons need them. One topic from another subject is worth reading early: how computers store negative numbers, in [[computer-architecture/02-data-representation|Data Representation]].

After this introduction you will be able to:

- say what this subject builds up, layer by layer;
- name the stages and their order;
- say what you need before the first lesson;
- know what you will be able to explain by the end.

## Think of it like this
<!-- bite: a1577a3e-0a1e-46e7-af78-58afa998a7b8 -->

Think of a wall of tiny light switches, each one able to be simply on or off. One switch alone can only say yes or no. Wire switches together so that some control others, and the patterns of on and off can add numbers, remember a result, and follow a list of instructions. The whole machine is that idea, repeated at enormous scale and speed.

**Where the analogy stops working:** switches on a wall do not decide anything, remember anything, or fetch instructions by themselves. Those abilities appear only when switches are combined into gates, gates into circuits that calculate and remember, and circuits into a processor. This subject builds each of those layers from the one below, and never uses a layer before you have seen how it is built.

## What this subject is
<!-- bite: 8de16ea7-3c03-4ac3-9fe9-a34cad2abb01 -->

This subject starts at the very bottom, with electricity flowing through materials, and builds upwards one layer at a time. Electricity is pushed around in silicon, silicon is made into transistors that act as tiny switches, switches are wired into logic gates that make simple yes and no decisions, and gates are combined into circuits that add numbers and remember them. Those circuits become a processor that follows instructions, and instructions come from programs in languages that a compiler translates.

The course has three stages. The first stage, from electricity to memory, is written here and must be read in order. The second stage is a route through the upper layers in other subjects. The third stage is a design project: you design your own simple computer, then write software for it, so the bottom-up and top-down halves meet.

## What you'll learn in this subject
<!-- bite: 24cd68cc-8272-4177-89ec-962abbe3dc1d -->

Go in order through the first stage. Each part depends on the one before it:

- **Electricity**: **Charge, Current and Voltage**, resistance, circuit laws, signals and time, and how messy voltages become a clean zero or one.
- **Why Chips Are Made of Silicon**: atoms, the crystal, energy bands, doping, and one-way junctions.
- **The Transistor**: the switch at the heart of every computer, and how billions of them are printed onto a chip.
- **From Switches to Logic**: gates built from transistors, the maths of true and false, and finding the smallest circuit for a job.
- **Circuits That Calculate** and **Circuits That Remember**: choosing circuits, adders, the arithmetic core, then latches, registers and memory chips.
- **The Bridge** and **Design Your Own Computer**: a route into the upper layers, then designing your own processor and its instructions.

By the end you will be able to follow one line of code all the way down to switches turning on and off, and explain each layer in between without hand-waving.

## Check your understanding
<!-- bite: 8f36047a-ce85-4f31-83cd-75f2a326a3db -->

Try each one before you open the answer.

1. <!-- q: mcq id="f9f6aea9" -->
   In what order does this subject build a computer?
   - [x] Electricity, then silicon and transistors, then logic, then circuits, then a processor and programs
   - [ ] Programs first, then a processor, then whatever electronics supports them
   - [ ] All layers at once, so you can use each one immediately

   <details><summary>Answer</summary>

   Bottom-up, one layer at a time. You never use a layer until you have seen how it is built from the one below it.

   </details>

2. <!-- q: gap id="10a6e266" answers="remember" -->
   Gates are combined into circuits that can add numbers and ___ them.

   <details><summary>Answer</summary>

   Remember. Feeding a circuit's output back into itself is the big leap that lets circuits store numbers, and then step through a program.

   </details>

3. <!-- q: open id="76a96b62" -->
   In your own words, why does the course insist on starting with electricity rather than with programs?

   <details><summary>Answer</summary>

   Model answer: programs only mean something because a physical quantity can be pushed around, switched quickly and detected. Starting with electricity shows what is actually being pushed, and each higher layer then explains how the one below it makes programs possible.

   </details>

## Before moving on
<!-- bite: 488d37b1-4716-417b-9308-2e6b5f70b8d5 -->

**Done when** you can summarise this subject in your own words: the layer-by-layer build, the three stages in order, and what you need before the first lesson.

**Next:** [[how-computers-work/01-electricity/01-charge-current-and-voltage|Charge, Current and Voltage]] is the first lesson, about what is moving in a wire and what voltage means.

## Related
<!-- bite: 74689bd6-f0f7-4f55-b427-40092a52e782 -->

- [[how-computers-work/index|How Computers Work]] — the subject index, with the full reading order.
- [[how-computers-work/01-electricity/01-charge-current-and-voltage|Charge, Current and Voltage]] — the first lesson after this introduction.

## About this lesson
<!-- bite: 08518c0e-cae4-4546-b9a5-f69535690bcc -->

**Level:** beginner orientation. **Covers:** the layer-by-layer idea, the three stages, and the starting prerequisites. It builds no circuit, installs nothing, and teaches no first topic. **Sources:** the [[how-computers-work/index|subject index]] for the definition, stages and prerequisites, and [[how-computers-work/01-electricity/01-charge-current-and-voltage|Charge, Current and Voltage]] for the first lesson it hands you to.
