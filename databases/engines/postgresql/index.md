# PostgreSQL

## What PostgreSQL is

**PostgreSQL is a free relational database, the one most new backends pick, and the one this vault's backend lessons use.**

This subject teaches every idea in the [[databases/index|databases subject]] from PostgreSQL's side: how you model data in it, query it, index it, keep it correct when many people write at once, and run it in production. The databases subject stays the theory that is true of every engine; this one is what PostgreSQL actually does. Kind of database: relational.

## The project

Every database engine subject builds the same thing: **the data layer for Mama Put**, a food-ordering business. That means the menu, customers, orders, payments and the reports the owner reads each evening. Because every engine builds the same project, you can put two of them side by side and see what each one makes easy and what it makes hard.

In this subject the schema grows lesson to lesson: the four tables in lesson 02, the 50,000-order copy for indexes in lesson 04, replication copies in lesson 07, and the expand-contract migration in lesson 10.

## Lesson plan

All 10 lessons are written: about 33,600 words and 40 diagrams across the subject. Lesson commands pin `postgres:17`; the SQL, plans, replication and recovery walkthroughs were checked on scratch PostgreSQL 16.14 containers and are labelled scratch in the lessons.

- [[databases/engines/postgresql/00-introduction|00 — Introduction to PostgreSQL]]: what it is and the route through this subject.
1. [[databases/engines/postgresql/01-installing-postgresql-and-connecting|01 — Installing PostgreSQL and Connecting]]: running it on your laptop and talking to it for the first time.
2. [[databases/engines/postgresql/02-modelling-the-data|02 — Modelling the Data]]: tables and types (including `jsonb` and arrays).
3. [[databases/engines/postgresql/03-querying|03 — Querying]]: SQL with `psql`, CTEs and window functions.
4. [[databases/engines/postgresql/04-indexes|04 — Indexes]]: B-tree, GIN and BRIN indexes, read with `EXPLAIN ANALYZE`.
5. [[databases/engines/postgresql/05-transactions-and-concurrency|05 — Transactions and Concurrency]]: MVCC and the four isolation levels.
6. [[databases/engines/postgresql/06-how-it-stores-data|06 — How It Stores Data]]: the heap, the write-ahead log and `VACUUM`.
7. [[databases/engines/postgresql/07-replication-and-scaling|07 — Replication and Scaling]]: streaming and logical replication.
8. [[databases/engines/postgresql/08-backups-and-recovery|08 — Backups and Recovery]]: `pg_dump`, base backups and point-in-time recovery.
9. [[databases/engines/postgresql/09-operating-it|09 — Operating It]]: monitoring, tuning and the mistakes that take it down.
10. [[databases/engines/postgresql/10-from-a-backend|10 — From a Backend]]: using it from application code, with connection pooling and migrations.

## About this subject

Status: complete, 10 lessons (2026-12-14). Part of [[databases/engines/index|database engines]].
