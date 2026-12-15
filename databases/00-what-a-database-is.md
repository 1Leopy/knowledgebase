---
id: 9750bed2-c86f-4e68-af45-77410ab78dfc
---

# What a Database Is

You keep lists in files — so why do files fall apart when two people, a crash and a search arrive together?

## Before you start
<!-- bite: add4c6a0-1598-4152-a1e8-aeedd5eacad3 -->

You need nothing for this lesson. If you have ever saved a text file, a spreadsheet or a notes app, you already know every idea here in everyday form.

After this lesson you will be able to:

1. name the six problems files give you, and what a database does instead;
2. say what the four ACID promises mean in plain words;
3. tell an OLTP job (one small order) from an OLAP job (a huge report) and say which storage each wants;
4. pick a sensible first database for a new project, and say when you would add another.

## What a database is
<!-- bite: 41bae86c-49c7-4fec-a962-6cc80887ba59 -->

A database is a program that stores information and lets you find it, change it and keep it safe, even when many people use it at once. Your bank balance, your WhatsApp messages and the menu of an online food shop all sit in one. So why not just save them in ordinary files? This lesson answers that, and it's the first lesson of the course: you don't need to know anything about databases or SQL yet.

![Files give you six recurring problems, and a database is the bundle of answers: locking and transactions for rival writers, a write-ahead log for power cuts, indexes for finding rows, pages and a buffer pool for data bigger than memory, atomicity for transfers, and declared constraints for the rules.](images/db-00-files-vs-database.svg)

## Think of it like this
<!-- bite: c59c36b1-c48e-4283-a3c2-7f4c5d18ae2a -->

Imagine the busiest desk in a market office. Traders shout orders at the clerk all day, the phone rings, and twice the power has flickered. A good clerk does not keep one notebook that everyone scribbles in: she keeps one orderly ledger, writes each confirmed order down in full before she says yes, can find any trader's page in seconds, and never leaves a transfer half-written because the lights went out. That clerk, with a perfect memory and no lunch breaks, is roughly what a database is.

**Where the analogy stops working.** A clerk can only serve one queue nicely, and a real database also has to be fast on a computer's disk, safe when the whole machine dies, and right when thousands of clerks (programs) work at once. Those extra hard parts are the rest of this course.

## Terms used in this lesson
<!-- bite: cb6774e0-3c53-4ae9-ab24-e39da06b61d5 -->

1. **Database**: This is a program that stores information and lets you find it, change it and keep it safe. Your bank balance and a shop's orders both live in one. A database is also used for the stored information itself, so context has to tell you which meaning is meant.
2. **Row**: This is also called a **record**. It is one entry in a table, such as one order with its customer, date and total filled in.
3. **Transaction**: This is a group of changes that counts as one unit. Either every change in the group lands, or none of them does. Moving money between two accounts is a transaction: take it from one, put it in the other, or do neither.
4. **Index**: This is a separate, sorted lookup structure the database keeps beside a table. It answers "where is the row with this key" in a few steps instead of reading every row.
5. **Buffer pool**: This is the memory the database keeps for pages of data it is currently working with. Pages move between this memory and the disk.

## Why not just files
<!-- bite: 2ae6c3c1-6a43-4115-b8e7-1847f034eba7 -->

**Every database exists because somebody tried files first.**

Store your records as JSON on disk. Then:

**Concurrency.** Two processes write the same file. One overwrites the other, or you get a half-written file. **You need locking**, and now you're building a lock manager.

## A power cut halfway through a save
<!-- bite: 41dd0f74-d90f-4845-beac-1a054af76594 -->

Split from the opening list so each problem gets room to land; the fix named here is taught properly in [[databases/10-durability-and-recovery|Durability and Recovery]].

**Crash safety.** The power fails mid-write. **Half a record is on disk.** You need write-ahead logging and recovery. → [[databases/10-durability-and-recovery|Durability and Recovery]]

## Finding one order in a million
<!-- bite: 5b65b550-7f3d-4f3b-ae19-76e3ba1840d9 -->

The third file problem is searching. Its fix is the subject of [[databases/04-b-trees-and-indexes/index|B-Trees and Indexes]], and worked example 2 below counts the difference on a small scale.

**Finding things.** "All orders over £100 from last month" means reading every record. **You need indexes.** → [[databases/04-b-trees-and-indexes/index|B-Trees and Indexes]]

**Memory limits.** The data exceeds RAM. **You need a buffer pool and a page-based format.** → [[databases/03-storage-and-page-layout|Storage and Page Layout]]

**Atomicity across records.** Transfer money between two accounts — both writes must happen or neither. **You need transactions.** → [[databases/08-transactions-and-acid/index|Transactions and ACID]]

**Consistency rules.** "Every order must reference a real customer." **You need constraints.**

## Six problems, one bundle of answers
<!-- bite: 3b02f5a6-f6f5-41ff-b4d0-d83ebdcec18e -->

Each problem above has the same shape: the fix is machinery you would have to build, test and keep correct yourself. The next bite gathers them into the sentence this lesson is built around.

> **A database is what you get when you take those six problems seriously.** It's not a fancy file format — it's forty years of accumulated answers to problems that appear the moment more than one thing touches your data.
>
> **Which is the argument against writing your own.** Not that it's hard to start; it's that you will re-derive all six, badly, over years. → [[build-your-own-shit/06-your-own-database|build-your-own-database]] exists to make that concrete, and its own "where to stop" section is the honest version of this argument.

## Worked example 1: two writers, one stale copy
<!-- bite: 4c6a0975-386e-4555-8285-fa1501d466e0 -->

**Formula.** Final file = whichever copy saves last, unchanged.

**Knowns:** an orders file holding orders 1 and 2. Writer A opens it, adds order 3 and saves. Writer B had opened the old copy earlier, adds order 4 to that stale copy and saves after A.

**Want:** the orders in the final file $= ?$

## Worked example 1 continued: two writers, one stale copy
<!-- bite: f9964e39-d343-485a-b3dc-649fafc33a79 -->

**Put in the values:** A saves **[1, 2, 3]**, then B saves its stale copy plus order 4: **[1, 2, 4]**. Order 3 is overwritten and lost — **1 of the 2 updates gone**, with no error anywhere. A database prevents exactly this with locking and transactions (lessons 08–09), so the second writer waits instead of trampling the first.

![A timeline showing the orders file starting with orders 1 and 2, writer A saving order 3, writer B then saving order 4 from a stale copy, and the final file holding orders 1, 2 and 4 with order 3 lost.](images/db-00-two-writers.svg)

## Worked example 2: scanning a million orders to find one
<!-- bite: 5fb33498-8463-477f-a2f6-364ac1a335f2 -->

**Formula.** Records examined by a scan = every record in the file.

**Knowns:** a file of 1,000,000 orders, and a question about one order.

**Want:** records examined, scan against index $= ?$

## Worked example 2 continued: scanning a million orders to find one
<!-- bite: e6e3414c-6c1a-4a44-bb91-0e8a9e016012 -->

**Put in the values:** the scan reads **1,000,000 records** and keeps one. An index walks down in **3 page reads** (root, leaf, then the table page) and examines **1 record**. That is the whole business case for indexes in one line: the answer is the same, the reading is not — and lesson 04 shows how the tree stays at a handful of pages even at a billion rows.

![A bar chart comparing records examined to find one order among 1,000,000: a file scan examines all 1,000,000 records, while an index path examines 1 record after 3 page reads.](images/db-00-scan-vs-index.svg)

## ACID
<!-- bite: c2807437-e92c-4554-b68b-5ae4687176e5 -->

**The transactional guarantees**, and they're more slippery than the acronym suggests.

**Atomicity** — all of a transaction happens, or none. **Implemented by the write-ahead log**: undo what a failed transaction did.

## Consistency: valid before, valid after
<!-- bite: 3bb7fa6a-507d-4aef-9387-4f42ccfc9d16 -->

The second promise is about your rules, and it is the odd one out: keep reading, the next bite (already in the original) explains why.

**Consistency** — the database moves from one valid state to another, where "valid" means your constraints hold.

> **The C is the odd one out.** Atomicity, isolation and durability are properties the *database* provides. **Consistency is a property of your application's rules** — the database just enforces the constraints you declared. Several database researchers have observed that C is in the acronym mostly because ACID is pronounceable.

## Isolation: neighbours do not interfere
<!-- bite: e2ae2ca1-8b83-412a-8ba7-818e959fe9ce -->

The third promise says two transactions running at the same time should not see each other half-done. It comes in grades, which is why it gets the most room in lesson 08.

**Isolation** — concurrent transactions don't interfere. **The one with degrees**, and the one people misunderstand. → [[databases/09-mvcc-and-concurrency-control/index|MVCC]]

## Durability: committed means it stays committed
<!-- bite: 954e46a5-dc63-4715-be4d-c8953ebad733 -->

The fourth promise is the everyday one: once the database says "saved", a crash a second later must not quietly un-save it. Lesson 10 shows the log that makes this true.

**Durability** — once committed, it survives a crash. **Implemented by fsync on the log.**

## The honest caveats, in plain words
<!-- bite: 4fcd1485-9ffc-40e3-97a3-ac5473dc2b39 -->

Three warnings belong with the acronym, because each promise is weaker in practice than the slogan. They are spelled out in the paragraphs that follow.

**The honest caveats:**

**Isolation is almost never full.** Most databases default to Read Committed or Snapshot Isolation, **not** Serializable. **You are probably running with anomalies your code doesn't handle.** → [[databases/08-transactions-and-acid/index|Isolation levels]]

**Durability depends on fsync actually working.** Disks lie about flushing, filesystems buffer, and virtualised storage adds layers. **"Committed" is only as strong as your weakest layer.**

**ACID is per-node.** Across machines it becomes a much harder problem. → [[architecture/04-distributed-systems/10-distributed-transactions|Distributed Transactions]]

## Worked example 3: a transfer interrupted by a crash
<!-- bite: 67001e33-b23b-4af1-a477-d355004b20f5 -->

**Formula.** Total money kept must be the same before and after, crash or no crash.

**Knowns:** account A holds 500, account B holds 300, and a transfer of 200 moves money from A to B. Total before $= 500 + 300 = 800$.

**Want:** the total after a crash at each point $= ?$

## Worked example 3 continued: a transfer interrupted by a crash
<!-- bite: 340cb246-9f15-45ea-826c-7f747738def8 -->

**Put in the values:** crash after the debit only and the accounts are 300 and 300, total **600** — 200 destroyed. Crash after the credit only: 500 and 500, total **1,000** — 200 created from nothing. Only doing both writes or neither keeps the total at **800**. That all-or-nothing is atomicity, the first ACID promise, and it is why a transfer is a transaction and not two independent saves.

![A table of a 200 transfer between account A holding 500 and account B holding 300: before the transfer the total is 800, after a debit-only crash it is 600, after a credit-only crash it is 1,000, and after both writes it is 800 again.](images/db-00-transfer.svg)

## OLTP vs OLAP
<!-- bite: f62f939d-a9c5-48eb-abcc-95cbab0fbbe0 -->

**The split that explains most of the database landscape**, and getting it wrong is the commonest architectural mistake in this area.

| | **OLTP** | **OLAP** |
|---|---|---|
| Workload | many small reads/writes | few huge scans |
| Query | "get order 12345" | "revenue by region by month" |
| Rows touched | one to a few | millions |
| Columns touched | **all of them** | **three of forty** |
| Latency target | milliseconds | seconds to minutes |
| Storage | **row-oriented** | **column-oriented** |
| Examples | Postgres, MySQL | ClickHouse, BigQuery, Snowflake, DuckDB |

## Why the storage layout follows the job
<!-- bite: 16b6a893-17d4-4558-b072-e33ba1c1475d -->

One lookup touches a whole row; one report touches three columns of two hundred million rows. The layout that serves the first wastes work on the second, and the reverse is also true.

> **The storage layout follows directly from the access pattern.** OLTP reads whole rows, so store rows together. OLAP reads three columns of forty, so **store columns together** — you read only what you need, and identical values compress enormously. **A column store can be 10–100× faster on analytical queries and terrible at fetching one row.** → [[databases/03-storage-and-page-layout|Row vs Column Storage]]

## The practical failure: reports on the shop database
<!-- bite: f4a44b60-75df-4319-9552-4b173257f330 -->

Running the report on the live shop database is the mistake this split exists to prevent. Two standard escapes follow in the original text.

**The practical failure:** running analytics on your production OLTP database. A single `GROUP BY` over a year of orders scans millions of rows, evicts the buffer pool, and **your transactional latency collapses while it runs.**

**The standard answer:** a read replica for reporting, or an ETL/CDC pipeline into a warehouse. **HTAP** systems claim to do both; treat the claim sceptically.

## Worked example 4: reading three columns out of forty
<!-- bite: e44ee283-6cde-41e2-b4c2-139f3c4f9e37 -->

**Formula.** Values read by a row store $= \text{rows} \times \text{all columns}$; by a column store $= \text{rows} \times \text{columns needed}$.

**Knowns:** a sales table with 200,000,000 rows and 40 columns. The report needs 3 columns.

**Want:** values read each way $= ?$

## Worked example 4 continued: reading three columns out of forty
<!-- bite: 3be31aa1-3657-4471-9d81-3c685ae49039 -->

**Put in the values:** row store $200{,}000{,}000 \times 40 = \mathbf{8{,}000{,}000{,}000}$ values. Column store $200{,}000{,}000 \times 3 = \mathbf{600{,}000{,}000}$ values. The column store reads **13.3 times fewer values** (40/3), before counting the better compression identical values get side by side. For one order lookup the sums flip: the row store reads 1 row, all 40 columns included, which is exactly what a checkout page asked for.

![A bar chart of values read for a revenue report over 200 million rows: a row store reading all 40 columns reads 8,000,000,000 values, while a column store reading only the 3 needed columns reads 600,000,000 values.](images/db-00-columns-read.svg)

## The landscape
<!-- bite: 17dda77f-d9f1-4d89-8abe-5220a790c675 -->

| Family | Model | Good at | Weak at |
|---|---|---|---|
| **Relational** | tables, SQL | **general purpose**, joins, integrity | horizontal scale, flexible schema |
| **Document** | JSON docs | aggregates fetched together, flexible schema | joins, cross-document consistency |
| **Key-value** | K→V | **speed**, caching, sessions | queries other than "by key" |
| **Wide-column** | partitioned rows | **write throughput**, time series | ad-hoc queries, joins |
| **Graph** | nodes and edges | **traversals**, relationships | scans, aggregates |
| **Search** | inverted index | **full-text**, faceting | as a source of truth |
| **Time-series** | timestamped points | **append-heavy**, retention, downsampling | updates |

**Full tours of each are in the [[databases/engines/index|engine subjects]], one per product.**

## The default: start relational
<!-- bite: a0f1b157-8b90-4230-8950-5824d7f936bd -->

The table above is a menu, not an instruction to buy everything on it. The reasoning for the usual starting point follows, with the Postgres footnote that closes the argument.

> **The default should be a relational database**, and the reason isn't conservatism. **You usually don't know your access patterns yet.** A relational schema plus indexes supports queries you haven't thought of; a document or wide-column model bakes today's access pattern into the storage layout, and changing it later means a migration.
>
> **Postgres in particular has absorbed most of the specialised use cases** — JSONB for documents, full-text search, PostGIS for geospatial, `pg_trgm` for fuzzy matching, TimescaleDB for time series, and arrays. **"Just use Postgres" is a defensible default for most systems**, and running one database well beats running four badly.

## When to reach for something else
<!-- bite: 42b7db37-51ea-4a52-8e04-2f1a20197c56 -->

The default is relational; these are the measured reasons to leave it. Each bullet names the need first and the system second, which is the order the decision should happen in.

**When you genuinely need something else:**

- **Redis** — you need sub-millisecond reads on hot data, or you need the data structures (sorted sets for leaderboards, streams for queues)
- **Cassandra/ScyllaDB** — write throughput beyond what one node can take, with a known partition key
- **Elasticsearch** — real full-text relevance ranking, not `LIKE '%foo%'`
- **A graph database** — traversals of unbounded depth are the *primary* query. Recursive CTEs handle shallow cases fine
- **A column store** — analytical scans over hundreds of millions of rows

## Using several databases at once
<!-- bite: 7cfc3ea3-215c-4f2a-8b8a-c3b40f334e6d -->

Running more than one store is sometimes right, and it always costs: every extra system is another thing to back up, secure and understand at 3 a.m.

**Polyglot persistence** — using several — is legitimate and it costs you: more operational surface, more failure modes, and **consistency between stores becomes your problem.** → [[architecture/04-distributed-systems/index|Distributed Systems]]

## The NoSQL story
<!-- bite: 3be4363b-17a2-4205-8c62-8e505f2aec4b -->

Worth knowing because the vocabulary is still around.

**Late 2000s.** Web-scale companies hit limits scaling relational databases horizontally. Joins and ACID across shards are genuinely hard, so a wave of systems dropped them for scale and availability.

## What was learned from the NoSQL wave
<!-- bite: 00e789e4-bfe4-4713-960e-198f73b967a7 -->

Four lessons survived the excitement, and they are listed next. They explain why the landscape table above looks the way it does today.

**What was learned:**

**The scaling problems were real.** So were the solutions — partitioning, eventual consistency, and replication ideas that fed back into everything.

**"NoSQL" was never one thing.** A document store and a graph database have nothing in common but the absence of SQL.

**"Schemaless" mostly means the schema lives in your application**, unversioned and unenforced. It hasn't gone away; it's moved somewhere nobody can check it.

**Most applications never needed it.** The scale that motivated Dynamo and Bigtable is rare, and **a well-indexed Postgres on modern hardware handles far more than people assume** — tens of thousands of transactions per second on one machine.

## The systems converged
<!-- bite: 5b4b07b2-68eb-4200-8158-fc63f5892dad -->

The wave ended not with a winner but with borrowing: every family took the best ideas from the others. The next section of this lesson turns the whole tour into a reading route.

**The systems converged.** MongoDB added transactions and joins. Cassandra added SQL-ish CQL. Relational databases added JSON columns and horizontal scaling. **"NewSQL" (CockroachDB, Spanner, TiDB, Vitess) is explicitly relational-with-horizontal-scale**, which is where the argument landed.

## Reading this track
<!-- bite: a7591daa-27bf-446e-afc9-30f6d196d203 -->

**After Your First SQL Queries, the next 12 notes are the *internals* layer — how a database works underneath.** The vault's reference files and engine subjects cover the surface in depth and are not repeated here:

| For | Read |
|---|---|
| **SQL syntax**, joins, window functions, CTEs | [[databases/sql-reference\|sql-reference]] (4,200 lines) |
| **Schema design**, normalisation, keys, patterns | [[databases/database-design-reference\|database-design-reference]] |
| **MySQL specifics**, admin, replication setup | [[databases/engines/mysql/index\|MySQL engine subject]] |
| **MongoDB, Redis, Cassandra, Neo4j, Elasticsearch and the rest** | [[databases/engines/index\|the engine subjects]] |

## How the rest of this course is laid out
<!-- bite: 77a26b07-59df-4751-adf8-35257cee5a24 -->

The tour is done. What remains in this lesson is a map: which notes teach what, and where the reference files take over from the lessons.

**02–05 are storage** — the relational model, pages, B-trees, LSM trees.
**06–07 are query processing** — the pipeline, join algorithms, the optimiser.
**08–10 are transactions** — ACID, MVCC, and crash recovery.
**11–12 are scaling and operating.**

**Prerequisites:** none for this lesson; the next one, [[databases/01-your-first-sql|Your First SQL Queries]], teaches SQL before the rest of the course uses it. [[dsa/02-data-structures/06-trees/01-trees|Trees]] and [[computer-architecture/09-the-memory-hierarchy|the memory hierarchy]] make notes 03–05 much more concrete.

---

## Common pitfalls
<!-- bite: 1d475be7-9f35-4060-a17c-ca00b4eaf231 -->

1. **Treating a database as a fancy file.** The six problems in worked examples 1 and 2 arrive the moment a second writer, a crash or a search shows up — re-deriving worse versions of them is the classic trap.
2. **Quoting ACID as a yes-or-no badge.** Consistency is your rules, isolation comes in grades, and durability is only as strong as the weakest storage layer under the log.

## Common pitfalls continued: storage and scale
<!-- bite: 5ced978d-157a-40a3-ab3d-beecf77d9176 -->

3. **Running reports on the live shop database.** One huge scan evicts the pages checkout needs; reports belong on a replica or in a warehouse.
4. **Choosing a specialised store before knowing the access pattern.** A document layout bakes in today's questions; changing your mind later means a migration.
5. **Assuming "NoSQL" means one kind of thing.** Document, graph, wide-column and search stores share nothing but the absence of SQL.
6. **Believing more databases means fewer problems.** Every extra store adds operations and makes consistency between stores your job.

## Limits: promises a database makes, and promises it does not
<!-- bite: 499e45ee-243f-49cf-9c3c-3aaa7719ffb5 -->

- **A database is not a backup.** It protects against crashes and rival writers, not against you deleting the wrong table; that protection is lesson 10's backups.
- **ACID is per machine.** Keeping all four promises across several machines is a different, harder problem (distributed transactions).
- **The C is yours.** The database enforces constraints you declare; it cannot know your business rules.
- **Scale has a ceiling.** One well-run relational database carries most apps; the specialised stores earn their keep only at measured limits.

## Check your understanding
<!-- bite: 9ca1fa1f-7604-40a2-b51e-89fe477fe7aa -->

Try each one before you open the answer.

1. <!-- q: mcq id="3c9b67d2" -->
   A team stores orders as JSON files. Which of these problems will they end up solving themselves? Choose all that apply.

   - [x] Two processes writing the same file at once
   - [x] A power cut leaving half a record on disk
   - [x] Finding "all orders over ₦50,000 from last month" without reading every file
   - [ ] Choosing a file name

   <details><summary>Answer</summary>

   The first three: concurrency needs locking, crash safety needs a write-ahead log, and fast lookups need indexes. Add memory limits, transactions and constraints, and you have the six problems a database already solves.

   </details>

2. <!-- q: mcq id="318b8c58" -->
   Which ACID property is really about your application's own rules, with the database only enforcing the constraints you declare?

   - [ ] Atomicity
   - [x] Consistency
   - [ ] Isolation
   - [ ] Durability

   <details><summary>Answer</summary>

   Consistency. Atomicity, isolation and durability are things the database provides. "Valid state" means your constraints hold, and only you decide what those are.

   </details>

3. <!-- q: mcq id="e48c1c3b" -->
   A dashboard query computes revenue by region by month, reading three columns out of forty across 200 million rows. Which kind of storage suits it?

   - [ ] Row-oriented, like a normal Postgres table
   - [x] Column-oriented, like ClickHouse or DuckDB
   - [ ] A key-value store
   - [ ] A graph database

   <details><summary>Answer</summary>

   Column storage. This is OLAP: a few huge scans touching a few columns. Storing columns together means reading only the three you need, and similar values compress well. Row storage suits OLTP, which fetches whole rows one at a time.

   </details>

4. <!-- q: open id="293590e4" -->
   Someone runs a `GROUP BY` over a year of orders on the production database at lunchtime, and checkout gets slow for everyone. Why, and what is the usual fix?

   <details><summary>Answer</summary>

   The analytical query scans millions of rows, pushes the hot pages out of the buffer pool and competes for disk and CPU, so the small transactional queries get slow. Run reports on a read replica, or copy the data into a warehouse with ETL or change data capture.

   </details>

5. <!-- q: open id="96e01832" -->
   Why should a new project usually start with a relational database rather than a document or wide-column store?

   <details><summary>Answer</summary>

   You usually don't know your access patterns yet. A relational schema plus indexes can answer queries you haven't thought of. A document or wide-column model builds today's access pattern into the storage layout, and changing it later means a migration. Postgres also covers many special cases (JSON, full-text search, geospatial), so one database run well often beats several.

   </details>

6. <!-- q: mcq id="ef36ebd8" -->
   Which need is a good reason to add Redis next to your main database?

   - [ ] Storing customer records with foreign keys
   - [x] Sub-millisecond reads of hot data, or a leaderboard using sorted sets
   - [ ] Running monthly revenue reports
   - [ ] Replacing backups

   <details><summary>Answer</summary>

   Very fast reads of hot data, or its data structures such as sorted sets and streams. Every extra store adds operational work and makes consistency between stores your problem, so add one only for a need like this.

   </details>

## Check your understanding: worked problems
<!-- bite: 87067076-d85d-4b6b-8a25-f886abb5b0e5 -->

Work each one out on paper first, then open the answer. All four use fresh numbers; the method is the same as the worked examples.

1. <!-- q: exact id="8e5d6a9a" answer="480000000" accept="480,000,000" -->
   A column store holds a table of 120,000,000 rows and 30 columns. A report reads 4 columns. How many values does it read?

   <details><summary>Answer</summary>

   480,000,000. Values read $= 120{,}000{,}000 \times 4$. A row store would read $120{,}000{,}000 \times 30$ — seven and a half times more (30/4).

   </details>

2. <!-- q: exact id="3ffe1ad3" answer="1" -->
   A file scan must read a 2,000,000-order file to find one order. Using an index, how many records does the search itself examine once it reaches the right page?

   <details><summary>Answer</summary>

   1. The index walk reads a few pages and lands on the one record. The scan examines all 2,000,000 records; the index path examines the record it was asked for, which is worked example 2 with bigger numbers.

   </details>

3. <!-- q: mcq id="560fc665" -->
   A transfer of 750 takes money out of account A and crashes before account B is credited. What happened to the total money in the two accounts?

   - [ ] Nothing; both writes always land together in files
   - [x] It fell by 750, because the debit landed and the credit never did
   - [ ] It rose by 750, because the credit landed first
   - [ ] The file refuses to open again

   <details><summary>Answer</summary>

   It fell by 750. Two independent saves can be torn apart by a crash, which is exactly the debit-only row of worked example 3. A transaction makes the pair all-or-nothing, keeping the total unchanged.

   </details>

4. <!-- q: open id="a0405e07" -->
   A café puts its orders in a shared text file. Two tills add orders at lunch; at closing, some orders are missing, and nobody saw an error. Explain, in three or four sentences, what happened and which database idea fixes it.

   <details><summary>Answer</summary>

   Each till opened a copy of the file, added its orders locally and saved the whole file back; the second save overwrote the first till's additions, which is worked example 1 with coffee. A database serialises the writers with locking and transactions, so the second till's work waits for, and then builds on, the first till's committed orders instead of replacing them.

   </details>

## Before moving on
<!-- bite: 5235990c-da40-4d13-afcb-e803ad4daf5d -->

You can name the six file problems and their fixes, say the four ACID promises in plain words, tell an OLTP job from an OLAP job, and pick a first database without guessing.

**Next:** [[databases/01-your-first-sql|Your First SQL Queries]]. You now know what a database does for you; next you use one, building a small shop's tables and asking them questions in SQL, so that the rest of the course has real queries to look inside.

## Related
<!-- bite: b86e7100-59b9-4756-ad2a-0fe7f42f5a90 -->

- Previous: none — this is the first lesson of the course; the [[databases/index|Databases map]] is the way in.

- [[databases/02-the-relational-model|The Relational Model]] — the theory under SQL
- [[databases/03-storage-and-page-layout|Storage and Page Layout]] — where the bytes go
- [[databases/sql-reference|SQL Reference]] — the syntax layer
- [[databases/index|Databases map]]

## About this lesson
<!-- bite: 223ca18e-30a4-43dc-a4df-e0fcf0c3a059 -->

**Level:** Beginner → Intermediate. **Covers:** Why not just use files, what ACID actually buys you, and how the landscape is shaped.
