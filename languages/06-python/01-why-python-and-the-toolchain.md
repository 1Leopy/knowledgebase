---
id: 784faf07-eef7-4eaa-b5f5-615ebf4c6ea4
---

# Why Python, and the Toolchain

**Python is a programming language that trades machine time for programmer time, spending computer speed to save your time writing, reading and changing code.**

## Before you start
<!-- bite: c3870112-4932-45ff-bc81-b21a6e2e1525 -->

You should be able to open a terminal, make a folder and run a command in it. If this is your first programming language, start with [[programming-fundamentals/index|programming fundamentals]] and come back here. No Python is assumed yet: step 1 checks what your machine already has.

After this lesson you will be able to:

1. Explain the programmer-time trade, and why the numeric libraries make "Python is slow" mostly irrelevant.
2. Create a virtual environment for a project, install packages inside it, and leave it cleanly.
3. Record your Python version, and say which features each version brought.
4. Declare acceptable dependency ranges in `pyproject.toml`, and explain what a lockfile records instead.

## What Python is
<!-- bite: 45780830-bf08-43e5-8298-8eb341916de1 -->

Rust and [[languages/03-rust/index|Rust]] and [[languages/01-java/index|Java]] refuse whole classes of mistakes before your program runs. What if a language made the opposite trade on purpose? Python is one of the slowest mainstream languages at raw execution and one of the fastest to write, read and change, and every design decision follows from that trade — so does every complaint about it.

**Where it wins:** data and ML (an ecosystem nothing else comes close to), scripting and automation, glue between systems, backends where I/O dominates, scientific computing, and anything where the bottleneck is understanding the problem rather than executing the solution.

**Where it doesn't:** CPU-bound work in pure Python, hard latency requirements, memory-constrained environments, mobile, and — honestly — large codebases without type hints and discipline, because a dynamic language lets errors reach runtime that Rust or Java would refuse to compile.

## What Python is: the steering language
<!-- bite: f202291a-7043-4d4d-93e7-b648d18f325f -->

**The tell that this is a real trade, not a weakness:** NumPy, pandas and PyTorch are Python interfaces over C, C++, Fortran and CUDA. Python is the *steering* language; the numeric work happens in compiled code → [[languages/06-python/14-performance-and-the-runtime|note 14]]. Used that way, "Python is slow" is close to irrelevant.

## Think of it like this
<!-- bite: 10522a59-f61f-407b-a57a-1af5d0ebbfde -->

Think of Python as a brilliant apprentice with slow hands. You explain the job in plain words, change your mind halfway through, and the apprentice adjusts at once — but every single movement takes a little longer than a trained machine would take.

**Where the analogy stops working.** An apprentice tires and improvises; Python does exactly the same slow steps every time, at machine precision. And the heavy lifting is often not the apprentice's at all: for numbers, Python steers compiled libraries and takes the credit for the steering.

## Where we stopped
<!-- bite: fee20ce1-9360-4082-a721-f591fc349894 -->

No Python project exists on your machine yet. By the end of this lesson a folder called `python-course/` will stand holding a virtual environment, a `pyproject.toml` declaring ranges, and one runnable script — the folder every later lesson in this subject adds its experiments to.

## Terms used in this lesson
<!-- bite: 0b988636-8d5f-41b6-a802-183899915735 -->

1. **CPython**: The reference implementation of Python, written in C. When people say "Python", they almost always mean CPython.
2. **Bytecode**: The compact instructions CPython compiles your source into before running it on its stack machine.
3. **Virtual environment**: A folder holding its own interpreter link and its own `site-packages`, so installs for one project cannot break another.
4. **site-packages**: The folder inside an environment (or the system install) where third-party packages are placed.
5. **pip**: Python's built-in package installer. Inside an activated environment it installs into that environment only.
6. **pyproject.toml and lockfile**: `pyproject.toml` declares the *ranges* of versions you accept; a lockfile records the *exact* versions resolved, transitively, with hashes.
7. **REPL**: The read-eval-print loop behind the interactive `>>>` prompt, where each line you type runs at once.

## Step 1: Check Python and record its version
<!-- bite: 710bd98e-a75e-4d2f-bcfa-32b68466b788 -->

Run both commands in your terminal:

```bash
python3 --version
python3 -c "import sys; print(sys.executable)"
```

On the machine this lesson was written and checked on, the first command prints `Python 3.14.10`. Yours will print your own version — record that line in your head or a note, and do not pin your project to the author's version. The second command prints the interpreter's path, which step 2 changes on purpose.

**Done when** `python3 --version` prints a version number and you can say which interpreter it came from.

## Step 2: Create the folder and the virtual environment
<!-- bite: 08e0b7c3-563c-4c49-a7e2-09ba9bccfd44 -->

By default `pip install` puts packages in a **single system-wide location**. Two projects needing different versions of the same library therefore conflict, and the second install silently breaks the first. A **virtual environment** fixes this: a directory containing its own interpreter link and its own `site-packages`. Activate it and `python` and `pip` resolve to that directory instead of the system.

```bash
mkdir python-course && cd python-course
python3 -m venv .venv          # create it (a .venv/ directory appears)
source .venv/bin/activate      # macOS/Linux — prompt changes to show it
# Windows instead: .venv\Scripts\activate
pip install requests
deactivate                     # leave
```

**Done when** the folder exists, `.venv/` stands inside it, and activating it changes your prompt and makes `python3 -c "import sys; print(sys.executable)"` print a path inside `.venv`.

## Step 3: Install packages inside the environment, never the system
<!-- bite: 9d00f81b-00ad-450d-94e0-6e67b8137172 -->

**This is where beginners lose days**, so the rules are worth stating plainly:

- **One venv per project.** Always. There is no project small enough to skip it.
- **Never `sudo pip install`.** You're modifying the interpreter your OS depends on. On some distributions this genuinely breaks system tooling.
- **`.venv/` goes in `.gitignore`.** It's build output, not source.
- **The lockfile is what's shared**, not the environment. A teammate (or you, next month) rebuilds the environment from the declared ranges and the recorded exact versions.

**Done when** every install you run happens with an environment active, and `.venv` is named in a `.gitignore` beside it.

## Step 4: Declare ranges in pyproject.toml, record exact versions in a lockfile
<!-- bite: 3ad0d818-272f-45e9-a78d-4f9de43101fd -->

**`pyproject.toml` is the modern, standardised project file** (PEP 518/621), and it replaced the `setup.py`/`setup.cfg`/`requirements.txt` sprawl:

```toml
[project]
name = "my-project"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = ["requests>=2.31", "pydantic>=2.0"]

[project.optional-dependencies]
dev = ["pytest", "ruff", "mypy"]
```

**The distinction that matters and gets missed:** `pyproject.toml` declares *ranges you accept*; a **lockfile** records *exact versions you resolved*, transitively, with hashes. An application wants both — the lockfile is what makes a deploy reproducible. A library ships only the ranges, because pinning a library's dependencies makes it unusable alongside anything else.

**Done when** your `python-course/pyproject.toml` declares ranges (never exact pins for a library), and you can say in one sentence what the lockfile adds.

## Step 5: The implementations you will meet
<!-- bite: 337068f5-8302-4e83-b04c-d4aeb9f4b142 -->

**CPython** is the reference implementation and what you almost certainly have. Written in C, it compiles source to bytecode and runs it on a stack machine. Others worth knowing exist: **PyPy** (a JIT, often several times faster on pure-Python workloads), **MicroPython** (microcontrollers → [[hardware/index|hardware]]), and **Jython**/**IronPython** (JVM/.NET, largely historical).

**Done when** you know which implementation your `python3 --version` line came from, and what PyPy would change.

## Step 6: Versions, and what each one brought
<!-- bite: 2942019d-7db9-4aa3-9759-7d6a585271ac -->

Python 2 is dead — if you meet it, it's a migration job, not a choice. Within Python 3, versions matter more than beginners expect because each release brings real syntax and real performance:

| Version | Brought |
|---|---|
| 3.6 | f-strings — the single nicest quality-of-life change |
| 3.8 | the walrus operator `:=`, positional-only params |
| 3.10 | **structural pattern matching** (`match`), better error messages |
| 3.11 | **~25% faster** across the board, exception groups |
| 3.12 | cleaner generic syntax, per-interpreter GIL groundwork |
| 3.13 | **experimental free-threaded build (no GIL)** and a basic JIT |

**Target the oldest version you must support, and know what you're giving up.** → [[languages/06-python/12-concurrency-and-the-gil|note 12]] on why the free-threaded build matters more than it sounds.

**Done when** you can name the version that brought `match`, the walrus operator, and f-strings — and the oldest version your own project targets.

## Step 7: The packaging tools and when to reach for each
<!-- bite: 6780a281-b3b4-4315-8087-47341cc3997c -->

Python's packaging story is genuinely worse than Go's or Rust's, for a historical reason: `pip` and `setuptools` predate the modern consensus, and everything since has been additive rather than replacing.

| Tool | What it is | Use it when |
|---|---|---|
| **pip** + **venv** | The built-in baseline | Always available, zero setup |
| **uv** | Rust-written pip/venv replacement | **The current recommendation** — 10–100× faster, resolves and locks properly |
| **Poetry** | Dependency management + packaging | Established, good lockfiles, slower |
| **conda** | Package *and* environment manager, non-Python deps too | Scientific stacks with C/CUDA/Fortran dependencies |
| **pipx** | Installs CLI tools in isolated envs | Anything you run as a command, not import |

**Done when** you can pick a tool from the table for three cases: a plain script, a scientific stack with compiled libraries, and a command-line tool you run but never import.

## Step 8: The REPL, your second way to run code
<!-- bite: b7b2f1e1-5533-4439-b907-851af327ee60 -->

Python's interactive prompt is a genuine part of the workflow, not a toy:

```text
>>> import pathlib
>>> pathlib.Path(".").glob("*.md")
<generator object ...>          # ← tells you it's lazy, before you're confused later
>>> help(str.split)
```

`python3 -i script.py` runs a script and **drops you into a REPL with its state still loaded** — frequently faster than adding print statements. → [[programming-fundamentals/03-where-code-gets-written|where code gets written]].

**Done when** you have run `python3` bare, typed one expression at `>>>`, and stepped out with `exit()`.

## Step 9: The philosophy, and where it bends
<!-- bite: 797f00af-f5fb-4cc8-8037-ee3deefa2f55 -->

`import this` prints the Zen of Python. The lines that actually shape the language:

- *Explicit is better than implicit* — why there's no `this`, and `self` is a real parameter
- *There should be one — and preferably only one — obvious way to do it* — the deliberate contrast with Perl and, increasingly, an aspiration rather than a description
- *Readability counts* — why significant indentation is enforced and not merely conventional

The word for code that follows the community's grain is **Pythonic**, and it's a real standard: a loop over `range(len(items))` is *correct* and will be flagged in review, because `enumerate` exists. Most of this course is about which idioms those are.

**Done when** you have run `python3 -c "import this"` once and can explain why `self` is written out in every method.

## Worked example 1: hello through the environment
<!-- bite: 5c65994c-56d3-4b40-809e-7121a5af3bf6 -->

Save this whole block as `hello.py` in `python-course/`, activate `.venv`, and run `python3 hello.py`:

```python
import sys

inside = ".venv" in sys.executable
print("hello through the environment")
print("inside a virtual environment:", inside)
print("executable:", sys.executable)
```

What you should see: the greeting, then `inside a virtual environment: True` while `.venv` is active (and `False` if you run it after `deactivate` — try both), then your interpreter's path ending in `.venv/bin/python3` on macOS/Linux. The path is your machine's own; what matters is that it moved when you activated.

## Worked example 2: two projects, two versions
<!-- bite: ace0e4b1-6f4a-4ecd-916f-26770b213d39 -->

This program builds two throwaway environments in a temporary folder with the standard library's `venv` module, asks each environment's own interpreter where it lives, and deletes both afterwards. Save it as `two_projects.py` *outside* `python-course/` (it cleans up after itself) and run `python3 two_projects.py`:

```python
import subprocess
import sys
import tempfile
import venv
from pathlib import Path


def probe(env_dir):
    venv.create(env_dir, with_pip=False)
    python = Path(env_dir) / ("Scripts" if sys.platform == "win32" else "bin") / "python"
    out = subprocess.run([str(python), "-c", "import sys; print(sys.prefix)"],
                         capture_output=True, text=True, check=True)
    return out.stdout.strip()


with tempfile.TemporaryDirectory() as tmp:
    a = probe(Path(tmp) / "project-a")
    b = probe(Path(tmp) / "project-b")
    assert a != b
    assert sys.prefix not in (a, b)
    print("project A prefix:", a)
    print("project B prefix:", b)
    print("system prefix untouched:", sys.prefix)

print("two environments: all assertions passed")
```

## Worked example 2: two projects, two versions: what it proves
<!-- bite: ed3ee8a3-4d3f-4c89-8add-f2cad2cc4712 -->

Each environment gets its own prefix, and neither is the system prefix — that is the whole isolation claim, observed rather than asserted. Installing two different versions of one library into the two environments is then just two ordinary `pip install` commands, one per activated environment; neither can see the other's `site-packages`.

## Seeing the two projects
<!-- bite: 4d3da781-3a3f-4a2f-81a7-a98280fe17ed -->

The two versions, side by side: each project holds its own copy, the system copy is never written to.

![Two projects holding two versions of one library in two separate virtual environments while the system site-packages keeps its own copy untouched, with activating one environment making python and pip resolve inside it and leaving the other project alone](images/py-venv-isolation.svg)

## Worked example 3: one obvious way, with enumerate
<!-- bite: 8fe5b521-0ed1-4073-8bb6-c6a7ecfdca14 -->

Save as `enumerate_check.py` in `python-course/` and run it with the environment active. The two ways below must print identical lines — that is what "Pythonic" means in practice:

```python
items = ["jollof", "suya", "chin-chin"]

by_range = [f"{i}: {item}" for i, item in enumerate(items)]
by_index = [f"{i}: {items[i]}" for i in range(len(items))]

assert by_range == by_index
for line in by_range:
    print(line)
```

**Done when** it prints the three numbered lines and `enumerate` is the version you reach for next time.

## The Python in this lesson
<!-- bite: 9fcb6f5a-f537-4dcb-abfb-c992cf291768 -->

1. **`python3 -m venv .venv`**: The standard-library way to create an environment. The module behind the command is `venv`, the same one worked example 2 calls.
2. **`sys.executable` and `sys.prefix`**: The interpreter path and its home prefix. Comparing them inside and outside an environment is how every check in this lesson knows where it ran.
3. **`import this`**: Prints the Zen of Python. A party trick with a purpose: the lines quoted in step 9 really do state design rules.
4. **`enumerate(items)`**: Yields `(position, item)` pairs. It replaces `range(len(items))` with the position written once, beside its item.

## Common pitfalls and traps
<!-- bite: d5ac0f38-5688-42ad-b344-35da5e2d84d8 -->

1. **`sudo pip install`.** You are modifying the interpreter your operating system depends on; on some distributions this breaks system tooling outright. Install inside an environment instead.
2. **Skipping the venv because the project is small.** The conflict arrives with the second project, not the first — and by then the first project's environment is the system one.
3. **Committing `.venv/`.** It is build output holding absolute paths to your machine. Share the lockfile and the declared ranges, and let each machine rebuild its own environment.
4. **Pinning exact versions in a library's `pyproject.toml`.** Ranges keep the library usable alongside everything else; exact versions belong in an application's lockfile.
5. **Assuming the newest syntax runs everywhere.** `match`, the walrus operator and f-strings each arrived in a specific version (step 6). Target the oldest version you must support, deliberately.
6. **Treating the REPL as a toy.** `python3 -i script.py` keeps a script's state loaded for probing; teams that skip it add print statements they then have to remove.

## Check your understanding
<!-- bite: fe745252-4070-479c-a97b-8c3d6655a258 -->

Try each one before you open the answer.

1. <!-- q: mcq id="558fba34" -->
   What does Python trade, and what does it buy with the trade?

   - [ ] Machine time, spent to save programmer time writing and changing code
   - [ ] Programmer time, spent to save machine time on every run
   - [ ] Safety, spent to buy raw speed

   <details><summary>Answer</summary>

   Machine time for programmer time. Python is slow at raw execution and fast to write, read and change — and the numeric libraries then do the heavy work in compiled code, which is why "Python is slow" is close to irrelevant there.

   </details>

2. <!-- q: exact id="d4cd7fdc" answer="3.10" -->
   Structural pattern matching (`match`) arrived in which Python version?

   <details><summary>Answer</summary>

   $3.10$ — the same release that brought better error messages. The walrus operator was earlier, in $3.8$.

   </details>

3. <!-- q: gap id="33f75e7f" answers="virtual environment" -->
   A folder holding its own interpreter link and its own site-packages, so one project's installs cannot break another's, is a ___.

   <details><summary>Answer</summary>

   A virtual environment. Activate it and `python` and `pip` resolve inside that folder instead of the system install.

   </details>

4. <!-- q: mcq id="1f3185b0" -->
   Why is `sudo pip install` a trap?

   - [x] It modifies the interpreter the operating system depends on, and can break system tooling
   - [ ] It installs into your current project only
   - [ ] It is slower than a plain install

   <details><summary>Answer</summary>

   The system interpreter is shared infrastructure. Writing into it with elevated rights risks the tools your OS itself runs, which is why installs belong inside an environment.

   </details>

5. <!-- q: open id="4e9f54f8" -->
   An application and a library sit side by side. What does each put in its `pyproject.toml`, and what does the application's lockfile add?

   <details><summary>Answer</summary>

   Both declare ranges they accept in `pyproject.toml`. The application also keeps a lockfile recording the exact versions resolved, transitively, with hashes — that is what makes a deploy reproducible. The library ships only the ranges, because pinning its dependencies would make it unusable alongside anything else.

   </details>

6. <!-- q: exact id="8f7e022d" answer="10-100" accept="10–100|10 to 100" -->
   uv is described as how many times faster than pip at resolving and locking?

   <details><summary>Answer</summary>

   $10$–$100$ times — the current recommendation in step 7's table, a Rust-written replacement that resolves and locks properly.

   </details>

## Check your understanding: worked problems
<!-- bite: 2e74b48e-01f5-4117-a1a0-7355925a997b -->

1. <!-- q: exact id="89084dca" answer="1" -->
   Two projects need two different versions of one library, and each has its own virtual environment. Into how many system site-packages locations does an install in project A write?

   <details><summary>Answer</summary>

   $0$ — project A's install writes only into A's own `site-packages`. The system location is never touched, which is the isolation worked example 2 observed.

   </details>

2. <!-- q: mcq id="8d43509d" -->
   Your `pyproject.toml` declares `requires-python = ">=3.11"`. A teammate runs Python $3.10$. What happens?

   - [ ] Nothing; the line is only documentation
   - [x] Their environment refuses the project until they use $3.11$ or newer
   - [ ] Python silently runs it as $3.11$

   <details><summary>Answer</summary>

   Refused. The range is a promise the tooling enforces: $3.10$ is below the declared floor, so the project cannot be installed for that interpreter.

   </details>

3. <!-- q: exact id="209b21d8" answer="3.8" -->
   The walrus operator `:=` and positional-only parameters arrived together in which version?

   <details><summary>Answer</summary>

   $3.8$ — with f-strings' debugging shorthand following in the same release, and structural pattern matching two releases later.

   </details>

4. <!-- q: open id="7f14c76b" -->
   A script prints inside an activated environment `inside a virtual environment: True` in worked example 1, then `False` after `deactivate`. Predict what `sys.executable` prints in the second run, and explain the change in one line.

   <details><summary>Answer</summary>

   The system interpreter's path (no `.venv` in it). `deactivate` removes the environment's folder from the front of your command search path, so `python3` resolves to the system install again.

   </details>

## Practice — independent task
<!-- bite: 4dd47994-2121-4384-bc4d-d56815b9af07 -->

In your own `python-course/` folder:

1. Create the environment, activate it, and install one real package from PyPI that you have a use for.
2. Write `pyproject.toml` yourself next to it: a project name of your choosing, your recorded Python version as the floor, that package's name as a *range* (for example `>=` a version you know exists), and a `dev` group holding `pytest` and `ruff`.
3. Run `hello.py` and `enumerate_check.py` inside the environment, then once more after `deactivate`, and note which line of `hello.py`'s output changed.

**Done when** the environment exists with the package installed inside it, `pyproject.toml` declares ranges with no exact pins, both scripts run cleanly while activated, and the system Python still prints its own version when you run it outside.

## Your project so far
<!-- bite: 17d0ff08-a6e9-4e89-b008-b4d4d98fd893 -->

```text
python-course/
├── .venv/                 ← this project's own interpreter link and site-packages; never shared
├── .gitignore             ← names .venv, because the environment is build output
├── pyproject.toml         ← declared ranges: the floor version and the packages accepted
├── hello.py               ← worked example 1: reports the interpreter it ran on
└── enumerate_check.py     ← worked example 3: range-with-index against enumerate
```

The lockfile, once your tools generate one, joins `pyproject.toml` here: ranges you accept beside exact versions you resolved.

## Tradeoffs, limits and extensions
<!-- bite: d7ed11a9-ac8e-44a3-a97d-24c1fa4abc09 -->

pip plus venv is the baseline that always works; uv is the current recommendation for speed and proper locking, Poetry trades speed for established lockfiles, conda earns its place only when non-Python dependencies (C, CUDA, Fortran) enter, and pipx isolates tools you run as commands rather than import. PyPy's JIT is several times faster on pure-Python work but is not the reference implementation, MicroPython targets microcontrollers, and Jython/IronPython are largely historical — the free-threaded build and the runtime itself get their own treatment in [[languages/06-python/12-concurrency-and-the-gil|note 12]] and [[languages/06-python/14-performance-and-the-runtime|note 14]].

## Before moving on
<!-- bite: f4ad7303-34ee-4ce7-84e1-a836e4e088ce -->

`python-course/` stands with an environment, declared ranges and two scripts that know which interpreter ran them, and you can say why the installs live apart. The language itself is next, and its first surprise is waiting in the model underneath everything: what a name actually is.

**Next:** [[languages/06-python/02-the-data-model|02 — The Data Model]]. Names bind to objects; that one sentence explains aliasing, copying, and the most famous gotcha in the language.

## Related
<!-- bite: a8a07670-b38c-4252-b47b-f9b4b323e6d4 -->
- [[languages/06-python/02-the-data-model|the data model]] — the idea everything else follows from
- [[languages/06-python/13-testing-and-tooling|testing and tooling]] — ruff, mypy, pytest
- [[languages/06-python/14-performance-and-the-runtime|performance]] — what CPython is actually doing
- [[programming-fundamentals/index|programming fundamentals]] — if this is your first language
- [[machine-learning/02-python-and-data-tools/index|Python for data]] — the numeric stack, elsewhere in this vault

## About this lesson
<!-- bite: 68ad8f7a-3bc1-4d8d-b5f6-2fa6d62b4e2a -->

- **Run-verified:** every complete program printed here was run with this machine's `python3` (version recorded in step 1) using only the standard library — `hello.py`, `two_projects.py` (both throwaway environments created, probed and deleted for real), and `enumerate_check.py`. The `pip install requests` line and the REPL transcript are commands for your terminal, labelled as such.
- **Level:** Beginner. What Python is for, what it's bad at, and the environment/packaging story that causes more pain than the language does.

*Source: [reference] — from the official docs, PEPs, and the packaging ecosystem's own guidance.*
