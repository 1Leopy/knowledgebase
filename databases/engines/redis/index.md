# Redis

## What Redis is

**Redis is an in-memory key-value store, used as a cache, a queue and a fast counter beside a main database.**

This subject teaches every idea in the [[databases/index|databases subject]] from Redis's side: how you model data in it, query it, index it, keep it correct when many people write at once, and run it in production. The databases subject stays the theory that is true of every engine; this one is what Redis actually does. Kind of database: key-value.

In this subject Redis is the fast lane beside PostgreSQL, never the system of record for orders: the menu cache, sessions, rate-limit counters, the dish leaderboard and the order-events stream, with the order book staying in PostgreSQL throughout.

## The project

Every database engine subject builds the same thing: **the data layer for Mama Put**, a food-ordering business. That means the menu, customers, orders, payments and the reports the owner reads each evening. Because every engine builds the same project, you can put two of them side by side and see what each one makes easy and what it makes hard.

In this subject the fast lane grows lesson to lesson: the six dish hashes and counters in lesson 02, the tag and price trays in lesson 04, the snapshot and day-book drills in lessons 06 and 08, and the backend cache-aside in lesson 10.

## Lesson plan

All 10 lessons are written: about 38,200 words and 43 diagrams across the subject. Lesson commands pin `redis:7`; single-node commands were scratch-verified on `redis:7-alpine` locally (Redis 7.4.9) and are labelled scratch in the lessons, while multi-node replication, Sentinel and Cluster behaviour is modelled in Python and queued live (see lesson 07).

- [[databases/engines/redis/00-introduction|00 — Introduction to Redis]]: what it is and the route through this subject.
1. [[databases/engines/redis/01-installing-redis-and-connecting|01 — Installing Redis and Connecting]]: running it on your laptop and talking to it for the first time.
2. [[databases/engines/redis/02-modelling-the-data|02 — Modelling the Data]]: keys and the data structures (strings, hashes, lists, sets, sorted sets, streams).
3. [[databases/engines/redis/03-querying|03 — Querying]]: commands, pipelines and Lua scripts.
4. [[databases/engines/redis/04-indexes|04 — Indexes]]: keeping data findable without indexes: key naming and secondary structures.
5. [[databases/engines/redis/05-transactions-and-concurrency|05 — Transactions and Concurrency]]: `MULTI`/`EXEC`, `WATCH` and atomic scripts.
6. [[databases/engines/redis/06-how-it-stores-data|06 — How It Stores Data]]: RDB snapshots, the append-only file and eviction.
7. [[databases/engines/redis/07-replication-and-scaling|07 — Replication and Scaling]]: replicas, Sentinel and Redis Cluster.
8. [[databases/engines/redis/08-backups-and-recovery|08 — Backups and Recovery]]: backing up and restoring RDB and AOF files.
9. [[databases/engines/redis/09-operating-it|09 — Operating It]]: monitoring, tuning and the mistakes that take it down.
10. [[databases/engines/redis/10-from-a-backend|10 — From a Backend]]: using it from application code, with connection pooling and migrations.

## About this subject

Status: complete, 10 lessons (2026-12-15). Part of [[databases/engines/index|database engines]].
