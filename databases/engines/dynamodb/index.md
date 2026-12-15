# DynamoDB

## What DynamoDB is

**DynamoDB is Amazon's key-value and document database, reached over an API instead of a SQL connection, where every table is designed around named keys and the queries you must answer.**

This subject teaches every idea in the [[databases/index|databases subject]] from DynamoDB's side: how you model data in it, query it, index it, keep it correct when many people write at once, and run it in production. The databases subject stays the theory that is true of every engine; this one is what DynamoDB actually does. Kind of database: key-value (managed, API-only).

In this subject DynamoDB is the production-shaped data layer modelled against DynamoDB Local on your laptop: one `mama-put` table holding customers, dishes, orders and payments under designed partition and sort keys, with the AWS service shapes as the target every local rehearsal points at.

## The project

Every database engine subject builds the same thing: **the data layer for Mama Put**, a food-ordering business. That means the menu, customers, orders, payments and the reports the owner reads each evening. Because every engine builds the same project, you can put two of them side by side and see what each one makes easy and what it makes hard.

In this subject the single table grows lesson to lesson: its $26$ modelled items in lesson 02, its designed reads and indexes in lessons 03 and 04, its guarded checkout clip in lesson 05, and its backend commands in lesson 10.

## Lesson plan

All 10 lessons are written: about 37,400 words and 47 diagrams across the subject. The stand-in taught here is DynamoDB Local (`amazon/dynamodb-local`) at `http://localhost:8000` with no version number claimed, because no Local image was present locally at authoring time and nothing was pulled or installed: every command is therefore labelled written-not-run and every count is modelled in Python in `scripts/diagrams/db_engines_dynamodb.py`, with AWS API shapes as the production target queued live. Local differs from the service throughout — no Global Tables, different streams, different limits and capacity — and each lesson says where.

- [[databases/engines/dynamodb/00-introduction|00 — Introduction to DynamoDB]]: what it is and the route through this subject.
1. [[databases/engines/dynamodb/01-installing-dynamodb-local-and-connecting|01 — Installing DynamoDB Local and Connecting]]: running the local stand-in on your laptop and talking to it with the AWS CLI for the first time.
2. [[databases/engines/dynamodb/02-modelling-the-data|02 — Modelling the Data]]: tables, partition keys and sort keys, single-table design for the Mama Put data layer.
3. [[databases/engines/dynamodb/03-querying|03 — Querying]]: `GetItem`, `Query` and `Scan`, and why `Scan` is the expensive word.
4. [[databases/engines/dynamodb/04-indexes|04 — Indexes]]: global and local secondary indexes, sparse indexes and the query-first rule.
5. [[databases/engines/dynamodb/05-transactions-and-concurrency|05 — Transactions and Concurrency]]: `TransactWriteItems`, condition expressions and optimistic locking.
6. [[databases/engines/dynamodb/06-how-it-stores-data|06 — How It Stores Data]]: partitions, item sizes and capacity units, provisioned against on-demand.
7. [[databases/engines/dynamodb/07-replication-and-scaling|07 — Replication and Scaling]]: automatic partitioning at AWS scale, streams and Global Tables.
8. [[databases/engines/dynamodb/08-backups-and-recovery|08 — Backups and Recovery]]: point-in-time recovery, on-demand backup and restore.
9. [[databases/engines/dynamodb/09-operating-it|09 — Operating It]]: throttling, capacity alarms and cost control.
10. [[databases/engines/dynamodb/10-from-a-backend|10 — From a Backend]]: the AWS SDK shapes, idempotent writes and stream consumers.

## About this subject

Status: complete, 10 lessons (2026-12-15), written-not-run against DynamoDB Local and queued live. Part of [[databases/engines/index|database engines]].
