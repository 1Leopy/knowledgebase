---
id: 9a6bf032-ee0f-43f2-be55-28a7ee8ce93e
---

# Introduction to Mobile

**Mobile development is building apps for phones and tablets: the apps you install from an app store.**

This short lesson is only a map. It says what makes phone apps different from websites, and what route this subject takes, so the first lesson can get straight to those differences. Nothing is installed and no app is built here.

## Before you start
<!-- bite: 2e66a730-13c6-4888-9e8c-987c3ea66e13 -->

The index asks for basic programming first, taught in [[programming-fundamentals/index|Programming Fundamentals]]. Some [[frontend/index|Frontend]] experience helps, because modern mobile screens are built in a similar declarative way to modern web screens, but it is not presented as a hard requirement.

After this lesson you will be able to:

- say in your own words what mobile development is;
- name the limits a phone puts on an app that shape the whole route;
- name the route through the core lessons in its main groups;
- say what to decide, and what to read, before you commit to one platform or to both.

Start with the first three core lessons, which the index presents as the limits phones put on you. Everything after them works within those limits.

## Think of it like this
<!-- bite: 5064e141-e3d2-48d3-9303-bd347528c2b5 -->

Think of building a shop instead of a website. A website sits in a building you control, plugged in, with reliable power and a staff member always present. A phone app is a market stall packed up and carried away between customers: it runs on a battery, it can be folded away the moment its owner turns to something else, it may have no connection to the rest of the market, and the market owner can refuse to let it set up at all.

Where the analogy stops working: a stall does not resume itself where it stopped, and a phone app is expected to look as though nothing interrupted it. Restoring the user's place and keeping work safe while closed occupy much of the route.

## What Mobile is
<!-- bite: 358d1301-8b13-4384-a967-2ddc124b21c4 -->

Mobile is building apps for the two main platforms. You can build separately for each using its own language, or build one app for both using a shared framework. The subject covers both choices.

What makes the subject different from websites is loss of control. The operating system can pause or close your app, refuse background work, and deny access to the camera, location, and contacts. Networks come and go, and Apple and Google review every app before publication. An app that ignores those facts may still lose user work or fail review.

The core lessons are platform-neutral. The index separately presents framework guides for the individual platforms and shared frameworks, so you can enter a specific platform after the core ideas are in place.

## What you'll learn in this subject
<!-- bite: f54fb0e0-8241-494d-8ef4-be84916b7f85 -->

The core route, in the order the index presents it:

1. **What Makes Mobile Different** — the limits of building for phones, and what is actually nicer than on the web.
2. **The Two Platforms** — the two systems compared on what affects your work, how much they share, and where to start.
3. **The App Lifecycle** — the phone decides when your app runs, pauses, and ends, and how to make sure the user loses nothing.
4. **Declarative UI** — building screens by describing what they should look like for the current data.
5. **State and Architecture** — organising an app's code and data in the way both platforms now recommend.
6. **Navigation** — moving between screens, the back behaviour, and opening the right screen from a link.
7. **Data and Offline-First** — keeping data on the phone first so the app works without a connection, then syncing it.
8. **Networking on Mobile** — slow, costly phone networks, and designing for apps used for years.
9. **Permissions and Privacy** — asking for sensitive access in a way users accept.
10. **Background Work and Push** — what an app can do off screen, and push notifications.
11. **Performance and Battery** — starting quickly, scrolling smoothly, and where battery goes.
12. **Security on the Device** — hardware someone else controls, so the server must check everything.
13. **Release and Distribution** — store review, releasing to a few users first, and switches built in early.
14. **Native vs Cross-Platform** — separate apps against one app for both, based on team and app.

The index also presents framework guides for the individual platforms and shared building. This introduction routes only the core lessons above.

## Check your understanding
<!-- bite: 0b6ff3c9-f8f2-4faa-8581-a7db72ae5bf2 -->

Try each one before you open the answer.

1. <!-- q: mcq id="e6c7f57d" -->
   What is the single largest difference between a phone app and a website, on this subject's account?
   - [x] The phone's system can pause or close your app at any moment without asking
   - [ ] Phone screens are always smaller than desktop screens
   - [ ] Phone apps never need a network connection

   <details><summary>Answer</summary>

   The operating system is in charge of when an app runs, pauses, and ends. Saving work so the user loses nothing when that happens is a core requirement, not polish.

   </details>

2. <!-- q: open id="20a49a49" -->
   In your own words, why does the index put offline behaviour near the centre of the route rather than at the end?

   <details><summary>Answer</summary>

   Model answer: phone networks are unreliable as the normal case, so keeping data on the phone first and syncing when a connection returns is a design decision. Retrofitting that behaviour after assuming a network is far more expensive than designing for it from the start.

   </details>

3. <!-- q: gap id="9ebe8641" answers="offline-first" -->
   The core design decision in this subject is to keep data on the phone first: in the index's term, design ___.

   <details><summary>Answer</summary>

   Offline-first. The app keeps working without a connection and syncs when the connection comes back.

   </details>

## Before moving on
<!-- bite: 4d0a538d-989d-4823-8cb6-30a907bf1f91 -->

Done when you can summarise in your own words, without looking: what mobile development is, the limits a phone puts on an app, the core route in its main groups, and the separate-app against one-app choice you will eventually have to make.

**Next:** [[mobile/01-what-makes-mobile-different|What Makes Mobile Different]]. It lays out the six limits of building for phones and what changes compared with the web.

## Related
<!-- bite: 477dec66-c697-495e-96e2-16a37b9a0321 -->

- [[mobile/index|Mobile]] — the subject index, with the full core list, the framework guides it presents, and its practice material.
- [[mobile/01-what-makes-mobile-different|What Makes Mobile Different]] — the first core lesson: the six limits of building for phones.

## About this lesson
<!-- bite: f0ddba56-002c-42e8-9e60-2ab106a517b8 -->

**Level:** Beginner. **Covers:** Orientation only: what mobile development is, why phones limit what an app may assume, and the core route through this subject. The framework folders named in the index are mentioned only as the index presents them, with no claim about their lesson contents, because this introduction has no lessons or introductions of its own to route there. Nothing is installed and no app is built here. **Sources:** the Mobile subject index and its first core lesson, What Makes Mobile Different.
