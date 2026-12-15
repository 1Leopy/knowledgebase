---
id: 111fb95a-bebf-4bb6-91c0-e9956c733398
---

# Generics

**A generic function states its contract with a type parameter, and inference settles that parameter from each call site's arguments, one candidate at a time.**

## Before you start
<!-- bite: 8c4e6634-e906-4de7-8b19-b35990dadd75 -->

You need [[languages/14-typescript/04-functions-typing|04 — Typing Functions]] and arrays from [[languages/14-typescript/08-arrays-tuples-and-enums|08 — Arrays, Tuples and Enums]], including readonly arrays.

After this lesson you will be able to:

- write generic functions and trace T from call-site candidates, step by step
- say what inference does with no candidate, with conflicting candidates, and with a constraint
- use a default type parameter knowing when it applies and when inference overrides it
- recognise the cases where writing T by hand from the caller side is required

## What a generic is
<!-- bite: 56e36989-4076-4b26-bcae-1ed5cbe1e71c -->

A generic function promises a relationship between types instead of one fixed type. `first` promises: whatever element type you hand me, I return that same type or undefined. The type parameter `T` is a variable at the type level, settled per call by inference from the arguments, then substituted into the signature for checking that call.

Inference is where generics are won or lost, so this lesson traces it call by call. Each argument that mentions `T` contributes a candidate. The checker collects candidates, checks them against constraints, and settles. When no argument mentions `T`, there is no candidate, and the settlement is `never` or a stated default, each with its own trap.

## Think of it like this
<!-- bite: f82ebcb8-f03c-4ffd-b7fa-bde71cb62593 -->

Think of a generic as a photocopier with a blank setting dial. The first page fed in sets the dial: feed a colour page and copies come out colour; feed a blank sheet and the dial rests at its factory stop. Every later copy keeps the setting from its own feeding. Inference is the dial being set by the page, per call.

**Where the picture stops working.** A photocopier dial is set by hand or by the page in front of it. Type inference settles T from the arguments of that one call, and two calls to the same function settle it differently without any ceremony. The dial metaphor stops at per-call settling, which is the mechanism itself.

## Where we stopped
<!-- bite: 0d250881-2e97-4977-9e1d-ea65b7af4bb8 -->

`src/prices.ts` appears today: a generic `first`, a generic `wrap`, and a constrained `pickLongest`, all pricing menu data without promising one element kind too early.

## Terms used in this lesson
<!-- bite: 56281748-391e-4ae7-9825-ab01be4a2b6e -->

1. **Type parameter**: A type parameter is a type-level variable, written `T` by convention in angle brackets, standing for a type settled per use. It relates the types in one signature to each other.
2. **Inference candidate**: An inference candidate is one argument's contribution to settling a type parameter: `number[]` contributes `number` as a candidate for the element parameter.
3. **Constraint**: A constraint is a bound on a type parameter, written `T extends SomeShape`, promising every settlement fits the shape. Arguments outside it are refused.
4. **Default type parameter**: A default type parameter, written `T = string`, is the settlement used when inference finds no candidate. Printed inference from an argument overrides it.
5. **Instantiation expression**: An instantiation expression gives the type arguments explicitly at a call, `first<number>(...)`, bypassing inference where candidates are missing or unwanted.

## Step 1: first, traced call by call
<!-- bite: 8acf1b8e-db43-42de-b820-eafe835b8ac6 -->

The running generic takes a readonly array and returns its first element or undefined:

```ts
function first<T>(items: readonly T[]): T | undefined {
  return items[0];
}
```

Trace `first([1, 2, 3])` one step at a time. The argument is `number[]`. Matching it against `readonly T[]` contributes candidate `number` for `T`. No other arguments speak. `T` settles to `number`. Substitute: the call returns `number | undefined`.

Trace `first(["x", "y"])`: candidate `string`, return `string | undefined`. The probes asserted both return types exactly. The function body never changed; inference did all the work.

## Step 2: the empty call, where T is never
<!-- bite: d64242ac-e59b-4202-8af9-304174f8fabf -->

Trace `first([])` with the same care. The argument is an empty array literal. Matching contributes no candidate: there is no element to learn a kind from. `T` settles to `never`, the empty type. Substitute into `T | undefined`: a union with never collapses, leaving plain `undefined`.

The probes asserted this directly: the result type equals `undefined`, and the parallel `wrap([])` case showed the element value typed `never[]`. So `first([])` is honest, and its type tells you the call carried no information. Functions that need a real element kind from an empty start must state the type argument explicitly, Step 5.

## Step 3: more than one parameter, more than one candidate stream
<!-- bite: 10f8d9ca-07b6-421f-b336-4a45c67404b9 -->

Each type parameter collects its own candidates:

```ts
function pair<A, B>(a: A, b: B): [A, B] {
  return [a, b];
}
const p = pair("Suya", 1800);
```

Trace it: `"Suya"` proposes `string` for `A`; `1800` proposes `number` for `B`. The return settles as the tuple `[string, number]`, asserted by probe. And `wrap("hi")` from the probe run settled `T` to `string`, making the result `{ value: string }`. Parameters are independent dials, each set by its own arguments.

## Step 4: constraints refuse outsiders
<!-- bite: 39a81251-a015-4b6b-8ed9-4b19b2adc5c3 -->

A constraint narrows what settlements are legal:

```ts
function longestOf<T extends { length: number }>(items: T[]): T | undefined {
  return items[0];
}
```

Trace `longestOf(["ab", "c"])`: candidate `string` for `T`, and `string` fits the `{ length: number }` constraint, so the call compiles and returns `string | undefined`. Trace the refusal the probes ran: passing a plain `number` proposes `number` for `T`, the constraint test fails, and the call refuses naming the constraint shape. The body may now use `.length` on `T`, because the constraint promised it.

## Step 5: defaults, and explicit type arguments
<!-- bite: 94a95875-b68c-4c85-b702-11b1d507f8cd -->

A default applies only when inference is silent:

```ts
function blank<T = string>(): T[] {
  return [];
}
const names: string[] = blank();
```

With no argument mentioning `T`, the default `string` settles it, and the probe compiled both the string and number assignments to explicit instantiations. The trap the probes caught: when an argument does speak, inference overrides the default without complaint, so a default does not fence out other kinds.

Where inference cannot speak, callers state the settlement: `first<number>([])` gives the empty call an element kind by fiat, and the checker then checks the result as `number | undefined`.

## Worked example 1: `first` on numbers
<!-- bite: 1cc9bace-d63e-40e7-95b5-09850edfd9e6 -->

**What we know.** `first<T>(items: readonly T[]): T | undefined`, called `first([1, 2, 3])`.

One step at a time. The argument's type is `number[]`. It is matched against `readonly T[]`. The element position contributes candidate `number`. One candidate, no constraint. `T` settles to `number`. The signature becomes `(items: readonly number[]) => number | undefined` for this call.

**Answer: `number | undefined`, with T settled by the single candidate.** The probe asserted this type exactly.

## Worked example 2: `first` on nothing
<!-- bite: 5a96d8ed-d87a-43e9-aff0-63947e7907b0 -->

**What we know.** The same function, called `first([])`.

One step at a time. The argument is an empty array literal with no element kind. Matching contributes zero candidates. With no default declared, `T` settles to `never`. Substitute into the return: `never | undefined` collapses to `undefined`.

**Answer: plain `undefined`, and the collapse is the tell that the call carried no element information.** The probe asserted equality with `undefined` and refused both the `unknown` and the mixed assertions.

## Worked example 3: the constraint refusing an outsider
<!-- bite: 2a1a4648-24a6-4d23-a6ed-ff3d2e45355a -->

**What we know.** `bad<T extends { length: number }>(x: T)` from the probe file, called with `123`.

One step at a time. The argument proposes candidate `number` for `T`. The constraint asks whether `number` fits `{ length: number }`. It does not. The call refuses, naming the constraint shape as the expected kind.

**Answer: refused at the argument, before the body is considered.** Constraints are checked on settlements, never discovered inside the body at run time.

## Seeing the picture
<!-- bite: bb3ff53b-d4e2-40f7-9c71-2f0b6a4e1ec2 -->

Look at the third row against the first two. The empty call is not an error; it is an absence of evidence, settled to never.

![How TypeScript infers the type argument T in first for three call sites: numbers give T as number, strings give T as string, and an empty array gives no candidate so T is never and the result is undefined alone.](images/ts-generics-inference.svg)

## The TypeScript in this lesson
<!-- bite: 08645289-7b1b-4dc9-854a-09775d802760 -->

1. `function first<T>(items: readonly T[]): T | undefined` — T relates the element kind to the return kind.
2. `first([1, 2, 3])` — candidate `number` settles T; the call returns `number | undefined`.
3. `first([])` — no candidate settles T to `never`; the result collapses to `undefined`.
4. `function pair<A, B>(a: A, b: B): [A, B]` — each parameter collects candidates from its own argument.
5. `T extends { length: number }` — a constraint: settlements outside the shape are refused at the call.
6. `T = string` as a default — used only when inference is silent; an argument's candidate overrides it.

## Common pitfalls and traps
<!-- bite: 78e389fe-ed6f-4520-bfdb-6bcbc743eb55 -->

1. **Expecting the empty call to infer `unknown`.** It infers `never` for T, and the return collapses to `undefined`. State the type argument explicitly for empty starts.
2. **Treating a default as a fence.** Defaults fill silence; they never refuse a speaking argument. A defaulted parameter still accepts other kinds when inferred.
3. **Writing `first([])` results into typed variables blindly.** The result is `undefined`, not a union with a usable member. The type is the warning.
4. **Leaving constraints off.** Without one, the body cannot use properties of T, and callers get no guidance. A constraint states the body's real needs.
5. **Conflicting candidates settled by hope.** When two arguments propose different kinds for one parameter, read the error: it names both candidates. Fix the call or split the parameter.
6. **Reaching for explicit type arguments everywhere.** They are the repair for silent inference, not the default style. Let candidates speak first.

## Check your understanding
<!-- bite: 608251ad-3c56-47b6-a329-d9f839652e0e -->

Try each one before you open the answer.

1. <!-- q: mcq id="642a4ccb" -->
   `first([1, 2, 3])` where `first<T>(items: readonly T[])` returns `T | undefined`. The result type:

   - [x] `number | undefined`
   - [ ] `unknown | undefined`
   - [ ] `number[]`
   - [ ] `undefined` alone

   <details><summary>Answer</summary>

   The numeric elements contribute candidate number for T, substituted into the return as number | undefined.

   </details>

2. <!-- q: exact id="de6cf0ef" answer="never" -->
   `first([])` with no default. T settles to which type?

   <details><summary>Answer</summary>

   No element proposes a candidate, so T settles to never and the return collapses to undefined. The probe asserted exactly that.

   </details>

3. <!-- q: gap id="31470374" answers="shape" -->
   A constraint such as `T extends { length: number }` refuses settlements outside the stated ___.

   <details><summary>Answer</summary>

   Shape: candidates are tested against the constraint shape, and outsiders are refused at the argument.

   </details>

4. <!-- q: open id="ac69e979" -->
   Trace, in two lines, how `pair("Suya", 1800)` settles its parameters.

   <details><summary>Answer</summary>

   Model answer: The string argument proposes string for A and the number proposes number for B; each parameter collects only its own candidate, so the return is the tuple [string, number].

   </details>

5. <!-- q: mcq id="539bba76" -->
   A defaulted parameter `T = string` receives an argument inferring `number`. The settlement:

   - [x] `number`: inference overrides the default
   - [ ] `string`: the default fences other kinds out
   - [ ] An error: default and candidate disagree
   - [ ] `unknown`: the conflict cannot settle

   <details><summary>Answer</summary>

   Defaults apply only in silence. A speaking argument's candidate wins, which the probes confirmed by compiling the numeric call.

   </details>

6. <!-- q: exact id="ffbee605" answer="refused" -->
   The constraint `{ length: number }` is tested against candidate `number`. Passes or refused?

   <details><summary>Answer</summary>

   A plain number has no length property in the checker's shape test, so the constraint refuses it, naming the shape.

   </details>

## Check your understanding: worked problems
<!-- bite: dd028bf5-214b-4dac-bf8c-bb5d85e7a4c5 -->

Work each one before you open the answer, one operation per line.

1. <!-- q: exact id="da4230b7" answer="string" -->
   `first(["x", "y"])`: T settles to which primitive kind?

   <details><summary>Answer</summary>

   The string elements contribute candidate string for T; the return is string | undefined.

   </details>

2. <!-- q: mcq id="aedf7a9b" -->
   `wrap("hi")` where wrap returns `{ value: T }`. The result's value property type:

   - [x] `string`
   - [ ] `unknown`
   - [ ] `"hi"` the literal
   - [ ] `T`, unsettled

   <details><summary>Answer</summary>

   The argument proposes string, T settles to string, and the returned object carries { value: string }.

   </details>

3. <!-- q: gap id="260aea99" answers="never" -->
   When inference finds no candidate and no default exists, T settles to ___.

   <details><summary>Answer</summary>

   Never: the empty type is the settlement for silence, which is why first([]) returns plain undefined.

   </details>

4. <!-- q: exact id="1ec38491" answer="2" -->
   A call proposes candidates number and string for one parameter T, with the union as the settlement rule. How many distinct candidates were proposed?

   <details><summary>Answer</summary>

   One candidate from the numbers one from the strings: two proposals the checker must reconcile.

   </details>

## Practice — independent task
<!-- bite: ca629fa0-042c-4af6-84e4-2e5cc5252d40 -->

Trace three calls before compiling each:

1. Write `first` and call it on numbers, on strings, and on `[]`, predicting each return type in a comment first. Assert your prediction by assigning one result to a wrongly typed variable and reading the error's named type.
2. Add the `longestOf` constraint and pass both a string array and a number array, recording which refuses and the shape it names.
3. Call `first<number>([])` explicitly and state what changed versus the silent call.

**Done when** your three predicted return types match the checker including the `undefined`-only empty call, the constraint refusal names the shape, and the explicit instantiation compiles.

## Tradeoffs, limits and extensions
<!-- bite: db4c3f1d-c337-4c17-ac03-168d8d2dbd96 -->

Generics trade a little signature complexity for contracts that survive reuse: one body, many element kinds, each call checked against its own settlement. The cost lands on inference edge cases, empty starts chief among them, where silence settles to `never` unless a default or an explicit argument speaks.

Constraints are the honesty dial: too loose and the body cannot use the value, too tight and callers are refused for kinds that would have worked. State exactly what the body uses, no more.

## Your project so far
<!-- bite: a5dc5f9f-94a5-4a97-9c6c-795cda9a84f3 -->

```text
menu-card/
├── package.json
├── tsconfig.json
├── src/
│   ├── menu.ts
│   ├── orders.ts
│   └── prices.ts            ← first, wrap, pair, longestOf with traces
└── dist/
    └── prices.js
```

## Before moving on
<!-- bite: 5c18bcf6-57b1-433c-b236-6541f1f70c46 -->

**Done when** you can trace T for any call in this lesson, candidate by candidate, including the empty call, and say when a default helps and when it is overridden.

**Next:** [[languages/14-typescript/10-classes-typing|10 — Classes, Typed]]. It types classes as values and instances, meets parameter properties, and watches private fields turn structural typing nominal.

## Related
<!-- bite: d8036b62-06af-40d5-a5f2-d280149cd932 -->

- - [[languages/13-javascript/11-prototypes-and-inheritance|11 — Prototypes and Inheritance]] — the runtime classes these types describe.
- - [[languages/14-typescript/08-arrays-tuples-and-enums|08 — Arrays, Tuples and Enums]] — readonly arrays, the parameter kind `first` takes.
- - [[languages/14-typescript/12-conditional-types-and-infer|12 — Conditional Types and infer]] — settling type variables by pattern instead of by argument.

## About this lesson
<!-- bite: 27dba472-1599-4ca8-8547-bd401f07b0f5 -->

- **Level:** Intermediate. **Covers:** type parameters, inference candidates traced per call, the never settlement for empty calls, constraints, defaults against explicit instantiation.
- **Verified with tsc:** every compiles/refused claim in this lesson comes from that run (probes: cases/generics_first.ts, generics_infer_wrap.ts and generics_constraint.ts compiled, cases/generics_constraint_err.ts refused with TS2345, cases4/first_eq_undef.ts asserted the undefined result, cases3/wrap_empty.ts showed never[], cases4/default2.ts compiled with defaults). TypeScript 5.9.3 from a local `node_modules/typescript` copy, Node v26.13.1 (`tsc --version` printed `Version 5.9.3`), scratch files in `/tmp/opencode/tsprobe/` run with `--strict --target es2022 --module esnext --moduleResolution bundler --noEmit --skipLibCheck` unless the lesson names another flag.
- *Source: [reference] — the TypeScript Handbook pages on generics, constraints and inference priorities.*
