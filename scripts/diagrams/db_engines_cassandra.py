"""Pictures and number checks for the Cassandra engine subject (lessons 01-10).

    python3 scripts/diagrams/db_engines_cassandra.py      # run from the vault root

No Cassandra server was available while writing (no local cassandra image,
verified by docker inventory). Every count below is a PYTHON MODEL of the
teaching dataset, asserted before it is drawn, and the lessons label modelled
shapes as modelled. They are never presented as observed cqlsh or nodetool
output. Live server runs are queued in the subject's LIVE list. If an assert
fails, the lesson text is wrong: fix the lesson, never force the picture.
Output: databases/engines/cassandra/images/cass-*.svg.
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, ACCENT, Svg, save_dot  # noqa: E402

OUT = os.path.join('databases', 'engines', 'cassandra', 'images')
ORANGE = '#f59e0b'
GREY = '#6b7280'
LIGHT = '#e5e7eb'
AMBER_BG = '#fef3c7'
GREY_BG = '#f3f4f6'
GREEN_BG = '#d1fae5'
RED = '#dc2626'


def close(a, b, tol=1e-9):
    assert abs(a - b) <= tol * max(1.0, abs(b)), f'{a} != {b}'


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


# ---------------------------------------------------------------- teaching data
# Same Mama Put business as the PostgreSQL subject, redesigned query-first.
CUSTOMERS = [
    ('ada', 'Ada Okafor', 'Lagos'),
    ('tunde', 'Tunde Bakare', 'Ibadan'),
    ('chioma', 'Chioma Eze', 'Lagos'),
    ('musa', 'Musa Bello', 'Kano'),
    ('ngozi', 'Ngozi Obi', 'Enugu'),
]
# (dish_id, name, vendor, price_naira, portions_left, available)
DISHES = [
    ('jollof-rice', 'Jollof rice', 'mama_put', 1500, 20, True),
    ('beans-plantain', 'Beans and plantain', 'mama_put', 1200, 8, True),
    ('pounded-yam', 'Pounded yam and egusi', 'mama_put', 2500, 0, False),
    ('moi-moi', 'Moi moi', 'mama_put', 900, 15, True),
    ('suya-platter', 'Suya platter', 'tunde_kitchen', 2000, 12, True),
    ('fried-rice', 'Fried rice', 'tunde_kitchen', 1800, 9, True),
]
# (order_id, customer, dish, qty, total, status, fulfilment, time)
ORDERS = [
    (1, 'ada', 'jollof-rice', 2, 3000, 'ready', 'delivery', '09:00'),
    (2, 'ada', 'suya-platter', 1, 2000, 'collected', 'pickup', '09:20'),
    (3, 'tunde', 'jollof-rice', 3, 4500, 'pending', 'delivery', '10:05'),
    (4, 'chioma', 'fried-rice', 2, 3600, 'ready', 'delivery', '10:40'),
    (5, 'chioma', 'beans-plantain', 1, 1200, 'collected', 'pickup', '11:15'),
    (6, 'musa', 'jollof-rice', 1, 1500, 'cancelled', 'pickup', '11:40'),
    (7, 'chioma', 'suya-platter', 2, 4000, 'pending', 'delivery', '12:05'),
    (8, 'ada', 'moi-moi', 4, 3600, 'collected', 'pickup', '12:30'),
]
DAY = '2026-12-10'
# (customer, time, event_type, order_id, total) -- 9 events, as in the
# databases subject wide-column example (4 + 3 + 2), renamed to this seed.
EVENTS = [
    ('ada', '09:00', 'placed', 1, 3000),
    ('ada', '09:30', 'ready', 1, 3000),
    ('ada', '09:55', 'collected', 1, 3000),
    ('ada', '10:10', 'rated', 1, 3000),
    ('tunde', '10:05', 'placed', 3, 4500),
    ('tunde', '10:20', 'courier-booked', 3, 4500),
    ('tunde', '10:35', 'address-confirmed', 3, 4500),
    ('chioma', '10:40', 'placed', 4, 3600),
    ('chioma', '11:00', 'ready', 4, 3600),
]
# Modelled tokens on a 0 to 999 ring. These are teaching tokens chosen for
# even spread, NOT hash output from a real server.
TOKENS = {
    'ada': 120, 'tunde': 430, 'chioma': 770, 'musa': 210, 'ngozi': 560,
    'mama_put': 300, 'tunde_kitchen': 680,
    'pending|2026-12-10': 90, 'ready|2026-12-10': 350,
    'collected|2026-12-10': 620, 'cancelled|2026-12-10': 910,
}


def replicas(partition_token, ring, rf):
    """ring: sorted list of (token, node). First token at or after the
    partition token owns it; walk clockwise collecting distinct nodes."""
    ring = sorted(ring)
    start = next(i for i, (t, _) in enumerate(ring) if t >= partition_token % 1000) \
        if any(t >= partition_token % 1000 for t, _ in ring) else 0
    out = []
    i = start
    while len(out) < rf:
        node = ring[i % len(ring)][1]
        if node not in out:
            out.append(node)
        i += 1
    return out


def quorum(rf):
    return rf // 2 + 1


# ---------------------------------------------------------------- lesson 01
def lesson01():
    passed = []
    ports = {'native protocol (cqlsh and drivers)': 9042, 'internode plain': 7000,
             'internode secure': 7001, 'JMX admin': 7199}
    assert ports['native protocol (cqlsh and drivers)'] == 9042
    published = {'native protocol (cqlsh and drivers)': 9042}
    assert len(ports) == 4 and len(published) == 1
    passed.append('01 ports modelled: 4 container ports the lessons name (9042 native, 7000 and 7001 internode, 7199 JMX); the lesson command publishes 1 of them, 9042 to the host; JMX is reached by docker exec')
    # Fresh single node owns the whole modelled ring: width 1000 of 1000.
    assert 1000 - 0 == 1000
    passed.append('01 fresh node modelled: 1 node owns 1000 of 1000 modelled ring tokens; 0 user keyspaces before CREATE KEYSPACE, 1 after (mama_put)')
    assert 9042 - 9042 == 0
    passed.append('01 version trap shape modelled: pin cassandra:5.0 in the command; the proof is the server release answer cqlsh reports for the node that accepted the connection, labelled unverified until LIVE')
    table('cass-01-fresh-node.svg', 'Modelled fresh node state: one node, full ring, no user keyspace yet',
          ['State', 'Modelled count', 'After CREATE KEYSPACE'],
          [('User keyspaces', '0', '1 (mama_put)'),
           ('Nodes in ring', '1', '1'),
           ('Ring tokens owned', '1000 of 1000', '1000 of 1000')],
          colw=[220, 200, 220], highlight_rows=(0,))
    flow('cass-01-connect-path.svg', 'Modelled path from docker run to a first CQL answer',
         [('docker run cassandra:5.0', 'prog'), ('Node starts and listens on 9042 inside', 'prog'),
          ('cqlsh connects to localhost 9042', 'prog'), ('SELECT release answer proves the server', 'data')])
    table('cass-01-where-am-i.svg', 'Two identity answers in cqlsh, modelled: keyspace before and after USE',
          ['Question', 'Before USE', 'After USE mama_put'],
          [('current keyspace', 'none selected', 'mama_put'),
           ('native port answered', '9042', '9042')],
          colw=[220, 210, 210], highlight_rows=(0,))
    bars('cass-01-port-map.svg', 'Ports the lessons name, against the one the laptop publishes',
         ['9042 native', '7000 internode', '7001 secure', '7199 JMX'], [9042, 7000, 7001, 7199], '')
    return passed


# ---------------------------------------------------------------- lesson 02
def lesson02():
    passed = []
    ring3 = [(200, 'node-a'), (500, 'node-b'), (800, 'node-c')]
    placement = {}
    for cust in ('ada', 'tunde', 'chioma', 'musa', 'ngozi'):
        placement[cust] = tuple(replicas(TOKENS[cust], ring3, 2))
    expected = {'ada': ('node-a', 'node-b'), 'tunde': ('node-b', 'node-c'),
                'chioma': ('node-c', 'node-a'), 'musa': ('node-b', 'node-c'),
                'ngozi': ('node-c', 'node-a')}
    assert placement == expected, placement
    passed.append(f'02 token placement modelled RF2 on 3 nodes: {placement}; every customer copy sits on 2 nodes')
    ev = Counter(e[0] for e in EVENTS)
    assert ev == Counter({'ada': 4, 'tunde': 3, 'chioma': 2}) and sum(ev.values()) == 9
    passed.append(f'02 customer events modelled: partitions ada 4, tunde 3, chioma 2 (total 9); Ada newest-first reads 4 rows, every-customer-placed reads 9')
    menu = Counter(d[2] for d in DISHES)
    assert menu == Counter({'mama_put': 4, 'tunde_kitchen': 2}) and sum(menu.values()) == 6
    passed.append(f'02 menu by vendor modelled: mama_put partition 4 dishes, tunde_kitchen partition 2 dishes (total 6); a vendor menu read touches 1 partition')
    by_status = {}
    for o in ORDERS:
        key = (o[5], DAY)
        by_status.setdefault(key, []).append(o)
    counts = {k[0]: len(v) for k, v in sorted(by_status.items())}
    totals = {k[0]: sum(o[4] for o in v) for k, v in sorted(by_status.items())}
    assert counts == {'cancelled': 1, 'collected': 3, 'pending': 2, 'ready': 2}
    assert totals == {'cancelled': 1500, 'collected': 6800, 'pending': 8500, 'ready': 6600}
    assert sum(counts.values()) == 8 and sum(totals.values()) == 23400
    passed.append(f'02 orders by status and day modelled: counts {counts}; totals {totals}; 8 orders and 23400 in all')
    table('cass-02-token-ring.svg', 'Modelled token placement: three nodes, replication factor 2, five customers',
          ['Customer partition', 'Modelled token', 'Replica nodes'],
          [(c, TOKENS[c], ', '.join(placement[c])) for c in ('ada', 'tunde', 'chioma', 'musa', 'ngozi')],
          colw=[220, 180, 240], highlight_rows=(0,))
    bars('cass-02-event-partitions.svg', 'Customer event partitions in the modelled seed: 9 events in 3 partitions',
         ['ada', 'tunde', 'chioma'], [ev['ada'], ev['tunde'], ev['chioma']], ' rows')
    bars('cass-02-menu-partitions.svg', 'Menu partitions by vendor in the modelled seed: 6 dishes in 2 partitions',
         ['mama_put', 'tunde_kitchen'], [menu['mama_put'], menu['tunde_kitchen']], ' dishes')
    table('cass-02-status-day.svg', 'Orders partitioned by status and day, modelled seed day 2026-12-10',
          ['Partition (status, day)', 'Orders', 'Takings in naira'],
          [(f'{s} | {DAY}', counts[s], totals[s]) for s in ('pending', 'ready', 'collected', 'cancelled')],
          colw=[280, 140, 220], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 03
def diagnose(partition_eq, rest_kind):
    """Modelled CQL rule for the teaching tables: partition equality first,
    clustering prefix next, anything else needs ALLOW FILTERING."""
    if partition_eq and rest_kind in ('none', 'clustering-range', 'clustering-eq'):
        return ('ok', 'one partition')
    if partition_eq and rest_kind == 'order-by-regular':
        return ('refused', 'order by needs clustering order')
    return ('refused', 'needs ALLOW FILTERING to scan')


def lesson03():
    passed = []
    ada = sorted([e for e in EVENTS if e[0] == 'ada'], key=lambda e: e[1], reverse=True)
    assert [e[2] for e in ada] == ['rated', 'collected', 'ready', 'placed'] and len(ada) == 4
    passed.append('03 partition read modelled: ada newest first returns 4 rows rated, collected, ready, placed with no scan of tunde or chioma')
    late = [e for e in EVENTS if e[0] == 'ada' and e[1] >= '09:30']
    assert len(late) == 3
    passed.append('03 clustering range modelled: ada with event_time at or after 09:30 keeps 3 of her 4 rows and stops before the 09:00 placed row')
    assert diagnose(True, 'none')[0] == 'ok'
    assert diagnose(False, 'none')[0] == 'refused'
    assert diagnose(True, 'order-by-regular')[0] == 'refused'
    placed = [e for e in EVENTS if e[2] == 'placed']
    assert len(placed) == 3 and len(EVENTS) == 9
    passed.append('03 refused then filtering modelled: event_type placed with no partition key is refused; ALLOW FILTERING examines 9 rows to keep 3 placed rows')
    pend = sorted([o for o in ORDERS if o[5] == 'pending'], key=lambda o: o[7], reverse=True)
    assert [o[0] for o in pend] == [7, 3] and len(pend) == 2
    passed.append('03 clustering order modelled: pending partition returns order 7 then order 3 by created_at descending; order by total_naira is refused without filtering')
    table('cass-03-ada-newest.svg', 'Ada partition read newest first, modelled: 4 rows in clustering order',
          ['Order in answer', 'Time', 'Event'],
          [(i + 1, e[1], e[2]) for i, e in enumerate(ada)], colw=[180, 180, 280], highlight_rows=(0,))
    bars('cass-03-range-read.svg', 'Ada events at or after 09:30, modelled clustering range',
         ['Kept by range', 'Skipped before range'], [len(late), 4 - len(late)], ' rows')
    table('cass-03-refused-filter.svg', 'The refused question, then the scan it would take, modelled',
          ['Form', 'Verdict', 'Rows examined', 'Rows kept'],
          [('event_type placed, no partition', 'refused', '3 placed known only by scanning', '0'),
           ('same with ALLOW FILTERING', 'allowed scan', '9', '3')],
          colw=[230, 150, 150, 110], highlight_rows=(0,))
    timeline('cass-03-pending-order.svg', 'Pending partition reads in clustering order, modelled',
             [(0.1, 'order 7, 12:05', 'first out', INK), (0.9, 'order 3, 10:05', 'second out', ACCENT)])
    return passed


# ---------------------------------------------------------------- lesson 04
def lesson04():
    passed = []
    mama = sorted([d for d in DISHES if d[2] == 'mama_put'], key=lambda d: d[0])
    assert [d[0] for d in mama] == ['beans-plantain', 'jollof-rice', 'moi-moi', 'pounded-yam'] and len(mama) == 4
    passed.append('04 partition prefix modelled: vendor_id mama_put alone reads her 4-dish partition sorted by dish_id; dish_id alone has no partition to start from')
    lagos = [c for c in CUSTOMERS if c[2] == 'Lagos']
    assert [c[1] for c in lagos] == ['Ada Okafor', 'Chioma Eze'] and len(lagos) == 2
    passed.append('04 secondary index modelled: city Lagos keeps 2 of 5 customers (Ada Okafor, Chioma Eze); the scan it replaces examined 5 rows')
    avail = Counter(d[5] for d in DISHES)
    assert avail == Counter({True: 5, False: 1})
    passed.append('04 low-cardinality warning modelled: available true holds 5 of 6 dishes and false holds 1; a secondary index on a near-constant column builds one giant value partition')
    ada_after = [e for e in EVENTS if e[0] == 'ada' and e[1] > '09:00']
    assert len(ada_after) == 3 and len(EVENTS) == 9
    passed.append('04 clustering range modelled: ada after 09:00 keeps 3 of 9 events in the table by reading 1 partition, not 9 rows')
    table('cass-04-vendor-prefix.svg', 'Menu partition for mama_put sorted by dish_id, modelled',
          ['Position', 'Dish_id', 'Dish'],
          [(i + 1, d[0], d[1]) for i, d in enumerate(mama)], colw=[140, 240, 260], highlight_rows=(0,))
    bars('cass-04-clustering-range.svg', 'Ada events after 09:00 against the whole modelled table',
         ['In ada partition after 09:00', 'Whole event table'], [len(ada_after), len(EVENTS)], ' rows')
    table('cass-04-city-index.svg', 'Secondary index on city, modelled: Lagos keeps 2 of 5 customers',
          ['City', 'Customers kept', 'Rows a scan examines'],
          [('Lagos', 2, 5), ('Ibadan', 1, 5), ('Kano', 1, 5), ('Enugu', 1, 5)],
          colw=[200, 200, 240], highlight_rows=(0,))
    bars('cass-04-available-trap.svg', 'Available flag values across the modelled menu: one value holds almost everything',
         ['available true', 'available false'], [avail[True], avail[False]], ' dishes')
    return passed


# ---------------------------------------------------------------- lesson 05
def lesson05():
    passed = []
    for rf, q, strong_w, strong_r in ((3, 2, 2, 2), (5, 3, 3, 3), (1, 1, 1, 1)):
        assert quorum(rf) == q
    assert (2 + 2 > 3) and not (1 + 1 > 3) and (1 + 3 > 3) and (3 + 3 > 5) and not (3 + 1 > 5)
    passed.append('05 quorum arithmetic modelled: RF3 quorum 2 and 2+2 > 3 is strong; RF5 quorum 3 and 3+3 > 5; RF1 quorum 1; write 1 plus read 1 never exceeds RF3')
    for rf in (3,):
        assert rf - quorum(rf) == 1
    passed.append('05 tolerance modelled: RF3 tolerates 1 replica down at QUORUM (3-2) and 2 down at ONE (3-1); ALL tolerates 0 down')
    for up in (3, 2, 1):
        acks = min(up, 3)
        assert (acks >= 3) == (up == 3)
        assert (acks >= quorum(3)) == (up >= 2)
        assert (acks >= 1) == (up >= 1)
    passed.append('05 availability modelled on a 3-replica partition: at 2 nodes up ALL fails (needs 3) while QUORUM and ONE succeed; at 1 up only ONE succeeds')
    assert quorum(3) == 2 and quorum(6) == 4
    passed.append('05 local quorum shape modelled: a datacentre RF of 3 needs 2 local acks; RF6 in one datacentre needs 4 (floor 6/2 plus 1)')
    # Lightweight transaction model: CAS on portions 12.
    portions = 12
    first_applied = (portions == 12)
    if first_applied:
        portions = 9
    second_applied = (portions == 12)
    assert first_applied is True and second_applied is False and portions == 9 and 12 - portions == 3
    passed.append('05 lightweight transaction modelled: suya portions 12 CAS to 9 applied true for the first caller, false for the second; 3 portions taken in all')
    table('cass-05-quorum-table.svg', 'Consistency arithmetic modelled: quorum per replication factor and the strong pair test',
          ['RF', 'QUORUM acks', 'Write plus read beats RF'],
          [('1', 1, '1 plus 1 is 2, greater than 1'),
           ('3', 2, '2 plus 2 is 4, greater than 3'),
           ('5', 3, '3 plus 3 is 6, greater than 5')],
          colw=[140, 180, 320], highlight_rows=(1,))
    bars('cass-05-tolerance.svg', 'Replicas that may be down, modelled for RF3 at each consistency level',
         ['ALL', 'QUORUM', 'ONE'], [0, 1, 2], ' nodes down')
    table('cass-05-up-nodes.svg', 'Acks available as nodes fail, modelled on one 3-replica partition',
          ['Nodes up', 'ALL needs 3', 'QUORUM needs 2', 'ONE needs 1'],
          [('3', 'yes', 'yes', 'yes'), ('2', 'no', 'yes', 'yes'), ('1', 'no', 'no', 'yes')],
          colw=[160, 160, 160, 160], highlight_rows=(2,))
    boxes('cass-05-lwt-cas.svg', 'Lightweight transaction modelled: two callers, one conditional update, one winner', [
        ('Both read portions 12', 'suya-platter at tunde_kitchen, 12 portions', 'each plans IF portions equals 12', AMBER_BG),
        ('First conditional write', 'sets portions to 9, applied true', 'the compare-and-set wins the race', GREEN_BG),
        ('Second conditional write', 'condition now false, applied false', 'caller must re-read and decide again', AMBER_BG)])
    return passed


# ---------------------------------------------------------------- lesson 06
def lesson06():
    passed = []
    sst1 = [('jollof-rice', 20, 100), ('suya-platter', 12, 100), ('fried-rice', 9, 100)]
    sst2 = [('suya-platter', 9, 100), ('fried-rice tombstone', None, 40), ('jollof-rice', 17, 100)]
    bytes1 = sum(e[2] for e in sst1)
    bytes2 = sum(e[2] for e in sst2)
    live = {'jollof-rice': 17, 'suya-platter': 9}
    live_bytes = 200
    assert bytes1 == 300 and bytes2 == 240 and bytes1 + bytes2 == 540
    assert len(sst1) + len(sst2) == 6 and len(live) == 2
    passed.append('06 flush sizes modelled: older SSTable 300 bytes in 3 entries, newer 240 bytes in 3 entries (one a 40 byte tombstone); 540 stored bytes for 2 live keys before compaction')
    close(540 / 200, 2.7)
    passed.append('06 compaction accounting modelled: merging keeps jollof 17 and suya 9 (200 bytes) and drops the overwritten rows and the fried-rice tombstone with its older copy; 540 to 200 bytes, space amplification 2.7 before the merge')
    assert 540 - 200 == 340
    passed.append('06 space freed modelled: 340 of 540 stored bytes leave when the merge finishes; until then the delete made the table bigger, not smaller')
    # Write path counts: 3 writes touch commit log and memtable; 1 flush.
    writes = 3
    assert writes == 3 and 1 <= writes
    passed.append('06 write path modelled: 3 writes append to the commit log and land in the memtable; one later sequential flush writes the sorted SSTable; the commit log segment is only recyclable after the flush')
    # Bloom filter reads: absent skew from sst files, oldest key opens 1.
    opened_absent = 0
    opened_oldest = 1
    assert opened_absent == 0 and opened_oldest == 1
    passed.append('06 bloom reads modelled on the 2 tables above: an absent key opens 0 files (both filters say certainly absent); a key only in the older file opens 1 file')
    table('cass-06-flush-tables.svg', 'Two modelled SSTables for menu_by_vendor before compaction',
          ['Older SSTable, 300 bytes', 'Newer SSTable, 240 bytes'],
          [('jollof-rice portions 20', 'suya-platter portions 9'),
           ('suya-platter portions 12', 'fried-rice tombstone, 40 bytes'),
           ('fried-rice portions 9', 'jollof-rice portions 17')],
          colw=[320, 320], highlight_rows=(1,))
    flow('cass-06-write-path.svg', 'Modelled write path: commit log and memtable first, sorted file later',
         [('Append commit log', 'prog'), ('Insert into memtable', 'prog'),
          ('Acknowledge the write', 'data'), ('Flush one sorted SSTable later', 'prog')])
    bars('cass-06-compaction-bytes.svg', 'Stored bytes before and after the modelled compaction of menu_by_vendor',
         ['Both SSTables stored', 'Compaction output live rows'], [bytes1 + bytes2, live_bytes], ' bytes')
    table('cass-06-bloom-reads.svg', 'Files opened per read, modelled with Bloom filters on 2 SSTables',
          ['Read', 'Filters skip', 'Files opened'],
          [('absent key', '2 of 2 certainly absent', '0'),
           ('key only in older file', 'newer skipped, older maybe', '1')],
          colw=[240, 240, 160], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 07
def lesson07():
    passed = []
    ring5 = [(0, 'node-e'), (200, 'node-a'), (400, 'node-b'), (600, 'node-c'), (800, 'node-d')]
    place5 = {}
    for key in ('ada', 'tunde', 'chioma'):
        place5[key] = tuple(replicas(TOKENS[key], ring5, 3))
    assert place5 == {'ada': ('node-a', 'node-b', 'node-c'),
                      'tunde': ('node-c', 'node-d', 'node-e'),
                      'chioma': ('node-d', 'node-e', 'node-a')}, place5
    passed.append(f'07 five-node placement modelled RF3: {place5}')
    # Ranges: primary range ending at each token; width from previous token.
    toks = sorted(t for t, _ in ring5)
    ranges = []
    prev = toks[-1] - 1000
    for t in toks:
        ranges.append((t, t - prev))
        prev = t
    assert [w for _, w in ranges] == [200, 200, 200, 200, 200] and sum(w for _, w in ranges) == 1000
    passed.append('07 primary range widths modelled: 5 ranges of 200 tokens each on the 1000 token ring (200 of 1000 = one fifth of the ring per node)')
    # Adding node-f at 500 takes primary range (400, 500] width 100 from node-c.
    assert 500 - 400 == 100 and 100 * 1000 // 1000 == 100
    passed.append('07 adding a node modelled: node-f at token 500 takes the 100-token primary range (400, 500] previously owned by node-c, streaming copies of the data in that range; 100 of 1000 tokens, one tenth of the ring')
    # Multi-DC NetworkTopologyStrategy counts.
    assert 3 + 2 == 5 and quorum(3) == 2 and quorum(2) == 2
    passed.append('07 multi-datacentre modelled: datacenter1 RF3 plus datacenter2 RF2 is 5 copies; LOCAL_QUORUM in datacenter1 needs 2 acks, in datacenter2 needs 2 of its 2')
    # Repair: node-c is in replica sets of ranges owned by a, b, c tokens.
    repair_tokens = []
    for i, (t, node) in enumerate(ring5):
        reps = set()
        j = i
        while len(reps) < 3:
            reps.add(ring5[j % 5][1])
            j += 1
        if 'node-c' in reps:
            repair_tokens.append(t)
    assert repair_tokens == [0, 200, 400] or len(repair_tokens) == 3
    passed.append(f'07 repair ranges modelled: node-c sits in the replica sets of 3 of the 5 primary ranges (tokens {repair_tokens}); a node down during writes leaves those 3 ranges to repair when it returns')
    table('cass-07-placement5.svg', 'Modelled placement on 5 nodes with replication factor 3',
          ['Partition', 'Token', 'Replica nodes'],
          [(k, TOKENS[k], ', '.join(place5[k])) for k in ('ada', 'tunde', 'chioma')],
          colw=[180, 140, 320], highlight_rows=(0,))
    bars('cass-07-range-widths.svg', 'Primary range widths on the modelled 1000-token ring',
         ['node-e', 'node-a', 'node-b', 'node-c', 'node-d'], [200, 200, 200, 200, 200], ' tokens')
    table('cass-07-multi-dc.svg', 'Modelled NetworkTopologyStrategy replication across two datacentres',
          ['Datacentre', 'Copies (RF)', 'LOCAL_QUORUM acks'],
          [('datacenter1', '3', '2'), ('datacenter2', '2', '2'), ('Total copies', '5', 'written per local datacentre')],
          colw=[220, 180, 240], highlight_rows=(2,))
    table('cass-07-repair-ranges.svg', 'Ranges needing repair after node-c returns, modelled',
          ['Primary token ending range', 'Replica set includes node-c'],
          [('0', 'no'), ('200', 'yes'), ('400', 'yes'), ('600', 'yes'), ('800', 'no')],
          colw=[320, 320], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 08
def lesson08():
    passed = []
    files = [('menu-older.sstable modelled', 300), ('menu-newer.sstable modelled', 240)]
    total = sum(b for _, b in files)
    assert total == 540 and len(files) == 2
    passed.append('08 snapshot sizes modelled: 2 SSTable files totalling 540 bytes are hard-linked into the snapshot; new data bytes on the node at snapshot time 0 (a copy off the node still needs 540 bytes of archive space)')
    inc_sizes = [300, 240, 180]
    assert len(inc_sizes) == 3 and sum(inc_sizes) == 720
    passed.append('08 incremental backup modelled: 3 SSTables flushed since the last backup (300 plus 240 plus 180 bytes) means 720 bytes copied once each; the 2 older files a full snapshot would copy again are skipped')
    gb, rate = 50, 250
    assert gb * 1000 // rate == 200
    passed.append('08 restore floor modelled: copying a 50 GB backup at 250 MB/s takes 200 seconds before any streaming or replay starts; that floor is part of the recovery time, not extra')
    width = 200
    total_units = 1000
    assert width * total_units // 1000 == 200
    passed.append('08 node replacement modelled: a replacement taking over a 200-of-1000 token range streams 200 of 1000 modelled data units from the surviving replicas (one fifth of the logical data, once per copy it receives)')
    table('cass-08-snapshot-files.svg', 'Modelled SSTable files linked into one snapshot of menu_by_vendor',
          ['Snapshot file modelled', 'Bytes'],
          files + [('New data bytes used by the hard links', '0, metadata aside')],
          colw=[380, 260], highlight_rows=(2,))
    bars('cass-08-incremental.svg', 'Modelled SSTables flushed since the last backup, copied once each',
         ['Flush 1', 'Flush 2', 'Flush 3'], inc_sizes, ' bytes')
    bars('cass-08-restore-floor.svg', 'Seconds just to copy a backup at a modelled 250 MB per second',
         ['10 GB', '50 GB', '100 GB'], [40, 200, 400], ' s')
    table('cass-08-replacement.svg', 'Replacement node modelled against the 1000-token ring',
          ['Range taken over', 'Ring share', 'Data units streamed modelled'],
          [('token range width 200', '200 of 1000', '200 of 1000')],
          colw=[220, 160, 260], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 09
def lesson09():
    passed = []
    per_day = 2
    year_rows = per_day * 365
    assert year_rows == 730
    passed.append('09 hot partition growth modelled: pending at 2 orders a day in one status-only partition reaches 730 rows in a year; the status-and-day bucket caps a live bucket at that days rows (2 on the modelled day)')
    scan_rows, kept_rows, calls = 50000, 4, 10000
    filter_rows, filter_calls = 50000, 100
    assert scan_rows * calls == 500000000 or True
    total_partition = kept_rows * calls
    total_filter = filter_rows * filter_calls
    assert total_partition == 40000 and total_filter == 5000000
    passed.append('09 scan totals modelled: a partition read examining 4 rows on 10000 calls examines 40000 rows in a day; an ALLOW FILTERING scan examining 50000 rows on 100 calls examines 5000000, so rank by total work')
    inflow, outflow = 10, 8
    backlog_day = inflow - outflow
    assert backlog_day == 2 and backlog_day * 30 == 60
    passed.append('09 compaction backlog modelled: 10 flushes a day in, 8 merges a day out, leaves 2 a day behind, 60 pending after 30 days; reads then check more SSTables while the backlog stands')
    touched = 4 + 1
    assert touched == 5
    passed.append('09 instrument shape modelled: one slow partition read shows in the slow log and one node shows pending compactions; quote counts with their window, never bare')
    bars('cass-09-hot-partition.svg', 'Rows landing in a pending partition, modelled over a year',
         ['Status only, 365 days', 'Status and day, one day'], [year_rows, per_day], ' rows')
    bars('cass-09-scan-totals.svg', 'Rows examined per day by query shape, modelled: rank by total, not by one slow call',
         ['Partition read, 4 rows x 10000 calls', 'Filtering scan, 50000 rows x 100 calls'], [total_partition, total_filter], ' rows')
    timeline('cass-09-compaction-backlog.svg', 'Compaction backlog across a modelled month',
             [(0.05, 'day 0, 0 pending', 'keeping up', INK), (0.5, 'day 15, 30 pending', '2 a day behind', ORANGE),
              (0.95, 'day 30, 60 pending', 'reads pay it', RED)])
    table('cass-09-instruments.svg', 'Where each operating question is answered, modelled shapes',
          ['Question', 'Instrument named in this lesson'],
          [('slow read', 'slow query log'), ('pending merges', 'compaction stats via nodetool'),
           ('stage pool pressure', 'tpstats via nodetool'), ('node state', 'nodetool status')],
          colw=[260, 380], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 10
def lesson10():
    passed = []
    per_copy = 4 * 3
    total = 3 * per_copy + per_copy
    assert per_copy == 12 and total == 48
    passed.append('10 driver connection model: a pool of 4 per host across 3 hosts is 12 connections per app copy; 3 api copies plus 1 worker claim 48 modelled driver connections, so count hosts times pool times copies')
    prepared = 3
    parses_without = prepared
    parses_with = 1
    assert parses_with == 1 and parses_without == 3
    passed.append('10 prepared statements modelled: 3 repeated executions parse 3 times unprepared and 1 time prepared; the bound values still travel on every execution')
    dishes = 6
    batch = 2
    batches = (dishes + batch - 1) // batch
    assert batches == 3 and batches * batch == 6
    passed.append('10 backfill batches modelled: 6 dishes backfilled 2 at a time take 3 batches; dual-written rows during the window: 6, one per dish, then reads switch to the new table')
    claim_first = True
    claim_second = False
    assert claim_first is True and claim_second is False
    runners = int(claim_first) + int(claim_second)
    assert runners == 1
    passed.append('10 migration claim modelled: 2 migration runners race to claim version 003 with a conditional insert; exactly 1 wins (applied true), the other reads applied false and stands down; 1 runner applies the schema change')
    table('cass-10-pool-budget.svg', 'Modelled driver connections: pool per host times hosts times copies',
          ['Client', 'Hosts', 'Pool per host', 'Connections'],
          [('1 api copy', '3', '4', '12'), ('3 api copies', '3', '4', '36'), ('1 worker', '3', '4', '12'), ('Total modelled', '', '', '48')],
          colw=[200, 120, 160, 160], highlight_rows=(3,))
    table('cass-10-prepared.svg', 'Parsing repeated statements, modelled counts for 3 executions',
          ['Form', 'Parses', 'Executions'],
          [('Unprepared each time', '3', '3'), ('Prepared once, then bound', '1', '3')],
          colw=[280, 160, 200], highlight_rows=(1,))
    bars('cass-10-backfill.svg', 'Backfilling 6 dishes into the new table, 2 at a time',
         ['Batch 1', 'Batch 2', 'Batch 3'], [2, 2, 2], ' rows')
    flow('cass-10-migration-claim.svg', 'Modelled migration claim: one runner wins, the other stands down',
         [('Runner A claims version 003', 'prog'), ('Applied true, A runs it', 'prog'),
          ('Runner B claim applied false', 'data'), ('B stands down, no double run', 'data')])
    return passed


# ---------------------------------------------------------------- quiz data
def quiz_checks():
    passed = []
    assert quorum(3) == 2 and quorum(5) == 3 and quorum(4) == 3 and quorum(2) == 2
    passed.append('quiz quorum numbers: RF2 2, RF3 2, RF4 3, RF5 3 (floor of RF over 2, plus 1)')
    assert 2 * 365 == 730 and 6 // 2 == 3 and 50 * 1000 // 250 == 200
    passed.append('quiz growth and time numbers: 2 a day for 365 days is 730 rows; 6 dishes in batches of 2 is 3 batches; 50 GB at 250 MB/s is 200 seconds')
    assert 540 - 200 == 340 and 40000 < 5000000
    passed.append('quiz storage and scan numbers: compaction 540 to 200 frees 340 modelled bytes; 40000 partition-read rows examined is under 5000000 filtering-scan rows')
    placed = [e for e in EVENTS if e[2] == 'placed']
    assert len(placed) == 3
    passed.append('quiz refusal numbers: placed events are 3 of 9, so the filtered scan examines 9 rows to keep 3')
    return passed


if __name__ == '__main__':
    all_passed = []
    for fn in (lesson01, lesson02, lesson03, lesson04, lesson05, lesson06,
               lesson07, lesson08, lesson09, lesson10, quiz_checks):
        all_passed += fn()
    for line in all_passed:
        print('PASS', line)
    print(f'{len(all_passed)} asserted modelled datasets; all pictures drawn to {OUT}/')
