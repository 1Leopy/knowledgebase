# Elasticsearch

## What Elasticsearch is

**Elasticsearch is a distributed search and analytics engine (built on Lucene) that stores JSON documents in inverted indexes, so text questions are answered by relevance ranking instead of table scans. This subject's lessons are coming soon.**

This subject will teach every idea in the [[databases/index|databases subject]] from Elasticsearch's side: how you model data in it, query it, index it, keep it correct when many people write at once, and run it in production. The databases subject stays the theory that is true of every engine; this one is what Elasticsearch actually does. Kind of database: search engine.

## The project

Every database engine subject builds the same thing: **the data layer for Mama Put**, a food-ordering business. That means the menu, customers, orders, payments and the reports the owner reads each evening. Because every engine builds the same project, you can put two of them side by side and see what each one makes easy and what it makes hard.

In this subject the search copy grows beside PostgreSQL, which stays the system of record: a searchable dish index first, then customer and order search fed by the sync patterns of the last lesson.

## Lesson plan

The lessons aren't written yet. This is the plan.

1. **01 — Installing Elasticsearch and connecting**: running a single node on your laptop and talking to it for the first time.
2. **02 — Modelling the data**: indexes, documents and mappings; Mama Put as searchable documents beside PostgreSQL.
3. **03 — Querying**: `match`, `term` and `bool` queries, sorting and source filtering.
4. **04 — Indexes**: the inverted index, analysers and keyword sub-fields.
5. **05 — Transactions and concurrency**: near-real-time visibility, optimistic concurrency with sequence numbers, and the transactions Elasticsearch does not offer.
6. **06 — How it stores data**: Lucene segments, the transaction log, refresh and merges.
7. **07 — Replication and scaling**: shards, replicas and node roles.
8. **08 — Backups and recovery**: snapshots to a repository, restore, and rebuilding the whole index from PostgreSQL.
9. **09 — Operating it**: cluster health, shard allocation and slow-query discipline.
10. **10 — From a backend**: keeping the search copy in sync (dual write against change-data-capture), querying it from application code.

## About this subject

Status: scaffold, lessons coming soon (2026-12-15). Part of [[databases/engines/index|database engines]].
