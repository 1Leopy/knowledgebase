"""Draw the pictures for the extra worked examples in the computer-graphics maths lessons.

    python3 scripts/diagrams/cg_more_examples.py      # run from the vault root

Each lesson with maths gets 3-5 worked examples. The pictures for the extra ones
live here, prefixed by the lesson topic (dda-, bresenham-, ...). Every picture runs the same
algorithm the lesson teaches (dda_points from computer_graphics.py, in exact
fractions) and asserts the lesson's table before drawing.
Output: computer-graphics/images/*.svg.
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import math  # noqa: E402
from svgkit import ACCENT, GRID, INK, PIX, PIX2, TRUE, Svg  # noqa: E402
from computer_graphics import (ORANGE, OUT, PixelGrid, bresenham, bresenham_trace, bresenham_with_p,  # noqa: E402
                               dda_points, half_up, outline, Axes)
from cg_vectors_curves import GREY, new_svg, sarrow, varrow  # noqa: E402


def fmt(v):
    """A fraction as the lesson writes it: up to 2 decimals, trailing zeros dropped."""
    if float(v) == 0:
        return '0'
    return f'{float(v):.2f}'.rstrip('0').rstrip('.')


def dda_picture(x1, y1, x2, y2, want_exact, want_pixels, name, cols, rows, cell=32):
    """A DDA worked example: the grid with exact points and lit pixels, and the table beside it."""
    pixels, exact = dda_points(x1, y1, x2, y2)
    got = [(fmt(x), fmt(y)) for x, y in exact]
    assert got == want_exact, got
    assert pixels == want_pixels, pixels
    dx, dy = x2 - x1, y2 - y1
    steps = max(abs(dx), abs(dy))
    gw, gh = cols * cell, rows * cell
    tx = 60 + gw + 40                       # the table starts right of the grid
    W = tx + 250
    H = max(gh + 90, 70 + 22 * (steps + 1) + 60)
    title = (f'DDA from ({x1}, {y1}) to ({x2}, {y2}): steps = {steps}, x increment {fmt(dx / steps)}, '
             f'y increment {fmt(dy / steps)}. Exact points ' + ', '.join(f'({a}, {b})' for a, b in got) +
             ' round to pixels ' + ', '.join(f'({a}, {b})' for a, b in pixels))
    s = Svg(W, H, title)
    g = PixelGrid(s, cols, rows, cell, left=50, top=20)
    g.draw()
    for x, y in pixels:
        g.pixel(x, y)
    g.true_line(x1, y1, x2, y2)
    for x, y in exact:
        s.circle(g.left + (float(x) + 0.5) * cell, g.top + (rows - float(y) - 0.5) * cell, 4, TRUE)
    # start and end markers
    s.text(g.px(x1), g.py(y1) + 4, 'start', 8, '#ffffff', weight='bold')
    # the table
    heads = ('i', 'exact x', 'exact y', 'pixel')
    xs = (tx, tx + 40, tx + 105, tx + 175)
    for h, x in zip(heads, xs):
        s.text(x, 40, h, 12, INK, 'start', 'bold')
    s.line(tx - 4, 46, tx + 240, 46, INK, 1)
    for i, ((ex, ey), (px, py)) in enumerate(zip(got, pixels)):
        y = 64 + 22 * i
        s.text(xs[0], y, i, 12, INK, 'start')
        s.text(xs[1], y, ex, 12, TRUE, 'start')
        s.text(xs[2], y, ey, 12, TRUE, 'start')
        s.text(xs[3], y, f'({px}, {py})', 12, PIX, 'start', 'bold')
    s.text(tx, 64 + 22 * (steps + 1) + 8, f'steps = max(|{dx}|, |{dy}|) = {steps}', 11, INK, 'start')
    s.text(tx, 64 + 22 * (steps + 1) + 26, f'x inc = {dx}/{steps} = {fmt(dx / steps)},  '
                                           f'y inc = {dy}/{steps} = {fmt(dy / steps)}', 11, ORANGE, 'start', 'bold')
    s.text(W / 2, H - 12, 'Red dots: the exact point at each step. Blue: that point rounded, the pixel DDA lights.', 11)
    s.save(name, OUT)


def dda_lesson_03():
    # Example 3: a steep line, so y gets the step of 1 and x creeps by 3/7
    dda_picture(2, 1, 5, 8,
                [('2', '1'), ('2.43', '2'), ('2.86', '3'), ('3.29', '4'), ('3.71', '5'), ('4.14', '6'),
                 ('4.57', '7'), ('5', '8')],
                [(2, 1), (2, 2), (3, 3), (3, 4), (4, 5), (4, 6), (5, 7), (5, 8)],
                'dda-2-1-to-5-8.svg', 7, 10, 28)
    # Example 4: a falling line, so the y increment is negative
    dda_picture(1, 5, 6, 2,
                [('1', '5'), ('2', '4.4'), ('3', '3.8'), ('4', '3.2'), ('5', '2.6'), ('6', '2')],
                [(1, 5), (2, 4), (3, 4), (4, 3), (5, 3), (6, 2)],
                'dda-1-5-to-6-2.svg', 8, 7, 32)
    # Example 5: drawn right to left, so both increments are negative
    dda_picture(8, 6, 2, 2,
                [('8', '6'), ('7', '5.33'), ('6', '4.67'), ('5', '4'), ('4', '3.33'), ('3', '2.67'), ('2', '2')],
                [(8, 6), (7, 5), (6, 5), (5, 4), (4, 3), (3, 3), (2, 2)],
                'dda-8-6-to-2-2.svg', 10, 8, 30)


def dda_stored(x1, y1, x2, y2, xinc, yinc):
    """DDA with the increments as the machine stored them (cut to 2 decimals), in exact fractions."""
    steps = max(abs(x2 - x1), abs(y2 - y1))
    x, y = Fraction(x1), Fraction(y1)
    pts = [(half_up(x), half_up(y))]
    for _ in range(steps):
        x, y = x + xinc, y + yinc
        pts.append((half_up(x), half_up(y)))
    return pts


def drift_end_picture(x1, y1, x2, y2, xinc, yinc, want_end, off, name, last=12):
    """The last `last` steps of a long line: correct pixels (Bresenham) against DDA with stored increments."""
    good = bresenham(x1, y1, x2, y2)
    bad = dda_stored(x1, y1, x2, y2, xinc, yinc)
    assert good[-1] == (x2, y2) and bad[-1] == want_end, (good[-1], bad[-1])
    tail = good[-last:] + bad[-last:]
    c0, c1 = min(p[0] for p in tail) - 1, max(p[0] for p in tail) + 1
    r0, r1 = min(p[1] for p in tail) - 1, max(p[1] for p in tail) + 1
    ncol, nrow, cell = c1 - c0 + 1, r1 - r0 + 1, 26
    side = 40 if abs(x2 - x1) < abs(y2 - y1) else 130   # room on the right for a vertical gap's label
    W, H = 110 + ncol * cell + side, 40 + nrow * cell + 100
    s = Svg(W, H, f'The last {last} steps of the line ({x1}, {y1}) to ({x2}, {y2}): the correct pixels end on '
                  f'({x2}, {y2}); DDA with the increments kept to 2 decimals ends at {want_end}, {off}')
    g = PixelGrid(s, ncol, nrow, cell, left=110, top=20)
    for i in range(ncol + 1):
        s.line(g.left + i * cell, g.top, g.left + i * cell, g.top + nrow * cell, GRID, 1)
    for j in range(nrow + 1):
        s.line(g.left, g.top + j * cell, g.left + ncol * cell, g.top + j * cell, GRID, 1)
    for i in range(0, ncol, 3):
        s.text(g.px(i), g.top + nrow * cell + 16, str(c0 + i), 9)
    for j in range(0, nrow, 2):
        s.text(g.left - 8, g.py(j) + 4, str(r0 + j), 9, anchor='end')
    for pts, col in ((good[-last:], PIX), (bad[-last:], ORANGE)):
        for x, y in pts:
            g.pixel(x - c0, y - r0, col)
    # the true line across the window, along the long axis
    dx, dy = x2 - x1, y2 - y1
    if abs(dx) >= abs(dy):
        at = lambda x: (x - c0, y1 + Fraction(dy, dx) * (x - x1) - r0)
        a, b = at(c0 - Fraction(1, 2)), at(c1 + Fraction(1, 2))
    else:
        at = lambda y: (x1 + Fraction(dx, dy) * (y - y1) - c0, y - r0)
        a, b = at(r0 - Fraction(1, 2)), at(r1 + Fraction(1, 2))
    g.true_line(float(a[0]), float(a[1]), float(b[0]), float(b[1]))
    # the line DDA really follows: start + k * stored increments, across the same window
    steps = max(abs(dx), abs(dy))
    if abs(dx) >= abs(dy):
        k_at = lambda x: (x - x1) / xinc
        ka, kb = k_at(c0 - Fraction(1, 2)), k_at(c1 + Fraction(1, 2))
    else:
        k_at = lambda y: (y - y1) / yinc
        ka, kb = k_at(r0 - Fraction(1, 2)), k_at(r1 + Fraction(1, 2))
    walk = lambda k: (x1 + k * xinc - c0, y1 + k * yinc - r0)
    (ax, ay), (bx, by) = walk(ka), walk(kb)
    DDA_LINE = '#b45309'
    s.line(g.px(float(ax)), g.py(float(ay)), g.px(float(bx)), g.py(float(by)), DDA_LINE, 2)
    # the gap at the last step: true end to where DDA's line has got to
    ex, ey = walk(steps)
    tx, ty = x2 - c0, y2 - r0
    assert (half_up(ex + c0), half_up(ey + r0)) == want_end
    s.line(g.px(tx), g.py(ty), g.px(float(ex)), g.py(float(ey)), INK, 2, dash='3 3')
    s.circle(g.px(tx), g.py(ty), 3.5, TRUE)
    s.circle(g.px(float(ex)), g.py(float(ey)), 3.5, DDA_LINE)
    ddx, ddy = want_end[0] - x2, want_end[1] - y2
    gap = (f'error Δx = {ddx}' if ddx else f'error Δy = {ddy}').replace('-', '−')
    mx, my = (g.px(tx) + g.px(float(ex))) / 2, (g.py(ty) + g.py(float(ey))) / 2
    if ddx:   # horizontal gap: label above it
        lx, ly_, anchor = mx, my - 10, 'middle'
    else:     # vertical gap: label just outside the grid, on the right, with a pointer
        lx, ly_, anchor = g.left + ncol * cell + 8, my + 4, 'start'
        s.line(g.px(tx) + 4, my, lx - 2, my, INK, 1)
    tw = 7 * len(gap)
    bx0 = lx - tw / 2 if anchor == 'middle' else lx
    s.rect(bx0 - 3, ly_ - 12, tw + 6, 16, 'white', opacity=0.9)
    s.text(lx, ly_, gap, 12, INK, anchor=anchor, weight='bold')
    ly = g.top + nrow * cell + 38
    s.rect(20, ly - 11, 14, 14, PIX)
    s.text(40, ly, f'correct: ends on ({x2}, {y2})', 11, anchor='start')
    s.rect(20, ly + 9, 14, 14, ORANGE)
    s.text(40, ly + 20, f'DDA, 2 decimals: ends at {want_end}, {off}', 11, anchor='start', weight='bold')
    s.line(18, ly + 36, 36, ly + 36, DDA_LINE, 2)
    s.text(40, ly + 40, "dark orange line: the line DDA really follows; dotted: the gap at the end", 11,
           anchor='start')
    s.save(name, OUT)


def decimals_chart():
    """Error across an HD screen (1,920 steps) for 4/7 kept to 2, 3 and 4 decimals."""
    kept = {2: Fraction(57, 100), 3: Fraction(571, 1000), 4: Fraction(5714, 10000)}
    err = {d: 1920 * (Fraction(4, 7) - v) for d, v in kept.items()}
    assert [round(float(e), 2) for e in err.values()] == [2.74, 0.82, 0.05]
    s = Svg(560, 330, 'Error after 1,920 steps when 4/7 is kept as 0.57, 0.571 and 0.5714: 2.74, 0.82 and 0.05 '
                      'pixels. Only 4 decimals stays under half a pixel')
    ox, oy, H, bw = 80, 260, 200, 90
    Y = lambda e: oy - e / 3 * H
    for e in range(4):
        s.line(ox, Y(e), 520, Y(e), '#eef2f6', 1)
        s.text(ox - 8, Y(e) + 4, str(e), 10, anchor='end')
    s.line(ox, oy, 520, oy, INK, 1.2)
    s.line(ox, Y(0.5), 520, Y(0.5), ORANGE, 1.5, '6 4')
    s.text(516, Y(0.5) - 6, 'half a pixel', 10, ORANGE, 'end', 'bold')
    for i, (d, e) in enumerate(err.items()):
        x = ox + 30 + i * 140
        ok = e < Fraction(1, 2)
        s.rect(x, Y(float(e)), bw, oy - Y(float(e)), PIX if ok else ORANGE)
        s.text(x + bw / 2, Y(float(e)) - 8, f'{float(e):.2f}', 12, INK, weight='bold')
        s.text(x + bw / 2, oy + 18, f'{float(kept[d])} ({d} decimals)', 11)
        s.text(x + bw / 2, oy + 34, 'fine' if ok else 'drifts', 11, PIX if ok else ORANGE, weight='bold')
    s.text(280, 22, 'Error across an HD screen (1,920 steps), y increment 4/7', 12, weight='bold')
    s.save('dda-decimals-needed.svg', OUT)


def drift_lesson_04():
    # Example 2: 2/3 rounded UP to 0.67, so the line climbs too fast and ends above
    drift_end_picture(0, 0, 600, 400, 1, Fraction(67, 100), (600, 402), '2 rows too high', 'dda-drift-0-0-to-600-400.svg')
    # Example 3: a falling line, -5/9 kept as -0.56, so it falls too fast and ends below
    drift_end_picture(0, 1000, 900, 500, 1, Fraction(-56, 100), (900, 496), '4 rows too low',
                      'dda-drift-0-1000-to-900-500.svg')
    # Example 4: a steep line, x increment 3/7 kept as 0.43, so it drifts sideways
    drift_end_picture(0, 0, 1500, 3500, Fraction(43, 100), 1, (1505, 3500), '5 columns too far right',
                      'dda-drift-0-0-to-1500-3500.svg')
    # Example 5: how many decimals does 4/7 need across an HD screen?
    decimals_chart()


def bresenham_lesson_05():
    # Example 3: p lands on exactly 0, a tie, and the upper pixel is taken
    bresenham_with_p(0, 0, 6, 3, 8, 5, 34, 'bresenham-0-0-to-6-3.svg',
                     'Bresenham from (0,0) to (6,3): p = 0, −6, 0, −6, 0, −6. Each p of 0 is an exact tie, the true '
                     'line passes halfway between the two candidates, and Bresenham takes the upper one',
                     [(0, 0), (1, 1), (2, 1), (3, 2), (4, 2), (5, 3), (6, 3)], [0, -6, 0, -6, 0, -6])
    # Example 4: a very flat line, y stays for long runs
    bresenham_with_p(3, 2, 12, 4, 11, 4, 32, 'bresenham-3-2-to-12-4.svg',
                     'Bresenham for the flat line (3,2) to (12,4): p = −5, −1, 3, −11, −7, −3, 1, −13, −9. y goes up '
                     'only twice, after the two positive p values',
                     [(3, 2), (4, 2), (5, 2), (6, 3), (7, 3), (8, 3), (9, 3), (10, 4), (11, 4), (12, 4)],
                     [-5, -1, 3, -11, -7, -3, 1, -13, -9], offset=(2, 1))
    # Example 5: nearly diagonal, y goes up every step but one
    bresenham_with_p(1, 2, 9, 9, 10, 9, 30, 'bresenham-1-2-to-9-9.svg',
                     'Bresenham for the nearly diagonal line (1,2) to (9,9): p = 6, 4, 2, 0, −2, 12, 10, 8. y goes up '
                     'at every step except x = 6, after the only negative p',
                     [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 6), (7, 7), (8, 8), (9, 9)],
                     [6, 4, 2, 0, -2, 12, 10, 8], offset=(0, 1))


def bresenham_lesson_06():
    # Example 3: steep and going down, sy = -1
    bresenham_with_p(3, 9, 5, 2, 5, 9, 30, 'bresenham-3-9-to-5-2.svg',
                     'Bresenham for the steep line going down, (3,9) to (5,2): p = −3, 1, −9, −5, −1, 3, −7. y goes '
                     'down one row each step, and x moves right only twice, after the two positive p values',
                     [(3, 9), (3, 8), (4, 7), (4, 6), (4, 5), (4, 4), (5, 3), (5, 2)],
                     [-3, 1, -9, -5, -1, 3, -7], offset=(2, 1))
    # Example 4: nearly vertical, x moves once, halfway up
    bresenham_with_p(4, 0, 5, 9, 4, 10, 28, 'bresenham-4-0-to-5-9.svg',
                     'Bresenham for the nearly vertical line (4,0) to (5,9): p = −7, −5, −3, −1, 1, −15, −13, −11, −9. '
                     'x moves right only once, at row 5, where the true line crosses x = 4.5',
                     [(4, 0), (4, 1), (4, 2), (4, 3), (4, 4), (5, 5), (5, 6), (5, 7), (5, 8), (5, 9)],
                     [-7, -5, -3, -1, 1, -15, -13, -11, -9], offset=(3, 0))
    # Example 5: nearly diagonal, going down and left, sx = sy = -1
    bresenham_with_p(8, 9, 2, 2, 9, 10, 30, 'bresenham-8-9-to-2-2.svg',
                     'Bresenham for the line going down and left, (8,9) to (2,2): p = 5, 3, 1, −1, 11, 9, 7. x moves '
                     'left at every row except row 5, after the only negative p',
                     [(8, 9), (7, 8), (6, 7), (5, 6), (5, 5), (4, 4), (3, 3), (2, 2)],
                     [5, 3, 1, -1, 11, 9, 7], offset=(1, 1))


def minus(v):
    """A number as the lesson writes it: a real minus sign, halves as .5."""
    t = str(v) if float(v) == int(v) else f'{float(v):.1f}'
    return t.replace('-', '−')


def midpoint_with_f(x0, y0, x1, y1, want_pts, want_f, name, cols, rows, cell, offset=(0, 0)):
    """The midpoint algorithm for a gentle line, with F(M) worked out at every midpoint.
    Asserts F(M) at each step and that d = 2F(M) is Bresenham's p at every step."""
    dx, dy = x1 - x0, y1 - y0
    c = dx * y0 - dy * x0                       # dx * b, with b = y0 - m x0
    F = lambda x, y: dy * x - dx * y + c
    pts, ps, moved = bresenham_trace(x0, y0, x1, y1)
    mids = [(x + 1, y + Fraction(1, 2)) for x, y in pts[:-1]]
    fs = [F(*m) for m in mids]
    assert pts == want_pts, pts
    assert fs == want_f, fs
    assert [2 * f for f in fs] == ps, (fs, ps)  # d = 2F(M) is exactly Bresenham's p
    ox, oy = offset
    left = 60
    s = Svg(left + cols * cell + 30, 15 + rows * cell + 80,
            f'The midpoint algorithm from ({x0},{y0}) to ({x1},{y1}). Green dots: the midpoint M between the two '
            'candidates at each step. F(M) = ' + ', '.join(minus(f) for f in fs) +
            '. Negative: the line passes below M, so the lower pixel. Zero or more: the upper pixel')
    g = PixelGrid(s, cols, rows, cell, left=left, top=15)
    g.draw()
    for i, (x, y) in enumerate(pts):
        g.pixel(x - ox, y - oy)
        if i > 0 and moved[i - 1]:
            outline(g, x - ox, y - oy)
    g.true_line(x0 - ox, y0 - oy, x1 - ox, y1 - oy)
    for (mx, my), f in zip(mids, fs):
        s.circle(g.px(mx - ox), g.py(float(my) - oy), 4.5, ACCENT)
    yy = g.top + rows * cell + 36
    s.text(left - 8, yy, 'F(M)', 11, INK, 'end', 'bold')
    for (mx, _), f in zip(mids, fs):
        s.text(g.px(mx - ox), yy, minus(f), 11, ORANGE if f >= 0 else INK, weight='bold')
    s.text(s.w / 2, s.h - 10, 'Orange outline: F(M) ≥ 0, so y moved up. Green: the midpoints tested.', 11)
    s.save(name, OUT)


def polygon_picture(n, xc, yc, r, theta0, want, name, size, cell, title):
    """A regular n-gon: vertices on a circle, rounded, joined by Bresenham lines (asserted)."""
    verts = [(half_up(xc + r * math.cos(math.radians(theta0 + i * 360 / n))),
              half_up(yc + r * math.sin(math.radians(theta0 + i * 360 / n)))) for i in range(n)]
    assert verts == want, verts
    s = Svg(60 + size * cell + 20, 15 + size * cell + 50, title)
    g = PixelGrid(s, size, size, cell, left=40, top=15)
    g.draw(label_every=2)
    lit = set()
    for i in range(n):
        lit |= set(bresenham(*verts[i], *verts[(i + 1) % n]))
    for x, y in lit:
        g.pixel(x, y)
    for x, y in verts:
        outline(g, x, y)
    s.circle(g.px(xc), g.py(yc), 4, ACCENT)
    s.text(s.w / 2, s.h - 10, f'Orange: the {n} rounded vertices. Green: the centre. Blue: one Bresenham line per side.', 11)
    s.save(name, OUT)


def dashed_sloped(x0, y0, x1, y1, on, off, want_kept, name, cols, rows, cell):
    """A dashed line that isn't horizontal: count Bresenham's pixels along the line, not x."""
    pts = bresenham(x0, y0, x1, y1)
    kept = [p for k, p in enumerate(pts) if k % (on + off) < on]
    assert kept == want_kept, kept
    s = Svg(45 + cols * cell + 30, 15 + rows * cell + 55,
            f'A dashed line from ({x0},{y0}) to ({x1},{y1}) with on = {on}, off = {off}. Each of Bresenham’s '
            f'{len(pts)} pixels is numbered k mod {on + off}; positions below {on} are drawn, the rest are skipped')
    g = PixelGrid(s, cols, rows, cell, left=45, top=15)
    g.draw()
    for k, (x, y) in enumerate(pts):
        drawn = (x, y) in kept
        if drawn:
            g.pixel(x, y)
        else:
            outline(g, x, y, GRID)
        s.text(g.px(x), g.py(y) + 4, str(k % (on + off)), 11, '#ffffff' if drawn else INK, weight='bold')
    s.text(s.w / 2, s.h - 10, f'Blue: drawn (k mod {on + off} < {on}). Grey outline: skipped. The number is k mod {on + off}.', 11)
    s.save(name, OUT)


def midpoint_lesson_07():
    # Example 1: the midpoint test worked with F(M) itself, on a line that doesn't start at the origin
    midpoint_with_f(2, 1, 9, 4, [(2, 1), (3, 1), (4, 2), (5, 2), (6, 3), (7, 3), (8, 4), (9, 4)],
                    [Fraction(-1, 2), Fraction(5, 2), Fraction(-3, 2), Fraction(3, 2), Fraction(-5, 2),
                     Fraction(1, 2), Fraction(-7, 2)],
                    'midpoint-2-1-to-9-4.svg', 10, 6, 34)
    # Example 2: a regular pentagon pointing up (theta0 = 90 degrees)
    polygon_picture(5, 10, 10, 8, 90, [(10, 18), (2, 12), (5, 4), (15, 4), (18, 12)], 'pentagon-from-lines.svg',
                    21, 16, 'A regular pentagon centred at (10, 10) with radius 8 and the first vertex straight up: '
                            'five vertices 72 degrees apart, rounded to (10,18), (2,12), (5,4), (15,4), (18,12), '
                            'joined by five Bresenham lines')
    # Example 3: dashes along a sloped line follow the pixels, not x
    dashed_sloped(0, 0, 11, 4, 3, 2, [(0, 0), (1, 0), (2, 1), (5, 2), (6, 2), (7, 3), (10, 4), (11, 4)],
                  'dashed-sloped-0-0-to-11-4.svg', 12, 5, 34)


def shade(cv):
    """A pixel's fill for coverage cv (0 to 1): the ink colour at that strength."""
    return INK if cv >= 1 else f'rgba(31,41,51,{float(cv):.3f})'


def edge_area(a, b, px, py, n=2400):
    """Exact-enough area of pixel (px, py) lying below the edge y = a x + b (midpoint rule, fine steps)."""
    return sum(min(max(a * (px + (i + 0.5) / n) + b - py, 0), 1) for i in range(n)) / n


def area_sampling_edge():
    """Example 1: shape below y = x/4 + 1/4 over pixels x = 0..2 of row 0. Each piece is a trapezoid:
    area = (left height + right height) / 2 x width."""
    a, b = Fraction(1, 4), Fraction(1, 4)
    h = [a * x + b for x in range(4)]                       # edge height at x = 0, 1, 2, 3
    assert h == [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]
    cov = [(h[x] + h[x + 1]) / 2 for x in range(3)]
    assert cov == [Fraction(3, 8), Fraction(5, 8), Fraction(7, 8)]
    assert all(abs(edge_area(float(a), float(b), x, 0) - float(cov[x])) < 1e-6 for x in range(3))
    levels = [half_up(255 * c) for c in cov]
    assert levels == [96, 159, 223], levels
    c = 120
    s = Svg(2 * (3 * c) + 140, 240, 'Area sampling: the shape below the edge y = x/4 + 1/4 covers 3/8, 5/8 and 7/8 '
                                    'of three pixels. Each piece is a trapezoid; its area is the average of its two '
                                    'side heights. On the right, each pixel shaded by its coverage: 96, 159, 223 out of 255')
    ox, oy = 40, 170
    for x in range(3):
        s.rect(ox + x * c, oy - c, c, c, '#ffffff', GRID, 1.5)
        s.path(f'M{ox + x * c},{oy} L{ox + x * c},{oy - float(h[x]) * c} L{ox + (x + 1) * c},{oy - float(h[x + 1]) * c} '
               f'L{ox + (x + 1) * c},{oy} Z', PIX, 1, fill='rgba(59,130,246,0.35)')
        s.text(ox + (x + 0.5) * c, oy + 22, f'({x}, 0)', 11)
        s.text(ox + (x + 0.5) * c, oy - 12, f'{cov[x].numerator}/{cov[x].denominator}', 14, INK, weight='bold')
    s.line(ox, oy - float(h[0]) * c, ox + 3 * c, oy - float(h[3]) * c, TRUE, 2.5)
    for x in range(4):
        s.circle(ox + x * c, oy - float(h[x]) * c, 4, TRUE)
        s.text(ox + x * c + (10 if x < 3 else -10), oy - float(h[x]) * c - 8, fmt(h[x]), 11, TRUE,
               'start' if x < 3 else 'end', 'bold')
    s.text(ox + 1.5 * c, 22, 'Coverage = (left + right height) ÷ 2', 12, weight='bold')
    rx = ox + 3 * c + 60
    for x in range(3):
        s.rect(rx + x * 60, oy - 90, 60, 60, shade(cov[x]), GRID, 1.5)
        s.text(rx + x * 60 + 30, oy - 55, str(levels[x]), 13, '#ffffff' if cov[x] > 0.5 else INK, weight='bold')
    s.text(rx + 90, oy - 110, 'Shade = coverage × 255', 12, weight='bold')
    s.text(s.w / 2, 225, 'Red: the edge, with its height at each pixel boundary. Blue: the part of each pixel inside the shape.', 11)
    s.save('area-sampling-edge-x4-1-4.svg', OUT)


def supersampling_9():
    """Example 2: 9 samples per pixel (3 x 3 at 1/6, 1/2, 5/6) under the edge y = x/2 + 1/5,
    compared with the exact area. A sample counts when it is strictly below the edge (no ties here)."""
    a, b = Fraction(1, 2), Fraction(1, 5)
    offs = (Fraction(1, 6), Fraction(1, 2), Fraction(5, 6))
    for px in range(3):
        for py in range(2):
            for i in offs:
                for j in offs:
                    assert py + j != a * (px + i) + b    # no sample sits exactly on the edge
    counts = {(px, py): sum(py + j < a * (px + i) + b for i in offs for j in offs) for px in range(3) for py in range(2)}
    assert counts == {(0, 0): 4, (1, 0): 8, (2, 0): 9, (0, 1): 0, (1, 1): 0, (2, 1): 4}, counts
    exact = {k: round(edge_area(0.5, 0.2, *k), 2) for k in counts}
    assert exact == {(0, 0): 0.45, (1, 0): 0.91, (2, 0): 1.0, (0, 1): 0.0, (1, 1): 0.04, (2, 1): 0.45}, exact
    c = 96
    s = Svg(2 * (3 * c) + 120, 330, 'Supersampling with 9 samples per pixel under the edge y = x/2 + 1/5. Left: the '
                                    'samples, blue where inside. Right: each pixel shaded by count/9, with the exact '
                                    'area beside it. Pixel (1,1) has a sliver of 0.04 that no sample hits')
    for k, title in enumerate(('9 samples per pixel', 'count/9 (exact area)')):
        ox, oy = 30 + k * (3 * c + 60), 240
        for (px, py), n in counts.items():
            s.rect(ox + px * c, oy - (py + 1) * c, c, c, '#ffffff' if k == 0 else shade(Fraction(n, 9)), GRID, 1)
            if k == 0:
                for i in offs:
                    for j in offs:
                        hit = py + j < a * (px + i) + b
                        s.circle(ox + float(px + i) * c, oy - float(py + j) * c, 5, PIX if hit else '#ffffff', INK)
            else:
                col = '#ffffff' if n >= 5 else INK
                s.text(ox + (px + 0.5) * c, oy - (py + 0.5) * c, f'{n}/9', 14, col, weight='bold')
                s.text(ox + (px + 0.5) * c, oy - (py + 0.5) * c + 18, f'({exact[(px, py)]:g})', 11, col)
        if k == 0:
            s.line(ox, oy - 0.2 * c, ox + 3 * c, oy - 1.7 * c, TRUE, 2.2)
        s.text(ox + 1.5 * c, 30, title, 12, weight='bold')
    s.text(s.w / 2, 280, 'Blue dots: samples below the red edge (inside the shape).', 11)
    s.text(s.w / 2, 300, 'Counts are close to the exact areas, but a sliver thinner than the sample spacing can be missed.', 11)
    s.save('supersampling-9-samples.svg', OUT)


def wu_line(x0, y0, x1, y1):
    """Wu's split for a gentle line: in each column the exact y sits between two pixel rows;
    the lower pixel gets 1 - frac(y), the upper gets frac(y)."""
    m = Fraction(y1 - y0, x1 - x0)
    out = []
    for x in range(x0, x1 + 1):
        y = y0 + m * (x - x0)
        low = math.floor(y)
        f = y - low
        out.append((x, y, [(low, 1 - f)] + ([(low + 1, f)] if f else [])))
    return out


def wu_picture():
    """Example 3: Wu's line from (0, 0) to (5, 2)."""
    cols = wu_line(0, 0, 5, 2)
    table = [(x, y, [(r, int(w * 100)) for r, w in parts]) for x, y, parts in cols]
    assert table == [(0, 0, [(0, 100)]), (1, Fraction(2, 5), [(0, 60), (1, 40)]),
                     (2, Fraction(4, 5), [(0, 20), (1, 80)]), (3, Fraction(6, 5), [(1, 80), (2, 20)]),
                     (4, Fraction(8, 5), [(1, 40), (2, 60)]), (5, 2, [(2, 100)])], table
    assert all(sum(w for _, w in parts) == 1 for _, _, parts in cols)   # every column adds to 100%
    cell = 56
    s = Svg(60 + 6 * cell + 30, 15 + 3 * cell + 70,
            'Wu’s line from (0,0) to (5,2): in each column the exact y lies between two pixels, and they share the '
            'intensity by closeness. Column 1: y = 0.4, so 60% to (1,0) and 40% to (1,1). Every column adds to 100%')
    g = PixelGrid(s, 6, 3, cell, left=50, top=15)
    g.draw()
    for x, y, parts in cols:
        for r, w in parts:
            g.pixel(x, r, shade(w))
            above = r > y                       # the upper pixel: the line passes below its centre
            s.text(g.px(x), g.py(r) + (-12 if above else 21), f'{int(w * 100)}%', 12, '#ffffff' if w > 0.5 else INK, weight='bold')
        s.circle(g.px(x), g.top + (g.rows - float(y) - 0.5) * cell, 4, TRUE)
    g.true_line(0, 0, 5, 2)
    s.text(s.w / 2, s.h - 30, 'Red: the exact line, a dot at each column’s exact y.', 11)
    s.text(s.w / 2, s.h - 10, 'Each pair of pixels splits 100% by how close the line passes to each.', 11)
    s.save('wu-0-0-to-5-2.svg', OUT)


def antialiasing_lesson_08():
    area_sampling_edge()
    supersampling_9()
    wu_picture()


def midpoint_circle_trace(r):
    """The midpoint circle loop exactly as lesson 09 states it, keeping every step:
    [(x, y, p)] where p is the decision value at that pixel (it picks the next one).
    The last step may land past the diagonal (x > y); it is kept so the lesson can show it."""
    x, y, p = 0, r, 1 - r
    out = [(x, y, p)]
    while x < y:
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1
        out.append((x, y, p))
    return out


def bresenham_circle_trace(r):
    """Bresenham's circle loop as lesson 09 states it: d0 = 3 - 2r, updates use the pixel just plotted."""
    x, y, d = 0, r, 3 - 2 * r
    out = [(x, y, d)]
    while x < y:
        if d < 0:
            d += 4 * x + 6
        else:
            d += 4 * (x - y) + 10
            y -= 1
        x += 1
        out.append((x, y, d))
    return out


def circle_arc(s, g, xc, yc, r, a0=0, a1=360):
    """The true circle (or an arc of it, angles in degrees) in red, as a fine polyline."""
    n = max(8, int((a1 - a0) / 2))
    pts = [(xc + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
            yc + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    d = 'M ' + ' L '.join(f'{g.px(x):.1f} {g.py(y):.1f}' for x, y in pts)
    s.path(d, TRUE, 1.5)


def circle_octant_picture(r, trace, label, want, name, cell, title, footer):
    """One octant with its decision value under each column. Orange outline: y dropped (SE).
    A last pixel past the diagonal is drawn as a grey outline: it is a mirror, not a new pixel."""
    pts = [(x, y) for x, y, _ in trace]
    vals = [v for *_, v in trace]
    assert list(zip(pts, vals)) == want, list(zip(pts, vals))
    # the octant really is the circle: every pixel is within half a pixel of it
    assert all(abs(math.hypot(x, y) - r) < 0.5 for x, y in pts), pts
    n = r + 2
    left = 60
    s = Svg(left + n * cell + 30, 15 + n * cell + 80, title)
    g = PixelGrid(s, n, n, cell, left=left, top=15)
    g.draw()
    s.line(g.px(0), g.py(0), g.px(n - 1), g.py(n - 1), GRID, 1.5, '5 4')     # the 45 degree line x = y
    for i, (x, y) in enumerate(pts):
        if x > y:
            outline(g, x, y, GRID)
            continue
        g.pixel(x, y)
        if i > 0 and y < pts[i - 1][1]:
            outline(g, x, y)
    circle_arc(s, g, 0, 0, r, 0, 90)
    yy = g.top + n * cell + 36
    s.text(left - 8, yy, label, 11, INK, 'end', 'bold')
    for (x, y), v in zip(pts, vals):
        if x <= y:
            s.text(g.px(x), yy, minus(v), 11, ORANGE if v >= 0 else INK, weight='bold')
    s.text(s.w / 2, s.h - 10, footer, 11)
    s.save(name, OUT)


def circle_off_centre():
    """Example 4: midpoint circle r = 6 about (8, 7). Octant at the origin, then shifted by the centre."""
    xc, yc, r = 8, 7, 6
    trace = midpoint_circle_trace(r)
    assert trace == [(0, 6, -5), (1, 6, -2), (2, 6, 3), (3, 5, 0), (4, 4, 1)], trace
    octant = [(x, y) for x, y, _ in trace]
    mirrors = lambda x, y: [(xc + x, yc + y), (xc - x, yc + y), (xc + x, yc - y), (xc - x, yc - y),
                            (xc + y, yc + x), (xc - y, yc + x), (xc + y, yc - x), (xc - y, yc - x)]
    eight = mirrors(3, 5)
    assert eight == [(11, 12), (5, 12), (11, 2), (5, 2), (13, 10), (3, 10), (13, 4), (3, 4)], eight
    full = {p for x, y in octant for p in mirrors(x, y)}
    assert len(full) == 32, len(full)
    assert all(abs(math.hypot(x - xc, y - yc) - r) < 0.5 for x, y in full)
    cols, rows, cell = 17, 15, 26
    s = Svg(45 + cols * cell + 30, 15 + rows * cell + 75,
            'Midpoint circle of radius 6 centred at (8, 7): 32 pixels. Dark: the octant (0,6) (1,6) (2,6) (3,5) (4,4) '
            'moved to the centre. Orange: the eight copies of (3, 5): (11,12) (5,12) (11,2) (5,2) (13,10) (3,10) '
            '(13,4) (3,4)')
    g = PixelGrid(s, cols, rows, cell, left=45, top=15)
    g.draw(label_every=2)
    for x, y in full:
        g.pixel(x, y, PIX2)
    for x, y in octant:
        g.pixel(xc + x, yc + y, PIX)
    for x, y in eight:
        outline(g, x, y)
    circle_arc(s, g, xc, yc, r)
    s.circle(g.px(xc), g.py(yc), 4, ACCENT)
    s.text(s.w / 2, s.h - 30, 'Dark: the computed octant, shifted by the centre. Light: its mirrors. Green: the centre (8, 7).', 11)
    s.text(s.w / 2, s.h - 10, 'Orange outline: the eight pixels that come from the one octant point (3, 5).', 11)
    s.save('midpoint-circle-r6-centre-8-7.svg', OUT)


def circle_lesson_09():
    # Example 3: Bresenham's circle, r = 7, every d worked
    circle_octant_picture(7, bresenham_circle_trace(7), 'd',
                          [((0, 7), -11), ((1, 7), -5), ((2, 7), 5), ((3, 6), -5), ((4, 6), 13), ((5, 5), 15)],
                          'bresenham-circle-r7.svg', 34,
                          'Bresenham circle, radius 7: the octant (0,7) (1,7) (2,7) (3,6) (4,6) (5,5). Under each pixel '
                          'its d: −11, −5, 5, −5, 13, 15. Negative: stay on the row (E). Zero or more: drop a row (SE)',
                          'Orange: y dropped (d ≥ 0). Dashed: the 45° line.')
    # the two algorithms agree on this circle
    assert [p[:2] for p in bresenham_circle_trace(7)] == [p[:2] for p in midpoint_circle_trace(7)]
    # Example 4: off-centre circle
    circle_off_centre()
    # Example 5: r = 9, two ties (p = 0) and a last step that lands past the diagonal
    circle_octant_picture(9, midpoint_circle_trace(9), 'p',
                          [((0, 9), -8), ((1, 9), -5), ((2, 9), 0), ((3, 8), -9), ((4, 8), 0), ((5, 7), -3),
                           ((6, 7), 10), ((7, 6), 13)],
                          'midpoint-circle-r9.svg', 32,
                          'Midpoint circle, radius 9: the octant (0,9) (1,9) (2,9) (3,8) (4,8) (5,7) (6,7). p = 0 at (2,9) '
                          'and (4,8) counts as zero or more, so y drops. The last step lands on (7,6), past the 45° line: '
                          'it is (6,7) swapped, already a mirror',
                          'Orange: y dropped (p ≥ 0, ties too). Grey: (7, 6), past the 45° line.')


# ---------- lesson 10: polygon filling ----------

def scanline_fill(poly):
    """Scan-line fill exactly as lesson 10 states it: horizontal edges ignored, each edge kept
    for ymin <= y < ymax (lower end in, upper end out), crossings sorted and paired,
    pixels ceil(left) .. floor(right). Returns {y: (crossings, [(lo, hi), ...])}."""
    edges = []
    for (xa, ya), (xb, yb) in zip(poly, poly[1:] + poly[:1]):
        if ya == yb:
            continue
        (x0, y0), (x1, y1) = sorted([(xa, ya), (xb, yb)], key=lambda p: p[1])
        edges.append((y0, Fraction(x0), y1, Fraction(x1 - x0, y1 - y0)))
    ys = [y for _, y in poly]
    rows = {}
    for y in range(min(ys), max(ys) + 1):
        xs = sorted(xb + (y - y0) * inv for y0, xb, y1, inv in edges if y0 <= y < y1)
        assert len(xs) % 2 == 0, (y, xs)
        spans = [(math.ceil(a), math.floor(b)) for a, b in zip(xs[::2], xs[1::2])]
        rows[y] = (xs, [sp for sp in spans if sp[0] <= sp[1]])
    return rows


def inside_or_on(poly, x, y):
    """Point in polygon (even-odd ray cast), counting points on an edge as inside."""
    n, ins = len(poly), False
    for i in range(n):
        (xa, ya), (xb, yb) = poly[i], poly[(i + 1) % n]
        cross = (xb - xa) * (y - ya) - (yb - ya) * (x - xa)
        if cross == 0 and min(xa, xb) <= x <= max(xa, xb) and min(ya, yb) <= y <= max(ya, yb):
            return True
        if (ya > y) != (yb > y) and x < xa + Fraction(y - ya) * (xb - xa) / (yb - ya):
            ins = not ins
    return ins


def poly_outline(s, g, poly, color=TRUE, width=2.2):
    s.path('M ' + ' L '.join(f'{g.px(x):.1f} {g.py(y):.1f}' for x, y in poly) + ' Z', color, width)


def scanline_edge_table():
    """Example 2: the whole triangle A(2,1) B(10,3) C(4,9) with an edge table."""
    poly = [(2, 1), (10, 3), (4, 9)]
    rows = scanline_fill(poly)
    want = {1: [(2, 2)], 2: [(3, 6)], 3: [(3, 10)], 4: [(3, 9)], 5: [(3, 8)], 6: [(4, 7)], 7: [(4, 6)],
            8: [(4, 5)], 9: []}
    assert {y: sp for y, (_, sp) in rows.items()} == want, rows
    want_x = {1: [2, 2], 2: [Fraction(9, 4), 6], 3: [Fraction(5, 2), 10], 4: [Fraction(11, 4), 9], 5: [3, 8],
              6: [Fraction(13, 4), 7], 7: [Fraction(7, 2), 6], 8: [Fraction(15, 4), 5], 9: []}
    assert {y: xs for y, (xs, _) in rows.items()} == want_x, rows
    filled = [(x, y) for y, (_, sp) in rows.items() for lo, hi in sp for x in range(lo, hi + 1)]
    assert len(filled) == 35, len(filled)
    assert all(inside_or_on(poly, x, y) for x, y in filled)
    cols, nrows, cell = 13, 11, 30
    s = Svg(45 + cols * cell + 150, 15 + nrows * cell + 75,
            'Scan-line fill of the triangle A(2,1), B(10,3), C(4,9) with an edge table: 35 pixels. Each row lists '
            'its two crossings. At y = 3 edge AB leaves and edge BC joins; row 9 is the top vertex, left out')
    g = PixelGrid(s, cols, nrows, cell, left=45, top=15)
    g.draw()
    for x, y in filled:
        g.pixel(x, y, PIX if y != 3 else PIX2)
    poly_outline(s, g, poly)
    for y, (xs, _) in rows.items():
        for xx in xs:
            s.circle(g.px(float(xx)), g.py(y), 4, ORANGE)
        if xs:
            s.text(g.left + cols * cell + 10, g.py(y) + 4, ',  '.join(fmt(v) for v in xs), 11, ORANGE, 'start', 'bold')
    s.text(g.left + cols * cell + 10, g.py(9) + 4, 'none (top)', 11, INK, 'start')
    for (x, y), name in zip(poly, 'ABC'):
        s.text(g.px(x) + (12 if name == 'B' else -12), g.py(y) - 8, name, 13, TRUE, 'middle', 'bold')
    s.text(s.w / 2, s.h - 30, 'Orange dots and numbers: where each scan line crosses the edges. Light row y = 3: AB swapped for BC.', 11)
    s.text(s.w / 2, s.h - 10, 'Fill from the crossing rounded up to the crossing rounded down.', 11)
    s.save('scanline-edge-table-triangle.svg', OUT)


def scanline_notch():
    """Example 3: a concave notch with a valley vertex at (6, 4), counted twice."""
    poly = [(1, 1), (11, 1), (11, 8), (6, 4), (1, 8)]
    rows = scanline_fill(poly)
    want = {1: [(1, 11)], 2: [(1, 11)], 3: [(1, 11)], 4: [(1, 6), (6, 11)], 5: [(1, 4), (8, 11)],
            6: [(1, 3), (9, 11)], 7: [(1, 2), (10, 11)], 8: []}
    assert {y: sp for y, (_, sp) in rows.items()} == want, rows
    assert rows[4][0] == [1, 6, 6, 11] and rows[5][0] == [1, Fraction(19, 4), Fraction(29, 4), 11]
    filled = {(x, y) for y, (_, sp) in rows.items() for lo, hi in sp for x in range(lo, hi + 1)}
    assert len(filled) == 62, len(filled)
    assert all(inside_or_on(poly, x, y) for x, y in filled)
    # counted once, the valley leaves 3 crossings: 1..6 is filled and 11 has no partner
    once = [1, 6, 11]
    assert len(once) % 2 == 1
    cols, nrows, cell = 13, 10, 30
    s = Svg(45 + cols * cell + 170, 15 + nrows * cell + 75,
            'Scan-line fill of a concave notch (1,1) (11,1) (11,8) (6,4) (1,8): 62 pixels. At y = 4 the valley vertex '
            '(6, 4) starts two edges, so it is counted twice: crossings 1, 6, 6, 11. Above it each row has four '
            'crossings and two spans')
    g = PixelGrid(s, cols, nrows, cell, left=45, top=15)
    g.draw()
    for x, y in filled:
        g.pixel(x, y)
    poly_outline(s, g, poly)
    for y, (xs, _) in rows.items():
        for xx in xs:
            s.circle(g.px(float(xx)), g.py(y), 4, ORANGE)
        if xs:
            s.text(g.left + cols * cell + 10, g.py(y) + 4, ', '.join(fmt(v) for v in xs), 11, ORANGE, 'start', 'bold')
    s.text(g.left + cols * cell + 10, g.py(8) + 4, 'none (top ends)', 11, INK, 'start')
    outline(g, 6, 4, ACCENT)
    s.text(s.w / 2, s.h - 30, 'Green outline: the valley (6, 4), the lower end of two edges, so it is counted twice.', 11)
    s.text(s.w / 2, s.h - 10, 'Pair the crossings 1st–2nd, 3rd–4th. Upper ends are left out, so row 8 is empty.', 11)
    s.save('scanline-concave-notch.svg', OUT)


def seed_fill(boundary, seed, cols, rows, eight):
    """Boundary fill from a seed on a cols x rows canvas (the canvas edge stops it too)."""
    steps = [(1, 0), (-1, 0), (0, 1), (0, -1)] + ([(1, 1), (1, -1), (-1, 1), (-1, -1)] if eight else [])
    filled, todo = set(), [seed]
    while todo:
        x, y = todo.pop()
        if not (0 <= x < cols and 0 <= y < rows) or (x, y) in boundary or (x, y) in filled:
            continue
        filled.add((x, y))
        todo += [(x + dx, y + dy) for dx, dy in steps]
    return filled


def diamond_fill():
    """Example 4: a diamond outline |x-3| + |y-3| = 3 on a 7 x 7 canvas, seed (3, 3)."""
    n, c = 7, (3, 3)
    dist = lambda x, y: abs(x - c[0]) + abs(y - c[1])
    boundary = {(x, y) for x in range(n) for y in range(n) if dist(x, y) == 3}
    assert len(boundary) == 12
    four = seed_fill(boundary, c, n, n, False)
    eight = seed_fill(boundary, c, n, n, True)
    assert four == {(x, y) for x in range(n) for y in range(n) if dist(x, y) <= 2} and len(four) == 13
    assert len(eight) == 37 and eight - four == {(x, y) for x in range(n) for y in range(n) if dist(x, y) >= 4}
    assert (2, 0) in eight  # the first leak: (3, 1) steps diagonally between (2, 1) and (3, 0)
    cell = 30
    s = Svg(2 * (n * cell) + 140, 50 + n * cell + 70,
            'Boundary fill inside the diamond |x − 3| + |y − 3| = 3 on a 7 by 7 canvas, seed (3, 3). '
            '4-connected fills the 13 pixels inside. 8-connected slips through the corner gaps and fills 37: '
            'the 13 inside plus all 24 outside')
    for k, (title, got) in enumerate((('4-connected: 13 pixels', four), ('8-connected: 37 pixels', eight))):
        g = PixelGrid(s, n, n, cell, left=40 + k * (n * cell + 60), top=40)
        g.draw()
        s.text(g.left + n * cell / 2, 26, title, 12, weight='bold')
        for x, y in boundary:
            g.pixel(x, y, INK)
        for x, y in got:
            g.pixel(x, y, PIX if (x, y) in four else TRUE)
        outline(g, *c, ACCENT)
    s.text(s.w / 2, s.h - 30, 'Dark: the boundary. Green outline: the seed. Blue: inside. Red: leaked outside.', 11)
    s.text(s.w / 2, s.h - 10, 'From (3, 1) the 8-connected fill steps to (2, 0), between boundary pixels (2, 1) and (3, 0).', 11)
    s.save('fill-diamond-4-vs-8.svg', OUT)


def polygon_lesson_10():
    scanline_edge_table()
    scanline_notch()
    diamond_fill()
    # quiz checks
    q = scanline_fill([(3, 2), (9, 5), (0, 5)])
    assert q[3][0] == [2, 5] and q[4][0] == [1, 7], q            # edge (3,2)-(9,5): dx/dy = 2, x = 7 at y = 4
    assert Fraction(11, 2) + Fraction(-3, 4) == Fraction(19, 4)  # 5.5 - 0.75 = 4.75
    xs = [2, 4.5, 7.2, 10]
    assert sum(math.floor(b) - math.ceil(a) + 1 for a, b in zip(xs[::2], xs[1::2])) == 6
    d2 = {(x, y) for x in range(5) for y in range(5) if abs(x - 2) + abs(y - 2) == 2}
    assert len(seed_fill(d2, (2, 2), 5, 5, False)) == 5 and len(seed_fill(d2, (2, 2), 5, 5, True)) == 17


# ---------- lesson 11: points, directions and w ----------

def h_move(v, t):
    """Move a homogeneous (x, y, z, w) by t: the move is added w times, w itself stays."""
    return tuple(a + v[3] * b for a, b in zip(v[:3], t)) + (v[3],)


def h_add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def h_sub(b, a):
    return tuple(x - y for x, y in zip(b, a))



def vec_point_minus_point():
    C, T = (1, 1, 0, 1), (7, 9, 0, 1)
    d = h_sub(T, C)
    assert d == (6, 8, 0, 0)                          # w = 1 - 1 = 0: a direction
    assert h_add(C, d) == T                           # point + direction = point (w = 1 + 0)
    assert h_add(C, T) == (8, 10, 0, 2)               # point + point: w = 2, not a point
    assert math.hypot(d[0], d[1], d[2]) == 10
    s = new_svg(640, 330, 'Camera C (1, 1, 0, 1) looks at target T (7, 9, 0, 1). T minus C is (6, 8, 0, 0): the w '
                          'values subtract to 0, so the result is a direction, length 10. C plus that direction gives '
                          'back T with w = 1')
    A = Axes(s, 40, 300, 28, (0, 9), (0, 10))
    varrow(A, C[:2], T[:2], ORANGE, 3)
    A.dot(C[:2], PIX, 6)
    A.dot(T[:2], PIX, 6)
    A.label(C[:2], 'C (1, 1, 0, w = 1)', 10, 16, PIX, 'start', 12, 'bold')
    A.label(T[:2], 'T (7, 9, 0, w = 1)', -10, -10, PIX, 'end', 12, 'bold')
    A.label((4, 5), 'd = T \u2212 C = (6, 8, 0, w = 0)', 12, 4, ORANGE, 'start', 12, 'bold')
    x = 330
    s.text(x, 40, 'w tells you what you got', 13, INK, 'start', 'bold')
    rows = (('point \u2212 point', '1 \u2212 1 = 0', 'direction'),
            ('point + direction', '1 + 0 = 1', 'point'),
            ('direction + direction', '0 + 0 = 0', 'direction'),
            ('point + point', '1 + 1 = 2', 'not a point'))
    for i, (a, b, c) in enumerate(rows):
        y = 72 + i * 26
        s.text(x, y, a, 12, INK, 'start')
        s.text(x + 150, y, b, 12, INK, 'start')
        s.text(x + 225, y, c, 12, TRUE if c == 'not a point' else ACCENT, 'start', 'bold')
    s.text(x, 200, 'length of d = \u221a(6\u00b2 + 8\u00b2) = 10', 12, INK, 'start')
    s.text(x, 224, 'C + d = (7, 9, 0, 1) = T', 12, INK, 'start')
    s.text(x, 248, 'C + T = (8, 10, 0, 2): w = 2, means nothing', 12, TRUE, 'start')
    s.save('vec-w-point-minus-point.svg', OUT)


def vec_bullet_level_shift():
    P, v, shift = (10, 2, 0, 1), (3, 4, 0, 0), (-5, 2, 0)
    P2, v2 = h_move(P, shift), h_move(v, shift)
    assert P2 == (5, 4, 0, 1) and v2 == (3, 4, 0, 0)
    after1 = h_add(P2, v2)
    after2 = h_add(P2, tuple(2 * c for c in v2))
    assert after1 == (8, 8, 0, 1) and after2 == (11, 12, 0, 1)
    assert math.hypot(*v2[:3]) == 5
    s = new_svg(520, 400, 'A bullet at (10, 2, 0, 1) with velocity (3, 4, 0, 0) per second. The level shifts by '
                          '(\u22125, 2, 0): the bullet moves to (5, 4, 0, 1), the velocity stays (3, 4, 0, 0). After 2 '
                          'seconds the bullet is at (11, 12, 0, 1)')
    A = Axes(s, 40, 370, 25, (0, 14), (0, 13))
    varrow(A, P[:2], h_add(P, v)[:2], GREY, 2, '5 4')
    A.dot(P[:2], GREY, 6)
    A.label(P[:2], 'before (10, 2)', 8, 18, GREY, 'start', 11, 'bold')
    varrow(A, (9.6, 2.1), (5.4, 3.9), GREY, 1.4, '3 3')
    A.label((7.2, 2), 'shift (\u22125, 2, 0)', 0, 14, GREY, 'middle', 11)
    A.label((13, 6), 'v before', -4, -10, GREY, 'middle', 11)
    varrow(A, P2[:2], after1[:2], ORANGE, 3)
    varrow(A, after1[:2], after2[:2], ORANGE, 3)
    for q, t in ((P2, 'after shift (5, 4), w = 1'), (after1, '1 s: (8, 8)'), (after2, '2 s: (11, 12)')):
        A.dot(q[:2], PIX, 6)
        A.label(q[:2], t, -10, -6, PIX, 'end', 11, 'bold')
    A.label((9.5, 10), 'v = (3, 4, 0, w = 0)', 10, 0, ORANGE, 'start', 12, 'bold')
    A.label((9.5, 10), 'same before and after', 10, 16, ORANGE, 'start', 11)
    s.text(260, 20, 'The shift moves the point (w = 1), not the velocity (w = 0)', 13, weight='bold')
    s.save('vec-w-bullet-level-shift.svg', OUT)


def vec_normal_bug():
    n_right, n_wrong, shift = (0, 1, 0, 0), (0, 1, 0, 1), (4, -3, 0)
    good, bad = h_move(n_right, shift), h_move(n_wrong, shift)
    assert good == (0, 1, 0, 0) and bad == (4, -2, 0, 1)
    assert round(math.hypot(*bad[:3]), 2) == 4.47
    base0, base = (1, 0), (5, -3)
    s = new_svg(560, 330, 'A floor normal (0, 1, 0) and a scene move of (4, \u22123, 0). Stored with w = 0 it stays '
                          '(0, 1, 0), still straight up. Stored by mistake with w = 1 it becomes (4, \u22122, 0), length '
                          'about 4.47, pointing down and to the right')
    A = Axes(s, 40, 300, 34, (-1, 10), (-6, 2))
    A.seg((0, 0), (2, 0), GREY, 4)
    varrow(A, base0, (1, 1), GREY, 2.4)
    A.label((1, 1), 'before: floor and normal (0, 1, 0)', -10, -6, GREY, 'start', 11, 'bold')
    A.seg((4, -3), (6, -3), INK, 4)
    varrow(A, base, (base[0] + good[0], base[1] + good[1]), ACCENT, 3)
    A.label((5, -2), 'w = 0: (0, 1, 0), right', 6, -6, ACCENT, 'start', 12, 'bold')
    varrow(A, base, (base[0] + bad[0], base[1] + bad[1]), TRUE, 3)
    A.label((9, -5), 'w = 1: (4, \u22122, 0), wrong', 0, 22, TRUE, 'end', 12, 'bold')
    A.label((9, -5), 'length \u221a20 \u2248 4.47, not 1', 0, 38, TRUE, 'end', 11)
    s.text(280, 20, 'Move the scene by (4, \u22123, 0): the floor moves, its normal must not', 13, weight='bold')
    s.save('vec-w-normal-bug.svg', OUT)


def vectors_lesson_11():
    vec_point_minus_point()
    vec_bullet_level_shift()
    vec_normal_bug()


# ---------- lesson 12: lerp, rays and triangles ----------

def lerp_exact(a, b, t):
    return tuple(Fraction(x) + t * (Fraction(y) - Fraction(x)) for x, y in zip(a, b))


def bary_exact(ws, cs):
    return tuple(sum(w * Fraction(c[i]) for w, c in zip(ws, cs)) for i in range(3))


def vec_trimmed_stroke():
    """Worked example: only t = 0.2 to 0.8 of the segment (2, 2) to (12, 10) is drawn."""
    A, B = (2, 2), (12, 10)
    p_lo = lerp_exact(A, B, Fraction(1, 5))
    p_hi = lerp_exact(A, B, Fraction(4, 5))
    assert p_lo == (4, Fraction(18, 5)) and p_hi == (10, Fraction(42, 5))
    s = new_svg(600, 390, 'Trimming the segment from A (2, 2) to B (12, 10): drawing only t = 0.2 to 0.8 leaves '
                          'the endpoints P(0.2) = (4, 3.6) and P(0.8) = (10, 8.4). The grey dashed parts are cut off')
    A_ax = Axes(s, 50, 340, 28, (0, 13), (0, 11))
    A_ax.seg(A, B, GREY, 2, '6 5')
    A_ax.seg(tuple(float(v) for v in p_lo), tuple(float(v) for v in p_hi), ORANGE, 4)
    A_ax.dot(A, GREY, 5)
    A_ax.dot(B, GREY, 5)
    A_ax.dot(tuple(float(v) for v in p_lo), PIX, 6)
    A_ax.dot(tuple(float(v) for v in p_hi), PIX, 6)
    A_ax.label(A, 'A (2, 2)', -6, 20, GREY, 'start', 11, 'bold')
    A_ax.label(tuple(float(v) for v in p_lo), 'P(0.2) = (4, 3.6)', -6, 20, PIX, 'start', 12, 'bold')
    A_ax.label(tuple(float(v) for v in p_hi), 'P(0.8) = (10, 8.4)', 8, -10, PIX, 'start', 12, 'bold')
    A_ax.label(B, 'B (12, 10)', 8, -8, GREY, 'start', 11, 'bold')
    s.text(300, 24, 'Only t = 0.2 to 0.8 is drawn: the grey dashed ends are trimmed off', 13, weight='bold')
    s.text(300, 372, 'Orange: the drawn part. Grey dashed: the trimmed-off ends.', 11)
    s.save('vec-trimmed-stroke.svg', OUT)


def vec_lerp_halfway_colour():
    """Worked example: halfway from (40, 80, 120) to (200, 40, 0) is (120, 60, 60)."""
    a, b, mid = (40, 80, 120), (200, 40, 0), lerp_exact((40, 80, 120), (200, 40, 0), Fraction(1, 2))
    assert mid == (120, 60, 60)
    s = new_svg(620, 210, 'Lerp from (40, 80, 120) to (200, 40, 0). At t = 0.5 every channel is halfway, '
                          'giving (120, 60, 60)')
    x0, w, n = 40, 540, 48
    for i in range(n):
        t = Fraction(i, n - 1)
        r, g, bl = lerp_exact(a, b, t)
        s.rect(x0 + i * w / n, 55, w / n + 0.6, 56, f'rgb({float(r):.0f},{float(g):.0f},{float(bl):.0f})')
    for t, lab in ((0, 't = 0: (40, 80, 120)'), (Fraction(1, 2), 't = 0.5: (120, 60, 60)'),
                   (1, 't = 1: (200, 40, 0)')):
        x = x0 + float(t) * (w - w / n) + w / n / 2
        s.line(x, 113, x, 125, INK, 1.5)
        s.text(x, 142, lab, 11, INK, 'middle', 'bold' if t == Fraction(1, 2) else 'normal')
    s.text(310, 36, 'Halfway between two colours: every channel is halfway too', 13, weight='bold')
    s.text(310, 186, 'R: (40 + 200)/2 = 120    G: (80 + 40)/2 = 60    B: (120 + 0)/2 = 60', 11)
    s.save('vec-lerp-halfway-colour.svg', OUT)


def vec_ray_negative_direction():
    """Worked example: O = (5, 4), D = (-1, -0.5) reaches the wall x = 1 at t = 4, point (1, 2)."""
    O, D = (5, 4), (Fraction(-1), Fraction(-1, 2))
    t = (Fraction(1) - O[0]) / D[0]
    hit = (O[0] + t * D[0], O[1] + t * D[1])
    assert t == 4 and hit == (1, 2)
    s = new_svg(540, 360, 'A ray from O (5, 4) in direction D = (-1, -0.5) travels down and to the left. It '
                          'reaches the wall x = 1 when 5 - t = 1, so t = 4, at the point (1, 2)')
    A = Axes(s, 60, 300, 48, (0, 6), (0, 5))
    A.seg((1, 0), (1, 5), INK, 5)
    A.label((1, 5), 'wall x = 1', -8, -10, INK, 'end', 12, 'bold')
    varrow(A, O, tuple(float(v) for v in hit), ORANGE, 3)
    A.dot(O, PIX, 6)
    A.dot(tuple(float(v) for v in hit), PIX, 6)
    A.label(O, 'O (5, 4)', 8, -10, PIX, 'start', 12, 'bold')
    A.label(tuple(float(v) for v in hit), 'hit (1, 2) at t = 4', 8, 20, PIX, 'start', 12, 'bold')
    A.label((3, 3.4), 'D = (-1, -0.5)', 0, -10, ORANGE, 'middle', 12, 'bold')
    s.text(270, 24, 'A ray going down and to the left: solve 5 - t = 1 to get t = 4', 13, weight='bold')
    s.text(270, 340, '5 + t(-1) = 1  gives  -t = -4,  so t = 4. Then P(4) = (5 - 4, 4 - 2) = (1, 2).', 11)
    s.save('vec-ray-negative-direction.svg', OUT)


def vec_ray_nearest_hit():
    """Worked example: hits at t = -2, 3 and 5 on one ray; the camera sees the smallest positive, t = 3."""
    hits = (('sphere, far side', Fraction(-2)), ('sphere, near side', Fraction(3)), ('wall', Fraction(5)))
    positives = [t for _, t in hits if t > 0]
    assert min(positives) == 3 and all(t > 0 for t in positives) and len(positives) == 2
    s = new_svg(620, 230, 'One ray meets a sphere at t = -2 and t = 3 and a wall at t = 5. The hit at t = -2 is '
                          'behind the camera, so it is crossed out. Of the forward hits, t = 3 is smallest, so the '
                          'camera sees the sphere there')
    X = lambda t: 80 + (float(t) + 3) * 48
    s.line(X(-3), 120, X(6), 120, INK, 2)
    for t in range(-3, 7):
        s.line(X(t), 114, X(t), 126, INK, 1.2)
        s.text(X(t), 146, str(t), 11)
    s.text(X(-1), 92, 't: behind the camera      in front of the camera', 11, INK, 'middle')
    plan = ((Fraction(-2), 'sphere at t = -2: behind', TRUE, True),
            (Fraction(3), 'sphere at t = 3: nearest forward hit', ACCENT, False),
            (Fraction(5), 'wall at t = 5: hidden behind the sphere', GREY, False))
    for t, lab, col, crossed in plan:
        x = X(t)
        if crossed:
            s.line(x - 9, 108, x + 9, 132, TRUE, 3)
            s.line(x - 9, 132, x + 9, 108, TRUE, 3)
            s.text(x, 62, lab, 12, TRUE, 'middle', 'bold')
        else:
            s.circle(x, 120, 8, col)
            dy = -52 if t == 3 else 52
            anchor = 'middle'
            s.text(x, 120 + dy, lab, 12, col, anchor, 'bold')
            s.line(x, 112 if dy < 0 else 128, x, 120 + dy + (14 if dy < 0 else -14), col, 1.4)
    s.circle(X(3), 120, 12, 'none', ACCENT)
    s.text(310, 24, 'Keep the smallest positive t', 14, weight='bold')
    s.text(310, 205, 't = -2 is thrown away. Between 3 and 5, the camera sees 3.', 11)
    s.save('vec-ray-nearest-hit.svg', OUT)


def vec_barycentric_mixed_colours():
    """Worked example: weights 1/4, 1/2, 1/4 on (200,100,0), (0,100,200), (100,0,100) give (75, 75, 125)."""
    cs = ((200, 100, 0), (0, 100, 200), (100, 0, 100))
    ws = (Fraction(1, 4), Fraction(1, 2), Fraction(1, 4))
    got = bary_exact(ws, cs)
    assert got == (75, 75, 125) and sum(ws) == 1
    A, B, C = (1, 1), (9, 1), (5, 8)
    P = tuple(float(sum(w * Fraction(p[i]) for w, p in zip(ws, (A, B, C)))) for i in range(2))
    assert P == (6.0, 2.75)
    s = new_svg(700, 400, 'Blending a triangle corner colours (200, 100, 0), (0, 100, 200) and (100, 0, 100) with '
                          'barycentric weights 0.25, 0.5 and 0.25. The pixel at those weights, inside the triangle, '
                          'gets the colour (75, 75, 125): a quarter of the first, half of the second, a quarter of the third')
    A_ax = Axes(s, 50, 340, 34, (0, 10), (0, 9))
    A_ax.poly((A, B, C), INK, 2)
    for p, c, lab in ((A, cs[0], 'C1'), (B, cs[1], 'C2'), (C, cs[2], 'C3')):
        A_ax.dot(p, f'rgb({c[0]},{c[1]},{c[2]})', 9)
        A_ax.label(p, lab, 10, -8, INK, 'start', 12, 'bold')
    A_ax.dot(P, 'rgb(75,75,125)', 9)
    A_ax.label(P, 'pixel P', 10, 18, INK, 'start', 12, 'bold')
    s.text(350, 24, 'A pixel blended from three different corner colours', 13, weight='bold')
    x = 440
    rows = (('C1 (200, 100, 0)', 'x 1/4 = (50, 25, 0)'), ('C2 (0, 100, 200)', 'x 1/2 = (0, 50, 100)'),
            ('C3 (100, 0, 100)', 'x 1/4 = (25, 0, 25)'))
    for i, (a, b) in enumerate(rows):
        s.text(x, 90 + i * 34, a, 12, INK, 'start', 'bold')
        s.text(x, 108 + i * 34, b, 11, INK, 'start')
    s.rect(x, 214, 22, 22, 'rgb(75,75,125)')
    s.text(x + 32, 232, '(75, 75, 125)', 13, INK, 'start', 'bold')
    s.text(x, 268, 'Add the three parts channel by channel.', 11, INK, 'start')
    s.text(x, 290, 'Weights 1/4 + 1/2 + 1/4 = 1, so nothing is lost.', 11, INK, 'start')
    s.save('vec-barycentric-mixed-colours.svg', OUT)


def vec_barycentric_edge():
    """Worked example: weights 1/2, 1/2, 0 put the pixel midway along edge C1-C2, colour (127.5, 127.5, 0)."""
    cs = ((255, 0, 0), (0, 255, 0), (0, 0, 255))
    ws = (Fraction(1, 2), Fraction(1, 2), Fraction(0))
    got = bary_exact(ws, cs)
    assert got == (Fraction(255, 2), Fraction(255, 2), 0) and sum(ws) == 1
    A, B, C = (1, 1), (9, 1), (5, 8)
    P = tuple(float(sum(w * Fraction(p[i]) for w, p in zip(ws, (A, B, C)))) for i in range(2))
    assert P == (5.0, 1.0) == ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    s = new_svg(700, 400, 'A pixel on the edge between the red corner C1 and the green corner C2, with barycentric '
                          'weights 0.5, 0.5 and 0. The third corner contributes nothing, so the colour is halfway '
                          'between red and green: (127.5, 127.5, 0)')
    A_ax = Axes(s, 50, 340, 34, (0, 10), (0, 9))
    A_ax.poly((A, B, C), INK, 2)
    A_ax.seg(A, B, ORANGE, 4)
    for p, c, lab in ((A, cs[0], 'C1 red, weight 0.5'), (B, cs[1], 'C2 green, weight 0.5'),
                      (C, cs[2], 'C3 blue, weight 0')):
        A_ax.dot(p, f'rgb({c[0]},{c[1]},{c[2]})', 9)
        A_ax.label(p, lab, 10, -8, INK, 'start', 11, 'bold')
    A_ax.dot(P, 'rgb(128,128,0)', 10)
    A_ax.label(P, 'pixel P, midway along C1-C2', 0, 24, INK, 'middle', 12, 'bold')
    s.text(350, 24, 'On an edge, one weight is 0', 13, weight='bold')
    x = 440
    s.text(x, 100, '0.5 x (255, 0, 0) = (127.5, 0, 0)', 12, INK, 'start')
    s.text(x, 132, '0.5 x (0, 255, 0) = (0, 127.5, 0)', 12, INK, 'start')
    s.text(x, 164, '0 x (0, 0, 255) = (0, 0, 0)', 12, INK, 'start')
    s.rect(x, 196, 22, 22, 'rgb(128,128,0)')
    s.text(x + 32, 214, 'pixel colour (127.5, 127.5, 0)', 12, INK, 'start', 'bold')
    s.text(x, 252, 'Halfway red to green is yellowish.', 11, INK, 'start')
    s.text(x, 274, 'No blue: the blue corner has weight 0.', 11, INK, 'start')
    s.save('vec-barycentric-edge.svg', OUT)


def vectors_lesson_12():
    vec_trimmed_stroke()
    vec_lerp_halfway_colour()
    vec_ray_negative_direction()
    vec_ray_nearest_hit()
    vec_barycentric_mixed_colours()
    vec_barycentric_edge()
    assert bary_exact((Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)),
                      ((255, 0, 0), (0, 255, 0), (0, 0, 255))) == (Fraction(255, 2), Fraction(153, 2), 51)
    assert lerp_exact((255, 0, 0), (0, 0, 255), Fraction(3, 10)) == (Fraction(357, 2), 0, Fraction(153, 2))
    # quiz checks
    assert lerp_exact((0, 100, 200), (200, 100, 0), Fraction(1, 4)) == (50, 100, 150)
    assert (Fraction(-1) - 3) / Fraction(-1) == 4                       # floor y = -1 from O = (2, 3), D = (0.5, -1)
    assert bary_exact((Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)),
                      ((100, 0, 0), (0, 200, 0), (0, 0, 100))) == (25, 100, 25)
    assert Fraction(7, 10) + Fraction(1, 5) + Fraction(1, 5) == Fraction(11, 10)   # the too-bright weights question


# ---------- lesson 13: lighting, normals and the camera ----------

def dot_frac(a, b):
    return sum(Fraction(x) * Fraction(y) for x, y in zip(a, b))


def cross_frac(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def reflect_frac(n, l):
    d = dot_frac(n, l)
    return tuple(2 * d * Fraction(x) - Fraction(y) for x, y in zip(n, l))


def vec_lambert_slant():
    """Worked example: N = (0, 1), L = (0.6, 0.8) gives brightness 0.8; (200, 100, 0) becomes (160, 80, 0)."""
    N, L = (Fraction(0), Fraction(1)), (Fraction(3, 5), Fraction(4, 5))
    assert dot_frac(N, L) == Fraction(4, 5) and max(Fraction(0), dot_frac(N, L)) == Fraction(4, 5)
    assert tuple(Fraction(c) * Fraction(4, 5) for c in (200, 100, 0)) == (160, 80, 0)
    s = new_svg(560, 320, 'Lambert lighting at a slant. The normal N is (0, 1), straight up, and the light direction '
                          'L is (0.6, 0.8). N dot L is 0.8, so the brightness is 0.8, and a material colour of '
                          '(200, 100, 0) times 0.8 is (160, 80, 0)')
    cx, cy = 250, 215
    s.rect(cx - 170, cy, 340, 16, 'rgb(160,80,0)', INK, 1.5)
    sarrow(s, cx, cy, cx, cy - 110, INK, 2.6)
    sarrow(s, cx, cy, cx + 84, cy - 112, ORANGE, 2.6)
    s.text(cx - 14, cy - 102, 'N = (0, 1)', 13, INK, 'end', 'bold')
    s.text(cx + 96, cy - 104, 'L = (0.6, 0.8)', 13, ORANGE, 'start', 'bold')
    s.text(cx, cy + 42, 'surface, lit at a slant', 12)
    s.text(280, 32, 'At a slant: brightness = max(0, N · L) = 0.8', 14, INK, 'middle', 'bold')
    s.text(280, 282, 'N · L = 0 × 0.6 + 1 × 0.8 = 0.8', 12)
    s.text(280, 304, 'Material (200, 100, 0) × 0.8 = (160, 80, 0)', 12, INK, 'middle', 'bold')
    s.save('vec-lambert-slant.svg', OUT)


def vec_lambert_behind():
    """Worked example: N = (0, 1), L = (0.6, -0.8) gives N dot L = -0.8, clamped to brightness 0."""
    N, L = (Fraction(0), Fraction(1)), (Fraction(3, 5), Fraction(-4, 5))
    assert dot_frac(N, L) == Fraction(-4, 5) and max(Fraction(0), dot_frac(N, L)) == 0
    s = new_svg(560, 340, 'Lambert lighting with the light behind the surface. The normal N is (0, 1) and the light '
                          'direction L is (0.6, minus 0.8), pointing down and to the right, under the surface. '
                          'N dot L is minus 0.8, so max with 0 gives brightness 0 and the strip is black')
    cx, cy = 250, 175
    s.rect(cx - 170, cy, 340, 16, 'rgb(0,0,0)', INK, 1.5)
    sarrow(s, cx, cy, cx, cy - 110, INK, 2.6)
    sarrow(s, cx, cy, cx + 84, cy + 112, ORANGE, 2.6)
    s.text(cx - 14, cy - 102, 'N = (0, 1)', 13, INK, 'end', 'bold')
    s.text(cx + 96, cy + 118, 'L = (0.6, −0.8)', 13, ORANGE, 'start', 'bold')
    s.text(cx, cy + 40, 'surface, lit from behind: black', 12)
    s.text(280, 32, 'Facing away: N · L is negative, so the brightness clamps to 0', 13, INK, 'middle', 'bold')
    s.text(280, 312, 'N · L = 0 × 0.6 + 1 × (−0.8) = −0.8,  max(0, −0.8) = 0', 12)
    s.text(280, 334, 'Material (200, 100, 0) × 0 = (0, 0, 0)', 12, INK, 'middle', 'bold')
    s.save('vec-lambert-behind.svg', OUT)


def vec_lambert_long_normal():
    """Worked example: raw N = (0, 2) with L = (0, 1) gives dot 2 (blown out); normalised N = (0, 1) gives 1."""
    raw, unit, L = (Fraction(0), Fraction(2)), (Fraction(0), Fraction(1)), (Fraction(0), Fraction(1))
    assert dot_frac(raw, L) == 2 and dot_frac(unit, L) == 1
    assert raw[1] / 2 == unit[1]  # length of raw is 2, dividing by it gives the unit vector
    s = new_svg(600, 340, 'Why the normal must be normalised before lighting. On the left the normal is (0, 2), twice '
                          'unit length, and with the light overhead L = (0, 1) the dot product is 2: the strip is '
                          'twice as bright as possible, blown out. On the right the normal is normalised to (0, 1) '
                          'and the dot product is 1')
    for cx, nlen, rgb, lab, sub_lab, col in (
            (165, 178, 'rgb(255,200,0)', 'raw N = (0, 2):  N · L = 2', '(200, 100, 0) × 2 = (400, 200, 0), clipped', TRUE),
            (430, 89, 'rgb(200,100,0)', 'normalised N = (0, 1):  N · L = 1', '(200, 100, 0) × 1 = (200, 100, 0)', ACCENT)):
        cy = 232
        s.rect(cx - 125, cy, 250, 16, rgb, INK, 1.5)
        sarrow(s, cx, cy, cx, cy - 89, ORANGE, 2.6)
        sarrow(s, cx, cy, cx, cy - nlen, col, 2.6)
        s.text(cx + 12, cy - 84, 'L', 13, ORANGE, 'start', 'bold')
        s.text(cx - 12, cy - nlen + 6, 'N', 13, col, 'end', 'bold')
        s.text(cx, 284, lab, 12, col, 'middle', 'bold')
        s.text(cx, 306, sub_lab, 11)
    s.text(300, 32, 'The same light, twice the brightness: normalise N first', 14, INK, 'middle', 'bold')
    s.text(300, 330, 'Length of (0, 2) is 2, so (0, 2) ÷ 2 = (0, 1).', 11)
    s.save('vec-lambert-long-normal.svg', OUT)


def vec_reflect_slanted():
    """Worked example: N = (0.6, 0.8), L = (0, 1) gives R = (0.96, 0.28) = (24/25, 7/25)."""
    N, L = (Fraction(3, 5), Fraction(4, 5)), (Fraction(0), Fraction(1))
    d = dot_frac(N, L)
    R = reflect_frac(N, L)
    assert d == Fraction(4, 5) and R == (Fraction(24, 25), Fraction(7, 25))
    proj = (2 * d * N[0], 2 * d * N[1])
    assert proj == (Fraction(24, 25), Fraction(32, 25)) and dot_frac(R, R) == 1
    s = new_svg(620, 385, 'Reflecting L = (0, 1) about a slanted normal N = (0.6, 0.8). The surface is the line '
                          'through the origin at right angles to N. N dot L is 0.8, so 2(N dot L)N is '
                          '(0.96, 1.28), and R = 2(N dot L)N minus L is (0.96, 0.28)')
    A = Axes(s, 70, 330, 105, (-2, 2), (-1, 2))
    perp = (Fraction(-4, 5), Fraction(3, 5))
    A.seg(tuple(float(-perp[i] * Fraction(95, 100)) for i in range(2)),
          tuple(float(perp[i] * Fraction(95, 100)) for i in range(2)), INK, 4)
    varrow(A, (0, 0), tuple(float(v) for v in proj), ACCENT, 2, '6 3')
    A.seg(tuple(float(v) for v in L), tuple(float(v) for v in proj), GREY, 1.2, '4 3')
    A.seg(tuple(float(v) for v in proj), tuple(float(v) for v in R), GREY, 1.2, '4 3')
    varrow(A, (0, 0), tuple(float(v) for v in N), INK, 2.6)
    varrow(A, (0, 0), tuple(float(v) for v in L), ORANGE, 2.8)
    varrow(A, (0, 0), tuple(float(v) for v in R), TRUE, 2.8)
    A.dot(tuple(float(v) for v in proj), ACCENT, 4)
    A.label(N, 'N = (0.6, 0.8)', 10, 2, INK, 'start', 12, 'bold')
    A.label(L, 'L = (0, 1)', 10, -8, ORANGE, 'start', 12, 'bold')
    A.label(R, 'R = (0.96, 0.28)', 10, 18, TRUE, 'start', 12, 'bold')
    A.label(proj, '2(N·L)N = (0.96, 1.28)', 10, -10, ACCENT, 'start', 11, 'bold')
    s.text(310, 26, 'A slanted normal: R is not just L with its x flipped', 13, INK, 'middle', 'bold')
    s.text(310, 370, 'R = 2(0.8)(0.6, 0.8) − (0, 1) = (0.96, 1.28) − (0, 1) = (0.96, 0.28)', 12, INK, 'middle', 'bold')
    s.save('vec-reflect-slanted.svg', OUT)


def vec_reflect_grazing():
    """Worked example: N = (0, 1), L = (1, 0) grazing along the surface gives N dot L = 0 and R = (-1, 0)."""
    N, L = (Fraction(0), Fraction(1)), (Fraction(1), Fraction(0))
    assert dot_frac(N, L) == 0 and reflect_frac(N, L) == (-1, 0)
    s = new_svg(560, 380, 'Reflecting a grazing light. The normal N is (0, 1) and the light direction L is (1, 0), '
                          'along the surface. N dot L is 0, so R = 2(N dot L)N minus L is just minus L: (-1, 0). '
                          'The diffuse brightness max(0, N dot L) is also 0 here')
    A = Axes(s, 110, 275, 85, (-2, 2), (-1, 2), ticks=False)
    A.seg((-1.3, 0), (1.3, 0), INK, 4)
    varrow(A, (0, 0), (1, 0), ORANGE, 2.8)
    varrow(A, (0, 0), (-1, 0), TRUE, 2.8)
    varrow(A, (0, 0), (0, 1), INK, 2.6)
    A.label((1, 0), 'L = (1, 0), grazing', 6, -16, ORANGE, 'start', 12, 'bold')
    A.label((-1, 0), 'R = (−1, 0)', -6, -16, TRUE, 'end', 12, 'bold')
    A.label((0, 1), 'N = (0, 1)', 10, 2, INK, 'start', 12, 'bold')
    A.label((0, 0), 'surface', 0, 22, INK, 'middle', 11)
    s.text(280, 28, 'Grazing light: N · L = 0, so R = −L', 14, INK, 'middle', 'bold')
    s.text(280, 355, 'R = 2(0)N − L = (0, 0) − (1, 0) = (−1, 0). No diffuse light either: max(0, 0) = 0.', 12)
    s.save('vec-reflect-grazing.svg', OUT)


def vec_cull_facing():
    """Worked example: N = (0, 1) with V = (0.6, 0.8) gives dot 0.8 (drawn); the flipped normal gives -0.8 (culled)."""
    V = (Fraction(3, 5), Fraction(4, 5))
    assert dot_frac((0, 1), V) == Fraction(4, 5) and dot_frac((0, -1), V) == Fraction(-4, 5)
    s = new_svg(680, 365, 'Back-face culling seen from the side. In the left panel the triangle plate has normal '
                          'N = (0, 1) and V = (0.6, 0.8) points from the plate to the camera, so N dot V is 0.8, '
                          'positive, and the triangle is drawn. In the right panel the same plate has its normal '
                          'flipped to (0, minus 1), N dot V is minus 0.8, and the triangle is culled')
    A = Axes(s, 40, 292, 48, (-3, 10), (-2, 3), ticks=False)
    for cx, n_tip, lab, col, verdict in ((0, (0, 1.25), 'N = (0, 1)', ACCENT, 'N · V = 0.8 > 0: drawn'),
                                         (5, (5, -1.25), 'N = (0, −1)', TRUE, 'N · V = −0.8 < 0: culled')):
        A.seg((cx - 0.95, 0), (cx + 0.95, 0), INK, 5)
        varrow(A, (cx, 0), n_tip, col, 2.8)
        varrow(A, (cx, 0), (cx + float(V[0]) * 1.35, float(V[1]) * 1.35), ORANGE, 2.8)
        A.dot((cx + float(V[0]) * 1.35, float(V[1]) * 1.35), PIX, 6)
        if col == ACCENT:
            A.label(n_tip, lab, -10, 4, col, 'end', 12, 'bold')
            A.label((cx, 0), 'front face', 0, 26, INK, 'middle', 12, 'bold')
        else:
            A.label(n_tip, lab, 10, 4, col, 'start', 12, 'bold')
            A.label((cx, 0), 'back face', -12, 26, INK, 'end', 12, 'bold')
        A.label((cx + float(V[0]) * 1.35, float(V[1]) * 1.35), 'V to camera', 10, -6, ORANGE, 'start', 11, 'bold')
        s.text(A.X(cx), 42, verdict, 13, col, 'middle', 'bold')
    A.seg((4.35, -0.55), (5.65, 0.55), TRUE, 3)
    A.seg((4.35, 0.55), (5.65, -0.55), TRUE, 3)
    s.text(340, 26, 'Same plate, same camera: the normal decides', 14, INK, 'middle', 'bold')
    s.text(340, 348, 'V points from the triangle to the camera. Point V the other way and both signs flip.', 11)
    s.save('vec-cull-facing.svg', OUT)


def vec_camera_axes():
    """Worked example: f = (1, 0, 0), up = (0, 1, 0) gives right = f cross up = (0, 0, 1), true up = (0, 1, 0)."""
    f, up = (1, 0, 0), (0, 1, 0)
    right = cross_frac(f, up)
    true_up = cross_frac(right, f)
    assert right == (0, 0, 1) and true_up == (0, 1, 0)
    assert dot_frac(right, f) == 0 and dot_frac(right, up) == 0 and dot_frac(f, up) == 0
    s = new_svg(600, 385, 'Camera axes built with cross products, drawn obliquely. The camera looks along f = (1, 0, 0) '
                          'with up (0, 1, 0). right = f cross up = (0, 0, 1), drawn going down and to the left, and '
                          'true up = right cross f = (0, 1, 0). All three axes are at right angles')
    def P(p):
        x, y, z = p
        return (268 + 135 * x - 58 * z, 228 - 125 * y + 42 * z)
    o = P((0, 0, 0))
    s.rect(o[0] - 23, o[1] - 23, 46, 46, 'none', INK, 2)
    for vec, col, lab, dx, dy, anchor in (
            (f, ORANGE, 'forward f = (1, 0, 0)', 12, 4, 'start'),
            (up, INK, 'up = (0, 1, 0)', 0, -12, 'middle'),
            (right, TRUE, 'right = f × up = (0, 0, 1)', -12, 10, 'end')):
        t = P(vec)
        sarrow(s, o[0], o[1], t[0], t[1], col, 2.8)
        s.text(t[0] + dx, t[1] + dy, lab, 12, col, anchor, 'bold')
    s.text(o[0] + 52, o[1] + 52, 'camera', 11, INK, 'middle', 'bold')
    s.text(300, 28, 'Two cross products build the camera', 14, INK, 'middle', 'bold')
    s.text(300, 348, 'right = f × up = (0, 0, 1)     true up = right × f = (0, 1, 0)', 12, INK, 'middle', 'bold')
    s.text(300, 370, 'Here the hint was already perpendicular, so true up = the hint. A slanted hint gets replaced.', 11)
    s.save('vec-camera-axes.svg', OUT)


def vectors_lesson_13():
    vec_lambert_slant()
    vec_lambert_behind()
    vec_lambert_long_normal()
    vec_reflect_slanted()
    vec_reflect_grazing()
    vec_cull_facing()
    vec_camera_axes()
    # the mirror reflection and the winding normal already have pictures
    # (vec_reflection() in cg_vectors_curves.py, vec_cross_normal() in maths_vectors.py); assert their numbers here too
    assert reflect_frac((0, 1), (Fraction(-3, 5), Fraction(4, 5))) == (Fraction(3, 5), Fraction(4, 5))
    assert cross_frac((-1, 2, 0), (-1, 0, 2)) == (4, 2, 2)
    assert cross_frac((-1, 0, 2), (-1, 2, 0)) == (-4, -2, -2)   # swapped edges: the normal flips
    # quiz checks (worked problems)
    assert dot_frac((0, 1), (Fraction(4, 5), Fraction(3, 5))) == Fraction(3, 5)                 # Q1: brightness 0.6
    assert reflect_frac((0, 1), (Fraction(-4, 5), Fraction(3, 5))) == (Fraction(4, 5), Fraction(3, 5))  # Q2
    assert dot_frac((0, 1, 0), (Fraction(3, 5), Fraction(-4, 5), 0)) == Fraction(-4, 5)         # Q3: culled
    assert cross_frac((0, 0, -1), (0, 1, 0)) == (1, 0, 0)                                        # Q4: camera right
    assert dot_frac((0, 0, 4), (0, 0, 1)) == 4                                                   # Q6: before normalising
    assert reflect_frac((1, 0), (Fraction(3, 5), Fraction(4, 5))) == (Fraction(3, 5), Fraction(-4, 5))  # Q7


# ---------- lessons 19-24: curves and visible surface detection ----------

def _dec(v):
    f = float(v)
    t = f'{f:.4f}'.rstrip('0').rstrip('.')
    return ('-' if t.startswith('-') else '') + t.lstrip('-').replace('-', '−') if False else t.replace('-', '−')

def _frac_str(v):
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else f'{v.numerator}/{v.denominator}'

def _plab(p):
    return f'({_dec(p[0])}, {_dec(p[1])})'

def _plab_frac(p):
    return f'({_frac_str(p[0])}, {_frac_str(p[1])})'

def _lerpF(a, b, t):
    t = Fraction(t)
    return tuple(Fraction(a[i]) + t * (Fraction(b[i]) - Fraction(a[i])) for i in range(len(a)))

def _bernF(n, i, t):
    t = Fraction(t)
    return Fraction(math.comb(n, i)) * t ** i * (1 - t) ** (n - i)

def _bezF(ps, t):
    n = len(ps) - 1
    return tuple(sum(_bernF(n, i, t) * Fraction(p[j]) for i, p in enumerate(ps)) for j in range(len(ps[0])))

def _levelsF(ps, t):
    levels = [[tuple(Fraction(c) for c in p) for p in ps]]
    while len(levels[-1]) > 1:
        prev = levels[-1]
        levels.append([_lerpF(prev[i], prev[i + 1], t) for i in range(len(prev) - 1)])
    return levels

def _bezfloat(ps, t):
    return tuple(float(v) for v in _bezF(ps, Fraction(t).limit_denominator(1000000))) if not isinstance(t, Fraction) else tuple(float(v) for v in _bezF(ps, t))

def _drawcurve(A, ps, n=48, color=TRUE, width=2.5):
    pts = []
    for i in range(n + 1):
        t = Fraction(i, n)
        pts.append(_bezF(ps, t))
    d = 'M ' + ' L '.join(f'{A.X(float(x)):.1f} {A.Y(float(y)):.1f}' for x, y in pts)
    A.s.path(d, color, width)

def _quad_steps(ps, t):
    t = Fraction(t)
    q = _lerpF(ps[0], ps[1], t)
    r = _lerpF(ps[1], ps[2], t)
    c = _lerpF(q, r, t)
    assert c == _bezF(ps, t)
    return q, r, c

def _quad_pic(ps, t, want, name, title, xr, yr, sc, lab_off, footer, size=(560, 380)):
    q, r, c = _quad_steps(ps, t)
    assert (q, r, c) == want, (q, r, c, want)
    W = 55 + (xr[1] - xr[0]) * sc + 24
    H = 44 + (yr[1] - yr[0]) * sc + 56
    s = new_svg(W, H, title)
    A = Axes(s, 55, 44 + (yr[1] - yr[0]) * sc, sc, xr, yr)
    A.poly([tuple(float(v) for v in p) for p in ps], GREY, 2, close=False, dash='6 4')
    _drawcurve(A, ps)
    A.seg(tuple(float(v) for v in q), tuple(float(v) for v in r), ACCENT, 2.5)
    for p, col, lab in ((ps[0], PIX, 'P0'), (ps[1], PIX, 'P1'), (ps[2], PIX, 'P2')):
        A.dot(tuple(float(v) for v in p), col, 5.5)
    A.dot(tuple(float(v) for v in q), ORANGE, 6)
    A.dot(tuple(float(v) for v in r), ACCENT, 6)
    A.dot(tuple(float(v) for v in c), TRUE, 7)
    for p, lab, dx, dy, col in lab_off:
        A.label(tuple(float(v) for v in p), lab, dx, dy, col, 'start', 11, 'bold')
    s.text(W / 2, 24, title.split('. ')[0], 13, INK, 'middle', 'bold')
    s.text(W / 2, H - 12, footer, 11)
    s.save(name, OUT)

def curves_lesson_19():
    # WE1: plain tall case at t = 1/4
    ps = ((0, 0), (4, 8), (8, 0))
    _quad_pic(ps, Fraction(1, 4), ((1, 2), (5, 6), (2, 3)), 'curves-19-t25-tall.svg',
              'Quadratic Bezier P0 (0, 0), P1 (4, 8), P2 (8, 0) at t = 1/4. Q = (1, 2) is a quarter along P0 to P1, '
              'R = (5, 6) is a quarter along P1 to P2, and C = (2, 3) is a quarter along Q to R',
              (0, 9), (0, 9), 42,
              [(ps[0], 'P0 (0, 0)', -4, 20, PIX), (ps[1], 'P1 (4, 8)', 10, -8, PIX),
               (ps[2], 'P2 (8, 0)', 10, 4, PIX), ((1, 2), 'Q (1, 2)', -52, 22, ORANGE),
               ((5, 6), 'R (5, 6)', 10, -10, ACCENT), ((2, 3), 'C (2, 3)', -58, 6, TRUE)],
              'Orange: Q. Green: R and Q to R. Red: C on the curve.')
    # WE2: the endpoints, t = 0 and t = 1 in one picture
    ps2 = ((1, 1), (5, 9), (9, 1))
    q0, r0, c0 = _quad_steps(ps2, 0)
    q1, r1, c1 = _quad_steps(ps2, 1)
    assert (q0, r0, c0) == ((1, 1), (5, 9), (1, 1)) and (q1, r1, c1) == ((5, 9), (9, 1), (9, 1))
    assert c0 == ps2[0] and c1 == ps2[2]
    s = new_svg(560, 480, 'Quadratic Bezier P0 (1, 1), P1 (5, 9), P2 (9, 1) at the two ends. At t = 0, Q = P0 (1, 1), '
                          'R = P1, and C = P0. At t = 1, Q = P1, R = P2 (9, 1), and C = P2: the curve passes through '
                          'its first and last control points')
    A = Axes(s, 55, 424, 38, (0, 10), (0, 10))
    A.poly(ps2, GREY, 2, close=False, dash='6 4')
    _drawcurve(A, ps2)
    A.seg(c0, r0, ORANGE, 2.5)
    A.seg(q1, c1, ACCENT, 2.5)
    for p in ps2:
        A.dot(p, PIX, 5.5)
    A.dot(c0, ORANGE, 7)
    A.dot(c1, ACCENT, 7)
    A.label(ps2[1], 'P1 (5, 9): pulled toward, not touched', 10, -8, PIX, 'start', 11, 'bold')
    A.label(c0, 't = 0: C = P0 (1, 1)', 10, 20, ORANGE, 'start', 12, 'bold')
    A.label(c1, 't = 1: C = P2 (9, 1)', -10, 20, ACCENT, 'end', 12, 'bold')
    s.text(280, 24, 'The ends: t = 0 gives P0, t = 1 gives P2, and P1 is never touched', 13, INK, 'middle', 'bold')
    s.text(280, 462, 'Orange segment: Q to R at t = 0. Green segment: Q to R at t = 1.', 11)
    s.save('curves-19-endpoints.svg', OUT)
    # WE3: backwards control points (right to left) at t = 1/4
    ps3 = ((8, 0), (4, 6), (0, 0))
    _quad_pic(ps3, Fraction(1, 4), ((7, Fraction(3, 2)), (3, Fraction(9, 2)), (6, Fraction(9, 4))),
              'curves-19-backwards.svg',
              'Backwards quadratic Bezier, right to left, at t = 1/4. '
              'Q = (7, 1.5) is a quarter along P0 to P1, R = (3, 4.5) is a quarter along P1 to P2, C = (6, 2.25)',
              (-1, 9), (0, 7), 42,
              [(ps3[0], 'P0 (8, 0)', -64, 22, PIX), (ps3[1], 'P1 (4, 6)', -8, -12, PIX),
               (ps3[2], 'P2 (0, 0)', -8, 20, PIX), ((7, Fraction(3, 2)), 'Q (7, 1.5)', 12, -6, ORANGE),
               ((3, Fraction(9, 2)), 'R (3, 4.5)', 10, -8, ACCENT), ((6, Fraction(9, 4)), 'C (6, 2.25)', -12, -16, TRUE)],
              'Nothing changes when the points run right to left: a quarter along means from P0 toward P1.')
    # WE4: a negative control point at t = 1/2
    ps4 = ((0, 2), (2, -4), (6, 2))
    _quad_pic(ps4, Fraction(1, 2), ((1, -1), (4, -1), (Fraction(5, 2), -1)), 'curves-19-negative.svg',
              'Quadratic Bezier P0 (0, 2), P1 (2, -4) below the axis, P2 (6, 2), at t = 1/2. Q = (1, -1), '
              'R = (4, -1), and C = (2.5, -1): the curve dips to y = -1 and never reaches P1',
              (-1, 7), (-5, 3), 52,
              [(ps4[0], 'P0 (0, 2)', -4, -12, PIX), (ps4[1], 'P1 (2, -4)', 10, 18, PIX),
               (ps4[2], 'P2 (6, 2)', 10, -12, PIX), ((1, -1), 'Q (1, -1)', -62, 20, ORANGE),
               ((4, -1), 'R (4, -1)', 10, 20, ACCENT), ((Fraction(5, 2), -1), 'C (2.5, -1)', -10, 24, TRUE)],
              'The dip is pulled toward the negative control point, but stops at y = -1, far above P1 at y = -4.')
    # WE5: collinear control points give a straight line at t = 1/2
    ps5 = ((0, 0), (2, 1), (6, 3))
    _quad_pic(ps5, Fraction(1, 2), ((1, Fraction(1, 2)), (4, 2), (Fraction(5, 2), Fraction(5, 4))),
              'curves-19-collinear.svg',
              'Collinear control points at t = 1/2. '
              'Q = (1, 0.5), R = (4, 2), C = (2.5, 1.25). All points lie on y = x/2, so the curve is the straight segment',
              (-1, 7), (-1, 4), 58,
              [(ps5[0], 'P0 (0, 0)', -4, 20, PIX), (ps5[1], 'P1 (2, 1)', -66, -8, PIX),
               (ps5[2], 'P2 (6, 3)', 10, -12, PIX), ((1, Fraction(1, 2)), 'Q (1, 0.5)', -10, 22, ORANGE),
               ((4, 2), 'R (4, 2)', 10, 18, ACCENT), ((Fraction(5, 2), Fraction(5, 4)), 'C (2.5, 1.25)', 12, 24, TRUE)],
              'Collinear control points: curve, control polygon and Q to R are all the same straight line.', size=(560, 330))
    # quiz checks (fresh numbers used in lesson 19's worked problems)
    qq, rr, cc = _quad_steps(((0, 0), (4, 4), (8, 4)), Fraction(1, 4))
    assert (qq, rr, cc) == ((1, 1), (5, 4), (2, Fraction(7, 4)))
    qq, rr, cc = _quad_steps(((6, 0), (2, -2), (-2, 0)), Fraction(1, 2))
    assert cc == (2, -1)

def curves_lesson_20():
    # WE1: Pascal's triangle built by hand
    rows = [[1]]
    for n in range(1, 5):
        rows.append([1] + [rows[-1][i] + rows[-1][i + 1] for i in range(n - 1)] + [1])
    assert rows == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert math.factorial(4) // (math.factorial(2) * math.factorial(2)) == 6  # the middle of row 4
    s = new_svg(560, 330, 'Pascal triangle built by hand: each row starts and ends with 1, and every inside number is '
                          'the sum of the two above it. Row 4 is 1 4 6 4 1, and the 6 is 4 choose 2 = 4!/(2!2!) = 6')
    cx = 280
    for n, row in enumerate(rows):
        y = 60 + n * 52
        s.text(cx - 210, y, f'row {n}', 12, INK, 'end', 'bold')
        for i, v in enumerate(row):
            x = cx + (i - (n - 1) / 2) * 64
            s.circle(x, y - 5, 17, '#eef2f6' if n < 4 else '#dbeafe', PIX2)
            s.text(x, y + 1, v, 14, INK, 'middle', 'bold')
            if 0 < i < n:  # the sum that made this entry, from the row above
            # (drawn small, between this row and the one above)
                s.text(x + 32, y - 30, f'{rows[n - 1][i - 1]}+{rows[n - 1][i]}', 10, GREY, 'middle')
    s.text(cx, 308, 'Each inside number = the two above it added. Row 4 middle: 6 = 4! / (2! 2!) = 24 / 4.', 11)
    s.text(cx, 26, 'Building Pascal\'s triangle by hand', 14, INK, 'middle', 'bold')
    s.save('curves-20-pascal-hand.svg', OUT)
    # WE2: quadratic formula at t = 0.2, weights 0.64, 0.32, 0.04
    ps = ((0, 0), (2, 5), (10, 0))
    ws = [_bernF(2, i, Fraction(1, 5)) for i in range(3)]
    assert ws == [Fraction(16, 25), Fraction(8, 25), Fraction(1, 25)] and sum(ws) == 1
    assert _bezF(ps, Fraction(1, 5)) == (Fraction(26, 25), Fraction(8, 5))
    _cubic_like_pic(ps, Fraction(1, 5), ws, 'curves-20-quad-t02.svg',
                    'Quadratic formula at t = 0.2 for P0 (0, 0), P1 (2, 5), P2 (10, 0). The weights are 0.64, 0.32 '
                    'and 0.04, adding to 1, and the point is (1.04, 1.6)', (0, 11), (0, 6), 44,
                    'Weights at t = 0.2: 0.64 on P0, 0.32 on P1, 0.04 on P2. Sum = 1. Point = (1.04, 1.6).')
    # WE3: cubic formula at t = 1/4, weights 27/64, 27/64, 9/64, 1/64
    ps3 = ((0, 0), (0, 8), (8, 8), (8, 0))
    ws3 = [_bernF(3, i, Fraction(1, 4)) for i in range(4)]
    assert ws3 == [Fraction(27, 64), Fraction(27, 64), Fraction(9, 64), Fraction(1, 64)] and sum(ws3) == 1
    assert _bezF(ps3, Fraction(1, 4)) == (Fraction(5, 4), Fraction(9, 2))
    _cubic_like_pic(ps3, Fraction(1, 4), ws3, 'curves-20-cubic-t025.svg',
                    'Cubic formula at t = 1/4. Weights 27/64, 27/64, '
                    '9/64, 1/64 from row 3 of Pascal triangle times (1-t) and t powers. The point is (1.25, 4.5)',
                    (-1, 9), (0, 9), 42,
                    'Weights at t = 1/4: 27/64, 27/64, 9/64, 1/64. Sum = 64/64 = 1. Point = (1.25, 4.5).')
    # WE4: cubic Bernstein weights at t = 0.3 add to 1 (weights only, no point)
    w03 = [math.comb(3, i) * 0.3 ** i * 0.7 ** (3 - i) for i in range(4)]
    assert [round(w, 3) for w in w03] == [0.343, 0.441, 0.189, 0.027]
    assert abs(sum(w03) - 1) < 1e-12
    s = new_svg(620, 340, 'The four cubic Bernstein weights at t = 0.3: 0.343, 0.441, 0.189 and 0.027. They always '
                          'add to 1, because they expand ((1 - t) + t) cubed')
    for i, w in enumerate(w03):
        x = 90 + i * 140
        s.rect(x, 260 - w * 420, 80, w * 420, PIX if i == 1 else PIX2, INK, 1)
        s.text(x + 40, 260 - w * 420 - 12, f'{w:.3f}', 14, INK, 'middle', 'bold')
        s.text(x + 40, 284, f'B{i}3(0.3)', 12, INK, 'middle', 'bold')
    s.line(70, 260, 570, 260, INK, 1.5)
    s.text(310, 28, 'Cubic weights at t = 0.3: 0.343 + 0.441 + 0.189 + 0.027 = 1.000', 13, INK, 'middle', 'bold')
    s.text(310, 318, 'The middle two are biggest near t = 1/3 and 2/3; here t = 0.3 is still close to 1/3.', 11)
    s.save('curves-20-weights-t03.svg', OUT)
    # WE5: quartic (row 4) at t = 1/2
    ps5 = ((0, 0), (1, 4), (4, 6), (7, 4), (8, 0))
    ws5 = [_bernF(4, i, Fraction(1, 2)) for i in range(5)]
    assert ws5 == [Fraction(1, 16), Fraction(1, 4), Fraction(3, 8), Fraction(1, 4), Fraction(1, 16)] and sum(ws5) == 1
    assert _bezF(ps5, Fraction(1, 2)) == (4, Fraction(17, 4))
    _cubic_like_pic(ps5, Fraction(1, 2), ws5, 'curves-20-quartic-t05.svg',
                    'Quartic Bezier (5 control points) at t = 1/2. '
                    'P4 (8, 0). Row 4 of Pascal triangle, 1 4 6 4 1, over 16 gives the weights, and the point is (4, 4.25)',
                    (-1, 9), (0, 7), 44,
                    'Row 4 weights at t = 1/2: 1/16, 4/16, 6/16, 4/16, 1/16, adding to 1. Point = (4, 4.25).')
    # quiz checks
    assert _bernF(2, 1, Fraction(2, 5)) == Fraction(12, 25)  # 2(1-t)t at t = 0.4
    assert _bezF(((0, 0), (2, 5), (10, 0)), Fraction(1, 2)) == (Fraction(7, 2), Fraction(5, 2))

def _cubic_like_pic(ps, t, ws, name, title, xr, yr, sc, footer):
    pt = _bezF(ps, t)
    levels = _levelsF(ps, t)
    W = 55 + (xr[1] - xr[0]) * sc + 24
    H = 44 + (yr[1] - yr[0]) * sc + 56
    s = new_svg(W, H, title)
    A = Axes(s, 55, 44 + (yr[1] - yr[0]) * sc, sc, xr, yr)
    A.poly([tuple(float(v) for v in p) for p in ps], GREY, 2, close=False, dash='6 4')
    _drawcurve(A, ps)
    cols = [ORANGE, ACCENT]
    for li, lev in enumerate(levels[1:-1]):
        A.poly([tuple(float(v) for v in p) for p in lev], cols[li % 2], 2, close=False)
        for p in lev:
            A.dot(tuple(float(v) for v in p), cols[li % 2], 4.5)
    for i, p in enumerate(ps):
        A.dot(tuple(float(v) for v in p), PIX, 5.5)
        dx = -64 if (len(ps) == 5 and i == 1) else 8
        A.label(tuple(float(v) for v in p), f'P{i} {_plab(p)}', dx, -8, PIX, 'start', 11, 'bold')
    A.dot(tuple(float(v) for v in pt), TRUE, 7)
    A.label(tuple(float(v) for v in pt), f'C {_plab(pt)}', 10, 18, TRUE, 'start', 12, 'bold')
    s.text(W / 2, 24, title.split('. ')[0], 13, INK, 'middle', 'bold')
    s.text(W / 2, H - 12, footer, 11)
    s.save(name, OUT)

def _velF(ps, t):
    t = Fraction(t)
    return tuple(3 * ((1 - t) ** 2 * (Fraction(ps[1][j]) - Fraction(ps[0][j]))
                      + 2 * (1 - t) * t * (Fraction(ps[2][j]) - Fraction(ps[1][j]))
                      + t * t * (Fraction(ps[3][j]) - Fraction(ps[2][j]))) for j in range(2))

def curves_lesson_21():
    # WE1: position and velocity halfway
    ps = ((0, 0), (2, 6), (6, 6), (8, 0))
    assert _bezF(ps, Fraction(1, 2)) == (4, Fraction(9, 2))
    assert _velF(ps, Fraction(1, 2)) == (9, 0)
    assert _velF(ps, 0) == (6, 18) and _velF(ps, 1) == (6, -18)
    s = new_svg(620, 430, 'Cubic P0 (0, 0), P1 (2, 6), P2 (6, 6), P3 (8, 0) at t = 1/2. The point is (4, 4.5) and the '
                          'velocity there is (9, 0), straight across. The arrow is drawn at quarter length')
    A = Axes(s, 60, 352, 44, (0, 10), (0, 7))
    A.poly(ps, GREY, 2, close=False, dash='6 4')
    _drawcurve(A, ps)
    mid = (4, 4.5)
    tip = (float(mid[0]) + 9 * 0.25, mid[1])
    varrow(A, mid, tip, ORANGE, 3)
    for p in ps:
        A.dot(p, PIX, 5.5)
    A.dot(mid, TRUE, 7)
    for p, lab in zip(ps, ('P0 (0, 0)', 'P1 (2, 6)', 'P2 (6, 6)', 'P3 (8, 0)')):
        A.label(p, lab, 8, -10, PIX, 'start', 11, 'bold')
    A.label(mid, 'B(1/2) = (4, 4.5)', -10, 22, TRUE, 'end', 12, 'bold')
    A.label(tip, 'B\'(1/2) = (9, 0)', 8, -8, ORANGE, 'start', 12, 'bold')
    s.text(310, 24, 'Halfway: the velocity is flat across the top, (9, 0)', 13, INK, 'middle', 'bold')
    s.text(310, 412, 'Orange arrow: the velocity at quarter length, so it fits. The direction and components are exact.', 11)
    s.save('curves-21-mid-velocity.svg', OUT)
    # WE2: control points from end velocities (fresh numbers)
    P0, P3, v0, v1 = (2, 1), (8, 4), (6, -3), (-3, 6)
    P1 = tuple(Fraction(P0[j]) + Fraction(v0[j], 3) for j in range(2))
    P2 = tuple(Fraction(P3[j]) - Fraction(v1[j], 3) for j in range(2))
    assert P1 == (4, 0) and P2 == (9, 2)
    ps2 = (P0, P1, P2, P3)
    assert _velF(ps2, 0) == v0 and _velF(ps2, 1) == v1  # checked back
    s = new_svg(640, 420, 'Cubic built from end velocities: P0 (2, 1) with v0 = (6, -3) gives P1 = (4, 0); '
                          'P3 (8, 4) with v1 = (-3, 6) gives P2 = (9, 2). One third of each velocity lands on the '
                          'neighbouring control point')
    A = Axes(s, 60, 338, 42, (0, 11), (-1, 6))
    A.poly([tuple(float(v) for v in p) for p in ps2], GREY, 2, close=False, dash='6 4')
    _drawcurve(A, ps2)
    varrow(A, tuple(float(v) for v in P0), tuple(float(v) for v in P1), ORANGE, 3)
    varrow(A, tuple(float(v) for v in P2), tuple(float(v) for v in P3), ACCENT, 3)
    for p, lab, dx, dy in zip(ps2, ('P0 (2, 1)', 'P1 (4, 0)', 'P2 (9, 2)', 'P3 (8, 4)'),
                              (-58, 10, 10, -64), (-10, 20, 18, -12)):
        A.dot(tuple(float(v) for v in p), PIX, 5.5)
        A.label(tuple(float(v) for v in p), lab, dx, dy, PIX, 'start', 11, 'bold')
    s.text(320, 24, 'Velocities in, control points out: P1 = P0 + v0/3, P2 = P3 - v1/3', 12, INK, 'middle', 'bold')
    s.text(320, 402, 'Orange: v0/3 from P0 to P1. Green: v1/3 from P2 to P3. Put them back: 3(P1 - P0) = v0.', 11)
    s.save('curves-21-controls-from-velocities.svg', OUT)
    # WE3: overshoot - arriving moving left, so the curve passes the end point's x and comes back
    P0b, P3b, v0b, v1b = (0, 0), (6, 1), (3, 6), (-6, 3)
    P1b = tuple(Fraction(P0b[j]) + Fraction(v0b[j], 3) for j in range(2))
    P2b = tuple(Fraction(P3b[j]) - Fraction(v1b[j], 3) for j in range(2))
    assert P1b == (1, 2) and P2b == (8, 0)
    ps3 = (P0b, P1b, P2b, P3b)
    b45 = _bezF(ps3, Fraction(4, 5))
    assert b45 == (Fraction(156, 25), Fraction(88, 125)) and b45[0] > P3b[0]
    assert _velF(ps3, 0) == v0b and _velF(ps3, 1) == v1b
    s = new_svg(640, 380, 'Overshoot: P0 (0, 0) with v0 = (3, 6) gives P1 (1, 2); P3 (6, 1) with v1 = (-6, 3) gives '
                          'P2 (8, 0), beyond the end point. At t = 4/5 the curve is at (6.24, 0.704), past x = 6, '
                          'then it comes back to P3')
    A = Axes(s, 60, 310, 58, (-1, 10), (-1, 4))
    A.poly([tuple(float(v) for v in p) for p in ps3], GREY, 2, close=False, dash='6 4')
    _drawcurve(A, ps3)
    A.seg((6, -0.6), (6, 3.4), TRUE, 1.6, '5 4')
    A.label((6, 3.2), 'x = 6 (P3)', -8, -8, TRUE, 'end', 11, 'bold')
    for p, lab, dx, dy in zip(ps3, ('P0 (0, 0)', 'P1 (1, 2)', 'P2 (8, 0)', 'P3 (6, 1)'),
                              (8, 10, 10, -70), (18, -10, 20, -12)):
        A.dot(tuple(float(v) for v in p), PIX, 5.5)
        A.label(tuple(float(v) for v in p), lab, dx, dy, PIX, 'start', 11, 'bold')
    bf = tuple(float(v) for v in b45)
    A.dot(bf, ORANGE, 7)
    A.label(bf, 'B(4/5) = (6.24, 0.704)', 12, -16, ORANGE, 'start', 12, 'bold')
    s.text(320, 24, 'Arriving moving left (-6, 3) means swinging past the end point first', 12, INK, 'middle', 'bold')
    s.text(320, 362, 'The curve crosses x = 6, reaches (6.24, 0.704), then returns to P3 (6, 1).', 11)
    s.save('curves-21-overshoot.svg', OUT)
    # WE4: zero start velocity, P1 = P0
    ps4 = ((2, 1), (2, 1), (7, 7), (9, 5))
    assert _velF(ps4, 0) == (0, 0) and _velF(ps4, 1) == (6, -6)
    assert _bezF(ps4, Fraction(1, 2)) == (Fraction(19, 4), Fraction(15, 4))
    s = new_svg(620, 470, 'Cubic starting at rest: P0 (2, 1), P1 = P0 so v0 = 0; P2 (7, 7), P3 (9, 5) with '
                          'v1 = (6, -6). P1 equals P0, and B(1/2) = (4.75, 3.75)')
    A = Axes(s, 70, 404, 40, (0, 11), (0, 9))
    A.poly([tuple(float(v) for v in p) for p in ps4], GREY, 2, close=False, dash='6 4')
    _drawcurve(A, ps4)
    for p in (ps4[0], ps4[2], ps4[3]):
        A.dot(p, PIX, 5.5)
    A.dot(ps4[3], PIX, 5.5)
    A.s.circle(A.X(2), A.Y(1), 11, 'none', TRUE)
    A.label(ps4[0], 'P0 = P1 = (2, 1)', 12, 20, PIX, 'start', 11, 'bold')
    A.label(ps4[2], 'P2 (7, 7)', 10, -10, PIX, 'start', 11, 'bold')
    A.label(ps4[3], 'P3 (9, 5)', 10, -10, PIX, 'start', 11, 'bold')
    mid4 = tuple(float(v) for v in _bezF(ps4, Fraction(1, 2)))
    A.dot(mid4, TRUE, 6)
    A.label(mid4, 'B(1/2) = (4.75, 3.75)', -10, -12, TRUE, 'end', 11, 'bold')
    s.text(310, 24, 'Starting at rest: v0 = 0 puts P1 on top of P0', 13, INK, 'middle', 'bold')
    s.text(310, 452, 'Red ring: P1 coincides with P0. B\'(0) = 3(P1 - P0) = (0, 0).', 11)
    s.save('curves-21-zero-start-velocity.svg', OUT)
    # quiz checks
    assert _velF(((6, 0), (4, 3), (2, 3), (0, 0)), 0) == (-6, 9)
    assert _velF(((6, 0), (4, 3), (2, 3), (0, 0)), 1) == (-6, -9)
    assert _bezF(((0, 0), (0, 4), (4, 4), (4, 0)), Fraction(1, 2)) == (2, 3)
    assert _bezF(((1, 1), (1, 5), (5, 5), (5, 1)), Fraction(1, 2)) == (3, 4)

def curves_lesson_22():
    # WE1: split a cubic at t = 1/4, exact fractions
    ps = ((0, 0), (0, 4), (8, 4), (8, 0))
    levels = _levelsF(ps, Fraction(1, 4))
    assert levels[1] == [(0, 1), (2, 4), (8, 3)]
    assert levels[2] == [(Fraction(1, 2), Fraction(7, 4)), (Fraction(7, 2), Fraction(15, 4))]
    assert levels[3] == [(Fraction(5, 4), Fraction(9, 4))]
    assert [len(l) for l in levels] == [4, 3, 2, 1]
    _split_pic(ps, Fraction(1, 4), 'curves-22-split-quarter.svg',
               'Splitting the cubic P0 (0, 0), P1 (0, 4), P2 (8, 4), P3 (8, 0) at t = 1/4. Level 1 points (0, 1), '
               '(2, 4), (8, 3); level 2 (1/2, 7/4), (7/2, 15/4); B(1/4) = (5/4, 9/4). The left edge is the first '
               'remainder piece and the right edge, bottom up, is the second',
               (-1, 9), (0, 6), 52,
               'First piece (blue): (0, 0), (0, 1), (1/2, 7/4), (5/4, 9/4). Second: (5/4, 9/4), (7/2, 15/4), (8, 3), (8, 0).')
    # WE2: split a quadratic at t = 1/3, exact fractions
    ps2 = ((0, 0), (3, 6), (6, 0))
    levels2 = _levelsF(ps2, Fraction(1, 3))
    assert levels2[1] == [(1, 2), (4, 4)] and levels2[2] == [(2, Fraction(8, 3))]
    assert [len(l) for l in levels2] == [3, 2, 1]
    _split_pic(ps2, Fraction(1, 3), 'curves-22-split-third-quad.svg',
               'Splitting the quadratic P0 (0, 0), P1 (3, 6), P2 (6, 0) at t = 1/3. '
               'Level 1: (1, 2), (4, 4). B(1/3) = (2, 8/3). First piece: (0, 0), (1, 2), (2, 8/3); '
               'second piece: (2, 8/3), (4, 4), (6, 0)',
               (-1, 7), (0, 7), 52,
               'First piece (blue): (0, 0), (1, 2), (2, 8/3). Second: (2, 8/3), (4, 4), (6, 0).')
    # WE3: recursive halves for drawing - piece and endpoint counts
    ps3 = ((0, 0), (1, 6), (7, 6), (8, 0))
    ends = [_bezF(ps3, Fraction(k, 4)) for k in range(5)]
    assert ends[1] == (Fraction(49, 32), Fraction(27, 8)) and ends[2] == (4, Fraction(9, 2))
    assert ends[3] == (Fraction(207, 32), Fraction(27, 8))
    lv = _levelsF(ps3, Fraction(1, 2))
    assert [len(l) for l in lv] == [4, 3, 2, 1] and lv[-1][0] == ends[2]
    first = [l[0] for l in lv]
    second = [l[-1] for l in reversed(lv)]
    assert first == [(0, 0), (Fraction(1, 2), 3), (Fraction(9, 4), Fraction(9, 2)), (4, Fraction(9, 2))]
    assert second[0] == (4, Fraction(9, 2)) and second[-1] == (8, 0)
    s = new_svg(640, 430, 'Drawing by recursive halving: split once at t = 1/2 (2 pieces), split each half (4 pieces). '
                          'The shared endpoints joining the 4 pieces are B(1/4) = (49/32, 27/8), B(1/2) = (4, 9/2) and '
                          'B(3/4) = (207/32, 27/8)')
    A = Axes(s, 90, 352, 44, (0, 9), (0, 7))
    A.poly([tuple(float(v) for v in p) for p in ps3], GREY, 2, close=False, dash='6 4')
    _drawcurve(A, ps3)
    A.poly([tuple(float(v) for v in p) for p in ends], ORANGE, 2.5, close=False)
    for p in ps3:
        A.dot(tuple(float(v) for v in p), PIX, 5.5)
    for p in ends:
        A.dot(tuple(float(v) for v in p), TRUE, 5.5)
    for p, lab in zip(ps3, ('P0 (0, 0)', 'P1 (1, 6)', 'P2 (7, 6)', 'P3 (8, 0)')):
        A.label(p, lab, 8, -10, PIX, 'start', 11, 'bold')
    A.label(tuple(float(v) for v in ends[1]), 'B(1/4) (1.53, 3.38)', -10, -14, TRUE, 'end', 11, 'bold')
    A.label(tuple(float(v) for v in ends[2]), 'B(1/2) (4, 4.5)', 0, -14, TRUE, 'middle', 11, 'bold')
    A.label(tuple(float(v) for v in ends[3]), 'B(3/4) (6.47, 3.38)', 10, 22, TRUE, 'start', 11, 'bold')
    s.text(320, 24, 'Split, split again: 1 piece, then 2, then 4, with 5 joining endpoints', 12, INK, 'middle', 'bold')
    s.text(320, 412, 'Orange: the 4 straight chords joining the 5 endpoints after two levels of halving.', 11)
    s.save('curves-22-recursive-halves.svg', OUT)
    # runnable-check numbers (asserted again in the lesson's own code block)
    assert [len(l) for l in _levelsF(((1, 2), (3, 8), (8, 9), (7, 3)), Fraction(1, 2))] == [4, 3, 2, 1]
    assert _levelsF(((1, 2), (3, 8), (8, 9), (7, 3)), Fraction(1, 2))[3] == [(Fraction(41, 8), 7)]
    # quiz check: point-to-segment distance case used in the quiz
    assert _bezF(((0, 0), (2, 0), (0, 2), (4, 4)), Fraction(1, 2)) == (Fraction(5, 4), Fraction(5, 4))
    assert sum(len(l) for l in _levelsF(((0, 0), (0, 4), (8, 4), (8, 0)), Fraction(1, 4))) == 10
    assert _levelsF(((0, 0), (3, 6), (6, 0)), Fraction(1, 3))[-1][0] == (2, Fraction(8, 3))

def _split_pic(ps, t, name, title, xr, yr, sc, footer):
    levels = _levelsF(ps, t)
    W = 60 + (xr[1] - xr[0]) * sc + 24
    H = 44 + (yr[1] - yr[0]) * sc + 56
    s = new_svg(W, H, title)
    A = Axes(s, 60, 44 + (yr[1] - yr[0]) * sc, sc, xr, yr)
    A.poly([tuple(float(v) for v in p) for p in ps], GREY, 2, close=False, dash='6 4')
    _drawcurve(A, ps)
    cols = [ORANGE, ACCENT]
    for li, lev in enumerate(levels[1:]):
        if len(lev) > 1:
            A.poly([tuple(float(v) for v in p) for p in lev], cols[li % 2], 2, close=False)
        for p in lev:
            A.dot(tuple(float(v) for v in p), cols[li % 2] if li < len(levels) - 1 else TRUE, 5)
    first = [l[0] for l in levels]
    second = [l[-1] for l in reversed(levels)]
    A.poly([tuple(float(v) for v in p) for p in first], PIX, 2.5, close=False)
    A.poly([tuple(float(v) for v in p) for p in second], TRUE, 2, close=False)
    for i, p in enumerate(ps):
        A.dot(tuple(float(v) for v in p), PIX, 5)
        A.label(tuple(float(v) for v in p), f'P{i} {_plab(p)}', 8, -8, PIX, 'start', 10, 'bold')
    b = levels[-1][0]
    A.label(tuple(float(v) for v in b), f'B {_plab_frac(b)}', 10, 20, TRUE, 'start', 11, 'bold')
    s.text(W / 2, 24, title.split('. ')[0], 12, INK, 'middle', 'bold')
    s.text(W / 2, H - 12, footer, 10)
    s.save(name, OUT)

def _coxF(i, k, t, knots):
    t = Fraction(t)
    if k == 1:
        return Fraction(1) if knots[i] <= t < knots[i + 1] else Fraction(0)
    total = Fraction(0)
    d1 = knots[i + k - 1] - knots[i]
    if d1:
        total += (t - knots[i]) / d1 * _coxF(i, k - 1, t, knots)
    d2 = knots[i + k] - knots[i + 1]
    if d2:
        total += (knots[i + k] - t) / d2 * _coxF(i + 1, k - 1, t, knots)
    return total

def _bspline_quad_point(ps_ctrl, knots, t):
    # uniform quadratic B-spline via the Cox-de Boor basis (exact fractions)
    ws = [_coxF(i, 3, t, knots) for i in range(len(ps_ctrl))]
    assert sum(ws) == 1
    return tuple(sum(w * Fraction(p[j]) for w, p in zip(ws, ps_ctrl)) for j in range(2)), ws

def _lagrange_basis(xs, x):
    x = Fraction(x)
    out = []
    for i, xi in enumerate(xs):
        num, den = Fraction(1), Fraction(1)
        for j, xj in enumerate(xs):
            if j != i:
                num *= x - xj
                den *= Fraction(xi) - xj
        out.append(num / den)
    return out

def _crF(ps, t):
    t = Fraction(t)
    p0, p1, p2, p3 = [tuple(Fraction(c) for c in p) for p in ps]
    out = []
    for j in range(2):
        v = Fraction(1, 2) * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t ** 2
                              + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3)
        out.append(v)
    return tuple(out)

def _hermiteF(p0, m0, p1, m1, t):
    t = Fraction(t)
    h00 = 2 * t ** 3 - 3 * t ** 2 + 1
    h10 = t ** 3 - 2 * t ** 2 + t
    h01 = -2 * t ** 3 + 3 * t ** 2
    h11 = t ** 3 - t ** 2
    return tuple(h00 * Fraction(p0[j]) + h10 * Fraction(m0[j]) + h01 * Fraction(p1[j]) + h11 * Fraction(m1[j]) for j in range(2))

def curves_lesson_23():
    # WE1: quadratic B-spline basis weights at t = 5/2 (Cox-de Boor by hand)
    knots = list(range(8))
    ctrl = ((0, 0), (2, 4), (5, 5), (7, 1), (10, 3))
    t = Fraction(5, 2)
    assert [_coxF(i, 1, t, knots) for i in range(3)] == [0, 0, 1]
    assert [_coxF(i, 2, t, knots) for i in range(3)] == [0, Fraction(1, 2), Fraction(1, 2)]
    assert [_coxF(i, 3, t, knots) for i in range(3)] == [Fraction(1, 8), Fraction(3, 4), Fraction(1, 8)]
    ws_all = [_coxF(i, 3, t, knots) for i in range(5)]
    assert ws_all == [Fraction(1, 8), Fraction(3, 4), Fraction(1, 8), 0, 0]
    pt = tuple(sum(w * Fraction(p[j]) for w, p in zip(ws_all, ctrl)) for j in range(2))
    assert pt == (Fraction(17, 8), Fraction(29, 8))
    s = new_svg(780, 400, 'Quadratic B-spline with control points (0, 0), (2, 4), (5, 5), (7, 1), (10, 3) on knots '
                          '0 to 7, at t = 2.5. By Cox-de Boor the active weights are 1/8 on P0, 6/8 on P1 and 1/8 '
                          'on P2, and the point is (17/8, 29/8) = (2.125, 3.625)')
    A = Axes(s, 50, 324, 40, (-1, 12), (0, 7))
    A.poly(ctrl, GREY, 2, close=False, dash='6 4')
    # the B-spline curve, sampled segment by segment in exact fractions
    samples = []
    for i in range(3):
        for k in range(21):
            u = Fraction(k, 20)
            tt = Fraction(i + 2) + u
            p, _w = _bspline_quad_point(ctrl, knots, tt)
            samples.append(p)
    d = 'M ' + ' L '.join(f'{A.X(float(x)):.1f} {A.Y(float(y)):.1f}' for x, y in samples)
    s.path(d, TRUE, 2.5)
    for i, p in enumerate(ctrl):
        A.dot(p, PIX, 5.5)
        A.label(p, f'P{i} {p}', -58 if i == 1 else 8, -8, PIX, 'start', 10, 'bold')
    pf = tuple(float(v) for v in pt)
    A.dot(pf, ORANGE, 7)
    A.label(pf, 't = 2.5: (17/8, 29/8)', 12, 26, ORANGE, 'start', 12, 'bold')
    A.seg((2.5, 0), (2.5, 4.2), ORANGE, 1.6, '5 4')
    x = 600
    s.text(x, 60, 'Weights at t = 2.5', 12, INK, 'start', 'bold')
    for i, (lab, w) in enumerate((('P0', Fraction(1, 8)), ('P1', Fraction(3, 4)), ('P2', Fraction(1, 8)))):
        y = 92 + i * 34
        s.rect(x, y - 12, float(w) * 110, 16, PIX)
        s.text(x + float(w) * 110 + 8, y, f'{lab}: {_frac_str(w)} = {float(w):.3f}', 11, INK, 'start', 'bold')
    s.text(390, 382, 'Only P0, P1, P2 are active at t = 2.5. The other two weights are 0 - that is local control.', 11)
    s.save('curves-23-bspline-weights.svg', OUT)
    # WE2: NURBS quarter-circle point at t = 1/2
    w1 = math.sqrt(2) / 2
    wts = [0.25 * 1, 0.5 * w1, 0.25 * 1]
    denom = sum(wts)
    assert abs(denom - (0.5 + w1 / 2)) < 1e-12
    nx = (wts[0] * 1 + wts[1] * 1 + wts[2] * 0) / denom
    ny = (wts[0] * 0 + wts[1] * 1 + wts[2] * 1) / denom
    assert abs(nx - w1) < 1e-12 and abs(ny - w1) < 1e-12 and abs(math.hypot(nx, ny) - 1) < 1e-12
    s = new_svg(560, 400, 'Rational quadratic (NURBS) quarter circle from (1, 0) through corner (1, 1) weighted '
                          '0.707 to (0, 1). At t = 1/2 the weighted point is (0.707, 0.707), exactly on the unit '
                          'circle. The plain Bezier bulges outside')
    A = Axes(s, 90, 340, 150, (0, 2), (0, 2))
    circ = [(math.cos(a), math.sin(a)) for a in [i * math.pi / 2 / 40 for i in range(41)]]
    A.poly(circ, GREY, 2, close=False)
    plain = [tuple(float(v) for v in _bezF(((1, 0), (1, 1), (0, 1)), Fraction(i, 40))) for i in range(41)]
    A.poly(plain, ACCENT, 2, close=False, dash='5 4')
    for p, lab in zip(((1, 0), (1, 1), (0, 1)), ('(1, 0) w = 1', '(1, 1) w = 0.707', '(0, 1) w = 1')):
        A.dot(p, PIX, 5.5)
    A.label((1, 0), '(1, 0) w = 1', 10, 16, PIX, 'start', 11, 'bold')
    A.label((1, 1), '(1, 1) w = 0.707', 10, -10, PIX, 'start', 11, 'bold')
    A.label((0, 1), '(0, 1) w = 1', -10, -10, PIX, 'end', 11, 'bold')
    A.dot((nx, ny), TRUE, 7)
    A.label((nx, ny), 't = 1/2: (0.707, 0.707)', 16, 28, TRUE, 'start', 12, 'bold')
    s.text(280, 26, 'The weight puts the midpoint exactly on the circle', 13, INK, 'middle', 'bold')
    s.text(280, 382, 'Grey: the true quarter circle. Green dashed: the plain Bezier, bulging out. Red: the NURBS point.', 11)
    s.save('curves-23-nurbs-point.svg', OUT)
    # WE3: Catmull-Rom midpoint of a segment
    ps = ((0, 0), (2, 4), (6, 4), (8, 0))
    mid = _crF(ps, Fraction(1, 2))
    assert mid == (4, Fraction(9, 2))
    assert _crF(ps, 0) == ps[1] and _crF(ps, 1) == ps[2]  # passes through both segment ends
    s = new_svg(640, 450, 'Catmull-Rom segment from P1 (2, 4) to P2 (6, 4) with neighbours P0 (0, 0) and P3 (8, 0). '
                          'At t = 1/2 the point is (4, 4.5): weights -1/16, 9/16, 9/16, -1/16 on P0 to P3')
    A = Axes(s, 60, 380, 48, (-1, 9), (-1, 6))
    A.seg(ps[0], ps[2], GREY, 1.6, '4 3')
    A.seg(ps[1], ps[3], GREY, 1.6, '4 3')
    samp = [tuple(float(v) for v in _crF(ps, Fraction(i, 40))) for i in range(41)]
    A.poly(samp, TRUE, 2.5, close=False)
    for i, p in enumerate(ps):
        A.dot(p, PIX, 6)
        off = ((8, 20), (-72, 20), (10, -12), (8, 20))[i]
        A.label(p, f'P{i} {p}', off[0], off[1], PIX, 'start', 11, 'bold')
    mf = tuple(float(v) for v in mid)
    A.dot(mf, ORANGE, 7)
    A.label(mf, 'midpoint (4, 4.5)', 10, -14, ORANGE, 'start', 12, 'bold')
    s.text(320, 24, 'Catmull-Rom passes through P1 and P2; the neighbours set the tangents', 12, INK, 'middle', 'bold')
    s.text(320, 430, 'Dashed: the tangent directions at P1 (toward P2 from P0) and at P2 (toward P3 from P1).', 11)
    s.save('curves-23-catmullrom-mid.svg', OUT)
    # WE4: Hermite with given tangents
    p0, m0, p1, m1 = (0, 0), (0, 6), (6, 0), (0, -6)
    hmid = _hermiteF(p0, m0, p1, m1, Fraction(1, 2))
    assert hmid == (3, Fraction(3, 2))
    bez = ((0, 0), (0, 2), (6, 2), (6, 0))
    assert _bezF(bez, Fraction(1, 2)) == hmid  # same curve as the Bezier with tangents/3
    s = new_svg(640, 450, 'Hermite curve from (0, 0) with tangent (0, 6) to (6, 0) with tangent (0, -6). At '
                          't = 1/2 the basis weights are 1/2, 1/8, 1/2, -1/8 and the point is (3, 1.5). The green '
                          'dots are the matching cubic Bezier controls (0, 2) and (6, 2)')
    A = Axes(s, 60, 380, 48, (-1, 8), (-3, 4))
    samp = [tuple(float(v) for v in _hermiteF(p0, m0, p1, m1, Fraction(i, 40))) for i in range(41)]
    A.poly(samp, TRUE, 2.5, close=False)
    varrow(A, p0, (p0[0] + m0[0] / 3, p0[1] + m0[1] / 3), GREY, 2, '5 4')
    varrow(A, p1, (p1[0] + m1[0] / 3, p1[1] + m1[1] / 3), GREY, 2, '5 4')
    varrow(A, p0, (p0[0] + m0[0] / 2, p0[1] + m0[1] / 2), ORANGE, 2.4)
    varrow(A, p1, (p1[0] + m1[0] / 2, p1[1] + m1[1] / 2), ORANGE, 2.4)
    for p, lab in ((p0, '(0, 0)'), (p1, '(6, 0)')):
        A.dot(p, PIX, 6)
        A.label(p, lab, 8, 20, PIX, 'start', 12, 'bold')
    for p in ((0, 2), (6, 2)):
        A.dot(p, ACCENT, 5)
    A.label((0, 2), 'Bezier control (0, 2) = P0 + m0/3', 12, -10, ACCENT, 'start', 10, 'bold')
    hf = tuple(float(v) for v in hmid)
    A.dot(hf, TRUE, 7)
    A.label(hf, 'H(1/2) = (3, 1.5)', 10, -12, TRUE, 'start', 12, 'bold')
    s.text(320, 24, 'Hermite: endpoints plus tangents. Orange arrows: half the tangents m0, m1.', 12, INK, 'middle', 'bold')
    s.text(320, 430, 'Grey dashed: m/3, landing on the matching Bezier controls (green). Same curve, two descriptions.', 11)
    s.save('curves-23-hermite-mid.svg', OUT)
    # WE5: Lagrange through 3 points at x = 1
    xs, ys = [0, 2, 4], [0, 6, 0]
    basis = _lagrange_basis(xs, 1)
    assert basis == [Fraction(3, 8), Fraction(3, 4), Fraction(-1, 8)] and sum(basis) == 1
    yv = sum(b * Fraction(y) for b, y in zip(basis, ys))
    assert yv == Fraction(9, 2)
    s = new_svg(720, 580, 'Lagrange quadratic through (0, 0), (2, 6) and (4, 0) at the fresh x = 1. The basis '
                          'values are 3/8, 3/4 and -1/8, adding to 1, and y = 4.5, so the point is (1, 4.5)')
    A = Axes(s, 60, 504, 40, (-1, 5), (-4, 8))
    samp = []
    for i in range(61):
        x = Fraction(-1, 2) + Fraction(i, 12)
        bb = _lagrange_basis(xs, x)
        samp.append((float(x), float(sum(b * Fraction(y) for b, y in zip(bb, ys)))))
    A.poly(samp, TRUE, 2.5, close=False)
    A.seg((1, -3.6), (1, 6.4), ORANGE, 1.8, '5 4')
    for p in ((0, 0), (2, 6), (4, 0)):
        A.dot(p, PIX, 6)
        A.label(p, f'{p}', 10, -10, PIX, 'start', 12, 'bold')
    A.dot((1, 4.5), ORANGE, 7)
    A.label((1, 4.5), 'x = 1 gives y = 4.5', 12, -8, ORANGE, 'start', 12, 'bold')
    A.label((1, -3.6), 'x = 1', 0, 20, ORANGE, 'middle', 11, 'bold')
    s.text(360, 24, 'One polynomial through all three points, evaluated at a fresh x', 13, INK, 'middle', 'bold')
    x = 380
    s.text(x, 60, 'Basis at x = 1', 12, INK, 'start', 'bold')
    for i, (b, y) in enumerate(zip(basis, ys)):
        s.text(x, 92 + i * 30, f'L{i}(1) = {_frac_str(b)}  x  y = {y}', 12, INK, 'start')
    s.text(x, 196, 'y = 3/8(0) + 3/4(6) - 1/8(0) = 4.5', 12, TRUE, 'start', 'bold')
    s.text(360, 560, 'Basis values always add to 1: 3/8 + 6/8 - 1/8 = 1. One middle value is negative at x = 1.', 11)
    s.save('curves-23-lagrange-x1.svg', OUT)
    # quiz checks (fresh numbers for lesson 23's worked problems)
    assert _crF(((0, 2), (2, 2), (4, 6), (6, 2)), Fraction(1, 2)) == (3, Fraction(17, 4))
    assert _hermiteF((0, 0), (4, 0), (4, 4), (0, 4), Fraction(1, 2)) == (Fraction(5, 2), Fraction(3, 2))
    assert _lagrange_basis([0, 1, 3], 2) == [Fraction(-1, 3), Fraction(1), Fraction(1, 3)]
    assert sum(_lagrange_basis([0, 1, 3], 2)) == 1
    assert sum(b * Fraction(y) for b, y in zip(_lagrange_basis([0, 1, 3], 2), (0, 3, 0))) == 3

def curves_lesson_24():
    # WE1: painter's algorithm - sort far to near, paint in that order
    polys = (('A', Fraction(1, 5), ((0, 0), (5, 0), (5, 4), (0, 4)), '#f59e0b'),
             ('B', Fraction(1, 2), ((3, 1), (8, 1), (8, 5), (3, 5)), '#3b82f6'),
             ('C', Fraction(4, 5), ((4, 3), (9, 3), (9, 7), (4, 7)), '#059669'))
    order = [name for name, _z, _c, _col in sorted(polys, key=lambda p: p[1])]
    assert order == ['A', 'B', 'C']
    s = new_svg(760, 500, 'Painter algorithm with three overlapping squares at depths A 0.2, B 0.5 and C 0.8 (larger '
                          'nearer). Sorted far to near, A then B then C is painted, and each nearer square covers the '
                          'farther ones where they overlap')
    A = Axes(s, 50, 444, 40, (-1, 11), (-1, 9))
    lab_at = {'A': (1.5, 1.0), 'B': (6.5, 1.8), 'C': (7.0, 5.5)}
    for name, z, corners, col in polys:  # draw in painter order: far first, near last on top
        A.poly(corners, col, 2, fill=col + '55')
    for name, z, corners, col in polys:
        A.label(lab_at[name], f'{name} z = {float(z):.1f}', 0, 4, INK, 'middle', 12, 'bold')
    x = 550
    s.text(x, 80, 'Depth table (larger = nearer)', 12, INK, 'start', 'bold')
    for i, (name, z, _c, _col) in enumerate(sorted(polys, key=lambda p: p[1])):
        s.text(x, 112 + i * 28, f'{i + 1}. {name}: z = {float(z)}', 12, INK, 'start')
    s.text(x, 210, 'Paint 1, then 2, then 3.', 12, TRUE, 'start', 'bold')
    s.text(x, 238, 'C covers B covers A', 11, INK, 'start')
    s.text(x, 296, 'Draw order: A, B, C.', 13, INK, 'start', 'bold')
    s.text(380, 24, 'Painter\'s algorithm: sort far to near, then paint back to front', 13, INK, 'middle', 'bold')
    s.text(380, 482, 'Each nearer square paints over the farther ones. The numbers 1, 2, 3 are the paint order.', 11)
    s.save('curves-24-painter-order.svg', OUT)
    # WE2: crossing polygons - no single painter order works
    def zA(x):
        return Fraction(4, 5) - Fraction(3, 5) * Fraction(x) / 7
    assert zA(0) == Fraction(4, 5) and zA(7) == Fraction(1, 5) and zA(Fraction(7, 2)) == Fraction(1, 2)
    assert zA(0) > Fraction(1, 2) > zA(7)  # A nearer than B on the left, farther on the right
    s = new_svg(660, 420, 'Two polygons crossing through each other. A slants from depth 0.8 on the left to 0.2 on the '
                          'right; B is flat at depth 0.5. On the left A is nearer, on the right B is nearer, and they '
                          'are equal at x = 3.5. No one painter order for whole polygons can be right everywhere')
    A = Axes(s, 60, 344, 50, (-1, 8), (0, 6))
    quadA = ((0, 1), (7, 1), (6, 5), (1, 5))
    rectB = ((0, 2), (7, 2), (7, 4), (0, 4))
    A.poly(quadA, '#f59e0b', 2, fill='#f59e0b44')
    A.poly(rectB, PIX, 2, fill='#3b82f655')
    left_piece = ((0, 1), (Fraction(7, 2), 1), (Fraction(7, 2), 5), (1, 5))
    A.poly([tuple(float(v) for v in p) for p in left_piece], '#f59e0b', 2.5, fill='#f59e0b')
    A.seg((Fraction(7, 2), 0), (Fraction(7, 2), 5.4), TRUE, 1.8, '5 4')
    A.label((Fraction(7, 2), 5.2), 'equal: x = 3.5', 0, -8, TRUE, 'middle', 11, 'bold')
    A.label((1.8, 4.5), 'A nearer', 0, 4, '#ffffff', 'middle', 12, 'bold')
    A.label((5.5, 2.9), 'B nearer', 0, 4, INK, 'middle', 12, 'bold')
    A.label((0.4, 0.55), 'A: z 0.8 to 0.2', 0, 4, ORANGE, 'start', 11, 'bold')
    A.label((5.4, 4.35), 'B: z = 0.5', 0, -8, INK, 'start', 11, 'bold')
    s.text(330, 24, 'Crossing polygons break the painter\'s algorithm', 13, INK, 'middle', 'bold')
    s.text(330, 402, 'Left of x = 3.5, A is in front. Right of it, B is in front. Splitting (or a z-buffer) is needed.', 11)
    s.save('curves-24-painter-crossing.svg', OUT)
    # WE3: z-buffer pixel by pixel along one row, both draw orders
    red = [Fraction(1, 5) + Fraction(1, 5) * x for x in range(4)]
    blue = [Fraction(1, 2)] * 4
    assert red == [Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(4, 5)]
    def run(first):
        buf = [Fraction(0)] * 4
        who = ['.'] * 4
        seq = [(red, 'R'), (blue, 'B')] if first == 'R' else [(blue, 'B'), (red, 'R')]
        for zs, ch in seq:
            for x in range(4):
                if zs[x] > buf[x]:
                    buf[x] = zs[x]
                    who[x] = ch
        return who, buf
    assert run('R')[0] == ['B', 'B', 'R', 'R'] and run('B')[0] == ['B', 'B', 'R', 'R']
    assert run('R')[1] == [Fraction(1, 2), Fraction(1, 2), Fraction(3, 5), Fraction(4, 5)]
    s = new_svg(660, 360, 'Z-buffer along one row of 4 pixels. Red depth rises 0.2, 0.4, 0.6, 0.8 left to right; blue '
                          'is flat at 0.5. The nearer wins at each pixel, giving blue, blue, red, red in either '
                          'draw order')
    cell = 110
    for x in range(4):
        cx = 70 + x * (cell + 16)
        winner = run('R')[0][x]
        col = TRUE if winner == 'R' else PIX
        s.rect(cx, 90, cell, 90, col, INK, 1.5)
        s.text(cx + cell / 2, 140, winner, 26, '#ffffff', 'middle', 'bold')
        s.text(cx + cell / 2, 74, f'x = {x}', 12, INK, 'middle', 'bold')
        s.text(cx + cell / 2, 206, f'red {float(red[x]):.1f}', 12, TRUE, 'middle')
        s.text(cx + cell / 2, 228, f'blue {float(blue[x]):.1f}', 12, PIX, 'middle')
        s.text(cx + cell / 2, 256, f'buffer {float(run("R")[1][x]):.1f}', 12, INK, 'middle', 'bold')
    s.text(330, 36, 'Pixel by pixel: the nearer depth wins, whichever polygon came first', 13, INK, 'middle', 'bold')
    s.text(330, 330, 'Left two pixels: blue 0.5 beats red 0.2 and 0.4. Right two: red 0.6 and 0.8 beat blue 0.5.', 11)
    s.save('curves-24-zbuffer-row.svg', OUT)
    # WE4: back-face test table, V into the scene
    V = (Fraction(0), Fraction(0), Fraction(-1))
    faces = (('front', (0, 0, 1)), ('back', (Fraction(3, 5), 0, Fraction(-4, 5))), ('edge-on', (1, 0, 0)))
    verdicts = []
    for name, N in faces:
        d = sum(Fraction(V[i]) * Fraction(N[i]) for i in range(3))
        verdicts.append(d)
    assert verdicts == [-1, Fraction(4, 5), 0]
    s = new_svg(680, 360, 'Back-face test with V = (0, 0, -1) pointing into the scene (larger z nearer). Front '
                          'normal (0, 0, 1) gives V dot N = -1 and is kept; back normal (0.6, 0, -0.8) gives 0.8 '
                          'and is culled; edge-on (1, 0, 0) gives 0')
    # schematic in the z-x plane: right = toward the camera (+z), up = +x
    panels = ((170, (1, 0), 'front', 'N = (0, 0, 1)', 'V·N = -1: keep', ACCENT),
              (400, (-0.8, 0.6), 'back', 'N = (0.6, 0, -0.8)', 'V·N = 0.8: cull', TRUE),
              (600, (0, 1), 'edge-on', 'N = (1, 0, 0)', 'V·N = 0: edge-on', INK))
    for cx, (dz, dx), name, nlab, verdict, col in panels:
        cy = 190
        s.line(cx - 55, cy - 70, cx - 55, cy + 70, INK, 5)  # the plate, seen edge-on in this schematic
        sarrow(s, cx - 55, cy, cx - 55 + dz * 85, cy - dx * 85, col, 3)
        s.text(cx, cy + 105, name, 13, col, 'middle', 'bold')
        s.text(cx, 64, nlab, 12, INK, 'middle', 'bold')
        s.text(cx, 348, verdict, 13, col, 'middle', 'bold')
    sarrow(s, 300, 90, 210, 90, ORANGE, 3)
    s.text(255, 74, 'V into the scene', 11, ORANGE, 'middle', 'bold')
    s.text(340, 30, 'Back-face test: discard when V · N > 0 (V points into the scene)', 13, INK, 'middle', 'bold')
    s.text(340, 336, '', 11)
    s.save('curves-24-backface-table.svg', OUT)
    # quiz checks
    assert Fraction(1920) * 1080 * 4 == 8294400  # 1080p, 4 bytes/depth (lesson text: about 8.3 MB)
    assert [n for n, _z in sorted((('A', Fraction(4, 5)), ('B', Fraction(1, 5)), ('C', Fraction(1, 2))), key=lambda p: p[1])] == ['B', 'C', 'A']

if __name__ == '__main__':
    dda_lesson_03()
    drift_lesson_04()
    bresenham_lesson_05()
    bresenham_lesson_06()
    midpoint_lesson_07()
    antialiasing_lesson_08()
    circle_lesson_09()
    polygon_lesson_10()
    vectors_lesson_11()
    vectors_lesson_12()
    vectors_lesson_13()
    curves_lesson_19()
    curves_lesson_20()
    curves_lesson_21()
    curves_lesson_22()
    curves_lesson_23()
    curves_lesson_24()
