---
id: 7b5d65df-85fe-4a6f-a4dd-0abdba27f54e
kind: interview-bank
---

# Rust Interview Questions: Ownership and Borrowing

Rust interviews start where the language starts: who owns a value, and who may borrow it. If you can derive the move rule from a double free instead of reciting it, every later answer — threads, `Rc`, lifetimes — follows from something you already said. Each question links back to the note in [[languages/03-rust/index|the Rust course]] that teaches it.

## Ownership itself

### The three ownership rules
<!-- q: interview id="b3830c75" level="beginner" hot="2" -->

State the three ownership rules, and say why they exist rather than what they are called.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Every value has exactly one owner at a time.
- There can only be one owner at a time — handing a value to another binding or function retires the giver.
- When the owner goes out of scope, the value is dropped there, deterministically.
- The why: a heap owner copied silently would either duplicate the allocation at a site that reads as a three-word assignment, or leave two owners to free one buffer — a double free.
- Invalidating the source instead is free, and keeps exactly one owner who will free exactly once, with no garbage collector and no runtime cost.
- The compiler inserts the cleanup at the scope exit it can see statically, which is RAII enforced rather than conventional.

**Follow-up:** A `String` is three words on the stack. What exactly is copied on assignment, and what happens to the source name?

**Detail worth adding:** Pointer, length and capacity are copied, and the source binding is invalidated — it becomes unusable from that line, error E0382 if touched. The point to land is that the move costs the same three words as a `Copy` type's copy; the safety comes from the invalidation, not from doing extra work ([[languages/03-rust/03-ownership|note 03]]).

**Revise:** [[languages/03-rust/03-ownership|Ownership]].

</details>

### Move vs Copy vs clone
<!-- q: interview id="9b2abe99" level="beginner" hot="2" -->

What is the difference between a move, a `Copy`, and a `clone()` — in cost, and in which names stay usable?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- A move transfers ownership: the header words are copied, the source is invalidated, and one owner remains.
- A `Copy` duplicates plain stack bytes — integers, `bool`, shared references — and both bindings stay valid, because no heap buffer needs freeing.
- A `clone()` is an explicit deep copy: a second heap allocation, both names valid, each owning its own data.
- The rule of thumb: if dropping it needs to do work, it moves; if it is just bytes, it copies.
- `clone` being spelled out is deliberate — expensive operations should be greppable, not hidden inside an assignment.

```rust
let s1 = String::from("jollof");
let s2 = s1.clone();
println!("both {s1} {s2}");   // both jollof jollof
let x = 5; let y = x;
println!("copy {x} {y}");     // copy 5 5
```

**Follow-up:** Why not make assignment always clone, so both names stay valid like programmers from other languages expect?

**Detail worth adding:** Because the cost would be invisible and unbounded — an assignment that might allocate megabytes reads like a three-word copy, and the double-owner problem returns if the clone is ever optimised away. Rust puts the allocation in the source where a reviewer can see it ([[languages/03-rust/03-ownership|note 03]]).

**Revise:** [[languages/03-rust/03-ownership|Ownership]].

</details>

### Partial moves
<!-- q: interview id="9d246adc" level="intermediate" hot="1" -->

You move one field out of a struct. What can you still do with the struct afterwards?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The compiler tracks moves per field, not per variable.
- Untouched `Copy` fields stay readable — copying `age` out of the remainder is not a move.
- The whole struct becomes unusable: the moved field is gone, so prints and whole-value uses are refused with E0382 for a partially moved value.
- Non-`Copy` fields that were not moved are individually still there, but the value as a whole cannot be used or dropped as one piece.
- The honest exits from a collection are the same thinking: borrow it, clone it, `remove` it, or `mem::take` it — moving out of `v[0]` straight is E0507, because it would leave a hole.

```rust
#[derive(Debug)]
struct P { name: String, age: u32 }
let p = P { name: "ada".into(), age: 30 };
let name = p.name;
println!("partial {name} {}", p.age);   // partial ada 30
```

**Follow-up:** Why does the compiler refuse `println!("{:?}", p)` after the partial move, when it happily reads `p.age`?

**Detail worth adding:** Printing the whole struct needs every field, including the moved `name` whose buffer now belongs to someone else. Field reads that never touch the moved part need nothing it owned ([[languages/03-rust/03-ownership|note 03]]).

**Revise:** [[languages/03-rust/03-ownership|Ownership]].

</details>

### Why functions take ownership, and the borrow fix
<!-- q: interview id="e5d0cb6e" level="beginner" hot="1" -->

A function that only reads a `String` takes it by value, and the caller loses it. What went wrong with that design, and what is the fix?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Passing an argument is an assignment, so ownership moves into the function and the value drops at its exit — the caller's name is a moved value afterwards.
- Returning the argument so the caller can keep using it — take-and-give-back, smuggling the length out in a tuple beside it — works and stays miserable.
- The fix is borrowing: take `&str` (or `&String`) in the signature, call with `&s`, and the function reads without owning.
- The signature then says what the function needs — access for the call's duration — rather than ownership of the text.

**Follow-up:** When is taking by value still the right signature, despite this?

**Detail worth adding:** When the function genuinely consumes the value — stores it, drops it deliberately, or transforms it into an owned result. Ownership in a signature is a promise about lifetime, and it should be made only where the promise is kept ([[languages/03-rust/04-borrowing-and-references|note 04]]).

**Revise:** [[languages/03-rust/04-borrowing-and-references|Borrowing and References]].

</details>

### Drop order and the bug classes ownership deletes
<!-- q: interview id="7dd0eeba" level="beginner" hot="1" -->

What happens when values go out of scope, in what order — and which bug classes does that delete before runtime?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Drop runs automatically at scope exit, in reverse declaration order, at the moment the owner dies — deterministic, unlike a garbage-collected finaliser.
- `std::mem::drop(value)` makes an early drop explicit; there is no manual `.drop()` spell.
- RAII extends the same point from memory to files, sockets, locks and connections: acquisition at creation, release at a known scope exit.
- Deleted at compile time: use-after-free, double free, dangling pointers — and, by the borrow rule, data races.
- The last is the accident worth naming: ownership was designed for memory and turned out to forbid mutable aliasing, which is the shape a data race needs.

**Follow-up:** A ticket declared for jollof, then one for rice, in one scope that ends unused. Which drops first?

**Detail worth adding:** Rice — reverse declaration order, newest first — exactly as the ticket programmes print. Predicting drop order backwards is the habit that makes scope exits readable ([[languages/03-rust/03-ownership|note 03]]).

**Revise:** [[languages/03-rust/03-ownership|Ownership]].

</details>

## Borrowing and lifetimes

### The one borrow rule and last-use endings
<!-- q: interview id="c6ab2ef3" level="intermediate" hot="2" -->

State the one borrow rule, and explain why a borrow can end before its block does.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- At any moment: either any number of immutable references, or exactly one mutable reference — never both.
- Two simultaneous mutable borrows are refused with E0499; a mutable borrow beside live immutable ones with E0502.
- Non-lexical lifetimes end a borrow at its last use, not at the closing brace — that is what lets a reader finish, then a writer grow the text, in one scope.
- A borrow is alive exactly as long as some later line uses it, which is why the fix for E0502 is usually to shorten or move the last use the error underlines.
- The rule is readers-writer locking proved at compile time, with no lock and no runtime cost.

```rust
let mut dish = String::from("beans");
let r = &dish; println!("read {r}");
dish.push_str(" rice"); println!("after last use {dish}");
```

**Follow-up:** The error underlines a line far below the borrow you wrote. Why is that line the real end of the borrow?

**Detail worth adding:** Because the analysis is use-based: every later use extends the region, so the borrow's true end is its last use — printed by the compiler as the underlined line. Reordering that use earlier, or copying the needed value out, shortens the region and admits the writer ([[languages/03-rust/04-borrowing-and-references|note 04]]).

**Revise:** [[languages/03-rust/04-borrowing-and-references|Borrowing and References]].

</details>

### Dangling returns and lifetimes as relationships
<!-- q: interview id="9ee5a7ec" level="intermediate" hot="2" -->

A function returns a reference to its own local. What stops that, and what is a lifetime actually describing?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The refusal is E0106 for the dangling return: the function's return type contains a borrowed value, but there is no value for it to be borrowed from once the function exits.
- More generally E0597: a result borrowed from two inputs may only be used within the shorter input's scope — the intersection of the two.
- A lifetime annotation describes a relationship between values — how long the borrowed result may live relative to its inputs — it does not change how long anything lives.
- Rust defaults would otherwise have to assume the result could outlive the shorter input, which is exactly the use-after-free the annotation forbids.
- The fix shapes: return the owned value, return a reference to an input that outlives the use, or restructure so nothing outlives its owner.

```text
error[E0106]: missing lifetime specifier
  |
1 | fn dangle() -> &String {
  |                ^ expected named lifetime parameter
  = help: this function's return type contains a borrowed value, but there is no value for it to be borrowed from
```

**Follow-up:** `longest` returns the longer of two strings. Why must its result die with the shorter one, even when the longer one won?

**Detail worth adding:** Because the signature promises only that the result comes from one of the inputs, and the caller must not be able to use it after either input is gone. The shared lifetime is the intersection of the two scopes — the compiler assumes the worst case the type allows, not the value this call happened to return ([[languages/03-rust/05-lifetimes|note 05]]).

**Revise:** [[languages/03-rust/05-lifetimes|Lifetimes]].

</details>

### Why lifetimes usually elide
<!-- q: interview id="e8897fca" level="intermediate" hot="1" -->

Most functions borrow without writing any lifetime. Why does that work, and when must you write one?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Elision rules fill in the common shapes: each input reference gets its own lifetime, a single input's lifetime flows to the output, and `&self` methods tie the output to the receiver.
- Those three cover nearly every method and helper signature, which is why methods almost never spell lifetimes out.
- You write one when the result could come from either of two inputs without a receiver to tie it — the `longest` shape — where the relationship is genuinely ambiguous.
- Structs that hold references must name the lifetime, because the stored relationship is part of the type.
- A `'static` bound means valid for the whole programme — string literals and owned-`'static` closures — not "forever" in any mystical sense; it is the bound that lets a spawned thread outlive its spawning scope legally.

**Follow-up:** Why can't elision pick between two inputs for you?

**Detail worth adding:** Because both choices compile under the rules and mean different things — the result tied to the first input forbids uses the second allows, and vice versa. Where a choice changes what callers may do, the language makes the programmer state it ([[languages/03-rust/05-lifetimes|note 05]]).

**Revise:** [[languages/03-rust/05-lifetimes|Lifetimes]].

</details>

### The four patterns that unstick you
<!-- q: interview id="fbaaa381" level="intermediate" hot="2" -->

The borrow checker refuses your programme. Walk me through your responses, in the order you try them.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Shorten the borrow: copy the needed value out so the borrow ends at that semicolon, then mutate — the lookup-then-insert refusal dies here.
- Restructure: compute first in a read-only pass, mutate second — collect the stale ids, then retain; the two borrows never overlap.
- Split the borrow: direct field borrows on different fields can coexist, and slices offer `split_at_mut` for the halves a method call would hide behind one `&mut self`.
- Last, and openly: clone the value out, or move the check to runtime with interior mutability — a cost paid deliberately while the restructure is found.
- The honest framing underneath all four: the refusal is usually information — a latent aliasing bug in another language — not the compiler being awkward.

**Follow-up:** A method returns references to two fields of `self`, and taking both at once is refused. Why, and what is the split-shaped fix?

**Detail worth adding:** Each accessor call borrows all of `self`, whatever it actually reads, so two calls overlap as two whole borrows. Direct field access lets the compiler name each field's borrow separately — the split the method hid ([[languages/03-rust/04-borrowing-and-references|note 04]]).

**Revise:** [[languages/03-rust/04-borrowing-and-references|Borrowing and References]].

</details>

## When one owner is not enough

### Interior mutability, honestly
<!-- q: interview id="2a3329d5" level="intermediate" hot="2" -->

What does interior mutability trade away, and what does the failure look like when you get it wrong?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `Cell` and `RefCell` carry the borrow rule inside the value: mutation through a shared reference, checked at the moment of use instead of at compile time.
- `Cell` is for `Copy` values — `get` copies out, `set` writes in, no check and no panic path.
- `RefCell` works for anything, with a plain borrow flag: shared borrows coexist, one mutable borrow excludes all, and a second mutable borrow taken while the first guard lives panics.
- On rustc 1.96.0 that panic's message is the short `RefCell already borrowed`, exit code $101$ — discovered when the second borrow is taken, not when the programme is written.
- `try_borrow_mut` returns the same overlap as a handled `Err` for the places a panic is not an acceptable answer; `Rc<RefCell<T>>` is the one-thread shared-mutable shape built from it.

```rust
use std::cell::RefCell;
fn main() {
    let c = RefCell::new(5);
    let a = c.borrow_mut();
    let _b = c.borrow_mut();   // panics: RefCell already borrowed
    println!("{a}");
}
```

**Follow-up:** The overlap cannot happen by accident in safe single-threaded code the compiler approved. So what does the runtime check actually buy, and what does it cost?

**Detail worth adding:** It buys mutation through shared handles — the graph and cache shapes where ownership is genuinely shared — at the price of moving one specific failure from compile time to a panic at the borrow site. The values were ordinary; the overlap is the bug, and the check's job is to catch it at the moment it happens rather than corrupt memory ([[languages/03-rust/12-smart-pointers-and-interior-mutability|note 12]]).

**Revise:** [[languages/03-rust/12-smart-pointers-and-interior-mutability|Smart Pointers and Interior Mutability]].

</details>

### Rc cycles and what Weak is for
<!-- q: interview id="c28bb034" level="intermediate" hot="1" -->

Two `Rc` values point at each other. What happens, and how does `Weak` fix the shape?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Each clone bumps a strong count beside one allocation; the value drops when the count reaches $0$ — `Rc::clone(&a)` signals that cheap bump, not a data copy.
- Strong handles in both directions pin each other above zero forever: Rust prevents use-after-free, not leaks, and a leaked cycle is memory-safe, so it is outside the guarantee.
- `Weak` is made by downgrade, counts weakly, and keeps nothing alive: `upgrade()` hands back an `Rc` while the value lives and `None` after.
- The convention that avoids cycles: children hold strong handles downward, parents are held as `Weak` upward — ownership flows one way, back-references never keep anything alive.
- `Rc` is single-threaded because its count is not atomic; the threaded mirror is `Arc`, and `Rc::clone` on an `Rc` must never be read as copying the data.

**Follow-up:** A parent points to its children with `Rc`, and each child points back with `Rc`. What are the strong counts at the end, and which single change lets them reach zero?

**Detail worth adding:** Both counts stay at least $1$ — each node owns the other — so neither ever drops. Downgrading the child's back-reference to `Weak` lets the parent reach zero and drop, after which the child's `upgrade()` reports `None` ([[languages/03-rust/12-smart-pointers-and-interior-mutability|note 12]]).

**Revise:** [[languages/03-rust/12-smart-pointers-and-interior-mutability|Smart Pointers and Interior Mutability]].

</details>

### Consuming a collection vs walking it
<!-- q: interview id="086d717d" level="beginner" hot="1" -->

`for s in v` and `for s in &v` differ how — and how do you take one element out of a vector?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `for s in v` moves the collection: each element is moved out in turn and the vector is gone afterwards.
- `for s in &v` borrows it: the loop walks shared references and the vector stands afterwards for the next use.
- `for s in &mut v` is the third spelling — borrowed mutably, elements mutated in place, collection still standing.
- Moving straight out of an index, `let s = v[0];`, is refused with E0507 because it would leave a hole in the vector.
- The four honest exits, each saying what the vector holds afterwards: borrow `&v[0]`, clone `v[0].clone()`, `remove(0)` shifting the rest, or `mem::take(&mut v[0])` leaving the default behind.

**Follow-up:** You need the first element gone and gone from the vector, order of the rest preserved. Which exit, and why not `take`?

**Detail worth adding:** `remove(0)` — it shifts the tail down and the vector's contents afterwards are exactly the remaining elements. `mem::take` leaves a default value in the slot, which is right for a dish being swapped out and wrong for a queue being served ([[languages/03-rust/03-ownership|note 03]]).

**Revise:** [[languages/03-rust/03-ownership|Ownership]].

</details>

## Related
- [[languages/03-rust/index|the Rust course]]
- [[languages/03-rust/interview/02-traits-errors-and-generics|Traits, Errors and Generics]] — the next round
- [[languages/03-rust/interview/03-concurrency-async-and-unsafe|Concurrency, Async and Unsafe]] — where the borrow rule pays off
- [[languages/03-rust/interview/index|Rust interview prep]]

*Source: `[reference]` — assembled Dec 2026; every programme quoted was run on rustc 1.96.0.*
