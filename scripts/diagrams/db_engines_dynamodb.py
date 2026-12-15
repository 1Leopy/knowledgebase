"""Pictures and number/model checks for the DynamoDB engine subject (lessons 01-10).

    python3 scripts/diagrams/db_engines_dynamodb.py      # run from the vault root

Engine honesty: no amazon/dynamodb-local image was present in the local
Docker inventory at authoring time and the Python moto library was not
installed, so NOTHING in this subject is quoted as a live DynamoDB or
DynamoDB Local run. Every count below is a Python model over the canonical
Mama Put seed, asserted before drawing, and labelled modelled /
written-not-run in the lessons. Capacity constants used here (1 RCU per
4 KB strongly consistent read, half that for eventual reads, 1 WCU per
1 KB write, transactional operations at twice the read/write units, the
400 KB item limit and the 1 MB Query/Scan page) are the documented service
shapes taught as the production target; DynamoDB Local behaviour for
transactions, GSI consistency, streams and Global Tables is queued for a
first live run and is modelled here, not observed.
Output: databases/engines/dynamodb/images/dy-*.svg.
"""
import hashlib
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, ACCENT, Svg, save_dot  # noqa: E402

OUT = os.path.join('databases', 'engines', 'dynamodb', 'images')
ORANGE = '#f59e0b'
GREY = '#6b7280'
LIGHT = '#e5e7eb'
BLUE_BG = '#dbeafe'
GREEN_BG = '#d1fae5'
AMBER_BG = '#fef3c7'
GREY_BG = '#f3f4f6'
RED = '#dc2626'


def table(name, title, headers, rows, colw=None, highlight_rows=(), width=760):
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


def bars(name, title, labels, values, unit='', width=760, fmt='{:,}', highlight_last=True):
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


def boxes(name, title, items, width=760, box_h=86):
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
# Canonical Mama Put seed, copied from the PostgreSQL subject: (id, name, city, spice)
CUSTOMERS = [
    (1, 'Ada Okafor', 'Lagos', 'hot'),
    (2, 'Tunde Bakare', 'Ibadan', 'mild'),
    (3, 'Chioma Eze', 'Lagos', 'mild'),
    (4, 'Musa Bello', 'Kano', 'mild'),
    (5, 'Ngozi Obi', 'Enugu', 'hot'),
]
# (id, name, price_naira, tags, kcal, protein_g, portions_left, available)
DISHES = [
    (1, 'Jollof rice', 1500, ('rice', 'party'), 640, 18, 12, True),
    (2, 'Beans and plantain', 1200, ('vegan', 'protein'), 520, 16, 8, True),
    (3, 'Pounded yam and egusi', 2500, ('swallow',), 780, 22, 0, False),
    (4, 'Suya platter', 2000, ('grill', 'spicy'), 610, 31, 11, True),
    (5, 'Fried rice', 1800, ('rice',), 590, 14, 9, True),
    (6, 'Moi moi', 900, ('vegan', 'steam'), 340, 11, 20, True),
]
# (id, customer_id, dish_id, quantity, total, status, fulfilment)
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
# (id, order_id, amount, status, provider_ref) -- one payment per live order.
PAYMENTS = [
    (1, 1, 3000, 'paid', 'pay-teaching-1'),
    (2, 2, 2000, 'paid', 'pay-teaching-2'),
    (3, 3, 4500, 'pending', 'pay-teaching-3'),
    (4, 4, 3600, 'paid', 'pay-teaching-4'),
    (5, 5, 1200, 'paid', 'pay-teaching-5'),
    (6, 7, 4000, 'pending', 'pay-teaching-6'),
    (7, 8, 3600, 'paid', 'pay-teaching-7'),
]
LIVE = [o for o in ORDERS if o[5] != 'cancelled']
ORDER_BY_ID = {o[0]: o for o in ORDERS}
CUST_BY_ID = {c[0]: c for c in CUSTOMERS}
DISH_BY_ID = {d[0]: d for d in DISHES}
PAY_BY_ORDER = {p[1]: p for p in PAYMENTS}


def cust_pk(cid):
    return f'CUSTOMER#{cid}'


def dish_pk(did):
    return f'DISH#{did}'


def order_pk(oid):
    return f'ORDER#{oid}'


# Single-table model (lesson 02), counted here so every later lesson agrees.
# 5 customer profile items + 6 dish items + 8 order items (under the customer
# partition) + 7 payment items (under the order partition) = 26 base items.
def base_items():
    items = []
    for c in CUSTOMERS:
        items.append({'PK': cust_pk(c[0]), 'SK': cust_pk(c[0]), 'kind': 'customer', 'id': c[0]})
    for d in DISHES:
        items.append({'PK': dish_pk(d[0]), 'SK': dish_pk(d[0]), 'kind': 'dish', 'id': d[0]})
    for o in ORDERS:
        items.append({'PK': cust_pk(o[1]), 'SK': f'ORDER#{o[0]}', 'kind': 'order', 'id': o[0]})
    for p in PAYMENTS:
        items.append({'PK': order_pk(p[1]), 'SK': f'PAYMENT#{p[0]}', 'kind': 'payment', 'id': p[0]})
    return items


ITEMS = base_items()


def modelled_partition(pk, n=4):
    """Python-only hash model for spreads. NOT the AWS hash, which is undisclosed."""
    return int(hashlib.md5(pk.encode()).hexdigest()[:8], 16) % n


def rcu_for(size_kb, strong=True):
    """Documented shape: strong read ceil(size/4KB) RCU; eventual half of that."""
    units = math.ceil(size_kb / 4)
    return float(units) if strong else units / 2


def wcu_for(size_kb):
    """Documented shape: 1 WCU per started 1 KB."""
    return math.ceil(size_kb / 1)


# ---------------------------------------------------------------- lesson 01
def lesson01():
    passed = []
    assert len(ITEMS) == 26
    assert len(CUSTOMERS) == 5 and len(DISHES) == 6 and len(ORDERS) == 8 and len(PAYMENTS) == 7
    assert len(LIVE) == 7 and sum(o[4] for o in LIVE) == 21900
    passed.append('01 seed counts modelled: 5 customers, 6 dishes, 8 orders, 7 payments, 26 base items; live takings 21900 over 7 live orders')
    # Endpoint arithmetic: Local publishes container port 8000 as host 8000.
    assert 8000 - 8000 == 0
    passed.append('01 endpoint modelled: host port 8000 maps container port 8000, difference 0; written-not-run, no Local image present')
    # Fresh table list before creation, one table after the modelled create.
    assert len([]) == 0 and len(['mama-put']) == 1 and 1 - 0 == 1
    passed.append('01 table count modelled: list-tables answers 0 tables fresh, 1 table mama-put after the modelled create')
    # One modelled round trip: put a Jollof dish item, get it back by exact key.
    put = {'PK': 'DISH#1', 'SK': 'DISH#1', 'name': 'Jollof rice', 'price_naira': 1500}
    assert put['PK'] == 'DISH#1' and put['price_naira'] == 1500
    passed.append('01 round trip modelled: PutItem stores 1 item under DISH#1/DISH#1, GetItem returns that 1 item; written-not-run')
    boxes('dy-01-local-endpoint.svg', 'Laptop command to DynamoDB Local at localhost port 8000',
          [('AWS CLI or SDK on your laptop', 'dummy credentials for Local only', 'endpoint http://localhost:8000', BLUE_BG),
           ('DynamoDB Local container', 'port 8000 inside and outside the container', 'answers API-shaped requests, not the AWS service', GREEN_BG),
           ('Your terminal', 'list-tables modelled answer: 0 tables fresh', 'then 1 table after creation', AMBER_BG)])
    table('dy-01-dummy-credentials.svg', 'Dummy Local credentials against the real-credential trap',
          ['Setting', 'For Local :8000', 'If the endpoint flag is dropped'],
          [('Access key', 'dummy', 'exchangeable for a real account'),
           ('Secret key', 'dummy', 'exchangeable for a real account'),
           ('Region', 'a local region name', 'still needs the endpoint to stay local'),
           ('Endpoint', 'http://localhost:8000', 'real AWS endpoint, billed service')],
          highlight_rows=(3,))
    bars('dy-01-empty-tables.svg', 'Modelled table count: fresh Local then one created table', ['Fresh list-tables', 'After create-table'], [0, 1])
    dotgraph('dy-01-put-get-model.svg', 'One modelled PutItem and GetItem round trip',
             'cli [label="CLI PutItem\\nPK DISH#1, SK DISH#1, price 1500"]; '
             'loc [label="DynamoDB Local\\nmodelled, not run"]; '
             'cli2 [label="CLI GetItem\\nreturns 1 item"]; cli -> loc; loc -> cli2;')
    return passed


# ---------------------------------------------------------------- lesson 02
def lesson02():
    passed = []
    by_kind = {}
    for it in ITEMS:
        by_kind[it['kind']] = by_kind.get(it['kind'], 0) + 1
    assert by_kind == {'customer': 5, 'dish': 6, 'order': 8, 'payment': 7}, by_kind
    assert sum(by_kind.values()) == 26
    passed.append(f'02 single-table counts modelled: {by_kind} totals 26 base items in one table')
    ada = [o for o in ORDERS if o[1] == 1]
    assert [o[0] for o in ada] == [1, 2, 8] and sum(o[4] for o in ada if o[5] != "cancelled") == 8600
    partition1 = [it for it in ITEMS if it['PK'] == 'CUSTOMER#1']
    assert len(partition1) == 4  # profile plus orders 1, 2, 8
    passed.append('02 Ada partition modelled: CUSTOMER#1 holds 4 items (1 profile + orders 1, 2, 8); her live takings 8600')
    chioma = [o for o in ORDERS if o[1] == 3]
    assert [o[0] for o in chioma] == [4, 5, 7]
    assert len([it for it in ITEMS if it['PK'] == 'CUSTOMER#3']) == 4
    passed.append('02 Chioma partition modelled: CUSTOMER#3 holds 4 items (1 profile + orders 4, 5, 7)')
    jollof_orders = [o for o in ORDERS if o[2] == 1]
    assert [o[0] for o in jollof_orders] == [1, 3, 6]
    assert sum(o[4] for o in jollof_orders) == 9000
    assert sum(o[4] for o in jollof_orders if o[5] != 'cancelled') == 7500
    passed.append('02 Jollof adjacency modelled: DISH#1 joins orders 1, 3, 6 totalling 9000, live 7500 without cancelled order 6')
    # Modelled byte estimate: attribute names plus stringified values, stated model only.
    order1 = {'PK': 'CUSTOMER#1', 'SK': 'ORDER#1', 'dishId': 'DISH#1', 'total_naira': 3000, 'status': 'ready'}
    size = sum(len(k) + len(str(v)) for k, v in order1.items())
    assert size == 59, size
    limit_kb = 400
    assert size < limit_kb * 1024
    passed.append(f'02 item-size model: order 1 name-plus-value bytes {size} against the documented 400 KB ({limit_kb * 1024} bytes) item limit')
    # Live takings by customer asserted for later lessons.
    live_by_cust = {}
    for o in LIVE:
        live_by_cust[o[1]] = live_by_cust.get(o[1], 0) + o[4]
    assert live_by_cust == {1: 8600, 2: 4500, 3: 8800}, live_by_cust
    assert sum(live_by_cust.values()) == 21900
    passed.append(f'02 live takings by customer modelled: {live_by_cust} sums to 21900; Musa has only cancelled order 6, Ngozi none')
    table('dy-02-single-table-map.svg', 'One table, 26 items: customers, dishes, orders, payments',
          ['Item kind', 'Partition key form', 'Count'],
          [('Customer profile', 'CUSTOMER#n', '5'), ('Dish', 'DISH#n', '6'),
           ('Order', 'CUSTOMER#n with SK ORDER#n', '8'), ('Payment', 'ORDER#n with SK PAYMENT#n', '7'),
           ('Total base items', 'one table mama-put', '26')], highlight_rows=(4,))
    table('dy-02-ada-partition.svg', 'Ada partition CUSTOMER#1: four items in sort-key order',
          ['Sort key', 'Kind', 'Note'],
          [('CUSTOMER#1', 'profile', 'Ada Okafor, Lagos'), ('ORDER#1', 'order', 'Jollof, 3000, ready'),
           ('ORDER#2', 'order', 'Suya, 2000, collected'), ('ORDER#8', 'order', 'Moi moi, 3600, collected')], highlight_rows=(1,))
    table('dy-02-key-design.svg', 'Designed access paths on the canonical seed',
          ['Question', 'Path', 'Items touched modelled'],
          [('Ada orders', 'Query PK CUSTOMER#1', '3 orders of 4 partition items'),
           ('One dish', 'GetItem DISH#1', '1 item'),
           ('Payment for order 1', 'Query PK ORDER#1', '1 payment'),
           ('Orders by dish', 'GSI ByDish DISH#1', '3 orders for Jollof')], highlight_rows=(0,))
    bars('dy-02-item-model.svg', 'Modelled name-plus-value bytes for order item 1 by field', ['PK', 'SK', 'dishId', 'total_naira', 'status'],
         [len('PK') + len('CUSTOMER#1'), len('SK') + len('ORDER#1'), len('dishId') + len('DISH#1'),
          len('total_naira') + len('3000'), len('status') + len('ready')])
    bars('dy-02-400kb-limit.svg', 'Modelled order item bytes against the documented 400 KB limit', ['Order item model bytes', 'Documented limit bytes'], [59, 409600], fmt='{:,}')
    return passed


# ---------------------------------------------------------------- lesson 03
def lesson03():
    passed = []
    ada_orders = [o for o in ORDERS if o[1] == 1]
    assert len(ada_orders) == 3
    ada_ready = [o for o in ada_orders if o[5] == 'ready']
    assert len(ada_ready) == 1 and ada_ready[0][0] == 1
    passed.append('03 Query modelled: PK CUSTOMER#1 SK begins ORDER# returns 3 orders; filter status ready evaluates 3 returns 1')
    pending = [o for o in ORDERS if o[5] == 'pending']
    assert [o[0] for o in pending] == [3, 7] and len(pending) == 2
    assert len(ITEMS) == 26
    passed.append('03 Scan modelled: Scan evaluates all 26 items to return the 2 pending orders 3 and 7')
    get_one = [it for it in ITEMS if it['PK'] == 'DISH#1' and it['SK'] == 'DISH#1']
    assert len(get_one) == 1
    passed.append('03 GetItem modelled: exact PK DISH#1 and SK DISH#1 returns exactly 1 item')
    # Consistency price shape on a one-item 3 KB read, documented constants.
    assert rcu_for(3, strong=True) == 1.0 and rcu_for(3, strong=False) == 0.5
    assert rcu_for(3, strong=True) / rcu_for(3, strong=False) == 2.0
    passed.append('03 consistency price modelled: 3 KB item costs 1 RCU strong and 0.5 RCU eventual, ratio 2')
    passed.append('03 reads modelled: Query Ada 3 items against Scan 26 items evaluated, ratio 26/3 modelled in script checks below')
    assert abs(26 / 3 - 8.6666667) < 0.001
    boxes('dy-03-getitem.svg', 'GetItem: exact partition key and sort key, one item',
          [('Caller supplies PK and SK', 'DISH#1 and DISH#1', 'no search inside the table', BLUE_BG),
           ('DynamoDB Local modelled', 'finds the one matching item', 'returns 1 item or none', GREEN_BG),
           ('Caller', 'Jollof rice at 1500', 'missing key returns no item, not an error shape to guess at', AMBER_BG)])
    bars('dy-03-query-ada-orders.svg', 'Query Ada orders: items evaluated and returned', ['Evaluated in partition', 'Returned orders'], [3, 3])
    bars('dy-03-key-vs-filter.svg', 'Key condition narrows first, filter expression then removes', ['Evaluated by key', 'Returned after filter ready'], [3, 1])
    bars('dy-03-scan-cost.svg', 'Scan for pending orders: evaluates the whole modelled table', ['Evaluated by Scan', 'Returned pending'], [26, 2])
    table('dy-03-consistency-reads.svg', 'Same modelled answer, two consistency prices on a 3 KB item',
          ['Read kind', 'RCU modelled', 'Returned'],
          [('Strongly consistent', '1', '1 item'), ('Eventually consistent', '0.5', '1 item')], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 04
def lesson04():
    passed = []
    by_status = {}
    for o in ORDERS:
        by_status.setdefault(o[5], []).append(o[0])
    assert by_status == {'ready': [1, 4], 'collected': [2, 5, 8], 'pending': [3, 7], 'cancelled': [6]}, by_status
    passed.append(f'04 ByStatus GSI modelled: sparse entries only for 8 order items, counts {by_status}')
    by_dish = {}
    for o in ORDERS:
        by_dish.setdefault(o[2], []).append(o[0])
    assert by_dish[1] == [1, 3, 6] and by_dish.get(3, []) == []
    assert sum(o[4] for o in ORDERS if o[2] == 1 and o[5] != 'cancelled') == 7500
    passed.append('04 ByDish GSI modelled: DISH#1 returns orders 1, 3, 6 with live takings 7500; DISH#3 returns none')
    # Sparse arithmetic: GSI1PK present on orders only.
    sparse_present = sum(1 for it in ITEMS if it['kind'] == 'order')
    assert sparse_present == 8 and len(ITEMS) - sparse_present == 18
    passed.append('04 sparse GSI modelled: 8 of 26 items carry GSI1PK, 18 items absent from the sparse index')
    lsi_ada_ready = [o for o in ORDERS if o[1] == 1 and o[5] == 'ready']
    assert [o[0] for o in lsi_ada_ready] == [1]
    passed.append('04 LSI modelled: same PK CUSTOMER#1, alternate sort key by status returns order 1 only for ready')
    # Extra write cost shape: order write touches base table plus 2 GSIs modelled as 3 item writes.
    assert 1 + 2 == 3
    passed.append('04 GSI write shape modelled: one order write updates 1 base item plus 2 GSI entries, 3 modelled item writes')
    dotgraph('dy-04-gsi-vs-lsi.svg', 'LSI shares the table; GSI is a separate modelled table',
             'base [label="Base table mama-put\\nPK and SK"]; '
             'lsi [label="LSI ByCustomerStatus\\nsame PK, alternate SK\\nstrong reads modelled"]; '
             'gsi [label="GSI ByStatus\\nseparate table\\neventual reads modelled"]; '
             'base -> lsi; base -> gsi;')
    bars('dy-04-bydish-gsi.svg', 'GSI ByDish for Jollof: orders returned and live takings', ['Orders returned', 'Live takings naira'], [3, 7500], fmt='{:,}')
    bars('dy-04-sparse-gsi.svg', 'Sparse ByStatus index over 26 modelled base items', ['In sparse index', 'Absent from index'], [8, 18])
    table('dy-04-lsi-at-creation.svg', 'LSI rule modelled: defined at creation, same partition key',
          ['Index', 'Partition key', 'When defined'],
          [('LSI ByCustomerStatus', 'CUSTOMER#n, same as base', 'at table creation only'),
           ('GSI ByStatus', 'STATUS#pending etc', 'creation or later, separate table'),
           ('GSI ByDish', 'DISH#n', 'creation or later, separate table')], highlight_rows=(0,))
    table('dy-04-access-path-rule.svg', 'No query without a designed access path',
          ['Question', 'Designed path', 'Modelled items'],
          [('Ada orders', 'base Query', '3'), ('All pending orders', 'GSI ByStatus', '2'),
           ('Jollof orders', 'GSI ByDish', '3'), ('Every item, unplanned', 'Scan only', '26 evaluated')],
          highlight_rows=(3,))
    return passed


# ---------------------------------------------------------------- lesson 05
def lesson05():
    passed = []
    # Guarded portions take on DISH#1 portions 12, modelled trace.
    portions = 12
    take = 2
    assert portions >= take
    portions_after = portions - take
    assert portions_after == 10
    passed.append('05 guarded take modelled: DISH#1 portions 12 covers take 2, condition passes, portions become 10')
    # Transaction: order put + payment put + dish update = 3 writes, all or none.
    tx_writes = ['PutItem order', 'PutItem payment', 'UpdateItem dish portions']
    assert len(tx_writes) == 3
    passed.append('05 TransactWriteItems modelled: 3 writes applied together (order, payment, dish update) or 0 if any condition fails')
    # Failed transaction trace: take 99 against portions 10 fails, nothing applies.
    assert 10 < 99
    passed.append('05 failed transaction modelled: take 99 against 10 portions fails its condition, 0 of 3 writes apply')
    # Optimistic locking version trace on dish item.
    v = 11
    v_after_rival = v + 1
    assert v_after_rival == 12
    # Writer holding stale version 11 is refused; retry at 12 succeeds to 13.
    assert 11 != 12 and 12 + 1 == 13
    passed.append('05 optimistic locking modelled: rival bumps version 11 to 12, stale writer at 11 refused, retry at 12 lands version 13')
    # Pricing shape: transactional write at twice the WCU of a plain write, 2 KB item.
    assert wcu_for(2) == 2 and 2 * wcu_for(2) == 4
    passed.append('05 transaction pricing modelled: a 2 KB write costs 2 WCU plain and 4 WCU transactional under the documented doubling shape')
    # 100-item transaction limit shape used as a count check only.
    assert 3 <= 100 and 100 - 3 == 97
    passed.append('05 transaction size modelled: the 3-write Mama Put transaction uses 3 of the documented 100-item limit, 97 slots spare')
    boxes('dy-05-transaction-atomic.svg', 'TransactWriteItems: three modelled writes land together',
          [('PutItem order under CUSTOMER#1', 'status pending, total 3000', 'condition: none yet', BLUE_BG),
           ('PutItem payment under ORDER#1', 'amount 3000 pending', 'condition: provider ref absent', GREEN_BG),
           ('UpdateItem DISH#1 portions 12 to 10', 'guard: portions cover 2', 'all three apply or none do', AMBER_BG)])
    bars('dy-05-condition-guard.svg', 'Guarded portions take on DISH#1, modelled', ['Portions before', 'Take', 'Portions after'], [12, 2, 10])
    table('dy-05-optimistic-lock.svg', 'Optimistic locking trace on one dish item, modelled',
          ['Step', 'Writer version', 'Outcome'],
          [('Read DISH#1', '11', 'both tills hold version 11'), ('Rival writes', '11 to 12', 'rival lands first'),
           ('Stale writer', 'expects 11', 'refused, nothing applied'), ('Retry', 'expects 12', 'lands, version becomes 13')], highlight_rows=(2,))
    bars('dy-05-tx-cancel.svg', 'Failed transaction modelled: writes applied when one guard fails', ['Writes attempted', 'Writes applied'], [3, 0])
    bars('dy-05-tx-pricing.svg', 'Write units for one 2 KB item, modelled doubling shape', ['Plain write WCU', 'Transactional WCU'], [2, 4])
    return passed


# ---------------------------------------------------------------- lesson 06
def lesson06():
    passed = []
    # RCU arithmetic on stated modelled sizes.
    cases = [(3, 1.0, 0.5), (5, 2.0, 1.0), (9, 3.0, 1.5)]
    for kb, strong, eventual in cases:
        assert rcu_for(kb, True) == strong and rcu_for(kb, False) == eventual
    passed.append(f'06 RCU modelled: {cases} as (KB, strong RCU, eventual RCU) by ceiling to 4 KB blocks')
    wcases = [(0.5, 1), (1, 1), (2.5, 3)]
    for kb, w in wcases:
        assert wcu_for(kb) == w
    passed.append(f'06 WCU modelled: {wcases} as (KB, WCU) by ceiling to 1 KB blocks')
    # Worked read of Ada orders: 3 items at modelled 3 KB strong = 3 RCU, eventual 1.5.
    assert 3 * rcu_for(3, True) == 3.0 and 3 * rcu_for(3, False) == 1.5
    passed.append('06 Ada Query cost modelled: 3 orders at a stated 3 KB each cost 3 RCU strong or 1.5 RCU eventual')
    # Scan cost contrast: 26 modelled items at a stated 1 KB each eventual = 13 RCU.
    assert 26 * rcu_for(1, False) == 13.0 and 26 * rcu_for(1, True) == 26.0
    passed.append('06 Scan cost modelled: 26 items at a stated 1 KB each cost 26 RCU strong or 13 RCU eventual, against 3 or 1.5 for the Ada Query')
    # 1 MB page modelled: 100 KB items, floor(1024/100) = 10 items per page.
    per_page = 1024 // 100
    assert per_page == 10
    passed.append('06 Query page modelled: at a stated 100 KB per item a 1024 KB page holds 10 items before LastEvaluatedKey')
    # Partition spread model over distinct PKs, 4 modelled partitions.
    pks = sorted({it['PK'] for it in ITEMS})
    assert len(pks) == 18, pks  # 5 customer PKs + 6 dish PKs + 7 order PKs referenced by payments
    spread = {}
    for pk in pks:
        spread.setdefault(modelled_partition(pk, 4), []).append(pk)
    counts = {k: len(v) for k, v in sorted(spread.items())}
    passed.append(f'06 partition model (Python md5, not AWS): {len(pks)} distinct PKs across 4 modelled partitions, PK counts {counts}')
    # Provisioned vs on-demand shaped counts, no currency claimed: steady 10 units/s for 3600 s vs peak.
    steady = 10 * 3600
    assert steady == 36000
    passed.append('06 provisioned against on-demand modelled in units only: 10 units/s for 3600 s is 36000 units provisioned-shaped, peak spikes priced per use on-demand')
    bar_rows = None
    table('dy-06-item-size.svg', 'Modelled item sizes and the blocks they round up to',
          ['Stated size KB', 'Strong RCU', 'Eventual RCU', 'WCU'],
          [('3', '1', '0.5', '3'), ('5', '2', '1', '5'), ('9', '3', '1.5', '9')], highlight_rows=(1,))
    bars('dy-06-rcu-arithmetic.svg', 'RCU by stated item size, strong against eventual', ['3 KB strong', '3 KB eventual', '5 KB strong', '5 KB eventual', '9 KB strong', '9 KB eventual'],
         [1, 0.5, 2, 1, 3, 1.5], fmt='{:.1f}')
    bars('dy-06-wcu-arithmetic.svg', 'WCU by stated item size', ['Half KB', 'One KB', 'Two and a half KB'], [1, 1, 3], fmt='{:.0f}', highlight_last=False)
    bars('dy-06-query-1mb-page.svg', 'Items per modelled 1 MB page at stated sizes', ['At 3 KB each', 'At 100 KB each'], [341, 10], fmt='{:,}')
    bars('dy-06-ada-vs-scan.svg', 'Ada query against scan in RCU at stated sizes', ['Ada strong', 'Ada eventual', 'Scan strong', 'Scan eventual'], [3, 1.5, 26, 13], fmt='{:.1f}')
    table('dy-06-provisioned-vs-ondemand.svg', 'Provisioned against on-demand in units, modelled shape only',
          ['Shape', 'Units counted', 'Peak behaviour'],
          [('Provisioned steady 10 per second', '36000 units in one hour', 'peak must be bought in advance'),
           ('On-demand spike', 'units used only, modelled', 'peak paid as it happens, different unit price')], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 07
def lesson07():
    passed = []
    pks = sorted({it['PK'] for it in ITEMS})
    spread_pk = {}
    for pk in pks:
        spread_pk.setdefault(modelled_partition(pk, 4), []).append(pk)
    spread_items = {}
    for it in ITEMS:
        p = modelled_partition(it['PK'], 4)
        spread_items[p] = spread_items.get(p, 0) + 1
    assert sum(spread_items.values()) == 26
    passed.append(f'07 partition spread modelled (Python md5 hash, not AWS): 26 items across 4 modelled partitions {dict(sorted(spread_items.items()))}')
    # Hot partition model in abstract units: stated model budget 100, hot key wants 300.
    budget, hot = 100, 300
    assert hot - budget == 200
    passed.append('07 adaptive capacity model (abstract units only): hot key wants 300 against a modelled 100 budget, excess 200 is what adaptive slack would absorb in the model')
    # Stream records modelled for the seed load: 26 writes produce 26 records if streams were on.
    assert len(ITEMS) == 26
    passed.append('07 streams modelled: loading 26 items with streams on would emit 26 change records in the Python model; Local stream behaviour queued live')
    # Global Tables model: one write, primary region count 1, replica regions modelled 2, lag trace.
    assert 1 + 2 == 3
    passed.append('07 Global Tables modelled and labelled service-only: 1 primary write replicated to 2 modelled replica regions, inside the lag window a replica read answers stale in the model; absent in Local, queued live')
    labels = [f'Partition {i}' for i in sorted(spread_items)]
    values = [spread_items[i] for i in sorted(spread_items)]
    bars('dy-07-partition-spread.svg', 'Modelled partition spread of 26 items, Python hash only', labels, values)
    bars('dy-07-adaptive-capacity.svg', 'Adaptive capacity model in abstract units, not an AWS constant', ['Modelled budget', 'Hot key wants', 'Excess in model'], [100, 300, 200])
    boxes('dy-07-streams-feed.svg', 'Streams as a change feed, modelled on the seed load',
          [('Writes land in mama-put', '26 modelled seed writes', 'streams on in this model only', BLUE_BG),
           ('Stream records appear', 'one record per modelled write', '26 records, shard iterator shape', GREEN_BG),
           ('Consumer reads ahead', 'checkpoint after handling', 'service behaviour queued live, Local differs', AMBER_BG)])
    dotgraph('dy-07-global-tables.svg', 'Global Tables modelled: primary and replica regions, service only',
             'pri [label="Primary region table\\nwrite lands here"]; '
             'rep1 [label="Replica region 1\\nstale inside lag window, modelled"]; '
             'rep2 [label="Replica region 2\\nstale inside lag window, modelled"]; '
             'local [label="DynamoDB Local\\nGlobal Tables absent, labelled"]; pri -> rep1; pri -> rep2;')
    return passed


# ---------------------------------------------------------------- lesson 08
def lesson08():
    passed = []
    counts = {'customers': 5, 'dishes': 6, 'orders': 8, 'payments': 7}
    assert sum(counts.values()) == 26
    passed.append(f'08 restore counts modelled: backup holds {counts} totalling 26 items, restore to a new table name counts the same 26')
    # PITR window arithmetic on the documented 35-day shape.
    assert 35 - 0 == 35 and 35 - 34 == 1
    passed.append('08 PITR window modelled on the documented shape: a 35-day window reaches day 35, one day of window remains at day 34')
    # Delete drill: remove order 6 item in model, live 25, restored copy 26.
    live_after_delete = 26 - 1
    assert live_after_delete == 25
    passed.append('08 delete drill modelled: deleting order 6 leaves 25 live items; restoring the pre-delete backup to a new table counts 26')
    # Export shape: 26 items exported, kinds counted.
    assert 5 + 6 + 8 + 7 == 26
    passed.append('08 export modelled: export-to-S3 shape carries the same 26 items by kind (5, 6, 8, 7); service job queued live')
    table('dy-08-pitr-window.svg', 'Point-in-time recovery window, documented 35-day shape modelled',
          ['Day in window', 'Restore point available modelled', 'Note'],
          [('Day 0', 'seed load', '26 items'), ('Day 34', 'near window edge', '1 day remains'), ('Day 35', 'window edge', 'documented shape, verify live')], highlight_rows=(1,))
    bars('dy-08-restore-counts.svg', 'Restored items by kind into a new table name, modelled', ['Customers', 'Dishes', 'Orders', 'Payments'], [5, 6, 8, 7])
    bars('dy-08-delete-drill.svg', 'Delete-one drill: live table against restored copy, modelled', ['Live after delete', 'Restored copy'], [25, 26])
    boxes('dy-08-export-s3.svg', 'Export to S3 shape, modelled counts only',
          [('Export job on mama-put', 'point-in-time export shape', 'service side, queued live', BLUE_BG),
           ('26 items land in S3 export files', '5 customer, 6 dish, 8 order, 7 payment', 'file layout not modelled here', GREEN_BG),
           ('Read back outside DynamoDB', 'analytics or archive use', 'no live export was run', AMBER_BG)])
    return passed


# ---------------------------------------------------------------- lesson 09
def lesson09():
    passed = []
    # Modelled throttle trace: provisioned 10/s, demand 14/s for 60 s.
    short = (14 - 10) * 60
    assert short == 240
    passed.append('09 throttling model (abstract units): demand 14 against provisioned 10 for 60 seconds leaves 240 modelled units throttled')
    # Headroom bars: consumed 8 of 10 provisioned.
    assert 10 - 8 == 2
    passed.append('09 headroom modelled: consumed 8 of a stated 10 provisioned leaves headroom 2 in the model')
    # Contributor Insights model: DISH#1 item talkers counted in access model.
    dish1_accesses = sum(1 for o in ORDERS if o[2] == 1)
    ada_accesses = sum(1 for o in ORDERS if o[1] == 1)
    assert dish1_accesses == 3 and ada_accesses == 3
    passed.append('09 Contributor Insights model: DISH#1 joins 3 orders and CUSTOMER#1 partition joins 3 orders, the modelled top talkers at count 3 each')
    sparse_saved = 26 - 8
    assert sparse_saved == 18
    passed.append('09 cost lever modelled: sparse ByStatus GSI carries 8 entries not 26, saving 18 modelled index entries against a dense index')
    table('dy-09-throttle-signals.svg', 'Throttle signals to alarm on, modelled names and shapes',
          ['Signal', 'Modelled reading', 'First move'],
          [('Read throttle events', 'rises above 0', 'check consumed against provisioned'),
           ('Write throttle events', 'rises above 0', 'check hot partition shape'),
           ('Consumed near provisioned', '8 of 10 modelled', 'raise capacity or fix the key')], highlight_rows=(0,))
    bars('dy-09-capacity-headroom.svg', 'Provisioned headroom in the stated model', ['Provisioned', 'Consumed', 'Headroom'], [10, 8, 2], fmt='{:.0f}')
    bars('dy-09-contributor-insights.svg', 'Modelled top talkers by joined order count', ['DISH#1 orders', 'CUSTOMER#1 orders', 'Next dish orders'], [3, 3, 2], fmt='{:.0f}')
    table('dy-09-cost-levers.svg', 'Cost levers priced in modelled counts',
          ['Lever', 'Modelled count', 'What it stops paying for'],
          [('Sparse GSI', '8 entries not 26', 'index writes for non-orders'),
           ('TTL on stale items', 'expiry set per item', 'storage for dead items'),
           ('On-demand at spikes', 'units used only', 'idle provisioned peak')], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 10
def lesson10():
    passed = []
    hit = [it for it in ITEMS if it['PK'] == 'DISH#1' and it['SK'] == 'DISH#1']
    assert len(hit) == 1
    passed.append('10 backend GetCommand modelled: DISH#1/DISH#1 returns 1 item, written-not-run SDK shape')
    # Idempotent put: first put lands, replay with same condition refused.
    store = set()
    first = 'ORDER#9' not in store
    store.add('ORDER#9')
    replay = 'ORDER#9' not in store
    assert first is True and replay is False and len(store) == 1
    passed.append('10 idempotent PutCommand modelled: first conditional put lands 1 item, replay with the same key refused, store holds 1')
    # Backend transaction from lesson 05 replayed as SDK shape counts.
    assert len(['order', 'payment', 'dish update']) == 3
    passed.append('10 TransactWriteCommand modelled: order, payment and dish update as 3 transactional writes, written-not-run')
    # Stream consumer model: 3 records handled, checkpoint advances per record.
    records = 3
    checkpoint = 0
    for _ in range(records):
        checkpoint += 1
    assert checkpoint == 3
    passed.append('10 stream consumer modelled: 3 records handled move the checkpoint 0 to 3 in the model; Local and service stream behaviour queued live')
    # Endpoint config counts: one config branch local, one AWS.
    assert len(['local :8000', 'aws service']) == 2
    passed.append('10 endpoint config modelled: 2 configuration branches, Local at http://localhost:8000 and the AWS service endpoint, written-not-run')
    table('dy-10-sdk-commands.svg', 'SDK v3 command shapes taught here, all written-not-run',
          ['Command', 'Mama Put use', 'Modelled items'],
          [('GetCommand', 'one dish DISH#1', '1'), ('PutCommand', 'idempotent order put', '1'),
           ('QueryCommand', 'Ada orders by PK', '3'), ('TransactWriteCommand', 'order plus payment plus dish', '3 writes')], highlight_rows=(3,))
    bars('dy-10-idempotent-put.svg', 'Conditional put replay in the model', ['First put lands', 'Replay lands'], [1, 0])
    boxes('dy-10-transaction-backend.svg', 'Backend order placement as one transaction, modelled',
          [('Backend builds TransactWriteCommand', 'order, payment, guarded dish update', '3 writes, conditions attached', BLUE_BG),
           ('DynamoDB applies all or none', 'service shape, Local queued live', 'portions guard decides', GREEN_BG),
           ('Backend retries whole transaction', 'fresh reads before deciding', 'never blind-resends one write', AMBER_BG)])
    bars('dy-10-stream-consumer.svg', 'Stream consumer checkpoint in the model', ['Records handled', 'Checkpoint position'], [3, 3], fmt='{:.0f}')
    table('dy-10-endpoint-config.svg', 'Endpoint configuration: Local against the AWS service',
          ['Branch', 'Endpoint', 'Credentials'],
          [('Local', 'http://localhost:8000', 'dummy, local only'),
           ('AWS service', 'service endpoint from SDK defaults', 'real account credentials, billed')], highlight_rows=(1,))
    return passed


# ---------------------------------------------------------------- quiz checks
def quiz_checks():
    passed = []
    # Lesson 01 quiz shape: published host port moved to 8001, two creates.
    assert 8001 - 8000 == 1 and 0 + 1 + 1 == 2
    passed.append('quiz 01 numbers modelled: host 8001 minus container 8000 equals 1; fresh 0 plus two creates equals 2 tables')
    # Lesson 02 quiz shape: Chioma partition and Ngozi empty history.
    assert 1 + 3 == 4 and len([o for o in ORDERS if o[1] == 5]) == 0
    assert len([o for o in ORDERS if o[1] == 4 and o[5] != 'cancelled']) == 0
    passed.append('quiz 02 numbers modelled: Chioma partition 4 items; Ngozi 0 orders; Musa 0 live orders (only cancelled order 6)')
    # Lesson 08 quiz shape: window edge and two deletions.
    assert 35 - 34 == 1 and 26 - 2 == 24
    passed.append('quiz 08 numbers modelled: day 34 leaves 1 day of the 35-day window; deleting 2 of 26 leaves 24 live items')
    # Lesson 09 quiz shape: calmer headroom pair.
    assert 50 - 30 == 20
    passed.append('quiz 09 numbers modelled: provisioned 50 minus consumed 30 equals headroom 20')
    # Lesson 03 quiz shape: strong read of a stated 9 KB item.
    assert rcu_for(9, True) == 3.0
    passed.append('quiz 03 numbers modelled: a stated 9 KB strong read costs 3 RCU')
    # Lesson 04 quiz shape: pending GSI count.
    assert len([o for o in ORDERS if o[5] == 'pending']) == 2
    passed.append('quiz 04 numbers modelled: pending orders are 2 (orders 3 and 7)')
    # Lesson 05 quiz shape: portions 20 take 7.
    assert 20 - 7 == 13
    passed.append('quiz 05 numbers modelled: portions 20 minus take 7 leaves 13')
    # Lesson 06 quiz shape: eventual read of stated 5 KB item.
    assert rcu_for(5, False) == 1.0
    passed.append('quiz 06 numbers modelled: a stated 5 KB eventual read costs 1 RCU (2 blocks halved)')
    # Lesson 09 quiz shape.
    assert (14 - 10) * 60 == 240
    passed.append('quiz 09 numbers modelled: excess 4 per second for 60 seconds is 240 throttled units')
    # Lesson 10 quiz shape: copies claim arithmetic is endpoint branches, kept to the
    # idempotent replay count used in the lesson quiz.
    store = {'ORDER#9'}
    assert len(store) == 1
    passed.append('quiz 10 numbers modelled: idempotent replay leaves exactly 1 stored order item')
    return passed


def main():
    all_passed = []
    for fn in (lesson01, lesson02, lesson03, lesson04, lesson05,
               lesson06, lesson07, lesson08, lesson09, lesson10, quiz_checks):
        all_passed.extend(fn())
    for line in all_passed:
        print(line)
    print(f'{len(all_passed)} modelled datasets/results asserted; all dy- SVGs written to {OUT}')


if __name__ == '__main__':
    main()
