# Neo4j

## What Neo4j is

**Neo4j is a graph database where entities are nodes and the relationships between them are stored first-class, so questions about paths and connections are traversals instead of joins.**

This subject teaches every idea in the [[databases/index|databases subject]] from Neo4j's side: how you model data in it, query it, index it, keep it correct when many people write at once, and run it in production. The databases subject stays the theory that is true of every engine; this one is what Neo4j actually does. Kind of database: graph.

## The project

Every database engine subject builds the same thing: **the data layer for Mama Put**, a food-ordering business. That means the menu, customers, orders, payments and the reports the owner reads each evening. Because every engine builds the same project, you can put two of them side by side and see what each one makes easy and what it makes hard.

In this subject the graph grows lesson to lesson: the seeded 26 nodes and 23 relationships in lesson 02, traversals and takings in lesson 03, arrival indexes in lesson 04, guarded writes in lesson 05, and the backend order write in lesson 10.

## Lesson plan

All 10 lessons are written: about 35,800 words and 40 diagrams across the subject. Lesson commands pin `neo4j:5`; no Neo4j image was present locally when the subject was written, so every Cypher, Browser, driver and server behaviour is written-not-run and modelled in Python in the diagram script, labelled in every lesson, while causal clustering and online backup are taught as Enterprise features, modelled only (see lessons 07, 08 and 10).

- [[databases/engines/neo4j/00-introduction|00 — Introduction to Neo4j]]: what it is and the route through this subject.
1. [[databases/engines/neo4j/01-installing-neo4j-and-connecting|01 — Installing Neo4j and Connecting]]: running it on your laptop and talking to it in the Browser and `cypher-shell`.
2. [[databases/engines/neo4j/02-modelling-the-data|02 — Modelling the Data]]: nodes, labels and relationships with properties; Mama Put as a graph.
3. [[databases/engines/neo4j/03-querying|03 — Querying]]: Cypher `MATCH` patterns, variable-length paths and aggregations.
4. [[databases/engines/neo4j/04-indexes|04 — Indexes]]: property indexes, composite indexes, full-text indexes and unique constraints.
5. [[databases/engines/neo4j/05-transactions-and-concurrency|05 — Transactions and Concurrency]]: Cypher transactions, `MERGE` semantics and uniqueness under concurrency.
6. [[databases/engines/neo4j/06-how-it-stores-data|06 — How It Stores Data]]: the native graph store, index-free adjacency and the page cache.
7. [[databases/engines/neo4j/07-replication-and-scaling|07 — Replication and Scaling]]: causal clusters and read replicas, labelled Enterprise and modelled.
8. [[databases/engines/neo4j/08-backups-and-recovery|08 — Backups and Recovery]]: `neo4j-admin` dump and load, restoring a database under a second name.
9. [[databases/engines/neo4j/09-operating-it|09 — Operating It]]: query plans with `PROFILE`, slow queries and the page cache under pressure.
10. [[databases/engines/neo4j/10-from-a-backend|10 — From a Backend]]: the driver shapes, sessions and parameterised Cypher.

## About this subject

Status: complete, 10 lessons (2026-12-15). Part of [[databases/engines/index|database engines]].
