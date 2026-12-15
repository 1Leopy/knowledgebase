"""Draw the two fence work breakdown structure trees for lesson 06.

    python3 scripts/diagrams/planning_gap_wbs.py      # run from the vault root

The same eight fence activities split two ways: by summary deliverable (Fence,
Gate, Painting) and by project phase (Procurement, Building, Finishing). Every
count the lesson quotes is asserted before anything is drawn: legs, children
per leg, the eight-activity total and the twelve-box total for each tree, plus
the same set of activities in both trees. Codes restart from 1 in each leg.
Networks and trees are drawn with Graphviz (`dot`, which must be installed).
Every tree carries Level 1 / Level 2 / Level 3 labels down its left side, the
one numbering the lesson uses: Level 1 is the whole project.
Output: planning-and-scheduling/images/ps-wbs-levels.svg,
planning-and-scheduling/images/ps-wbs-deliverable.svg and
planning-and-scheduling/images/ps-wbs-phase.svg.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, FONT, save_dot  # noqa: E402

OUT = os.path.join('planning-and-scheduling', 'images')

DELIVERABLE = [
    ('Fence', [('A', 'Dig holes'), ('B', 'Buy wood'), ('D', 'Erect fence')]),
    ('Gate', [('C', 'Buy gate'), ('F', 'Erect gate')]),
    ('Painting', [('E', 'Buy paint'), ('G', 'Paint fence'), ('H', 'Paint gate')]),
]
PHASE = [
    ('Procurement', [('B', 'Buy wood'), ('C', 'Buy gate'), ('E', 'Buy paint')]),
    ('Building', [('A', 'Dig holes'), ('D', 'Erect fence'), ('F', 'Erect gate')]),
    ('Finishing', [('G', 'Paint fence'), ('H', 'Paint gate')]),
]


def check_counts():
    for tree, want_children in ((DELIVERABLE, [3, 2, 3]), (PHASE, [3, 3, 2])):
        assert len(tree) == 3
        assert [len(children) for _, children in tree] == want_children
        assert sum(len(children) for _, children in tree) == 8
        assert 1 + 3 + 8 == 12
        acts = [a for _, children in tree for a, _ in children]
        assert sorted(acts) == list('ABCDEFGH') and len(set(acts)) == 8
        codes = [f'{i}.{j}' for i, (_, children) in enumerate(tree, 1)
                 for j, _ in enumerate(children, 1)]
        assert len(set(codes)) == 8
        for i, (_, children) in enumerate(tree, 1):
            assert [c for c in codes if c.startswith(f'{i}.')] == \
                [f'{i}.{j}' for j in range(1, len(children) + 1)]
    del_acts = {a for _, children in DELIVERABLE for a, _ in children}
    phase_acts = {a for _, children in PHASE for a, _ in children}
    assert del_acts == phase_acts == set('ABCDEFGH')
    print('two fence WBS trees check out: 3 legs, 8 children, 12 boxes each')


def dot_graph(body, name, title):
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir=TB; nodesep=0.35; ranksep=0.45;\n'
           f'node [fontname="{FONT}", fontsize=12, shape=box, style="rounded,filled", fillcolor="#dbeafe", '
           f'color="{INK}", penwidth=1.2];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151"];\n'
           + '\n'.join(body) + '\n}')
    save_dot(src, name, title, OUT)


LEVELS = [
    ('Level 1', 'the whole project'),
    ('Level 2', 'the major parts'),
    ('Level 3', 'the activities'),
]


def level_labels(prefix, rows, level2):
    """A column of plain labels, one per row of boxes, held level with that row."""
    body = []
    for n, ((lvl, what), row_node) in enumerate(zip(LEVELS, rows)):
        if n == 1:
            what = level2
        body.append(f'{prefix}L{n} [shape=plaintext, style="", fontcolor="#374151", '
                    f'label=<<b>{lvl}</b><br/>{what}>];')
        body.append(f'{{ rank=same; {prefix}L{n}; {row_node}; }}')
    for n in range(len(rows) - 1):
        body.append(f'{prefix}L{n} -> {prefix}L{n + 1} [style=invis];')
    return body


def draw_tree(tree, name, title, prefix, level2='the major parts'):
    assert len(LEVELS) == 3  # project, parts, activities
    body = [f'{prefix}root [label="Fence and gate project", fillcolor="#e5e7eb"];']
    body += level_labels(prefix, [f'{prefix}root', f'{prefix}1', f'{prefix}1_1'], level2)
    for i, (leg, children) in enumerate(tree, 1):
        lid = f'{prefix}{i}'
        body.append(f'{lid} [label="{i} {leg}"];')
        body.append(f'{prefix}root -> {lid};')
        for j, (act, act_name) in enumerate(children, 1):
            cid = f'{prefix}{i}_{j}'
            body.append(f'{cid} [label="{i}.{j} {act} {act_name}", fillcolor="#d1fae5"];')
            body.append(f'{lid} -> {cid};')
    dot_graph(body, name, title)


def levels_tree():
    draw_tree(DELIVERABLE, 'ps-wbs-levels.svg',
              'The fence and gate work breakdown structure with its three levels labelled down '
              'the left: Level 1 is the whole project, one box; Level 2 is the major parts, '
              'Fence, Gate and Painting; Level 3 is the eight activities A to H under them', 'v')


def deliverable_tree():
    draw_tree(DELIVERABLE, 'ps-wbs-deliverable.svg',
              'A deliverable-based work breakdown structure tree for the fence and gate project: '
              'Level 1, one project box, splits into three Level 2 summary deliverables, Fence with three children, '
              'Gate with two children and Painting with three children, eight children in all '
              'and twelve boxes in total', 'd')


def phase_tree():
    draw_tree(PHASE, 'ps-wbs-phase.svg',
              'A phase-based work breakdown structure tree for the same fence and gate project: '
              'Level 1, one project box, splits into three Level 2 phases, Procurement with three children, '
              'Building with three children and Finishing with two children, the same eight '
              'activities regrouped, eight children in all and twelve boxes in total', 'p',
              level2='the phases')


if __name__ == '__main__':
    check_counts()
    levels_tree()
    deliverable_tree()
    phase_tree()
