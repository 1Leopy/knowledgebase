---
id: b45188af-4f1f-4b8a-9785-b2cc804658de
---

# LSM Trees

Lesson 04 found rows with a B-tree — so what does it cost when the workload is nearly all writes?

## Before you start
<!-- bite: fe6e2f67-702f-4664-80b4-a20545a4d26a -->

You can already:

- explain what a B-tree lookup costs in pages read, and why a page is the unit of work → [[databases/04-b-trees-and-indexes/index|B-Trees and Indexes]];
- say what a page is → [[databases/03-storage-and-page-layout|Storage and Page Layout]].

After this lesson you will be able to:

1. compute the write amplification of one B-tree change;
2. trace writes through a memtable, two SSTables and a compaction, key by key;
3. say what a read pays in an LSM tree, and how Bloom filters cut that bill;
4. choose between B-tree and LSM designs by workload, not by fashion.

## What an LSM tree is
<!-- bite: 0041122b-9b5a-41bf-b139-4c87fb8e2e83 -->

An LSM tree is a way of storing data that is built for writing a lot of data very fast. New writes are collected in memory and saved to disk in sorted batches, instead of changing the file in place each time. Systems that take in huge numbers of writes, like message logs and chat apps, often use it.

![An LSM tree in three layers: writes land in the in-memory memtable, fill it, and flush as sorted immutable SSTables, which background compaction later merges while dropping overwritten and deleted keys.](images/db-05-layers.svg)

## Think of it like this
<!-- bite: 7df2f0b0-e187-45ea-b812-6ed5ffcad676 -->

Think of a busy notebook keeper who never rubs anything out. New orders go straight onto the next blank lines of a scratch pad; when the pad fills, she copies it, in order, onto a clean sheet and starts a fresh pad. Corrections are written fresh on the newest pad, and crossings-out are only tidied when sheets are merged into a final sorted pile. Writing is fast because she only ever appends; reading is slower because she may have to check several pads.

**Where the analogy stops working.** The keeper knows her pads by heart. The database checks a Bloom filter first — a small, fallible memory that can say "certainly not in this sheet" without opening it — which is what makes the multi-pad hunt practical.

## Terms used in this lesson
<!-- bite: 866b6ff9-f427-4679-88a2-519bcf34d4b2 -->

1. **LSM tree**: This stands for log-structured merge tree. It is a storage design that buffers writes in memory, flushes them as sorted files, and merges those files in the background instead of updating pages in place.
2. **Memtable**: This is the in-memory sorted buffer where new writes land first. When it fills, it is flushed to disk as one sorted file.
3. **SSTable**: This stands for sorted string table. It is a sorted, unchangeable file of key-value pairs written by one flush.
4. **Tombstone**: This is a marker record saying a key has been deleted. It must be kept until every older copy of that key has been merged away.

## More terms used in this lesson
<!-- bite: de56f791-270d-4afa-9eb8-677817f358f2 -->

5. **Compaction**: This is the background merge of SSTables into fewer files. Overwritten keys keep only their newest value, and deleted keys finally disappear with their tombstones.
6. **Bloom filter**: This is a small probabilistic structure that answers "is this key definitely absent from this file". It never wrongly says absent; it sometimes wrongly says maybe present.
7. **Write amplification**: This is bytes actually written divided by bytes the application changed. Changing 25 bytes by writing an 8,000-byte page is amplification of 320.

## The problem with B-trees on writes
<!-- bite: 4182f5eb-9a69-453b-a87d-c37d89d6ce03 -->

**A B-tree update is a random write.** Find the leaf, modify it in place, mark the page dirty, eventually write 8 KB back to disk.

**The costs:**

**Random I/O.** Catastrophic on spinning disks, and still meaningful on SSDs.

**Write amplification.** Changing 20 bytes writes an entire 8 KB page — **400× amplification**, plus the WAL record, plus a full-page image after a checkpoint.

**Page splits** cause fragmentation and extra writes under random-key insert patterns.

## The SSD layer makes it worse
<!-- bite: a80802d2-7453-4122-97a4-d4248a694e6a -->

Flash storage cannot overwrite in place either, so the device does its own tidying in the background. The database paying for a whole page per small change multiplies with the device paying again underneath it.

**On SSDs there's a further layer:** flash can't overwrite in place, so the FTL does its own garbage collection. **Database write amplification multiplies with device write amplification**, and it wears the drive.

## Worked example 1: what one small change costs a B-tree
<!-- bite: 74fbe18f-9c47-4154-bae3-c7262bc4a7db -->

**Formula.** Write amplification $= \text{bytes written} / \text{bytes changed}$.

**Knowns:** a page of 8,000 bytes (rounded, as in the quiz below) and one changed value occupying 25 bytes in that page. The write-ahead log record is extra on top.

**Want:** write amplification for that one change $= ?$

## Worked example 1 continued: what one small change costs a B-tree
<!-- bite: d08e6882-e9e2-4c27-8237-91bd12079a6f -->

**Put in the values:** $8000 / 25 = \mathbf{320}$. **320 times** the bytes changed are written, for the page alone — before the log record and before any full-page image a checkpoint forces. The next worked examples show the LSM side of the same ledger: same writes, nothing overwritten in place, tidying deferred to compaction.

![A bar chart comparing 25 bytes changed with the whole 8,000-byte page a B-tree writes back for that change, an amplification of 320 times.](images/db-05-write-amplification.svg)

## The LSM idea
<!-- bite: dd076a2f-09b9-49b0-906c-ad3b482d0291 -->

> **Never update in place. Only ever append, and sort later.**

```text
       WRITES
         │
         ▼
  ┌─────────────┐   in memory, sorted (skiplist / red-black tree)
  │  MEMTABLE   │   ← writes go here, plus a WAL record for durability
  └──────┬──────┘
         │ flush when full — ONE SEQUENTIAL WRITE
         ▼
  ┌─────────────┐
  │ L0: SSTable SSTable SSTable          │  overlapping key ranges
  ├─────────────┤
  │ L1: [SSTable][SSTable][SSTable]      │  non-overlapping, sorted
  ├─────────────┤
  │ L2: ... 10× larger                   │
  └─────────────┘
         ▲
    COMPACTION merges levels in the background
```

## One write, end to end
<!-- bite: 9ee10fa4-b5ca-4c86-aaaa-ad7ccb320e28 -->

The diagram above is the structure; the three short paragraphs that follow are the whole life of one write: append, buffer, flush. Deletes get their own paragraph because they are the odd case.

**A write:** append to the WAL (sequential), insert into the in-memory memtable. **Done.** No disk seek, no page read.

**When the memtable fills**, it's frozen and flushed as a new **SSTable** — a sorted, immutable file. **One large sequential write.**

**Compaction** merges SSTables in the background, discarding overwritten and deleted keys.

**Deletes write a tombstone** — a marker saying "this key is gone" — because you can't modify an immutable file. **The tombstone must survive until every older copy of the key has been compacted away**, which is why deletes in an LSM don't free space immediately, and why a delete-heavy workload can grow.

## Worked example 2: two flushes, layered reads
<!-- bite: ff7da84d-2bbe-4cef-8be7-9f61695e5445 -->

**Formula.** Read newest layer first: memtable, then SSTables from newest to oldest; the first copy found wins, and a tombstone means absent.

**Knowns:** flush 1 writes a=1, b=2, c=3, d=4 into the first SSTable. Flush 2 writes b=20, a tombstone for c, and e=5 into the newer SSTable.

**Want:** the values read for a, b, c and e $= ?$

## Worked example 2 continued: two flushes, layered reads
<!-- bite: b6b6ab05-1377-4f3e-ba7e-75c5092e07db -->

**Put in the values:** a is absent from the newer SSTable, so the read falls through to **a=1** in the first SSTable. b is found in the newer SSTable first: **b=20**, and the older b=2 is shadowed. c hits its tombstone in the newer SSTable and the answer is **absent**, never reaching the first SSTable's c=3. e reads **e=5** from the newer SSTable. Seven entries are stored (4 + 3) for four live keys.

![A table of two SSTables before compaction: the first SSTable holds a=1, b=2, c=3 and d=4, while the newer SSTable holds b=20, a tombstone for c and e=5, so reads take the newest copy or stop at the tombstone.](images/db-05-flush-trace.svg)

## Worked example 3: compaction merges the two flushes
<!-- bite: 4abeabbb-5807-4bb5-9918-281a909ba078 -->

**Formula.** Merged entries = stored entries minus overwritten copies minus deleted keys (tombstones removed with them).

**Knowns:** the 7 stored entries from worked example 2: the first SSTable (a=1, b=2, c=3, d=4) and the newer SSTable (b=20, tombstone c, e=5).

**Want:** entries after compaction, and space amplification before it $= ?$

## Worked example 3 continued: compaction merges the two flushes
<!-- bite: 49d6c654-384c-46ba-9865-721f0026b874 -->

**Put in the values:** merging keeps the newest copy of each key and drops the tombstoned c with its older copy: **a=1, b=20, d=4, e=5 — 4 entries**. Before merging, 7 entries are stored for 4 live keys, a space amplification of $7/4 = \mathbf{1.75}$ times. Compaction is what eventually collects that rent; until it runs, deletes make the files bigger, not smaller.

![A table of the compacted result for keys a to e: a=1, b=20, d=4 and e=5 survive, replacing 7 stored entries with 4 live entries once the overwritten b and deleted c are merged away.](images/db-05-compaction.svg)

## Reads are the price
<!-- bite: aa2eab9f-8b90-445c-914a-da86f5c0a7c7 -->

**A read must check the memtable, then potentially every SSTable, newest first.**

**Three optimisations make this viable:**

**Bloom filters.** A small probabilistic structure per SSTable answering "is this key definitely absent?" **No false negatives, some false positives** — so a negative answer lets you skip the file entirely without reading it. **This is what makes LSM point lookups practical**, typically eliminating 99%+ of unnecessary file reads. → [[mathematics/02-discrete-math/06-combinatorics-and-counting|The probability behind it]]

**Sparse indexes and block caches** — each SSTable has an index of block offsets, so you binary-search within a file.

**Levelled compaction** keeps SSTables within a level **non-overlapping**, so a key can be in at most one file per level. **Bounded read amplification: one file per level.**

## Range scans: the remaining bill
<!-- bite: c0680847-7814-4dd0-ac43-befa464346fb -->

Point reads are handled. A range still has to merge a sorted stream out of every layer, which is work the linked leaves of a B-tree never asked for.

**Range scans remain harder than in a B-tree** — you must merge iterators across every level, so it's a $k$-way merge rather than a leaf-chain walk.

## Worked example 4: reading with Bloom filters
<!-- bite: 889b17f6-d970-432e-a1b2-d0e1ce0e9489 -->

**Formula.** Files read = layers whose Bloom filter does not say "definitely absent", newest first, stopping at the first hit.

**Knowns:** an empty memtable and the two SSTables from worked example 2, each with a Bloom filter. Two reads: the absent key z, and key a in the oldest layer.

**Want:** SSTables opened for each read $= ?$

## Worked example 4 continued: reading with Bloom filters
<!-- bite: 3dd1793a-cf6e-457e-aa39-9ea2a76aab1f -->

**Put in the values:** for **z**, both filters say "certainly absent", so **0 files are opened** — the answer "absent" is certain. For **a**, the newer SSTable's filter says absent (skip it, correctly), the first SSTable's says maybe present, and 1 file is opened to return a=1. A false positive would open the newer SSTable needlessly but could never hide a=1; that asymmetry is the whole design.

![A flowchart of an LSM read: check the memtable first, then ask each SSTable Bloom filter newest first and skip files that certainly lack the key, ending with the answer or absent.](images/db-05-read-path.svg)

## The RUM conjecture
<!-- bite: 6f8aa2ce-cdf6-4fa4-b244-01955788b9be -->

**The framing that explains the whole trade:**

> **You can optimise for at most two of Read, Update, and Memory. Improving one costs you another.**

| | **B-tree** | **LSM tree** |
|---|---|---|
| **Read amplification** | **low** — ~3 page reads | higher — several levels |
| **Write amplification** | **high** — full page per change | **low** at write time, deferred to compaction |
| **Space amplification** | ~1.3× (fragmentation) | **higher** — obsolete versions until compacted |
| **Write pattern** | random | **sequential** |
| **Range scans** | **excellent** — linked leaves | good, needs merging |
| **Predictable latency** | **yes** | **no — compaction stalls** |

**LSM total write amplification is often 10–30×** once compaction is counted — sometimes worse than a B-tree in total bytes written. **The win is that those writes are sequential and off the critical path**, so the user-visible write latency is low.

## Compaction strategies trade differently
<!-- bite: 4715fd2b-6715-457e-b84b-dc9d2367a79c -->

Levelled and size-tiered compaction spend the same budget differently: one pays in writes to keep reads cheap, the other pays in reads and space to keep writes cheap.

**Compaction strategies trade differently:**

**Levelled** (RocksDB default) — low read and space amplification, **high write amplification**.

**Size-tiered** (Cassandra default) — **low write amplification**, higher read and space amplification. Can temporarily need 2× the disk during a major compaction.

**Which is why Cassandra recommends keeping disks half empty**, a detail that surprises operators.

## Where each is used
<!-- bite: 2587322b-5999-4e30-9ea4-61907394ab18 -->

**B-tree:** Postgres, MySQL/InnoDB, SQLite, SQL Server, Oracle. **Every traditional relational database.**

**LSM:** RocksDB and LevelDB (the embedded engines under a lot of things), Cassandra, ScyllaDB, HBase, MongoDB's WiredTiger (optionally), CockroachDB and TiDB (both on RocksDB/Pebble), ClickHouse's MergeTree, and Kafka's log is LSM-shaped.

**MyRocks** is MySQL on RocksDB — Facebook deployed it for the space saving, reporting roughly half the storage of InnoDB on their workload.

> **The pattern: LSM dominates where writes are heavy and the workload is known** — time series, event logs, metrics, message queues, and the storage layer of distributed databases. **B-trees dominate where reads are varied, latency must be predictable, and range scans matter.**

## The operational reality
<!-- bite: dbcc7bf8-fc14-43bc-8504-d905e9495023 -->

**LSM's genuine downside is that compaction is a background job competing with your foreground traffic.**

**Compaction stalls** — if writes arrive faster than compaction keeps up, L0 accumulates files, read amplification climbs, and eventually the database **throttles or blocks writes.** This is a well-known Cassandra and RocksDB operational problem.

**Latency is bimodal.** p50 excellent, p99 much worse, because a request can land during a compaction I/O burst. **A B-tree's latency distribution is far tighter**, which matters for latency-sensitive services. → [[computer-architecture/13-performance|Tail latency]]

## A large tuning surface
<!-- bite: f4aed0e2-40c1-4e4d-9bd2-e01d7f5e0475 -->

Level sizes, triggers, filter bits and buffers all interact, and the defaults are opinions, not constants. The next section turns the whole trade into a choice.

**Tuning surface is large** — level sizes, compaction triggers, bloom filter bits, block cache, write buffer count. **RocksDB in particular has a reputation for needing an expert**, and its own documentation says so.

**Space can spike** during major compactions.

## Which to choose
<!-- bite: 14fdd729-0c01-4aa6-8d23-432c6b391c78 -->

**Use a B-tree (i.e. a normal relational database) unless you have a specific reason not to.** Predictable latency, mature tooling, and read flexibility are worth a lot.

**Consider LSM when:**

- **Write throughput is the binding constraint** and you've measured it
- **The workload is append-heavy** — events, logs, metrics, time series
- **Reads are mostly by key or by recent range**, not ad-hoc
- **Space matters** and your data compresses well (sorted immutable files compress excellently)

## Often the engine chooses for you
<!-- bite: 99a365ca-70a7-4dfb-a9f9-e8780fac3558 -->

You rarely pick a storage engine in the abstract: you pick Cassandra, CockroachDB or ClickHouse, and their engine comes with it. Knowing which one you are running explains the behaviour you will see.

**And note you often don't choose directly** — you choose Cassandra or CockroachDB or ClickHouse, and the storage engine comes with it. **Knowing which you're on explains the operational behaviour you'll see**, which is the practical value of this note.

**The hybrid worth knowing:** several modern engines blur the line. **Bw-trees** are latch-free B-trees with delta records; **fractal trees** (TokuDB) buffer messages in internal nodes to amortise writes. Neither is mainstream, but they show the design space isn't binary.

---

## Common pitfalls
<!-- bite: 963c7b6c-d863-4727-9037-b1cf3132a25e -->

1. **Counting only the write-time leg of LSM amplification.** Compaction rewrites data many times; total bytes written can reach 10–30 times the input, paid later and sequentially.
2. **Expecting deletes to free space.** They write tombstones; space returns only when compaction merges every older copy away.

## Common pitfalls continued: reads and operations
<!-- bite: 40c6b493-00c2-405b-8e24-0ed1cf7923a7 -->

3. **Reading a Bloom filter "not present" verdict for the wrong file.** The certainty is per file: the key can still live in another layer.
4. **Letting compaction fall behind.** Files pile up in the newest level, reads slow, and the database throttles writes to catch up.
5. **Judging by average latency.** LSM latency is bimodal — fine normally, spiking during compaction bursts — so check the tail, not the mean.
6. **Filling the disk and compacting anyway.** A major merge can need room for both inputs and the output; keep headroom instead of tuning it away.

## Limits: when appends stop being the answer
<!-- bite: f0255d5d-dea0-45a1-92ed-b95e4a3eec0d -->

- **Reads across many levels cost.** Bloom filters bound the damage for point reads; wide ranges still merge streams from every layer.
- **Compaction is a tenant in the same house.** It competes for disk and CPU with foreground reads and writes, and cannot be paused without consequence.
- **Old versions linger by design.** Space amplification between compactions is normal, and delete-heavy workloads grow until merges catch up.
- **Iteration on a changing key is not native.** Timelines and append-heavy logs fit; arbitrary in-place updates fight the design.

## Check your understanding
<!-- bite: a2ae903d-7dc4-40c3-b92e-8a62a3ea4841 -->

Try each one before you open the answer.

1. <!-- q: exact id="12ed0a3c" answer="200" -->
   A B-tree changes a 40-byte value in place, and the page size is 8 KB (8,000 bytes, to keep the numbers round). What is the write amplification for that one change, counting only the page write?

   <details><summary>Answer</summary>

   200×. 8,000 / 40 = 200 bytes written per byte changed. The WAL record and any full-page image add more on top.

   </details>

2. <!-- q: gap id="d460c860" answers="memtable;SSTable|sstable|sorted string table" -->
   In an LSM tree a write goes to the WAL and then into the in-memory ___. When that fills, it is flushed to disk as a sorted, immutable file called an ___.

   <details><summary>Answer</summary>

   Memtable, then SSTable. The flush is one large sequential write, which is why LSM writes are fast.

   </details>

3. <!-- q: mcq id="7199beed" -->
   An LSM read for key 42 asks an SSTable's Bloom filter, and the filter says "not present". What can the reader do?

   - [x] Skip that file completely, because a Bloom filter never gives a false "not present"
   - [ ] Read the file anyway, because the filter might be wrong
   - [ ] Stop the whole search; the key doesn't exist anywhere
   - [ ] Rebuild the filter first

   <details><summary>Answer</summary>

   Skip the file. Bloom filters have no false negatives, only some false positives. "Absent" is certain for that one file, but the key might still be in another SSTable or the memtable.

   </details>

4. <!-- q: open id="2f5a4d42" -->
   A user deletes a million rows from a Cassandra table, and the disk usage goes up instead of down. Why?

   <details><summary>Answer</summary>

   SSTables are immutable, so a delete writes a tombstone, a marker saying the key is gone. Space only comes back when compaction merges the files and every older copy of each key has been removed, and the tombstones must be kept until then. Until compaction catches up, you have the old data plus a million tombstones.

   </details>

5. <!-- q: mcq id="37a3f2ee" -->
   A payments service needs very predictable latency, with p99 close to p50, and runs many different range queries. Which storage engine suits it?

   - [x] A B-tree, as in Postgres or MySQL
   - [ ] An LSM tree, as in Cassandra
   - [ ] Either; they behave the same
   - [ ] A Bloom filter

   <details><summary>Answer</summary>

   A B-tree. Its latency distribution is tight and its linked leaves make range scans cheap. LSM latency is bimodal, because a request can land during a compaction burst.

   </details>

6. <!-- q: mcq id="3ff497a9" -->
   Which workloads suit an LSM tree? Choose all that apply.

   - [x] Ingesting millions of metric points per minute
   - [x] An append-only event log read mostly by key or recent time range
   - [ ] A banking ledger with many ad-hoc reports and strict p99 targets
   - [ ] A small admin app with a few hundred writes a day

   <details><summary>Answer</summary>

   The metrics and the event log: write-heavy, append-shaped and read in known ways. The other two are better served by an ordinary B-tree database.

   </details>

## Check your understanding: worked problems
<!-- bite: 910d5d10-49e1-462c-8f46-302cfc1933d0 -->

Work each one on paper first, then open the answer. Fresh numbers, same methods.

1. <!-- q: exact id="7a1f6e3d" answer="256" -->
   A B-tree page is 4096 bytes and one change alters 16 bytes in it. Counting only the page write, what is the write amplification?

   <details><summary>Answer</summary>

   256 times. $4096 / 16 = \mathbf{256}$ bytes written per byte changed — worked example 1's formula with fresh sizes, before the log record is counted.

   </details>

2. <!-- q: exact id="fab451cb" answer="5" -->
   The first SSTable holds a, b, c, d, e. The newer SSTable holds a new b, a tombstone for c, and f. After compaction merges them, how many live keys remain?

   <details><summary>Answer</summary>

   5. The merge keeps a, the new b, d, e and f; the old b is overwritten and c is deleted with its tombstone. Eight stored entries become **5** live keys — worked example 3's count with different letters.

   </details>

3. <!-- q: mcq id="9d1ba885" -->
   A read for an absent key consults three SSTable Bloom filters, and all three say "definitely absent". How many SSTable files does the read open?

   - [ ] All 3, to be sure
   - [x] None — a definite absence needs no file opened
   - [ ] The newest one only, as a check
   - [ ] It cannot answer without rebuilding the filters

   <details><summary>Answer</summary>

   None. Bloom filters have no false negatives, so three certain absences settle the answer — worked example 4's z read, with one more layer.

   </details>

4. <!-- q: open id="d4c02db6" -->
   A key was written in the oldest SSTable and never touched since. Trace its read: which layers are consulted, what does each Bloom filter contribute, and when does the read stop?

   <details><summary>Answer</summary>

   The memtable is checked first (miss), then each newer SSTable's Bloom filter says "definitely absent" and is skipped without opening the file. The oldest layer's filter says "maybe present", that file is opened, the key is found there, and the read stops — one file opened in total, as in worked example 4's key a.

   </details>

## Before moving on
<!-- bite: 5e791b26-3ff8-4816-905f-71484d0b5ed3 -->

You can cost a page rewrite, trace keys through flushes and a compaction, and say what Bloom filters save a read.

**Next:** [[databases/06-the-query-pipeline|The Query Pipeline]]. You've seen the two ways data is stored and found; next, what happens to your SQL text before it ever touches a page: parsing, planning and running it.

## Related
<!-- bite: f5d90fff-fb8e-4e58-a0be-87e250c7f777 -->

- Previous: [[databases/04-b-trees-and-indexes/index|04 — B-Trees and Indexes]] — the read-optimised design this lesson trades against.

- [[databases/04-b-trees-and-indexes/index|B-Trees and Indexes]] — the read-optimised alternative
- [[databases/03-storage-and-page-layout|Storage and Page Layout]] — pages and the buffer pool
- [[build-your-own-shit/06-your-own-database|build-your-own-database]] — which offers LSM as the easier storage engine to build
- [[databases/index|Databases map]]

## About this lesson
<!-- bite: ca3e26a3-a0f2-4b59-baaa-4333744eaea9 -->

**Level:** Advanced. **Covers:** The write-optimised alternative to B-trees, and the amplification trade that decides between them.
