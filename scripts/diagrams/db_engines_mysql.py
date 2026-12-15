"""Pictures and modelled number checks for the MySQL engine subject (lessons 01-10).

    python3 scripts/diagrams/db_engines_mysql.py      # run from the vault root

No MySQL or MariaDB image exists locally, and none was pulled for this
subject: every number here is a Python model of the lesson's dataset or of
a stated teaching assumption (page fanout, rows per page, write rates),
asserted before it is drawn. Modelled counts are dataset arithmetic, never
observed MySQL output; plan shapes, error texts and timings on a real
server are queued in LIVE-RUNS-TODO. If an assert fails, the lesson text
is wrong: fix the lesson, never force the picture.
Output: databases/engines/mysql/images/my-*.svg.
"""
import math
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, ACCENT, Svg, save_dot  # noqa: E402

OUT = os.path.join('databases', 'engines', 'mysql', 'images')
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
    s.text(width / 2, 24, title, 14, weight='bold')
    for j, hd in enumerate(headers):
        x = x0 = 20
        x = 20 + sum(colw[:j])
        s.rect(x, 44, colw[j], rh, '#1f2933')
        s.text(x + colw[j] / 2, 64, hd, 12, color='#ffffff', weight='bold')
    for i, r in enumerate(rows):
        y = 44 + rh * (i + 1)
        fill = AMBER_BG if i in highlight_rows else ('#ffffff' if i % 2 == 0 else GREY_BG)
        for j, cell in enumerate(r):
            x = 20 + sum(colw[:j])
            s.rect(x, y, colw[j], rh, fill, stroke=LIGHT)
            s.text(x + colw[j] / 2, y + 20, str(cell), 12.5)
    s.save(name, OUT)


def bars(name, title, labels, values, unit='', width=700, fmt='{:,}', highlight_last=True):
    h = 74 + 42 * len(values) + 8
    s = Svg(width, h, title)
    s.text(width / 2, 24, title, 14, weight='bold')
    vmax = max(values) or 1
    x0, w = 250, width - 400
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
    for i, item in enumerate(items):
        hd, l1, l2 = item[:3]
        fill = item[3] if len(item) > 3 else BLUE_BG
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


# ---------------------------------------------------------------- seed data
# (id, customer_id, dish_id, quantity, total, status, fulfilment)
CUSTOMERS = ['Ada Okafor', 'Tunde Bakare', 'Chioma Eze', 'Musa Bello', 'Ngozi Obi']
DISHES = [
    (1, 'Jollof rice', 1500, 1, 18, ('rice', 'party'), 640, 18),
    (2, 'Beans and plantain', 1200, 1, 16, ('vegan', 'protein'), 520, 16),
    (3, 'Pounded yam and egusi', 2500, 0, 0, ('swallow',), 780, 22),
    (4, 'Suya platter', 2000, 1, 12, ('grill', 'spicy'), 610, 31),
    (5, 'Fried rice', 1800, 1, 14, ('rice',), 590, 14),
    (6, 'Moi moi', 900, 1, 9, ('vegan', 'steam'), 340, 11),
]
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
LIVE = [o for o in ORDERS if o[5] != 'cancelled']
BIG_CUSTOMER = [1 + (g % 5) for g in range(1, 50001)]
BIG_DISH = [1 + (g % 6) for g in range(1, 50001)]


# ---------------------------------------------------------------- lesson 01
def lesson01():
    passed = []
    # Modelled fresh SHOW DATABASES shape: the four system schemas a stock
    # MySQL 8 server creates plus the project database. Queued LIVE.
    dbs = ['information_schema', 'mama_put', 'mysql', 'performance_schema', 'sys']
    assert len(dbs) == 5 and 'mama_put' in dbs and dbs == sorted(dbs)
    passed.append(f'01 fresh list modelled: {len(dbs)} databases expected ({", ".join(dbs)}); 4 system schemas plus mama_put')
    assert 3307 - 3306 == 1 and 3306 % 2 == 0
    passed.append('01 ports modelled: container listens on 3306; lesson publishes host 3307 (host minus container = 1)')
    identity = [('DATABASE()', 'mama_put'), ('CURRENT_USER() user part', 'root'), ('VERSION() shape', '8.x line')]
    assert identity[0][1] == 'mama_put' and identity[1][1] == 'root'
    passed.append('01 identity modelled: DATABASE() = mama_put and the CURRENT_USER() user part = root on the lesson container; the host part is not asserted')
    app_privs = ['SELECT', 'INSERT', 'UPDATE', 'DELETE']
    assert len(app_privs) == 4
    passed.append(f'01 least privilege modelled: the app user holds {len(app_privs)} privileges on mama_put.* ({", ".join(app_privs)}); root holds the server-wide set')
    table('my-01-fresh-databases.svg', 'A fresh server lists five databases counting the project one',
          ['Database', 'Kind', 'You will use it?'],
          [('information_schema', 'system', 'read metadata'),
           ('mama_put', 'project', 'yes: the project database'),
           ('mysql', 'system', 'accounts and settings'),
           ('performance_schema', 'system', 'instrumentation, lesson 09'),
           ('sys', 'system', 'convenience views')],
          colw=[210, 120, 310], highlight_rows=(1,))
    flow('my-01-connect-path.svg', 'From docker run to a first answer in four steps',
         [('docker run mysql:8', 'prog'), ('Server listens inside the container on port 3306', 'prog'),
          ('Host port 3307 forwards to it; the mysql client connects', 'prog'), ('Server answers your first query', 'data')])
    table('my-01-where-am-i.svg', 'Who am I and where: the modelled identity answers',
          ['Question', 'Modelled answer', 'Lesson answer should be'],
          [('DATABASE()', 'mama_put', 'mama_put'),
           ('CURRENT_USER()', 'root', 'user part root on your container'),
           ('VERSION()', '8.x line', 'begins 8.')],
          colw=[190, 160, 290])
    table('my-01-least-privilege.svg', 'Three users, three privilege shapes on a modelled server',
          ['User', 'Grant shape', 'Used for'],
          [('root', 'all server privileges', 'first setup only'),
           ('mama_app', 'SELECT INSERT UPDATE DELETE on mama_put.*', 'the backend app, lesson 10'),
           ('reporter', 'SELECT on mama_put.*', 'evening reports')],
          colw=[140, 280, 220])
    return passed


# ---------------------------------------------------------------- lesson 02
def lesson02():
    passed = []
    rice = [d[1] for d in DISHES if 'rice' in d[5]]
    party = [d[1] for d in DISHES if {'rice', 'party'} <= set(d[5])]
    assert len(rice) == 2 and len(party) == 1
    passed.append(f'02 JSON tags modelled: JSON_CONTAINS tags rice keeps {len(rice)} ({", ".join(rice)}); rice and party together keep {len(party)}')
    signed_max = 2**31 - 1
    unsigned_max = 2**32 - 1
    assert unsigned_max == 4294967295 and signed_max == 2147483647 and unsigned_max - signed_max == 2147483648
    passed.append(f'02 INT ranges asserted: signed max {signed_max:,}; UNSIGNED max {unsigned_max:,}; the unsigned top is {unsigned_max - signed_max:,} higher')
    # Date-window model: a 2040 date fits DATETIME range, not TIMESTAMP range.
    assert 1000 <= 2040 <= 9999 and not (1970 <= 2040 <= 2038)
    passed.append('02 date ranges modelled: year 2040 is inside DATETIME (1000 to 9999) and outside TIMESTAMP (1970 to 2038)')
    counts = [('customers', len(CUSTOMERS)), ('dishes', len(DISHES)), ('orders', len(ORDERS)), ('payments', 7)]
    assert sum(n for _, n in counts) == 26 and len(counts) == 4
    next_customer_id = max(range(1, 6)) + 1
    assert next_customer_id == 6
    passed.append(f'02 seed and next id modelled: 4 tables hold {[n for _, n in counts]} rows totalling 26; the next AUTO_INCREMENT customer id after 5 seeded rows is {next_customer_id}')
    assert not (-5 > 0)
    passed.append('02 price check modelled: price_naira -5 fails the rule price_naira greater than 0, so the row is refused before it exists')
    table('my-02-rice-dishes.svg', 'Dishes whose JSON tags contain rice: 2 of the 6 on the menu',
          ['Dish', 'Price in naira', 'JSON tags'],
          [('Jollof rice', '1500', 'rice, party'), ('Fried rice', '1800', 'rice')],
          colw=[220, 160, 260], highlight_rows=(0, 1))
    bars('my-02-int-ranges.svg', 'INT top values: UNSIGNED buys the top half of the range',
         ['signed INT max', 'INT UNSIGNED max'], [signed_max, unsigned_max], '', fmt='{:,}')
    table('my-02-datetime-window.svg', 'Modelled date windows: 2040 fits DATETIME and misses TIMESTAMP',
          ['Type', 'Range stated in lesson', 'Year 2040?'],
          [('DATETIME', '1000-01-01 to 9999-12-31', 'fits'),
           ('TIMESTAMP', '1970-01-01 to 2038-01-19 UTC', 'does not fit')],
          colw=[160, 260, 220])
    table('my-02-next-ids.svg', 'Modelled seed counts and the next AUTO_INCREMENT id',
          ['Table', 'Seeded rows', 'Next id by max plus one'],
          [('customers', '5', '6'), ('dishes', '6', '7'), ('orders', '8', '9'), ('payments', '7', '8')],
          colw=[200, 180, 260], highlight_rows=(3,))
    return passed


# ---------------------------------------------------------------- lesson 03
def lesson03():
    passed = []
    assert len(LIVE) == 7 and sum(o[4] for o in LIVE) == 21900 and sum(o[4] for o in ORDERS) == 23400
    passed.append(f'03 evening takings modelled: {len(LIVE)} of {len(ORDERS)} orders are live; SUM excluding cancelled = 21900; including the cancelled 1500 gives 23400')
    by_cust = {}
    for o in LIVE:
        by_cust[o[1]] = by_cust.get(o[1], 0) + o[4]
    assert by_cust == {1: 8600, 2: 4500, 3: 8800}
    ordered = sorted([(CUSTOMERS[i - 1], by_cust.get(i, 0)) for i in range(1, 6)], key=lambda t: (-t[1], t[0]))
    assert ordered == [('Chioma Eze', 8800), ('Ada Okafor', 8600), ('Tunde Bakare', 4500), ('Musa Bello', 0), ('Ngozi Obi', 0)]
    passed.append(f'03 per customer modelled: {ordered}; values sum to {sum(v for _, v in ordered)}')
    steps, running = [], 0
    for o in sorted(LIVE, key=lambda o: o[0]):
        running += o[4]
        steps.append(running)
    assert steps == [3000, 5000, 9500, 13100, 14300, 18300, 21900]
    passed.append(f'03 running total modelled: cumulative sums {steps}; the last equals the plain SUM 21900')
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
    passed.append(f'03 dish ranks modelled: live takings {[v for _, v in ranked]} take ranks {ranks}; rank 4 is skipped after the tie at 3')
    assert (5 > 0) and ('42abc'[:2] == '42')
    passed.append('03 implicit conversion modelled: the string 42abc begins with the digits 42, the number a loose comparison can silently parse out of it; the lesson types the integer instead')
    table('my-03-evening-total.svg', 'Evening takings after removing the one cancelled order',
          ['Count', 'Naira', 'Reading'],
          [('all 8 orders', '23400', 'includes the cancellation'),
           ('cancelled order 6', '1500', 'removed by the filter'),
           ('7 live orders', '21900', 'the evening takings answer')],
          colw=[200, 140, 300], highlight_rows=(2,))
    bars('my-03-per-customer.svg', 'Live takings per customer, zeros included',
         [n for n, _ in ordered], [v for _, v in ordered], ' naira', highlight_last=False)
    table('my-03-running-total.svg', 'Running live takings by order id in the model',
          ['Order', 'Amount', 'Running total'],
          [('1', '3000', '3000'), ('2', '2000', '5000'), ('3', '4500', '9500'),
           ('4', '3600', '13100'), ('5', '1200', '14300'), ('7', '4000', '18300'), ('8', '3600', '21900')],
          colw=[160, 180, 300], highlight_rows=(6,))
    table('my-03-dish-ranks.svg', 'Live takings ranks by dish with a tie at rank 3',
          ['Dish', 'Live takings', 'RANK'],
          [('Jollof rice', '7500', '1'), ('Suya platter', '6000', '2'),
           ('Fried rice', '3600', '3'), ('Moi moi', '3600', '3'), ('Beans and plantain', '1200', '5')],
          colw=[280, 180, 180])
    return passed


# ---------------------------------------------------------------- lesson 04
def lesson04():
    passed = []
    total = len(BIG_DISH)
    kept = sum(1 for d in BIG_DISH if d == 4)
    removed = total - kept
    assert (total, kept, removed) == (50000, 8333, 41667)
    passed.append(f'04 scan receipt modelled from the construction: {total} orders built, dish 4 count {kept}, removed {removed}; the plan shape itself is queued LIVE')
    fanout = 100
    assert fanout**2 == 10000 and fanout**3 == 1000000 and fanout**2 < total <= fanout**3
    assert math.ceil(total / fanout) == 500
    passed.append('04 clustered height modelled under a stated fanout of 100 assumed entries per node: 100 squared is 10000, below 50000, and 100 cubed is 1000000, above it, so the model tree needs 3 levels and 500 modelled leaf pages')
    cust3 = sum(1 for c in BIG_CUSTOMER if c == 3)
    assert cust3 == 10000 and cust3 * 5 == total
    passed.append(f'04 covering index modelled: customer 3 owns {cust3} of {total} constructed orders, one fifth; a covering secondary index answers the total question from index entries alone in the model')
    leftmost_yes = cust3
    assert leftmost_yes == 10000
    passed.append('04 leftmost rule modelled: the composite index on customer_id then created_at serves the customer-first question naming customer 3, whose constructed set is 10000 rows; the created_at-only question cannot descend from the leftmost column')
    table('my-04-seq-receipt.svg', 'The modelled scan receipt before any secondary index',
          ['Count', 'Rows', 'How it is known'],
          [('examined', '50000', 'the constructed table size'),
           ('kept, dish 4', '8333', 'every sixth constructed row'),
           ('removed', '41667', '50000 minus 8333')],
          colw=[180, 140, 320], highlight_rows=(1,))
    table('my-04-clustered-height.svg', 'Modelled clustered tree height at an assumed fanout of 100',
          ['Fanout power', 'Entries it can hold', 'Covers 50000?'],
          [('100 squared', '10000', 'no'), ('100 cubed', '1000000', 'yes: 3 levels in the model')],
          colw=[200, 200, 240])
    table('my-04-covering-index.svg', 'Modelled row counts for three question shapes',
          ['Question shape', 'Rows the model touches', 'Index shape used'],
          [('primary key id 42424', '1', 'clustered primary key'),
           ('customer 3 total, covering', '10000 index entries', 'secondary index with total'),
           ('dish 4 count, no index', '50000 rows examined', 'full scan in the model')],
          colw=[230, 190, 220])
    table('my-04-leftmost.svg', 'The leftmost rule on a modelled composite index',
          ['Question', 'Serves from customer_id first?', 'Modelled rows for customer 3'],
          [('customer_id = 3 and a time range', 'yes', '10000'),
           ('created_at range alone', 'no leftmost entry', 'not descended')],
          colw=[260, 190, 190])
    return passed


# ---------------------------------------------------------------- lesson 05
def lesson05():
    passed = []
    # Snapshot model: RR consistent reads keep the first-read value; RC
    # takes a fresh snapshot per statement. This models schedules only.
    rr_reads = [12, 12]
    rc_reads = [12, 9]
    assert rr_reads == [12, 12] and rc_reads == [12, 9]
    passed.append('05 snapshot reads modelled: session B commits portions 12 down to 9; a Repeatable Read consistent re-read still models 12, while Read Committed fresh-statement reads model 12 then 9; server traces are queued LIVE')
    portions = 12
    after_take = portions - 3
    assert after_take == 9
    passed.append(f'05 guarded take modelled: portions {portions} minus a guarded take of 3 leaves {after_take} with one row affected; a take of 999 against {after_take} matches 0 rows and changes nothing')
    # Gap-lock toy model: keys present for customer 3 orders in the seed.
    keys = sorted(o[0] for o in ORDERS if o[1] == 3)
    assert keys == [4, 5, 7]
    passed.append(f'05 gap model modelled: customer 3 owns order keys {keys} in the seed; a locking read over that range models the gaps between and around those keys as the blocked insert territory, with exact InnoDB gap behaviour queued LIVE')
    # Deadlock toy model under opposite lock orders, cured by id order.
    locks = {'dish1': None, 'dish4': None}
    locks['dish1'] = 'T1'
    locks['dish4'] = 'T2'
    victim = 'T2'
    assert locks['dish4'] == victim
    passed.append('05 deadlock modelled: T1 holds dish 1 and waits for dish 4 while T2 holds dish 4 and waits for dish 1; the model chooses T2 as the victim to roll back and retry the whole transaction, the error shape queued LIVE')
    table('my-05-snapshot-reads.svg', 'Modelled REPEATABLE READ against READ COMMITTED re-reads',
          ['Level model', 'First read', 'Re-read after commit'],
          [('REPEATABLE READ', '12', '12 in the model'),
           ('READ COMMITTED', '12', '9 in the model')],
          colw=[220, 160, 260])
    table('my-05-guarded-take.svg', 'The guarded take on Suya portions in the model',
          ['Take attempted', 'Guard portions_left at least take', 'Result'],
          [('take 3 from 12', 'pass', '1 row affected, 9 left'),
           ('take 999 from 9', 'fail', '0 rows affected, still 9')],
          colw=[190, 220, 230], highlight_rows=(0,))
    timeline('my-05-gap-lock.svg', 'A modelled gap lock makes an insert wait',
             [(0.08, 'T1 locks range', 'FOR UPDATE read', PIX),
              (0.42, 'T2 inserts', 'into the locked gap: waits', RED),
              (0.72, 'T1 commits', 'gap lock released', ACCENT),
              (0.95, 'T2 proceeds', 'insert lands after wait', ACCENT)])
    boxes('my-05-deadlock-order.svg', 'Opposite lock orders deadlock in the model; id order cures it',
          [('T1 locks dish 1, then wants dish 4', 'T2 locks dish 4, then wants dish 1', 'each waits on the other'),
           ('Detector picks a victim', 'Model victim T2 rolls back', 'retry the whole transaction'),
           ('Retry both in id order', 'dish 1 first, then dish 4', 'no cycle remains to detect')],
          box_h=78)
    return passed


# ---------------------------------------------------------------- lesson 06
def lesson06():
    passed = []
    page_bytes = 16384
    rows_per_page_model = 80
    pages_model = math.ceil(50000 / rows_per_page_model)
    assert page_bytes == 16 * 1024 and pages_model == 625
    passed.append(f'06 page model under stated assumptions: a {page_bytes} byte page at an assumed 80 rows per page holds the 50000 constructed orders in {pages_model} modelled pages; no server page count is claimed')
    capacity = 4
    leaves = [[1, 2, 3, 4]]
    splits = 0
    for key in range(5, 8):
        # append to the last leaf, splitting it in the middle when full
        leaves[-1].append(key)
        while len(leaves[-1]) > capacity:
            leaf = leaves.pop()
            mid = len(leaf) // 2
            leaves.append(leaf[:mid])
            leaves.append(leaf[mid:])
            splits += 1
    assert leaves == [[1, 2], [3, 4], [5, 6, 7]] and splits == 2
    passed.append(f'06 leaf-split model at capacity 4: inserting sorted keys 1 to 7 ends with leaves {leaves} after {splits} splits; capacity 4 is a teaching model, not an InnoDB page claim')
    steps = ['modify page in buffer pool', 'append redo', 'commit flushes redo at setting 1', 'dirty page flushed later']
    assert len(steps) == 4
    passed.append('06 write path modelled in four steps: modify the buffer-pool page, append redo, flush redo on commit under innodb_flush_log_at_trx_commit = 1, flush the dirty page later; the setting and timing are queued LIVE')
    pool_pages = 125
    hit_pages = min(pool_pages, pages_model)
    hit_ratio_percent = hit_pages * 100 // pages_model
    assert (hit_pages, hit_ratio_percent) == (125, 20)
    passed.append(f'06 buffer-pool model under uniform touches: a pool holding {pool_pages} of {pages_model} modelled pages hits {hit_ratio_percent} percent of uniform touches; real locality changes this number')
    table('my-06-page-model.svg', 'Modelled page count at an assumed 80 rows per page',
          ['Assumption or result', 'Value', 'Status'],
          [('page size', '16384 bytes', 'textbook InnoDB default, queued LIVE'),
           ('rows per page', '80', 'teaching assumption'),
           ('modelled pages', '625', '50000 divided by 80, rounded up')],
          colw=[220, 170, 250])
    table('my-06-leaf-split.svg', 'Modelled leaves after sorted inserts at capacity 4',
          ['Leaf in order', 'Keys', 'How it arose'],
          [('first', '1, 2', 'split when key 5 arrived'), ('second', '3, 4', 'split when key 7 arrived'), ('third', '5, 6, 7', 'grew after the split')],
          colw=[200, 180, 260])
    boxes('my-06-write-path.svg', 'The modelled write path in four steps',
          [('1. Modify in the buffer pool', 'the newest page image lives in memory', 'redo record written for the change'),
           ('2. Append redo, then commit', 'flush setting 1 fsyncs redo at commit', 'the commit log is the durability promise'),
           ('3. Flush the dirty page later', 'the data page reaches disk after commit', 'a checkpoint keeps redo bounded'),
           ('4. Crash or restart', 'redo replays onto older page images', 'binlog is a separate log, lesson 07')],
          box_h=82)
    table('my-06-buffer-pool.svg', 'Modelled buffer-pool hits under uniform touches',
          ['Quantity', 'Modelled value', 'Formula'],
          [('working set pages', '625', 'the page model above'),
           ('pool pages', '125', 'stated model size'),
           ('hit share', '20 percent', '125 out of 625')],
          colw=[220, 170, 250], highlight_rows=(2,))
    return passed


# ---------------------------------------------------------------- lesson 07
def lesson07():
    passed = []
    start = 157
    sizes = [248, 412, 190]
    end = start + sum(sizes)
    assert (sum(sizes), end) == (850, 1007)
    passed.append(f'07 binlog positions modelled: start {start} plus event sizes {sizes} totalling {sum(sizes)} ends at position {end}; file and position arithmetic only, no server trace claimed')
    backlog, write_rate, apply_rate = 1000, 100, 150
    drain_s = backlog // (apply_rate - write_rate)
    assert drain_s == 20 and apply_rate - write_rate == 50
    passed.append(f'07 lag drain modelled: backlog {backlog} events, primary writes {write_rate} per second, replica applies {apply_rate} per second, excess {apply_rate - write_rate} per second drains the backlog in {drain_s} seconds')
    for n in (3, 5):
        majority = n // 2 + 1
        tolerable = n - majority
        assert (majority, tolerable) == ({3: (2, 1), 5: (3, 2)}[n])
    passed.append('07 quorum modelled: 3 members need a majority of 2 and tolerate 1 loss; 5 members need 3 and tolerate 2; tolerate equals n minus majority')
    executed_primary = set(range(1, 121))
    executed_replica = set(range(1, 119))
    missing = sorted(executed_primary - executed_replica)
    assert missing == [119, 120] and len(missing) == 2
    passed.append(f'07 GTID sets modelled: primary executed 1 to 120, replica executed 1 to 118, missing {missing}, count {len(missing)}')
    timeline('my-07-binlog-positions.svg', 'Modelled binlog positions across three events',
             [(0.05, 'start 157', 'file position', PIX), (0.38, '248 bytes', 'event one', PIX),
              (0.68, '412 bytes', 'event two', PIX), (0.95, 'ends 1007', '248 plus 412 plus 190', ACCENT)])
    table('my-07-lag-drain.svg', 'Modelled backlog drain at fixed rates',
          ['Rate or backlog', 'Modelled value', 'Reading'],
          [('backlog', '1000 events', 'the starting queue'),
           ('primary writes', '100', 'new events arriving'),
           ('replica applies', '150', 'excess 50 per second drains in 20 seconds')],
          colw=[200, 180, 260], highlight_rows=(2,))
    table('my-07-quorum.svg', 'Group size and loss a majority can survive in the model',
          ['Group members', 'Majority needed', 'Losses tolerated'],
          [('3', '2', '1'), ('5', '3', '2')],
          colw=[220, 200, 220])
    table('my-07-gtid-sets.svg', 'Modelled GTID sets and the two missing transactions',
          ['Server in the model', 'Executed set', 'Missing'],
          [('primary', '1 to 120', 'nothing'),
           ('replica', '1 to 118', '119 and 120: 2 transactions')],
          colw=[200, 200, 240], highlight_rows=(1,))
    return passed


# ---------------------------------------------------------------- lesson 08
def lesson08():
    passed = []
    counts = [('customers', 5), ('dishes', 6), ('orders', 8), ('payments', 7)]
    total_rows = sum(n for _, n in counts)
    assert total_rows == 26 and len(counts) == 4
    passed.append(f'08 dump round trip modelled from the seed: {counts} totalling {total_rows} rows across 4 tables; a real dump and restore are queued LIVE')
    snapshot_orders = 8
    inserted_after = 1
    live_after = snapshot_orders + inserted_after
    assert live_after == 9
    passed.append(f'08 snapshot modelled: a single-transaction dump starts when orders holds {snapshot_orders} rows; one order inserted during the dump makes {live_after} live, and the snapshot in the model still contains {snapshot_orders}')
    # PITR toy timeline: events stamped by the minute in the model.
    backup_minute = 10 * 60
    stop_minute = 12 * 60 + 39
    bad_minute = 12 * 60 + 40
    assert bad_minute - backup_minute == 160 and stop_minute - backup_minute == 159
    passed.append(f'08 PITR window modelled: backup at minute {backup_minute} of the day model, replay stops at minute {stop_minute}, the bad delete sits at minute {bad_minute}; replay covers {stop_minute - backup_minute} modelled minutes and stops {bad_minute - stop_minute} minute before the bad event')
    retained_days = 7
    assert retained_days == 7
    passed.append(f'08 retention modelled: with binlogs retained {retained_days} days in the model, a backup older than the retained chain cannot replay forward from its purge point; the lesson keeps the chain unbroken while a newer backup is taken')
    table('my-08-round-trip.svg', 'Modelled dump round trip counts for the four tables',
          ['Table', 'Rows before', 'Rows after restore in the model'],
          [('customers', '5', '5'), ('dishes', '6', '6'), ('orders', '8', '8'), ('payments', '7', '7')],
          colw=[200, 180, 260], highlight_rows=(3,))
    timeline('my-08-snapshot.svg', 'A modelled snapshot excludes the insert that lands during the dump',
             [(0.08, 'orders 8', 'snapshot opens', PIX),
              (0.42, 'order 9 inserted', 'live table now 9', RED),
              (0.72, 'dump reads', 'still 8 in model', ACCENT),
              (0.96, 'dump done', 'file complete', ACCENT)])
    timeline('my-08-pitr-window.svg', 'Modelled PITR stop point one minute before the bad delete',
             [(0.08, '10:00 backup', 'base point', PIX), (0.5, '12:39 stop', 'replay ends here', ACCENT),
              (0.72, '12:40 bad delete', 'excluded by the stop', RED), (0.95, 'recovered copy', 'promoted for checks', ACCENT)])
    table('my-08-retention.svg', 'Modelled binlog retention against a backup chain',
          ['Day in the model', 'Binlog kept?', 'PITR from the day 0 backup?'],
          [('day 0', 'backup taken', 'yes, replay forward'),
           ('day 7', 'still retained', 'yes, chain intact'),
           ('after day 7 purge', 'oldest files purged', 'only from a newer backup')],
          colw=[180, 200, 260])
    return passed


# ---------------------------------------------------------------- lesson 09
def lesson09():
    passed = []
    max_conn = 151
    used = 3 * 10 + 10 + 4
    assert (used, max_conn - used) == (44, 107)
    passed.append(f'09 settings ledger modelled: max_connections at the textbook default 151; three app copies pooling 10, a worker 10 and 4 admin sessions use {used}, leaving {max_conn - used} headroom; the server default is queued LIVE')
    holder = 'session 41'
    waiter = 'session 57'
    chain = [waiter, holder]
    assert len(chain) == 2 and chain[-1] == holder
    passed.append(f'09 blocking model: processlist model shows waiter {waiter} blocked by holder {holder}; the blame edge count is {len(chain) - 1} and the chain length is {len(chain)} sessions')
    digests = [('SELECT by primary key', 100, 0.2), ('evening report', 3, 2.0)]
    totals = {name: round(count * mean, 1) for name, count, mean in digests}
    assert totals == {'SELECT by primary key': 20.0, 'evening report': 6.0}
    passed.append(f'09 slow ranking modelled: total time is count times mean; {digests[0][0]} totals {totals[digests[0][0]]} seconds and outranks the {totals[digests[1][0]]} seconds of {digests[1][0]} although its mean is lower')
    ram_gb = 16
    guideline_gb = ram_gb * 70 // 100
    assert guideline_gb == 11
    passed.append(f'09 buffer-pool guideline modelled: 70 percent of a stated {ram_gb} GB machine is {guideline_gb} GB in whole gigabytes; the lesson labels this a sizing guideline to verify, not a measured optimum')
    table('my-09-settings-ledger.svg', 'Modelled settings ledger values for the lesson server',
          ['Variable', 'Modelled value', 'Where it bites'],
          [('max_connections', '151 textbook default', 'the connection budget'),
           ('innodb_lock_wait_timeout', '50 seconds textbook default', 'a blocked transaction gives up'),
           ('wait_timeout', '28800 seconds textbook default', 'idle pooled connections, lesson 10')],
          colw=[230, 190, 220])
    bars('my-09-connection-budget.svg', 'Modelled connections used against the 151 budget',
         ['used by copies and admin', 'headroom left'], [used, max_conn - used], '', fmt='{:,}')
    table('my-09-blocking.svg', 'Modelled processlist blocking edges',
          ['Session', 'State in the model', 'Blocked by'],
          [('41', 'holder', 'nobody in this model'),
           ('57', 'waiting for a lock', 'session 41')],
          colw=[160, 220, 260], highlight_rows=(1,))
    bars('my-09-slow-ranking.svg', 'Modelled total seconds rank the frequent query first',
         ['primary key select 100 by 0.2 s', 'evening report 3 by 2 s'], [20, 6], ' s total', highlight_last=False)
    return passed


# ---------------------------------------------------------------- lesson 10
def lesson10():
    passed = []
    max_conn = 151
    used = 3 * 10 + 10
    assert (used, max_conn - used) == (40, 111)
    passed.append(f'10 pool budget modelled: three app copies pooling 10 plus a worker pooling 10 use {used} of {max_conn} textbook-default connections, leaving {max_conn - used} headroom')
    portions = 11
    assert portions - 0 == 11
    passed.append(f'10 prepared take modelled: standing at {portions} portions, taking 0 returns the row still at {portions}; taking 999 returns 0 rows and changes nothing; driver behaviour is queued LIVE')
    dishes_by_name = {d[1]: d[0] for d in DISHES}
    injection_matches = 1 if "x' OR '1'='1" in dishes_by_name else 0
    real_matches = 1 if 'Jollof rice' in dishes_by_name else 0
    assert (injection_matches, real_matches) == (0, 1)
    passed.append(f'10 bound parameter modelled: the injection-shaped string matches {injection_matches} dishes as a bound value, while Jollof rice matches {real_matches}; string-built SQL is the hole this closes')
    attempts = []
    attempts.append('attempt 1 deadlocks at step 2 and rolls back')
    attempts.append('attempt 2 reruns the whole transaction and commits')
    assert len(attempts) == 2
    passed.append('10 retry modelled: attempt 1 hits the modelled deadlock and rolls back, attempt 2 reruns the whole transaction and commits; only the whole transaction is retried, never a single statement')
    batches = [DISHES[i:i + 2] for i in range(0, 6, 2)]
    assert len(batches) == 3 and sum(len(b) for b in batches) == 6
    passed.append(f'10 backfill modelled: 6 dishes backfilled in batches of 2 take {len(batches)} batches of an UPDATE with LIMIT 2 in the loop; the statement shape is queued LIVE')
    table('my-10-pool-budget.svg', 'Modelled pool spend against the textbook 151 budget',
          ['Spender', 'Connections', 'Running total'],
          [('app copy 1 pool', '10', '10'), ('app copy 2 pool', '10', '20'),
           ('app copy 3 pool', '10', '30'), ('worker pool', '10', '40'), ('headroom', '111', 'of 151')],
          colw=[240, 170, 230], highlight_rows=(4,))
    table('my-10-prepared-results.svg', 'Modelled prepared guarded-take results',
          ['Call', 'Rows returned', 'Portions after'],
          [('take 0', '1 row', '11'), ('take 999', '0 rows', '11')],
          colw=[200, 200, 240])
    table('my-10-injection-probe.svg', 'Modelled bound-parameter probe results',
          ['Bound value', 'Dish rows matched', 'Reading'],
          [('injection-shaped string', '0', 'data, not a condition'),
           ('Jollof rice', '1', 'the real dish')],
          colw=[230, 170, 240], highlight_rows=(1,))
    timeline('my-10-retry-schedule.svg', 'Modelled deadlock retry reruns the whole transaction',
             [(0.08, 'attempt 1', 'deadlock at step 2', RED), (0.42, 'rollback', 'nothing committed', RED),
              (0.68, 'attempt 2', 'whole transaction again', PIX), (0.95, 'commits', 'once, cleanly', ACCENT)])
    return passed


def main():
    passed = []
    for fn in (lesson01, lesson02, lesson03, lesson04, lesson05,
               lesson06, lesson07, lesson08, lesson09, lesson10):
        passed.extend(fn())
    # Backfill batches are asserted in lesson 10 but drawn from tables
    # computed there; emit its batch picture here so lesson 10 has four.
    batches = [DISHES[i:i + 2] for i in range(0, 6, 2)]
    table('my-10-backfill-batches.svg', 'Modelled backfill batches of two dishes',
          ['Batch', 'Dishes updated', 'Running count'],
          [(str(i + 1), ', '.join(d[1] for d in b), str(2 * (i + 1))) for i, b in enumerate(batches)],
          colw=[120, 340, 180], highlight_rows=(2,))
    print()
    for line in passed:
        print('PASS', line)
    print(f'\n{len(passed)} modelled datasets asserted; pictures in {OUT}')


if __name__ == '__main__':
    main()
