"""Replacement pictures for the retired ASCII diagrams in databases lessons 10-12.

    python3 scripts/diagrams/databases_ascii_10_12.py      # run from the vault root

Replaces, in each lesson, the genuine box-and-arrow ASCII diagrams with SVG:
lesson 10's TRANSACTION chain and its application write() layer stack, and
lesson 11's POST /orders read-your-writes picture. Lesson 11's escalation
ladder and lesson 12's EXPAND/BACKFILL list were prose trapped in fences and
became ordinary markdown lists in the lessons; lesson 12 draws nothing here
and only the step counts are asserted below.

Every number printed on a picture is computed and asserted before anything
is drawn: the WAL-before-data step order, the checkpoint replay count
(1050 - 800 = 250 records), the four fsync layers with two volatile ones,
and the replication-lag example (write at log position 10000, replica
4000 records behind at position 6000, replaying 2000 records per second).
If an assert fails, the lesson text is wrong: fix the lesson, never force
the picture. Output: databases/images/db-10-*.svg, db-11-*.svg (new names).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, ACCENT, Svg  # noqa: E402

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


def arrow_down(s, x, y1, y2, color=INK, width=2, dash=None):
    s.line(x, y1, x, y2, color=color, width=width, dash=dash)
    s.add(f'<path d="M {x-6:.0f} {y2-10:.0f} L {x:.0f} {y2:.0f} L {x+6:.0f} {y2-10:.0f}" '
          f'stroke="{color}" stroke-width="{width}" fill="none"/>')


def arrow_right(s, x1, x2, y, color=INK, width=2, dash=None):
    s.line(x1, y, x2, y, color=color, width=width, dash=dash)
    s.add(f'<path d="M {x2-10:.0f} {y-6:.0f} L {x2:.0f} {y:.0f} L {x2-10:.0f} {y+6:.0f}" '
          f'stroke="{color}" stroke-width="{width}" fill="none"/>')


def arrow_left(s, x1, x2, y, color=INK, width=2, dash=None):
    s.line(x1, y, x2, y, color=color, width=width, dash=dash)
    s.add(f'<path d="M {x2+10:.0f} {y-6:.0f} L {x2:.0f} {y:.0f} L {x2+10:.0f} {y+6:.0f}" '
          f'stroke="{color}" stroke-width="{width}" fill="none"/>')


def box(s, x, y, w, h, fill, heading, sub1='', sub2='', hsize=14, ssize=12.5):
    s.rect(x, y, w, h, fill, stroke=INK, width=1.2)
    lines = [(heading, hsize, INK, 'bold')]
    if sub1:
        lines.append((sub1, ssize, INK, 'normal'))
    if sub2:
        lines.append((sub2, ssize, GREY, 'normal'))
    total = sum(sz + 7 for _, sz, _, _ in lines)
    cy = y + (h - total) / 2 + lines[0][1]
    for txt, sz, col, wt in lines:
        s.text(x + w / 2, cy, txt, sz, color=col, weight=wt)
        cy += sz + 7


# ---------------------------------------------------------------- lesson 10

def lesson10():
    passed = []
    # TRANSACTION chain: the order the lesson's rule printed, as step indices.
    steps = ['modify page in buffer pool', 'append WAL record', 'fsync the log',
             'commit returns', 'checkpoint writes dirty pages']
    assert steps.index('append WAL record') < steps.index('checkpoint writes dirty pages')
    assert steps.index('fsync the log') < steps.index('commit returns')
    assert steps.index('modify page in buffer pool') == 0 and len(steps) == 5
    passed.append('10 TRANSACTION chain order: 1 modify page in memory, 2 append WAL record, '
                  '3 fsync the log, 4 commit returns, 5 checkpoint writes dirty pages minutes later; '
                  'the WAL record (step 2) is durable before any data page reaches disk (step 5)')
    # Checkpoint replay count printed on the picture (worked example 2).
    crash_at, ckpt, rate = 1050, 800, 1000
    replay = crash_at - ckpt
    assert replay == 250
    close(replay / rate, 0.25)
    passed.append(f'10 checkpoint replay printed on the picture: crash at record {crash_at} minus '
                  f'checkpoint at record {ckpt} = {replay} records replayed, {replay / rate:.2f} seconds at {rate:,}/second')
    # Fsync layer stack: four layers, the middle two volatile, media durable.
    layers = [('application write()', True), ('OS page cache', False),
              ('disk write cache', False), ('persistent media', True)]
    assert len(layers) == 4
    assert [d for _, d in layers] == [True, False, False, True]
    assert sum(1 for _, d in layers if not d) == 2
    assert layers[-1][0] == 'persistent media'
    passed.append('10 fsync layers: 4 layers from application write() to persistent media; '
                  'exactly 2 are volatile (OS page cache and disk write cache, lost on power failure); '
                  'only persistent media, the last layer, is actually durable')
    # Lesson 10's other printed counts, asserted so this script owns them too.
    assert 300 // 10 == 30
    passed.append('10 group commit (worked example 3): 300 commits per second batched by 10 need 30 fsyncs per second')

    # --- picture 1: the TRANSACTION fork, WAL first, pages minutes later
    s = Svg(720, 580, 'One transaction: the log is fsynced before the commit returns, pages follow minutes later')
    s.text(360, 26, 'One transaction: log first, pages minutes later', 14, weight='bold')
    box(s, 30, 230, 180, 86, AMBER_BG, 'TRANSACTION', 'one change', hsize=15)
    box(s, 330, 52, 360, 76, BLUE_BG, '1. Modify page in buffer pool', 'in memory only, marked dirty')
    box(s, 330, 164, 360, 76, AMBER_BG, '2. Append WAL record', 'description of the change, sequential')
    box(s, 330, 272, 360, 62, GREY_BG, '3. fsync the log', 'the log becomes durable', hsize=13.5)
    box(s, 330, 362, 360, 62, GREEN_BG, '4. COMMIT RETURNS', 'acknowledged only now', hsize=13.5)
    box(s, 30, 472, 660, 84, BLUE_BG, '5. Minutes later: CHECKPOINT writes dirty pages to disk',
        'dirty pages reach disk in the background, long after the commit',
        f'recovery replays from the checkpoint: {crash_at} - {ckpt} = {replay} records', hsize=13.5)
    s.line(210, 258, 330, 98, color=INK, width=2)
    s.add('<path d="M 320 108 L 330 98 L 318 92" stroke="#1f2933" stroke-width="2" fill="none"/>')
    s.line(210, 282, 330, 202, color=INK, width=2)
    s.add('<path d="M 320 210 L 330 202 L 318 198" stroke="#1f2933" stroke-width="2" fill="none"/>')
    arrow_down(s, 510, 240, 272)
    arrow_down(s, 510, 334, 362)
    arrow_down(s, 510, 424, 472, dash='6 4')
    s.text(522, 452, 'minutes later', 11.5, color=GREY, anchor='start')
    s.save('db-10-transaction-chain.svg', OUT)

    # --- picture 2: the four layers a write passes through
    s = Svg(720, 470, 'How a write becomes durable: four layers, and two of them lose data on power failure')
    s.text(360, 26, 'How a write becomes durable: four layers, two volatile', 14, weight='bold')
    box(s, 140, 48, 440, 76, BLUE_BG, 'Application write()', 'bytes handed to the operating system')
    box(s, 140, 152, 440, 76, RED_BG, 'OS page cache', 'lost on power failure')
    box(s, 140, 256, 440, 76, RED_BG, 'Disk write cache', 'lost on power failure unless flushed')
    box(s, 140, 360, 440, 76, GREEN_BG, 'Persistent media', 'actually durable')
    arrow_down(s, 360, 124, 152)
    arrow_down(s, 360, 228, 256)
    s.text(372, 248, 'fsync()', 12.5, weight='bold', anchor='start')
    arrow_down(s, 360, 332, 360)
    s.text(592, 196, 'volatile', 12, color='#dc2626', anchor='start')
    s.text(592, 300, 'volatile', 12, color='#dc2626', anchor='start')
    s.text(592, 404, 'durable', 12, color=ACCENT, anchor='start')
    s.save('db-10-fsync-layers.svg', OUT)
    return passed


# ---------------------------------------------------------------- lesson 11

def lesson11():
    passed = []
    # Replication-lag example printed on the picture (worked example 2).
    write_at, replica_start, rate = 10000, 6000, 2000
    behind = write_at - replica_start
    assert behind == 4000
    catchup = behind // rate
    assert catchup == 2
    replica_1s = replica_start + rate * 1
    replica_2s = replica_start + rate * 2
    assert replica_1s == 8000 and replica_1s < write_at
    assert replica_2s == write_at
    passed.append(f'11 replication lag printed on the picture: write at log position {write_at:,}, replica '
                  f'{behind:,} records behind at {replica_start:,}, replaying {rate:,}/second; catch-up takes '
                  f'{catchup} seconds; at 1 second the replica is at {replica_1s:,} (below {write_at:,}, stale), '
                  'at 2 seconds it has caught up')
    # Primary/replica steps of the read-your-writes picture, in order.
    steps = ['POST /orders writes to the primary', 'the WAL stream has not replayed it on the replica yet',
             'GET /orders reads from the replica', 'the order is not there yet']
    assert steps.index('POST /orders writes to the primary') == 0
    assert steps.index('GET /orders reads from the replica') < steps.index('the order is not there yet')
    assert len(steps) == 4
    passed.append('11 primary/replica steps: 1 POST writes to the primary (log position 10000), '
                  '2 the replica has not replayed it yet, 3 GET reads from the replica, '
                  '4 the order is missing: read-your-writes broken by lag, not by corruption')
    assert 12 * 25 == 300
    passed.append('11 pooling count (worked example 4): 12 servers x 25 connections = 300 direct connections')
    ladder = ['Indexes and query fixes', 'Connection pooling', 'Caching', 'Bigger machine',
              'Read replicas', 'Partitioning (within one DB)', 'Sharding / distributed SQL']
    assert len(ladder) == 7 and ladder[0] == 'Indexes and query fixes'
    passed.append('11 escalation ladder converted to a markdown list: 7 rungs, indexes and query fixes first, '
                  'sharding and distributed SQL last (real complexity starts there); no SVG drawn for a prose list')

    s = Svg(720, 450, 'Read your writes, broken by lag: saved on the primary, missing on the replica')
    s.text(360, 26, 'Read your writes, broken by lag', 14, weight='bold')
    box(s, 30, 56, 190, 84, GREY_BG, 'Client', 'one user, two requests')
    box(s, 268, 56, 196, 84, GREEN_BG, 'POST /orders', '1. writes to primary')
    box(s, 512, 56, 178, 84, BLUE_BG, 'Primary', f'at log position {write_at:,}')
    box(s, 512, 282, 178, 84, AMBER_BG, 'Replica', f'at {replica_1s:,} after 1 second', 'stale: write not replayed', hsize=13.5, ssize=11.5)
    box(s, 268, 282, 196, 84, RED_BG, 'GET /orders', '3. reads from replica', hsize=13.5)
    box(s, 30, 282, 190, 84, RED_BG, 'Order missing', '4. not there yet', hsize=13.5)
    arrow_right(s, 220, 268, 98)
    arrow_right(s, 464, 512, 98)
    arrow_down(s, 601, 140, 282, dash='6 4')
    s.text(613, 216, '2. WAL stream', 11.5, color=GREY, anchor='start')
    s.text(613, 234, 'has not replayed', 11.5, color=GREY, anchor='start')
    s.text(613, 252, 'the write yet', 11.5, color=GREY, anchor='start')
    arrow_down(s, 125, 140, 282)
    s.text(137, 216, 'read back', 11.5, color=GREY, anchor='start')
    arrow_left(s, 268, 220, 324, color='#dc2626')
    s.save('db-11-read-your-writes.svg', OUT)
    return passed


# ---------------------------------------------------------------- lesson 12

def lesson12():
    """No new picture: the EXPAND fence became a markdown list. Counts only."""
    passed = []
    expand = ['EXPAND', 'BACKFILL', 'DUAL WRITE', 'MIGRATE', 'CONTRACT']
    assert len(expand) == 5 and expand[-1] == 'CONTRACT'
    passed.append('12 expand-contract fence converted to a markdown list: 5 steps from EXPAND to CONTRACT '
                  'in a later deploy (contract is a separate release); no SVG drawn for a prose list')
    assert 2_000_000 // 10_000 == 200
    passed.append('12 backfill count (worked example 1): 2,000,000 rows in batches of 10,000 = 200 batches')
    return passed


if __name__ == '__main__':
    all_passed = []
    for fn in (lesson10, lesson11, lesson12):
        all_passed += fn()
    for line in all_passed:
        print('PASS', line)
    print(f'{len(all_passed)} asserted datasets/results; all pictures drawn to {OUT}/')
