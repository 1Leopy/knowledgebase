# Neo4j

## What Neo4j is

**Neo4j is a graph database where entities are nodes and the relationships between them are stored first-class, so questions about paths and connections are traversals instead of joins. This subject's lessons are coming soon.**

This subject will teach every idea in the [[databases/index|databases subject]] from Neo4j's side: how you model data in it, query it, index it, keep it correct when many people write at once, and run it in production. The databases subject stays the theory that is true of every engine; this one is what Neo4j actually does. Kind of database: graph.

## The project

Every database engine subject builds the same thing: **the data layer for Mama Put**, a food-ordering business. That means the menu, customers, orders, payments and the reports the owner reads each evening. Because every engine builds the same project, you can put two of them side by side and see what each one makes easy and what it makes hard.

## Lesson plan

The lessons aren't written yet. This is the plan.

1. **01 — Installing Neo4j and connecting**: running it on your laptop and talking to it in the Browser and `cypher-shell`.
2. **02 — Modelling the data**: nodes, labels and relationships with properties; Mama Put as a graph.
3. **03 — Querying**: Cypher `MATCH` patterns, variable-length paths and aggregations.
4. **04 — Indexes**: property indexes, composite indexes, full-text indexes and unique constraints.
5. **05 — Transactions and concurrency**: Cypher transactions, `MERGE` semantics and uniqueness under concurrency.
6. **06 — How it stores data**: the native graph store, index-free adjacency and the page cache.
7. **07 — Replication and scaling**: causal clusters and read replicas.
8. **08 — Backups and recovery**: `neo4j-admin` dump and load, restoring a database.
9. **09 — Operating it**: query plans with `PROFILE`, slow queries and the page cache under pressure.
10. **10 — From a backend**: the driver shapes, sessions and parameterised Cypher.

## About this subject

Status: scaffold, lessons coming soon (2026-12-15). Part of [[databases/engines/index|database engines]].
