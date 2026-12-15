---
id: fa40e05f-9c38-4147-ab05-44ff5693c42b
---

# Introduction to Electron

Electron is a way of building a desktop app around a web page: you write the interface as a web page and the logic in JavaScript or TypeScript, and Electron bundles its own browser engine to display it.

## Before you start
<!-- bite: 7fac3057-14ef-4e43-abb0-ed158cabcea0 -->

The ideas behind every desktop framework are taught once in the core material: start with [[desktop/index|Desktop]] for what a desktop app is and how it differs from a website. The next lesson, 01 — Installing and Setting Up Electron, is planned around the language and tools Electron needs, an editor, and the `mama-put-till` project, with a check that an empty window opens. This introduction installs none of that; it only names what to have ready before that lesson.

The subject index pitches this as intermediate work combining a web interface with Node, the JavaScript runtime running the logic side. Check that starting point in the core reading and the index first.

After this introduction you will be able to:

- say what Electron is for, in your own words;
- name the route through this subject, from setting up to shipping;
- say what you will build: Mama Put Till, the counter app for a roadside food seller;
- know what to ready before lesson 01: core reading, language, tools and editor.

## Think of it like this
<!-- bite: 34c78698-a3ba-41c7-925b-ca68eeb98530 -->

Think of an Electron app as a food truck that brings its own kitchen, so the same stall sets up identically in any car park. Customers read the menu; they do not ask how the kitchen is wired.

Your web page is the menu and counter. The bundled browser engine is the kitchen that comes with the truck, included so the page renders the same way everywhere.

**Where the analogy stops working.** A real kitchen is maintained, and so is a bundled browser: it uses memory, enlarges the download, and its security flaws become yours. Updates are yours to ship too.

## What Electron is
<!-- bite: 4c461436-f099-42f0-967a-f34b22314d01 -->

Electron sits on the desktop core: a display part and a logic part on the user's computer, with the display part a web page and the logic part running in Node.

The index describes three pieces. A main process owns windows, menus, files and system facilities. A renderer — one per window — shows the web interface and should have no direct access to the logic side. A preload script bridges them, exposing only a narrow, deliberate set of requests. That split exists because the window shows content you must not fully trust.

Why does it exist? It lets web developers ship a desktop app with the same rendering everywhere: one bundled browser engine means one set of rendering surprises. The price, honestly: a whole browser per app is heavy in size and memory, and keeping it updated is your responsibility. Its lighter sibling Tauri reuses the operating system's webview instead — identical rendering against smaller programs. Security is the standing warning: in Electron it is largely opt-in, and the index stresses that direct renderer access is where apps get compromised. A later lesson covers that; this introduction only flags it.

## What you'll learn in this subject
<!-- bite: 072e1e25-9ccc-4aad-9f36-b42229b08dc5 -->

This subject builds one real app from the first lesson to the last: **Mama Put Till**, the counter app for the roadside food seller whose backend the backend frameworks build. It takes orders with no internet, prints receipts, shows the kitchen new orders live, and syncs to the Mama Put API — its application programming interface, the service the till talks to — when the connection comes back. Every desktop framework builds it in the same order, so they compare.

The route, taken from the subject index, is:

- **Getting set up, then the first window:** installing and setting up; your first Electron app and one click's journey from mouse to code; windows and layout; input and shortcuts; menus and the tray; structuring the app.
- **The till's insides:** state and data flow; the app's split and messages across it; local data; settings and files; talking to the Mama Put service; offline orders, conflicts and retries.
- **The counter:** taking orders, payments, printing receipts, the live kitchen screen, notifications.
- **Quality:** accessibility, themes and high-density screens, security, testing the logic and through the real windows, performance and size, logs and crash reports.
- **Shipping:** packaging and installers, code signing, safe self-updating, automated builds for every platform.

Most of those lessons are still stubs, marked *Coming soon* in the index. This introduction routes you through the planned list honestly; it does not pretend the stops are already written.

## Check your understanding
<!-- bite: 6ad59b96-74fa-47cf-897c-f232c668dafd -->

Try each one before you open the answer.

1. <!-- q: mcq id="8dc57370" -->
   An app has a main part that owns windows and files, a separate renderer per window that shows the web interface, and a narrow bridge script between them. What is the bridge for?

   - [x] Exposing only a deliberate set of things the renderer may request
   - [ ] Giving the renderer unrestricted access to the main part
   - [ ] Replacing the web interface with native controls

   <details><summary>Answer</summary>

   The bridge exposes only chosen requests. The renderer displays content you must not fully trust, so it should not reach the privileged side directly.

   </details>

2. <!-- q: open id="4780c840" -->
   In your own words, what will you build across this subject, and what is it for?

   <details><summary>Answer</summary>

   Mama Put Till, the counter app for a roadside food seller: it takes orders with no internet, prints receipts, shows the kitchen new orders live, and syncs to the Mama Put API when the connection returns.

   </details>

3. <!-- q: gap id="2de9a1cc" answers="Chromium" -->
   Electron bundles the ___ browser engine, which is why its rendering is the same on every platform.

   <details><summary>Answer</summary>

   Chromium. Shipping the same engine everywhere is the genuine technical win over reusing each operating system's different webview.

   </details>

## Before moving on
<!-- bite: 26a70de5-3395-4445-a853-7e37b3803a0b -->

**Done when** you can summarise this subject in your own words: what Electron is for, the route from setting up to shipping, and the Mama Put Till app you will build — and you know what lesson 01 will ask you to ready.

**Next:** [[desktop/frameworks/electron/01-installing-and-setting-up-electron|01 — Installing and Setting Up Electron]] gets the tool working. That lesson is still a stub, so expect a planned lesson there rather than a written one.

## Related
<!-- bite: 0bd50b47-c202-496c-a2e7-95a835d64dd8 -->

- [[desktop/frameworks/index|All desktop frameworks]] · [[desktop/frameworks/electron/index|Electron subject index]]
- [[desktop/frameworks/electron/01-installing-and-setting-up-electron|01 — Installing and Setting Up Electron]]
- [[desktop/index|Desktop]]: the core ideas this subject builds on

## About this lesson
<!-- bite: 82612811-18fe-4909-91c0-cc725256c12a -->

**Level:** intermediate orientation. **Covers:** what Electron is, why it exists, and the route through this subject only — it installs nothing and teaches no first topic. **Sources:** the [[desktop/frameworks/electron/index|Electron subject index]] for the definition and lesson route, its source line citing the Electron documentation, and the planned 01 stub for what to ready before it. Most lessons on that route are still stubs.
