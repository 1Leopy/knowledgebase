---
id: 01fd36a1-68f3-4804-81a0-c358f7bf534c
kind: interview-bank
---

# JavaScript Interview Questions: The Language Round

JavaScript interviews test the runtime model — conversion, references, capture and lookup — not syntax you can look up. If you can derive `==` live, trace a prototype walk hop by hop, and say *why* an extracted method loses its object, the rest of the round is variations. Each question links back to the lesson in [[languages/13-javascript/index|the JavaScript course]] that teaches it, and every code block below was run on Node `v26.13.1` (record your own with `node --version`; nothing here pins a version for you).

## Equality and truthiness

### == vs ===
<!-- q: interview id="e56e99da" level="intermediate" hot="2" -->

Derive these for me: `"5" == 5`, `"" == 0`, `"0" == 0`, `null == 0`, `true == "true"`. Don't guess — walk the conversion steps.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `===` never converts: different types, different values, done — so `"5" === 5` is `false` while `"5" == 5` is `true`.
- Loose `==` converts in a fixed ladder: same type compares directly; `null` and `undefined` equal only each other; a boolean operand converts to a number first; string against number converts the string to a number; an object against a primitive converts to a primitive.
- So `"" == 0` is `true` (empty string to $0$), `"0" == 0` is `true`, yet `"" == "0"` is `false` — the broken chain. Loose equality is not transitive, which is why it surprises.
- `null == undefined` is `true`, and `null` loosely equals nothing else: `null == 0`, `null == false` and `null == ""` are all `false`.
- `true` converts to $1$ before comparing, so `true == 1` is `true`; against `"true"` the string then converts to `NaN`, so that pair is `false`.
- The defended habit: `===` everywhere, `null`/`undefined` checks written explicitly, `==` only for the deliberate `x == null` idiom if you use it at all.

```js
console.log("5" == 5, "5" === 5);            // true false
console.log("" == 0, "0" == 0, "" == "0");   // true true false
console.log(null == undefined, null == 0);   // true false
console.log(true == "true", true == 1);      // false true
```

**Follow-up:** If `==` is this predictable, why ban it in most codebases?

**Detail worth adding:** Because the ladder's steps are easy to misremember at the edges — the `null` pair, boolean-first conversion, object-to-primitive — and each misremembering is a silent wrong branch rather than an error. `===` removes the guessing surface; when a conversion is genuinely wanted, write it (`Number(x)`, `x === null || x === undefined`) so the reader sees the decision. The interview point is derivation: a candidate who narrates the five steps answers once and is trusted on every variant ([[languages/13-javascript/04-operators-coercion-and-equality|lesson 04]]).

**Revise:** [[languages/13-javascript/04-operators-coercion-and-equality|Operators, Coercion and Equality]].

</details>

### Truthiness
<!-- q: interview id="89087d10" level="beginner" hot="2" -->

Which values are falsy in JavaScript? Is `"false"` truthy? An empty array?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Exactly eight falsy values: `false`, $0$, $-0$, `0n`, `""`, `null`, `undefined` and `NaN`. Everything else is truthy.
- So `Boolean("false")`, `Boolean("0")` and `Boolean(" ")` are all `true` — a non-empty string is truthy whatever it says.
- `[]` and `{}` are truthy, always. `if (arr)` never tests emptiness; test `arr.length` instead.
- Wrapper objects are truthy even when they wrap a falsy primitive: `Boolean(new Boolean(false))` is `true`, because truthiness checks the value's kind, and an object is never on the falsy list.
- NaN being falsy is the one that bites in arithmetic guards: a computed NaN quietly takes the false branch.

```js
const falsy = [false, 0, -0, 0n, "", null, undefined, NaN];
console.log(falsy.length, falsy.map((v) => Boolean(v)));
// 8, then eight false values
console.log(Boolean("false"), Boolean([]), Boolean({})); // true true true
console.log(Boolean("0"), Boolean(" "));                 // true true
```

**Follow-up:** A form sends the string `"0"` for a quantity. `if (quantity)` passes. Good or bad?

**Detail worth adding:** It passes for the wrong reason — `"0"` is truthy as any non-empty string — and `""` for a missing quantity fails. The defended form converts at the boundary (`Number(quantity)`) and then tests the number, where $0$ is honestly falsy. Naming the eight-value list, rather than "empty things are falsy", is what separates the model from the intuition ([[languages/13-javascript/02-values-types-and-typeof|lesson 02]]).

**Revise:** [[languages/13-javascript/02-values-types-and-typeof|Values, Types and typeof]].

</details>

### NaN and 0.1 + 0.2
<!-- q: interview id="1469c124" level="intermediate" hot="2" -->

Why does `0.1 + 0.2 === 0.3` print `false`, and how do you test for NaN?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Numbers are IEEE 754 doubles: $0.1$ and $0.2$ have no exact binary form, so each is stored as the nearest double, and their sum rounds to a double that is not the nearest double to $0.3$. The print shows it: `0.30000000000000004`.
- This is representation, not a bug: the same happens in every language using doubles. The fix is to not compare floats for equality — compare with a tolerance, or keep integers (cents, millimetres) and divide only for display.
- `NaN !== NaN`: NaN is the one value unequal to itself, because comparisons with NaN are defined to be false. Test with `Number.isNaN(x)`, which unlike the global `isNaN` does not coerce — `Number.isNaN("x")` is `false`.
- `Object.is(NaN, NaN)` is `true` if you specifically need same-value equality.
- Integers stop being exact past $2^{53}-1$ (`9007199254740991`): $9007199254740991 + 1$ and $+2$ are the same double. Beyond that, use `BigInt`.

```js
console.log(0.1 + 0.2);                        // 0.30000000000000004
console.log(0.1 + 0.2 === 0.3);                // false
console.log(NaN === NaN, Object.is(NaN, NaN)); // false true
console.log(Number.isNaN("x"), Number.isNaN(NaN)); // false true
```

**Follow-up:** Your invoice total is off by a cent after summing a thousand prices as floats. What do you change first?

**Detail worth adding:** The representation, not the rounding: sum integer cents and format at the end, so no binary fractions ever accumulate. Rounding each float price can still drift; integer arithmetic is exact until the safe ceiling, which money in cents will not reach in one program. Offering the tolerance comparison for genuinely continuous quantities, and integers for discrete ones, shows the distinction the question is fishing for ([[languages/13-javascript/06-numbers-and-bigint|lesson 06]]).

**Revise:** [[languages/13-javascript/06-numbers-and-bigint|Numbers and BigInt]].

</details>

### typeof traps
<!-- q: interview id="59259f10" level="beginner" hot="1" -->

What does `typeof` return for `null`, an array, and a function? When does `typeof` itself throw?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `typeof null` is `"object"` — a historic wart (null's internal tag was object in the first engine), kept forever for compatibility.
- Arrays and plain objects also answer `"object"`, indistinguishable by `typeof`; use `Array.isArray` for arrays.
- Functions are the exception: `typeof fn` is `"function"`, distinct from `"object"` even though functions are objects.
- `typeof` on a never-declared name returns `"undefined"` without throwing — the one safe probe of an undeclared variable.
- `typeof` on a `let`/`const` in its temporal dead zone throws `ReferenceError`, same as reading it. The probe is only safe for names that do not exist at all.

```js
console.log(typeof 42, typeof "x", typeof true, typeof 10n, typeof Symbol());
// number string boolean bigint symbol
console.log(typeof null, typeof [], typeof {}); // object object object
console.log(typeof function () {});             // function
try { console.log(typeof inTdz); } catch (e) { console.log(e.constructor.name); }
let inTdz = 1;                                  // ReferenceError above
console.log(typeof neverDeclared);              // undefined
console.log(Array.isArray([]), Array.isArray({ length: 0 })); // true false
```

**Follow-up:** Why keep a wart you could fix?

**Detail worth adding:** Because fixing `typeof null` to `"null"` would break decades of shipped pages, and the web's compatibility rule wins over tidiness. The practical moral: `typeof` answers kind-of-value questions, never shape questions — arrays, null and objects need their dedicated tests ([[languages/13-javascript/02-values-types-and-typeof|lesson 02]]).

**Revise:** [[languages/13-javascript/02-values-types-and-typeof|Values, Types and typeof]].

</details>

## Scope, capture and this

### var hoisting and the TDZ
<!-- q: interview id="9aa7fdb0" level="beginner" hot="2" -->

What prints before the declaration lines run in this snippet — and why does `typeof` behave differently for the two cases?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `var` is hoisted and initialised to `undefined`: reading `beforeVar` before its line prints `undefined`, not an error.
- Function declarations are hoisted fully initialised: calling `declaredLater()` before its line works.
- `let` and `const` are also hoisted — the binding exists from the top of its scope — but sit in the temporal dead zone until their line runs, so reading them, or `typeof`-ing them, throws `ReferenceError`.
- `typeof` on a name declared nowhere is the exception that proves the TDZ point: it returns `"undefined"` because there is no binding to be locked.
- The defended habit is `let`/`const` only, declared before use in reading order — `var`'s silent `undefined` and function-scoped leakage are the bugs this sentence prevents.

```js
console.log(beforeVar);                 // undefined
var beforeVar = 5;
console.log(beforeVar);                 // 5
try { console.log(beforeLet); } catch (e) { console.log(e.constructor.name); }
let beforeLet = 7;                      // ReferenceError above
console.log(typeof notDeclaredAnywhere); // undefined
declaredLater();
function declaredLater() { console.log("function called early"); }
```

**Follow-up:** Is the TDZ a runtime check the engine pays for?

**Detail worth adding:** It is a binding-state rule the engine already tracks (uninitialised versus initialised slots), so correct code pays nothing; only the error path constructs it. The deeper point to name: hoisting is about *binding creation* at scope entry, initialisation is about *value assignment* at the declaration line, and `var` conflates the two by pre-initialising to `undefined` ([[languages/13-javascript/03-variables-hoisting-and-the-tdz|lesson 03]]).

**Revise:** [[languages/13-javascript/03-variables-hoisting-and-the-tdz|Variables, Hoisting and the TDZ]].

</details>

### The closure-in-a-loop
<!-- q: interview id="ee8276a3" level="intermediate" hot="2" -->

These two loops push closures over the loop variable. What does each print, and what exactly differs?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The `var` loop prints `[3, 3, 3]`: `var` has one function-scoped binding for the whole loop, every closure captures that same binding, and by the time they run it holds the final value $3$.
- The `let` loop prints `[0, 1, 2]`: `let` in a loop head creates a fresh binding per iteration, and each closure keeps its own.
- Closures capture bindings, not values — that one sentence explains both rows and the `secret` example in the lesson.
- The historical `var` workarounds (a function called immediately per iteration, `forEach`) are just ways to manufacture a fresh binding per item; `let` makes it the default.
- Saying "closures capture variables" without the binding distinction is the memorised answer; this question's follow-up is where it comes apart.

```js
const varFns = [];
for (var i = 0; i < 3; i += 1) varFns.push(() => i);
console.log(varFns.map((f) => f())); // [3, 3, 3]
const letFns = [];
for (let j = 0; j < 3; j += 1) letFns.push(() => j);
console.log(letFns.map((f) => f())); // [0, 1, 2]
```

**Follow-up:** The callbacks run immediately inside the loop instead of being stored. Does the var version still print $3,3,3$?

**Detail worth adding:** No — run immediately, each call reads the binding at that moment ($0$, then $1$, then $2$), which is why the bug only appears with deferred callbacks (timers, event handlers, stored functions). That conditional is the understanding: capture time is creation time, read time is call time ([[languages/13-javascript/09-functions-scope-and-closures|lesson 09]]).

**Revise:** [[languages/13-javascript/09-functions-scope-and-closures|Functions, Scope and Closures]].

</details>

### this, and losing it
<!-- q: interview id="32ca44b6" level="intermediate" hot="2" -->

State the `this` rules, then explain what happens when `greet` is taken off the object.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Method call `person.greet()`: `this` is the object before the dot.
- Plain call in strict code (all modules): `this` is `undefined`. That is why the extracted `greet()` throws `TypeError` here — it tries to read `.name` of `undefined` (modules are strict; sloppy script code would substitute the global object instead).
- `fn.call(obj)` and `fn.bind(obj)` name the base explicitly — the two repairs shown.
- `new Maker()` makes `this` the fresh object being constructed.
- Arrow functions have no `this` of their own: they capture the enclosing `this` lexically, and no call style can rebind them — which is a feature for callbacks and a trap in object literals.

```js
const person = {
  name: "Ada",
  greet() { return `hi ${this.name}`; },
};
console.log(person.greet());                    // hi Ada
const { greet } = person;
try { console.log(greet()); } catch (e) { console.log(e.constructor.name); }
// TypeError — extracted, so this is undefined in strict code
console.log(greet.call(person));                // hi Ada
console.log(greet.bind(person)());              // hi Ada
```

**Follow-up:** Why not make every method an arrow property so `this` can never be lost?

**Detail worth adding:** Because an arrow in an object literal captures the *surrounding* `this` — `undefined` at module top level — not the object it sits in, so the method would break outright. Arrows capture lexically by design; losing `this` is the price of late binding, and `bind` at the extraction site is the honest, visible repair ([[languages/13-javascript/10-this-and-arrow-functions|lesson 10]]).

**Revise:** [[languages/13-javascript/10-this-and-arrow-functions|This and Arrow Functions]].

</details>

## Objects and inheritance

### Prototype chain lookup
<!-- q: interview id="d50d954b" level="intermediate" hot="2" -->

Trace a property lookup on `dog` hop by hop. Where does the chain end, and what does assigning `dog.speak` change?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `dog` has no own `speak` (`Object.hasOwn` is `false`), so lookup hops to `Animal.prototype`, which holds `speak` — the value used.
- Next hop: `Object.prototype`; then `Object.getPrototypeOf(Object.prototype)` is `null`, and the chain ends there. A missing property reads `undefined`, never an error.
- Each hop is `Object.getPrototypeOf` of the previous link; the printed `true` rows are those hops checked directly.
- Assigning `dog.speak` creates an *own* property that shadows the prototype's — lookup stops at the first hit, so the own version wins while it exists.
- `delete dog.speak` removes only the own property, and lookup falls through to the prototype again — the last two lines show exactly that round trip.

```js
function Animal(name) { this.name = name; }
Animal.prototype.speak = function () { return `${this.name} speaks`; };
const dog = new Animal("Doggo");
console.log(Object.hasOwn(dog, "speak"), dog.speak());
// false Doggo speaks
console.log(Object.getPrototypeOf(dog) === Animal.prototype);        // true
console.log(Object.getPrototypeOf(Animal.prototype) === Object.prototype); // true
console.log(Object.getPrototypeOf(Object.prototype));                // null
dog.speak = () => "own speak";
console.log(dog.speak());  // own speak
delete dog.speak;
console.log(dog.speak());  // Doggo speaks
```

**Follow-up:** `dog.speak()` runs with `this` as `dog` even though `speak` lives on the prototype. Why?

**Detail worth adding:** Because the method-call rule names the receiver — the object before the dot — regardless of where the function was found in the chain. Lookup decides *which function*; the call site decides *which `this`*. Keeping those two decisions separate is the whole prototype model in one sentence ([[languages/13-javascript/11-prototypes-and-inheritance|lesson 11]]).

**Revise:** [[languages/13-javascript/11-prototypes-and-inheritance|Prototypes and Inheritance]].

</details>

### instanceof failures
<!-- q: interview id="6e2ad4ba" level="intermediate" hot="1" -->

`x instanceof C` walks the prototype chain looking for `C.prototype`. Name three ways it still misleads you.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Primitives: `5 instanceof Number` is `false` — there is no chain to walk. The wrapper `Object(5)` is `true`, which is a different value wearing a box.
- Cross-realm values: an array created in another realm (an iframe in a browser; a `vm` context below) has that realm's `Array.prototype`, so `instanceof Array` is `false` for a genuine array. `Array.isArray` is realm-proof.
- Spoofing and mutation: `Symbol.hasInstance` lets a class define its own `instanceof` behaviour, and replacing `C.prototype` after instances exist breaks checks against the new prototype — the walk compares identity with the *current* `C.prototype`.
- What survives every case: subclass instances pass the parent check, because the chain passes through both prototypes.
- The defended habit: `Array.isArray` for arrays, explicit tag or `instanceof` only within one realm and one copy of the class, and never as a shape test for plain data.

```js
import vm from "node:vm";
console.log([] instanceof Array, [] instanceof Object);   // true true
console.log(5 instanceof Number, Object(5) instanceof Number); // false true
const otherRealmArray = vm.runInNewContext("[]");
console.log(otherRealmArray instanceof Array, Array.isArray(otherRealmArray));
// false true
class Box {}
console.log(new Box() instanceof Box);                    // true
```

**Follow-up:** An object passes `instanceof` checks for three classes. Is it a well-formed instance?

**Detail worth adding:** Not necessarily — `instanceof` proves chain membership, nothing about own fields or invariants; a `Object.create(Rectangle.prototype)` forgery passes while lacking the constructor's fields. instanceof is a lineage test, never a validation test ([[languages/13-javascript/11-prototypes-and-inheritance|lesson 11]]).

**Revise:** [[languages/13-javascript/11-prototypes-and-inheritance|Prototypes and Inheritance]].

</details>

### Classes as sugar — the honest version
<!-- q: interview id="e3edc944" level="intermediate" hot="1" -->

"Classes are just sugar over prototypes." Defend it, then say where it stops being true.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The defence: a class instance's chain is instance, `Rectangle.prototype`, `Object.prototype`, `null` — the same walk as hand-built prototypes, and `rect instanceof Rectangle` with prototype identity proves the mechanism is unchanged.
- Methods live on the prototype (shared, not per-instance), exactly as in the hand-written version.
- Where sugar stops: `#private` fields are not properties — `#count in counter` is `false` and `Object.keys` is empty, yet the methods read and write real state the prototype model has no analogue for.
- Also not sugar: the class binding is immutable (you cannot reassign `Rectangle`), derived constructors cannot touch `this` before `super()`, and class bodies are strict.
- The one-breath version: classes are the prototype mechanism with named syntax *plus* private state and construction rules — sugar where it describes, new machinery where it hides.

```js
class Rectangle {
  constructor(width, height) { this.width = width; this.height = height; }
  area() { return this.width * this.height; }
}
const rect = new Rectangle(3, 4);
console.log(rect.area(), rect instanceof Rectangle); // 12 true
console.log(Object.getPrototypeOf(rect) === Rectangle.prototype); // true
class Counter {
  #count = 0;
  inc() { this.#count += 1; return this.#count; }
}
const counter = new Counter();
console.log(counter.inc(), counter.inc());           // 1 2
console.log("#count" in counter, Object.keys(counter)); // false []
```

**Follow-up:** A colleague says private fields are "just convention, like underscore prefixes". Answer with a probe.

**Detail worth adding:** `"#count" in counter` is `false` and enumeration finds nothing, while an underscore field is an ordinary own property any code can read or overwrite. Privacy by enforcement versus privacy by politeness is a semantic difference, not a style one ([[languages/13-javascript/12-classes|lesson 12]]).

**Revise:** [[languages/13-javascript/12-classes|Classes]].

</details>

### Destructuring and aliasing bugs
<!-- q: interview id="c96881ff" level="intermediate" hot="1" -->

Destructuring looks like copying. Show where it is not, and where a spread copy stops protecting you.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Destructuring binds the *same* object: `const { user } = state` makes `user` a second name for `state.user`, so `user.name = "Grace"` changes the original — shown in the first two lines.
- Assignment of objects copies the reference, parameters copy the reference, destructuring copies the reference: one rule, three costumes. Primitives are the contrast — they copy by value.
- A spread copy (`{...state}`) makes a new top-level box: `copy.count = 99` leaves `state.count` at $2$ (shown).
- But nested boxes stay shared: `copy.user.name = "Lin"` lands in `state.user` too — shallow means shallow.
- The bug shape to name in an interview: a function destructures a parameter and mutates a nested field, and the caller's object changes "somewhere else". The fix is copying at the level you mutate, or freezing.

```js
const state = { user: { name: "Ada" }, count: 1 };
const { user } = state;
user.name = "Grace";
console.log(state.user.name);   // Grace — destructuring shared the box
state.count = 2;
const copy = { ...state };
copy.count = 99;
console.log(state.count, copy.count); // 2 99 — top level copied
copy.user.name = "Lin";
console.log(state.user.name);   // Lin — nested box still shared
```

**Follow-up:** `structuredClone(state)` — what changes, and what still surprises?

**Detail worth adding:** Deep copying severs every shared box, so the nested write stays private — the fix for tree-shaped data. The remaining surprises are the values a clone cannot carry (functions, prototypes, some built-ins), which is why the lesson pairs cloning advice with knowing which boxes must stay shared on purpose ([[languages/13-javascript/07-objects-and-references|lesson 07]]).

**Revise:** [[languages/13-javascript/07-objects-and-references|Objects and References]].

</details>

## Arrays

### Holes and the sort caveat
<!-- q: interview id="b201ff3e" level="beginner" hot="1" -->

What is a hole, how is `[10, 9, 80, 1].sort()` different from a numeric sort — and what else does `sort` do to your array?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- A hole is an absent index: `[1, , 3]` has length $3$ but `1 in sparse` is `false` and reading it gives `undefined` — length counts slots, membership counts entries.
- Tools treat holes differently: `map` skips them (the printed `[2, <1 empty item>, 6]`), while iteration and spread turn them into app-readable `undefined`. Densifying happens quietly, which is its own bug source.
- Default `sort` converts elements to strings: `10, 9, 80, 1` sorts as text to `[1, 10, 80, 9]`. Numbers need the comparator `(a, b) => a - b`.
- `sort` mutates in place and returns the same array: `sorted === nums` is `true` in the run. Every caller holding that reference sees the new order.
- The copying forms: `toSorted` (shown), `slice().sort(...)`, or spread-then-sort, when the original order must survive.

```js
const sparse = [1, , 3];
console.log(sparse.length, 1 in sparse, sparse[1]); // 3 false undefined
console.log(sparse.map((x) => x * 2));              // [ 2, <1 empty item>, 6 ]
console.log([10, 9, 80, 1].sort());                 // [ 1, 10, 80, 9 ]
const nums = [10, 9, 80, 1];
const sorted = nums.sort((a, b) => a - b);
console.log(sorted, sorted === nums);               // [ 1, 9, 10, 80 ] true
console.log([3, 1, 2].toSorted((a, b) => a - b));   // [ 1, 2, 3 ]
```

**Follow-up:** `delete arr[1]` versus `arr.splice(1, 1)` — which leaves a hole?

**Detail worth adding:** `delete` leaves the hole (length unchanged, index absent); `splice` removes the slot and shifts later elements down, length included. Loops that assume density break differently under each, which is why the lesson treats "how did this hole get here" as the first diagnostic question ([[languages/13-javascript/08-arrays-and-their-caveats|lesson 08]]).

**Revise:** [[languages/13-javascript/08-arrays-and-their-caveats|Arrays and Their Caveats]].

</details>

## Related

- [[languages/13-javascript/interview/index|JavaScript interview prep]] — how this bank fits the round
- [[languages/13-javascript/interview/02-async-runtime-and-modules|Async, Runtime and Modules]] — the second file of this bank
- [[languages/13-javascript/21-the-caveats-collected|The Caveats Collected]] — every trap above with its repro
- [[languages/14-typescript/index|TypeScript]] — the typed layer over this same runtime
