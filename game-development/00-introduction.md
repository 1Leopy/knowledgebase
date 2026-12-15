---
id: 02f3452d-3eb5-4f1e-8dd3-aaae750c02c4
---

# Introduction to Game Development

Game development is making video games: designing how they play, then writing the software that draws the world, moves things, runs the characters and responds to the player, dozens of times every second. What makes games special as software is the clock. Each new picture has a tiny budget of time, and missing it is visible at once. This introduction builds no game and installs nothing. It puts you on the map before the first core lesson.

## Before you start
<!-- bite: 92d190bd-8afb-4ea7-b9ce-8f2e914936a7 -->

Bring basic programming, covered by [[programming-fundamentals/index|Programming Fundamentals]], and some comfort with vectors, covered by [[mathematics/04-linear-algebra/index|Vectors]]. You do not need an engine before you start, because this core subject teaches every idea once, without any engine, and the tool subjects beneath it come later.

After this introduction you will be able to:

- say what game development is, in your own words;
- name the frame budget problem in plain words;
- name the parts of the core route in order;
- say that engine and library subjects exist beneath the core, with introductions of their own.

## Think of it like this
<!-- bite: 941672b5-b186-4138-9086-a1833f44278f -->

Think of an artist flipping a thick pad of drawings. Turn the pages slowly and the figure crawls. Turn them fast and steady enough and the figure moves. A game is that pad with a strict rule: a fresh drawing must be ready every fraction of a second, every time, while the player is also pushing buttons.

**Where the analogy stops working:** a flip-book artist only draws pictures. A game must also read the controls, move everything, decide what touches what, and work out what the enemies should do, all inside the same sliver of time. That is why games fake and skip things aggressively instead of calculating a perfect world.

## What game development is
<!-- bite: c466e321-447c-4408-9fc8-8ce16f49bb0c -->

Game development is software engineering under a hard time limit, in service of a goal that is felt rather than proved: the game must be fun and look smooth. To look smooth, a game must draw a new picture about sixty times a second, which leaves roughly sixteen thousandths of a second per frame for everything. One slow frame is a visible stutter, so the slowest frame is what players feel, and the worst case is the experience.

Most of game programming is techniques for fitting a world into that budget: running the logic in steady steps, faking things that look right instead of calculating them exactly, and skipping anything the player cannot see. This core subject teaches those ideas once. Beneath it sit six tool subjects, three engines and three libraries, and each builds the same two games its own way. Each already has its own introduction, so this one routes only the core above them and does not repeat those introductions.

## What you'll learn in this subject
<!-- bite: 82c6cb27-fb14-4f81-81b7-5c1135796a50 -->

Read the core in order. Each lesson uses only what came before. The route falls into these parts:

- **Foundations**: **What Game Development Actually Is**, **Engines and the Game Loop**, **Frame Time and Delta Time** and **The Fixed Timestep**.
- **A 2D Game, Idea by Idea**: input, movement and gravity, tile maps, collision, game feel, cameras, animation, enemy behaviour, sound, menus, saving, performance and shipping a first game.
- **A 3D Game, Idea by Idea**: space and transforms, drawing a 3D world, cameras and controllers, graphics budgets, shaders, physics, and enemies that find their way.
- **Beyond One Player**: multiplayer over a network, tools and keeping a project small enough to finish, and getting started from the smallest games upward.

By the end you will be able to explain the loop every game runs, build movement and collision that feel fair, find what is slowing a game down, and plan a game you can actually finish.

## Check your understanding
<!-- bite: fe401e72-088b-457e-a047-d874ec296ca5 -->

Try each one before you open the answer.

1. <!-- q: mcq id="dfff326f" -->
   Why does one slow frame matter so much in a game?
   - [x] The player sees it as a stutter, so the slowest frame is what the experience feels like
   - [ ] Games are allowed to pause until the frame is ready
   - [ ] Only the average frame speed is ever noticeable

   <details><summary>Answer</summary>

   Every frame has the same tiny budget, and missing it shows at once. In most other software the average matters. In games the worst case is the product.

   </details>

2. <!-- q: gap id="973e9853" answers="slowest" -->
   The key idea to remember is that the ___ frame is what players feel.

   <details><summary>Answer</summary>

   Slowest. That is why this subject measures frames and fixes the bad ones instead of polishing the average.

   </details>

3. <!-- q: open id="14750c89" -->
   In your own words, why does game code so often fake movement instead of calculating it exactly?

   <details><summary>Answer</summary>

   Model answer: the aim is believable at full speed inside a tiny time budget, not a proof of perfect physics. A convincing approximation that fits every frame beats an exact calculation that stutters.

   </details>

## Before moving on
<!-- bite: 5d9592d7-bb9b-4da9-a2f9-f7fc406ffbfc -->

**Done when** you can summarise game development in your own words: the frame budget, why the worst frame matters, and the parts of the core route in order.

**Next:** [[game-development/01-what-game-development-actually-is|01 — What Game Development Actually Is]] is the first core lesson, about the time budget that shapes all game code.

## Related
<!-- bite: f1b7e245-6e63-4d98-99f3-739566434bce -->

- [[game-development/index|Game Development]] — the core subject index, with the full reading order.
- [[game-development/01-what-game-development-actually-is|01 — What Game Development Actually Is]] — the first core lesson after this introduction.

## About this lesson
<!-- bite: fc1a2079-6e16-49f6-bf1d-b4b9b1ffb0a1 -->

**Level:** beginner orientation for the core subject. **Covers:** what game development is, the frame budget, the core route, and the engine and library subjects beneath the core. It builds no game, installs nothing, and teaches no first topic. **Sources:** the [[game-development/index|subject index]] for the definition and route, and [[game-development/01-what-game-development-actually-is|01 — What Game Development Actually Is]] for the opening lesson it hands you to.
