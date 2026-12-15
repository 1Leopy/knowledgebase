---
id: 17e8f055-f860-44db-b189-35b7386bb4ef
---

# Introduction to Frontend

The frontend is the part of an app you see and touch: the screens, buttons, text and pictures, and everything that happens when you click or type. On a website, it is what your browser shows you, built from three languages every browser understands. This introduction builds no page and installs nothing. It puts you on the map before the first core lesson, and it keeps this core subject apart from the framework subjects beneath it.

## Before you start
<!-- bite: 11a81053-a154-4ccd-84a8-b765a539af63 -->

No earlier frontend work is assumed. Basic programming helps for the part that makes a page respond, so [[programming-fundamentals/index|Programming Fundamentals]] is a useful companion, but the first core lesson does not require it. If you have never built a web page, this subject starts there.

After this introduction you will be able to:

- say what a frontend is, in your own words;
- name the three languages underneath every page;
- name the parts of the core route in order;
- say that framework subjects exist beneath the core, with introductions of their own.

## Think of it like this
<!-- bite: be350eef-17fe-4671-a84b-58d07ea1b784 -->

Think of a shopfront inside a market hall. The shelves, signs and counter are what is there. The paint, lighting and layout decide how it looks. The assistants who answer, fetch and carry things out are what happens when you ask. A shop needs all three, and a web page does too: structure, look and response.

**Where the analogy stops working:** shelves in a shop stay where you put them, while a page can rearrange itself in front of you. Press a button and the structure can change without reloading anything. That moving part is also why this subject spends so much time on the information a page keeps track of.

## What a frontend is
<!-- bite: 336384d0-c063-449c-9262-37e0daeec499 -->

A frontend is the part of an app that runs in the user's browser and meets the user directly. HTML describes what is on the page, CSS describes how it looks, and JavaScript makes it respond to clicks, typing and scrolling, and fetches new information without reloading the page. For anything it cannot do alone, such as logging you in or saving an order, the frontend talks to a backend.

Frontend work is harder than it looks because your code runs on someone else's device, on a cheap phone or a fast laptop, over a strong or weak connection, for a user who may be in a hurry or using a screen reader. This core subject teaches the ideas that are true whichever tool you use. Beneath it sit seven framework subjects, covering React, Next.js, styling tools, content editing, animation and 3D graphics in the browser. Each has its own introduction. This one routes only the core above them and does not repeat those introductions.

## What you'll learn in this subject
<!-- bite: 7651b3f5-c24e-4cb1-bf6f-5e56f0341850 -->

This root introduction comes before the first core lesson, even though that first lesson also begins with a zero in its name inside its own section. The core route, in reading order, is:

- **Your First Web Page**, then **What a Frontend Actually Is** and **The Browser and the DOM**: build one small page, then see what a browser does with it.
- **Building Pages from Pieces**: break a page into reusable pieces called components.
- **Keeping Track of Information**: the state a page remembers, fetching data from a backend, and designing content other people edit.
- **Making It Look Right** and **Making It Work for Everyone**: keep styles from fighting each other, and make pages usable with keyboards and screen readers.
- **Where the Page Gets Built**: building a page in the browser, on a server, or ahead of time, and the waking-up gap between them.
- **Practices**: habits that keep a frontend healthy, measuring speed, and testing automatically.

One core lesson in the foundations group, the JavaScript basics lesson, is still marked as coming soon. The rest of the core route above is written.

## Check your understanding
<!-- bite: bd2d7ddf-0a5e-49f0-a252-d18b3d62797f -->

Try each one before you open the answer.

1. <!-- q: mcq id="c91f3034" -->
   Why is frontend work harder than it looks on your own laptop?
   - [x] Your code runs on other people's devices and connections, for users you did not choose
   - [ ] Browsers refuse to show pages built from the three basic languages
   - [ ] A frontend never needs anything from a backend

   <details><summary>Answer</summary>

   The user's device, connection, screen and way of reading are all unknown. Much of this subject is about working well for all of them, not just for your laptop.

   </details>

2. <!-- q: gap id="1fa19309" answers="CSS" -->
   HTML describes what is on the page, and ___ describes how it looks: colours, sizes, spacing and layout.

   <details><summary>Answer</summary>

   CSS. Structure, look and response are the three jobs underneath every page, whatever framework later produces them.

   </details>

3. <!-- q: open id="9a10b0c7" -->
   In your own words, how does this core subject differ from the framework subjects beneath it?

   <details><summary>Answer</summary>

   Model answer: the core teaches ideas that are true in any framework, such as components, state and rendering. The seven framework subjects beneath it show how a particular tool does those ideas, and each has its own introduction.

   </details>

## Before moving on
<!-- bite: 317293f6-8298-4cce-95e9-3fbc146f12d3 -->

**Done when** you can summarise this subject in your own words: what a frontend is, the three languages under every page, and the core route in order.

**Next:** [[frontend/01-foundations/00-your-first-web-page|Your First Web Page]] is the first core lesson by the index. Its name begins with a zero inside the foundations section, and this root introduction still comes before it.

## Related
<!-- bite: 48f5a27f-c60b-46a6-9d3c-fa717f7f702c -->

- [[frontend/index|Frontend]] — the core subject index, with the full reading order.
- [[frontend/01-foundations/00-your-first-web-page|Your First Web Page]] — the first core lesson after this introduction.

## About this lesson
<!-- bite: a25f279c-1eb2-4ffd-abcb-574b5275b921 -->

**Level:** beginner orientation for the core subject. **Covers:** what a frontend is, the three languages beneath it, the core route, and the framework subjects beneath the core. It builds no page, installs nothing, and teaches no first topic. **Sources:** the [[frontend/index|subject index]] for the definition and route, and [[frontend/01-foundations/00-your-first-web-page|Your First Web Page]] for the opening lesson it hands you to.
