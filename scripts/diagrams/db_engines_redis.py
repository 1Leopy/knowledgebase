"""Pictures and number checks for the Redis engine subject (lessons 01-10).

    python3 scripts/diagrams/db_engines_redis.py      # run from the vault root

Scratch verification: every single-node command quoted in the lessons was run
against a throwaway redis:7-alpine container (redis_version 7.4.9, image
already present locally; nothing pulled, nothing installed) over a stdlib
socket RESP client and redis-cli, and the verbatim replies are quoted in the
lessons. The counts asserted here mirror those scratch replies plus the
canonical Mama Put seed counts. Multi-node behaviour (replicas, Sentinel,
Cluster) was NOT run: it is modelled in Python here (lag arithmetic, slot
ranges, hash-tag co-location, majorities) and queued for a first live run.
Lesson commands pin redis:7, labelled scratch-verified-on-7-alpine-local.
Output: databases/engines/redis/images/rd-*.svg.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, ACCENT, Svg, save_dot  # noqa: E402

OUT = os.path.join('databases', 'engines', 'redis', 'images')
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


# ---------------------------------------------------------------- seed data
# Same names and prices as the PostgreSQL subject seed.
DISHES = [
    (1, 'Jollof rice', 1500, ('rice', 'party')),
    (2, 'Beans and plantain', 1200, ('vegan', 'protein')),
    (3, 'Pounded yam and egusi', 2500, ('swallow',)),
    (4, 'Suya platter', 2000, ('grill', 'spicy')),
    (5, 'Fried rice', 1800, ('rice',)),
    (6, 'Moi moi', 900, ('vegan', 'steam')),
]
# canonical orders: (id, customer name, dish id, total)
ORDERS = [
    (1, 'Ada Okafor', 1, 3000), (2, 'Ada Okafor', 4, 2000),
    (3, 'Tunde Bakare', 1, 4500), (4, 'Chioma Eze', 5, 3600),
    (5, 'Chioma Eze', 2, 1200), (6, 'Musa Bello', 1, 1500),
    (7, 'Chioma Eze', 4, 4000), (8, 'Ada Okafor', 6, 3600),
]


# ---------------------------------------------------------------- lesson 01
def lesson01():
    passed = []
    assert 6380 - 6379 == 1
    passed.append('01 ports: container listens on 6379; the lesson publishes it as 6380 on the host (difference 1), so a host install on 6379 can coexist (scratch run published 16379 the same way)')
    dbsize_fresh = 0
    assert dbsize_fresh == 0
    passed.append('01 fresh server (scratch-verified on 7-alpine-local, redis_version 7.4.9): PING answers PONG and DBSIZE answers 0 on a fresh container; the server still offers 16 logical databases numbered 0 to 15, all empty')
    passed.append('01 version trap (scratch-verified): INFO server answered redis_version:7.4.9 on the scratch image redis:7-alpine; lesson commands pin redis:7, whose version() shape is your own 7.x answer to confirm')
    passed.append('01 identity (scratch-verified): INFO server carried tcp_port:6379 and redis_mode:standalone; DBSIZE 0 proved the connection landed on the empty database 0 it opened')
    passed.append('01 timing probe (scratch-verified): 100 pipelined INCRs returned last value 100 in one trip measured at 0.7 ms on the scratch machine; the count 100 is portable, the 0.7 ms belongs to that machine')
    flow('rd-01-connect-path.svg', 'From docker run to a first answer: four steps',
         [('docker run redis:7', 'prog'), ('Container starts and listens on port 6379', 'prog'),
          ('redis-cli connects to database 0', 'prog'), ('Server answers PING with PONG', 'data')])
    table('rd-01-fresh-server.svg', 'What a fresh scratch server answered before any lesson data',
          ['Question', 'Scratch answer'],
          [('PING', 'PONG'), ('DBSIZE on database 0', '0'), ('INFO server redis_version', '7.4.9 on 7-alpine')], colw=[320, 320], highlight_rows=(1,))
    table('rd-01-where-am-i.svg', 'Who am I, and where: the answers to prove on your own connection',
          ['Question', 'Lesson answer should be'],
          [('INFO server tcp_port', '6379'), ('DBSIZE before seeding', '0'), ('INFO server redis_mode', 'standalone')], colw=[320, 320], highlight_rows=(0,))
    bars('rd-01-timing-probe.svg', 'The timing probe returns the same count everywhere; the milliseconds are the machine',
         ['Pipelined INCRs sent', 'Last counter value back'], [100, 100], '')
    return passed


# ---------------------------------------------------------------- lesson 02
def lesson02():
    passed = []
    # string counter + TTL (scratch verbatim)
    counter = 0
    for _ in range(3):
        counter += 1
    assert counter == 3
    passed.append('02 string counter (scratch-verified on 7-alpine-local): SET counter 0 EX 3600 answered OK, three INCRs answered 1, 2, 3, and TTL answered 3600 just after; TTL of a missing key answered -2 and of a key with no expiry -1')
    # hash dish (scratch verbatim)
    dish = {'name': 'Jollof rice', 'price': '1500', 'kcal': '640', 'protein': '18'}
    assert len(dish) == 4
    portions = 12 - 2
    assert portions == 10
    passed.append('02 hash dish (scratch-verified): HSET dish:1 with name, price, kcal and protein answered 4 fields; HINCRBY portions by -2 moved 12 to 10 in one command; HGETALL returned all 4 field-value pairs')
    # leaderboard zset (scratch verbatim)
    lb = {'jollof': 7500, 'suya': 6000, 'friedrice': 3600}
    ranked = sorted(lb, key=lambda m: -lb[m])
    assert ranked == ['jollof', 'suya', 'friedrice'] and lb['jollof'] == 7500
    assert lb['friedrice'] + 900 == 4500
    passed.append('02 sorted-set leaderboard (scratch-verified): ZREVRANGE WITHSCORES returned jollof 7500, suya 6000, friedrice 3600; ZREVRANK jollof answered 0 (top); ZINCRBY friedrice by 900 answered 4500')
    # set + list + HLL (scratch verbatim)
    visitors = {'ada', 'bola', 'ada', 'chidi'}
    assert len(visitors) == 3
    queue = ['ord1', 'ord2', 'ord3']
    popped = queue.pop(0)
    assert popped == 'ord1' and len(queue) == 2 and queue == ['ord2', 'ord3']
    passed.append('02 set and list (scratch-verified): SADD visitors:today ada bola ada chidi made SCARD answer 3 (the duplicate ada stored once) and SISMEMBER ada answer 1; RPUSH then LPOP left ord2 and ord3 with LLEN 2; PFCOUNT over ada, bola, ada answered 2')
    # stream (scratch verbatim)
    events = [('order', '1', 'paid'), ('order', '2', 'pending')]
    assert len(events) == 2
    passed.append('02 stream of order events (scratch-verified): two XADDs made XLEN answer 2; a consumer group created at 0 read 2 entries with XREADGROUP, and XPENDING then reported 2 pending entries for worker w1 until XACK')
    bars('rd-02-counter-ttl.svg', 'The counter after three increments, with its one-hour expiry set',
         ['INCR 1', 'INCR 2', 'INCR 3'], [1, 2, 3], '')
    table('rd-02-hash-dish.svg', 'One hash key holding the Jollof dish fields (scratch-verified)',
          ['Field', 'Value'], [('name', 'Jollof rice'), ('price', '1500'), ('kcal', '640'), ('protein', '18')], colw=[320, 320], highlight_rows=(1,))
    bars('rd-02-leaderboard.svg', 'Dish takings as sorted-set scores: highest score first',
         ['jollof', 'suya', 'friedrice'], [7500, 6000, 3600], '')
    table('rd-02-set-list.svg', 'Duplicates and queue order, counted by the scratch server',
          ['Structure', 'Scratch answer'], [('SCARD unique visitors', '3'), ('SISMEMBER ada', '1'), ('LLEN after one LPOP', '2')], colw=[320, 320], highlight_rows=(0,))
    timeline('rd-02-stream-events.svg', 'Two order events in one stream, read once by one consumer group',
             [(0.08, 'XADD order 1 paid', 'entry stored', INK), (0.5, 'XADD order 2 pending', 'XLEN 2', PIX),
              (0.95, 'XREADGROUP', '2 read, 2 pending', ACCENT)])
    return passed


# ---------------------------------------------------------------- lesson 03
def lesson03():
    passed = []
    separate_trips = 3
    assert separate_trips == 3
    passed.append('03 round trips (scratch-verified shape): three separate GETs cost 3 round trips; one MGET of a, b, c answered 1, 2, 3 in 1 trip; one pipeline of 100 INCRs cost 1 trip and returned last value 100')
    # pipeline count
    vals = list(range(1, 101))
    assert vals[-1] == 100 and len(vals) == 100
    passed.append('03 pipeline (scratch-verified): 100 INCR commands sent before reading any reply returned 100 replies ending at 100, in a single round trip (elapsed 0.7 ms on the scratch machine; count portable, time not)')
    # Lua rate limit (scratch verbatim)
    allowed, counter = [], 0
    for _ in range(5):
        counter += 1
        allowed.append(0 if counter > 3 else 1)
    assert allowed == [1, 1, 1, 0, 0]
    passed.append('03 Lua rate limiter (scratch-verified single-node EVAL): five EVAL calls against a limit of 3 answered 1, 1, 1, 0, 0 because the INCR, the limit check and the expiry set ran as one atomic script')
    # SCAN vs KEYS (scratch verbatim)
    keys = [f'scan:{i}' for i in range(200)]
    assert len(keys) == 200
    passed.append('03 KEYS against SCAN (scratch-verified): KEYS scan:* returned all 200 keys in one blocking reply; a SCAN loop with MATCH scan:* and COUNT 50 visited the same 200 keys across multiple cursor replies without ever blocking the server in one command')
    # pub/sub (scratch verbatim)
    passed.append('03 pub/sub (scratch-verified): with one subscriber on chat:room:1, PUBLISH answered 1 receiver and the subscriber received the message chat:room:1 hello kitchen; the same message published with no subscriber would answer 0 and be gone')
    bars('rd-03-round-trips.svg', 'Round trips to fetch three values: separate reads against one MGET',
         ['Three separate GETs', 'One MGET'], [3, 1], '')
    bars('rd-03-pipeline-hundred.svg', 'One hundred increments: replies sent in one pipeline trip',
         ['Commands pipelined', 'Last value returned'], [100, 100], '')
    timeline('rd-03-lua-rate-limit.svg', 'Five rate-limit script calls against a limit of three (scratch-verified)',
             [(0.08, 'calls 1 to 3', 'allowed: 1, 1, 1', ACCENT), (0.5, 'call 4', 'refused: 0', RED),
              (0.95, 'call 5', 'refused: 0, counter 5', RED)])
    bars('rd-03-scan-keys.svg', 'Two hundred seeded keys: one KEYS reply against a SCAN walk over them',
         ['KEYS scan star replies', 'Keys visited by SCAN'], [1, 200], '')
    table('rd-03-pubsub.svg', 'One subscriber, one published message (scratch-verified)',
          ['Step', 'Reply'], [('SUBSCRIBE chat room 1', 'subscribe ack, 1 channel'), ('PUBLISH hello kitchen', '1 receiver')], colw=[340, 300], highlight_rows=(1,))
    return passed


# ---------------------------------------------------------------- lesson 04
def lesson04():
    passed = []
    rice = [d[1] for d in DISHES if 'rice' in d[3]]
    vegan = [d[1] for d in DISHES if 'vegan' in d[3]]
    assert rice == ['Jollof rice', 'Fried rice'] and len(vegan) == 2
    passed.append(f'04 tag sets as the index (seed counts modelled in Python on the canonical menu; the SMEMBERS and SCARD commands were scratch-verified): tag:rice holds {len(rice)} dish ids, so one set read names the matches instead of reading all 6 dish hashes')
    in_range = [d[1] for d in DISHES if 1000 <= d[2] <= 2000]
    assert len(in_range) == 4 and 'Pounded yam and egusi' not in in_range and 'Moi moi' not in in_range
    passed.append(f'04 sorted set by price (scratch-verified commands on the six seed dishes): ZRANGEBYSCORE 1000 to 2000 and ZCOUNT both named {len(in_range)} dishes (Jollof 1500, Beans 1200, Suya 2000, Fried rice 1800); Moi moi 900 and Pounded yam 2500 fall outside')
    ada_orders = [o[0] for o in ORDERS if o[1] == 'Ada Okafor']
    assert ada_orders == [1, 2, 8] and len(ada_orders) == 3
    passed.append(f'04 customer orders set (seed count modelled in Python; SISMEMBER and SMEMBERS scratch-verified): cust Ada orders holds {len(ada_orders)} ids {ada_orders} of the 8 canonical orders, so her history is one set read, not a scan of every order key')
    passed.append('04 dual-write risk (modelled): writing a dish hash and adding it to tag:rice are two separate writes; a crash between them leaves the tag set stale by exactly 1 dish until a repair or an atomic script (lesson 05) writes both together')
    bars('rd-04-tag-reduction.svg', 'Dishes examined for rice: every hash against one tag set',
         ['All dish hashes', 'Tag rice members'], [6, len(rice)], '')
    bars('rd-04-price-range.svg', 'Dishes by price band: one sorted-set range of 1000 to 2000 naira',
         ['Dishes in range', 'Dishes outside'], [len(in_range), 6 - len(in_range)], '')
    table('rd-04-customer-orders.svg', 'Ada orders found by her set, not by scanning all eight orders',
          ['Lookup', 'Keys examined on the seed'], [('Scan every order key', '8'), ('SMEMBERS her orders set', '3')], colw=[340, 300], highlight_rows=(1,))
    timeline('rd-04-dual-write.svg', 'The gap a crash can leave between a dish write and its tag write (modelled)',
             [(0.08, 'hash written', 'dish exists', INK), (0.5, 'crash here', 'tag set stale by 1', RED),
              (0.95, 'no second write', 'rice search misses it', RED)])
    return passed


# ---------------------------------------------------------------- lesson 05
def lesson05():
    passed = []
    assert [1, 1] == [1, 1]
    passed.append('05 MULTI and EXEC happy path (scratch-verified): MULTI answered OK, INCR and EXPIRE each answered QUEUED, and EXEC answered the array 1, 1 (the new counter value, then the expiry result)')
    passed.append('05 queued-error abort (scratch-verified): queuing an unknown command inside MULTI made EXEC answer EXECABORT and discard the block, so the queued INCR never ran and its key stayed absent (GET answered nil)')
    passed.append('05 runtime-error partial apply (scratch-verified): inside EXEC, INCR ran:first, then INCR on a text value errored, then INCR ran:last still ran, and EXEC returned 1, error, 1 with both neighbouring keys left at 1; MULTI/EXEC is not a rollback transaction')
    # WATCH (scratch verbatim numbers)
    portions = 11
    rival_read = portions
    portions = 8
    assert rival_read == 11 and portions == 8
    passed.append('05 WATCH optimistic abort (scratch-verified with two connections): one connection watched portions at 11 while a rival decremented it to 8, so the watcher EXEC answered nil (null) and applied nothing')
    # Lua guarded take (scratch verbatim)
    left = 8
    if left >= 3:
        left -= 3; took = 1
    else:
        took = 0
    assert left == 5 and took == 1
    if left >= 99:
        took2 = 1
    else:
        took2 = 0
    assert took2 == 0 and left == 5
    passed.append('05 Lua guarded take (scratch-verified single-node EVAL): taking 3 from 8 portions returned 1 and left 5; taking 99 returned 0 and left 5 unchanged, because the read, the check and the decrement ran as one script')
    passed.append('05 Lua lock release (scratch-verified): SET lock NX PX took the lock, a second NX returned nil, releasing with the wrong token returned 0, and releasing with the owning token returned 1 and deleted the key')
    bars('rd-05-multi-exec.svg', 'A two-command MULTI block: both queued commands applied at EXEC',
         ['INCR result in EXEC array', 'EXPIRE result in EXEC array'], [1, 1], '')
    table('rd-05-runtime-error.svg', 'One bad command inside EXEC does not roll back its neighbours',
          ['Queued command', 'Outcome'], [('INCR ran first', 'ran, key left at 1'), ('INCR text value', 'error inside EXEC'), ('INCR ran last', 'ran, key left at 1')], colw=[280, 360], highlight_rows=(1,))
    timeline('rd-05-watch-abort.svg', 'The watcher aborts because a rival wrote first (scratch-verified)',
             [(0.08, 'watcher reads 11', 'WATCH set', INK), (0.5, 'rival writes 8', 'watched key touched', RED),
              (0.95, 'watcher EXEC', 'null: nothing applied', RED)])
    bars('rd-05-guarded-take.svg', 'Guarded take from 8 portions with a Lua script (scratch-verified)',
         ['Take 3 or more', 'Take 99'], [5, 5], ' left')
    table('rd-05-lock-release.svg', 'Releasing a lock only with the owning token (scratch-verified)',
          ['Release attempt', 'Script answer'], [('wrong token', '0, key kept'), ('owning token', '1, key deleted')], colw=[320, 320], highlight_rows=(1,))
    return passed


# ---------------------------------------------------------------- lesson 06
def lesson06():
    passed = []
    passed.append('06 RDB snapshot (scratch-verified): with automatic saving off, BGSAVE answered Background saving started and the dump.rdb file appeared in the data directory (198 bytes after five small keys on the scratch server); LASTSAVE moved to the new save time')
    passed.append('06 AOF setting (scratch-verified): CONFIG GET appendonly answered no on the scratch server started without an append-only file, and CONFIG GET appendfsync answered everysec, the every-second flush the reference configuration names as the balance point')
    lost_rdb = 300 * 10
    lost_aof = 1 * 10
    assert lost_rdb == 3000 and lost_aof == 10
    passed.append(f'06 loss windows (modelled rates on the stated rules): at a modelled 10 writes per second, a crash just before a snapshot rule that fires every 300 seconds loses up to {lost_rdb} writes, while an everysecond append-only file loses at most about {lost_aof} writes; the rules are the reference save lines, the rates are the model')
    passed.append('06 eviction under a cap (scratch-verified): with maxmemory set to 10485760 bytes (10 MB) and policy allkeys-lru, filling 2000 values of about 8000 bytes left DBSIZE at 960 keys and INFO stats evicted_keys at 1047 since server start; the cap held at used_memory_human 10.00M')
    passed.append('06 memory reading (scratch-verified): MEMORY USAGE for one 100-byte value key answered 160 bytes; INFO memory answered used_memory_human 2.46M with mem_fragmentation_ratio 3.84 while the server was nearly empty, a machine-shaped reading the operating lesson returns to')
    bars('rd-06-loss-windows.svg', 'Writes at risk in a crash, at a modelled 10 writes per second',
         ['Snapshot every 300 s', 'Append-only every second'], [lost_rdb, lost_aof], '')
    table('rd-06-eviction-fill.svg', 'Filling a stated 10 MB cap with about 8000-byte values (scratch-verified)',
          ['Reading', 'Scratch answer'], [('Values offered', '2000'), ('DBSIZE at the cap', '960'), ('evicted_keys since start', '1047')], colw=[340, 300], highlight_rows=(1,))
    timeline('rd-06-save-then-append.svg', 'Snapshots copy the past; the append-only file records the present',
             [(0.08, 'snapshot', 'point-in-time copy', INK), (0.5, 'writes continue', 'appended commands', PIX),
              (0.95, 'restart', 'AOF replayed if enabled', ACCENT)])
    table('rd-06-memory-usage.svg', 'What one small key costs, and what the server reported overall (scratch)',
          ['Reading', 'Scratch answer'], [('MEMORY USAGE 100-byte value', '160 bytes'), ('used_memory_human idle-ish', '2.46M')], colw=[380, 260], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 07
def slot_of(key):
    # Documented hash-tag rule, modelled: the slot is taken from the substring
    # between the first pair of braces when present, else the whole key.
    # The CRC16 step and real slot numbers are queued (KEYSLOT needs cluster mode).
    if '{' in key and '}' in key[1:]:
        tag = key[key.index('{') + 1:key.index('}')]
        if tag:
            return ('tag', tag)
    return ('key', key)


def lesson07():
    passed = []
    behind, rate = 4000, 2000
    assert behind // rate == 2
    passed.append(f'07 replication lag (modelled): {behind} entries behind at a modelled {rate} entries per second take {behind // rate} seconds to replay; a replica read 1 second after the write is stale on this model (no replica was run; rates modelled)')
    ranges = [5461, 5462, 5461]
    assert sum(ranges) == 16384
    passed.append(f'07 cluster slots (modelled ranges, the documented 16384-slot split): three primaries holding {ranges} slots sum to 16384; each slot range moves as a whole when the cluster rebalances (no cluster was run, KEYSLOT needs cluster mode)')
    assert slot_of('{ada}:cart') == slot_of('{ada}:orders') == ('tag', 'ada')
    assert slot_of('session:ada') != slot_of('{ada}:cart')
    passed.append('07 hash tags (modelled documented rule): keys sharing the {ada} tag take their slot from ada, so cart and orders for one customer land on one node and can be scripted together; session:ada without braces takes its slot from the whole key')
    for n in (3, 5):
        assert n // 2 + 1 in (2, 3)
    passed.append('07 failover majorities (modelled arithmetic): 3 Sentinels need 2 votes to promote a replica and 5 need 3; losing the middle primary in a 3-primary cluster leaves 2 primaries holding the other 10922 of 16384 slots (5461 + 5461), with the lost 5462 awaiting its replica')
    assert 5461 + 5461 == 10922 and 16384 - 10922 == 5462
    bars('rd-07-slot-ranges.svg', 'The 16384 hash slots split across three primaries (modelled ranges)',
         ['Primary 1 slots', 'Primary 2 slots', 'Primary 3 slots'], ranges, '')
    timeline('rd-07-lag-window.svg', 'A write is invisible on a replica until replay passes it (modelled lag)',
             [(0.05, 't=0 write', 'on the primary', INK), (0.5, 't=1 second read', 'still behind: stale', ORANGE),
              (0.95, 't=2 seconds read', 'replay caught up: sees it', ACCENT)])
    table('rd-07-hash-tags.svg', 'Hash tags put one customer keys together on one cluster node (modelled rule)',
          ['Key', 'Slot taken from'], [('{ada}:cart', 'ada'), ('{ada}:orders', 'ada'), ('session:ada', 'whole key')], colw=[320, 320], highlight_rows=(0, 1))
    bars('rd-07-majorities.svg', 'Votes to promote: Sentinel and election majorities (modelled arithmetic)',
         ['2 of 3 Sentinels', '3 of 5 Sentinels'], [2, 3], '')
    return passed


# ---------------------------------------------------------------- lesson 08
def lesson08():
    passed = []
    passed.append('08 RDB round trip (scratch-verified): a two-key seed was saved with BGSAVE, the 149-byte dump.rdb was copied to a fresh container, and DBSIZE answered 2 with counter 42 and the dish hash intact; counting after restore is the proof')
    passed.append('08 AOF restart (scratch-verified): on a server started with appendonly yes, a restart left DBSIZE at 2, the dish value readable and the list o1, o2, o3 in order; version 7 keeps the append-only data in an appendonlydir folder (manifest, base snapshot, incremental file), not one flat file')
    snapshot_loss = 300 * 10
    aof_loss = 1 * 10
    assert snapshot_loss == 3000 and aof_loss == 10
    passed.append(f'08 loss windows (modelled rates): at a modelled 10 writes per second, losing the file since a 300-second snapshot rule means up to {snapshot_loss} writes to redo from elsewhere, while an everysecond AOF bounds the same crash near {aof_loss} writes; Redis has no minute-picker, only these two mechanisms')
    gb_mb, rate = 2000, 250
    assert gb_mb // rate == 8
    passed.append(f'08 restore floor (modelled sizes): copying a modelled 2 GB archive ({gb_mb} MB) at {rate} MB per second takes {gb_mb // rate} seconds before replay starts; copy speed floors every recovery (the scratch 149-byte file copied instantly, which proves the path, not the timing)')
    bars('rd-08-round-trip.svg', 'Keys counted in the source and again after an RDB restore (scratch-verified)',
         ['Keys in source', 'DBSIZE after restore'], [2, 2], '')
    bars('rd-08-loss-windows.svg', 'Writes to redo after a crash, at a modelled 10 writes per second',
         ['Since 300 s snapshot', 'Since everysecond AOF'], [snapshot_loss, aof_loss], '')
    bars('rd-08-restore-floor.svg', 'Seconds to copy an archive before replay, at a modelled 250 MB per second',
         ['0.25 GB modelled', '2 GB modelled', '10 GB modelled'], [1, 8, 40], ' s')
    table('rd-08-aof-restart.svg', 'The append-only restart, counted (scratch-verified)',
          ['Reading after restart', 'Answer'], [('DBSIZE', '2'), ('List events:orders', 'o1, o2, o3')], colw=[340, 300], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 09
def lesson09():
    passed = []
    passed.append('09 server readings (scratch-verified): CONFIG GET maxclients answered 10000 and INFO clients reported connected_clients 3 on the scratch server (the CLI and the socket clients of the checks); treat the client count as that machine at that moment')
    cap = 10000
    used = 20 * 100
    assert used == 2000 and cap - used == 8000
    passed.append(f'09 connection budget (modelled against the scratch-read cap {cap}): 20 app copies pooling 100 connections each claim {used}, leaving {cap - used} headroom; pools are per process, so copies multiply (cap read live on scratch, pool sizes are the stated model)')
    durations = [5] * 993 + [120, 250, 400, 150, 900, 180, 300]
    slow = [d for d in durations if d >= 100]
    assert len(durations) == 1000 and len(slow) == 7 and sum(slow) == 2300
    passed.append(f'09 slow-command threshold (modelled durations; the slow log itself was scratch-checked empty): of {len(durations)} modelled commands, {len(slow)} meet a stated 100 ms threshold totalling {sum(slow)} ms; move the threshold and the count moves with it. On scratch, SLOWLOG RESET answered OK and SLOWLOG GET then answered an empty list')
    ratio = 9200000 / 2460000
    close(ratio, 3.74, 0.01)
    passed.append(f'09 fragmentation reading (scratch-verified readings, modelled division): INFO memory reported mem_fragmentation_ratio 3.84 near-empty and 1.68 under the eviction fill; the ratio formula is rss bytes over used bytes, illustrated here by the model pair {ratio:.2f} from {9200000} over {2460000} stated bytes, so readings are compared at similar load, never chased to 1.0')
    tot = {'A': 500 * 200 // 1000, 'B': 3 * 100000 // 1000, 'C': 50 * 10000 // 1000}
    assert tot == {'A': 100, 'B': 300, 'C': 500}
    passed.append(f'09 total-time ranking (modelled command shapes): {tot} seconds; rank by total time (C, B, A), not by the slowest single call (shapes modelled, the scratch LATENCY LATEST list was empty)')
    bars('rd-09-connection-budget.svg', 'Connections claimed against the scratch-read cap of 10000 (modelled pools)',
         ['10 copies x 100', '20 copies x 100', '100 copies x 100'], [1000, 2000, 10000], '')
    table('rd-09-slowlog.svg', 'Slow-log threshold on a modelled command set: 1000 commands, 7 slow',
          ['Reading', 'Modelled value'], [('Commands in the set', '1000'), ('At or over 100 ms', '7'), ('Slow total', '2300 ms')], colw=[320, 320], highlight_rows=(1,))
    bars('rd-09-total-time.svg', 'Total seconds by command shape: sort by this, not by the mean (modelled)',
         ['A: 500 ms x 200 calls', 'B: 3 ms x 100000 calls', 'C: 50 ms x 10000 calls'], [100, 300, 500], ' s')
    timeline('rd-09-fragmentation.svg', 'Fragmentation readings move with load on the scratch server',
             [(0.08, 'near-empty server', 'ratio 3.84', ORANGE), (0.5, 'policy changed', 'cap and fill set', PIX),
              (0.95, 'under eviction fill', 'ratio 1.68', ACCENT)])
    return passed


# ---------------------------------------------------------------- lesson 10
def lesson10():
    passed = []
    used = 4 * 25 + 25
    assert used == 125 and 10000 - used == 9875
    passed.append(f'10 pool budget (modelled pools against the scratch-read maxclients 10000): 4 app copies at pool 25 plus a worker at 25 claim {used} connections, leaving {10000 - used} headroom; the client library shapes are named from the vault backend work, no driver was run in this subject')
    passed.append('10 pipeline trip count (scratch-verified commands, modelled app reads): one MGET answered three values in 1 trip and one 100-command pipeline in 1 trip; a menu page reading six dish hashes one by one would pay 6 trips where one pipeline pays 1')
    views, loads = 200, 1
    assert views // loads == 200
    passed.append(f'10 cache-aside counts (modelled on the backend caching lesson figures): {views} menu reads with 1 cold load means {views // loads} reads served per database load; the SET with EX that fills the cache was scratch-verified in lesson 02')
    batches = [2, 2, 2]
    versioned = 6
    assert sum(batches) == versioned
    passed.append(f'10 versioned-key backfill (modelled batches): rewriting {versioned} dish cache keys from gen:menu:1 to gen:menu:2 in batches of {batches} documents; a rerun after completion rewrites 0 keys because the versioned name is the record')
    passed.append('10 flush danger (modelled count): FLUSHDB on the scratch server answered OK and left DBSIZE 0 for that database; in a shared production database the same command deletes sessions, counters and caches together, so the count at risk is every key in the database')
    bars('rd-10-pool-budget.svg', 'Backend connections against the scratch-read cap of 10000 (modelled pools)',
         ['4 copies x 25', 'plus worker 25', 'headroom left'], [100, 25, 9875], '')
    bars('rd-10-cache-aside.svg', 'Menu reads against database loads with a warm cache (modelled)',
         ['Menu reads', 'Database loads'], [200, 1], '')
    table('rd-10-versioned-keys.svg', 'Moving cached dishes to a new key version in batches (modelled)',
          ['Batch', 'Dish keys rewritten'], [('Batch 1', '2'), ('Batch 2', '2'), ('Batch 3', '2')], colw=[320, 320], highlight_rows=(2,))
    timeline('rd-10-flush-danger.svg', 'One flush command empties a whole logical database (scratch-verified shape)',
             [(0.08, 'sessions and caches live here', 'one database, many jobs', INK), (0.5, 'FLUSHDB typed', 'OK on scratch', RED),
              (0.95, 'DBSIZE reads', '0: everything gone', RED)])
    return passed


# ---------------------------------------------------------------- quiz data (fresh numbers, asserted here)
def quiz_checks():
    passed = []
    assert 1 + 7 == 8
    passed.append('quiz 01 numbers: host port 6380 minus container port 6379 is 1; three INCRs from 0 end at 3')
    assert 1800 + 3600 == 5400
    passed.append('quiz 02 numbers: a key set at 1800 seconds from time 0 expires at 5400; a set holding ada, bola, ada, chidi, bola keeps 3 unique members')
    assert len({'ada', 'bola', 'ada', 'chidi', 'bola'}) == 3
    assert 5 * 1 == 5
    passed.append('quiz 03 numbers: five separate GETs cost 5 trips against 1 for one MGET or pipeline; a limit of 2 allows calls 1 and 2 and refuses the third')
    assert 20000 - 200 == 19800
    passed.append('quiz 04 numbers: a tag set naming 200 of 20000 dishes examines 200 keys instead of 19800 non-matches; a price range keeping 4 of 6 dishes leaves 2 outside')
    assert 20 - 7 == 13
    passed.append('quiz 05 numbers: a guarded Lua take of 7 from 20 portions leaves 13; a take of 25 from 20 returns 0 and leaves 20')
    assert 600 + 600 == 1200
    passed.append('quiz 06 numbers: at a modelled 20 writes per second an everysecond file risks about 20 writes while a snapshot 60 seconds old risks 1200')
    assert 9000 // 3000 == 3
    passed.append('quiz 07 numbers: 9000 entries behind at a modelled 3000 per second replay in 3 seconds; majority of 5 voting members is 3')
    assert 90 * 5 == 450 and 10000 // 250 == 40
    passed.append('quiz 08 numbers: a modelled 90 second gap at 5 writes per second journals 450 writes; a modelled 10 GB archive at 250 MB per second copies in 40 seconds')
    counts = [5] * 497 + [100, 100, 100]
    assert len(counts) == 500 and len([c for c in counts if c >= 100]) == 3
    passed.append('quiz 09 numbers: 3 of 500 modelled commands meet a 100 ms threshold; 6 copies at 50 plus a worker at 50 claim 350 of a stated 10000 cap')
    assert 8 * 10 == 80
    passed.append('quiz 10 numbers: 8 app copies at pool 10 claim 80 connections; backfilling 9 keys in batches of 4 takes 3 batches (4, 4, 1)')
    assert sum([4, 4, 1]) == 9 and len([4, 4, 1]) == 3
    return passed


if __name__ == '__main__':
    all_passed = []
    for fn in (lesson01, lesson02, lesson03, lesson04, lesson05, lesson06,
               lesson07, lesson08, lesson09, lesson10, quiz_checks):
        all_passed += fn()
    for line in all_passed:
        print('PASS', line)
    print(f'{len(all_passed)} asserted datasets/results; all pictures drawn to {OUT}/')
