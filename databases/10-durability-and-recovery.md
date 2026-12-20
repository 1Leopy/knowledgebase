---
id: 7fbbab0c-98ce-4099-a013-bb3adc4b4d3b
---

# Durability and Recovery

**Durability is a database's promise that once it says your change is saved, the change will survive even if the power goes off a second later.**

## Before you start
<!-- bite: e8abfdb9-133b-43dc-b248-ca7214b3b18e -->

You can already:

- explain what a row version, a snapshot and a commit are → [[databases/09-mvcc-and-concurrency-control/index|MVCC and Concurrency Control]];
- say why a page write is the expensive unit → [[databases/03-storage-and-page-layout|Storage and Page Layout]].

After this lesson you will be able to:

1. trace a crash through redo and undo on a two-account example, and say why history is repeated first;
2. count log records replayed from a checkpoint, and fsyncs saved by group commit;
3. turn a backup size and a restore rate into a recovery time, and an archive interval into a loss window;
4. say what synchronous commit settings trade, and when each trade is sane.

## What durability is
<!-- bite: 88ff4135-511e-4ae3-bb45-ad9347d2ca1e -->

Lesson 09 kept every version safe while the machine ran — so what keeps a committed change safe when the machine itself dies? Recovery is how the database gets back to a correct state after such a crash. The main trick is to write each change to a log first, before updating the tables.

![The write-ahead log flow: a change lands in a memory page, its log record is appended and fsynced, the commit is acknowledged, and dirty pages reach disk minutes later at a checkpoint.](images/db-10-wal-flow.svg)

## Think of it like this
<!-- bite: ee3fb073-62ac-414e-98e2-86ef76df829d -->

Think of a market trader who writes every sale in a bound day-book before handing over the goods, and only copies totals into the big ledger at closing time. If the stall burns down at noon, the day-book sends her to the right totals again — for the sales she confirmed, and only those. The day-book is the write-ahead log: small, sequential, written first.

**Where the analogy stops working.** A trader replays her day-book by eye. The database replays thousands of log records by algorithm (ARIES), including work it will immediately undo, because repeating history exactly is what makes recovery safe to restart.

## Terms used in this lesson
<!-- bite: 2fbdfb07-53d0-496d-a88d-e7bb5ffa68fa -->

1. **Durability**: This is the promise that a committed change survives a crash. "Committed" is only as strong as the storage layer the promise ultimately rests on.
2. **Write-ahead log (WAL)**: This is a sequential file of change records. The record for a change is written and flushed to disk before the data page it describes may be, and before the commit is acknowledged.
3. **LSN**: This stands for log sequence number. It is the position of a record in the log, and each data page carries the LSN of the last record applied to it.
4. **fsync**: This is the system call that asks the operating system and disk to make written bytes survive. It is the moment a log record becomes durable.

## More terms used in this lesson
<!-- bite: aefe3936-628b-42b6-8c20-b4bb54ec897b -->

5. **Checkpoint**: This is writing all dirty pages to disk and recording the log position, so recovery only replays from there.
6. **RPO**: This stands for recovery point objective. It is how much committed data you may lose, measured as a window of time.
7. **RTO**: This stands for recovery time objective. It is how long restoration may take — in practice, whatever a timed restore actually takes.

## The problem
<!-- bite: 9cde982d-27c1-4df1-b905-757e13635fc8 -->

**A commit must survive a crash.** But writing every changed page to disk at commit time would be:

**Slow** — random writes scattered across the file.

**Amplified** — an 8 KB page write for a 20-byte change.

**Not even atomic** — a torn page (partially written when power failed) leaves corruption, because a disk's atomic write unit is smaller than a database page.

## Write-ahead logging
<!-- bite: 016e33c0-deba-4bff-a920-f0bdcdd209a4 -->

> **The WAL rule: write the *description of the change* to a sequential log, and fsync that, before modifying the data pages.**

**A commit becomes one sequential append plus one fsync.** The actual pages are written lazily, later, in the background.

![A branching diagram of one transaction: it modifies a page in the buffer pool in memory and appends a WAL record, fsyncs the log and returns the commit, then minutes later a checkpoint writes the dirty pages to disk.](images/db-10-transaction-chain.svg)

## What one log record says
<!-- bite: c7765cd4-940f-4bbe-8f3f-558f6c995e9d -->

A record is small and specific: relation, page, offset, old bytes, new bytes. The paragraphs that follow turn those records into the two rules every recovery story obeys.

**A WAL record says what changed:** "in relation X, page 42, offset 128, the old bytes were A and the new bytes are B."

**Why it works:** if you crash after the WAL is durable but before the pages are written, **the log has enough information to redo the change.** If you crash mid-transaction, the log has enough to undo it.

## The two WAL invariants
<!-- bite: 30c3aff8-bbde-4136-a2b2-c3539d092397 -->

Write-ahead (log before page) and force-at-commit (log flushed before acknowledgement) are the whole contract. Both Postgres and InnoDB keep their logs under these rules.

**The two invariants:**

**Write-ahead** — the WAL record hits disk before the corresponding data page. Enforced by tracking each page's **LSN** (log sequence number) and refusing to flush a page whose LSN exceeds the flushed log position.

**Force-at-commit** — the WAL up to the commit record is fsynced before the commit is acknowledged.

**Both `pg_wal` (Postgres) and `ib_logfile` (InnoDB) are this.**

## ARIES
<!-- bite: ec56dc25-d7f6-40e3-a5f2-5a77d3a9eb8a -->

**The recovery algorithm essentially everyone implements** (Mohan et al., 1992). **Three phases after a crash:**

**1. Analysis** — scan forward from the last checkpoint. Determine which transactions were in flight and which pages were dirty.

**2. Redo** — **repeat history.** Replay *every* logged change since the checkpoint, including those from transactions that will be rolled back. **This restores the exact state at the moment of the crash.**

**3. Undo** — roll back the transactions that hadn't committed, writing **compensation log records** as it goes.

> **"Repeat history, then undo" is the counterintuitive part.** Why redo work you're about to undo? **Because it makes recovery restartable.** If you crash *during* recovery, you can start over — the state is always well-defined, and compensation records mean undo is itself idempotent. **That's what makes ARIES robust rather than merely correct on the happy path.**

## Worked example 1: redo both, undo one
<!-- bite: 828f573f-25de-4b26-b601-43a49e878a38 -->

**Formula.** Recovery restores the crash state by redoing every logged change since the checkpoint, then undoes the transactions with no commit record.

**Knowns:** accounts A and B start at 100 each. The log records: T1 sets A to 90; T2 sets B to 80; T1 commits. Then the power fails. T2 never committed.

**Want:** A and B after recovery $= ?$

## Worked example 1 continued: redo both, undo one
<!-- bite: 3c9b6490-69c4-4422-840b-81a6064d9bf4 -->

**Put in the values:** redo replays both changes, reaching the crash state A=90, B=80. Undo then rolls back T2 (no commit record, compensation records written as it goes): B returns to 100. Final state: **A=90, B=100** — T1's committed work kept, T2's uncommitted work gone. Redoing T2 first looks wasteful and is the point: if recovery crashes halfway, it restarts from a well-defined state.

![A table of recovery replay: redo reapplies T1 setting A to 90 and T2 setting B to 80, then undo restores B to 100 because T2 never committed, leaving A at 90 and B at 100.](images/db-10-redo-undo.svg)

## Checkpoints
<!-- bite: 15abf56c-cd20-49dd-b3ee-5baa1a7bdfdb -->

**A checkpoint writes all dirty buffer pages to disk and records the position in the log.**

**It bounds recovery time** — you only replay from the last checkpoint, not from the beginning of time.

**The trade:**

**Frequent checkpoints** → fast recovery, **more I/O during normal operation**, and I/O spikes that hurt latency.

**Infrequent checkpoints** → less steady-state I/O, **long recovery** after a crash.

**Postgres spreads checkpoint writes over time** (`checkpoint_completion_target`, now 0.9 by default) rather than dumping them at once, precisely to avoid the latency spike. **A checkpoint storm — where the write burst stalls foreground queries — is a classic symptom of this being tuned wrong**, and `log_checkpoints = on` is how you see it.

## Full-page writes after a checkpoint
<!-- bite: 2199e780-4f0e-4337-a82f-55e685533c2e -->

The first touch of each page after a checkpoint logs the whole page, which insures against torn pages at a predictable cost in extra log volume right after each checkpoint.

**Full-page writes:** after a checkpoint, the first modification to each page logs the **entire page**, not just the delta. **This protects against torn pages**, and it's why WAL volume spikes right after a checkpoint. Disabling it is only safe on filesystems with atomic page writes (ZFS, or hardware with battery-backed cache).

## Worked example 2: replaying from a checkpoint
<!-- bite: 7f3632b9-4834-4d4d-af40-3337b9794c00 -->

**Formula.** Records replayed after a crash $= \text{crash record} - \text{checkpoint record}$.

**Knowns:** the last checkpoint was recorded at log record 800. The crash happens at log record 1050. Replay runs at 1,000 records per second.

**Want:** records replayed, and seconds of replay, with and without the checkpoint $= ?$

## Worked example 2 continued: replaying from a checkpoint
<!-- bite: e24b3fc7-c57f-494f-9cfe-47a2ceb3cb1a -->

**Put in the values:** replay starts at the checkpoint: $1050 - 800 = \mathbf{250}$ **records**, about **0.25 seconds** at the stated rate. Without any checkpoint it would replay all **1,050 records** (1.05 seconds) — and a database that checkpointed only at birth would replay a lifetime of log. Frequent checkpoints buy recovery time with steady-state writes; that trade is the checkpoint knob.

![A bar chart comparing log records replayed after a crash at record 1050: no checkpoint ever replays 1,050 records, while a checkpoint at record 800 replays only 250 records.](images/db-10-checkpoint-replay.svg)

## fsync, and the ways it lies
<!-- bite: 1d389e02-f43f-4b4b-b8e3-5641ae1412b8 -->

**`fsync()` is the system call that makes durability real** — and there are more layers of caching between your write and the platter than people expect.

![A vertical stack of four layers a write passes through: the application write call, the OS page cache which loses data on power failure, the disk write cache which also loses data unless flushed, and persistent media which is actually durable.](images/db-10-fsync-layers.svg)

## The ways the layers below fsync can lie
<!-- bite: 93896f60-63b6-44d6-8a56-fc4c7c8fcbd6 -->

A successful return is a claim by several layers of cache. Drives, filesystems and virtualised storage have each, at times, claimed more than the platter could keep.

**Historical and ongoing problems:**

**Drives that ignore flush commands.** Consumer SSDs have shipped claiming a flush completed while data sat in volatile cache. **A power cut then loses acknowledged commits.**

**Virtualised and networked storage** adds layers, each with its own caching and its own honesty.

## Fsyncgate: when a retry lies
<!-- bite: 27cd1c04-990f-4863-a8be-eea494a288a9 -->

The 2018 Linux writeback incident is the cautionary tale: an error reported once, then success on retry, with the pages already discarded. The industry answer was to stop, loudly.

> **The fsyncgate incident (2018)** is the one worth knowing. **On Linux, if a writeback error occurs, `fsync()` may report the error *once* and then return success on subsequent calls** — with the dirty pages already discarded. **Postgres was treating a failed fsync as retryable, and retrying got a success.**
>
> **The fix, across Postgres, MySQL and others: panic and crash the server on fsync failure**, forcing recovery from the WAL rather than continuing with possibly-lost data. **The correct response to "I cannot confirm durability" is to stop**, and it took the industry a surprisingly long time to conclude that.

## Group commit: one fsync for a batch
<!-- bite: 1f5c39f0-1594-455c-8374-53a251fbbfba -->

Transactions arriving together can share one flush. Each waits a moment for company, then one fsync acknowledges them all — the throughput fix counted next.

**Group commit** is the throughput fix: **batch the fsyncs of several concurrent transactions into one.** Each transaction waits a moment for others to join, then one fsync commits them all. **Turns one fsync per transaction into one per batch** — a large throughput win at a small latency cost. `commit_delay` in Postgres; on by default in InnoDB.

**Testing durability honestly requires pulling the power.** `diskchecker.pl` and similar tools exist for this. **Nobody does it, and that's why storage stacks lie for years before anyone notices.**

## Worked example 3: batching the fsyncs
<!-- bite: 8ff01e87-e550-4577-a745-81fb31bbf315 -->

**Formula.** fsyncs per second $= \text{commits per second} / \text{batch size}$.

**Knowns:** 300 commits per second arrive. Alone, each commit forces its own fsync. Batched, 10 commits share one fsync (group commit).

**Want:** fsyncs per second in each shape $= ?$

## Worked example 3 continued: batching the fsyncs
<!-- bite: 3e80a6fd-3980-4719-a38b-f9a98363648f -->

**Put in the values:** alone, **300 fsyncs per second** — one per commit, the disk flush rate becomes the commit rate. Batched by 10: $300 / 10 = \mathbf{30}$ **fsyncs per second**, a tenfold cut bought with a small wait for batch-mates. Nothing about durability changed; the same log bytes reach disk before acknowledgement, just in company.

![A bar chart comparing fsyncs per second at 300 commits: one fsync per commit needs 300 fsyncs per second, while group commit in batches of 10 needs 30 fsyncs per second.](images/db-10-group-commit.svg)

## Synchronous commit
<!-- bite: 21901f08-c924-42a8-9a64-99c494e4155b -->

**The knob that trades durability for throughput**, and it's a legitimate choice.

**Postgres `synchronous_commit`:**

| Setting | Meaning |
|---|---|
| `on` | **fsync locally before acknowledging.** Default |
| `off` | acknowledge immediately, fsync within `wal_writer_delay` |
| `local` | fsync locally, don't wait for replicas |
| `remote_write` | wait for a replica to receive it |
| `remote_apply` | wait for a replica to apply it |

## What turning synchronous commit off really trades
<!-- bite: 7bf3b494-b3b1-45b6-8354-6fb65eb2624d -->

The table above is the knob set. The blockquote below is the honest price list: speed now, the last few hundred milliseconds of commits at risk on a crash, and no risk of corruption.

> **`synchronous_commit = off` can be several times faster and does *not* risk corruption** — the database stays consistent, because the WAL rule still holds. **You lose only the last few hundred milliseconds of committed transactions** on a crash.
>
> **That's an acceptable trade for analytics, event ingestion, or anything where losing a moment of data is survivable — and unacceptable for payments.** It can be set per-transaction, which is the right granularity: run the payment path synchronously and the metrics path asynchronously.

**InnoDB's equivalent** is `innodb_flush_log_at_trx_commit`: `1` (fsync per commit, ACID), `2` (write to OS, fsync per second), `0` (fsync per second). **`2` survives a process crash but not an OS crash.**

## Backups and PITR
<!-- bite: f9e43a55-4cb8-4c9c-941e-e3f9515933e6 -->

**The WAL enables more than crash recovery.**

**Physical backup + WAL archiving = point-in-time recovery.** Take a base backup, archive every WAL segment, and you can restore to **any moment** — including "one second before someone ran `DELETE` without a `WHERE`".

**Postgres:** `pg_basebackup` plus `archive_command`, or **pgBackRest / WAL-G**, which handle compression, parallelism, retention and verification. **Use one of those rather than hand-rolling.**

**Logical backup** (`pg_dump`) is portable across versions and architectures, and **restores slowly** — it replays SQL. Fine for small databases and schema migration; too slow for large recovery.

## The rules that matter more than the tooling
<!-- bite: 971c5b6c-c43b-428e-b673-36baa7aae85f -->

Backups plus archived log give point-in-time recovery, but four rules decide whether that promise is real. The first is also the shortest: an unrestored backup is a hope, not a backup.

> **The rules that matter more than the tooling:**
>
> **A backup you haven't restored is not a backup.** Test restores on a schedule, and time them — **your RTO is whatever a restore actually takes**, not what you hoped.
>
> **Keep backups off the machine, and off the account.** Ransomware and a compromised credential both take out backups stored alongside production.
>
> **Replication is not a backup.** A replica faithfully replicates `DROP TABLE` in milliseconds. **Backups protect against *mistakes*; replicas protect against *hardware*.** These are different threats and you need both. → [[databases/11-replication-and-scaling|Replication]]

## Name your RPO and RTO before choosing
<!-- bite: 0b64536e-b1a6-485f-ac31-72ea4b68c846 -->

Recovery point and recovery time objectives are numbers, and they determine the architecture: synchronous settings, replica mode and backup frequency all follow from them.

**Define your targets explicitly:** **RPO** (how much data may be lost) and **RTO** (how long recovery may take). **They determine your architecture** — `synchronous_commit`, replication mode, and backup frequency all follow from the numbers.

## Worked example 4: turning size and rate into an RTO
<!-- bite: 92e8884f-c10c-4c25-9c3f-1557f34c98d3 -->

**Formula.** Restore time $= \text{backup size} / \text{restore rate}$; data-loss window $\leq$ the archive interval.

**Knowns:** a 50 GB base backup. Restores run at 250 MB per second. The WAL is archived every 30 seconds, so a restore can replay to within one archive interval of the failure.

**Want:** the restore-time floor, and the loss window $= ?$

## Worked example 4 continued: turning size and rate into an RTO
<!-- bite: 4c6425d6-d202-4117-b874-a5721bf7d4ef -->

**Put in the values:** $50{,}000 / 250 = \mathbf{200}$ **seconds** of pure copying — 200 MB per second is 50 GB in $50 \times 1000 / 250 = 200$ seconds, before replay and checks, so the real RTO is longer and must be timed. The loss window is capped at **30 seconds**: anything committed and archived is recoverable, which is exactly the recovery point objective the archive interval was chosen to meet.

![A table of backup arithmetic: a 50 GB backup restored at 250 MB per second takes 200 seconds as the restore-time floor, and archiving the WAL every 30 seconds caps the data-loss window at 30 seconds.](images/db-10-restore.svg)

## Practical notes
<!-- bite: 80b5ec2f-5764-4d4d-9ebf-e8bcc87c5482 -->

**Put the WAL on its own fast device** if you can. It's sequential and latency-critical; keeping it off the same spindles as random data I/O helps.

**Size `max_wal_size` generously.** Too small forces frequent checkpoints and constant full-page writes.

**Monitor WAL generation rate** — a sudden spike means either a write burst or something pathological (an unvacuumed table, a runaway update).

**Never disable full-page writes** unless you genuinely have atomic page writes.

**Never disable fsync in production.** `fsync = off` exists for bulk-loading a database you can rebuild, and nothing else. **The message in the docs is not being cautious for the sake of it.**

## Watch the archive, because the disk fills
<!-- bite: bd38a8ab-31bd-4417-8358-d3e1de7c89a2 -->

If archiving stalls, unarchived log accumulates until the WAL disk is full — and a full WAL disk stops the database. Monitoring generation rate is the early warning.

**Watch for archive failures.** If `archive_command` starts failing, WAL accumulates until the disk fills — **and a full WAL disk stops the database.**

**Test recovery, including wraparound and disk-full scenarios**, before they happen at 3am.

---

## Common pitfalls
<!-- bite: 7895a274-0f58-4f16-b95f-28299162cc02 -->

1. **Acknowledging before the log is flushed.** That is exactly what force-at-commit forbids; a commit message sent earlier is a promise the crash can break.
2. **Treating a fsync error as retryable.** After fsyncgate, retry-to-success proves nothing: stop and recover from the log instead.

## Common pitfalls continued: checkpoints and backups
<!-- bite: d804d484-234d-48ec-8e80-ef065f80f25f -->

3. **Disabling full-page writes for speed.** Torn pages are corruption, not a tuning trade, unless page writes are genuinely atomic.
4. **Calling a replica a backup.** The replica faithfully streams your mistaken `DROP TABLE`; backups protect against mistakes, replicas against hardware.
5. **Trusting an untested restore time.** Your RTO is whatever a timed restore takes; an untested number is a hope with units.
6. **Letting checkpoints storm.** A burst of page writes at checkpoint time stalls foreground queries; spread them (`checkpoint_completion_target`) and watch `log_checkpoints`.

## Limits: durability ends where the hardware lies
<!-- bite: 5b4c9d1b-5ce4-41ad-9b8b-2c591a2b502b -->

- **The promise is a chain.** Application, operating system, device cache and media must each honour it; the weakest layer sets the truth of "committed".
- **Recovery time is bounded by the checkpoint.** Infrequent checkpoints mean long replays; the bound is a knob, not a law.
- **Point-in-time recovery needs the archive complete.** One missing segment breaks the chain to the moment you ask for.
- **A backup ages.** Media, credentials and formats rot; a five-year-old backup is a restore experiment, not a recovery plan.

## Check your understanding
<!-- bite: 18d056ba-3301-419c-8f3d-0630b237b1cc -->

Try each one before you open the answer.

1. <!-- q: mcq id="196f8f22" -->
   Under the WAL rule, what must be on disk before a commit is acknowledged?

   - [ ] Every data page the transaction changed
   - [x] The WAL records up to and including the commit record
   - [ ] A checkpoint
   - [ ] A full backup

   <details><summary>Answer</summary>

   The WAL up to the commit record, fsynced. The data pages are written later by checkpoints. If the server crashes before then, the log has enough to redo the changes.

   </details>

2. <!-- q: gap id="f2055ed8" answers="analysis;redo;undo" -->
   ARIES recovers in three phases: ___ (find in-flight transactions and dirty pages), ___ (repeat history, replaying every logged change), then ___ (roll back transactions that never committed).

   <details><summary>Answer</summary>

   Analysis, redo, undo. Redoing even the changes that will be undone puts the database in the exact state of the crash, which makes recovery restartable if it crashes again.

   </details>

3. <!-- q: open id="9eb7c50f" -->
   During fsyncgate (2018), Postgres retried an `fsync()` that had failed, got success, and carried on. Why was that wrong, and what do databases do now?

   <details><summary>Answer</summary>

   On Linux, after a writeback error, `fsync()` may report the error once and then return success, with the dirty pages already thrown away. The retry's success meant nothing: the data was lost. Now Postgres, MySQL and others panic and crash on an fsync failure, forcing recovery from the WAL. If you can't confirm durability, stop.

   </details>

4. <!-- q: mcq id="f34b4d12" -->
   A service records page-view events and also takes payments. Where is `synchronous_commit = off` a sensible choice?

   - [x] For the page-view transactions only
   - [ ] For the payment transactions only
   - [ ] For both
   - [ ] Neither, because it corrupts the database

   <details><summary>Answer</summary>

   Page views only. `off` doesn't risk corruption, because the WAL rule still holds, but a crash can lose the last few hundred milliseconds of committed transactions. Losing a few page views is survivable; losing a payment isn't. It can be set per transaction.

   </details>

5. <!-- q: mcq id="43a34c70" -->
   Someone runs `DROP TABLE orders;` on the primary by mistake. What saves you?

   - [ ] The streaming replica
   - [x] A base backup plus archived WAL, restored to just before the drop
   - [ ] Group commit
   - [ ] A checkpoint

   <details><summary>Answer</summary>

   Point-in-time recovery from a backup and the WAL archive. The replica copies the `DROP TABLE` within milliseconds. Replicas protect against hardware failure; backups protect against mistakes.

   </details>

6. <!-- q: open id="94e9d983" -->
   What do RPO and RTO mean, and why does the lesson say "your RTO is whatever a restore actually takes"?

   <details><summary>Answer</summary>

   RPO, the recovery point objective, is how much data you may lose. RTO, the recovery time objective, is how long recovery may take. Until you have restored a real backup and timed it, the RTO you wrote down is a hope. Restores take as long as they take, so test them on a schedule.

   </details>

## Check your understanding: worked problems
<!-- bite: 9510d5c7-213a-4875-9ce0-992ce143301b -->

Work each one on paper first, then open the answer. Fresh numbers, same formulas.

1. <!-- q: exact id="5eed51e3" answer="50" -->
   A system commits 400 transactions per second with group commit batching 8 at a time. How many fsyncs per second does it need?

   <details><summary>Answer</summary>

   50. fsyncs $= 400 / 8 = \mathbf{50}$ per second, against 400 unbatched — worked example 3's division with new sizes.

   </details>

2. <!-- q: exact id="14eaded9" answer="250" -->
   The last checkpoint is at log record 1,750 and a crash stops at record 2,000. How many records does recovery replay?

   <details><summary>Answer</summary>

   250. Replay runs from the checkpoint: $2000 - 1750 = \mathbf{250}$ records — worked example 2's subtraction.

   </details>

3. <!-- q: exact id="443827fe" answer="400" -->
   An 80 GB backup restores at 200 MB per second. What is the restore-time floor, in seconds (ignoring replay)?

   <details><summary>Answer</summary>

   400 seconds. $80 \times 1000 / 200 = \mathbf{400}$ seconds of copying, before replay — worked example 4's arithmetic, and the reason the timed-restore rule exists.

   </details>

4. <!-- q: open id="41048644" -->
   A crash follows this log: T1 sets A to 70 and commits; T2 sets B to 60 and never commits. Trace recovery in three steps and give the final values, starting from A=100, B=100.

   <details><summary>Answer</summary>

   Analysis notes T1 committed and T2 in flight. Redo replays both changes, reaching A=70, B=60 — the exact crash state. Undo rolls back T2, restoring B to 100. Final: **A=70, B=100**, T1 kept and T2 gone, which is worked example 1 with different numbers.

   </details>

## Before moving on
<!-- bite: 20fa97fa-223c-4361-b8fc-be1058527f80 -->

You can trace redo-then-undo on a small log, count replay from a checkpoint, batch fsyncs, and turn backup size into an honest recovery time.

**Next:** [[databases/11-replication-and-scaling|Replication and Scaling]]. One machine can now survive a crash; next, what happens when you keep copies on several machines, and when one machine isn't big enough.

## Related
<!-- bite: 888279f5-5576-4112-a67f-f09561762c8e -->

- Previous: [[databases/09-mvcc-and-concurrency-control/index|09 — MVCC and Concurrency Control]] — the versions this log protects.

- [[databases/09-mvcc-and-concurrency-control/index|MVCC]] — what the log is protecting
- [[databases/11-replication-and-scaling|Replication and Scaling]] — the same WAL, shipped elsewhere
- [[architecture/04-distributed-systems/12-the-log-and-state-machines|The Log and State Machines]] — the same idea, generalised
- [[databases/index|Databases map]]

## About this lesson
<!-- bite: f204a3b1-0795-49b6-9b53-6332bcefd3ff -->

**Level:** Advanced. **Covers:** The write-ahead log, what "committed" actually means, and why fsync is the most important system call in a database.
