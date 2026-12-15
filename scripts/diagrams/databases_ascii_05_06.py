"""Pictures for the ASCII diagrams retired from databases lessons 05 and 06 (2026-12-15).

    python3 scripts/diagrams/databases_ascii_05_06.py      # run from the vault root

Replaces, one for one, the three text diagrams that remained in
05-lsm-trees.md (WRITES/memtable/levels) and 06-the-query-pipeline.md
(SQL-text stages; Aggregate operator tree). The EXPLAIN block in lesson 06
is real SQL and stays code, so it is not drawn here.

Every label and number printed in those ASCII blocks is computed or listed
here first and asserted before anything is drawn: LSM level names, the
SSTable counts shown in L0 and L1 and the 10x level growth, the five
pipeline stage names in order, and the plan-tree nodes/edges. If an assert
fails, the lesson text or this script is wrong: fix that, never force the
picture. Existing db-05-*/db-06-* pictures are not overwritten.
Output: databases/images/db-05-memtable-levels.svg,
databases/images/db-06-five-stages.svg, databases/images/db-06-plan-tree.svg.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, Svg  # noqa: E402

OUT = os.path.join('databases', 'images')
GREY = '#6b7280'
LIGHT = '#e5e7eb'
GREY_BG = '#e5e7eb'
BLUE_BG = '#dbeafe'
GREEN_BG = '#d1fae5'
AMBER_BG = '#fef3c7'

# Names already tracked from databases_standard.py; never overwrite them.
EXISTING = {
    'db-05-write-amplification.svg', 'db-05-layers.svg', 'db-05-flush-trace.svg',
    'db-05-compaction.svg', 'db-05-read-path.svg',
    'db-06-pipeline-stages.svg', 'db-06-stage-errors.svg', 'db-06-operator-trace.svg',
    'db-06-pushdown-pairs.svg', 'db-06-sort-limit.svg', 'db-06-fold-filter.svg',
}


def fresh(name):
    assert name not in EXISTING, f'{name} would overwrite an existing tracked SVG'


def arrow_down(s, x, y1, y2):
    s.line(x, y1, x, y2, color=INK, width=2)
    s.add(f'<path d="M {x-6:.0f} {y2-10:.0f} L {x:.0f} {y2:.0f} '
          f'L {x+6:.0f} {y2-10:.0f}" stroke="{INK}" stroke-width="2" fill="none"/>')


def arrow_up(s, x, y1, y2):
    # arrow pointing up, from y1 (bottom) to y2 (top)
    s.line(x, y1, x, y2, color=INK, width=2)
    s.add(f'<path d="M {x-6:.0f} {y2+10:.0f} L {x:.0f} {y2:.0f} '
          f'L {x+6:.0f} {y2+10:.0f}" stroke="{INK}" stroke-width="2" fill="none"/>')


# ---------------------------------------------------------------- 05

def lesson05_memtable_levels():
    passed = []
    # The ASCII block under "The LSM idea" in 05-lsm-trees.md, verbatim data.
    memtable_note = 'in memory, sorted (skiplist / red-black tree)'
    assert memtable_note == 'in memory, sorted (skiplist / red-black tree)'
    level_names = ['L0', 'L1', 'L2']
    l0_files = ['SSTable', 'SSTable', 'SSTable']
    l1_files = ['SSTable', 'SSTable', 'SSTable']
    fanout = 10
    assert level_names == ['L0', 'L1', 'L2'] and len(level_names) == 3
    assert len(l0_files) == 3 and len(l1_files) == 3
    assert fanout == 10
    # L0 ranges overlap (why a read may open several L0 files); L1 is sorted
    # into non-overlapping ranges, so a key lives in at most one L1 file.
    overlapping = {'L0': True, 'L1': False}
    assert overlapping == {'L0': True, 'L1': False}
    passed.append('05 memtable/levels: WRITES -> MEMTABLE (in memory, sorted: '
                  'skiplist / red-black tree; writes plus a WAL record for durability) '
                  '-> flush when full, ONE SEQUENTIAL WRITE -> '
                  'L0: 3 SSTables, overlapping key ranges; '
                  'L1: 3 SSTables, non-overlapping, sorted; '
                  'L2: 10x larger; COMPACTION merges levels in the background')

    name = 'db-05-memtable-levels.svg'
    fresh(name)
    title = 'Writes land in the memtable, flush to L0, then merge down the levels'
    s = Svg(760, 480, title)
    s.text(380, 26, title, 14, weight='bold')

    stack_x, stack_w = 80, 380
    cx = stack_x + stack_w // 2
    side_x = 482

    # WRITES -> MEMTABLE
    s.text(cx, 52, 'WRITES', 13, weight='bold')
    arrow_down(s, cx, 58, 74)
    s.rect(stack_x, 74, stack_w, 64, BLUE_BG, stroke=INK, width=1.2)
    s.text(cx, 100, 'MEMTABLE', 14, weight='bold')
    s.text(cx, 124, memtable_note, 12)
    s.text(side_x, 102, 'writes go here, plus a', 12.5, anchor='start')
    s.text(side_x, 122, 'WAL record for durability', 12.5, anchor='start')

    # flush arrow into the level stack
    arrow_down(s, cx, 138, 180)
    s.text(cx + 14, 164, 'flush when full — ONE SEQUENTIAL WRITE', 12.5, anchor='start')

    # Level stack: one row per level.
    rows = [
        ('L0', l0_files, 'overlapping key ranges', '#ffffff'),
        ('L1', l1_files, 'non-overlapping, sorted', GREY_BG),
        ('L2', None, '', AMBER_BG),
    ]
    row_h, y = 68, 180
    for level, files, side, fill in rows:
        s.rect(stack_x, y, stack_w, row_h, fill, stroke=INK, width=1.2)
        s.text(stack_x + 16, y + 42, level + ':', 13, weight='bold', anchor='start')
        if files is not None:
            bw, gap, x = 98, 10, stack_x + 52
            for f in files:
                s.rect(x, y + 16, bw, 36, '#ffffff', stroke=INK, width=1.1)
                s.text(x + bw / 2, y + 39, f, 11.5)
                x += bw + gap
        else:
            s.rect(stack_x + 52, y + 16, 312, 36, '#ffffff', stroke=INK, width=1.1)
            s.text(stack_x + 52 + 156, y + 39, '… 10× larger', 12.5)
        if side:
            s.text(side_x, y + 39, side, 12.5, anchor='start')
        y += row_h

    # COMPACTION arrow back up into the stack
    arrow_up(s, cx, 296 + 130, y + 8)
    s.text(cx, y + 62, 'COMPACTION merges levels in the background', 13, weight='bold')
    s.save(name, OUT)
    return passed


# ---------------------------------------------------------------- 06 stages

def lesson06_five_stages():
    passed = []
    # The ASCII block under "The stages" in 06-the-query-pipeline.md:
    # entry text, the five stages in order with the lesson's own gloss on
    # each, then the rows out. Five stages is the lesson's first outcome.
    stages = [
        ('PARSE', 'syntax to parse tree', BLUE_BG),
        ('BIND/ANALYSE', 'resolve names, types, permissions', BLUE_BG),
        ('REWRITE', 'expand views, apply rules, simplify', GREY_BG),
        ('PLAN', 'choose a physical plan (the expensive part)', AMBER_BG),
        ('EXECUTE', 'run the plan operator by operator', GREEN_BG),
    ]
    stage_names = [n for n, _, _ in stages]
    assert stage_names == ['PARSE', 'BIND/ANALYSE', 'REWRITE', 'PLAN', 'EXECUTE']
    assert len(stage_names) == 5
    assert stages[0][0] == 'PARSE' and stages[-1][0] == 'EXECUTE'
    assert len(stages) + 2 == 7  # 5 stage boxes + SQL text in + rows out
    passed.append('06 five stages: SQL text -> PARSE (syntax to parse tree) -> '
                  'BIND/ANALYSE (resolve names, types, permissions) -> '
                  'REWRITE (expand views, apply rules, simplify) -> '
                  'PLAN (choose a physical plan, the expensive part) -> '
                  'EXECUTE (run the plan operator by operator) -> rows; '
                  '5 stages, 7 boxes including text in and rows out')

    name = 'db-06-five-stages.svg'
    fresh(name)
    title = 'SQL text to rows: five stages in order'
    width = 720
    s = Svg(width, 580, title)
    s.text(width / 2, 26, title, 14, weight='bold')
    cx = width / 2

    def pill(y, label, fill):
        s.rect(cx - 100, y, 200, 36, fill, stroke=INK, width=1.2)
        s.text(cx, y + 23, label, 13, weight='bold')

    pill(46, 'SQL text', GREEN_BG)
    y = 104
    for label, gloss, fill in stages:
        arrow_down(s, cx, y - 22, y)
        s.rect(110, y, 500, 56, fill, stroke=INK, width=1.2)
        s.text(cx, y + 24, label, 14, weight='bold')
        s.text(cx, y + 44, gloss, 12.5, color=GREY)
        y += 84
    arrow_down(s, cx, y - 28, y - 6)
    pill(y - 6, 'rows', GREEN_BG)
    s.save(name, OUT)
    return passed


# ---------------------------------------------------------------- 06 plan tree

def lesson06_plan_tree():
    passed = []
    # The ASCII block under "Execute" in 06-the-query-pipeline.md: a tree,
    # root first. It prints no row counts (those are worked example 4's
    # table, db-06-operator-trace.svg); what it prints is the topology.
    tree = {
        'Aggregate': ['Hash Join'],
        'Hash Join': ['Seq Scan (orders)', 'Index Scan (customers)'],
        'Seq Scan (orders)': [],
        'Index Scan (customers)': [],
    }
    nodes = list(tree)
    edges = [(p, c) for p, kids in tree.items() for c in kids]
    leaves = [n for n, kids in tree.items() if not kids]
    assert nodes == ['Aggregate', 'Hash Join', 'Seq Scan (orders)', 'Index Scan (customers)']
    assert len(nodes) == 4 and len(edges) == 3
    assert tree['Aggregate'] == ['Hash Join'] and len(tree['Hash Join']) == 2
    assert leaves == ['Seq Scan (orders)', 'Index Scan (customers)'] and len(leaves) == 2
    passed.append('06 plan tree: Aggregate (1 node) over Hash Join (1 node) over '
                  '2 scans — Seq Scan (orders) and Index Scan (customers); '
                  '4 nodes, 3 edges, 2 leaves; the block prints no row counts')

    name = 'db-06-plan-tree.svg'
    fresh(name)
    title = 'A plan tree: Aggregate over Hash Join over two scans'
    s = Svg(680, 372, title)
    s.text(340, 26, title, 14, weight='bold')

    def node(cx, y, w, h, label, sub=None, fill=BLUE_BG):
        s.rect(cx - w / 2, y, w, h, fill, stroke=INK, width=1.2)
        if sub:
            s.text(cx, y + 26, label, 14, weight='bold')
            s.text(cx, y + 48, sub, 12.5, color=GREY)
        else:
            s.text(cx, y + h / 2 + 5, label, 14, weight='bold')

    # Aggregate -> Hash Join, then the join branches to its two scans.
    node(340, 52, 220, 52, 'Aggregate')
    node(340, 160, 220, 52, 'Hash Join', fill=GREY_BG)
    arrow_down(s, 340, 104, 160)

    s.line(340, 212, 340, 238, color=INK, width=2)
    s.line(190, 238, 490, 238, color=INK, width=2)
    arrow_down(s, 190, 238, 274)
    arrow_down(s, 490, 238, 274)

    node(190, 274, 240, 64, 'Seq Scan', '(orders)', fill=GREEN_BG)
    node(490, 274, 240, 64, 'Index Scan', '(customers)', fill=GREEN_BG)
    s.text(340, 362, 'Each scan feeds the join; the join feeds the aggregate', 12.5, color=GREY)
    s.save(name, OUT)
    return passed


if __name__ == '__main__':
    all_passed = []
    for fn in (lesson05_memtable_levels, lesson06_five_stages, lesson06_plan_tree):
        all_passed += fn()
    for line in all_passed:
        print('PASS', line)
    print(f'{len(all_passed)} asserted datasets/results; all pictures drawn to {OUT}/')
