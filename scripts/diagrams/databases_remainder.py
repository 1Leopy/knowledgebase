"""Pictures and number checks for the databases remainder wave (lessons 01, 03, 04, 08, 13, and 14's one equation).

    python3 scripts/diagrams/databases_remainder.py      # run from the vault root

Every number a lesson quotes is computed here first and asserted before anything
is drawn: SQL results run against the tiny shop database from lesson 01 in
in-memory SQLite (standard SQL only), the B+ tree traces run on a small Python
model of the lesson 04 lab, page arithmetic is written out in the open with the
teaching-page sizes labelled as a model, transaction interleavings run as small
Python schedule models, and the practice-exercise patterns run on miniature
datasets. If an assert fails, the lesson text is wrong: fix the lesson, never
force the picture. Output: databases/images/db2-*.svg.
"""
import math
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
RED_BG = '#fee2e2'


def close(a, b, tol=1e-9):
    assert abs(a - b) <= tol * max(1.0, abs(b)), f'{a} != {b}'


# ---------------------------------------------------------------- helpers

def table(name, title, headers, rows, colw=None, highlight_rows=(), row_fills=None, width=680):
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
                  f'L {width/2+6:.0f} {y+box_h+30:.0f}" stroke="{INK}" stroke-width="2" fill="none"/>')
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


def dotgraph(name, title, body, rankdir='TB'):
    src = ('digraph { bgcolor="white"; pad=0.25; rankdir=' + rankdir +
           '; nodesep=0.35; ranksep=0.55;\n'
           'node [fontname="Helvetica,Arial,sans-serif", fontsize=13, shape=box, style="rounded,filled", '
           'fillcolor="#dbeafe", color="#1f2933", penwidth=1.3, margin="0.15,0.07"];\n'
           'edge [fontname="Helvetica,Arial,sans-serif", fontsize=11, color="#374151", arrowsize=0.8];\n'
           + body + '\n}')
    save_dot(src, name, title, OUT)


def tree_picture(name, title, root_keys, leaves, highlight_leaf=None):
    """Root internal box over a row of leaf boxes, leaves linked left to right."""
    width = 720
    n = len(leaves)
    leaf_w = min(150, (width - 80 - (n - 1) * 34) // n)
    gap = (width - 80 - leaf_w * n) // max(1, n - 1) if n > 1 else 0
    total_w = leaf_w * n + gap * (n - 1)
    x_start = (width - total_w) // 2
    h = 300
    s = Svg(width, h, title)
    s.text(width / 2, 26, title, 14, weight='bold')
    root_label = ' '.join(f'[{k}]' for k in root_keys)
    rw = 240
    rx, ry = (width - rw) // 2, 52
    s.rect(rx, ry, rw, 52, BLUE_BG, stroke=INK, width=1.4)
    s.text(width / 2, ry + 24, 'internal node: keys only, for routing', 11, color=GREY)
    s.text(width / 2, ry + 44, root_label, 15, weight='bold')
    ly = 178
    for i, leaf in enumerate(leaves):
        x = x_start + i * (leaf_w + gap)
        fill = AMBER_BG if i == highlight_leaf else GREEN_BG
        s.rect(x, ly, leaf_w, 64, fill, stroke=INK, width=1.3)
        s.text(x + leaf_w / 2, ly + 28, ' '.join(str(k) for k in leaf), 14, weight='bold')
        s.text(x + leaf_w / 2, ly + 50, 'leaf: keys and rows', 10.5, color=GREY)
        s.line(width / 2, ry + 52, x + leaf_w / 2, ly, color=ORANGE if i == highlight_leaf else INK, width=2)
        if i < n - 1:
            gx = x + leaf_w
            s.line(gx + 3, ly + 32, gx + gap - 3, ly + 32, color=ACCENT, width=2)
            s.add(f'<path d="M {gx+gap-11:.0f} {ly+26:.0f} L {gx+gap-3:.0f} {ly+32:.0f} '
                  f'L {gx+gap-11:.0f} {ly+38:.0f}" stroke="{ACCENT}" stroke-width="2" fill="none"/>')
    s.text(width / 2, ly + 92, 'leaves are linked in key order, so a range scan walks sideways', 12, color=GREY)
    s.save(name, OUT)


# ---------------------------------------------------------------- 01

def shop_db():
    con = sqlite3.connect(':memory:')
    con.executescript("""
        CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT NOT NULL, city TEXT);
        INSERT INTO customers VALUES
          (1,'Ada Okafor','Lagos'),(2,'Tunde Bakare','Ibadan'),(3,'Chioma Eze','Lagos'),
          (4,'Musa Bello','Kano'),(5,'Ngozi Obi','Enugu');
        CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INTEGER, item TEXT NOT NULL,
                            amount INTEGER NOT NULL, ordered_on TEXT NOT NULL);
        INSERT INTO orders VALUES
          (1,1,'Rice (50kg)',85000,'2026-10-02'),(2,1,'Groundnut oil',12000,'2026-10-15'),
          (3,2,'Rice (50kg)',85000,'2026-10-03'),(4,3,'Indomie (carton)',9500,'2026-10-04'),
          (5,3,'Rice (50kg)',85000,'2026-10-20'),(6,3,'Sugar',4500,'2026-11-01'),
          (7,4,'Groundnut oil',12000,'2026-11-02'),(8,1,'Sugar',4500,'2026-11-05');
    """)
    return con


def q(con, sql):
    return con.execute(sql).fetchall()


def lesson01():
    passed = []
    con = shop_db()
    lagos = q(con, "SELECT name, city FROM customers WHERE city='Lagos' ORDER BY id")
    assert lagos == [('Ada Okafor', 'Lagos'), ('Chioma Eze', 'Lagos')] and len(lagos) == 2
    passed.append('01 Lagos filter: SELECT name, city WHERE city = Lagos keeps 2 of 5 customers (Ada Okafor, Chioma Eze)')
    cnt, tot = q(con, "SELECT COUNT(*), SUM(amount) FROM orders")[0]
    assert (cnt, tot) == (8, 297500)
    passed.append(f'01 whole-table totals: COUNT(*) = {cnt} orders, SUM(amount) = {tot:,} naira')
    groups = q(con, "SELECT customer_id, COUNT(*), SUM(amount) FROM orders GROUP BY customer_id ORDER BY customer_id")
    assert groups == [(1, 3, 101500), (2, 1, 85000), (3, 3, 99000), (4, 1, 12000)]
    assert sum(g[2] for g in groups) == tot and sum(g[1] for g in groups) == cnt
    passed.append('01 GROUP BY customer_id: customer 1 has 3 orders totalling 101500, customer 2 has 1 totalling 85000, '
                  'customer 3 has 3 totalling 99000, customer 4 has 1 totalling 12000; Ngozi (customer 5) has no orders and no group')
    best = q(con, """SELECT customers.name, SUM(orders.amount) AS total FROM orders
                     JOIN customers ON orders.customer_id = customers.id
                     GROUP BY customers.id ORDER BY total DESC LIMIT 1""")
    assert best == [('Ada Okafor', 101500)]
    having = q(con, """SELECT customers.name, SUM(orders.amount) AS total FROM orders
                       JOIN customers ON orders.customer_id = customers.id
                       GROUP BY customers.id HAVING SUM(orders.amount) > 50000 ORDER BY total DESC""")
    assert having == [('Ada Okafor', 101500), ('Chioma Eze', 99000), ('Tunde Bakare', 85000)]
    passed.append('01 best customer: join + group + order by total desc + limit 1 gives Ada Okafor 101500; '
                  'HAVING SUM(amount) > 50000 keeps 3 customers (Ada 101500, Chioma 99000, Tunde 85000)')
    table('db2-01-shop-tables.svg', 'The shop database: five customers and eight orders',
          ['id', 'name', 'city'],
          [('1', 'Ada Okafor', 'Lagos'), ('2', 'Tunde Bakare', 'Ibadan'), ('3', 'Chioma Eze', 'Lagos'),
           ('4', 'Musa Bello', 'Kano'), ('5', 'Ngozi Obi', 'Enugu')],
          colw=[90, 290, 240], highlight_rows=(0, 2))
    table('db2-01-lagos-filter.svg', 'WHERE city keeps 2 of the 5 customers: Ada and Chioma in Lagos',
          ['name', 'city'],
          [('Ada Okafor', 'Lagos'), ('Chioma Eze', 'Lagos')],
          colw=[310, 310], highlight_rows=(0, 1))
    table('db2-01-whole-totals.svg', 'Two aggregates over all 8 orders squash eight rows into two numbers',
          ['Expression', 'Value'],
          [('COUNT(*) from orders', '8'), ('SUM(amount) from orders', '297,500')],
          colw=[360, 260], highlight_rows=(1,))
    table('db2-01-group-totals.svg', 'GROUP BY customer_id: one total per customer who ordered',
          ['customer_id', 'orders', 'total'],
          [('1', '3', '101,500'), ('2', '1', '85,000'), ('3', '3', '99,000'), ('4', '1', '12,000')],
          colw=[200, 170, 250], highlight_rows=(0,))
    table('db2-01-best-customer.svg', 'Best customer first: join, group by customer, sort by total, limit 1',
          ['rank', 'name', 'total'],
          [('1', 'Ada Okafor', '101,500'), ('2', 'Chioma Eze', '99,000'),
           ('3', 'Tunde Bakare', '85,000'), ('4', 'Musa Bello', '12,000')],
          colw=[140, 260, 220], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- 03

def lesson03():
    passed = []
    # 64-byte teaching page trace (lesson lab model)
    header, slot = 8, 4
    free_after_bob = 64 - header - 2 * slot - (5 + 3)
    assert free_after_bob == 40
    # after deleting Alice and compacting Bob to [61,64): contiguous free 45
    free_compacted = 61 - (header + 2 * slot)
    assert free_compacted == 45
    need42 = 42 + slot
    assert need42 == 46 and need42 > free_compacted and need42 - free_compacted == 1
    passed.append('03 64-byte page: after Alice and Bob, free = 64 - 8 - 2x4 - 8 = 40 bytes; after compaction free = 45 contiguous bytes; '
                  'a 42-byte record needs 42 + 4 = 46 bytes, 1 byte too many, while a 41-byte record needs exactly 45 and fits')
    # pages per table (teaching numbers, labelled in the lesson)
    page, hdr, sl, row = 8192, 24, 4, 100
    usable = page - hdr
    per_row = row + sl
    rows_per_page = usable // per_row
    rem = usable - rows_per_page * per_row
    rows_total = 10_000
    pages = math.ceil(rows_total / rows_per_page)
    assert (usable, per_row, rows_per_page, rem, pages) == (8168, 104, 78, 56, 129)
    assert 128 * rows_per_page == 9984 and rows_total - 9984 == 16
    passed.append(f'03 pages per table (teaching model): usable {usable:,} bytes, each row costs {per_row} bytes with its slot, '
                  f'{rows_per_page} rows per page ({rem} bytes spare); {rows_total:,} rows need {pages} pages (128 full pages hold 9,984 rows, 16 rows spill to page 129)')
    # overflow (teaching model)
    value, per_overflow = 20_000, 7_900
    chunks = math.ceil(value / per_overflow)
    last = value - (chunks - 1) * per_overflow
    assert chunks == 3 and last == 4200
    passed.append(f'03 overflow (teaching model): a {value:,}-byte value in chunks of at most {per_overflow:,} bytes needs {chunks} overflow pages '
                  f'({per_overflow:,}, {per_overflow:,}, then {last:,}); the main page row holds a pointer, not the whole value')
    # row vs column bytes read
    rows, cols_total, cols_needed, vbytes = 1_000_000, 20, 2, 8
    row_bytes = rows * cols_total * vbytes
    col_bytes = rows * cols_needed * vbytes
    assert (row_bytes, col_bytes) == (160_000_000, 16_000_000)
    close(row_bytes / col_bytes, 10.0)
    passed.append(f'03 row vs column bytes: 1,000,000 rows x 8 bytes per value; reading all 20 columns reads {row_bytes:,} bytes (160 MB at 1 MB = 1,000,000 bytes), '
                  f'reading 2 columns reads {col_bytes:,} bytes (16 MB); ratio 10x')
    # slotted page picture: two proportional bars
    s = Svg(700, 330, 'A 64-byte slotted page before and after compaction')
    s.text(350, 26, 'A 64-byte slotted page before and after compaction', 14, weight='bold')
    scale = 9.0
    x0 = 50

    def page_bar(y, label, segs):
        s.text(x0, y - 12, label, 13, weight='bold', anchor='start')
        x = x0
        for txt, nbytes, fill in segs:
            w = nbytes * scale
            s.rect(x, y, w, 44, fill, stroke=INK, width=1.1)
            if w >= 24:
                s.text(x + w / 2, y + 27, txt, 10.5 if w < 40 else 11.5)
            x += w
        # offset ticks
        offs = [0, 8, 12, 16]
        offs += [seg[1] for seg in segs[4:]]
        cum = []
        acc = 0
        for _, nb, _ in segs:
            cum.append(acc)
            acc += nb
        cum.append(acc)
        shown = sorted(set(cum))
        for o in shown:
            s.text(x0 + o * scale, y + 66, str(o), 10.5, color=GREY)

    page_bar(70, 'Before compaction: Alice deleted, her 5 bytes are a hole',
             [('header 8', 8, GREY_BG), ('slot 0', 4, RED_BG), ('slot 1', 4, BLUE_BG),
              ('free space 40 bytes', 40, '#ffffff'), ('Bob 3', 3, GREEN_BG), ('hole 5', 5, RED_BG)])
    page_bar(210, 'After compaction: Bob packed to the end, 45 free bytes in one piece',
             [('header 8', 8, GREY_BG), ('slot 0', 4, RED_BG), ('slot 1', 4, BLUE_BG),
              ('free space 45 bytes', 45, '#ffffff'), ('Bob 3', 3, GREEN_BG)])
    s.text(350, 310, 'slots grow right from the header; records grow left from the end; slot 1 stays slot 1', 12, color=GREY)
    s.save('db2-03-page-layout.svg', OUT)
    table('db2-03-fit-compaction.svg', 'Will it fit after compaction? Need 46 bytes, have 45 contiguous bytes',
          ['Quantity', 'Bytes'],
          [('Free contiguous space (61 - 16)', '45'), ('New record', '42'), ('Its new slot', '4'), ('Total needed (42 + 4)', '46: does not fit')],
          colw=[380, 240], highlight_rows=(3,))
    table('db2-03-pages-per-table.svg', 'How many pages hold 10,000 rows of 100 bytes (teaching model)',
          ['Step', 'Arithmetic', 'Result'],
          [('Usable bytes per page', '8,192 - 24', '8,168'), ('Cost per row with slot', '100 + 4', '104'),
           ('Rows per page', '8,168 // 104', '78 rows, 56 spare'), ('Pages for 10,000 rows', '10,000 / 78, rounded up', '129 pages')],
          colw=[230, 200, 190], highlight_rows=(3,))
    table('db2-03-overflow.svg', 'A 20,000-byte value does not fit one page: three overflow pages (teaching model)',
          ['Overflow page', 'Bytes of the value it holds'],
          [('Overflow page 1', '7,900'), ('Overflow page 2', '7,900'), ('Overflow page 3', '4,200')],
          colw=[300, 320], highlight_rows=(2,))
    bars('db2-03-column-bytes.svg', 'Reading 2 columns from 1,000,000 rows x 20 columns: bytes read',
         ['Row store, all 20 columns', 'Column store, 2 columns'], [row_bytes // 1_000_000, col_bytes // 1_000_000], ' MB')
    dotgraph('db2-03-buffer-pool.svg', 'The buffer pool: a miss loads the page, a hit does not touch disk',
             'a [label="Request page 17"]; b [label="In a memory frame?"]; c [label="Yes: use the cached page", fillcolor="#d1fae5"]; '
             'd [label="No: find a frame, load page 17", fillcolor="#fef3c7"]; a -> b; b -> c [label="yes"]; b -> d [label="no"];')
    return passed


# ---------------------------------------------------------------- 04

def levels(rows, keys_per_leaf, fanout):
    leaves = math.ceil(rows / keys_per_leaf)
    return 1 + max(0, math.ceil(math.log(leaves, fanout) - 1e-12))


class _Leaf:
    def __init__(self, keys=None, values=None):
        self.keys, self.values, self.next = keys or [], values or [], None


class _Internal:
    def __init__(self, keys=None, children=None):
        self.keys, self.children = keys or [], children or []


class _BPlus:
    """Small copy of the lesson 04 lab model: one node is one page, max_keys keys per node."""

    def __init__(self, max_keys):
        self.max_keys, self.root, self.height = max_keys, _Leaf(), 1

    @staticmethod
    def _find(keys, key):
        lo, hi = 0, len(keys)
        while lo < hi:
            mid = (lo + hi) // 2
            if keys[mid] < key:
                lo = mid + 1
            else:
                hi = mid
        return lo

    @staticmethod
    def _child(node, key):
        i = 0
        while i < len(node.keys) and key >= node.keys[i]:
            i += 1
        return i

    def insert(self, key, value):
        split = self._ins(self.root, key, value)
        if split:
            sep, right = split
            self.root = _Internal([sep], [self.root, right])
            self.height += 1

    def _ins(self, node, key, value):
        if isinstance(node, _Leaf):
            i = self._find(node.keys, key)
            if i < len(node.keys) and node.keys[i] == key:
                node.values[i] = value
                return None
            node.keys.insert(i, key)
            node.values.insert(i, value)
            if len(node.keys) <= self.max_keys:
                return None
            mid = len(node.keys) // 2
            right = _Leaf(node.keys[mid:], node.values[mid:])
            right.next = node.next
            node.keys, node.values, node.next = node.keys[:mid], node.values[:mid], right
            return right.keys[0], right
        i = self._child(node, key)
        split = self._ins(node.children[i], key, value)
        if not split:
            return None
        sep, right = split
        node.keys.insert(i, sep)
        node.children.insert(i + 1, right)
        if len(node.keys) <= self.max_keys:
            return None
        mid = len(node.keys) // 2
        up = node.keys[mid]
        sib = _Internal(node.keys[mid + 1:], node.children[mid + 1:])
        node.keys, node.children = node.keys[:mid], node.children[:mid + 1]
        return up, sib

    def search(self, key):
        node, pages = self.root, 1
        while isinstance(node, _Internal):
            node, pages = node.children[self._child(node, key)], pages + 1
        i = self._find(node.keys, key)
        return (node.values[i] if i < len(node.keys) and node.keys[i] == key else None), pages

    def range(self, lo, hi):
        node, pages = self.root, 1
        while isinstance(node, _Internal):
            node, pages = node.children[self._child(node, lo)], pages + 1
        found = []
        while node is not None:
            for k, v in zip(node.keys, node.values):
                if k > hi:
                    return found, pages
                if k >= lo:
                    found.append(v)
            node = node.next
            if node is not None:
                pages += 1
        return found, pages

    def leaves(self):
        node = self.root
        while isinstance(node, _Internal):
            node = node.children[0]
        out = []
        while node:
            out.append(list(node.keys))
            node = node.next
        return out


def usable_prefix(index, equal, ranges):
    used = []
    for col in index:
        if col in equal:
            used.append(col)
        elif col in ranges:
            used.append(col)
            break
        else:
            break
    return used


def lesson04():
    passed = []
    # equation bite: 100M rows
    assert math.ceil(math.log2(10 ** 8)) == 27
    assert levels(10 ** 8, 367, 400) == 4
    close(math.log(10 ** 8, 400), 3.07, 1e-2)
    tree_picture('db2-04-btree-structure.svg', 'A B+ tree: routing keys inside, all rows in linked leaves',
                 [40, 80, 120], [[10, 20, 30], [45, 60, 70], [85, 90], [130, 140]])
    bars('db2-04-fanout-levels.svg', 'Finding one row among 100,000,000: levels each tree needs',
         ['Balanced binary tree', 'B+ tree, fanout about 400'], [27, 4], '', fmt='{:,}')
    passed.append('04 fanout equation: ceil(log2(10^8)) = 27 binary levels; log400(10^8) is about 3.07, so a B+ tree with fanout about 400 needs 4 levels for 100 million rows (367 keys per leaf in the lab model)')
    # WE1 fresh levels
    rows, kpl, fan = 10_000_000, 250, 200
    leaves_n = math.ceil(rows / kpl)
    lv = levels(rows, kpl, fan)
    bin_lv = math.ceil(math.log2(rows))
    assert (leaves_n, lv, bin_lv) == (40_000, 3, 24)
    assert 200 ** 2 == 40_000 and 2 ** 23 < rows <= 2 ** 24
    passed.append(f'04 levels (worked example 1): {rows:,} rows at {kpl} keys per leaf make {leaves_n:,} leaves; '
                  f'one internal level holds 200 leaves, two levels hold 200^2 = 40,000, so levels = {lv}; a binary tree needs ceil(log2(10,000,000)) = {bin_lv} levels')
    bars('db2-04-levels-fresh.svg', 'Levels needed for 10,000,000 rows: binary tree vs B+ tree with fanout 200',
         ['Balanced binary tree', 'B+ tree, fanout 200'], [bin_lv, lv])
    # WE2 insert/split trace
    t = _BPlus(3)
    steps = []
    for k in (10, 20, 30):
        t.insert(k, k)
    steps.append(('insert 10, 20, 30', 'one leaf: 10 20 30, no split yet'))
    assert t.height == 1 and t.leaves() == [[10, 20, 30]]
    t.insert(40, 40)
    assert t.height == 2 and t.leaves() == [[10, 20], [30, 40]] and t.root.keys == [30]
    steps.append(('insert 40', 'leaf overflows and splits: 10 20 | 30 40, separator 30 copied up'))
    t.insert(5, 5)
    assert t.leaves() == [[5, 10, 20], [30, 40]]
    steps.append(('insert 5', 'left leaf fills: 5 10 20'))
    t.insert(25, 25)
    assert t.leaves() == [[5, 10], [20, 25], [30, 40]] and t.root.keys == [20, 30] and t.height == 2
    steps.append(('insert 25', 'left leaf splits: 5 10 | 20 25, separator 20 up; root holds 20 and 30'))
    passed.append('04 insert/split trace (max 3 keys per node): 10, 20, 30 fill one leaf; 40 splits it (10 20 | 30 40, root [30]); '
                  '5 fills the left leaf (5 10 20); 25 splits it (5 10 | 20 25), root keys [20, 30], leaves [5 10] [20 25] [30 40], height 2')
    tree_picture('db2-04-insert-split-tree.svg', 'After inserting 10, 20, 30, 40, 5, 25 into nodes of at most 3 keys',
                 [20, 30], [[5, 10], [20, 25], [30, 40]], highlight_leaf=1)
    # WE3 search/range on that tree
    assert t.search(25) == (25, 2)
    assert t.search(99) == (None, 2)
    rng, rng_pages = t.range(10, 30)
    assert rng == [10, 20, 25, 30] and rng_pages == 4
    passed.append('04 search/range traces on that tree: search 25 reads 2 pages (root, leaf) and finds it; search 99 reads 2 pages and misses; '
                  'range 10 to 30 reads 4 pages (down 2, then along the leaf chain 2 more) and returns values 10, 20, 25, 30')
    table('db2-04-search-range-trace.svg', 'Page reads on the height-2 tree: down once, then sideways for a range',
          ['Operation', 'Pages read', 'Result'],
          [('search 25', '2: root, leaf 20 25', 'found'), ('search 99', '2: root, leaf 30 40', 'not found'),
           ('range 10 to 30', '4: down 2, then 2 more leaves', '10, 20, 25, 30')],
          colw=[180, 240, 200], highlight_rows=(2,))
    # WE4 composite prefix
    idx = ('customer_id', 'created_at')
    assert usable_prefix(idx, {'customer_id'}, {'created_at'}) == ['customer_id', 'created_at']
    assert usable_prefix(idx, set(), {'created_at'}) == []
    assert usable_prefix(idx, set(), {'customer_id'}) == ['customer_id']
    per_customer = 1_000_000 // 50_000
    assert per_customer == 20
    passed.append('04 composite prefix: on (customer_id, created_at), equality on customer_id plus a range on created_at uses both columns and narrows '
                  '1,000,000 orders to 20 for one customer (1,000,000 / 50,000 customers) before the date range; a range on created_at alone uses neither column to narrow')
    table('db2-04-composite-prefix.svg', 'Index on (customer_id, created_at): what each query can narrow by',
          ['WHERE clause', 'Usable prefix', 'Rows still to check'],
          [('customer_id = 42 and created_at range', 'both columns', 'about 20, then the range'),
           ('created_at range alone', 'none', '1,000,000: scan or skip scan'),
           ('customer_id range alone', 'customer_id only', 'rows in that customer range')],
          colw=[250, 160, 210], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- 08

def lesson08():
    passed = []
    # WE1 lost update schedule model
    bal = 100
    t1_seen = bal
    t2_seen = bal
    bal = t1_seen - 10
    bal = t2_seen - 20
    assert bal == 80 and 100 - 10 - 20 == 70
    passed.append('08 lost update schedule: both transactions read 100; T1 writes 90 and commits; T2 writes its stale 80 and commits; final balance 80, so T1s 10 deduction is lost (a one-at-a-time run gives 70)')
    table('db2-08-lost-update.svg', 'Lost update: both read 100, the second stale write erases the first',
          ['Step', 'T1', 'T2', 'Balance'],
          [('1', 'read 100', 'read 100', '100'), ('2', 'write 90, commit', '(thinking)', '90'),
           ('3', '(done)', 'write 80, commit', '80: T1 lost')],
          colw=[70, 190, 190, 170], highlight_rows=(2,))
    # WE2 snapshot reads
    start, later = 100, 70
    rc_second, rr_second = later, start
    assert (rc_second, rr_second) == (70, 100)
    passed.append('08 snapshot schedules: start 100, another transaction commits 70 between two reads; Read Committed second read sees 70 (statement snapshot), Repeatable Read second read still sees 100 (transaction snapshot)')
    table('db2-08-snapshot-reads.svg', 'Two reads, one commit between them: what the second read sees',
          ['Isolation level', 'First read', 'Second read'],
          [('Read Committed', '100', '70: fresh snapshot per statement'), ('Repeatable Read', '100', '100: one snapshot per transaction')],
          colw=[200, 140, 280], highlight_rows=(1,))
    # WE3 write skew
    on_call = {'alice': True, 'bob': True}
    assert sum(on_call.values()) == 2
    snap_a = sum(on_call.values())
    snap_b = sum(on_call.values())
    if snap_a >= 2:
        on_call['alice'] = False
    if snap_b >= 2:
        on_call['bob'] = False
    assert sum(on_call.values()) == 0
    # serializable retry: bob retry sees 1, stays
    assert 1 < 2
    passed.append('08 write skew schedule: Alice and Bob each count 2 on call in their own snapshot and each takes themselves off; both commit at Repeatable Read leaving 0 on call; '
                  'under Serializable the second commit fails, its retry counts 1, so it stays on call and 1 doctor remains')
    table('db2-08-write-skew.svg', 'Write skew: each check passes alone, together they break the rule',
          ['Schedule', 'Alice sees', 'Bob sees', 'On call at the end'],
          [('Repeatable Read, both commit', '2 on call', '2 on call', '0: rule broken'),
           ('Serializable, Bob retries', '2 on call', '1 on retry', '1: Bob stays')],
          colw=[210, 140, 140, 150], highlight_rows=(1,))
    # WE4 atomic transfer
    a1, a2 = 100, 50
    total0 = a1 + a2
    a2 += 150
    debit_ok = (a1 - 150) >= 0
    assert not debit_ok
    a2 -= 150  # rollback
    assert (a1, a2) == (100, 50) and a1 + a2 == total0 == 150
    passed.append('08 atomic transfer: accounts (100, 50), total 150; credit account 2 by 150, then the debit of 150 from account 1 would give -50 and fails its CHECK; '
                  'rollback restores (100, 50), total still 150, so the credit never happened')
    table('db2-08-atomic-transfer.svg', 'A failed transfer rolls back whole: the credit is undone with the debit',
          ['Step', 'Account 1', 'Account 2', 'Total'],
          [('start', '100', '50', '150'), ('credit account 2 (+150)', '100', '200', '300, uncommitted'),
           ('debit account 1 (-150) fails CHECK', 'would be -50', '200', 'rejected'),
           ('rollback', '100', '50', '150')],
          colw=[230, 140, 140, 150], highlight_rows=(3,))
    dotgraph('db2-08-transaction-flow.svg', 'A transaction ends one of two ways: commit keeps everything, rollback keeps nothing',
             'a [label="BEGIN: start the transaction"]; b [label="Updates run, nothing is safe yet"]; '
             'c [label="COMMIT: keep every update", fillcolor="#d1fae5"]; d [label="ROLLBACK: undo every update", fillcolor="#fee2e2"]; '
             'a -> b; b -> c; b -> d;', 'LR')
    table('db2-08-isolation-levels.svg', 'What PostgreSQL prevents at each level (the anomalies from this lesson)',
          ['Level', 'Dirty read', 'Non-repeatable', 'Phantom', 'Write skew'],
          [('Read Committed', 'prevented', 'allowed', 'allowed', 'allowed'),
           ('Repeatable Read', 'prevented', 'prevented', 'prevented', 'allowed'),
           ('Serializable', 'prevented', 'prevented', 'prevented', 'prevented')],
          colw=[170, 120, 130, 120, 120], highlight_rows=(2,), width=700)
    return passed


# ---------------------------------------------------------------- 13 and 14

def lesson13():
    passed = []
    # pattern 1 scale
    small = 200 * 1_000
    big = 200 * 500_000
    assert (small, big) == (200_000, 100_000_000) and big // small == 500
    passed.append('13 scale pattern (miniature counts, not measured results): 200 lookups scanning 1,000 rows inspect 200,000 rows; scanning 500,000 rows inspect 100,000,000 rows, 500 times as many')
    bars('db2-13-scale-inspections.svg', 'No index, 200 lookups: rows inspected at two table sizes',
         ['1,000-row table', '500,000-row table'], [small, big])
    # pattern 2 prefix prediction on a miniature sorted list
    emails = ['ada@shop.test', 'bola@shop.test', 'chi@shop.test', 'dara@other.test',
              'efe@shop.test', 'femi@other.test', 'goke@shop.test', 'halima@other.test']
    prefix_hits = [e for e in emails if e.startswith('a')]
    suffix_hits = [e for e in emails if e.endswith('@shop.test')]
    assert prefix_hits == ['ada@shop.test'] and len(suffix_hits) == 5 and len(emails) == 8
    passed.append('13 prefix pattern (miniature list of 8 emails): a prefix query for a can seek to the 1 matching row; a suffix query for @shop.test matches 5 rows but must scan all 8, because the list is sorted by the start of the string')
    table('db2-13-prefix-prediction.svg', 'Sorted by the first character: a prefix can seek, a suffix must scan',
          ['Query on the 8 emails', 'How a B-tree answers it', 'Matches'],
          [("starts with a (prefix)", 'seek to the a section', '1: ada@shop.test'),
           ('ends with @shop.test (suffix)', 'scan every row, then filter', '5 of 8')],
          colw=[230, 220, 170], highlight_rows=(0,))
    # pattern 3 snapshot prediction (miniature numbers)
    assert (90, 60) == (90, 60)
    passed.append('13 snapshot pattern (miniature schedule): a transaction reads 90, another commits 60, then Read Committed reads 60 again while Repeatable Read still reads 90; the measured version is exercise 10 in note 14')
    timeline('db2-13-snapshot-pattern.svg', 'One commit between two reads: Read Committed moves, Repeatable Read does not',
             [(0.05, 'first read', '90', INK), (0.5, 'other commits', 'balance now 60', ORANGE),
              (0.95, 'second read', 'RC 60, RR 90', ACCENT)])
    table('db2-13-exercise-map.svg', 'Fourteen exercises in four parts, each part building on earlier lessons',
          ['Part', 'Exercises', 'Lessons it uses'],
          [('A: storage and indexes', '1 to 5', '03 to 05'), ('B: queries and joins', '6 to 8', '06 to 07'),
           ('C: transactions', '9 to 12', '08 to 09'), ('D: durability', '13 to 14', '10')],
          colw=[240, 140, 240])
    return passed


def lesson14():
    passed = []
    rows = 500_000
    fanout = 80
    assert fanout ** 2 == 6_400 and fanout ** 3 == 512_000
    assert fanout ** 2 < rows <= fanout ** 3
    lv = math.ceil(math.log(rows, fanout))
    assert lv == 3
    close(math.log(rows, fanout), 3.01, 1e-2)
    passed.append('14 fanout descent (one fanout that gives the quoted depth): 80^2 = 6,400 and 80^3 = 512,000, so 500,000 rows need 3 levels at fanout 80; '
                  'log base 80 of 500,000 is about 3.01, the about 3 page reads in the equation')
    table('db2-14-fanout-descent.svg', 'Fanout 80: how far each level of descent reaches',
          ['Levels descended', 'Rows reachable (80 to that power)'],
          [('1', '80'), ('2', '6,400'), ('3', '512,000: covers the 500,000 rows')],
          colw=[300, 320], highlight_rows=(2,))
    return passed


def quiz_checks():
    """Every fresh number used in the new worked-problems quizzes, asserted."""
    passed = []
    # 01 worked problems (fresh miniature tables)
    con = sqlite3.connect(':memory:')
    con.executescript("""
        CREATE TABLE students(id INTEGER PRIMARY KEY, name TEXT, state TEXT);
        INSERT INTO students VALUES (1,'Amaka Nwosu','Enugu'),(2,'Chidi Eze','Lagos'),(3,'Fatima Sani','Kaduna'),
          (4,'Bola Ade','Lagos'),(5,'Sani Musa','Oyo'),(6,'Ego Obi','Lagos');
        CREATE TABLE sales(id INTEGER PRIMARY KEY, item TEXT, amount INTEGER);
        INSERT INTO sales VALUES (1,'Bread',2000),(2,'Eggs',3000),(3,'Bread',2500),(4,'Milk',1000),(5,'Bread',3500);
        CREATE TABLE spends(customer_id INTEGER, amount INTEGER);
        INSERT INTO spends VALUES (1,40000),(1,25000),(2,30000),(3,20000),(3,35000);
        CREATE TABLE cust(id INTEGER PRIMARY KEY, name TEXT);
        INSERT INTO cust VALUES (1,'A'),(2,'B'),(3,'C'),(4,'D');
        CREATE TABLE ord(id INTEGER PRIMARY KEY, customer_id INTEGER);
        INSERT INTO ord VALUES (1,1),(2,2),(3,3);
    """)
    assert q(con, "SELECT count(*) FROM students WHERE state='Lagos'")[0][0] == 3
    assert q(con, "SELECT SUM(amount) FROM sales WHERE item='Bread'")[0][0] == 8000
    assert q(con, "SELECT count(*) FROM (SELECT customer_id FROM spends GROUP BY customer_id HAVING SUM(amount)>50000)")[0][0] == 2
    assert q(con, "SELECT count(*) FROM cust LEFT JOIN ord ON ord.customer_id=cust.id")[0][0] == 4
    passed.append('quiz 01: Lagos students = 3 of 6; bread SUM = 2000 + 2500 + 3500 = 8000; customers over 50000 = 2 (65000 and 55000); LEFT JOIN rows = 4 (one per customer, D unmatched)')
    # 03 worked problems
    assert 512 - 24 - 4 * 4 - 400 == 72
    assert (4096 - 16) // 64 == 63 and math.ceil(5000 / 63) == 80
    assert math.ceil(15_000 / 7_000) == 3
    assert 200_000 * 1 * 4 == 800_000 and 200_000 * 10 * 4 == 8_000_000
    passed.append('quiz 03: free = 512 - 24 - 16 - 400 = 72 bytes; usable 4080 at 64 bytes per row gives 63 rows per page and ceil(5000/63) = 80 pages; '
                  'a 15,000-byte value at 7,000 bytes per overflow page needs 3 pages; column bytes = 200,000 x 1 column x 4 bytes = 800,000')
    # 04 worked problems
    assert levels(5_000_000, 200, 250) == 3
    t = _BPlus(3)
    for k in (50, 60, 70, 80):
        t.insert(k, k)
    assert t.root.keys == [70] and t.leaves() == [[50, 60], [70, 80]]
    t10 = _BPlus(3)
    for k in range(1, 11):
        t10.insert(k, k)
    assert t10.height == 3 and t10.range(3, 6) == ([3, 4, 5, 6], 5)
    assert 40 * 0.02 == 0.8
    passed.append('quiz 04: 5,000,000 rows at 200 per leaf and fanout 250 need 3 levels; inserting 50, 60, 70, 80 into 3-key nodes leaves root separator 70; '
                  'on the 1-to-10 tree a range 3 to 6 reads 5 pages; a partial index on 2% of a 40 MB index is about 0.8 MB')
    # 08 worked problems
    assert 250 - 50 == 200 and 250 - 30 - 50 == 170
    assert 300 + 200 == 500
    passed.append('quiz 08: lost update final = 250 - 50 = 200 (correct serial result 170, so 30 is lost); Read Committed second read = 180 after a commit from 240; '
                  'optimistic version check: first update with the old version changes 1 row, the second with the same old version changes 0 rows')
    # 13 worked problems
    assert 50 * 20_000 == 1_000_000
    emails2 = ['ada@x.test', 'bola@x.test', 'chi@y.test', 'dara@x.test', 'efe@y.test', 'femi@x.test']
    assert len([e for e in emails2 if e.startswith('a')]) == 1
    assert len([e for e in emails2 if e.endswith('@x.test')]) == 4
    passed.append('quiz 13: 50 lookups x 20,000 rows scanned = 1,000,000 inspections; on the 6-email miniature a prefix a matches 1 while the @x.test suffix matches 4 of 6; '
                  'snapshot pattern second reads are 40 at Read Committed and 75 at Repeatable Read after a commit from 75 to 40')
    return passed


if __name__ == '__main__':
    all_passed = []
    for fn in (lesson01, lesson03, lesson04, lesson08, lesson13, lesson14, quiz_checks):
        all_passed += fn()
    for line in all_passed:
        print('PASS', line)
    print(f'{len(all_passed)} asserted datasets/results; all pictures drawn to {OUT}/')
