---
id: add5ac94-5161-48ce-b83b-a7070d478bfa
---

# Introduction to Networking

**Networking is how computers send information to each other.**

This short lesson is only a map. It says what a network does, in layers a beginner can follow, and what route this subject takes from the wire to the web, so the first lesson can get straight to packets and layering. Nothing is sent and no tool is run here.

## Before you start
<!-- bite: 552bea0f-3b4c-4194-a108-6fe74f320cc5 -->

No earlier subject in this vault is required. The subject assumes only that you have used the web as a user. Neighbouring subjects cover setting things up, and attacks and defences; this one explains why things work, and reading it first makes those two easier.

After this lesson you will be able to:

- say in your own words what networking is and what a packet is for;
- describe, in order, what happens between typing a web address and seeing a page, at a level a beginner could follow;
- name the four parts of the route and what each part is chiefly about;
- say what to do alongside the reading, so the ideas become observations rather than slogans.

Read the parts in order. The index names the second part as the heart of the course, and later parts assume it.

## Think of it like this
<!-- bite: 4457131f-3674-4d9d-8bd7-82688912ba54 -->

Think of sending a long letter by ordinary post instead of reserving a private road. You chop the letter into numbered postcards, each carrying an address, and drop them into the general mail. Each postcard finds much of its own way, shares the roads with everyone else's mail, and may arrive late, out of order, or not at all. At the far end, somebody reassembles the numbered pieces into the letter you meant to send.

Where the analogy stops working: postcards are handled by people and firms with their own rules, while packets are handled by layered rules that every machine follows automatically. The subject is largely about those layers, what each one promises, what it refuses to promise, and who repairs the damage when a piece goes missing.

## What Networking is
<!-- bite: dba6dbdb-0943-4e2d-a8df-b5221bccde13 -->

Networking is the set of agreed rules and layered machinery by which computers send information to each other across wires, radio links, and the wider internet. A message is broken into packets. Each packet carries an address, passes from machine to machine, and is reassembled at its destination, even if pieces were lost or arrived jumbled. Protocols are the agreements that make the pieces arrive complete, reach the right program on the right machine, and stay private where privacy is required.

Layering is the idea that makes the whole thing buildable. Each layer does one job and relies on the layer below it, from signals, to the next machine, to a host anywhere, to reliable delivery to the right program, to meaning in an application. Because the middle does as little as possible, reliability and meaning are handled at the ends.

To understand networking here is to walk one request from name to answer, layer by layer, saying what can go wrong at each layer.

## What you'll learn in this subject
<!-- bite: 8ad9c428-7347-48c5-b8be-65133c6591f5 -->

The route, in the order the index presents it:

1. **Part A: How a Message Reaches the Next Machine** — what a network is, the link layer on a local network, addressing and subnetting including how many devices share one public address, and routing across the internet.
2. **Part B: Getting Messages There Reliably** — the simplest sending with no guarantees and ports, how reliable connections open and close, how lost pieces are resent, how flow and congestion are controlled so the whole network does not jam, and how programs actually open connections.
3. **Part C: Names, Security and the Web** — how names become addresses, the language browsers and servers speak and how it has evolved, how encrypted web traffic stays private and proves identity, and the newest transport built for speed, especially on phones.
4. **Part D: Speed and Fixing Problems** — the boxes that sit in the middle of connections and the problems they cause, what makes a connection fast or slow and why distance matters, and finding what is broken layer by layer with real tools.

The index pairs the reading with watching traffic happen on your own machine and with building small servers, so several lessons are meant to be read beside an observation rather than alone.

## Check your understanding
<!-- bite: c64427c0-e4c1-4cf0-b8fd-c6328914a588 -->

Try each one before you open the answer.

1. <!-- q: mcq id="37620563" -->
   In the postcard picture, what does the receiving end have to do that a reserved private road would not have required?
   - [x] Reassemble numbered pieces that may have arrived late, out of order, or not at all
   - [ ] Book the road in advance and keep it empty while thinking
   - [ ] Pay for a pair of wires that only this conversation may use

   <details><summary>Answer</summary>

   Reassemble the pieces. Packet sending shares capacity and routes each piece independently, so order, completeness, and loss become the receiver's problem to repair.

   </details>

2. <!-- q: open id="b455e9d3" -->
   In your own words, why is networking organised in layers rather than as one single piece of machinery?

   <details><summary>Answer</summary>

   Model answer: each layer solves exactly one problem using only the layer below it, so any program can talk over any physical medium across any number of other networks. One combined design would have to solve every problem at once and could not be built or changed piece by piece.

   </details>

3. <!-- q: gap id="60523748" answers="packets" -->
   A message is broken into small pieces called ___ and sent out to be reassembled at the far end.

   <details><summary>Answer</summary>

   Packets. Each packet carries an address and finds much of its own way from machine to machine.

   </details>

## Before moving on
<!-- bite: a6d1a9b0-4223-48ba-820f-aa0278d93788 -->

Done when you can summarise in your own words, without looking: what networking is, why messages travel as packets, what layering buys, and the four parts of the route with the second part named as the heart of the course.

**Next:** [[networking/01-what-a-network-is|What a Network Actually Is]]. It introduces packets, layering, and what happens when you load a webpage, the two ideas the whole course is built on.

## Related
<!-- bite: 3e168889-6e99-4270-8d6e-6e376f7537bd -->

- [[networking/index|Networking]] — the subject index, with the full four-part route and its practice suggestions.
- [[networking/01-what-a-network-is|What a Network Actually Is]] — the first lesson: packets, layers, and loading a webpage.

## About this lesson
<!-- bite: b8c71e9e-105d-4b23-a9a8-7e2fc3ec6768 -->

**Level:** Beginner. **Covers:** Orientation only: what networking is, the packet and layering pictures in plain words, and the four-part route from reaching the next machine to names, security, speed, and fixing problems. Nothing is sent and no diagnostic tool is run here. **Sources:** the Networking subject index and its first lesson, What a Network Actually Is.
