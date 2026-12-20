---
id: dd5166cd-e07b-4a35-84f2-3495069f2e00
---

# B-Trees and Indexes

**An index is an extra structure a database keeps so it can find rows quickly without reading the whole table, and a B-tree is the shape most indexes use.**

## Before you start
<!-- bite: d1ca5dc4-a5a3-429e-95f8-86a1de0c6091 -->

You can already:

- Explain that a database stores rows in fixed-size pages (8 KB in PostgreSQL) and reads whole pages at a time → [[databases/03-storage-and-page-layout|storage and page layout]].
- Write a `SELECT … WHERE … ORDER BY` query and read its result.
- Explain binary search on a sorted list, and why it takes about log₂ n steps → [[dsa/02-data-structures/01-arrays|arrays]].
- Run Python with `uv`, and have PostgreSQL 16 or later installed locally (`initdb` and `pg_ctl` on your `PATH`); the lab creates and deletes its own throwaway database.

After this lesson you will be able to:

1. Work out how many levels a B+ tree needs for a table, and how many page reads a lookup and a range scan cost.
2. Say which queries a composite index can serve, using the leftmost-prefix rule, and design one for a query.
3. Read `EXPLAIN (ANALYZE, BUFFERS)` well enough to tell an index scan, an index-only scan, a bitmap scan and a sequential scan apart, and to see the pages each read.
4. Explain four reasons the planner won't use an index you made, and what each index costs on every write.

**Study route:** sections 1–4 build the structure. Stop at the predictions in sections 3, 6 and 8 and try them before reading on. Section 10 is the lab. Next week's lesson builds on the plans you learn to read here.

## What a B-tree index is
<!-- bite: 328e6674-275d-499f-92bf-bf1e2fcb7e7c -->

You have a million orders and need order 424242 — how does a database find it without reading all of them? An index works like the index at the back of a textbook, which tells you the page number so you do not read every page. Every time an app finds your account from your email in a split second, an index is doing the work.

## Think of it like this
<!-- bite: cf3263c7-e5fd-4a5f-a7ec-0d71bfbb3612 -->

A school's lost-property office has thousands of items in boxes. To find one, you'd have to open every box. So the office keeps a ring binder at the front: the first page says "A–F: shelf 1, G–M: shelf 2…", each shelf has its own card saying which box holds which names, and each box is sorted. You turn one page, read one card, open one box. Because each page of the binder points to hundreds of places, three steps are enough for a huge office.

**Where the analogy stops working.** The binder never changes in the analogy. A database index has to be updated every time anything is added, changed or removed, and each update costs work and disk writes. An office with ten binders, sorted ten different ways, spends its whole day updating binders. That cost is the second half of this lesson.

## 1. Why this exists
<!-- bite: 706600d4-ce2b-4470-9e8c-2ce5b41ca975 -->

The shop has a million orders. "Show order 424242" without an index means reading the whole table, all 10,310 pages, to find one row. With an index, PostgreSQL reads four pages. "Show customer 42's orders since June" can be answered with a handful of pages or with all ten thousand, depending on which index exists and in what column order. And every index added to make reads fast makes every insert, update and delete slower. Indexes are the biggest performance lever in a database, and the easiest to pull the wrong way.

## Terms used in this lesson
<!-- bite: ccd95dd0-416c-410e-bddc-f41f8d9f6c1c -->

1. **Index**: This is a separate data structure that keeps some of a table's columns in sorted order, with a pointer to each row, so rows can be found without reading the whole table.
2. **Page**: This is the fixed-size block, 8 KB in PostgreSQL, in which a database stores and reads data. A page read is the unit of cost.
3. **B+ tree**: This is the tree that almost every database index uses. Internal nodes hold only keys for routing; all the keys and row pointers are in the leaves, and the leaves are linked in order.
## Terms for the parts of the tree
<!-- bite: 4079fb93-4ba1-4f42-85cb-17ce543547d4 -->

4. **Fanout**: This is how many children one internal node points to. With 8 KB pages and small keys, it's in the hundreds.
5. **Split**: This is what happens when a node is full and a key must be added: it divides in two and passes a key up to its parent.
6. **Clustered index**: This is an index whose leaves are the table rows themselves, so the table is stored in index order. MySQL's InnoDB stores every table this way, by primary key.
7. **Secondary index**: This is any other index. Its leaves hold the indexed columns and a pointer to the row.

## More terms used in this lesson
<!-- bite: 6195997b-2a0f-4904-b083-8e80ae204676 -->

8. **Heap**: In PostgreSQL, this is the table itself: rows stored in pages in no particular order. Indexes point into it.
9. **Index-only scan**: This is answering a query from the index alone, without reading the table, because every column it needs is in the index.
10. **Composite index**: This is an index on several columns, sorted by the first, then by the second within each value of the first, and so on.
11. **Selectivity**: This is the share of rows a condition matches. A condition matching 1% of rows is very selective; one matching 99% isn't.
12. **Sequential scan**: This is reading every page of a table in order. For a large share of rows, it beats an index.
13. **Planner**: This is also called the **optimiser**. It's the part of the database that chooses how to run a query, estimating the cost of each possible plan.
14. **WAL (write-ahead log)**: The letters stand for those words. It's the log every change is written to before the data pages, so changes survive a crash. More indexes means more of it per write.

## 2. Why not a binary tree
<!-- bite: d17a5e5e-c948-4824-996c-88393a711a6d -->

**A balanced binary search tree has $O(\log_2 n)$ lookup, which is optimal in comparisons.** It's also the wrong structure for disk.

**At 100 million rows, $\lceil\log_2(10^8)\rceil = 27$ levels.** Each level is a pointer to a different place in memory or on disk, and **each is a potential page read.** 27 random reads per lookup is unusable.


## Fanout arithmetic: why the levels collapse
<!-- bite: 8e2bcac9-4db8-4477-a5ec-6e4db368b2b7 -->

In words: a B+ tree makes each node a whole page, holding hundreds of keys, so each level divides the search by hundreds instead of by two. The number of levels is the logarithm of the number of leaf pages, to the base of the fanout, plus one for the leaves. With a fanout of about 400 (an 8 KB page of small keys):

$$\log_{400}(10^8) \approx 3.07$$

![Levels needed to find one row among 100,000,000 rows: a balanced binary tree needs 27 levels, while a B+ tree with fanout about 400 needs 4 levels.](../images/db2-04-fanout-levels.svg)


## What the logarithm buys
<!-- bite: b3e87358-4035-44ac-973f-d39d46afcefc -->

so a 100-million-row index needs **four levels**, and a million-row index **three**. The lab's `levels` function gives exactly those, and PostgreSQL agrees: the million-row primary key's root is at level 2 (levels 2, 1 and 0), and a lookup reads **four pages**, three index pages and the one table page holding the row.

## Four page reads instead of twenty-seven
<!-- bite: 7d8850fc-7a6a-4d36-948e-337b6ceeb99c -->

> **Four page reads instead of twenty-seven.** And the top two levels are almost always in memory, **so a lookup in a 100-million-row table is typically one or two physical reads.**
>
> **This is the same argument as [[computer-architecture/09-the-memory-hierarchy|cache lines]]:** you pay per *block fetched*, not per comparison, so make each block do as much work as possible. **A binary tree does one comparison per fetch; a B+ tree does hundreds.**

## Worked example 1: levels for ten million rows
<!-- bite: e470e8a0-a96b-4b55-ba62-5f88afab243c -->

**Formula.** Leaves $= \lceil \text{rows} / \text{keys per leaf} \rceil$. Levels $= 1 + \lceil \log_{\text{fanout}}(\text{leaves}) \rceil$, the extra level being the leaves themselves. A binary tree needs $\lceil \log_2(\text{rows}) \rceil$ levels.

**Knowns:** 10,000,000 rows, 250 keys per leaf and a fanout of 200 (teaching numbers in the shape the lab measures).

**Want:** leaves, B+ tree levels and binary levels $= ?$

## Worked example 1 continued: levels for ten million rows
<!-- bite: a7deb3aa-6ea3-4b88-a9fc-ec9e256af069 -->

**Put in the values:** leaves $= \lceil 10000000 / 250 \rceil = \mathbf{40000}$. One internal level points at 200 leaves and two levels point at $200^2 = 40000$ leaves, so $\log_{200}(40000) = 2$ and levels $= 2 + 1 = \mathbf{3}$. A binary tree needs $\lceil \log_2(10000000) \rceil = \mathbf{24}$ levels, because $2^{23} = 8388608$ is still too few and $2^{24} = 16777216$ is enough. Each level is a page read, so the lookup reads 3 index pages instead of 24 node visits.

![Levels needed for 10,000,000 rows: a balanced binary tree needs 24 levels, while a B+ tree with fanout 200 needs 3 levels.](../images/db2-04-levels-fresh.svg)

## 3. The structure, and how it grows
<!-- bite: 5a73fb28-3258-47f7-9e46-4ecdf76e7f97 -->

![A B+ tree drawn with one internal node holding routing keys 40, 80 and 120 above four linked leaves holding 10 to 30, 45 to 70, 85 to 90 and 130 to 140.](../images/db2-04-btree-structure.svg)

**The "+" in B+ tree means all values live in the leaves.** Internal nodes hold only keys, for routing. Three properties follow:

## Three properties of the plus
<!-- bite: 2084e463-c607-4efa-96f2-77157d5d3fdb -->

1. **Higher fanout.** Internal nodes hold no payload, so more keys fit per page, so the tree is shallower.
2. **Leaves are linked.** A range scan finds the start, then follows the leaf chain, with no tree traversal per row. That's why `WHERE created_at BETWEEN … AND …` is efficient, and why B+ trees beat hash indexes for ranges.
3. **All leaves are at the same depth.** Every lookup costs the same, so performance is predictable.


## How balance is kept on write
<!-- bite: af200b95-aa06-4624-8035-bc28802ae114 -->

**Balance is kept on write.** A full leaf **splits** in half, and the right half's first key is copied up to the parent as a separator. If the parent is now full, it splits too, moving its middle key up. A split can climb to the root, and a root split is the only way the tree grows a level. Deletes can merge underfull nodes, though most databases defer that and tolerate some empty space.

**Predict before reading on.** A tree whose nodes hold at most 3 keys is given the keys 1 to 10 in order. How tall is it, how many pages does looking up 7 read, and how many does the range 4 to 8 read?

<details>
<summary>After your prediction</summary>

Height **3**: leaves `[1 2] [3 4] [5 6] [7 8] [9 10]`, two internal nodes above them, and a root holding `[7]`. Looking up 7 reads **3** pages, one per level, and so does looking up a key that isn't there. The range 4 to 8 reads **6**: three to reach the leaf holding 4, then along the chain through `[5 6]` and `[7 8]`, and one more leaf, `[9 10]`, to discover that 9 is past the end. The lab builds this tree and checks every number. It also inserts a million keys in random order into nodes of 400, gets height 3, and finds any key in 3 page reads.

</details>

**Concurrency** uses **latch crabbing**: hold a latch on the child, and release the parent once you know no split will propagate up. Modern engines use B-link trees, which add a right-sibling pointer so readers never block on a concurrent split.

## Worked example 2: inserting until the tree splits
<!-- bite: 8f516884-7593-40a2-9067-396e31456257 -->

**Formula.** Insert into the leaf the routing keys send you to. A leaf holding more than the maximum keys splits in half, and the right half's first key is copied up as a separator. An internal node that overflows splits the same way, moving its middle key up.

**Knowns:** a teaching tree whose nodes hold at most 3 keys. Insert, one at a time: 10, 20, 30, 40, 5, 25.

**Want:** the final leaves, root keys and height $= ?$

## Worked example 2 continued: inserting until the tree splits
<!-- bite: b849a4ed-1d09-49ce-b5d4-d80a32cfc1ee -->

**Put in the values, step by step:**

| Insert | What happens |
|---|---|
| 10, 20, 30 | One leaf: 10 20 30. Full, but not overfull, so no split. |
| 40 | The leaf becomes 10 20 30 40 and splits: 10 20 and 30 40, with 30 copied up. Root holds 30; height 2. |
| 5 | Goes to the left leaf: 5 10 20. Full again, no split. |
| 25 | The left leaf becomes 5 10 20 25 and splits: 5 10 and 20 25, with 20 copied up. Root now holds 20 and 30. |

Final tree: root keys $\mathbf{[20,\ 30]}$, leaves $\mathbf{[5\ 10]}$, $\mathbf{[20\ 25]}$ and $\mathbf{[30\ 40]}$, height **2**. Note how the root split at insert 40 is what grew the tree, and the second split only added a key to the existing root.

## Seeing the split tree
<!-- bite: 29d430a2-5fe9-4fd1-be3f-0c5d8b6a0ba1 -->

![The tree after inserting 10, 20, 30, 40, 5 and 25 into nodes holding at most 3 keys: a root holding 20 and 30 above leaves 5 10, 20 25 and 30 40.](../images/db2-04-insert-split-tree.svg)

The middle leaf is highlighted: it is the leaf that split last, when 25 arrived, and 20, its new first key, is the key the split added to the root.


## Worked example 3: counting page reads for search and range
<!-- bite: bff161e6-034e-49bf-9aef-92756fef17e7 -->

**Formula.** A lookup reads one page per level, so pages $=$ height. A range reads the height pages down to the first leaf, then one more page per extra leaf walked until a key passes the end of the range.

**Knowns:** the final tree from worked example 2: height 2, root [20, 30], leaves [5 10], [20 25] and [30 40], leaves linked in order.

**Want:** pages read and result for search 25, search 99 and range 10 to 30 $= ?$

## Worked example 3 continued: counting page reads for search and range
<!-- bite: ea87bdd1-261b-40e0-b5a9-185329669d63 -->

**Put in the values:** search 25 follows the root to leaf [20 25]: $\mathbf{2}$ pages, found. Search 99 follows the root to leaf [30 40]: $\mathbf{2}$ pages, not found — a miss costs the same as a hit, because every leaf sits at the same depth. The range 10 to 30 descends 2 pages to leaf [5 10], then walks the leaf chain through [20 25] and into [30 40], where key 30 is collected and 40 ends the walk: $\mathbf{4}$ pages in all, returning $10, 20, 25, 30$. The range pays for the leaves it walks through, which is why linked leaves matter.

![Page reads on the height-2 tree: searching 25 reads 2 pages and finds it, searching 99 reads 2 pages and misses, and the range 10 to 30 reads 4 pages and returns 10, 20, 25 and 30.](../images/db2-04-search-range-trace.svg)

## 4. Clustered and secondary indexes
<!-- bite: c0bd1391-15fe-468c-bd73-f354c70d6482 -->

**Covered in [[databases/03-storage-and-page-layout|note 03]], and it's the difference that decides an index's cost.**

- **Clustered (InnoDB's primary key)**: the table *is* the tree. Leaves contain the full rows.
- **Secondary index**: leaves contain the indexed key plus a pointer to the row.

**What the pointer is matters enormously:**

| | Secondary leaf holds | Lookup cost |
|---|---|---|
| **PostgreSQL (heap)** | `ctid`: (page, slot) | index → heap page |
| **InnoDB (clustered)** | **the primary key** | index → **primary-key tree traversal** |

> **So in InnoDB every secondary index lookup is two B-tree traversals**, and **a wide primary key inflates every secondary index**, because the primary key is copied into each one. **A 40-byte natural primary key across six secondary indexes wastes a great deal of space and reading.** That's another argument for narrow surrogate keys.

## Seeing which scan a query used: `EXPLAIN`
<!-- bite: ef6bcfb5-0f34-4e21-952f-50b8a9198983 -->

**`EXPLAIN` is a command you put in front of a query to make the database print its plan: the steps it chose to answer that query.** `EXPLAIN ANALYZE` also runs the query and adds the real row counts and times, and `BUFFERS` adds how many pages each step read. A plan looks like this:

```text
Index Scan using orders_customer_id_idx on orders  (actual rows=40 loops=1)
  Index Cond: (customer_id = 42)
  Buffers: shared hit=43
```

In this lesson you only need the first word of each step, which names the scan:

- **`Seq Scan`**: reads every page of the table, no index.
- **`Index Scan`**: walks the index, then fetches each matching row from the table.
- **`Index Only Scan`**: answers from the index alone, never touching the table.
- **`Bitmap Heap Scan`**: collects the matching row positions from the index first, then reads those table pages in page order.

Reading a whole plan, joins and cost estimates included, comes in [[databases/07-join-algorithms-and-the-optimiser/index|Join Algorithms and the Optimiser]].

## 5. Index-only scans
<!-- bite: c55fa354-b0cc-4c02-ae9e-012ef8b61c4f -->

**The optimisation worth designing for.** If **every column the query needs is in the index**, the database never touches the table:

```sql
CREATE INDEX orders_customer_total ON orders (customer_id) INCLUDE (total);

SELECT total FROM orders WHERE customer_id = 42;
-- both columns are in the index → no heap access
```

**PostgreSQL calls it an *index-only scan*, and it needs the visibility map to confirm each page is all-visible.** Otherwise it must check the heap for each row's visibility anyway. In the lab, right after `VACUUM`, the plan shows `Index Only Scan` with **`Heap Fetches: 0`**. After an `UPDATE` of customer 42's orders, with no vacuum since, the same query shows `Heap Fetches: 40`: still called an index-only scan, but reading the table for every row. **So a table that hasn't been vacuumed recently loses index-only scans**, which is a real and confusing performance regression → [[databases/09-mvcc-and-concurrency-control/index|MVCC]].


## `INCLUDE` columns: stored without ordering
<!-- bite: d82d0cd9-0d29-432a-a3c5-7e95fe6fde27 -->

**`INCLUDE` columns** (PostgreSQL 11+, SQL Server) store extra columns in the leaves **without** making them part of the key, so they don't affect ordering or uniqueness, and don't bloat the internal nodes.

## 6. Composite indexes and the leftmost rule
<!-- bite: 80c8de67-913a-4093-8594-9c8ced885943 -->

**An index on `(a, b, c)` is sorted by `a`, then by `b` within each `a`, then by `c`.** In words: the index can only narrow a search using its columns from the left, each tested for equality, and then at most one range. A column after a gap, or after a range, can only filter rows the index has already found.

| Query | Uses index? |
|---|---|
| `WHERE a = 1` | ✅ |
| `WHERE a = 1 AND b = 2` | ✅ |
| `WHERE a = 1 AND b = 2 AND c = 3` | ✅ fully |
| `WHERE b = 2` | ❌ **cannot narrow** (but see skip scan, below) |
| `WHERE a = 1 AND c = 3` | ⚠️ narrows by `a` only, then filters |
| `WHERE a > 1 AND b = 2` | ⚠️ a range on `a` stops `b` narrowing |

The lab's `usable_prefix` encodes the table, and its tests check every row of it.


## The leftmost-prefix rule
<!-- bite: f418854d-bf5f-4e18-8d99-1f50b35cda62 -->

> **The leftmost prefix rule.** Think of a phone book sorted by (surname, forename): finding everyone called "Smith" is easy; finding everyone called "John" means reading the whole book.
>
> **Note the last row: once you use a range, later columns can't narrow the search.** So **put equality columns before range columns** when ordering a composite index. That one rule fixes a lot of underperforming indexes.

**Ordering guidance:** equality columns first, then the range column, then columns needed only for output. **Selectivity matters less than people say**; the leftmost rule dominates.


## Predicting with (customer_id, created_at)
<!-- bite: c6f2cdb1-d6d7-4925-a975-dbdd63a0260a -->

**Predict before reading on.** The shop's orders have an index on `(customer_id, created_at)`, with 50,000 different customers. What does PostgreSQL do for `WHERE customer_id = 42 AND created_at > '2026-06-01'`? For `WHERE created_at` in one particular hour, with no customer? Now replace the index with one on `(status, created_at)`, where `status` has only two values. What happens to the hour query?

<details>
<summary>After your prediction</summary>

The first uses the index, with both columns narrowing the search. The hour query **can't use it**, and PostgreSQL reads the whole table: a `Seq Scan` through all 10,310 pages, throwing away 999,880 rows to find 120.

The third is new in **PostgreSQL 18: skip scan**. With `(status, created_at)`, the planner searches the index once for each `status` value, as if you'd written `status = 'complete' AND …` and then `status = 'pending' AND …`. The hour query becomes an `Index Scan` reading 21 pages. It works only when the leading column has **few distinct values**. With 50,000 customers it would mean 50,000 searches, so the planner still prefers the sequential scan. The leftmost rule still describes what a B-tree can narrow; skip scan is a way to run several narrow searches cheaply. The lab checks all three plans.

</details>

## Worked example 4: what a composite index narrows by
<!-- bite: 333f2368-bc63-4a4f-a740-234a9b507042 -->

**Formula.** An index on $(a, b)$ is sorted by $a$, then by $b$ within each $a$. The usable prefix is the leading equality columns, then at most one range column; anything after a gap or a range only filters.

**Knowns:** an index on $(customer\_id, created\_at)$ over 1,000,000 orders belonging to 50,000 customers, so each customer has $1000000 / 50000 = 20$ orders.

**Want:** the usable prefix for equality on customer_id with a created_at range, a created_at range alone, and a customer_id range alone $= ?$

## Worked example 4 continued: what a composite index narrows by
<!-- bite: dadd969c-ea16-41bf-a042-08d485ac8216 -->

**Put in the values:** equality on $customer\_id$ then a range on $created\_at$ uses **both columns**: it narrows a million orders to one customer's 20, then applies the date range inside them. A $created\_at$ range alone has no leading column, so the usable prefix is **empty** — a scan, or a skip scan where the planner finds one cheap enough. A $customer\_id$ range alone uses **customer_id only**, and $created\_at$ can only filter rows already found. Equality first, then the one range column, is the ordering rule this arithmetic keeps pointing at.

![What an index on customer_id and created_at can narrow by: equality on customer_id plus a date range uses both columns and leaves about 20 rows, a date range alone narrows by neither column, and a customer range alone uses only customer_id.](../images/db2-04-composite-prefix.svg)

## 7. Index types beyond B-tree
<!-- bite: d8f23aba-00f8-4e94-ba47-ed71908c3bb4 -->

| Type | Good for | Cannot do |
|---|---|---|
| **B-tree** | equality, **ranges**, sorting, prefix `LIKE` | — the default for a reason |
| **Hash** | equality only | ranges, ordering |
| **GIN** | **arrays, JSONB, full-text**: many keys per row | slow to update |
| **GiST** | geometric, ranges, nearest-neighbour | |
| **BRIN** | **huge naturally ordered tables**: tiny index | unordered data |
| **Bitmap** | low-cardinality columns in OLAP | high update rates |


## BRIN: a tiny index for ordered data
<!-- bite: 6a9d6aaa-49b5-4dab-ad4e-2f0c088bd833 -->

**BRIN deserves a mention** because it's underused: it stores the minimum and maximum per range of pages, so an index on a billion-row time-series table can be **kilobytes** rather than gigabytes. **It only works if the data's physical order follows the indexed column**, which is exactly true for append-only time series.


## Partial and expression indexes
<!-- bite: e0020979-94e0-438f-909d-137f7b3b2ba1 -->

**Partial indexes** index a subset of rows:

```sql
CREATE INDEX orders_pending ON orders (created_at) WHERE status = 'pending';
```

**If 1% of orders are pending, the index is about 1% of the size**: in the lab, 240 KB against 21.4 MB for the same index on every row. It stays hot in memory, which makes it **excellent for queue-like tables**.

**Expression indexes** index a computed value, `lower(email)`, which is required for an index to serve `WHERE lower(email) = …` (section 8).

## 8. When indexes make things worse
<!-- bite: 7619b2a6-ecb4-4628-9789-f5386f279abc -->

**Every index is a cost**, and this is the half people skip:

- **Writes slow down.** Every `INSERT`, `UPDATE` and `DELETE` must maintain every index, and log the change to each. In the lab, 10,000 inserts into a table with four extra indexes write **3.0 times** the WAL of the same inserts with only a primary key.
- **Space.** Indexes commonly exceed the table's size in total.
- **Memory pressure.** Index pages compete with table pages for the buffer cache.
- **The planner gets more choices**, and more chances to choose badly.

**Predict before reading on.** An index exists on `status`. 99% of orders are `complete` and 1% `pending`. Which of `WHERE status = 'complete'` and `WHERE status = 'pending'` uses the index?

<details>
<summary>After your prediction</summary>

Only `pending`. For `complete`, the planner chooses a **sequential scan**, and it's right: fetching 99% of rows one index entry at a time means jumping around the table, which costs more than reading it straight through. The lab checks both plans. This surprises people more than anything else about indexes.

</details>


## When an index will not be used at all
<!-- bite: e4569342-ed3b-457c-925f-d302714ebd05 -->

**When an index won't be used at all:**

1. **Low selectivity**, as above.
2. **A function applied to the column.** In the lab, `WHERE lower(email) = 'user42@example.com'` is a `Seq Scan` despite an index on `email`; after `CREATE INDEX ON orders (lower(email))` it's an `Index Scan`.
3. **Implicit type casts.** `WHERE varchar_col = 123` may cast the column, not the literal.
4. **A leading wildcard.** `LIKE '%foo'` can't use a B-tree prefix. Use trigrams (`pg_trgm`) or full-text search.
5. **`OR` across columns**, which is sometimes better as a `UNION` of two indexed queries.

**Find unused indexes:**

```sql
SELECT relname, indexrelname, idx_scan
FROM pg_stat_user_indexes WHERE idx_scan = 0;
```

**Drop them.** An index with zero scans is pure write cost → [[databases/12-operating-a-database|operating a database]].

## 9. Practical notes
<!-- bite: c0135df9-5636-45eb-bde8-372ef83cf981 -->

- **Index your foreign keys.** Most databases don't do it automatically, and **an unindexed foreign key makes deletes on the parent table scan the child**, a common cause of mysterious lock contention.
- **Index what you filter, join and sort on**, in that order of priority.
- **Prefer fewer, wider composite indexes** to many single-column ones. One index on `(a, b)` serves `WHERE a` too; two separate indexes serve neither combination well.
- **`CREATE INDEX CONCURRENTLY`** in PostgreSQL. A plain `CREATE INDEX` blocks writes for the duration; on a large production table, that's an outage.
- **Rebuild bloated indexes** with `REINDEX CONCURRENTLY`.
- **Check it's used.** `EXPLAIN (ANALYZE, BUFFERS)`. **Creating an index and not verifying it's used is the most common wasted effort in database tuning** → [[databases/07-join-algorithms-and-the-optimiser/index|reading EXPLAIN]].

## 10. The lab: a model tree, and a real database
<!-- bite: 5da3b1e0-d452-4518-8d5b-ec37ca7959e7 -->

`btree.py` is a B+ tree you can watch: inserts with splits, lookups and range scans that count page reads, the `levels` arithmetic, and the leftmost-prefix rule. `test_btree.py` checks the model. `test_postgres.py` loads a million orders into a real PostgreSQL database and checks every PostgreSQL claim in this lesson by reading `EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)`: the index depth with `pageinspect`, the four pages per lookup, the composite and skip-scan plans, index-only scans before and after an update, the selectivity and expression-index cases, the partial index's size, and the write cost in WAL bytes.

[`labs/shared/with-postgres.sh`](https://github.com/kingsleydaprime/knowledgebase/tree/main/databases/04-b-trees-and-indexes/labs/shared) creates a throwaway PostgreSQL cluster in a temporary folder, reachable through a socket there and a random port on 127.0.0.1 only, runs the tests, and deletes it. It turns off autovacuum and parallel query, so plans are the same on every run, and durability, because nothing is kept.

## 10. The lab: the model B+ tree in `btree.py`
<!-- bite: bd33bde3-04ea-45b9-98ac-edb15becf2a4 -->

```python
"""A B+ tree you can watch, the arithmetic of its height, and the leftmost-prefix rule of composite indexes.
A teaching model: one node is one "page", and every node visited counts as one page read."""
import math
from dataclasses import dataclass, field
from typing import Any


def levels(rows: int, keys_per_leaf: int, fanout: int) -> int:
    """How many levels a B+ tree needs: one level of leaves, then enough internal levels to point at them all."""
    leaves = math.ceil(rows / keys_per_leaf)
    return 1 + max(0, math.ceil(math.log(leaves, fanout) - 1e-12))  # tiny slack so exact powers don't round up


@dataclass
class Leaf:
    keys: list = field(default_factory=list)
    values: list = field(default_factory=list)
    next: "Leaf | None" = None  # the leaves form a linked list, for range scans


@dataclass
class Internal:
    keys: list = field(default_factory=list)  # routing only: children[i] holds keys < keys[i]
    children: list = field(default_factory=list)


class BPlusTree:
    """Keys and values live only in the leaves. A node holds at most `max_keys` keys; one more and it splits."""

    def __init__(self, max_keys: int):
        if max_keys < 3:
            raise ValueError("max_keys must be at least 3")
        self.max_keys = max_keys
        self.root: Leaf | Internal = Leaf()
        self.height = 1

    def search(self, key) -> tuple[Any, int]:
        """(value or None, pages read). Always reads exactly `height` pages: every leaf is at the same depth."""
        node, pages = self.root, 1
        while isinstance(node, Internal):
            node, pages = node.children[self._child(node, key)], pages + 1
        i = self._find(node.keys, key)
        return (node.values[i] if i < len(node.keys) and node.keys[i] == key else None), pages

    def range(self, lo, hi) -> tuple[list, int]:
        """Values for lo <= key <= hi, and pages read: down the tree once, then along the leaf chain."""
        node, pages = self.root, 1
        while isinstance(node, Internal):
            node, pages = node.children[self._child(node, lo)], pages + 1
        found = []
        while node is not None:
            for k, v in zip(node.keys, node.values):
                if k > hi:
                    return found, pages
                if k >= lo:
                    found.append(v)
            node = node.next
            if node is not None:
                pages += 1
        return found, pages

    def insert(self, key, value) -> None:
        split = self._insert(self.root, key, value)
        if split:  # the root split: the only way the tree grows a level
            separator, right = split
            self.root = Internal([separator], [self.root, right])
            self.height += 1

    def _insert(self, node, key, value):
        if isinstance(node, Leaf):
            i = self._find(node.keys, key)
            if i < len(node.keys) and node.keys[i] == key:
                node.values[i] = value  # an existing key: replace
                return None
            node.keys.insert(i, key)
            node.values.insert(i, value)
            if len(node.keys) <= self.max_keys:
                return None
            mid = len(node.keys) // 2  # split in half; the right half's first key is copied up
            right = Leaf(node.keys[mid:], node.values[mid:], node.next)
            node.keys, node.values, node.next = node.keys[:mid], node.values[:mid], right
            return right.keys[0], right
        i = self._child(node, key)
        split = self._insert(node.children[i], key, value)
        if not split:
            return None
        separator, right = split
        node.keys.insert(i, separator)
        node.children.insert(i + 1, right)
        if len(node.keys) <= self.max_keys:
            return None
        mid = len(node.keys) // 2  # an internal split moves the middle key up, rather than copying it
        up = node.keys[mid]
        sibling = Internal(node.keys[mid + 1:], node.children[mid + 1:])
        node.keys, node.children = node.keys[:mid], node.children[:mid + 1]
        return up, sibling

    @staticmethod
    def _find(keys: list, key) -> int:
        lo, hi = 0, len(keys)
        while lo < hi:
            mid = (lo + hi) // 2
            if keys[mid] < key:
                lo = mid + 1
            else:
                hi = mid
        return lo

    @staticmethod
    def _child(node: Internal, key) -> int:
        i = 0
        while i < len(node.keys) and key >= node.keys[i]:
            i += 1
        return i


def usable_prefix(index: tuple[str, ...], equal: set[str], ranges: set[str]) -> list[str]:
    """The index columns that narrow the search: equality columns from the left, then at most one range column.
    Columns after a range, or after a gap, can only filter rows the index has already found."""
    used = []
    for column in index:
        if column in equal:
            used.append(column)
        elif column in ranges:
            used.append(column)
            break  # after a range, the next column isn't sorted within it
        else:
            break  # a gap: nothing to the right can be used to narrow
    return used
```

## 10. The lab: checking the model tree
<!-- bite: b078296a-d1f1-461a-a186-b4a9d41317ee -->

```python
import math
import random
import unittest

from btree import BPlusTree, Internal, Leaf, levels, usable_prefix


class Model(unittest.TestCase):
    def test_why_not_a_binary_tree(self):
        self.assertEqual(math.ceil(math.log2(10**8)), 27)  # a balanced binary tree over 100 million keys: 27 levels
        self.assertEqual(levels(10**8, 367, 400), 4)  # a B+ tree: 4, and the top two or three stay in memory
        self.assertEqual(levels(10**6, 367, 400), 3)  # a million rows: 3, as Postgres reports below

    def test_splits_keep_every_leaf_at_the_same_depth(self):
        tree = BPlusTree(max_keys=3)
        for k in range(1, 11):
            tree.insert(k, f"v{k}")
        self.assertEqual(tree.height, 3)
        self.assertIsInstance(tree.root, Internal)
        self.assertEqual(tree.root.keys, [7])  # the separator that last moved up
        leaves, node = [], tree.root
        while isinstance(node, Internal):
            node = node.children[0]
        while node:
            leaves.append(node.keys)
            node = node.next
        self.assertEqual(leaves, [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]])  # linked, in order

    def test_a_lookup_reads_one_page_per_level(self):
        tree = BPlusTree(max_keys=3)
        for k in range(1, 11):
            tree.insert(k, f"v{k}")
        self.assertEqual(tree.search(7), ("v7", 3))
        self.assertEqual(tree.search(99), (None, 3))  # a miss costs the same
        self.assertEqual(tree.range(4, 8), (["v4", "v5", "v6", "v7", "v8"], 6))  # down once, then along the leaves

    def test_a_million_keys_three_pages(self):
        keys = list(range(1_000_000))
        random.Random(1).shuffle(keys)
        tree = BPlusTree(max_keys=400)
        for k in keys:
            tree.insert(k, k)
        self.assertEqual((tree.height, tree.search(424_242)), (3, (424_242, 3)))

    def test_the_leftmost_prefix_rule(self):
        index = ("a", "b", "c")
        self.assertEqual(usable_prefix(index, {"a"}, set()), ["a"])
        self.assertEqual(usable_prefix(index, {"a", "b", "c"}, set()), ["a", "b", "c"])
        self.assertEqual(usable_prefix(index, {"b"}, set()), [])  # no leading column: can't narrow
        self.assertEqual(usable_prefix(index, {"a", "c"}, set()), ["a"])  # a gap at b: c only filters
        self.assertEqual(usable_prefix(index, {"b"}, {"a"}), ["a"])  # a range on a: b only filters
        self.assertEqual(usable_prefix(index, {"a"}, {"b"}), ["a", "b"])  # equality first, then the range


if __name__ == "__main__":
    unittest.main()
```

## 10. The lab: checking it on a real PostgreSQL
<!-- bite: a379bcc8-53f2-4ddb-b2f3-212d487f54b6 -->

```python
"""The same ideas, checked on a real PostgreSQL 18 with a million rows. Run through ../shared/with-postgres.sh."""
import json
import unittest

import psycopg

SETUP = """
CREATE EXTENSION IF NOT EXISTS pageinspect;
CREATE TABLE orders AS
SELECT i AS id, i % 50000 AS customer_id,
       timestamptz '2026-01-01 00:00Z' + i * interval '30 seconds' AS created_at,
       (i::bigint * 7919 % 10000)::int AS total,       -- i * 7919 alone overflows a 32-bit integer
       CASE WHEN i % 100 = 0 THEN 'pending' ELSE 'complete' END AS status,
       'User' || i || '@Example.com' AS email
FROM generate_series(1, 1000000) AS i;
ALTER TABLE orders ADD PRIMARY KEY (id);
VACUUM ANALYZE orders;
"""


def nodes(plan: dict):
    """Every node of an EXPLAIN plan, top first."""
    yield plan
    for child in plan.get("Plans", []):
        yield from nodes(child)


class Postgres(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = psycopg.connect(autocommit=True)  # PGHOST etc. come from with-postgres.sh
        for statement in SETUP.split(";\n"):  # one at a time: several in one call run as one transaction,
            if statement.strip():  # and VACUUM refuses to run inside a transaction
                cls.db.execute(statement)

    @classmethod
    def tearDownClass(cls):
        cls.db.close()

    def explain(self, sql: str) -> list[dict]:
        row = self.db.execute(f"EXPLAIN (ANALYZE, BUFFERS, TIMING OFF, FORMAT JSON) {sql}").fetchone()
        plan = row[0] if isinstance(row[0], list) else json.loads(row[0])
        return list(nodes(plan[0]["Plan"]))

    def pages(self, plan: list[dict]) -> int:
        top = plan[0]
        return top["Shared Hit Blocks"] + top["Shared Read Blocks"]  # the top node's counts include its children's

    def test_a_million_row_index_has_three_levels_and_a_lookup_reads_four_pages(self):
        level = self.db.execute("SELECT level FROM bt_metap('orders_pkey')").fetchone()[0]
        self.assertEqual(level, 2)  # the root is at level 2: levels 2, 1 and 0 (the leaves)
        plan = self.explain("SELECT * FROM orders WHERE id = 424242")
        self.assertEqual(plan[0]["Node Type"], "Index Scan")
        self.assertEqual(self.pages(plan), 4)  # three index pages, then the table page with the row

    def test_a_composite_index_serves_its_leading_column_not_the_second_alone(self):
        self.db.execute("CREATE INDEX orders_customer_created ON orders (customer_id, created_at)")
        try:
            both = self.explain("SELECT * FROM orders WHERE customer_id = 42 AND created_at > '2026-06-01'")
            self.assertIn("orders_customer_created", [n.get("Index Name") for n in both])
            second = self.explain("SELECT * FROM orders WHERE created_at >= '2026-06-01' AND created_at < '2026-06-01 01:00'")
            self.assertEqual(second[0]["Node Type"], "Seq Scan")  # 50,000 customers to skip through: not worth it
        finally:
            self.db.execute("DROP INDEX orders_customer_created")

    def test_skip_scan_uses_an_index_without_its_leading_column_when_that_has_few_values(self):
        self.db.execute("CREATE INDEX orders_status_created ON orders (status, created_at)")
        try:
            plan = self.explain("SELECT * FROM orders WHERE created_at >= '2026-06-01' AND created_at < '2026-06-01 01:00'")
            self.assertEqual((plan[0]["Node Type"], plan[0]["Index Name"]), ("Index Scan", "orders_status_created"))
            self.assertEqual(plan[0]["Actual Rows"], 120)
            self.assertLess(self.pages(plan), 50)  # a few searches, one per status value: 21 pages; a full scan reads 10,310
        finally:
            self.db.execute("DROP INDEX orders_status_created")

    def test_an_index_only_scan_needs_a_vacuumed_table(self):
        self.db.execute("CREATE INDEX orders_customer_total ON orders (customer_id) INCLUDE (total)")
        try:
            self.db.execute("VACUUM orders")
            clean = self.explain("SELECT total FROM orders WHERE customer_id = 42")
            self.assertEqual((clean[0]["Node Type"], clean[0]["Heap Fetches"]), ("Index Only Scan", 0))
            self.db.execute("UPDATE orders SET total = total + 1 WHERE customer_id = 42")  # pages no longer all-visible
            dirty = self.explain("SELECT total FROM orders WHERE customer_id = 42")
            self.assertGreater(dirty[0]["Heap Fetches"], 0)  # it had to check the table after all
        finally:
            self.db.execute("DROP INDEX orders_customer_total")
            self.db.execute("VACUUM orders")

    def test_the_planner_refuses_an_index_that_matches_most_rows(self):
        self.db.execute("CREATE INDEX orders_status ON orders (status)")
        try:
            self.db.execute("ANALYZE orders")
            self.assertEqual(self.explain("SELECT * FROM orders WHERE status = 'complete'")[0]["Node Type"], "Seq Scan")  # 99%
            self.assertEqual(self.explain("SELECT * FROM orders WHERE status = 'pending'")[0]["Node Type"], "Index Scan")  # 1%
        finally:
            self.db.execute("DROP INDEX orders_status")

    def test_a_function_on_the_column_needs_an_expression_index(self):
        self.db.execute("CREATE INDEX orders_email ON orders (email)")
        try:
            query = "SELECT * FROM orders WHERE lower(email) = 'user42@example.com'"
            self.assertEqual(self.explain(query)[0]["Node Type"], "Seq Scan")  # the index on email doesn't help
            self.db.execute("CREATE INDEX orders_email_lower ON orders (lower(email))")
            self.db.execute("ANALYZE orders")
            self.assertEqual(self.explain(query)[0]["Node Type"], "Index Scan")
        finally:
            self.db.execute("DROP INDEX IF EXISTS orders_email; DROP INDEX IF EXISTS orders_email_lower")

    def test_a_partial_index_is_a_fraction_of_the_size(self):
        self.db.execute("CREATE INDEX orders_pending ON orders (created_at) WHERE status = 'pending'")
        self.db.execute("CREATE INDEX orders_created ON orders (created_at)")
        try:
            partial, full = self.db.execute("SELECT pg_relation_size('orders_pending'), pg_relation_size('orders_created')").fetchone()
            self.assertLess(partial / full, 0.02)  # 1% of the rows, about 1% of the size
        finally:
            self.db.execute("DROP INDEX orders_pending; DROP INDEX orders_created")

    def test_every_index_is_paid_for_on_every_write(self):
        self.db.execute("""
            CREATE TABLE plain (id int PRIMARY KEY, a int, b int, c int, d int);
            CREATE TABLE indexed (id int PRIMARY KEY, a int, b int, c int, d int);
            CREATE INDEX ON indexed (a); CREATE INDEX ON indexed (b); CREATE INDEX ON indexed (c); CREATE INDEX ON indexed (d);
        """)
        wal = []
        for table in ["plain", "indexed"]:
            before = self.db.execute("SELECT pg_current_wal_insert_lsn()").fetchone()[0]
            self.db.execute(f"INSERT INTO {table} SELECT i, i * 31 % 1000, i * 37 % 1000, i * 41 % 1000, i * 43 % 1000 FROM generate_series(1, 10000) i")
            wal.append(self.db.execute("SELECT pg_wal_lsn_diff(pg_current_wal_insert_lsn(), %s)", [before]).fetchone()[0])
        self.assertGreater(wal[1] / wal[0], 2.5)  # four more indexes: about three times the log written


if __name__ == "__main__":
    unittest.main()
```

## 10. The lab: where the code lives, and how to run it
<!-- bite: cee7c215-e250-49b4-83a9-6cdbf7cc6e3d -->

**Lab:** the code is in [`databases/04-b-trees-and-indexes/labs/python/`](https://github.com/kingsleydaprime/knowledgebase/tree/main/databases/04-b-trees-and-indexes/labs/python). From the vault root, `python3 labs/run.py b-trees-and-indexes/python` runs everything and checks this page still shows the same code. It needs PostgreSQL 16 or later installed (`initdb` and `pg_ctl`); `uv` fetches the psycopg driver on the first run. Expect 13 passing tests in about 25 seconds, most of it loading the million rows and the model's million inserts.

## Common pitfalls
<!-- bite: aa2f4fcc-895e-4228-b3dd-d3c5cf4098f2 -->

1. **Indexing a column, then filtering on a function of it.** `lower(email)`, `date(created_at)`: index the expression instead.
2. **Composite indexes in the wrong order.** Equality columns first, then the range column.
3. **Expecting an index to be used for a common value.** For a large share of rows, a sequential scan is right.
4. **Never vacuuming a table that relies on index-only scans.** Every row goes back to the table.
5. **Adding indexes "just in case".** Each one is paid for on every write. Check `idx_scan` and drop unused ones.
6. **`CREATE INDEX` without `CONCURRENTLY` on a busy production table.** Writes are blocked until it finishes.
7. **Not checking the plan.** An index that isn't in `EXPLAIN` output isn't helping.

## Limits: where a B-tree index stops helping
<!-- bite: 589747b3-01fb-4f18-8cb8-cf281d03f665 -->

- **Indexes are paid for on every write.** Each one is maintained on every insert, update and delete, and logged; the lab measures about three times the WAL with four extra indexes.
- **A common value is scanned, not sought.** When most rows match, reading the table in order beats jumping through an index, and the planner is right to refuse.
- **Only a prefix narrows.** After a range column, later index columns filter; they do not narrow. Skip scans work around this only when the leading column has few distinct values.
- **Index-only scans need a vacuumed table.** Without an all-visible map, the scan still checks the heap for every row.

## Check your understanding
<!-- bite: 40ea5ab1-b6db-491d-8114-cb0b3122d618 -->

Attempt these without the note, then compare your reasoning with the answers.

1. <!-- q: exact id="17e9338d" answer="3" -->
   Each B+ tree page holds about 300 keys. How many levels does the tree need to index 5 million rows?

   <details><summary>Answer</summary>

   3. Two levels reach 300² = 90,000 rows, which is too few; three reach 300³ = 27,000,000, which is enough. In logs: $\log_{300}(5 \times 10^6) \approx 2.70$, rounded up to 3. A balanced binary tree divides by only 2 per level, so it would need $\log_2(5 \times 10^6) \approx 22.3$, rounded up to 23 levels, and each level can be a separate page read.

   </details>

2. <!-- q: open id="f3c77c27" -->
   A lookup through a three-level B+ tree in PostgreSQL reads four pages. Where does each one come from?

   <details><summary>Answer</summary>

   Three from the index: the root (level 2), an internal page (level 1) and a leaf (level 0). One from the table: the heap page holding the row the leaf points to.

   </details>

3. <!-- q: mcq id="ac05bf7c" -->
   An index exists on `(customer_id, created_at)`. Which `WHERE` clause can use both columns to narrow the search?

   - [ ] `WHERE created_at > X`
   - [x] `WHERE customer_id = 7 AND created_at > X`
   - [ ] `WHERE customer_id > 7 AND created_at = X`
   - [ ] None of them

   <details><summary>Answer</summary>

   `customer_id = 7 AND created_at > X`: equality on the leading column, then a range on the next. `created_at > X` alone has no leading column, so it can't narrow (it's a sequential scan, or a skip scan if that's cheaper). With `customer_id > 7 AND created_at = X`, only `customer_id` narrows, because after a range, `created_at` isn't sorted across different customers, so it can only filter.

   </details>

4. <!-- q: open id="60a0f95e" -->
   A query filters on `created_at` alone. One index is on `(status, created_at)`, where `status` has 2 distinct values. Another is on `(customer_id, created_at)`, where `customer_id` has 50,000 distinct values. Why might PostgreSQL 18 use a skip scan on the first index but not the second?

   <details><summary>Answer</summary>

   A skip scan searches the index once per distinct value of the leading column. With `status` that's about two searches. With `customer_id` it's 50,000 searches, which costs more than reading the table, so the planner rejects it.

   </details>

5. <!-- q: open id="d4b3bb2e" -->
   An index-only scan's `Heap Fetches` goes from 0 to 40 after an `UPDATE`. Why, and what brings it back to 0?

   <details><summary>Answer</summary>

   The `UPDATE` wrote new row versions, so those pages are no longer marked all-visible in the visibility map, and an index-only scan must check the table to see which version each transaction may see. `VACUUM` marks the pages all-visible again.

   </details>

6. <!-- q: open id="f15ea490" -->
   Why is a sequential scan the right plan for `WHERE status = 'complete'` when 99% of rows match?

   <details><summary>Answer</summary>

   Fetching 99% of rows through the index means jumping between table pages almost a million times, in index order rather than physical order, and reading most pages several times. Reading the table straight through reads each page once, in order. Below a few per cent, the index wins; well above it, the sequential scan does.

   </details>

## Check your understanding: worked problems
<!-- bite: 9c70a670-9977-4a88-80c3-2277ca0ce550 -->

Work each one out on paper first, then open the answer. Fresh sizes, same methods as the worked examples.

1. <!-- q: exact id="eaa2b2aa" answer="3" -->
   Each leaf holds about 200 keys and the fanout is about 250. How many levels does a B+ tree need for 5,000,000 rows?

   <details><summary>Answer</summary>

   3. Leaves $= \lceil 5000000 / 200 \rceil = 25000$. One level reaches 250 leaves and two reach $250^2 = 62500$, which covers 25,000 leaves, so levels $= 2 + 1 = \mathbf{3}$ — worked example 1 with fresh sizes.

   </details>

2. <!-- q: exact id="59eb8ab4" answer="70" -->
   Into a tree whose nodes hold at most 3 keys you insert 50, 60, 70 and then 80. What separator does the root hold afterwards?

   <details><summary>Answer</summary>

   70. The first leaf holds 50 60 70; inserting 80 overflows it, so it splits into 50 60 and 70 80, and the right half's first key, $\mathbf{70}$, is copied up — worked example 2's first split.

   </details>

3. <!-- q: exact id="95a97daa" answer="5" -->
   A tree has height 3 with leaves [1 2], [3 4], [5 6], [7 8] and [9 10] linked in order. How many pages does the range 3 to 6 read?

   <details><summary>Answer</summary>

   5. Three pages down to leaf [3 4], one more along the chain to [5 6], and one more into [7 8] to discover that 7 is past the end: $3 + 1 + 1 = \mathbf{5}$ pages, returning 3, 4, 5, 6 — worked example 3's counting.

   </details>

4. <!-- q: exact id="32fbc3c0" answer="0.8" accept="0.8 MB" -->
   A full index on a table is 40 MB. A partial index keeps only the 2% of rows that are pending. About how large is the partial index, in MB?

   <details><summary>Answer</summary>

   About 0.8 MB. $40 \times 0.02 = \mathbf{0.8}$ MB, plus page rounding — the lab's 1% partial index measured 240 KB against 21.4 MB for the full one, the same proportion.

   </details>

## Practice — independent task
<!-- bite: f96ed742-7241-424b-a42a-935c69eef795 -->

**Design indexes for three queries, predict, then verify.**

1. Extend `test_postgres.py`'s setup with a `customers` table (100,000 rows, with `country` and `signed_up_at`), and add `customer_id` as a foreign key on orders.
2. For each query, write down the index you'd create and the plan you expect *before* running anything:
   - the latest 20 orders for one customer, newest first;
   - all pending orders older than a week, oldest first;
   - customers from one country who signed up this year.
3. Create your indexes, and add a test per query that checks the plan's node type and index name, and that it reads fewer than 50 pages.

**Done when:** all three tests pass, your written predictions are next to the measured plans, and every wrong prediction has one sentence on why. (This week's "by Sunday" task, a slow query from a real project fixed with `EXPLAIN ANALYZE`, comes after the [[databases/07-join-algorithms-and-the-optimiser/index|next lesson]].)

<details>
<summary>Hints — after your attempt</summary>

- "Newest first" for one customer: `(customer_id, created_at DESC)` serves both the filter and the order, so there's no sort node.
- "Pending, oldest first": the partial index from section 7, `(created_at) WHERE status = 'pending'`.
- Country plus signed-up date: equality first, `(country, signed_up_at)`.

</details>

## Before moving on
<!-- bite: 2069e4d8-97ea-4943-b935-fd0f3be988d0 -->

You can work out a B+ tree's height and a lookup's page reads, design a composite index with equality before range, read an index scan, index-only scan, bitmap scan and sequential scan in `EXPLAIN`, and explain when an index won't be used and what each one costs.

**Recap.** A B+ tree puts hundreds of keys in each page-sized node, so a million rows need 3 levels and a hundred million 4; a lookup reads one page per level plus the row's table page, 4 pages in the lab. All values sit in linked leaves, so ranges are cheap. A composite index narrows by its leading equality columns and then one range; PostgreSQL 18's skip scan can work around a leading column with few values. Index-only scans skip the table when every needed column is in the index and the table is vacuumed. The planner rightly ignores an index for common values, and can't use one through a function without an expression index. Every index costs space, memory and write work: four extra indexes tripled the WAL per insert.

**Next:** [[databases/05-lsm-trees|LSM Trees]]. A B-tree updates pages in place, which makes writes slow when there are very many; the next lesson shows the other way to store data, built for writing fast.

## Related
<!-- bite: dd397554-aa78-4636-8012-2958b9f3d2be -->

- Previous: [[databases/03-storage-and-page-layout|03 — Storage and Page Layout]] — the pages this tree is built from.
- [[databases/05-lsm-trees|LSM trees]]: the write-optimised alternative
- [[databases/07-join-algorithms-and-the-optimiser/index|Join algorithms and the optimiser]]: how the planner decides to use these
- [[databases/database-design-reference|Database design reference]]: §11, index design strategy
- [[databases/index|Databases map]]

## About this lesson
<!-- bite: eda5e79e-e01a-49b6-9db4-25752ead7754 -->

**Level:** Intermediate → Advanced. **Covers:** Why databases use B+ trees and not binary trees, how an index is actually used, what a composite index can and can't serve, and when adding one makes things worse. Every claim about PostgreSQL in this lesson is checked by the lab on a real PostgreSQL 18 database with a million rows.
