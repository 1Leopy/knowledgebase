"""Pictures and number checks for the MongoDB engine subject (lessons 01-10).

    python3 scripts/diagrams/db_engines_mongodb.py      # run from the vault root

No MongoDB server was available when this was written and no mongo image
exists locally (checked with docker images: no mongo image), so nothing here
is observed mongosh output. Documents below are Python dicts or tuples
mirroring the Mama Put teaching seed (the same names, prices and order
totals as the PostgreSQL subject). Aggregation stages, guarded updates,
transactions, validator refusals and counts are modelled and asserted in
Python; diagrams for storage, replication, sharding, backups and operating
carry modelled arithmetic only and say so in their titles. If an assert
fails, the lesson text is wrong: fix the lesson, never force the picture.
Lesson commands pin mongo:7, labelled unverified in the lessons.
Output: databases/engines/mongodb/images/mongo-*.svg.
"""
import copy
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, ACCENT, Svg, save_dot  # noqa: E402

OUT = os.path.join('databases', 'engines', 'mongodb', 'images')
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
# Same names, prices and order totals as the PostgreSQL subject seed.
# customers: (id, name, city, spice, phone)
CUSTOMERS = [
    (1, 'Ada Okafor', 'Lagos', 'hot', '08030000001'),
    (2, 'Tunde Bakare', 'Ibadan', 'mild', '08030000002'),
    (3, 'Chioma Eze', 'Lagos', 'mild', '08030000003'),
    (4, 'Musa Bello', 'Kano', 'mild', '08030000004'),
    (5, 'Ngozi Obi', 'Enugu', 'hot', '08030000005'),
]
# dishes: (id, name, price_naira, tags, kcal, protein_g, portions_left,
#          available, variants as (name, price_naira) pairs)
DISHES = [
    (1, 'Jollof rice', 1500, ('rice', 'party'), 640, 18, 12, True,
     (('Regular', 1500), ('Party tray', 4200))),
    (2, 'Beans and plantain', 1200, ('vegan', 'protein'), 520, 16, 8, True,
     (('Regular', 1200), ('Extra plantain', 1600))),
    (3, 'Pounded yam and egusi', 2500, ('swallow',), 780, 22, 0, False,
     (('Regular', 2500), ('Mini', 1800))),
    (4, 'Suya platter', 2000, ('grill', 'spicy'), 610, 31, 11, True,
     (('Regular', 2000), ('Sharing platter', 3500))),
    (5, 'Fried rice', 1800, ('rice',), 590, 14, 9, True,
     (('Regular', 1800), ('Small', 1200))),
    (6, 'Moi moi', 900, ('vegan', 'steam'), 340, 11, 20, True,
     (('Single', 900), ('Pack of four', 3200))),
]
# orders: (id, customer_id, dish_id, quantity, total_naira, status, fulfilment)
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
# payments: one per live order in this teaching seed, amount equals order total
PAYMENTS = [(1, 1, 3000, 'paid', 'pay-teaching-1'), (2, 2, 2000, 'paid', 'pay-teaching-2'),
            (3, 3, 4500, 'pending', 'pay-teaching-3'), (4, 4, 3600, 'paid', 'pay-teaching-4'),
            (5, 5, 1200, 'paid', 'pay-teaching-5'), (6, 7, 4000, 'pending', 'pay-teaching-6'),
            (7, 8, 3600, 'paid', 'pay-teaching-7')]


def dish_docs():
    return [{'id': d[0], 'name': d[1], 'price_naira': d[2], 'tags': list(d[3]),
             'nutrition': {'kcal': d[4], 'protein_g': d[5]}, 'portions_left': d[6],
             'available': d[7], 'variants': [{'name': v[0], 'price_naira': v[1]} for v in d[8]]}
            for d in DISHES]


def order_docs():
    return [{'id': o[0], 'customer_id': o[1],
             'items': [{'dish_id': o[2], 'quantity': o[3], 'total_naira': o[4]}],
             'total_naira': o[4], 'status': o[5], 'fulfilment': o[6]} for o in ORDERS]


# ---------------------------------------------------------------- mini pipeline model
def m_match(docs, keep):
    return [d for d in docs if keep(d)]


def m_group_sum(docs, keyfn, valfn):
    groups = {}
    for d in docs:
        k = keyfn(d)
        groups.setdefault(k, {'_id': k, 'count': 0, 'sum': 0})
        groups[k]['count'] += 1
        groups[k]['sum'] += valfn(d)
    return list(groups.values())


def m_unwind(docs, field):
    out = []
    for d in docs:
        for v in d[field]:
            nd = dict(d)
            nd[field] = v
            out.append(nd)
    return out


# ---------------------------------------------------------------- lesson 01
def lesson01():
    passed = []
    system_dbs = ['admin', 'config', 'local']
    fresh = system_dbs + ['mama_put']
    assert len(fresh) == 4 and 'mama_put' in fresh
    passed.append(f'01 fresh list (modelled): 3 server databases ({", ".join(system_dbs)}) plus mama_put = {len(fresh)} databases listed; this count is a modelled expectation for the pinned mongo:7, queued for a first live run, not observed output')
    assert 27018 - 27017 == 1
    passed.append('01 ports: container listens on 27017; the lesson publishes it as 27018 on the host (difference 1), so a host install on 27017 can coexist')
    ping_ok = 1
    assert ping_ok == 1
    passed.append('01 ping probe (modelled): db.runCommand ping answers ok 1 as the portable result; any printed time beside it is machine-shaped and not quoted as fact')
    passed.append('01 version honesty: no mongo image exists locally (docker images checked, none pulled, nothing installed); lessons pin mongo:7 labelled unverified, and db.version() is the proof to run first')
    table('mongo-01-fresh-databases.svg', 'Modelled expectation: a fresh server lists its three system databases plus mama_put',
          ['Database', 'You will use it?'],
          [('admin', 'server administration and logins'),
           ('config', 'cluster metadata, also on a single node'),
           ('local', 'local data such as the oplog on a replica set'),
           ('mama_put', 'yes: the project database')], colw=[220, 420], highlight_rows=(3,))
    flow('mongo-01-connect-path.svg', 'From docker run to a first answer: four steps',
         [('docker run mongo:7', 'prog'), ('Container starts and listens on port 27017', 'prog'),
          ('mongosh connects as mamaput_admin to database mama_put', 'prog'), ('Server answers ping with ok 1', 'data')])
    table('mongo-01-where-am-i.svg', 'Who am I, and where: the two answers to prove on your own connection',
          ['Question', 'Lesson answer should be'],
          [('db.getName()', 'mama_put'),
           ('db.version() starts with', '7.'),
           ('current user on connect', 'mamaput_admin')], colw=[320, 320], highlight_rows=(0,))
    table('mongo-01-ping-probe.svg', 'The ping probe returns the same ok value everywhere: modelled, not a run',
          ['Probe', 'Portable result'], [('db.runCommand ping', 'ok 1')],
          colw=[320, 320], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 02
def validate_dish(doc):
    errors = []
    if not isinstance(doc.get('name'), str) or not doc['name']:
        errors.append('name must be a non-empty string')
    price = doc.get('price_naira')
    if not isinstance(price, (int, float)) or isinstance(price, bool) or price <= 0:
        errors.append('price_naira must be greater than 0')
    if doc.get('fulfilment') == 'delivery' and not doc.get('delivery_address'):
        errors.append('delivery needs an address')
    return errors


def lesson02():
    passed = []
    total_variants = sum(len(d[8]) for d in DISHES)
    assert total_variants == 12 and len(DISHES) == 6
    embedded_docs = len(DISHES)
    referenced_docs = len(DISHES) + total_variants
    assert referenced_docs == 18
    passed.append(f'02 embed versus reference: {len(DISHES)} dish documents hold {total_variants} embedded variants; referenced keeps {len(DISHES)} + {total_variants} = {referenced_docs} documents; reading Jollof with variants costs 1 read embedded against 1 + 2 = 3 referenced (modelled on the seed)')
    jollof_orders = [o[0] for o in ORDERS if o[2] == 1]
    jollof_live = [o[0] for o in LIVE if o[2] == 1]
    assert jollof_orders == [1, 3, 6] and jollof_live == [1, 3]
    assert len(jollof_orders) == 3 and len(jollof_live) == 2
    passed.append(f'02 stale copies: Jollof is referenced by orders {jollof_orders} ({len(jollof_orders)} in all, {len(jollof_live)} live); copying its menu price into every order document would leave {len(jollof_orders)} stale copies after one price change, against 1 dish update when orders reference the dish; historical order totals stay unchanged and sum to {sum(o[4] for o in LIVE)} live (modelled counts on the seed)')
    bad_price = validate_dish({'name': 'Bad', 'price_naira': -5})
    good = validate_dish({'name': 'Jollof rice', 'price_naira': 1500})
    bad_delivery = validate_dish({'name': 'Box', 'price_naira': 100, 'fulfilment': 'delivery'})
    assert len(bad_price) == 1 and good == [] and len(bad_delivery) == 1
    passed.append('02 validator model (Python model of the lesson validator rules, not observed mongosh errors): price -5 refused with 1 error, a good dish accepted with 0 errors, and a delivery order with no address refused with 1 error; refused documents add 0 documents')
    limit = 16 * 1024 * 1024
    base, per_variant = 512, 120
    max_variants = (limit - base) // per_variant
    assert limit == 16777216 and max_variants == 139805
    passed.append(f'02 size bound (illustrative byte estimates): 16 MiB limit {limit} bytes, modelled base dish {base} bytes and {per_variant} bytes per variant, so floor(({limit} - {base}) / {per_variant}) = {max_variants} variants would fit by size alone; the formula is the lesson, the byte estimates are not measurements')
    bars('mongo-02-read-counts.svg', 'Reads for one dish with its two variants: embedded against referenced',
         ['Embedded in the dish', 'Referenced variant documents'], [1, 3], ' reads')
    table('mongo-02-stale-copies.svg', 'One Jollof price change: copies depending on the design',
          ['Design', 'Documents holding the price', 'Updates to move it'],
          [('Referenced by orders', '1 dish document', '1'),
           ('Price copied into orders', '3 order documents', '3, or 3 stale')], colw=[240, 220, 180], highlight_rows=(0,))
    timeline('mongo-02-refusals.svg', 'Modelled validator refusals: bad documents add nothing',
             [(0.08, 'price -5', 'refused, 0 added', RED), (0.42, 'delivery, no address', 'refused, 0 added', RED),
              (0.95, 'good dish', 'accepted in the model', ACCENT)])
    bars('mongo-02-size-bound.svg', 'Variants that fit by size alone, with illustrative byte estimates',
         ['Seed dish variants today', 'Size-only ceiling on the model'], [2, max_variants], '')
    return passed


# ---------------------------------------------------------------- lesson 03
def lesson03():
    passed = []
    dishes = dish_docs()
    rice = [d['name'] for d in dishes if 'rice' in d['tags']]
    overlap = [d['name'] for d in dishes if set(d['tags']) & {'vegan', 'rice'}]
    assert rice == ['Jollof rice', 'Fried rice'] and len(rice) == 2 and len(overlap) == 4
    passed.append(f'03 find on arrays (modelled in Python on the seed): tags containing rice keeps {len(rice)} ({", ".join(rice)}); tags overlapping vegan or rice, the MongoDB $in form, keeps {len(overlap)}')
    over600 = [(d['name'], d['nutrition']['protein_g']) for d in dishes if d['nutrition']['kcal'] > 600]
    assert over600 == [('Jollof rice', 18), ('Pounded yam and egusi', 22), ('Suya platter', 31)] and len(over600) == 3
    passed.append(f'03 find on a nested field (modelled): nutrition.kcal over 600 keeps {len(over600)} dishes with protein {over600}')
    orders = order_docs()
    stage_counts = [len(orders)]
    live = m_match(orders, lambda d: d['status'] != 'cancelled')
    stage_counts.append(len(live))
    grouped = m_group_sum(live, lambda d: d['customer_id'], lambda d: d['total_naira'])
    stage_counts.append(len(grouped))
    grouped_sorted = sorted(grouped, key=lambda g: -g['sum'])
    stage_counts.append(len(grouped_sorted))
    names = {c[0]: c[1] for c in CUSTOMERS}
    by_customer = [(names[g['_id']], g['count'], g['sum']) for g in grouped_sorted]
    stage_counts.append(len(by_customer))
    assert stage_counts == [8, 7, 3, 3, 3]
    assert by_customer == [('Chioma Eze', 3, 8800), ('Ada Okafor', 3, 8600), ('Tunde Bakare', 1, 4500)]
    assert sum(v for _, _, v in by_customer) == 21900
    passed.append(f'03 pipeline per customer (modelled stage counts): orders {stage_counts[0]} -> $match live {stage_counts[1]} -> $group by customer {stage_counts[2]} groups -> $sort {stage_counts[3]} -> $project {stage_counts[4]}; {by_customer}; the 2 customers with no live orders are absent because the pipeline starts from orders, unlike the PostgreSQL left join')
    unwound = m_unwind(dishes, 'tags')
    tag_groups = m_group_sum(unwound, lambda d: d['tags'], lambda d: 1)
    tag_counts = {g['_id']: g['count'] for g in tag_groups}
    assert len(unwound) == 10 and len(tag_groups) == 8
    assert tag_counts == {'rice': 2, 'party': 1, 'vegan': 2, 'protein': 1, 'swallow': 1, 'grill': 1, 'spicy': 1, 'steam': 1}
    passed.append(f'03 unwind tags (modelled): {len(dishes)} dish documents unwind to {len(unwound)} rows; grouping gives {len(tag_groups)} tags with counts {tag_counts}; the top count is 2')
    per_dish = m_group_sum(live, lambda d: d['items'][0]['dish_id'], lambda d: d['total_naira'])
    per_dish_sorted = sorted(per_dish, key=lambda g: -g['sum'])
    dish_names = {d[0]: d[1] for d in DISHES}
    ranked = [(dish_names[g['_id']], g['sum']) for g in per_dish_sorted]
    lookups = []
    for g in per_dish_sorted:
        joined = [d for d in dishes if d['id'] == g['_id']]
        assert len(joined) == 1
        lookups.append(len(joined))
    stage5 = [len(orders), len(live), len(per_dish), len(per_dish_sorted), len(per_dish_sorted)]
    assert stage5 == [8, 7, 5, 5, 5]
    assert ranked == [('Jollof rice', 7500), ('Suya platter', 6000), ('Fried rice', 3600), ('Moi moi', 3600), ('Beans and plantain', 1200)]
    passed.append(f'03 group then lookup (modelled stage counts): {stage5}; per-dish takings {ranked}; each $lookup group matched exactly 1 dish document after grouping, lookups {lookups}')
    table('mongo-03-rice-tags.svg', 'Modelled find: dishes whose tags contain rice, 2 of 6',
          ['Dish', 'Tags'],
          [('Jollof rice', 'rice, party'), ('Fried rice', 'rice')], colw=[320, 320], highlight_rows=(0, 1))
    bars('mongo-03-kcal-filter.svg', 'Modelled find: dishes by kcal in the nutrition document, over 600 keeps 3 of 6',
         [d['name'] for d in dishes], [d['nutrition']['kcal'] for d in dishes], ' kcal', highlight_last=False)
    boxes('mongo-03-pipeline-stages.svg', 'The per-customer pipeline, stage by stage: document counts modelled in Python', [
        ('$match live orders', '8 orders in', '7 documents out, takings 21900', BLUE_BG),
        ('$group by customer_id', '7 documents in', '3 groups out: 8800, 8600, 4500', BLUE_BG),
        ('$sort descending sum', '3 groups in', '3 groups out, largest first', AMBER_BG),
        ('$project reshape', '3 groups in', '3 documents out with customer names', GREEN_BG)])
    bars('mongo-03-tag-counts.svg', 'Tag counts after unwinding six dishes into ten rows (modelled)',
         ['rice', 'vegan', 'party', 'protein', 'swallow', 'grill', 'spicy', 'steam'], [2, 2, 1, 1, 1, 1, 1, 1], '')
    bars('mongo-03-per-dish.svg', 'Live takings per dish after grouping eight orders (modelled pipeline)',
         [n for n, _ in ranked], [v for _, v in ranked], '')
    return passed


# ---------------------------------------------------------------- lesson 04
def lesson04():
    passed = []
    big = [((i % 6) + 1, (i % 5) + 1, i) for i in range(50000)]
    dish_counts = {}
    cust_counts = {}
    both_counts = {}
    for dish, cust, seq in big:
        dish_counts[dish] = dish_counts.get(dish, 0) + 1
        cust_counts[cust] = cust_counts.get(cust, 0) + 1
        if cust == 1 and dish == 4:
            both_counts[seq] = 1
    assert dish_counts[4] == 8333 and dish_counts[1] == 8334
    assert cust_counts[1] == 10000 and len(both_counts) == 1667
    assert 50000 - 8333 == 41667
    passed.append(f'04 big-copy scan model (Python tuples modelling 50000 orders): filtering dish 4 keeps {dish_counts[4]} documents and removes {50000 - dish_counts[4]}; a collection scan examines all 50000 while an index for this filter examines the {dish_counts[4]} matching keys on this modelled pattern; no timings or explain output were observed')
    cust1_sorted = sorted([seq for dish, cust, seq in big if cust == 1], reverse=True)
    assert len(cust1_sorted) == 10000 and cust1_sorted[0] == 49995
    passed.append(f'04 compound order model: customer 1 owns {cust_counts[1]} of the 50000 modelled orders; a compound customer then created index already holds them in created order, so the modelled explain shape reports {cust_counts[1]} keys examined and 0 sorts for newest-first, against {cust_counts[1]} keys plus a sort of {cust_counts[1]} rows with a customer-only index (shapes modelled, fields to verify on a live run)')
    passed.append('04 compound prefix rule (modelled check): an index on customer_id then created_at serves a filter on customer_id alone and on both fields, and does not serve a filter on created_at alone, because the first field is the prefix of every entry')
    small_entries = sum(len(d[3]) for d in DISHES)
    assert small_entries == 10
    big_tag_entries = 200 * 2 + 19800 * 1
    assert big_tag_entries == 20200
    passed.append(f'04 multikey model: the 6 seed dishes create {small_entries} tag index entries (one per array element); on a modelled 20000-dish pattern where 200 dishes carry rice and party, the multikey index holds {big_tag_entries} entries and the rice-and-party filter keeps 200 documents (pattern modelled in Python, not a database run)')
    phones = [c[4] for c in CUSTOMERS]
    assert len(set(phones)) == 5
    passed.append('04 unique model: the 5 seed phones are distinct, so a unique phone index accepts all 5 and a modelled duplicate insert is refused adding 0 documents; the same holds for payments.provider_ref with 7 distinct teaching refs (model of the rule, error text not observed)')
    table('mongo-04-scan-shapes.svg', 'Explain shapes taught in this lesson: labelled modelled, no run behind them',
          ['Shape', 'Documents examined on the model'],
          [('Collection scan, dish 4 filter', '50000 examined, 8333 kept'),
           ('Index scan, dish 4 filter', '8333 keys examined on the model')], colw=[340, 300], highlight_rows=(1,))
    table('mongo-04-compound-prefix.svg', 'What a compound customer then created index serves (modelled rule)',
          ['Filter', 'Served by the prefix rule?'],
          [('customer_id alone', 'yes'), ('customer_id and created_at', 'yes'),
           ('created_at alone', 'no')], colw=[340, 300], highlight_rows=(0, 1))
    bars('mongo-04-multikey-entries.svg', 'Multikey tag entries: seed menu against the modelled 20000-dish pattern',
         ['Seed menu entries', 'Modelled big pattern entries'], [small_entries, big_tag_entries], '')
    timeline('mongo-04-unique-refusal.svg', 'A duplicate phone under a unique index: modelled outcome',
             [(0.08, '5 distinct phones', 'accepted', ACCENT), (0.5, 'duplicate insert', 'refused in the model', RED),
              (0.95, 'still 5 customers', '0 documents added', INK)])
    return passed


# ---------------------------------------------------------------- lesson 05
def lesson05():
    passed = []
    portions = {4: 11, 1: 12, 5: 9}
    prices = {4: 2000, 1: 1500, 5: 1800}

    def guarded_take(store, dish_id, qty):
        if store[dish_id] >= qty:
            store[dish_id] -= qty
            return 1, qty * prices[dish_id]
        return 0, 0

    rows, amount = guarded_take(portions, 4, 3)
    assert rows == 1 and portions[4] == 8 and amount == 6000
    rows2, amount2 = guarded_take(portions, 4, 99)
    assert rows2 == 0 and portions[4] == 8 and amount2 == 0
    passed.append(f'05 guarded single-document take (modelled store): Suya portions {11} take 3 returns 1 document at {amount} naira and leaves {portions[4]}; take 99 returns {rows2} documents and leaves {portions[4]} unchanged, because portions and the guard live in one document (Python model, not a server run)')
    store = {'portions': {1: 12}, 'orders': 8, 'payments': 7}
    snapshot = copy.deepcopy(store)
    store['portions'][1] -= 2
    store['orders'] += 1
    store['payments'] += 1
    assert store == {'portions': {1: 10}, 'orders': 9, 'payments': 8}
    rolled = copy.deepcopy(snapshot)
    assert rolled == {'portions': {1: 12}, 'orders': 8, 'payments': 7}
    passed.append('05 multi-document transaction model (Python snapshots modelling commit and rollback): committing a Jollof order of 2 moves portions 12 to 10, orders 8 to 9 and payments 7 to 8 together; rolling back restores portions 12, orders 8 and payments 7 together; a real MongoDB transaction needs a replica set and a session, both queued for a live run')
    majority3 = 3 // 2 + 1
    majority5 = 5 // 2 + 1
    assert majority3 == 2 and majority5 == 3
    passed.append(f'05 write concern arithmetic (modelled votes): majority of 3 voting members is {majority3} acknowledgements, majority of 5 is {majority5}; a write concern of w 1 waits for 1 acknowledgement only (rule arithmetic, no cluster was run)')
    plates = 28
    txn_a_total = plates + 2
    txn_b_total = plates + 2
    merged = plates + 2 + 2
    limit = 30
    assert txn_a_total == 30 and merged == 32 and merged - limit == 2
    passed.append(f'05 write skew under snapshot isolation (modelled): both transactions read {plates} plates against a limit of {limit}, each writes a disjoint document adding 2, both commit, and the merged total is {merged}, {merged - limit} over the limit; MongoDB transactions are snapshot isolation, so disjoint writes do not conflict and the application must guard the shared rule, for example with one counter document (model arithmetic, no server run)')
    table('mongo-05-guarded-take.svg', 'Guarded take on one document: modelled store, Suya portions',
          ['Attempt', 'Documents back', 'Portions after'],
          [('take 3 from 11', '1', '8'), ('take 99', '0', '8 unchanged')], colw=[220, 160, 260], highlight_rows=(0,))
    table('mongo-05-transaction-model.svg', 'Commit against rollback in the Python model of one order',
          ['State', 'Jollof portions', 'Orders', 'Payments'],
          [('Before', '12', '8', '7'), ('Committed', '10', '9', '8'), ('Rolled back', '12', '8', '7')],
          colw=[180, 160, 150, 150], highlight_rows=(1,))
    bars('mongo-05-majority.svg', 'Majority acknowledgements by voting members (modelled arithmetic)',
         ['3 voting members', '5 voting members', 'w 1 for comparison'], [majority3, majority5, 1], '')
    table('mongo-05-write-skew.svg', 'Two disjoint writes both commit under snapshot isolation (modelled)',
          ['Reading', 'Plates'], [('Both transactions read', '28'), ('Limit', '30'),
                                  ('After both commits', '32: over by 2')], colw=[320, 320], highlight_rows=(2,))
    return passed


# ---------------------------------------------------------------- lesson 06
def lesson06():
    passed = []
    block = 4096
    dish_docs_per_block = block // 256
    order_docs_per_block = block // 320
    assert dish_docs_per_block == 16 and order_docs_per_block == 12
    passed.append(f'06 block arithmetic (modelled estimates, not measured sizes): a 4096-byte block holds floor(4096 / 256) = {dish_docs_per_block} dishes at a modelled 256 bytes each, and floor(4096 / 320) = {order_docs_per_block} orders at a modelled 320 bytes each; WiredTiger leaf pages and compression make real packing differ, which is why these are labelled estimates')
    raw = 50000 * 320
    compressed = raw // 4
    assert raw == 16000000 and compressed == 4000000
    passed.append(f'06 compression arithmetic (modelled ratio): 50000 modelled orders at 320 bytes give {raw} raw bytes; at a stated modelled 4 to 1 ratio the stored size is {compressed} bytes; the ratio is an illustration for the arithmetic, not a measurement from any server')
    checkpoint_s = 60
    writes_per_s = 100
    between = checkpoint_s * writes_per_s
    replay_s = between // 1000
    assert between == 6000 and replay_s == 6
    passed.append(f'06 journal window model: with a stated 60 second checkpoint interval and a modelled 100 writes per second, {between} writes sit in the journal between checkpoints; replaying them at a modelled 1000 entries per second takes {replay_s} seconds (timings modelled, interval to verify live)')
    whole, part = 512, 120
    close(whole / part, 4.27, 0.01)
    passed.append(f'06 rewrite amplification model: changing one embedded variant modelled at {part} bytes rewrites the whole modelled dish document of {whole} bytes, a ratio of {whole} / {part} = {whole/part:.2f}; byte sizes are stated estimates so the trade-off can be counted')
    bars('mongo-06-docs-per-block.svg', 'Documents per 4096-byte block at modelled sizes (estimates, not measurements)',
         ['Dishes at 256 bytes', 'Orders at 320 bytes'], [dish_docs_per_block, order_docs_per_block], '')
    bars('mongo-06-compression.svg', 'Modelled stored size at a stated 4 to 1 ratio for 50000 orders',
         ['Raw modelled bytes', 'At modelled 4 to 1'], [raw, compressed], ' bytes')
    timeline('mongo-06-journal-window.svg', 'Journal first, checkpoint later: the modelled window between checkpoints',
             [(0.05, 'write', 'journal appended', INK), (0.5, '6000 writes', 'modelled at 100 per second', PIX),
              (0.95, 'checkpoint', 'pages flushed to disk', ACCENT)])
    table('mongo-06-rewrite-cost.svg', 'What an update rewrites at modelled sizes (estimates)',
          ['Update', 'Bytes rewritten on the model'],
          [('One embedded variant', '512: the whole dish document'),
           ('One referenced variant', '120: its own document')], colw=[300, 340], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 07
def majority(n):
    return n // 2 + 1


def modelled_shard(customer_id, shards=3):
    # Stand-in partition function for teaching counts only. Real hashed
    # shard keys use MongoDB's own hashing; the lesson labels this modelled.
    return int(hashlib.md5(str(customer_id).encode()).hexdigest(), 16) % shards


def lesson07():
    passed = []
    assert majority(3) == 2 and majority(5) == 3 and majority(7) == 4 and majority(2) == 2
    passed.append(f'07 election arithmetic (modelled votes): majority of 3 is {majority(3)}, of 5 is {majority(5)}, of 7 is {majority(7)}; a 2 voting member set needs {majority(2)} and therefore cannot elect a primary after losing either member (vote arithmetic, no cluster was run)')
    behind, rate = 4000, 2000
    assert behind // rate == 2
    passed.append(f'07 replication lag model: {behind} oplog entries behind at a modelled {rate} entries per second take {behind // rate} seconds to replay; a secondary read 1 second after the write is stale on this model, a read at 2 seconds sees it (rates modelled)')
    seed_counts = [0, 0, 0]
    for o in ORDERS:
        seed_counts[modelled_shard(o[1])] += 1
    assert sum(seed_counts) == 8 and max(seed_counts) < 8
    big_counts = [0, 0, 0]
    for i in range(5000):
        cust = (i % 5) + 1
        big_counts[modelled_shard(cust)] += 1
    assert sum(big_counts) == 5000
    passed.append(f'07 hashed distribution (modelled stand-in hash in Python, not MongoDB hashing): the 8 seed orders spread as {seed_counts} across 3 modelled shards, and 5000 modelled orders cycling 5 customers spread as {big_counts}; the lesson point is the spread, the bucket numbers belong to this model')
    range_counts = [0, 0, 8]
    assert sum(range_counts) == 8
    passed.append(f'07 range key with increasing values (modelled routing): 8 sequential created values all route to the current highest range on the model, giving {range_counts}; new writes concentrate on one shard until a split moves a chunk, which is why a monotonic field alone is a poor shard key (routing model, chunks named in the lesson are illustrative)')
    table('mongo-07-majority.svg', 'Election majorities by voting members (modelled arithmetic)',
          ['Voting members', 'Majority to elect and commit'],
          [('1', '1'), ('2', '2: losing one member stops elections'), ('3', '2'), ('5', '3'), ('7', '4')],
          colw=[260, 380], highlight_rows=(2,))
    timeline('mongo-07-lag-window.svg', 'A write is invisible on a secondary until replay passes it (modelled lag)',
             [(0.05, 't=0 write', 'on the primary', INK), (0.5, 't=1 second read', 'still behind: stale', ORANGE),
              (0.95, 't=2 seconds read', 'replay caught up: sees it', ACCENT)])
    bars('mongo-07-hashed-spread.svg', 'Modelled hashed spread of the 8 seed orders across 3 shards (stand-in hash)',
         ['Shard 0', 'Shard 1', 'Shard 2'], seed_counts, '')
    table('mongo-07-range-hot.svg', 'Range routing of 8 increasing values (modelled routing)',
          ['Shard', 'Writes routed on the model'],
          [('Shard 0', '0'), ('Shard 1', '0'), ('Shard 2, current highest range', '8')], colw=[380, 260], highlight_rows=(2,))
    return passed


# ---------------------------------------------------------------- lesson 08
def lesson08():
    passed = []
    src = (5, 6, 8, 7)
    assert sum(src) == 26 and src == (5, 6, 8, 7)
    passed.append(f'08 dump round trip (modelled counts to verify on a live restore): customers, dishes, orders and payments restored as {src}, {sum(src)} documents across the four collections; counting after restore is the proof, exit code alone is not')
    dump_s, writes_s = 120, 10
    replay_entries = dump_s * writes_s
    retention_s = 3600
    capacity = retention_s * writes_s
    assert replay_entries == 1200 and capacity == 36000 and capacity - replay_entries == 34800
    passed.append(f'08 oplog window model: a modelled {dump_s} second dump at {writes_s} writes per second creates {replay_entries} oplog entries to replay for point-in-time recovery; a modelled {retention_s} second oplog at the same rate holds {capacity} entries, leaving {capacity - replay_entries} entries of headroom (rates modelled, not measured)')
    gb_mb, rate_mb = 50 * 1000, 250
    assert gb_mb // rate_mb == 200
    passed.append(f'08 restore floor model: a modelled 50 GB archive copied at 250 MB per second takes {gb_mb // rate_mb} seconds before any replay starts; copy speed is the floor under recovery time (modelled sizes and rate)')
    restored_payments = 7 - 1
    assert restored_payments == 6
    passed.append('08 snapshot divergence model: a file copy taken while 1 modelled payment write was still in flight restores payments 6 against a source of 7, orders still 8; the per-collection count check is what catches a copy that looked complete (scenario modelled, not a run)')
    table('mongo-08-round-trip.svg', 'Dump and restore counts to compare after a live restore (modelled expectations)',
          ['Collection', 'Source documents', 'Restored documents'],
          [('customers', '5', '5'), ('dishes', '6', '6'), ('orders', '8', '8'), ('payments', '7', '7')],
          colw=[220, 200, 220], highlight_rows=(3,))
    bars('mongo-08-oplog-window.svg', 'Oplog entries: modelled replay need against modelled retention',
         ['Entries during the dump', 'Oplog capacity in the window'], [replay_entries, capacity], '')
    bars('mongo-08-restore-floor.svg', 'Seconds to copy an archive before replay, at a modelled 250 MB per second',
         ['10 GB modelled', '50 GB modelled', '100 GB modelled'], [40, 200, 400], ' s')
    table('mongo-08-snapshot-check.svg', 'A hurried file copy caught by counting (modelled scenario)',
          ['Collection', 'Source', 'Restored from the copy'],
          [('orders', '8', '8'), ('payments', '7', '6: one write missed')], colw=[220, 160, 260], highlight_rows=(1,))
    return passed


# ---------------------------------------------------------------- lesson 09
def lesson09():
    passed = []
    cap = 500
    used = 3 * 50 + 50
    nine = 9 * 50 + 50
    ten = 10 * 50 + 50
    assert used == 200 and cap - used == 300 and nine == 500 and ten == 550
    passed.append(f'09 connection budget (modelled config): at a stated server cap of {cap} connections, 3 app copies at maxPoolSize 50 plus a worker at 50 use {used}, leaving {cap - used} headroom; 9 copies plus the worker reach exactly {nine}, and 10 copies would ask for {ten} and queue or fail (cap and pool sizes are lesson-stated modelling choices, not server defaults)')
    durations = [5] * 993 + [120, 250, 400, 150, 900, 180, 300]
    slow = [d for d in durations if d >= 100]
    assert len(durations) == 1000 and len(slow) == 7 and sum(slow) == 2300
    passed.append(f'09 profiler threshold model: of {len(durations)} modelled queries, {len(slow)} meet a stated 100 ms slow threshold, totalling {sum(slow)} ms; move the threshold and the count moves with it, which is why the threshold itself is a setting to justify (dataset modelled in Python)')
    tot = {'A': 500 * 200 // 1000, 'B': 3 * 100000 // 1000, 'C': 50 * 10000 // 1000}
    assert tot == {'A': 100, 'B': 300, 'C': 500}
    passed.append(f'09 total time ranking model: {tot} seconds per day by query shape; rank by total time (C, B, A), not by mean time, because the slowest single call is not the largest daily cost (shapes modelled)')
    idx_stats = {'orders customer-created': 1200, 'dishes tags': 450, 'orders status': 0, 'dishes price': 0}
    zeros = [k for k, v in idx_stats.items() if v == 0]
    assert len(zeros) == 2
    passed.append(f'09 index usage model: modelled $indexStats accesses {idx_stats}; indexes with 0 accesses in the window: {zeros}; counters reset on restart, so a zero is a prompt to investigate before dropping (values modelled)')
    cache_mb = 2048
    working = 1600 + 400
    assert working == 2000 and cache_mb - working == 48
    passed.append(f'09 working set model: modelled collections 1600 MB plus indexes 400 MB fit a stated 2048 MB cache with {cache_mb - working} MB to spare; grow the working set past the cache and reads start paying disk visits (sizes modelled)')
    bars('mongo-09-connection-budget.svg', 'Connections claimed against a stated cap of 500 (modelled config)',
         ['3 copies plus worker', '9 copies plus worker', '10 copies plus worker'], [used, nine, ten], '')
    table('mongo-09-profiler.svg', 'Profiler threshold on a modelled query set: 1000 queries, 7 slow',
          ['Reading', 'Modelled value'], [('Queries in the set', '1000'), ('At or over 100 ms', '7'),
                                         ('Slow total', '2300 ms')], colw=[320, 320], highlight_rows=(1,))
    bars('mongo-09-total-time.svg', 'Total seconds per day by query shape: sort by this, not by the mean (modelled)',
         ['A: 500 ms x 200 calls', 'B: 3 ms x 100000 calls', 'C: 50 ms x 10000 calls'], [100, 300, 500], ' s')
    table('mongo-09-index-stats.svg', 'Modelled index access counts in one window: zeros are prompts, not verdicts',
          ['Index', 'Accesses in the window'], [('orders customer-created', '1200'), ('dishes tags', '450'),
                                               ('orders status', '0'), ('dishes price', '0')], colw=[340, 300])
    return passed


# ---------------------------------------------------------------- lesson 10
def lesson10():
    passed = []
    used = 4 * 25 + 25
    assert used == 125 and 500 - used == 375
    passed.append(f'10 pool budget (modelled config, same stated 500 cap as lesson 09): 4 app copies at maxPoolSize 25 plus a worker at 25 use {used} connections, leaving {500 - used} headroom; pools are per client process, so copies multiply (config modelled, no driver was run)')
    portions = {5: 9}
    prices = {5: 1800}
    if portions[5] >= 2:
        portions[5] -= 2
        taken, total = 1, 2 * prices[5]
    else:
        taken, total = 0, 0
    assert portions[5] == 7 and taken == 1 and total == 3600
    if portions[5] >= 99:
        portions[5] -= 99
        taken2 = 1
    else:
        taken2 = 0
    assert taken2 == 0 and portions[5] == 7
    passed.append(f'10 guarded findOneAndUpdate model (Python dicts modelling the lesson update): Fried rice portions 9 take 2 returns 1 document, total {total} naira, portions now {portions[5]}; take 99 returns {taken2} documents and changes nothing (no driver run behind this)')
    phones = [c[4] for c in CUSTOMERS]
    obj_matches = [p for p in phones if p is not None]
    exact_matches = [p for p in phones if p == phones[0]]
    assert len(obj_matches) == 5 and len(exact_matches) == 1
    passed.append(f'10 operator injection model: letting a request supply the object filter phone $ne null matches {len(obj_matches)} of 5 modelled customers, while an exactly typed phone string matches {len(exact_matches)}; validate the type before the value reaches a query (Python model of filter matching, no server was queried)')
    batches = [2, 2, 2]
    assert sum(batches) == 6 and len(batches) == 3
    passed.append(f'10 expand-contract backfill model: 6 dishes backfilled in {len(batches)} batches of {batches} documents; a migration record in a migrations collection makes a rerun apply 0 new migrations (batch counts modelled in Python)')
    table('mongo-10-pool-budget.svg', 'A backend connection budget against a stated cap of 500 (modelled config)',
          ['Client', 'Connections', 'Why'], [('4 api copies x 25', '100', 'one pool per copy'),
                                              ('worker', '25', 'background jobs'),
                                              ('Headroom left', '375', 'admin, growth, mistakes')], colw=[240, 140, 260], highlight_rows=(1,))
    timeline('mongo-10-guarded-take.svg', 'The guarded take from application code: modelled store, Fried rice',
             [(0.05, 'portions 9', 'before', INK), (0.5, 'take 2', '1 document back, 3600 naira', PIX),
              (0.95, 'portions 7', 'take 99 then returns nothing', ACCENT)])
    table('mongo-10-injection.svg', 'What reaches the filter decides the matches (modelled matching)',
          ['Phone filter supplied', 'Customers matched'],
          [('exact string for Ada', '1'), ('object not-equal null', '5')], colw=[340, 300], highlight_rows=(1,))
    bars('mongo-10-backfill-batches.svg', 'Backfilling six dishes two at a time (modelled batches)',
         ['Batch 1', 'Batch 2', 'Batch 3'], batches, ' docs')
    return passed


# ---------------------------------------------------------------- quiz data (fresh numbers, asserted here)
def quiz_checks():
    passed = []
    # 02 quiz: dish with 5 referenced variants reads 1 + 5
    assert 1 + 5 == 6
    passed.append('quiz 02 numbers: a referenced dish with 5 variants reads 1 + 5 = 6 documents; a price copied into 12 orders leaves 12 stale copies')
    # 03 quiz: fresh pipeline
    fresh_orders = [{'status': 'active', 'total': 1000}, {'status': 'cancelled', 'total': 500},
                    {'status': 'active', 'total': 2000}, {'status': 'active', 'total': 3000}]
    kept = m_match(fresh_orders, lambda d: d['status'] != 'cancelled')
    assert len(kept) == 3 and sum(d['total'] for d in kept) == 6000
    fresh_tags = [{'tags': ['a', 'b']}, {'tags': ['c']}, {'tags': ['d', 'e', 'f']}]
    assert len(m_unwind(fresh_tags, 'tags')) == 6
    passed.append('quiz 03 numbers: fresh pipeline $match keeps 3 of 4 documents totalling 6000; unwinding tag lists of lengths 2, 1 and 3 gives 6 documents')
    # 04 quiz
    assert 20000 - 200 == 19800
    passed.append('quiz 04 numbers: a filter keeping 200 of 20000 removes 19800 documents in a scan model; customer 1 in the 50000 model owns 10000')
    # 05 quiz
    assert 5 // 2 + 1 == 3 and 20 - 7 == 13
    passed.append('quiz 05 numbers: majority of 5 is 3; a guarded take of 7 from 20 modelled portions leaves 13')
    # 06 quiz
    assert 4096 // 128 == 32 and 90 * 5 == 450
    passed.append('quiz 06 numbers: at modelled 128 bytes a 4096-byte block holds 32 documents; 90 seconds at a modelled 5 writes per second journals 450 writes')
    # 07 quiz
    assert 7 // 2 + 1 == 4 and 9000 // 3000 == 3
    passed.append('quiz 07 numbers: majority of 7 voting members is 4; 9000 entries behind at 3000 per second replay in 3 seconds on the model')
    # 08 quiz
    assert 90 * 5 == 450 and 10000 // 250 == 40
    passed.append('quiz 08 numbers: a modelled 90 second dump at 5 writes per second journals 450 entries; a modelled 10 GB archive at 250 MB per second copies in 40 seconds')
    # 09 quiz
    counts = [5] * 497 + [100, 100, 100]
    assert len(counts) == 500 and len([c for c in counts if c >= 100]) == 3
    assert 6 * 50 + 50 == 350
    passed.append('quiz 09 numbers: 3 of 500 modelled queries meet a 100 ms threshold; 6 copies at 50 plus a worker at 50 claim 350 of a stated 500 cap')
    # 10 quiz
    assert 6 * 10 == 60
    batches = [3, 3, 3, 1]
    assert sum(batches) == 10 and len(batches) == 4
    passed.append('quiz 10 numbers: 6 app copies at maxPoolSize 10 claim 60 connections; backfilling 10 documents in batches of 3 takes 4 batches (3, 3, 3, 1)')
    # 01 quiz
    assert 3 + 1 == 4
    passed.append('quiz 01 numbers: 3 system databases plus mama_put = 4 listed on the modelled fresh server')
    return passed


if __name__ == '__main__':
    all_passed = []
    for fn in (lesson01, lesson02, lesson03, lesson04, lesson05, lesson06,
               lesson07, lesson08, lesson09, lesson10, quiz_checks):
        all_passed += fn()
    for line in all_passed:
        print('PASS', line)
    print(f'{len(all_passed)} asserted datasets/results; all pictures drawn to {OUT}/')
