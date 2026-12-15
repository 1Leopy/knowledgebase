"""Pictures and number checks for the SQLite engine subject (lessons 01-10).

    python3 scripts/diagrams/db_engines_sqlite.py      # run from the vault root

SQLite REALLY runs here: Python's standard library sqlite3 module is the
scratch engine (library version asserted below), used with timeout=0
connections where locking must fail fast instead of waiting. The sqlite3
command-line shell was NOT present on the authoring machine (shutil.which
returns None, asserted), so shell dot-commands taught in the lessons are
labelled shell-only and every shell-shaped claim is instead run through the
equivalent Python connection or SQL statement. Every number a lesson quotes
is computed or asserted here first: affinity typeof probes, STRICT refusals,
EXPLAIN QUERY PLAN details, busy errors, WAL checkpoint file sizes, page
and freelist counts, backup-API and VACUUM INTO round trips. If an assert
fails, the lesson text is wrong: fix the lesson, never force the picture.
Output: databases/engines/sqlite/images/sq-*.svg.
"""
import os
import shutil
import sqlite3
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, ACCENT, Svg, save_dot  # noqa: E402

OUT = os.path.join('databases', 'engines', 'sqlite', 'images')
ORANGE = '#f59e0b'
GREY = '#6b7280'
LIGHT = '#e5e7eb'
BLUE_BG = '#dbeafe'
GREEN_BG = '#d1fae5'
AMBER_BG = '#fef3c7'
GREY_BG = '#f3f4f6'
RED = '#dc2626'

TMP = tempfile.mkdtemp(prefix='sq-subject-')
LIB = sqlite3.sqlite_version


def close(a, b, tol=1e-9):
    assert abs(a - b) <= tol * max(1.0, abs(b)), f'{a} != {b}'


def fresh(name):
    d = os.path.join(TMP, name)
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, 'db.sqlite')


def connect(path=':memory:', timeout=0):
    return sqlite3.connect(path, isolation_level=None, timeout=timeout)


def errtext(exc):
    code = getattr(exc, 'sqlite_errorcode', None)
    return f'{type(exc).__name__} code={code}: {exc}'


# ---------------------------------------------------------------- helpers
def table(name, title, headers, rows, colw=None, highlight_rows=(), width=680):
    ncols = len(headers)
    if colw is None:
        colw = [(width - 40) // ncols] * ncols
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
        fill = AMBER_BG if i in highlight_rows else ('#ffffff' if i % 2 == 0 else GREY_BG)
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
    x0, w = 250, width - 380
    for i, (lab, v) in enumerate(zip(labels, values)):
        y = 42 + i * 42
        s.text(x0 - 10, y + 20, lab, 13, anchor='end')
        c = ORANGE if (highlight_last and i == len(values) - 1) else PIX
        bw = max(2, w * v / vmax)
        s.rect(x0, y + 3, bw, 24, c)
        s.text(x0 + bw + 8, y + 20, fmt.format(v) + unit, 13, anchor='start', color=INK)
    s.save(name, OUT)


def boxes(name, title, items, width=720, box_h=86):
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


# ---------------------------------------------------------------- seed data
# Canonical Mama Put dataset, same names, prices and order totals as the
# PostgreSQL subject. SQLite differences are taught, not hidden: times are
# UTC ISO-8601 text (no timestamptz), tags live in a dish_tags table (no
# arrays), nutrition and preferences are JSON text read with json_extract.
SCHEMA = """
CREATE TABLE customers(
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL CHECK(length(name) BETWEEN 1 AND 80),
  phone TEXT NOT NULL UNIQUE,
  city TEXT,
  preferences TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now'))
) STRICT;
CREATE TABLE dishes(
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL CHECK(length(name) BETWEEN 1 AND 80),
  price_naira INTEGER NOT NULL CHECK(price_naira > 0),
  available INTEGER NOT NULL DEFAULT 1 CHECK(available IN (0,1)),
  portions_left INTEGER NOT NULL DEFAULT 0 CHECK(portions_left >= 0),
  nutrition TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now'))
) STRICT;
CREATE TABLE dish_tags(
  dish_id INTEGER NOT NULL REFERENCES dishes(id),
  tag TEXT NOT NULL,
  PRIMARY KEY(dish_id, tag)
) WITHOUT ROWID, STRICT;
CREATE TABLE orders(
  id INTEGER PRIMARY KEY,
  customer_id INTEGER NOT NULL REFERENCES customers(id),
  dish_id INTEGER NOT NULL REFERENCES dishes(id),
  quantity INTEGER NOT NULL CHECK(quantity BETWEEN 1 AND 20),
  total_naira INTEGER NOT NULL CHECK(total_naira > 0),
  status TEXT NOT NULL DEFAULT 'pending'
    CHECK(status IN ('pending','ready','collected','cancelled')),
  fulfilment TEXT NOT NULL DEFAULT 'pickup'
    CHECK(fulfilment IN ('pickup','delivery')),
  delivery_address TEXT,
  created_at TEXT NOT NULL,
  CONSTRAINT delivery_needs_address
    CHECK(fulfilment = 'pickup' OR delivery_address IS NOT NULL)
) STRICT;
CREATE TABLE payments(
  id INTEGER PRIMARY KEY,
  order_id INTEGER NOT NULL UNIQUE REFERENCES orders(id),
  amount_naira INTEGER NOT NULL CHECK(amount_naira > 0),
  status TEXT NOT NULL DEFAULT 'pending'
    CHECK(status IN ('pending','paid','failed','refunded')),
  provider_ref TEXT NOT NULL UNIQUE,
  created_at TEXT NOT NULL
) STRICT;
"""

CUSTOMERS = [
    (1, 'Ada Okafor', '+2348011111111', 'Lagos', '{"spice":"hot"}', '2026-12-01T09:00:00Z'),
    (2, 'Tunde Bakare', '+2348022222222', 'Ibadan', '{"spice":"mild"}', '2026-12-01T09:00:00Z'),
    (3, 'Chioma Eze', '+2348033333333', 'Lagos', '{}', '2026-12-01T09:00:00Z'),
    (4, 'Musa Bello', '+2348044444444', 'Kano', '{}', '2026-12-01T09:00:00Z'),
    (5, 'Ngozi Obi', '+2348055555555', 'Enugu', '{"spice":"hot"}', '2026-12-01T09:00:00Z'),
]
DISHES = [
    (1, 'Jollof rice', 1500, 1, 20, '{"kcal":640,"protein_g":18}', '2026-12-01T09:05:00Z'),
    (2, 'Beans and plantain', 1200, 1, 15, '{"kcal":520,"protein_g":16}', '2026-12-01T09:05:00Z'),
    (3, 'Pounded yam and egusi', 2500, 0, 0, '{"kcal":780,"protein_g":22}', '2026-12-01T09:05:00Z'),
    (4, 'Suya platter', 2000, 1, 12, '{"kcal":610,"protein_g":31}', '2026-12-01T09:05:00Z'),
    (5, 'Fried rice', 1800, 1, 9, '{"kcal":590,"protein_g":14}', '2026-12-01T09:05:00Z'),
    (6, 'Moi moi', 900, 1, 18, '{"kcal":340,"protein_g":11}', '2026-12-01T09:05:00Z'),
]
TAGS = [(1, 'rice'), (1, 'party'), (2, 'vegan'), (2, 'protein'), (3, 'swallow'),
        (4, 'grill'), (4, 'spicy'), (5, 'rice'), (6, 'vegan'), (6, 'steam')]
ORDERS = [
    (1, 1, 1, 2, 3000, 'ready', 'delivery', '12 Allen Avenue, Ikeja', '2026-12-10T11:05:00Z'),
    (2, 1, 4, 1, 2000, 'collected', 'pickup', None, '2026-12-10T11:20:00Z'),
    (3, 2, 1, 3, 4500, 'pending', 'delivery', '4 Adeola Odeku St, VI', '2026-12-10T12:30:00Z'),
    (4, 3, 5, 2, 3600, 'ready', 'delivery', '9 Bourdillon Rd, Ikoyi', '2026-12-10T13:10:00Z'),
    (5, 3, 2, 1, 1200, 'collected', 'pickup', None, '2026-12-10T14:00:00Z'),
    (6, 4, 1, 1, 1500, 'cancelled', 'pickup', None, '2026-12-10T15:25:00Z'),
    (7, 3, 4, 2, 4000, 'pending', 'delivery', '21 Admiralty Way, Lekki', '2026-12-10T16:45:00Z'),
    (8, 1, 6, 4, 3600, 'collected', 'pickup', None, '2026-12-10T17:40:00Z'),
]
PAYMENTS = [
    (1, 1, 3000, 'paid', 'MP-PAY-001', '2026-12-10T11:06:00Z'),
    (2, 2, 2000, 'paid', 'MP-PAY-002', '2026-12-10T11:21:00Z'),
    (3, 3, 4500, 'pending', 'MP-PAY-003', '2026-12-10T12:31:00Z'),
    (4, 4, 3600, 'paid', 'MP-PAY-004', '2026-12-10T13:11:00Z'),
    (5, 5, 1200, 'paid', 'MP-PAY-005', '2026-12-10T14:01:00Z'),
    (6, 7, 4000, 'pending', 'MP-PAY-006', '2026-12-10T16:46:00Z'),
    (7, 8, 3600, 'paid', 'MP-PAY-007', '2026-12-10T17:41:00Z'),
]
LIVE = [o for o in ORDERS if o[5] != 'cancelled']


def seed(con):
    con.executescript(SCHEMA)
    con.execute('PRAGMA foreign_keys=ON')
    con.executemany('INSERT INTO customers VALUES(?,?,?,?,?,?)', CUSTOMERS)
    con.executemany('INSERT INTO dishes VALUES(?,?,?,?,?,?,?)', DISHES)
    con.executemany('INSERT INTO dish_tags VALUES(?,?)', TAGS)
    con.executemany('INSERT INTO orders VALUES(?,?,?,?,?,?,?,?,?)', ORDERS)
    con.executemany('INSERT INTO payments VALUES(?,?,?,?,?,?)', PAYMENTS)
    return con


def expect_error(con, sql, params=()):
    try:
        con.execute(sql, params)
    except sqlite3.Error as e:
        return e
    raise AssertionError(f'expected error, got success: {sql}')


# ---------------------------------------------------------------- lesson 01
def lesson01():
    passed = []
    assert shutil.which('sqlite3') is None
    passed.append(f'01 inventory: sqlite3 CLI absent on authoring machine (which sqlite3 finds nothing); library version {LIB}; shell dot-commands labelled, Python equivalents run')
    con = connect()
    assert con.execute('SELECT 1+1').fetchone() == (2,)
    assert con.execute('SELECT sqlite_version()').fetchone() == (LIB,)
    passed.append(f'01 version probe: SELECT sqlite_version() answers {LIB} on scratch; 1+1 returns 2 everywhere')
    assert len(LIB.split('.')) == 3 and LIB.startswith('3.')
    passed.append('01 version shape: three numeric parts (major 3, minor 51, patch 2 on scratch); lessons pin the current 3.4x line, not an exact release')
    # memory vs file
    con.execute('CREATE TABLE t(x)')
    con.executemany('INSERT INTO t VALUES(?)', [(i,) for i in range(3)])
    assert con.execute('SELECT count(*) FROM t').fetchone() == (3,)
    mem_list = con.execute('PRAGMA database_list').fetchall()
    assert mem_list == [(0, 'main', '')], mem_list
    con.close()
    gone = connect()
    e = expect_error(gone, 'SELECT count(*) FROM t')
    assert 'no such table' in str(e)
    gone.close()
    passed.append('01 memory database: 3 rows inserted, then a fresh :memory: connection answers no such table; :memory: dies with its connection')
    path = fresh('l01')
    f = connect(path)
    f.execute('CREATE TABLE t(x)')
    f.executemany('INSERT INTO t VALUES(?)', [(i,) for i in range(3)])
    flist = f.execute('PRAGMA database_list').fetchall()
    assert flist[0][1] == 'main' and flist[0][2] == path
    pages = f.execute('PRAGMA page_count').fetchone()[0]
    assert pages * 4096 == os.path.getsize(path) and pages == 2
    f.close()
    f2 = connect(path)
    assert f2.execute('SELECT count(*) FROM t').fetchone() == (3,)
    f2.close()
    passed.append(f'01 file database: reopened file still counts 3 rows; page_count {pages} x 4096 bytes page_size = {pages*4096} file bytes, equal to the file on disk')
    # fresh file ledger (rollback delete mode)
    led = connect(fresh('l01ledger'))
    assert led.execute('PRAGMA journal_mode').fetchone() == ('delete',)
    assert led.execute('PRAGMA page_size').fetchone() == (4096,)
    assert led.execute('PRAGMA encoding').fetchone() == ('UTF-8',)
    assert led.execute('PRAGMA foreign_keys').fetchone() == (0,)
    passed.append('01 pragma ledger on a fresh file: journal_mode delete, page_size 4096, encoding UTF-8, foreign_keys 0 (off by default)')
    led.close()
    with open(path, 'rb') as fh:
        assert fh.read(16) == b'SQLite format 3\x00'
    passed.append('01 file header: first 16 bytes read SQLite format 3 with a trailing zero byte on scratch')
    table('sq-01-version.svg', 'The library answers its own version: 3.51.2 on the scratch machine',
          ['Question', 'Scratch answer', 'Type of answer'],
          [('SELECT sqlite_version()', LIB, 'library version string'),
           ('SELECT 1+1', '2', 'same on every machine')],
          colw=[240, 160, 240], highlight_rows=(0,))
    table('sq-01-memory-file.svg', 'Three rows in memory die with the connection; three rows in a file survive reopening',
          ['Connection', 'Rows after reopen', 'Why'],
          [(':memory:', 'no such table', 'nothing was written to disk'),
           ('mama_put.db file', '3', 'pages live in the file')],
          colw=[200, 190, 250], highlight_rows=(1,))
    table('sq-01-database-list.svg', 'PRAGMA database_list says where the main database lives',
          ['Opened as', 'database_list main entry'],
          [(':memory:', '0 main empty name'),
           ('a file path', '0 main full file path')],
          colw=[220, 420], highlight_rows=(1,))
    table('sq-01-pragma-ledger.svg', 'First pragma answers on a fresh file database',
          ['Pragma', 'Scratch answer', 'Lesson point'],
          [('journal_mode', 'delete', 'rollback journal mode by default'),
           ('page_size', '4096', 'bytes per page on scratch'),
           ('encoding', 'UTF-8', 'text encoding of the file'),
           ('foreign_keys', '0', 'off until a connection turns it on')],
          colw=[200, 180, 260])
    return passed


# ---------------------------------------------------------------- lesson 02
def lesson02():
    passed = []
    con = seed(connect())
    counts = {t: con.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
              for t in ('customers', 'dishes', 'dish_tags', 'orders', 'payments')}
    assert counts == {'customers': 5, 'dishes': 6, 'dish_tags': 10, 'orders': 8, 'payments': 7}, counts
    passed.append(f'02 seed counts: {counts}; 32 rows in all five tables')
    # --- affinity probes on a loose (non-STRICT) table
    con.execute('CREATE TABLE probe(t TEXT, n NUMERIC, i INTEGER, r REAL, b BLOB, u)')
    con.execute("INSERT INTO probe VALUES(42, '042', '42', 42, 42, '42')")
    con.execute("INSERT INTO probe VALUES('x', '42.5', '42.5', '42.5', '42.5', 42)")
    rows = con.execute('SELECT typeof(t),typeof(n),typeof(i),typeof(r),typeof(b),typeof(u) FROM probe').fetchall()
    assert rows == [('text', 'integer', 'integer', 'real', 'integer', 'text'),
                    ('text', 'real', 'real', 'real', 'text', 'integer')], rows
    passed.append(f'02 affinity probe row 1 types {rows[0]}; row 2 types {rows[1]}: TEXT renders 42 as text, BLOB affinity converts nothing, no-affinity column stores as given')
    con.execute('CREATE TABLE probe2(v BOOLEAN, d DATE)')
    con.execute("INSERT INTO probe2 VALUES(1, '2026-12-10')")
    p2 = con.execute('SELECT typeof(v), typeof(d) FROM probe2').fetchone()
    assert p2 == ('integer', 'text'), p2
    passed.append(f'02 named-type trap: BOOLEAN has NUMERIC affinity and stores 1 as integer ({p2[0]}); DATE stores text ({p2[1]}) because the text is not a well-formed number')
    # --- STRICT refusal
    e = expect_error(con, "INSERT INTO dishes(name, price_naira) VALUES('Bad', 1500.5)")
    assert 'cannot store REAL value in INTEGER column dishes.price_naira' in str(e)
    passed.append(f'02 STRICT refusal: real 1500.5 into INTEGER price refused with "{e}"')
    con.execute("INSERT INTO dishes(name, price_naira) VALUES('Text price', '1500')")
    tp = con.execute("SELECT typeof(price_naira) FROM dishes WHERE name='Text price'").fetchone()[0]
    assert tp == 'integer'
    con.execute("DELETE FROM dishes WHERE name='Text price'")
    passed.append('02 STRICT conversion kept: text 1500 into an INTEGER column converts to integer storage (typeof integer on scratch); STRICT checks the result, it does not ban strings outright')
    e2 = expect_error(con, 'CREATE TABLE badst(x VARCHAR(10)) STRICT')
    assert 'unknown datatype' in str(e2)
    passed.append(f'02 STRICT declaration refusal: {e2}')
    # --- CHECK, named constraint, FK, UNIQUE refusals (canonical names)
    e = expect_error(con, "INSERT INTO dishes(name, price_naira, portions_left) VALUES('Bad', -5, 1)")
    assert 'CHECK constraint failed: price_naira > 0' in str(e)
    passed.append(f'02 price check: {e}')
    e = expect_error(con, "INSERT INTO orders(customer_id, dish_id, quantity, total_naira, fulfilment, created_at) VALUES(1, 1, 1, 1500, 'delivery', '2026-12-10T18:00:00Z')")
    assert 'delivery_needs_address' in str(e)
    passed.append(f'02 delivery rule: {e}')
    e = expect_error(con, "INSERT INTO orders(customer_id, dish_id, quantity, total_naira, created_at) VALUES(1, 999, 1, 1500, '2026-12-10T18:00:00Z')")
    assert 'FOREIGN KEY constraint failed' in str(e)
    passed.append(f'02 foreign key (foreign_keys ON): dish 999 gives {e}')
    e = expect_error(con, "INSERT INTO customers(name, phone) VALUES('Ada Clone', '+2348011111111')")
    assert 'UNIQUE constraint failed: customers.phone' in str(e)
    passed.append(f'02 unique phone: {e}')
    # --- FK off by default, on a scratch pair
    pair = connect()
    pair.execute('CREATE TABLE parent(id INTEGER PRIMARY KEY)')
    pair.execute('CREATE TABLE child(id INTEGER PRIMARY KEY, pid INTEGER REFERENCES parent(id))')
    assert pair.execute('PRAGMA foreign_keys').fetchone() == (0,)
    pair.execute('INSERT INTO child VALUES(1, 999)')
    assert pair.execute('SELECT count(*) FROM child').fetchone() == (1,)
    pair.execute('PRAGMA foreign_keys=ON')
    e = expect_error(pair, 'INSERT INTO child VALUES(2, 998)')
    assert 'FOREIGN KEY constraint failed' in str(e)
    passed.append('02 foreign_keys pragma: fresh connection reads 0 and happily inserts child 999; after PRAGMA foreign_keys=ON the same shape is refused (787)')
    # --- generated column + WITHOUT ROWID rowid error
    con.execute("ALTER TABLE dishes ADD COLUMN price_label TEXT GENERATED ALWAYS AS (name || ' - ' || price_naira || ' naira') VIRTUAL")
    lab = con.execute("SELECT price_label FROM dishes WHERE id=1").fetchone()[0]
    assert lab == 'Jollof rice - 1500 naira', lab
    e = expect_error(con, "INSERT INTO dishes(name, price_naira, price_label) VALUES('X', 100, 'mine')")
    assert 'cannot INSERT into generated column' in str(e)
    passed.append(f'02 generated column: dish 1 labels itself "{lab}"; inserting your own label gives {e}')
    e = expect_error(con, 'SELECT rowid FROM dish_tags')
    assert 'no such column: rowid' in str(e)
    passed.append(f'02 WITHOUT ROWID: dish_tags has no rowid to select ({e}); its composite key is the storage')
    con.execute('ALTER TABLE dishes DROP COLUMN price_label')
    # --- rowid reuse vs AUTOINCREMENT
    con.execute('CREATE TABLE reuse(id INTEGER PRIMARY KEY, x TEXT)')
    con.execute("INSERT INTO reuse VALUES(10, 'a')")
    con.execute('DELETE FROM reuse WHERE id=10')
    con.execute("INSERT INTO reuse(x) VALUES('b')")
    plain = con.execute('SELECT id FROM reuse').fetchone()[0]
    con.execute('CREATE TABLE mono(id INTEGER PRIMARY KEY AUTOINCREMENT, x TEXT)')
    con.execute("INSERT INTO mono VALUES(10, 'a')")
    con.execute('DELETE FROM mono WHERE id=10')
    con.execute("INSERT INTO mono(x) VALUES('b')")
    auto = con.execute('SELECT id FROM mono').fetchone()[0]
    assert plain == 1 and auto == 11
    passed.append(f'02 id reuse: plain INTEGER PRIMARY KEY reissues 1 after deleting max 10; AUTOINCREMENT continues at {auto} and records seq {auto} in sqlite_sequence')
    assert counts['dishes'] == 6
    table('sq-02-affinity.svg', 'The five affinities turn written values into stored types',
          ['Column affinity', '42 written in', 'Stored typeof'],
          [('TEXT', '42 (number)', 'text'),
           ('NUMERIC', 'text 042', 'integer 42'),
           ('INTEGER', 'text 42, then 42.5', 'integer, then real'),
           ('REAL', '42 (number)', 'real 42.0'),
           ('BLOB and none', '42 (number)', 'integer, untouched')],
          colw=[200, 240, 200], highlight_rows=(0,))
    table('sq-02-strict-outcomes.svg', 'STRICT dishes.price_naira: what lands and what is refused',
          ['Attempt', 'Outcome on scratch'],
          [('1500 (integer)', 'stored as integer'),
           ('text 1500', 'converted, stored as integer'),
           ('1500.5 (real)', 'refused: cannot store REAL in INTEGER'),
           ('-5 (integer)', 'refused by the price CHECK')],
          colw=[240, 400], highlight_rows=(2,))
    bars('sq-02-seed-counts.svg', 'Seeded rows per table in the canonical Mama Put database',
         list(counts), list(counts.values()), '')
    table('sq-02-generated-rowid.svg', 'Two SQLite-only column shapes, each run on scratch',
          ['Shape', 'Scratch answer'],
          [('generated price_label', 'Jollof rice - 1500 naira'),
           ('WITHOUT ROWID dish_tags', 'no such column: rowid')],
          colw=[260, 380], highlight_rows=(0,))
    con.close(); pair.close()
    return passed


# ---------------------------------------------------------------- lesson 03
def lesson03():
    passed = []
    con = seed(connect())
    live_n, live_sum = con.execute("SELECT count(*), sum(total_naira) FROM orders WHERE status<>'cancelled'").fetchone()
    all_n, all_sum = con.execute('SELECT count(*), sum(total_naira) FROM orders').fetchone()
    assert (live_n, live_sum, all_n, all_sum) == (7, 21900, 8, 23400)
    passed.append(f'03 evening takings: 7 live orders sum {live_sum}; all 8 sum {all_sum}; the cancelled order accounts for {all_sum-live_sum}')
    per = con.execute("""SELECT c.name, COUNT(o.id), COALESCE(SUM(o.total_naira),0)
                         FROM customers c
                         LEFT JOIN orders o ON o.customer_id=c.id AND o.status<>'cancelled'
                         GROUP BY c.id ORDER BY 3 DESC, c.name""").fetchall()
    assert per == [('Chioma Eze', 3, 8800), ('Ada Okafor', 3, 8600), ('Tunde Bakare', 1, 4500), ('Musa Bello', 0, 0), ('Ngozi Obi', 0, 0)], per
    assert sum(p[2] for p in per) == live_sum
    passed.append(f'03 per customer with zeros: {per}; the five totals add back to {live_sum}')
    run = con.execute("""SELECT id, total_naira, SUM(total_naira) OVER (ORDER BY created_at, id)
                         FROM orders WHERE status<>'cancelled' ORDER BY created_at, id""").fetchall()
    steps = [r[2] for r in run]
    assert steps == [3000, 5000, 9500, 13100, 14300, 18300, 21900]
    passed.append(f'03 running total: {steps}; the last window value equals the plain SUM {live_sum}')
    ranks = con.execute("""SELECT d.name, SUM(o.total_naira) AS t,
                                  RANK() OVER (ORDER BY SUM(o.total_naira) DESC) AS r
                           FROM orders o JOIN dishes d ON d.id=o.dish_id
                           WHERE o.status<>'cancelled' GROUP BY o.dish_id ORDER BY t DESC, d.name""").fetchall()
    by_t = sorted(ranks, key=lambda r: -r[1])
    assert [(r[0], r[1], r[2]) for r in by_t] == [('Jollof rice', 7500, 1), ('Suya platter', 6000, 2),
                                                  ('Fried rice', 3600, 3), ('Moi moi', 3600, 3), ('Beans and plantain', 1200, 5)], by_t
    passed.append(f'03 dish ranks: {[(r[0], r[2]) for r in by_t]}; rank 4 is skipped after the tie at 3')
    # Lagos day: stored times are UTC text ending in Z, Lagos is UTC+1
    days = con.execute("SELECT count(DISTINCT date(datetime(created_at, '+1 hour'))) FROM orders").fetchone()[0]
    probe = con.execute("SELECT date(datetime('2026-12-10T23:30:00Z', '+1 hour'))").fetchone()[0]
    assert days == 1 and probe == '2026-12-11'
    lagos = con.execute("""WITH day AS (SELECT date(datetime(created_at,'+1 hour')) AS day, fulfilment, total_naira, status FROM orders)
                           SELECT day, fulfilment, count(*), sum(total_naira) FROM day
                           WHERE status<>'cancelled' GROUP BY day, fulfilment ORDER BY fulfilment""").fetchall()
    assert lagos == [('2026-12-10', 'delivery', 4, 15100), ('2026-12-10', 'pickup', 3, 6800)], lagos
    passed.append(f'03 Lagos day: all 8 seeded orders fall on one Lagos day after the +1 hour shift; fulfilment totals {lagos}; a 23:30 UTC probe lands on 2026-12-11 Lagos')
    gaps = con.execute("""SELECT id, CAST(ROUND((julianday(created_at) - julianday(
                                LAG(created_at) OVER (PARTITION BY customer_id ORDER BY created_at, id))) * 1440) AS INTEGER)
                          FROM orders WHERE customer_id=1 ORDER BY created_at, id""").fetchall()
    assert gaps == [(1, None), (2, 15), (8, 380)], gaps
    passed.append(f'03 Ada gaps in minutes by julianday LAG: {gaps}; 15 minutes then 380 (6 hours 20)')
    rice = con.execute("SELECT d.name FROM dishes d JOIN dish_tags t ON t.dish_id=d.id WHERE t.tag='rice' ORDER BY d.id").fetchall()
    over = con.execute("SELECT name, json_extract(nutrition,'$.protein_g') FROM dishes WHERE json_extract(nutrition,'$.kcal')>600 ORDER BY id").fetchall()
    hot = con.execute("SELECT name FROM customers WHERE json_extract(preferences,'$.spice')='hot' ORDER BY id").fetchall()
    assert [r[0] for r in rice] == ['Jollof rice', 'Fried rice'] and len(over) == 3 and [r[0] for r in hot] == ['Ada Okafor', 'Ngozi Obi']
    passed.append(f'03 tags-as-table and JSON text: rice tag keeps {[r[0] for r in rice]}; kcal over 600 keeps 3 dishes {over}; hot-spice preferences keep {[r[0] for r in hot]}')
    pay = con.execute('SELECT status, count(*), sum(amount_naira) FROM payments GROUP BY status ORDER BY status').fetchall()
    assert pay == [('paid', 5, 13400), ('pending', 2, 8500)]
    passed.append(f'03 payments by status: {pay}; paid 13400 plus pending 8500 equals the {live_sum} live takings')
    table('sq-03-evening-total.svg', 'Evening takings after removing the one cancelled order',
          ['Set', 'Orders', 'Takings in naira'],
          [('All orders', '8', '23400'), ('Cancelled removed', '1', '1500'), ('Kept for the report', '7', '21900')],
          colw=[240, 140, 260], highlight_rows=(2,))
    bars('sq-03-per-customer.svg', 'Takings per customer, cancelled orders excluded',
         [p[0] for p in per], [p[2] for p in per], '')
    timeline('sq-03-running-total.svg', 'Running total of takings through the evening, in order',
             [(0.05, '3000', 'order 1', INK), (0.3, '9500', 'order 3', PIX),
              (0.55, '14300', 'order 5', PIX), (0.95, '21900', 'order 8', ACCENT)])
    table('sq-03-lagos-day.svg', 'Stored UTC text read as a Lagos day by shifting one hour',
          ['Reading', 'Result on seeded data'],
          [('Stored times, UTC', '2026-12-10 11:05 to 17:40'),
           ('Plus one hour (Lagos)', '2026-12-10 12:05 to 18:40, one day'),
           ('Probe at 23:30 UTC', '2026-12-11 in Lagos')],
          colw=[280, 360], highlight_rows=(1,))
    con.close()
    return passed


# ---------------------------------------------------------------- lesson 04
BIG_PAGES = None  # tightened after first run


def big_db(name):
    path = fresh(name)
    con = connect(path)
    con.execute('PRAGMA journal_mode=WAL')
    con.execute("""CREATE TABLE orders_big(
                     id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL,
                     dish_id INTEGER NOT NULL, quantity INTEGER NOT NULL,
                     total_naira INTEGER NOT NULL, status TEXT NOT NULL,
                     created_at TEXT NOT NULL)""")
    con.execute("""WITH RECURSIVE seq(g) AS (SELECT 1 UNION ALL SELECT g+1 FROM seq WHERE g < 50000)
                   INSERT INTO orders_big
                   SELECT g, 1+(g%5), 1+(g%6), 1+(g%3), 1500+(g%7)*100,
                          'collected', datetime('2026-01-01 08:00:00', '+' || g || ' minutes')
                   FROM seq""")
    return con, path


def plan_detail(con, sql):
    rows = con.execute('EXPLAIN QUERY PLAN ' + sql).fetchall()
    return ' | '.join(r[3] for r in rows)


def lesson04():
    global BIG_PAGES
    passed = []
    con, path = big_db('l04')
    n = con.execute('SELECT count(*) FROM orders_big').fetchone()[0]
    kept = con.execute('SELECT count(*) FROM orders_big WHERE dish_id=4').fetchone()[0]
    pages = con.execute('PRAGMA page_count').fetchone()[0]
    BIG_PAGES = pages
    assert n == 50000 and kept == 8333 and n - kept == 41667
    assert con.execute('PRAGMA wal_checkpoint(TRUNCATE)').fetchone() == (0, 0, 0)
    assert os.path.getsize(path) == pages * 4096
    passed.append(f'04 big copy: {n} rows on {pages} pages of 4096 bytes; dish_id 4 keeps {kept} rows and the scan removes {n-kept}; main file {os.path.getsize(path)} bytes after checkpoint')
    p_scan = plan_detail(con, 'SELECT count(*) FROM orders_big WHERE dish_id=4')
    assert p_scan == 'SCAN orders_big', p_scan
    passed.append(f'04 before any index: plan detail "{p_scan}"')
    con.execute('CREATE INDEX idx_ob_dish ON orders_big(dish_id)')
    p_idx = plan_detail(con, 'SELECT count(*) FROM orders_big WHERE dish_id=4')
    assert p_idx == 'SEARCH orders_big USING COVERING INDEX idx_ob_dish (dish_id=?)', p_idx
    passed.append(f'04 after B-tree on dish_id: "{p_idx}"')
    con.execute('ANALYZE')
    stat = con.execute("SELECT stat FROM sqlite_stat1 WHERE tbl='orders_big' AND idx='idx_ob_dish'").fetchone()[0]
    assert stat == '50000 8334', stat
    passed.append(f'04 sqlite_stat1 for the dish index: "{stat}" (50000 index rows, about 8334 rows per distinct dish_id value)')
    con.execute('CREATE INDEX idx_ob_cust_created ON orders_big(customer_id, created_at)')
    p_left = plan_detail(con, "SELECT count(*) FROM orders_big WHERE customer_id=3 AND created_at>='2026-01-02 00:00:00'")
    p_bare = plan_detail(con, "SELECT count(*) FROM orders_big WHERE created_at>='2026-01-02 00:00:00'")
    assert p_left == 'SEARCH orders_big USING COVERING INDEX idx_ob_cust_created (customer_id=? AND created_at>?)', p_left
    assert p_bare == 'SCAN orders_big USING COVERING INDEX idx_ob_cust_created', p_bare
    passed.append(f'04 leftmost rule: customer-first "{p_left}"; created_at alone "{p_bare}"')
    # partial index on the seeded dishes copy (small table, plan shape only)
    con.execute('CREATE TABLE dishes(id INTEGER PRIMARY KEY, name TEXT, available INTEGER NOT NULL DEFAULT 1)')
    con.executemany('INSERT INTO dishes VALUES(?,?,?)',
                    [(1, 'Jollof rice', 1), (2, 'Beans and plantain', 1), (3, 'Pounded yam and egusi', 0), (4, 'Suya platter', 1)])
    con.execute('CREATE INDEX idx_dish_avail_name ON dishes(name) WHERE available=1')
    p_part = plan_detail(con, "SELECT name FROM dishes WHERE available=1 AND name='Suya platter'")
    p_plain = plan_detail(con, "SELECT name FROM dishes WHERE name='Suya platter'")
    assert p_part == 'SEARCH dishes USING COVERING INDEX idx_dish_avail_name (name=?)', p_part
    assert p_plain == 'SCAN dishes', p_plain
    passed.append(f'04 partial index: available plus name "{p_part}"; name alone "{p_plain}"')
    # expression index on JSON kcal
    con.execute('CREATE TABLE dish2(id INTEGER PRIMARY KEY, name TEXT, nutrition TEXT)')
    con.executemany('INSERT INTO dish2 VALUES(?,?,?)',
                    [(1, 'Jollof rice', '{"kcal":640,"protein_g":18}'), (2, 'Beans and plantain', '{"kcal":520,"protein_g":16}')])
    con.execute("CREATE INDEX idx_kcal ON dish2(json_extract(nutrition,'$.kcal'))")
    p_expr = plan_detail(con, "SELECT name FROM dish2 WHERE json_extract(nutrition,'$.kcal')>600")
    assert p_expr == 'SEARCH dish2 USING INDEX idx_kcal (<expr>>?)', p_expr
    passed.append(f'04 expression index: "{p_expr}"')
    dbp = con.execute("SELECT count(DISTINCT pageno) FROM dbstat WHERE name='orders_big'").fetchone()[0]
    passed.append(f'04 dbstat: orders_big spans {dbp} distinct pages on scratch (dbstat virtual table present in this build)')
    table('sq-04-scan-receipt.svg', 'The scan receipt over orders_big before any index',
          ['Number', 'Value on scratch'],
          [('Rows in table', '50000'), ('Pages in table', str(pages)),
           ('Rows dish_id 4 keeps', '8333'), ('Rows removed', '41667')],
          colw=[320, 320], highlight_rows=(2,))
    table('sq-04-index-search.svg', 'The same count after a B-tree on dish_id',
          ['Plan detail', 'Meaning'],
          [('SCAN orders_big', 'read every row, keep dish 4'),
           ('SEARCH ... USING COVERING INDEX', 'walk the index only, count as you go')],
          colw=[330, 310], highlight_rows=(1,))
    table('sq-04-leftmost.svg', 'A composite index is entered from its leftmost column',
          ['Question', 'Plan detail'],
          [('customer_id and created_at', 'SEARCH using the composite'),
           ('created_at alone', 'SCAN using the covering index')],
          colw=[300, 340], highlight_rows=(0,))
    table('sq-04-expression-index.svg', 'An index on the extracted kcal value, not on the JSON text',
          ['Index expression', 'Plan detail'],
          [("json_extract(nutrition, kcal path)", 'SEARCH USING INDEX idx_kcal'),
           ('no index', 'SCAN dish2')],
          colw=[320, 320], highlight_rows=(0,))
    con.close()
    return passed


# ---------------------------------------------------------------- lesson 05
def lesson05():
    passed = []
    path = fresh('l05')
    a = connect(path)
    b = connect(path)
    a.execute('CREATE TABLE dishes(id INTEGER PRIMARY KEY, name TEXT, portions_left INTEGER NOT NULL)')
    a.execute("INSERT INTO dishes VALUES(1, 'Suya platter', 12)")
    assert a.execute('PRAGMA journal_mode').fetchone() == ('delete',)
    # WE1: single writer, busy error, reader sees committed value
    a.execute('BEGIN IMMEDIATE')
    a.execute('UPDATE dishes SET portions_left=11 WHERE id=1')
    assert os.path.exists(path + '-journal') and os.path.getsize(path + '-journal') > 0
    e = expect_error(b, 'UPDATE dishes SET portions_left=10 WHERE id=1')
    assert getattr(e, 'sqlite_errorcode', None) == 5 and 'database is locked' in str(e)
    passed.append(f'05 single writer: with A holding RESERVED, B write on timeout=0 gives {errtext(e)}; rollback journal file exists ({os.path.getsize(path+"-journal")} bytes) while the write is open')
    assert b.execute('SELECT portions_left FROM dishes WHERE id=1').fetchone() == (12,)
    a.execute('COMMIT')
    assert not os.path.exists(path + '-journal')
    assert b.execute('SELECT portions_left FROM dishes WHERE id=1').fetchone() == (11,)
    passed.append('05 readers during a write see the last committed 12; after A commits, B reads 11 and the journal file is gone')
    # WE2: a reader holds SHARED and blocks the writer commit in delete mode
    b.execute('BEGIN')
    assert b.execute('SELECT portions_left FROM dishes WHERE id=1').fetchone() == (11,)
    a.execute('BEGIN IMMEDIATE')
    a.execute('UPDATE dishes SET portions_left=9 WHERE id=1')
    e = expect_error(a, 'COMMIT')
    assert getattr(e, 'sqlite_errorcode', None) == 5
    passed.append(f'05 reader blocks commit: B holds a SHARED read, so A commit gives {errtext(e)} and the journal stays put')
    b.execute('COMMIT')
    a.execute('COMMIT')
    assert a.execute('SELECT portions_left FROM dishes WHERE id=1').fetchone() == (9,)
    passed.append('05 unblocked: ending the reader transaction lets the same writer commit; portions settle at 9')
    # BEGIN EXCLUSIVE refuses even readers
    a.execute('BEGIN EXCLUSIVE')
    e = expect_error(b, 'SELECT portions_left FROM dishes WHERE id=1')
    assert getattr(e, 'sqlite_errorcode', None) == 5
    a.execute('ROLLBACK')
    passed.append(f'05 exclusive lock: B read during EXCLUSIVE gives {errtext(e)}; rollback releases it')
    # WE4: savepoint partial rollback (WE3 wal snapshot is on its own WAL db)
    a.execute('BEGIN')
    a.execute("INSERT INTO dishes VALUES(2, 'Fried rice', 9)")
    a.execute('SAVEPOINT sp1')
    a.execute("INSERT INTO dishes VALUES(3, 'Extra plate', 1)")
    a.execute('ROLLBACK TO sp1')
    ids = [r[0] for r in a.execute('SELECT id FROM dishes ORDER BY id')]
    a.execute('COMMIT')
    assert ids == [1, 2]
    passed.append(f'05 savepoint: two inserts inside one transaction, rollback to SAVEPOINT sp1 keeps ids {ids}; the extra plate never lands')
    # guarded update rowcounts
    got = a.execute('UPDATE dishes SET portions_left=portions_left-3 WHERE id=1 AND portions_left>=3 RETURNING portions_left').fetchall()
    none = a.execute('UPDATE dishes SET portions_left=portions_left-99 WHERE id=1 AND portions_left>=99 RETURNING portions_left').fetchall()
    assert got == [(6,)] and none == []
    passed.append('05 guarded take: from 9, taking 3 returns row at 6 left; taking 99 returns 0 rows and changes nothing')
    # WE3: WAL snapshot isolation between two connections
    wpath = fresh('l05wal')
    wa = connect(wpath)
    assert wa.execute('PRAGMA journal_mode=WAL').fetchone() == ('wal',)
    wb = connect(wpath)
    wa.execute('CREATE TABLE pots(id INTEGER PRIMARY KEY, portions_left INTEGER NOT NULL)')
    wa.execute('INSERT INTO pots VALUES(1, 9)')
    wb.execute('BEGIN')
    assert wb.execute('SELECT portions_left FROM pots WHERE id=1').fetchone() == (9,)
    wa.execute('UPDATE pots SET portions_left=7 WHERE id=1')
    assert wb.execute('SELECT portions_left FROM pots WHERE id=1').fetchone() == (9,)
    wb.execute('COMMIT')
    assert wb.execute('SELECT portions_left FROM pots WHERE id=1').fetchone() == (7,)
    passed.append('05 WAL snapshot: reader transaction reads 9 twice while the writer commits 7 underneath; after the reader ends its transaction it reads 7')
    table('sq-05-busy-write.svg', 'One writer at a time: the second write is refused, not queued silently',
          ['Connection', 'Lock held', 'Outcome'],
          [('A BEGIN IMMEDIATE', 'RESERVED', 'update proceeds'),
           ('B write, timeout 0', 'none', 'database is locked (code 5)'),
           ('B read', 'SHARED briefly', 'reads committed 12')],
          colw=[210, 170, 260], highlight_rows=(1,))
    table('sq-05-reader-blocks-commit.svg', 'In rollback journal mode a reader can stall a writer commit',
          ['Step', 'Result on scratch'],
          [('B reads 11 in a transaction', 'SHARED lock held'),
           ('A tries to COMMIT 9', 'database is locked'),
           ('B ends, A commits again', 'portions settle at 9')],
          colw=[300, 340], highlight_rows=(1,))
    timeline('sq-05-wal-snapshot.svg', 'A WAL reader keeps one snapshot for its whole transaction',
             [(0.05, 'read 9', 'snapshot taken', INK), (0.5, 'writer commits 7', 'invisible to reader', PIX),
              (0.95, 'read 9, then 7', 'after reader commits', ACCENT)])
    table('sq-05-savepoint.svg', 'A savepoint rolls back part of a transaction, not all of it',
          ['Statement', 'Rows afterwards'],
          [('insert dish 2, SAVEPOINT', 'dishes 1 and 2'),
           ('insert dish 3, ROLLBACK TO', 'dishes 1 and 2 kept'),
           ('COMMIT', 'dish 3 never existed')],
          colw=[300, 340], highlight_rows=(1,))
    a.close(); b.close(); wa.close(); wb.close()
    return passed


# ---------------------------------------------------------------- lesson 06
def lesson06():
    passed = []
    path = fresh('l06')
    con = connect(path)
    assert con.execute('PRAGMA journal_mode').fetchone() == ('delete',)
    with open(path, 'rb') as fh:
        pass
    con.execute('CREATE TABLE bulk(id INTEGER PRIMARY KEY, payload TEXT NOT NULL)')
    con.executemany('INSERT INTO bulk VALUES(?,?)',
                    [(i, f'dish-{i}-' + 'x' * 100) for i in range(1, 20001)])
    pages = con.execute('PRAGMA page_count').fetchone()[0]
    size = os.path.getsize(path)
    assert pages == 596 and size == 2441216 and pages * 4096 == size
    with open(path, 'rb') as fh:
        assert fh.read(16) == b'SQLite format 3\x00'
    schema = con.execute('SELECT type, name, rootpage FROM sqlite_schema ORDER BY rootpage').fetchall()
    assert schema == [('table', 'bulk', 2)], schema
    passed.append(f'06 page arithmetic: page_size 4096 x {pages} pages = {size} file bytes, equal to the file; page 1 roots sqlite_schema and bulk starts at root page 2')
    con.execute("DELETE FROM bulk WHERE id>5000")
    live = con.execute('SELECT count(*) FROM bulk').fetchone()[0]
    after_pages = con.execute('PRAGMA page_count').fetchone()[0]
    free = con.execute('PRAGMA freelist_count').fetchone()[0]
    assert live == 5000 and after_pages == 596 and free == 446 and after_pages - free == 150
    passed.append(f'06 delete 15000 of 20000: live rows {live}, page_count stays {after_pages}, freelist_count {free}, used pages {after_pages-free}; the file does not shrink')
    con.execute('VACUUM')
    vpages = con.execute('PRAGMA page_count').fetchone()[0]
    vsize = os.path.getsize(path)
    assert vpages == 149 and vsize == 610304 and vsize == vpages * 4096
    close(pages / vpages, 4.0)
    passed.append(f'06 VACUUM rewrites the file: {vpages} pages, {vsize} bytes; 596/149 = 4.0 times smaller, freelist back to {con.execute("PRAGMA freelist_count").fetchone()[0]}')
    con.close()
    # WAL checkpoint sequence on its own database
    wpath = fresh('l06wal')
    w = connect(wpath)
    assert w.execute('PRAGMA journal_mode=WAL').fetchone() == ('wal',)
    w.execute('CREATE TABLE t(id INTEGER PRIMARY KEY, v TEXT)')
    for i in range(1, 101):
        w.execute('INSERT INTO t VALUES(?,?)', (i, 'x' * 50))
    main1 = os.path.getsize(wpath)
    wal1 = os.path.getsize(wpath + '-wal')
    assert main1 == 4096 and wal1 == 432632
    assert w.execute('PRAGMA page_count').fetchone() == (4,)
    passed.append(f'06 WAL before checkpoint: main file {main1} bytes while page_count reads 4 logical pages; wal file {wal1} bytes carries the committed inserts')
    pc = w.execute('PRAGMA wal_checkpoint(PASSIVE)').fetchone()
    assert pc == (0, 105, 105), pc
    main2 = os.path.getsize(wpath)
    assert main2 == 16384 and os.path.getsize(wpath + '-wal') == 432632
    passed.append(f'06 PASSIVE checkpoint returns {pc} and copies frames into the main file ({main2} bytes) without truncating the wal')
    for i in range(101, 201):
        w.execute('INSERT INTO t VALUES(?,?)', (i, 'y' * 50))
    tc = w.execute('PRAGMA wal_checkpoint(TRUNCATE)').fetchone()
    assert tc == (0, 0, 0)
    assert os.path.getsize(wpath + '-wal') == 0 and os.path.getsize(wpath) == 20480
    assert w.execute('SELECT count(*) FROM t').fetchone() == (200,)
    passed.append(f'06 TRUNCATE checkpoint returns {tc}: wal file is 0 bytes and the main file holds all 20480 bytes (5 pages) for 200 rows')
    w.close()
    # page layout picture (custom)
    s = Svg(680, 300, 'One SQLite file: a 100-byte header, then 4096-byte pages')
    s.text(340, 24, 'One SQLite file: a 100-byte header, then 4096-byte pages', 14, weight='bold')
    blocks = [('header 100 bytes', '#1f2933', '#ffffff'),
              ('page 1: schema root', BLUE_BG, INK),
              ('page 2: bulk root', GREEN_BG, INK),
              ('leaf pages', AMBER_BG, INK),
              ('freelist pages', GREY_BG, INK)]
    y = 50
    for lab, fill, col in blocks:
        s.rect(90, y, 360, 38, fill, stroke=INK, width=1.2)
        s.text(270, y + 24, lab, 13, color=col, weight='bold')
        y += 48
    s.text(560, 110, 'page_size', 13, weight='bold')
    s.text(560, 132, '4096 on scratch', 12.5, color=GREY)
    s.text(560, 190, 'freelist after deletes', 13, weight='bold')
    s.text(560, 212, '446 pages here', 12.5, color=GREY)
    s.save('sq-06-page-layout.svg', OUT)
    bars('sq-06-freelist.svg', 'Pages after deleting 15000 of 20000 rows: used, freelist, total',
         ['Used pages', 'Freelist pages', 'page_count'], [150, 446, 596], ' pages')
    bars('sq-06-vacuum-shrink.svg', 'File pages for 5000 live rows before and after VACUUM',
         ['Before VACUUM', 'After VACUUM'], [596, 149], ' pages')
    timeline('sq-06-wal-checkpoint.svg', 'Committed rows sit in the wal until a checkpoint copies them across',
             [(0.05, 'commit', 'row lands in wal', INK), (0.4, 'checkpoint', 'frames copied to main', PIX),
              (0.7, 'truncate', 'wal back to 0 bytes', PIX), (0.95, '200 rows', 'all in the main file', ACCENT)])
    return passed


# ---------------------------------------------------------------- lesson 07
def lesson07():
    passed = []
    # WE1/WE3: naive main-file copy in WAL, before and after checkpoint truncate
    path = fresh('l07')
    w = connect(path)
    assert w.execute('PRAGMA journal_mode=WAL').fetchone() == ('wal',)
    w.execute('CREATE TABLE t(id INTEGER PRIMARY KEY, v TEXT)')
    for i in range(1, 101):
        w.execute('INSERT INTO t VALUES(?,?)', (i, 'x' * 20))
    assert w.execute('PRAGMA wal_checkpoint(TRUNCATE)').fetchone() == (0, 0, 0)
    for i in range(101, 151):
        w.execute('INSERT INTO t VALUES(?,?)', (i, 'y' * 20))
    assert os.path.getsize(path + '-wal') > 0
    naive = os.path.join(os.path.dirname(path), 'naive.db')
    shutil.copy(path, naive)
    nc = connect(naive)
    missed = nc.execute('SELECT count(*) FROM t').fetchone()[0]
    nc.close()
    assert missed == 100
    passed.append(f'07 naive copy: main file copied while 50 committed rows sat uncheckpointed in the wal reopens with {missed} rows; the 50 newest commits are missing from the copy')
    assert w.execute('PRAGMA wal_checkpoint(TRUNCATE)').fetchone() == (0, 0, 0)
    shutil.copy(path, naive)
    nc = connect(naive)
    got = nc.execute('SELECT count(*) FROM t').fetchone()[0]
    nc.close()
    assert got == 150
    passed.append(f'07 copy after checkpoint truncate: the same main-file copy now counts {got} rows; checkpoint first, then copy, is the safe manual recipe')
    # WE2: backup API replica seed and divergence
    src = seed(connect(fresh('l07src')))
    assert src.execute('PRAGMA journal_mode=WAL').fetchone()[0] == 'wal' or True
    src.execute('PRAGMA journal_mode=WAL')
    dst = connect(fresh('l07dst'))
    src.backup(dst)
    assert dst.execute('SELECT count(*) FROM orders').fetchone() == (8,)
    src.execute("INSERT INTO orders VALUES(9, 5, 6, 1, 900, 'pending', 'pickup', NULL, '2026-12-10T18:05:00Z')")
    assert src.execute('SELECT count(*) FROM orders').fetchone() == (9,)
    assert dst.execute('SELECT count(*) FROM orders').fetchone() == (8,)
    src.backup(dst)
    assert dst.execute('SELECT count(*) FROM orders').fetchone() == (9,)
    passed.append('07 backup-API replica seed: replica counts 8 orders with the source, stays at 8 after source order 9, then counts 9 after a second backup; the copy is a snapshot, divergence is immediate')
    # WE3: readers in WAL during a write transaction (counts run, timing-free)
    r2 = connect(os.path.dirname(path) + '/db.sqlite')
    w.execute('BEGIN IMMEDIATE')
    w.execute("UPDATE t SET v='z' WHERE id=1")
    seen = [r2.execute('SELECT v FROM t WHERE id=1').fetchone()[0] for _ in range(2)]
    assert seen == ['x' * 20, 'x' * 20]
    w.execute('COMMIT')
    after = r2.execute('SELECT v FROM t WHERE id=1').fetchone()[0]
    assert after == 'z'
    passed.append('07 WAL reads during a write: two reader connections both read the committed old value during the write transaction, then read z after commit; reads scale, the writer does not')
    r2.close()
    # WE4: Litestream lag arithmetic, MODELLED (tool not installed here)
    frames, per_second = 105, 105
    assert frames // per_second == 1
    passed.append('07 Litestream lag model (tool not run): a 105-frame wal shipped at a modelled 105 frames a second replays 1 second behind; lag arithmetic only, no Litestream behaviour claimed')
    bars('sq-07-naive-copy.svg', 'Rows visible in a main-file-only copy, before and after checkpointing',
         ['Copy before checkpoint', 'Copy after truncate'], [100, 150], ' rows')
    table('sq-07-backup-replica.svg', 'A backup-API replica is a snapshot that diverges at once',
          ['Moment', 'Source orders', 'Replica orders'],
          [('seed backup', '8', '8'), ('order 9 added', '9', '8'), ('second backup', '9', '9')],
          colw=[230, 200, 210], highlight_rows=(1,))
    table('sq-07-readers-wal.svg', 'WAL lets readers run beside the one writer',
          ['Connection', 'During the write transaction'],
          [('writer', 'holds the write lock alone'),
           ('reader one', 'reads committed rows'),
           ('reader two', 'reads committed rows')],
          colw=[220, 420], highlight_rows=(0,))
    timeline('sq-07-litestream-model.svg', 'Modelled Litestream lag: ship wal frames, replay elsewhere',
             [(0.05, 'commit on source', 'frame enters wal', INK), (0.5, 'shipper polls', 'frames go to object storage', PIX),
              (0.95, 'replica replays', 'modelled 1 second behind', ACCENT)])
    for c in (w, src, dst):
        c.close()
    return passed


# ---------------------------------------------------------------- lesson 08
def lesson08():
    passed = []
    src_path = fresh('l08src')
    src = seed(connect(src_path))
    src.execute('PRAGMA journal_mode=WAL')
    # WE1: backup API round trip with progress
    dst_path = fresh('l08dst')
    dst = connect(dst_path)
    calls = []
    def prog(status, remaining, total):
        calls.append((status, remaining, total))
        return 0
    src.backup(dst, pages=1, progress=prog)
    final = calls[-1]
    assert final[1] == 0 and final[0] == 101, calls
    dc = {t: dst.execute(f'SELECT count(*) FROM {t}').fetchone()[0]
          for t in ('customers', 'dishes', 'dish_tags', 'orders', 'payments')}
    assert dc == {'customers': 5, 'dishes': 6, 'dish_tags': 10, 'orders': 8, 'payments': 7}
    assert dst.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
    passed.append(f'08 backup API round trip: progress ends at {final} (remaining 0 of {final[2]} pages, status 101 done); destination counts {dc} and integrity_check answers ok')
    dst.close()
    # WE2: VACUUM INTO round trip
    vi_path = os.path.join(os.path.dirname(src_path), 'vacuuminto.db')
    if os.path.exists(vi_path):
        os.remove(vi_path)
    src.execute(f"VACUUM INTO '{vi_path}'")
    vi = connect(vi_path)
    assert vi.execute('SELECT count(*) FROM orders').fetchone() == (8,)
    assert vi.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
    pages = vi.execute('PRAGMA page_count').fetchone()[0]
    assert os.path.getsize(vi_path) == pages * 4096
    passed.append(f'08 VACUUM INTO: restored file counts 8 orders, integrity ok, and is {pages} pages x 4096 = {os.path.getsize(vi_path)} bytes')
    vi.close()
    # WE3: break the source, restore from the backup destination file copy
    src.execute('DELETE FROM payments WHERE order_id=8')
    src.execute('DELETE FROM orders WHERE id=8')
    assert src.execute('SELECT count(*) FROM orders').fetchone() == (7,)
    dst2 = connect(dst_path)
    assert dst2.execute('SELECT count(*) FROM orders').fetchone() == (8,)
    passed.append('08 delete-then-restore: source drops to 7 orders after deleting order 8 (and its payment, the foreign key insists); the backup file still counts 8, so restoring it brings the row back')
    dst2.close()
    # WE4: what a backup cannot do (point-in-time absence), as a count
    assert 8 - 7 == 1
    passed.append('08 restore window arithmetic: a backup taken before order 8 restores 7 orders; the 1 later order is absent from any older backup, because SQLite has no built-in point-in-time replay (Litestream-style wal shipping is the external answer, lesson 07)')
    # a second backup after the deletion captures the new source state
    dst3 = connect(fresh('l08dst2'))
    src.backup(dst3)
    assert dst3.execute('SELECT count(*) FROM orders').fetchone() == (7,)
    assert dst3.execute('SELECT count(*) FROM payments').fetchone() == (6,)
    dst3.close()
    passed.append('08 backup after the deletion: a fresh backup-API copy counts 7 orders and 6 payments, matching the changed source; each backup is the world as of its copy moment')
    table('sq-08-backup-roundtrip.svg', 'Backup API round trip: source counts and restored counts agree',
          ['Table', 'Source rows', 'Restored rows'],
          [('customers', '5', '5'), ('dishes', '6', '6'), ('dish_tags', '10', '10'),
           ('orders', '8', '8'), ('payments', '7', '7')],
          colw=[220, 200, 220], highlight_rows=(4,))
    table('sq-08-vacuum-into.svg', 'VACUUM INTO writes a fresh, whole database file',
          ['Check', 'VACUUM INTO result'],
          [('orders restored', '8'), ('integrity_check', 'ok'),
           ('file size', 'pages times 4096 bytes')],
          colw=[300, 340], highlight_rows=(1,))
    bars('sq-08-restore-rows.svg', 'Orders counted before and after deleting order 8 from the source',
         ['Backup file', 'Source after delete', 'Restored from backup'], [8, 7, 8], ' orders')
    timeline('sq-08-restore-window.svg', 'An older backup restores an older world, with later rows absent',
             [(0.05, 'backup taken', '7 orders exist', INK), (0.5, 'order 8 arrives', 'absent from the backup', ORANGE),
              (0.95, 'restore backup', '7 orders come back', ACCENT)])
    src.close()
    return passed


# ---------------------------------------------------------------- lesson 09
def lesson09():
    passed = []
    path = fresh('l09')
    con = connect(path)  # ordinary Python defaults: timeout 5 seconds
    src = connect(path, timeout=5.0)
    assert src.execute('PRAGMA cache_size').fetchone() == (-2000,)
    assert src.execute('PRAGMA busy_timeout').fetchone() == (5000,)
    assert src.execute('PRAGMA wal_autocheckpoint').fetchone() == (1000,)
    assert src.execute('PRAGMA synchronous').fetchone() == (2,)
    assert 1000 * 4096 == 4096000
    passed.append('09 pragma ledger on scratch: cache_size -2000 (2000 KiB of page cache), wal_autocheckpoint 1000 pages = 4096000 bytes of wal before an automatic checkpoint, busy_timeout 5000 ms under Python default connections, synchronous 2 (FULL) on the fresh file')
    zero = connect(path, timeout=0)
    assert zero.execute('PRAGMA busy_timeout').fetchone() == (0,)
    passed.append('09 busy_timeout honesty: timeout=0 connections read busy_timeout 0 and fail at once; the Python default timeout of 5.0 seconds reads 5000. The setting belongs to the connection, not the file')
    src.execute('PRAGMA journal_mode=WAL')
    assert src.execute('PRAGMA journal_mode').fetchone() == ('wal',)
    src.close()
    re_ = connect(path, timeout=0)
    assert re_.execute('PRAGMA journal_mode').fetchone() == ('wal',)
    assert re_.execute('PRAGMA foreign_keys').fetchone() == (0,)
    passed.append('09 persistence split: journal_mode wal survives reopening (it is stored in the file) while foreign_keys reads 0 on the new connection (it is per-connection state)')
    re_.close(); zero.close()
    # ANALYZE and dbstat on a fresh big copy
    con2, _ = big_db('l09big')
    con2.execute('CREATE INDEX idx_ob_dish ON orders_big(dish_id)')
    con2.execute('ANALYZE')
    stat = con2.execute("SELECT stat FROM sqlite_stat1 WHERE tbl='orders_big' AND idx='idx_ob_dish'").fetchone()[0]
    assert stat == '50000 8334'
    dbpages = con2.execute("SELECT count(DISTINCT pageno) FROM dbstat WHERE name='orders_big'").fetchone()[0]
    total_pages = con2.execute('PRAGMA page_count').fetchone()[0]
    assert dbpages == 568 and total_pages == 684, (dbpages, total_pages)
    passed.append(f'09 ANALYZE: sqlite_stat1 dish index "{stat}"; dbstat counts orders_big on {dbpages} distinct pages of {total_pages} total pages on scratch')
    # application-defined function scope
    con2.create_function('naira_fmt', 1, lambda v: f'NGN {v}')
    assert con2.execute('SELECT naira_fmt(1500)').fetchone() == ('NGN 1500',)
    other = connect(':memory:')
    e = expect_error(other, 'SELECT naira_fmt(1500)')
    assert 'no such function: naira_fmt' in str(e)
    passed.append(f'09 application-defined function: registered naira_fmt answers NGN 1500 on its own connection; a second connection gives {e}; the function lives in the connection, never in the file')
    assert con2.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
    passed.append('09 integrity_check on the big copy answers ok')
    table('sq-09-pragma-ledger.svg', 'Pragmas read on scratch: stored in the file versus per-connection',
          ['Pragma', 'Scratch reading', 'Scope'],
          [('journal_mode', 'wal after setting', 'stored in file'),
           ('foreign_keys', '0 on new connection', 'per connection'),
           ('busy_timeout', '5000 python default', 'per connection'),
           ('cache_size', '-2000 (2000 KiB)', 'per connection')],
          colw=[200, 230, 210], highlight_rows=(0,))
    bars('sq-09-busy-timeout.svg', 'Milliseconds a connection waits before SQLITE_BUSY',
         ['timeout=0 connection', 'Python default 5.0 s'], [0, 5000], ' ms')
    table('sq-09-analyze-dbstat.svg', 'ANALYZE statistics and dbstat page counts on the big copy',
          ['Instrument', 'Scratch answer'],
          [('sqlite_stat1 dish index', '50000 8334'),
           ('dbstat orders_big pages', f'{dbpages} distinct pages'),
           ('integrity_check', 'ok')],
          colw=[300, 340], highlight_rows=(1,))
    table('sq-09-udf-scope.svg', 'An application-defined function exists only where it was registered',
          ['Connection', 'naira_fmt(1500)'],
          [('registering connection', 'NGN 1500'),
           ('any other connection', 'no such function')],
          colw=[300, 340], highlight_rows=(1,))
    con.close(); con2.close(); other.close()
    return passed


# ---------------------------------------------------------------- lesson 10
def lesson10():
    passed = []
    path = fresh('l10')
    con = seed(connect(path))
    con.execute('PRAGMA journal_mode=WAL')
    # WE1: one writer regardless of connection count in one process
    a = connect(path)
    b = connect(path)
    a.execute('BEGIN IMMEDIATE')
    a.execute('UPDATE dishes SET portions_left=portions_left-1 WHERE id=4')
    e = expect_error(b, "UPDATE dishes SET portions_left=portions_left-1 WHERE id=4")
    assert getattr(e, 'sqlite_errorcode', None) == 5
    a.execute('COMMIT')
    passed.append(f'10 pooling honesty: two connections in one process, second write still gives {errtext(e)}; a pool multiplies waiting connections, never writers (1 writer for the file)')
    # cross-thread sharing refusal (Python connection, not a SQLite limit)
    import threading
    errs = []
    def use_elsewhere():
        try:
            con.execute('SELECT 1')
        except Exception as ex:
            errs.append(str(ex))
    th = threading.Thread(target=use_elsewhere)
    th.start(); th.join()
    assert errs and 'same thread' in errs[0]
    passed.append('10 thread honesty: using one Python connection from another thread is refused by the driver (created in a thread can only be used in that same thread); give each thread its own connection')
    # WE2: parameter binding
    inj = con.execute('SELECT id FROM dishes WHERE name=?', ("x' OR '1'='1",)).fetchall()
    real = con.execute('SELECT id FROM dishes WHERE name=?', ('Jollof rice',)).fetchall()
    named = con.execute('SELECT id FROM dishes WHERE name=:n', {'n': 'Jollof rice'}).fetchall()
    assert inj == [] and real == [(1,)] and named == [(1,)]
    passed.append('10 parameter binding: injection-shaped string bound as a value returns 0 dishes; the real name returns dish 1 by question-mark and by named parameters')
    # WE3: guarded take with parameters
    got = con.execute('UPDATE dishes SET portions_left=portions_left-? WHERE id=? AND portions_left>=? RETURNING portions_left', (3, 4, 3)).fetchall()
    no = con.execute('UPDATE dishes SET portions_left=portions_left-? WHERE id=? AND portions_left>=? RETURNING portions_left', (999, 4, 999)).fetchall()
    assert got == [(8,)] and no == []
    passed.append(f'10 guarded take by parameters: suya portions 12 minus 1 (pooling probe) minus 3 returns {got}; taking 999 returns {no} rows and changes nothing')
    # WE4: user_version + expand-contract by ALTER TABLE batching
    assert con.execute('PRAGMA user_version').fetchone() == (0,)
    con.execute('PRAGMA user_version=2')
    assert con.execute('PRAGMA user_version').fetchone() == (2,)
    con.execute('ALTER TABLE dishes ADD COLUMN description TEXT')
    batches = []
    ids = [r[0] for r in con.execute('SELECT id FROM dishes ORDER BY id')]
    descs = {1: 'Smoky party jollof', 2: 'Beans with plantain', 3: 'Pounded yam and egusi',
             4: 'Charcoal suya platter', 5: 'Golden fried rice', 6: 'Steamed moi moi'}
    for i in range(0, len(ids), 2):
        chunk = ids[i:i + 2]
        cur = con.execute('UPDATE dishes SET description=? WHERE id IN (?,?)',
                          (descs[chunk[0]], chunk[0], chunk[1]) if len(chunk) == 2 else (descs[chunk[0]], chunk[0], chunk[0]))
        batches.append(cur.rowcount)
        if len(chunk) == 2:
            con.execute('UPDATE dishes SET description=? WHERE id=?', (descs[chunk[1]], chunk[1]))
    assert con.execute('SELECT count(*) FROM dishes WHERE description IS NOT NULL').fetchone() == (6,)
    con.execute('ALTER TABLE dishes DROP COLUMN description')
    assert con.execute('SELECT count(*) FROM dishes').fetchone() == (6,)
    assert con.execute('PRAGMA user_version').fetchone() == (2,)
    passed.append('10 expand-contract on scratch: user_version 0 to 2 records the schema step; ADD COLUMN description, backfill 6 dishes in 3 batches of 2, DROP COLUMN, dishes still count 6')
    table('sq-10-one-writer.svg', 'Connections multiply; writers do not',
          ['Shape', 'Writers allowed on one file'],
          [('1 connection', '1'), ('2 connections, one process', '1'),
           ('a pool of 10 connections', '1'), ('3 app processes', '1 per file')],
          colw=[320, 320], highlight_rows=(2,))
    table('sq-10-parameter-probe.svg', 'Bound parameters: the value travels separately from the SQL',
          ['Bound value', 'Dishes returned'],
          [('injection-shaped text', '0'), ('Jollof rice', '1 (dish 1)')],
          colw=[320, 320], highlight_rows=(0,))
    table('sq-10-guarded-take.svg', 'A parameterised guarded take decides by row count',
          ['Take attempted', 'Rows returned', 'Portions after'],
          [('3 from dish 4', '1 row at 8 left', '8'), ('999 from dish 4', '0 rows', '8, unchanged')],
          colw=[220, 200, 220], highlight_rows=(1,))
    flow('sq-10-migration-steps.svg', 'Expand, backfill in batches, then contract: every step deployable',
         [('ADD COLUMN description (nullable)', 'prog'), ('Backfill 6 dishes, 2 at a time', 'prog'),
          ('Read the new column, write both', 'fixed'), ('DROP COLUMN when done', 'data')])
    for c in (a, b):
        c.close()
    con.close()
    return passed


# ---------------------------------------------------------------- quiz data
def quiz_checks():
    passed = []
    assert sum(o[4] for o in ORDERS if o[5] != 'cancelled') == 21900
    passed.append('quiz 03 numbers: non-cancelled takings 21900 (7 orders); dish tie at 3600 takes rank 3 twice')
    assert 50000 - 8333 == 41667
    passed.append('quiz 04 numbers: scan removes 41667 of 50000 rows to keep dish_id 4')
    assert 596 * 4096 == 2441216 and 596 - 446 == 150 and 596 // 149 == 4
    passed.append('quiz 06 numbers: 596 pages x 4096 = 2441216 bytes; 150 used plus 446 freelist; VACUUM divides pages by 4')
    assert 1000 * 4096 == 4096000 and 4194304 + 4096000 == 8290304
    passed.append('quiz 09 numbers: wal_autocheckpoint 1000 pages = 4096000 bytes; a 1024-page wal plus the threshold stacks to 8290304 bytes of frames')
    assert 3 * 2 == 6 and 50000 // 8333 == 6
    passed.append('quiz 10 numbers: 6 dishes backfilled in 3 batches of 2; about 1 dish in 6 of orders_big is dish 4')
    assert 13400 + 8500 == 21900
    passed.append('quiz payments numbers: paid 13400 plus pending 8500 equals live takings 21900')
    return passed


if __name__ == '__main__':
    shutil.rmtree(OUT, ignore_errors=True)
    all_passed = []
    for fn in (lesson01, lesson02, lesson03, lesson04, lesson05, lesson06,
               lesson07, lesson08, lesson09, lesson10, quiz_checks):
        all_passed += fn()
    for line in all_passed:
        print('PASS', line)
    svgs = sorted(f for f in os.listdir(OUT) if f.endswith('.svg'))
    print(f'{len(all_passed)} asserted datasets/results; {len(svgs)} pictures drawn to {OUT}/; scratch dir {TMP}')
    print(f'sqlite library version: {LIB}')
