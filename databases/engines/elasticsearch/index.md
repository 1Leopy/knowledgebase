# Elasticsearch

## What Elasticsearch is

**Elasticsearch is a distributed search and analytics engine (built on Lucene) that stores JSON documents in inverted indexes, so text questions are answered by relevance ranking instead of table scans.**

This subject teaches every idea in the [[databases/index|databases subject]] from Elasticsearch's side: how you model data in it, query it, index it, keep it correct when many people write at once, and run it in production. The databases subject stays the theory that is true of every engine; this one is what Elasticsearch actually does. Kind of database: search engine.

In this subject the search copy grows beside PostgreSQL, which stays the system of record: a searchable dish index first, then customer search fed by the sync patterns of the last lesson. Everything written to Elasticsearch here is a rebuildable copy of a PostgreSQL row.

## The project

Every database engine subject builds the same thing: **the data layer for Mama Put**, a food-ordering business. That means the menu, customers, orders, payments and the reports the owner reads each evening. Because every engine builds the same project, you can put two of them side by side and see what each one makes easy and what it makes hard.

In this subject the search copy grows lesson to lesson: the declared dishes mapping and six dish documents in lesson 02, the ranking, bool and aggregation queries in lesson 03, the rebuild-from-PostgreSQL drill in lesson 08, and the backend sync patterns in lesson 10.

## Lesson plan

All 10 lessons are written: about 39,400 words and 47 diagrams across the subject. Lesson commands pin `docker.elastic.co/elasticsearch/elasticsearch:8`, labelled unverified; no Elasticsearch image was present locally at writing time and no server was run, so every REST shape is written-not-run and behaviour is modelled in Python (see lessons 01 and 10).

- [[databases/engines/elasticsearch/00-introduction|00 — Introduction to Elasticsearch]]: what it is and the route through this subject.
1. [[databases/engines/elasticsearch/01-installing-elasticsearch-and-connecting|01 — Installing Elasticsearch and Connecting]]: running a single node on your laptop and talking to it for the first time.
2. [[databases/engines/elasticsearch/02-modelling-the-data|02 — Modelling the Data]]: indexes, documents and mappings; Mama Put as searchable documents beside PostgreSQL.
3. [[databases/engines/elasticsearch/03-querying|03 — Querying]]: `match`, `term` and `bool` queries, sorting and source filtering.
4. [[databases/engines/elasticsearch/04-indexes|04 — Indexes]]: the inverted index, analysers and keyword sub-fields.
5. [[databases/engines/elasticsearch/05-transactions-and-concurrency|05 — Transactions and Concurrency]]: near-real-time visibility, optimistic concurrency with sequence numbers, and the transactions Elasticsearch does not offer.
6. [[databases/engines/elasticsearch/06-how-it-stores-data|06 — How It Stores Data]]: Lucene segments, the transaction log, refresh and merges.
7. [[databases/engines/elasticsearch/07-replication-and-scaling|07 — Replication and Scaling]]: shards, replicas and node roles.
8. [[databases/engines/elasticsearch/08-backups-and-recovery|08 — Backups and Recovery]]: snapshots to a repository, restore, and rebuilding the whole index from PostgreSQL.
9. [[databases/engines/elasticsearch/09-operating-it|09 — Operating It]]: cluster health, shard allocation and slow-query discipline.
10. [[databases/engines/elasticsearch/10-from-a-backend|10 — From a Backend]]: keeping the search copy in sync (dual write against change-data-capture), querying it from application code.

## About this subject

Status: complete, 10 lessons (2026-12-15). Part of [[databases/engines/index|database engines]].
