# Swift

## What Swift is

**Swift is Apple's programming language for building iPhone, iPad and Mac apps.** It is designed to be safe and quick to write.

**Apple's language, and the only first-class way onto iOS.** Statically typed, memory-safe, value-oriented, with a modern type system and structured concurrency.

**~15 notes, ~66,900 words** (`wc -w` over lesson files 00–15 = 66,921 words; lessons 00–12 alone were 53,095 words before this phase) (plus the 00 introduction), built Aug 2026 alongside [[mobile/index|the mobile track]]. **The whole subject revised to the teaching standard Dec 2026** (batches 1–3: What-first openings, numbered terms, asserted pictures, tagged quizzes, practice with a Done-when; no swiftc exists on the recording machine, so programmes are labelled written-not-run and counted claims asserted in the diagram script — the C#/Kotlin modelled discipline, with actor/async scheduling modelled as explicit traces and every figure labelled modelled or reference). **The beast-tier phase completed Dec 2026**: capstone lessons 13–15 (`logwatch-swift`, gathered independently from the named-snippet thread — profile, Point/Node, Person/Apartment, Greeter, `LoadState` and the batch-3 actor/testing/interop shapes) and an [[languages/08-swift/interview/index|interview bank]], under the same modelled discipline — capstone programmes written-not-run fragments, every counted claim asserted in the diagram script before drawing, actor/async scheduling and allocation pairs labelled modelled-not-measured. `[reference]`.

> **The one idea:** Swift is *safe by making unsafety explicit.* You cannot accidentally use nil, accidentally alias a collection, accidentally update the UI off the main thread, or (in Swift 6) accidentally race. **The escape hatches all exist — `!`, `class`, `Unsafe`, `@unchecked` — and every one of them is deliberately noisy.** Read the language through that and its design stops feeling fussy.

## Why this exists

The vault had [[game-development/engines/unity/index|C# for Unity]] and no Swift — so it covered Apple's ecosystem nowhere, despite iOS being half of [[mobile/index|mobile]]. This closes that.

**The honest scope note:** Swift is a genuinely well-designed language locked to one vendor's platforms. **Learn it to ship on Apple platforms** — as a general-purpose skill it doesn't compete with Go or Python outside that world.

## Reading order

**01–03 are the model** and are worth reading in order. 04–09 are the language's features. 10–12 are the runtime and the tooling. 13–15 are the capstone — one programme, `logwatch-swift`, gathered independently from the named-snippet thread rather than continued from a cumulative folder.

- [[languages/08-swift/00-introduction|00 — Introduction to Swift]] — what the language is for and the route through the subject, before lesson 01.
1. [[languages/08-swift/01-why-swift-and-the-toolchain|why-swift-and-the-toolchain]] — **[Beginner]** — what it's for, SPM, and an honest word about Xcode
2. [[languages/08-swift/02-values-references-and-optionals|values-references-and-optionals]] — **[Beginner → Intermediate]** — **the two defining ideas.** Structs copy, classes share; there is no null, and absence is a type
3. [[languages/08-swift/03-memory-and-arc|memory-and-arc]] — **[Intermediate]** — deterministic deallocation without a GC, and **the one bug it doesn't prevent**: retain cycles, and `[weak self]`
4. [[languages/08-swift/04-protocols-and-generics|protocols-and-generics]] — **[Intermediate → Advanced]** — protocol extensions instead of base classes, and **`some` vs `any`, which is where the performance lives**
5. [[languages/08-swift/05-enums-and-pattern-matching|enums-and-pattern-matching]] — **[Intermediate]** — sum types, and **the single biggest quality improvement available in application code**
6. [[languages/08-swift/06-error-handling|error-handling]] — **[Intermediate]** — `throws`, the three `try`s, typed throws, and where `try?` costs you
7. [[languages/08-swift/07-closures-and-collections|closures-and-collections]] — **[Intermediate]** — the `$0` syntax that makes SwiftUI readable, laziness, `@escaping`, and why strings aren't arrays
8. [[languages/08-swift/08-structs-classes-and-initialisation|structs-classes-and-initialisation]] — **[Intermediate]** — the initialiser rules, property observers, and **what `@State` actually is**
9. [[languages/08-swift/09-codable-and-json|codable-and-json]] — **[Intermediate]** — free serialisation, and the two things you must customise: **dates, and unknown enum values**
10. [[languages/08-swift/10-concurrency-and-actors|concurrency-and-actors]] — **[Advanced]** — structured concurrency, actors and reentrancy, `@MainActor`, and **Swift 6 making data races a compile error**
11. [[languages/08-swift/11-testing-and-tooling|testing-and-tooling]] — **[Intermediate]** — Swift Testing, what's worth testing, the sanitizers, and **the Xcode rituals that aren't your fault**
12. [[languages/08-swift/12-interop-and-performance|interop-and-performance]] — **[Advanced]** — Objective-C and C, and where Swift's costs actually are
13. [[languages/08-swift/13-capstone-1-logwatch-swift-parse-and-aggregate|capstone-1-logwatch-swift-parse-and-aggregate]] — **[Advanced]** — the independent assembly begins: CLF lines into a `LogEntry` struct or a nil refusal, one-pass dictionary aggregate, exhaustive status switch
14. [[languages/08-swift/14-capstone-2-logwatch-swift-fetch-and-report|capstone-2-logwatch-swift-fetch-and-report]] — **[Advanced]** — bounded concurrent stub fetch through an actor-isolated fetcher, collected by name, and the atomic temp-and-replace report
15. [[languages/08-swift/15-capstone-3-logwatch-swift-testing-and-pricing|capstone-3-logwatch-swift-testing-and-pricing]] — **[Advanced]** — XCTest fragments with modelled verdicts (no coverage claimed), and the pricing pass over the report in modelled creations — modelled, not measured

## If you only take three things

1. **Prefer structs.** Value semantics remove a whole class of aliasing bugs, and copy-on-write makes them cheap ([[languages/08-swift/02-values-references-and-optionals|02]]).
2. **`[weak self]` in closures you store.** That plus `weak` delegates is 90% of Swift memory management ([[languages/08-swift/03-memory-and-arc|03]]).
3. **Model state as an enum, not several booleans.** The compiler then makes invalid states unrepresentable ([[languages/08-swift/05-enums-and-pattern-matching|05]]).

## Interview prep

[[languages/08-swift/interview/index|Swift interview bank]] — 31 questions across values and optionals, memory/protocols/errors, and concurrency/Codable/interop, in the strong-answer/follow-up/detail format, under the same modelled honesty as the lessons (fragments labelled, scheduling and allocation pairs labelled modelled, no `swiftc` run claimed).

## Related
- [[mobile/frameworks/ios/index|iOS]] — the platform this language exists for
- [[mobile/index|mobile]] — the course this was written alongside
- [[languages/index|languages]] · [[languages/projects|projects]]
- [[languages/03-rust/index|Rust]] — the nearest comparison: same safety instincts, stricter enforcement
