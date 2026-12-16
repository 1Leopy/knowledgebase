---
id: 4fc39081-b2d7-478b-9cd5-d2b5cae2ae8b
kind: interview-bank
---

# Java Interview Questions: Applied Systems and the Capstone

This is the round where the SIWES pipeline stops being a topic list and becomes a story: idempotency keys that survive redelivery, Snowflake ids under a bending clock, queue receipts, batch arithmetic, bound JDBC values, packaging — and the record-id pipeline walked end to end, with measured numbers you can defend and labels for what was modelled rather than run.

## Idempotency and naming

### Idempotency keys, end to end
<!-- q: interview id="4d718b08" level="intermediate" hot="2" -->

How do you make a record pipeline idempotent when the same delivery can arrive twice, and where exactly does the duplicate get caught?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The surrogate id is freshly generated on every attempt, so by construction it cannot recognise a re-run; dedup identity has to live somewhere else.
- Compute a deterministic business-key hash over the fields that identify the source record (for example `SHA-256(sourceTxId|sourceId|sourceDate)`, $64$ hex characters) and give it its own unique constraint.
- The first delivery applies and stores the hash; a redelivery or a whole-file re-run recomputes the same hash, hits the unique constraint, and is handled as a logged no-op — distinct in the catch logic from a primary-key collision, which regenerates and retries.
- The hash must be saved atomically with the effect it guards, or guarded by the constraint itself, or the race you tried to close is still open.
- Asking the database gives the same shape in SQL: an insert guarded by `ON CONFLICT (source_hash) DO NOTHING`, where the rerun inserts $0$ rows instead of doubling the table.

**Follow-up:** Show me the counters. What does your own run print for a first pass and for a re-run?

**Detail worth adding:** The capstone run over `orders.csv` printed pass 1 `applied=4 skippedDuplicates=1 bad=1`, then pass 2 `applied=0 skippedDuplicates=5 bad=1`, store size $4$ at both ends, totals GHS $2000.00$ and USD $1750.00$; the SQL shape beside it inserted $4$ rows, then the conflict-safe rerun reported `INSERT 0 0` and the count stayed $4$. The lesson run behind the design shows the miniature: three deliveries of two records applied exactly twice (`applied=2 skippedDuplicates=1`). End state identical after one run or a hundred runs is the definition doing its work.

**Revise:** [[languages/01-java/06-applied-systems/02-id-generation-and-idempotency|ID Generation & Idempotency]], [[languages/01-java/06-applied-systems/06-capstone-2-store-idempotently-and-package|Capstone 2: Store Idempotently and Package It]].

</details>

### Snowflake ids and a backwards clock
<!-- q: interview id="9196e71d" level="advanced" hot="1" -->

Walk me through a Snowflake-style generator. What happens when the clock moves backwards?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The $64$-bit shape is $41$ bits of millisecond timestamp, $10$ bits of worker id and a $12$-bit per-millisecond sequence — $4096$ ids per millisecond per worker, sortable, coordination-free across machines via the worker bits.
- Inside one millisecond the sequence counts, so distinctness is by construction rather than by probability; a new millisecond resets the sequence to $0$.
- If the sequence exhausts inside a millisecond, the generator waits for the next millisecond instead of wrapping onto ids already handed out.
- If the clock reads earlier than the last timestamp used, the generator refuses to mint — throwing rather than producing duplicate or out-of-order ids silently.
- The clock is injected (`LongSupplier`), which is what makes the refusal testable: wind a fake clock backwards on purpose and watch the guard fire.

**Follow-up:** Refuse, wait, or borrow time from the future — which policy do you defend, and what does each risk?

**Detail worth adding:** Refusing turns a silent data-corruption bug into a loud, alertable failure; waiting can spin for the whole skew; borrowing time from the future keeps ids unique but breaks the timestamp's meaning and can collide when the real clock catches up. The runs show the guard firing exactly as designed: $10000$ generated and $10000$ distinct under a fake clock, then `clock moved backwards by 4998 ms; refusing to generate` when the clock was wound back $5000$ ms from its advanced position — the millisecond figure is clock-position-dependent, the refusal is the contract.

**Revise:** [[languages/01-java/06-applied-systems/02-id-generation-and-idempotency|ID Generation & Idempotency]], [[languages/01-java/06-applied-systems/05-capstone-1-ingest-and-name-every-record|Capstone 1: Ingest and Name Every Record]].

</details>

## Queues, batches and the store

### Ack, redelivery and the dead letter queue
<!-- q: interview id="732db0e8" level="intermediate" hot="2" -->

What do ack, nack with requeue, and nack without requeue actually do to a message — and what is the poison-pill failure?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Ack deletes the message: it is the receipt that processing finished, sent only after the work is safely stored.
- Nack without requeue routes the message to a dead letter queue (DLQ) instead of discarding it, so a permanently bad record survives inspectable and replayable after the cause is fixed.
- Nack with requeue returns the message to the front of the queue for immediate redelivery — correct for genuinely transient failures such as a momentarily unreachable database.
- A consumer that crashes holding an unacked message has that message redelivered, possibly to a different consumer: delivery is at-least-once, so the write path must be idempotent.
- Requeueing a message that can never succeed is the poison pill: identical failure, full-speed redelivery, every message behind it starved.

**Follow-up:** Where have you actually observed that behaviour from a broker?

**Detail worth adding:** Say it plainly: in this vault the mechanics were modelled and run over a plain-Java fake broker — publish $4$, ack leaves queue $3$ and unacked $0$, nack-to-DLQ holds `bad-row` at DLQ size $1$, a crash redelivers `row-2` with its original tag, and the capped poison loop delivered $2$ times in a row. A scratch `rabbitmq:4-alpine` container answered `rabbitmq-diagnostics ping`, but the bounded Gradle-cache search found no Java AMQP client jar, so no Java-to-broker flow is claimed observed; the `channel.*` spellings are labelled fragments. That split — modelled mechanics, fragment spellings — is the honest answer, and interviewers reward stating it unprompted.

**Revise:** [[languages/01-java/06-applied-systems/01-messaging-with-rabbitmq|Messaging with RabbitMQ]].

</details>

### Batch sizing and the duplicate-key rebuild
<!-- q: interview id="a72b4ce0" level="intermediate" hot="2" -->

How do you size bulk-load batches, and what happens to a unique index you dropped for load speed when a duplicate slipped in?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- One insert per row means one round-trip, one transaction and one disk flush per row; chunking collapses trips from $N$ to $N$ over batch size.
- The arithmetic at the projects' scale: $500000$ rows at batch size $500$ is $1000$ batched trips instead of $500000$, and at roughly $2$ ms a trip the naive total is $1000000$ ms, which is $1000$ s of arithmetic — labelled modelled, not a timing measured on this machine.
- `addBatch` compiling is not proof the driver combined anything: without the MySQL driver's rewrite flag the batch can silently execute as $N$ individual inserts behind a green log.
- For a one-time load, drop the secondary unique index, load with no per-row index maintenance, then rebuild it once by sorting all keys bottom-up.
- The rebuild is the safety property: it either succeeds cleanly or fails loudly naming the duplicated key, instead of silently corrupting a supposedly-unique structure the way `UNIQUE_CHECKS=0` (validation off, index still written) can.

**Follow-up:** Your rebuild just failed naming a key. What are your next three moves?

**Detail worth adding:** The SQL-verified run showed the whole arc: a multi-values insert put $5$ rows totalling $150.00$ in one statement; with the unique index dropped a duplicate hash loaded without complaint ($6$ rows); rebuilding then refused with `Key (source_hash)=(h1) is duplicated.` The moves are: quarantine or delete the duplicate rows deliberately, rebuild again, and only then treat that constraint as the guard it claims to be — and know that the strategy table flips the choice for production re-runs, where the constraint stays and duplicate tolerance is built into the insert instead.

**Revise:** [[languages/01-java/06-applied-systems/03-batch-processing-and-performance|Batch Processing & Performance]].

</details>

### JDBC connection and statement lifecycle
<!-- q: interview id="ef5b97d6" level="intermediate" hot="1" -->

Walk me through the lifecycle of a JDBC connection and statement in production code. What do you close, and what do you borrow?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- You borrow a connection from a pool rather than opening one per operation: opening pays the TCP handshake, authentication and session setup every time.
- You prepare the statement once with `?` placeholders, bind values by position (`setString`, `setBigDecimal`), execute, and read the result set while the connection is still borrowed.
- Resources close in reverse order — result set, statement, then the connection handed back to the pool — which try-with-resources states in the code so an exception cannot skip the return.
- Returning to the pool is not destroying: the pool keeps the connection open for the next borrower, which is the whole saving.
- Pool sizing is a measured signal, not a guess: threads queueing on borrow (`waiting > 0` in pool stats) means the pool is smaller than the concurrent DB workers it serves, with headroom owed to migrations at startup.

**Follow-up:** The pool is exhausted at $10$ under $12$ consumer threads. What breaks, and where would you see it first?

**Detail worth adding:** Borrowers block, latency piles up behind the borrow call, and the pool's waiting count is the first instrument that says so — before any thread dump. The spellings in this subject stay labelled fragments for an honest toolchain reason: the bounded search of the local Gradle cache found no PostgreSQL driver jar, no HikariCP and no Flyway jar, so the SQL underneath was run for real against scratch Postgres while every `java.sql` spelling is presented as the fragment it is. Naming what you did not run is part of the answer.

**Revise:** [[languages/01-java/04-persistence/01-jdbc-and-data-modeling|Persistence & Data Modeling]].

</details>

### The injection pair: 4 rows versus 0 rows
<!-- q: interview id="03208663" level="intermediate" hot="2" -->

Someone builds a lookup by concatenating the merchant id into the SQL string. What does that buy an attacker, and what does the prepared form do with the same string?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Concatenation makes the value part of the SQL text, so the database parses attacker input as syntax: the classic `' OR '1'='1` turns a one-merchant `WHERE` into a condition true for every row.
- A prepared statement sends the shape with `?` placeholders and binds values separately, so the database parses the shape once and treats bound values as data, never as SQL.
- The same attack string therefore matches every row concatenated and no rows prepared — the pair of counts is the whole lesson in two numbers.
- Prepared statements are not input validation and do not replace it: they stop injection, while type checks and allow-lists still own the question of whether a value is sensible.
- String-built SQL anywhere near user input is a review-blocking defect, however convenient it looked.

**Follow-up:** Give me the numbers from a run, not the theory.

**Detail worth adding:** SQL-verified on scratch Postgres, twice: in the persistence lesson the concatenated attack matched $4$ rows (`concat attack rows=4`) while the prepared `EXECUTE` with the identical attack string matched $0$ rows, and the same prepared lookup for a real merchant returned its $2$ rows. The capstone table reproduced the pair exactly — $4$ concatenated, $0$ prepared, $2$ for `merch-1`. Label carried honestly: the counts are SQL-verified via `psql`, because no PostgreSQL JDBC driver jar exists in the local cache to run the `PreparedStatement` spelling against.

**Revise:** [[languages/01-java/04-persistence/01-jdbc-and-data-modeling|Persistence & Data Modeling]], [[languages/01-java/06-applied-systems/06-capstone-2-store-idempotently-and-package|Capstone 2: Store Idempotently and Package It]].

</details>

## Packaging, synthesis and tails

### Multi-stage Docker builds, honestly labelled
<!-- q: interview id="11b747c1" level="intermediate" hot="1" -->

Why build a Java image in two stages, and what exactly crosses from the first stage into the second?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Stage one is a builder: the full JDK compiles the sources and packages one jar (`javac`, then `jar --create --main-class`), with the source tree and build caches living only there.
- Exactly one file crosses into stage two: `COPY --from=builder` carries the compiled jar alone — no sources, no JDK, no caches in what ships.
- Stage two is the runtime: a JRE base (or, locally, the one pulled base) whose whole job is `ENTRYPOINT ["java", "-jar", "app.jar"]` in exec form, so the JVM is PID $1$ and receives daemon signals directly, with no shell in between.
- The payoff of the boundary is a smaller runtime image and a smaller attack surface; the babel of volumes beside the app belongs to the database and broker services in compose, where `down` keeps named volumes and only `down -v` deletes them.
- A descriptor ceiling is part of packaging too: a broker at the kernel-default $1024$ file descriptors rejects connections at the kernel, fixed by `ulimits.nofile` with soft and hard both raised ($65536$ in the lesson fragment).

**Follow-up:** Did you actually build the image, or is that a Dockerfile you have only read?

**Detail worth adding:** Both halves, labelled: the builder stage's commands were run for real locally (`javac -Xlint:all`, jar packaged, `java -jar` printed its lines), and in the beast phase the single bounded pull of `eclipse-temurin:21-jdk-alpine` succeeded where the earlier batch's attempt had timed out, so an image was built and run for real — $372$ MB, because the runtime stage locally reused that same JDK base under the one-pull bound. The production swap of the runtime line to a JRE base remains a labelled fragment, stated as such rather than borrowed. Claiming exactly the half you ran is the answer.

**Revise:** [[languages/01-java/06-applied-systems/04-docker-for-java-apps|Docker for Java Apps]], [[languages/01-java/06-applied-systems/06-capstone-2-store-idempotently-and-package|Capstone 2: Store Idempotently and Package It]].

</details>

### Walk me through the record-id pipeline
<!-- q: interview id="9b426f75" level="advanced" hot="2" -->

Walk me through your record-id pipeline, from the file landing to a row somebody can query — and where each design decision earns its keep.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Ingestion streams the CSV line by line, so memory stays flat at any file size; a quote-tracking parser keeps a buyer like `Smith, John` in one field instead of shifting every later column by one.
- Every parsed record gets two names for two jobs: a Snowflake-shaped surrogate id (sortable, coordination-free, distinct by sequence construction) and a deterministic SHA-256 business-key hash over its identifying fields.
- The store applies records through the hash's unique constraint, so a redelivered record or a reopened file is a handled no-op — the capstone's second pass applied $0$ and skipped $5$ duplicates.
- Work moves in chunks with a tail flush: staging collapses round-trips, and the partial batch at end of file flushes on the timer instead of sitting buffered forever.
- Bad rows are counted and refused at parse time (the capstone file's `NOTANUMBER` amount), never silently coerced into a neighbouring column.
- Packaging closes the loop: one jar built in a builder stage, only that jar shipped, database and broker beside it with their data on volumes that outlive containers.

**Follow-up:** The pipeline is down at 2 a.m. and throughput halved. Which stage do you instrument first, and why?

**Detail worth adding:** Name the instrument per stage instead of guessing: rows read and bad-row count at ingestion (parser), hash distinct-versus-delivered counts at naming (dedup), flush count and tail age at staging, pool waiting and grouped sums at the store, consumer lag ahead of the broker. The measured miniature keeps the story honest: $6$ rows read, $5$ parsed, $4$ distinct hashes, $5$ distinct generated ids and $1$ bad row on the way in; $4$ applied then $0$ applied on the re-run; totals GHS $2000.00$ and USD $1750.00$ at the store. A walkthrough with counts at every seam is what separates an operated pipeline from a diagram of one.

**Revise:** [[languages/01-java/06-applied-systems/05-capstone-1-ingest-and-name-every-record|Capstone 1: Ingest and Name Every Record]], [[languages/01-java/06-applied-systems/06-capstone-2-store-idempotently-and-package|Capstone 2: Store Idempotently and Package It]], [[languages/01-java/06-applied-systems/07-capstone-3-measure-it-and-prove-it|Capstone 3: Measure It and Prove It]].

</details>

### Good throughput, bad tail
<!-- q: interview id="f3d68850" level="advanced" hot="1" -->

Average throughput looks healthy but the last records of every file land minutes late. Diagnose it like an applied-systems problem, not a JVM one.

<details><summary>Strong answer</summary>

**Strong answer covers:**

- Suspect the partial-batch tail first: a file whose row count is not a clean multiple of the batch size leaves a remainder that a size-triggered flush never fires for, sitting buffered and unacked — the $50$-row tail is the shape to name.
- The fix is a timed flush on a scheduler that writes whatever is buffered on an interval regardless of size, which is also why two threads touching one buffer need the synchronisation story told straight.
- Suspect intake second: prefetch sized at exactly one batch idles the consumer through every database flush; double buffering (`2 ×` batch size admitted unacked) overlaps the next intake with the current flush, at the price of doubled crash-redelivery exposure.
- Suspect the store third: lock contention on shared index pages caps useful concurrent batch writers (the projects put it around $4$–$8$ against one MySQL instance), so beyond that, added consumers queue on the database.
- Measure per stage — tail age, flush intervals, consumer lag, pool waiting — the same name-the-instrument method as the file-02 p99 question, pointed at pipeline seams instead of GC pauses.

**Follow-up:** Prefetch is $500$ and batch size is $500$. What number do you change, to what, and what does the change cost you on a crash?

**Detail worth adding:** Double buffering sets prefetch to $2 \times 500 = 1000$ unacked admitted, so the next batch arrives while the current flush runs; the cost is redelivery exposure doubling on a crash holding unacked work — which the idempotent write path already makes safe, and that pairing is the applied point. Modelled arithmetic, labelled as such: $12$ messages round-robined over $3$ competing consumers deal $4$ each, and the tail $10050 = 20 \times 500 + 50$ leaves its $50$ rows for the timed flush. The JVM-side tail (GC pauses, lock contention inside the process) belongs to the file-02 p99 method; this question is won by finding the seams the JVM cannot see.

**Revise:** [[languages/01-java/06-applied-systems/01-messaging-with-rabbitmq|Messaging with RabbitMQ]], [[languages/01-java/06-applied-systems/03-batch-processing-and-performance|Batch Processing & Performance]], [[languages/01-java/06-applied-systems/07-capstone-3-measure-it-and-prove-it|Capstone 3: Measure It and Prove It]].

</details>

### The CSV parser that shifted every amount
<!-- q: interview id="480766cc" level="intermediate" hot="1" -->

Your loader throws `NumberFormatException` on amounts, deep in the pipeline, on rows that look clean in the file. Where is the bug?

<details><summary>Strong answer</summary>

**Strong answer covers:**

- The naive move — strip the quotes, then `split(",")` — breaks the moment any field legitimately contains a comma: `"Smith, John"` becomes two fields, and every field after it shifts index by one.
- The amount position then receives a name fragment (` John`) or a currency code, and `new BigDecimal(...)` throws far from the comma that caused it, which is why the stack trace misleads.
- The fix is a quote-tracking parser: toggle an in-quotes flag on `"`, split only on commas seen while not in quotes, and the quoted field arrives intact.
- A real parser also has a stated edge: escaped quotes inside a quoted field are where the lesson's simple tracker differs from a full RFC-style parser, and saying so beats pretending completeness.
- Rows that still fail parsing (a non-numeric amount in a numeric column) are counted and refused at the boundary, with the row named — a bad-row counter, not a silent skip.

**Follow-up:** Why not read the whole file into a list and parse it there? What does streaming buy you that the list gives up?

**Detail worth adding:** The measured pair: naive splitting of `"Smith, John",GHS,12500.50` gave $4$ fields with `[1]` holding ` John`, and the amount parse threw `NumberFormatException` quoted from the real run; the quote-aware parser returned $3$ fields and amount $12500.50$. The capstone file replayed the shape at pipeline scale: $6$ rows read, $5$ parsed with the quoted buyer intact, $1$ bad amount refused by name. Streaming buys the flat heap — one line resident at a time whether the file is $1$ MB or $100$ GB — while the list spends a row object per row forever; streaming is the memory strategy, chunking is the throughput strategy, and confusing them is how a loader ends up flat-heap and still slow.

**Revise:** [[languages/01-java/06-applied-systems/03-batch-processing-and-performance|Batch Processing & Performance]], [[languages/01-java/06-applied-systems/05-capstone-1-ingest-and-name-every-record|Capstone 1: Ingest and Name Every Record]].

</details>
