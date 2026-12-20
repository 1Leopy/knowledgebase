---
id: 673b7a26-e345-4ae6-a38d-b43b670d9fdb
---

# Your First SQL Queries

**SQL is the language you use to ask a database questions and to change what is stored in it.**

## Before you start
<!-- bite: 7938da36-8a38-4d3d-a150-022f13fa965a -->

You need:
- to be able to open a terminal and run a command;
- one way to run SQL. Either install the `sqlite3` program (one command, shown in section 2), or use Python 3.12 or newer, which has one built in.

You don't need to know any programming.

**After this lesson you will be able to:**
1. create a table and fill it with rows;
2. ask questions that pick, filter and sort rows;
3. count and add up values, for everything or for each group;
4. combine two tables to answer one question;
5. change and delete rows without destroying the wrong ones.

**How to study it:** type every query yourself rather than copying and pasting. Before each result, guess what it will show, then check.

## What SQL is
<!-- bite: e93f976d-ee51-4bd1-bc8b-ed47562455e5 -->

You own a little shop with one notebook per customer and one per sale — so how do you ask it a question and get a table back? You write short commands like "show me every student older than 18" and the database answers with a table. In this lesson you will set up a small database, make a table, fill it and write your first queries.

![The shop database from this lesson: five customers named Ada Okafor, Tunde Bakare, Chioma Eze, Musa Bello and Ngozi Obi, with the two Lagos customers highlighted.](images/db2-01-shop-tables.svg)

## Think of it like this
<!-- bite: 6e7bc0ec-6799-4b8e-be9e-03962422424a -->

Imagine a shop owner who keeps two exercise books. One lists every customer: their name and city. The other lists every sale: who bought what, how much it cost and when. Each book is a **table**: every line is one customer or one sale, and every column is one piece of information about it.

Now imagine a very fast assistant who has read both books. You ask questions like "Who are my customers in Lagos?" or "How much did Ada spend in total?", and the assistant answers instantly, even if the books have a million lines. **SQL is the language you ask the assistant questions in.** You say *what* you want; the assistant works out *how* to find it.

**Where the picture stops working:** a real assistant would understand a sloppy question. A database won't. SQL has strict grammar, and a question that's even slightly wrong either fails with an error or, worse, quietly answers a different question from the one you meant.

## 1. Why this exists
<!-- bite: 4ae8e355-c108-4f4f-9456-bcd1a472be00 -->

A shop owner with a spreadsheet can scroll to find a customer. With 200,000 sales that stops working. "How much did customers in Lagos spend last month?" means filtering, matching each sale to its customer, and adding up, all by hand. Worse, the spreadsheet can't stop two staff from saving over each other's changes.

A database stores the same information safely, and SQL lets you ask that whole question in one sentence. The same SQL works, with small differences, in SQLite, PostgreSQL, MySQL and most other databases. Learn it once and you can use it almost everywhere.

## Terms used in this lesson
<!-- bite: 73c1d648-a110-4564-93f3-a2c6fded54b9 -->

1. **Database**: This is a program that stores information and lets you add, find, change and delete it safely. In this lesson the whole database is one file, `shop.db`.
2. **Table**: This is a set of information about one kind of thing, laid out in rows and columns like a spreadsheet. Our database has two tables: `customers` and `orders`.
3. **Row**: This is also known as a **record**. This is one entry in a table: one customer, or one order.
4. **Column**: This is one piece of information that every row has, such as `name` or `city`. Each column has a type, such as text (`TEXT`) or whole number (`INTEGER`).
5. **Primary key**: This is a column whose value is different for every row, so it picks out exactly one row. Our tables use a column called `id` for this. Two customers can share a name, but never an `id`.

## More terms used in this lesson
<!-- bite: 38a82559-e779-4549-b8bb-1d00f3c74715 -->

6. **Foreign key**: This is a column in one table that holds the primary key of a row in another table. In `orders`, the column `customer_id` holds the `id` of the customer who placed the order. That's how an order "points at" its customer.
7. **SQL**: The letters stand for structured query language. It is the language used to create tables, add information and ask questions of a database. People say it as "S-Q-L" or "sequel".
8. **Query**: This is one question or instruction written in SQL, such as "give me every customer in Lagos". It ends with a semicolon (`;`).
9. **Clause**: This is one part of a query, starting with a keyword. In `SELECT name FROM customers WHERE city = 'Lagos'`, there are three clauses: `SELECT name`, `FROM customers` and `WHERE city = 'Lagos'`.
10. **Result**: This is the table of rows a query gives back. It isn't stored anywhere; it's just the answer.

## 2. Getting set up
<!-- bite: 4e9ee58e-05a3-48d9-acc1-c11069c3b196 -->

**Install `sqlite3`.** SQLite is a small database that keeps everything in one file and needs no server.

```sh
sudo dnf install sqlite        # Fedora
sudo apt install sqlite3       # Ubuntu or Debian
brew install sqlite            # macOS
```

On Windows, download the "command-line tools" bundle from [sqlite.org/download.html](https://sqlite.org/download.html).

**No install?** If you have Python 3.12 or newer, use `python3 -m sqlite3` wherever this lesson says `sqlite3`. Everything works the same, except results print as plain rows like `('Ada Okafor', 'Lagos')` instead of neat tables.

**Create the shop.** Make a folder for this lesson, and save the following as `shop.sql` inside it. It creates the two tables and fills them in. You'll understand every line by the end of section 3.


## Creating the shop database
<!-- bite: 3162f5d3-6d87-4684-a70d-ebe5bbb8ca20 -->

```sql
CREATE TABLE customers (
  id   INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  city TEXT
);
INSERT INTO customers (id, name, city) VALUES
  (1, 'Ada Okafor',   'Lagos'),
  (2, 'Tunde Bakare', 'Ibadan'),
  (3, 'Chioma Eze',   'Lagos'),
  (4, 'Musa Bello',   'Kano'),
  (5, 'Ngozi Obi',    'Enugu');
```

## Adding the orders table
<!-- bite: fc508146-d705-4af9-a88e-fd06eda27b43 -->

Add this to the same `shop.sql` file, after the customers statements:

```sql
CREATE TABLE orders (
  id          INTEGER PRIMARY KEY,
  customer_id INTEGER REFERENCES customers(id),
  item        TEXT NOT NULL,
  amount      INTEGER NOT NULL,
  ordered_on  TEXT NOT NULL
);
INSERT INTO orders (id, customer_id, item, amount, ordered_on) VALUES
  (1, 1, 'Rice (50kg)',      85000, '2026-10-02'),
  (2, 1, 'Groundnut oil',    12000, '2026-10-15'),
  (3, 2, 'Rice (50kg)',      85000, '2026-10-03'),
  (4, 3, 'Indomie (carton)',  9500, '2026-10-04'),
  (5, 3, 'Rice (50kg)',      85000, '2026-10-20'),
  (6, 3, 'Sugar',             4500, '2026-11-01'),
  (7, 4, 'Groundnut oil',    12000, '2026-11-02'),
  (8, 1, 'Sugar',             4500, '2026-11-05');
```


## Opening the shop database
<!-- bite: 4de7f5c8-fb17-4737-a043-ca4b7e5b4743 -->

Then, in a terminal in that folder:

```sh
sqlite3 shop.db < shop.sql     # build the database from the file (once)
sqlite3 shop.db                # open it and start asking questions
```

Inside `sqlite3`, run these two lines once so results print as neat tables with column names:

```text
.mode table
.headers on
```

Type `.quit` to leave. If you ever make a mess, delete `shop.db` and run the first command again to start fresh.

## 3. Making a table and filling it
<!-- bite: dfd1c0c3-3e3e-4697-8af4-3d8269f07115 -->

Look back at `shop.sql`. It uses two kinds of statement.

**`CREATE TABLE` makes an empty table** and says what columns it has:

```sql
CREATE TABLE customers (
  id   INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  city TEXT
);
```

Read it as: "make a table called `customers`. Every row has an `id`, a whole number that's different for every row; a `name`, which is text and must always be filled in (`NOT NULL`); and a `city`, which is text and may be left empty."


## Filling a table with INSERT
<!-- bite: aa959ebb-ee6d-4b74-8e26-c4f745103e1d -->

**`INSERT INTO` adds rows.** You list the columns, then the values in the same order:

```sql
INSERT INTO customers (id, name, city) VALUES
  (1, 'Ada Okafor', 'Lagos');
```

Text goes in **single quotes** (`'Lagos'`). Numbers don't.


## Two choices in the orders table
<!-- bite: 1e0b2e77-2b2c-4bc7-b274-5e9bf980032d -->

Notice two choices in the `orders` table:
- **`amount` is a whole number of naira** (`85000`), never a decimal. Computers store decimals slightly inaccurately, which is fine for measurements and wrong for money.
- **`customer_id REFERENCES customers(id)`** makes `customer_id` a foreign key. Each order stores *which* customer placed it, instead of copying their name and city into every order. If Ada moves, you change her city in one place.

## 4. Asking questions: `SELECT`
<!-- bite: 40719f92-7a92-46ad-a77e-d6cd63106d04 -->

Every question starts with `SELECT` (which columns you want) and `FROM` (which table).

```sql
SELECT * FROM customers;
```

The `*` means "every column".

```text
+----+--------------+--------+
| id | name         | city   |
+----+--------------+--------+
| 1  | Ada Okafor   | Lagos  |
| 2  | Tunde Bakare | Ibadan |
| 3  | Chioma Eze   | Lagos  |
| 4  | Musa Bello   | Kano   |
| 5  | Ngozi Obi    | Enugu  |
+----+--------------+--------+
```


## Choosing columns
<!-- bite: fcb4506a-aac0-4fb0-9e38-0b84af4eb128 -->

To get only some columns, name them:

```sql
SELECT name, city FROM customers;
```


## Picking rows: WHERE
<!-- bite: 47b1e79d-05b1-42c1-bee3-c65450fa4004 -->

`WHERE` keeps only the rows that match a condition.

```sql
SELECT name, city FROM customers WHERE city = 'Lagos';
```

```text
+------------+-------+
| name       | city  |
+------------+-------+
| Ada Okafor | Lagos |
| Chioma Eze | Lagos |
+------------+-------+
```

In SQL a single `=` *compares*; there's no `==`. The other comparisons are `!=` (not equal), `<`, `>`, `<=` and `>=`. Combine conditions with `AND` and `OR`:

```sql
SELECT item, amount FROM orders WHERE amount > 10000 AND ordered_on >= '2026-10-10';
```

Dates written as `'YYYY-MM-DD'` sort correctly as text, which is why `>=` works on them.


## Sorting and limiting: ORDER BY and LIMIT
<!-- bite: 7199fea8-b362-4760-82da-12e1114df8bc -->

**Predict first:** which orders cost more than ₦10,000, most expensive first?

```sql
SELECT item, amount FROM orders WHERE amount > 10000 ORDER BY amount DESC;
```

```text
+---------------+--------+
| item          | amount |
+---------------+--------+
| Rice (50kg)   | 85000  |
| Rice (50kg)   | 85000  |
| Rice (50kg)   | 85000  |
| Groundnut oil | 12000  |
| Groundnut oil | 12000  |
+---------------+--------+
```

## Descending order and the limit
<!-- bite: 5c8b642f-a293-4b58-86f6-d64e089d4d94 -->

`ORDER BY amount` sorts smallest first; `DESC` (descending) flips it. `LIMIT` keeps only the first few rows of the result, so here are the three most recent orders:

```sql
SELECT item, ordered_on FROM orders ORDER BY ordered_on DESC LIMIT 3;
```

```text
+---------------+------------+
| item          | ordered_on |
+---------------+------------+
| Sugar         | 2026-11-05 |
| Groundnut oil | 2026-11-02 |
| Sugar         | 2026-11-01 |
+---------------+------------+
```

## Worked example 1: Lagos customers, names only
<!-- bite: 8f203b21-97ac-468c-b2df-48480e76371d -->

**Formula.** Selection keeps rows matching a condition; projection then keeps the named columns.

**Knowns:** the 5 customers pictured in "What SQL is" (Ada Okafor of Lagos, Tunde Bakare of Ibadan, Chioma Eze of Lagos, Musa Bello of Kano and Ngozi Obi of Enugu). This is standard SQL, run here against a tiny SQLite dataset; every engine gives the same result for these statements.

**Want:** `SELECT name, city FROM customers WHERE city = 'Lagos'` $= ?$

## Worked example 1 continued: Lagos customers, names only
<!-- bite: ba3ed6df-82e3-4d6c-9aa6-556f6bbdc983 -->

**Put in the values:** the filter keeps **2 of the 5** customers, because only Ada Okafor and Chioma Eze have city `'Lagos'`. The projection keeps their names and cities. Before you run a query like this, that count is worth predicting: 5 rows in, 2 rows out.

![The Lagos filter result: two rows, Ada Okafor and Chioma Eze, each with city Lagos.](images/db2-01-lagos-filter.svg)

## 5. Counting and adding up
<!-- bite: 3a289f13-90db-414f-8514-61639967b0ec -->

Some questions want one number rather than a list of rows. These are **aggregate functions**: they squash many rows into one value.

```sql
SELECT COUNT(*) FROM orders;      -- how many orders?   → 8
SELECT SUM(amount) FROM orders;   -- total takings?     → 297500
```

The others you'll use most are `AVG` (average), `MIN` (smallest) and `MAX` (largest). Anything after `--` on a line is a comment, which the database ignores.


## Worked example 2: counting and adding the whole table
<!-- bite: c2553ed9-a599-4d6f-bc43-71b1b240f8a8 -->

**Formula.** An aggregate squashes many rows into one value: `COUNT(*)` counts rows, `SUM(amount)` adds the amounts.

**Knowns:** the 8 shop orders, with amounts 85000, 12000, 85000, 9500, 85000, 4500, 12000 and 4500.

**Want:** `SELECT COUNT(*), SUM(amount) FROM orders` $= ?$

## Worked example 2 continued: counting and adding the whole table
<!-- bite: e618d5f2-d6bf-4ca5-a81f-d1ceab4cc964 -->

**Put in the values:** there are **8** orders, so `COUNT(*)` is $\mathbf{8}$. The amounts add up: $85000 + 12000 + 85000 + 9500 + 85000 + 4500 + 12000 + 4500 = \mathbf{297500}$. Two aggregates, two different questions: how many rows, and how much money.

![Whole-table aggregates over the eight orders: a count of 8 orders and a sum of 297,500.](images/db2-01-whole-totals.svg)

## One answer per group: `GROUP BY`
<!-- bite: 76f9aeda-d1b1-431f-9ca5-5b93b407bd86 -->

"How much did *each* customer spend?" needs one total per customer. `GROUP BY` puts the rows into piles, one pile per value, and runs the aggregate on each pile:

```sql
SELECT customer_id, COUNT(*) AS orders, SUM(amount) AS total
FROM orders
GROUP BY customer_id;
```

```text
+-------------+--------+--------+
| customer_id | orders | total  |
+-------------+--------+--------+
| 1           | 3      | 101500 |
| 2           | 1      | 85000  |
| 3           | 3      | 99000  |
| 4           | 1      | 12000  |
+-------------+--------+--------+
```

`AS` gives a result column a name. A query can run across several lines; it ends at the semicolon.


## Worked example 3: one total per customer
<!-- bite: f421d1e2-10ea-4392-b140-fa623b77c61b -->

**Formula.** `GROUP BY` piles the rows by a column value, then runs the aggregate on each pile separately.

**Knowns:** the same 8 orders. Customer 1 placed orders 1, 2 and 8; customer 2 placed order 3; customer 3 placed orders 4, 5 and 6; customer 4 placed order 7; customer 5 placed none.

**Want:** orders and total per `customer_id` $= ?$

## Worked example 3 continued: one total per customer
<!-- bite: 5caf5817-1781-4872-9ac9-e5ea7424f9e4 -->

**Put in the values:** customer 1 totals $85000 + 12000 + 4500 = \mathbf{101500}$ over **3** orders; customer 2 totals $\mathbf{85000}$ over **1** order; customer 3 totals $9500 + 85000 + 4500 = \mathbf{99000}$ over **3** orders; customer 4 totals $\mathbf{12000}$ over **1** order. The four totals add back up to 297500, and Ngozi Obi (customer 5) has no group at all, because she has no orders. A plain `JOIN` section below shows the same thing from the customers side.

![Totals grouped by customer: customer 1 has 3 orders totalling 101,500, customer 2 has 1 totalling 85,000, customer 3 has 3 totalling 99,000, and customer 4 has 1 totalling 12,000.](images/db2-01-group-totals.svg)

## Filtering groups with `HAVING`
<!-- bite: 98a26761-8337-4cca-860e-79d8acf9b20f -->

**Filtering groups: `HAVING`.** `WHERE` filters rows *before* they're grouped. To filter the groups themselves, for example "customers who spent over ₦50,000", use `HAVING`, which runs *after* grouping:

```sql
SELECT customer_id, SUM(amount) AS total
FROM orders
GROUP BY customer_id
HAVING SUM(amount) > 50000;
```

That returns customers 1, 2 and 3.

## 6. Combining two tables: `JOIN`
<!-- bite: 87da2036-d0d8-43f5-8625-aab2597b7402 -->

The result above says "customer 1", but you want names, and names live in the other table. **A `JOIN` lines up rows from two tables that belong together.** You say how they match with `ON`:

```sql
SELECT customers.name, orders.item, orders.amount
FROM orders
JOIN customers ON orders.customer_id = customers.id;
```

## Reading a join
<!-- bite: cc93dda6-befe-4121-89f3-e1f827d5d972 -->

Read it as: "for every order, find the customer whose `id` equals the order's `customer_id`, and put them side by side." When two tables both have a column called `id`, you write `table.column` so the database knows which you mean.

```text
+--------------+------------------+--------+
| name         | item             | amount |
+--------------+------------------+--------+
| Ada Okafor   | Rice (50kg)      | 85000  |
| Ada Okafor   | Groundnut oil    | 12000  |
| Tunde Bakare | Rice (50kg)      | 85000  |
| Chioma Eze   | Indomie (carton) | 9500   |
| Chioma Eze   | Rice (50kg)      | 85000  |
| Chioma Eze   | Sugar            | 4500   |
| Musa Bello   | Groundnut oil    | 12000  |
| Ada Okafor   | Sugar            | 4500   |
+--------------+------------------+--------+
```


## Looking for who is missing from the join
<!-- bite: 1128d7ac-6ced-41d6-9d6c-1a0840fe5835 -->

**Look for who's missing.** Ngozi Obi is a customer, but she isn't in the result. A plain `JOIN` only keeps rows that found a match, and she has no orders. Section 8 shows how to keep her.

## 7. Changing and deleting rows
<!-- bite: 7ab1402b-4c8b-4dc0-a309-9f19e6c6753c -->

**`UPDATE` changes rows that already exist.** Tunde moves to Abuja:

```sql
UPDATE customers SET city = 'Abuja' WHERE id = 2;
```

**`DELETE` removes rows.** Order 8 was a mistake:

```sql
DELETE FROM orders WHERE id = 8;
```

**The `WHERE` is doing all the safety work here.** Without it, `UPDATE customers SET city = 'Abuja';` moves *every* customer to Abuja, and `DELETE FROM orders;` deletes every order. The database won't ask "are you sure?". Before any `UPDATE` or `DELETE`, run a `SELECT` with the same `WHERE` and check it picks exactly the rows you mean.

## Worked example 4: who is the best customer?
<!-- bite: 2b2ad5af-a958-4d95-9c6d-b9ae3c06b149 -->

**Formula.** Join to bring names beside orders, group by customer, add up each group, sort by that total and limit to the top row.

**Knowns:** the 5 customers and 8 orders from the shop database, in standard SQL run on SQLite.

**Want:** the highest-spending customer and their total $= ?$

Build the query one step at a time, running it after each step.

**Step 1: what's each customer's total?** Join orders to customers so you have names, then group by customer:

```sql
SELECT customers.name, SUM(orders.amount) AS total
FROM orders
JOIN customers ON orders.customer_id = customers.id
GROUP BY customers.id;
```

We group by `customers.id`, not by `name`, because two different customers could share a name.


## Worked example 4 continued: who is the best customer?
<!-- bite: 4c555d72-9a1a-45f9-a46d-e4e45f74a3ec -->

**Step 2: biggest first.** Add `ORDER BY total DESC`:

```text
+--------------+--------+
| name         | total  |
+--------------+--------+
| Ada Okafor   | 101500 |
| Chioma Eze   | 99000  |
| Tunde Bakare | 85000  |
| Musa Bello   | 12000  |
+--------------+--------+
```

## Worked example 4 finished: the top customer
<!-- bite: da683639-930c-4921-b51f-0037c7d5fb6c -->

**Step 3: just the top one.** Add `LIMIT 1`:

```sql
SELECT customers.name, SUM(orders.amount) AS total
FROM orders
JOIN customers ON orders.customer_id = customers.id
GROUP BY customers.id
ORDER BY total DESC
LIMIT 1;
```

```text
+------------+--------+
| name       | total  |
+------------+--------+
| Ada Okafor | 101500 |
+------------+--------+
```


## Seeing the best customer
<!-- bite: abf5fa48-f000-44ef-9f73-eebc3981fd60 -->

![Customers ranked by total spending: Ada Okafor first with 101,500, then Chioma Eze with 99,000, Tunde Bakare with 85,000 and Musa Bello with 12,000.](images/db2-01-best-customer.svg)

That's the shape of most real queries: **join** to get everything you need side by side, **filter** the rows, **group** and add up, **sort**, and **limit**. The clauses always go in this order:

```text
SELECT … FROM … JOIN … ON … WHERE … GROUP BY … HAVING … ORDER BY … LIMIT …;
```

## Common pitfalls
<!-- bite: 5ff0a313-9588-4363-8096-cdd5d8328b51 -->

1. **`UPDATE` or `DELETE` without `WHERE`.** It changes every row. Always `SELECT` with the same `WHERE` first.
2. **Double quotes around text.** Write `'Lagos'`, not `"Lagos"`. In standard SQL, double quotes mean a column name, so `WHERE city = "Lagos"` can fail or quietly compare against a column instead.
3. **Clauses in the wrong order.** `WHERE` must come before `GROUP BY`, and `ORDER BY` near the end. The order isn't optional.
4. **Using `WHERE` to filter a total.** `WHERE SUM(amount) > 50000` is an error, because `WHERE` runs before the totals exist. Use `HAVING`.
5. **Forgetting the `ON` in a join.** Without it you get every customer paired with every order: 5 × 8 = 40 rows of nonsense.
6. **Checking for an empty value with `=`.** An empty value is called `NULL`, and `city = NULL` is never true, not even for an empty city. Write `city IS NULL`.
7. **Expecting a plain `JOIN` to keep unmatched rows.** It drops them, as Ngozi showed.

## Limits: where hand-written SQL bends
<!-- bite: 7d3ec8fc-83fa-4036-aa07-ad491f98da93 -->

- **The grammar is strict.** A real assistant forgives a sloppy question; SQL either errors or, worse, quietly answers a different question.
- **Order is not promised without `ORDER BY`.** A query with no sort may return rows in any order, whatever order you saw last time.
- **`UPDATE` and `DELETE` need their `WHERE`.** Without it, the change applies to every row, and the database will not ask if you meant that.
- **Aggregates hide the rows.** `COUNT` and `SUM` give one number per group, so check the group totals against the whole-table total when a number looks wrong.

## Check your understanding
<!-- bite: 17ca259a-69b0-446d-9176-6e8d6235e207 -->

Each question carries its own small table, so you can answer on paper or rebuild it in `sqlite3`. Try each one before opening the answer.

1. <!-- q: exact id="25a7dc68" answer="Chidi Eze" -->
   The `students` table:

   | id | name | state |
   |---|---|---|
   | 1 | Amaka Nwosu | Enugu |
   | 2 | Chidi Eze | Lagos |
   | 3 | Fatima Sani | Kaduna |
   | 4 | Bola Ade | Oyo |

   What does `SELECT name FROM students WHERE state = 'Lagos';` return?

   <details><summary>Answer</summary>

   One row: `Chidi Eze`. He's the only student whose state is exactly `Lagos`.

   </details>

2. <!-- q: exact id="f9c6a38f" answer="7500" accept="7,500" -->
   The `sales` table:

   | id | item | amount |
   |---|---|---|
   | 1 | Bread | 1500 |
   | 2 | Eggs | 3200 |
   | 3 | Bread | 1500 |
   | 4 | Milk | 2100 |
   | 5 | Bread | 4500 |

   What does `SELECT SUM(amount) FROM sales WHERE item = 'Bread';` return?

   <details><summary>Answer</summary>

   7500. `WHERE` keeps the three bread rows, then `SUM` adds them: 1500 + 1500 + 4500.

   </details>

3. <!-- q: open id="4c5723a4" -->
   Why is `UPDATE customers SET city = 'Abuja';` dangerous?

   <details><summary>Answer</summary>

   It has no `WHERE`, so it changes every row: every customer now lives in Abuja. The database doesn't warn you. Run a `SELECT` with your intended `WHERE` first, then put the same `WHERE` on the `UPDATE`.

   </details>

4. <!-- q: mcq id="15093702" -->
   You want "customers whose orders add up to more than ₦50,000". Where does the condition `SUM(amount) > 50000` go?

   - [ ] In `WHERE`, before `GROUP BY customer_id`
   - [x] In `HAVING`, after `GROUP BY customer_id`
   - [ ] In `ORDER BY`
   - [ ] In the `SELECT` list

   <details><summary>Answer</summary>

   `HAVING`. `WHERE` filters single rows before they're grouped, so it can't see totals. `HAVING` filters whole groups after `GROUP BY` has made them. "Orders over ₦10,000" would be a `WHERE`.

   </details>

5. <!-- q: mcq id="08837785" -->
   The `customers` table has Ada (id 1), Musa (id 2) and Ngozi (id 3). The `orders` table has rows for customer_id 1 and 2 only. Which query still lists Ngozi?

   - [ ] `SELECT name, item FROM customers JOIN orders ON orders.customer_id = customers.id;`
   - [x] `SELECT name, item FROM customers LEFT JOIN orders ON orders.customer_id = customers.id;`
   - [ ] Both
   - [ ] Neither

   <details><summary>Answer</summary>

   The `LEFT JOIN`. A plain `JOIN` keeps only rows that found a match in both tables, and Ngozi has no orders. A `LEFT JOIN` keeps every row from the first table, filling `item` with `NULL` where there's no match.

   </details>

6. <!-- q: open id="7f6c3e14" -->
   Why does an `orders` table store `customer_id` instead of copying the customer's name and city into every order?

   <details><summary>Answer</summary>

   So each fact is stored once. If a customer moves, you update one row in `customers`, and every order still points at the right person. Copying the city into every order means updating every one of them, and missing one leaves the data contradicting itself. Names also aren't unique, but an `id` is.

   </details>

## Check your understanding: worked problems
<!-- bite: dbf43984-fa01-49a1-bc6d-ae0985b3d568 -->

Work each one out on paper first, then open the answer. Fresh tables, same methods as the worked examples.

1. <!-- q: exact id="a500772a" answer="3" -->
   The `students` table has 6 rows: Amaka Nwosu (Enugu), Chidi Eze (Lagos), Fatima Sani (Kaduna), Bola Ade (Lagos), Sani Musa (Oyo) and Ego Obi (Lagos). How many rows does `SELECT name FROM students WHERE state = 'Lagos';` return?

   <details><summary>Answer</summary>

   3. The filter keeps Chidi Eze, Bola Ade and Ego Obi — worked example 1's method, with 3 of 6 rows passing instead of 2 of 5.

   </details>

2. <!-- q: exact id="7a9c3bd9" answer="8000" accept="8,000" -->
   The `sales` table has 5 rows: Bread 2000, Eggs 3000, Bread 2500, Milk 1000 and Bread 3500. What does `SELECT SUM(amount) FROM sales WHERE item = 'Bread';` return?

   <details><summary>Answer</summary>

   8000. Filter first, then add: $2000 + 2500 + 3500 = \mathbf{8000}$, as in worked example 2.

   </details>

3. <!-- q: exact id="d4111804" answer="2" -->
   The `spends` table has 5 rows: customer 1 spends 40000 and 25000, customer 2 spends 30000, and customer 3 spends 20000 and 35000. How many customers spent more than 50000 in total, using `GROUP BY customer_id HAVING SUM(amount) > 50000`?

   <details><summary>Answer</summary>

   2. Customer 1 totals $40000 + 25000 = 65000$ and customer 3 totals $20000 + 35000 = 55000$, so both pass the `HAVING` filter; customer 2 totals 30000 and does not. `HAVING` filters the groups, as in worked example 3's totals.

   </details>

4. <!-- q: exact id="e0c62806" answer="4" -->
   The `cust` table has customers with ids 1, 2, 3 and 4. The `ord` table has rows with `customer_id` values 1, 2 and 3 only. How many rows does `SELECT cust.name, ord.id FROM cust LEFT JOIN ord ON ord.customer_id = cust.id;` return?

   <details><summary>Answer</summary>

   4 — one row per customer. Customers 1 to 3 match an order, and customer 4 matches none but is kept by the `LEFT JOIN` with a null order id, where a plain `JOIN` would return only 3 rows.

   </details>

## Practice: answer the shop owner's questions
<!-- bite: 50a9a593-6a6e-4320-ba2b-e8b2e2b90689 -->

Rebuild a fresh `shop.db`, then write one query for each question.

1. Which customers are **not** in Lagos?
2. Which orders were placed in November 2026 or later?
3. How many times was each item ordered, most popular first? If two items tie, list them alphabetically.
4. How much has each **city** spent in total, biggest first?
5. Which customers (by name) have spent more than ₦50,000?

**Done when:** every query runs without an error and matches the expected results below. Then change one thing in the data, such as adding an order for Ngozi with an `INSERT`, and predict how each answer changes before you rerun it.

<details><summary>Expected results</summary>

1. `SELECT name, city FROM customers WHERE city != 'Lagos';` gives Tunde Bakare (Ibadan), Musa Bello (Kano) and Ngozi Obi (Enugu).
2. `SELECT item, amount, ordered_on FROM orders WHERE ordered_on >= '2026-11-01';` gives Sugar (2026-11-01), Groundnut oil (2026-11-02) and Sugar (2026-11-05).
3. `SELECT item, COUNT(*) AS times_ordered FROM orders GROUP BY item ORDER BY times_ordered DESC, item;` gives Rice (50kg) 3, Groundnut oil 2, Sugar 2, Indomie (carton) 1. The `, item` is the tie-breaker: without it, SQL doesn't promise which of two equal rows comes first.
4. `SELECT customers.city, SUM(orders.amount) AS total FROM orders JOIN customers ON orders.customer_id = customers.id GROUP BY customers.city ORDER BY total DESC;` gives Lagos 200500, Ibadan 85000, Kano 12000. Enugu is missing for the same reason Ngozi was.
5. `SELECT customers.name, SUM(orders.amount) AS total FROM orders JOIN customers ON orders.customer_id = customers.id GROUP BY customers.id HAVING SUM(orders.amount) > 50000;` gives Ada Okafor 101500, Tunde Bakare 85000 and Chioma Eze 99000.

</details>

## 8. Going further
<!-- bite: ae5a7982-6556-439c-829f-d76948e283dd -->

- **Keeping unmatched rows: `LEFT JOIN`.** It keeps every row from the first table, filling the missing side with empty values. Counting orders per customer, Ngozi included:

  ```sql
  SELECT customers.name, COUNT(orders.id) AS orders
  FROM customers
  LEFT JOIN orders ON orders.customer_id = customers.id
  GROUP BY customers.id;
  ```

  Ngozi now appears with `0`. `COUNT(orders.id)` counts only rows where an order exists, which is why her count is 0 rather than 1.
- **Other databases.** PostgreSQL and MySQL use the same SQL for everything in this lesson. They differ in setup (they run as a server you connect to) and in more advanced features.
- **More SQL:** subqueries, window functions and the rest are in the [[databases/sql-reference|SQL reference]].

## Before moving on
<!-- bite: 37f6f22a-a640-46d8-9934-93949d0503a9 -->

You're ready for the next note when you can, without looking:
- create a table and insert rows into it;
- write a query that joins two tables, filters, groups, sorts and limits;
- explain why an `UPDATE` without `WHERE` is dangerous, and what to do first.

**Recap:** a database holds tables of rows and columns. `SELECT … FROM` asks, `WHERE` filters rows, `ORDER BY` sorts, `LIMIT` trims, `COUNT` and `SUM` total things up, `GROUP BY` totals per group, `HAVING` filters groups, and `JOIN … ON` lines up related rows from two tables. `INSERT`, `UPDATE` and `DELETE` change data, and the last two always need a `WHERE`.

**Next:** [[databases/02-the-relational-model|The Relational Model]]. You've written tables and queries; it explains the idea behind them: why data sits in tables, and why you say *what* you want and let the database work out *how*.

## Related
<!-- bite: 3a9d3317-d7b7-4860-82ef-f07760198eaa -->

- Previous: [[databases/00-what-a-database-is|00 — What a Database Is]] — why files are not enough, and the promises a database makes.
- [[databases/sql-reference|SQL reference]]: every part of SQL, for looking things up.
- [[databases/database-design-reference|Database design reference]]: deciding what tables and columns to make.
- [[backend/05-database-internals/index|Backend: data and persistence]]: using a database from an app's code.

## About this lesson
<!-- bite: fcbe9edc-b591-4d42-a652-01a3c0fdeaab -->

**Level:** Beginner. **Covers:** How to put information into a database and ask it questions, using SQL. This comes before the rest of the course: the later notes explain how a database works inside, and this one teaches you to use one.
