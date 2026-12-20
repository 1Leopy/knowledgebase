---
id: f8f41c1e-6c06-4929-8fbb-b0e391bee79d
---

# The Query Pipeline

**The query pipeline is the set of steps a database goes through between receiving your SQL and giving back the answer.**

## Before you start
<!-- bite: ab12f1da-f5b1-41f5-8634-1cb8b7d9de35 -->

You can already:

- write a SELECT with a filter, a join, grouping and a limit → [[databases/01-your-first-sql|Your First SQL Queries]];
- say what selectivity and predicate pushdown mean → [[databases/02-the-relational-model|The Relational Model]].

After this lesson you will be able to:

1. name the five stages a query passes through, and say which stage each kind of error dies at;
2. trace a query's rows through parse, bind, rewrite, plan and execute, counting rows at each operator;
3. spot a cast or a fold that quietly changes a plan;
4. read the first lines of an explained plan and find the operator eating the time.

## What the query pipeline is
<!-- bite: 38338d9e-5f34-4d3e-9f41-72fc454f19dc -->

Lesson 05 stored the data two ways — so what happens to your SQL text in the moment before it touches any of those pages? The database reads the text, checks it, works out a plan for getting the data and then runs that plan. Knowing these steps helps you understand why the same question can be fast one way and slow another.

![One query's journey in five stages: SQL text is parsed into a tree, names are bound against the catalog, the tree is rewritten, a plan is chosen, and execution pulls rows out operator by operator.](images/db-06-pipeline-stages.svg)

## Think of it like this
<!-- bite: 4305aba7-272f-4e89-ada4-bae9a787addb -->

Think of a kitchen ticket. The waiter's scribble is read aloud (parse), the chef checks that every ingredient named actually exists in the pantry and suits the dish (bind), the ticket is rewritten in kitchen shorthand (rewrite), a method is picked — grill or stew, batch or one at a time (plan) — and only then does cooking start, handing finished details back one by one. Reading the ticket tells you nothing about the cooking; watching it tells you everything.

**Where the analogy stops working.** A chef judges by eye. The planner judges by arithmetic: statistics about how many rows each step will produce decide the method before anything runs, and a wrong guess picks the wrong method with total confidence.

## Terms used in this lesson
<!-- bite: 2cd36fd8-de4e-4b6b-815f-91c8266fd9a7 -->

1. **Parse**: This is turning SQL text into a tree that shows its structure. Only the grammar is checked here; names are not yet looked up.
2. **Bind**: This is also called **analyse**. It resolves every table and column name against the catalog, checks types and permissions, and expands `*` into a real column list.
3. **Rewrite**: This is changing the query tree into an equivalent cheaper tree before planning: views expanded, constants folded, filters pushed down.
4. **Plan**: This is the chosen tree of physical operators — scans, joins, sorts — with an algorithm picked for each join. Planning is taught in depth next lesson.
5. **Operator**: This is one step of a plan that takes rows from its children and produces rows for its parent, such as a filter or a join.

## The stages
<!-- bite: 10f753d2-2619-4ce0-a1ce-fd0a513b854f -->

![SQL text passing through five stages in order: parse turns syntax into a parse tree, bind or analyse resolves names, types and permissions, rewrite expands views and simplifies, plan chooses a physical plan, and execute runs the plan operator by operator before rows come back.](images/db-06-five-stages.svg)

## A compiler you already know
<!-- bite: baffe81d-0918-4bbf-9064-6f4d2b05f0fd -->

Parse, semantic analysis, optimisation, execution: this is the pipeline of [[compilers/01-what-a-compiler-is|a language compiler]] with names changed. If you know why a compiler separates those stages, you already know why a database does.

**It's a compiler.** Parse, semantic analysis, optimisation, code generation, execution — **the same pipeline as [[compilers/01-what-a-compiler-is|a language compiler]]**, with a cost-based optimiser doing what register allocation and instruction selection do there.

## Parse
<!-- bite: 511a8031-4227-455a-b466-c11ba6299294 -->

**SQL text → parse tree.** Standard lexing and recursive-descent or LALR parsing. → [[compilers/03-parsing|Parsing]]

**Only syntax is checked here.** `SELECT * FROM no_such_table` parses fine — the table's existence isn't a syntactic question.

**Errors at this stage are the good kind**: cheap and unambiguous.

## Bind and analyse
<!-- bite: 1fd7281b-6dab-42cb-9516-094d671b12ea -->

**Resolve every name against the catalog:**

- Do these tables and columns exist?
- **Type checking** — is `WHERE age > 'abc'` valid?
- **Permissions** — may this user read this table?
- Resolve `*` into an explicit column list
- Insert **implicit casts**

> **Implicit casts are a common silent performance bug.** `WHERE varchar_col = 12345` may cast the *column* rather than the literal, and **a function applied to a column disables the index on it.** The query works, returns correct rows, and does a sequential scan. **`EXPLAIN` is how you catch it.** → [[databases/04-b-trees-and-indexes/index|When indexes aren't used]]

## Worked example 1: two bad queries, two different deaths
<!-- bite: f1fbec1d-9fbd-422d-91a2-aa9b09747529 -->

**Formula.** A query dies at the first stage whose question it fails: grammar at parse, names at bind.

**Knowns:** three queries against the shop orders table (8 rows, columns id, customer_id, total): `SELEC * FROM orders`; `SELECT totl FROM orders`; `SELECT total FROM orders`. Standard SQL throughout; the stage each dies at is the same in every engine, even though messages differ.

**Want:** the stage each query reaches $= ?$

## Worked example 1 continued: two bad queries, two different deaths
<!-- bite: eefb7a86-bf83-4e52-883e-bc41a1c0a8a3 -->

**Put in the values:** the first is not SQL at all and dies at **parse**. The second parses cleanly — `totl` is a perfectly good identifier shape — and dies at **bind**, where names are resolved and no column called totl exists. The third resolves every name and runs. One cheap lesson follows: the further a query gets, the more it cost to reject, and only parse errors are free.

![A table showing where three queries die: the first query fails at parse because the text is not SQL, SELECT totl fails at bind because totl is not a column, and SELECT total runs because every name resolves.](images/db-06-stage-errors.svg)

## Rewrite
<!-- bite: 1b5a3256-ea50-4aa0-af0a-79dfa831bcb9 -->

**Transformations that don't depend on cost** — always improvements:

**View expansion.** A view is substituted inline. **This is why a query over nested views can produce a surprising plan** — the planner sees the fully expanded tree, not your tidy abstraction.

**Subquery flattening.** Uncorrelated subqueries and many `IN`/`EXISTS` forms become joins, which the optimiser handles far better.

**Constant folding.** `WHERE x > 2 + 3` becomes `WHERE x > 5`.

**Predicate simplification**, and contradiction detection — `WHERE 1 = 0` can skip the scan entirely.

**Partition pruning** — with a partitioned table, drop partitions the predicate excludes.

## Predicate pushdown, the highest-value rewrite
<!-- bite: 7a64c8ed-e494-47d3-ae92-06909a07527b -->

The last rewrite listed is the one lesson 02 proved with counts. Moving the filter next to the scan shrinks everything above it, which is why it gets its own bite here.

**Predicate pushdown** — move filters as close to the scan as possible. **The single highest-value rewrite**, because it shrinks the input to everything above it. → [[databases/02-the-relational-model|Relational algebra equivalences]]

## Worked example 2: folding a constant filter
<!-- bite: e941c807-9fa8-4177-bab5-9b817ceded44 -->

**Formula.** Replace a constant arithmetic expression by its value before the scan ever runs.

**Knowns:** `SELECT * FROM orders WHERE total > 100 + 20` over the 8 shop orders (totals 150, 40, 220, 90, 75, 310, 60, 130).

**Want:** the folded condition and the rows it keeps $= ?$

## Worked example 2 continued: folding a constant filter
<!-- bite: 0ab4acbc-ef81-4c7b-addd-922a91455b62 -->

**Put in the values:** $100 + 20$ folds to **120** at rewrite time, so the filter reads `total > 120`. It keeps **4 of the 8 orders** (150, 220, 310 and 130). Nothing about the answer changed — folding is a free simplification, and it is also what makes the next example's pushed-down filter a plain constant the scan can use directly.

![A table showing constant folding: the filter total greater than 100 plus 20 becomes total greater than 120 after rewriting, keeping 4 of the 8 orders.](images/db-06-fold-filter.svg)

## Worked example 3: pushing Lagos below the join
<!-- bite: 956d883f-bd2c-44d9-bb31-eec021b5dfb2 -->

**Formula.** Pairs considered after pushdown $= |R_{filtered}| \times |S|$.

**Knowns:** the 6 customers and 8 orders from lesson 02. The query wants orders from Lagos customers only; 3 of the 6 customers are in Lagos. Standard SQL, counted on the same tiny dataset.

**Want:** pairs considered, pushed against unpushed $= ?$

## Worked example 3 continued: pushing Lagos below the join
<!-- bite: bd9627a2-03d8-4dfc-8554-0336f262c69e -->

**Put in the values:** unpushed, the join considers $6 \times 8 = \mathbf{48}$ pairs and the Lagos filter then keeps the **5 Lagos orders** (customer 1's two, customer 3's one and customer 5's two). Pushed down, the 3 Lagos customers meet the 8 orders: $3 \times 8 = \mathbf{24}$ pairs, same 5 matches. The rewrite halves the pairs before the expensive operator starts — lesson 02's count, now seen from inside the pipeline.

![A bar chart comparing pairs considered in a join of 6 customers and 8 orders: 48 pairs when the Lagos filter runs after the join, against 24 pairs when 3 Lagos customers are filtered first.](images/db-06-pushdown-pairs.svg)

## Plan
<!-- bite: f9684e6c-11f8-48f9-8560-0294f6e6427a -->

**The expensive and interesting stage**, covered fully in the next note. In outline:

**Enumerate** candidate physical plans — which access method per table, which join algorithm, which join order.

**Estimate** the cost of each, using statistics about the data.

**Choose** the cheapest.

**The search space is enormous.** $n$ tables have $O(n!)$ join orders before you multiply by algorithm choices. **Postgres switches from exhaustive dynamic-programming search to a genetic algorithm above 12 tables** (`geqo_threshold`) — which means **plans for very large joins are non-deterministic and can vary between runs.**

## Plan caching: skip parse and plan
<!-- bite: 4e2e9cdf-c682-4a93-8de3-1cf1c031f685 -->

Prepared statements reuse a plan instead of rebuilding it, which is a gift for tiny repeated queries and a trap when one parameter value deserves a different plan from another.

**Plan caching** — prepared statements skip parse and plan on repeated execution. **The trade is that a cached generic plan may be worse than a fresh one for a particular parameter value.** Postgres tries five custom plans before deciding whether to switch to a generic one; `plan_cache_mode` forces it either way.

> **Parameter sniffing** is the corresponding SQL Server problem: the plan is built for the first parameter value seen and reused for all others. **A plan optimised for `status = 'rare'` is catastrophic for `status = 'common'`.** Real, well-known, and the reason `OPTION (RECOMPILE)` exists.

## Execute
<!-- bite: 1134308b-666a-4ed9-bdf2-90f3e97542ab -->

**The plan is a tree of operators**, each producing rows for its parent.

![A plan tree with an aggregate operator at the top, a hash join below it, and two scans at the leaves: a sequential scan of orders and an index scan of customers.](images/db-06-plan-tree.svg)

## Execution models: pull, batch, compile
<!-- bite: ea0e3818-910f-4961-92f0-44cba9e3b918 -->

The tree above is the shape; how rows move through it is the next choice. Three models dominate, from the classic one-row pull to whole-pipeline compilation.

**Three execution models:**

**Volcano / iterator model** — each operator implements `next()`, pulling one row from its children. **Simple, composable, and the classic design.** Its cost is one virtual call per row per operator, which dominates at analytical scale.

**Vectorised** — `next()` returns a *batch* (typically 1,000+ values), amortising the call overhead and enabling SIMD. **What every modern analytical engine uses** — DuckDB, ClickHouse, Snowflake. → [[computer-architecture/03-instruction-sets|SIMD]]

**Compiled** — generate machine code for the whole plan via LLVM, eliminating interpretation entirely. **Postgres JITs expression evaluation for expensive queries**; HyPer and Umbra compile whole pipelines. → [[compilers/12-jit-compilation|JIT Compilation]]

## Pipelined or blocking: when the first row can leave
<!-- bite: 2fc36831-b42b-4a1f-a682-2d98edb80053 -->

A streaming operator emits rows as they arrive; a blocking one must swallow everything first. That single property decides what `LIMIT` can save you.

**Pipelining vs blocking** is the distinction that matters for latency:

**Pipelined operators** stream — filters, projections, nested loop joins. **The first row can be returned immediately.**

**Blocking operators** must consume all input first — sorts, hash-join builds, aggregations without an index.

> **This is what `LIMIT` interacts with.** `SELECT ... LIMIT 10` over a pipelined plan stops after 10 rows. Over a plan with a sort, **the entire input must be sorted first.** It's why adding `ORDER BY` to a `LIMIT` query can change its cost by orders of magnitude — and why a "top N" query wants an index that provides the order.

## When memory runs out, sorts spill
<!-- bite: 9e5c30c4-b41d-48f2-a7e0-8a3f0f72868a -->

Operators that build — sorts, hash tables, groupings — live inside a per-operation memory budget. Exceeding it writes to disk, and the plan says so in plain words.

**Memory limits** — `work_mem` in Postgres. **Exceed it and sorts and hashes spill to disk**, which is dramatically slower. `EXPLAIN ANALYZE` shows `Sort Method: external merge Disk: 40MB`, and that line is often the whole answer to "why is this slow".

## Worked example 4: rows through an operator tree
<!-- bite: 9c9a0518-2636-4598-b855-4cb24466e582 -->

**Formula.** Read the tree bottom-up: each operator's output count is the next operator's input count.

**Knowns:** the query `SELECT city, count(*) FROM orders JOIN customers ... WHERE total > 100 GROUP BY city` on the 8 shop orders: 6 customers, 8 orders, totals as above; Lagos holds customers 1, 3 and 5, Enugu holds customer 6.

**Want:** rows out of each operator $= ?$

## Worked example 4 continued: rows through an operator tree
<!-- bite: 07c4e376-f095-48ea-85c9-b9c46245f9e5 -->

**Put in the values:** the scan emits **8** orders; the filter `total > 100` keeps **4** (150, 220, 310, 130); the join to customers matches all 4, so **4** rows rise; grouping by city collapses them into **2 groups** — Lagos with 3 of the orders and Enugu with 1. Every number above the filter was halved by it, which is pushdown seen as a row-count waterfall.

![A table of rows out of each operator for totals over 100 grouped by city: the scan emits 8 orders, the filter keeps 4, the join keeps 4, and grouping by city produces 2 groups.](images/db-06-operator-trace.svg)

## Worked example 5: LIMIT 2, with and without an ordered index
<!-- bite: 66c6bd1c-8fca-49f5-9b05-eac0c3c79f70 -->

**Formula.** A blocking sort reads all input before emitting; an index that already provides the order reads only what `LIMIT` asks for.

**Knowns:** `SELECT id, total FROM orders ORDER BY total DESC LIMIT 2` over the 8 shop orders, twice: no index on total, then with an index on total descending.

**Want:** rows read in each plan, and the top 2 $= ?$

## Worked example 5 continued: LIMIT 2, with and without an ordered index
<!-- bite: 9fbf4451-acd5-461c-880b-b24f790f16e5 -->

**Put in the values:** without the index the sort is blocking, so all **8 rows** are read and sorted before the first row can leave; the top 2 are order 106 (310) and order 103 (220). With the index the scan walks in descending total order and stops after **2 rows**. Same query, same answer, a quarter of the reading — and at 50 million rows that ratio is the difference between a plan and a timeout.

![A bar chart comparing rows read for ORDER BY total DESC LIMIT 2: sorting all 8 rows reads 8, while an index providing the order reads only 2 rows.](images/db-06-sort-limit.svg)

## Reading a plan
<!-- bite: 16e2220f-2e90-4704-ae2c-2684636cbec4 -->

```sql
EXPLAIN (ANALYZE, BUFFERS) SELECT ...;
```

**`EXPLAIN` alone shows the estimated plan. `ANALYZE` actually runs it and reports reality.** Always use `ANALYZE` when investigating — **and be careful, because it executes the statement**, including writes. Wrap it in a transaction you roll back.

## What the buffers count adds
<!-- bite: a96514dc-a8b6-4ec4-9fab-0bf028e56169 -->

Estimated rows tell you about the planner’s beliefs; buffers tell you about the machine. Hit against read separates a cheap plan slowed by disk from an expensive plan slowed by arithmetic.

**`BUFFERS` shows pages hit vs read**, which distinguishes "slow because of I/O" from "slow because of CPU".

## What to look for, in order
<!-- bite: f6f558d7-b0e0-495e-9422-1d76455412bd -->

Five signals, in the order worth checking them. The first is the one this lesson’s examples keep pointing at: estimated rows against actual rows.

**What to look for, in order:**

**Estimated vs actual rows.** `(cost=... rows=100) (actual rows=1000000)` — **a 10,000× misestimate means the whole plan above it is built on a false premise.** This is the single most useful signal in a plan, and it points at stale or insufficient statistics. → [[databases/07-join-algorithms-and-the-optimiser/index|Statistics]]

**Sequential scan on a large table** where you expected an index.

**Nested loop with a large outer input** — usually a misestimate.

**External merge / disk spills** — raise `work_mem` or reduce the data.

**The actual time distribution** — find the operator consuming the time, not the one at the top.

## Tools that render plans readably
<!-- bite: 8dd6bee6-1ea5-4eae-8239-0d617846b6c9 -->

Raw plan text is precise and miserable. Two renderers and one logging setting cover most of daily debugging in production.

**Tools:** `explain.depesz.com` and `explain.dalibo.com` render plans far more readably than raw text, and `auto_explain` logs plans for slow queries in production.

## Where time actually goes
<!-- bite: a14c4ae3-8829-428f-bd44-14f4d4b718aa -->

**Worth knowing so you look in the right place:**

| Stage | Typical share |
|---|---|
| Parse + bind | negligible |
| **Plan** | **can dominate for short queries** — sub-millisecond queries planned every time |
| **Execute** | dominates for anything substantial |

**For an OLTP workload of tiny queries, planning overhead is real** — which is the argument for prepared statements.

## When the database is not the bottleneck
<!-- bite: 3a7b58e7-cb2d-4212-85fb-9279cae91dea -->

Round trips, connection setup and ORM overhead frequently cost more than the query itself. N+1 is the classic case, and lesson 12 counts it.

**And for many applications the database isn't the bottleneck at all**: network round trips, connection setup, and ORM overhead frequently exceed query time. **N+1 queries are the classic case** — 100 fast queries beat one slow query on paper and lose badly in practice, because each pays a round trip. → [[databases/12-operating-a-database|N+1 and ORMs]]

---

## Common pitfalls
<!-- bite: dd764e62-98ff-47e4-b6a4-7381b4f00524 -->

1. **Debugging at the wrong stage.** A name error is a bind failure, not a data problem; a syntax error never reaches the tables at all.
2. **Trusting `rollback` hygiene around explained writes.** `EXPLAIN ANALYZE` on a `DELETE` really deletes; wrap it in a transaction you roll back.

## Common pitfalls continued: plans and execution
<!-- bite: 29c18d58-682c-474f-9ea9-3176066ba4e2 -->

3. **Reading only the top line of a plan.** Total time lives at the top; the cause lives at the lowest node whose estimates part from reality.
4. **Expecting `LIMIT` to save an unordered sort.** A sort is blocking: it reads everything before emitting the first row.
5. **Letting casts hide columns from indexes.** Comparing a text column to a bare number can cast the column, disabling its index while returning correct rows.
6. **Ignoring spills.** External merges and multi-batch hashes are the plan confessing it ran out of memory; the fix is memory or less data, not hope.

## Limits: the pipeline is a model, engines vary
<!-- bite: 3afb3660-3dc5-4b29-a07a-1119fb27b7fb -->

- **Stage names differ by engine.** The five stages here are the common shape; MySQL folds rewrite into optimisation, and some engines interleave stages.
- **Estimates are beliefs, not measurements.** Only an analysed plan shows actual rows; the drawn counts in worked examples are teaching traces, not your database's promises.
- **Costs are engine knobs.** Work memory, page costs and thresholds have different names and defaults per engine; lesson 07 uses PostgreSQL's, labelled as such.
- **Very wide joins leave exact search.** Past a dozen tables the planner guesses heuristically, and plans can vary between runs.

## Check your understanding
<!-- bite: d3f809cd-2a55-4999-befe-6f969eac9380 -->

Try each one before you open the answer.

1. <!-- q: mcq id="c67a47b0" -->
   `SELECT * FROM no_such_table;` fails. At which stage?

   - [ ] Parse
   - [x] Bind (analyse)
   - [ ] Plan
   - [ ] Execute

   <details><summary>Answer</summary>

   Bind. The text is valid SQL, so it parses fine. Checking the table against the catalog happens when names are resolved.

   </details>

2. <!-- q: mcq id="a64a8a94" -->
   `phone` is a `varchar` column with an index, and `WHERE phone = 8031234567` (a number, no quotes) does a sequential scan. What is the likely cause?

   - [ ] The index is corrupt
   - [x] An implicit cast is applied to the column, and a function on a column stops its index being used
   - [ ] Numbers can't be compared with text
   - [ ] The table is too small for an index

   <details><summary>Answer</summary>

   The column gets cast to match the number, which hides it from the index. The query still returns the right rows, just slowly. Compare with the right type: `WHERE phone = '8031234567'`.

   </details>

3. <!-- q: exact id="afb8d1e1" answer="12" -->
   Above how many tables in a join does Postgres, by default, switch from exhaustive search to its genetic algorithm (`geqo_threshold`)?

   <details><summary>Answer</summary>

   12. Above that, plans for very large joins are no longer exhaustive and can differ between runs.

   </details>

4. <!-- q: mcq id="4634ad96" -->
   `SELECT * FROM orders ORDER BY total DESC LIMIT 10;` is slow on a 50-million-row table with no index on `total`. Why does `LIMIT 10` not help?

   - [ ] `LIMIT` is applied before `ORDER BY`
   - [x] Sorting is a blocking operator, so every row must be read and sorted before the first 10 come out
   - [ ] `LIMIT` only works with `WHERE`
   - [ ] The database ignores `LIMIT` on big tables

   <details><summary>Answer</summary>

   A sort has to see all its input before it can emit anything. An index on `total` would provide the order, so the plan could stream and stop after 10 rows.

   </details>

5. <!-- q: open id="52e4c9bc" -->
   You run `EXPLAIN ANALYZE DELETE FROM sessions WHERE expires_at < now();` to see the plan. What happens, and how should you do it safely?

   <details><summary>Answer</summary>

   `ANALYZE` actually runs the statement, so the rows really are deleted. Wrap it in a transaction: `BEGIN; EXPLAIN ANALYZE DELETE …; ROLLBACK;`.

   </details>

6. <!-- q: open id="c9b16888" -->
   A plan node shows `rows=50` estimated and `actual rows=2000000`. Why is this the first thing to look at in a slow plan?

   <details><summary>Answer</summary>

   Every choice above that node, the join method, the join order and the memory, was made for 50 rows, so the whole plan above it rests on a false premise. A misestimate like this usually means stale or missing statistics, so run `ANALYZE` or add extended statistics.

   </details>

## Check your understanding: worked problems
<!-- bite: f5be305f-252f-45df-8b0f-b693b2629a00 -->

Work each one on paper first, then open the answer. Fresh cases, same stages.

1. <!-- q: mcq id="1c0f1828" -->
   A query reads `WHERE age > 'abc'`, asking a number column to exceed a piece of text. The text is valid SQL. At which stage does it die?

   - [ ] Parse, because the literal is quoted
   - [x] Bind, where types are checked against the catalog
   - [ ] Execute, when the first row is compared
   - [ ] It runs and simply matches nothing

   <details><summary>Answer</summary>

   Bind. `age > 'abc'` is syntactically fine, so it parses; resolving the comparison against the column's type is type checking, which lives at bind — worked example 1's second death, with a type instead of a name.

   </details>

2. <!-- q: exact id="16d97c8c" answer="4" -->
   The orders totals are 150, 40, 220, 90, 75, 310, 60 and 130. After constant folding, `WHERE total > 50 + 70` keeps how many orders?

   <details><summary>Answer</summary>

   4. The expression folds to `total > 120` at rewrite time, keeping 150, 220, 310 and 130 — worked example 2's method, where the folded threshold happened to be the same 120.

   </details>

3. <!-- q: exact id="d2e9048e" answer="150" -->
   A join considers 12 customers against 30 orders. Only the 5 Lagos customers are wanted, and the filter is pushed below the join. How many pairs does the join now consider?

   <details><summary>Answer</summary>

   150. Pushdown selects first: $5 \times 30 = \mathbf{150}$ pairs, against $12 \times 30 = 360$ unpushed — worked example 3 with fresh sizes.

   </details>

4. <!-- q: exact id="cf02d461" answer="10" -->
   A scan emits 1,000 rows. A pushed-down filter keeps 200, the join matches all 200, and grouping by city finds all 10 cities present. How many rows does the grouping emit?

   <details><summary>Answer</summary>

   10 — one row per group. Follow the counts up the tree: 1,000 into the filter, 200 out of it and out of the join, **10** groups out of the aggregate, as in worked example 4.

   </details>

## Before moving on
<!-- bite: b629ff2f-dbb2-4c7c-8ef6-c5403bab0668 -->

You can place any query error at its stage, fold and push filters by hand on small data, and follow row counts up an operator tree.

**Next:** [[databases/07-join-algorithms-and-the-optimiser/index|Join Algorithms and the Optimiser]]. The planner stage is where most slow queries are decided, so the next lesson opens it up: how tables are joined and how the optimiser guesses which way is fastest.

## Related
<!-- bite: 522c881c-b6cc-48fc-b56b-080f38270fb9 -->

- Previous: [[databases/05-lsm-trees|05 — LSM Trees]] — the storage this pipeline eventually touches.

- [[databases/07-join-algorithms-and-the-optimiser/index|Join Algorithms and the Optimiser]] — the planning stage in depth
- [[compilers/index|Compilers]] — the same pipeline, for languages
- [[databases/sql-reference|SQL Reference]] — §26, query optimisation from the query-writing side
- [[databases/index|Databases map]]

## About this lesson
<!-- bite: eeb7b33b-2835-44a8-84fa-5309c1639faf -->

**Level:** Intermediate → Advanced. **Covers:** What happens between typing a query and getting rows back.
