---
id: dd501ffe-7a35-4083-9457-7e4124a7579f
---

# Why Dart, and the Toolchain

**Dart is the language you write Flutter apps in — one codebase for Android, iPhone and the web, compiled just in time in development and ahead of time for release.**

## Before you start
<!-- bite: 51098695-94bb-4a6a-8976-11c47c0e155c -->

You should already be able to write a small programme with variables, choices, loops and functions, and read a line from a terminal. [[programming-fundamentals/index|Programming Fundamentals]] covers those shared ideas if you need them again. [[languages/10-dart/00-introduction|00 — Introduction to Dart]] said what Dart is for and what to have ready before starting.

After this lesson you will be able to:

1. Say what Dart keeps familiar from Java, C# or TypeScript, and what its one clever compilation decision buys Flutter.
2. Name the `dart`, `flutter` and `pub` spellings as labelled fragments to check and record on your own machine, pinning no version.
3. Predict what the syntax programme and the greet calls should print.
4. Say plainly where Dart is weaker outside Flutter.

Prediction comes before every reveal: write the line you expect first, then compare it with the modelled trace.

## What Dart is
<!-- bite: e3129d7d-c4e4-4b22-ab89-d534445118a6 -->

But what does a Java, C# or TypeScript programmer actually gain here, and what is being committed to? **A statically-typed, garbage-collected, object-oriented language** that Google built for client applications. Familiar if you know Java, C# or TypeScript — the syntax holds no surprises.

**Why you'd learn it: Flutter.** That's the honest answer. Dart on the server exists (`shelf`, `dart_frog`) and is niche; Dart for the web is legacy. **Learning Dart means committing to Flutter**, and that's a reasonable commitment — just make it knowingly.

## Think of it like this
<!-- bite: 9f21e8b6-1f29-4e31-8aaa-417a3b866ec8 -->

Think of one workshop manual used in two ways. During practice sessions the instructor can change a step and you immediately try the new step, keeping the piece of work already on your bench exactly where it is. For a customer job, the same manual is prepared in advance, step by step, so the work runs smoothly from the first minute. Dart's pair of compilation modes gives Flutter those two experiences from the same source.

**Where the analogy stops working.** A manual does not compile anything, and the prepared version is not the practice version read faster. The same Dart code is decided into two different forms: a flexible form that accepts a change while the app keeps running, and a finished form with no interpreter to warm up.

## Where we stopped
<!-- bite: 654cff5f-57b9-469d-8dfc-b885e0aa4c22 -->

There is no programme folder yet. The examples are standalone snippets gathered by name across the first lessons — the syntax snippet and the greet snippet here, the maybe snippet in the types lesson, and the User snippet and users collection snippet in the classes lesson — rather than one invented cumulative project, so no project tree is shown. A snippet shown in full is a whole programme; a snippet that leans on types defined elsewhere is labelled a fragment. Nothing here was run on the authoring machine, so every output below is what it should print or return, modelled and asserted in `scripts/diagrams/dart_course.py`.

## Terms used in this lesson
<!-- bite: 82ed79ce-548e-481c-99d4-3faabdc1018e -->

1. **Statically typed**: Each value's type is fixed by the compiler, from what you write or from what it infers. A wrong kind of value is refused before the programme runs, not discovered by it.
2. **Garbage-collected**: Memory the programme no longer uses is cleaned up automatically. You do not free objects by hand.
3. **JIT (just-in-time compilation)**: Compilation that happens while the programme runs, in development. It is the flexible half of Dart's pair — the half that accepts a change mid-run.
4. **AOT (ahead-of-time compilation)**: Compilation completed before the programme runs, for release. The finished app carries native machine code, with no interpreter warm-up.

## Terms used in this lesson: tools and declarations
<!-- bite: 9941f2b3-df01-4182-a7e7-3fc6059330f5 -->

5. **Hot reload**: Saving a change while a Flutter app runs, and seeing the running screen update with its state kept — your place in a form or a navigation stack survives the edit.
6. **`pub`**: Dart's package manager, with `pub.dev` as its registry. Dependencies are declared in `pubspec.yaml`.
7. **`final`**: A declaration set once at runtime. The value can be anything the runtime decides, but the binding never changes after that first setting.
8. **`const`**: A compile-time constant. The value is known before running and canonicalised — identical constant values are the same value.

## The two compilation modes — the thing that makes Flutter work
<!-- bite: 72111d71-e36a-4b9c-b715-c5728bb6bcf4 -->

This is Dart's genuinely interesting property:

| | Development | Release |
|---|---|---|
| Mode | **JIT** | **AOT** |
| Gives you | **Stateful hot reload in under a second** | Native machine code, fast startup |

**Hot reload is the reason Flutter's iteration loop feels good**, and it's a direct consequence of JIT in development. Change a widget, save, and the UI updates **while keeping its state** — you don't lose your place in a form or a navigation stack.

**AOT in release** means no interpreter warm-up and no JIT pauses, which matters for animation smoothness.

**Most languages pick one.** Dart shipping both, with the same source, is the design decision that justifies its existence.

## Seeing the Dart and Flutter map
<!-- bite: 1c560502-7fbb-4f7a-ba47-2e7f1f90ce47 -->

One picture for the whole arrangement: one codebase, two compilation lives, and the tool spellings that drive each one.

![The Dart and Flutter map: one Dart codebase for Android, iOS, web and desktop runs just in time in development for stateful hot reload and ahead of time in release for native code, the dart and flutter command spellings are labelled fragments, and pubspec dependencies resolve through the pub registry](images/dt-toolchain-flutter.svg)

## The toolchain
<!-- bite: 30023624-78ef-4756-80ec-252b072ff646 -->

These `dart` spellings are fragments — for your machine to answer, not a run recorded here:

```bash
dart --version
dart create my_app
dart run
dart test
dart format .            # not configurable — that's the point
dart analyze
dart fix --apply         # auto-applies many lint fixes
```

## The toolchain: Flutter spellings and `pub`
<!-- bite: 8b72e6cb-1b84-4102-94cd-3879e5d5f7a9 -->

The `flutter` spellings are fragments on the same terms:

```bash
flutter create my_app
flutter run              # press r for hot reload, R for hot restart
flutter test
flutter build appbundle --release
```

## The toolchain: `pub` and formatting
<!-- bite: 2d9ed1f0-910f-4d1d-b41e-cc18bda16036 -->

**`pub` is the package manager**; `pub.dev` is the registry. Dependencies go in `pubspec.yaml` — these two version spellings are examples to check against, not pins to copy:

```yaml
dependencies:
  http: ^1.2.0
dev_dependencies:
  test: ^1.25.0
```

**Check package health on pub.dev before depending on it** — the scores and maintenance status are shown, and **an abandoned package is a real risk in an ecosystem this size.**

**`dart format` has no options.** Deliberately — the ecosystem doesn't argue about formatting.

## Step 1: check your tools and record the versions
<!-- bite: 52e0c2a5-cba9-403d-8443-8fb5207af9bd -->

On your own machine, run each spelling once and write down the exact version string it prints. No version is pinned anywhere in this lesson, because the honest record is the one your toolchain gives you:

```bash
dart --version
flutter --version
```

The second spelling belongs to a Flutter installation; without one there is nothing to run. If a line answers "command not found", that tool is not installed on your path yet — fix that first, because every later snippet spends the same two tools.

**Done when** you have recorded, word for word, what each command printed on your machine — or written down plainly which one is missing — and you can say which spellings above are fragments rather than runs.

## Step 2: write the syntax programme
<!-- bite: dba339f4-b429-4190-838f-275f0badd46d -->

Write this programme file. Predict both printed lines before running it — the second line needs one small addition done out loud:

```dart
void main() {
  final name = 'Ada';               // final = single assignment
  const pi = 3.14159;               // const = compile-time constant
  var count = 0;                    // inferred, mutable

  print('Hello, $name');            // interpolation
  print('Sum: ${1 + 2}');
}
```

**Done when** your prediction says `Hello, Ada` on the first line and `Sum: 3` on the second — $1 + 2 = 3$ — and the programme should print exactly those two lines.

## The syntax, briefly
<!-- bite: 96b3f149-5230-4a65-85db-86cbbfbee190 -->

```dart
String greet(String name, {String greeting = 'Hello', int? times}) =>
    '$greeting, $name';

greet('Ada', greeting: 'Hi');       // named arguments
```

The braces in the signature mark **named parameters**: `greeting` carries a default, and `times` is optional and nullable, so a caller may leave it out entirely.

## The syntax, briefly: `final`, `const` and named parameters
<!-- bite: f3834597-548f-48da-b8d5-05bd135167aa -->

**`final` vs `const`:** `final` is set once at runtime; `const` is known at compile time and canonicalised. **In Flutter, `const` constructors let the framework skip rebuilding a widget** — which is why `prefer_const_constructors` is a lint worth enabling → [[mobile/frameworks/flutter/index|Flutter]].

**Named parameters with `required`** are the Flutter idiom, and they're why widget constructors read the way they do. A defaulted named parameter needs no `required`; one without a default does.

## Step 3: predict the greet calls before you run them
<!-- bite: 7a434344-874b-471c-be59-f831f02462a9 -->

Add the `greet` function to the same file, and call it twice from `main`, having predicted both lines first:

```dart
String greet(String name, {String greeting = 'Hello', int? times}) =>
    '$greeting, $name';

void main() {
  print(greet('Ada'));
  print(greet('Ada', greeting: 'Hi'));
}
```

**Done when** the programme should print `Hello, Ada` on the first line and `Hi, Ada` on the second — the default supplying the word the first call omits, the named argument supplying it on the second.

## Where Dart is weaker
<!-- bite: 965cd98f-ee2f-49b1-ab68-3251375b20d3 -->

Being straight about it:

- **The ecosystem is small outside Flutter.** For anything non-UI you'll find fewer, less mature libraries than in Python, JS or the JVM world
- **No macros.** Code generation via `build_runner` fills the gap — `json_serializable`, `freezed` — and it's a build step that's slow and clunky compared to Kotlin's or Swift's compile-time generation. **This is Dart's most-felt weakness day to day.** Macros were long promised and the effort was shelved
- **Single-threaded per isolate.** No shared-memory threading → [[languages/10-dart/04-async-and-isolates|isolates]]
- **It's Google's**, and Google's track record with projects is a real consideration people weigh

## Key insight
<!-- bite: 9f7eb275-6090-4904-b5e2-2ff84fddc1e4 -->

**Dart is a deliberately unsurprising language whose one clever idea is shipping both a JIT and an AOT compiler** — which is what buys Flutter sub-second stateful hot reload in development and native performance in release. **Learn it for Flutter**; as a general-purpose language it has no argument against Kotlin, TypeScript or Go.

## Worked example 1: the syntax programme, declaration by declaration
<!-- bite: d654a436-964c-4ce6-b27d-5a6a6654e9a2 -->

Trace the Step 2 programme, one operation per line:

1. **`final name = 'Ada'`.** The type is inferred as `String`, and the binding is set once, at runtime, to `Ada`.
2. **`const pi = 3.14159`.** The value is known at compile time; nothing the runtime does can change it, and identical constants are canonicalised to one value.
3. **`var count = 0`.** Inferred as `int`, and mutable — the programme may reassign it later, unlike the two declarations above.
4. **`print('Hello, $name')`.** Interpolation substitutes the value in place: `Hello, Ada`.
5. **`print('Sum: ${1 + 2}')`.** One addition: $1 + 2 = 3$, then the line reads `Sum: 3`.

**Answer:** two lines — `Hello, Ada`, then `Sum: 3` — with the three declaration kinds doing three different jobs in the first three lines.

## Worked example 2: the greet calls, argument by argument
<!-- bite: 88c6056a-1aa7-45ba-86df-74e8e59d4fff -->

Trace both calls from Step 3:

1. **`greet('Ada')`.** Only the positional `name` is given. `greeting` takes its default, `Hello`; `times` is left out and stays null.
2. The interpolation builds `$greeting, $name` → `Hello, Ada` — $10$ characters including the comma and space.
3. **`greet('Ada', greeting: 'Hi')`.** The named argument fills `greeting` explicitly, overriding the default; `times` is still left out.
4. The interpolation builds → `Hi, Ada`.

**Answer:** the default supplies the word the first caller omits, and the named argument makes the second call's choice visible at the call site rather than positional.

## Worked example 3: which claim is a run, a rule, or a fragment?
<!-- bite: 7a8cb061-e4d7-4cfd-9408-05fc6b7edca0 -->

Three claims land on the same desk. Sort each one, one line at a time:

1. "`dart analyze` printed nothing when I ran it just now." — **A run, on your machine.** A spelling becomes a run only where somebody actually ran it; here it is recorded as a fragment either way.
2. "Hot reload keeps the form's state." — **A stated design consequence.** JIT in development is what makes stateful hot reload possible; no timing or session was measured while writing this lesson.
3. "`http: ^1.2.0` in `pubspec.yaml` is the version to use." — **A fragment.** The version spellings show the shape of a declaration; the version yours resolves is the one `pub` records on your machine.

**Answer:** one run (yours), one stated rule, one fragment — and only the first ever becomes evidence by being executed.

## The Dart in this lesson
<!-- bite: b05efa6d-73ef-46ee-a895-393e599cbe78 -->

1. **Two compilations, one source**: JIT in development buys stateful hot reload in under a second; AOT in release buys native code and fast startup with no interpreter warm-up.
2. **Declarations**: `final` is set once at runtime, `const` is a canonicalised compile-time constant, and `var` is inferred and mutable.
3. **Named parameters**: braces in a signature, a default where a value is expected, `int? times` where absence is allowed, and `required` where a named value has no default — the Flutter constructor idiom.
4. **Toolchain fragments**: seven `dart` spellings and four `flutter` spellings, checked and recorded on your own machine with no version pinned, plus `pubspec.yaml` declarations resolved through `pub`.
5. **Formatting as a decision refused**: `dart format` has no options, deliberately, so formatting is not argued about.
6. **The honest scope**: Dart exists for Flutter; outside it the ecosystem is small, macros are missing so code generation needs a build step, and each isolate is single-threaded.

## Common pitfalls and traps
<!-- bite: 7afd99c7-d6b9-4a00-8e0a-ccd186e06f5c -->

1. **Copying a version spelling as a pin.** The `pubspec.yaml` versions and both `--version` outputs are fragments to record on your own machine. A version copied out of a lesson pins what should be checked.
2. **Choosing Dart without the Flutter commitment.** Outside Flutter the library ecosystem is smaller and less mature, and the language carries no general-purpose argument against Kotlin, TypeScript or Go. Make the commitment knowingly, or pick another language.
3. **Hunting for format options.** `dart format` is deliberately not configurable. Time spent looking for its settings is spent on a decision the ecosystem already refused to reopen.
4. **Expecting macros to appear.** Code generation through `build_runner` is the standing answer, with its slow build step. Writing a plan that assumes compile-time macros will stall on the gap.
5. **Depending on a package by name alone.** Check its health on `pub.dev` first: an abandoned package in an ecosystem this size is a real risk, and scores and maintenance status are the evidence available.

## Check your understanding
<!-- bite: 168fd8e7-7518-412d-a317-a82ada65854f -->

Try each one before you open the answer.

1. <!-- q: mcq id="f6341d30" -->
   Dart ships two compilation modes from the same source. Which pairing is right?

   - [x] JIT in development for hot reload, AOT in release for native code
   - [ ] AOT in development for hot reload, JIT in release for native code
   - [ ] JIT for both, with hot reload switched on by a flag

   <details><summary>Answer</summary>

   JIT in development, AOT in release. The development mode is what accepts a change while the app keeps running; the release mode is finished native code.

   </details>

2. <!-- q: exact id="60d83bae" answer="3" -->
   `print('Sum: ${1 + 2}')`. What should the line show after the colon space?

   <details><summary>Answer</summary>

   $3$ — one addition inside the interpolation: $1 + 2 = 3$, giving `Sum: 3`.

   </details>

3. <!-- q: gap id="081a175c" answers="final" -->
   A declaration set once at runtime, whose binding never changes afterwards, is a ___ declaration: `final name = 'Ada'`.

   <details><summary>Answer</summary>

   `final`. It is set once when the runtime reaches it — unlike `const`, which is known at compile time, and unlike `var`, which may be reassigned.

   </details>

4. <!-- q: mcq id="3ce31a65" -->
   What is the status of the `dart analyze` and `flutter build appbundle --release` spellings here?

   - [ ] Commands already run on this machine, outputs recorded
   - [x] Labelled fragments: check them on your own machine and record the exact versions yours prints
   - [ ] Versions pinned by the lesson for every reader

   <details><summary>Answer</summary>

   Fragments to check and record. No Dart or Flutter toolchain exists on the authoring machine, and no version is pinned — your toolchain's own strings are the record.

   </details>

5. <!-- q: open id="15127f11" -->
   Why does stateful hot reload follow from JIT in development rather than from AOT in release?

   <details><summary>Answer</summary>

   Model answer: hot reload needs the running app to accept a changed widget while keeping its place in a form or navigation stack, which is the flexible, run-time-compiled half of the pair. AOT is prepared ahead of time for release — native code, fast startup, no interpreter — so there is no running session left to reload into.

   </details>

6. <!-- q: exact id="74e046fe" answer="11" -->
   The toolchain fragments show $7$ `dart` spellings and $4$ `flutter` spellings. How many spellings is that in total?

   <details><summary>Answer</summary>

   $11$ spellings — $7 + 4 = 11$, counted as fragments, with nothing run.

   </details>

## Check your understanding: worked problems
<!-- bite: 687f2601-cef1-4701-8b59-9ec7bca83f4b -->

1. <!-- q: exact id="6557b324" answer="Hello, Bola" accept="Hello,Bola" -->
   `greet` has a default greeting of `Hello`. What should `greet('Bola')` return?

   <details><summary>Answer</summary>

   `Hello, Bola` — the caller supplies only the name, so the default greeting fills the interpolation.

   </details>

2. <!-- q: exact id="4b132861" answer="Hi, Kemi" accept="Hi,Kemi" -->
   What should `greet('Kemi', greeting: 'Hi')` return?

   <details><summary>Answer</summary>

   `Hi, Kemi` — the named argument overrides the default greeting explicitly.

   </details>

3. <!-- q: exact id="f72d95c5" answer="4" -->
   One Dart codebase is aimed at Android, iOS, the web and desktop. How many platforms is that?

   <details><summary>Answer</summary>

   $4$ platforms — one codebase carried to each destination by the Flutter toolchain.

   </details>

4. <!-- q: open id="95bc7406" -->
   A colleague says: "Learning Dart is a neutral general-purpose choice; Flutter is optional." Correct them in two sentences from the weakening evidence above.

   <details><summary>Answer</summary>

   Model answer: learning Dart means committing to Flutter — server use is niche and web use outside Flutter is legacy, so outside that commitment Dart has no argument against Kotlin, TypeScript or Go. The ecosystem is small outside Flutter and macros are missing, which is known before starting rather than discovered afterwards, and is a reasonable commitment when it is made knowingly.

   </details>

## Practice — independent task
<!-- bite: 2f36488c-776f-487e-85e6-963b0bf76eff -->

1. Run both `--version` spellings on your own machine and record the exact strings beside your first Dart file. If one is missing, write down plainly which tool your path does not have yet.
2. In the syntax programme, change the name to your own name. Predict both printed lines on paper before running, then compare the greet lines as well.

**Done when** your recorded version strings are written down, the programme should print `Hello` with your name by interpolation and `Sum: 3` from the one addition, and you can say which of the eleven toolchain spellings are fragments rather than runs.

## Tradeoffs, limits and extensions
<!-- bite: 4844c087-3e35-439c-92eb-fc254272c744 -->

The pair of compilations trades rigidity for rhythm: development keeps the session alive and changeable, release gives up that flexibility for prepared native code. The fixed formatter trades configurability for an end to formatting arguments. Outside Flutter, the smaller ecosystem and the missing macros — filled by a slow `build_runner` step rather than compile-time generation — are the standing costs, and every package dependency earns a health check on `pub.dev` before it is trusted. Hot-reload speed, startup time and package quality beyond the stated shapes stay `[reference]` here: stated in the notes, not measured on this machine.

## Before moving on
<!-- bite: 6465ff33-c9d4-4703-9e1f-bbf6e1f352b5 -->

The syntax programme now interpolates and adds, the greet calls take defaults and named arguments, and the toolchain spellings are recorded fragments rather than pinned versions. One question every Flutter value raises next is whether it is allowed to be missing at all — a profile with no photo yet, a search with no result — and Dart's answer is written into the type itself.

**Next:** [[languages/10-dart/02-types-and-null-safety|02 — Types and Null Safety]]. Sound null safety, flow promotion and where it fails, and Dart 3's records, patterns and sealed classes.

## Related
<!-- bite: c72893f8-6e95-4240-be1e-af62f5ca0323 -->
- [[languages/10-dart/index|the Dart course]]
- [[mobile/frameworks/flutter/index|Flutter]] — the reason this exists
- [[languages/index|languages]]

## About this lesson
<!-- bite: a3c09f45-3fae-467f-975f-2f12350ab7e7 -->

- **Not run yet:** no Dart or Flutter toolchain exists on the authoring machine (one bounded recheck: `which dart flutter` found nothing; `/opt/flutter/bin/dart`, `~/flutter/bin/dart`, `~/.pub-cache/bin/dart` and `/usr/lib/dart/bin/dart` do not exist; nothing was installed or downloaded), so the syntax programme and the greet programme above are what they should print, modelled in `scripts/diagrams/dart_course.py` (`Hello, Ada` and `Hi, Ada` from the greet snippet; `Sum: 3` from $1 + 2$; $11$ toolchain fragments, $7$ `dart` and $4$ `flutter`; $4$ named platforms; $4$ listed weaknesses) — asserted there before drawing, not observed Dart behaviour. Hot-reload timing, startup behaviour and every `flutter`/`pub` spelling are stated shapes or fragments. A LIVE-style queue entry for this subject puts the first real compile, analyse and run of these snippets first among lessons 01–03's risks, ahead of any Flutter project check.
- **Level:** Beginner. Lesson 01 of [[languages/10-dart/index|the Dart subject]] — the JIT/AOT trick that makes hot reload possible, `pub`, and where Dart is weaker. This subject stays deliberately shorter because Dart holds few surprises for anyone who knows Java, C#, Kotlin, Swift or TypeScript, and the Flutter and mobile framework material lives in the mobile track, so Flutter depth here is bounded to what the snippets state. `[reference]` — from the pre-conversion notes for this subject (Aug 2026), read from sources rather than learned through shipped production experience; the modelled traces here do not turn that into run evidence.
- **Sources:** the Dart subject's pre-conversion lesson 01 notes and subject page (reference, Aug 2026).
