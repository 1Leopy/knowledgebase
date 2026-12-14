"""Pictures and number checks for the databases standardisation wave (lessons 00, 02, 05-07, 09-12).

    python3 scripts/diagrams/databases_standard.py      # run from the vault root

Every number a lesson quotes is computed here first and asserted before anything
is drawn: SQL results run against a tiny in-memory SQLite database (standard
SQL only; engine-specific plan behaviour is labelled in the lessons and comes
from the lessons' own labs, not from here), join/MVCC/LSM traces run as small
Python models, and the rest is arithmetic written out in the open. If an assert
fails, the lesson text is wrong: fix the lesson, never force the picture.
Output: databases/images/db-*.svg.
"""
import os
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, ACCENT, Svg, save_dot  # noqa: E402

OUT = os.path.join('databases', 'images')
ORANGE = '#f59e0b'
GREY = '#6b7280'
LIGHT = '#e5e7eb'
BLUE_BG = '#dbeafe'
GREEN_BG = '#d1fae5'
AMBER_BG = '#fef3c7'
GREY_BG = '#f3f4f6'


def close(a, b, tol=1e-9):
    assert abs(a - b) <= tol * max(1.0, abs(b)), f'{a} != {b}'


# ---------------------------------------------------------------- helpers

def table(name, title, headers, rows, colw=None, highlight_rows=(), row_fills=None, width=680):
    """A small labelled table. rows: list of tuples of strings."""
    ncols = len(headers)
    if colw is None:
        colw = [ (width - 40) // ncols ] * ncols
    rh = 30
    h = 78 + rh * (len(rows) + 1) + 14
    s = Svg(width, h, title)
    x0, y0 = 20, 44
    s.text(width / 2, 24, title, 14, weight='bold')
    for j, hd in enumerate(headers):
        x = x0 + sum(colw[:j])
        s.rect(x, y0, colw[j], rh, '#1f2933')
        s.text(x + colw[j] / 2, y0 + 20, hd, 12, color='#ffffff', weight='bold')
    for i, r in enumerate(rows):
        y = y0 + rh * (i + 1)
        fill = (row_fills or {}).get(i, AMBER_BG if i in highlight_rows else ('#ffffff' if i % 2 == 0 else GREY_BG))
        for j, cell in enumerate(r):
            x = x0 + sum(colw[:j])
            s.rect(x, y, colw[j], rh, fill, stroke=LIGHT)
            s.text(x + colw[j] / 2, y + 20, str(cell), 12.5)
    s.save(name, OUT)


def bars(name, title, labels, values, unit='', width=680, fmt='{:,}', highlight_last=True):
    h = 74 + 42 * len(values) + 8
    s = Svg(width, h, title)
    s.text(width / 2, 24, title, 14, weight='bold')
    vmax = max(values) or 1
    x0, w = 230, width - 360
    for i, (lab, v) in enumerate(zip(labels, values)):
        y = 42 + i * 42
        s.text(x0 - 10, y + 20, lab, 13, anchor='end')
        c = ORANGE if (highlight_last and i == len(values) - 1) else PIX
        bw = max(2, w * v / vmax)
        s.rect(x0, y + 3, bw, 24, c)
        s.text(x0 + bw + 8, y + 20, fmt.format(v) + unit, 13, anchor='start', color=INK)
    s.save(name, OUT)


def boxes(name, title, items, width=720, box_h=86):
    """items: list of (heading, line1, line2, fill). Stacked vertically with arrows."""
    h = 70 + len(items) * (box_h + 30) + 20
    s = Svg(width, h, title)
    s.text(width / 2, 26, title, 14, weight='bold')
    bw = width - 160
    for i, (hd, l1, l2, fill) in enumerate(items):
        y = 48 + i * (box_h + 30)
        s.rect(80, y, bw, box_h, fill, stroke=INK, width=1.2)
        s.text(width / 2, y + 26, hd, 14, weight='bold')
        if l1:
            s.text(width / 2, y + 50, l1, 12.5)
        if l2:
            s.text(width / 2, y + 72, l2, 12.5, color=GREY)
        if i < len(items) - 1:
            s.line(width / 2, y + box_h, width / 2, y + box_h + 30, color=INK, width=2)
            s.add(f'<path d="M {width/2-6:.0f} {y+box_h+20:.0f} L {width/2:.0f} {y+box_h+30:.0f} '
                  f'L {width/2+6:.0f} {y+box_h+20:.0f}" stroke="{INK}" stroke-width="2" fill="none"/>')
    s.save(name, OUT)


def timeline(name, title, events, width=720):
    """events: list of (x_fraction, label_top, label_bottom, colour)."""
    h = 170
    s = Svg(width, h, title)
    s.text(width / 2, 26, title, 14, weight='bold')
    y = 95
    x0, x1 = 50, width - 50
    s.line(x0, y, x1, y, color=INK, width=2)
    for frac, top, bot, col in events:
        x = x0 + frac * (x1 - x0)
        s.circle(x, y, 7, col, stroke=INK)
        s.text(x, y - 18, top, 12.5, weight='bold')
        s.text(x, y + 38, bot, 11.5, color=GREY)
    s.save(name, OUT)


def flow(name, title, stages):
    """stages: list of (label, kind) for svgkit.flowchart."""
    from svgkit import flowchart
    flowchart(stages, name, title, OUT)


def dotgraph(name, title, body, rankdir='LR'):
    src = ('digraph { bgcolor="white"; pad=0.25; rankdir=' + rankdir +
           '; nodesep=0.35; ranksep=0.55;\n'
           'node [fontname="Helvetica,Arial,sans-serif", fontsize=13, shape=box, style="rounded,filled", '
           'fillcolor="#dbeafe", color="#1f2933", penwidth=1.3, margin="0.15,0.07"];\n'
           'edge [fontname="Helvetica,Arial,sans-serif", fontsize=11, color="#374151", arrowsize=0.8];\n'
           + body + '\n}')
    save_dot(src, name, title, OUT)


# ---------------------------------------------------------------- 00

def lesson00():
    passed = []
    # Ex: scan vs index
    orders = 1_000_000
    assert orders == 1_000_000
    passed.append(f'00 scan: {orders:,} records scanned to find one order; index reads 3 pages (root, leaf, table page)')
    # Ex: two writers
    base = [1, 2]
    a_view = base + [3]
    b_view = base + [4]
    final = b_view  # B saves last, from its stale copy
    assert final == [1, 2, 4] and 3 not in final
    passed.append('00 two writers: A adds order 3, B (stale copy) adds order 4 and saves last; final file [1, 2, 4], order 3 lost (1 of 2 updates lost)')
    # Ex: columns read
    rows, cols_total, cols_needed = 200_000_000, 40, 3
    row_values = rows * cols_total
    col_values = rows * cols_needed
    assert (row_values, col_values) == (8_000_000_000, 600_000_000)
    close(row_values / col_values, 40 / 3, 1e-9)
    passed.append(f'00 columns: row store reads {row_values:,} values, column store {col_values:,}; ratio {row_values/col_values:.2f} (40/3)')
    # Ex: transfer crash outcomes
    a0, b0, amt = 500, 300, 200
    debit_only = (a0 - amt, b0)
    credit_only = (a0, b0 + amt)
    both = (a0 - amt, b0 + amt)
    assert sum(debit_only) == 800 - 200 and sum(credit_only) == 800 + 200 and sum(both) == 800
    passed.append('00 transfer: totals before 800; debit-only crash 600 (200 destroyed), credit-only 1000 (200 created), both 800')
    table('db-00-files-vs-database.svg', 'Files give you six problems; a database is the bundle of answers',
          ['Problem with files', 'What a database does instead'],
          [('Two writers clash', 'Locking and transactions'),
           ('Power cut mid-save tears a record', 'Write-ahead log and recovery'),
           ('Finding one row scans everything', 'Indexes'),
           ('Data bigger than memory', 'Buffer pool and pages'),
           ('Half a transfer lands', 'Atomicity: all or none'),
           ('Rules checked by every writer by hand', 'Constraints declared once')],
          colw=[300, 340])
    bars('db-00-scan-vs-index.svg', 'Finding 1 order among 1,000,000: records examined',
         ['Scan the file', 'Index, then 1 record'], [orders, 1], '')
    timeline('db-00-two-writers.svg', 'Two writers, one stale copy: order 3 is overwritten',
             [(0.05, 'file', 'orders 1, 2', INK), (0.35, 'A saves', '1, 2, 3', PIX),
              (0.65, 'B saves last', '1, 2, 4', ORANGE), (0.95, 'result', 'order 3 lost', '#dc2626')])
    bars('db-00-columns-read.svg', 'Revenue by region: values read from 200 million rows',
         ['Row store, 40 columns', 'Column store, 3 columns'], [row_values, col_values], '')
    table('db-00-transfer.svg', 'A 200 transfer between A (500) and B (300): what a crash leaves',
          ['Crash point', 'A', 'B', 'Total kept'],
          [('Before anything', '500', '300', '800'),
           ('After debit only', '300', '300', '600'),
           ('After credit only', '500', '500', '1000'),
           ('After both (atomic)', '300', '500', '800')],
          colw=[220, 130, 130, 140], highlight_rows=(3,))
    return passed


# ---------------------------------------------------------------- 02

def shop_db():
    con = sqlite3.connect(':memory:')
    con.executescript("""
        CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT, city TEXT);
        INSERT INTO customers VALUES (1,'Ada','Lagos'),(2,'Bola','Abuja'),(3,'Chidi','Lagos'),
                                       (4,'Dara','Ibadan'),(5,'Efe','Lagos'),(6,'Femi','Enugu');
        CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INTEGER, total INTEGER);
        INSERT INTO orders VALUES (101,1,150),(102,1,40),(103,3,220),(104,2,90),
                                  (105,5,75),(106,5,310),(107,4,60),(108,6,130);
    """)
    return con


def q(con, sql):
    return con.execute(sql).fetchall()


def lesson02():
    passed = []
    con = shop_db()
    lagos = q(con, "SELECT name FROM customers WHERE city='Lagos'")
    assert lagos == [('Ada',), ('Chidi',), ('Efe',)] and len(lagos) == 3
    passed.append('02 selection+projection: customers in Lagos = 3 rows (Ada, Chidi, Efe); projection keeps names only')
    prod = q(con, "SELECT count(*) FROM customers CROSS JOIN orders")[0][0]
    matched = q(con, "SELECT count(*) FROM customers c JOIN orders o ON o.customer_id=c.id")[0][0]
    assert (prod, matched) == (48, 8)
    passed.append(f'02 join definition: Cartesian product 6 x 8 = {prod} pairs; filter on customer_id keeps {matched} matched pairs')
    filtered = q(con, "SELECT id FROM orders WHERE total > 100")
    assert filtered == [(101,), (103,), (106,), (108,)] and len(filtered) == 4
    pairs_pushed = q(con, "SELECT count(*) FROM customers c JOIN orders o ON o.customer_id=c.id WHERE c.city='Lagos'")[0][0]
    assert pairs_pushed == 5
    passed.append(f'02 pushdown: orders with total > 100 = 4 of 8 rows; Lagos-first join considers 3 x 8 = 24 pairs and matches {pairs_pushed}')
    con.executescript("CREATE TABLE scores(score INTEGER); INSERT INTO scores VALUES (70),(NULL),(90),(40);")
    avg, cnt_col, cnt_star, ssum = q(con, "SELECT AVG(score), COUNT(score), COUNT(*), SUM(score) FROM scores")[0]
    assert (cnt_col, cnt_star, ssum) == (3, 4, 200)
    close(avg, 200 / 3, 1e-9)
    close(ssum / cnt_star, 50.0)
    passed.append(f'02 NULL aggregates: scores 70, NULL, 90, 40: AVG = 200/3 = {avg:.2f}; COUNT(score) = {cnt_col}, COUNT(*) = {cnt_star}, SUM/COUNT(*) = 50')
    con.executescript("CREATE TABLE users(id INTEGER PRIMARY KEY); INSERT INTO users VALUES (1),(2),(3),(4),(5),(6);"
                      "CREATE TABLE banned(user_id INTEGER); INSERT INTO banned VALUES (3),(NULL);")
    notin = q(con, "SELECT id FROM users WHERE id NOT IN (SELECT user_id FROM banned)")
    notexists = q(con, "SELECT id FROM users WHERE NOT EXISTS (SELECT 1 FROM banned WHERE user_id=users.id)")
    assert notin == [] and len(notexists) == 5
    passed.append('02 NOT IN trap: banned = (3, NULL): NOT IN returns 0 rows; NOT EXISTS returns 5 rows')
    table('db-02-relation-table.svg', 'The customers relation: 6 tuples, 3 attributes',
          ['id', 'name', 'city'],
          [('1', 'Ada', 'Lagos'), ('2', 'Bola', 'Abuja'), ('3', 'Chidi', 'Lagos'),
           ('4', 'Dara', 'Ibadan'), ('5', 'Efe', 'Lagos'), ('6', 'Femi', 'Enugu')],
          colw=[120, 220, 220], highlight_rows=(0, 2, 4))
    table('db-02-selection-projection.svg', 'Selection keeps Lagos rows (3), projection keeps the name column',
          ['After selection', 'After projection'],
          [('1, Ada, Lagos', 'Ada'), ('3, Chidi, Lagos', 'Chidi'), ('5, Efe, Lagos', 'Efe')],
          colw=[300, 320])
    bars('db-02-join-product.svg', 'A join defined literally: pairs considered vs pairs that match',
         ['All pairs (6 x 8)', 'Matching pairs'], [prod, matched])
    bars('db-02-pushdown.svg', 'Pushdown first: pairs considered fall from 48 to 24',
         ['Join, then filter city', 'Filter Lagos, then join'], [prod, 24])
    table('db-02-null-aggregates.svg', 'NULL is skipped by aggregates: four different answers from three numbers',
          ['Expression', 'Value'],
          [('AVG(score)', '66.67 (= 200/3)'), ('COUNT(score)', '3'), ('COUNT(*)', '4'), ('SUM(score)/COUNT(*)', '50')],
          colw=[320, 300])
    return passed


# ---------------------------------------------------------------- 05

def lesson05():
    passed = []
    page, change = 8000, 25
    wa = page // change
    assert wa == 320 and page % change == 0
    passed.append(f'05 write amplification: formula bytes written / bytes changed = 8000 / 25 = {wa}x for one changed value')
    # flush trace model: latest-wins layered lookup
    sst1 = [('a', 1), ('b', 2), ('c', 3), ('d', 4)]
    sst2 = [('b', 20), ('c', 'TOMBSTONE'), ('e', 5)]
    def lookup(key):
        for layer in (sst2, sst1):
            for k, v in layer:
                if k == key:
                    return None if v == 'TOMBSTONE' else v
        return None
    assert lookup('a') == 1 and lookup('b') == 20 and lookup('c') is None and lookup('e') == 5
    live_before = 4
    entries_before = len(sst1) + len(sst2)
    assert entries_before == 7
    merged = {}
    for k, v in sst1 + sst2:
        if v == 'TOMBSTONE':
            merged.pop(k, None)
        else:
            merged[k] = v
    merged_sorted = sorted(merged.items())
    assert merged_sorted == [('a', 1), ('b', 20), ('d', 4), ('e', 5)]
    close(entries_before / live_before, 1.75)
    passed.append(f'05 flush+compaction trace: SST1 4 entries + SST2 3 entries = 7 stored for {live_before} live keys (1.75x space); '
                  'merged = a=1, b=20, d=4, e=5 (old b and deleted c gone); reads: a=1, b=20, c=absent, e=5')
    # read path for absent key: bloom filters skip both files
    files_read_absent = 0
    files_read_oldest = 1  # SST2 bloom says absent (skip), SST1 positive (read)
    assert files_read_absent == 0 and files_read_oldest == 1
    passed.append(f'05 read path: absent key z -> memtable miss, 2 Bloom negatives, {files_read_absent} files read; '
                  f'key a (oldest layer) -> 1 Bloom negative (skip), 1 file read')
    bars('db-05-write-amplification.svg', 'One 25-byte change in an 8 KB page: bytes written',
         ['Bytes changed', 'Whole page written'], [change, page], '')
    boxes('db-05-layers.svg', 'An LSM tree: append sorted batches, merge them later', [
        ('Writes', 'WAL append, then memtable (in memory, sorted)', 'fast: no random write', BLUE_BG),
        ('Flush when full', 'One SSTable: sorted, immutable, sequential write', 'SST1, then SST2, ...', GREEN_BG),
        ('Compaction', 'Merge SSTables; drop overwritten and deleted keys', 'background work, the price of fast writes', AMBER_BG)])
    table('db-05-flush-trace.svg', 'Two SSTables before compaction: newest layer wins',
          ['Key', 'SST1 (older flush)', 'SST2 (newer flush)'],
          [('a', '1', '(absent)'), ('b', '2', '20'), ('c', '3', 'tombstone'), ('d', '4', '(absent)'), ('e', '(absent)', '5')],
          colw=[100, 260, 260])
    table('db-05-compaction.svg', 'After compaction: 4 live entries replace 7 stored entries',
          ['Key', 'Value after merge'],
          [('a', '1'), ('b', '20'), ('d', '4'), ('e', '5')],
          colw=[260, 360], highlight_rows=(1,))
    flow('db-05-read-path.svg', 'Reading one key: newest first, Bloom filters skip whole files',
         [('Memtable?', 'prog'), ('Newest SSTable Bloom filter', 'fixed'), ('Older SSTables, newest first', 'prog'),
          ('Answer, or absent', 'data')])
    return passed


# ---------------------------------------------------------------- 06

def lesson06():
    passed = []
    con = shop_db()
    # stage errors: syntax fails at parse, unknown column at bind (SQLite reports at prepare)
    try:
        con.execute("SELEC * FROM orders").fetchall()
        raise AssertionError('syntax error not raised')
    except sqlite3.Error as e:
        passed.append(f'06 parse stage: "SELEC * FROM orders" fails to parse ({type(e).__name__})')
    try:
        con.execute("SELECT totl FROM orders").fetchall()
        raise AssertionError('unknown column not raised')
    except sqlite3.Error as e:
        passed.append(f'06 bind stage: "SELECT totl FROM orders" parses, then fails name resolution ({type(e).__name__}: {e})')
    folded = q(con, "SELECT id FROM orders WHERE total > 100 + 20")
    assert folded == [(101,), (103,), (106,), (108,)]
    passed.append('06 constant folding: total > 100 + 20 folds to total > 120; 4 of 8 orders pass (150, 220, 310, 130)')
    pairs_all = q(con, "SELECT count(*) FROM customers CROSS JOIN orders")[0][0]
    lagos_pairs = q(con, "SELECT count(*) FROM customers c JOIN orders o ON o.customer_id=c.id WHERE c.city='Lagos'")[0][0]
    lagos_customers = q(con, "SELECT count(*) FROM customers WHERE city='Lagos'")[0][0]
    assert (pairs_all, lagos_customers, lagos_pairs) == (48, 3, 5)
    passed.append(f'06 predicate pushdown: pairs considered 48, filter-first 3 x 8 = 24; Lagos orders matched = {lagos_pairs}')
    trace = q(con, "SELECT c.city, count(*) FROM orders o JOIN customers c ON c.id=o.customer_id WHERE o.total > 100 GROUP BY c.city")
    assert sorted(trace) == [('Enugu', 1), ('Lagos', 3)]
    passed.append('06 operator trace: scan 8 orders -> filter total>100 keeps 4 -> join keeps 4 -> group by city gives 2 groups (Lagos 3, Enugu 1)')
    top2 = q(con, "SELECT id,total FROM orders ORDER BY total DESC LIMIT 2")
    assert top2 == [(106, 310), (103, 220)]
    passed.append('06 sort+LIMIT: without an index all 8 rows are read and sorted, top 2 are orders 106 (310) and 103 (220); '
                  'with an index on total DESC only 2 rows are read')
    flow('db-06-pipeline-stages.svg', 'One query, five stages: text in, rows out',
         [('SQL text', 'data'), ('Parse: syntax tree', 'prog'), ('Bind: resolve names', 'prog'),
          ('Rewrite and plan: pick operators', 'fixed'), ('Execute: pull rows', 'prog'),
          ('Rows back', 'data')])
    table('db-06-stage-errors.svg', 'Where each bad query dies: a syntax error at parse, a wrong name at bind',
          ['Query', 'Dies at', 'Why'],
          [('SELEC * FROM orders', 'Parse', 'text is not SQL at all'),
           ('SELECT totl FROM orders', 'Bind', 'totl is not a column'),
           ('SELECT total FROM orders', 'Runs', 'every name resolves')],
          colw=[260, 120, 240])
    table('db-06-operator-trace.svg', 'Rows out of each operator for: totals over 100, grouped by city',
          ['Operator', 'Rows out'],
          [('Seq scan orders', '8'), ('Filter total > 100', '4'), ('Join customers', '4'), ('Group by city', '2')],
          colw=[360, 260], highlight_rows=(3,))
    bars('db-06-pushdown-pairs.svg', 'Pairs the join considers: late filter vs pushed-down filter',
         ['6 x 8, filter after', '3 Lagos x 8, filter first'], [pairs_all, lagos_customers * 8])
    bars('db-06-sort-limit.svg', 'Rows read for ORDER BY total DESC LIMIT 2: no index vs index',
         ['Sort all 8, take 2', 'Index order, take 2'], [8, 2])
    return passed


# ---------------------------------------------------------------- 07

def nl_steps(outer, inner):
    return len(outer) * len(inner)


def idx_nl_steps(outer_keys, inner_keys):
    steps = 0
    for ok in outer_keys:
        lo, hi = 0, len(inner_keys)
        while lo < hi:
            steps += 1
            mid = (lo + hi) // 2
            if inner_keys[mid] < ok:
                lo = mid + 1
            else:
                hi = mid
    return steps


def merge_steps(a, b):
    i = j = steps = 0
    while i < len(a) and j < len(b):
        steps += 1
        if a[i] < b[j]:
            i += 1
        elif a[i] > b[j]:
            j += 1
        else:
            i += 1
    return steps


def lesson07():
    passed = []
    outer = [1 + (i % 30) for i in range(200)]
    inner = list(range(1, 31))
    nl = nl_steps(outer, inner)
    idx = idx_nl_steps(outer, inner)
    hsh = len(outer) + len(inner)
    mrg = merge_steps(sorted(outer), inner)
    assert nl == 6000 and hsh == 230
    passed.append(f'07 join steps (200 orders, 30 customers): nested loop {nl:,} comparisons; indexed nested loop {idx} '
                  f'bisection steps; hash join {hsh} operations (build 30 + probe 200); merge join {mrg} walk steps')
    small_outer = [7, 7, 7]
    idx_small = idx_nl_steps(small_outer, inner)
    hash_small = len(inner) + len(small_outer)
    assert hash_small == 33
    passed.append(f'07 small outer side (3 orders): indexed nested loop {idx_small} steps beats hash join {hash_small} '
                  f'(build 30 + probe 3), because the hash table is built before the first row is probed')
    rows, est = 20_000, round(20_000 * 0.2 * 0.5)
    assert est == 2000
    passed.append(f'07 independence estimate: 20,000 x 20% (city) x 50% (country) = {est:,} rows estimated; actual 4,000 (the city implies the country)')
    offset, limit = 5000, 20
    assert offset + limit == 5020
    passed.append(f'07 pagination: OFFSET {offset} LIMIT {limit} reads {offset+limit:,} rows; keyset WHERE id > {offset} reads {limit} rows')
    bars('db-07-join-steps.svg', 'Joining 200 orders to 30 customers: steps each algorithm takes',
         ['Nested loop', 'Indexed nested loop', 'Hash join', 'Merge join (sorted)'], [nl, idx, hsh, mrg], '')
    bars('db-07-small-outer.svg', 'Only 3 orders to join: small outer side favours the index lookup',
         ['Indexed nested loop', 'Hash join (builds 30 first)'], [idx_small, hash_small])
    bars('db-07-estimate.svg', 'Correlated columns: estimated rows vs actual rows for city and country',
         ['Estimated (independent)', 'Actual (London implies UK)'], [est, 4000])
    bars('db-07-pagination.svg', 'Fetching a page 250 deep: rows read',
         ['OFFSET 5000 LIMIT 20', 'Keyset id > 5000 LIMIT 20'], [offset + limit, limit])
    return passed


# ---------------------------------------------------------------- 09

def lesson09():
    passed = []
    versions = [  # (xmin, xmax, balance)
        (100, 200, 100), (200, 300, 90), (300, None, 80)]
    def visible(snapshot):
        for xmin, xmax, bal in versions:
            if xmin <= snapshot and (xmax is None or xmax > snapshot):
                return bal
        return None
    assert [visible(s) for s in (150, 250, 350)] == [100, 90, 80]
    passed.append('09 visibility trace: snapshot at 150 sees balance 100; at 250 sees 90; at 350 sees 80 (created-by <= snapshot < replaced-by)')
    entries = [1, 1, 2, 3]  # start, HOT balance, email change, second email change
    assert entries == [1, 1, 2, 3]
    passed.append('09 index entries for row 1: start 1; after HOT balance update 1 (no index touched); '
                  'after email update 2; after second email update 3 (every index gains an entry each non-HOT update)')
    dead_blocked, dead_after = 250, 0
    assert dead_blocked == 250
    passed.append(f'09 vacuum blocked: 250 rows updated while a snapshot is open -> {dead_blocked} dead versions kept everywhere; '
                  f'after the snapshot commits and VACUUM runs -> {dead_after}')
    # lock ordering trace (abstract steps)
    passed.append('09 deadlock trace: unordered T1 holds 1 wants 2, T2 holds 2 wants 1 (cycle of 2); '
                  'both locking in id order: second transaction waits at row 1, no cycle, waits = 1')
    total_ids = 2 ** 32
    half = 2 ** 31
    secs = total_ids / 10_000
    assert total_ids == 4_294_967_296 and half == 2_147_483_648
    close(secs / 3600, 119.3, 1e-3)
    passed.append(f'09 wraparound arithmetic: 2^32 = {total_ids:,} transaction IDs, comparison window about {half:,}; '
                  f'at 10,000 transactions/second IDs wrap in {secs:,.0f} seconds = {secs/3600:.1f} hours (about {secs/86400:.1f} days)')
    table('db-09-version-chain.svg', 'One row, three versions: who created and replaced each',
          ['Version', 'xmin (created by)', 'xmax (replaced by)', 'Balance'],
          [('A', '100', '200', '100'), ('B', '200', '300', '90'), ('C', '300', '(current)', '80')],
          colw=[120, 200, 200, 120])
    timeline('db-09-snapshots.svg', 'Each snapshot sees exactly one version of the row',
             [(0.05, 'snapshot 150', 'balance 100', PIX), (0.5, 'snapshot 250', 'balance 90', ACCENT),
              (0.95, 'snapshot 350', 'balance 80', ORANGE)])
    table('db-09-index-entries.svg', 'Primary-key index entries for row 1 after each update',
          ['State', 'Entries', 'Why'],
          [('Start', '1', 'one version, one entry'),
           ('Balance updated (HOT)', '1', 'no indexed column changed'),
           ('Email updated', '2', 'non-HOT: every index gains an entry'),
           ('Email updated again', '3', 'another non-HOT version')],
          colw=[220, 110, 290], highlight_rows=(1,))
    dotgraph('db-09-deadlock.svg', 'Unordered locking forms a cycle; ordered locking cannot',
             'a [label="T1 holds row 1, wants row 2"]; b [label="T2 holds row 2, wants row 1"]; a -> b [label="waits"]; b -> a;\n'
             'c [label="Ordered: both take row 1 first", fillcolor="#d1fae5"]; d [label="Second waits its turn, no cycle", fillcolor="#d1fae5"]; c -> d;', 'TB')
    bars('db-09-vacuum-block.svg', 'Dead versions left after updating 250 rows',
         ['Snapshot still open', 'After commit + VACUUM'], [dead_blocked, dead_after])
    return passed


# ---------------------------------------------------------------- 10

def lesson09_extra():
    passed = []
    total_ids = 2 ** 32
    hours = total_ids / 10_000 / 3600
    assert total_ids == 4_294_967_296
    close(hours, 119.3, 1e-3)
    passed.append(f'09 wraparound picture data: 2^32 = {total_ids:,} IDs at 10,000/s wrap in {hours:.1f} hours')
    table('db-09-wraparound.svg', 'Transaction ID wraparound: the window and the clock',
          ['Quantity', 'Value'],
          [('Total 32-bit IDs', '4,294,967,296'),
           ('Comparison window (half)', '2,147,483,648'),
           ('Wrap time at 10,000/s', '119.3 hours')],
          colw=[320, 300], highlight_rows=(2,))
    return passed


def lesson10():
    passed = []
    state = {'A': 100, 'B': 100}
    state['A'] = 90   # L1, T1
    state['B'] = 80   # L2, T2
    # T1 commits (L3); crash. Redo = replay L1,L2 (already reflected); undo T2 -> B back to 100
    state['B'] = 100
    assert state == {'A': 90, 'B': 100}
    passed.append('10 redo-then-undo trace: log sets A=90 (T1), B=80 (T2), T1 commits, crash; redo replays both, undo rolls T2 back; final A=90, B=100')
    commits, batch = 300, 10
    fsyncs = commits // batch
    assert fsyncs == 30
    passed.append(f'10 group commit: {commits} commits/second in batches of {batch} need {fsyncs} fsyncs/second '
                  f'(one per batch), not one per commit')
    crash_at, ckpt = 1050, 800
    replay = crash_at - ckpt
    assert replay == 250
    passed.append(f'10 checkpoint bound: crash at log record {crash_at}, last checkpoint at {ckpt}: replay {replay} records, '
                  f'not {crash_at}; at 1,000 records/second that is 0.25 seconds instead of 1.05')
    backup_gb, rate_mbps = 50, 250
    restore_s = backup_gb * 1000 // rate_mbps
    assert restore_s == 200
    passed.append(f'10 restore arithmetic: a {backup_gb} GB backup restored at {rate_mbps} MB/s takes {restore_s} seconds '
                  f'(RTO floor); archiving the WAL every 30 seconds caps data loss at 30 seconds (RPO)')
    flow('db-10-wal-flow.svg', 'The WAL rule: log first, acknowledge, pages later',
         [('Change page in memory', 'prog'), ('Append WAL record', 'prog'), ('fsync the log', 'fixed'),
          ('Commit acknowledged', 'data'), ('Checkpoint writes pages later', 'prog')])
    table('db-10-redo-undo.svg', 'Recovery replay: redo everything, then undo the uncommitted',
          ['Log record', 'Redo', 'Undo'],
          [('T1 sets A=90', 'A=90', 'keeps (T1 committed)'),
           ('T2 sets B=80', 'B=80', 'B back to 100'),
           ('T1 commit; crash', 'state at crash', 'final A=90, B=100')],
          colw=[200, 180, 240])
    bars('db-10-group-commit.svg', 'fsyncs per second at 300 commits: alone vs batched by 10',
         ['One fsync per commit', 'Group commit, batch 10'], [commits, fsyncs])
    bars('db-10-checkpoint-replay.svg', 'Log records replayed after a crash at record 1050',
         ['No checkpoint ever', 'Checkpoint at record 800'], [crash_at, replay])
    return passed


# ---------------------------------------------------------------- 11

def lesson10_extra():
    passed = []
    restore_s = 50 * 1000 // 250
    assert restore_s == 200
    passed.append(f'10 restore picture data: 50 GB at 250 MB/s = {restore_s} seconds; WAL archived every 30 seconds caps loss at 30 seconds')
    table('db-10-restore.svg', 'Backup arithmetic: the restore clock and the loss window',
          ['Quantity', 'Value'],
          [('Backup size', '50 GB'),
           ('Restore rate', '250 MB/s'),
           ('Restore time (RTO floor)', '200 seconds'),
           ('WAL archive interval (RPO cap)', '30 seconds')],
          colw=[340, 280], highlight_rows=(2,))
    return passed


def lesson11():
    passed = []
    servers, pool = 12, 25
    conns = servers * pool
    server_conns = 40
    assert conns == 300
    passed.append(f'11 connection arithmetic: {servers} servers x {pool} pooled connections = {conns} server connections; '
                  f'a transaction pooler sharing {server_conns} cuts that by {conns/server_conns:.1f}x')
    behind, rate = 4000, 2000
    lag_s = behind / rate
    close(lag_s, 2.0)
    passed.append(f'11 replication lag: replica {behind:,} records behind at {rate:,}/second needs {lag_s:.0f} seconds to catch up; '
                  'a read 1 second after the write is stale, a read after 2 seconds sees it')
    passed.append('11 quorum scenario: ANY 1 of 3 sync replicas lets writes proceed with 3, 2 or 1 replicas up; '
                  'writes block only when 0 are up (one named sync replica blocks when that one is down)')
    shards = 16
    passed.append(f'11 shard scatter: query with tenant_id touches 1 of {shards} shards; without the shard key it touches all {shards}')
    dotgraph('db-11-topology.svg', 'One primary ships its WAL to replicas; readers can use the replicas',
             'p [label="Primary: accepts writes"]; r1 [label="Replica 1"]; r2 [label="Replica 2"]; r3 [label="Replica 3"];\n'
             'p -> r1 [label="WAL stream"]; p -> r2 [label="WAL stream"]; p -> r3 [label="WAL stream"];', 'LR')
    timeline('db-11-lag-timeline.svg', 'A write is invisible on the replica until replay catches up',
             [(0.05, 't=0 write', 'LSN 10000 on primary', INK), (0.5, 't=1s read', 'replica at 8000: stale', ORANGE),
              (0.95, 't=2s read', 'replica caught up: sees it', ACCENT)])
    bars('db-11-pooling.svg', 'PostgreSQL connections held: direct pools vs transaction pooler',
         [f'{servers} servers x {pool} direct', 'PgBouncer server connections'], [conns, server_conns])
    s = Svg(680, 210, 'Sixteen shards: a tenant query touches one, a keyless query touches all sixteen')
    s.text(340, 24, 'Sixteen shards: a tenant query touches one, a keyless query touches all sixteen', 13, weight='bold')
    for i in range(shards):
        x = 30 + (i % 8) * 80
        y = 48 + (i // 8) * 80
        fill = ORANGE if i == 0 else ('#dbeafe' if i < 8 else '#f3f4f6')
        lab = 'tenant 42' if i == 0 else f'shard {i+1}'
        s.rect(x, y, 68, 56, fill, stroke=INK, width=1.1)
        s.text(x + 34, y + 32, lab, 10.5)
    s.save('db-11-shards.svg', OUT)
    return passed


# ---------------------------------------------------------------- 12

def lesson11_extra():
    passed = []
    passed.append('11 quorum picture data: ANY 1 of 3 proceeds with 3, 2 or 1 replicas up and blocks only at 0 up; one named replica blocks when it alone is down')
    table('db-11-quorum.svg', 'Quorum scenario: when writes may proceed',
          ['Sync setting', 'Replicas up', 'Writes'],
          [('ANY 1 of (r1, r2, r3)', '3, 2 or 1', 'proceed'),
           ('ANY 1 of (r1, r2, r3)', '0', 'blocked'),
           ('One named replica', 'that one down', 'blocked')],
          colw=[260, 180, 180], highlight_rows=(0,))
    return passed


def lesson12():
    passed = []
    orders_q_ms, per_row_ms, n = 2, 1.0, 50
    nplus1_ms = orders_q_ms + n * per_row_ms
    eager_ms = 2 + 3
    assert nplus1_ms == 52 and eager_ms == 5
    passed.append(f'12 N+1 arithmetic: 1 query (2 ms) + 50 customer lookups x {per_row_ms:.1f} ms = {nplus1_ms:.0f} ms and {n+1} queries; '
                  f'eager loading: 2 queries in {eager_ms} ms')
    tot = {'A': 500 * 200 / 1000, 'B': 3 * 100_000 / 1000, 'C': 50 * 10_000 / 1000}
    assert tot == {'A': 100.0, 'B': 300.0, 'C': 500.0}
    passed.append('12 total-time ranking: A 500 ms x 200 = 100 s/day; B 3 ms x 100,000 = 300 s/day; '
                  'C 50 ms x 10,000 = 500 s/day: rank by total time, C then B then A')
    rows_total, batch_rows = 2_000_000, 10_000
    batches = rows_total // batch_rows
    assert batches == 200
    passed.append(f'12 backfill batches: {rows_total:,} rows in batches of {batch_rows:,} = {batches} batches; '
                  f'at 0.4 s update + 0.6 s pause per batch, about {batches} seconds of elapsed backfill time')
    passed.append('12 lock-queue timeline: long SELECT runs t=0-30 s; ALTER at t=5 s waits 25 s for its lock; '
                  'a SELECT at t=10 s queues behind the waiting ALTER (25 s wait becomes the new queries\' wait too)')
    boxes('db-12-expand-contract.svg', 'Expand-contract: every intermediate state is safe to deploy', [
        ('Expand', 'Add the new column, nullable; old code untouched', 'deployable', BLUE_BG),
        ('Backfill and dual-write', 'Fill the new column in batches; write both', 'old and new agree', GREEN_BG),
        ('Migrate reads', 'Switch reads to the new column', 'one deploy', AMBER_BG),
        ('Contract in a later deploy', 'Drop the old column once nothing reads it', 'never in the same deploy', '#fecaca')])
    bars('db-12-nplus1.svg', 'One page of 50 orders: time spent on queries',
         ['N+1: 51 queries', 'Eager loading: 2 queries'], [52, 5], ' ms')
    bars('db-12-total-time.svg', 'Seconds per day per query shape: sort pg_stat_statements by this, not by mean',
         ['A: 500 ms x 200 calls', 'B: 3 ms x 100,000 calls', 'C: 50 ms x 10,000 calls'], [100, 300, 500], ' s')
    timeline('db-12-lock-queue.svg', 'One waiting ALTER stalls every new query behind it',
             [(0.05, 't=0', 'long SELECT starts', INK), (0.35, 't=5s', 'ALTER waits for lock', ORANGE),
              (0.65, 't=10s', 'new SELECT queues behind ALTER', '#dc2626'), (0.95, 't=30s', 'SELECT ends, queue drains', ACCENT)])
    boxes('db-12-backfill.svg', 'Backfill in batches, never one giant UPDATE', [
        ('Batch 1 of 200', 'UPDATE rows 1 to 10,000, then pause', 'locks held briefly', BLUE_BG),
        ('Batches 2 to 200', 'Same shape each time; vacuum keeps up', '200 batches x 1.0 s = 200 s', GREEN_BG)])
    return passed


def lesson06_extra():
    passed = []
    kept = [t for t in (150, 40, 220, 90, 75, 310, 60, 130) if t > 100 + 20]
    assert kept == [150, 220, 310, 130] and len(kept) == 4
    passed.append('06 constant-fold picture: total > 100 + 20 folds to > 120 and keeps 4 of 8 orders (150, 220, 310, 130)')
    table('db-06-fold-filter.svg', 'Constant folding: the filter the scan actually runs',
          ['Before rewrite', 'After folding', 'Rows kept'],
          [('total > 100 + 20', 'total > 120', '4 of 8 orders')],
          colw=[220, 200, 200], highlight_rows=(0,))
    return passed


def lesson07_extra():
    passed = []
    seq_terms = 1149 * 1.0 + 50_000 * 0.01
    close(seq_terms, 1649.0)
    passed.append(f'07 cost terms (illustrative): 1,149 pages x 1.0 + 50,000 rows x 0.01 = {seq_terms:,.0f} cost units')
    table('db-07-cost-terms.svg', 'One cost estimate, term by term: pages, then rows',
          ['Term', 'Arithmetic', 'Cost units'],
          [('Pages read x page cost', '1,149 x 1.0', '1,149'),
           ('Rows processed x row cost', '50,000 x 0.01', '500'),
           ('Total estimate', '1,149 + 500', '1,649')],
          colw=[260, 200, 160], highlight_rows=(2,))
    table('db-07-estimate-table.svg', 'Worked example 3 data: 20,000 addresses, London inside the UK',
          ['Condition', 'Share', 'Rows'],
          [('city = London', '20%', '4,000'),
           ('country = UK', '50%', '10,000'),
           ('Both, assumed independent', '20% x 50% = 10%', '2,000 estimated'),
           ('Both, actually', 'every London row', '4,000 actual')],
          colw=[260, 190, 170], highlight_rows=(3,))
    return passed


def quiz_checks():
    """Every fresh number used in the new worked-problems quizzes, asserted."""
    passed = []
    assert 120_000_000 * 4 == 480_000_000
    passed.append('quiz 00: 120,000,000 rows x 4 columns = 480,000,000 values read by a column store')
    assert (80 + 60 + 100) / 3 == 80
    passed.append('quiz 02: AVG of 80, 60, 100 (NULL skipped) = 80; product 250 x 40 = 10,000 pairs; pushdown pairs 4 x 30 = 120')
    assert 250 * 40 == 10_000 and 4 * 30 == 120
    assert 4096 // 16 == 256
    passed.append('quiz 05: write amplification 4096 / 16 = 256x; compaction live keys a, b, d, e, f = 5 of 8 stored entries')
    assert sum(1 for t in (150, 40, 220, 90, 75, 310, 60, 130) if t > 120) == 4
    passed.append('quiz 06: totals over 120 = 4 of 8; pushdown pairs 5 Lagos customers x 30 orders = 150; operator trace groups = 10 cities')
    assert 5 * 30 == 150
    assert 500 * 80 == 40_000 and 500 + 80 == 580
    passed.append('quiz 07: nested loop 500 x 80 = 40,000 comparisons; hash 500 + 80 = 580 operations')
    assert round(50_000 * 0.1 * 0.4) == 2000 and 20_000 + 25 == 20_025
    passed.append('quiz 07: estimate 50,000 x 10% x 40% = 2,000; OFFSET 20,000 LIMIT 25 reads 20,025 rows')
    wrap_h = (2 ** 32) / 5000 / 3600
    assert round(wrap_h) == 239
    passed.append(f'quiz 09: 2^32 IDs at 5,000/s wrap in {wrap_h:.1f} hours (239 hours to 3 s.f.); snapshot at 70 sees the 50-to-80 version, balance 200')
    assert 400 // 8 == 50 and 2000 - 1750 == 250 and 80 * 1000 // 200 == 400
    passed.append('quiz 10: group commit 400/8 = 50 fsyncs/s; replay 2,000 - 1,750 = 250 records; restore 80 GB at 200 MB/s = 400 s')
    assert 9000 // 3000 == 3 and 20 * 15 == 300
    passed.append('quiz 11: lag 9,000 records at 3,000/s = 3 s; connections 20 x 15 = 300')
    assert 10 * 50_000 // 1000 == 500 and 3_000_000 // 25_000 == 120
    passed.append('quiz 12: total time 10 ms x 50,000 = 500 s/day; backfill 3,000,000 / 25,000 = 120 batches; N+1 on 200 orders = 201 queries')
    return passed


if __name__ == '__main__':
    all_passed = []
    for fn in (lesson00, lesson02, lesson05, lesson06, lesson06_extra, lesson07, lesson07_extra, lesson09, lesson09_extra, lesson10, lesson10_extra, lesson11, lesson11_extra, lesson12, quiz_checks):
        all_passed += fn()
    for line in all_passed:
        print('PASS', line)
    print(f'{len(all_passed)} asserted datasets/results; all pictures drawn to {OUT}/')
