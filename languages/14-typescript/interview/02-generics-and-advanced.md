---
id: 0fd7726a-9aa3-4404-9573-82c1b54e0279
kind: interview-bank
---

# TypeScript Interview Questions: Generics and Advanced

The deep round: trace inference call by call, fail a constraint on purpose, build the utility types by hand, and say plainly where variance and emit stop protecting you. Every verdict below was compiled with tsc 5.9.3 under Node v26.13.1 during the build (`--strict --target es2022 --module esnext --moduleResolution bundler --noEmit --skipLibCheck` unless a flag is named); error codes are that run's, trimmed. Each question links back to [[languages/14-typescript/index|the TypeScript course]] lesson that teaches it.

## Inference, traced per call site

### Inference traces and the empty call
<!-- q: interview id="7cd122a4" level="intermediate" hot="2" -->

Trace `T` for `first([1, 2, 3])`, `first(["x"])` and `first([])`. What does the empty call return?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `first<T>(items: readonly T[])` collects one inference candidate per call site, from the argument actually passed.
- `[1, 2, 3]` offers candidate `number`, so `T` is `number` and the result is `number | undefined` — probed: assigning it to `string | undefined` refused TS2322 naming `number`.
- `["x"]` offers `string`; the mechanism is identical, only the candidate changes.
- `[]` offers no candidate, so `T` settles to `never`, and `never | undefined` collapses to plain `undefined` — probed: assigning `first([])` to `number` refused TS2322, `Type 'undefined' is not assignable to type 'number'`.
- Silence is a settlement, not an error: the empty call compiles and returns `undefined` at run time, which is why empty starts want an explicit type argument.

```ts
function first<T>(items: readonly T[]): T | undefined { return items[0]; }
const n: number | undefined = first([1, 2, 3]);   // compiles
const s: string | undefined = first([1, 2, 3]);   // TS2322: Type 'number | undefined' is not assignable to type 'string | undefined'
const u: undefined = first([]);                   // compiles: T settled to never
```

**Follow-up:** `wrap([])` — what is the element type of the result?

**Detail worth adding:** `never[]`: the same silence settles `T` to `never` inside the array, so the empty wrap is an array of nothing typed precisely. Where an empty start is meaningful, write the type argument explicitly, `first<number>([])`, and the settlement becomes your choice instead of the fall-back ([[languages/14-typescript/09-generics|lesson 09]]).

**Revise:** [[languages/14-typescript/09-generics|Generics]].

</details>

### Constraint failures
<!-- q: interview id="b3ee9ccb" level="intermediate" hot="1" -->

`longestOf<T extends {length: number}>` — what breaks, and where, when fed numbers?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The constraint is a promise checked at each call site: every candidate for `T` must satisfy `{length: number}`.
- `longestOf([1, 2])` refused TS2322 twice in the probe — `Type 'number' is not assignable to type '{ length: number; }'`, once per offending element position reported.
- `longestOf(["a", "bb"])` compiled clean in the same probe and returned `string | undefined` on assignment.
- The failure names the constraint, not your function: the error is about the argument's type against `{length: number}` at the call, which is exactly where a caller can fix it.
- Constraints compose with inference: widen the constraint and more candidates pass; the traced `T` never exceeds what the constraint admits.

```ts
function longestOf<T extends { length: number }>(items: readonly T[]): T | undefined {
  return items[0];
}
const bad = longestOf([1, 2]);   // TS2322: Type 'number' is not assignable to type '{ length: number; }'
```

**Follow-up:** Inside the function you need `.length`. Why does the checker trust you there but not the caller?

**Detail worth adding:** Because inside, `T` is only known through its constraint — the checker proves `.length: number` from `T extends {length: number}` for every possible `T`. At the call site the candidate `number` does not satisfy that bound, so the same proof fails there. One bound, applied twice, opposite directions ([[languages/14-typescript/09-generics|lesson 09]]).

**Revise:** [[languages/14-typescript/09-generics|Generics]].

</details>

## Type-level machinery

### Conditional types and distribution
<!-- q: interview id="4b0cfde4" level="advanced" hot="1" -->

`type Wrap<T> = T extends string ? "str" : "other"`. What is `Wrap<string | number>`, and how do you stop it?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- A naked `T` in the check position distributes over a union member by member: `Wrap<string>` is `"str"`, `Wrap<number>` is `"other"`.
- So `Wrap<string | number>` is `"str" | "other"` — probed: assigning it to `"str"` refused TS2322, `Type '"other"' is not assignable to type '"str"'`.
- One pair of brackets switches distribution off: `[T] extends [string]` judges the whole union at once, and the same probe then settled to `"other"` cleanly.
- Distribution is a feature with a switch, not a quirk: `Exclude` and `NonNullable` are built from the distributing form on purpose.
- Read every conditional by asking first: is the parameter naked here?

```ts
type Wrap<T> = T extends string ? "str" : "other";
type R2 = Wrap<string | number>;          // "str" | "other"
const a3: "str" = null as unknown as R2;  // TS2322: Type '"other"' is not assignable to type '"str"'

type WrapWhole<T> = [T] extends [string] ? "str" : "other";
type R3 = WrapWhole<string | number>;     // "other"
```

**Follow-up:** `NonNullable<T>` is `T extends null | undefined ? never : T`. Why does distribution make it work?

**Detail worth adding:** Because each union member is judged alone: `null` maps to `never` and vanishes from the union, `string` maps to itself and stays — so `NonNullable<string | null>` collapses to `string`. Bracket the parameter and the whole union would be tested against `null | undefined` at once and nothing would be removed ([[languages/14-typescript/12-conditional-types-and-infer|lesson 12]]).

**Revise:** [[languages/14-typescript/12-conditional-types-and-infer|Conditional Types and infer]].

</details>

### infer mechanics
<!-- q: interview id="e765dc21" level="advanced" hot="1" -->

Explain `type Elem<T> = T extends readonly (infer U)[] ? U : never` mechanically.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The pattern `readonly (infer U)[]` is a template with one hole: if `T` matches an array-like shape, `U` is captured as the element type from the match itself.
- `Elem<string[]>` is `string`: probed by assigning the alias to `string` clean, with the reverse direction also holding in the probe.
- `Elem<number>` is `never`: the pattern fails, the false branch is taken, and `never` is assignable to the alias target in the probe's confirming assignment.
- No candidate is ever supplied by a caller — `infer` introduces the variable and the matching settles it, the type-level counterpart of reading a capture group.
- The `readonly` in the pattern is load-bearing: a mutable `string[]` also matches `readonly string[]`, so the pattern accepts both.

```ts
type Elem<T> = T extends readonly (infer U)[] ? U : never;
type A = Elem<string[]>;        // string
type B = Elem<number>;          // never
const a: string = null as unknown as A;   // compiles
```

**Follow-up:** Where else does the hole-in-the-pattern mechanism earn its keep?

**Detail worth adding:** In `Awaited`, `ReturnType` and pattern extractions like pulling the element out of a `Promise<T>` or a function's return — every one is a conditional whose pattern captures the type it needs from the input's shape, settled by matching rather than by a call site's argument ([[languages/14-typescript/12-conditional-types-and-infer|lesson 12]]).

**Revise:** [[languages/14-typescript/12-conditional-types-and-infer|Conditional Types and infer]].

</details>

### Mapped and utility types on a real shape
<!-- q: interview id="f321bcc5" level="intermediate" hot="1" -->

Build `Partial`, `Pick`, `Omit` and `Record` thinking on `Dish` — and name what they do not do.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Each utility is one mapped clause over keys: `{[K in keyof T]?: T[K]}` for `Partial`, key restriction for `Pick`, key exclusion for `Omit`, `{[K in string]: V}` for `Record`.
- Probed on `Dish {name: string, price: number, spicy: boolean}`: `Partial` accepted `{price: 10}` and refused `{price: "10"}` TS2322.
- `Pick<Dish, "name">` refused a fresh `{name, price}` literal TS2353 — `price` does not exist in the picked type; `Omit<Dish, "spicy">` refused the `spicy` property the same way.
- `Record<string, number>` read at a missing key typed as plain `number` by default in the probe — the read compiled with no refusal, which is the caveat, closed only by the flagged option in the next section.
- All of them are shallow: `Partial<Dish>` makes the top level optional and stops; nested optionality is applied level by level, deliberately.

```ts
type Patch = Partial<Dish>;
const bad: Patch = { price: "10" };   // TS2322: Type 'string' is not assignable to type 'number'
type OnlyName = Pick<Dish, "name">;
const on2: OnlyName = { name: "x", price: 1 };   // TS2353: 'price' does not exist in type 'OnlyName'
```

**Follow-up:** `DeepPartial` would fix the shallowness. Why is shallow the right default?

**Detail worth adding:** Because depth is a product decision per level: a settings object may be patchable at the top and sealed below. Shallow utilities compose — apply `Partial` again at the level you mean — while a deep default silently opens every level of every shape it touches ([[languages/14-typescript/11-utility-types-and-mapped-types|lesson 11]]).

**Revise:** [[languages/14-typescript/11-utility-types-and-mapped-types|Utility Types and Mapped Types]].

</details>

## Variance honesty

### Bivariance: methods checked loosely
<!-- q: interview id="64d46ba5" level="advanced" hot="1" -->

A handler taking a narrower event type is accepted against a wider one. When, and why is that a hole?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Method syntax is checked bivariantly: probed live, an interface method `handle(e: Wide)` accepted a handler taking the narrower `Narrow` subtype — clean compile.
- The identical handler as a property arrow refused, TS2322: parameter `e` incompatible, `Property 'extra' is missing in type 'Wide' but required in type 'Narrow'`.
- Bivariant means checked in both directions at once, which accepts whatever either direction allows: the known unsound corner for callbacks.
- Property syntax under strict function types is checked contravariantly — the safe direction: a handler must accept every value the caller may send.
- The price is real for event-style handlers: a narrower handler can receive wider events at run time than it declared for, from code the checker approved.

```ts
interface ApiMethod { handle(e: Wide): void }
const a: ApiMethod = { handle: narrowHandler };       // compiles — bivariant

interface ApiProp { handle: (e: Wide) => void }
const b: ApiProp = { handle: narrowHandler };         // TS2322: Types of parameters 'e' and 'e' are incompatible
```

**Follow-up:** You inherit a codebase full of method-syntax handlers. What is the fix?

**Detail worth adding:** Declare callback properties with property syntax where the parameter promise must be strict, and keep method syntax only where the looseness is understood and priced. This is a syntax-level discipline, not a flag: `strictFunctionTypes` already governs property arrows, and methods are its deliberate exception ([[languages/14-typescript/13-the-caveats-collected|lesson 13]]).

**Revise:** [[languages/14-typescript/13-the-caveats-collected|The Caveats, Collected]].

</details>

## Boundaries and tools

### Declaration files for an untyped module
<!-- q: interview id="2c46a83e" level="intermediate" hot="1" -->

`legacy.js` exports `greet(name)` untyped. Type it honestly.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Write the claim beside the code: `legacy.d.ts` with `export declare function greet(name: string): string;` — a defended statement about unseen-at-check-time behaviour.
- Callers are then checked against the declaration: probed live, `greet("Ada")` compiled clean and `greet(42)` refused TS2345, `Argument of type 'number' is not assignable to parameter of type 'string'`.
- The JavaScript underneath would happily run either — the declaration is a claim, and a wrong claim manufactures type safety that runtime will not honour.
- Write declarations from observed behaviour (read the JS, run it, test its outputs), and verify the stub against its runtime with tests.
- `skipLibCheck` trusts these files without re-checking them, which is the speed trade that makes the honesty burden entirely yours.

```ts
// legacy.d.ts
export declare function greet(name: string): string;

// caller
const s: string = greet("Ada");   // compiles
const t: string = greet(42);      // TS2345: Argument of type 'number' is not assignable to parameter of type 'string'
```

**Follow-up:** The JS actually returns `name.length` for numbers. What did the declaration just cost you?

**Detail worth adding:** A green compile over a runtime surprise: callers were promised `string`, got a number-shaped lie, and every downstream proof was built on it. That is why the stub is tested against the real module — the declaration file is the one place a checker-checked codebase can be wrong by construction ([[languages/14-typescript/14-modules-types-and-declaration-files|lesson 14]]).

**Revise:** [[languages/14-typescript/14-modules-types-and-declaration-files|Modules, Types and Declaration Files]].

</details>

### noUncheckedIndexedAccess on and off
<!-- q: interview id="3dad1d2f" level="intermediate" hot="1" -->

Same line, two compilations. What does `noUncheckedIndexedAccess` change?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Off (plain strict): `arr[0]` on a `number[]` types as `number`, and assigning it to `number` compiles — probed clean.
- On: the read types as `number | undefined`, and the identical assignment refuses TS2322 with that union named — probed with the flag on the command line.
- The flag admits what is true at run time: the slot may not exist, and JavaScript answers `undefined` rather than erroring.
- It closes the `Record` caveat from the utility-types question: missing-key reads stop promising a `number` that may not be there.
- The fixes are narrowing — guard the length, test the value, default deliberately with `??` — not assertions, which spend the promise the flag bought.

```ts
declare const arr: number[];
const n: number = arr[0];
// flag off: compiles. flag on: TS2322: Type 'number | undefined' is not assignable to type 'number'.
```

**Follow-up:** Why is this flag off by default if it is simply true?

**Detail worth adding:** Because it moves the cost to every indexed read in every existing codebase at once, and the guards it demands are real work. It is an opt-in promise, adopted per project in one sitting — this subject's project turned it on deliberately and priced the fall-out ([[languages/14-typescript/15-tooling-emit-and-testing|lesson 15]]).

**Revise:** [[languages/14-typescript/15-tooling-emit-and-testing|Tooling, Emit and Testing]].

</details>

### exactOptionalPropertyTypes on and off
<!-- q: interview id="08fb552e" level="intermediate" hot="1" -->

`{a: undefined}` against `{a?: string}`: verdict depends on what?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- By default it compiles: optional silently includes explicit `undefined`, so omission and undefined-valued are one promise.
- With `exactOptionalPropertyTypes`, `{a: undefined}` refused TS2375 — the error naming the flag itself and suggesting the union fix — probed with the flag on.
- The same flag accepted `{}` clean: omittable is still omittable, which is the distinction the flag exists to draw.
- Writing the union honestly, `{a?: string | undefined}`, accepted the explicit `undefined` under the flag in the same probe.
- Spread-copying maybe-values is where this flag bites in practice: each site must choose omission, the union, or a guard.

```ts
const v1: { a?: string } = { a: undefined };  // default: compiles. flagged: TS2375 naming 'exactOptionalPropertyTypes'
const v2: { a?: string } = {};                // flagged: compiles — omission is not undefined
const v3: { a?: string | undefined } = { a: undefined };  // flagged: compiles, union written honestly
```

**Follow-up:** A library type says `note?: string`. Your value may be `undefined` from a lookup. What do you write?

**Detail worth adding:** You condition the spread (`...(note !== undefined ? {note} : {})`) or you widen your own type to `string | undefined` where you control it — but you do not assert the lookup away. The flag's whole value is forcing that choice to be visible at the assignment instead of downstream ([[languages/14-typescript/15-tooling-emit-and-testing|lesson 15]]).

**Revise:** [[languages/14-typescript/15-tooling-emit-and-testing|Tooling, Emit and Testing]].

</details>

### Emit erasure honesty
<!-- q: interview id="e981fed4" level="intermediate" hot="1" -->

What survives `tsc` emit, and what does a green compile prove at run time?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Interfaces and type aliases vanish entirely; variable annotations are erased leaving plain JavaScript — probed output shows `const p = {x: 1}` with no trace of `Pt`.
- A numeric enum survives as a real runtime object with forward and reverse mappings — probed: `Dir[Dir["Up"] = 0] = "Up"` in the emitted file.
- Parameter properties likewise become plain fields; types, modifiers and assertions leave no runtime evidence.
- So a green compile proves label consistency in the sources the checker saw — nothing about emitted JavaScript run against untyped data, which is unguarded unless you guard it.
- Run-time enforcement is a separate, deliberate layer: boundaries validate, the checker proves, and neither substitutes for the other.

```ts
interface Pt { x: number }
const p: Pt = { x: 1 };
enum Dir { Up, Down }
// emitted: const p = { x: 1 };  var Dir; (function (Dir) { Dir[Dir["Up"] = 0] = "Up"; ... })(Dir || (Dir = {}));
```

**Follow-up:** The checker proved `price` is a `number`. The API sends a string. What failed?

**Detail worth adding:** Nothing in the checker — it was never shown the API body, only labels you asserted or inferred from typed sources. That is the erasure caveat joined to the boundary caveat: erased means unenforced, and uninspected means unproved, so the guard belongs at the door ([[languages/14-typescript/15-tooling-emit-and-testing|lesson 15]]).

**Revise:** [[languages/14-typescript/15-tooling-emit-and-testing|Tooling, Emit and Testing]].

</details>

## Related

- [[languages/14-typescript/index|the TypeScript course]]
- [[languages/14-typescript/interview/01-types-and-narrowing|Types and Narrowing]] — the screening round
- [[languages/14-typescript/13-the-caveats-collected|The Caveats Collected]] — bivariance, flags and erasure with repros
- [[languages/13-javascript/interview/index|JavaScript interview prep]] — the runtime the emit lands on
