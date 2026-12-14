---
id: 69cd32ad-86f4-46d0-9eaa-f0af0d8fff96
---

# The Relational Model

You can already write `SELECT` and `JOIN` from [[databases/01-your-first-sql|01 — Your First SQL Queries]] — but what do those statements assume a table really is?

## Before you start
<!-- bite: 3ae7b363-b9b9-4665-9694-1a3bd334a168 -->

You can already:

- create a table, fill it with rows and ask it questions in SQL → [[databases/01-your-first-sql|Your First SQL Queries]];
- write a `WHERE` filter, a `JOIN` and an `AVG`, and say roughly what each returns.

After this lesson you will be able to:

1. say what a relation is in set terms, and where SQL departs from the maths (bags, not sets);
2. rewrite a tiny query by hand with selection, projection and a join, and count the rows at each step;
3. explain NULL's three-valued logic and the `NOT IN` trap, with a count;
4. say what declarative querying buys you, and what reading a plan costs you.

## What the relational model is
<!-- bite: f6ef3e8c-09c6-42ab-8b09-915a5c1c533f -->

The relational model is the idea that a database should store data as tables of rows and columns, and that you should ask for what you want without saying how to find it. It came from Edgar Codd in 1970 and almost every database you use today is built on it. Your bank, your school's records and most apps on your phone keep their data in tables like this.

![The customers table as a relation: six rows (tuples) named Ada, Bola, Chidi, Dara, Efe and Femi across three columns (attributes) id, name and city, with the three Lagos rows highlighted.](images/db-02-relation-table.svg)

## Think of it like this
<!-- bite: 23924bc9-f343-4e67-9326-f0a7718f1bc7 -->

Think of a school register that anyone in the office can query in plain sentences: "show me every Lagos pupil" gets the Lagos rows, whoever is asking and however the register is filed in the cabinet. Nobody tells the office clerk which drawer to open first; the clerk picks the fastest route and is free to reorganise the cabinet next term without retraining every teacher. The register's rows are the data, the sentences are the queries, and the cabinet being reorganisable is the whole trick.

**Where the analogy stops working.** A clerk cannot also be a thousand times faster next year because the building changed, and a real optimiser can: add an index or a faster machine and the same sentence gets answered quicker, with the sentence itself untouched. That freedom is data independence, the idea Codd proposed.

## Terms used in this lesson
<!-- bite: 513ccce0-ce75-4066-97cc-cdd8f45fa71e -->

1. **Relation**: This is also known as a **table** in SQL. It is a set of rows sharing the same columns, such as a customers table where every row has an id, a name and a city.
2. **Tuple**: This is also called a **row**. It is one entry in a relation, such as the row for customer 3, Chidi of Lagos.
3. **Attribute**: This is also called a **column**. It is one named slot in a row, such as city, and "Lagos" is one value held in it.
4. **Domain**: This is the data type a column draws its values from, such as text for city or numbers for an id. A domain says what kind of value is allowed, not which values occur.

## More terms used in this lesson
<!-- bite: 47667a97-ecb8-4b3d-a6a5-5c433e91d929 -->

5. **Key**: This is a column (or set of columns) whose values identify one row. A primary key must be present and different on every row.
6. **NULL**: This means the value is unknown or missing, which is not the same as zero or an empty string. Comparisons with it return unknown, not true or false.
7. **Declarative**: This describes saying what result you want without saying the steps. In SQL you write the question; the planner chooses the steps.

## Codd's insight
<!-- bite: ee3dd9d6-f6be-4e50-85ce-f982b4ac178a -->

**1970.** Databases at the time were hierarchical or network models — records linked by explicit pointers, and **queries were written as navigation instructions**: follow this pointer, then that one.

**The problem: your query code encoded the physical layout.** Reorganise the storage and every program broke.

**Codd's proposal** — *A Relational Model of Data for Large Shared Data Banks* — was **data independence**:

> **Describe the data as mathematical relations. Say *what* you want, not *how* to get it. Let the system decide the access path.**

## Data independence: improve the database, not the query
<!-- bite: c04703e3-6b68-4093-b31d-0bc59e4c2899 -->

The quote above is the proposal in one breath. The paragraph that follows is why it matters fifty years on: every optimisation you will meet in lessons 04–07 spends this freedom.

**That separation is why databases can improve without your code changing.** Add an index, upgrade the optimiser, reorganise the storage — the query is unchanged, and it gets faster. **Every optimisation in notes 04–07 is only possible because the query didn't specify a plan.**

## A table is a relation
<!-- bite: d2b406c1-9a00-41eb-969b-001af13b6023 -->

**Literally**, in the sense from [[mathematics/02-discrete-math/04-sets-relations-and-functions|set theory]]:

**A relation is a subset of the Cartesian product of its attribute domains.**

| Formal | SQL |
|---|---|
| relation | table |
| tuple | row |
| attribute | column |
| domain | data type |
| cardinality | row count |
| degree | column count |

## Where SQL departs from the maths
<!-- bite: e937d6a4-0bb5-4b6d-b60e-82e7cdc377f6 -->

A mathematical relation is a set: no duplicate rows, no order. SQL tables keep the rows but loosen both rules, and the two departures below are the ones that bite in practice.

**Two properties of the mathematical definition are worth noticing**, because SQL violates both:

**A relation is a *set*** — no duplicates, no order. **SQL tables are *bags*** — duplicates are allowed unless you declare a key, and `SELECT` returns rows in whatever order the plan produced. **This is a deliberate departure**, made for performance (deduplicating on every operation is expensive), and it's why `SELECT DISTINCT` exists and why **a query without `ORDER BY` has no guaranteed order** — a rule people learn the hard way when a plan change reorders their output.

**Attribute order shouldn't matter.** In SQL it does, for `SELECT *` and `INSERT` without a column list. **Which is the argument for never using either in application code.**

## Worked example 1: Lagos customers, names only
<!-- bite: 6b228dae-d0cb-4ed2-8a6a-aac580c5a44b -->

**Formula.** Selection keeps rows matching a condition; projection then keeps named columns.

**Knowns:** the 6-row customers relation pictured in "What the relational model is" (Ada of Lagos, Bola of Abuja, Chidi of Lagos, Dara of Ibadan, Efe of Lagos, Femi of Enugu). This is standard SQL, run here against a tiny SQLite dataset; every engine gives the same result for these statements.

**Want:** `SELECT name FROM customers WHERE city = 'Lagos'` $= ?$

## Worked example 1 continued: Lagos customers, names only
<!-- bite: a1882192-5e4e-474b-8a28-c6c096dd19d2 -->

**Put in the values:** selection $\sigma_{city = \text{Lagos}}(R)$ keeps **3 rows** (ids 1, 3 and 5). Projection $\pi_{name}$ then drops the other columns, leaving **Ada, Chidi and Efe** — ask for the names and you get names, whatever the table's physical order.

![Selection then projection on the customers relation: the three Lagos rows (Ada, Chidi and Efe) survive the filter, and the projection keeps only their names.](images/db-02-selection-projection.svg)

## Relational algebra
<!-- bite: 13de300f-3b22-4d0c-aafa-a759a39005a1 -->

**The operations the optimiser actually manipulates.** SQL is a surface syntax; the planner converts it into an algebraic tree and rewrites *that*. → [[databases/06-the-query-pipeline|The Query Pipeline]]

| Operation | Symbol | SQL |
|---|---|---|
| **Selection** — pick rows | $\sigma_{cond}(R)$ | `WHERE` |
| **Projection** — pick columns | $\pi_{cols}(R)$ | `SELECT` |
| **Union** | $R \cup S$ | `UNION` |
| **Difference** | $R - S$ | `EXCEPT` |
| **Cartesian product** | $R \times S$ | `CROSS JOIN` |
| **Rename** | $\rho$ | `AS` |

**Those six are primitive.** Everything else is derived:

$$R \bowtie_\theta S = \sigma_\theta(R \times S) \qquad\text{(join)}$$

$$R \cap S = R - (R - S) \qquad\text{(intersection)}$$

## A join, defined literally
<!-- bite: fa5c73aa-71bd-4e96-9601-e50112237625 -->

The six primitive operations above generate everything else, and the two display formulas are the definitions learners actually use: a join, and an intersection built from a difference.

> **The join definition is worth staring at.** A join is *defined* as a Cartesian product followed by a filter. **Executing it that way would be catastrophic** — a million rows joined to a million is $10^{12}$ intermediate rows.
>
> **So the optimiser's entire job is to never do what the algebra literally says.** It pushes the filter down into the product, and it picks a physical algorithm (hash, merge, nested loop) that computes the same *result* without materialising the product. **The algebra defines correctness; the physical plan defines cost.** → [[databases/07-join-algorithms-and-the-optimiser/index|Join Algorithms]]

**Extensions SQL adds** that aren't in the pure algebra: aggregation with grouping, outer joins (which need NULL), sorting, and window functions.

## Worked example 2: the product, then the filter
<!-- bite: e36d81a9-647c-4aca-8f65-6124f55ed527 -->

**Formula.** Pairs considered $= |R| \times |S|$; a join keeps only the pairs the condition passes.

**Knowns:** 6 customers and 8 orders from the worked examples. The join condition is `o.customer_id = c.id`.

**Want:** pairs considered, pairs kept $= ?$

## Worked example 2 continued: the product, then the filter
<!-- bite: de0ec068-1f57-4870-b622-dd61e3039849 -->

**Put in the values:** the product has $6 \times 8 = \mathbf{48}$ pairs. The filter keeps **8** — one per order, since every order's customer exists. Executing a join as 48 materialised pairs would be wasteful even here; at a million rows each side it is $10^{12}$ pairs, which is why lesson 07's algorithms exist. The algebra defines the answer; the plan defines the cost.

![The same customers and orders counted as a join: 48 pairs are considered in the full product and only 8 matching pairs survive the customer-id filter.](images/db-02-join-product.svg)

## Equivalences the optimiser uses
<!-- bite: 61b31d55-a0ec-4db8-a0e2-7ddbe06de3ae -->

These rewrite rules are why declarative works: the planner may rearrange your query freely, because each rule provably keeps the same answer. The first rule, predicate pushdown, is in the original text just below this heading.

### Equivalences the optimiser uses

**These rewrite rules are why declarative works:**

$$\sigma_c(R \bowtie S) \equiv \sigma_c(R) \bowtie S \quad\text{when } c \text{ only mentions } R$$

## Predicate pushdown, counted
<!-- bite: 9d3bb27b-b65b-4e09-a08b-3aeb8a046493 -->

The formula above says a filter on one side may move below the join. The picture counts what that saves on the running shop example.

**Predicate pushdown** — filter before joining. **Usually the single biggest win available**, because it shrinks the input to the expensive operation.

![A bar chart showing pairs considered falling from 48 for 6 customers joined to 8 orders first, to 24 when the 3 Lagos customers are selected before the join.](images/db-02-pushdown.svg)

## Equivalence 2: join order can change
<!-- bite: fceaa163-963a-4dcc-9e0b-9f5e1b2815e1 -->

Associativity says the join tree can be regrouped without changing the result. The same result at a wildly different cost is the the hardest search problem, taught in lesson 07.

$$(R \bowtie S) \bowtie T \equiv R \bowtie (S \bowtie T)$$

**Join reordering** — associativity and commutativity mean $n$ tables can be joined in many orders, and **the orders differ by orders of magnitude in cost.** Choosing among them is the hardest part of query planning.

## Equivalence 3: projection can move earlier
<!-- bite: 8e023c41-6d56-4207-b340-b2d0f60b82c7 -->

Dropping unused columns before the expensive steps means less data moves through the plan. The condition for safety is in the formula: the filter may only use columns that survive the projection.

$$\pi_a(\sigma_c(R)) \equiv \sigma_c(\pi_a(R)) \quad\text{when } c \text{ only uses } a$$

**Projection pushdown** — drop columns early, so less data moves.

![Selection then projection on the customers relation: the three Lagos rows survive the filter and the projection keeps only their names, which is the move this equivalence makes safe to do early.](images/db-02-selection-projection.svg)

## Worked example 3: filter first, then join
<!-- bite: 548446a2-986b-45b1-8c19-b003d50fd4db -->

**Formula.** Pairs considered after pushdown $= |R_{filtered}| \times |S|$.

**Knowns:** the same 6 customers and 8 orders. Only Lagos customers are wanted, and only 3 of the 6 customers are in Lagos.

**Want:** pairs considered without and with pushdown $= ?$

## Worked example 3 continued: filter first, then join
<!-- bite: e973c849-9dcc-4ba7-8c6e-ab66ce7209ef -->

**Put in the values:** join first considers $6 \times 8 = \mathbf{48}$ pairs, then filters. Pushing the Lagos filter down selects 3 customers first, so the join considers $3 \times 8 = \mathbf{24}$ pairs and matches the same **5** Lagos orders. Same answer, half the pairs — at real sizes the factor is the difference between a plan and a problem.

![A bar chart comparing pairs considered in a join of 6 customers and 8 orders: 48 pairs when filtering after the join, against 24 pairs when the 3 Lagos customers are filtered first.](images/db-02-pushdown.svg)

## Declarative, and what it costs
<!-- bite: 4cf86af4-b453-437f-90a3-3b3ece2a7665 -->

**You write:**

```sql
SELECT c.name, SUM(o.total)
FROM customers c JOIN orders o ON o.customer_id = c.id
WHERE o.created_at > '2026-01-01'
GROUP BY c.name;
```

**You did not say:** which table to read first, whether to use an index, which join algorithm, whether to sort or hash for the grouping, or whether to parallelise. **The planner decides all of it.**

## What declarative querying gains
<!-- bite: b51c48ed-cbcd-46e6-aa1b-18b2f53df684 -->

Three gains follow from letting the planner choose. They are short because they are the reason the model won.

**What you gain:** the plan adapts to data size, indexes, and statistics — automatically, and it changes as your data grows.

## What declarative querying costs
<!-- bite: 3be4c002-3ac7-44a0-a090-2f8ac4f55175 -->

The losses are just as real, and they are the practical content of lessons 06–07: you cannot force the plan directly, plans change as data grows, and debugging means reading plans.

**What you lose, and it's real:**

**You can't force it directly.** When the planner is wrong, you're reduced to indirect influence — hints (where supported), rewriting the query, adjusting statistics targets, or adding an index. **This is genuinely frustrating** and it's the main practical complaint against declarative querying.

**Performance is unpredictable across data changes.** A query fast at 10,000 rows can pick a different plan at 10 million and become pathological. **The query didn't change; the plan did.**

**You must read plans to debug.** `EXPLAIN` is not optional — it's the only window into what actually happened. → [[databases/07-join-algorithms-and-the-optimiser/index|Reading EXPLAIN]]

## NULL
<!-- bite: 1899aef6-22e9-4780-b7a9-fb295661b48e -->

**The relational model's most criticised addition**, and Codd himself argued about it for decades.

**NULL means "unknown", and it produces three-valued logic:**

| | Result |
|---|---|
| `NULL = NULL` | **NULL**, not true |
| `NULL <> NULL` | **NULL** |
| `NULL AND false` | **false** |
| `NULL AND true` | NULL |
| `NULL OR true` | **true** |

## Where three-valued logic bites
<!-- bite: b4adadb4-2a0d-4012-9a04-9f6aa5f79919 -->

The table above is the logic. The four consequences below are where it costs somebody an afternoon, including the silent `NOT IN` bug.

**The consequences that bite:**

**`WHERE x = NULL` never matches.** Use `IS NULL`.

**`NOT IN` with a NULL in the subquery returns nothing.** `x NOT IN (1, 2, NULL)` evaluates to NULL for every `x`, because `x <> NULL` is unknown. **This is a classic silent bug** — the query runs, returns zero rows, and looks like a data problem. **Use `NOT EXISTS`**, which handles it correctly.

**Aggregates skip NULLs.** `AVG(col)` averages the non-null values, so it differs from `SUM(col)/COUNT(*)`. `COUNT(col)` counts non-nulls; `COUNT(*)` counts rows.

**`UNIQUE` allows multiple NULLs** in most databases, since two unknowns aren't known to be equal.

## The practical advice on NULL
<!-- bite: 3b312c99-b1ee-4796-8f75-e338e9bda37a -->

Make nullability a deliberate decision per column. The worked example next counts what "unknown" does to the averages people quote from a table.

> **The practical advice: use `NOT NULL` aggressively.** Every nullable column is a branch your code must handle and a chance for three-valued logic to surprise you. **Make nullability a deliberate decision, not the default** — and note that this is exactly the argument [[languages/03-rust/07-option-and-result|Rust's `Option`]] makes at the type level.

**Full treatment in [[databases/sql-reference|sql-reference]] §18.**

## Worked example 4: averages that skip the unknown
<!-- bite: 77427d07-c1db-4646-8a76-98d5775d95e5 -->

**Formula.** An aggregate over a column uses its non-NULL values only; `COUNT(*)` counts rows.

**Knowns:** a scores column holding 70, NULL, 90 and 40 — four rows, three known values.

**Want:** `AVG(score)`, `COUNT(score)`, `COUNT(*)` $= ?$

## Worked example 4 continued: averages that skip the unknown
<!-- bite: ec6a15c2-743c-4372-acc7-728d1a68fafa -->

**Put in the values:** $\text{SUM} = 70 + 90 + 40 = 200$ over **3** known values, so $\text{AVG} = 200/3 = \mathbf{66.67}$. `COUNT(score)` is **3**, `COUNT(*)` is **4**, and `SUM(score)/COUNT(*)` is $200/4 = \mathbf{50}$ — a different number answering a different question. SQL is standard here; SQLite and Postgres agree on these aggregates.

![A table of aggregate results for scores 70, NULL, 90 and 40: the average is 66.67 from the three known values, the count of score is 3, the row count is 4, and the sum divided by the row count is 50.](images/db-02-null-aggregates.svg)

## Keys and integrity
<!-- bite: 5c9d79b0-7559-425e-8c29-11f2e70fb079 -->

**The constraints that make a relation more than a spreadsheet.**

**Primary key** — uniquely identifies a row. **Every table should have one**, and it determines physical clustering in some engines. → [[databases/04-b-trees-and-indexes/index|Clustered Indexes]]

**Natural vs surrogate keys** — a real-world identifier (email, ISBN) versus a generated one (auto-increment, UUID).

**Surrogate is usually right.** Natural keys change — people change email addresses, countries change codes — and a changing primary key means cascading updates everywhere it's referenced.

**Foreign key** — references another table's key. **Referential integrity**: the database refuses to create an orphan.

## Referential integrity, and skipping it
<!-- bite: 2b89cd0c-3aac-4918-b94b-515141bec201 -->

A foreign key makes the database refuse orphans. The blockquote that follows is the honest case for skipping them at scale, and the counter-case that usually wins.

> **Foreign keys are increasingly skipped at scale, and that's a real trade rather than laziness.** They cost a lookup on every write, they complicate sharding (the referenced row may be on another node), and they interfere with bulk loading and some migration patterns.
>
> **But the alternative is enforcing integrity in application code**, which means every writer must get it right forever, including the migration script someone runs at 2am. **Keep them unless you have a specific, measured reason not to.**

**Other constraints:** `UNIQUE`, `CHECK`, `NOT NULL`, `DEFAULT`, and exclusion constraints in Postgres.

**Normalisation** — the process of eliminating redundancy so that each fact is stored once. **Fully covered in [[databases/database-design-reference|database-design-reference]] §7–8**, including when to denormalise deliberately.

## What survived
<!-- bite: 8c95edec-7eea-4c12-8940-4405bfae7881 -->

**The relational model is 55 years old and still the default.** Worth asking why.

**The mathematical foundation is genuine.** Because queries are algebra, they can be rewritten with provable equivalence. **No other data model has an optimiser story this strong** — you cannot automatically rewrite a hand-written traversal.

**Data independence held up.** SQL from 1990 runs today, faster, on storage engines that didn't exist then.

**Declarative scales with the system, not the programmer.** Every improvement to the planner benefits queries nobody revisits.

**It absorbed its competitors.** JSON columns, arrays, full-text, geospatial, graph-ish recursive CTEs — all now in Postgres. **The model was general enough to extend.**

## The genuine limits
<!-- bite: b2a4f3d6-e4aa-432d-96c8-1b7eda1b4699 -->

Three limits are real and still open. The first is the one NewSQL systems attack, and it is a limit of the model at multi-machine scale rather than of the idea itself.

**The genuine limits** are horizontal scaling of writes (partitioning breaks joins and cross-shard transactions), object-relational impedance mismatch, and hierarchical data being awkward. **The first is real and is what NewSQL systems attack.** → [[architecture/04-distributed-systems/13-partitioning|Partitioning]]

---

## Common pitfalls
<!-- bite: 7057103d-6ba4-46af-8901-c381f40b611b -->

1. **Assuming query results arrive sorted.** Without `ORDER BY` there is no guaranteed order; a plan change can reorder output nobody sorted.
2. **Writing `WHERE x = NULL`.** It never matches, because the comparison is unknown. Write `IS NULL`.

## Common pitfalls continued: NULL and keys
<!-- bite: af947b4e-d504-41ec-9e87-ba8e2ffa3518 -->

3. **`NOT IN` over a list containing NULL.** It silently returns nothing; use `NOT EXISTS`, which counts correctly (worked problems below).
4. **Averaging with `SUM(col)/COUNT(*)` by habit.** That mixes NULL-skipping sums with all-row counts; use `AVG(col)` or divide by `COUNT(col)`.
5. **Using a natural key that changes, such as email, as the primary key.** Every referencing table must cascade the change; keep email `UNIQUE` and use a surrogate id.
6. **Reading the join definition as an execution plan.** The product-and-filter is the definition of correctness, never the method; the planner owes you an algorithm, not the product.

## Limits: where the model bends
<!-- bite: c9f76466-d786-4169-93c5-e873eabffc8a -->

- **SQL tables are bags, not sets.** Duplicates and unordered output are deliberate departures, paid for in `DISTINCT` and `ORDER BY` discipline.
- **NULL spreads through logic.** Every nullable column is a branch in every query and every line of application code that reads it.
- **Declarative means indirect control.** Hints, rewrites and statistics are influence, not instructions, and a wrong guess is fixed indirectly.
- **Joins assume one machine's worth of data.** Partitioning across machines breaks the cheap join, which is the model's real scaling limit.

## Check your understanding
<!-- bite: 6b4d459d-168a-40d2-8d65-716737cae14e -->

Try each one before you open the answer.

1. <!-- q: mcq id="c464f0e3" -->
   The `scores` table has a `score` column holding 70, NULL and 90 in three rows. What does `SELECT AVG(score) FROM scores;` return?

   - [ ] 53.33
   - [x] 80
   - [ ] NULL
   - [ ] An error

   <details><summary>Answer</summary>

   80. Aggregates skip NULLs, so it averages 70 and 90. `SUM(score) / COUNT(*)` would give 160 / 3 ≈ 53.33, because `COUNT(*)` counts every row.

   </details>

2. <!-- q: exact id="22f360cb" answer="0" -->
   The `users` table has ids 1 to 5. The `banned` table has two rows, with `user_id` values 2 and NULL. How many rows does this return?

   ```sql
   SELECT * FROM users WHERE id NOT IN (SELECT user_id FROM banned);
   ```

   <details><summary>Answer</summary>

   0. For every user, `id <> NULL` is unknown, so the whole `NOT IN` is unknown and no row passes. The query runs and silently returns nothing. `NOT EXISTS` gives the expected 4 rows.

   </details>

3. <!-- q: exact id="5e7c53e1" answer="IS NULL" accept="is null" -->
   `WHERE phone = NULL` never matches any row, even rows with no phone. What do you write instead of `= NULL`?

   <details><summary>Answer</summary>

   `IS NULL`. `NULL = NULL` is itself NULL (unknown), not true, so `=` never matches.

   </details>

4. <!-- q: mcq id="f6b64754" -->
   A query has no `ORDER BY`. Its results came back sorted by id for months, then one day come back in a different order. What happened?

   - [ ] The data was corrupted
   - [x] The plan changed, and without `ORDER BY` there was never a guaranteed order
   - [ ] Someone deleted the primary key
   - [ ] SQL sorts by id only on small tables

   <details><summary>Answer</summary>

   SQL tables are bags, not ordered lists, and rows come back in whatever order the plan produces. More data or a new index changed the plan. If order matters, say `ORDER BY`.

   </details>

5. <!-- q: gap id="8c43f3b4" answers="pushdown|push-down|push down" -->
   Rewriting a query so a filter runs before the join instead of after it is called predicate ___. It is usually the biggest win available, because it shrinks the input to the expensive join.

   <details><summary>Answer</summary>

   Predicate pushdown. It is safe whenever the condition only mentions one side of the join.

   </details>

6. <!-- q: open id="40d776c2" -->
   A `users` table uses email address as its primary key, and five other tables reference it. Why is a surrogate key, such as a generated id, usually the better choice?

   <details><summary>Answer</summary>

   Natural keys change: people change their email. A changed primary key has to be updated in every table that references it. A generated id never changes, so references stay valid, and email can still be enforced as `UNIQUE`.

   </details>

## Check your understanding: worked problems
<!-- bite: e68ee91d-55d8-4a69-896b-c4f8c73da97d -->

Work each one out on paper first, then open the answer. Fresh numbers, same methods as the worked examples.

1. <!-- q: exact id="a61f696f" answer="10000" accept="10,000" -->
   A join is defined as a product followed by a filter. With 250 rows on one side and 40 on the other, how many pairs does the literal definition consider before filtering?

   <details><summary>Answer</summary>

   10,000. Pairs considered $= 250 \times 40$, exactly as in worked example 2, where $6 \times 8 = 48$. The planner's job is to answer without materialising any of them.

   </details>

2. <!-- q: exact id="3f8816c2" answer="80" -->
   A `score` column holds 80, NULL, 60 and 100. What does `SELECT AVG(score)` return?

   <details><summary>Answer</summary>

   80. The aggregate skips the NULL: $(80 + 60 + 100)/3 = 240/3 = \mathbf{80}$. Dividing by `COUNT(*)` instead would give 60, because it counts the unknown row as if it were a zero.

   </details>

3. <!-- q: exact id="78965ce4" answer="0" -->
   The `users` table has ids 1 to 8. The `banned` table has user_id values 5 and NULL. How many rows does `SELECT * FROM users WHERE id NOT IN (SELECT user_id FROM banned)` return?

   <details><summary>Answer</summary>

   0. For every user, comparison with the NULL is unknown, so the whole `NOT IN` is unknown and no row passes. `NOT EXISTS` returns the expected 7 rows — everyone except user 5.

   </details>

4. <!-- q: exact id="e32590b8" answer="120" -->
   A join considers customers against orders. There are 12 customers, 4 of them in Lagos, and 30 orders. With the Lagos filter pushed below the join, how many pairs does the join consider?

   <details><summary>Answer</summary>

   120. Pushdown selects the 4 Lagos customers first: $4 \times 30 = \mathbf{120}$ pairs, against $12 \times 30 = 360$ without it — worked example 3's method with fresh sizes.

   </details>

## Before moving on
<!-- bite: df95e332-beff-46d0-8755-06b0946e41de -->

You can turn a table into algebra by hand, count a product before filtering it, push a filter below a join, and say exactly what NULL does to comparisons and averages.

For the shapes tables replace — document, wide-column, key-value and graph — read [[databases/15-nosql-models|NoSQL Models]], placed after this lesson in reading order.

**Next:** [[databases/03-storage-and-page-layout|Storage and Page Layout]]. A table is an idea; next you see what it really is on disk, rows packed into fixed-size pages, because every later trick (indexes, joins, crash safety) works on those pages.

## Related
<!-- bite: 8d5fdc62-70be-4561-8ed3-82caa42ae4ef -->

- Previous: [[databases/01-your-first-sql|01 — Your First SQL Queries]] — you wrote the queries; this lesson says what they assume.

- [[databases/06-the-query-pipeline|The Query Pipeline]] — where this algebra gets used
- [[databases/database-design-reference|Database Design Reference]] — modelling, normalisation, keys in depth
- [[mathematics/02-discrete-math/04-sets-relations-and-functions|Sets, Relations and Functions]] — the maths
- [[databases/index|Databases map]]

## About this lesson
<!-- bite: 6a9b6d88-6488-4ffa-a628-d4e10cbed14d -->

**Level:** Intermediate. **Covers:** Codd's idea, why SQL is declarative, and the algebra the optimiser actually manipulates.
