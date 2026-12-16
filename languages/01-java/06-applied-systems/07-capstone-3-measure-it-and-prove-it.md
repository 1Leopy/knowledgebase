---
id: 7263b961-8f06-4b4c-a236-17c7175c79b0
---

# Capstone 3: Measure It and Prove It

**The capstone finishes by proving itself: guaranteed flush counts, specimen elapsed inequalities, and an eleven-check harness over the assembly.**

## Before you start
<!-- bite: 8bf877d0-69f0-4f83-9d6b-68f3bd57a59a -->

You need [[languages/01-java/06-applied-systems/06-capstone-2-store-idempotently-and-package|06 — Capstone 2: Store Idempotently and Package It]] for the assembled programme this lesson measures and tests, [[languages/01-java/06-applied-systems/03-batch-processing-and-performance|03 — Batch Processing & Performance]] for the chunking arithmetic being re-examined, and [[languages/01-java/03-tooling/04-testing|04 — Testing]] for the pyramid shapes the harness stands in for. No JUnit jar exists in the bounded local cache search this phase, so the tests here are a plain-Java hand harness, run as printed — the batch-4 verdict, rechecked.

After this lesson you will be able to:

1. Run a batch sweep over $30000$ synthetic records and separate what arithmetic guarantees (flushes $3000 > 300 > 30$, applied $30000$ every time) from what elapsed milliseconds only suggest.
2. Compare dedup lookup shapes with measured pairs — hash set against list scan over $5000$ hashes — stated as inequalities from your own run.
3. Prove the assembly piece by piece with an $11$-check hand harness: hash stability, quoted-field parsing, Snowflake distinctness and backwards-clock refusal, and duplicate rejection with a fresh id.

Study route: the bench and its honesty rules first, then the harness, then the extraction verdict that closes the capstone.

## What measuring and proving are
<!-- bite: a6c1c72d-2cbc-40ab-a967-2056d21b4469 -->

The previous lessons built claims: chunking collapses trips, a hash set recognises duplicates, a generator refuses a backwards clock. Claims repeated are not claims proven. Measuring means running the assembled shapes at a size where the differences show, then reporting exactly what the run printed — counts where counts are guaranteed, inequalities where times are specimens. Proving means attacking each piece with a named check whose failure would mean something: same input, same hash; quoted comma, one field; wound-back clock, refusal; same hash under a fresh id, rejection. The capstone ends when both have been done and the printed programmes are known to be the programmes that ran.

## Think of it like this
<!-- bite: 3b396af2-d071-44fc-a524-baf697124708 -->

Think of a kitchen scale and a tasting spoon. The scale settles a claim exactly: this bag weighs what the label says, every time, whoever reads it. The spoon settles nothing exactly: this sauce tastes saltier to this cook, today, and the next cook reports differently. Honest cooking writes the scale reading as a fact and the spoon verdict as "on this tasting, saltier" — never the reverse. Measurements in software split the same way: counts are the scale, elapsed times are the spoon.

**Where the analogy stops working.** A spoon verdict here is not worthless — a $131$ ms list scan against a $0$ ms set lookup is a real signal about shape — but it is a specimen from one machine, one JIT state, one run. The discipline is in the reporting: inequalities with the machine named, never a universal law borrowed from a single tasting.

## Where we stopped
<!-- bite: a5e7fcae-9b36-44e5-acfd-1632615369a9 -->

**Source:** the SIWES spine's own numbers, re-examined under measurement discipline — chunking arithmetic from [[languages/01-java/06-applied-systems/03-batch-processing-and-performance|Batch Processing & Performance]], dedup shapes from [[languages/01-java/06-applied-systems/02-id-generation-and-idempotency|ID Generation & Idempotency]], and the assembly from Capstone 2. Files built by this lesson: `CapstoneBench.java` and `CapstoneCheck.java`, both printed in full and compiled together with `RecordIdCapstone.java` from the previous lesson. Run status, itemised:

- `CapstoneBench` compiled with `javac -Xlint:all` clean and ran: $30000$ synthetic records, flushes $3000/300/30$ at batch sizes $10/100/1000$ in both rounds, applied $30000$ every time; dedup lookup over $5000$ hashes printed set $0$ ms against list $131$ ms on that run.
- `CapstoneCheck` compiled and ran against the Capstone 2 programme: `passed=11 failed=0`.
- Extraction: every programme in Capstone lessons 1–3 was extracted back out of the lesson texts into a clean folder, recompiled with `javac -Xlint:all`, and re-run; the verdict, including whether the extracted texts are byte-identical to the files first built in `/tmp`, is stated in About below, after that re-run was performed for this lesson's text.

## Terms used in measuring and proving
<!-- bite: d142ee78-dfaf-4518-b616-ea56dda2ad50 -->

1. **Flush count**: How many times staged records are pushed to the store. For $N$ records at batch size $B$ with a tail flush, it is the ceiling division of $N$ by $B$ — arithmetic, guaranteed before any run.
2. **Specimen**: A measurement from one machine, one run, one JIT state. Reported as an inequality with its conditions named; never promoted to a law.
3. **Hand harness**: A plain-Java `main` that runs named checks, counts passes and failures, and exits non-zero on any failure — the stand-in used when no JUnit jar is on the machine.
4. **Extraction**: Pulling the printed programmes back out of the lesson text into files, recompiling and re-running them there, so the text is proven to contain the code that ran.

## Terms used in measuring and proving: continued
<!-- bite: 018ef18a-8b80-40d4-a69c-8a95ece3636d -->

5. **Invariant**: A count or property a measurement must never break across strategies — here, applied $= 30000$ at every batch size. A sweep that changes the invariant has found a bug, not a tuning knob.
6. **Inequality claim**: A result stated as one measured side exceeding another (`131` ms $>$ `0` ms on this run), which survives reruns that vary the exact numbers.

**Done when** each term can be pointed at below — the flush counts are the arithmetic terms, the elapsed pair is the specimen, and the harness lines are the proof.

## The honesty rules for this stage
<!-- bite: 862f87d1-95e9-4d31-be6e-da7a61e0b55f -->

Three rules govern every number in this lesson. First, counts are asserted exactly: flushes and applied counts must match the arithmetic or the run is wrong. Second, elapsed times are printed as this-machine specimens and claimed only as inequalities from the run that produced them — round 2 of the sweep printed $21$, $9$, $11$ ms, where the middle batch won, which is precisely why no "bigger batch is faster" law is stated. Third, a strategy comparison needs its invariant checked beside its times: a faster sweep that applies fewer records is not faster, it is broken.

## Step 1: measure the batch sweep and the lookup shapes
<!-- bite: 733fa103-f882-4641-bd10-4a8fd1c0400d -->

**Step 1** — save as `CapstoneBench.java` beside `RecordIdCapstone.java`, compile both with `javac -Xlint:all -d out RecordIdCapstone.java CapstoneBench.java`, and run with `java -cp out CapstoneBench`. Predict the flush counts first: $30000 / 10 = 3000$, $30000 / 100 = 300$, $30000 / 1000 = 30$.

```java
import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class CapstoneBench {
    public static void main(String[] args) {
        int n = 30000;
        long[] clock = {1767225600000L};
        RecordIdCapstone.SnowflakeGenerator generator =
                new RecordIdCapstone.SnowflakeGenerator(7, () -> clock[0]);
        List<RecordIdCapstone.StoredRecord> synthetic = new ArrayList<>(n);
        for (int i = 0; i < n; i++) {
            String tx = "tx-" + i;
            String hash = RecordIdCapstone.computeHash(tx, "src-bench", "2026-01-15T10:00:00");
            RecordIdCapstone.SourceRecord source = new RecordIdCapstone.SourceRecord(
                    tx, "src-bench", "2026-01-15T10:00:00", "merch-bench",
                    new BigDecimal("1.00"), "GHS", "Bench Buyer");
            synthetic.add(new RecordIdCapstone.StoredRecord(generator.nextId(), hash, source));
            if (i % 1000 == 999) clock[0] += 2;
        }
        System.out.println("synthetic records=" + synthetic.size());

        int[] batchSizes = {10, 100, 1000};
        for (int round = 1; round <= 2; round++) {
            for (int batchSize : batchSizes) {
                RecordIdCapstone.DedupStore store = new RecordIdCapstone.DedupStore();
                int flushes = 0;
                long start = System.nanoTime();
                List<RecordIdCapstone.StoredRecord> staged = new ArrayList<>(batchSize);
                for (RecordIdCapstone.StoredRecord record : synthetic) {
                    staged.add(record);
                    if (staged.size() == batchSize) {
                        for (RecordIdCapstone.StoredRecord s : staged) store.apply(s);
                        flushes++;
                        staged.clear();
                    }
                }
                if (!staged.isEmpty()) {
                    for (RecordIdCapstone.StoredRecord s : staged) store.apply(s);
                    flushes++;
                }
                long elapsedMs = (System.nanoTime() - start) / 1_000_000;
                System.out.println("round=" + round + " batchSize=" + batchSize
                        + " applied=" + store.size() + " flushes=" + flushes + " elapsedMs=" + elapsedMs);
            }
        }

        int m = 5000;
        List<String> hashList = new ArrayList<>(m);
        for (int i = 0; i < m; i++) {
            hashList.add(RecordIdCapstone.computeHash("tx-" + i, "src-bench", "2026-01-15T10:00:00"));
        }
        Set<String> hashSet = new HashSet<>(hashList);

        long setStart = System.nanoTime();
        int setHits = 0;
        for (String h : hashList) if (hashSet.contains(h)) setHits++;
        long setMs = (System.nanoTime() - setStart) / 1_000_000;

        long listStart = System.nanoTime();
        int listHits = 0;
        for (String h : hashList) if (hashList.contains(h)) listHits++;
        long listMs = (System.nanoTime() - listStart) / 1_000_000;

        System.out.println("dedup lookup hashes=" + m + " setHits=" + setHits + " setMs=" + setMs
                + " listHits=" + listHits + " listMs=" + listMs);
    }
}
```

## Step 1: what it printed
<!-- bite: 89819431-9588-4a33-9faa-01def44d65a1 -->

Round 1 printed batch $10$: applied $30000$, flushes $3000$, $23$ ms; batch $100$: applied $30000$, flushes $300$, $16$ ms; batch $1000$: applied $30000$, flushes $30$, $16$ ms. Round 2 printed $21$ ms, $9$ ms, $11$ ms at the same three batch sizes, with identical applied and flush counts.

Read it under the honesty rules. The counts are exact and guaranteed: $3000 > 300 > 30$ flushes, applied invariant at $30000$. The elapsed figures are specimens: the middle batch won round 2 ($9 < 11 < 21$), the first round tied the top two sizes — no ordering of elapsed time survived both rounds, so none is claimed. In the real pipeline the flush count is the prize because each flush in the database spelling is a round-trip; in this in-memory bench a flush is a loop boundary, and the lesson says so instead of borrowing the database's $1000$-seconds arithmetic as if it were measured here.

## Step 1: the lookup pair
<!-- bite: a4aca4a0-4598-4344-bd5d-33484616d20a -->

The lookup pair printed `dedup lookup hashes=5000 setHits=5000 setMs=0 listHits=5000 listMs=131`. Both shapes found all $5000$ hashes; the list scan's $131$ ms against the set's $0$ ms (timer granularity at this size) is claimed as the inequality it is — set $<$ list on this run — which is the shape the dedup store's maps already assume.

**Done when** your run shows applied $30000$ and flushes $3000, 300, 30$ at batch sizes $10, 100, 1000$ in both rounds, your lookup hits read $5000$ on both shapes, and your elapsed figures differ from the ones quoted without any count differing.

## Seeing the measured pairs
<!-- bite: d817afb8-424c-4cb2-a18b-a8316aeff32e -->

The sweep and the lookup in one picture, with guaranteed counts and specimen times labelled as different kinds of claim.

![Capstone bench pairs from the runs: staging 30000 synthetic records collapses flushes from 3000 at batch size 10 to 300 at 100 and 30 at 1000 with the applied count invariant at 30000, elapsed milliseconds are a noisy this-machine specimen where round 2 printed 21, 9 and 11, a hash set lookup over 5000 hashes printed 0 milliseconds against 131 for a list scan, and the hand harness passed 11 checks with zero failures](images/java-capstone-bench.svg)

## Step 2: prove the pieces with a hand harness
<!-- bite: 49e1a359-aaa6-4a7a-8baa-121a2a91a78f -->

**Step 2** — save as `CapstoneCheck.java` beside `RecordIdCapstone.java`, compile both with `javac -Xlint:all -d out RecordIdCapstone.java CapstoneCheck.java`, and run with `java -cp out CapstoneCheck`. The harness reuses the assembled programme's own parser, hash, generator and store — it tests the code that ran in Capstone 2, not a copy of it. Predict each line before running: eleven checks, all `PASS`.

```java
import java.math.BigDecimal;
import java.util.HashSet;
import java.util.Set;

public class CapstoneCheck {
    private static int passed = 0;
    private static int failed = 0;

    static void check(String name, boolean condition) {
        if (condition) {
            passed++;
            System.out.println("PASS " + name);
        } else {
            failed++;
            System.out.println("FAIL " + name);
        }
    }

    public static void main(String[] args) {
        String h1 = RecordIdCapstone.computeHash("tx-101", "src-42", "2026-01-15T10:00:00");
        String h2 = RecordIdCapstone.computeHash("tx-101", "src-42", "2026-01-15T10:00:00");
        String h3 = RecordIdCapstone.computeHash("tx-101", "src-42", "2026-01-15T10:00:01");
        check("hash same input equal", h1.equals(h2));
        check("hash length 64", h1.length() == 64);
        check("hash one second later differs", !h1.equals(h3));

        String[] quoted = RecordIdCapstone.splitCsv("\"Smith, John\",merch-1,1200.00,GHS,extra,more,last");
        check("quoted comma keeps 7 fields", quoted.length == 7);
        check("quoted buyer field intact", quoted[0].equals("Smith, John"));

        long[] fakeClock = {1767225600000L};
        RecordIdCapstone.SnowflakeGenerator snowflake =
                new RecordIdCapstone.SnowflakeGenerator(7, () -> fakeClock[0]);
        Set<Long> ids = new HashSet<>();
        boolean increasing = true;
        long previous = -1;
        for (int i = 0; i < 1000; i++) {
            long id = snowflake.nextId();
            ids.add(id);
            if (id <= previous) increasing = false;
            previous = id;
            if (i % 100 == 99) fakeClock[0] += 2;
        }
        check("snowflake 1000 distinct", ids.size() == 1000);
        check("snowflake strictly increasing", increasing);

        fakeClock[0] -= 5000;
        boolean refused = false;
        try {
            snowflake.nextId();
        } catch (IllegalStateException e) {
            refused = e.getMessage().startsWith("clock moved backwards");
        }
        check("snowflake backwards clock refused", refused);

        RecordIdCapstone.DedupStore store = new RecordIdCapstone.DedupStore();
        RecordIdCapstone.SourceRecord source = new RecordIdCapstone.SourceRecord(
                "tx-101", "src-42", "2026-01-15T10:00:00", "merch-1", new BigDecimal("1200.00"), "GHS", "Smith, John");
        boolean firstApplied = store.apply(new RecordIdCapstone.StoredRecord(111L, h1, source));
        boolean secondApplied = store.apply(new RecordIdCapstone.StoredRecord(222L, h1, source));
        check("store applies first delivery", firstApplied);
        check("store rejects duplicate hash with fresh id", !secondApplied);
        check("store size stays 1 after duplicate", store.size() == 1);

        System.out.println("passed=" + passed + " failed=" + failed);
        if (failed > 0) System.exit(1);
    }
}
```

## Step 2: what it printed
<!-- bite: 0db694a6-8ef2-4f0f-ae4a-d86b36b87485 -->

Eleven `PASS` lines — hash equal for the same input, hash length $64$, hash different one second later; quoted comma keeping $7$ fields with the buyer intact; $1000$ Snowflake ids distinct and strictly increasing under the fake clock; the backwards-clock refusal after the clock was wound back $5000$ ms; first delivery applied, duplicate hash under a fresh id rejected, store size staying $1$ — closing with `passed=11 failed=0`.

**Done when** your run prints all eleven `PASS` lines and `passed=11 failed=0`, and you can say which single-line change would flip each check to `FAIL`.

## Your project so far
<!-- bite: 44e436e2-236f-4ff7-90e8-37b17c8c5dbf -->

```text
record-id-capstone/
├── orders.csv ← the order fixture: header plus six data rows, printed in Capstone 1 Step 1
├── RecordIngest.java ← the Capstone 1 step programme: stream, parse, name, run there
├── RecordIdCapstone.java ← the assembled programme: ingest, name, stage, dedup-store, run in Capstone 2
├── schema-capstone.sql ← the SQL twin: table, conflict-safe rerun, injection pair, run in Capstone 2
├── Dockerfile ← builder and runtime stages for the assembled programme, built in Capstone 2
├── app.jar ← packaged by javac and jar locally, copied across the stage boundary in Capstone 2
├── CapstoneBench.java ← the batch sweep and lookup-shape measure, run in Step 1
└── CapstoneCheck.java ← the eleven-check hand harness, run in Step 2
```

## The Java in this lesson
<!-- bite: f1712ede-dad0-4dcc-b787-a8a99dcf23a6 -->

1. **Bench, run**: `CapstoneBench` compiled warning-free with `RecordIdCapstone` and printed $30000$ synthetic records; flushes $3000 > 300 > 30$ with applied invariant at $30000$ in both rounds (exact, arithmetic); elapsed specimens $23/16/16$ ms then $21/9/11$ ms (inequalities only, this machine); lookup pair setHits $5000$ at $0$ ms against listHits $5000$ at $131$ ms.
2. **Harness, run**: `CapstoneCheck` printed `passed=11 failed=0` — hash stability and length, quoted-field intactness, $1000$ distinct increasing Snowflake ids, backwards-clock refusal, duplicate-hash rejection under a fresh id. JUnit spellings remain labelled fragments: the bounded cache search this phase found no JUnit jar (BOM POMs only, the batch-4 verdict).
3. **Extraction, stated in About**: the programmes of Capstone lessons 1–3 were extracted from the lesson texts, recompiled with `javac -Xlint:all` in a clean folder, and re-run; the byte-identity verdict against the `/tmp` originals is recorded below with the re-run results.

## Common pitfalls and traps
<!-- bite: fea268e6-70c9-4b15-ad02-0e4ffe412c19 -->

1. **Promoting a specimen to a law.** Round 2's $9 < 11 < 21$ ms did not survive as an ordering principle — the middle batch winning once is a tasting, not a scale reading.
2. **Tuning the invariant away.** A batch size that applies $29999$ records is not faster; it is wrong. Applied counts are checked beside every elapsed figure.
3. **Benchmarking the wrong flush.** In-memory staging flushes are loop boundaries; the database round-trip saving is arithmetic from Capstone 2's lesson, not a timing this bench measured.
4. **Testing a copy instead of the assembly.** The harness calls `RecordIdCapstone`'s own parser, hash, generator and store, so a pass proves the shipped shapes.

## Common pitfalls and traps: continued
<!-- bite: 03822f84-aa7a-46c9-9ebc-72477aacd534 -->

5. **Counting timer granularity as precision.** The set lookup printed $0$ ms — that is "below the millisecond division", reported as an inequality, not a zero-cost claim.
6. **Printing the lesson instead of running it.** A programme typed into a lesson but never extracted and re-run can drift by one character and still read beautifully; extraction is the check that closes that gap.

## Check your understanding
<!-- bite: 1a0dd456-f77e-450b-8f34-8f36b1c7f7be -->

Try each one before you open the answer.

1. <!-- q: exact id="17be17bb" answer="300" -->
   $30000$ records stage at batch size $100$ with a tail flush and no remainder. Type the flush count.

   <details><summary>Answer</summary>

   $300$. One step at a time: flushes $= 30000 / 100 = \mathbf{300}$ — the middle row of the sweep, exact in both rounds.

   </details>

2. <!-- q: mcq id="1ac677a9" -->
   Round 2 printed elapsed $21$ ms at batch $10$, $9$ ms at batch $100$, $11$ ms at batch $1000$. What may the lesson claim from that?

   - [ ] Batch size $100$ is the fastest batch size, proven
   - [x] On this machine, in round 2, the middle batch finished first — a specimen inequality, since round 1 tied the top two sizes
   - [ ] Elapsed time falls as batch size rises, always

   <details><summary>Answer</summary>

   A specimen, stated with its round attached. Round 1 printed $16$ ms for both larger sizes, so no elapsed ordering survived both rounds; the guaranteed quantities are the flush counts $3000 > 300 > 30$.

   </details>

3. <!-- q: gap id="c238d1d6" answers="passed=11 failed=0" -->
   The harness closes with the exact line ___.

   <details><summary>Answer</summary>

   `passed=11 failed=0`. Eleven named checks — three hash, two parser, three generator, three store — each printed `PASS` before the tally, from Step 2's run.

   </details>

4. <!-- q: open id="3d50d27d" -->
   The list-scan lookup found all $5000$ hashes in $131$ ms while the set lookup printed $0$ ms. State the honest claim, including the $0$.

   <details><summary>Answer</summary>

   Model answer: on this machine and run, the set lookup was faster than the list scan for $5000$ hashes — an inequality between two specimens, with the set's $0$ ms meaning below the programme's millisecond division rather than literally instantaneous. Both shapes returned $5000$ hits, so the invariant held and the timing comparison is legitimate; a rerun may print different milliseconds, and the claim survives as long as the ordering does.

   </details>

5. <!-- q: exact id="420c536e" answer="30000" -->
   The sweep applies $30000$ synthetic records at batch sizes $10$, $100$ and $1000$. Type the applied count that must hold at every size.

   <details><summary>Answer</summary>

   $30000$. One step at a time: batching changes flush groupings only; the store still sees every record exactly once; applied $= \mathbf{30000}$ at all three sizes — the invariant beside the elapsed specimens.

   </details>

6. <!-- q: mcq id="6dc91ec5" -->
   Why does the harness compile together with `RecordIdCapstone.java` instead of testing its own copies of the parser and generator?

   - [ ] To save typing lines in the lesson
   - [x] So a pass proves the assembled programme's actual shapes — a drifted copy could pass while the shipped programme fails
   - [ ] Java forbids two classes with the same method names

   <details><summary>Answer</summary>

   Testing the assembly, not a copy. `CapstoneCheck` calls `RecordIdCapstone.splitCsv`, `computeHash`, `SnowflakeGenerator` and `DedupStore` directly, so any regression in the Capstone 2 programme flips a check here.

   </details>

## Check your understanding: worked problems
<!-- bite: c1874881-d1b4-4d3d-bb56-d5aaf32cd57f -->

1. <!-- q: exact id="3cdc33e8" answer="30" -->
   $30000$ records stage at batch size $1000$ with no remainder. Type the flush count.

   <details><summary>Answer</summary>

   $30$. One step at a time: flushes $= 30000 / 1000 = \mathbf{30}$ — against $3000$ at batch size $10$, the hundredfold collapse the sweep printed.

   </details>

2. <!-- q: exact id="f6dd2ec8" answer="12" -->
   A harness adds a twelfth check, "store rejects a duplicate generated id", and it passes. Type the closing tally's passed count.

   <details><summary>Answer</summary>

   $12$. One step at a time: passing checks $= 11$; one more passing check adds $1$; passed $= 11 + 1 = \mathbf{12}$, failed still $0$ — the tally format is `passed=<count> failed=<count>`.

   </details>

3. <!-- q: mcq id="8404e1d7" -->
   Extraction recompiles the lesson texts' programmes in a clean folder and they all run with the same counts. What has been proven, and what has not?

   - [ ] Everything, including the JDBC and compose fragments
   - [x] The printed Java programmes are the programmes that run, with their counts; fragments stay fragments and claim nothing
   - [ ] The elapsed times from the authoring run will reproduce on your machine

   <details><summary>Answer</summary>

   The printed programmes compile and reproduce their counts under `javac -Xlint:all` — that is the extraction verdict in About. Fragments (JDBC spellings, JRE swap, compose) were never claimed run, and elapsed specimens are this-machine inequalities whose exact values will differ.

   </details>

4. <!-- q: open id="ef9aab06" -->
   A rerun of the bench prints batch $1000$ elapsed at $8$ ms, faster than batch $100$ at $15$ ms, reversing round 2's order. State what this does to the lesson's claims.

   <details><summary>Answer</summary>

   Model answer: nothing to the guaranteed claims — flushes still read $3000 > 300 > 30$ and applied still reads $30000$, because those are arithmetic. The elapsed ordering was only ever a specimen inequality from the authoring machine's rounds, and the lesson framed it that way in advance; a reversed specimen is the expected behaviour of a noisy measurement, reported as such, never as a contradiction.

   </details>

## Practice, not just theory
<!-- bite: b1bb9ea4-4fa2-4195-9f14-9652970cfea3 -->

1. Add a fourth batch size ($500$) to the sweep, predicting its flush count ($60$) in a comment before running; print both rounds.
2. Break one harness check on purpose — expected hash length $63$ — quote your `FAIL` line and the non-zero exit, then restore it and re-run to $11/0$.
3. Write the compose fragment Capstone 2 left as a task, with the volume survival lines stated, and label it a fragment in its own comment.

**Done when** your new batch size prints $60$ flushes with applied still $30000$, your deliberately broken harness shows its `FAIL` and exit code, and your compose fragment names its own fragment status.

## Tradeoffs, limits and extensions
<!-- bite: 94438776-42d3-4989-85ba-0f04018dc3b0 -->

Run here: the bench sweep with exact flush counts and invariant applied counts, specimen elapsed inequalities, the lookup-shape pair, and the eleven-check harness against the assembled programme. Labelled fragments: JUnit and Testcontainers spellings (no JUnit jar in the bounded search), and every timing beyond this machine's specimens. The tradeoffs are the discipline's: exact counts buy durable claims at the price of a slower staging loop to measure honestly; specimen inequalities buy real signal at the price of never rounding them into a law; a hand harness buys proof on the machine that exists at the price of staying a stand-in until a JUnit jar is actually present.

## Before moving on
<!-- bite: 144e34d9-aa68-49d5-8450-6e73b7b99f7c -->

Flush counts collapse exactly as arithmetic promised, elapsed times refused to become a law and were reported as specimens, and eleven checks prove the pieces of the assembly. The capstone's last discipline is the one that protects all the others: the printed text must be the run code. That extraction has been performed for this lesson's programmes; its verdict is recorded in About, with the rerun counts.

**Next:** [[languages/01-java/interview/04-applied-systems-and-capstone|Applied Systems & Capstone]] (the interview bank, file 04) and the projects behind the spine — `record-id-generator-java` and `direct-debit-sandbox-java`. The subject's taught sequence is complete; what remains is saying it out loud under questioning.

## Related
<!-- bite: 2664420e-cb36-4565-aaa1-7fa0dcb066ef -->

- [[languages/01-java/06-applied-systems/06-capstone-2-store-idempotently-and-package|Capstone 2: Store Idempotently and Package It]] — the assembled programme measured and tested here
- [[languages/01-java/03-tooling/04-testing|Testing]] — the pyramid and JUnit shapes the hand harness stands in for
- [[languages/01-java/06-applied-systems/03-batch-processing-and-performance|Batch Processing & Performance]] — the chunking arithmetic this sweep re-examines
- [[languages/01-java/interview/04-applied-systems-and-capstone|Applied Systems & Capstone]] — the bank file where these measured shapes are asked out loud

## About this lesson
<!-- bite: b5c1ce7f-c8ff-403c-92e5-e9e4cc38571c -->

- **Source:** the SIWES spine's batching and dedup shapes re-measured on the capstone assembly; testing shapes from [[languages/01-java/03-tooling/04-testing|Testing]], with the hand harness as the labelled stand-in.
- **Run-verified (authoring build):** `CapstoneBench` and `CapstoneCheck` compiled with `RecordIdCapstone.java` under `javac -Xlint:all` (no warnings) in `/tmp/opencode/java-capstone` and ran: bench — $30000$ synthetic records, round 1 elapsed $23/16/16$ ms and round 2 $21/9/11$ ms at batch sizes $10/100/1000$, applied $30000$ and flushes $3000/300/30$ in every row, lookup `setHits=5000 setMs=0 listHits=5000 listMs=131`; harness — eleven `PASS` lines closing `passed=11 failed=0`, exit $0$. Elapsed figures are this-machine specimens, claimed in the text only as inequalities from those runs; the picture asserts the counts and the specimen ordering of that run via `scripts/diagrams/java_course.py`.
- **Extraction verdict:** all seven printed files (`orders.csv`, `RecordIngest.java`, `RecordIdCapstone.java`, `schema-capstone.sql`, `Dockerfile`, `CapstoneBench.java`, `CapstoneCheck.java`) were extracted back out of the Capstone 1–3 lesson texts into a clean folder and compared byte for byte with the `/tmp/opencode/java-capstone` originals first built and run — **byte-identical, all seven, no drift to fix in the text**. The extracted folder recompiled with `javac -Xlint:all` with no warnings and re-ran: ingest summary $6/5/4/5/1$, passes applied $4$ then $0$ with totals GHS $2000.00$ / USD $1750.00$, harness `passed=11 failed=0`, bench applied $30000$ with flushes $3000/300/30$ in both rounds and the lookup pair again $5000$ hits against $5000$ — elapsed specimens differed slightly on the rerun ($18/10$ ms where the authoring run printed $16/11$; list scan $137$ ms against $131$), counts identical, which is the specimen discipline working as taught. The one unnamed Java fence in Capstone 2 is the labelled JDBC fragment and was correctly not extracted or compiled.
- **Fragments and not run, labelled:** JUnit/Testcontainers spellings (bounded search of `~/.gradle/caches/modules-2/files-2.1/` found no JUnit jar this phase — BOM POMs only); elapsed-time laws (none claimed); the compose fragment (a Practice task, not run).
- **Level:** Advanced (measurement discipline over the full assembly). **Covers:** the batch sweep with guaranteed flush arithmetic beside specimen elapsed inequalities, the dedup lookup-shape pair, the eleven-check hand harness over the assembled programme's own shapes, and the extraction discipline that proves printed programmes are the run programmes.
