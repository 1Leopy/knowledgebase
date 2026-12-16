---
id: b4a314d6-1480-48eb-b472-32cd3082852b
---

# Why Kotlin, and the Toolchain

**Kotlin is a JVM language for Android apps — Google's preferred Android language — with shorter, safer code than Java.**

## Before you start
<!-- bite: ee13bb16-8271-4602-935c-9c878d8ef1c7 -->

You should already be able to write a small programme with variables, choices, loops and functions, and read a line from a terminal. [[programming-fundamentals/index|Programming Fundamentals]] covers those shared ideas if you need them again. [[languages/09-kotlin/00-introduction|00 — Introduction to Kotlin]] said what Kotlin is for and what to have ready before starting.

After this lesson you will be able to:

1. Say what Kotlin keeps from Java and what it changes on the language surface.
2. Name the Gradle and `kotlinc` spellings as fragments to check and record on your own machine, pinning no version.
3. Predict what the greet snippet and the User copy snippet should print.
4. Say plainly what Kotlin does not fix.

Prediction comes before every reveal: write the line you expect first, then compare it with the modelled trace.

## What Kotlin is
<!-- bite: fa1284b7-9814-4977-8cda-e0a5419aa261 -->

But what does a Java programmer gain by switching the language while keeping the platform? **A JVM language designed to fix Java's ergonomics without abandoning its ecosystem.** JetBrains built it, Google made it Android's official language in 2017 and Kotlin-first in 2019 — $2019 - 2017 = 2$ years between those two steps.

**Where it's used:**

- **Android** — this is the main answer. New Android is essentially all Kotlin
- **Server-side** — Ktor, Spring Boot with Kotlin. Real and growing
- **Kotlin Multiplatform** — shared logic across iOS, Android, web, desktop → [[mobile/14-native-vs-cross-platform|KMP]]

**The design goal:** concise, null-safe, and **100% interoperable with Java.** You can call Java from Kotlin and Kotlin from Java, in the same file tree, which is why adoption could be incremental.

## Think of it like this
<!-- bite: 728f1f01-5182-416e-ac74-0bd82a55b1a6 -->

Think of learning a new dialect of a language you already speak fluently, to use with the same traders in the same market. The market, its roads and its opening hours stay exactly as they were. What changes is how you ask: shorter sentences, a clearer warning when a price is missing, and fresh words for jobs the old dialect made clumsy. Nobody has to rebuild the market to speak the new dialect.

**Where the analogy stops working.** A dialect never changes a market's foundations. A programming language still runs on the Java Virtual Machine, so startup time, memory use and garbage-collection pauses belong to that platform, and a Java library's missing-value habits cross the border unchanged. The next sections separate those two halves: what transfers, and what only the surface changes.

## Where we stopped
<!-- bite: 9eb84c18-3d82-4564-9d79-074f1eed7639 -->

There is no programme folder yet. The examples are standalone snippets gathered by name across the first lessons — the greet snippet and the User snippet here, the maybe and user snippets in the null-safety lesson, the UiState snippet in the types lesson, and the users collection snippet in the functions lesson — rather than one invented cumulative project. A snippet shown in full is a whole programme; a snippet that leans on types defined elsewhere is labelled a fragment. Nothing in these snippets has been run on the authoring machine, so every output below is what it should print or return, modelled and asserted in `scripts/diagrams/kotlin_course.py`.

## Terms used in this lesson
<!-- bite: a635b8c4-8454-48f8-856e-23d2f3d8ce8e -->

1. **JVM (Java virtual machine)**: The platform Java programmes compile to and run on. Kotlin compiles to the same platform, so the libraries, memory model and garbage collection underneath carry over.
2. **Property**: A named value belonging to an object or class, declared with `val` or `var`. Properties replace most getter and setter ceremony.
3. **`val`**: An immutable declaration — the binding cannot be reassigned after it is made. The strong convention in Kotlin is to prefer `val`.
4. **`var`**: A mutable declaration — the binding can be reassigned. Needed where a value genuinely changes.

## Terms used in this lesson: tools and interoperability
<!-- bite: bf96c62c-4b7b-48b1-8929-94e8cfdb8a5c -->

5. **Gradle**: The build tool named throughout. A project declares itself in `build.gradle.kts`, the Kotlin DSL build file, and `./gradlew` is the project wrapper spelling used inside a project that has one.
6. **IDE (integrated development environment)**: The editor that builds and runs programmes for you. IntelliJ IDEA and Android Studio are the two named here, both from JetBrains.
7. **Interoperability**: Kotlin code calling Java, and Java code calling Kotlin, in the same file tree. The claim in the notes is that this holds completely — 100% — which is what made gradual adoption possible.
8. **Fragment**: Code shown as a spelling to check on your own machine, not as a run from the authoring machine. Toolchain commands and versions in this lesson are fragments.

## What transfers from Java
<!-- bite: 9514c152-ef84-4083-8509-8da2462a2886 -->

**A great deal.** The JVM, the memory model, garbage collection, the collections framework, the entire library ecosystem, and most of the tooling → [[languages/01-java/index|the Java course]].

**What Kotlin changes is the language surface**, not the platform:

| Java | Kotlin |
|---|---|
| `null` everywhere | **Nullability in the type system** |
| Getters, setters, boilerplate | Properties, `data class` |
| Checked exceptions | None |
| Statements | **Expressions** — `if`, `when`, `try` all return values |
| Threads, `CompletableFuture` | **Coroutines** |
| Utility classes | **Extension functions** |

That is $6$ rows, and every row is a surface change. The costs underneath stay where Java left them.

## Seeing the toolchain and JVM map
<!-- bite: b7a15747-230e-45c5-9453-9fc4407c12c6 -->

One picture for the whole transfer: two languages on the left, one bytecode and one JVM underneath.

![The Kotlin and JVM map: hello.kt snippets and unchanged Java sources both compile to JVM bytecode, Gradle with the Kotlin DSL builds and tests with dependency versions kept in one catalogue file, and the JVM runs both languages with garbage collection and the memory model carried over from Java](images/kt-toolchain-jvm.svg)

## The toolchain
<!-- bite: 0a1c3a8b-7786-4558-a2a5-bc5d166f9d77 -->

These three spellings are fragments — for your machine to answer, not a run recorded here:

```bash
./gradlew build
./gradlew test
kotlinc hello.kt -include-runtime -d hello.jar     # rarely used directly
```

**Gradle with the Kotlin DSL** (`build.gradle.kts`) is standard — and Gradle is the most-complained-about part of Android development. **Use version catalogs** (`libs.versions.toml`) to keep dependency declarations sane.

**IntelliJ IDEA / Android Studio** — both JetBrains, and the Kotlin support is excellent because they're the same company that makes the language. **The Java-to-Kotlin converter** (paste Java into a `.kt` file) is genuinely useful for learning.

## Step 1: check your tools and record the versions
<!-- bite: eb3e792e-9f4e-4e5c-9b2a-6aee53512b7e -->

On your own machine, run each spelling once and write down the exact version string it prints. No version is pinned anywhere in this lesson, because the honest record is the one your toolchain gives you:

```bash
kotlinc -version
./gradlew --version
```

The second spelling belongs inside a project folder that has a Gradle wrapper; outside one, there is nothing to run. If a line answers "command not found", that tool is not installed on your path yet — fix that first, because every later snippet spends the same two tools.

**Done when** you have recorded, word for word, what each command printed on your machine — or written down plainly which one is missing — and you can say which spellings above are fragments rather than runs.

## Step 2: write the greeting snippet
<!-- bite: 0c47e4b2-8eda-4bcf-bb93-0acc848242b0 -->

Write this programme file, `hello.kt`. A `main` function is added so the snippet is a whole programme; the `greet` line itself keeps its original shape, with a default argument and a string template:

```kotlin
fun greet(name: String, greeting: String = "Hello"): String = "$greeting, $name"

fun main() {
    println(greet("Ada"))
    println(greet(name = "Ada", greeting = "Hi"))
}
```

Predict both lines before compiling: the first call omits `greeting`, so the default must supply it; the second names both arguments.

**Done when** the programme should print `Hello, Ada` on the first line and `Hi, Ada` on the second — written-not-run here, so on your machine the lines either match those two or they do not.

## The syntax, briefly
<!-- bite: 5f1a2e29-857e-4983-9f5b-e9ad0cb33408 -->

```kotlin
fun greet(name: String, greeting: String = "Hello"): String = "$greeting, $name"

val x = 5              // immutable — PREFER THIS
var y = 5              // mutable

data class User(val id: String, val name: String)   // equals, hashCode, toString, copy — free
```

**`val` over `var` is the strong convention** — and unlike Java's `final`, it's short enough that people actually use it. The types of `x` and `y` are not written: the compiler infers them from the values.

## The syntax, briefly: `when` as an expression
<!-- bite: 9a8a341f-7498-4d43-b45d-5b1a71b5a0da -->

This fragment leans on a `Status` type defined elsewhere, so it is a fragment, not a whole programme:

```kotlin
val result = when (status) {                        // an EXPRESSION
    Status.ACTIVE -> "running"
    Status.CLOSED -> "done"
}
```

**Everything is an expression**, which removes a lot of Java's ceremony: no ternaries needed, no assigning in every branch. The `when` above returns its text directly into `result`.

## `data class` — the feature you'll notice first
<!-- bite: dc5ae03f-46f9-4ea2-8897-edf81fd29c63 -->

```kotlin
data class User(val id: String, val name: String, val age: Int)

val u = User("1", "Ada", 36)
val older = u.copy(age = 37)          // immutable update
val (id, name, _) = u                 // destructuring
```

**`equals`, `hashCode`, `toString`, `copy` and `componentN` are generated.** A Java equivalent runs to dozens of lines and gets `equals`/`hashCode` wrong regularly. **Java records cover some of this now**, but `copy` with named arguments is still better.

## Step 3: predict the User copy before you run it
<!-- bite: 44aeb707-fc68-4fec-8998-6271d1c0012b -->

Write the User snippet as its own small programme and predict all three printed lines on paper first:

```kotlin
data class User(val id: String, val name: String, val age: Int)

fun main() {
    val u = User("1", "Ada", 36)
    val older = u.copy(age = 37)
    println(older.age)
    println(u.age)
    val (id, name, _) = u
    println("$id $name")
}
```

**Done when** your prediction says the copy shows $37$, the original still shows $36$, and the destructured line shows `1 Ada` — and the programme should print exactly those three lines, in that order.

## What Kotlin doesn't fix
<!-- bite: 2a24afa2-25b5-4ebe-8d57-d43c8ec40c02 -->

Being honest:

- **It's still the JVM** — startup time, memory footprint, GC pauses → [[languages/01-java/index|JVM internals]]
- **Gradle is still Gradle**
- **Compile times are slower than Java's**, noticeably, especially with annotation processing (KSP is faster than kapt — use it)
- **Null safety stops at the Java boundary.** Platform types (`String!`) are Kotlin admitting it doesn't know, and they can still cause a NullPointerException

## Key insight
<!-- bite: 7be38628-a635-4a35-adca-c8a6aaf04752 -->

**Kotlin is Java's ecosystem with twenty years of language-design hindsight applied to the syntax.** Everything about the platform transfers; what changes is that null is in the type system, boilerplate is generated, everything is an expression, and concurrency is coroutines instead of threads. Knowing Java makes Kotlin quickly familiar — the part that takes longest to learn properly is coroutines.

## Worked example 1: the greeting, call by call
<!-- bite: d1e5caaf-3b24-4854-983f-ac49e31cc5c2 -->

Trace the two calls from Step 2, one substitution at a time:

1. `greet("Ada")` — only `name` is given, so `greeting` takes its default: `Hello`.
2. The template builds `$greeting, $name` → `Hello, Ada` — $10$ characters including the comma and space.

1. `greet(name = "Ada", greeting = "Hi")` — named arguments fill both parameters explicitly, in any order.
2. The template builds → `Hi, Ada`.

**Answer:** the default supplies the word the caller omits, and named arguments make the omission visible rather than positional — a caller who reads the call sees exactly which parameter got which value.

## Worked example 2: which side of the transfer table?
<!-- bite: a9f42847-c5d3-4b0b-a234-78c198545119 -->

Three complaints land on the same desk. Decide each one from the table, one line at a time:

1. "Our JVM service still pauses for garbage collection." — **Platform, unchanged.** The left-hand column's costs stay; no row in the table touches them.
2. "A missing value crashed code that never checked for one." — **Surface, changed.** Nullability moves into the type system, which is the next lesson's whole subject.
3. "Every data holder needs forty lines of getters, setters and equality." — **Surface, changed.** Properties and `data class` generate that boilerplate.

## Worked example 3: the User copy, field by field
<!-- bite: e3e0b200-f25b-4f6f-894b-46ed9482c2c5 -->

Start from `User("1", "Ada", 36)`, one operation per line:

1. `u.copy(age = 37)` — copies the three fields, then changes only the named one: age $36 \to 37$.
2. Read back: `older.age` is $37$, because the copy carries the new value.
3. Read back again: `u.age` is still $36$, because `copy` never touches the original.
4. `val (id, name, _) = u` — destructuring reads fields in declaration order: `id` is `1`, `name` is `Ada`, the rest is discarded.

**Answer:** $37$ for the copy, $36$ for the original, `1 Ada` for the destructured pair.

## The Kotlin in this lesson
<!-- bite: b323c4fd-6799-41cd-ad3c-c68a2f860931 -->

1. **One platform, two languages**: Kotlin and Java compile to the same JVM bytecode and share libraries, so a team can mix them in one file tree.
2. **Properties over fields**: `val` for an immutable binding, `var` only where reassignment is real — the convention people actually follow because it is short.
3. **Expression bodies**: `fun greet(...): String = "$greeting, $name"` returns its single expression, with a default argument filling what a caller omits.
4. **`data class`**: `equals`, `hashCode`, `toString`, `copy` and `componentN` generated from the primary constructor, so `copy(age = 37)` is an immutable update.
5. **`when` as an expression**: branches return values directly, removing ternaries and assign-in-every-branch ceremony.
6. **Checked-and-recorded toolchain**: `./gradlew build`, `./gradlew test` and one direct `kotlinc` spelling, all fragments with no version pinned.

## Common pitfalls and traps
<!-- bite: da0cddc4-a2c2-4c87-a8a7-4da1783ba368 -->

1. **Expecting Kotlin to fix platform costs.** Startup time, memory footprint and garbage-collection pauses are the JVM's, carried over unchanged. Shorter syntax does not shorten a collection pause.
2. **Treating a fragment as a run.** The three toolchain spellings and every version are check-and-record items on your own machine. Copying a version string out of a lesson into a build file pins what should be recorded.
3. **Reaching for `var` by habit.** The convention is `val` first, because an immutable binding is the safer default and the shorter word is the one people actually type.
4. **Assuming the Java boundary is safe too.** Null safety stops where Java types begin: a platform type admits Kotlin does not know, and a missing value there can still crash the programme.
5. **Running `./gradlew` outside a project.** The wrapper spelling only exists inside a folder a Gradle project created. Outside one it answers that there is no wrapper to run — scaffold the project shape first.

## Check your understanding
<!-- bite: f52c902d-6093-44f0-84c1-8ba254363c72 -->

Try each one before you open the answer.

1. <!-- q: mcq id="1d743510" -->
   Kotlin code runs on which platform, shared with Java?

   - [ ] A new runtime that replaces the JVM
   - [x] The JVM — same bytecode, libraries, memory model and garbage collection
   - [ ] Only inside Android Studio, with no other runtime

   <details><summary>Answer</summary>

   The JVM. Kotlin changes the language surface; the platform underneath — bytecode, libraries, GC and tooling — transfers from Java.

   </details>

2. <!-- q: exact id="9e25de4b" answer="2" -->
   Google made Kotlin Android's official language in $2017$ and Kotlin-first in $2019$. $2019 - 2017$ is how many years?

   <details><summary>Answer</summary>

   $2019 - 2017 = 2$ years — the gap between the two steps named in the opening section.

   </details>

3. <!-- q: gap id="2f88d6b3" answers="val" -->
   The strong convention prefers an immutable ___ binding over a mutable one.

   <details><summary>Answer</summary>

   `val`. It is the declaration people actually use because, unlike Java's `final`, it is short.

   </details>

4. <!-- q: mcq id="0ae3421b" -->
   What is the status of the `./gradlew build` and `kotlinc hello.kt` spellings here?

   - [ ] Commands already run on this machine, outputs recorded
   - [x] Labelled fragments: check them on your own machine and record the exact versions yours prints
   - [ ] Versions pinned by the lesson for every reader

   <details><summary>Answer</summary>

   Fragments to check and record. No Kotlin compiler exists on the authoring machine, and no version is pinned — your toolchain's own strings are the record.

   </details>

5. <!-- q: open id="ed4e5848" -->
   Why could a Java team adopt Kotlin gradually instead of rewriting everything at once?

   <details><summary>Answer</summary>

   Model answer: the languages are 100% interoperable in one file tree, so Java and Kotlin sources compile side by side to the same JVM bytecode and call each other. A team converts file by file and keeps the libraries, tooling and platform it already has.

   </details>

6. <!-- q: exact id="23633d75" answer="37" -->
   `val u = User("1", "Ada", 36)` and `val older = u.copy(age = 37)`. What should `older.age` be?

   <details><summary>Answer</summary>

   $37$ — the copy carries the named change. The original `u` stays at $36$; `copy` never mutates it.

   </details>

## Check your understanding: worked problems
<!-- bite: 49bc5414-c269-4258-9ce0-2321a483cb54 -->

1. <!-- q: exact id="02fe3261" answer="Hello, Bola" accept="Hello,Bola" -->
   `greet` has a default greeting of `Hello`. What should `greet("Bola")` return?

   <details><summary>Answer</summary>

   `Hello, Bola` — the caller supplies only the name, so the default greeting fills the template.

   </details>

2. <!-- q: exact id="301d5212" answer="40" -->
   A user starts at age $36$ and `copy(age = 40)` makes a second value. What age should the copy show?

   <details><summary>Answer</summary>

   $40$ — the one named field changes; the $36$ original is untouched.

   </details>

3. <!-- q: exact id="2d214b0c" answer="3" -->
   The uses named are Android, server-side work, and Kotlin Multiplatform. How many uses is that?

   <details><summary>Answer</summary>

   $3$ uses — Android first, then server-side, then shared code across platforms.

   </details>

4. <!-- q: open id="60c967da" -->
   A colleague says: "Kotlin is faster to write, so our garbage-collection pauses will shrink." Correct them in two sentences from the transfer table.

   <details><summary>Answer</summary>

   Model answer: the table changes the language surface, not the platform, and GC pauses are listed under what Kotlin does not fix. Writing shorter code leaves startup, memory footprint and collection pauses exactly where Java left them.

   </details>

## Practice — independent task
<!-- bite: c49ae630-3ca6-414b-8f47-d3e95fef2f87 -->

1. In `hello.kt`, change the name argument to your own name and predict both printed lines on paper before compiling. Record your `kotlinc -version` string beside the file.
2. In the User snippet, choose an age change of your own, predict both ages and the destructured line, then run and compare.

**Done when** your recorded version string is written down, both programmes should print the lines you predicted — `Hello` by default on the first greet call, the copy's new age beside the original's old age — and you can classify three changes from the table as platform or surface without looking.

## Tradeoffs, limits and extensions
<!-- bite: 11de1232-be23-4660-8eea-442606e93b4d -->

The surface-first bargain is the whole lesson: shorter, null-aware, expression-shaped code on a platform whose costs do not move. Compile times slower than Java's and a Gradle build are the named prices of that bargain, with KSP named as the faster annotation-processing route. The shared platform behaviour itself — garbage collection, the memory model, the collections framework — stays `[reference]` here, taught in [[languages/01-java/index|the Java course]] because it applies unchanged, and nothing in this lesson measures it.

## Before moving on
<!-- bite: e5b7b2ed-56ce-4674-9374-5b200fafc75c -->

The greet snippet runs on defaults and named arguments, the User snippet copies without mutating, and the toolchain spellings are recorded fragments rather than pinned versions. One inherited Java habit survives all of that untouched: a value that might be missing, passed around as an ordinary value until something dereferences it. Kotlin's answer to that habit is the next lesson's whole subject.

**Next:** [[languages/09-kotlin/02-null-safety|02 — Null Safety]]. Nullability in the type system, the safe-call, Elvis and smart-cast toolkit, and the platform-type hole at the Java boundary.

## Related
<!-- bite: 11d6e58c-58ec-4cab-b656-6ead83a45331 -->

- [[languages/09-kotlin/index|the Kotlin course]]
- [[languages/01-java/index|Java]] — the platform underneath, and it still applies
- [[mobile/frameworks/android/index|Android]] — the main destination

## About this lesson
<!-- bite: fcfc9dff-e3aa-41fe-98f3-f687055500c7 -->

- **Not run yet:** no Kotlin compiler exists on the authoring machine (one bounded recheck: `which kotlinc kotlin` found nothing; `~/.sdkman/candidates/kotlin/*/bin/kotlinc`, `/opt/kotlin*/bin/kotlinc` and `/usr/share/kotlin/bin/kotlinc` do not exist; nothing was installed or downloaded), so the greeting programme and the User copy programme above are what they should print, modelled in `scripts/diagrams/kotlin_course.py` (`Hello, Ada` and `Hi, Ada` from the greet snippet; the User copy at age $37$ against an original at $36$; $6$ transfer rows; $3$ named uses) — asserted there before drawing, not observed Kotlin behaviour. A LIVE-style queue entry for this subject puts the first real compile-and-run of these snippets first among lessons 01–04's risks, ahead of any Gradle or Android Studio check.
- **Level:** Beginner. Lesson 01 of [[languages/09-kotlin/index|Kotlin]]: what Kotlin is for, what transfers from Java, and the toolchain spellings as check-and-record fragments. The subject stays deliberately shorter than the Java subject because the Java course already covers the shared JVM, and this lesson covers what Kotlin adds. `[reference]` — from the pre-conversion notes for this subject (Aug 2026), read from sources rather than learned through shipped production experience; the modelled traces here do not turn that into run evidence.
- **Sources:** the Kotlin subject's pre-conversion lesson 01 notes and subject page (reference, Aug 2026).
