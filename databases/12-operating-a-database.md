---
id: 08afbaa9-89d6-47e9-8a4f-1844807fdf3f
---

# Operating a Database

**Operating a database is the everyday work of keeping a real database healthy once people depend on it.**

## Before you start
<!-- bite: a85beb7d-59e9-412d-8d7a-485d61b313e5 -->

You can already:

- explain WAL shipping, replication lag and connection pooling → [[databases/11-replication-and-scaling|Replication and Scaling]];
- say why an `ALTER TABLE` waits for locks → [[databases/09-mvcc-and-concurrency-control/index|MVCC and Concurrency Control]].

After this lesson you will be able to:

1. run a schema change on a live table with expand–contract, backfilling in counted batches;
2. count an N+1 page's queries and milliseconds, and cut them with eager loading;
3. rank queries by total time from `pg_stat_statements` output, and say why the mean misleads;
4. name the lockout a migration without `lock_timeout` causes, on a timeline.

## What operating a database is
<!-- bite: 634bd989-d73f-4347-a424-0368a99d9c2d -->

Lesson 11 grew the database across machines — so what does running the result look like, day after day, without an outage? The work covers changing tables safely, watching performance, keeping data secure and choosing the right database in the first place. It is the difference between building an app and keeping it running for its users every day.

![The expand-contract pattern for changing a live schema: add the new column, backfill it in batches while writing both, switch reads over, and only then drop the old column in a later deploy.](images/db-12-expand-contract.svg)

## Think of it like this
<!-- bite: 1a514045-6681-41bf-a0a8-86feb11caf03 -->

Think of repainting a bridge while traffic still crosses it. You do not close the bridge: you add a new lane beside the old, move traffic across in stages, and only demolish the old lane once nobody is driving on it. Operating a database is bridge work at table scale — migrations, backfills and monitoring are the cones, barriers and inspection walks that keep the crossing open.

**Where the analogy stops working.** Bridge paint does not queue. A schema change waiting for a lock makes every new query queue behind it, so the traffic management (timeouts, retries, batch sizes) is most of the discipline.

## Terms used in this lesson
<!-- bite: 385378dd-562c-4c6c-bd84-d964af02ec81 -->

1. **Migration**: This is a scripted change to the database structure, such as adding a column. It is versioned, tested against a production-sized copy, and run against the live system.
2. **Expand–contract**: This is the safe shape of a live schema change: add the new thing, backfill and dual-write, switch reads, and drop the old thing in a later deploy.
3. **Backfill**: This is filling a new column's values for existing rows, in batches with pauses so locks and log volume stay survivable.
4. **N+1**: This is one query for a list plus one query per row in it, named after its 1 + N shape — 51 queries for a 50-row page.

## More terms used in this lesson
<!-- bite: 1f55590c-12e1-47d0-9436-1a7b7b941199 -->

5. **Total time**: This is mean time multiplied by call count for one query shape in `pg_stat_statements`. A fast query called constantly can cost more per day than a slow rare one.
6. **Lock queue**: This is the line of sessions waiting for a lock. A migration waiting for an exclusive lock makes later plain reads queue behind it.

## Migrations
<!-- bite: b87b431a-d589-4796-8b20-007bf9777310 -->

**Schema changes on a live system**, and the commonest self-inflicted outage.

**The rule that governs everything here:**

> **`ALTER TABLE` takes an `ACCESS EXCLUSIVE` lock, and it must wait for existing queries to finish — while every new query queues behind it.** One slow `SELECT` turns a millisecond migration into a full table stall. → [[databases/09-mvcc-and-concurrency-control/index|Locking]]

**Always:**

```sql
SET lock_timeout = '3s';
ALTER TABLE ...;
```

**Fail fast and retry rather than accumulating a queue.**

## Which schema changes are cheap
<!-- bite: c11c026b-3353-4993-a6c1-cfbb40d2d4b0 -->

The table below is the price list for live schema changes in PostgreSQL 11 and later. Metadata-only changes are instant; rewrites are the ones that take the table hostage.

**What's cheap and what isn't** (Postgres 11+):

| Operation | Cost |
|---|---|
| `ADD COLUMN` with no default | **instant** — metadata only |
| `ADD COLUMN` with a **constant** default | **instant** (11+) |
| `ADD COLUMN` with a **volatile** default | **rewrites the whole table** |
| `DROP COLUMN` | instant (space reclaimed by vacuum) |
| `ALTER TYPE` widening (`int`→`bigint`) | **full rewrite** |
| `ADD CONSTRAINT ... NOT VALID` then `VALIDATE` | **two cheap steps** |
| `CREATE INDEX` | **blocks writes** |
| `CREATE INDEX CONCURRENTLY` | **no write lock**, slower, can fail and leave an invalid index |

## Expand–contract, step by step
<!-- bite: a1db084c-288b-414a-91ac-dfeeaccea21d -->

Anything that cannot be done in one instant step goes through the pictured sequence. Every intermediate state is deployable and reversible, and the last step waits for a later release.

**The expand–contract pattern** for anything that would otherwise require downtime:

1. **EXPAND** — add the new column/table, nullable
2. **BACKFILL** — in batches, with pauses
3. **DUAL WRITE** — application writes both old and new
4. **MIGRATE** — switch reads to the new
5. **CONTRACT** — drop the old, in a LATER deploy

**The point: every intermediate state is deployable and reversible.** And **step 5 must be a separate release**, because during a rolling deploy both old and new application versions are running simultaneously — **dropping a column the old version still reads breaks it mid-rollout.**

## Backfill in batches
<!-- bite: e17e237f-dcaf-40a9-919a-75787d3754d7 -->

One giant update holds locks, generates enormous log volume and bloats the table. Batch it, pause between batches, and let vacuum keep up — counted in worked example 1.

**Backfill in batches:**

```sql
UPDATE big_table SET new_col = old_col
WHERE id BETWEEN :lo AND :hi;   -- 10k rows, then sleep
```

**One giant `UPDATE` holds locks, generates enormous WAL, and bloats the table.** Batch it, pause between batches, and let vacuum keep up.

## Online schema change tools
<!-- bite: 441204f7-2da5-4116-b601-694067379242 -->

For the changes that must rewrite, dedicated tools build the new table beside the old and cut over. They differ in how they track the changes made meanwhile.

**Tools:** `pt-online-schema-change` and `gh-ost` (MySQL), `pg_repack` (Postgres). **`gh-ost` is notable for using the binlog rather than triggers**, so it doesn't add write overhead to the original table.

**Keep migrations in version control, forward-only, and tested against a production-sized copy.** A migration that takes 200ms on 10,000 rows may take 40 minutes on 100 million.

## Worked example 1: backfilling two million rows in batches
<!-- bite: b8b1ca95-dcf4-4320-9594-1cc846255253 -->

**Formula.** Batches $= \text{rows} / \text{rows per batch}$; elapsed $\approx$ batches $\times$ (update time + pause) per batch.

**Knowns:** 2,000,000 rows to backfill, 10,000 rows per batch. Each batch update takes 0.4 seconds and pauses 0.6 seconds.

**Want:** batch count and elapsed backfill time $= ?$

## Worked example 1 continued: backfilling two million rows in batches
<!-- bite: 14712a03-649e-43d6-adfa-0167b7dedeb6 -->

**Put in the values:** $2{,}000{,}000 / 10{,}000 = \mathbf{200}$ **batches**. At $0.4 + 0.6 = 1.0$ second per batch, elapsed time is about **200 seconds** — spread out so no single statement holds locks or bloats the table for long. One giant update would instead hold its locks for the whole job and write the same bytes in one uninterruptible burst.

![Two boxes showing batched backfill: batch 1 of 200 updates rows 1 to 10,000 then pauses with locks held briefly, and batches 2 to 200 repeat the same shape for about 200 seconds total.](images/db-12-backfill.svg)

## Worked example 2: the queue behind one waiting migration
<!-- bite: a5329c44-df01-4e18-94b9-ce7be4961b2b -->

**Formula.** A waiting `ALTER TABLE` holds its place in the lock queue; new queries whose locks conflict with the awaited lock wait behind it, however friendly they are to current holders.

**Knowns:** a long SELECT runs from t=0 to t=30 seconds. At t=5 seconds a migration requests its exclusive lock. At t=10 seconds a new plain SELECT arrives.

**Want:** the migration's wait, and whether the new SELECT runs at t=10 $= ?$

## Worked example 2 continued: the queue behind one waiting migration
<!-- bite: b9d7c444-d174-491d-8b16-9e4e365e0d49 -->

**Put in the values:** the migration waits $30 - 5 = \mathbf{25}$ **seconds** for the long SELECT. The new SELECT at t=10 does **not** run: its weak lock conflicts with the exclusive lock the migration is queued for, and PostgreSQL grants in queue order, so it waits behind the migration until t=30 and the queue drains. One slow query plus one migration has stalled the table — the `lock_timeout` in the section above is what turns this into a retry instead of an outage.

![A timeline of the lock queue: a long SELECT runs from t=0 to t=30 seconds, an ALTER waits for its lock from t=5 seconds, a new SELECT at t=10 seconds queues behind the ALTER, and the queue drains at t=30 seconds.](images/db-12-lock-queue.svg)

## ORMs and N+1
<!-- bite: bb2bdb6a-9b30-4838-869e-c26c681e2021 -->

**The most common application-level database problem, by a wide margin.**

```python
for order in Order.objects.all():        # 1 query
    print(order.customer.name)           # N queries — one per order
```

**101 round trips instead of 1.** Each individually fast; the total is dominated by network latency.

## Eager loading: the fix, per ORM
<!-- bite: 08e21845-85bd-4e67-af54-0b61cdbc3824 -->

The loop above is the disease; the table below is the standard cure in four frameworks. Two queries (or one join) replace the fifty-one.

**The fix is eager loading:**

| ORM | Fix |
|---|---|
| Django | `select_related()` (join) / `prefetch_related()` (second query) |
| SQLAlchemy | `joinedload()` / `selectinload()` |
| Rails | `includes()` |
| Hibernate | `JOIN FETCH`, `@BatchSize` |

## When two queries beat one join
<!-- bite: f9fb0b57-85f1-4681-99d9-7d9698c2cbe0 -->

Eager loading has its own trap: joining several one-to-many relations multiplies rows into a Cartesian explosion. A second `IN` query is often the faster shape despite being "more queries".

> **Two joins is usually better than two queries; ten joins is usually worse than two queries.** A join multiplying rows across several one-to-many relationships produces a Cartesian explosion — the same customer row repeated hundreds of times. **`prefetch_related`/`selectinload` issue a second query with `WHERE id IN (...)` instead**, which is often faster despite being "more queries".

**Detect N+1 automatically** — `django-debug-toolbar`, `bullet` (Rails), or a query-count assertion in tests. **A test that fails when a page issues more than N queries catches the regression before production**, and it's cheap to add.

## Other ORM problems worth a look
<!-- bite: be59848b-82ea-4277-aad1-76c7114a9477 -->

Beyond N+1: star-selects pulling columns you do not need, hidden per-request transactions blocking vacuum, generated SQL nobody has read, and migrations the ORM generates without the safe options.

**Other ORM problems:**

**`SELECT *` by default** — pulling TOASTed columns you don't need. Use `.only()`/`.defer()`.

**Hidden transactions.** Many ORMs wrap requests in a transaction. **Long request = long transaction = blocked vacuum.** → [[databases/09-mvcc-and-concurrency-control/index|MVCC]]

**Generated SQL you've never read.** `EXPLAIN` what your ORM actually emits — it's frequently not what you pictured.

**Migrations that lock.** ORM-generated migrations rarely use `CONCURRENTLY` or `NOT VALID`. **Review them.**

## The honest position on ORMs
<!-- bite: 2841233d-5431-4ba3-9eb5-0ff7bccbcc39 -->

ORMs are genuinely good at the common 90 percent and genuinely bad at complex queries. Use the ORM for the routine and drop to raw SQL for the rest, rather than fighting it into a window function.

> **The honest position on ORMs:** they're genuinely good for CRUD, mapping, and migrations, and genuinely bad at complex queries. **Use the ORM for the 90% and drop to raw SQL for the rest** — most ORMs support this well, and fighting the ORM to express a window function is wasted effort.

## Worked example 3: one page, fifty-one queries, fifty-two milliseconds
<!-- bite: 89cb79ed-7550-4243-ab14-0ac1bfc5538d -->

**Formula.** N+1 queries $= 1 + N$ for a page of $N$ rows each chasing one related row; total time $= $ list query $+ N \times$ per-lookup cost.

**Knowns:** a page lists 50 orders, then reads each order's customer in the loop. The orders query takes 2 ms; each customer lookup costs 1.0 ms once its round trip is counted. Eager loading fetches orders and customers in 2 queries taking 5 ms in total.

**Want:** query count and time, N+1 against eager $= ?$

## Worked example 3 continued: one page, fifty-one queries, fifty-two milliseconds
<!-- bite: 0bc62b50-2296-4ca4-8568-d5ee1cc27df2 -->

**Put in the values:** N+1 makes $1 + 50 = \mathbf{51}$ **queries** costing $2 + 50 \times 1.0 = \mathbf{52}$ **ms** — every lookup individually fast, the total dominated by fifty round trips. Eager loading makes **2 queries** in **5 ms**. Nothing about the page changed; only the shape of asking did, which is why this is the commonest application-level database problem there is.

![A bar chart comparing time spent on queries for one page of 50 orders: the N+1 shape makes 51 queries taking 52 ms, while eager loading makes 2 queries taking 5 ms.](images/db-12-nplus1.svg)

## Monitoring
<!-- bite: 31ffef14-5f82-40d9-bdb2-5b3588b93f41 -->

**What to watch, roughly in order of usefulness:**

**Slow queries.** `pg_stat_statements` is the single most valuable extension — total time, mean time and call count per normalised query. **Sort by total time, not mean**: a 5ms query called a million times costs more than a 2-second query called twice, and it's the one people miss.

## Connections: watching the idle ones
<!-- bite: e08d9764-c947-44fc-b417-87f524903c25 -->

Active and idle counts matter, but idle-in-transaction is the leading indicator: it predicts blocked vacuum and lock pileups before either shows up as slowness.

**Connections** — active, idle, and **idle in transaction**. That last one is the leading indicator of blocked vacuum and lock pileups.

**Cache hit ratio** — below ~99% on OLTP means your working set doesn't fit.

**Replication lag** — in bytes and seconds.

**Locks and waits** — `pg_locks`, and blocked-query detection.

## Bloat, transaction age and disk
<!-- bite: a97cee6a-69ec-445d-9483-0293a3db1278 -->

Dead tuples, the transaction-ID age alarm, WAL disk space and checkpoint frequency — the slow-burn signals that become outages if nobody is watching them.

**Bloat and dead tuples** — `pg_stat_user_tables`, and `last_autovacuum` timestamps.

**Transaction ID age** — `age(datfrozenxid)`. **The wraparound alarm.** → [[databases/09-mvcc-and-concurrency-control/index|VACUUM]]

**Disk space** — including WAL. **A full WAL disk stops the database**, and abandoned replication slots are the usual cause.

**Checkpoint frequency** — `log_checkpoints = on`. Frequent checkpoints mean `max_wal_size` is too small.

**Set `log_min_duration_statement`** to log anything slow, and `auto_explain` to capture plans for them. → [[devops/07-observability/index|Observability]]

## Worked example 4: ranking queries by total time
<!-- bite: d9d7f489-68f5-44e5-a2c4-b4336cb673be -->

**Formula.** Total time per day $= \text{mean time} \times \text{calls per day}$.

**Knowns:** from `pg_stat_statements`, three query shapes: A averages 500 ms over 200 calls a day; B averages 3 ms over 100,000 calls; C averages 50 ms over 10,000 calls.

**Want:** seconds per day for each, and the ranking $= ?$

## Worked example 4 continued: ranking queries by total time
<!-- bite: 553bfe86-6889-48e1-97a0-45d6b5170e2f -->

**Put in the values:** A costs $500 \times 200 / 1000 = \mathbf{100}$ **s/day**. B costs $3 \times 100{,}000 / 1000 = \mathbf{300}$ **s/day**. C costs $50 \times 10{,}000 / 1000 = \mathbf{500}$ **s/day**. Ranked by total time: **C, then B, then A** — the reverse of the ranking by mean, where B looks innocent at 3 ms. Sort by total time, or the fast-and-constant query is the one you miss.

![A bar chart of seconds per day by query shape: A at 500 ms times 200 calls costs 100 seconds, B at 3 ms times 100,000 calls costs 300 seconds, and C at 50 ms times 10,000 calls costs 500 seconds.](images/db-12-total-time.svg)

## Security
<!-- bite: 8a57ca9f-1ef1-4de4-9d0f-581424f1cc48 -->

**The basics, stated because they're skipped:**

**Parameterised queries, always.** String concatenation into SQL is SQL injection, and it remains the top web vulnerability after twenty-five years. **ORMs and prepared statements do this correctly by default; `f"SELECT ... {user_input}"` does not.** → [[cybersecurity/04-web-security/index|Web Security]]

## Least privilege and separate users
<!-- bite: f1804070-21ca-474f-8e52-eb0bbb8be823 -->

Parameterised queries first (below), then the privilege shape: the application user gets data rights, not superuser and not DDL; migrations run as a different user entirely.

**Least privilege.** The application user needs `SELECT`/`INSERT`/`UPDATE`/`DELETE`, not `SUPERUSER` and not DDL. **Separate the migration user from the runtime user.**

## Encryption, logging and network reach
<!-- bite: 8ae0c915-b591-412c-be31-2b2f7d105748 -->

TLS in transit, encryption at rest, and two habits people skip: never log queries carrying secrets, and keep the database off the public network entirely.

**Encryption in transit** — TLS, and verify the certificate.

**Encryption at rest** — disk-level, or column-level for specific sensitive fields.

**Don't log queries containing secrets.** Slow-query logs capture parameter values.

**Audit access to sensitive tables**, and separate production credentials from everything else.

**Restrict network access.** A database reachable from the internet will be found — Shodan scans for exposed Postgres, MongoDB and Redis continuously, and unauthenticated instances are compromised within hours.

## Choosing a database
<!-- bite: 4f07e07d-5125-4c3b-a840-480ee1d50f09 -->

**The decision framework**, compressed:

**Start with Postgres.** It is the correct default for the large majority of applications: mature, extremely capable, well-documented, permissively licensed, and it has absorbed most specialised use cases (JSONB, full-text, geospatial, time series). **Running one database well beats running four badly.**

## Choosing otherwise, for measured reasons
<!-- bite: 4e2aaf89-7035-4d15-92ea-171667cefa71 -->

Start with Postgres. The table below is the short list of measured reasons to reach for something else — a need named first, a system second.

**Choose otherwise for a specific, measured reason:**

| Reason | Consider |
|---|---|
| Sub-millisecond reads on hot data | **Redis** |
| Write throughput beyond one node, known partition key | **Cassandra / ScyllaDB** |
| Real full-text relevance ranking | **Elasticsearch** |
| Analytical scans over hundreds of millions of rows | **ClickHouse / DuckDB** |
| Unbounded-depth graph traversals as the primary query | **Neo4j** |
| Horizontal scale *with* SQL and transactions | **CockroachDB / TiDB / Vitess** |
| Document model genuinely fits, flexible schema | **MongoDB** |

## Questions to ask before adopting anything
<!-- bite: 33c4d9e7-52ae-4964-943f-9c1683f1c0f2 -->

Access patterns, volume and growth, consistency needs, who operates it at 3 a.m., and the migration path off it. If the access patterns are unknown, that itself argues for relational.

**Full tours of each engine are in the [[databases/engines/index|engine subjects]], and choosing between them by access pattern is [[databases/15-nosql-models|NoSQL Models]].**

**Questions to ask before adopting anything:**

- **What are the access patterns?** If you don't know, that argues for relational
- **What's the actual data volume and growth rate?** Measured, not imagined
- **What consistency do you need?** Where can you tolerate staleness?
- **Who operates it at 3am?** A database nobody on the team knows is a liability
- **What's the migration path off it** if it's wrong?

## Decisions made for scale that never arrived
<!-- bite: 34ff28b1-3512-45db-86fa-7753d5de4870 -->

The questions above (access patterns, volume, consistency, who operates it at 3 a.m., the way off) exist to prevent the most expensive outcome: paying daily complexity for hypothetical scale.

> **The most expensive database decisions are the ones made for anticipated scale that never arrived.** Systems are far more often over-engineered for scale than under-engineered — and the cost is paid daily, in complexity, while the benefit stays hypothetical.

## Practical notes
<!-- bite: c8988d6d-4d20-431a-b8fa-fdcd1e314b4e -->

**Read `pg_stat_statements` weekly.** It tells you where the time goes, and the answer is usually surprising.

**Set `statement_timeout` and `idle_in_transaction_session_timeout`.** Two settings that prevent a large class of incidents.

**`lock_timeout` before every migration.**

**Test restores, not just backups.** → [[databases/10-durability-and-recovery|Backups]]

**Keep a production-sized staging copy** (anonymised) for testing migrations and plans. **Plan behaviour at 10 million rows cannot be inferred from 10,000.**

**Version-control everything** — schema, migrations, configuration, and the extensions you rely on.

**Know your defaults.** Isolation level, `random_page_cost`, `work_mem`, connection limits. **Several are wrong for modern hardware.**

---

## Common pitfalls
<!-- bite: b6aae1ef-32ce-40ad-81dc-63147c510745 -->

1. **Migrations without `lock_timeout`.** One slow query plus one `ALTER TABLE` queues every new query behind the waiting migration — worked example 2's timeline.
2. **Contracting in the same deploy.** Dropping the old column while old app versions still run breaks them mid-rollout; contract in a later release.

## Common pitfalls continued: queries and monitoring
<!-- bite: 17cfc48a-d4cd-4881-a58a-7655328567e2 -->

3. **Shipping N+1 unnoticed.** A page of 50 rows making 51 queries looks fine in development and melts in production; assert query counts in tests.
4. **Sorting `pg_stat_statements` by mean time.** The 3 ms query called 100,000 times a day outranks the 500 ms rarity — rank by total time.
5. **String-concatenated SQL.** An f-string pasting user input into SQL is injection, whatever the ORM usually does for you; parameterise, always.
6. **Backups nobody has restored.** A restore's real duration is your recovery-time evidence; an untested backup is a hypothesis.

## Limits: operating advice is engine-shaped
<!-- bite: 4de37394-fb4a-49ee-9cd3-b3ba64916880 -->

- **The price list is PostgreSQL's.** Other engines locker differently (MySQL's online DDL and gh-ost exist because its locks differ); the expand–contract shape travels, the table does not.
- **Batch arithmetic assumes steady batches.** Real backfills contend with traffic, so elapsed time on a busy system exceeds the clean multiplication.
- **Total-time ranking needs volume.** `pg_stat_statements` ranks last window's shapes; a release that changed traffic rewrites the ranking.
- **Monitoring warns, it does not fix.** Every signal named here needs an owner and a runbook, or it is a dashboard nobody reads at 3 a.m.

## Check your understanding
<!-- bite: 0fdc6f13-2348-482b-8ba8-94b66618a846 -->

Try each one before you open the answer.

1. <!-- q: mcq id="5904c2fa" -->
   On Postgres 11 or later, which of these schema changes is instant on a 100-million-row table?

   - [x] `ALTER TABLE orders ADD COLUMN note text;`
   - [ ] `ALTER TABLE orders ALTER COLUMN id TYPE bigint;`
   - [ ] `ALTER TABLE orders ADD COLUMN token uuid DEFAULT gen_random_uuid();`
   - [ ] `CREATE INDEX ON orders (customer_id);`

   <details><summary>Answer</summary>

   Adding a column with no default changes only metadata. Widening a type rewrites the table, a volatile default like `gen_random_uuid()` rewrites it to fill each row, and a plain `CREATE INDEX` blocks writes while it builds (use `CONCURRENTLY`).

   </details>

2. <!-- q: open id="fa4f851d" -->
   A migration renames a column using expand–contract. Why must the "contract" step, dropping the old column, go out in a later deploy rather than the same one?

   <details><summary>Answer</summary>

   During a rolling deploy, old and new versions of the application run at the same time. The old version still reads the old column, so dropping it in the same release breaks the servers that haven't been updated yet. Drop it once no running version uses it.

   </details>

3. <!-- q: exact id="d037cc77" answer="51" -->
   A page lists 50 orders, then reads `order.customer.name` for each one in a loop, and each read runs its own query. How many queries does the page make?

   <details><summary>Answer</summary>

   51: one for the orders and one per order for its customer. That is N+1. Eager loading (`select_related`, `joinedload`, `includes`) brings it down to 1 or 2.

   </details>

4. <!-- q: mcq id="91f4a26b" -->
   `pg_stat_statements` shows query A: mean 2 seconds, called 10 times a day. Query B: mean 4 ms, called 2 million times a day. Which costs more total time?

   - [ ] A
   - [x] B
   - [ ] They're the same
   - [ ] You can't tell from this

   <details><summary>Answer</summary>

   B. A totals 20 seconds a day; B totals 8,000 seconds, more than two hours. Sort by total time, not mean, or you'll miss the fast query that runs constantly.

   </details>

5. <!-- q: mcq id="231600e8" -->
   Which line of application code is open to SQL injection?

   - [ ] `cur.execute("SELECT * FROM users WHERE email = %s", (email,))`
   - [x] `cur.execute(f"SELECT * FROM users WHERE email = '{email}'")`
   - [ ] `User.objects.filter(email=email)`
   - [ ] A prepared statement with a bound parameter

   <details><summary>Answer</summary>

   The f-string. It pastes the user's text straight into the SQL, so `' OR '1'='1` changes the query. Parameterised queries and ORMs send the value separately, so it can never become SQL.

   </details>

6. <!-- q: open id="1424d3ea" -->
   Why set `lock_timeout = '3s'` before running an `ALTER TABLE` on a busy table?

   <details><summary>Answer</summary>

   `ALTER TABLE` needs an `ACCESS EXCLUSIVE` lock and must wait for running queries to finish, while every new query queues behind it. One slow `SELECT` can stall the whole table. With a lock timeout, the migration gives up after 3 seconds, the queue drains, and you retry later.

   </details>

## Check your understanding: worked problems
<!-- bite: 573e095f-41b4-4403-8f29-79135600e85d -->

Work each one on paper first, then open the answer. Fresh numbers, same formulas.

1. <!-- q: exact id="990c212f" answer="201" -->
   A page lists 200 orders, then reads `order.customer.name` for each in a loop, each read its own query. How many queries does the page make?

   <details><summary>Answer</summary>

   201: one for the orders and one per order for its customer — worked example 3's $1 + N$ with $N = 200$. Eager loading brings it to 1 or 2.

   </details>

2. <!-- q: exact id="33570ac6" answer="500" -->
   `pg_stat_statements` shows a query averaging 10 ms, called 50,000 times a day. What is its total time per day, in seconds?

   <details><summary>Answer</summary>

   500 seconds. $10 \times 50{,}000 / 1000 = \mathbf{500}$ s/day — worked example 4's ranking arithmetic for one shape.

   </details>

3. <!-- q: exact id="cc35ca01" answer="120" -->
   A backfill must fill 3,000,000 rows in batches of 25,000. How many batches is that?

   <details><summary>Answer</summary>

   120 batches. $3{,}000{,}000 / 25{,}000 = \mathbf{120}$ — worked example 1's division, with the pause between batches deciding the elapsed time.

   </details>

4. <!-- q: open id="4c8a76fb" -->
   A migration waits behind a 30-second SELECT; a plain SELECT arriving 10 seconds in also stops responding, although it conflicts with nothing currently running. Explain the queue in three or four sentences, and name the one setting that prevents the outage shape.

   <details><summary>Answer</summary>

   The migration needs an exclusive lock and waits for the running SELECT. Locks are granted in queue order, and the new SELECT's lock conflicts with the awaited exclusive lock, so it queues behind the migration even though it conflicts with nothing running — worked example 2's timeline. `SET lock_timeout = '3s'` (then retry) makes the migration fail fast instead of building the queue.

   </details>

## Before moving on
<!-- bite: c29e977c-6094-4642-84ad-0a8499cded64 -->

You can count an N+1 page and a backfill's batches, rank queries by total time, and walk the lock queue a careless migration creates.

**Next:** [[databases/13-practice-exercises|Practice Exercises]]. You've read the whole course; now break a real database on purpose, with a big table, and watch each idea from the course happen.

## Related
<!-- bite: 7ae0b1e8-db61-4ef3-ba11-cf18a24a6473 -->

- Previous: [[databases/11-replication-and-scaling|11 — Replication and Scaling]] — the copies this lesson keeps healthy.

- [[databases/11-replication-and-scaling|Replication and Scaling]] — when one machine isn't enough
- [[databases/interview/01-sql-modelling-and-internals|Databases interview]] — what gets asked about all this
- [[devops/07-observability/index|Observability]] — the monitoring layer
- [[databases/index|Databases map]]

## About this lesson
<!-- bite: 736d116b-b290-4aa3-8806-846d70d497a8 -->

**Level:** Intermediate → Advanced. **Covers:** Migrations that don't cause outages, ORMs and N+1, what to monitor, and how to choose.
