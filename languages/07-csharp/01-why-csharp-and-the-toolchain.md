---
id: aad7aa93-b0fb-42c7-9489-6299d7996719
---

# Why C#, and the Toolchain

**C# is a statically typed, garbage-collected, multi-paradigm language that began as Microsoft's answer to Java and has since overtaken it on language design while trailing it on ecosystem breadth.**

## Before you start
<!-- bite: 75210d11-f6d0-43ac-80b1-f8958f1d0696 -->

You should already be able to write a small programme with variables, loops and functions in any language, and run it from a terminal. The [[programming-fundamentals/index|Programming Fundamentals]] notes cover those ideas; [[languages/07-csharp/00-introduction|00 — Introduction to C#]] said what this subject is for and what to have ready.

After this lesson you will be able to:

1. Say which ".NET" name means the live, cross-platform runtime — and which one is dead.
2. Scaffold, run, test and format a console programme with the one `dotnet` command.
3. Read a project file and switch nullable checking on in it.
4. Run a top-level-statements greeting and predict what it should print.


## What C# is
<!-- bite: c0bbc611-97c6-4c42-aae7-b4ec36953508 -->

But what is it for, day to day? **Where it wins:** enterprise backends, Windows desktop, **Unity game development**, and increasingly cross-platform services. It has the best async story of any mainstream language — `async`/`await` originated here in 2012 and was copied by JavaScript, Python, Rust and Swift. That fuller async treatment comes later in this subject; here the name is only a marker of where C# has led.

**Where it doesn't:** systems programming without a runtime, scripting and data science (Python owns it), and anything where a GC pause is unacceptable. The garbage collector is the runtime tidying up objects nobody refers to any more; in a web service there is usually room for that work, in a game loop there often is not.

**The fair summary: C# is what Java would look like if it had shipped its good ideas faster.** Records, pattern matching, nullable reference types, value types, LINQ and async all arrived years earlier than in Java.

## Think of it like this
<!-- bite: 3d35ee00-8424-4bf6-a15f-73e95de2916b -->

Think of one well-kept workshop with a single front desk. Every job — starting a new bench, running the saw, ordering a spare part, checking the work, packing the finished piece — goes through that same desk, so you never hunt for six different offices. The workshop itself is .NET: the desk is the `dotnet` command, the benches are your programmes, and the tidy-up crew (the garbage collector) clears away offcuts nobody is using any more.

**Where the analogy stops working.** A workshop sells work to customers; a runtime does no work until your programme runs on it, and the tidy-up pauses are timed by the machine, not by a foreman you can watch. That timing is why the same convenience feels free in a business app and expensive in a game loop.

## Where we stopped
<!-- bite: 8eb98e99-e012-4096-b743-81f2f1bbb19e -->

There is no `menu/` programme yet — that is this lesson's job, built in the steps below. The project that runs through lessons 01–05 is a small console programme called `menu`, written with only the standard library: lesson 01 gets its greeting running, and each later lesson adds one idea to the same folder. No packages are added in this batch, so nothing needs an account, a server or a network call to follow along.

## Terms used in this lesson
<!-- bite: a8b21fce-e2d1-43f3-b613-57b2d9c81bba -->

1. **C#**: The language. It is statically typed — the compiler knows each variable's type before the programme runs — and garbage-collected, so the runtime reclaims objects nobody refers to.
2. **.NET (5 and later)**: The live, cross-platform runtime and standard library. "Use .NET" in 2026 means this one.
3. **.NET Framework**: The old, Windows-only runtime. Version $4.8$ is the end of the line; it is maintenance work, not a target for new programmes.
4. **CLR (common language runtime)**: The runtime: just-in-time (JIT) compilation, garbage collection and the type system. C# compiles to IL and the CLR compiles that again for the real machine while the programme starts — the runtime shape stated here follows the wording the ASP.NET Core lessons already use, and stays labelled `[reference]`: no C# project in this vault has been shipped, so it is read-from-sources, not observed here.
5. **IL (intermediate language)**, also called **CIL**: The bytecode C# compiles to. Your source never runs directly as machine code; IL sits between them.
## Terms used in this lesson: the tools
<!-- bite: fc07abc8-3ef1-40c2-b364-bce1d84d9fa1 -->

6. **BCL (base class library)**: The standard library that ships with .NET — strings, collections, files, maths. Every programme in this batch uses only the BCL.
7. **NuGet**: The package store and the command that adds a named package to a project. This batch names the mechanism and adds nothing.
8. **`dotnet`**: The one command-line tool: it scaffolds, builds, runs, tests, formats and publishes.
9. **Project file (`.csproj`)**: The small readable file that says which .NET version to target and which switches are on. `Nullable` and `ImplicitUsings` matters here.

## The naming, untangled
<!-- bite: 12900ab2-a191-4136-90b8-7b00bb04f96b -->

This confuses everyone and the history is short:

| Name | What it is |
|---|---|
| **C#** | The language |
| **.NET Framework** | The old, **Windows-only** runtime. 4.8 is the end of the line. Legacy |
| **.NET Core** | The rewrite: cross-platform, open source. Versions 1–3 |
| **.NET 5+** | **Core, renamed.** "Framework" was dropped to end the confusion. This is the one |
| **Mono** | An older independent implementation — **and what Unity used for years** |
| **CLR** | The runtime: JIT, GC, type system |
| **IL / CIL** | The bytecode C# compiles to |

**In 2026, "use .NET" means .NET 8 or 10 (the LTS releases).** Anything called ".NET Framework" is maintenance work.

## Seeing the toolchain and runtime map
<!-- bite: 9cb1be14-8124-45cc-b41c-f9cd433b2704 -->

Open the map before the steps: one command on the left, IL in the middle, the runtime and the standard library on the right.

![The .NET map: the dotnet command scaffolds and runs the menu programme, C# compiles to intermediate language, the common language runtime just in time compiles and runs it with garbage collection and the type system, the base class library is the standard library the programme calls, and NuGet adds named packages when a later lesson needs one](images/cs-toolchain-runtime.svg)

## Step 1: install the SDK and check it answers
<!-- bite: 1f82636f-2eee-4203-953e-c5fad153f315 -->

Install the current LTS SDK from Microsoft's download page for your operating system — Windows, macOS and Linux each have an installer or package-manager route, and the check afterwards is identical on all three. Then, in a terminal:

```bash
dotnet --version
```

**Done when** the command prints a version number (for example an $8$ or $10$ line, recorded exactly as yours prints) instead of "command not found". If it does not, the SDK is not on your path yet — fix that before lesson 01 goes further, because every later step spends this one command.

## Step 2: scaffold `menu/` and meet its two files
<!-- bite: 84efbb89-f03d-42c1-b745-ce2f7f52b10c -->

```bash
dotnet new console -o menu
cd menu
```

The template creates exactly $2$ things that matter here: `menu.csproj`, the project file, and `Program.cs`, the programme. Run the template as printed before changing anything:

```bash
dotnet run
```

**Done when** the template's own greeting appears — proof the SDK, the project file and the build all agree — and `menu/` holds those $2$ files and nothing you added.

## The toolchain
<!-- bite: 44f24d4a-e165-42c5-b247-44ebc13118d8 -->

**Step 3.** Read the project file and turn nullable on. The six verbs first, as the toolchain presents them:

```bash
dotnet new console -o MyApp     # scaffold
dotnet run                      # build and run
dotnet add package Serilog      # add a dependency (NuGet)
dotnet test                     # run tests
dotnet publish -c Release       # produce a deployable
dotnet format                   # format
```

**One CLI does everything**, which is a genuine advantage over the JVM's fragmented tooling. That is $6$ verbs for the whole life of a programme.

## The project file
<!-- bite: 64ec29d6-4b45-4c81-aea2-c94e8085d674 -->

**Step 3, continued.** The project file is small and readable — a real improvement over the XML of a decade ago:

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <Nullable>enable</Nullable>          <!-- turn this on -->
    <ImplicitUsings>enable</ImplicitUsings>
  </PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Serilog" Version="4.0.0" />
  </ItemGroup>
</Project>
```

**`<Nullable>enable</Nullable>` is the single most valuable line in that file.** What it checks is taught in the next lesson; here you only switch it on and check the template's target framework names a current LTS. Your `menu.csproj` needs no `PackageReference` — the Serilog line above is the shape of an added package, shown so the file reads as a whole, not an instruction to add one in this batch.

## Choosing an editor
<!-- bite: 35de81f1-400c-43aa-96e6-55d745fd24c8 -->

**Editors:** Visual Studio (Windows, heavyweight, excellent), **VS Code + the C# Dev Kit** (cross-platform, the common choice), **Rider** (JetBrains, paid, widely considered the best).

**Done when** `menu.csproj` shows `<Nullable>enable</Nullable>` and `<ImplicitUsings>enable</ImplicitUsings>`, targets the LTS your SDK scaffolded, and `dotnet run` still prints the template greeting with the switch on.

## Step 4: replace the greeting with the menu's
<!-- bite: c152fadc-eff1-4eb9-a14a-7486fb032b7f -->

In `menu/Program.cs`, replace the template body with the top-level-statements version below. There is no class and no `Main` — that ceremony from older C# is optional now:

```csharp
// Program.cs — top-level statements: no class, no Main
Console.WriteLine("Mama Put menu");
Console.WriteLine("- Jollof rice");
Console.WriteLine("- Beans and plantain");
Console.WriteLine("- Moi moi");
```

Run it:

```bash
dotnet run
```

**Done when** the programme should print the four lines above, in that order — heading first, then the three dishes the later lessons will give prices and types to. (Written-not-run on the authoring machine: see "About this lesson". On your machine this is the first real run, and the lines either match or they do not.)

## The Unity footnote — read this if that's why you're here
<!-- bite: 3673a5cb-5ebd-480f-93ea-3acee02cd5cd -->

**Unity does not use current C#.** Historically it was pinned to old Mono runtimes and old language versions, and even recent Unity trails the .NET releases by years.

**Practical consequences:**

- Some syntax in this course won't compile in your Unity project. **Check your Unity version's supported C# level** before assuming a feature exists
- Unity's GC has historically been non-generational Boehm, which makes allocation avoidance matter *more* than in .NET
- Unity compiles to IL then optionally to C++ via **IL2CPP** for AOT platforms (iOS, consoles, WebGL)

**None of this makes the language knowledge wrong** — it makes a subset unavailable. Learn the language properly; adjust at the boundary.

## The version cadence
<!-- bite: b6e9e561-1158-49ab-a5b1-3b24c88f76dd -->

Annual releases, even-numbered ones are LTS (3 years' support). Notable additions, because the language has changed a lot:

| Version | Brought |
|---|---|
| 6.0 | `async`/`await` — **the one everyone copied** |
| 8.0 | **Nullable reference types**, switch expressions, `IAsyncEnumerable` |
| 9.0 | **Records**, top-level statements, init-only setters |
| 10–12 | File-scoped namespaces, global usings, **primary constructors**, collection expressions |

**Target the newest LTS you can** and know which features your runtime supports.

## Hello, modern C#
<!-- bite: ef81fc0b-7211-4a27-8b7a-aaf049193414 -->

```csharp
// Program.cs — top-level statements: no class, no Main
Console.WriteLine("Hello");

var user = new User("Ada", 36);            // a record
Console.WriteLine(user with { Age = 37 }); // non-destructive mutation

record User(string Name, int Age);
```

**That's the whole program.** The ceremony people remember from 2010 C# — a class, a static `Main`, a namespace block — is optional now. Records themselves are taught properly two lessons on; this greeting only proves the modern shape compiles in one screenful.

## Worked example 1: which ".NET" is this job?
<!-- bite: 26bec2f4-a6b8-4264-8d0b-e6385bee947d -->

Three requests land on the same desk. Decide each one from the naming table, one line at a time:

1. "Maintain our Windows-only .NET Framework $4.8$ app." — **Maintenance work.** The name says Framework, the version says $4.8$: the end of the line. Nothing new starts here.
2. "Start a cross-platform service on Mac and Linux." — **.NET $5+$ (an LTS).** Not Framework, not the old Core $1$–$3$ branding: the renamed live line.
3. "Ship this Unity game to a console." — **Current C# knowledge, checked against Unity's level.** The language transfers; the version footnote — old Mono, IL2CPP ahead-of-time — decides which syntax actually compiles there.

## Worked example 2: the LTS arithmetic
<!-- bite: 16a2bd64-0613-4315-a22b-54d129e86c9f -->

The cadence in numbers, one operation per line:

1. **Candidates.** The even-numbered releases named are $8$ and $10$.
2. **Support.** Each carries $3$ years of LTS support.
3. **Add.** $8 + 3 = 11$: a .NET $8$ line scaffolded today is supported toward its year-$11$ mark.
4. **Add.** $10 + 3 = 13$: a .NET $10$ line runs two years longer.

The decision the arithmetic drives: **target the newest LTS your SDK offers**, because support length is the only difference the learner feels between $8$ and $10$ here.

## Worked example 3: tracing the modern greeting
<!-- bite: 233890bd-62bf-4cef-a361-1ed80694c83d -->

Predict before running, reading the "Hello, modern C#" programme top to bottom:

1. `Console.WriteLine("Hello")` prints `Hello`.
2. `new User("Ada", 36)` builds a record with `Name` = `Ada`, `Age` = $36$.
3. `user with { Age = 37 }` copies that record and changes only `Age` — non-destructive mutation. The original stays at $36$; the printed copy shows $37$.
4. The record's generated `ToString()` should print `User { Name = Ada, Age = 37 }`.

So the programme should print two lines: `Hello`, then the record line. If your run prints the $36$ original instead, the `with` was applied to the wrong name — the trace says which line to re-read.

## The C# in this lesson
<!-- bite: 0a81a1aa-45c0-4666-8812-2f152d59f53a -->

1. **Top-level statements**: A programme can be plain statements with no class and no `Main`. The compiler wraps them for you; every lesson in this batch builds on that shape.
2. **`record` in one line**: `record User(string Name, int Age);` declares a type, its constructor and read-only-ish properties at once. Records get their own lesson two steps on.
3. **`with` expressions**: `user with { Age = 37 }` makes a changed copy and leaves the original alone — the copy you print is not a mutation of the first.
4. **`<Nullable>enable</Nullable>`**: One project-file switch turns the compiler's null warnings on for the whole programme. Its checks are next lesson's subject; here it is installed on day one so nothing is written unchecked.

## Common pitfalls and traps
<!-- bite: 4a9877ea-d75b-4555-853e-32cfed08d1d7 -->

1. **Targeting ".NET Framework" for a new programme.** The name sounds like the current one and is the dead Windows-only line. New work targets .NET $5+$ — an LTS oddity avoided by never typing "Framework".
2. **Assuming Unity accepts today's C#.** Unity trails the .NET releases by years and historically ran old Mono. Syntax taught here may not compile there; check the Unity version's supported C# level first.
3. **Leaving `<Nullable>enable</Nullable>` off.** The switch is one line and the highest-value line in the file. Programmes written without it carry null bugs the compiler could have caught.
4. **Treating the template's target framework as gospel.** The scaffolded LTS is whatever your SDK installs. Record the version your machine printed; the lesson's `net10.0` line is the shape to aim at, not a command to force.

## Check your understanding
<!-- bite: 75cb66f6-1f95-49a0-94a3-17438c79b711 -->

Try each one before you open the answer.

1. <!-- q: mcq id="952570ed" -->
   A new cross-platform service should target which line?

   - [ ] .NET Framework 4.8
   - [x] .NET 5 or later, an LTS release
   - [ ] .NET Core 3 unchanged

   <details><summary>Answer</summary>

   .NET $5+$ — Core renamed, Framework dropped. Framework $4.8$ is the Windows-only end of the line: maintenance, not a new target.

   </details>

2. <!-- q: exact id="b7cfff87" answer="6" -->
   How many verbs does the chapter's `dotnet` toolchain list — new, run, add, test, publish, format?

   <details><summary>Answer</summary>

   $6$ — one command for the whole life of the programme, the CLI advantage over fragmented JVM tooling.

   </details>

3. <!-- q: gap id="ea146441" answers="nullable|Nullable" -->
   The single most valuable line in the project file turns on ___ checking: `<Nullable>enable</Nullable>`.

   <details><summary>Answer</summary>

   Nullable (reference-type) checking — warnings when code may dereference null. What it catches is the next lesson's subject.

   </details>

4. <!-- q: mcq id="827fca89" -->
   You want today's C# syntax inside a Unity project. What decides whether it compiles?

   - [ ] The newest .NET LTS
   - [x] The C# level your Unity version supports, which trails .NET by years
   - [ ] The editor theme

   <details><summary>Answer</summary>

   Unity's supported level. Unity does not use current C# — historically old Mono, plus IL2CPP for ahead-of-time platforms — so the language knowledge transfers but a subset is unavailable.

   </details>

5. <!-- q: open id="669ae44e" -->
   Why do modern C# programmes start without a class, a static `Main` and a namespace block?

   <details><summary>Answer</summary>

   Top-level statements (C# $9$) made the ceremony optional: the programme is plain statements, and the compiler wraps them. The older shape still works — it is just no longer required for a small programme like `menu`.

   </details>

6. <!-- q: exact id="29601941" answer="2" -->
   Lesson 01's `menu/` holds a project file and `Program.cs`. How many of those two kinds of file does it hold in all?

   <details><summary>Answer</summary>

   $2$ — one `.csproj`, one `Program.cs`. Later lessons add files one idea at a time, and "Your project so far" always recounts them.

   </details>

## Check your understanding: worked problems
<!-- bite: 463e6b14-14b8-4dae-8b37-9b3ed2f824da -->

1. <!-- q: exact id="db4ad332" answer="3" -->
   Even-numbered .NET releases are LTS with how many years of support, in the lesson's cadence table?

   <details><summary>Answer</summary>

   $3$ years each — the promise behind "target the newest LTS you can".

   </details>

2. <!-- q: exact id="d5772324" answer="13" -->
   A .NET $10$ LTS line is supported for $3$ years from its $10$ mark. $10 + 3$ reaches which mark?

   <details><summary>Answer</summary>

   $13 = 10 + 3$ — two years past the .NET $8$ line's $11$, which is the whole purchasable difference.

   </details>

3. <!-- q: exact id="1f7f3751" answer="37" -->
   In the greeting, `user` starts at `Age = 36` and the printed copy is `user with { Age = 37 }`. What age does the printed record show?

   <details><summary>Answer</summary>

   $37$ — the `with` copy's age. The original `user` stays at $36$; `with` never mutates it.

   </details>

4. <!-- q: open id="0f27da0f" -->
   A colleague says: "We will start the new service on .NET Framework 4.8 — it is the standard .NET." Correct them in two sentences using the naming table.

   <details><summary>Answer</summary>

   Model answer: ".NET Framework" is the old Windows-only runtime and $4.8$ is the end of its line — maintenance work only. New cross-platform work targets .NET $5+$ (Core, renamed, Framework dropped), an even-numbered LTS such as $8$ or $10$.

   </details>

## Practice — independent task
<!-- bite: b27bb32d-cf1c-492e-b4bf-42da0510f3cb -->

1. Re-scaffold the template beside `menu/` under a throwaway name, run it, then delete the throwaway. Note the exact SDK version your machine printed in step 1 and the target framework it scaffolded.
2. Change one dish line in `menu/Program.cs` to a dish your own kitchen serves, and run again.

**Done when** `dotnet --version` prints a recorded version on your machine, `menu/` runs and should print the heading plus three dishes from your edited file, `menu.csproj` carries `<Nullable>enable</Nullable>`, and you can say which naming-table row a ".NET Framework 4.8" job belongs to without looking.

## Your project so far
<!-- bite: 2f1384c4-2fee-470b-ba73-8c5a2d4cea85 -->

```text
menu/
├── menu.csproj          ← the project file: current LTS target, Nullable and ImplicitUsings on
└── Program.cs           ← top-level statements; prints the heading and three dish names
```

$2$ files. The greeting is the whole programme so far — the next lesson gives the dishes amounts and types, on this same folder.

## Tradeoffs, limits and extensions
<!-- bite: 26ea0bcf-2d25-4856-8d17-b61f6a647292 -->

The one-command toolchain is chosen over a build script plus a separate runner because scaffolding, running, testing and formatting agreeing on one project file removes a whole class of "works on my machine" drift. The cost is the naming history the table untangles: ".NET Framework", ".NET Core" and ".NET 5+" naming three eras in one breath. The CLR/JIT runtime shape above is `[reference]` — read from sources, cross-checked against the ASP.NET Core lessons' wording, not measured in this vault, since no C# project here ships. Unity is the named boundary: learn the language properly, adjust at the Unity-version boundary, and expect IL2CPP ahead-of-time compilation wherever a JIT cannot run.

## Before moving on
<!-- bite: dceba767-0b40-4a4c-bcc1-eb4b3d71aca2 -->

`menu/` exists, runs, and carries the switch that matters: one `dotnet` command, an LTS target, `<Nullable>enable</Nullable>` on, and a greeting with three dishes waiting for types. What a dish name alone cannot say is whether a price is present, whether a customer block exists, or whether assigning a dish to a second variable copies it or shares it — and those three questions are exactly where C# programmes quietly go wrong. The type system answers all three next.

**Next:** [[languages/07-csharp/02-the-type-system|02 — The Type System]]. Value types against reference types, nullable reference types switched on in lesson 01's project file, and why `var` is inference, not dynamism.

## Related
<!-- bite: d54cee4c-b49b-4407-b04c-c04a90459e82 -->

- [[languages/07-csharp/02-the-type-system|the type system]] — value vs reference, and nullability
- [[languages/07-csharp/index|the course]]
- [[languages/01-java/index|Java]] — the closest neighbour
- [[game-development/engines/unity/index|Unity]] — the reason many people arrive here

## About this lesson
<!-- bite: 81598bd2-23b5-4173-af09-f8050cb94488 -->

- **Not run yet:** no .NET SDK exists on the authoring machine (`which dotnet` found nothing; `dotnet --version` answered "command not found"; `~/.dotnet/sdk/*/dotnet`, `/usr/share/dotnet/dotnet` and `/opt/dotnet/dotnet` do not exist; nothing was installed, pulled or restored), so the scaffold, the template greeting, the menu greeting and the modern-C# greeting above are what those programmes should print, modelled in `scripts/diagrams/csharp_course.py` ($6$ toolchain verbs; LTS support $3$ years; $2$ files in `menu/`; greeting copy at Age $37$ against an original at $36$) — asserted there before drawing, not observed .NET behaviour. A LIVE-style queue entry for this subject puts the first real `dotnet run` of `menu/` first among lessons 01–05's risks: what a run would settle is the exact template greeting text and target framework a current SDK scaffolds.
- **Level:** Beginner. Lesson 01 of [[languages/07-csharp/index|C#]]: what C# is for, the .NET naming mess untangled, the one toolchain, and the Unity version footnote. `[reference]` — from the .NET and C# language documentation, Aug 2026; the CLR/JIT shape follows the ASP.NET Core batches' established wording and is not re-derived or re-claimed as run here.
- **Sources:** the .NET and C# language documentation (reference, Aug 2026), and this subject's own index for the route and the honest `[reference]` note — no C# projects in this vault, and ASP.NET Core belongs in backend/frameworks, so nothing here claims shipped behaviour.
