---
id: b8db9ba2-9797-403c-b7e2-88d8622b1da4
---

# Why Swift, and the Toolchain

**Swift is Apple's programming language for building apps on the iPhone, iPad, Mac and Apple Watch — statically typed, memory-safe, and safe by making unsafety explicit.**

## Before you start
<!-- bite: 140e99e6-2ea0-4519-9425-958994525314 -->

You should already be able to write a small programme with variables, choices, loops and functions, and read a line from a terminal. [[programming-fundamentals/index|Programming Fundamentals]] covers those shared ideas if they still feel shaky. [[languages/08-swift/00-introduction|00 — Introduction to Swift]] said what Swift is for and what to have ready before starting.

After this lesson you will be able to:

1. Say what Swift is for, and say plainly where it is not the natural choice outside Apple platforms.
2. Name the Xcode, Swift Package Manager and toolchain spellings as fragments to check and record on your own machine, pinning no version.
3. Predict what the first profile snippet should print.
4. Read a labelled-argument call the way Swift writes it.

Every spelling here is a fragment for your machine to answer. Nothing was run on the authoring machine, so every output is what a programme should print (see "About this lesson").

## What Swift is
<!-- bite: f9ddb716-8b36-4d80-afac-b87606c4db0e -->

But where does this language fit among the ones you already know? **Apple's replacement for Objective-C, open-sourced in 2015. A statically-typed, memory-safe, compiled language** with a modern type system — optionals, value types, generics, protocols, and structured concurrency.

**Why you'd learn it:** it's the only first-class way to build for iOS, macOS, watchOS, visionOS and tvOS — $5$ Apple platform families named in one breath. That's the honest answer — **Swift on the server exists and is niche**, and it doesn't meaningfully compete with Go or Rust outside Apple's ecosystem.

**The design goal, and it shows everywhere:** *safe by default, fast, and expressive.* Where C is unsafe by default and Java is safe by being simple, **Swift is safe by making unsafety explicit** — you cannot accidentally use nil, and you cannot accidentally overflow an integer.

## Think of it like this
<!-- bite: a6951116-b917-4dcf-9240-a96e80b6400d -->

Think of Swift as a well-kept workshop inside one company's building. The benches, the labelled drawers and the tool wall are all laid out by the same owner, and every risky tool sits in a rack with its name written large: you pick it up on purpose, where everyone can see you pick it up. Building for iPhone, iPad and Mac is walking into that workshop; the tools in it are the best in their trade.

**Where the analogy stops working.** A workshop door opens both ways. Swift's workshop door opens mainly one way: outside Apple's building, the same tools work for server and command-line jobs, but the flagship machines — the iOS Simulator, the signing tools, the app-submit desk — exist only inside. The next sections separate those two halves: what the language gives you everywhere, and what only the Apple building has.

## Where we stopped
<!-- bite: 8dc8f2c8-57f9-4405-8e32-3fb60c2ad723 -->

There is no programme folder yet, and none is invented for you. The examples are standalone snippets gathered by name across the first lessons — the profile snippet and the labelled-argument call here, the Point and Node snippets in the values lesson, the Person and Apartment snippets in the memory lesson, the Greeter snippet in the protocols lesson, and the LoadState snippet in the enums lesson — rather than one cumulative project. A snippet shown in full is a whole programme; a snippet that leans on types defined elsewhere is labelled a fragment. Nothing here was run on the authoring machine, so every output below is what it should print or return, modelled and asserted in `scripts/diagrams/swift_course.py`.

## Terms used in this lesson
<!-- bite: fb7bf667-e18d-42ba-a73a-943a40349438 -->

1. **Objective-C**: Apple's older language for its platforms, the one Swift replaced. Older Apple code and libraries still use it, which is why interop gets its own later lesson.
2. **Statically typed**: Types are known and checked before the programme runs. A missing value and a wrong-shaped value are preparation failures, not surprises found halfway through.
3. **Memory-safe**: The language takes whole classes of memory accidents off the table by design. In Swift the headline case is using a value that is not there.
4. **Optional**: A type that says a value may be absent, written with a question mark — `String?` means a string or nothing. Absence is part of the type, and the next lesson is devoted to it.

## Terms used in this lesson: the tools
<!-- bite: bcd39c67-d0fc-4bc0-ae08-1db225c711b0 -->

5. **Xcode**: Apple's development environment, on macOS. For iOS development there is no alternative — you need Xcode to build, sign and submit.
6. **Swift Package Manager (SPM)**: The dependency manager in the toolchain. Its manifest, `Package.swift`, is itself Swift code.
7. **SDK (software development kit)**: The platform libraries and tools a build links against. Apple's SDKs live with Xcode on macOS, which is why they are not on a Linux machine.
8. **Fragment**: Code shown as a spelling to check on your own machine, not as a run from the authoring machine. Toolchain commands and versions in this lesson are fragments.

## The toolchain
<!-- bite: 9900bb2d-1109-4ba5-a006-1a019291041a -->

**Xcode, on macOS.** For iOS development there is no alternative — you need Xcode to build, sign and submit.

These five spellings are fragments — for your machine to answer, not a run recorded here:

```bash
swift --version
swift build            # Swift Package Manager
swift test
swift run

xcodebuild -scheme MyApp -destination 'platform=iOS Simulator,name=iPhone 15' test
```

## The toolchain: SPM, and Xcode honestly
<!-- bite: 71b6730c-258c-4ceb-af99-3972cec1dc77 -->

**Swift Package Manager** is the dependency manager. `Package.swift` is itself Swift code:

```swift
dependencies: [
    .package(url: "https://github.com/apple/swift-argument-parser", from: "1.3.0")
]
```

CocoaPods and Carthage exist in older projects. **Use SPM for anything new.**

**Xcode, honestly:** it's the least-loved major IDE in software. Slow indexing, unhelpful errors (especially in SwiftUI, where a type error in one line can produce "the compiler is unable to type-check this expression in reasonable time"), and previews that break. **Everyone puts up with it.** Learning its shortcuts and the Reset-Package-Caches / Clean-Build-Folder ritual pays for itself.

## The toolchain: Linux and Windows
<!-- bite: 2474f2c1-8d30-4734-98df-3ac8a567bdae -->

**On Linux and Windows:** Swift genuinely runs there and is well-supported for server and CLI work. **It cannot build iOS apps** — those need Apple's SDKs and Xcode.

So the honest split is by job, not by loyalty. A plain Swift package builds and tests anywhere the toolchain is installed. An iPhone app builds only where Xcode and the iOS SDKs live — on a Mac. Keep both halves in mind whenever a command below seems to promise more than it can: `swift build` builds a package, and only the macOS side of the picture can sign and submit an app.

## Seeing the toolchain map
<!-- bite: 8b0da765-9835-41c6-8f50-f75561c2ca63 -->

One picture for the whole split: Xcode and SPM on the Apple side, the plain toolchain everywhere, and the iOS wall marked where it actually stands.

![The Swift toolchain map: Xcode on macOS builds signs and submits iOS apps because there is no alternative for iOS, Swift Package Manager resolves dependencies from a Package.swift manifest written in Swift, the swift build swift test and swift run spellings handle plain packages, and the Linux and Windows toolchain does server and command line work but cannot build iOS apps because Apple SDKs and Xcode are missing](images/sw-toolchain.svg)

## Step 1: check your tools and record the versions
<!-- bite: 57bd8f61-e10d-467a-b2ae-5f57c46dc080 -->

On your own machine, run the version spelling once and write down the exact string it prints. No version is pinned anywhere in this lesson, because the honest record is the one your toolchain gives you:

```bash
swift --version
```

If the line answers "command not found", the toolchain is not installed on your path yet — on a Mac that means Xcode is missing, and on Linux or Windows it means the Swift toolchain itself. Fix that first, because every later snippet spends the same spelling.

**Done when** you have recorded, word for word, what `swift --version` printed on your machine — or written down plainly that it is missing — and you can say which of the five spellings above are fragments rather than runs.

## Step 2: write the profile snippet
<!-- bite: 8f200169-c832-4429-8463-0531a34ce4d9 -->

Write this programme file, `profile.swift`. It keeps the original style lines — an UpperCamelCase type and a lowerCamelCase constant — and adds a `print` so it is a whole programme:

```swift
struct UserProfile { let name: String }
let maximumRetryCount = 3
let profile = UserProfile(name: "Ada")
print("\(profile.name) \(maximumRetryCount)")
```

Predict the line before compiling: the profile carries the name `Ada`, and the constant carries $3$.

**Done when** the programme should print `Ada 3` — written-not-run here, so on your machine the line either matches that or it does not, and the version you recorded in Step 1 is the toolchain that produced it.

## Style, briefly
<!-- bite: 06552b7c-2c4a-4acb-8097-9b9869884d20 -->

```swift
struct UserProfile { }          // UpperCamelCase for types
let maximumRetryCount = 3       // lowerCamelCase for everything else
func fetchUser(withID id: String) async throws -> User { }
```

**Swift's API design guidelines are unusually opinionated**, and the ecosystem follows them closely. Method names read as phrases at the call site — `list.remove(at: 3)`, not `list.removeAt(3)`. **Argument labels are part of the name**, which is the biggest surface difference from most languages.

`swift-format` and SwiftLint are the standard tools.

## Style, briefly: labels at the call site
<!-- bite: fd25cd74-4507-47d1-9743-6f28526d2b31 -->

Read the fetch line slowly, because it carries the habit. `fetchUser(withID id: String)` has two labels for one parameter: `withID` is what the caller reads, `id` is what the function body uses. A call therefore reads as a phrase — fetch the user with ID `id` — and a missing or wrong label is a preparation failure, not a wrong guess at runtime.

The same habit explains `list.remove(at: 3)`: the label `at:` carries the meaning the old `removeAt(3)` spelling glued into the name. When you read Swift library code, read the labels as part of the sentence; they are doing the work that comments do elsewhere. Modelled counts for this habit live in the diagram script beside the version arithmetic in "Worked example 3".

## Versions
<!-- bite: 0680ca18-18d1-49bd-b0d9-2ab82b40db96 -->

Swift moves fast. **Swift 6 (2024) introduced strict concurrency checking** — data races become compile-time errors. That's the largest change since the language stabilised, and migrating an existing codebase is real work → [[languages/08-swift/10-concurrency-and-actors|concurrency]].

**Your deployment target is a product decision**, not just a technical one: `@Observable`, SwiftData and `NavigationStack` all require iOS 17, and adopting them drops users below that.

## Key insight
<!-- bite: a17adf22-a718-43ad-99de-36505fc0b897 -->

**Swift is a genuinely well-designed modern language locked to one vendor's platforms.** Learning it is learning Apple development — which is a large, well-paid, and durable niche, and not a general-purpose skill the way Go or Python is. **Learn it because you want to ship on Apple platforms**, and it'll be a pleasure. Learn it as a general language and you'll wonder where the ecosystem is.

## Worked example 1: which machine can do this job?
<!-- bite: 8307ed3c-ec0b-469a-9e03-7ef4d0d675e8 -->

Three jobs land on the same desk. Decide each one from the split above, one line at a time:

1. "Build and test a plain Swift package on a Linux server." — **The toolchain alone.** `swift build` and `swift test` are package spellings, and Linux is named as well-supported for this work.
2. "Build an iPhone app and submit it." — **macOS with Xcode only.** There is no alternative for iOS development: build, sign and submit all live there.
3. "Run a command-line tool on Windows." — **The toolchain alone.** Windows is named for server and CLI work; only the iOS build is walled off.

**Answer:** package and CLI work travels; the iOS build does not.

## Worked example 2: reading a labelled call
<!-- bite: 7c09f017-ad74-4822-bc46-3f41492b6381 -->

Take the two calls from the style lines and read the labels as the sentence:

1. `list.remove(at: 3)` — the label `at:` says what the $3$ is: the position to remove from. The name alone, `remove`, does not pretend to carry it.
2. `fetchUser(withID: "u1")` — the label `withID:` says what the string is, and the function still receives it as `id` inside.
3. `UserProfile(name: "Ada")` from Step 2 — the label `name:` at construction is the same habit at birth: the call site names the field it fills.

**Answer:** in Swift the call site is part of the API, so reading labels is reading the sentence the author meant.

## Worked example 3: the version gap and the target decision
<!-- bite: a74775b8-777d-4140-9335-630177f007f3 -->

Two decisions are arithmetic before they are opinions:

1. **The gap.** Swift was open-sourced in $2015$ and Swift 6 arrived in $2024$, so $2024 - 2015 = 9$ years between the opening and the strict-concurrency release.
2. **The target.** `@Observable`, SwiftData and `NavigationStack` — $3$ named APIs — all require iOS 17. Adopting any one of them drops every user below iOS 17, so the target version is a product decision about who your users are, recorded the same way `swift --version` is recorded: checked, and written down.

**Answer:** $9$ years of history behind the strict checking, and $3$ APIs that make the oldest supported phone a business choice.

## The Swift in this lesson
<!-- bite: 4d27c755-6775-419c-9d85-761408616008 -->

1. **One vendor's first-class language**: Swift is the only first-class way onto iOS, macOS, watchOS, visionOS and tvOS, with server use real but niche.
2. **Safe by making unsafety explicit**: you cannot accidentally use nil, and deliberate escapes stand out in the spelling.
3. **Xcode on macOS for iOS**: build, sign and submit live there, with no alternative; SPM is the dependency manager for new work.
4. **Plain toolchain elsewhere**: Linux and Windows run Swift for server and CLI work, and cannot build iOS apps.
5. **Labels are part of the name**: `list.remove(at: 3)` reads as a phrase, and argument labels belong to the API.
6. **Checked-and-recorded versions**: `swift --version` and the five toolchain spellings are fragments, with no version pinned by the lesson.

## Common pitfalls and traps
<!-- bite: 5198ac12-af9e-40ac-be8b-e1fa20682e95 -->

1. **Expecting Linux to build an iPhone app.** The toolchain travels; the iOS SDKs and Xcode do not. A package build on Linux proves nothing about signing or submitting.
2. **Treating a fragment as a run, or pinning its version.** The five spellings are check-and-record items on your own machine. Copying a version string out of a lesson pins what should be recorded.
3. **Reading calls by position alone.** `remove(at: 3)` and `fetchUser(withID:)` carry their meaning in the labels. Skipping the labels is skipping half the sentence.
4. **Buying the newest deployment target by accident.** `@Observable`, SwiftData and `NavigationStack` each require iOS 17. The oldest phone you support is a product decision — make it on purpose.
5. **Learning Swift as a general-purpose escape.** Outside Apple platforms the ecosystem is niche by the honest account in "What Swift is". Learn it to ship on Apple platforms and the bargain is a good one.

## Check your understanding
<!-- bite: 7672cef9-a747-4987-ab3e-8c73eba9bc22 -->

Try each one before you open the answer.

1. <!-- q: mcq id="67c787b9" -->
   A developer wants the first-class language for a new iPhone app. Which choice fits, and why?

   - [x] Swift, because it is Apple's language for iPhone apps and missing values are handled explicitly
   - [ ] Kotlin, because it is the recommended language for Android apps
   - [ ] Go, because its server ecosystem is the largest

   <details><summary>Answer</summary>

   Swift. It is the only first-class way onto iOS, and its design goal is safe by making unsafety explicit.

   </details>

2. <!-- q: exact id="f42ed173" answer="9" -->
   Swift was open-sourced in $2015$ and Swift 6 arrived in $2024$. $2024 - 2015$ is how many years?

   <details><summary>Answer</summary>

   $2024 - 2015 = 9$ years — the gap between the opening and the strict-concurrency release.

   </details>

3. <!-- q: gap id="e38f2d14" answers="Xcode" -->
   The development environment on macOS that builds, signs and submits — with no alternative for iOS — is ___.

   <details><summary>Answer</summary>

   Xcode. It lives on macOS, which is the whole reason the iOS build is walled to that machine.

   </details>

4. <!-- q: mcq id="0c29cb67" -->
   What is the status of the `swift build` and `xcodebuild` spellings in this lesson?

   - [ ] Commands already run on this machine, outputs recorded
   - [x] Labelled fragments: check them on your own machine and record the exact version yours prints
   - [ ] Versions pinned by the lesson for every reader

   <details><summary>Answer</summary>

   Fragments to check and record. No Swift compiler exists on the authoring machine, and no version is pinned — your toolchain's own strings are the record.

   </details>

5. <!-- q: open id="baccf393" -->
   Why does `list.remove(at: 3)` read better than `list.removeAt(3)`, in Swift's own habit?

   <details><summary>Answer</summary>

   Model answer: argument labels are part of the name, so the call site reads as a phrase — remove at position $3$ — and the API guidelines make method names read that way throughout the ecosystem. The label carries the meaning the glued-together name used to hide.

   </details>

6. <!-- q: exact id="8734aa62" answer="3" -->
   `@Observable`, SwiftData and `NavigationStack` all require iOS 17. How many APIs is that?

   <details><summary>Answer</summary>

   $3$ APIs — and adopting any one of them drops users below iOS 17, so the choice is a product decision.

   </details>

## Check your understanding: worked problems
<!-- bite: 5ec03e24-2804-4471-9377-7e896997f3c4 -->

1. <!-- q: exact id="154672c9" answer="Ada 3" accept="Ada3" -->
   The profile snippet sets the name to `Ada` and `maximumRetryCount` to $3$, then prints both. What should it print?

   <details><summary>Answer</summary>

   `Ada 3` — the profile's name and the constant, modelled in the diagram script.

   </details>

2. <!-- q: exact id="f0370570" answer="5" -->
   The Apple platform families named are iOS, macOS, watchOS, visionOS and tvOS. How many is that?

   <details><summary>Answer</summary>

   $5$ families — iOS first, then the rest of the Apple building.

   </details>

3. <!-- q: mcq id="5f12c13a" -->
   A Linux server must build and test a plain Swift package, with no iPhone app involved. Which spelling set fits?

   - [x] `swift build` and `swift test` from the plain toolchain
   - [ ] `xcodebuild` against the iPhone Simulator
   - [ ] Nothing — Swift cannot build anywhere but a Mac

   <details><summary>Answer</summary>

   The plain toolchain. Linux is well-supported for package, server and CLI work; only the iOS build needs Xcode and Apple's SDKs.

   </details>

4. <!-- q: open id="84ba3a51" -->
   A colleague says: "Swift is a well-designed modern language, so I will learn it as my general-purpose server language instead of Go." Correct them in two sentences from this lesson.

   <details><summary>Answer</summary>

   Model answer: Swift is genuinely well designed but locked to one vendor's platforms, and its server use is niche and does not meaningfully compete with Go or Rust outside Apple's ecosystem. Learn it to ship on Apple platforms; as a general language you will wonder where the ecosystem is.

   </details>

## Practice — independent task
<!-- bite: 9abb11c0-0b37-4aa3-be39-3aa6f59b67d0 -->

1. Record your `swift --version` string word for word. If it is missing, write down plainly which machine you are on and what is missing.
2. Change the profile name in `profile.swift` to your own name, predict the printed line on paper, then run it and compare.

**Done when** your recorded version string is written down, the programme should print the line you predicted — your name beside $3$ — and you can say which of the three jobs in Worked example 1 each machine class can do.

## Tradeoffs, limits and extensions
<!-- bite: 90d3b0ba-f4dd-4197-aeef-26c3c2ed9076 -->

The bargain is stated plainly in the original notes and kept here: a genuinely well-designed modern language, with its best tools inside one vendor's building. Inside that building Swift is the durable, well-paid niche; outside it, server use exists and is niche, and it does not meaningfully compete with Go or Rust. Xcode's own costs are part of the same ledger — slow indexing, unhelpful errors and breaking previews — paid for with shortcuts and the cache-reset rituals. Where this lesson stops is deliberate: the language model itself — copied values, missing values made into types, deallocation without a garbage collector — is the next three lessons, and everything about running several things at once waits for its own later lesson.

## Before moving on
<!-- bite: 185b1328-e8e7-49e0-8b7e-222f1a16a7e9 -->

The toolchain spellings are recorded fragments, the profile snippet should print its one line, and the iOS wall is marked where it stands. One habit survives all of that untouched: values passed around with no rule for whether they are copied or shared, and missing values with no marking at all. Swift's two defining answers to that habit are the next lesson's whole subject.

**Next:** [[languages/08-swift/02-values-references-and-optionals|02 — Values, References and Optionals]]. Structs copy and classes share, there is no null, and absence becomes a type.

## Related
<!-- bite: 8d63e797-2bf5-4147-81cd-4e35b365e24a -->

- [[languages/08-swift/index|Swift]] — the subject page, with the route through all twelve lessons
- [[mobile/frameworks/ios/index|iOS]] — the platform Swift exists for
- [[languages/index|Languages]] — where this subject sits among the language subjects

## About this lesson
<!-- bite: aa4a8434-9533-4f4f-a247-2b5c4d685d73 -->

- **Not run yet:** no Swift compiler exists on the authoring machine (one bounded recheck: `which swift swiftc` found nothing; `/usr/bin/swift*`, `/opt/swift*/usr/bin/swiftc` and `~/.swiftly/bin/swift` do not exist; nothing was installed or downloaded), so the profile programme above is what it should print, modelled in `scripts/diagrams/swift_course.py` (`Ada 3` from the profile snippet; $5$ toolchain fragments; $5$ Apple platform families; $2024 - 2015 = 9$ years; $3$ iOS 17 APIs) — asserted there before drawing, not observed Swift behaviour. Xcode, SwiftUI and signing behaviour beyond what the original notes state is labelled reference, not a run from this machine. A LIVE-style queue entry for this subject puts the first real compile-and-run of these snippets first among lessons 01–05's risks, ahead of any Xcode build check.
- **Level:** Beginner. Lesson 01 of [[languages/08-swift/index|Swift]]: what Swift is for, the toolchain split between Xcode and the plain compiler, and the honest vendor lock-in. `[reference]` — from the pre-conversion notes for this subject (Aug 2026), read from sources rather than learned through shipped production experience; modelled traces do not turn that into run evidence.
- **Sources:** the Swift subject's pre-conversion lesson 01 notes and subject page (reference, Aug 2026).
