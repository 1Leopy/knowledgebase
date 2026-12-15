# Cassandra

## What Cassandra is

**Cassandra is a wide-column database built to spread huge amounts of writes across many machines with no single leader.**

This subject teaches every idea in the [[databases/index|databases subject]] from Cassandra's side: how you model data in it, query it, index it, keep it correct when many people write at once, and run it in production. The databases subject stays the theory that is true of every engine; this one is what Cassandra actually does. Kind of database: wide-column.

## The project

Every database engine subject builds the same thing: **the data layer for Mama Put**, a food-ordering business. That means the menu, customers, orders, payments and the reports the owner reads each evening. Because every engine builds the same project, you can put two of them side by side and see what each one makes easy and what it makes hard.

## Lesson plan

All 10 lessons are written: about 32,300 words and 40 diagrams across the subject. Written, not run: no Cassandra image existed on the author's machine, so lesson commands pin `cassandra:5.0` and every count is a Python model asserted in the subject diagram script, labelled modelled in the lessons and queued for live runs.

- [[databases/engines/cassandra/00-introduction|00 — Introduction to Cassandra]]: what it is and the route through this subject.
1. [[databases/engines/cassandra/01-installing-cassandra-and-connecting|01 — Installing Cassandra and Connecting]]: running it on your laptop and talking to it for the first time.
2. [[databases/engines/cassandra/02-modelling-the-data|02 — Modelling the Data]]: keyspaces, tables and partition keys, designed from the queries backwards.
3. [[databases/engines/cassandra/03-querying|03 — Querying]]: CQL and why some queries are refused.
4. [[databases/engines/cassandra/04-indexes|04 — Indexes]]: primary keys, clustering columns and secondary indexes.
5. [[databases/engines/cassandra/05-transactions-and-concurrency|05 — Transactions and Concurrency]]: tunable consistency (`ONE`, `QUORUM`, `ALL`) and lightweight transactions.
6. [[databases/engines/cassandra/06-how-it-stores-data|06 — How It Stores Data]]: the commit log, memtables, SSTables and compaction (an LSM tree).
7. [[databases/engines/cassandra/07-replication-and-scaling|07 — Replication and Scaling]]: replication across nodes and data centres, and repair.
8. [[databases/engines/cassandra/08-backups-and-recovery|08 — Backups and Recovery]]: snapshots, incremental backups and replacing a dead node.
9. [[databases/engines/cassandra/09-operating-it|09 — Operating It]]: monitoring, tuning and the mistakes that take it down.
10. [[databases/engines/cassandra/10-from-a-backend|10 — From a Backend]]: using it from application code, with connection pooling and migrations.

## About this subject

Status: complete, 10 lessons (2026-12-14). Part of [[databases/engines/index|database engines]].
