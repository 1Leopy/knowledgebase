# SQLite

## What SQLite is

**SQLite is a whole SQL database in one file, built into phones, browsers and many apps, with no server to run.**

This subject teaches every idea in the [[databases/index|databases subject]] from SQLite's side: how you model data in it, query it, index it, keep it correct when many people write at once, and run it in production. The databases subject stays the theory that is true of every engine; this one is what SQLite actually does. Kind of database: relational (embedded).

## The project

Every database engine subject builds the same thing: **the data layer for Mama Put**, a food-ordering business. That means the menu, customers, orders, payments and the reports the owner reads each evening. Because every engine builds the same project, you can put two of them side by side and see what each one makes easy and what it makes hard.

In this subject the schema grows lesson to lesson: the five tables in lesson 02, the 50,000-order copy for indexes in lesson 04, safe copies in lesson 07, and the expand-contract migration in lesson 10.

## Lesson plan

All 10 lessons are written: about 34,500 words and 40 diagrams across the subject. Lessons run through Python's standard-library `sqlite3` module; the library answered 3.51.2 on scratch, inside the current 3.4x line the lessons pin honestly. The `sqlite3` command-line shell was absent on the authoring machine, so shell-only forms are labelled in the lessons and their Python equivalents were run and quoted.

- [[databases/engines/sqlite/00-introduction|00 — Introduction to SQLite]]: what it is and the route through this subject.
1. [[databases/engines/sqlite/01-installing-sqlite-and-connecting|01 — Installing SQLite and Connecting]]: running it on your laptop and talking to it for the first time.
2. [[databases/engines/sqlite/02-modelling-the-data|02 — Modelling the Data]]: tables, type affinity and `STRICT` tables.
3. [[databases/engines/sqlite/03-querying|03 — Querying]]: SQL through a connection, with the shell labelled where it differs.
4. [[databases/engines/sqlite/04-indexes|04 — Indexes]]: B-tree indexes, read with `EXPLAIN QUERY PLAN`.
5. [[databases/engines/sqlite/05-transactions-and-concurrency|05 — Transactions and Concurrency]]: transactions, locking and the single writer.
6. [[databases/engines/sqlite/06-how-it-stores-data|06 — How It Stores Data]]: pages, the rollback journal and WAL mode.
7. [[databases/engines/sqlite/07-replication-and-scaling|07 — Replication and Scaling]]: copying the file safely, and replication tools like Litestream.
8. [[databases/engines/sqlite/08-backups-and-recovery|08 — Backups and Recovery]]: the backup API and `VACUUM INTO`.
9. [[databases/engines/sqlite/09-operating-it|09 — Operating It]]: monitoring, tuning and the mistakes that take it down.
10. [[databases/engines/sqlite/10-from-a-backend|10 — From a Backend]]: using it from application code, with connection pooling honesty and migrations.

## About this subject

Status: complete, 10 lessons (2026-12-15). Part of [[databases/engines/index|database engines]].
