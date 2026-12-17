---
id: cd24a204-81d3-4602-92a5-adcd2040a7ba
kind: interview-bank
---

# Python Interview Questions: The Language Round

Python interviews test the data model and the gotchas, not syntax. If you can explain *why* the mutable default bug happens, you've shown the model every other answer depends on. Each question links back to the note in [[languages/06-python/index|the Python course]] that teaches it.

## Objects and identity

### The mutable default argument
<!-- q: interview id="6e68d785" level="intermediate" hot="2" -->

What's wrong with `def f(x, items=[])`?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The default is evaluated once, when the `def` statement runs, not on every call.
- So one list is created at definition time and shared by every call, and it keeps growing: `add(1)` gives `[1]`, then `add(2)` gives `[1, 2]`.
- You can see it on the function object: `add.__defaults__` is `([1, 2],)`.
- The fix: default to `items=None`, then `if items is None: items = []` inside the function.
- The same trap freezes `datetime.now()` as a default at import time.

```python
def add(x, items=[]):
    items.append(x); return items
add(1)   # [1]
add(2)   # [1, 2]   ← the same list
```

**Follow-up:** Is this a wart in Python, or does it follow from something deeper?

**Detail worth adding:** It follows from the model: `def` is an executable statement that builds a function *object*, everything in Python is an object, and defaults are just attributes of that object ([[languages/06-python/02-the-data-model|note 02]]). `@dataclass` refuses a mutable default outright and tells you to use `default_factory`, a rare case of Python protecting you ([[languages/06-python/05-classes-and-the-object-model|note 05]]).

**Revise:** [[languages/06-python/04-functions-and-scope|Functions and Scope]].

</details>

### is vs ==
<!-- q: interview id="8428054f" level="intermediate" hot="2" -->

What's the difference between `is` and `==`?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `==` calls `__eq__` and asks whether two values are equal.
- `is` asks whether they are the same object (identity).
- Use `is` only for `None`, `True`, `False` and your own sentinel objects.
- `int("256") is int("256")` is `True` but `int("257") is int("257")` is `False`, because CPython caches the small integers −5 to 256.

```python
a = int("257"); b = int("257"); a is b     # False
a = int("256"); b = int("256"); a is b     # True  ← small-int cache (-5..256)
```

**Follow-up:** In a script, `a = 257; b = 257; a is b` is `True`, but not in the REPL. Why, and what does that tell you?

**Detail worth adding:** In a script the compiler folds equal constants within one code object into a single object; the REPL compiles each line separately. Both the cache and the folding are unspecified implementation details that differ between CPython versions and other interpreters, so code that depends on them is broken by definition. Naming *both* mechanisms is what lifts this above trivia ([[languages/06-python/19-practice-exercises-solutions|exercise 2]]).

**Revise:** [[languages/06-python/02-the-data-model|The Data Model]].

</details>

## Functions and iteration

### Generators
<!-- q: interview id="a1d757b7" level="intermediate" hot="2" -->

What is a generator, and why would you use one?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- A function with `yield` returns an iterator; calling it runs nothing yet.
- Each `next()` runs to the next `yield`, then freezes the whole frame (local variables and position) until it's asked again.
- The win is memory: a list of 5 million squares takes 43,947,864 bytes; the generator expression takes 208 bytes, about 211,287 times less.
- That's the difference between a script that runs and one the out-of-memory killer stops.
- A generator can only be consumed once; looping over it a second time silently gives nothing, and the empty result shows up far from the cause.

```python
sys.getsizeof([x*x for x in range(5_000_000)])   # 43,947,864 bytes
sys.getsizeof((x*x for x in range(5_000_000)))   #        208 bytes
```

**Follow-up:** What are generators good for beyond saving memory, and what do they cost you?

**Detail worth adding:** They chain into pipelines with nothing buffered between stages, like Unix pipes built into the language. The costs: no `len()`, no indexing, only one pass, and an exception surfaces where the generator is *consumed*, not where it was defined.

**Revise:** [[languages/06-python/06-iterators-generators-and-comprehensions|Iterators, Generators and Comprehensions]].

</details>

### Write a decorator
<!-- q: interview id="1e097c93" level="intermediate" hot="1" -->

What is a decorator? Write one that retries a function a few times.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- A decorator is a function that takes a function and returns a replacement; `@d` is shorthand for `f = d(f)`.
- The wrapper takes `*args, **kwargs`, so it can wrap any signature.
- It must `return` the wrapped function's result, or every decorated function returns `None`.
- `@functools.wraps(func)` keeps the original name and docstring; without it, every frame in your tracebacks is called `wrapper`.

```python
import functools

def retry(times=3):
    def decorator(func):
        @functools.wraps(func)          # ← don't skip
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise
        return wrapper
    return decorator
```

**Follow-up:** When does a decorator's code run?

**Detail worth adding:** At import time, when the `def` it decorates runs, not when the function is called. That's why `@app.route` registers a route as soon as the module is imported, and why import order matters in web frameworks.

**Revise:** [[languages/06-python/07-decorators-and-context-managers|Decorators and Context Managers]].

</details>

## Writing safe code

### EAFP vs LBYL
<!-- q: interview id="ccef84ae" level="intermediate" hot="1" -->

EAFP vs LBYL: which do you use, and why?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- EAFP ("easier to ask forgiveness than permission": just try it and catch the error) is the Pythonic default.
- The reason is correctness, not style: LBYL ("look before you leap") checks first, then acts.
- `if os.path.exists(path): open(path)` has a race: the file can vanish between the two lines (time-of-check to time-of-use, TOCTOU).
- `try: open(path)` with `except FileNotFoundError` has no race, and it's faster when the file is there.
- In security, TOCTOU is an exploitable class of bug ([[cybersecurity/06-attacks-and-threats/index|attacks]]).

**Follow-up:** What's wrong with `except: pass`?

**Detail worth adding:** A bare `except` also catches `KeyboardInterrupt` and `SystemExit`, which sit outside `Exception` on purpose, so Ctrl-C stops working. It swallows your own typos and throws away the evidence. If you must carry on, write `except Exception:` with `log.exception(...)`, which records the full traceback.

**Revise:** [[languages/06-python/09-errors-and-exceptions|Errors and Exceptions]].

</details>

### What type hints do
<!-- q: interview id="8f33d5ff" level="intermediate" hot="1" -->

What do type hints actually do?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Nothing at runtime: calling a function with `"100"` for an `int` parameter runs happily.
- They exist for static checkers, editors and human readers.
- So data crossing a boundary (an API response, a form, a file) is unchecked, whatever you annotated; validate it at the boundary with Pydantic, as [[backend/frameworks/fastapi/02-the-core-backend/002-fastapi|FastAPI]] does.
- Use the modern spellings (`list[str]`, `X | None`) and `Protocol` for structural typing, which fits duck-typed code better than an abstract base class.
- `Any` turns checking off and spreads; prefer `object` and narrow it.

**Follow-up:** You join a big untyped codebase. Do you turn on `mypy --strict`?

**Detail worth adding:** Not across the whole thing at once. That produces thousands of errors that nobody triages, and the tool gets removed: the same alert-fatigue failure as everywhere else. Adopt it gradually: check new and touched modules strictly, and tighten the rest module by module.

**Revise:** [[languages/06-python/08-typing-and-type-hints|Typing and Type Hints]].

</details>

## Performance and concurrency

### The GIL
<!-- q: interview id="6b7c040e" level="intermediate" hot="2" -->

Explain the GIL. Does it make threads useless?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The global interpreter lock must be held to run Python bytecode, so only one thread runs Python at a time in a process.
- It exists because CPython uses reference counting, and making every count update atomic would be slow and error-prone.
- The GIL is released during I/O, so threads give a near-linear speedup on I/O-bound work.
- On CPU-bound work threads give no speedup, often worse: 4 copies of a tight loop on 4 cores took 2.81 s serially, 5.76 s with 4 threads, and 0.98 s with 4 processes.
- NumPy and well-behaved C extensions release the GIL around heavy work, so "Python can't compute in parallel" is false; *pure* Python can't.

**Follow-up:** So how do you choose between threads, processes and asyncio?

**Detail worth adding:** Ask what the work is bound by. CPU-bound: processes (or NumPy). I/O-bound: threads, or `asyncio` (one thread, cooperative) when there are *many* concurrent I/O operations. And note PEP 703: free-threaded builds (experimental in 3.13) remove the GIL at some single-threaded cost, and every race threads always had becomes real.

**Revise:** [[languages/06-python/12-concurrency-and-the-gil|Concurrency and the GIL]].

</details>

### Why Python is slow
<!-- q: interview id="bd809081" level="advanced" hot="1" -->

Why is Python slow, and what do you do about it?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Every value is a heap object behind a pointer (a Python `int` is 28+ bytes), which destroys cache locality.
- Every operation is dispatched dynamically, attribute lookup is a dict lookup, and each bytecode pays interpreter overhead.
- The result is 10–100 times slower than C on tight numeric loops, and almost no difference on I/O-bound work.
- Fix in order: the algorithm first (an O(n²) loop isn't rescued by a faster language), then the I/O (most slow production Python is an N+1 query or serial network calls).
- Then use the built-ins (they run in C), cache (`@functools.cache`), and move the hot loop out of Python with NumPy or Polars, which also release the GIL.

**Follow-up:** How do you find what to fix, and what's the cheapest speed-up of all?

**Detail worth adding:** Measure first, and name the tools: `cProfile` to find the hot function, then `line_profiler` on it. The cheapest speed-up is upgrading CPython (3.11 was about 25% faster than 3.10); after that, trying PyPy.

**Revise:** [[languages/06-python/14-performance-and-the-runtime|Performance and the Runtime]].

</details>

## Classes done safely

### Dataclass equality, hashing and mutable fields
<!-- q: interview id="0974cdb5" level="intermediate" hot="1" -->

Why does a plain `@dataclass` refuse `items: list = []`, and why can you not put its instances in a set?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `@dataclass` refuses a mutable default outright at class creation, because the same list would be shared by every instance; the fix is `field(default_factory=list)`, which calls the factory once per instance.
- With the default `eq=True`, two instances compare by their fields.
- But defining equality sets `__hash__` to `None`, so instances are unhashable and a set refuses them — the same rule as a hand-written `__eq__`.
- Add `frozen=True` and equality, hashing and immutability come together: fields cannot be reassigned, so the generated hash stays valid.
- `order=True` adds ordering by fields, and `slots=True` (3.10+) drops the per-instance dict.

```python
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Point:
    x: int
    y: int

len({Point(1, 2), Point(1, 2)})        # 1 — equal and equally hashed

@dataclass
class Cart:
    items: list = field(default_factory=list)

a, b = Cart(), Cart()
a.items.append("x")
print(a.items, b.items)               # ['x'] [] — independent lists
```

**Follow-up:** When is a mutable (non-frozen) dataclass that *is* in a set ever safe?

**Detail worth adding:** Only if nothing mutates the fields participating in equality and hash while the object sits in the set — in practice, treat mutable-dataclass-in-set as a bug waiting for a caller. The deeper point is the contract: objects that compare equal must hash equal, and hash must not change while the object is in a hash table. Frozen dataclasses make that contract structural rather than a promise ([[languages/06-python/05-classes-and-the-object-model|note 05]]).

**Revise:** [[languages/06-python/05-classes-and-the-object-model|Classes and the Object Model]].

</details>

## Idioms under pressure

### Context managers and decorators with arguments
<!-- q: interview id="f408263f" level="intermediate" hot="1" -->

How does a context manager receive an exception, and how is a decorator *with arguments* different from one without?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `__exit__(exc_type, exc_value, traceback)` receives the exception raised inside the `with` block, or `(None, None, None)` on a clean exit.
- Returning `True` from `__exit__` suppresses the exception; returning `False` (or `None`) lets it propagate — and *not printing the timing in a `finally`-free version* is the classic way teardown silently never runs.
- A decorator with arguments is a factory: `@retry(times=3)` calls `retry(3)` at import time, which returns the actual decorator, which returns the wrapper — three functions, three moments.
- `@contextmanager` turns a generator with one `yield` into a context manager; code after the `yield` is the teardown, and it needs `try/finally` to run on the raising path too.
- Both idioms are protocols: duck-typed `__enter__`/`__exit__` or `__call__`, the same mechanism as iteration.

```python
import time

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        print(f"elapsed={time.perf_counter() - self.start:.3f}s exc={exc_type}")
        return False            # False: exceptions propagate

with Timer():
    sum(range(100_000))         # elapsed=... exc=None
```

**Follow-up:** Your `__exit__` catches everything and returns `True` to be safe. What breaks?

**Detail worth adding:** Everything, quietly: it suppresses `KeyboardInterrupt` paths that pass through as exceptions, programming errors, and the very failures the block existed to report — the teardown equivalent of bare `except: pass`. Suppression is a deliberate, narrow tool (file `__context__`/close semantics), never a default ([[languages/06-python/07-decorators-and-context-managers|note 07]]).

**Revise:** [[languages/06-python/07-decorators-and-context-managers|Decorators and Context Managers]].

</details>

### Exception chaining and the EAFP race
<!-- q: interview id="29aba36a" level="intermediate" hot="1" -->

What is the difference between `raise X from e`, a bare `raise` inside `except`, and `raise X from None`?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- A bare `raise` (or `raise X`) inside an `except` block chains implicitly: the new exception's `__context__` is the handled one, and the traceback prints "During handling of the above exception…".
- `raise X from e` chains explicitly: `__cause__` is `e`, and the traceback prints "The above exception was the direct cause…".
- `raise X from None` suppresses the context deliberately, for boundary translation where the inner error is noise — used sparingly, it hides evidence.
- EAFP (`try: open(...)` / `except FileNotFoundError`) has no time-of-check-to-time-of-use race; LBYL (`if os.path.exists(...): open(...)`) lets the file vanish between the two lines.
- At a boundary, translate and chain: catch `OSError`, raise your domain error `from e`, so both layers survive in logs.

```python
def load(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read()
    except OSError as e:
        raise RuntimeError(f"cannot read {path}") from e

try:
    load("/nonexistent/x.txt")
except RuntimeError as e:
    print(type(e.__cause__).__name__)   # FileNotFoundError
```

**Follow-up:** A library wraps every error `from None` "for clean messages". What do you lose in production?

**Detail worth adding:** The provenance. `from None` is right at a user-facing boundary (a CLI message, an API error body) and wrong inside a system, where the chained cause is often the only clue that the disk filled, the permission changed, or the upstream vanished. The rule: chain by default, suppress at the edge, and log with `log.exception()` inside handlers ([[languages/06-python/09-errors-and-exceptions|note 09]]).

**Revise:** [[languages/06-python/09-errors-and-exceptions|Errors and Exceptions]].

</details>

### Circular imports
<!-- q: interview id="b67bc293" level="intermediate" hot="1" -->

Module A imports from B, B imports from A, and Python raises `ImportError`. What actually went wrong, and how do you fix it properly?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Importing A starts executing A; A imports B; B imports A again — but A is only *partially initialised* in `sys.modules`, so any name B needs that A has not defined yet does not exist yet.
- The error is therefore about timing, not syntax: the names the second module wants are defined later in the first module's execution than the import line that needs them.
- The durable fix is structural: extract the shared piece into a third module C that both import, which usually reveals the cycle was two responsibilities pretending to be one.
- `import b` (the module object) instead of `from b import name` defers the name lookup to call time, by which point both modules have finished loading.
- Importing inside the function works but hides the dependency; it is a tourniquet, not a design.

```python
# a.py                        # b.py — broken: runs while a is half-built
from b import y              from a import x   # x not defined yet → ImportError
x = 1
y = 2
```

**Follow-up:** Both quick fixes (`import module`, lazy import) make the error vanish. Why might you still refactor?

**Detail worth adding:** Because a cycle usually means the modules depend on each other's *implementations* rather than on a stable shared contract — every future change has to be made in two places at once, and mocking either side becomes painful. The third-module extraction is the only fix that changes that; the other two change when the failure surfaces ([[languages/06-python/10-modules-packages-and-imports|note 10]]).

**Revise:** [[languages/06-python/10-modules-packages-and-imports|Modules, Packages and Imports]].

</details>

### Regular expressions: `fullmatch` and catastrophic backtracking
<!-- q: interview id="53fbacf1" level="advanced" hot="1" -->

`re.match` returned a match for `"2024-10-10x"` against a date pattern. And a colleague's pattern hangs on one input. Explain both.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `re.match` anchors at the start of the string only — it never promised the whole string matched. `fullmatch` is the "does this *is* a date" test; `search` is the "contains a date anywhere" test.
- Nested quantifiers like `(a+)+$` can partition a failing input exponentially many ways, so each extra character roughly doubles the work — measured here at about $0.015$s for $n=18$ and $0.20$s for $n=22$, same doubling shape.
- The worst case is the *almost*-matching input — failure at the very end, after every partition has been tried. A clean early failure is fast.
- Defences: atomic groups and possessive quantifiers (3.11+: `(?>a+)`, `a++` forbid giving characters back), a pattern that cannot nest, or a linear-time engine (`re2`, the `regex` module) behind a timeout.
- Compiling once (`re.compile` at import) matters under repeated use; and never build a pattern by string-formatting untrusted input into it.

```python
import re, time

date = re.compile(r"\d{4}-\d{2}-\d{2}")
print(bool(date.match("2024-10-10x")))       # True — prefix only
print(bool(date.fullmatch("2024-10-10x")))   # False — whole string

bad = re.compile(r"(a+)+$")
for n in (18, 22):
    start = time.perf_counter()
    bad.match("a" * n + "b")
    print(n, f"{time.perf_counter() - start:.3f}s")   # roughly doubles per step
```

**Follow-up:** The pattern is fixed, so it cannot hang. Is the input now safe?

**Detail worth adding:** No — a fixed pattern removes *this* blow-up, but regular-expression denial of service is a class: any user-controlled pattern or input length is the surface, and the blast radius is whoever compiles and runs it. Defence in depth is a bounded input length, a timeout around matching, and a linear engine where patterns are untrusted ([[languages/06-python/16-regular-expressions|note 16]]).

**Revise:** [[languages/06-python/16-regular-expressions|Regular Expressions]].

</details>

### Atomic writes and encoding
<!-- q: interview id="90b23bcc" level="intermediate" hot="1" -->

A crash halfway through writing a report leaves an empty file. How do you write so that never happens, and why does the encoding line matter?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- `open(path, "w")` truncates the file at open — before a single byte is written — so a crash after open destroys the previous good contents immediately.
- The atomic pattern: write to a temp file *in the same folder*, flush and `os.fsync`, then `os.replace` over the destination in one step; readers see the old file or the new one, never half of either.
- Same folder matters: rename across filesystems is copy-then-delete, not atomic.
- Always pass `encoding="utf-8"` explicitly: the default is platform-dependent (locale-preferred encoding), so code works on the developer's machine and corrupts text in production.
- On failure, remove the temp file in a `finally`/cleanup path, or crashed runs litter the folder with `.tmp` files.

```python
import os, tempfile
from pathlib import Path

def write_atomic(path: Path, text: str) -> None:
    tmp_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent,
            prefix=path.name + ".", suffix=".tmp", delete=False,
        ) as tmp:
            tmp_name = tmp.name
            tmp.write(text)
            tmp.flush()
            os.fsync(tmp.fileno())
        os.replace(tmp_name, path)
        tmp_name = None
    finally:
        if tmp_name is not None:
            Path(tmp_name).unlink(missing_ok=True)
```

**Follow-up:** `os.replace` succeeded. Is the new content guaranteed durable after a power cut?

**Detail worth adding:** Not quite — durability needs the directory entry fsynced too on some filesystems (`os.open` the folder and `os.fsync` it), and `fsync` itself is a report of intention to the OS, not a physics guarantee on failing storage. The honest claim is narrower and still valuable: no crash *in your process* can leave a torn file, which is the failure that actually happens ([[languages/06-python/15-files-and-io|note 15]]).

**Revise:** [[languages/06-python/15-files-and-io|Files and I/O]].

</details>

## Related
<!-- bite: cd61b12a-74f2-4cba-9ff8-cb6b890fd48d -->
- [[languages/06-python/index|the Python course]]
- [[languages/06-python/18-practice-exercises|practice exercises]] — reproduce every gotcha above
- [[backend/frameworks/index|Choosing a Python framework]] — the framework round
- [[languages/01-java/interview/index|Java interview prep]] — the contrast

*Source: [reference] — assembled Aug 2026; measurements from the course's own exercises.*
