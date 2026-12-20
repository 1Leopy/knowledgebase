---
id: c3efae7b-6f2e-47af-a4b4-9d35c04c6b02
---

# NoSQL Models

**NoSQL (Not Only SQL) is a family label for databases that store data in shapes other than relational tables.**

## Before you start
<!-- bite: 419ec751-aac2-4bdb-b8b7-3f72719fc9b4 -->

You can already:

- create tables, fill them and ask questions in SQL (Structured Query Language) → [[databases/01-your-first-sql|Your First SQL Queries]];
- say what a relation, a row and a key are, and why tables suit some questions → [[databases/02-the-relational-model|The Relational Model]].

After this lesson you will be able to:

1. name the four NoSQL models and the shape of data in each;
2. count reads, stale copies, partition rows and hops on small Mama Put datasets;
3. run session and cart expiry arithmetic with $expiry = created + TTL$;
4. choose a model from the access pattern first, and say what each choice gives up.

## What NoSQL is
<!-- bite: 3928537e-2b38-4467-8ad5-d3358da1ff84 -->

Lesson [[databases/02-the-relational-model|02]] described data as tables — so what shape does data take when a table is the wrong shape? NoSQL is not anti-SQL and it is not one thing: the four models below differ from each other as much as any of them differs from tables. What they share is starting from the shape of the data and its questions, rather than from tables joined back together.

The relational model stays the default wherever questions are unplanned and joins are the point, as [[databases/02-the-relational-model|lesson 02]] showed. These models earn their keep where the access pattern is known in advance and one shape answers it directly.

## The four shapes side by side
<!-- bite: 71e03a36-297e-4f50-ad61-3bd851a5b8a9 -->

![Four NoSQL shapes side by side: a document holding nested variants, wide-column partitions sorted inside, a key-value pair found by exact key, and a graph of nodes joined by edges.](images/db15-four-models.svg)

Keep this page in mind: every worked example below is one of these four panels, counted.

## Think of it like this
<!-- bite: a438bf1d-d82d-4702-99b0-946c5a15e818 -->

Think of Mama Put's order pad. A document is one order slip with everything written on it. A wide-column store is a folder per customer, slips filed newest first. A key-value store is a coat-check ticket: hand over the exact ticket number, get that coat back. A graph is the corkboard where strings join photos — vendor to dish to customer — and following a string is the query.

**Where the analogy stops working.** Paper never copies itself to another branch, never expires on a timer, and never gets read by a thousand hands at once. Every interesting NoSQL question — copies disagreeing, keys vanishing, graphs walked by many readers — begins exactly where the paper runs out.

## Terms used in this lesson
<!-- bite: 3c02a9c3-5c30-45c5-bb4e-a652fa252b86 -->

1. **NoSQL**: This stands for Not Only SQL. It is a family label covering several different data shapes, not one database or one query style.
2. **Document**: This is a self-contained record with named fields, often written in JSON (JavaScript Object Notation), such as one dish with its name and variants inside it.
3. **Collection**: This is a group of documents kept together, such as a menu collection holding one document per dish. Documents in one collection may carry different fields.
4. **Aggregate**: This is a group of data that is read and written together as one unit, such as a dish together with its variants.
5. **Partition key**: This is the value that decides which partition a row belongs to, such as customer id placing every event for Ada in Ada's partition.
6. **Clustering column**: This is a column that sorts rows inside a partition, such as event time ordering one customer's events.

## More terms used in this lesson
<!-- bite: d7a8a485-4eb2-4e0c-80b5-15b3ff8294a1 -->

7. **Key**: This is the exact name used to find one stored value, such as `session:ada`. Finding by key needs the whole key, never a search inside values.
8. **TTL**: This stands for time to live. It is how long a key may live before the store deletes it on its own, measured in seconds.
9. **Node**: This is one thing in a graph, such as a vendor, a dish or a customer. A node carries its own fields.
10. **Edge**: This is a named link between two nodes, such as Mama Put serving Jollof. Following edges one hop at a time is a traversal.
11. **Traversal**: This is walking a graph edge by edge from a starting node, visiting only neighbours reached along the way.

## The document model
<!-- bite: 979f9faa-73e6-46aa-b0bd-ac0886b9fddd -->

In the document model the unit of storage is one self-contained record. A dish document can hold its variants inside it, nested, so the whole aggregate arrives in a single read. Embedding suits data that is always read together, belongs to exactly one parent and changes together. The opposite choice, referencing, stores related data as its own documents and joins them in application code.

Embedding buys one read and sells you duplication: anything copied in must be updated everywhere it was copied. Referencing buys one place to change and sells you extra reads. Worked example 1 counts both sides on Mama Put's menu.

## Worked example 1: menu as documents, embedded or referenced
<!-- bite: f3647605-9be0-43b0-963a-2473f0e58279 -->

**Formula.** Reads with variants, embedded $= 1$; referenced $= 1 + |variants|$. Stale copies after a price change $=$ copies made.

**Knowns:** a menu collection of 3 dishes — Jollof, Egusi and Suya — each with 2 variants. Orders referencing dishes: Jollof 3, Egusi 3, Suya 2, which is 8 orders. Teaching counts for the shapes, not one engine's behaviour.

**Want:** documents held, reads per dish, and stale copies after a Jollof price change $= ?$

## Worked example 1 continued: menu as documents, embedded or referenced
<!-- bite: a4737f6e-b0ac-4d9a-ac2f-505111f78864 -->

**Put in the values:** embedded, the menu is **3 documents** holding **6 variants** inside them, and Jollof with both variants costs **1 read**. Referenced, it is $3 + 6 = \mathbf{9}$ documents and Jollof costs $1 + 2 = \mathbf{3}$ reads. If each order document also copies the dish price, the Jollof price sits in **3 order copies**; changing the menu price then leaves 3 stale copies, against **1 update** when orders only reference the dish. Embed what belongs to one parent and is read with it; reference what is shared.

![Three dish documents with variants embedded inside each: Jollof, Egusi and Suya with two variants apiece, each readable in one read, against 9 documents and 3 reads per dish when referenced.](images/db15-document-menu.svg)

## The wide-column model
<!-- bite: b67b3212-60ed-4358-93e8-890f2b3064a7 -->

In the wide-column model, rows live in partitions. The partition key places a row; clustering columns then sort everything inside its partition, so one partition is read in order without scanning the rest. Different rows may carry different columns, which suits event data where a payment and a complaint hold different facts. The design rule is query-first: list the questions first, then build one table per question, because a question that crosses partitions pays for a scan of all of them.

## Worked example 2: order events, one partition per customer
<!-- bite: a7a0c20d-47bd-48c0-b072-341dcf942056 -->

**Formula.** Rows read by a partition query $= |partition|$; rows read by a cross-partition query $= |table|$.

**Knowns:** 9 order events partitioned by customer and sorted by event time inside: Ada has 4, from 09:00 placed to 10:10 rated; Bola has 3; Chidi has 2.

**Want:** rows read for "Ada, newest first", and for "every customer's 09:00 event" $= ?$

## Worked example 2 continued: order events, one partition per customer
<!-- bite: d2f64e08-3d31-4864-afe6-b4358e43d4a8 -->

**Put in the values:** Ada's partition holds **4 rows**, already in time order, so her history reads **4 rows** of the 9. The cross-customer question visits all **3 partitions** and reads all **9 rows**, because no partition contains it — which is why the second question gets its own table, partitioned by time or status, written at the same moment. One query, one table: that is the whole design rule.

![Order events in three partitions by customer: Ada with 4 events, Bola with 3 and Chidi with 2, each partition sorted by event time inside.](images/db15-wide-column-partitions.svg)

## The key-value model
<!-- bite: e8d5be94-0cbd-4050-a4d1-ac66c10aabea -->

In the key-value model there is exactly one move: give the exact key, get the value. There is no searching inside values, no joining and no asking by partial facts, so keys are named after the lookup path — `session:ada`, `cart:ada-42` — and the value holds whatever that one lookup needs. Two consequences shape the design. First, work too fine-grained for one key must be split into more keys, each still found directly. Second, a key can carry a TTL, so sessions and carts delete themselves when their time runs out.

## Worked example 3: a session and a cart with a time to live
<!-- bite: 70487d68-355d-47a7-8e89-aaec9d035a7c -->

**Formula.** $expiry = created + TTL$ and $remaining = expiry - now$, all in seconds from 10:00.

**Knowns:** `session:ada` created at 0 (10:00) with TTL 1800 (30 minutes); `cart:ada-42` created at 300 (10:05) with TTL 900 (15 minutes). Now is 1200 (10:20).

**Want:** each key's expiry, and its remaining life at 10:20 $= ?$

## Worked example 3 continued: a session and a cart with a time to live
<!-- bite: e42d0950-d16b-44eb-931b-7c121f247dea -->

**Put in the values:** the session expires at $0 + 1800 = \mathbf{1800}$ (10:30), leaving $1800 - 1200 = \mathbf{600}$ seconds at 10:20. The cart expires at $300 + 900 = \mathbf{1200}$ — exactly now — so its remaining life is **0** and it is already gone. That boundary is the lesson: at its expiry second a key has no life left, however recently it was used at 10:19.

![Two keys on one clock: session:ada lives from 10:00 with 600 seconds left at 10:20, while cart:ada-42 created at 10:05 reaches its expiry at 10:20 and is gone.](images/db15-keyvalue-ttl.svg)

## The graph model
<!-- bite: 3740d595-5f87-4236-8567-90e193f83efd -->

In the graph model, relationships are stored as edges between nodes, not rebuilt by joining keys at query time. One hop follows the edges out of a node to its neighbours; a traversal chains hops. This makes connected questions — customers of a vendor, dishes near a customer — a matter of walking neighbours, where depth two or three is ordinary. The price is the mirror of the document model's: questions that are not about connections, such as totals over everything, have no neighbours to walk to and fall back to scanning.

## Worked example 4: from a vendor to a customer in two hops
<!-- bite: 95b8b373-9efa-4d6f-bea4-f3ca2bd065fe -->

**Formula.** Hop 1 nodes $= |neighbours(start)|$; hop 2 edge walks $= \sum |neighbours(hop\ 1\ node)|$; distinct results $= |union|$, which need not equal the walks.

**Knowns:** 8 nodes — vendors Mama Put and Tunde Kitchen, dishes Jollof, Egusi and Suya, customers Ada, Bola and Chidi — joined by 8 edges: Mama Put serves Jollof and Egusi, Tunde Kitchen serves Suya; Jollof is ordered by Ada and Bola, Egusi by Ada and Chidi, Suya by Bola.

**Want:** customers within 2 hops of Mama Put, hops walked, and the distinct count $= ?$

## Worked example 4 continued: from a vendor to a customer in two hops
<!-- bite: df023ab4-ea34-4d4c-ba30-41ecbb2d67d5 -->

**Put in the values:** hop 1 reaches **2 dishes**, Jollof and Egusi. Hop 2 walks $2 + 2 = \mathbf{4}$ edges — Jollof to Ada and Bola, Egusi to Ada and Chidi — meeting Ada twice, so distinct customers are **3**: Ada, Bola and Chidi. Within 2 hops of the vendor sit 5 other nodes in all. Counting walks as people would claim 4 customers; Ada visited twice is still one customer.

![A graph of 2 vendors, 3 dishes and 3 customers: from Mama Put, hop 1 reaches Jollof and Egusi, and hop 2 follows 4 edges to Ada twice, Bola and Chidi, while Tunde Kitchen and Suya sit outside the walk.](images/db15-graph-hops.svg)

## How the queries differ
<!-- bite: 8e8ac3e3-79a3-4f1f-9d60-c1558a28c375 -->

Each model makes one question cheap and leaves the others to scans or to your code. The pattern to hold onto is where the join went: in every NoSQL model it left the database.

| Model | Easy | Expensive or impossible | Join lives in |
|---|---|---|---|
| document | one aggregate by id | searching inside copied data at scale | application, when referenced |
| wide-column | one partition, in order | any cross-partition question | a second table, written on purpose |
| key-value | exact key, get value | asking by a fact inside a value | nowhere — the key must already know |
| graph | neighbours at any depth | totals over the whole graph | the walk itself |

## Consistency where it changes the design: documents and wide-column
<!-- bite: a94fce53-e831-4608-84b6-4d0c79b26209 -->

For documents, design follows the copy count. Data inside one document changes as one unit, which is why embedding is safe where a fact belongs to one parent; a fact copied into many documents can be read half-old and half-new while the copies are updated one by one. When several documents must change together or not at all, that is the transaction problem of [[databases/08-transactions-and-acid/index|lesson 08]], and the usual fix is to put them in one document instead.

For wide-column data, partitions are spread across machines, so a fresh write may not be visible on every copy at the same instant — [[databases/11-replication-and-scaling|lesson 11]] covers copies and lag. Design therefore keeps each question inside one partition, where order is local and dependable, and never needs two partitions to agree in the same instant.

## Consistency where it changes the design: key-value and graph
<!-- bite: b55b8314-f3c1-4e45-b538-1cf31ac7902d -->

For key-value data, one key is read and written as one value, so there is no cross-copy disagreement inside that key; the design risks are instead expiry, as in worked example 3, and losing the value altogether if the store keeps it only in memory, which is [[databases/10-durability-and-recovery|lesson 10]]'s territory. Copies of related keys, such as a session and the profile it points to, still need the discipline of [[databases/08-transactions-and-acid/index|lesson 08]].

For graph data, a traversal meets nodes and edges written at different moments, so a long walk can mix a new edge with a node not yet updated. Readers who need one consistent view of the walk need the snapshot thinking of [[databases/09-mvcc-and-concurrency-control/index|lesson 09]]; most neighbour questions happily accept the graph as it stands while being walked.

## Worked example 5: choosing a model for three Mama Put cases
<!-- bite: dad42610-6b4a-4367-a914-ee7eeda4c04d -->

**Formula.** Ask, in order: what is the access pattern? Is it one aggregate read together? Must it spread across machines by partition? How deep is the traversal? The first question that decides, decides.

**Knowns:** three cases. (1) The menu page: a dish with its variants, read together on every visit, variants belonging to one dish. (2) Rush-hour events: append forever, newest first for one customer, no cross-customer question, writes spread over many machines. (3) Who ordered dishes from the same vendor as Ada?

**Want:** a model per case, with the deciding question named $= ?$

## Worked example 5 continued: choosing a model for three Mama Put cases
<!-- bite: 72ee1e19-ea87-482e-abd4-609e748d0c48 -->

**Put in the values:** case 1 is read as one aggregate whose parts belong to one parent, so it is a **document**, embedded as in worked example 1. Case 2 is one partition read in time order while writes spread across machines, so it is **wide-column**, partitioned by customer as in worked example 2; a cross-customer question would need a second table, not a join. Case 3 walks Ada to her dishes, to their vendor, to the vendor's other dishes and out to their customers — hop by hop to depth 4 — so it is a **graph**. Access pattern first, shape second, engine last.

![Three Mama Put cases classified by their deciding question: the menu page reads as one aggregate and is a document, rush-hour events need one partition in time order and are wide-column, and Ada's vendor's other customers need neighbour hops and are a graph.](images/db15-choosing.svg)

## From a model to an engine subject
<!-- bite: 0723cd97-0500-4328-a7d0-7c5f5f89c44e -->

Models are ideas; engines are products, and each model becomes concrete in its own subject under [[databases/engines/index|database engines]]. The document model is taught by [[databases/engines/mongodb/index|MongoDB]], the wide-column model by [[databases/engines/cassandra/index|Cassandra]] and the key-value model by [[databases/engines/redis/index|Redis]]; each of those subjects builds the same Mama Put data layer, so you can compare what each engine makes easy. The graph model has its home in [[databases/engines/neo4j/index|Neo4j]], key-value at cloud scale in [[databases/engines/dynamodb/index|DynamoDB]] and search in [[databases/engines/elasticsearch/index|Elasticsearch]]; with MongoDB, Cassandra and Redis that completes the nine subjects, each building the same Mama Put data layer so the comparison this lesson promises can be played in full.

## Common pitfalls
<!-- bite: 2af5cc30-2dad-469d-9d2d-978a86ca63da -->

1. **Choosing by fashion before access pattern.** NoSQL is four shapes, not one upgrade; the first question is always what the queries are.
2. **Embedding shared, changing facts.** A price copied into order documents goes stale in every copy; count the copies before embedding.
3. **Designing wide-column tables by entity.** A table per entity forces cross-partition scans; design one table per question instead.

## Common pitfalls continued: scans, copies and hops
<!-- bite: d3c4d86c-8a9f-46a2-958b-087c12c59be5 -->

4. **Asking a key-value store a question its keys cannot hear.** Finding by a fact inside a value means scanning; name keys by the lookup path.
5. **Assuming a traversal counts people.** Edge walks can meet the same node twice, as Ada was met twice in worked example 4; distinct results need the union.
6. **Expecting the database to join for you.** In these models the join moved — into a second table, a walk, or your application code — and somebody must write it.

## Limits: what these models do not give you
<!-- bite: 30ef68ff-078e-49a9-a999-4191022733e0 -->

- **No general-purpose optimiser.** The relational planner of [[databases/02-the-relational-model|lesson 02]] can answer unplanned questions by joining; these models answer the questions they were shaped for, and scan or refuse the rest.
- **Duplication is your problem.** Every copied fact is a promise your writers must keep in every place, forever.
- **Cross-unit atomicity is limited.** Changing several documents, partitions or keys together leans on application discipline, not one transaction spanning the model.
- **Wrong first shape, expensive fix.** A question list that changes after modelling can mean a new table, a re-keyed store or a moved join — the modelling decision is the expensive one.

## Check your understanding
<!-- bite: 8f18778f-e004-465f-b547-d8dde265c8b4 -->

Try each one before you open the answer.

1. <!-- q: mcq id="51d19a7f" -->
   What does NoSQL stand for?

   - [x] Not Only SQL
   - [ ] Never use SQL again
   - [ ] No Structured Queries at all
   - [ ] One database that replaces SQL everywhere

   <details><summary>Answer</summary>

   Not Only SQL. The label covers a family of shapes that sit beside SQL, not a single replacement for it — lesson 02's tables remain the default for unplanned questions and joins.

   </details>

2. <!-- q: mcq id="c4c0d18d" -->
   A login session is looked up by its exact id on every request and must vanish after 30 minutes. Which model fits?

   - [ ] graph
   - [x] key-value
   - [ ] wide-column
   - [ ] document collections searched by fields

   <details><summary>Answer</summary>

   Key-value. The lookup path is the whole key, and the TTL deletes it on schedule — worked example 3's session, with 600 seconds left at 10:20 of its 1800.

   </details>

3. <!-- q: exact id="fb7c967d" answer="3" -->
   A dish document has 2 variants stored as separate referenced documents. Reading the dish with both variants costs how many reads?

   <details><summary>Answer</summary>

   3. One read for the dish document plus one per variant document: $1 + 2 = \mathbf{3}$, against 1 read when the variants are embedded — worked example 1's trade.

   </details>

4. <!-- q: mcq id="054897c2" -->
   In a wide-column table partitioned by customer, why is "every customer's 09:00 event" expensive?

   - [ ] Wide-column stores cannot hold event times
   - [x] No single partition contains it, so all partitions must be visited
   - [ ] Events must be sorted before reading
   - [ ] The partition key forbids time queries

   <details><summary>Answer</summary>

   The question crosses partitions: it visits all 3 customer partitions and reads all 9 events, where "Ada newest first" reads only her 4. The fix is a second table partitioned by time, written on purpose — worked example 2.

   </details>

5. <!-- q: open id="d8d7f061" -->
   Why embed a dish's variants in the dish document but reference the customer from an order document?

   <details><summary>Answer</summary>

   Variants belong to exactly one dish and are always read with it, so embedding costs 1 read and no sharing is lost. A customer appears in many orders, so embedding the customer would copy one fact into every order and leave stale copies after any change; referencing keeps one place to update.

   </details>

6. <!-- q: exact id="61665fe6" answer="2" -->
   In worked example 4's graph, how many direct ordered-by neighbours does Jollof have — hop 1 only, no walk?

   <details><summary>Answer</summary>

   2. Ada and Bola ordered Jollof. Hop 1 counts neighbours reached by one edge; the walk to a vendor's customers is worked example 4's hop 2, which follows 4 edges to 3 distinct customers.

   </details>

## Check your understanding: worked problems
<!-- bite: 1fc843b4-7518-4370-8c74-523d824aa37b -->

Work each one out on paper first, then open the answer. Fresh numbers, same methods as the worked examples.

1. <!-- q: exact id="43dcd6da" answer="7" -->
   A vendor serves 3 dishes. Their customers number 2, 1 and 4 per dish, with Bola among all three dishes' customers. In hop 2, how many edges does the walk follow?

   <details><summary>Answer</summary>

   7. Edge walks $= 2 + 1 + 4 = \mathbf{7}$, worked example 4's sum with fresh counts. Distinct customers are only 5 — Ada, Bola, Chidi, Dara and Efe — because Bola is met three times.

   </details>

2. <!-- q: exact id="72c9966f" answer="1200" -->
   A session key is created at 10:15, that is 900 seconds from 10:00, with a TTL of 2700 seconds. At 10:40 (2400 seconds from 10:00), how many seconds of life remain?

   <details><summary>Answer</summary>

   1200. Expiry $= 900 + 2700 = 3600$ (11:00), so remaining $= 3600 - 2400 = \mathbf{1200}$ seconds — worked example 3's arithmetic with fresh times.

   </details>

3. <!-- q: exact id="d05265ae" answer="12" -->
   An Egusi price is copied into each of 12 order documents. The menu price changes. How many stale copies does the change leave behind?

   <details><summary>Answer</summary>

   12. One stale copy per order document that embedded the price. Referencing the dish instead would need 1 update, in the menu document — worked example 1's 3 stale Jollof copies, at a bigger size.

   </details>

4. <!-- q: open id="3e012515" -->
   Mama Put's tills append payment events forever. The only questions are "this store's events, newest first" and writes arrive from many machines at once; nothing ever asks across stores. Classify this case: which model, and which deciding question settled it?

   <details><summary>Answer</summary>

   Wide-column, settled by the access pattern and scale questions together: one partition per store, read in time order, writes spread across machines. No traversal depth and no aggregate read-together, so neither graph nor document decides it — worked example 5's second case, with stores in place of customers.

   </details>

## Before moving on
<!-- bite: ec96152f-575e-494e-b534-9f561a2075cf -->

You can name the four shapes, count reads against stale copies, partition rows and hops on small data, run $expiry = created + TTL$ by hand, and classify a case by its access pattern before naming any engine.

**Next:** [[databases/03-storage-and-page-layout|Storage and Page Layout]]. This lesson and the relational model described shapes of data as ideas; next you see what any of them becomes on disk, rows packed into fixed-size pages, because every later trick — indexes, joins, crash safety — works on those pages.

## Related
<!-- bite: 4af46c8f-36b0-4290-9697-f9c0d9a6192b -->

- Previous: [[databases/02-the-relational-model|02 — The Relational Model]] — tables, the shape this lesson sets beside its alternatives.
- Next in reading order: [[databases/03-storage-and-page-layout|03 — Storage and Page Layout]] — what any model becomes on disk.
- [[databases/engines/index|Database engines]] — nine subjects (PostgreSQL, MySQL, SQLite, MongoDB, Cassandra, Redis, DynamoDB, Neo4j, Elasticsearch), one Mama Put data layer each.
- [[databases/11-replication-and-scaling|Replication and Scaling]] — copies across machines, the wide-column lesson's backdrop.
- [[databases/index|Databases map]]

## About this lesson
<!-- bite: 233d6336-432c-4557-8a04-4dafa930185e -->

**Level:** Intermediate. **Covers:** the four NoSQL shapes with Mama Put counts, how their queries differ from relational ones, and choosing by access pattern. Engine detail lives in the nine [[databases/engines/index|engine subjects]].
