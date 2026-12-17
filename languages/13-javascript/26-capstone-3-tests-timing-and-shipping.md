---
id: 0a97593e-0c1b-483d-93c3-b699098bcabf
---

# Capstone 3: Tests, Timing and Shipping

**Measure first, swap one line-shape, prove nothing moved, then ship a clean copy a stranger can run.**

## Before you start
<!-- bite: 51d7c390-84a2-4e19-b6f3-02d5a947c81e -->

You should be able to run the full command and its ten tests from [[languages/13-javascript/25-capstone-2-bounded-concurrent-fetch-and-atomic-report|25 — Capstone 2: Bounded Concurrent Fetch and Atomic Report]], explain why `Set` membership beats a list scan from [[languages/13-javascript/18-maps-sets-and-weak-collections|18 — Maps, Sets and Weak Collections]], and read a sequential-versus-concurrent result from [[languages/13-javascript/17-promises-and-async-await|17 — Promises and Async/Await]].

After this lesson you will be able to:

1. Build a workload large enough for the list-scan IP check to feel, and time it with `performance.now()`.
2. Replace the `includes` list with a `Set` in `summarise`, changing no behaviour the tests can see.
3. Measure sequential against bounded fetching on the local stub and state the result as an inequality with its run attached.
4. Ship `logwatch-js/` as a clean copy: README, tests green from a fresh folder, no hidden state.

Study route: workload and probe first, then the one-shape swap and its re-measure, then the fetch timing, then the clean copy.

## What shipping means here
<!-- bite: 26e4a903-5b71-4d48-8c02-93f0174b5d6e -->

A programme you have only ever run in its birth folder is a claim, not a tool. Shipping here means three verifiable things: the whole folder copies to a fresh place and runs there with nothing installed; a stranger can follow the README without you in the room; and the numbers on the tin are measured, with the workload and the run named next to them. The tests already lock the behaviour — this lesson earns the speed claims the same way, by measuring before and after.

## Think of it like this
<!-- bite: 7c02d581-3a95-4e64-b281-05f172c93d46 -->

Think of timing a relay team. You do not guess who is slow; you stopwatch each leg, find the leg where time actually goes, and fix that leg. Then you run the whole race again, because a fix that helps one leg and tangles the handover is not a fix — and the stopwatch, not enthusiasm, decides whether the second run was faster.

**Where the analogy stops working.** Relay legs are fixed and the track is the same every run. Here the "track" includes fetch overhead and machine noise, so elapsed times wobble between runs. The honest claim is therefore an inequality that held on the run you printed — bounded under sequential — with the delay model beside it, never an exact millisecond promised to the next runner.

## Where we stopped
<!-- bite: d5a9c317-62b4-4e95-a708-41f6b029d384 -->

`logwatch-js/` holds the complete programme from the previous lesson: spec, sample, parser, aggregator, bounded fetcher, report, full command, stub server, and ten passing tests. Two known debts were left on purpose and named in that lesson: the aggregator still scans a list for every IP, and nothing has been timed. This lesson pays both debts in order — measure, swap, re-measure — and otherwise changes no behaviour.

## Terms used in this lesson
<!-- bite: 08f31a64-95c3-4d72-b8e4-27a150c639d5 -->

1. **Workload**: A deliberately sized input — here $60{,}000$ entries over $2{,}000$ distinct IPs — large enough that the cost under examination can be felt at all.
2. **Elapsed time**: One `performance.now()` reading subtracted from a later one. In synchronously timed code it measures that code plus whatever the machine did meanwhile, which is why single runs are quoted with their workload.
3. **List scan**: Testing membership with `includes`, which walks the seen list until it finds the value or reaches the end. Worst case per entry grows with the number of distinct IPs already seen.

## Terms used in this lesson: reading the output
<!-- bite: b40e7d29-51a6-4c83-9e05-37d2068a4f81 -->

4. **Set membership**: Testing with `has`/`add` on a `Set`, where membership does not walk the collection. The aggregator's contract changes nothing; only the checking shape does.
5. **Inequality claim**: A result stated as one side under the other — bounded time under sequential time — which survives run-to-run wobble that exact numbers would not.
6. **Clean copy**: The project folder copied to a fresh location and run there. Anything that only worked by accident of the birth folder fails loudly in a clean copy, which is its purpose.

## Step 1: The workload that can feel the flaw
<!-- bite: 43c8e190-7d52-4e81-b9c4-16a20583f7ec -->

The list scan's cost is $O(n \times u)$ in the worst case — $n$ entries, each scanning up to $u$ distinct IPs already seen. At sample scale ($8$ lines) that is invisible; at $60{,}000$ entries over $2{,}000$ distinct IPs it is the difference between a boring pass and a visible one. Build that workload in a scratch probe beside `logwatch-js/`, timed around one call each. First save a copy of the current aggregator, since the probe compares before against after:

```bash
mkdir probe-work
cp logwatch/aggregate.mjs probe-work/aggregate-before.mjs
```

**Done when** the workload's size is written down — entries, distinct IPs — before any timing is quoted.

## Step 1: The timing probe — part 1: building the entries
<!-- bite: 2f6a93b5-84d1-4e07-b5c9-37a150d264e8 -->

Create `probe-work/probe.mjs`. It imports the saved before-copy and the project's current aggregator, then builds the workload once, frozen entries exactly as the parser makes them:

```js
import { summarise as summariseBefore } from "./aggregate-before.mjs";
import { summarise as summariseCurrent } from "./logwatch-js/logwatch/aggregate.mjs";

const entries = [];
for (let i = 0; i < 60000; i += 1) {
  entries.push(
    Object.freeze({
      ip: `10.0.${Math.floor(i / 250) % 8}.${i % 250}`,
      timestamp: "t",
      method: "GET",
      path: "/index.html",
      protocol: "HTTP/1.1",
      status: 200,
      nbytes: 10,
    }),
  );
}
```

**Done when** the probe builds $60{,}000$ entries spanning $2{,}000$ distinct IPs.

## Step 1: The timing probe — part 2: timing the before-copy
<!-- bite: 97d2b410-5e84-4f36-a291-64c5089b17d3 -->

Continue the probe with the before-timing. One assertion of honesty is built in: the unique count prints beside the milliseconds, because a fast wrong answer would be a worse bug than a slow right one.

```js

let started = performance.now();
const beforeSummary = summariseBefore(entries);
console.log(
  "list includes()",
  Math.round(performance.now() - started),
  "ms unique",
  beforeSummary.uniqueIps,
);
```

**Done when** you can say which number in this chunk would expose a timing run over the wrong entries.

## Step 1: The timing probe — part 3: timing the current one
<!-- bite: c1b75083-46e9-4d08-9a52-72f4091b6e54 -->

Finish the probe. Run it now, at baseline, and predict: both sides are the list-scan code, so the two lines should land in the same neighbourhood. That baseline is what makes the after-swap run believable — the probe is not rigged to flatter the new code.

```js

started = performance.now();
const currentSummary = summariseCurrent(entries);
console.log(
  "current summarise()",
  Math.round(performance.now() - started),
  "ms unique",
  currentSummary.uniqueIps,
);
console.log("same totals:", beforeSummary.total === currentSummary.total);
```

**Done when** your baseline prediction is written before the swap, and you can say what equality of the two lines proves about the probe.

## Step 2: `logwatch/aggregate.mjs` — part 1: the Set arrives
<!-- bite: 6a04d935-29b7-4e51-b8d3-85f1720c4a96 -->

Now the swap, printed whole. Three lines change shape: the seen list becomes a `Set`, the `includes`/`push` pair becomes one `add`, and the count reads `.size`. Everything else is unchanged.

```js
export function summarise(entries) {
  const summary = {
    total: 0,
    malformed: 0,
    bytesTotal: 0,
    byStatusClass: new Map(),
    byPath: new Map(),
    uniqueIps: 0,
  };
  const seenIps = new Set();
  for (const entry of entries) {
    if (entry === null) {
      summary.malformed += 1;
      continue;
    }
```

**Done when** you can point at the three changed lines and name the one that carries the whole idea.

## Step 2: `logwatch/aggregate.mjs` — part 2: add, don't scan
<!-- bite: e93b72a8-50d6-4f14-8b27-9c3061e58a04 -->

Continue the file. Every entry now does constant-shape work for membership: `seenIps.add(entry.ip)` either inserts or finds the value already present, with no walk whose length grows with distinct IPs. The counters above it are untouched — correctly, since a `Map` was never the bottleneck.

```js
    summary.total += 1;
    summary.bytesTotal += entry.nbytes;
    const statusClass = `${Math.floor(entry.status / 100)}xx`;
    summary.byStatusClass.set(
      statusClass,
      (summary.byStatusClass.get(statusClass) ?? 0) + 1,
    );
    summary.byPath.set(entry.path, (summary.byPath.get(entry.path) ?? 0) + 1);
    seenIps.add(entry.ip);
  }
  summary.uniqueIps = seenIps.size;
  return summary;
}

```

**Done when** you can state the worst-case shape before and after, in the $O(n \times u)$ versus per-entry shape.

## Step 2: `logwatch/aggregate.mjs` — part 3: size, and the file closes
<!-- bite: 1a7d46e0-635b-4c92-ae08-48f2065b9371 -->

Finish the file with the settled count. `summary.uniqueIps = seenIps.size` replaces `.length` because a `Set` answers its cardinality that way; the field the rest of the programme reads never changed its name or its meaning.

```js
export function topPaths(summary, limit = 5) {
  return [...summary.byPath.entries()]
    .sort((a, b) => {
      if (b[1] !== a[1]) {
        return b[1] - a[1];
      }
      if (a[0] < b[0]) {
        return -1;
      }
      if (a[0] > b[0]) {
        return 1;
      }
      return 0;
    })
    .slice(0, limit);
}
```

**Done when** `aggregate.mjs` is complete in its new shape, and the only differences from the old printing are the three named lines.

## Step 2: Measure again — the pair, and the unchanged answers
<!-- bite: bb85d129-4c73-4e96-a519-73e2045d69f2 -->

Run the probe again (its "current" import now resolves to the `Set` version) and the suite:

```bash
node probe-work/probe.mjs
node --test test/
```

What the probe printed here after the swap:

```text
list includes() 341 ms unique 2000
current summarise() 21 ms unique 2000
same totals: true
```

Read it as the lesson teaches: same entries, same totals, same unique count — and $341 \div 21 \approx 16$, about sixteen times faster on this workload, on this machine, on this run. Quote it that way, with the workload attached, and re-running where you work will give your own pair in the same shape.

**Done when** the probe shows both unique counts at $2000$ with the current side far under the list side, and the suite still prints ten pass, zero fail.

## Step 3: `scripts/measure.mjs` — part 1: its own stub, ephemeral port
<!-- bite: d3c71f58-82b9-4c46-95e1-07a3581e6f24 -->

Create `scripts/measure.mjs` inside the project. Unlike a hand run, it needs no spare terminal and no chosen port: it starts the stub on port $0$ (the operating system picks a free one), reads back the assigned port, and builds the six URLs. This file is project tooling, printed in full over the next three bites.

```js
import { fetchSummaries } from "../logwatch/bounded-fetch.mjs";
import { createStubServer } from "../stub-server.mjs";

const server = createStubServer();
await new Promise((resolve) => {
  server.listen(0, "127.0.0.1", resolve);
});
const { port } = server.address();
const urls = ["/a", "/b", "/c", "/d", "/e", "/f"].map(
  (path) => `http://127.0.0.1:${port}${path}`,
);
```

**Done when** you can say why port $0$ makes the script safe to run anywhere, including twice at once.

## Step 3: `scripts/measure.mjs` — part 2: sequential, then bounded
<!-- bite: 5f08b226-96d3-4a71-be52-83c4106a597d -->

Continue the file. The sequential leg deliberately goes through `fetchSummaries([url], 1)` one URL at a time — the same code path, starved of concurrency — so the comparison isolates scheduling, not implementation. The bounded leg is the same six URLs at limit $3$.

```js

try {
  let started = performance.now();
  const sequential = [];
  for (const url of urls) {
    const [result] = await fetchSummaries([url], 1);
    sequential.push(result);
  }
  const sequentialMs = Math.round(performance.now() - started);

  started = performance.now();
  const bounded = await fetchSummaries(urls, 3);
  const boundedMs = Math.round(performance.now() - started);
```

**Done when** you can name the single difference between the two legs.

## Step 3: `scripts/measure.mjs` — part 3: saying it as an inequality
<!-- bite: 29a16407-4d85-4e19-b763-08f2053c91ae -->

Finish the file. The `finally` closes the stub server even if a fetch leg throws, so the script never leaves a listener behind. The third printed line is the claim, stated as a boolean the run itself computes — honest in a way a hardcoded sentence never is.

```js

  console.log(`sequential: ${sequential.length} fetches in ${sequentialMs} ms`);
  console.log(`bounded(3): ${bounded.length} fetches in ${boundedMs} ms`);
  console.log(`bounded < sequential: ${boundedMs < sequentialMs}`);
} finally {
  await new Promise((resolve) => {
    server.close(resolve);
  });
}
```

**Done when** `scripts/measure.mjs` is complete and its closing `finally` is explained in one breath.

## Step 3: Run the measurement
<!-- bite: 71e5c093-08a4-49b6-bd92-54f01837a562 -->

From `logwatch-js/`:

```bash
node scripts/measure.mjs
```

What it printed here (Node `v26.13.1`, stub delays $60$ ms per ok fetch):

```text
sequential: 6 fetches in 453 ms
bounded(3): 6 fetches in 151 ms
bounded < sequential: true
```

The delay model alone says $6 \times 60 = 360$ against $2 \times 60 = 120$; the measured pair carries fetch and server overhead on top of both, and keeps the same inequality. A second complete run here printed $446$ against $151$ — the numbers wobble, the inequality did not. Quote yours the same way: workload, both sides, one run.

**Done when** your run prints `bounded < sequential: true`, and you can reconcile its pair with the $360$/$120$ delay model.

## Seeing the measured pair
<!-- bite: 9a03d751-6b82-4e45-8c19-52f7041b6e83 -->

The same pair, drawn with the modelled delay sums beside the measured elapsed times.

![Measured timing in capstone 3 where six sequential stub fetches took 453 milliseconds and the same six at concurrency 3 took 151 milliseconds, with the modelled delay-only sums 360 and 120 beside them](images/js-capstone-timing.svg)

Model first, measurement second: the shape agrees, the overhead is labelled, and the claim drawn is the inequality, not either exact pair.

## Step 4: `README.md` — part 1: what it is and how to run it
<!-- bite: c84e1702-93b5-4f61-a728-06d3149b5e72 -->

Create `README.md` at the project root. The first part says what the tool is and gives the run commands a stranger needs, stub terminal included:

```text
# logwatch-js

Reads access-log files, totals them, optionally fetches summaries of URLs
you name (bounded, against a local stub here), and writes the report
atomically. Standard library only, ES modules (`.mjs`), Node 26.

## Run

    node logwatch.mjs data/sample.log
    node stub-server.mjs 4317   # terminal 1: the local stub, Ctrl-C to stop
    node logwatch.mjs data/sample.log --url http://127.0.0.1:4317/a --url http://127.0.0.1:4317/missing --concurrency 2 --out report.txt
```

**Done when** the README's first part lets a stranger run the sample without asking you anything.

## Step 4: `README.md` — part 2: tests and timing
<!-- bite: 3e59a7c8-71d4-4b96-92a5-15c8306d47f9 -->

Continue the README with the test and timing commands:

```text

## Test

    node --test test/
    node scripts/measure.mjs   # sequential against bounded(3) timing

## Layout

```

**Done when** both commands are present and named for what they prove.

## Step 4: `README.md` — part 3: the layout
<!-- bite: f12a8640-5b93-4d07-ae68-29c1037d58e4 -->

Finish the README with the layout, one line per file. A stranger who reads this can find every mechanism from the course in the file that owns it — which is the closest thing to a map of the whole subject this folder will ever be.

```text
- `logwatch/parser.mjs` — one anchored pattern, entry or `null` per line
- `logwatch/aggregate.mjs` — one-pass totals with `Map` counters, `Set` IPs
- `logwatch/bounded-fetch.mjs` — shared-index runners over `fetch`
- `logwatch/report.mjs` — rendering, then temp-file + sync + rename
- `stub-server.mjs` — local-only stub: 60 ms ok, 10 ms 404 on `/missing`
- `test/` — the `node:test` suite (10 tests)
```

**Done when** `README.md` is complete and every file in the folder appears in its layout.

## Step 5: Ship it — run it from a clean copy
<!-- bite: 47b3d619-8e52-4a74-bc06-31f12805d9a7 -->

Copy the whole folder somewhere fresh and run it there — tests, sample, measurement. Nothing may be installed, nothing may be fetched from anywhere, and `report.txt` from your working runs does not come along:

```bash
cp -r logwatch-js /tmp/logwatch-js-clean
rm -f /tmp/logwatch-js-clean/report.txt
cd /tmp/logwatch-js-clean
node --test test/
node logwatch.mjs data/sample.log
node scripts/measure.mjs
```

**Done when** the clean copy prints ten pass, the sample totals, and `bounded < sequential: true` — from a folder that did not exist a minute ago.

## Step 5: What the clean copy proved here
<!-- bite: b925e104-6a37-4f58-9d21-73c2048a51f6 -->

Here the clean copy printed $10$ tests with $10$ pass and $0$ fail, the sample totals ($7$ valid, $8063$ bytes), and a measurement run of $438$ ms sequential against $149$ ms bounded — a different pair from Step 3's, the same inequality. No dependency was installed at any point: the programme is standard library and `.mjs` files only, which is precisely what a clean copy is able to prove and a birth folder is not.

**Done when** you have named, in one sentence, what your clean copy proved that your working folder could not.

## The JavaScript in this lesson
<!-- bite: 58c3d92a-31e7-4b64-a502-79f1046c83bd -->

1. **`Set` for membership**: `add`/`size` replaces a linear `includes` scan; the summary's outward fields never change, so callers and tests see no difference.
2. **`performance.now()`**: monotonic elapsed timing for the probe and the measurement legs — quoted always with workload and run, never as a universal constant.
3. **Stub on port $0$**: `server.address().port` after listening on $0$ gives a collision-free local endpoint the script owns start to finish.
4. **Sequential through the same helper**: `fetchSummaries([url], 1)` in a loop isolates concurrency as the only variable between the legs.
5. **Inequality as output**: the script prints the computed comparison itself, so the claim on the tin is generated by the run beside it.

## Common pitfalls and traps
<!-- bite: 04d6b815-92c3-4a58-b407-61e28a374d90 -->

1. **Optimising before measuring.** The list scan was a named suspicion, not a known cost, until the workload made it visible. Swapping first would have taught nothing and proved less.
2. **Quoting one elapsed pair as a law.** Timings wobble run to run ($453$/$151$, then $446$/$151$, clean-copy $438$/$149$). The inequality is the claim; the pair is its evidence, attached.
3. **Declaring victory on speed with wrong totals.** The probe prints unique counts and same-totals beside the milliseconds. A fast miscount is a bug with good marketing.
4. **Editing internals and tests together.** The swap's proof is that the untouched suite still passes. Changing assertions to fit new innards converts a lock into a rubber stamp.
5. **Shipping the birth folder's accidents.** A clean copy exposes hidden state — generated reports, absolute paths, installed extras — that a working folder forgives. Copy first, celebrate after.

## Check your understanding
<!-- bite: 66b1e749-28c4-4d90-ae53-51f07a264d83 -->

Try each one before you open the answer.

1. <!-- q: mcq id="75a9ef76" -->
   Why does replacing `includes` with a `Set` speed up `summarise` on many-IP logs?

   - [ ] Sets iterate faster than arrays
   - [x] Membership no longer walks the seen values, so per-entry cost stops growing with distinct IPs
   - [ ] Sets skip the totals

   <details><summary>Answer</summary>

   The second. `includes` is a linear scan whose worst case grows with the distinct-IP count already seen; `Set.add` answers membership without that walk. The totals code is unchanged.

   </details>

2. <!-- q: exact id="600c1e7e" answer="302" -->
   The Step 3 run printed $453$ ms sequential and $151$ ms bounded. By how many milliseconds was the bounded run under the sequential one?

   <details><summary>Answer</summary>

   $\text{gap} = 453 - 151$ (put the values in)

   $\text{gap} = 302$ (subtract)

   $302$ ms on that run — a gap reported with its run, not promised to the next one.

   </details>

3. <!-- q: gap id="254ca492" answers="Set" -->
   The final aggregator keeps seen IPs in a `___`, and reads the settled count from its `size`.

   <details><summary>Answer</summary>

   `Set`. One collection-shape change: membership becomes `add`, cardinality becomes `size`, and no outward field moves.

   </details>

## Check your understanding: three more
<!-- bite: 0d7a4c85-49b1-4e63-b910-62e805193a74 -->

Try these before opening an answer.

1. <!-- q: mcq id="542a3ce4" -->
   What does running the programme from a clean copy prove that running it in the birth folder cannot?

   - [ ] That the code is faster there
   - [x] That it needs no installed dependencies, generated files, or birth-folder accidents to run
   - [ ] That the stub is unnecessary

   <details><summary>Answer</summary>

   The second. A fresh folder has no leftover state to lean on, so a green run there is evidence the folder is self-contained — the working folder cannot distinguish that from habit.

   </details>

2. <!-- q: open id="702bcfea" -->
   The suite passed before the `Set` swap and after it, unedited. Why is that stronger evidence than the timing pair alone?

   <details><summary>Answer</summary>

   The timing pair says the new code is faster on one workload; the untouched suite says it is still the same programme — same totals, same ties, same records — on every behaviour the course pinned down. Speed with a behaviour change would be a different tool wearing the old one's name.

   </details>

3. <!-- q: open id="c03544c6" -->
   Why does `scripts/measure.mjs` print the comparison as a computed boolean instead of a sentence you wrote into it?

   <details><summary>Answer</summary>

   Because the claim must be generated by the run it describes. A hardcoded sentence stays printed even on a machine where the inequality flips; the computed boolean flips with it, so the output can never assert what its own run contradicted.

   </details>

## Check your understanding: worked problems
<!-- bite: 93e6ac20-57b4-4d18-ae26-4c1907f36b85 -->

Work each one before you open the answer.

1. <!-- q: exact id="500bbae2" answer="400" -->
   Eight ok fetches at $50$ ms each run strictly sequentially. What is the modelled wait from the delays alone?

   <details><summary>Answer</summary>

   $\text{wait} = 8 \times 50$ (eight fetches, each waiting for the last)

   $\text{wait} = 400$ (multiply)

   $400$ ms modelled — measured elapsed would add fetch overhead on top.

   </details>

2. <!-- q: exact id="cc8991a2" answer="150" -->
   The same eight fetches at concurrency $3$, modelled from delays alone: what is the wait?

   <details><summary>Answer</summary>

   $\text{rounds} = 8 \div 3$ (eight fetches, three at a time, rounded up)

   $\text{rounds} = 3$ (divide and round up)

   $\text{wait} = 3 \times 50$ (three rounds, each one delay)

   $\text{wait} = 150$ (multiply)

   $150$ ms modelled — the ceiling shape: two full rounds and a short final one still costs a full round's wait.

   </details>

3. <!-- q: exact id="e76fddf6" answer="2000" -->
   The probe workload cycles $60{,}000$ entries over $250$ addresses in each of $8$ third-octet values. How many distinct IPs does `summarise` report?

   <details><summary>Answer</summary>

   $\text{distinct} = 250 \times 8$ (addresses per group, times groups)

   $\text{distinct} = 2000$ (multiply)

   $2000$ — printed beside both timings in the probe, which is how a fast run is kept honest.

   </details>

4. <!-- q: gap id="e5866a5e" answer="performance.now" -->
   Both the probe and the measurement script take their readings from `___()`.

   <details><summary>Answer</summary>

   `performance.now`. Subtracting a later reading from an earlier one gives the leg's elapsed time on the monotonic clock.

   </details>

## Practice — independent task
<!-- bite: 1e42a657-83b5-4c79-bd04-95f2073a615c -->

In your `logwatch-js/`:

1. Re-run `node scripts/measure.mjs` twice more and record both pairs beside Step 3's. Then re-run the probe and record its pair.
2. Change one stated parameter only — concurrency $4$ in a copy of the measurement, or a $90{,}000$-entry probe — predict its modelled shape first, and check the run against the prediction.

**Done when** you hold at least three measured pairs for the fetch claim, state it as an inequality with all pairs attached, and your changed-parameter prediction matches its run's shape.

## Your project so far
<!-- bite: 81a6d2c7-5a04-4d93-be61-07c3195a8f02 -->

The finished folder, end to end:

```text
logwatch-js/
├── SPEC.md                              ← the written contract from capstone 1
├── README.md                            ← run, test, measure, layout: for a stranger
├── data/sample.log                      ← eight lines: one malformed, one dash
├── logwatch/parser.mjs                  ← anchored CLF pattern, frozen entries
├── logwatch/aggregate.mjs               ← one-pass totals, Set IPs (final shape)
├── logwatch/bounded-fetch.mjs           ← shared-index runners, fetch records
├── logwatch/report.mjs                  ← rendering + atomic temp-sync-rename
├── logwatch.mjs                         ← full command: --url/--concurrency/--out
├── stub-server.mjs                      ← local stub: 60 ms ok, 10 ms 404
├── scripts/measure.mjs                  ← sequential against bounded(3), own stub
└── test/
    ├── parser-aggregate.test.mjs        ← five tests: fields, counts, ties
    └── fetch-report.test.mjs            ← five tests: bound, outcomes, atomicity
```

`report.txt` appears only where a run's `--out` named it, and the probe files from Step 1 live in your scratch folder, not in the shipped programme.

## Tradeoffs, limits and extensions
<!-- bite: 36f9b104-72d5-4a86-bf29-51e3064b8c7d -->

The shipped tool is deliberately small: standard library only, loopback fetches in every course run, whole-file reads in the command (a streaming reader is the named next step for logs larger than memory), and a fixed five-second fetch timeout. What it demonstrates is the course assembled — anchored parsing, one-pass aggregation, bounded concurrency with results by index, atomic writes, a real test suite, and measured claims stated as inequalities with their workloads attached. Extending any single axis (streaming input, combined-log formats, a `--timeout` option) starts from the spec file, exactly as this programme did.

## Before moving on
<!-- bite: 4b20e857-68d1-4f73-a914-20c5317d6e29 -->

The capstone is complete: a spec written before code, a parser that counts malformed lines instead of crashing on them, bounded fetching proven by a peak assertion, an atomic report proven on a real filesystem, ten tests that survived an internals change unedited, and timings stated the way measurements deserve — with workloads attached. The clean copy runs cold.

**Done when** a clean copy prints ten pass, the sample totals, and `bounded < sequential: true`, and you can state both measured claims (probe and fetch) with their workloads and runs.

**Next:** [[languages/13-javascript/interview/index|JavaScript interview prep]] — two bank files covering the language round and the async/runtime round, every question traced back to its lesson — and [[languages/projects|Languages — Projects]] for the projects that reuse these same traps at portfolio scale.

## Related
<!-- bite: 69d8f530-25b4-4e62-ad97-53f1062a4c7d -->

- [[languages/13-javascript/25-capstone-2-bounded-concurrent-fetch-and-atomic-report|Previous: Capstone 2 — Bounded Concurrent Fetch and Atomic Report]]
- [[languages/13-javascript/interview/index|JavaScript interview prep]] — say it out loud, question by question
- [[languages/13-javascript/21-the-caveats-collected|The Caveats Collected]] — the traps, one repro each, to keep at hand

## About this lesson
<!-- bite: 05b8e4d1-91c6-4d47-8e35-42a708193bcf -->

- **Run-verified:** the complete final programme assembled from the three capstone lessons' steps was run on this machine during the capstone build, on Node `v26.13.1`: the `node:test` suite printed $10$ pass and $0$ fail, the probe printed the list side at $341$ ms and the current side at $21$ ms over $60{,}000$ entries with $2{,}000$ unique IPs and equal totals, `scripts/measure.mjs` printed $453$ ms sequential against $151$ ms bounded on its first run (a second run $446$ against $151$), and a clean copy in a fresh folder re-printed $10$ pass with a $438$/$149$ measurement pair. **Extraction:** the complete programmes were then extracted back out of the three written lessons (each file's fenced chunks, gathered under its headings in order) and compared byte for byte with the scratch originals that ran — every final file (parser, aggregator, bounded fetch, report, command, stub, measurement script, both test files, sample log, README) and the stage-24 interim command, list-scan aggregator and timing probe came out identical, so this extraction is byte-identical in the same sense as the Python capstone's. The extracted tree itself was re-run: $10$ tests pass, the sample totals match, and its measurement printed $426$ ms sequential against $153$ ms bounded.
- **Level:** Intermediate. **Covers:** Capstone part 3 of 3 — workload and probe, the `Set` swap with tests unchanged, measured sequential-versus-bounded timing, README, clean-copy shipping.
- **Reported, not run:** any non-local target, log-scale input through the command itself (the $60{,}000$-entry workload was the probe's, in memory), and timings on any other machine — yours will differ in pair, and should keep the inequality.
