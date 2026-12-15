# DynamoDB

## What DynamoDB is

**DynamoDB is Amazon's key-value and document database, reached over an API instead of a SQL connection, where every table is designed around named keys and the queries you must answer. This subject's lessons are coming soon.**

This subject will teach every idea in the [[databases/index|databases subject]] from DynamoDB's side: how you model data in it, query it, index it, keep it correct when many people write at once, and run it in production. The databases subject stays the theory that is true of every engine; this one is what DynamoDB actually does. Kind of database: key-value (managed, API-only).

## The project

Every database engine subject builds the same thing: **the data layer for Mama Put**, a food-ordering business. That means the menu, customers, orders, payments and the reports the owner reads each evening. Because every engine builds the same project, you can put two of them side by side and see what each one makes easy and what it makes hard.

## Lesson plan

The lessons aren't written yet. This is the plan.

1. **01 — Installing DynamoDB Local and connecting**: running the local stand-in on your laptop and talking to it with the AWS CLI for the first time.
2. **02 — Modelling the data**: tables, partition keys and sort keys, single-table design for the Mama Put data layer.
3. **03 — Querying**: `GetItem`, `Query` and `Scan`, and why `Scan` is the expensive word.
4. **04 — Indexes**: global and local secondary indexes, sparse indexes and the query-first rule.
5. **05 — Transactions and concurrency**: `TransactWriteItems`, condition expressions and optimistic locking.
6. **06 — How it stores data**: partitions, item sizes and capacity units, provisioned against on-demand.
7. **07 — Replication and scaling**: automatic partitioning at AWS scale, streams and Global Tables.
8. **08 — Backups and recovery**: point-in-time recovery, on-demand backup and restore.
9. **09 — Operating it**: throttling, capacity alarms and cost control.
10. **10 — From a backend**: the AWS SDK shapes, idempotent writes and stream consumers.

## About this subject

Status: scaffold, lessons coming soon (2026-12-15). Part of [[databases/engines/index|database engines]].
