---
id: c982b815-8982-4f49-a99b-5c5ee44f1844
---

# Storage and Page Layout

**Storage and page layout is how a database actually keeps its tables on disk.**

## Before you start
<!-- bite: c937be04-923c-40e2-8745-e8ec3c3d5324 -->

You should know what a table, row, and primary key are from [[databases/02-the-relational-model|the relational model]]. For the lab, you need Python 3 and familiarity with lists, tuples, classes, and byte slices. If the code is unfamiliar, take a detour through [[languages/06-python/03-built-in-types-and-collections|Python collections]] and [[languages/06-python/05-classes-and-the-object-model|classes]]. No database server or third-party packages are required.

By the end, you should be able to:

1. Draw a page and calculate whether another row will fit, including its metadata.
2. Explain why moving row bytes does not necessarily change the row's slot number.
3. Implement and test compaction for a small in-memory page.
4. Explain how caching and row/column layout change the amount of data an operation reads.

**Study route:** work through the page trace and lab first. Attempt the compaction exercise before looking at its hints. The engine-specific sections afterwards connect the model to real databases; they are not prerequisites for writing the lab.

## What storage and page layout is
<!-- bite: 36a22f53-ae62-46e8-ad71-31744ca5e5d7 -->

Your table has a million rows — so where on disk do those rows actually sit, and why does that decide what a query costs? A database does not save one row at a time. It packs rows into fixed-size blocks called pages and reads and writes whole pages. Knowing this explains why some queries are fast and others are slow.

![A 64-byte slotted page in two states: before compaction Bob sits at bytes 56 to 59 with a 5-byte hole after him and 40 free bytes, and after compaction Bob sits at bytes 61 to 64 with 45 free bytes in one piece.](images/db2-03-page-layout.svg)

## Think of it like this
<!-- bite: ff48264f-d79f-412e-a4b0-48fbe49452cc -->

Think of a page as a storage box. The rows are differently sized items; an inventory card records where each item sits. Rearranging the contents is fine if the inventory stays accurate.

**Where the analogy stops working.** The database counts exact byte positions, not approximate physical locations, so whether a row fits is arithmetic you can do exactly — slot and all — as the worked examples below show.

## Terms used in this lesson
<!-- bite: d9769c6b-68e0-448e-aac1-94f21875fd28 -->

1. **Byte offset**: This is a position counted from the start of the page. The first byte is at offset 0.
2. **Record**: This is also called a **tuple**. It is the stored representation of a row, including any row metadata.
3. **Page header**: This is bookkeeping about the page, such as its free-space boundaries.
4. **Slot**: This is a small entry giving a record's location. Our lab stores a byte offset and a length in each slot.
5. **Compaction**: This is moving live records together to turn scattered holes into one free region.
6. **Indirection**: This is looking up a location through another entry, instead of storing the location directly everywhere.

## Everything is pages
<!-- bite: 229c4f61-4145-4fa4-b6a5-23b1ab87113d -->

Suppose you store names in a file, one after another:

```text
AliceBobCara
```

You immediately have two problems. How do you know where one name ends? And if `Bob` changes to `Robert`, where do the extra bytes go without moving everything after it?

A database needs an arrangement that supports finding, changing, caching, and writing records. Many database engines organise that work around a **page**: a fixed-sized chunk of bytes containing records and bookkeeping information.



## Why fixed-sized chunks?
<!-- bite: 1f4e5fba-8043-4fd6-a312-c8b1895af355 -->

A typical PostgreSQL build uses 8 KiB pages, InnoDB defaults to 16 KiB, and SQLite defaults to 4 KiB. These are database choices, not a rule that database pages must equal disk sectors or operating-system pages.

- Storage and operating systems transfer data in blocks. Fetching a useful chunk can amortise I/O overhead; the exact cost depends on caching, device, and request size.
- A cache can reserve equal-sized frames for pages rather than allocate differently sized space for every row.
- A page number identifies a location in a file; a slot identifies a record within that page.

An SQL query asks for rows, but the storage machinery commonly fetches and caches the pages containing those rows. See [[computer-architecture/09-the-memory-hierarchy|the memory hierarchy]] for the same reasoning at the CPU-cache level.

## Inside a page
<!-- bite: d9af8535-1a79-49a4-a3ad-a0077c79af3a -->

A common design for variable-length records is a **slotted page**. This is a useful model, not the exact layout of every row-oriented engine.

```text
low byte offsets                                      high byte offsets
+--------+----------------+------------------+---------------------------+
| header | slot directory |    free space    |     record bytes          |
+--------+----------------+------------------+---------------------------+
                         -->              <--
                 slots grow right    records grow left
```

The slot directory and records grow towards one another. Inserting a record needs space for **both the bytes and its slot**.


## Working through a 64-byte page
<!-- bite: 1e3f0ce1-9c49-42de-b01f-6376d4b271d6 -->

Our teaching format reserves 8 bytes for the header and 4 bytes per slot. Real formats have different sizes. We write ranges as `[start, end)`: include `start`, exclude `end`, so their length is `end - start`.

Initially, bytes `[8, 64)` are available: `64 - 8 = 56` bytes.

1. Insert `b"Alice"` (5 bytes). Slot 0 occupies `[8, 12)` and points to the record at `[59, 64)`.
2. Insert `b"Bob"` (3 bytes). Slot 1 occupies `[12, 16)` and points to `[56, 59)`.

```text
0        8      12      16                    56    59       64
+--------+-------+-------+---------------------+-----+---------+
| header | slot0 | slot1 | free: 40 bytes      | Bob | Alice   |
+--------+-------+-------+---------------------+-----+---------+
          (59,5) (56,3)
```

To read slot 1, use its entry `(56, 3)` and read three bytes starting at offset 56. The caller needs the slot number, not the byte offset.


## Deleting Alice and compacting Bob
<!-- bite: f165b6a8-04d3-4082-b3c8-79e6562f947f -->

Now delete Alice by marking slot 0 unused. Bob stays where it is. There are 45 unused payload-space bytes in total, but only 40 in the central free region; the other 5 form a hole at the end.

Compaction moves Bob from `[56, 59)` to `[61, 64)` and changes **slot 1's offset** from 56 to 61. Slot 1 remains slot 1. Slot 0 remains deleted.

| State          | Slot 0    | Slot 1    | Directory end | Record-region start | Contiguous free bytes |
| -------------- | --------- | --------- | ------------: | ------------------: | --------------------: |
| Empty          | —         | —         |             8 |                  64 |                    56 |
| Alice inserted | `(59, 5)` | —         |            12 |                  59 |                    47 |
| Bob inserted   | `(59, 5)` | `(56, 3)` |            16 |                  56 |                    40 |
| Alice deleted  | deleted   | `(56, 3)` |            16 |                  56 |                    40 |
| Compacted      | deleted   | `(61, 3)` |            16 |                  61 |                    45 |

## Predicting whether 42 bytes fit
<!-- bite: 6553ecfb-6913-4858-9809-96bcade6d119 -->

**Pause and predict:** after compaction, will a 42-byte record fit in a new slot? No: it needs `42 + 4 = 46` bytes, but only 45 are free.

This is why slots are useful: references to a surviving slot need not change just because its bytes move within the page. It does **not** mean physical identifiers are permanent database keys. PostgreSQL's `ctid` identifies a row version by block and item position; updates and table rewrites can change it. Use a logical key for application identity.


## Worked example 1: will the next record fit?
<!-- bite: c041ccf8-2c1e-43dc-96e7-21fa96e82bf3 -->

**Formula.** Free contiguous bytes $= \text{record region start} - \text{directory end}$. Bytes needed $= \text{record bytes} + \text{slot bytes}$.

**Knowns:** the 64-byte teaching page after compaction. The header takes 8 bytes and two slots take $2 \times 4 = 8$ more, so the directory ends at byte 16. Bob now sits at bytes 61 to 64, so the record region starts at 61.

**Want:** free bytes, bytes needed for a 42-byte record, and whether it fits $= ?$

## Worked example 1 continued: will the next record fit?
<!-- bite: c4a5ed2f-f498-4b1b-a93b-74ab5ff8c21e -->

**Put in the values:** free contiguous bytes $= 61 - 16 = \mathbf{45}$. The new record needs $42 + 4 = \mathbf{46}$ bytes — its bytes plus its slot. $46 > 45$, so it **does not fit**, by 1 byte. A 41-byte record would need exactly $41 + 4 = 45$ bytes and would fit with nothing spare, which is what the lab checks.

![The fit calculation after compaction: 45 contiguous free bytes against 46 bytes needed for a 42-byte record and its slot, so the record does not fit.](images/db2-03-fit-compaction.svg)

## What real tuples add
<!-- bite: fc778a95-f494-4765-a68a-6b78a095ffcc -->

Real rows also need information such as null markers, field lengths, and transaction visibility. A page header may carry a checksum and an **LSN** (log sequence number: a position in the recovery log). You do not need those to understand slot indirection; [[databases/09-mvcc-and-concurrency-control/index|MVCC]] and [[databases/10-durability-and-recovery|recovery]] explain why they are needed.

PostgreSQL does **not** automatically reorder your columns to minimise padding. Field alignment and declared column order can affect row size; the exact layout also depends on nulls and variable-width values. See [[computer-architecture/02-data-representation|data representation]] for alignment. Measure before redesigning a schema for a possible space saving.

Oversized values need another strategy. PostgreSQL's **TOAST** mechanism can compress eligible values and/or store them out of line in chunks. Retrieving large values may require extra reads and decompression, so select the columns you need rather than routinely returning every large field.

## Worked example 2: how many pages does a table take?
<!-- bite: 6f3219f1-2c3f-4f14-816f-56cb77e905ec -->

**Formula.** Rows per page $= \lfloor \text{usable bytes} / (\text{row bytes} + \text{slot bytes}) \rfloor$. Pages needed $= \lceil \text{rows} / \text{rows per page} \rceil$.

**Knowns:** a teaching model with the usual shape — an 8,192-byte page, a 24-byte header, a 4-byte slot and 100-byte rows, in a table of 10,000 rows. Real header sizes differ by engine; the arithmetic is the same method.

**Want:** rows per page and pages needed $= ?$

## Worked example 2 continued: how many pages does a table take?
<!-- bite: 9eb4a21a-926b-4e18-bbdb-0e1a9d4302e1 -->

**Put in the values:** usable bytes $= 8192 - 24 = \mathbf{8168}$. Each row costs $100 + 4 = \mathbf{104}$ bytes with its slot, so rows per page $= \lfloor 8168 / 104 \rfloor = \mathbf{78}$, with 56 bytes to spare on each page. Pages needed $= \lceil 10000 / 78 \rceil = \mathbf{129}$: 128 full pages hold 9,984 rows and the last 16 rows spill onto page 129. That is the size a sequential scan has to read.

![The pages-per-table calculation in a teaching model: 8,168 usable bytes per page, 104 bytes per row with its slot, 78 rows per page, and 129 pages for 10,000 rows.](images/db2-03-pages-per-table.svg)

## Worked example 3: a value too big for one page
<!-- bite: 2c989a86-357a-4520-b81a-67b420288ad3 -->

**Formula.** Overflow pages needed $= \lceil \text{value bytes} / \text{bytes held per overflow page} \rceil$.

**Knowns:** a teaching model for the out-of-line storage described above: a 20,000-byte value, and overflow pages each holding at most 7,900 bytes of it, with the main page row holding a pointer to the chain.

**Want:** overflow pages needed and the size in each $= ?$

## Worked example 3 continued: a value too big for one page
<!-- bite: ab34374f-8057-4c8c-a1dd-cb9a7a7b5149 -->

**Put in the values:** $\lceil 20000 / 7900 \rceil = \mathbf{3}$ overflow pages. The first two hold 7,900 bytes each, leaving $20000 - 2 \times 7900 = \mathbf{4200}$ bytes for the third. Reading that one column value now costs the main page plus three overflow pages, which is why selecting a huge text column you do not need is never free — the row in "What real tuples add" above is the thing this arithmetic describes.

![A 20,000-byte value split across three overflow pages in a teaching model: 7,900 bytes, then 7,900 bytes, then the final 4,200 bytes.](images/db2-03-overflow.svg)

## Lab — build the page before building the database
<!-- bite: 0943992a-a9f2-4da5-a23e-5312778aabde -->

**Runnable example:** save this block as `page_lab.py` in a scratch directory and run `python3 page_lab.py`. It uses only memory; it does not read or modify a database.

This is deliberately a model: header and slot bytes are reserved in the capacity calculation, but their actual values live in Python attributes. It is **not a serialised database page**. Dumping `data` to a file would lose the metadata needed to read it back.

```python
class SlottedPage:
    HEADER_SIZE = 8
    SLOT_SIZE = 4

    def __init__(self, size=64):
        if size < self.HEADER_SIZE:
            raise ValueError("page is smaller than its header")
        self.data = bytearray(size)
        self.slots = []
        self.free_end = size

    @property
    def free_start(self):
        return self.HEADER_SIZE + self.SLOT_SIZE * len(self.slots)

    @property
    def free_bytes(self):
        return self.free_end - self.free_start

    def insert(self, payload):
        if not isinstance(payload, bytes) or not payload:
            raise ValueError("payload must be non-empty bytes")
        needed = self.SLOT_SIZE + len(payload)
        if needed > self.free_bytes:
            raise ValueError("page full: need a slot as well as record bytes")

        offset = self.free_end - len(payload)
        self.data[offset:self.free_end] = payload
        self.slots.append((offset, len(payload)))
        self.free_end = offset
        return len(self.slots) - 1

    def read(self, slot_id):
        if not 0 <= slot_id < len(self.slots):
            raise KeyError(slot_id)
        entry = self.slots[slot_id]
        if entry is None:
            raise KeyError(slot_id)
        offset, length = entry
        return bytes(self.data[offset:offset + length])

    def delete(self, slot_id):
        self.read(slot_id)  # Validate before changing the directory.
        self.slots[slot_id] = None


if __name__ == "__main__":
    page = SlottedPage()
    alice = page.insert(b"Alice")
    bob = page.insert(b"Bob")
    assert (alice, bob) == (0, 1)
    assert page.slots == [(59, 5), (56, 3)]
    assert page.free_bytes == 40
    assert page.read(bob) == b"Bob"

    page.delete(alice)
    assert page.free_bytes == 40
    assert page.read(bob) == b"Bob"
    print("page_lab: insert, read and delete checks passed")
```

Expected output:

```text
page_lab: insert, read and delete checks passed
```

## Lab: connecting the implementation to the picture
<!-- bite: 5d9e3b88-8241-4d26-a32c-8f4c1c9efd42 -->

### Connect the implementation to the picture

- `free_start` is derived from the number of slots, including deleted ones. This model never reuses or renumbers a slot.
- `free_end` is the left edge of the record region. Insertion subtracts the payload length to grow that region leftwards.
- The capacity check happens **before mutation**. A failed insertion must leave existing records readable and boundaries unchanged.
- `read` follows the slot entry. It does not assume that records are stored in slot order.
- `delete` removes the reference, not the bytes. It creates a hole but does not move the free-space boundary. Deleting is not secure erasure.

## Lab: the model's invariants
<!-- bite: 89b0a200-b64d-4ff3-a57f-40720e2ac588 -->

The model's invariants—facts that every operation must preserve—are:

```text
HEADER_SIZE <= free_start <= free_end <= len(data)
Every live slot points to its own valid, non-overlapping record range.
A surviving record keeps its slot ID even if its bytes move.
```

## Lab: guided change — observe fragmentation
<!-- bite: 5dc2fe20-f3cd-4647-bcfc-84fc2e0b7353 -->

### Guided change: observe fragmentation

Add a third record, `b"Cara"`, after deleting Alice but before compaction. Predict its slot, byte offset, and remaining contiguous space before running your change.

You should obtain slot 2 at offset 52 and 32 contiguous free bytes. Alice's five-byte hole is still unusable by this simple insertion routine. Sketch the page to explain where the other unused bytes are.

## Lab: independent implementation: `compact()`
<!-- bite: b1f28cb6-3ae1-4b70-8d92-a18fe516f19e -->

### Independent implementation: `compact()`

Close the worked implementation after studying it. First reconstruct `insert` and `read` from the diagram. Then reopen your own file and add a `compact(self)` method using this contract:

- Keep every live record's bytes and slot ID unchanged.
- Keep deleted entries as `None`; do not shorten or reorder the slot directory.
- Pack live records against the end of the page and update their slot offsets.
- Set `free_end` so all reclaimed payload space is in the central free region.
- Leave `free_start` unchanged. Compacting twice must preserve records and free-space size.
- Empty pages and pages whose records have all been deleted must work.

Packing order is your choice. Aim for a clear implementation using temporary storage, not in-place byte juggling. This lab has no concurrency, transactions, automatic compaction, slot reuse, or durability; do not add them yet.

## Lab: checking `compact()` with `test_page_lab.py`
<!-- bite: 712cb05d-62c8-4f41-936a-98b24ef8e9fd -->

**Exercise checks:** save this separate block as `test_page_lab.py` alongside your implementation, then run `python3 test_page_lab.py`. It requires your new method; the worked example alone is not expected to pass it.

```python
from page_lab import SlottedPage


def expect_error(error, action):
    try:
        action()
    except error:
        return
    raise AssertionError(f"expected {error.__name__}")


def check_layout(page):
    assert page.HEADER_SIZE <= page.free_start <= page.free_end <= len(page.data)
    occupied = set()
    for entry in page.slots:
        if entry is None:
            continue
        offset, length = entry
        assert page.free_end <= offset < offset + length <= len(page.data)
        positions = set(range(offset, offset + length))
        assert not occupied.intersection(positions)
        occupied.update(positions)
    assert len(occupied) == len(page.data) - page.free_end


page = SlottedPage()
alice = page.insert(b"Alice")
bob = page.insert(b"Bob")
page.delete(alice)
page.compact()
assert page.slots[alice] is None
assert page.read(bob) == b"Bob"
assert page.free_start == 16
assert page.free_end == 61
assert page.free_bytes == 45
expect_error(KeyError, lambda: page.read(alice))
expect_error(KeyError, lambda: page.read(-1))
expect_error(KeyError, lambda: page.read(99))
check_layout(page)

before = (bytes(page.data), list(page.slots), page.free_end)
expect_error(ValueError, lambda: page.insert(b"x" * 42))
assert (bytes(page.data), page.slots, page.free_end) == before

large = page.insert(b"x" * 41)
assert large == 2
assert page.free_bytes == 0
assert page.read(bob) == b"Bob"
assert page.read(large) == b"x" * 41
page.compact()
assert page.free_bytes == 0
assert page.read(bob) == b"Bob"
assert page.read(large) == b"x" * 41
check_layout(page)

for slot_id in (bob, large):
    page.delete(slot_id)
page.compact()
assert page.slots == [None, None, None]
assert page.free_end == 64
assert page.free_bytes == 44  # The three directory entries still occupy space.
check_layout(page)

empty = SlottedPage()
empty.compact()
assert empty.free_bytes == 56
check_layout(empty)

mixed = SlottedPage(96)
ids = [mixed.insert(value) for value in (b"a", b"bravo", b"cc", b"delta")]
mixed.delete(ids[1])
for _ in range(2):
    mixed.compact()
    assert [mixed.read(ids[i]) for i in (0, 2, 3)] == [b"a", b"cc", b"delta"]
    assert mixed.slots[ids[1]] is None
    assert mixed.free_bytes == 64  # 96 - header 8 - slots 16 - live bytes 8.
    check_layout(mixed)

print("test_page_lab: compaction checks passed")
```

Expected output after a correct implementation: `test_page_lab: compaction checks passed`.

## Lab: hints for `compact()`
<!-- bite: 5a25bd78-f849-4795-9a74-e2f8905be8cb -->

### Hints — only after an attempt

1. Collect `(slot_id, payload)` for every live entry **before** moving any bytes. Otherwise an early write could overwrite a record you have not copied yet.
2. Start a new write boundary at `len(self.data)`. For each saved payload, subtract its length, write it there, and replace that slot's offset/length pair.
3. Do not rebuild the directory with only live entries: that would silently change slot IDs.
4. If the all-deleted test reports 56 free bytes, you probably removed the directory entries. Only the fresh empty page has 56; the page with three deleted entries has 44.

**Done when:** the checks pass, you can trace a new insertion/deletion/compaction sequence on paper, and you can explain why stable slot IDs require updating directory entries rather than callers. Add your own test with adjacent deletions and a rejected insertion before calling the lab complete.

## The buffer pool
<!-- bite: 67db0ba9-613a-43c1-bcec-3bd286616fc6 -->

The page lab manipulates one in-memory page. A real database must decide which of many pages to keep in memory. Its **buffer pool** is a cache of database pages.

![The buffer pool decision for page 17: if the page is already in a memory frame it is used from cache, and if not, a frame is found and page 17 is loaded.](images/db2-03-buffer-pool.svg)


## Cache hits, misses, pinned and dirty pages
<!-- bite: 187a1189-5e7f-4817-8b0f-d71dd25a1f73 -->

A cache hit avoids fetching the page from the underlying file. A miss may be served from the operating system's cache rather than the physical device; “buffer miss” does not automatically mean “disk read”.

| Property | Meaning                                               | Consequence                                        |
| -------- | ----------------------------------------------------- | -------------------------------------------------- |
| Pinned   | An operation is currently using this frame            | It cannot be evicted while pinned                  |
| Dirty    | The page has changes not yet written to its data file | It needs a write before its frame can be reused    |
| Clean    | No outstanding changes relative to the data file      | An unpinned frame can be reused without writing it |

Pinning and dirtiness are separate properties: a page can be both pinned and dirty.


## Evicting pages and sizing the pool
<!-- bite: 4a06213d-f5dc-4f74-900e-22af6ae4cd22 -->

Eviction policies vary. PostgreSQL uses a clock-sweep-style policy with usage counts rather than maintaining a perfect least-recently-used ordering on every access. Large sequential scans can use a limited ring of buffers to reduce displacement of frequently reused pages.

A dirty page is also part of the crash-recovery story. In a write-ahead logging system, the relevant **WAL** (write-ahead log: recovery information about changes) must be made durable before the changed data page is written. The page itself is not the whole transaction. Continue with [[databases/10-durability-and-recovery|durability and recovery]] for the ordering rules.


## Sizing the pool from measurements
<!-- bite: 2c298336-ca91-48e2-9fb7-957ef6810df3 -->

For PostgreSQL on a dedicated server, roughly 25% of RAM is a common starting point for `shared_buffers`, not a universal optimum. PostgreSQL also relies on the OS cache. Dedicated InnoDB deployments often allocate a larger share to their buffer pool; whether data-file I/O bypasses the OS cache depends on configuration and platform, not just the engine name.

Leave room for connections, query workspaces, the OS, and other processes. Inspect cache statistics **alongside** query latency, physical reads, memory pressure, and workload shape. A high hit ratio can coexist with bad performance; a scan-heavy workload need not achieve an arbitrary 99% target.

## Row vs column storage
<!-- bite: 9759efb2-5af3-47a4-b8d6-197e3ac95caa -->

A slotted page explains how to fit records. There is a separate question: should neighbouring bytes belong to the same **row** or the same **column**?

```text
Rows:                         Columns:
(1, Alice, 30)                id:   [1, 2, 3]
(2, Bob,   25)                name: [Alice, Bob, Cara]
(3, Cara,  41)                age:  [30, 25, 41]
```


## Fetching one row or averaging a column
<!-- bite: a378ef42-4ee5-4413-8b7f-83457187e695 -->

- Fetch a whole customer by ID: a row-oriented layout keeps that customer's fields together. The lookup can still require index and table-page reads; “one row” does not mean “one I/O”.
- Average ages across millions of customers: a column-oriented layout can read the age values without also scanning every name and address.

This is why row storage often suits **OLTP** (many small operational reads/writes), while column storage often suits **OLAP** (large analytical scans). Indexes, compression, caching, and selectivity still matter; the labels alone do not determine the faster plan.


## How columns compress
<!-- bite: 4547d2a5-f998-4455-aeab-20b29381f1ca -->

Columns often compress well because adjacent values share a type and may repeat:

| Encoding    | Small example                                               | What it saves                    |
| ----------- | ----------------------------------------------------------- | -------------------------------- |
| Run-length  | `active, active, active` → `(active, 3)`                    | Repeated consecutive values      |
| Dictionary  | `London, Leeds, London` → codes `0, 1, 0` plus a dictionary | Repeated long values             |
| Delta       | `1000, 1002, 1003` → base `1000`, differences `2, 1`        | Small changes between neighbours |
| Bit-packing | Integers from 0 to 1000 fit in 10 bits                      | Unused high-order bits           |

Columnar engines can also process batches rather than one row at a time. This **vectorised execution** can reduce per-row overhead and sometimes use [[computer-architecture/03-instruction-sets|SIMD instructions]]. Systems such as DuckDB and ClickHouse combine these techniques; do not assume a fixed speedup without measuring your query.

Hybrid analytical formats such as Parquet and ORC partition data into row groups or stripes and then store columns within those groups. This balances column-wise access with manageable chunks. It is related to the partition-attributes-across layout idea, rather than literally the small slotted page from our lab.

## Worked example 4: bytes read, row against column
<!-- bite: f8bbc331-6a32-44a8-bc9c-32928db51268 -->

**Formula.** Bytes read $= \text{rows} \times \text{values read per row} \times \text{bytes per value}$.

**Knowns:** a teaching count: 1,000,000 rows, 20 columns per row, 8 bytes per value, and a query that needs 2 of the columns. A row store reads every value in the row; a column store reads only the 2 needed columns.

**Want:** bytes read by each layout $= ?$

## Worked example 4 continued: bytes read, row against column
<!-- bite: 988213f2-a25a-4823-b234-67169a0c79a0 -->

**Put in the values:** the row store reads $1000000 \times 20 \times 8 = \mathbf{160000000}$ bytes, which is 160 MB here (counting a megabyte as 1,000,000 bytes for this comparison). The column store reads $1000000 \times 2 \times 8 = \mathbf{16000000}$ bytes, or 16 MB. Same answer, a tenth of the reading — and real column formats then compress those values further, as the table above shows.

![Bytes read for two columns from 1,000,000 rows: a row store reading all 20 columns reads 160 MB, while a column store reading 2 columns reads 16 MB.](images/db2-03-column-bytes.svg)

## Table organisation
<!-- bite: 696ca289-2c28-424b-8b10-904e86062eac -->

Once rows occupy many pages, an engine needs a policy for placing them.

| Question               | Heap-organised table                                     | Clustered / index-organised table                                       |
| ---------------------- | -------------------------------------------------------- | ----------------------------------------------------------------------- |
| Where do rows go?      | A page with available space, with no key-order guarantee | Into the leaves of the clustering B-tree                                |
| Primary-key lookup     | Often index lookup followed by heap access               | Tree traversal reaches the row in a leaf                                |
| Primary-key range scan | May visit scattered heap pages                           | Rows are nearby in key order, though not necessarily contiguous on disk |
| Secondary index        | Often refers to a physical row location                  | In InnoDB, stores the primary key for a subsequent clustered lookup     |

PostgreSQL's standard table storage is heap-organised; `CLUSTER` can rewrite a table in index order but does not maintain that order after later writes. InnoDB organises rows by a clustered index, normally the primary key. SQL Server and Oracle also offer heap and clustered/index-organised choices with their own details.

A random primary key in InnoDB distributes inserts across the clustered tree and can increase page splits and cache churn. Time-ordered keys, including suitably stored UUIDv7 values, can improve locality. They are not a universal free win: increasing keys may concentrate concurrent inserts on a hot region, and random keys still affect PostgreSQL's **indexes**, even though they do not determine heap placement.


## Fill factor and key choice
<!-- bite: 10c58e0d-256f-4b30-ace5-1a4a17f19281 -->

**Fill factor** is a configurable amount of packing in some structures. Leaving room on PostgreSQL heap pages can help eligible updates create a new row version on the same page; it also makes the table larger. Choose it from observed update patterns, not a blanket “lower is better” rule. Index fill-factor settings have related but distinct purposes.

## Free space and fragmentation
<!-- bite: 991323b2-f980-4507-b967-f9647b3b4371 -->

The lab already showed the central idea: deleting a record does not shrink its page. Deleting rows usually does not immediately shrink the database file either.

In PostgreSQL, old row versions can be reclaimed once no transaction needs them. `VACUUM` makes that space reusable, and the free space map helps locate pages with room. Ordinary vacuum can sometimes return wholly empty pages at the file's end; it generally does not compact all partially occupied pages into a smaller file.

`VACUUM FULL` rewrites a table and needs an exclusive lock. Rewriting/repacking tools have their own space, locking, and operational requirements; “online” does not mean risk-free or lock-free. Do not run maintenance experiments against a live database for this lesson.

Fragmentation and **bloat** mean extra space and potentially more reads for the same useful data. MVCC's old versions are one cause, not a phenomenon unique to PostgreSQL. Read [[databases/09-mvcc-and-concurrency-control/index|MVCC]] before interpreting dead-tuple counts as a command to rebuild everything.

## Common pitfalls
<!-- bite: ea3bc24a-c061-41de-9c39-c6d7b2206e44 -->

1. **Forgetting the slot.** A record fits only when its bytes plus its slot fit in the contiguous free space, as worked example 1 shows; ignoring the slot accepts a record that does not fit.
2. **Reading deleted space as free.** Deleting a row leaves a hole; the space is reusable only after compaction or vacuum makes it contiguous again.
3. **Renumbering slots during compaction.** Callers hold slot numbers, so compaction updates the offset inside the slot and keeps the number.
4. **Treating a buffer miss as a disk read.** A miss may still be served from the operating system's cache.
5. **Selecting every large column by habit.** A value stored out of line costs extra page reads, as worked example 3 counts.
6. **Lowering the fill factor on a guess.** Leaving room helps some update patterns and wastes space on others; choose it from observed updates.

## Limits: the teaching page is a model
<!-- bite: 401af201-6bd1-4965-ad1b-ba2a1a3e72ed -->

- **Header and slot sizes are the lab's.** Real engines use different sizes, checksums and visibility fields; the arithmetic method is what carries over.
- **The lab has no concurrency or durability.** Nothing in it locks, logs or survives a crash; later lessons add those.
- **Page sizes quoted here are defaults, not laws.** PostgreSQL, InnoDB and SQLite differ, and all three can be configured.
- **A model's numbers are labelled where they are invented.** The 8,192-byte page with a 24-byte header in the worked examples is a counting exercise, not a claim about your database.

## Check your understanding
<!-- bite: 4fa06fe9-8332-47ea-ac4b-0914cad4a24d -->

Attempt these without the note, then compare your reasoning with the answers.

1. <!-- q: mcq id="291102fb" -->
   A 128-byte teaching page has an 8-byte header and three 4-byte slots. Its live records total 90 bytes, with no holes. Can a 15-byte record fit in a new slot?

   - [ ] Yes, because 18 bytes are free and the record is 15
   - [x] No, because it needs 19 bytes (15 for the record and 4 for its slot) and only 18 are free
   - [ ] Yes, after compaction
   - [ ] No, because pages can only hold three records

   <details><summary>Answer</summary>

   No. Free space is 128 − 8 − 12 − 90 = 18 bytes. The new record needs 15 + 4 = 19, because it needs a slot as well. Ignoring the slot would accept a record that doesn't fit.

   </details>

2. <!-- q: exact id="961e272b" answer="22" -->
   A 256-byte page has a 16-byte header and five 4-byte slots. Its live records total 198 bytes, with no holes. How many bytes are free?

   <details><summary>Answer</summary>

   22. 256 − 16 − (5 × 4) − 198 = 256 − 16 − 20 − 198. A new record could then be at most 18 bytes, leaving 4 for its slot.

   </details>

3. <!-- q: open id="543eab19" -->
   After compaction, why must slot 1 remain slot 1 even if slot 0 was deleted?

   <details><summary>Answer</summary>

   Callers hold slot IDs. Renumbering slots would make those references point to another record or to an invalid entry. Change the byte offset inside the slot instead.

   </details>

4. <!-- q: open id="a1149d68" -->
   Why is a dirty page not necessarily eligible for eviction? Why is a clean page not necessarily eligible either?

   <details><summary>Answer</summary>

   A dirty page needs its changes safely written before the frame is reused, and it may also be pinned. A clean page may be pinned too. "Clean" describes its write state, not whether another operation is using it.

   </details>

5. <!-- q: open id="ef7954d6" -->
   Your analytical query reads one numeric column from a wide table. What can column storage save, and what would you measure before claiming it is faster?

   <details><summary>Answer</summary>

   It can avoid reading unrelated fields and can use compression and batched execution. Compare equivalent query results, and inspect bytes read, cache conditions, query plans and timings on representative data. Don't claim a speed-up multiplier that holds for every engine.

   </details>

## Check your understanding: worked problems
<!-- bite: 532984b7-1435-4241-a884-4f82e88ad4d3 -->

Work each one out on paper first, then open the answer. Fresh page sizes, same arithmetic as the worked examples.

1. <!-- q: exact id="32cf569b" answer="72" -->
   A 512-byte page has a 24-byte header and four 4-byte slots. Its live records total 400 bytes, with no holes. How many bytes are free?

   <details><summary>Answer</summary>

   72. $512 - 24 - (4 \times 4) - 400 = 512 - 24 - 16 - 400 = \mathbf{72}$ bytes. A new record could then be at most 68 bytes, leaving 4 for its slot — worked example 1's fit test with fresh sizes.

   </details>

2. <!-- q: exact id="2e93ba5a" answer="80" -->
   A teaching page holds 4,096 bytes with a 16-byte header. Each row takes 60 bytes and each slot 4 bytes, and the table has 5,000 rows. How many pages does the table take?

   <details><summary>Answer</summary>

   80 pages. Usable bytes are 4096 − 16 = 4080; each row costs 64 bytes with its slot, so a page holds $\lfloor 4080 / 64 \rfloor = 63$ rows. Pages needed $= \lceil 5000 / 63 \rceil = \mathbf{80}$ (79 pages hold 4,977 rows) — worked example 2's method.

   </details>

3. <!-- q: exact id="9bc3a293" answer="3" -->
   A 15,000-byte value is stored out of line in a teaching model where each overflow page holds at most 7,000 bytes of it. How many overflow pages does it need?

   <details><summary>Answer</summary>

   3. $\lceil 15000 / 7000 \rceil = \mathbf{3}$: two full pages hold 14,000 bytes and the last 1,000 bytes go on the third — worked example 3 with fresh sizes.

   </details>

4. <!-- q: exact id="29071f2c" answer="800000" accept="800,000" -->
   A table has 200,000 rows and 10 columns, each value taking 4 bytes. A query needs 1 column. In a column store, how many bytes does it read for that column?

   <details><summary>Answer</summary>

   800,000 bytes. $200000 \times 1 \times 4 = \mathbf{800000}$, against $200000 \times 10 \times 4 = 8000000$ bytes read by a row store that must read whole rows — worked example 4.

   </details>

## What to actually do
<!-- bite: 8c7d2271-fbab-4553-a674-4e460f35d721 -->

- Choose types that represent the required range and semantics; smaller correct records can improve density. Do not undersize a field just to save bytes.
- Request only the columns you need, especially when values are large or stored out of line.
- Treat key choice, buffer sizing, and fill factor as workload-specific decisions.
- Start by observing. PostgreSQL's `pg_stat_user_tables` and the `pgstattuple` extension can help investigate space use, but some inspection operations themselves cost work.
- Consider a columnar engine for analytical scans, rather than assuming more indexes on an operational database are always the answer.


## Before moving on
<!-- bite: 7fb16fb6-9fe6-4597-aaf3-5c072fbbe2fd -->

**Next:** [[databases/04-b-trees-and-indexes/index|B-Trees and Indexes]] uses pages to find records without scanning everything. Later, [[databases/13-practice-exercises|practice exercises]] 1–5 connect page and index reasoning to actual query plans; exercise 5 asks you to identify a heap/table fetch that an index can avoid. Use a disposable local database for those experiments.

For a larger implementation, [[build-your-own-shit/06-your-own-database|build your own database]] extends beyond this in-memory model into files, indexes, and recovery. Passing the lab proves your teaching model behaves as specified, not that you have implemented a production storage engine.

## Related
<!-- bite: 46c5d730-a4f5-40bf-a97d-4169df1bbaf6 -->

- Previous: [[databases/02-the-relational-model|02 — The Relational Model]] — the tables whose rows these pages store.
- [[databases/04-b-trees-and-indexes/index|B-Trees and Indexes]] — the structure built on these pages
- [[databases/05-lsm-trees|LSM Trees]] — the write-optimised alternative
- [[computer-architecture/09-the-memory-hierarchy|The Memory Hierarchy]] — the same argument, one level down
- [[databases/index|Databases map]]

## Further reading
<!-- bite: 1a0918b1-a477-4d10-ab35-b1fa42c2a2f8 -->

- [PostgreSQL: Database Page Layout](https://www.postgresql.org/docs/current/storage-page-layout.html) — actual page headers, item identifiers, and tuple layout
- [PostgreSQL: TOAST](https://www.postgresql.org/docs/current/storage-toast.html) — storage of large attribute values
- [PostgreSQL: Routine Vacuuming](https://www.postgresql.org/docs/current/routine-vacuuming.html) — reuse versus returning space to the operating system

These describe a real engine. The 64-byte Python page above is a deliberately smaller teaching format.

## About this lesson
<!-- bite: dd754364-6544-4679-a4ac-0b228eae4648 -->

**Level:** Intermediate → Advanced. **Covers:** How a database fits variable-sized rows into fixed-sized pages, finds them again after they move, and keeps useful pages in memory. `[reference]`.
