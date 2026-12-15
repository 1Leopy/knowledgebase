"""Draw the two fence work breakdown structure trees for lesson 06.

    python3 scripts/diagrams/planning_gap_wbs.py      # run from the vault root

The same eight fence activities split two ways: by summary deliverable (Fence,
Gate, Painting) and by project phase (Procurement, Building, Finishing). Every
count the lesson quotes is asserted before anything is drawn: legs, children
per leg, the eight-activity total and the twelve-box total for each tree, plus
the same set of activities in both trees. Codes restart from 1 in each leg.
Networks and trees are drawn with Graphviz (`dot`, which must be installed).
Output: planning-and-scheduling/images/ps-wbs-deliverable.svg and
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


def draw_tree(tree, name, title, prefix):
    body = [f'{prefix}root [label="Fence and gate project", fillcolor="#e5e7eb"];']
    for i, (leg, children) in enumerate(tree, 1):
        lid = f'{prefix}{i}'
        body.append(f'{lid} [label="{i} {leg}"];')
        body.append(f'{prefix}root -> {lid};')
        for j, (act, act_name) in enumerate(children, 1):
            cid = f'{prefix}{i}_{j}'
            body.append(f'{cid} [label="{i}.{j} {act} {act_name}", fillcolor="#d1fae5"];')
            body.append(f'{lid} -> {cid};')
    dot_graph(body, name, title)


def deliverable_tree():
    draw_tree(DELIVERABLE, 'ps-wbs-deliverable.svg',
              'A deliverable-based work breakdown structure tree for the fence and gate project: '
              'one project box splits into three summary deliverables, Fence with three children, '
              'Gate with two children and Painting with three children, eight children in all '
              'and twelve boxes in total', 'd')


def phase_tree():
    draw_tree(PHASE, 'ps-wbs-phase.svg',
              'A phase-based work breakdown structure tree for the same fence and gate project: '
              'one project box splits into three phases, Procurement with three children, '
              'Building with three children and Finishing with two children, the same eight '
              'activities regrouped, eight children in all and twelve boxes in total', 'p')


if __name__ == '__main__':
    check_counts()
    deliverable_tree()
    phase_tree()
