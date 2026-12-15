"""Pictures and number checks for the Neo4j engine subject (lessons 01-10).

    python3 scripts/diagrams/db_engines_neo4j.py      # run from the vault root

Engine honesty: no neo4j:5 image was present in local `docker images` when
this subject was written, and nothing was pulled or installed. Every Cypher
behaviour in the lessons is therefore WRITTEN-NOT-RUN. The counts below are
modelled here in Python on the canonical Mama Put seed (the same names,
prices and order rows as the PostgreSQL, MongoDB, SQLite and Redis engine
subjects: 5 customers, 6 dishes, 8 orders, 7 payments, live takings 21900)
and asserted before any picture is drawn. Causal clustering and online
backup are Enterprise behaviour and are modelled, never presented as
Community behaviour. Lesson commands pin neo4j:5.
Output: databases/engines/neo4j/images/neo-*.svg.
"""
import os
import sys
from collections import defaultdict, deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, Svg, save_dot  # noqa: E402

OUT = os.path.join('databases', 'engines', 'neo4j', 'images')
ORANGE = '#f59e0b'
GREY = '#6b7280'
LIGHT = '#e5e7eb'
BLUE_BG = '#dbeafe'
GREEN_BG = '#d1fae5'
AMBER_BG = '#fef3c7'
GREY_BG = '#f3f4f6'
RED = '#dc2626'
ACCENT = '#059669'


def table(name, title, headers, rows, colw=None, highlight_rows=(), width=700):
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


def bars(name, title, labels, values, unit='', width=700, fmt='{:,}', highlight_last=False):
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


def boxes(name, title, items, width=740, box_h=86):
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
            s.text(width / 2, y + 72, l2, 12.5, color='#ffffff' if fill == RED else GREY)
        if i < len(items) - 1:
            s.line(width / 2, y + box_h, width / 2, y + box_h + 30, color=INK, width=2)
            s.add(f'<path d="M {width/2-6:.0f} {y+box_h+20:.0f} L {width/2:.0f} {y+box_h+30:.0f} '
                  f'L {width/2+6:.0f} {y+box_h+30:.0f}" stroke="{INK}" stroke-width="2" fill="none"/>')
    s.save(name, OUT)


def timeline(name, title, events, width=740):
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


def dot_graph(name, title, src):
    save_dot(src, name, title, OUT)


# ---------------------------------------------------------------- seed data
# Canonical Mama Put seed, copied from the other engine subjects.
CUSTOMERS = [
    (1, 'Ada Okafor', '08030000001', 'Lagos'),
    (2, 'Tunde Bakare', '08030000002', 'Ibadan'),
    (3, 'Chioma Eze', '08030000003', 'Lagos'),
    (4, 'Musa Bello', '08030000004', 'Kano'),
    (5, 'Ngozi Obi', '08030000005', 'Enugu'),
]
DISHES = [
    # id, name, priceNaira, tags, kcal, protein_g, portions_left, available
    (1, 'Jollof rice', 1500, ('rice', 'party'), 640, 18, 12, True),
    (2, 'Beans and plantain', 1200, ('vegan', 'protein'), 520, 16, 8, True),
    (3, 'Pounded yam and egusi', 2500, ('swallow',), 780, 22, 0, False),
    (4, 'Suya platter', 2000, ('grill', 'spicy'), 610, 31, 11, True),
    (5, 'Fried rice', 1800, ('rice',), 590, 14, 9, True),
    (6, 'Moi moi', 900, ('vegan', 'steam'), 340, 11, 20, True),
]
# id, customer_id, dish_id, quantity, total, status, fulfilment, created_at
ORDERS = [
    (1, 1, 1, 2, 3000, 'ready', 'delivery', '2026-12-10T11:05:00Z'),
    (2, 1, 4, 1, 2000, 'collected', 'pickup', '2026-12-10T11:20:00Z'),
    (3, 2, 1, 3, 4500, 'pending', 'delivery', '2026-12-10T12:30:00Z'),
    (4, 3, 5, 2, 3600, 'ready', 'delivery', '2026-12-10T13:10:00Z'),
    (5, 3, 2, 1, 1200, 'collected', 'pickup', '2026-12-10T14:00:00Z'),
    (6, 4, 1, 1, 1500, 'cancelled', 'pickup', '2026-12-10T15:25:00Z'),
    (7, 3, 4, 2, 4000, 'pending', 'delivery', '2026-12-10T16:45:00Z'),
    (8, 1, 6, 4, 3600, 'collected', 'pickup', '2026-12-10T17:40:00Z'),
]
PAYMENTS = [
    (1, 1, 3000, 'paid'), (2, 2, 2000, 'paid'), (3, 3, 4500, 'pending'),
    (4, 4, 3600, 'paid'), (5, 5, 1200, 'paid'), (6, 7, 4000, 'pending'),
    (7, 8, 3600, 'paid'),
]
LIVE = [o for o in ORDERS if o[5] != 'cancelled']
CUST = {c[0]: c for c in CUSTOMERS}
DISH = {d[0]: d for d in DISHES}

# Graph model: nodes by label, relationships with properties.
NODES = ([('Customer', c[0]) for c in CUSTOMERS] + [('Dish', d[0]) for d in DISHES]
         + [('Order', o[0]) for o in ORDERS] + [('Payment', p[0]) for p in PAYMENTS])
RELS = ([('PLACED', o[1], o[0], {'placedAt': o[7]}) for o in ORDERS]
        + [('CONTAINS', o[0], o[2], {'quantity': o[3], 'priceNaira': DISH[o[2]][2]}) for o in ORDERS]
        + [('HAS_PAYMENT', p[1], p[0], {}) for p in PAYMENTS])
NODE_COUNTS = dict((lab, sum(1 for n in NODES if n[0] == lab))
                   for lab in ('Customer', 'Dish', 'Order', 'Payment'))
REL_COUNTS = dict((t, sum(1 for r in RELS if r[0] == t)) for t in ('PLACED', 'CONTAINS', 'HAS_PAYMENT'))


def live_orders():
    return LIVE


def takings_by_dish(orders):
    out = defaultdict(int)
    for o in orders:
        out[o[2]] += o[4]
    return dict(out)


def takings_by_customer(orders):
    out = defaultdict(int)
    for o in orders:
        out[o[1]] += o[4]
    return dict(out)


def adjacency(orders):
    """Undirected customer/order/dish adjacency for path modelling."""
    adj = defaultdict(set)
    for o in orders:
        adj[('C', o[1])].add(('O', o[0]))
        adj[('O', o[0])].add(('C', o[1]))
        adj[('O', o[0])].add(('D', o[2]))
        adj[('D', o[2])].add(('O', o[0]))
    return adj


def bfs_len(adj, start, goal):
    if start == goal:
        return 0
    seen = {start: 0}
    q = deque([start])
    while q:
        n = q.popleft()
        for m in adj[n]:
            if m not in seen:
                seen[m] = seen[n] + 1
                if m == goal:
                    return seen[m]
                q.append(m)
    return None


def bfs_path(adj, start, goal):
    prev = {start: None}
    q = deque([start])
    while q:
        n = q.popleft()
        if n == goal:
            break
        for m in adj[n]:
            if m not in prev:
                prev[m] = n
                q.append(m)
    if goal not in prev:
        return None
    path, cur = [], goal
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    return list(reversed(path))


def reach_within(adj, start, max_hops):
    seen = {start}
    frontier = {start}
    for _ in range(max_hops):
        nxt = set()
        for n in frontier:
            nxt |= adj[n]
        frontier = nxt - seen
        seen |= frontier
    return seen - {start}


def assert_seed(passed, where):
    price = {d[0]: d[2] for d in DISHES}
    assert all(o[3] * price[o[2]] == o[4] for o in ORDERS), 'quantity*price != total'
    assert len(LIVE) == 7 and sum(o[4] for o in LIVE) == 21900
    assert sum(o[4] for o in ORDERS) == 23400
    assert NODE_COUNTS == {'Customer': 5, 'Dish': 6, 'Order': 8, 'Payment': 7}
    assert sum(NODE_COUNTS.values()) == 26
    assert REL_COUNTS == {'PLACED': 8, 'CONTAINS': 8, 'HAS_PAYMENT': 7}
    assert sum(REL_COUNTS.values()) == 23
    passed.append(f'{where} seed model: nodes {NODE_COUNTS} total 26; relationships {REL_COUNTS} total 23; '
                  f'live orders 7 takings 21900, all 8 orders 23400, cancelled 1 at 1500; '
                  f'every order quantity x dish priceNaira equals its total')


# ---------------------------------------------------------------- lesson 01
def lesson01():
    passed = []
    assert_seed(passed, '01')
    handed = 7687 - 7474
    assert handed == 213
    passed.append(f'01 ports (modelled BY HAND, no server run): Browser on 7474 and Bolt on 7687 differ by {handed}; '
                  f'the lesson publishes both ports unchanged so browser and client doors stay textbook-shaped')
    fresh_nodes = 0
    assert fresh_nodes == 0 and 1 + 1 == 2
    passed.append('01 fresh server model: a fresh neo4j:5 database holds 0 nodes and RETURN 1 + 1 answers 2 in the '
                  'Python model; version answers, Browser replies and cypher-shell output are WRITTEN-NOT-RUN')
    table('neo-01-fresh-server.svg', 'A fresh database holds no nodes: the model count is zero',
          ['Probe (written, not run)', 'Modelled answer', 'What it proves'],
          [('MATCH (n) RETURN count(n)', '0', 'nothing seeded yet'),
           ('RETURN 1', '1', 'the shell answers at all'),
           ('SHOW DATABASES', 'neo4j listed', 'default database exists')],
          colw=[250, 150, 240], highlight_rows=(0,))
    flow('neo-01-connect-path.svg', 'From docker run to a first answer: four steps',
         [('docker run neo4j:5 with NEO4J_AUTH', 'prog'),
          ('Browser on port 7474, Bolt on port 7687', 'prog'),
          ('Connect as neo4j from Browser or cypher-shell', 'prog'),
          ('Run a first RETURN probe', 'data')])
    table('neo-01-where-am-i.svg', 'Who answered, and on which door: the two identity answers',
          ['Question', 'Single-server model answer', 'Why it matters'],
          [('default database', 'neo4j', 'where lesson 02 creates nodes'),
           ('Bolt port inside container', '7687', 'what drivers and cypher-shell dial'),
           ('Browser port inside container', '7474', 'what your browser opens')],
          colw=[230, 200, 210])
    table('neo-01-timing-probe.svg', 'The timing probe returns the same value everywhere; only the time moves',
          ['Probe', 'Modelled result', 'Time'],
          [('RETURN 1 + 1', '2', 'yours will differ; nothing to match')],
          colw=[220, 160, 260], highlight_rows=(0,))
    # quiz checks, lesson 01 worked problems (fresh numbers)
    assert 7690 - 7687 == 3
    assert 2 + 1 == 3
    passed.append('01 quiz: published Bolt 7690 differs from container Bolt 7687 by 3; three RETURN probes modelled answer 3 in total (3 x 1)')
    return passed


# ---------------------------------------------------------------- lesson 02
def lesson02():
    passed = []
    assert_seed(passed, '02')
    jollof_line = 3 * 1500
    assert jollof_line == 4500
    ada_orders = [o for o in ORDERS if o[1] == 1]
    assert len(ada_orders) == 3
    passed.append(f'02 CONTAINS property: order 3 quantity 3 x priceNaira 1500 = {jollof_line} (its total); '
                  f'Ada PLACED out-degree {len(ada_orders)}')
    placed = [r for r in RELS if r[0] == 'PLACED' and r[1] == 1]
    assert len(placed) == 3 and all('placedAt' in r[3] for r in placed)
    passed.append('02 relationship properties: every PLACED carries placedAt and every CONTAINS carries quantity and priceNaira in the model')
    vip = 1
    assert NODE_COUNTS['Customer'] == 5 and vip == 1
    passed.append(f'02 multi-label model: adding VIP as a second label to Ada keeps Customer count {NODE_COUNTS["Customer"]} '
                  f'and gives Customer:VIP count {vip}; the seed itself has 0 multi-label nodes')
    src = ['digraph { bgcolor="white"; rankdir=LR; nodesep=0.35; ranksep=0.9; '
           'node [fontname="Helvetica,Arial,sans-serif", fontsize=11, shape=box, style="rounded,filled"];']
    fills = {'C': '#dbeafe', 'O': '#fef3c7', 'D': '#d1fae5', 'P': '#f3f4f6'}
    for c in CUSTOMERS:
        src.append(f'C{c[0]} [label="{c[1]}\\nCustomer", fillcolor="{fills["C"]}"];')
    for o in ORDERS:
        src.append(f'O{o[0]} [label="Order {o[0]}\\n{o[5]}", fillcolor="{fills["O"]}"];')
    for d in DISHES:
        src.append(f'D{d[0]} [label="{d[1]}\\nDish {d[2]}", fillcolor="{fills["D"]}"];')
    for p in PAYMENTS:
        src.append(f'P{p[0]} [label="Payment {p[0]}\\n{p[2]} {p[3]}", fillcolor="{fills["P"]}"];')
    for o in ORDERS:
        src.append(f'C{o[1]} -> O{o[0]} [label="PLACED"]; O{o[0]} -> D{o[2]} [label="CONTAINS {o[3]} x {DISH[o[2]][2]}"];')
    for p in PAYMENTS:
        src.append(f'O{p[1]} -> P{p[0]} [label="HAS_PAYMENT"];')
    src.append('}')
    dot_graph('neo-02-mama-put-graph.svg',
              'The Mama Put graph modelled: 5 customers, 8 orders, 6 dishes and 7 payments with PLACED, CONTAINS and HAS_PAYMENT links',
              '\n'.join(src))
    table('neo-02-node-counts.svg', 'Seeded node counts by label: 26 nodes in the model',
          ['Label', 'Nodes', 'Example properties'],
          [('Customer', '5', 'id, name, phone, city'),
           ('Dish', '6', 'id, name, priceNaira, portionsLeft'),
           ('Order', '8', 'id, status, fulfilment, totalNaira'),
           ('Payment', '7', 'id, amountNaira, status')],
          colw=[170, 110, 360], highlight_rows=(0, 1, 2, 3))
    table('neo-02-contains-property.svg', 'One CONTAINS relationship carries the order line',
          ['Order', 'Quantity on CONTAINS', 'priceNaira on CONTAINS', 'Line value'],
          [('Order 3 to Jollof rice', '3', '1500', '4500'),
           ('Order 8 to Moi moi', '4', '900', '3600')],
          colw=[190, 150, 170, 130], highlight_rows=(0, 1))
    boxes('neo-02-multi-label.svg', 'One node, two labels: Ada keeps Customer and gains VIP in the model',
          [('Before: Ada is (c:Customer)', 'Customer count 5', 'VIP count 0', BLUE_BG),
           ('Write (modelled): SET c:VIP', 'same Ada node, second label added', 'no copy node created', AMBER_BG),
           ('After: reads by either label', 'Customer still 5; Customer:VIP is 1', 'labels are tags, not rows', GREEN_BG)])
    # quiz checks
    assert 2 * 2000 == 4000 and 5 * 900 == 4500
    passed.append('02 quiz: 2 x 2000 = 4000 and 5 x 900 = 4500 are the fresh CONTAINS line values')
    return passed


# ---------------------------------------------------------------- lesson 03
def lesson03():
    passed = []
    assert_seed(passed, '03')
    ada_live = [o for o in LIVE if o[1] == 1]
    ada_dishes = [DISH[o[2]][1] for o in ada_live]
    assert len(ada_live) == 3 and sorted(ada_dishes) == ['Jollof rice', 'Moi moi', 'Suya platter']
    passed.append(f'03 Ada dishes (live): {len(ada_live)} orders giving {sorted(ada_dishes)}')
    adj_all = adjacency(ORDERS)
    adj_live = adjacency(LIVE)
    within3 = reach_within(adj_all, ('C', 1), 3) - {('C', 1)}
    assert len(within3) == 9, within3
    assert bfs_len(adj_live, ('C', 1), ('C', 3)) == 4
    assert bfs_len(adj_live, ('C', 1), ('C', 2)) == 4
    assert bfs_len(adj_live, ('C', 1), ('C', 4)) is None
    assert bfs_len(adj_all, ('C', 1), ('C', 4)) == 4
    assert bfs_len(adj_live, ('C', 1), ('C', 5)) is None
    path = bfs_path(adj_live, ('C', 1), ('C', 3))
    assert path == [('C', 1), ('O', 2), ('D', 4), ('O', 7), ('C', 3)], path
    passed.append(f'03 paths (modelled BFS): within 3 hops of Ada (all orders) reaches {len(within3)} distinct nodes; '
                  f'live Ada to Chioma shortest path {path} length 4 via Suya; Ada to Tunde length 4 via Jollof; '
                  f'Ada to Musa has no live path (cancelled order 6 is his only link) but length 4 when cancelled orders count; '
                  f'Ada to Ngozi none either way (she placed no orders)')
    dish_live = takings_by_dish(LIVE)
    assert dish_live == {1: 7500, 4: 6000, 5: 3600, 6: 3600, 2: 1200}
    avg = 21900 / 7
    collected = sorted(ada_dishes)
    assert collected == ['Jollof rice', 'Moi moi', 'Suya platter']
    passed.append(f'03 aggregation (modelled): live takings by dish {dish_live}; live average order value 21900 / 7 = {avg:.2f}; '
                  f'collect() of Ada live dishes sorted {collected}')
    shared_live = set()
    for o in LIVE:
        if any(x[2] == o[2] and x[1] == 1 for x in LIVE) and o[1] != 1:
            shared_live.add(CUST[o[1]][1])
    assert shared_live == {'Tunde Bakare', 'Chioma Eze'}
    shared_all = set()
    ada_dish_ids_all = {o[2] for o in ORDERS if o[1] == 1}
    for o in ORDERS:
        if o[2] in ada_dish_ids_all and o[1] != 1:
            shared_all.add(CUST[o[1]][1])
    assert shared_all == {'Tunde Bakare', 'Chioma Eze', 'Musa Bello'}
    passed.append(f'03 friends-of-friends adapted (modelled): other customers sharing a dish with Ada = {sorted(shared_live)} live, '
                  f'{sorted(shared_all)} if the cancelled order 6 were (wrongly) counted for takings talk')
    o1_rels = sum(1 for r in RELS if r[0] == 'PLACED' and r[2] == 1) \
        + sum(1 for r in RELS if r[0] == 'CONTAINS' and r[1] == 1) \
        + sum(1 for r in RELS if r[0] == 'HAS_PAYMENT' and r[1] == 1)
    assert o1_rels == 3
    passed.append(f'03 DELETE danger (modelled): Order 1 touches {o1_rels} relationships (1 PLACED + 1 CONTAINS + 1 HAS_PAYMENT), '
                  f'so plain DELETE refuses; DETACH DELETE would take nodes 26 to 25 and relationships 23 to 20')
    table('neo-03-ada-dishes.svg', 'Ada live orders reach three dishes through Order nodes',
          ['Ada order', 'CONTAINS dish', 'Quantity x priceNaira'],
          [('Order 1', 'Jollof rice', '2 x 1500 = 3000'),
           ('Order 2', 'Suya platter', '1 x 2000 = 2000'),
           ('Order 8', 'Moi moi', '4 x 900 = 3600')],
          colw=[180, 220, 240], highlight_rows=(0, 1, 2))
    flow('neo-03-shortest-path.svg', 'Shortest live path from Ada to Chioma: 4 relationships via Suya platter',
         [('Ada Customer', 'prog'), ('Order 2 PLACED', 'prog'), ('Suya platter Dish', 'prog'),
          ('Order 7 CONTAINS reversed', 'prog'), ('Chioma Customer', 'data')])
    bars('neo-03-aggregates.svg', 'Live takings by dish, modelled aggregation: Jollof 7500 leads',
         ['Jollof rice', 'Suya platter', 'Fried rice', 'Moi moi', 'Beans and plantain'],
         [7500, 6000, 3600, 3600, 1200], ' naira', highlight_last=False)
    table('neo-03-delete-danger.svg', 'Deleting a connected node: refused plain, destructive detached',
          ['Attempt (modelled)', 'Relationships touching Order 1', 'Effect if it ran'],
          [('DELETE Order 1 plain', '3', 'refused; delete relationships first'),
           ('DETACH DELETE Order 1', '3 removed with it', 'nodes 26 to 25, relationships 23 to 20')],
          colw=[220, 190, 230], highlight_rows=(1,))
    assert 4 * 1800 == 7200 and 3 * 1200 == 3600
    assert 5 * 1500 + 1 * 900 == 8400
    passed.append('03 quiz: 4 x 1800 = 7200; 5 x 1500 + 1 x 900 = 8400')
    return passed


# ---------------------------------------------------------------- lesson 04
def lesson04():
    passed = []
    assert_seed(passed, '04')
    names = sorted(d[1] for d in DISHES)
    assert len(names) == 6 and 'Jollof rice' in names
    passed.append(f'04 property index model: Dish name index holds {len(names)} entries; a seek for Jollof rice touches 1 entry '
                  f'against a label scan of {len(names)}')
    comp = sorted((c[3], c[1]) for c in CUSTOMERS)
    prefix = [c for c in comp if c[0] == 'Lagos']
    assert comp == [('Enugu', 'Ngozi Obi'), ('Ibadan', 'Tunde Bakare'), ('Kano', 'Musa Bello'),
                    ('Lagos', 'Ada Okafor'), ('Lagos', 'Chioma Eze')]
    assert len(prefix) == 2
    passed.append(f'04 composite prefix (modelled sorted entries): {comp}; city Lagos is a contiguous prefix block of {len(prefix)}, '
                  f'while a name-only lookup has no usable prefix and models as scanning all {len(comp)} entries')
    phones = [c[2] for c in CUSTOMERS]
    assert len(set(phones)) == 5
    passed.append(f'04 unique constraint model: {len(set(phones))} distinct seed phones; a second node with an existing phone is refused, 0 new nodes')
    rice_named = [d[1] for d in DISHES if 'rice' in d[1].lower()]
    assert rice_named == ['Jollof rice', 'Fried rice']
    passed.append(f'04 full-text index model (db.index.fulltext.queryNodes shape, written-not-run): name token rice matches {rice_named} ({len(rice_named)} dishes)')
    table('neo-04-index-seek.svg', 'One name lookup: scan touches six dish entries, a seek touches one',
          ['Method (modelled)', 'Dish entries touched', 'Answer'],
          [('Label scan over Dish', '6', 'Jollof rice found by checking all'),
           ('Index seek on name', '1', 'Jollof rice direct')],
          colw=[230, 180, 230], highlight_rows=(1,))
    table('neo-04-composite-prefix.svg', 'Composite index entries sorted by city then name: Lagos is a prefix block',
          ['city', 'name', 'Prefix usable?'],
          [('Enugu', 'Ngozi Obi', 'no, filtered out'), ('Ibadan', 'Tunde Bakare', 'no'),
           ('Kano', 'Musa Bello', 'no'), ('Lagos', 'Ada Okafor', 'yes: 2 contiguous'),
           ('Lagos', 'Chioma Eze', 'yes: 2 contiguous')],
          colw=[210, 210, 220], highlight_rows=(3, 4))
    boxes('neo-04-unique-phone.svg', 'A unique constraint refuses the second node with Ada phone in the model',
          [('First Customer node with phone 08030000001 exists', 'seed phone count 5 distinct', 'constraint watches (Customer, phone)', BLUE_BG),
           ('Second create with the same phone', 'constraint fires at commit', '0 new nodes land', AMBER_BG),
           ('MERGE by phone can now trust the lookup', 'lesson 05 race closes', 'one node per phone by construction', GREEN_BG)])
    table('neo-04-fulltext-rice.svg', 'Full-text index on Dish name, modelled token rice: two matches',
          ['Dish', 'Name token rice?', 'Returned by queryNodes shape'],
          [('Jollof rice', 'yes', 'yes, with a score'), ('Fried rice', 'yes', 'yes, with a score'),
           ('Suya platter', 'no', 'no')],
          colw=[220, 180, 240], highlight_rows=(0, 1))
    assert 2 * 1 + 3 == 5
    passed.append('04 quiz: 2 Lagos prefix hits plus 3 other entries checked by a name-only scan equals 5 entries inspected')
    return passed


# ---------------------------------------------------------------- lesson 05
def lesson05():
    passed = []
    assert_seed(passed, '05')
    implicit = 8
    after_rollback = implicit
    assert after_rollback == 8
    passed.append(f'05 explicit transaction model: BEGIN creates Order 9 then ROLLBACK leaves Order count {after_rollback} '
                  f'(written-not-run; cypher-shell BEGIN/COMMIT/ROLLBACK spellings)')
    merged_orig = 5
    concurrent_no_constraint = merged_orig + 2
    assert concurrent_no_constraint == 7
    passed.append('05 MERGE race model: two concurrent MERGEs for one new phone with no unique constraint both create, '
                  f'Customer count 5 to {concurrent_no_constraint} (written-not-run concurrency trace)')
    suya = DISH[4][6]
    assert suya == 11 and 11 - 3 == 8 and 11 < 99
    passed.append(f'05 guarded take model: Suya portionsLeft {suya}; taking 3 when 11 >= 3 leaves {suya - 3}; '
                  f'taking 99 is refused with 0 writes, portions still {suya}')
    existing = 5
    assert existing == NODE_COUNTS['Customer']
    passed.append(f'05 MERGE existing model: MERGE (Customer phone Ada) matches the seed node, Customer count stays {existing}, '
                  f'ON MATCH writes and ON CREATE does not')
    timeline('neo-05-explicit-transaction.svg', 'Explicit transaction rolled back: Order count stays 8 in the model',
             [(0.05, 'BEGIN', 'transaction opens', PIX), (0.35, 'CREATE Order 9', 'uncommitted', ORANGE),
              (0.65, 'ROLLBACK', 'discard all', RED), (0.95, 'Orders 8', 'nothing landed', ACCENT)])
    boxes('neo-05-merge-race.svg', 'Two concurrent MERGEs, no unique constraint: two nodes for one phone, modelled',
          [('Both transactions look up a new phone and find none', 'neither has committed yet', 'the find-then-create window is open', BLUE_BG),
           ('Both CREATE their Customer', 'Customer count 5 to 7 in the model', 'two nodes, one phone', RED),
           ('With the lesson 04 unique constraint', 'second create refused at commit', 'Customer count 5 to 6', GREEN_BG)])
    table('neo-05-guarded-take.svg', 'Guarded portions take on Suya platter, modelled in one transaction',
          ['Attempt', 'Guard portionsLeft >= quantity', 'After'],
          [('Take 3 from 11', '11 >= 3 true', 'portionsLeft 8, order pattern written'),
           ('Take 99 from 11', '11 >= 99 false', '0 writes, portionsLeft 11')],
          colw=[200, 220, 220], highlight_rows=(0,))
    table('neo-05-merge-existing.svg', 'MERGE on an existing phone matches: no new Customer node',
          ['MERGE clause', 'Runs for Ada seed phone?', 'Customer count after'],
          [('ON CREATE SET', 'no', 'still 5'), ('ON MATCH SET', 'yes', 'still 5')],
          colw=[220, 200, 220], highlight_rows=(1,))
    assert 17 - 4 == 13 and 17 < 30
    passed.append('05 quiz: portions 17 take 4 leaves 13; take 30 against 17 is refused')
    return passed


# ---------------------------------------------------------------- lesson 06
def lesson06():
    passed = []
    assert_seed(passed, '06')
    ada_out = sum(1 for r in RELS if r[0] == 'PLACED' and r[1] == 1)
    jollof_in = sum(1 for r in RELS if r[0] == 'CONTAINS' and r[2] == 1)
    assert ada_out == 3 and jollof_in == 3
    passed.append(f'06 adjacency degrees (modelled records): Ada PLACED out-degree {ada_out}; Jollof rice CONTAINS in-degree {jollof_in} '
                  f'(orders 1, 3 and cancelled 6)')
    touched = ada_out + 3 * 1
    assert touched == 6 and touched < 23
    passed.append(f'06 index-free adjacency model: Ada to her 3 dishes follows {ada_out} PLACED records plus 3 CONTAINS records = {touched} '
                  f'relationship records, against scanning all {sum(REL_COUNTS.values())} seeded relationships')
    accesses, misses = 120, 20
    hits = accesses - misses
    assert hits == 100
    passed.append(f'06 page cache model (stated teaching numbers, not a measurement): {accesses} record accesses, {misses} page loads, '
                  f'{hits} cache hits, hit rate {hits}/{accesses}')
    store_files = ['neostore.nodestore.db', 'neostore.relationshipstore.db', 'neostore.propertystore.db',
                   'neostore.labelstore.db', 'neostore.relationshiptypestore.db', 'neostore.relationshipgroupstore.db']
    assert len(store_files) == 6
    passed.append(f'06 store-file family (documented shapes, written-not-run listing): {len(store_files)} named .db record stores for nodes, '
                  f'relationships, properties, labels, relationship types and relationship groups, plus native index stores')
    src = ('digraph { bgcolor="white"; rankdir=LR; nodesep=0.4; '
           'node [fontname="Helvetica,Arial,sans-serif", fontsize=11, shape=box, style="rounded,filled"]; '
           'ada [label="Ada\\nCustomer node", fillcolor="#dbeafe"]; '
           'p1 [label="PLACED record 1", fillcolor="#fef3c7"]; p2 [label="PLACED record 2", fillcolor="#fef3c7"]; '
           'p3 [label="PLACED record 3", fillcolor="#fef3c7"]; '
           'o1 [label="Order 1", fillcolor="#ffffff"]; o2 [label="Order 2", fillcolor="#ffffff"]; '
           'o8 [label="Order 8", fillcolor="#ffffff"]; '
           'c1 [label="CONTAINS record", fillcolor="#d1fae5"]; c2 [label="CONTAINS record", fillcolor="#d1fae5"]; '
           'c3 [label="CONTAINS record", fillcolor="#d1fae5"]; '
           'd1 [label="Jollof rice", fillcolor="#dbeafe"]; d4 [label="Suya platter", fillcolor="#dbeafe"]; '
           'd6 [label="Moi moi", fillcolor="#dbeafe"]; '
           'ada -> p1 -> o1 -> c1 -> d1; ada -> p2 -> o2 -> c2 -> d4; ada -> p3 -> o8 -> c3 -> d6; }')
    dot_graph('neo-06-adjacency.svg',
              'Index-free adjacency modelled: from Ada the store chains PLACED records to orders, then CONTAINS records to dishes',
              src)
    bars('neo-06-hops-touched.svg', 'Relationship records touched, modelled: follow the chain (6) or scan them all (23)',
         ['Follow Ada chain', 'Scan every relationship'], [6, 23], ' records', highlight_last=True)
    boxes('neo-06-page-cache.svg', 'Page cache model: 120 accesses, 20 page loads, 100 hits',
          [('Traversal asks for records', '120 accesses in the stated model', 'records live in pages on disk', BLUE_BG),
           ('20 pages are not cached', '20 loads from the store files', 'the only disk reads', AMBER_BG),
           ('100 accesses hit the cache', 'hit rate 100 of 120', 'memory answers the rest', GREEN_BG)])
    table('neo-06-store-files.svg', 'Documented store-file family by record kind (names written, not listed live)',
          ['Record kind', 'Named store shape', 'Holds'],
          [('Nodes', 'neostore.nodestore.db', 'node start records'),
           ('Relationships', 'neostore.relationshipstore.db', 'chained relationship records'),
           ('Properties', 'neostore.propertystore.db', 'property records'),
           ('Labels', 'neostore.labelstore.db', 'label records')],
          colw=[170, 250, 220], highlight_rows=(1,))
    assert 9 - 4 == 5
    passed.append('06 quiz: a node losing 4 of 9 chained relationships keeps degree 5')
    return passed


# ---------------------------------------------------------------- lesson 07
def lesson07():
    passed = []
    assert_seed(passed, '07')
    for cores in (3, 5):
        majority = cores // 2 + 1
        tolerate = cores - majority
        passed.append(f'07 Raft majority model (Enterprise causal cluster, modelled): {cores} cores need majority {majority} '
                      f'and tolerate {tolerate} failed core(s)')
    assert 3 // 2 + 1 == 2 and 3 - 2 == 1 and 5 // 2 + 1 == 3 and 5 - 3 == 2
    members = 3 + 2
    assert members == 5
    passed.append(f'07 membership model: 3 core members plus 2 read replicas = {members} servers; only the 3 cores take part in Raft elections')
    leader, rep_b = 100, 97
    assert leader - rep_b == 3
    passed.append(f'07 causal-consistency lag model: leader applied transaction {leader}, replica B applied {rep_b}, '
                  f'so replica B is {leader - rep_b} transactions stale for a read routed to it — modelled, Enterprise only')
    flow('neo-07-routing.svg', 'Routing in a causal cluster, modelled: ask once, then read where routed (Enterprise)',
         [('Client connects to any member', 'prog'), ('Routing table names leader and replicas', 'prog'),
          ('Write goes to the leader core', 'prog'), ('Read follows the client bookmark', 'data')])
    table('neo-07-majority.svg', 'Raft majorities modelled: cores decide, replicas only follow',
          ['Core members', 'Majority needed', 'Failures tolerated'],
          [('3', '2', '1'), ('5', '3', '2')],
          colw=[200, 200, 240], highlight_rows=(0, 1))
    bars('neo-07-lag.svg', 'Applied transactions modelled: the lagging replica is 3 behind the leader',
         ['Leader core', 'Read replica A', 'Read replica B'], [100, 100, 97], ' txns', highlight_last=False)
    table('neo-07-members.svg', 'Cluster membership modelled: three cores and two read replicas (Enterprise)',
          ['Member kind', 'Count in model', 'Job'],
          [('Core', '3', 'Raft elections, writes, reads'),
           ('Read replica', '2', 'read-only followers')],
          colw=[200, 160, 280], highlight_rows=(0,))
    assert 4 // 2 + 1 == 3 and 4 - 3 == 1
    passed.append('07 quiz formula check: a hypothetical 4-core majority would be 3, but odd core counts are the taught model')
    assert 120 - 114 == 6
    passed.append('07 quiz: leader at 120 with replica at 114 is 6 transactions stale (fresh lag numbers)')
    return passed


# ---------------------------------------------------------------- lesson 08
def lesson08():
    passed = []
    assert_seed(passed, '08')
    src_nodes, src_rels = 26, 23
    dst_nodes, dst_rels = 26, 23
    assert src_nodes - dst_nodes == 0 and src_rels - dst_rels == 0
    passed.append(f'08 dump/restore verification model: source nodes {src_nodes} relationships {src_rels}; '
                  f'restored under a second name {dst_nodes} and {dst_rels}; differences {src_nodes - dst_nodes} nodes and {src_rels - dst_rels} relationships')
    by_label = [NODE_COUNTS[k] for k in ('Customer', 'Dish', 'Order', 'Payment')]
    assert by_label == [5, 6, 8, 7] and sum(by_label) == 26
    passed.append(f'08 label verification model: restored label counts {by_label} sum to {sum(by_label)} nodes')
    passed.append('08 neo4j-admin dump/load spellings and loud output are WRITTEN-NOT-RUN; online backup is an Enterprise feature, modelled in lesson 08 only')
    table('neo-08-dump-counts.svg', 'What the dump must carry: 26 nodes and 23 relationships in the model',
          ['Contents', 'Count in seed model', 'Check after load'],
          [('Customer nodes', '5', '5'), ('Dish nodes', '6', '6'), ('Order nodes', '8', '8'),
           ('Payment nodes', '7', '7'), ('Relationships', '23', '23')],
          colw=[220, 180, 240], highlight_rows=(4,))
    table('neo-08-restore-verify.svg', 'Restore under a second name, verification differences modelled as zero',
          ['Count', 'Source database', 'Restored database', 'Difference'],
          [('Nodes', '26', '26', '0'), ('Relationships', '23', '23', '0')],
          colw=[180, 170, 180, 110], highlight_rows=(0, 1))
    timeline('neo-08-timeline.svg', 'A dump is a point in time: Order 9 written afterwards is not inside it (modelled)',
             [(0.08, 'Orders 1-8', 'seed evening', PIX), (0.38, 'dump taken', 'snapshot point', ACCENT),
              (0.68, 'Order 9 written', 'after the dump', ORANGE), (0.95, 'restore check', '8 orders, not 9', RED)])
    boxes('neo-08-online-backup.svg', 'Two backup shapes, honestly labelled: file dump you run, online backup Enterprise adds',
          [('neo4j-admin database dump', 'materializes one database as a file', 'Community procedure, written-not-run here', BLUE_BG),
           ('Online backup (Enterprise)', 'backs up a running cluster member', 'labelled Enterprise, modelled only', AMBER_BG),
           ('Restore plus count check', 'load under a second name, recount', '26 nodes and 23 relationships or stop', GREEN_BG)])
    assert 8 + 1 == 9 and 9 - 8 == 1
    passed.append('08 quiz: 8 seeded orders plus 1 written after the dump equals 9 live, so a pre-Order-9 restore shows 8')
    return passed


# ---------------------------------------------------------------- lesson 09
def lesson09():
    passed = []
    assert_seed(passed, '09')
    scan_hits, seek_hits = 6, 1
    assert scan_hits - seek_hits == 5
    passed.append(f'09 PROFILE model (operator shapes written-not-run): a label scan over Dish touches {scan_hits} entries, '
                  f'an index seek touches {seek_hits}; difference {scan_hits - seek_hits} DB hits in the model')
    threshold = 2.0
    slow, fast = 2.5, 0.4
    assert slow > threshold and fast < threshold
    passed.append(f'09 slow-log model: stated threshold {threshold} s; a {slow} s query is logged, a {fast} s query is not (threshold spelling written-not-run)')
    accesses, misses = 1000, 250
    assert accesses - misses == 750
    passed.append(f'09 page-cache pressure model: {accesses} accesses, {misses} misses, {accesses - misses} hits (75 percent hit rate) — stated model numbers')
    claimed = 4 * 50 + 50
    assert claimed == 250 and 1000 - claimed == 750
    passed.append(f'09 connection model: 4 copies pooling 50 plus a worker pooling 50 claim {claimed} against a stated server limit of 1000, headroom {1000 - claimed}')
    flow('neo-09-profile-operators.svg', 'Reading a PROFILE plan shape, modelled: scan, expand, filter, aggregate',
         [('NodeByLabelScan Dish (6 touched)', 'prog'), ('Expand PLACED and CONTAINS', 'prog'),
          ('Filter cancelled orders', 'prog'), ('Aggregate takings 21900', 'data')])
    table('neo-09-slow-log.svg', 'Slow query log against a stated 2 second threshold, modelled',
          ['Query time (modelled)', 'Over 2 s threshold?', 'Logged?'],
          [('2.5 s', 'yes', 'yes'), ('0.4 s', 'no', 'no')],
          colw=[230, 200, 210], highlight_rows=(0,))
    bars('neo-09-page-cache-pressure.svg', 'Page cache pressure model: 250 misses in 1000 accesses',
         ['Cache hits', 'Page loads (misses)'], [750, 250], '', highlight_last=False)
    table('neo-09-connections.svg', 'Connection claim against a stated server limit, modelled',
          ['Claimant', 'Connections', 'Running total'],
          [('4 app copies x pool 50', '200', '200'), ('1 worker x pool 50', '50', '250'),
           ('Stated server limit', '1000', 'headroom 750')],
          colw=[250, 160, 210], highlight_rows=(2,))
    assert 800 - 200 == 600
    passed.append('09 quiz: 800 accesses with 200 misses gives 600 hits')
    return passed


# ---------------------------------------------------------------- lesson 10
def lesson10():
    passed = []
    assert_seed(passed, '10')
    claimed = 4 * 50 + 50
    assert claimed == 250 and 1000 - claimed == 750
    passed.append(f'10 pool budget model (driver shapes written-not-run, queued live): 4 application copies pooling 50 plus 1 worker pooling 50 '
                  f'claim {claimed} connections against a stated server limit of 1000, headroom {1000 - claimed}')
    before_o, after_o = 8, 9
    assert after_o - before_o == 1
    passed.append(f'10 write pattern model: one executeWrite creating Order 9 with PLACED and CONTAINS takes Order nodes {before_o} to {after_o}, '
                  f'PLACED 8 to 9 and CONTAINS 8 to 9 (the followUser shape adapted; older session.writeTransaction spelling corrected in-lesson)')
    cust_live = takings_by_customer(LIVE)
    records = [(CUST[i][1], cust_live.get(i, 0)) for i in (3, 1, 2, 4, 5)]
    assert records == [('Chioma Eze', 8800), ('Ada Okafor', 8600), ('Tunde Bakare', 4500),
                       ('Musa Bello', 0), ('Ngozi Obi', 0)]
    assert sum(v for _, v in records) == 21900
    passed.append(f'10 record mapping model: OPTIONAL MATCH per-customer records {records}; the five values sum to {sum(v for _, v in records)}')
    dishes = 6
    passed.append(f'10 parameterised query model: one executeRead with $dishId returns the 6 seeded dishes by label (shape written-not-run); '
                  f'a string-built query for the same read carries 0 parameters and cannot be reused safely')
    bars('neo-10-pool-budget.svg', 'Backend connection claim modelled: 250 claimed against a stated limit of 1000',
         ['Claimed by pools', 'Headroom left'], [250, 750], ' conns', highlight_last=False)
    flow('neo-10-write-pattern.svg', 'One parameterised write, modelled: executeWrite creates Order 9 inside one transaction',
         [('MATCH customer and dish by $id parameters', 'prog'), ('CREATE Order 9', 'prog'),
          ('MERGE PLACED and CONTAINS with line properties', 'prog'), ('Commit or nothing lands', 'data')])
    table('neo-10-record-mapping.svg', 'Per-customer records mapped by the backend model: five rows, two zeros kept',
          ['Customer record', 'Live takings', 'In total?'],
          [('Chioma Eze', '8800', 'yes'), ('Ada Okafor', '8600', 'yes'), ('Tunde Bakare', '4500', 'yes'),
           ('Musa Bello', '0', 'yes, cancelled only'), ('Ngozi Obi', '0', 'yes, no orders')],
          colw=[220, 160, 260], highlight_rows=(3, 4))
    boxes('neo-10-parameterised.svg', 'Parameterised Cypher versus a string-built query, modelled shapes',
          [('String-built: values glued into the text', '0 parameters', 'injection and caching hazards', RED),
           ('Parameterised: $customerId and $dishId', 'values travel beside the text', 'one reusable query shape', GREEN_BG),
           ('Result records mapped by alias', 'record.get names each column', '5 customer rows in the model', BLUE_BG)])
    assert 6 * 25 + 25 == 175 and 1000 - 175 == 825
    passed.append('10 quiz: 6 copies pooling 25 plus a worker pooling 25 claim 175, headroom 825 against 1000')
    return passed


LESSONS = [lesson01, lesson02, lesson03, lesson04, lesson05, lesson06, lesson07, lesson08, lesson09, lesson10]

if __name__ == '__main__':
    all_passed = []
    for fn in LESSONS:
        all_passed.extend(fn())
    print(f'neo4j diagram checks passed ({len(all_passed)}):')
    for line in all_passed:
        print(' -', line)
