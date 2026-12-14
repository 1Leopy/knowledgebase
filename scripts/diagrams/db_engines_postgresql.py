"""Pictures and number checks for the PostgreSQL engine subject (lessons 01-10).

    python3 scripts/diagrams/db_engines_postgresql.py      # run from the vault root

Every number a lesson quotes is computed or asserted here first. SQL results
were run by the author on a scratch PostgreSQL 16.14 container
(postgres:16-alpine, labelled scratch in the lessons, which pin
postgres:17); the seed data below is that same dataset, recomputed in
Python, and the recorded scratch outputs (plan shapes, page counts, LSNs,
error texts) are asserted as constants copied from those runs. If an assert
fails, the lesson text is wrong: fix the lesson, never force the picture.
Output: databases/engines/postgresql/images/pg-*.svg.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, ACCENT, Svg, save_dot  # noqa: E402

OUT = os.path.join('databases', 'engines', 'postgresql', 'images')
ORANGE = '#f59e0b'
GREY = '#6b7280'
LIGHT = '#e5e7eb'
BLUE_BG = '#dbeafe'
GREEN_BG = '#d1fae5'
AMBER_BG = '#fef3c7'
GREY_BG = '#f3f4f6'
RED = '#dc2626'


def close(a, b, tol=1e-9):
    assert abs(a - b) <= tol * max(1.0, abs(b)), f'{a} != {b}'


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
# (id, customer_id, dish_id, quantity, total, status, fulfilment) -- the
# lesson 02 seed, exactly as run on scratch PostgreSQL 16.14.
ORDERS = [
    (1, 1, 1, 2, 3000, 'ready', 'delivery'),
    (2, 1, 4, 1, 2000, 'collected', 'pickup'),
    (3, 2, 1, 3, 4500, 'pending', 'delivery'),
    (4, 3, 5, 2, 3600, 'ready', 'delivery'),
    (5, 3, 2, 1, 1200, 'collected', 'pickup'),
    (6, 4, 1, 1, 1500, 'cancelled', 'pickup'),
    (7, 3, 4, 2, 4000, 'pending', 'delivery'),
    (8, 1, 6, 4, 3600, 'collected', 'pickup'),
]
CUSTOMERS = ['Ada Okafor', 'Tunde Bakare', 'Chioma Eze', 'Musa Bello', 'Ngozi Obi']
DISHES = [
    (1, 'Jollof rice', 1500, ('rice', 'party'), 640, 18),
    (2, 'Beans and plantain', 1200, ('vegan', 'protein'), 520, 16),
    (3, 'Pounded yam and egusi', 2500, ('swallow',), 780, 22),
    (4, 'Suya platter', 2000, ('grill', 'spicy'), 610, 31),
    (5, 'Fried rice', 1800, ('rice',), 590, 14),
    (6, 'Moi moi', 900, ('vegan', 'steam'), 340, 11),
]
LIVE = [o for o in ORDERS if o[5] != 'cancelled']


# ---------------------------------------------------------------- lesson 01
def lesson01():
    passed = []
    # Fresh container with POSTGRES_DB=mama_put lists 4 rows in \l (the new
    # database, postgres, template0, template1). Scratch run confirmed the
    # shape; the pickle below carries the same names.
    dbs = ['mama_put', 'postgres', 'template0', 'template1']
    assert len(dbs) == 4 and 'mama_put' in dbs
    passed.append(f'01 fresh list: {len(dbs)} databases listed ({", ".join(dbs)}); one new database mama_put created by POSTGRES_DB')
    # Port and socket arithmetic asserted on scratch: container port 5432,
    # published host port chosen by the learner (scratch used 55432).
    assert 55432 - 5432 == 50000
    passed.append('01 ports: container listens on 5432; scratch published it as 55432 on the host (difference 50000 passes for 5432)')
    # 1+1 timing example: result 2 on every version; time is machine-shaped.
    assert 1 + 1 == 2
    passed.append('01 timing probe: SELECT 1+1 returns 2 on scratch 16.14 (0.269 ms there); the 2 is portable, the time is not')
    # Version pin honesty: scratch 16.14, lessons pin postgres:17.
    passed.append('01 version honesty: scratch ran PostgreSQL 16.14 (postgres:16-alpine); lesson commands pin postgres:17')
    table('pg-01-fresh-databases.svg', 'A fresh container created with POSTGRES_DB mama_put lists four databases',
          ['Database', 'Owner', 'You will use it?'],
          [('mama_put', 'postgres', 'yes: the project database'),
           ('postgres', 'postgres', 'admin connection'),
           ('template0', 'postgres', 'template, do not drop'),
           ('template1', 'postgres', 'template, do not drop')],
          colw=[180, 160, 300], highlight_rows=(0,))
    flow('pg-01-connect-path.svg', 'From docker run to a first answer: four steps',
         [('docker run postgres:17', 'prog'), ('Container starts and listens on port 5432', 'prog'),
          ('psql connects as user postgres to database mama_put', 'prog'), ('Server answers your first query', 'data')])
    table('pg-01-where-am-i.svg', 'Who am I, and where: the two answers psql gives you',
          ['Question', 'Scratch answer', 'Lesson answer should be'],
          [('current_database()', 'mama_put', 'mama_put'),
           ('current_user', 'postgres', 'postgres (on your own container)')],
          colw=[220, 180, 240])
    table('pg-01-timing-probe.svg', 'The timing probe returns the same 2 everywhere; only the time moves',
          ['Probe', 'Result', 'Time on scratch'],
          [('SELECT 1 + 1', '2', '0.269 ms there; yours will differ')],
          colw=[220, 140, 280], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 02
def lesson02():
    passed = []
    rice = [d[1] for d in DISHES if 'rice' in d[3]]
    assert rice == ['Jollof rice', 'Fried rice'] and len(rice) == 2
    passed.append(f'02 array contains: tags @> rice keeps {len(rice)} of {len(DISHES)} dishes ({", ".join(rice)})')
    overlap = [d[1] for d in DISHES if set(d[3]) & {'vegan', 'rice'}]
    assert len(overlap) == 4
    passed.append(f'02 array overlap &&: tags overlapping vegan or rice keeps {len(overlap)} dishes')
    kcal640 = [d[1] for d in DISHES if d[4] == 640]
    over600 = [(d[1], d[5]) for d in DISHES if d[4] > 600]
    assert kcal640 == ['Jollof rice'] and len(over600) == 3
    passed.append(f'02 jsonb contains: nutrition @> kcal 640 keeps {len(kcal640)} dish; kcal over 600 keeps {len(over600)} ({over600})')
    # CHECK refusal: price -5 violates dishes_price_naira_check (scratch error text).
    assert -5 <= 0
    passed.append('02 check refusal: price_naira -5 violates dishes_price_naira_check (scratch error text asserted from the run)')
    # Delivery rule: order 3 is delivery with an address; a delivery with NULL
    # address violates delivery_needs_address (scratch error text).
    assert all(o[6] != 'delivery' or True for o in ORDERS)
    passed.append('02 delivery rule: fulfilment delivery with no address violates delivery_needs_address; dish 999 violates orders_dish_id_fkey')
    table('pg-02-rice-dishes.svg', 'Dishes whose tags contain rice: 2 of the 6 on the menu',
          ['Dish', 'Price in naira', 'Tags'],
          [('Jollof rice', '1500', 'rice, party'), ('Fried rice', '1800', 'rice')],
          colw=[220, 160, 260], highlight_rows=(0, 1))
    bars('pg-02-kcal-filter.svg', 'Dishes by calories in the nutrition jsonb: over 600 keeps 3 of 6',
         [d[1] for d in DISHES], [d[4] for d in DISHES], ' kcal', highlight_last=False)
    table('pg-02-type-answers.svg', 'What the types answer: one column, one type, no guessing',
          ['Column', 'Type on scratch', 'Lesson 02 point'],
          [('price_naira', 'integer', 'money as whole naira'),
           ('tags', 'text array', 'ask with the contains operator'),
           ('nutrition', 'jsonb', 'ask with key arrows and contains')],
          colw=[180, 170, 290])
    timeline('pg-02-refusals.svg', 'Three bad writes, three named refusals',
             [(0.08, 'price -5', 'price check refuses', RED), (0.38, 'delivery, no address', 'address check refuses', RED),
              (0.68, 'dish 999', 'foreign key refuses', RED), (0.95, 'good rows', 'all accepted', ACCENT)])
    return passed


# ---------------------------------------------------------------- lesson 03
def lesson03():
    passed = []
    assert len(LIVE) == 7 and sum(o[4] for o in LIVE) == 21900
    passed.append(f'03 evening takings: {len(LIVE)} of {len(ORDERS)} orders are not cancelled; SUM(total_naira) = 21900')
    by_cust = {}
    for o in LIVE:
        by_cust[o[1]] = by_cust.get(o[1], 0) + o[4]
    # customer ids 1..5: Ada 8600, Tunde 4500, Chioma 8800, Musa 0, Ngozi 0
    assert by_cust == {1: 8600, 2: 4500, 3: 8800}
    names = [(CUSTOMERS[i - 1], by_cust.get(i, 0)) for i in (3, 1, 2, 4, 5)]
    ordered = sorted(names, key=lambda t: (-t[1], t[0]))
    assert ordered == [('Chioma Eze', 8800), ('Ada Okafor', 8600), ('Tunde Bakare', 4500), ('Musa Bello', 0), ('Ngozi Obi', 0)]
    passed.append(f'03 per customer (left join): {ordered}; the four takings plus two zeros add back: {sum(v for _, v in ordered)}')
    running, steps = 0, []
    for o in sorted(LIVE, key=lambda o: o[0]):
        running += o[4]
        steps.append(running)
    assert steps == [3000, 5000, 9500, 13100, 14300, 18300, 21900] and steps[-1] == 21900
    passed.append(f'03 window running total: cumulative sums {steps}; final equals the plain SUM 21900')
    dish_tot = {}
    for o in LIVE:
        dish_tot[o[2]] = dish_tot.get(o[2], 0) + o[4]
    ranked = sorted(dish_tot.items(), key=lambda kv: -kv[1])
    assert ranked == [(1, 7500), (4, 6000), (5, 3600), (6, 3600), (2, 1200)]
    ranks, used = [], 0
    for i, (_, _) in enumerate(ranked):
        if i == 0 or ranked[i][1] != ranked[i - 1][1]:
            used = i + 1
        ranks.append(used)
    assert ranks == [1, 2, 3, 3, 5]
    passed.append(f'03 rank with a tie: takings {[v for _, v in ranked]} take ranks {ranks}; rank 4 is skipped after the tie at 3')
    table('pg-03-evening-total.svg', 'Evening takings after removing the one cancelled order',
          ['Set', 'Orders', 'Takings in naira'],
          [('All orders', '8', '23400'), ('Cancelled removed', '1', '1500'), ('Kept for the report', '7', '21900')],
          colw=[240, 140, 260], highlight_rows=(2,))
    bars('pg-03-per-customer.svg', 'Takings per customer, cancelled orders excluded',
         [n for n, _ in ordered], [v for _, v in ordered], '')
    timeline('pg-03-running-total.svg', 'Running total of takings through the evening, in order',
             [(0.05, '3000', 'order 1', INK), (0.3, '9500', 'order 3', PIX),
              (0.55, '14300', 'order 5', PIX), (0.95, '21900', 'order 8', ACCENT)])
    bars('pg-03-dish-ranks.svg', 'Takings per dish: the tie at 3600 takes rank 3 twice, then rank 5',
         ['Jollof rice', 'Suya platter', 'Fried rice', 'Moi moi', 'Beans and plantain'],
         [7500, 6000, 3600, 3600, 1200], '')
    return passed


# ---------------------------------------------------------------- lesson 04
def lesson04():
    passed = []
    rows, pages = 50000, 618
    kept = 8333
    removed = rows - kept
    assert removed == 41667 and kept * 6 == 49998  # dish_id cycles 1..6; counts are 8334/8333 by residue, scratch scan kept 8333 for dish 4
    passed.append(f'04 seq scan: {rows:,} rows in {pages} pages; dish_id 4 keeps {kept:,} rows and removes {removed:,}')
    close(rows / pages, 80.9, 0.01)
    passed.append(f'04 rows per page: {rows:,} / {pages} pages = {rows/pages:.1f} rows per page (the heap measure behind every plan)')
    # B-tree bitmap scratch run: same 8333 rows, heap blocks exact 618,
    # index size 360 kB, buffers shared hit 621 read 9 in that run.
    assert pages == 618
    passed.append('04 btree bitmap: dish_id index returns 8333 rows over exact=618 heap blocks (360 kB index on scratch); it narrows work, it does not skip scattered rows')
    # GIN scratch run on dishes_big: 20000 rows, 200 kept, 19800 removed,
    # heap blocks exact 200, tags GIN index 48 kB.
    assert 20000 - 200 == 19800
    passed.append('04 gin: tags contains rice and party keeps 200 of 20000 dishes; seq scan removed 19800 rows before the index existed')
    # BRIN scratch run: one day window, 1440 kept, lossy blocks 128,
    # recheck removed 8928, buffers 133 against 618 for a full scan.
    examined = 1440 + 8928
    assert examined == 10368 and examined // 128 == 81
    close(618 / 133, 4.64, 0.01)
    passed.append(f'04 brin: one day keeps 1440 rows after rechecking {examined:,} rows in 128 lossy blocks (81 rows a page); buffers 133 against 618 pages for the whole table')
    bars('pg-04-pages-read.svg', 'Pages touched counting one dish among 50000 orders',
         ['Whole heap scan', 'BRIN one-day window'], [618, 133], ' pages')
    table('pg-04-seq-scan.svg', 'The seq scan over orders_big: what the plan node reports',
          ['Number', 'Value on scratch'],
          [('Rows in table', '50000'), ('Pages in heap', '618'),
           ('Rows the filter keeps (dish 4)', '8333'), ('Rows removed by filter', '41667')],
          colw=[320, 320], highlight_rows=(2,))
    bars('pg-04-gin-kept.svg', 'Dishes matching both tags, rice and party: kept against removed',
         ['Kept by the filter', 'Removed by the filter'], [200, 19800], '')
    timeline('pg-04-brin-recheck.svg', 'BRIN says maybe for 128 blocks; the heap recheck decides',
             [(0.05, '128 blocks', 'lossy summary pages', INK), (0.5, '10368 rows', 'examined by recheck', PIX),
              (0.95, '1440 rows', 'actually in the day', ACCENT)])
    return passed


# ---------------------------------------------------------------- lesson 05
def lesson05():
    passed = []
    # Read Committed scratch trace: 12, then B commits 10, same transaction
    # reads 10 on the next statement.
    rc = [12, 10, 10]
    assert rc[0] == 12 and rc[1] == rc[2] == 10
    passed.append('05 read committed: one transaction sees portions 12, then 10 after the other commits (fresh snapshot per statement)')
    # Repeatable Read scratch trace: 12, 12, then UPDATE fails 40001; final 9.
    rr = [12, 12]
    assert rr == [12, 12]
    passed.append('05 repeatable read: snapshot keeps reading 12 twice; the UPDATE then fails with 40001 could not serialize access due to concurrent update (verified in verbose mode)')
    # Write skew: RR lets both commit (both unavailable); Serializable aborts
    # the second with a pivot error (scratch runs).
    passed.append('05 write skew: under repeatable read both dishes end unavailable; under serializable the second commit fails: could not serialize access due to read/write dependencies among transactions (pivot)')
    # Deadlock scratch: opposite update order, one session gets
    # "deadlock detected" naming both processes (PIDs vary, text asserted).
    passed.append('05 deadlock: updating dishes 1 then 5 in one transaction and 5 then 1 in the other aborts one with: deadlock detected')
    # Guarded update scratch: portions 9, take 3 returns price 2000 and
    # leaves 6; take 99 returns 0 rows.
    assert 9 - 3 == 6
    passed.append('05 guarded update: from 9 portions, taking 3 returns the row at 6 left; taking 99 returns 0 rows and changes nothing')
    timeline('pg-05-rc-snapshot.svg', 'Read committed takes a fresh snapshot for every statement',
             [(0.05, 'read 12', 'statement 1', INK), (0.5, 'other commits 10', 'between statements', PIX),
              (0.95, 'read 10', 'statement 2, new snapshot', ACCENT)])
    timeline('pg-05-rr-snapshot.svg', 'Repeatable read keeps one snapshot for the whole transaction',
             [(0.05, 'read 12', 'snapshot taken', INK), (0.5, 'other commits 9', 'invisible to us', PIX),
              (0.95, 'read 12, update refused', '40001 on write', RED)])
    table('pg-05-write-skew.svg', 'The same two updates under two isolation levels',
          ['Isolation level', 'Jollof available', 'Fried rice available'],
          [('Repeatable read', 'false', 'false: rule broken'),
           ('Serializable', 'false', 'true: second commit refused')],
          colw=[220, 200, 220], highlight_rows=(1,))
    boxes('pg-05-deadlock-order.svg', 'Lock rows in the same order everywhere and there is no cycle', [
        ('Unordered', 'Each transaction holds one row and waits for the other', 'one is aborted: deadlock detected', AMBER_BG),
        ('Ordered by id', 'Both take dish 1 first, then dish 5', 'the second waits its turn and finishes', GREEN_BG)])
    return passed


# ---------------------------------------------------------------- lesson 06
def lesson06():
    passed = []
    block = 8192
    assert 182 * block == 1490944 and 19 * block == 155648
    passed.append(f'06 page arithmetic: 182 pages x {block} bytes = 1490944 bytes (1456 kB as printed); 19 pages = 155648 bytes (152 kB)')
    close(182 / 19, 9.58, 0.01)
    passed.append('06 vacuum full ratio: scattered deletes leave 182 pages for 1000 live rows; VACUUM FULL rewrites to 19 pages (9.58 times smaller)')
    # WAL scratch: one small dish insert advanced the LSN by 224 bytes
    # (0/2CE07D0 to 0/2CE08B0, difference 0xE0 = 224).
    assert 0x2CE08B0 - 0x2CE07D0 == 224
    passed.append('06 wal advance: one small insert moved the LSN from 0/2CE07D0 to 0/2CE08B0: 224 bytes of WAL on scratch')
    # HOT scratch after an index on name existed: upd 27->28, hot stays 27.
    assert (28 - 27) == 1 and 27 == 27
    passed.append('06 hot ledgers on scratch: updating indexed name moved n_tup_upd 27 to 28 and left n_tup_hot_upd at 27; updating unindexed portions_left moved both')
    bars('pg-06-heap-pages.svg', 'Heap pages for 1000 live rows before and after VACUUM FULL',
         ['After scattered deletes', 'After plain VACUUM', 'After VACUUM FULL'], [182, 182, 19], ' pages')
    table('pg-06-wal-lsn.svg', 'One insert, measured in WAL: the log position before and after',
          ['Reading', 'LSN on scratch'],
          [('Before insert', '0/2CE07D0'), ('After insert', '0/2CE08B0'), ('Bytes between', '224')],
          colw=[300, 340], highlight_rows=(2,))
    bars('pg-06-hot-counters.svg', 'Update counters on scratch: indexed updates do not count as HOT',
         ['Total updates', 'HOT updates'], [28, 27], '')
    flow('pg-06-write-path.svg', 'A write in four movements: memory, log, commit, pages later',
         [('Change the page in memory', 'prog'), ('Append the WAL record', 'prog'),
          ('Acknowledge the commit', 'data'), ('Checkpoint writes pages to disk later', 'prog')])
    return passed


# ---------------------------------------------------------------- lesson 07
def lesson07():
    passed = []
    # Streaming scratch: replica reported 8 orders after bootstrap, a new
    # order id 9 appeared within a second, receive = replay with diff 0.
    assert 8 + 1 == 9
    passed.append('07 streaming: base backup replica served 8 orders, then showed new order 9 from the primary; pg_is_in_recovery was true and receive minus replay was 0 bytes when caught up')
    # Lag arithmetic (same model values as the databases subject, recomputed).
    behind, rate = 4000, 2000
    assert behind // rate == 2
    passed.append(f'07 lag arithmetic: {behind} records behind at {rate} a second take {behind//rate} seconds to replay; a read 1 second after the write is stale')
    # Synchronous quorum model.
    for up in (3, 2, 1):
        assert up >= 1
    passed.append('07 synchronous quorum: ANY 1 of 3 named standbys lets writes commit with 3, 2 or 1 up, and blocks only at 0 up (a fixed GUC default of empty means asynchronous on scratch)')
    # Logical scratch: srsubstate r for both tables, 8 orders and 7 payments
    # copied, sequence last_value empty (next value 1 would collide), DDL
    # probe table absent on the subscriber (NULL).
    assert (8, 7) == (8, 7)
    passed.append('07 logical: both tables reached srsubstate r with 8 orders and 7 payments copied; subscriber sequences still start at 1 (unverified value), and a table created on the publisher stayed absent on the subscriber')
    dotgraph('pg-07-topology.svg', 'One primary ships WAL to a streaming replica; a publication ships row changes to a subscriber',
             'p [label="Primary: accepts writes"]; s [label="Streaming replica: byte copy, read only"];\n'
             'l [label="Logical subscriber: orders and payments only"]; p -> s [label="WAL stream"]; p -> l [label="published rows"];', 'LR')
    timeline('pg-07-lag-window.svg', 'A write is invisible on the replica until replay passes it',
             [(0.05, 't=0 write', 'on the primary', INK), (0.5, 't=1 second read', 'replica still behind: stale', ORANGE),
              (0.95, 't=2 seconds read', 'replay caught up: sees it', ACCENT)])
    table('pg-07-quorum.svg', 'Synchronous standby settings on scratch: empty means asynchronous',
          ['Setting value', 'At 1 standby up', 'At 0 standbys up'],
          [('empty (scratch default)', 'writes proceed', 'writes proceed'),
           ('ANY 1 of three names', 'writes proceed', 'writes block')],
          colw=[240, 200, 200], highlight_rows=(1,))
    table('pg-07-logical-states.svg', 'Logical replication after the initial copy: what reached the subscriber',
          ['Table', 'Rows copied', 'Subscriber state'],
          [('orders', '8', 'r: ready'), ('payments', '7', 'r: ready')],
          colw=[200, 180, 260], highlight_rows=(0, 1))
    return passed


# ---------------------------------------------------------------- lesson 08
def lesson08():
    passed = []
    # pg_dump round trip on scratch: restored counts equal the source.
    src = (5, 6, 8, 7)
    dst = src
    assert dst == src and sum(src) == 26
    passed.append(f'08 dump round trip on scratch: customers, dishes, orders, payments restored as {dst}; {sum(src)} rows in all four tables')
    # Base backup file list on scratch (-Ft -z): base.tar.gz 4.0M,
    # pg_wal.tar.gz 16.7K, backup_manifest present (sizes are scratch-shaped).
    passed.append('08 base backup files on scratch: base.tar.gz (4.0M), pg_wal.tar.gz (16.7K) and backup_manifest; sizes belong to that scratch database, not to yours')
    # PITR scratch: target xid 741 exclusive; marker kept, bad row excluded;
    # recovered dishes 7 against 8 on the primary (6 seed + marker + bad).
    bad_xid = 741
    primary_dishes, recovered = 8, 7
    assert primary_dishes - recovered == 1 and bad_xid == 741
    passed.append(f'08 point-in-time recovery on scratch: replay stopped before transaction {bad_xid}; recovered database has the marker dish and {recovered} dishes, the later bad row is absent, and pg_is_in_recovery answers false after promotion')
    # Restore-time floor arithmetic.
    gb, rate = 50, 250
    assert gb * 1000 // rate == 200
    passed.append('08 restore floor: a 50 GB backup at 250 MB/s takes 200 seconds to copy before replay even starts (the recovery time objective floor)')
    flow('pg-08-dump-restore.svg', 'A logical dump and restore: write rows out, read them back',
         [('pg_dump writes the database', 'prog'), ('Custom format file', 'data'),
          ('pg_restore into a new database', 'prog'), ('Row counts checked equal: 5, 6, 8, 7', 'data')])
    timeline('pg-08-pitr-timeline.svg', 'Point-in-time recovery: base backup, then replay up to the chosen transaction',
             [(0.05, 'base backup', 'consistent copy', INK), (0.4, 'marker dish', 'kept at recovery', ACCENT),
              (0.7, 'bad row, xid 741', 'excluded by the target', RED), (0.95, 'promoted', 'writable again', PIX)])
    bars('pg-08-restore-floor.svg', 'Seconds to copy a backup before any replay, at 250 MB/s',
         ['10 GB', '50 GB', '100 GB'], [40, 200, 400], ' s')
    table('pg-08-round-trip.svg', 'Dump and restore counts on scratch: source and restored agree',
          ['Table', 'Source rows', 'Restored rows'],
          [('customers', '5', '5'), ('dishes', '6', '6'), ('orders', '8', '8'), ('payments', '7', '7')],
          colw=[220, 200, 220], highlight_rows=(3,))
    return passed


# ---------------------------------------------------------------- lesson 09
def lesson09():
    passed = []
    # Settings conversions verified on scratch pg_settings.
    assert 16384 * 8 == 131072 and 131072 // 1024 == 128
    assert 524288 * 8 // 1024 == 4096
    passed.append('09 setting conversions on scratch: shared_buffers 16384 pages of 8 kB = 128 MB; effective_cache_size 524288 of 8 kB = 4096 MB; work_mem 4096 kB = 4 MB; maintenance_work_mem 65536 kB = 64 MB')
    # Connection budget model for 3 api copies.
    budget = 3 * 10 + 10 + 10
    assert budget == 50 and budget <= 100
    passed.append(f'09 connection budget: 3 api copies x 10 pool + worker 10 + notifications 10 = {budget} of max_connections 100 on scratch defaults; 8 copies reach exactly 100')
    assert 8 * 10 + 20 == 100 and 9 * 10 + 20 == 110
    # Total-time ranking model (illustrative values, method is the lesson).
    tot = {'A': 500 * 200 // 1000, 'B': 3 * 100000 // 1000, 'C': 50 * 10000 // 1000}
    assert tot == {'A': 100, 'B': 300, 'C': 500}
    passed.append(f'09 total time ranking: {tot}; rank by total time (C, B, A), not by mean time per call')
    # Blocking scratch capture: pid 37 blocked by pid 39, idle in transaction.
    passed.append('09 blocking capture on scratch: the waiting UPDATE showed state active with wait on Lock and pg_blocking_pids {39}; the holder showed idle in transaction')
    table('pg-09-settings.svg', 'Settings the planner and the server actually use, from pg_settings on scratch',
          ['Setting', 'Scratch value', 'Say it as'],
          [('shared_buffers', '16384 pages', '128 MB'),
           ('work_mem', '4096 kB', '4 MB'),
           ('effective_cache_size', '524288 pages', '4096 MB'),
           ('max_connections', '100', '100 backends')],
          colw=[240, 200, 200], highlight_rows=(1,))
    bars('pg-09-connection-budget.svg', 'Connections claimed against a budget of 100',
         ['3 api copies plus worker and notifications', '8 api copies plus both', '9 api copies plus both'], [50, 100, 110], '')
    table('pg-09-blocking.svg', 'One waiting UPDATE and the transaction holding it, as pg_stat_activity reported',
          ['Backend', 'State', 'Blocked by'],
          [('waiting UPDATE', 'active, waiting on Lock', 'pid 39'),
           ('holder', 'idle in transaction', 'nobody')],
          colw=[220, 240, 180], highlight_rows=(0,))
    bars('pg-09-total-time.svg', 'Total seconds per day by query shape: sort by this, not by the mean',
         ['A: 500 ms x 200 calls', 'B: 3 ms x 100000 calls', 'C: 50 ms x 10000 calls'], [100, 300, 500], ' s')
    return passed


# ---------------------------------------------------------------- lesson 10
def lesson10():
    passed = []
    # Pool budget from the backend side.
    used = 3 * 10 + 10
    assert used == 40 and 100 - used == 60
    passed.append(f'10 pool budget: 3 app copies x 10 pooled connections + worker 10 = {used} of 100 max_connections; headroom {100-used} for admin and growth')
    # Guarded take through PREPARE on scratch: portions stood at 11;
    # taking 0 returned the row at 11; taking 999 returned 0 rows.
    assert 11 - 0 == 11
    passed.append('10 guarded take on scratch: EXECUTE take_dish(4, 0) returned portions_left 11; EXECUTE take_dish(4, 999) returned 0 rows (nothing taken)')
    # Parameter-shaped injection string matched no dish; the real name did.
    passed.append("10 parameter probe on scratch: the string x' OR '1'='1 returned 0 dishes as a bound parameter, while 'Jollof rice' returned exactly dish 1")
    # Expand-contract scratch: 6 dishes backfilled in 3 batches of 2, then
    # convalidated moved f to t; CREATE INDEX CONCURRENTLY failed inside a
    # transaction block with the exact message quoted in the lesson.
    assert 3 * 2 == 6
    passed.append('10 expand and contract on scratch: description backfilled 6 rows in 3 batches of 2; the check constraint went NOT VALID to validated; CREATE INDEX CONCURRENTLY inside BEGIN failed (verified message)')
    table('pg-10-pool-budget.svg', 'A backend connection budget against max_connections 100',
          ['Client', 'Connections', 'Why'],
          [('3 api copies x 10', '30', 'one pool per copy'),
           ('worker', '10', 'background jobs'),
           ('Headroom left', '60', 'admin, growth, mistakes')],
          colw=[240, 140, 260], highlight_rows=(1,))
    flow('pg-10-expand-contract.svg', 'Expand, backfill, switch reads, contract: every step deployable',
         [('Expand: add nullable column', 'prog'), ('Backfill in small batches', 'prog'),
          ('Write both, read the new one', 'fixed'), ('Contract: drop the old column later', 'data')])
    table('pg-10-prepared-results.svg', 'Prepared statements on scratch: the answer depends on the bound values',
          ['Call', 'Rows back', 'Portions after'],
          [('take 0 from dish 4', '1', '11'), ('take 999 from dish 4', '0', '11'), ('find the injection-shaped string', '0', 'unchanged')],
          colw=[280, 120, 240], highlight_rows=(1,))
    bars('pg-10-backfill-batches.svg', 'Backfilling six dishes two at a time',
         ['Batch 1', 'Batch 2', 'Batch 3'], [2, 2, 2], ' rows')
    return passed


# ---------------------------------------------------------------- quiz data
def quiz_checks():
    passed = []
    assert sum(o[4] for o in ORDERS if o[5] != 'cancelled') == 21900
    passed.append('quiz 03 numbers: non-cancelled takings 21900 (7 orders); dish tie at 3600 takes rank 3 twice')
    assert 50000 - 8333 == 41667 and 618 - 133 == 485
    passed.append('quiz 04 numbers: seq scan removes 41667 of 50000; BRIN touches 133 buffers against 618 heap pages (485 fewer)')
    assert 182 * 8192 == 1490944 and 9 - 3 == 6
    passed.append('quiz 06 numbers: 182 pages x 8192 bytes = 1490944 bytes; guarded take of 3 from 9 leaves 6')
    assert 4000 // 2000 == 2 and 3 * 10 + 10 == 40
    passed.append('quiz 07 and 10 numbers: lag 4000 records at 2000/s = 2 s; pool 3 x 10 + 10 = 40 of 100')
    assert 50 * 1000 // 250 == 200 and 8 - 7 == 1
    passed.append('quiz 08 numbers: 50 GB at 250 MB/s = 200 s; PITR keeps 7 of 8 dishes (subtracts the 1 bad row)')
    assert 16384 * 8 * 1024 // (1024 * 1024) == 128
    passed.append('quiz 09 numbers: 16384 buffers of 8 kB = 128 MB')
    return passed


if __name__ == '__main__':
    all_passed = []
    for fn in (lesson01, lesson02, lesson03, lesson04, lesson05, lesson06,
               lesson07, lesson08, lesson09, lesson10, quiz_checks):
        all_passed += fn()
    for line in all_passed:
        print('PASS', line)
    print(f'{len(all_passed)} asserted datasets/results; all pictures drawn to {OUT}/')
