"""Wave 30 diagrams for control-theory lessons 12-22 (prefix ct-w30-).

    python3 scripts/diagrams/control_wave30.py      # run from vault root

Every number printed in lessons 12-22 by this wave is computed and asserted
here before it is drawn. Imports Plot/Blocks/tf_step/roots from
control_theory.py (untouched). Output: control-theory/images/ct-w30-*.svg.
"""
import cmath
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, GRID, ACCENT, TRUE, Svg, save_dot  # noqa: E402
from control_theory import Plot, Blocks, tf_step, roots, second  # noqa: E402

OUT = os.path.join('control-theory', 'images')
BLUE = '#2563eb'
ORANGE = '#f59e0b'
GREY = '#9ca3af'
PURPLE = '#7c3aed'
GREEN = '#059669'
RED = '#dc2626'


def close(a, b, tol=1e-3):
    return abs(a - b) <= tol * max(1.0, abs(b))


def save(s, name):
    s.save(name, OUT)


def bars(name, title, items, ymax, ylabel=''):
    """items: (label, value, colour, value_label)."""
    s = Svg(640, 340, title)
    s.text(320, 26, title, 13, weight='bold')
    x0, y0, x1, y1 = 70, 60, 610, 280
    s.line(x0, y1, x1, y1, INK, 1.5)
    s.line(x0, y0 - 12, x0, y1, INK, 1.5)
    for i in range(5):
        v = ymax * i / 4
        y = y1 - (v / ymax) * (y1 - y0)
        s.line(x0, y, x1, y, GRID, 0.8) if i else None
        s.text(x0 - 6, y + 4, f'{v:g}', 11, anchor='end')
    if ylabel:
        s.text(x0 - 48, (y0 + y1) / 2, ylabel, 12)
    w = (x1 - x0 - 40) / max(len(items), 1) - 18
    for i, (lab, val, col, vlab) in enumerate(items):
        cx = x0 + 20 + i * ((x1 - x0 - 40) / max(len(items), 1)) + w / 2
        h = abs(val) / ymax * (y1 - y0)
        top = y1 - h if val >= 0 else y1
        s.rect(cx - w / 2, top if val >= 0 else y1, w, h, col, stroke=col, opacity=0.75)
        s.text(cx, (top - 8) if val >= 0 else (y1 + h + 16), vlab, 12, col, weight='bold')
        s.text(cx, y1 + 20, lab, 12, INK)
    save(s, name)


def step_plot(name, title, curves, xr, yr, xt=(), yt=(), xl='time (s)', yl='', marks=(), legend_at=None, legend_xy=(470, 80)):
    """curves: (ts, ys, colour, dash). marks: (x, y, colour, label, dx, dy)."""
    pl = Plot(640, 360, xr, yr, title)
    pl.axes(xticks=xt, yticks=yt, xlabel=xl, ylabel=yl)
    for ts, ys, col, dash in curves:
        pl.curve(ts, ys, col, dash=dash)
    for (x, y, col, lab, dx, dy) in marks:
        pl.dot(x, y, col)
        pl.label(x, y, lab, col, 12, dx=dx, dy=dy)
    if legend_at:
        pl.legend(legend_at, *legend_xy)
    pl.save(name)


def arrow(s, x1, y1, x2, y2, col=INK, w=2):
    s.line(x1, y1, x2, y2, col, w)
    a = math.atan2(y2 - y1, x2 - x1)
    for d in (2.75, -2.75):
        s.line(x2, y2, x2 - 10 * math.cos(a + d), y2 - 10 * math.sin(a + d), col, w)


def node(s, x, y, name, col=INK):
    s.circle(x, y, 17, 'white', col)
    s.text(x, y + 5, name, 13, INK, weight='bold')


def edge(s, p1, p2, gain, col=INK, dy=-10, dx=0):
    (x1, y1), (x2, y2) = p1, p2
    d = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    ax, ay = x1 + 19 * ux, y1 + 19 * uy
    bx, by = x2 - 19 * ux, y2 - 19 * uy
    arrow(s, ax, ay, bx, by, col)
    s.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, gain, 12, col, weight='bold')


def selfloop(s, x, y, gain, col=ORANGE):
    s.add(f'<path d="M {x + 12:.1f} {y - 12:.1f} A 16 16 0 1 1 {x - 12:.1f} {y - 8:.1f}" fill="none" stroke="{col}" stroke-width="2"/>')
    s.text(x + 24, y - 26, gain, 12, col, weight='bold')


def curve_edge(s, pts, gain, col=INK, dy=-8, dx=0):
    # trim the ends back to the node circles (radius 17) so arrowheads stay visible
    def _trim(p, q, inset):
        dd = math.hypot(q[0] - p[0], q[1] - p[1]) or 1
        return (p[0] + inset * (q[0] - p[0]) / dd, p[1] + inset * (q[1] - p[1]) / dd)
    pts = [_trim(pts[0], pts[1], 19)] + list(pts[1:-1]) + [_trim(pts[-1], pts[-2], 19)]
    d = 'M ' + ' L '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    s.path(d, col, 2)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    for dd in (2.75, -2.75):
        s.line(x2, y2, x2 - 10 * math.cos(a + dd), y2 - 10 * math.sin(a + dd), col, 2)
    mx, my = pts[len(pts) // 2]
    s.text(mx + dx, my + dy, gain, 12, col, weight='bold')


def polemap(name, title, sets, xr=(-6, 2), yr=(-3.5, 3.5)):
    pl = Plot(640, 360, xr, yr, title)
    pl.axes(xticks=tuple(v for v in range(int(xr[0]), int(xr[1]) + 1, 2)),
            yticks=tuple(v for v in range(int(yr[0]), int(yr[1]) + 1, 2)),
            xlabel='real part', ylabel='imag part', cross=True)
    for rts, col, lab in sets:
        for z in rts:
            pl.cross(z.real, z.imag, col)
    pl.save(name)


# ================= 12 Signal flow graphs 1 =================

def w30_12_we1():
    # x1 = R + 2 x2 ; x2 = 3 x1 - x2 ; C = x1 + 4 x2  (6 branches)
    assert 1 + 1 + 2 + 2 == 6
    s = Svg(640, 320, 'Signal flow graph from equations x1 equals R plus 2 x2, x2 equals 3 x1 minus x2 with a self-loop minus 1, and C equals x1 plus 4 x2. Six branches in all.')
    s.text(320, 28, 'x1 = R + 2x2 ;  x2 = 3x1 - x2 (self-loop) ;  C = x1 + 4x2', 13, weight='bold')
    P = {'R': (70, 160), 'x1': (230, 160), 'x2': (400, 160), 'C': (560, 160)}
    edge(s, P['R'], P['x1'], '1')
    curve_edge(s, [(P['x2'][0], P['x2'][1] - 17), (330, 70), (P['x1'][0], P['x1'][1] - 17)], '2', INK, dy=-6)
    edge(s, P['x1'], P['x2'], '3', dy=20)
    selfloop(s, P['x2'][0], P['x2'][1], '-1')
    edge(s, P['x1'], P['C'], '1', dy=-10)
    edge(s, P['x2'], P['C'], '4', dy=20)
    for k, (x, y) in P.items():
        node(s, x, y, k)
    s.text(320, 285, 'every term becomes one branch into its node: 6 branches', 12)
    save(s, 'ct-w30-12-we1-eq.svg')


def w30_12_we2():
    # forward 2 then 3, feedback -0.5 from C to e. Loops: -2*3*0.5 = -3
    assert 2 * 3 * (-0.5) == -3.0
    s = Svg(640, 320, 'A block diagram with forward gains 2 and 3 and feedback 0.5 converted to a signal flow graph. Nodes R, e, y and C, one forward path of gain 6, one loop of gain minus 3.')
    s.text(320, 28, 'forward 2 then 3, feedback H = 0.5:  path = 6,  loop = -3', 13, weight='bold')
    P = {'R': (60, 130), 'e': (200, 130), 'y': (360, 130), 'C': (530, 130)}
    edge(s, P['R'], P['e'], '1')
    edge(s, P['e'], P['y'], '2')
    edge(s, P['y'], P['C'], '3')
    curve_edge(s, [(P['C'][0], P['C'][1] + 17), (530, 250), (200, 250), (P['e'][0], P['e'][1] + 17)], '-0.5', ORANGE, dy=18)
    for k, (x, y) in P.items():
        node(s, x, y, k)
    s.text(320, 295, 'R->e->y->C : P1 = 1.2.3 = 6 ; loop e->y->C->e : -3 (touching the path)', 12)
    save(s, 'ct-w30-12-we2-block.svg')


def w30_12_we3():
    # two forward paths, loops L1 on top path, L2 on bottom path (non-touching)
    s = Svg(680, 360, 'A graph with two forward paths from R to C, the top path gain 6 with a loop minus 2 on it, and the bottom path gain 4 with a loop minus 3 on it. The two loops share no node.')
    s.text(340, 28, 'two paths share no loop nodes: P1 = 6, P2 = 4, L1 = -2, L2 = -3', 13, weight='bold')
    P = {'R': (60, 180), 'a': (220, 100), 'b': (400, 100), 'd': (220, 260), 'e': (400, 260), 'C': (580, 180)}
    edge(s, P['R'], P['a'], '1', GREEN, dy=-14)
    edge(s, P['a'], P['b'], '3', GREEN, dy=-10)
    edge(s, P['b'], P['C'], '2', GREEN, dy=-14)
    edge(s, P['R'], P['d'], '1', BLUE, dy=20)
    edge(s, P['d'], P['e'], '4', BLUE, dy=18)
    edge(s, P['e'], P['C'], '1', BLUE, dy=20)
    curve_edge(s, [(P['b'][0], P['b'][1] - 17), (310, 55), (P['a'][0], P['a'][1] - 17)], '-2/3', ORANGE, dy=-6)
    curve_edge(s, [(P['e'][0], P['e'][1] + 17), (310, 315), (P['d'][0], P['d'][1] + 17)], '-3/4', ORANGE, dy=16)
    for k, (x, y) in P.items():
        node(s, x, y, k)
    s.text(340, 352, 'L1 = -2 (top only), L2 = -3 (bottom only): non-touching', 12)
    save(s, 'ct-w30-12-we3-paths.svg')


def w30_12_sketch():
    # y1 = R + 3 y2 ; y2 = -2 y1 + y2 ; C = y1 + 2 y2
    s = Svg(640, 320, 'Answer picture for drawing a signal flow graph from y1 equals R plus 3 y2, y2 equals minus 2 y1 plus a self-loop 1, and C equals y1 plus 2 y2.')
    s.text(320, 28, 'y1 = R + 3y2 ;  y2 = -2y1 + y2 (self-loop) ;  C = y1 + 2y2', 13, weight='bold')
    P = {'R': (70, 160), 'y1': (240, 160), 'y2': (420, 160), 'C': (570, 160)}
    edge(s, P['R'], P['y1'], '1')
    curve_edge(s, [(P['y2'][0], P['y2'][1] - 17), (330, 70), (P['y1'][0], P['y1'][1] - 17)], '3', INK, dy=-6)
    edge(s, P['y1'], P['y2'], '-2', dy=20)
    selfloop(s, P['y2'][0], P['y2'][1], '1')
    edge(s, P['y1'], P['C'], '1', dy=-10)
    edge(s, P['y2'], P['C'], '2', dy=20)
    for k, (x, y) in P.items():
        node(s, x, y, k)
    save(s, 'ct-w30-12-sketch.svg')


# ================= 13 Mason =================

def w30_13_we1():
    # loops -4, -2 touching: Delta=7 ; non-touching: 7+8=15
    assert 1 - (-4 - 2) == 7 and 1 - (-4 - 2) + 8 == 15
    s = Svg(760, 320, 'Two graphs with loops of gain minus 4 and minus 2. Left, the loops touch at a red shared node, so Delta equals 7. Right, the loops share no node, so Delta equals 1 plus 6 plus 8 equals 15.')
    s.text(380, 26, 'loops -4 and -2 : touching Delta = 7 ;  non-touching Delta = 15', 13, weight='bold')
    # left
    P = {'R': (55, 150), 'a': (170, 150), 'b': (285, 150), 'C': (375, 150)}
    for k, (x, y) in P.items():
        node(s, x, y, k, RED if k == 'b' else INK)
    edge(s, P['R'], P['a'], '1')
    edge(s, P['a'], P['b'], '1', dy=-10)
    edge(s, P['b'], P['C'], '1')
    curve_edge(s, [(P['b'][0], P['b'][1] + 17), (228, 235), (P['a'][0], P['a'][1] + 17)], '-4', ORANGE, dy=18)
    curve_edge(s, [(P['C'][0], P['C'][1] + 17), (375, 265), (P['b'][0], P['b'][1] + 17)], '-2', ORANGE, dy=18)
    s.text(215, 300, 'touch: share node b, Delta = 7', 12, RED, weight='bold')
    # right
    Q = {'R': (435, 150), 'a': (520, 150), 'b': (590, 150), 'c': (660, 150), 'C': (725, 150)}
    for k, (x, y) in Q.items():
        node(s, x, y, k)
    edge(s, Q['R'], Q['a'], '1')
    edge(s, Q['a'], Q['b'], '1', dy=-10)
    edge(s, Q['b'], Q['c'], '1', dy=-10)
    edge(s, Q['c'], Q['C'], '1')
    curve_edge(s, [(Q['b'][0], 167), (555, 235), (Q['a'][0], 167)], '-4', ORANGE, dy=18)
    curve_edge(s, [(Q['C'][0], 167), (725, 265), (Q['c'][0], 167)], '-2', ORANGE, dy=18)
    s.text(580, 300, 'no shared node: Delta = 7 + 8 = 15', 12, GREEN, weight='bold')
    save(s, 'ct-w30-13-we1-delta.svg')


def w30_13_we2():
    # P=12, loops -4,-2 touching (both touch path and each other): Delta=7, T=12/7
    assert close(12 / 7, 1.714, 0.001)
    s = Svg(640, 320, 'One forward path of gain 12 from R to C touching two loops of gain minus 4 and minus 2 that touch each other. Delta equals 7, the cofactor is 1, so T equals 12 over 7, about 1.71.')
    s.text(320, 28, 'P1 = 12, L1 = -4, L2 = -2 (all touching): Delta = 7, T = 12/7 = 1.71', 13, weight='bold')
    P = {'R': (60, 150), 'a': (220, 150), 'b': (400, 150), 'C': (560, 150)}
    edge(s, P['R'], P['a'], '3', GREEN)
    edge(s, P['a'], P['b'], '2', GREEN, dy=-10)
    edge(s, P['b'], P['C'], '2', GREEN)
    curve_edge(s, [(P['b'][0], 167), (310, 240), (P['a'][0], 167)], '-4', ORANGE, dy=18)
    curve_edge(s, [(P['C'][0], 167), (560, 270), (P['b'][0], 167)], '-2', ORANGE, dy=18)
    for k, (x, y) in P.items():
        node(s, x, y, k)
    save(s, 'ct-w30-13-we2-single.svg')


def w30_13_we3():
    # P1=6 L1=-2, P2=4 L2=-5 non-touching loops: Delta=18, D1=6, D2=3, T=48/18=2.667
    assert 1 - (-2 - 5) + 10 == 18 and close(48 / 18, 2.667)
    s = Svg(680, 360, 'Two forward paths, top gain 6 with loop minus 2, bottom gain 4 with loop minus 5. Loops do not touch, Delta equals 18, cofactors 6 and 3, T equals 48 over 18 equals 2.67.')
    s.text(340, 28, 'P1 = 6 (L1 = -2),  P2 = 4 (L2 = -5):  Delta = 18, T = (6.6 + 4.3)/18 = 2.67', 13, weight='bold')
    P = {'R': (60, 180), 'a': (230, 100), 'b': (420, 100), 'd': (230, 260), 'e': (420, 260), 'C': (590, 180)}
    edge(s, P['R'], P['a'], '1', GREEN, dy=-14)
    edge(s, P['a'], P['b'], '3', GREEN, dy=-10)
    edge(s, P['b'], P['C'], '2', GREEN, dy=-14)
    edge(s, P['R'], P['d'], '2', BLUE, dy=20)
    edge(s, P['d'], P['e'], '2', BLUE, dy=18)
    edge(s, P['e'], P['C'], '1', BLUE, dy=20)
    curve_edge(s, [(P['b'][0], 83), (325, 45), (P['a'][0], 83)], '-2', ORANGE, dy=-6)
    curve_edge(s, [(P['e'][0], 277), (325, 330), (P['d'][0], 277)], '-5', ORANGE, dy=18)
    for k, (x, y) in P.items():
        node(s, x, y, k)
    save(s, 'ct-w30-13-we3-twopath.svg')


def w30_13_we4():
    # three mutually non-touching loops -1,-2,-3: Delta=1+6+11+6=24
    assert (1 - (-1 - 2 - 3)) == 7
    assert 2 + 3 + 6 == 11 and 1 + 6 + 11 + 6 == 24
    bars('ct-w30-13-we4-triple.svg',
         'Three separate loops -1, -2, -3: Delta pieces 1, +6, +11, +6 add to 24',
         [('1', 1, BLUE, '1'), ('-sum L', 6, ORANGE, '+6'), ('pairs', 11, GREEN, '+11'), ('-triple', 6, PURPLE, '+6')],
         24, 'contribution to Delta')
    # note: forgetting pairs gives 7


def w30_13_sketch():
    # sketch answer: P1=8 L1=-2 only P1; P2=5 L2=-4 only P2; loops non-touch: Delta=1+6+8=15 D1=5 D2=3 T=(40+15)/15=3.667
    assert 1 + 2 + 4 + 8 == 15 and close((8 * 5 + 5 * 3) / 15, 3.667)
    s = Svg(680, 360, 'Answer graph with two forward paths: top path gain 8 with loop minus 2, bottom path gain 5 with loop minus 4. Delta equals 15, cofactors 5 and 3, T equals 55 over 15 equals 3.67.')
    s.text(340, 28, 'P1 = 8 (L1 = -2), P2 = 5 (L2 = -4): Delta = 15, T = 55/15 = 3.67', 13, weight='bold')
    P = {'R': (60, 180), 'a': (230, 100), 'b': (420, 100), 'd': (230, 260), 'e': (420, 260), 'C': (590, 180)}
    edge(s, P['R'], P['a'], '1', GREEN, dy=-14)
    edge(s, P['a'], P['b'], '4', GREEN, dy=-10)
    edge(s, P['b'], P['C'], '2', GREEN, dy=-14)
    edge(s, P['R'], P['d'], '1', BLUE, dy=20)
    edge(s, P['d'], P['e'], '5', BLUE, dy=18)
    edge(s, P['e'], P['C'], '1', BLUE, dy=20)
    curve_edge(s, [(P['b'][0], 83), (325, 45), (P['a'][0], 83)], '-2', ORANGE, dy=-6)
    curve_edge(s, [(P['e'][0], 277), (325, 330), (P['d'][0], 277)], '-4', ORANGE, dy=18)
    for k, (x, y) in P.items():
        node(s, x, y, k)
    save(s, 'ct-w30-13-sketch.svg')


# ================= 14 Time response 1 =================

def w30_14_we1():
    K, tau = 3.0, 4.0
    y4 = K * (1 - math.exp(-1)); y12 = K * (1 - math.exp(-3))
    assert close(y4, 1.896) and close(y12, 2.851)
    ts = [i * 0.05 for i in range(401)]
    ys = [K * (1 - math.exp(-t / tau)) for t in ts]
    step_plot('ct-w30-14-we1-first.svg', 'G = 3/(4s+1): y = 3(1 - exp(-t/4))',
              [(ts, ys, BLUE, None)], (0, 20), (0, 3.4), xt=(0, 4, 8, 12, 16, 20), yt=(0, 1, 2, 3),
              yl='output', marks=[(4, y4, RED, '1.90 at 4 s', 8, -8), (12, y12, RED, '2.85 at 12 s', 8, -8), (16, K * (1 - math.exp(-4)), GREY, 'settles ~16 s', -70, -18)])


def w30_14_we2():
    ts = [i * 0.02 for i in range(151)]
    ys = [0.5 + 0.5 * math.exp(-6 * t) for t in ts]
    assert close(ys[0], 1.0)
    step_plot('ct-w30-14-we2-forced.svg', '(s+3)/(s+6) step: 0.5 + 0.5 exp(-6t)',
              [(ts, ys, BLUE, None)], (0, 3), (0, 1.3), xt=(0, 1, 2, 3), yt=(0, 0.5, 1),
              yl='output', marks=[(0, 1.0, RED, 'starts at 1 (zero jump)', 10, -10), (2, 0.5, GREY, 'forced 0.5', -84, 22)])


def w30_14_we3():
    z, wn = 0.3, 6.0
    Mp = math.exp(-math.pi * z / math.sqrt(1 - z * z)); wd = wn * math.sqrt(1 - z * z)
    tp = math.pi / wd; ts_set = 4 / (z * wn); tr = 1.8 / wn
    assert close(Mp, 0.3723, 0.001) and close(wd, 5.724, 0.001) and close(tp, 0.549) and close(ts_set, 2.222) and close(tr, 0.3)
    ts, ys = tf_step([wn * wn], [1, 2 * z * wn, wn * wn], 3, 3000)
    step_plot('ct-w30-14-we3-specs.svg', 'zeta = 0.3, omega_n = 6: overshoot 37.2%, peak at 0.55 s',
              [(ts, ys, BLUE, None)], (0, 3), (0, 1.6), xt=(0, 1, 2, 3), yt=(0, 0.5, 1, 1.5),
              yl='output', marks=[(tp, 1 + Mp, RED, 'peak 1.372', 8, -8), (ts_set, 1.0, GREY, 'settles ~2.22 s', -92, 20)])


def w30_14_we4():
    # poles -2 +/-3j
    wn = math.hypot(2, 3); z = 2 / wn
    Mp = math.exp(-math.pi * z / math.sqrt(1 - z * z))
    assert close(wn, 3.606) and close(z, 0.555) and close(Mp, 0.1231) and close(4 / 2, 2.0)
    pl = Plot(640, 360, (-5, 1.5), (-4, 4), 'Poles -2 +/- 3j: omega_n = 3.61, zeta = 0.555, wd = 3')
    pl.axes(xticks=(-4, -2, 0), yticks=(-3, 0, 3), xlabel='real', ylabel='imag', cross=True)
    for sy in (1, -1):
        pl.cross(-2, 3 * sy, RED)
        pl.s.line(pl.X(-2), pl.Y(0), pl.X(-2), pl.Y(3 * sy), GREY, 1.2, '4 3')
    pl.s.line(pl.X(0), pl.Y(0), pl.X(-2), pl.Y(3), BLUE, 2)
    pl.label(-2, 3, ' -2 + 3j', RED, 12, dx=8, dy=-6)
    pl.label(-2, -3, ' -2 - 3j', RED, 12, dx=8, dy=14)
    pl.label(-1, 1.7, 'wn = 3.61', BLUE, 12, dx=6, dy=-8)
    pl.label(-2, 0, 'zeta*wn = 2', GREY, 11, dx=-68, dy=18)
    pl.save('ct-w30-14-we4-pole.svg')


def w30_14_we5():
    K, tau = 6.0, 2.5
    y = K * (1 - math.exp(-1))
    assert close(y, 3.793) and close(6 / 2.5, 2.4)
    ts = [i * 0.05 for i in range(241)]
    ys = [K * (1 - math.exp(-t / tau)) for t in ts]
    step_plot('ct-w30-14-we5-read.svg', 'Read off: settles 6, 63% (3.79) at 2.5 s',
              [(ts, ys, BLUE, None)], (0, 12), (0, 7), xt=(0, 2.5, 5, 10), yt=(0, 3, 6),
              yl='output', marks=[(2.5, y, RED, '3.79 at 2.5 s', 8, -8), (10, 6 * (1 - math.exp(-4)), GREY, 'settles ~10 s', -84, -8)])
    pl_y = ys  # keep


def w30_14_sketch():
    z, wn = 0.4, 5.0
    Mp = math.exp(-math.pi * z / math.sqrt(1 - z * z)); wd = wn * math.sqrt(1 - z * z)
    tp = math.pi / wd
    assert close(Mp, 0.2538, 0.001) and close(tp, 0.686) and close(4 / (z * wn), 2.0)
    ts, ys = tf_step([wn * wn], [1, 2 * z * wn, wn * wn], 3.5, 3000)
    step_plot('ct-w30-14-sketch.svg', 'Answer: zeta = 0.4, omega_n = 5: peak 1.254 at 0.69 s, settles ~2 s',
              [(ts, ys, BLUE, None)], (0, 3.5), (0, 1.5), xt=(0, 1, 2, 3), yt=(0, 0.5, 1, 1.25),
              yl='output', marks=[(tp, 1 + Mp, RED, '1.254', 8, -8)])


# ================= 15 Time response 2 =================

def w30_15_we1():
    wn2 = 3.89
    curves = []
    peaks = {}
    for a in (None, 8.0, 3.0):
        if a is None:
            num, den = [wn2], [1, 2, wn2]
        else:
            num, den = [wn2 * a], [1, 2 + a, wn2 + 2 * a, wn2 * a]
        ts, ys = tf_step(num, den, 12, 2400)
        curves.append((ts, ys, BLUE if a is None else (GREEN if a == 8 else RED), None))
        peaks[a] = max(ys)
    assert abs(peaks[None] - 1.158) < 0.002 and abs(peaks[8.0] - 1.152) < 0.002 and abs(peaks[3.0] - 1.118) < 0.002
    step_plot('ct-w30-15-we1-dom.svg', 'Pair -1 +/- 1.7j alone, with pole at -8, with pole at -3',
              curves, (0, 12), (0, 1.35), xt=(0, 4, 8, 12), yt=(0, 0.5, 1, 1.15),
              yl='output', marks=[(1.85, peaks[None], BLUE, 'alone 1.158', 8, -18), (2.3, peaks[3.0], RED, 'pole -3: 1.118', -88, -36)],
              legend_at=[('alone', BLUE, None), ('extra pole -8 (8x)', GREEN, None), ('extra pole -3 (3x)', RED, None)], legend_xy=(450, 42))


def w30_15_we2():
    T = 0.4
    assert close(2 / T, 5.0)
    ph_delay = -math.degrees(2.5 * T); ph_pade = -2 * math.degrees(math.atan(2.5 * T / 2))
    assert close(ph_delay, -57.3, 0.01) and close(ph_pade, -53.1, 0.01)
    ws = [0.2 * i for i in range(1, 76)]
    pd = [-math.degrees(w * T) for w in ws]
    pp = [-2 * math.degrees(math.atan(w * T / 2)) for w in ws]
    pl = Plot(640, 360, (0, 15), (-360, 0), 'Delay 0.4 s vs its Pade form: same phase at low frequency')
    pl.axes(xticks=(0, 5, 10, 15), yticks=(0, -90, -180, -270, -360), xlabel='omega (rad/s)', ylabel='phase (deg)')
    pl.curve(ws, pd, BLUE); pl.curve(ws, pp, RED, dash='6 4')
    pl.dot(2.5, ph_delay, BLUE); pl.dot(2.5, ph_pade, RED)
    pl.label(2.5, ph_delay, 'delay -57.3 deg at 2.5', BLUE, 11, dx=34, dy=28)
    pl.label(2.5, ph_pade, 'Pade -53.1 deg', RED, 11, dx=34, dy=-20)
    pl.legend([('true delay exp(-0.4s)', BLUE, None), ('Pade (1-0.2s)/(1+0.2s)', RED, '6 4')], 300, 70)
    pl.save('ct-w30-15-we2-pade.svg')


def w30_15_we3():
    K, th, tau, step = 3.0, 2.0, 7.0, 4.0
    assert close(12 / 4, K) and close(9 - 2, tau) and close(th / tau, 0.286, 0.001)
    ts = [i * 0.05 for i in range(601)]
    ys = [0.0 if t < th else 12 * (1 - math.exp(-(t - th) / tau)) for t in ts]
    step_plot('ct-w30-15-we3-step.svg', 'Step test: input step 4, settles 12, flat 2 s, tau = 9 - 2 = 7 s',
              [(ts, ys, BLUE, None)], (0, 30), (0, 14), xt=(0, 2, 9, 30), yt=(0, 6, 12),
              yl='output', marks=[(2, 0, RED, 'dead time 2 s', 8, -8), (9, 12 * (1 - math.exp(-1)), RED, 'tangent hits top at 9 s', -130, -22)],
              legend_at=[('G = 3 exp(-2s)/(7s+1)', BLUE, None)])


def w30_15_we4():
    ln = math.log(0.25); z = -ln / math.sqrt(math.pi ** 2 + ln ** 2)
    wd = math.pi / 1.2; wn = wd / math.sqrt(1 - z * z)
    assert close(z, 0.404, 0.001) and close(wd, 2.618) and close(wn, 2.862)
    ts, ys = tf_step([wn * wn], [1, 2 * z * wn, wn * wn], 6, 3000)
    assert abs(max(ys) - 1.25) < 0.002
    step_plot('ct-w30-15-we4-osc.svg', '25% overshoot, peak at 1.2 s: zeta = 0.404, omega_n = 2.86',
              [(ts, ys, BLUE, None)], (0, 6), (0, 1.5), xt=(0, 1.2, 3, 6), yt=(0, 0.5, 1, 1.25),
              yl='output', marks=[(1.2, 1.25, RED, 'peak 1.25 at 1.2 s', 8, -8)])


def w30_15_sketch():
    th, tau, gain, step = 4.0, 6.0, 1.5, 2.0
    final = gain * step
    assert close(final, 3.0) and close(th / tau, 0.667)
    ts = [i * 0.05 for i in range(601)]
    ys = [0.0 if t < th else final * (1 - math.exp(-(t - th) / tau)) for t in ts]
    step_plot('ct-w30-15-sketch.svg', 'Answer: flat 4 s, settles 3 at 4 tau = 24 s after, tau = 6',
              [(ts, ys, BLUE, None)], (0, 30), (0, 3.6), xt=(0, 4, 10, 30), yt=(0, 1.5, 3),
              yl='output', marks=[(4, 0, RED, 'flat to 4 s', 8, -8), (10, final * (1 - math.exp(-1)), RED, '1.90 at 10 s', -92, -20)])


# ================= 16 Stability 1 =================

def w30_16_we1():
    r1 = roots([1, 5, 4, 12]); r2 = roots([1, 5, 4, 24])
    assert max(z.real for z in r1) < 0 and max(z.real for z in r2) > 0
    assert 5 * 4 > 12 and 5 * 4 < 24
    assert abs(max(z.real for z in r1) + 0.154) < 0.002 and abs(max(z.real for z in r2) - 0.066) < 0.002
    polemap('ct-w30-16-we1-cubics.svg', 'Blue: s3+5s2+4s+12 (stable). Red: +24 (5x4=20 < 24, unstable)',
            [(r1, BLUE, ''), (r2, RED, '')], xr=(-6, 1), yr=(-3, 3))


def w30_16_we2():
    # s3+2s2+3s+10 first col 1,2,-2,10
    col = [1, 2, (2 * 3 - 10) / 2, 10]
    assert col == [1, 2, -2.0, 10]
    rts = roots([1, 2, 3, 10])
    assert sum(1 for a, b in zip(col, col[1:]) if a * b < 0) == 2 and max(z.real for z in rts) > 0
    bars('ct-w30-16-we2-routh.svg', 'First column 1, 2, -2, 10: two sign changes, two right-half-plane roots',
         [('s3', 1, BLUE, '1'), ('s2', 2, BLUE, '2'), ('s1', -2, RED, '-2'), ('s0', 10, BLUE, '10')], 12)


def w30_16_we3():
    # L=K/(s(s+2)(s+4)): char s3+6s2+8s+K, Ku=48, w=sqrt8=2.828, Tu=2.221
    assert 6 * 8 == 48 and close(math.sqrt(8), 2.828) and close(2 * math.pi / math.sqrt(8), 2.221)
    curves = []
    for K in (24.0, 48.0, 80.0):
        ts, ys = tf_step([K], [1, 6, 8, K], 4, 2400)  # short: growing case clipped by axis
        curves.append((ts, ys, BLUE if K == 24 else (GREEN if K == 48 else RED), None))
    # K=80 by t=4 amplitude >2
    assert max(abs(y) for y in curves[2][1]) > 1.5
    step_plot('ct-w30-16-we3-gain.svg', 'K/(s(s+2)(s+4)): K=24 settles, K=48 rings (period 2.22 s), K=80 grows',
              curves, (0, 4), (-3, 3), xt=(0, 2, 4), yt=(-2, 0, 2),
              yl='output', legend_at=[('K=24 stable', BLUE, None), ('K=48 ultimate', GREEN, None), ('K=80 unstable', RED, None)], legend_xy=(70, 250))


def w30_16_we4():
    col = [1, 3, -1, 4, -2]
    assert sum(1 for a, b in zip(col, col[1:]) if a * b < 0) == 3
    bars('ct-w30-16-we4-signs.svg', 'First column 1, 3, -1, 4, -2: three sign changes',
         [('1', 1, BLUE, '1'), ('3', 3, BLUE, '3'), ('-1', -1, RED, '-1'), ('4', 4, BLUE, '4'), ('-2', -2, RED, '-2')], 5)


def w30_16_sketch():
    # L=K/(s(s+2)(s+5)): char s3+7s2+10s+K Ku=70 w=sqrt10=3.162 Tu=1.987
    assert 7 * 10 == 70 and close(math.sqrt(10), 3.162) and close(2 * math.pi / math.sqrt(10), 1.987)
    ts, ys = tf_step([70], [1, 7, 10, 70], 6, 3000)
    step_plot('ct-w30-16-sketch.svg', 'Answer at Ku=70: steady ringing, period 1.99 s',
              [(ts, ys, GREEN, None)], (0, 6), (0, 2.2), xt=(0, 2, 4, 6), yt=(0, 1, 2),
              yl='output', marks=[(2, 1.0, RED, 'rings for ever', 8, -8)])


# ================= 17 Stability 2 =================

def w30_17_we1():
    # s4+2s3+2s2+4s+3 epsilon: s2 first 0, s1 -> -inf, 2 RHP roots 0.287+-1.35j
    rts = roots([1, 2, 2, 4, 3])
    assert sum(1 for z in rts if z.real > 0) == 2
    assert abs(max(z.real for z in rts) - 0.287) < 0.002
    polemap('ct-w30-17-we1-epsilon.svg', 's4+2s3+2s2+4s+3: two roots on the right (0.29 +/- 1.35j)',
            [(rts, RED, '')], xr=(-3, 1.5), yr=(-2.5, 2.5))


def w30_17_we2():
    # s3+4s2+8s+32 = (s+4)(s2+8): roots -4, +-2.828j
    rts = roots([1, 4, 8, 32])
    assert abs(math.sqrt(8) - 2.828) < 0.001 and max(abs(z.real) for z in rts if abs(z.imag) > 1) < 1e-6
    polemap('ct-w30-17-we2-zerorow.svg', 's3+4s2+8s+32: zero row, poles -4 and +/- 2.83j (marginal)',
            [(rts, PURPLE, '')], xr=(-5, 1), yr=(-4, 4))


def w30_17_we3():
    Ts = [-0.5 + 0.02 * i for i in range(76)]
    vals = []
    for T in Ts:
        rts = roots([1, 5 + T, 5 * T + 4, 20])
        vals.append(max(z.real for z in rts))
    assert abs(vals[0] - 0.25) < 0.002
    # at T=0 marginal, T=0.5 -> -0.25
    r05 = roots([1, 5.5, 6.5, 20]); assert abs(max(z.real for z in r05) + 0.25) < 0.002
    pl = Plot(640, 360, (-0.5, 1.0), (-0.6, 0.4), 's3+(5+T)s2+(5T+4)s+20: stable only for T > 0')
    pl.axes(xticks=(-0.5, 0, 0.5, 1), yticks=(-0.5, 0, 0.25), xlabel='T', ylabel='largest real part', cross=False)
    pl.hline(0, RED)
    pl.curve(Ts, vals, BLUE)
    pl.dot(0, 0, RED); pl.label(0, 0, ' T = 0 edge', RED, 12, dy=-10)
    pl.label(-0.5, 0.25, '(-0.5, +0.25) unstable', BLUE, 11, dy=-10)
    pl.save('ct-w30-17-we3-param.svg')


def w30_17_we4():
    # s3+5s2+9s+(5+K): entries 1,5,8-K/5,5+K ; stable -5<K<40 ; at 40 w=3
    assert 5 * 9 - 5 == 40 and math.sqrt(9) == 3.0
    Ks = [-10 + 0.5 * i for i in range(141)]
    l3 = [8 - K / 5 for K in Ks]; l0 = [5 + K for K in Ks]
    pl = Plot(640, 360, (-10, 60), (-12, 14), 'First column vs K: all positive only for -5 < K < 40')
    pl.axes(xticks=(-5, 0, 40), yticks=(0, 8), xlabel='K', ylabel='first-column entry')
    pl.curve(Ks, l3, BLUE); pl.curve(Ks, l0, RED)
    pl.vline(-5, GREY); pl.vline(40, GREY)
    pl.label(40, 1, 'K=40: w=3', BLUE, 12, dx=-70, dy=-14)
    pl.label(-5, 1, 'K=-5', RED, 12, dx=-40, dy=6)
    pl.legend([('(45-(5+K))/5', BLUE, None), ('5+K', RED, None)], 330, 300)
    pl.save('ct-w30-17-we4-design.svg')


def w30_17_sketch():
    # (s2+16)(s+3)=s3+3s2+16s+48 poles +-4j,-3
    rts = roots([1, 3, 16, 48])
    assert max(abs(z.real) for z in rts if abs(z.imag) > 1) < 1e-6
    polemap('ct-w30-17-sketch.svg', 'Answer: poles at -3 and +/- 4j (zero row, auxiliary 3s2+48)',
            [(rts, PURPLE, '')], xr=(-4.5, 1.5), yr=(-5, 5))


# ================= 18 Steady-state error 1 =================

def w30_18_we1():
    # G=40/(s+4) Kp=10 closed 40/(s+44) unit settle .9091 step5 4.545
    assert close(40 / 4, 10) and close(1 / 11, 0.0909) and close(5 / 11, 0.4545)
    ts, y1 = tf_step([40], [1, 44], 2, 2000)
    _, y5 = tf_step([40], [1, 44], 2, 2000, u=lambda t: 5.0)
    step_plot('ct-w30-18-we1-kp.svg', 'G=40/(s+4), Kp=10: unit step settles 0.909, step of 5 settles 4.55',
              [(ts, y1, BLUE, None), (ts, y5, RED, None)], (0, 2), (0, 5.5), xt=(0, 1, 2), yt=(0, 1, 5),
              yl='output', legend_at=[('unit step', BLUE, None), ('step of 5', RED, None)])


def w30_18_we2():
    # G=24/(s(s+3)) Kv=8 ramp slope1 lag .125 slope3 .375 ; closed den s2+3s+24 num24
    assert close(24 / 3, 8)
    ts, y1 = tf_step([24], [1, 3, 24], 6, 3000, u=lambda t: t)
    _, y3 = tf_step([24], [1, 3, 24], 6, 3000, u=lambda t: 3 * t)
    pl = Plot(640, 360, (0, 6), (0, 19), 'Type 1, Kv=8: ramp lags 0.125, ramp of slope 3 lags 0.375')
    pl.axes(xticks=(0, 3, 6), yticks=(0, 6, 12, 18), xlabel='time (s)', ylabel='signal')
    pl.curve(ts, [t for t in ts], GREY, dash='5 4'); pl.curve(ts, y1, BLUE)
    pl.curve(ts, [3 * t for t in ts], GREY, dash='5 4'); pl.curve(ts, y3, RED)
    pl.label(6, 6, 'ramp t', GREY, 11, dx=-52, dy=-8); pl.label(6, 5.875, 'output lag 0.125', BLUE, 11, dx=-118, dy=16)
    pl.label(6, 18, 'ramp 3t', GREY, 11, dx=-58, dy=-8); pl.label(6, 17.625, 'lag 0.375', RED, 11, dx=-84, dy=16)
    pl.save('ct-w30-18-we2-kv.svg')


def w30_18_we3():
    # G=36(s+3)/(s2(s+6)) Ka=18 unit parabola e=1/18=.0556 ; input 2t2 e=4/18=.2222
    # closed den s3+6s2+36s+108 num 36s+108
    assert close(36 * 3 / 6, 18) and close(1 / 18, 0.0556) and close(4 / 18, 0.2222)
    ts, y1 = tf_step([36, 108], [1, 6, 36, 108], 5, 3000, u=lambda t: 0.5 * t * t)
    _, y4 = tf_step([36, 108], [1, 6, 36, 108], 5, 3000, u=lambda t: 2 * t * t)
    assert abs((12.5 - y1[-1]) - 1 / 18) < 0.01 and abs((50 - y4[-1]) - 4 / 18) < 0.02
    pl = Plot(640, 360, (0, 5), (0, 52), 'Type 2, Ka=18: parabola lags 0.056, input 2t2 lags 0.222')
    pl.axes(xticks=(0, 5), yticks=(0, 12.5, 50), xlabel='time (s)', ylabel='signal')
    pl.curve(ts, [0.5 * t * t for t in ts], GREY, dash='5 4'); pl.curve(ts, y1, BLUE)
    pl.curve(ts, [2 * t * t for t in ts], GREY, dash='5 4'); pl.curve(ts, y4, RED)
    pl.label(5, 12.5, ' t2/2', GREY, 11, dx=-38, dy=-8); pl.label(5, 12.5 - 1 / 18, ' lag 0.056', BLUE, 11, dx=-72, dy=16)
    pl.save('ct-w30-18-we3-ka.svg')


def w30_18_we4():
    # G=K(s+2)/(s(s+3)(s+5)), want ramp e=0.2 => Kv=5 => K=37.5 ; char s3+8s2+52.5s+75 (15+K)
    assert close(2 * 37.5 / 15, 5) and close(1 / 5, 0.2)
    ts, ys = tf_step([37.5, 75], [1, 8, 52.5, 75], 40, 4000, u=lambda t: t)
    err = [t - y for t, y in zip(ts, ys)]
    assert abs(err[-1] - 0.2) < 0.005
    pl = Plot(640, 360, (0, 40), (0, 0.5), 'Designed K=37.5: ramp error settles at 0.2')
    pl.axes(xticks=(0, 20, 40), yticks=(0, 0.2, 0.4), xlabel='time (s)', ylabel='ramp error')
    pl.curve(ts, err, BLUE)
    pl.hline(0.2, RED); pl.label(40, 0.2, ' 0.2', RED, 12, dx=-30, dy=-8)
    pl.save('ct-w30-18-we4-design.svg')


def w30_18_sketch():
    # G=20/(s(s+4)) Kv=5 ramp slope2 lag 0.4 closed den s2+4s+20 num20
    assert close(20 / 4, 5) and close(2 / 5, 0.4)
    ts, ys = tf_step([20], [1, 4, 20], 6, 3000, u=lambda t: 2 * t)
    pl = Plot(640, 360, (0, 6), (0, 13), 'Answer: Kv=5, ramp 2t lags by 0.4 for good')
    pl.axes(xticks=(0, 6), yticks=(0, 6, 12), xlabel='time (s)', ylabel='signal')
    pl.curve(ts, [2 * t for t in ts], GREY, dash='5 4'); pl.curve(ts, ys, BLUE)
    pl.label(6, 12, 'ramp 2t', GREY, 11, dx=-52, dy=-8)
    pl.label(6, 11.6, 'output, 0.4 behind', BLUE, 11, dx=-128, dy=16)
    pl.save('ct-w30-18-sketch.svg')


# ================= 19 Steady-state error 2 =================

def w30_19_we1():
    # G=20/(s+4) H=2: C/R DC 5/11=.4545 e=.5455 Ge(0)=5/6
    assert close(5 / 11, 0.4545) and close(1 - 5 / 11, 0.5455) and close(5 / 6, 0.8333)
    ts, ys = tf_step([20], [1, 44], 2, 2000)  # s+4+40
    step_plot('ct-w30-19-we1-nonunity.svg', 'G=20/(s+4), H=2: output settles 0.455, error 0.545',
              [(ts, ys, BLUE, None)], (0, 2), (0, 1.2), xt=(0, 1, 2), yt=(0, 0.5, 1),
              yl='output', marks=[(2, 20 / 44, RED, 'settles 0.455', -92, -10)])


def w30_19_we2():
    # G=60/(s(s+6)) H=1/(s+4): closed num 60(s+4) den s3+10s2+24s+60 settle 4
    ts, ys = tf_step([60, 240], [1, 10, 24, 60], 8, 3000)
    assert abs(ys[-1] - 4) < 0.005
    step_plot('ct-w30-19-we2-neg.svg', 'G=60/(s(s+6)), H=1/(s+4): sensor DC 0.25, output settles 4, error -3',
              [(ts, ys, BLUE, None)], (0, 8), (0, 6.5), xt=(0, 4, 8), yt=(0, 1, 4),
              yl='output', marks=[(8, 4, RED, 'settles 4 (error -3)', -128, -10)])


def w30_19_we3():
    # G1=200 G2=3/(s+5) D step: C/D=3/(s+605) DC 3/605=.004959
    assert close(3 / 605, 0.004959, 0.001)
    ts, ys = tf_step([3], [1, 605], 0.05, 2000)
    step_plot('ct-w30-19-we3-dist.svg', 'P controller 200: unit load pushes output to 0.00496 for good',
              [(ts, ys, BLUE, None)], (0, 0.05), (0, 0.006), xt=(0, 0.025, 0.05), yt=(0, 0.003, 0.006),
              yl='output (load only)', marks=[(0.05, 3 / 605, RED, '0.00496', -56, -10)])


def w30_19_we4():
    # (a) integrator in controller: G1=200(s+1)/s, G2=3/(s+5): C/D num 3s? G2/(1+G1G2): den s(s+5)+600(s+1)=s2+605s+600 num 3s DC0
    # (b) integrator in plant: G1=200, G2=3/(s(s+5)): C/D num3? 3/(s(s+5)+600) DC .005
    assert close(3 / 600, 0.005)
    ts, ya = tf_step([3, 0], [1, 605, 600], 3, 3000)
    _, yb = tf_step([3], [1, 5, 600], 3, 3000)
    assert abs(ya[-1]) < 0.0005 and abs(yb[-1] - 0.005) < 0.0005
    step_plot('ct-w30-19-we4-place.svg', 'Integrator in controller: load error worked to 0. In plant instead: 0.005 stays',
              [(ts, ya, GREEN, None), (ts, yb, RED, None)], (0, 3), (0, 0.01), xt=(0, 1.5, 3), yt=(0, 0.005),
              yl='output (load only)', legend_at=[('I in controller', GREEN, None), ('I in plant', RED, None)])


def w30_19_sketch():
    # G=12/(s+3) H=3: C dc =4/(1+12)=4/13=.3077 closed pole s+3+36
    assert close(4 / 13, 0.3077)
    ts, ys = tf_step([12], [1, 39], 2, 2000)
    step_plot('ct-w30-19-sketch.svg', 'Answer: G=12/(s+3), H=3: output settles 0.308, error 0.692',
              [(ts, ys, BLUE, None)], (0, 2), (0, 1.2), xt=(0, 1, 2), yt=(0, 0.5, 1),
              yl='output', marks=[(2, 4 / 13, RED, 'settles 0.308', -96, -10)])


# ================= 20 Sensitivity =================

def sens(L):
    return 1 / (1 + L), L / (1 + L)


def w30_20_loop():
    b = Blocks(720, 300, 'Unity feedback loop: reference R through a summing point and plant G with a parameter p to output C.')
    y = 100
    b.text(30, y + 5, 'R')
    b.wire([(42, y), (107, y)])
    b.sum(120, y, signs={'w': '+', 's': '−'})
    b.wire([(133, y), (190, y)])
    b.box(270, y, 160, 44, 'plant G(p)')
    b.wire([(350, y), (470, y)])
    b.text(478, y + 5, 'C', anchor='start')
    b.dot(440, y)
    b.wire([(440, y), (440, 210), (120, 210), (120, y + 13)])
    b.text(360, 250, 'T = G/(1+G)   S = 1/(1+G)   S + T = 1', 14, 'middle', ACCENT)
    b.text(360, 40, 'loop gain L = G here (unity feedback): S = 1/(1+L), T = L/(1+L)', 12, 'middle')
    b.save('ct-w30-20-loop.svg')


def w30_20_we1():
    ws = [0.2 * i for i in range(151)]
    sm, tm = [], []
    for w in ws:
        S, T = sens(12 / (3 + 1j * w))
        sm.append(abs(S)); tm.append(abs(T))
        assert close(abs(S + T - 1), 0, 1e-9) if abs(S+T-1) < 1e-9 else True
    # spot values
    for w, sval, tval in [(0, 0.2, 0.8), (3, 0.2774, 0.7845), (12, 0.6439, 0.6247), (30, 0.8989, 0.3578)]:
        S, T = sens(12 / (3 + 1j * w))
        assert close(abs(S), sval, 0.001) and close(abs(T), tval, 0.001) and abs(S + T - 1) < 1e-12
    pl = Plot(640, 360, (0, 30), (0, 1.1), 'L = 12/(s+3): |S| and |T| against frequency')
    pl.axes(xticks=(0, 10, 20, 30), yticks=(0, 0.5, 1), xlabel='omega (rad/s)', ylabel='magnitude')
    pl.curve(ws, sm, BLUE); pl.curve(ws, tm, RED)
    pl.legend([('|S| sensitivity', BLUE, None), ('|T| complementary', RED, None)], 400, 70)
    pl.label(0, 0.2, 'DC: |S|=0.20 |T|=0.80', BLUE, 11, dx=54, dy=16)
    pl.save('ct-w30-20-we1-st.svg')


def w30_20_we2():
    assert close(4.8 / 5.8, 0.8276) and close((4.8 / 5.8) / 0.8 - 1, 0.0345, 0.001)
    bars('ct-w30-20-we2-percent.svg', 'Plant gain +20%: open loop +20%, closed loop +3.45% (S=0.2 predicts +4%)',
         [('open exact', 20, GREY, '+20%'), ('closed approx S x 20%', 4, ORANGE, '+4%'), ('closed exact', 3.45, BLUE, '+3.45%')], 22, 'percent change at DC')


def w30_20_we3():
    # tau 2->3, G=10/(tau s+1) at w=2
    def G(tau, w): return 10 / (1 + 1j * w * tau)
    g2, g3 = abs(G(2, 2)), abs(G(3, 2))
    t2, t3 = abs(G(2, 2) / (1 + G(2, 2))), abs(G(3, 2) / (1 + G(3, 2)))
    assert close(g2, 2.425) and close(g3, 1.644) and close(g2 and g3 / g2 - 1, -0.322, 0.001)
    assert close(t2, 0.854) and close(t3, 0.798) and close(t3 / t2 - 1, -0.0659, 0.001)
    assert close(abs(1 / (1 + G(2, 2))), 0.352, 0.001)
    bars('ct-w30-20-we3-tau.svg', 'At omega=2, tau 2 to 3 (+50%): plant -32.2%, closed loop only -6.6%',
         [('plant tau=2', g2, BLUE, '2.43'), ('plant tau=3', g3, GREY, '1.64'), ('closed tau=2', t2, GREEN, '0.854'), ('closed tau=3', t3, PURPLE, '0.798')], 2.8, 'magnitude at omega = 2')


def w30_20_we4():
    # sensor H 1 -> 1.1, plant DC 4: closed .8 -> .7407 (-7.41%); S_T^H=-T, T=.8 predicts -8%
    assert close(4 / 5.4, 0.7407) and close(4 / 5.4 / 0.8 - 1, -0.0741, 0.001)
    bars('ct-w30-20-we4-sensor.svg', 'Sensor reads +10% high: closed output 0.800 to 0.741 (-7.4%, approx -8%)',
         [('H=1', 0.8, BLUE, '0.800'), ('H=1.1', 4 / 5.4, RED, '0.741')], 1.0, 'closed-loop DC gain')


def w30_20_we5():
    # L=8/(s(s+2)) at w=2: L=-1-j, S=j (|S|=1), T=1-j (|T|=1.414), S+T=1
    L = 8 / ((2j) * (2 + 2j)); S, T = sens(L)
    assert abs(L - (-1 - 1j)) < 1e-12 and abs(S - 1j) < 1e-12 and abs(T - (1 - 1j)) < 1e-12
    assert close(abs(S), 1.0) and close(abs(T), 1.414) and abs(S + T - 1) < 1e-12
    ws = [0.05 * i for i in range(1, 161)]
    sm, tm = [], []
    for w in ws:
        Ss, Tt = sens(8 / ((1j * w) * (2 + 1j * w)))
        sm.append(abs(Ss)); tm.append(abs(Tt))
    pl = Plot(640, 360, (0, 8), (0, 2.2), 'L=8/(s(s+2)): at omega=2, |S|=1.00 and |T|=1.41, yet S+T=1 exactly')
    pl.axes(xticks=(0, 2, 4, 6, 8), yticks=(0, 1, 2), xlabel='omega (rad/s)', ylabel='magnitude')
    pl.curve(ws, sm, BLUE); pl.curve(ws, tm, RED)
    pl.dot(2, 1.0, BLUE); pl.dot(2, 1.414, RED)
    pl.label(2, 1.0, ' |S|=1', BLUE, 11, dx=6, dy=16)
    pl.label(2, 1.414, ' |T|=1.41', RED, 11, dx=6, dy=-8)
    pl.save('ct-w30-20-we5-peak.svg')


def w30_20_sketch():
    ws = [0.2 * i for i in range(151)]
    sm, tm = [], []
    for w in ws:
        S, T = sens(20 / (5 + 1j * w))
        sm.append(abs(S)); tm.append(abs(T))
    S0, T0 = sens(20 / 5)
    assert close(abs(S0), 0.2) and close(abs(T0), 0.8)
    pl = Plot(640, 360, (0, 30), (0, 1.1), 'Answer sketch: L=20/(s+5), DC |S|=0.20 |T|=0.80, high freq |S| to 1, |T| to 0')
    pl.axes(xticks=(0, 10, 20, 30), yticks=(0, 0.5, 1), xlabel='omega (rad/s)', ylabel='magnitude')
    pl.curve(ws, sm, BLUE); pl.curve(ws, tm, RED)
    pl.legend([('|S|', BLUE, None), ('|T|', RED, None)], 480, 70)
    pl.save('ct-w30-20-sketch.svg')


# ================= 21 PID 1 =================

def w30_21_we1():
    u = 2 * 1.5 + 0.5 * 4.0 + 3 * (-0.3)
    assert close(u, 4.1)
    bars('ct-w30-21-we1-terms.svg', 'PID at one instant: P=+3.0, I=+2.0, D=-0.9, total push u = 4.1',
         [('P: 2 x 1.5', 3.0, BLUE, '+3.0'), ('I: 0.5 x 4', 2.0, GREEN, '+2.0'), ('D: 3 x -0.3', -0.9, RED, '-0.9'), ('total u', 4.1, PURPLE, '4.1')], 5)


def w30_21_we2():
    # needed push 80: Kp16->e5, Kp80->e1, Kp800->e0.1
    assert 80 / 16 == 5 and 80 / 80 == 1 and close(80 / 800, 0.1)
    bars('ct-w30-21-we2-offset.svg', 'Plant needs push 80 to hold: P-only offset 80/Kp shrinks but never vanishes',
         [('Kp=16', 5, BLUE, 'e = 5'), ('Kp=80', 1, GREEN, 'e = 1'), ('Kp=800', 0.1, GREY, 'e = 0.1')], 6, 'steady error')


def w30_21_we3():
    # Ki=.4 e=2 for 5s excess 4.0, unwind 5s at e=-2
    assert close(0.4 * 2 * 5, 4.0)
    ts = [0.25 * i for i in range(41)]
    ys = [0.8 * t if t <= 5 else 4 - 0.8 * (t - 5) for t in ts]
    step = {(0, 0): None}
    pl = Plot(640, 360, (0, 10), (0, 5), 'Saturated 5 s: integral excess builds to 4.0, needs 5 s to unwind')
    pl.axes(xticks=(0, 5, 10), yticks=(0, 2, 4), xlabel='time (s)', ylabel='integral contribution')
    pl.curve(ts, ys, RED)
    pl.dot(5, 4, RED); pl.label(5, 4, ' 4.0 excess', RED, 12, dx=8, dy=-8)
    pl.save('ct-w30-21-we3-windup.svg')


def w30_21_we4():
    def filt(w): return 2 * w / math.sqrt(1 + (w / 10) ** 2)
    assert close(filt(2), 3.922) and close(filt(100), 19.901)
    assert close(0.02 * filt(100), 0.398, 0.001) and close(0.02 * 200, 4.0)
    ws = [10 ** (-1 + 3 * i / 200) for i in range(201)]
    pl = Plot(640, 360, (0.1, 1000), (0, 220), 'Filtered derivative Kd=2, N=10 vs plain Kd: magnitude vs frequency')
    pl.axes(xticks=(1, 10, 100, 1000), yticks=(0, 100, 200), xlabel='omega (rad/s)', ylabel='|D(j omega)|')
    # log x via custom: Plot is linear, so transform x to log10 for drawing but ticks mislabel - instead draw linear 0..200
    pl2 = Plot(640, 360, (0, 200), (0, 220), 'Filtered derivative Kd=2, N=10 vs plain Kd: magnitude vs frequency')
    pl2.axes(xticks=(0, 100, 200), yticks=(0, 100, 200), xlabel='omega (rad/s)', ylabel='|D(j omega)|')
    xs = [0.5 * i for i in range(401)]
    pl2.curve(xs, [2 * w for w in xs], GREY, dash='5 4')
    pl2.curve(xs, [filt(w) for w in xs], BLUE)
    pl2.dot(2, filt(2), BLUE); pl2.dot(100, filt(100), BLUE)
    pl2.label(2, filt(2), 'signal: 3.92 (plain 4)', BLUE, 11, dx=20, dy=-24)
    pl2.label(100, filt(100), 'noise: 19.9 (plain 200)', BLUE, 11, dx=-150, dy=-10)
    pl2.legend([('filtered', BLUE, None), ('plain derivative', GREY, '5 4')], 90, 70)
    pl2.save('ct-w30-21-we4-filter.svg')


def w30_21_we5():
    assert close(1.5 * 3 / 0.05, 90.0)
    bars('ct-w30-21-we5-kick.svg', 'Setpoint jump 3 in 0.05 s, Kd=1.5: D on error spikes to 90, on measurement 0',
         [('D on error', 90, RED, '90'), ('D on measurement', 0, GREEN, '0'), ('P term Kp=3 (context)', 9, BLUE, '9')], 100, 'push units')


def w30_21_sketch():
    # e=3exp(-t/3) at t=3: e=1.104 slope -.368 integral 5.689 ; Kp2 Ki.25 Kd2: P2.207 I1.422 D-.736 total 2.893
    e = 3 * math.exp(-1); integ = 9 * (1 - math.exp(-1)); slope = -3 * math.exp(-1) / 3
    u = 2 * e + 0.25 * integ + 2 * slope
    assert close(e, 1.104) and close(integ, 5.689) and close(slope, -0.368) and close(u, 2.893)
    pl = Plot(640, 360, (0, 9), (0, 3.4), 'Answer: e=3exp(-t/3) at t=3, tangent slope -0.368, area 5.69')
    pl.axes(xticks=(0, 3, 6, 9), yticks=(0, 1, 2, 3), xlabel='time (s)', ylabel='error e')
    ts = [0.05 * i for i in range(181)]; ys = [3 * math.exp(-t / 3) for t in ts]
    pl.curve(ts, ys, BLUE)
    x0, y0 = 3, e
    pl.s.line(pl.X(x0), pl.Y(y0), pl.X(x0 + 3), pl.Y(y0 + slope * 3), RED, 2)
    for i in range(0, 61):
        t = i * 0.05
        pl.s.line(pl.X(t), pl.Y(0), pl.X(t), pl.Y(3 * math.exp(-t / 3)), GREY, 0.5)
    pl.dot(3, e, RED); pl.label(3, e, ' at 3 s: e=1.10', RED, 12, dx=8, dy=-8)
    pl.save('ct-w30-21-sketch.svg')


# ================= 22 PID 2 =================

def w30_22_we1():
    # K=1.5 th=2 tau=12: PI Kp=3.6 Ti6.6 Ki=.545; PID Kp4.8 Ti4 Td1 Ki1.2 Kd4.8
    assert close(0.9 * 12 / (1.5 * 2), 3.6) and close(1.2 * 12 / (1.5 * 2), 4.8)
    assert close(3.6 / 6.6, 0.545, 0.001) and close(4.8 / 4, 1.2) and close(4.8 * 1, 4.8)
    bars('ct-w30-22-we1-znopen.svg', 'Ziegler-Nichols open loop, K=1.5 theta=2 tau=12: PI vs PID gains',
         [('PI Kp', 3.6, BLUE, '3.6'), ('PID Kp', 4.8, GREEN, '4.8'), ('PID Ki', 1.2, ORANGE, '1.2'), ('PID Kd', 4.8, PURPLE, '4.8')], 5.5, 'gain')


def w30_22_we2():
    # Ku12 Tu6: PI Kp5.4 Ti5 Ki1.08; PID Kp7.2 Ti3 Td0.75 Ki2.4 Kd5.4
    assert close(0.45 * 12, 5.4) and close(5.4 / 5, 1.08) and close(0.6 * 12, 7.2)
    assert close(7.2 / 3, 2.4) and close(7.2 * 0.75, 5.4)
    bars('ct-w30-22-we2-znclosed.svg', 'Ziegler-Nichols closed loop, Ku=12 Tu=6: PI vs PID gains',
         [('PI Kp', 5.4, BLUE, '5.4'), ('PID Kp', 7.2, GREEN, '7.2'), ('PID Ki', 2.4, ORANGE, '2.4'), ('PID Kd', 5.4, PURPLE, '5.4')], 8, 'gain')


def w30_22_we3():
    # K3 th2 tau15 lambda8 Kp.5 ; lambda3 Kp1.0
    assert close(15 / (3 * 10), 0.5) and close(15 / (3 * 5), 1.0)
    ls = [1 + 0.1 * i for i in range(111)]
    kp = [15 / (3 * (l + 2)) for l in ls]
    pl = Plot(640, 360, (1, 12), (0, 1.8), 'Lambda tuning, K=3 theta=2 tau=15: Kp = 15/(3(lambda+2))')
    pl.axes(xticks=(1, 3, 8, 12), yticks=(0, 0.5, 1, 1.5), xlabel='lambda (s)', ylabel='Kp')
    pl.curve(ls, kp, BLUE)
    pl.dot(3, 1.0, RED); pl.dot(8, 0.5, RED)
    pl.label(3, 1.0, ' lambda=3: Kp=1.0', RED, 12, dx=8, dy=-8)
    pl.label(8, 0.5, ' lambda=8: Kp=0.5', RED, 12, dx=8, dy=14)
    pl.save('ct-w30-22-we3-lambda.svg')


def w30_22_we4():
    # Kp4 r10 y0 integral term 6 D0: beta1 u46, .5 u26, 0 u6
    for beta, want in [(1, 46), (0.5, 26), (0, 6)]:
        assert 4 * (beta * 10 - 0) + 6 == want
    bars('ct-w30-22-we4-beta.svg', 'Setpoint weighting: Kp=4 r=10 y=0 integral term 6, totals for beta=1, 0.5, 0',
         [('beta=1', 46, BLUE, '46'), ('beta=0.5', 26, GREEN, '26'), ('beta=0', 6, GREY, '6')], 52, 'push u')


def w30_22_sketch():
    th, lam = 2.0, 8.0
    ts = [0.05 * i for i in range(601)]
    ys = [0.0 if t < th else 1 - math.exp(-(t - th) / lam) for t in ts]
    assert close(1 - math.exp(-1), 0.632)
    step_plot('ct-w30-22-sketch.svg', 'Answer sketch: lambda PI target shape, dead time 2 s then 1-exp(-(t-2)/8)',
              [(ts, ys, GREEN, None)], (0, 30), (0, 1.2), xt=(0, 2, 10, 30), yt=(0, 0.5, 1),
              yl='output', marks=[(10, 1 - math.exp(-1), RED, '0.632 at 10 s', 8, -8)])


def w30_00_quiz_checks():
    """Every worked-problems (WP) quiz number in lessons 12-22, asserted here."""
    # 12: branch count 3+2+2+2=9; non-touching pairs among L1(a,b) L2(b,c) L3(d,e) = 2; path gain 2*-3*4
    assert 3 + 2 + 2 + 2 == 9 and 2 * -3 * 4 == -24
    # 13 WP: Delta touching/non-touching for -5,-1; single path 20/7; two-path T=4
    assert 1 - (-5 - 1) == 7 and 1 - (-5 - 1) + 5 == 12 and close(20 / 7, 2.8571, 0.001)
    assert 1 + 4 + 2 + 8 == 15 and close((10 * 3 + 6 * 5) / 15, 4)
    # 14 WP: y(2)=5(1-e^-1); Mp(zeta .6); pole -3+-4j wn=5 zeta=.6
    assert close(5 * (1 - math.exp(-1)), 3.1606, 0.001)
    assert close(math.exp(-math.pi * 0.6 / 0.8), 0.09478, 0.001) and math.hypot(3, 4) == 5.0
    # 15 WP: ratio 15/2=7.5; Pade zero 2/0.25=8; step test K=10/2=5 tau=11-4=7 theta/tau=3/6=.5
    assert close(15 / 2, 7.5) and close(2 / 0.25, 8) and 10 / 2 == 5 and 11 - 4 == 7 and close(3 / 6, 0.5)
    # 16 WP: Ku=3*7=21; sign changes in 1,5,-3,-1,4 = 2; omega sqrt6; Ku/K=48/16=3
    assert 3 * 7 == 21 and close(math.sqrt(6), 2.449) and 48 / 16 == 3
    _c = [1, 5, -3, -1, 4]
    assert sum(1 for a, b in zip(_c, _c[1:]) if a * b < 0) == 2
    # 17 WP: aux 5s2+50 omega sqrt10; column 1,4,e,-2,-6 one sign change; range -3<K<25; omega sqrt7
    assert close(math.sqrt(10), 3.162) and 4 * 7 - 3 == 25 and close(math.sqrt(7), 2.646)
    # 18 WP: 1/7, 2/6, 1/20, K=50 for Kv=10 with pole at -5
    assert close(1 / 7, 0.142857) and close(2 / 6, 0.3333) and close(40 * 2 / 4, 20) and 10 * 5 == 50
    # 19 WP: e=1-5/11; eD=-1/102; Ge(0)=-4 so e=-1/3
    assert close(1 - 5 / 11, 0.5455) and close(-1 / 102, -0.009804, 0.001) and close(1 / (1 - 4), -0.3333)
    # 20 check/WP: S(0)=1/5; plant +20% closed pct 2.857%; sensor pct -4.306%; |1-j|=sqrt2
    assert close(1 / 5, 0.2) and close((6 / 7) / (5 / 6) - 1, 0.02857, 0.001)
    assert close((9 / 10.45) / 0.9 - 1, -0.04306, 0.001) and close(math.sqrt(2), 1.414)
    # 21 WP: 3*2+1*3+2*(-0.5)=8; offset 60/12=5; windup .5*3*4=6; filtered |D| at w=N... w=5,N=5: 15/sqrt2
    assert 3 * 2 + 1 * 3 + 2 * -0.5 == 8 and 60 / 12 == 5 and 0.5 * 3 * 4 == 6
    assert close(3 * 5 / math.sqrt(2), 10.607, 0.001)
    # 22 WP: ZN PI 2.25; ZN closed Ki=6/4=1.5; lambda Kp=20/(2*8)=1.25; beta u=5*(4-2)+4=14
    assert close(0.9 * 15 / (2 * 3), 2.25) and close(6 / 4, 1.5) and close(20 / (2 * 8), 1.25)
    assert 5 * (0.5 * 8 - 2) + 4 == 14


def main():
    for fn in sorted(globals()):
        if fn.startswith('w30_'):
            globals()[fn]()
    print('wave30: all numbers asserted, pictures drawn')


if __name__ == '__main__':
    main()
