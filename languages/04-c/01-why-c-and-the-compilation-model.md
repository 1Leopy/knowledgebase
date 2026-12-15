---
id: 5740ec99-06fc-4e62-9703-b22937875458
---

# Why C, and the Compilation Model

**The C compilation model turns source text into a runnable program in four stages: preprocess, compile, assemble, link.**

## Before you start
<!-- bite: 14365e4e-06ac-4859-9d63-d6c32c6e5dcc -->

You need [[languages/04-c/00-introduction|Introduction to C]] read, and you should already be able to open a terminal, change directory and run a command there. Nothing else is assumed: this is the first lesson that writes code.

After this lesson you will be able to:

1. Name the four compilation stages in order, and say what file each stage leaves behind.
2. Stop the build after preprocessing, compiling and assembling, and read each output.
3. Tell a compiler error from a linker error by the wording, and know where to look for each.
4. Build and run the first version of the `menu/` programme with a plain `gcc` command.

Two honest notes before the commands. First, check your own compiler once and record what it says:

```bash
gcc --version
```

The recording machine for this batch printed `gcc (GCC) 16.2.1 20261029 (Red Hat 16.2.1-3)`. Your version may differ; nothing here pins you to it. Second, the `-std=c17` flag in the commands below is the recorded example choice for this batch, not a pin for your machine. A build system that manages these flags for you belongs to lesson 12 (Build Systems); until then, plain `gcc` invocations are the whole machinery, said plainly rather than hidden.

## What the compilation model is
<!-- bite: 2aac4b5d-0e17-4fc4-8080-63fbf49a883c -->

Lesson 00 said C sits close to the machine. But what actually happens between the text you type in `main.c` and a program the machine can run? That journey is the compilation model: four separate programs, in a fixed order, each turning one file into the next. Preprocess, then compile, then assemble, then link. The order matters because each stage can only fail in its own ways — and once you can see the stages, an error message names its own stage, which tells you where to look.

This lesson starts the running programme you will carry through lessons 01–05: a small standard-library-only `menu/` programme. It begins as a greeting, and each later lesson changes it: split across files, then given macros, then given properly sized types, then made to walk a bill array with pointers. No build system yet, and no libraries beyond the C standard library.

## Think of it like this
<!-- bite: ce1d7e15-d161-41f0-a531-c11672175ab2 -->

Think of a restaurant kitchen before service. First the prep cook washes, chops and lays out every ingredient the recipe calls for, in order. Then the cook follows the recipe step by step and produces a set of finished parts. Then someone assembles those parts on plates, and only at the pass are the parts from different stations joined into one dish that leaves the kitchen.

**Where the analogy stops working.** A recipe is read by a person who can improvise; each C stage is a program that transforms files mechanically and can be stopped, saved and inspected. And the last stage, linking, is not cooking at all: it is matching names. When one station calls for "the sauce" and another station made the sauce, the linker is the person who checks both stations actually mean the same sauce — and complains when nobody made it.

## Where we stopped
<!-- bite: 7600f180-4251-40e1-9750-0bf50cfc8f73 -->

There is no programme yet. Lesson 00 was orientation only, and no folder, file or compiler has been touched. Step 1 below records your `gcc --version`, makes the `menu/` folder and writes the first `main.c` into it. Every generated file the tour produces — `.i`, `.s`, `.o` and the `menu` binary — is build output, not source; the project tree at the end of this lesson lists only the source you keep.

## Terms used in this lesson
<!-- bite: 64eb0c02-03fd-4135-b710-636d29a1e1ff -->

1. **Compiler**: A program that turns C source text into assembly, checking types and following the language rules on the way. `gcc` is the compiler driver you will type; it runs the stage programs for you.
2. **Preprocessor**: The first stage program. It edits text — pasting included files in, replacing macros, dropping conditional parts — before any compiling happens. It does not read C.
3. **Assembly**: The low-level, machine-shaped text a compiler emits in stage 2, one instruction per line, for a specific processor family.
4. **Object file**: Machine code for one translation unit, with its symbols still unresolved: names it defines are marked defined, names it needs from elsewhere are marked undefined. The extension is `.o`.
5. **Linker**: The last stage program. It takes one or more object files and libraries, matches every undefined symbol to a definition, and writes the runnable program.
## Terms used in this lesson: continued
<!-- bite: cd645302-e466-4ab9-9226-7b959b9f910f -->

6. **Symbol**: A name the stages pass between files: a function or variable a file defines, or one it needs. Object files record symbols as defined (`T`) or undefined (`U`).
7. **Translation unit**: One `.c` file after preprocessing — the included text pasted in — which is the one piece the compiler works on at a time. Lesson 02 lives inside this idea.
8. **ABI (application binary interface)**: The agreement about how compiled pieces call each other: argument placement, return values, sizes. It is the interface other languages speak when they call C code.

## Why C still matters
<!-- bite: ba6eb7fe-4fb1-4b0e-8d12-187e1a67c635 -->

C is small — the entire language fits in a short book — and it maps almost directly onto how a machine works. That combination made it the substrate everything else got built on.

Concretely, C is still what you're standing on:

- **Every operating system kernel** — Linux, Windows, macOS and every RTOS
- **Every language runtime** — CPython, the JVM's HotSpot, V8, the Go runtime, Ruby, PHP
- **The databases** — SQLite, PostgreSQL, MySQL, Redis

## Why C still matters: infrastructure and the shared language
<!-- bite: 79ce2b61-596b-4b43-abeb-504f0512f941 -->

- **The infrastructure** — nginx, OpenSSL, curl, git, ffmpeg, SQLite again
- **Embedded and firmware**, near-universally → [[hardware/index|hardware/]]
- **The ABI everything speaks.** When Rust, Python, or Java calls into another language, it speaks C's calling convention. C is the lingua franca of FFI — which is why [[languages/03-rust/15-unsafe-and-ffi|Rust's FFI note]] is entirely about C compatibility.

So even if you never ship C, you read it: to understand a kernel bug, to debug a library, to know what your runtime is doing.

## What you're signing up for
<!-- bite: 37e61b4b-51ea-4d9a-ade3-e30004e49626 -->

The honest framing, especially having just done [[languages/03-rust/index|Rust]]:

C gives you **no safety at all**. No bounds checking, no ownership, no lifetimes, no type safety across a `void*`, no null protection, no automatic memory management, no exceptions, no destructors, no strings, no collections, no modules, no namespaces.

There is **you**, and there is what the machine does.

## What you're signing up for: the attitude
<!-- bite: 1501aa81-cfcc-486c-bacb-e135bba88415 -->

That's why **~70% of serious security vulnerabilities in large C/C++ codebases are memory-safety bugs** — the figure Microsoft and Google both publish. Not because C programmers are careless, but because the language provides no mechanism to be careful *with*, and humans do not maintain perfect vigilance across a million lines. → [[cybersecurity/06-attacks-and-threats/04-password-malware-and-exploits|Exploits]]

The correct attitude: **learn C to understand the machine and read the world's infrastructure. Reach for it for new projects only when you genuinely need it** — embedded targets with no Rust toolchain, existing C codebases, or a stable ABI boundary.

## The compilation pipeline
<!-- bite: 8ae5ac72-eeae-4766-8996-b995af2bda24 -->

C compilation is four distinct stages. Knowing them is what makes linker errors readable instead of terrifying.

1. **Preprocess** (`gcc -E`) — text substitution: `#include` pastes files in, `#define` replaces macros, `#if` drops parts. Output: `main.i`, still C text, but expanded.
2. **Compile** (`gcc -S`) — parse the expanded text, type-check it, optimise, and emit assembly. Output: `main.s`.
3. **Assemble** (`gcc -c`) — assembly text becomes machine code. Output: `main.o`, an object file with unresolved symbols.
4. **Link** (`gcc`) — resolve symbols across all the object files and libraries. Output: the runnable `menu`.

## Seeing the compilation pipeline
<!-- bite: d910e027-94d2-42f3-8602-7306c0f9a841 -->

The four stages as one picture: your `main.c` at the top, each `gcc` flag that stops after its stage, and the file that stage leaves behind.

![The compilation pipeline stages for the menu programme: source main c is preprocessed with gcc dash E into main i, compiled with gcc dash S into assembly main s, assembled with gcc dash c into the object file main o, and linked into the runnable menu binary](images/c-compilation-pipeline.svg)

The picture is a model of the stage order and flags; the file contents in worked example 1 are measured from real runs on the recording machine.

## The compilation pipeline: stop at each stage
<!-- bite: 7f2c87ec-68dc-4522-a9bd-b49fcaf77071 -->

You can stop at any stage and look:

```bash
gcc -E main.c -o main.i     # preprocess only — see what #include actually pasted in
gcc -S main.c -o main.s     # stop after compiling — read the assembly
gcc -c main.c -o main.o     # stop after assembling — one object file
gcc main.o -o menu          # link
gcc main.c -o menu          # all four stages in one invocation
```

`gcc -E` on a file that includes `<stdio.h>` is worth running once, just to see that `#include` is *literally pasting a file in*. It explains a lot of C's design.

## Why stages 3 and 4 are separate
<!-- bite: f8b49669-8158-4520-bed2-45914fe26f01 -->

Each `.c` file compiles **independently** into a `.o`. The compiler sees one file and nothing else — this is the **translation unit**, and it's the single most important concept in the next note.

Separate compilation is why:

- Changing one `.c` file only recompiles that file
- The compiler can't check calls across files (it hasn't seen the other file) — **headers exist to fix this**
- Linker errors are a different species from compiler errors

## Why stages 3 and 4 are separate: reading the species
<!-- bite: 58b78d87-ce83-4a6a-b02f-70bc8ae253f2 -->

```text
undefined reference to 'jollof_rate'   ← LINKER: declared, but nobody defined it
        or it was not on the link command
multiple definition of 'square'        ← LINKER: two translation units both defined it
implicit declaration of function       ← COMPILER (gcc 16, -std=c17): you called a
                                          function without declaring it. Missing #include
```

Reading which stage failed tells you where to look. A compiler error is in your code; a linker error is in your build.

**Done when** you can look at the three messages above and name the stage — and therefore the fix location — for each one.

## Step 1: record the compiler, make the folder
<!-- bite: 1c457d30-81cb-45c7-b1d7-35756df3cb24 -->

From wherever you keep your work:

```bash
gcc --version
mkdir -p menu
cd menu
```

Write down the version line in a note beside the folder. On the recording machine it was `gcc (GCC) 16.2.1 20261029 (Red Hat 16.2.1-3)`; yours may differ, and that is fine — you are recording your machine's answer, not matching a pin.

**Done when** `gcc --version` has run, its first line is written down, and you are standing in an empty `menu/` folder.

## Hello, world
<!-- bite: dbe35972-c4dd-45c0-9e6f-7db536937ac2 -->

This is the whole first version of the running programme. Save it as `menu/main.c`:

```c
#include <stdio.h>

int main(void) {
    printf("Mama Put menu\n");
    printf("jollof: 3000 cents\n");
    return 0;
}
```

## Hello, world: reading the lines
<!-- bite: 9cce216b-3e5d-48a1-bfd6-b385c9688313 -->

- **`#include <stdio.h>`** — a preprocessor directive that pastes the file in. `<>` searches system paths, `""` searches your project first.
- **`int main(void)`** — `void` explicitly means "no parameters". Bare `main()` means "unspecified parameters", which is different and worse. Use `int main(void)` or `int main(int argc, char **argv)`.
- **`return 0`** — 0 is success. Non-zero is failure, and that's what a shell's `$?` and `&&` read → [[devops/01-linux/12-bash-scripting|Bash Scripting]]
- **`\n` matters.** `stdout` is line-buffered to a terminal; without a newline your output may not appear when you expect.

**Done when** `main.c` matches the listing above, character for character in the two `printf` lines.

## Step 2: build all four stages in one command
<!-- bite: da649fff-f71e-4730-b6f3-e19ed5388c55 -->

Still inside `menu/`, build and run:

```bash
gcc -std=c17 -Wall -Wextra main.c -o menu && ./menu
```

```text
Mama Put menu
jollof: 3000 cents
```

No warnings, and the programme printed its two lines. `gcc` ran all four stages internally: preprocessed, compiled, assembled and linked, then your shell ran the result. The `-std=c17` here is this batch's recorded example choice (see Before you start), and `-Wall -Wextra` turns the warnings on — the next bite shows why that matters.

**Done when** the command runs with no warnings and the two lines above appear, in that order.

## Compiling properly
<!-- bite: c2d8ee82-0c64-4228-8e2a-d6a24a66b09b -->

```bash
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O2 main.c -o main
```

| Flag | Does |
|---|---|
| `-std=c17` | choose the language standard (`c99`, `c11`, `c17`, `c23`) |
| `-Wall -Wextra` | **turn on warnings — C's defaults are far too quiet** |
| `-Wpedantic` | warn on non-standard extensions |
| `-Werror` | warnings become errors; correct for CI |
| `-g` | debug symbols, for `gdb` |
| `-O0 / -O2 / -O3` | optimisation level; `-O0` for debugging |
| `-fsanitize=address,undefined` | runtime bug detection → [[languages/04-c/13-debugging-and-tooling\|Debugging and Tooling]] |
| `-I dir` | where to look for headers |
| `-L dir -lfoo` | link `libfoo` from `dir` |

## Compiling properly: warnings are the point
<!-- bite: ec56d127-c854-46db-b1cb-6ff7648b64bb -->

> **`-Wall -Wextra` is not optional.** C compiles a shocking amount of broken code silently by default. Most of the classic beginner disasters produce a warning that nobody enabled.

That is not a slogan; lesson 05 quotes real warnings for use-after-free, returning a local's address and reading an uninitialised pointer — each one a bug that compiles silently without the flags. And on sanitizers, one honest recording-machine note: `-fsanitize=address,undefined` was attempted while preparing these lessons and failed to link (`cannot find /usr/lib64/libasan.so.8.0.0` — the runtime libraries are not installed there). So sanitizer demos in this batch are labelled fragments, never quoted as measured output. On a machine with those libraries installed they work as the debugging lesson describes.

## Worked example 1: the four stages, stopped and inspected
<!-- bite: cf2c0c1a-b6f8-4920-a8a3-4a65502450fb -->

Run in `menu/`, on the `main.c` from Step 1. Each command stops one stage later than the last:

```bash
gcc -std=c17 -Wall -Wextra -E main.c -o main.i && wc -l main.i
gcc -std=c17 -Wall -Wextra -S main.c -o main.s
gcc -std=c17 -Wall -Wextra -c main.c -o main.o && nm main.o
gcc main.o -o menu && ./menu
```

## Worked example 1: what each stage left behind
<!-- bite: e716d8b9-361a-4978-a4ac-844463ce8576 -->

One stage at a time, from the recording machine's run (`gcc (GCC) 16.2.1 20261029 (Red Hat 16.2.1-3)`):

- **Preprocess:** `main.i` had **564 lines** for this eight-line source. Its tail shows the paste plainly — a line marker, then your `main` exactly as written:

```text
# 3 "main.c"
int main(void) {
    printf("Mama Put menu\n");
    printf("jollof: 3000 cents\n");
    return 0;
}
```

- **Compile:** `main.s` held the two strings `.LC0` and `.LC1`, a `main:` label, and two calls — to `puts`, not `printf`: the compiler rewrote each `printf` with no format conversions into the equivalent `puts` call. That is the optimiser working, visible because you stopped the pipeline.
## Worked example 1: assemble and link
<!-- bite: 19f35e7d-2a96-4c23-9d8b-1ed646ed756c -->

- **Assemble:** `nm main.o` listed exactly two symbols: `T main` (defined here) and `U puts` (undefined here, to be resolved at link time).
- **Link:** `gcc main.o -o menu` resolved `puts` against the standard library, and `./menu` printed the two greeting lines.

## Worked example 2: a compiler error, missing semicolon
<!-- bite: 52c1d9bf-2bc4-4ea2-8863-91f470724f38 -->

Save as `miss.c` and compile it. This is an **intentional failure** — the diagnostic below is real `gcc` output, trimmed:

```c
#include <stdio.h>
int main(void) {
    printf("Mama Put menu\n")
    return 0;
}
```

```bash
gcc -std=c17 -Wall -Wextra miss.c -o miss
```

```text
miss.c: In function ‘main’:
miss.c:3:30: error: expected ‘;’ before ‘return’
    3 |     printf("Mama Put menu\n")
      |                              ^
```

The error names the compile stage: preprocessing succeeded, the compiler read the expanded text and rejected it. The fix is one character, at the caret.

## Worked example 3: a linker error, missing definition
<!-- bite: 86e4986a-030c-4121-860c-f14a6fe17544 -->

Save as `undef.c`. The declaration is present, so the compiler is satisfied; nobody defines the function. **Intentional failure**, real output trimmed:

```c
#include <stdio.h>
double jollof_rate(void);
int main(void) { printf("%f\n", jollof_rate()); return 0; }
```

```bash
gcc -std=c17 -Wall -Wextra undef.c -o undef
```

```text
/usr/bin/ld.bfd: /tmp/ccXXXXXX.o: in function `main':
undef.c:(.text+0x5): undefined reference to `jollof_rate'
collect2: error: ld returned 1 exit status
```

Note the species difference: no compiler error at all. The failure is at link time, in the build — either the definition was never written, or its object file was not on the link command. Lesson 02 makes this the normal multi-file case.

## Worked example 4: which standard did I just compile?
<!-- bite: cceca5a9-27f1-41b9-9879-83c797329b7b -->

A complete programme that prints the standard macro. Save as `version_check.c`:

```c
#include <stdio.h>

int main(void) {
    printf("%ld\n", (long)__STDC_VERSION__);
    return 0;
}
```

```bash
for s in c11 c17 c23; do printf '%s ' $s; gcc -std=$s -Wall -Wextra version_check.c -o version_check && ./version_check; done
printf 'default '; gcc -Wall -Wextra version_check.c -o version_check && ./version_check
```

```text
c11 201112
c17 201710
c23 202311
default 202311
```

Each `-std=` choice stamped its own value, and the recording machine's default (no flag) was the C23 value there. That is why the lessons write `-std=c17` explicitly as a recorded example: without it, your compiler's default decides, silently.

## Static vs dynamic linking
<!-- bite: 3e85ee15-1e12-4d2f-ab66-9337a5084c02 -->

```bash
gcc main.c -o menu                    # dynamic by default — links libc at RUN time
gcc -static main.c -o menu            # static — everything baked in, big binary
ldd menu                              # what shared libraries does this need?
```

Dynamic linking means the binary depends on `libc.so` existing on the target machine, at a compatible version. That's the "works on my machine, glibc version mismatch in the container" problem, and it's the reason [[languages/02-go/01-why-go-and-the-toolchain|Go's static binaries]] are considered such a deployment advantage.

## Static vs dynamic linking: what the recording machine showed
<!-- bite: 18744f35-bc11-4fbe-84c2-d937ae08dd38 -->

`ldd menu` on the worked-example binary printed:

```text
linux-vdso.so.1 (0x00007f1e45ce4000)
libc.so.6 => /lib64/libc.so.6 (0x00007f1e45ac9000)
/lib64/ld-linux-x86-64.so.2 (0x00007f1e45ce6000)
```

One real library, `libc.so.6`, resolved at run time. The static attempt, honestly labelled: on the recording machine `gcc -static` **failed to link** — `/usr/bin/ld.bfd: cannot find -lc` — because the static C library is not installed there. So the `-static` command above is a labelled fragment for you to run on a machine that has it, not a run-verified result in this lesson. The addresses in the `ldd` output also vary per run; the library name is the claim.

## The standards
<!-- bite: 593b4dd8-5065-4a24-86c5-5ea8c1f3c5d8 -->

| Standard | Notable |
|---|---|
| **C89/C90** | the old baseline; declarations must precede statements |
| **C99** | `//` comments, declare-anywhere, `stdint.h`, `bool`, VLAs, designated initialisers |
| **C11** | `_Static_assert`, atomics, threads, anonymous structs |
| **C17** | bug fixes only |
| **C23** | `nullptr`, `constexpr`, `typeof`, `#embed`, `bool` as a keyword |

**Default to C11 or C17.** C99 is the floor for anything modern; C89 only for genuinely ancient targets. C23 material in this subject is mentioned, not covered in depth — that thinness is stated where it matters, in the Tradeoffs bite below, rather than dressed up here.

## The C in this lesson
<!-- bite: c1f8000e-6ffc-4dcc-93d8-16a97f5c08f3 -->

1. **The four stages**: preprocess, compile, assemble, link — stoppable with `-E`, `-S`, `-c`, and inspectable as `.i`, `.s`, `.o` files. Knowing the stages is what makes an error message name its own fix location.
2. **Compiler vs linker errors**: a compiler error is in your code (the missing semicolon); a linker error is in your build (the undefined or multiply defined symbol).
3. **Warnings on, always**: `-Wall -Wextra` on every build in this subject. C's defaults would let most of lesson 05's disasters through silently.
4. **Explicit `-std=`**: write the standard choice in the command as a recorded example, and record your own `gcc --version` once. Pinning a version is a build-system decision for lesson 12, not something this lesson imposes.

## Common pitfalls and traps
<!-- bite: a44d741c-03d6-4c46-89dc-5bbef562f0e0 -->

1. **Compiling without `-Wall -Wextra`.** C's defaults are far too quiet; the warning that would have caught the bug was never enabled.
2. **Reading a linker error as a code error.** `undefined reference` means the definition is missing or its object file was not on the link command. Editing the calling code will not fix it.
3. **Editing the calling code for an implicit declaration.** With gcc 16 and `-std=c17` that is a compiler *error* (`implicit declaration of function`), and the fix is a declaration — a header — not a tweak at the call site.
4. **Assuming the compiler's default standard.** The recording machine's default stamped the C23 value; request the standard you mean, as a recorded choice in the command.
5. **Expecting `-static` to just work everywhere.** It needs the static C library installed; where it is absent the link fails at `-lc`, as it did on the recording machine.

## Check your understanding
<!-- bite: 288e9e57-b150-49bd-a3ea-9186ee0cbfbd -->

Try each one before you open the answer.

1. <!-- q: mcq id="ddd4ade3" -->
   What is the correct order of the four compilation stages?

   - [x] preprocess, compile, assemble, link
   - [ ] compile, preprocess, assemble, link
   - [ ] preprocess, assemble, compile, link

   <details><summary>Answer</summary>

   Preprocess, compile, assemble, link. Each stage consumes the file the previous stage produced — which is why stopping after any stage shows you its output.

   </details>

2. <!-- q: exact id="38c8b4cf" answer="-c" -->
   Which `gcc` flag stops the build after assembling, leaving an object file?

   <details><summary>Answer</summary>

   `-c`. It runs preprocess, compile and assemble, then stops before linking.

   </details>

3. <!-- q: gap id="f0cbd156" answers="symbols" -->
   An object file holds machine code together with its ___ still unresolved.

   <details><summary>Answer</summary>

   Symbols. Names the file defines are recorded as defined; names it needs from elsewhere wait for the linker.

   </details>

4. <!-- q: mcq id="a603b9d4" -->
   A build fails with `undefined reference to 'jollof_rate'`. What kind of failure is that?

   - [ ] A preprocessor failure in your source text
   - [x] A linker failure in the build — the definition is missing, or its object file was not on the link command
   - [ ] A successful build whose programme returns non-zero

   <details><summary>Answer</summary>

   Linker. The compiler accepted the call because the declaration was present; only the link stage discovers that nobody defined the function.

   </details>

5. <!-- q: open id="a1ea7812" -->
   Why do these lessons always pass `-Wall -Wextra`?

   <details><summary>Answer</summary>

   Model answer: because C's default warnings are far too quiet, and most classic beginner disasters — use-after-free, returning a local's address, reading an uninitialised pointer — produce a warning only when the flags are on. Without them the broken code compiles silently.

   </details>

6. <!-- q: exact id="b2e55480" answer="U puts" accept="U|undefined" -->
   `nm main.o` printed `T main` and `U puts`. Type the marker-and-name pair for the symbol the linker still has to resolve.

   <details><summary>Answer</summary>

   `U puts`. `U` marks an undefined symbol: this object file needs `puts` but does not define it, so the link step must find it in a library.

   </details>

## Check your understanding: worked problems
<!-- bite: 12fa835d-033f-4a58-9290-31c9e7894b9a -->

1. <!-- q: exact id="568398ab" answer="rice_price_cents" -->
   An object file's symbols are `T main`, `U printf` and `U rice_price_cents`. After linking, `T main` is defined in this file. Type the name of the undefined symbol that is a dish price, not a library function.

   <details><summary>Answer</summary>

   `rice_price_cents`. It is marked `U` here, so its definition must come from its own object file at link time; `printf` is the library one.

   </details>

2. <!-- q: exact id="b09fd62b" answer="201710" -->
   A programme prints `__STDC_VERSION__` and the command was `gcc -std=c17`. Type the number it printed on the recording machine.

   <details><summary>Answer</summary>

   $201710$. The C17 choice stamps that value; C11 stamped $201112$ and C23 stamped $202311$ in the same run.

   </details>

3. <!-- q: exact id="3ed9e557" answer="compile" -->
   A source file passes preprocessing, then the compiler stops with `error: expected ';' before 'return'`. Type the single stage name where the build stopped.

   <details><summary>Answer</summary>

   Compile. The preprocessor does not read C, so a syntax error like a missing semicolon can only surface in the compile stage.

   </details>

4. <!-- q: open id="59789f19" -->
   `gcc -E main.c -o main.i` was run and `main.i` has hundreds of lines although `main.c` has eight. Where did the extra lines come from, and what does that tell you about `#include <stdio.h>`?

   <details><summary>Answer</summary>

   Model answer: the preprocessor pasted the contents of `stdio.h` (and everything it includes) into the output at the `#include` line, then appended your eight lines. `#include` is literal text substitution — which is exactly why the preprocessor lesson (03) shows `gcc -E` evidence of its own.

   </details>

## Practice — independent task
<!-- bite: 9aebf073-3ce9-41f7-9070-addf69ffcafd -->

In your `menu/` folder:

1. Add a third `printf` line to `main.c` — a beans price — then rebuild with the Step 2 command and run it. Predict the third line before running.
2. Stop your build at each stage (`-E`, `-S`, `-c`), and before looking at `nm` output, predict which symbols the object file will list as `T` and which as `U`. Then check.
3. Deliberately remove the semicolon after the beans `printf`, rebuild, and read the diagnostic. Name the stage it came from, then put the semicolon back.
4. Run `ldd menu` on your binary and write, in one sentence beside the folder, which shared library it actually needs at run time.

**Done when** the three-line greeting runs clean under `-Wall -Wextra`, your `T`/`U` prediction matched `nm`, the broken build's stage was named correctly before you looked it up, and the library sentence is written in your own words.

## Your project so far
<!-- bite: 1976a086-ee2b-40e3-8ece-96ec27871918 -->

```text
menu/
└── main.c                  ← lesson 01: the greeting, two printf lines, built with one plain gcc command
```

The `.i`, `.s` and `.o` files from worked example 1, and the `menu` binary, are build output regenerated by the commands above — not source, and not part of the kept project.

## Tradeoffs, limits and extensions
<!-- bite: 98b19a73-3d29-45ae-a545-f31744b42bd8 -->

Separate compilation buys fast rebuilds and readable errors, and pays for both with blindness: no translation unit can see another, so every cross-file promise is a header the programmer maintains by hand (lesson 02). The pipeline's stages are also the honest limit of this lesson's machinery — plain `gcc` invocations, no build system until lesson 12, and C23 covered only as a row in the standards table: `nullptr`, `constexpr`, `typeof` and `#embed` are named there, not taught. The ~70% memory-safety figure above is the published Microsoft/Google figure for large C/C++ codebases; it describes those codebases, and this lesson's claim is only the mechanism behind it — no safety net, so vigilance is the only defence the language offers.

## Before moving on
<!-- bite: 189e5698-cf01-4f7d-81a5-2fcecce6316b -->

You can now stop a build at any stage, read what that stage produced, and name the stage an error came from — compiler errors in your code, linker errors in your build. But the greeting still lives in one file, and the moment it grows a second, the compiler's blindness to other files becomes your problem: calls across files need declarations somewhere. That somewhere is a header, and it is the next lesson.

**Next:** [[languages/04-c/02-headers-and-the-translation-unit|02 — Headers and the Translation Unit]]. Why `.h` and `.c` exist at all, declaration versus definition, and linking two real files.

## Related
<!-- bite: d6bb90c5-778b-4715-879f-149469fbc06e -->

- [[languages/04-c/02-headers-and-the-translation-unit|Headers and the Translation Unit]] — the model this pipeline implies
- [[languages/04-c/10-undefined-behaviour|Undefined Behaviour]] — the price of no safety net
- [[languages/03-rust/01-why-rust-and-the-toolchain|Rust: Why Rust]] — the language built to replace this one
- [[os/index|Operating Systems]] — written in C, all of them
- [[languages/04-c/index|C course map]]

## About this lesson
<!-- bite: a6a26f17-2717-464c-b55d-e741df52c99a -->

- **Run-verified:** every complete programme here was compiled with `-std=c17 -Wall -Wextra` and run on the recording machine with `gcc (GCC) 16.2.1 20261029 (Red Hat 16.2.1-3)`, standard library only, in a scratch folder — `main.c` (two greeting lines, no warnings), the stopped-stage tour (`main.i` 564 lines with the `# 3 "main.c"` tail quoted, assembly calling `puts` after the compiler rewrote the no-conversion `printf` calls, `nm` showing `T main` and `U puts`), `version_check.c` (C11 $201112$, C17 $201710$, C23 and default $202311$), and `ldd menu` naming `libc.so.6`. The missing-semicolon and undefined-reference programmes are intentional failures quoted from real gcc/ld diagnostics, trimmed as labelled. `-static` was attempted and failed to link on that machine (`cannot find -lc`, no static libc installed), so the static command is labelled a fragment for a machine that has it, and no static size is claimed. Sanitizer builds were attempted once and failed to link for the same reason (missing runtime libraries); the flag is described, and sanitizer demos elsewhere in this batch are labelled fragments, not measured output. The `-std=c17` used throughout is this batch's recorded example choice, not a pin; plain `gcc` invocations are used because build systems are lesson 12.
- **Level:** Beginner. **Covers:** Why a language from 1972 is still under everything, and the four-stage pipeline that turns your text into a binary. `[reference]` material, run-verified as above; no production C project stands behind these notes yet, and the `menu/` programme is the learner-built thread these first lessons carry, not a vault project.
