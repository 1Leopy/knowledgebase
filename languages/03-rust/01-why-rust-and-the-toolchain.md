---
id: d15d4d2d-862c-4044-bc0f-1af5799ccf7c
---

# Why Rust, and the Toolchain

**Rust is a programming language that checks memory safety at compile time with no garbage collector, and cargo is the one tool that builds, checks and runs its programs.**

## Before you start
<!-- bite: be7f9b4e-8d4b-4c14-bc15-f91c5d62f2c1 -->

You need the orientation in [[languages/03-rust/00-introduction|00 — Introduction to Rust]] and the shared programming ideas in [[programming-fundamentals/index|Programming Fundamentals]]: variables, loops and functions. You should be able to open a terminal, make a folder, move into it and run a command there. No Rust is assumed yet: the install steps below check what your machine already has before anything gets installed.

After this lesson you will be able to:

1. Explain the old choice between managing memory by hand and accepting a garbage collector, and what Rust claims instead.
2. Check which rustc and cargo versions your machine has, record them, and install the toolchain only if the check fails.
3. Create the `bill/` cargo project, and run, build, check, test, format and lint the program inside it.
4. Read a real compiler error properly, naming the rule it points at instead of skimming for a line number.

## What the Rust toolchain is
<!-- bite: 27b5dc46-4710-4dcc-adce-7513cbfb5139 -->

In the introduction you met the strict proofreader: someone who will not let a page go to print until it is accounted for. But who does that checking while you write, and with what tools? Three named pieces do the work here. `rustc` is the compiler: it turns your source into a program and refuses code that breaks the memory rules. `cargo` is the everyday tool you type: it builds, runs, tests, formats and documents the project around the compiler. `rustup` stands behind both and manages installs of the toolchains themselves, stable or nightly. This lesson sets those three up and makes the small `bill/` program they will carry all the way to lesson 05, one change at a time.

## Think of it like this
<!-- bite: fb7944d8-d678-4329-9c2f-d7d989d17820 -->

Think of one careful caretaker for a small row of houses. Each house has exactly one keyholder at a time, the caretaker keeps a list of who holds which key, and nobody is handed a key to a house somebody else is still living in. When the keyholder leaves, the house is cleaned and locked before the next person moves in.

**Where the analogy stops working.** A caretaker can remember a promise and bend it. The compiler cannot: it checks the rules on every build, in the code as written, and when it refuses a design the fix is to redesign how the data is shared, not to persuade anyone. The list it keeps is not who holds keys, but who owns each value and who is only borrowing it, which is lesson 03.

## Where we stopped
<!-- bite: c30f7613-1002-4ab2-9916-c629fa150add -->

No Rust project exists on your machine yet, and nothing has been installed by this lesson so far. By the end of it, a folder called `bill/` will stand holding a cargo project and one runnable program that greets you and opens the kitchen. That program is this subject's running example: a small orders and bill counter, standard library only, that lessons 02 to 05 each change in place. It is the project you build here in the lessons, typed by you file by file. Nothing in this subject yet claims production experience behind it: the notes are `[reference]` material, and every complete program printed here was compiled and run as checked, which is a different and smaller claim.

## Terms used in this lesson
<!-- bite: 0087c4fb-1a73-4391-93e8-fca2add64d64 -->

1. **Toolchain**: The set of tools that ships together for building Rust programs — the `rustc` compiler, the `cargo` tool and `rustup` behind them — installed and versioned as one family.
2. **rustc**: The Rust compiler itself. It reads your source, runs the ownership and borrow checks, and only then produces a runnable program.
3. **Cargo**: The command-line tool wrapped around the compiler. It creates projects, builds and runs them, runs tests, formats code, lints it and builds documentation.
4. **rustup**: The installer and version manager for Rust toolchains. It installs the stable or nightly toolchain and switches between them.
5. **Crate**: A Rust package: one library or one binary program with its manifest file `Cargo.toml`. The project you make below is a binary crate named `bill`.
## Terms used in this lesson: continued
<!-- bite: 1a1a85c3-4746-484a-8b28-d4ec546f8532 -->

6. **Garbage collector**: Also called a GC. The runtime mechanism in languages such as Java and Go that reclaims memory automatically while the program runs, in exchange for pauses and a heavier runtime.
7. **Macro**: Code that writes code. A name ending in `!`, such as `println!`, is a macro, and it can check things at compile time that a plain function cannot.
8. **Borrow checker**: The part of the compiler that checks the borrowing rules of lesson 04: one writer or many readers, never both together.

## The actual problem
<!-- bite: 7777d792-5dd9-49b3-bd07-d76e85e980b8 -->

Before Rust you picked one of two deals.

**Manual memory management**, in C and C++, gives full control and no runtime overhead, and you personally guarantee that no pointer outlives its data. Nobody has ever done this reliably at scale. Microsoft and Google have both reported that roughly 70% of their serious security vulnerabilities are memory-safety bugs: use-after-free, double-free, buffer overrun and data races.

**Garbage collection**, in Java, Go, Python and JavaScript, makes the runtime guarantee it for you, at the cost of a GC pause, a heavier runtime, and less control over memory layout and allocation.

Rust's claim is that this was a false choice. If your program compiles, an entire category of bug is gone, including data races, which even a GC does not save you from.

## The actual problem: the price
<!-- bite: 21ef7df8-b618-4c51-b0b6-0ca5e9a4b9d7 -->

That is the deal. Here is the price, stated plainly so the next four lessons hold no surprises:

- **The learning curve is real and front-loaded.** Ownership, borrowing and lifetimes are genuinely new concepts, not syntax to memorise. Expect weeks, not days, and expect lessons 03 to 05 to take longer than the rest of the early subject combined.
- **You will fight the borrow checker.** Everyone does. It mostly means your design is wrong in a way other languages would have let you ship.
- **Compile times are slow.** Monomorphisation and heavy optimisation cost real minutes on large projects, which is why `cargo check` becomes your constant companion below.
- **Some data structures are painful.** A doubly-linked list or a cyclic graph fights the ownership model. The escape hatches arrive later, in [[languages/03-rust/12-smart-pointers-and-interior-mutability|Smart Pointers]].

## Where it fits
<!-- bite: 6814b43e-164a-45e2-848b-2bb7b8754f3d -->

**Good at:** systems programming, CLI tools, WebAssembly, embedded work, game engines, network services where tail latency matters, and anything where a GC pause or a memory-safety bug is unacceptable. It is displacing C++ in new infrastructure: parts of the Linux kernel, Android, Windows, Firefox, and most new storage and database engines.

**Bad at:** rapid prototyping, scripting, anything where iteration speed beats correctness, and teams that cannot absorb the learning curve. A CRUD API you would write in a day with [[backend/frameworks/spring-boot/index|Spring Boot]] or [[languages/02-go/index|Go]] takes longer in Rust, and the safety buys you comparatively little there.

## Where it fits: Rust beside Go
<!-- bite: 0a9768f5-11fe-422b-901c-7831a1a29d7e -->

The honest comparison, since Go is the other systems language in this vault:

| | Go | Rust |
|---|---|---|
| Memory safety | GC | compile-time ownership |
| Learning curve | days | weeks to months |
| Compile speed | very fast | slow |
| Runtime | GC, scheduler | none |
| Concurrency | goroutines, blocking style | async/await + threads |
| Error handling | `if err != nil` | `Result` + `?` |
| Verbosity | verbose by design | dense, expressive |
| Best for | services, infra tooling | systems, latency-critical, embedded |

Pick Go when the team and the deadline matter more than the last 10% of performance. Pick Rust when a crash, a pause, or a memory bug is genuinely unacceptable.

**Done when** you can state the two old deals, Rust's claim against them, and the Go comparison row by row without looking.

## Install and toolchain
<!-- bite: 207066e2-6489-4813-9b99-19022877b41b -->

First check, do not assume. Run both of these in your terminal:

```bash
rustc --version
cargo --version
```

On the machine this lesson was run-verified on they printed `rustc 1.96.0 (ac68faa20 2026-05-25)` and `cargo 1.96.0 (30a34c682 2026-05-25)`. Yours will print your own lines. Write those exact lines down somewhere you will find again — a notebook, a project note, anywhere — because later claims about what your Rust does, from error codes to formatting, are claims about *that* version. Record yours, and pin nothing to the author's lines.

**Done when** both commands have printed on your machine and you have written the exact lines down — or have seen that they fail, which sends you to the next step.

## Step 2: Install with rustup if the check fails
<!-- bite: f23a3e7b-7a5d-4536-afde-de9c7ee40e0f -->

If either command failed with "command not found", install Rust now. The one supported route on every operating system is rustup. On Linux and macOS, run the installer script:

```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
rustup update
rustup default stable
```

## Step 2: Install with rustup, continued
<!-- bite: 65721b1a-3b60-4635-ac4c-389126d08bad -->

On Windows, download and run `rustup-init.exe` from `rustup.rs` instead; it adds the Rust commands to your PATH for new terminals. Whichever route you took, finish the same way: open a fresh terminal and run both version commands again, because PATH changes are picked up by new terminals, not ones already open.

Two optional extras from the same tool, neither needed this week: `rustup toolchain install nightly` for unstable features you will not touch yet, and `rustup target add wasm32-unknown-unknown` for cross-compilation targets when WebAssembly work arrives. The components you do want now are the formatter, the linter and the editor language server:

```bash
rustup component add clippy rustfmt rust-analyzer
```

**Done when** a fresh terminal prints your recorded `rustc --version` and `cargo --version` lines, on whichever operating system you are on.

## Step 3: Set up the editor
<!-- bite: f37ef3a4-b549-4362-a7c9-f1c6711462cc -->

You need an editor that can open a whole folder, and a terminal beside the code. Any current editor does this. In Visual Studio Code, install the official Rust Analyzer extension after Rust itself: it reads your `Cargo.toml`, underlines problems while you type, and completes names from the standard library you just installed. Open the `bill/` folder from the next step as the workspace once it exists, so the extension's view of the project and your terminal's working directory are the same folder.

If you use a different editor, the lesson needs only three things from it: a visible terminal opened in the project folder, a way to save files before you run commands, and an integration that runs the language server if your editor supports one. Everything else is taste.

**Done when** your editor can open the folder from the next step and its integrated terminal starts there.

## Step 4: Create the bill project
<!-- bite: 90f6b37e-f96c-497b-a030-2fb09add5a67 -->

Make the folder that carries the next five lessons, and let cargo create the project inside it:

```bash
cargo new bill
cd bill
```

`cargo new bill` writes a `Cargo.toml` manifest naming the package `bill`, a `src/main.rs` holding a starter program, and nothing else. From this point, `cargo run` builds and runs the program in this folder.

**Done when** `Cargo.toml` stands in `bill/` and `src/main.rs` stands beside it, and your terminal is inside `bill/`.

## Step 4: Create the bill project: the command map
<!-- bite: 6911321c-3a8b-4464-977c-8496d6ade50d -->

The nine commands you will type most often are these:

```bash
cargo build                  # debug build -> target/debug/
cargo build --release        # optimised -> target/release/ (always benchmark this one)
cargo run                    # build and run
cargo check                  # type-check WITHOUT code generation — much faster, use constantly
cargo test
cargo fmt                    # rustfmt; non-negotiable, like gofmt
cargo clippy                 # the linter, and it is unusually good
cargo doc --open             # generate and view docs for you AND your dependencies
cargo tree                   # dependency graph
```

One command from the wider cargo family you will meet in later lessons, when external libraries enter, is `cargo add serde --features derive`. Lessons 01 to 05 use no external crates at all: the standard library only, so nothing needs downloading and every program below runs offline.

## Two habits worth forming now
<!-- bite: 11097af3-c700-4ec9-b471-3b656bfbc34c -->

**`cargo check` in a watch loop.** It skips code generation, so it is several times faster than `cargo build`, and while you are fighting the type system that is all you need. Run it after every few lines, not at the end.

**Take clippy seriously.** It is not a style linter: it catches real bugs and teaches idiom, and `clippy::pedantic` is worth trying on a small project just for the education. A clean clippy run is part of "it compiles" in this subject from here on.

## Hello world, and three surprises
<!-- bite: d52d5f5e-501b-4e2f-9b2c-577632e1d113 -->

`cargo new` left a starter program in `src/main.rs`. Replace it with the finished first version of the bill program, printed whole in worked example 1 below. Three things about that small program will surprise you, and each surprise is the compiler explaining itself early:

**`println!` has an exclamation mark** because it is a macro, not a function. A macro does compile-time format-string checking, so a format string that asks for an argument nobody supplied fails to build rather than at runtime. Anything ending in `!` is a macro. Macros in depth belong to [[languages/03-rust/17-macros|Macros]], much later; here you only need to recognise the mark.

## Hello world, and three surprises: immutable by default
<!-- bite: 94bdd7eb-ab24-4d9e-8017-9b1f089b3cb8 -->

**Variables are immutable by default.** This fragment, inside a `main` function, is the whole surprise in four lines:

```rust
// fragment — not a complete program
let x = 5;
x = 6;          // ERROR: cannot assign twice to immutable variable
let mut y = 5;
y = 6;          // fine
```

Mutability is opt-in, the reverse of nearly every other language. This turns out to matter enormously once borrowing arrives, because the compiler needs to know what can change.

## Hello world, and three surprises: the last expression returns
<!-- bite: b26f87ee-a0eb-4d76-a50d-7190edb42d1b -->

**The last expression is the return value**, with no semicolon:

```rust
// fragment — not a complete program
fn add(a: i32, b: i32) -> i32 {
    a + b        // no semicolon, no `return`
}
```

A semicolon turns an expression into a statement and discards its value. `a + b;` in that function is a type error — you would be returning `()` where `i32` was promised. Worked example 3 runs all three surprises as complete programs that fail on purpose, with the real errors.

## Worked example 1: hello, built and run three ways
<!-- bite: a8ec445d-0c9a-4921-9322-293c3b6dd0e4 -->

In `bill/`, replace `src/main.rs` with this complete program, then run the commands under it from inside `bill/`:

```rust
fn main() {
    println!("hello");
    println!("bill: kitchen open");
}
```

```bash
cargo run
cargo build
./target/debug/bill
cargo build --release
./target/release/bill
```

## Worked example 1: what it prints
<!-- bite: 8141e1e3-e81a-43d7-b98f-5b63acdcc918 -->

Predict before you run: `cargo run` builds, then prints two lines; the debug build prints nothing and leaves `target/debug/bill`; running that binary prints the same two lines again; the release build and its binary do the same. On the authoring machine every run printed exactly:

```text
hello
bill: kitchen open
```

## Worked example 2: the toolchain checks the same program
<!-- bite: 74ddb3d3-9072-4dff-8f5f-8f8ca6375971 -->

A program that runs is not yet a program that passes. Run the checking half of the command family on the same `bill/` folder, still inside it:

```bash
cargo check
cargo test
cargo fmt -- --check
cargo clippy
```

`cargo check` printed `Checking bill v0.1.0` and finished with no errors. `cargo test` on a project with no tests yet succeeded and reported `running 0 tests` with `0 passed` — that is the honest output for lesson 01, not an error. `cargo fmt -- --check` printed nothing, meaning the file already matches rustfmt's one fixed style, and `cargo clippy` checked the program and found nothing to warn about. One tool did all of that: compile, run, test, format and lint, where elsewhere you would collect a build tool plus a formatter plus a linter plus a test runner.

**Done when** all four commands have finished cleanly in your `bill/` folder and you can say which one you would run while fighting the type system, and why.

## Worked example 3: three surprises, failing on purpose
<!-- bite: 7d8e61fe-1586-4502-b4c1-747b99939b6a -->

Each program below is complete, and each is an **intentional failure**: it must not compile. Run them one at a time as scratch files with `rustc --edition 2021 <file>.rs` from anywhere, read the trimmed real error, then delete the file. First, assigning to an immutable binding:

```rust
fn main() {
    let x = 5;
    x = 6;
    println!("{x}");
}
```

```text
error[E0384]: cannot assign twice to immutable variable `x`
  |
2 |     let x = 5;
  |         - first assignment to `x`
3 |     x = 6;
  |     ^^^^^ cannot assign twice to immutable variable
```

The fix it suggests is the one from the fragment: write `let mut x = 5;` when the value is meant to change.

## Worked example 3: failing on purpose, continued
<!-- bite: 26010d0f-c0e5-4fbe-afbb-5e8d9937dc42 -->

Next, the semicolon that throws the return value away. This complete program is also an intentional failure:

```rust
fn add(a: i32, b: i32) -> i32 {
    a + b;
}

fn main() {
    println!("{}", add(2, 3));
}
```

```text
error[E0308]: mismatched types
  |
1 | fn add(a: i32, b: i32) -> i32 {
  |    ---                    ^^^ expected `i32`, found `()`
2 |     a + b;
  |          - help: remove this semicolon to return this value
```

## Worked example 3: failing on purpose, continued again
<!-- bite: 9dc39a11-5331-41b8-852b-fac5a3c5c95b -->

Last, the macro checking its format string. This complete program is an intentional failure too:

```rust
fn main() {
    println!("{}", );
}
```

```text
error: 1 positional argument in format string, but no arguments were given
  |
2 |     println!("{}", );
  |               ^^
```

No error code number appears on that one: it is a format-string error from the macro itself, caught at compile time all the same, which is the point. A plain function call with the wrong shape would be a runtime surprise in some languages; here the build stops.

**Done when** you have seen all three errors with your own eyes, can say in one sentence each why the compiler stopped, and have deleted the three scratch files.

## Seeing the toolchain commands
<!-- bite: 61ed8988-2a36-440a-8e18-6325eeb36515 -->

The commands from worked examples 1 and 2 as one map: rustup supplies the toolchain, cargo runs, builds, checks, tests, formats and lints the one `bill/` program, and `rustc` underneath does the compiling and the refusing.

![The Rust toolchain commands map showing rustup supplying the toolchains while cargo runs and builds the bill program, checks it without code generation, tests it with zero tests in the first lesson, formats and lints it, and rustc compiles underneath them all](images/rust-toolchain.svg)

## The compiler is the teaching tool
<!-- bite: 43567527-999c-41cd-a8c1-d5f2cb33742b -->

Rust's error messages are the best in mainstream programming, and this is not a small thing: it is a deliberate investment that substitutes for a lot of documentation. `rustc --explain E0502` gives a full write-up with examples for any error code, and the specimen below shows the style on an error whose rule lesson 04 teaches properly.

## The compiler is the teaching tool: one real error, read slowly
<!-- bite: 745dec3f-8325-4159-bc6d-e25e1868f261 -->

You have not met borrowing yet, so read this one as a specimen of the style. It is the trimmed real output for a complete program that borrows `v[0]`, then tries to grow `v`, then uses the borrow:

```text
error[E0502]: cannot borrow `v` as mutable because it is also borrowed as immutable
  |
3 |     let first = &v[0];
  |                  - immutable borrow occurs here
4 |     v.push(4);
  |     ^^^^^^^^^ mutable borrow occurs here
5 |     println!("{first}");
  |                    ----- immutable borrow later used here
```

It names the rule, points at all three relevant lines, and often suggests the fix. The same phrasing returns in lesson 04, where you will write this bug yourself.

**Read the errors properly.** The instinct from other languages is to skim for a line number; here the message usually contains the actual explanation of what you got wrong about ownership.

## The Rust in this lesson
<!-- bite: b4db7f22-1a9a-4448-b5f6-80745d5d5a0d -->

1. **`rustc --version` and `cargo --version`**: The check-and-record habit. Your recorded lines are the versions every later lesson's claims are about.
2. **`rustup`**: Installs and switches toolchains (`stable` by default, `nightly` when you ask), and adds components such as clippy, rustfmt and rust-analyzer.
3. **`cargo new bill`**: Creates the project — `Cargo.toml` manifest plus `src/main.rs` — that the next four lessons change in place.
4. **`cargo run`, `cargo build`, `cargo build --release`**: Run it, build the debug binary in `target/debug/`, or build the optimised binary in `target/release/` that you benchmark.
5. **`cargo check`**: Type-checks with no code generation. The fast loop while you are learning, tried after every few lines.
6. **`cargo test`, `cargo fmt`, `cargo clippy`**: The checking half of the same tool — tests, the one fixed formatting, and a linter that catches real bug patterns.
7. **`println!` and immutable-by-default bindings**: The macro exclamation mark with compile-time format checking, `let` versus `let mut`, and the trailing expression that returns without a semicolon.

## Common pitfalls and traps
<!-- bite: 2299d3e5-dd0b-4af0-a2ca-9180a7f4d3f6 -->

1. **Assuming a version instead of recording one.** Installers and package routes ship different Rust versions, and later lessons depend on version-specific behaviour. Run both version commands, write the lines down, and check again when something surprises you.
2. **Skimming an error for its line number.** The message usually contains the explanation. Read the first line for the rule, then every underlined line, then the suggestion.
3. **Adding a semicolon to the last line of a function.** `a + b;` returns `()` and fails with a mismatched-types error. The trailing expression is the return value; the semicolon discards it.
4. **Throwing away the `mut` the compiler asks for, or adding it everywhere.** Mutability is opt-in and the borrow checker needs to know what can change. Add `mut` where a value genuinely changes, and nowhere else.
## Common pitfalls and traps: continued
<!-- bite: 21986ff2-e3e3-4f27-acdf-4d1d23df0f9e -->

5. **Running cargo commands from the wrong folder.** `cargo run` builds the project in the directory you are standing in. If the output is not your program, check where you are before you check your code.
6. **Benchmarking the debug build.** `cargo build` leaves an unoptimised binary in `target/debug/`. Timings that matter come from `cargo build --release` and `target/release/`.
7. **Treating a clean `cargo test` with zero tests as proof.** It proves the test harness runs. In lesson 01 there is nothing to prove yet, and the honest output says so.

## Check your understanding
<!-- bite: 92c41747-3960-473b-8dd8-e92031a2e1ee -->

Try each one before you open the answer.

1. <!-- q: mcq id="8e18f0e2" -->
   Rust's claim against the old choice between manual memory management and a garbage collector is that:

   - [ ] Manual memory is always faster, so the collector was unnecessary
   - [x] Memory safety can be checked at compile time, with no garbage collector and no runtime cost for the check
   - [ ] A garbage collector is required for safety in every case

   <details><summary>Answer</summary>

   Memory safety at compile time, with no garbage collector. Ownership in the type system is how Rust makes that claim, and it also rules out data races that a garbage collector permits.

   </details>

2. <!-- q: exact id="f82df834" answer="cargo check" accept="cargo check|cargo check ." -->
   Which cargo command type-checks a program without generating code, so you can run it constantly while learning?

   <details><summary>Answer</summary>

   `cargo check`. It skips code generation, so it is several times faster than `cargo build`, and while you are fighting the type system that is all you need.

   </details>

3. <!-- q: gap id="f9738727" answers="rustup" -->
   The tool that installs Rust toolchains and switches between stable and nightly is named ___.

   <details><summary>Answer</summary>

   `rustup`. It stands behind `rustc` and `cargo`, installs the components beside them, and is the one install route on every operating system.

   </details>

4. <!-- q: mcq id="ff3f7318" -->
   `let x = 5;` followed by `x = 6;` inside `main`. What happens?

   - [ ] The program runs and prints 6
   - [x] Compilation fails with E0384, cannot assign twice to immutable variable
   - [ ] The program runs and prints 5, silently ignoring the assignment

   <details><summary>Answer</summary>

   Compilation fails. Bindings are immutable by default, and changing one needs `let mut x = 5;` written at the declaration.

   </details>

5. <!-- q: open id="ae10ca49" -->
   In your own words: what does a Rust compiler error message usually give you that a skimmed line number does not?

   <details><summary>Answer</summary>

   Model answer: the rule itself in its first line, every source line the rule involves underlined in its place, and often a suggested fix. The message is deliberately written as the explanation of what you got wrong about ownership, so reading it fully teaches the concept while you fix the code.

   </details>

6. <!-- q: exact id="ee803db5" answer="macro" accept="macro|a macro" -->
   `println!` ends with an exclamation mark because it is a what, rather than a function? Type the one word.

   <details><summary>Answer</summary>

   A macro. Macros check their format strings at compile time, which is why a missing argument is a build failure instead of a runtime surprise.

   </details>

## Check your understanding: worked problems
<!-- bite: 16ac7345-0625-4aae-8028-ca50516766f9 -->

1. <!-- q: exact id="e1f64ad3" answer="E0308" accept="e0308" -->
   A function promises `-> i32` and its body ends with `a + b;` semicolon included. Type the error code the compiler emits.

   <details><summary>Answer</summary>

   E0308, mismatched types. The semicolon discards the `i32` and the body implicitly returns `()` where `i32` was promised, and the compiler even suggests removing the semicolon.

   </details>

2. <!-- q: exact id="d17e42ac" answer="target/release/bill" accept="target/release/bill|release/bill" -->
   Standing in `bill/`, you run `cargo build --release`. Name the binary it leaves, as a path from `bill/`.

   <details><summary>Answer</summary>

   `target/release/bill`. The `--release` flag builds the optimised binary there instead of in `target/debug/`, and that is the binary any timing claim must come from.

   </details>

3. <!-- q: mcq id="24dc1ece" -->
   `cargo test` runs in the brand-new `bill/` project of this lesson, which has no tests. What is the honest outcome?

   - [ ] It fails, because a project must have tests before it may build
   - [x] It succeeds and reports running 0 tests, 0 passed
   - [ ] It formats the source files as a side effect

   <details><summary>Answer</summary>

   It succeeds and reports zero tests. Testing is built into the same tool, and an empty test suite is a fact to state, not an error to hide.

   </details>

4. <!-- q: open id="470466c4" -->
   A teammate says: "I added the semicolon to the last line, nothing else changed, and now the function returns 0 at runtime every time." Pick the statement apart using what the compiler actually does here.

   <details><summary>Answer</summary>

   Model answer: in Rust the program cannot run at all. The trailing `a + b;` discards the value, so the body returns `()` where `i32` was promised and the build fails with E0308 before anything executes. There is no runtime behaviour to observe, which is exactly the protection the claim is about.

   </details>

## Practice — independent task
<!-- bite: 9e211937-3bb1-4ab3-8101-d189e8676702 -->

In your own `bill/` folder, without looking back at the worked examples:

1. Record your `rustc --version` and `cargo --version` lines in a note beside the project, then run `rustup component list --installed` and write down whether clippy and rustfmt are among them.
2. Break the program on purpose: change `println!("hello");` into something that assigns to an immutable binding, run `cargo run`, and read the whole error. Then fix it the compiler's way and run again.
3. Add the `add` function from the surprises fragment with the stray semicolon, run `cargo check`, read E0308, remove the semicolon and check again.
4. Run `cargo check`, `cargo test`, `cargo fmt -- --check` and `cargo clippy`, then build both profiles and run both binaries.

**Done when** your recorded version lines exist, both broken versions have been seen failing and then fixed, the four checking commands finish cleanly, and both the debug and release binaries have printed the greeting.

## Your project so far
<!-- bite: b9e989a7-c79b-4705-98ae-21de71fd9ebd -->

```text
bill/
├── Cargo.toml                  ← lesson 01: generated by cargo new bill, the manifest naming the package bill
└── src/main.rs                 ← lesson 01: prints hello, then bill: kitchen open
```

The `target/` folder from the builds is build output, not source, so it is not part of the project you carry forward — rebuild it any time with `cargo build`.

## Tradeoffs, limits and extensions
<!-- bite: 1885171a-2257-4ed3-b2dd-7809e8e71930 -->

The toolchain's bargain is one tool family for everything, bought with strictness you cannot configure away: immutable bindings until you write `mut`, format strings checked at compile time, and a borrow checker whose refusals are usually a design signal rather than a compiler defect. The costs are real and were stated in the price above: a front-loaded learning curve, slow builds on large projects, and data structures that fight single ownership until the smart-pointer lessons. This lesson only needed the toolchain standing and one program running; what that program is made of — bindings, types, expressions and text — is next, and it is where the second surprise, mutable by opt-in, starts earning its keep.

## Before moving on
<!-- bite: 0a69da29-c808-4b43-bae4-ac10b6fdb9be -->

The toolchain stands: your versions are recorded, `bill/` is a cargo project, and one command family runs, builds, checks, tests, formats and lints the same program — and refuses your first three deliberate mistakes with explanations worth reading. What the program is made of is next: the bindings, types, expressions, control flow and text underneath the greeting you just printed.

**Next:** [[languages/03-rust/02-language-fundamentals|02 — Language Fundamentals]]. Bindings and shadowing, the numeric types with their overflow choices, expressions as values, control flow, and the two string types, added to the same `bill/` program.

## Related
<!-- bite: b556aff4-af46-4cad-bac2-af9dad9aa58a -->
- [[languages/03-rust/02-language-fundamentals|Language Fundamentals]] — the pieces your program is built from
- [[languages/03-rust/03-ownership|Ownership]] — the idea everything else rests on
- [[languages/03-rust/16-modules-cargo-and-testing|Modules, Cargo and Testing]] — the toolchain in depth
- [[languages/02-go/01-why-go-and-the-toolchain|Go: Why Go]] — the other answer to the same problems
- [[backend/frameworks/axum/index|Rust Backends]] — Axum and Actix
- [[languages/03-rust/index|Rust course map]]

## About this lesson
<!-- bite: 4c3b0839-b0f2-4171-9529-91477ea8f176 -->

- **Run-verified:** the complete programs printed here were compiled and run on the authoring machine with rustc and cargo 1.96.0 (the exact version strings are recorded once, in the install step), standard library only — the `bill/` program built by cargo and run as both the debug and release binaries printed `hello` and `bill: kitchen open`; `cargo check`, `cargo test` (running 0 tests), `cargo fmt -- --check` and `cargo clippy` all finished cleanly. The three intentional-failure programmes failed exactly as quoted: E0384 for the immutable assignment, E0308 for the stray semicolon, and the macro's format-string error with no code for the missing argument. The E0502 specimen in the compiler bite is trimmed from a real run of the borrow-then-push programme. The install routes for operating systems other than the author's, and the editor extension setup, are instructions for your machine and were not exercised by reinstalling Rust here.
- **Level:** Beginner. **Covers:** the problem Rust solves that no mainstream language had solved, what it costs you, and the tooling that comes in the box. `[reference]` material, run-verified as above; no Rust project in this vault yet stands behind these notes, and the first one belongs in [[project-ideas|Project Ideas]] before they claim to be knowledge from experience. The `bill/` program is the learner project built inside these lessons, not production experience.
