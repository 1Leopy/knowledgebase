"""Draw the product life cycle diagram for planning-and-scheduling lesson 02, and check its phases.

    python3 scripts/diagrams/planning_gap_product.py      # run from the vault root

The product life cycle has four phases, in this order: introduction, growth, maturity, retirement.
Output: planning-and-scheduling/images/ps-product-life-cycle.svg.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, ACCENT, Svg  # noqa: E402

OUT = os.path.join('planning-and-scheduling', 'images')

PHASES = ['Introduction', 'Growth', 'Maturity', 'Retirement']


def check_phases():
    assert len(PHASES) == 4
    assert PHASES == ['Introduction', 'Growth', 'Maturity', 'Retirement']
    assert [PHASES.index(p) for p in PHASES] == [0, 1, 2, 3]
    print('product life cycle: 4 phases, in order: ' + ', '.join(PHASES))


def draw_product_life_cycle():
    s = Svg(700, 240, 'The product life cycle as a timeline of four phases in order: '
                      'introduction, growth, maturity and retirement')
    s.text(350, 36, 'Product life cycle', size=15, weight='bold')
    box_w, box_h, gap = 140, 56, 35
    x0, y = 20, 84
    xs = [x0 + i * (box_w + gap) for i in range(len(PHASES))]
    assert xs == sorted(xs) and len(xs) == 4
    for i, (phase, x) in enumerate(zip(PHASES, xs)):
        s.rect(x, y, box_w, box_h, '#dbeafe', stroke=INK, width=1.4)
        s.text(x + box_w / 2, y + 24, f'{i + 1}', size=12, color='#374151', weight='bold')
        s.text(x + box_w / 2, y + 42, phase, size=13, weight='bold')
        if i < len(PHASES) - 1:
            ay = y + box_h / 2
            s.line(x + box_w + 4, ay, x + box_w + gap - 8, ay, color=INK, width=2.2)
            s.line(x + box_w + gap - 16, ay - 6, x + box_w + gap - 6, ay, color=INK, width=2.2)
            s.line(x + box_w + gap - 16, ay + 6, x + box_w + gap - 6, ay, color=INK, width=2.2)
    ty = y + box_h + 34
    s.line(xs[0], ty, xs[-1] + box_w - 12, ty, color=ACCENT, width=2.4)
    s.line(xs[-1] + box_w - 22, ty - 6, xs[-1] + box_w - 10, ty, color=ACCENT, width=2.4)
    s.line(xs[-1] + box_w - 22, ty + 6, xs[-1] + box_w - 10, ty, color=ACCENT, width=2.4)
    s.text(350, ty + 28, 'a product moves through its life cycle from introduction to retirement', size=12)
    s.save('ps-product-life-cycle.svg', OUT)


if __name__ == '__main__':
    check_phases()
    draw_product_life_cycle()
