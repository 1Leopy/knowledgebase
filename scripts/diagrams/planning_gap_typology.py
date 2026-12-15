"""Draw the project typology plot for planning-and-scheduling/01-what-a-project-is.md.

    python3 scripts/diagrams/planning_gap_typology.py      # run from the vault root

The plot puts projects on two ordered axes: complexity and size across (individual,
group, organization, multiorganization, multination, with the labour-hour scale
running from tens at the left to billions at the right), and uncertainty in cost,
time and performance up (little, some, much, very much). The checks below assert
only the ordering of those axis labels and the relative positions of the plotted
examples before anything is drawn. No example carries a labour-hour number: the
figure gives a scale, not a worked sum for each example.
Output: planning-and-scheduling/images/ps-typology.svg.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, GRID, PIX, ACCENT, FONT, Svg  # noqa: E402

OUT = os.path.join('planning-and-scheduling', 'images')
ORANGE = '#f59e0b'
GREY = '#6b7280'

SIZE_CATS = ['Individual', 'Group', 'Organization', 'Multiorganization', 'Multination']
UNCERTAINTY_CATS = ['Little', 'Some', 'Much', 'Very Much']
# The figure's own labour-hour endpoints, used here only as an ordering: tens < billions.
LABOUR_TENS, LABOUR_BILLIONS = 10, 1_000_000_000

# Example positions on the plot, as (size, uncertainty) in axis-category units.
# Size runs 0 (individual) to 4 (multination); uncertainty runs 0 (little) to 3 (very much).
POS = {
    'Term paper': (0.25, 0.45),
    'Book': (0.50, 0.95),
    'Family move': (0.85, 0.30),
    'Wedding': (1.15, 0.60),
    'House remodelling': (1.55, 1.10),
    'Construction': (2.05, 1.50),
    'Organization/system implementation': (2.65, 2.00),
    'Applied research': (1.30, 2.55),
    'Basic research': (0.60, 2.90),
    'Military campaigns': (3.10, 2.40),
    'Manhattan Project': (3.55, 2.80),
    'Apollo': (3.90, 2.95),
    'Space Station': (3.98, 2.70),
    'Manned Mars mission': (3.75, 3.00),
}
HIGH_HIGH = ['Manhattan Project', 'Apollo', 'Space Station', 'Manned Mars mission']


def check_typology():
    # Both axes are ordered category scales, left-to-right and bottom-to-top.
    assert SIZE_CATS == ['Individual', 'Group', 'Organization', 'Multiorganization', 'Multination']
    assert UNCERTAINTY_CATS == ['Little', 'Some', 'Much', 'Very Much']
    assert SIZE_CATS.index('Individual') < SIZE_CATS.index('Multination')
    assert UNCERTAINTY_CATS.index('Little') < UNCERTAINTY_CATS.index('Very Much')
    assert LABOUR_TENS < LABOUR_BILLIONS
    # Every plotted example sits inside the axes, and the teaching orderings hold:
    # small familiar jobs sit left of construction, construction left of the high/high
    # cluster, and basic research sits high (uncertain) while staying small (left).
    for name, (x, y) in POS.items():
        assert 0 <= x <= 4 and 0 <= y <= 3, name
    assert POS['Term paper'][0] < POS['Construction'][0] < POS['Apollo'][0]
    assert POS['Wedding'][0] < POS['House remodelling'][0] < POS['Construction'][0]
    assert POS['Basic research'][0] < POS['Construction'][0] < POS['Military campaigns'][0]
    assert POS['Basic research'][1] > POS['Construction'][1] > POS['Term paper'][1]
    assert all(POS[n][0] > POS['Construction'][0] and POS[n][1] > POS['Construction'][1]
               for n in HIGH_HIGH)
    print('typology axis ordering and example positions check out')


def typology():
    check_typology()
    s = Svg(720, 482, 'Projects plotted by size and complexity against uncertainty in cost, time and '
                      'performance, from term papers at the lower left to the Manhattan Project and a '
                      'manned Mars mission at the upper right, with basic research at the upper left')
    left, top, w, h = 112, 60, 560, 360
    x0, x1, y0, y1 = -0.35, 4.35, -0.35, 3.35

    def P(x, y):
        return (left + (x - x0) / (x1 - x0) * w, top + h - (y - y0) / (y1 - y0) * h)

    s.text(360, 28, 'Project size and complexity against uncertainty', size=15, weight='bold')

    # Quadrant shading: lower left and upper left on the left half, upper right top, lower right
    # bottom, with the middle band left white.
    for xa, ya, xb, yb, fill in ((-0.35, -0.35, 1.6, 1.4, '#dbeafe'), (-0.35, 1.9, 1.6, 3.35, '#fef3c7'),
                                 (2.4, 1.9, 4.35, 3.35, '#fee2e2'), (2.4, -0.35, 4.35, 1.4, '#d1fae5')):
        px, py = P(xa, yb)
        px2, py2 = P(xb, ya)
        s.rect(px, py, px2 - px, py2 - py, fill, opacity=0.55)

    # Gridlines and tick labels.
    for i, lab in enumerate(SIZE_CATS):
        px, _ = P(i, y0)
        s.line(px, top, px, top + h, color=GRID, width=0.8)
        s.text(px, top + h + 17, lab, size=11, color='#374151')
    for j, lab in enumerate(UNCERTAINTY_CATS):
        _, py = P(x0, j)
        s.line(left, py, left + w, py, color=GRID, width=0.8)
        s.text(left - 8, py + 4, lab, size=11, color='#374151', anchor='end')

    # Axes and axis titles.
    s.line(left, top + h, left + w, top + h, width=1.6)
    s.line(left, top, left, top + h, width=1.6)
    s.text(left + w / 2, top + h + 40,
           'complexity and size (labour hours, from tens on the left to billions on the right)', size=12)
    s.add(f'<text x="28" y="{top + h / 2:.1f}" font-size="12" fill="{INK}" text-anchor="middle" '
          f'font-family="system-ui, sans-serif" '
          f'transform="rotate(-90 28 {top + h / 2:.1f})">uncertainty in cost, time and performance</text>')

    # Region labels in the emptier corners.
    for x, y, lab, anc in ((0.02, 0.10, 'small and fairly predictable', 'start'),
                           (0.02, 3.18, 'basic research region', 'start'),
                           (4.28, 2.08, 'huge and very uncertain', 'end'),
                           (4.28, 0.10, 'bigger, but steadier', 'end')):
        px, py = P(x, y)
        s.text(px, py, lab, size=11, color=GREY, weight='bold', anchor=anc)

    # Plotted examples with individual labels.
    labels = {
        'Term paper': (10, 4, 'start'),
        'Book': (10, -4, 'start'),
        'Family move': (10, -8, 'start'),
        'Wedding': (10, 4, 'start'),
        'House remodelling': (10, 4, 'start'),
        'Construction': (10, 4, 'start'),
        'Organization/system implementation': (-10, -10, 'end'),
        'Applied research': (10, 4, 'start'),
        'Basic research': (10, 4, 'start'),
        'Military campaigns': (10, 4, 'start'),
    }
    for name, (dx, dy, anc) in labels.items():
        px, py = P(*POS[name])
        s.circle(px, py, 5, PIX, '#ffffff')
        if name == 'Organization/system implementation':
            s.text(px + dx, py + dy, 'Organization/system', size=11, anchor=anc, weight='bold')
            s.text(px + dx, py + dy + 14, 'implementation', size=11, anchor=anc, weight='bold')
        elif name == 'Applied research':
            s.text(px + dx, py + dy, 'Applied research', size=11, anchor=anc, weight='bold')
            s.text(px + dx, py + dy + 14, 'exploration expeditions', size=11, color='#374151', anchor=anc)
        else:
            s.text(px + dx, py + dy, name, size=11, anchor=anc, weight='bold')

    # The high/high cluster: four dots under one collective label near the top right.
    for name in HIGH_HIGH:
        px, py = P(*POS[name])
        s.circle(px, py, 5.5, ORANGE, '#ffffff')
    rx, _ = P(4.28, 3.35)
    _, ry = P(0, 3.35)
    s.text(rx, ry + 2, 'Manhattan Project, Apollo,', size=11, anchor='end', weight='bold')
    s.text(rx, ry + 17, 'Space Station, Manned Mars mission', size=11, anchor='end', weight='bold')

    s.save('ps-typology.svg', OUT)


if __name__ == '__main__':
    typology()
