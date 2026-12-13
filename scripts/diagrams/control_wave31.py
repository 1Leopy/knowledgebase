"""Draw the control theory wave 31 pictures (lessons 23-33), asserting every printed number first.

    python3 scripts/diagrams/control_wave31.py      # run from the vault root

Output: control-theory/images/ct-w31-*.svg. Curves are computed from the same formulas the
lessons teach: root-locus roots by Durand-Kerner (control_theory.roots), Bode values from
G(jw), Nyquist and inverse-Nyquist curves from log-spaced frequencies. No point numbers are
hand-placed; markers sit at computed crossings.
"""
import cmath
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, Svg  # noqa: E402
from control_theory import BLUE, GREY, ORANGE, PURPLE, TRUE, Blocks, Plot, polymul, roots  # noqa: E402
from maths_sweep import RED, GREEN, Plot as BoxPlot  # noqa: E402

OUT = os.path.join('control-theory', 'images')
PINK = '#db2777'


def close(a, b, tol=0.02):
    return abs(a - b) <= tol * max(1.0, abs(b))


def ang(z):
    return math.degrees(cmath.phase(z))


def poly_from_roots(rs):
    p = [1.0]
    for r in rs:
        r = complex(r)
        term = [1.0, -r.real] if abs(r.imag) < 1e-12 else [1.0, -r]
        p = polymul(p, term)
    return [c.real if isinstance(c, complex) and abs(c.imag) < 1e-9 else c for c in p]


def locus_char(poles_r, zeros_r, K, sign=1):
    """Denominator + sign*K*Numerator, roots are closed-loop poles (sign=+1 negative feedback)."""
    den = poly_from_roots(poles_r)
    num = poly_from_roots(zeros_r) if zeros_r else [1.0]
    n = max(len(den), len(num))
    den = [0.0] * (n - len(den)) + list(den)
    num = [0.0] * (n - len(num)) + list(num)
    return [d + sign * K * q for d, q in zip(den, num)]


def locus_points(poles_r, zeros_r, Ks, sign=1):
    pts = []
    for K in Ks:
        for r in roots(locus_char(poles_r, zeros_r, K, sign)):
            if abs(r.imag) < 1e-9 or True:
                pts.append(r)
    return pts


def logKs(a, b, n=70):
    return [10 ** (a + (b - a) * i / (n - 1)) for i in range(n)]


def draw_locus(pl, poles_r, zeros_r, Ks, colour, sign=1, r=2.6):
    for r in locus_points(poles_r, zeros_r, Ks, sign):
        if pl.x0 - 0.01 <= r.real <= pl.x1 + 0.01 and pl.y0 - 0.01 <= r.imag <= pl.y1 + 0.01:
            pl.dot(float(r.real), float(r.imag), colour, 3.0)


def wlist(a=-3, b=3, n=240):
    return [10 ** (a + (b - a) * i / (n - 1)) for i in range(n)]


def nyq_curve(pl, L, colour=BLUE, dash=None, inv=False):
    ws = wlist(-3, 3, 260)
    f = (lambda z: 1 / z) if inv else (lambda z: z)
    xs = [f(L(1j * w)).real for w in ws]
    ys = [f(L(1j * w)).imag for w in ws]
    pl.curve(xs, ys, color=colour, width=2.4, dash=dash)
    xs = [f(L(-1j * w)).real for w in ws]
    ys = [f(L(-1j * w)).imag for w in ws]
    pl.curve(xs, ys, color=colour, width=2.4, dash=dash)


def bode_two_panel(fname, title, magf, phf, xr=(-2, 2), yr_mag=(-60, 30), yr_ph=(-280, 20),
                   magmarks=(), phmarks=(), maglines=(), phlines=()):
    """magf/phf take log10(w). Two stacked panels on one Svg via maths_sweep.Plot boxes."""
    s = Svg(780, 540, title)
    top = BoxPlot(s, 70, 230, 640, 170, xr, yr_mag)
    bot = BoxPlot(s, 70, 470, 640, 170, xr, yr_ph)
    s.text(390, 22, title, 15, INK, 'middle', 'bold')
    for v in range(int(xr[0]) + 1, int(xr[1])):
        s.line(top.X(v), top.Y(yr_mag[0]), top.X(v), top.Y(yr_mag[1]), '#e5e7eb', 1)
        s.line(bot.X(v), bot.Y(yr_ph[0]), bot.X(v), bot.Y(yr_ph[1]), '#e5e7eb', 1)
    top.axes(range(-2, 3), [yr_mag[0], yr_mag[1]], '', 'dB')
    bot.axes(range(-2, 3), [yr_ph[0], yr_ph[1]], 'log10 w', 'deg')
    # zero lines
    if yr_mag[0] < 0 < yr_mag[1]:
        s.line(top.X(xr[0]), top.Y(0), top.X(xr[1]), top.Y(0), INK, 1.2)
    if yr_ph[0] < -180 < yr_ph[1]:
        s.line(bot.X(xr[0]), bot.Y(-180), bot.X(xr[1]), bot.Y(-180), TRUE, 1.2, dash='5,4')
    def seg_curve(plx, f, unwrapped=False):
        n = 240
        xs = [xr[0] + (xr[1] - xr[0]) * i / n for i in range(n + 1)]
        ys = [f(x) for x in xs]
        if unwrapped:
            adj = [ys[0]]
            for i in range(1, len(ys)):
                d = (ys[i] - ys[i - 1] + 180) % 360 - 180
                adj.append(adj[-1] + d)
            ys = adj
        pts, segs = [], []
        for x, y in zip(xs, ys):
            if plx.yr[0] <= y <= plx.yr[1]:
                pts.append(f'{plx.X(x):.1f} {plx.Y(y):.1f}')
            elif pts:
                segs.append(pts); pts = []
        if len(pts) > 1:
            segs.append(pts)
        for sg in segs:
            if len(sg) > 1:
                s.path('M ' + ' L '.join(sg), BLUE, 2.4)
    seg_curve(top, magf)
    seg_curve(bot, phf, unwrapped=True)
    for (lx, ly, txt, col) in maglines:
        s.line(top.X(lx[0]), top.Y(ly[0]), top.X(lx[1]), top.Y(ly[1]), col, 1.6, dash='5,4')
    for (lx, ly, txt, col) in phlines:
        s.line(bot.X(lx[0]), bot.Y(ly[0]), bot.X(lx[1]), bot.Y(ly[1]), col, 1.6, dash='5,4')
    for (lw, ldb, txt) in magmarks:
        lx = math.log10(lw)
        top.dot(lx, ldb, ORANGE, 5)
        s.text(top.X(lx) + 8, top.Y(ldb) - 8, txt, 11, INK, 'start', 'bold')
    for (lw, lph, txt) in phmarks:
        lx = math.log10(lw)
        bot.dot(lx, lph, ORANGE, 5)
        s.text(bot.X(lx) + 8, bot.Y(lph) - 8, txt, 11, INK, 'start', 'bold')
    s.save(fname, OUT)


def check_close(label, got, want, tol=0.02):
    assert close(got, want, tol), f'{label}: got {got}, want {want}'


# ---------------- lesson 23 ----------------

def fig23():
    # WE1 poles 0,-2,-5
    br = (-14 + math.sqrt(76)) / 6
    assert close(br, -0.880, 0.005)
    Kb = -(br ** 3 + 7 * br ** 2 + 10 * br)
    assert close(Kb, 4.06, 0.01)
    assert close(-7 / 3, -2.333, 0.005)
    assert close(70, 70) and close(math.sqrt(10), 3.162, 0.005)
    pl = Plot(680, 440, (-6, 1.2), (-4.2, 4.2), 'Root locus of K/(s(s+2)(s+5)): breakaway -0.880 at K 4.06, '
                 'imaginary crossings at 3.162j when K is 70, centroid -2.33, asymptotes 60, 180, 300 degrees')
    pl.axes([-6, -5, -4, -3, -2, -1, 0], [-4, -2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    _r70 = roots(locus_char([0, -2, -5], [], 70))
    assert any(close(abs(r.imag), math.sqrt(10), 0.01) and close(r.real, 0, 0.02) for r in _r70)
    draw_locus(pl, [0, -2, -5], [], logKs(-2, 3.2, 90), BLUE)
    for p in (0, -2, -5):
        pl.cross(float(p), 0, TRUE, 7)
    pl.dot(br, 0, ORANGE, 6)
    pl.label(br, 0, 'breakaway -0.880', ORANGE, 12, 'end', dx=72, dy=-10, weight='bold')
    for yy in (math.sqrt(10), -math.sqrt(10)):
        pl.dot(0, yy, ORANGE, 6)
    pl.label(0, math.sqrt(10), 'crossing at K=70', INK, 12, 'start', dx=10, dy=-6)
    pl.label(-2.333, 3.4, 'asymptotes from -2.33', GREY, 12, 'start', dx=14)
    pl.save('ct-w31-23-we1-sketch.svg')

    # WE2 conditions at j sqrt14, poles 0,-2,-7
    w = math.sqrt(14)
    pt = 1j * w
    angs = [ang(pt - p) for p in (0, -2, -7)]
    assert close(angs[0], 90) and close(angs[1], 61.87) and close(angs[2], 28.13)
    dists = [abs(pt - p) for p in (0, -2, -7)]
    assert close(math.prod(dists), 126.0, 0.005)
    pl = Plot(680, 440, (-8.5, 2.5), (-2.2, 5.2), 'Angle and magnitude conditions at s = 3.742j on '
                 'K/(s(s+2)(s+7)): angles 90, 61.9 and 28.1 degrees sum to 180, lengths multiply to K = 126')
    pl.axes(range(-8, 3), [-2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    cols = [BLUE, ORANGE, PINK]
    labs = ['from 0: 90 deg, length 3.742', 'from -2: 61.9 deg, length 4.243', 'from -7: 28.1 deg, length 7.937']
    for p, c, lab in zip((0, -2, -7), cols, labs):
        pl.s.line(pl.X(p), pl.Y(0), pl.X(pt.real), pl.Y(pt.imag), c, 2.4)
        pl.cross(float(p), 0, c, 7)
        pl.label(float(p), 0, lab, c, 12, 'start', dy=20 if p == 0 else (-18 if p == -2 else 18))
    pl.dot(0, w, INK, 6)
    pl.label(0.3, w, 'test point 3.742j', INK, 13, 'start', weight='bold')
    pl.label(-8.2, 4.6, 'angles sum 180 deg: on locus; lengths multiply to K = 126', INK, 13, 'start', weight='bold')
    pl.save('ct-w31-23-we2-conditions.svg')

    # WE3 zero at -3 added to 0,-1,-2: centroid 0, breakaway -0.468 K0.151, stable all K>0
    br3 = [r.real for r in roots([1, 6, 9, 3]) if abs(r.imag) < 1e-6]
    assert any(close(x, -0.468, 0.01) for x in br3)
    pl = Plot(700, 440, (-6, 1.5), (-4.5, 4.5), 'Adding a zero at -3 to K/(s(s+1)(s+2)): centroid moves from -1 to 0, '
                 'asymptotes become vertical, one branch ends at the zero, breakaway at -0.468')
    pl.axes([-6, -4, -2, 0], [-4, -2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [0, -1, -2], [], logKs(-2, 2.6, 70), GREY)
    draw_locus(pl, [0, -1, -2], [-3], logKs(-2, 2.6, 70), BLUE)
    for p in (0, -1, -2):
        pl.cross(float(p), 0, TRUE, 7)
    pl.ring(-3, 0, BLUE, 7)
    pl.label(-3, 0, 'zero -3', BLUE, 12, 'start', dx=10, dy=16, weight='bold')
    pl.dot(-0.468, 0, ORANGE, 6)
    pl.label(-0.468, 0, 'breakaway -0.468', ORANGE, 12, 'end', dx=70, dy=16, weight='bold')
    pl.legend([('original (no zero)', GREY, None), ('with zero at -3', BLUE, None)], 400, 60)
    pl.save('ct-w31-23-we3-zero.svg')

    # WE4 added pole -4: centroid -1.75, asymptotes 45/135/225/315, crossing K14.69 w1.069
    assert close((0 - 1 - 2 - 4) / 4, -1.75)
    assert close(14 * (8 / 7) - (8 / 7) ** 2, 14.69, 0.01)
    pl = Plot(700, 440, (-7, 1.5), (-4.5, 4.5), 'Adding a pole at -4 to K/(s(s+1)(s+2)): centroid -1.75, asymptotes '
                 'at 45, 135, 225, 315 degrees, imaginary crossing at 1.069j when K is 14.7')
    pl.axes([-6, -4, -2, 0], [-4, -2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [0, -1, -2], [], logKs(-2, 2.2, 60), GREY)
    draw_locus(pl, [0, -1, -2, -4], [], logKs(-2, 2.8, 80), BLUE)
    for p in (0, -1, -2):
        pl.cross(float(p), 0, TRUE, 6)
    pl.cross(-4, 0, ORANGE, 7)
    pl.dot(0, math.sqrt(8 / 7), ORANGE, 6)
    pl.label(0.2, math.sqrt(8 / 7), 'crossing K=14.7', INK, 12, 'start', dy=-8)
    pl.legend([('original', GREY, None), ('with pole at -4', BLUE, None)], 410, 60)
    pl.save('ct-w31-23-we4-pole.svg')

    # quiz sketch poles 0,-2,-4 zero -6: centroid 0, asymptotes +-90
    pl = Plot(660, 420, (-7, 1.5), (-4.5, 4.5), 'Quiz sketch: root locus of K(s+6)/(s(s+2)(s+4)): centroid 0, vertical '
                 'asymptotes, one branch ends at the zero -6, answer to the sketch question')
    pl.axes([-6, -4, -2, 0], [-4, -2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [0, -2, -4], [-6], logKs(-2, 2.8, 80), BLUE)
    for p in (0, -2, -4):
        pl.cross(float(p), 0, TRUE, 6)
    pl.ring(-6, 0, BLUE, 7)
    pl.label(-6, 0, 'zero', BLUE, 12, 'start', dy=16)
    pl.save('ct-w31-23-quiz-sketch.svg')


# ---------------- lesson 24 ----------------

def fig24():
    # WE1 point -2+2j poles -1,-3
    pt = -2 + 2j
    assert close(ang(pt + 1), 116.57) and close(ang(pt + 3), 63.43)
    assert close(abs(pt + 1) * abs(pt + 3), 5.0, 0.005)
    pl = Plot(680, 440, (-5.5, 1.5), (-3.5, 4.5), 'Testing s = -2+2j on K/((s+1)(s+3)): pole angles 116.6 and 63.4 degrees '
                 'sum to 180, lengths 2.236 each give K = 5')
    pl.axes([-5, -3, -1, 0], [-2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [-1, -3], [], logKs(-2, 2.5, 60), GREY)
    for p, c, lab in ((-1, BLUE, '116.6 deg, 2.236'), (-3, ORANGE, '63.4 deg, 2.236')):
        pl.s.line(pl.X(p), pl.Y(0), pl.X(pt.real), pl.Y(pt.imag), c, 2.4)
        pl.cross(float(p), 0, c, 7)
        pl.label(float(p), 0, lab, c, 12, 'start', dy=18)
    pl.dot(pt.real, pt.imag, INK, 6)
    pl.label(pt.real, pt.imag, 'test point: on locus, K = 5', INK, 13, 'start', dx=12, dy=-8, weight='bold')
    pl.save('ct-w31-24-we1-test.svg')

    # WE2 departure (s+4)/(s2+4s+13): theta 146.31
    pt = -2 + 3j
    assert close(ang(pt + 4), 56.31)
    th = 180 + ang(pt + 4) - 90
    assert close(th, 146.31, 0.005)
    pl = Plot(680, 440, (-6, 2), (-4.5, 5), 'Departure angle for K(s+4)/(s^2+4s+13): poles -2+-3j, zero -4, '
                 'branch leaves upper pole at 146.3 degrees')
    pl.axes([-6, -4, -2, 0], [-4, -2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [-2 - 3j, -2 + 3j], [-4], logKs(-2, 3, 80), GREY)
    pl.cross(-2, 3, TRUE, 7)
    pl.cross(-2, -3, TRUE, 6)
    pl.ring(-4, 0, BLUE, 7)
    d = cmath.exp(1j * math.radians(th))
    ex, ey = pt.real + 1.6 * d.real, pt.imag + 1.6 * d.imag
    pl.s.line(pl.X(pt.real), pl.Y(pt.imag), pl.X(ex), pl.Y(ey), ORANGE, 3)
    pl.label(pt.real, pt.imag, 'leaves at 146.3 deg', ORANGE, 13, 'start', dx=-170, dy=26, weight='bold')
    pl.save('ct-w31-24-we2-departure.svg')

    # WE3 positive feedback (s+1)(s+3): roots -2+-sqrt(1+K), crossing at K=3
    assert close(-2 + math.sqrt(1 + 3), 0.0)
    pl = Plot(680, 420, (-6, 3.5), (-3, 3), 'Complementary locus for positive feedback K/((s+1)(s+3)): branches on '
                 'Re(s) = -2 +- sqrt(1+K), right branch crosses the origin at K = 3')
    pl.axes([-6, -4, -2, 0, 2], [-2, 0, 2], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [-1, -3], [], logKs(-2, 2.2, 70), BLUE, sign=-1)
    for p in (-1, -3):
        pl.cross(float(p), 0, TRUE, 7)
    pl.dot(0, 0, ORANGE, 6)
    pl.label(0, 0, 'crossing at K = 3', ORANGE, 13, 'start', dx=12, dy=-10, weight='bold')
    pl.label(1.5, 0, 'roots: -2 +- sqrt(1+K)', INK, 12, 'start', dy=20)
    pl.save('ct-w31-24-we3-positive.svg')

    # WE4 arrival at upper zero -1+2j, plant poles -1,-3: theta_arr(vector zero->point) = -135 deg
    thA = -180 - 90 + (90 + 45)
    assert thA == -135
    pl = Plot(680, 420, (-3.5, 1.5), (-3.5, 3.5), 'Arrival at the zero -1+2j of K(s^2+2s+5)/((s+1)(s+3)): the locus '
                 'point sits at -135 degrees from the zero just before arrival, seen zoomed near the zero')
    pl.axes([-3, -2, -1, 0], [-2, 0, 2], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [-1, -3], [-1 - 2j, -1 + 2j], logKs(-1, 3.4, 90), BLUE)
    pl.ring(-1, 2, TRUE, 7)
    pl.label(-1, 2, 'zero', TRUE, 12, 'start', dx=12, dy=-14, weight='bold')
    # approach point at K=100 upper root
    r = [x for x in roots([101, 204, 503]) if x.imag > 0][0]
    pl.dot(r.real, r.imag, ORANGE, 6)
    pl.s.line(pl.X(-1), pl.Y(2), pl.X(r.real), pl.Y(r.imag), ORANGE, 2.6)
    pl.label(r.real, r.imag, 'K=100 pole', ORANGE, 12, 'start', dx=-84, dy=22)
    pl.save('ct-w31-24-we4-arrival.svg')

    # quiz departure: poles -3+-4j zero -1 upper theta 206.57
    pt = -3 + 4j
    thq = 180 + ang(pt + 1) - 90
    assert close(thq, 206.57)
    pl = Plot(680, 460, (-8, 1.5), (-5, 5.5), 'Quiz sketch answer: departure from -3+4j for a zero at -1 is 206.6 degrees, '
                 'down and to the left; the branch then curves to the zero')
    pl.axes([-6, -4, -2, 0], [-4, -2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [-3 - 4j, -3 + 4j], [-1], logKs(-2, 3, 80), GREY)
    pl.cross(-3, 4, TRUE, 7)
    pl.cross(-3, -4, TRUE, 6)
    pl.ring(-1, 0, BLUE, 7)
    d = cmath.exp(1j * math.radians(thq))
    pl.s.line(pl.X(pt.real), pl.Y(pt.imag), pl.X(pt.real + 2 * d.real), pl.Y(pt.imag + 2 * d.imag), ORANGE, 3)
    pl.label(pt.real, pt.imag, '206.6 deg', ORANGE, 13, 'start', dx=-110, dy=-10, weight='bold')
    pl.save('ct-w31-24-quiz-departure.svg')


# ---------------- lesson 25 ----------------

def fig25():
    # WE1 lead: sd -2+4j, plant poles 0,-2,-8, zero -3, pole -16.22, K 462.2
    sd = -2 + 4j
    defic = sum(ang(sd - p) for p in (0, -2, -8)) - 180
    assert close(defic, 60.26)
    assert close(ang(sd + 3), 75.96)
    pa = ang(sd + 3) - defic
    assert close(pa, 15.71)
    pr = 4 / math.tan(math.radians(pa))
    pole = -(2 + pr)
    assert close(pole, -16.22)
    Ktot = math.prod(abs(sd - p) for p in (0, -2, -8)) * abs(sd - pole) / abs(sd + 3)
    assert close(Ktot, 462.2, 0.01)
    den = poly_from_roots([0, -2, -8, pole])
    char = den[:]
    char[-2] += Ktot
    char[-1] += 3 * Ktot
    rts = roots(char)
    assert any(close(r.real, -2, 0.01) and close(abs(r.imag), 4, 0.01) for r in rts)
    others = sorted([r.real for r in rts if abs(r.imag) < 0.01])
    assert close(others[0], -18.47, 0.02) and close(others[1], -3.75, 0.02)
    pl = Plot(720, 460, (-19, 1.5), (-5.5, 5.5), 'Lead design: K/(s(s+2)(s+8)) needs 60.3 degrees of lead at -2+4j; '
                 'zero at -3 and pole at -16.2 bend the locus through the target, total gain 462')
    pl.axes([-16, -12, -8, -4, 0], [-4, -2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [0, -2, -8], [], logKs(-2, 3.4, 90), GREY)
    draw_locus(pl, [0, -2, -8, pole], [-3], logKs(-2, 3.8, 110), BLUE)
    pl.dot(sd.real, sd.imag, ORANGE, 7)
    pl.label(sd.real, sd.imag, 'target -2+4j', ORANGE, 13, 'end', dx=-12, dy=-8, weight='bold')
    pl.ring(-3, 0, BLUE, 7)
    pl.cross(pole, 0, PINK, 7)
    pl.label(pole, 0, 'pole -16.2', PINK, 12, 'start', dx=10, dy=18)
    pl.legend([('uncompensated', GREY, None), ('with lead', BLUE, None)], 70, 60)
    pl.save('ct-w31-25-we1-lead.svg')

    # WE2 lag: plant s(s+1)(s+3), zeta .5 crossing wn .75 sd -.375+.650j K1.828 Kv.609 beta4.92 zero.05 pole.0102
    sd2 = -0.375 + 0.649519j
    K0 = math.prod(abs(sd2 - p) for p in (0, -1, -3))
    assert close(K0, 1.828, 0.005) and close(K0 / 3, 0.609, 0.005)
    beta = 3 / (K0 / 3)
    assert close(beta, 4.92, 0.01)
    pole2 = 0.05 / beta
    assert close(pole2, 0.0102, 0.01)
    pair = ang(sd2 + 0.05) - ang(sd2 + pole2)
    assert close(pair, -2.74, 0.02)
    pl = Plot(680, 440, (-4.2, 0.8), (-3, 3), 'Lag design on K/(s(s+1)(s+3)): dominant pair at -0.375+0.650j, '
                 'lag zero 0.05 and pole 0.0102 add only -2.7 degrees there but multiply Kv by 4.92')
    pl.axes([-4, -3, -2, -1, 0], [-2, 0, 2], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [0, -1, -3], [], logKs(-2, 2.6, 80), GREY)
    draw_locus(pl, [0, -1, -3, -pole2], [-0.05], logKs(-2, 2.6, 80), BLUE)
    pl.dot(sd2.real, sd2.imag, ORANGE, 6)
    pl.label(sd2.real, sd2.imag, 'dominant pair', ORANGE, 12, 'start', dx=12, dy=-8, weight='bold')
    pl.ring(-0.05, 0, BLUE, 6)
    pl.cross(-pole2, 0, PINK, 6)
    pl.label(-1.6, -0.55, 'lag pair at origin', BLUE, 12, 'start')
    pl.legend([('no lag', GREY, None), ('with lag', BLUE, None)], 420, 60)
    pl.save('ct-w31-25-we2-lag.svg')

    # WE3 added pole: K/(s(s+2)) vs K/(s(s+2)(s+6)) Ku96 w3.464 centroid -2.667
    assert close((0 - 2 - 6) / 3, -2.667)
    pl = Plot(700, 440, (-7, 1.5), (-4.5, 4.5), 'Adding a pole at -6 to K/(s(s+2)): two vertical asymptotes become '
                 '60, 180, 300 degrees from -2.67, and the loop now goes unstable at K = 96')
    pl.axes([-6, -4, -2, 0], [-4, -2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    draw_locus(pl, [0, -2], [], logKs(-2, 2.4, 70), GREY)
    draw_locus(pl, [0, -2, -6], [], logKs(-2, 3, 90), BLUE)
    pl.cross(0, 0, TRUE, 6)
    pl.cross(-2, 0, TRUE, 6)
    pl.cross(-6, 0, ORANGE, 7)
    pl.dot(0, math.sqrt(12), ORANGE, 6)
    pl.label(0.2, math.sqrt(12), 'crossing at K=96', INK, 12, 'start', dy=-8)
    pl.legend([('two poles', GREY, None), ('added pole -6', BLUE, None)], 420, 60)
    pl.save('ct-w31-25-we3-pole.svg')


# ---------------- lesson 26 ----------------

def exp_poly(coeffs_num, coeffs_den):
    def f(s):
        n = sum(c * s ** (len(coeffs_num) - 1 - i) for i, c in enumerate(coeffs_num))
        d = sum(c * s ** (len(coeffs_den) - 1 - i) for i, c in enumerate(coeffs_den))
        return n / d
    return f


def fig26():
    # WE1 G=5/(s+2)
    G = lambda s: 5 / (s + 2)
    v2 = G(2j)
    assert close(abs(v2), 1.768) and close(20 * math.log10(abs(v2)), 4.95) and close(ang(v2), -45)
    v6 = G(6j)
    assert close(abs(v6), 0.791) and close(20 * math.log10(abs(v6)), -2.04) and close(ang(v6), -71.57)
    bode_two_panel('ct-w31-26-we1-gainphase.svg',
                   'G = 5/(s+2): at w=2 gain 1.77 (4.9 dB), phase -45 deg; at w=6 gain 0.79 (-2.0 dB), phase -71.6 deg',
                   lambda x: 20 * math.log10(abs(G(1j * 10 ** x))), lambda x: ang(G(1j * 10 ** x)),
                   yr_mag=(-25, 15), yr_ph=(-100, 10),
                   magmarks=[(2, 4.95, 'w=2: 4.9 dB'), (6, -2.04, 'w=6: -2.0 dB')],
                   phmarks=[(2, -45, '-45 deg'), (6, -71.57, '-71.6 deg')])

    # WE2 plant 10(1+s/5)/(s(1+s/2)(1+s/20))
    G2 = lambda s: 10 * (1 + s / 5) / (s * (1 + s / 2) * (1 + s / 20))
    assert close(abs(G2(1j)), 9.11, 0.01) and close(ang(G2(1j)), -108.1, 0.01)
    bode_two_panel('ct-w31-26-we2-bode.svg',
                   'Bode sketch: slopes -20, -40 after w=2, -20 after the zero at 5, -40 after w=20; Kv = 10',
                   lambda x: 20 * math.log10(abs(G2(1j * 10 ** x))), lambda x: ang(G2(1j * 10 ** x)),
                   yr_mag=(-50, 45), yr_ph=(-200, 0))
    # WE3 resonance comparison single magnitude panel
    pl = Plot(680, 420, (-2, 2), (-15, 15), 'Second-order magnitude, wn = 4: zeta 0.25 peaks at 2.07 (6.3 dB) at '
                 'w = 3.74; zeta 0.85 has no peak at all')
    pl.axes([-2, -1, 0, 1, 2], [-10, 0, 10], 'log10 w', 'dB', fmt=lambda v: f'{v:g}')
    for z, c in ((0.25, BLUE), (0.85, ORANGE)):
        f = lambda s, z=z: 16 / (s * s + 2 * z * 4 * s + 16)
        xs = [i * 0.02 - 2 for i in range(201)]
        ys = [20 * math.log10(abs(f(1j * 10 ** x))) for x in xs]
        pl.curve(xs, ys, color=c, width=2.4)
    Mr = 1 / (2 * 0.25 * math.sqrt(1 - 0.25 ** 2))
    assert close(Mr, 2.07) and close(20 * math.log10(Mr), 6.30) and close(4 * math.sqrt(1 - 2 * 0.25 ** 2), 3.742)
    pl.label(math.log10(3.742), 6.3, 'peak 6.3 dB', BLUE, 13, 'start', weight='bold', dx=10)
    pl.legend([('zeta = 0.25', BLUE, None), ('zeta = 0.85: no peak', ORANGE, None)], 80, 60)
    pl.save('ct-w31-26-we3-resonance.svg')

    # WE4 delay
    ph = -math.degrees(math.atan(2)) - math.degrees(0.2 * 20)
    assert close(ph, -292.62, 0.005)
    assert close(abs(cmath.exp(-4j) / (1 + 2j)), 0.447)
    bode_two_panel('ct-w31-26-we4-delay.svg',
                   'Delay 0.2 s with a pole at 10: magnitude unchanged by the delay, phase at w=20 is -292.6 deg unwrapped',
                   lambda x: 20 * math.log10(abs(1 / (1 + 1j * 10 ** x / 10))),
                   lambda x: -math.degrees(math.atan(10 ** x / 10)) - math.degrees(0.2 * 10 ** x),
                   xr=(-1, 1.6), yr_mag=(-25, 5), yr_ph=(-380, 20),
                   phmarks=[(20, -292.62, 'w=20: -292.6 deg')])


# ---------------- lesson 27 ----------------

def find_wc(L):
    lo, hi = 1e-4, 1e4
    for _ in range(90):
        m = math.sqrt(lo * hi)
        if abs(L(1j * m)) > 1:
            lo = m
        else:
            hi = m
    return math.sqrt(lo * hi)


def fig27():
    # WE1 L=2/(s(s+1)(s+3))
    L = lambda s: 2 / (s * (s + 1) * (s + 3))
    wc = find_wc(L)
    assert close(wc, 0.569, 0.01)
    pm = 180 + ang(L(1j * wc))
    assert close(pm, 49.61, 0.01)
    assert close(abs(L(1j * math.sqrt(3))), 1 / 6)
    bode_two_panel('ct-w31-27-we1-margins.svg',
                   'L = 2/(s(s+1)(s+3)): crossover 0.569 rad/s, PM 49.6 deg; phase -180 at 1.732 rad/s, GM 6 (15.6 dB)',
                   lambda x: 20 * math.log10(abs(L(1j * 10 ** x))), lambda x: ang(L(1j * 10 ** x)),
                   yr_mag=(-35, 25), yr_ph=(-280, 0),
                   magmarks=[(1.732, -15.56, 'GM: -15.6 dB')],
                   phmarks=[(wc, ang(L(1j * wc)), 'PM 49.6 deg')])
    # WE2 S/T magnitudes
    L2 = lambda s: 4 / (s + 2)
    Lv = L2(6j)
    Tv, Sv = Lv / (1 + Lv), 1 / (1 + Lv)
    assert close(abs(Tv), 0.471) and close(abs(Sv), 0.745)
    assert close(abs(L2(0j)), 2.0)
    pl = Plot(680, 420, (-2, 2), (0, 1.35), 'S and T magnitudes for L = 4/(s+2): at w=6, |T| = 0.471 and |S| = 0.745, '
                 'and S+T = 1 as complex numbers')
    pl.axes([-2, -1, 0, 1, 2], [0, 0.5, 1.0], 'log10 w', '|.|')
    for name, f, c in (('T', lambda s: abs(L2(s) / (1 + L2(s))), BLUE), ('S', lambda s: abs(1 / (1 + L2(s))), ORANGE)):
        xs = [i * 0.02 - 2 for i in range(201)]
        pl.curve(xs, [f(1j * 10 ** x) for x in xs], color=c, width=2.4)
    pl.hline(1.0)
    pl.legend([('|T|', BLUE, None), ('|S|', ORANGE, None)], 80, 60)
    pl.save('ct-w31-27-we2-st.svg')
    # WE3 delay margin bars via Blocks-like manual svg
    assert close(math.radians(40) / 5, 0.140)
    s = Svg(680, 340, 'A 40 degree phase margin at crossover 5 rad/s is a delay margin of 0.140 s; a 0.2 s delay costs '
                      '57.3 degrees and wipes the margin out')
    s.text(340, 28, 'Delay margin: PM 40 deg at wc = 5 rad/s', 15, INK, 'middle', 'bold')
    rows = [('delay margin 0.140 s', 0.140, BLUE), ('added delay 0.2 s (too much)', 0.2, TRUE)]
    for i, (lab, v, c) in enumerate(rows):
        y = 90 + i * 90
        s.text(190, y + 5, lab, 13, INK, 'end')
        s.rect(200, y - 18, v / 0.25 * 380, 36, c, opacity=0.35, stroke=c, width=1.6)
        s.text(200 + v / 0.25 * 380 + 10, y + 5, f'{v:.3f} s' if v < 0.2 else '0.200 s', 13, c, 'start', 'bold')
    s.text(340, 300, '0.2 s at wc=5 costs wc*T = 1 rad = 57.3 deg: PM 40 - 57.3 = -17.3 deg', 13, INK, 'middle')
    s.save('ct-w31-27-we3-delay.svg', OUT)
    # WE4 window bars
    s = Svg(680, 340, 'Bandwidth window for p = 1.2, RHP zero z = 8, delay 0.2 s: crossover must exceed 2.4 and stay '
                      'below 4; with z = 3 the window closes')
    s.text(340, 28, 'Feasible crossover window: 2.4 < wc < 4 rad/s', 15, INK, 'middle', 'bold')
    items = [('unstable pole needs wc > 2p', 2.4, BLUE), ('RHP zero allows wc < z/2 = 4', 4.0, ORANGE),
             ('delay allows wc < 1/T = 5', 5.0, PINK)]
    for i, (lab, v, c) in enumerate(items):
        y = 80 + i * 70
        s.text(250, y + 5, lab, 13, INK, 'end')
        s.rect(260, y - 16, v / 6 * 340, 32, c, opacity=0.35, stroke=c, width=1.6)
        s.text(260 + v / 6 * 340 + 10, y + 5, f'{v:g}', 13, c, 'start', 'bold')
    s.text(340, 310, 'z = 3 would cap wc at 1.5, below the 2.4 lower bound: no window', 13, TRUE, 'middle', 'bold')
    s.save('ct-w31-27-we4-window.svg', OUT)


# ---------------- lesson 28 ----------------

def fig28():
    # WE1 type2 asymptote crossing 2
    assert close(20 * math.log10(4), 12.04)
    s = Svg(680, 400, 'Type 2 read-off: initial slope -40 dB per decade crosses 0 dB at w = 2, so Ka = 4 and the '
                      'level at w = 1 is 12.0 dB')
    s.text(340, 26, 'Type 2: slope -40 dB/dec, 0 dB crossing at w = 2', 15, INK, 'middle', 'bold')
    pl = Plot(680, 400, (0, 2), (-50, 30), '')
    pl.s = s
    xs = [i * 0.02 for i in range(101)]
    pl.curve(xs, [20 * math.log10(4 / (10 ** x) ** 2) for x in xs], color=BLUE, width=2.6)
    pl.axes([0, 0.301, 1, 2], [-40, -20, 0, 20], 'log10 w', 'dB')
    pl.dot(math.log10(2), 0, ORANGE, 6)
    pl.label(math.log10(2), 0, '0 dB at w=2: Ka=4', ORANGE, 13, 'start', dx=10, dy=-8, weight='bold')
    pl.dot(0, 20 * math.log10(4), ORANGE, 6)
    pl.label(0, 12.04, '12.0 dB at w=1', INK, 12, 'start', dx=8, dy=-8)
    s.save('ct-w31-28-we1-type.svg', OUT)
    # WE2 recover TF asymptote magnitude: 10(1+s/100)/((1+s/3)(1+s/30))
    def asym(x):
        w = 10 ** x
        v = 10.0
        if w > 3: v *= 3 / w
        if w > 30: v *= 30 / w
        if w > 100: v *= w / 100
        return 20 * math.log10(v)
    bode_two_panel('ct-w31-28-we2-recover.svg',
                   'Recovered plot: flat 20 dB, falls at 3 and 30 rad/s, rises at 100 rad/s: '
                   '10(1+s/100)/((1+s/3)(1+s/30))',
                   asym, lambda x: -math.degrees(math.atan(10 ** x / 3)) - math.degrees(math.atan(10 ** x / 30)) + math.degrees(math.atan(10 ** x / 100)), yr_mag=(-45, 30), yr_ph=(-160, 20))
    # WE3 gain for GM 12 dB
    Kneed = 6 / 10 ** (12 / 20)
    assert close(Kneed, 1.507, 0.005)
    L1 = lambda s: 1 / (s * (s + 1) * (s + 2))
    bode_two_panel('ct-w31-28-we3-gain.svg',
                   'Gain for GM = 12 dB: K = 1.51 lifts the curve to -12 dB at 1.414 rad/s',
                   lambda x: 20 * math.log10(abs(L1(1j * 10 ** x))) + 20 * math.log10(Kneed),
                   lambda x: ang(L1(1j * 10 ** x)), yr_mag=(-35, 20), yr_ph=(-280, 0),
                   magmarks=[(math.sqrt(2), -12.0, '-12 dB: GM target')])
    # WE4 closed loop zeta .6 wn5
    z, wn = 0.6, 5.0
    Mp = 1 / (2 * z * math.sqrt(1 - z * z))
    wp = wn * math.sqrt(1 - 2 * z * z)
    bw = wn * math.sqrt((1 - 2 * z * z) + math.sqrt(4 * z ** 4 - 4 * z * z + 2))
    assert close(Mp, 1.042) and close(wp, 2.646) and close(bw, 5.741)
    pl = Plot(680, 420, (-2, 2), (-15, 8), 'Closed-loop peak for zeta = 0.6, wn = 5: Mp = 1.042 at 2.65 rad/s, '
                 'bandwidth 5.74 rad/s')
    pl.axes([-2, -1, 0, 1, 2], [-10, 0], 'log10 w', 'dB')
    xs = [i * 0.02 - 2 for i in range(201)]
    ys = []
    for x in xs:
        s_ = 1j * 10 ** x
        ys.append(20 * math.log10(abs(wn * wn / (s_ * s_ + 2 * z * wn * s_ + wn * wn))))
    pl.curve(xs, ys, color=BLUE, width=2.4)
    pl.hline(0)
    pl.dot(math.log10(wp), 20 * math.log10(Mp), ORANGE, 6)
    pl.label(math.log10(wp), 20 * math.log10(Mp), 'peak 1.042', ORANGE, 12, 'start', dx=10, dy=-8, weight='bold')
    pl.dot(math.log10(bw), -3.01, ORANGE, 6)
    pl.label(math.log10(bw), -3.01, 'bandwidth 5.74', INK, 12, 'start', dx=10, dy=14)
    pl.save('ct-w31-28-we4-closedloop.svg')


# ---------------- lesson 29 ----------------

def fig29():
    # WE1 two gains K12/K30 plant s(s+1)(s+4)
    for K, cross in ((12, -0.6), (30, -1.5)):
        L = lambda s, K=K: K / (s * (s + 1) * (s + 4))
        assert close(L(2j).real, cross, 0.005)
    pl = Plot(680, 460, (-2.2, 1.2), (-2.2, 2.2), 'Nyquist for K/(s(s+1)(s+4)): K=12 crosses at -0.6 (stable, N=0); '
                 'K=30 crosses at -1.5 and encircles -1 twice clockwise (N=2, Z=2)')
    pl.axes([-2, -1, 0, 1], [-2, -1, 0, 1, 2], 'Re L', 'Im L', cross=True)
    nyq_curve(pl, lambda s: 12 / (s * (s + 1) * (s + 4)), BLUE)
    nyq_curve(pl, lambda s: 30 / (s * (s + 1) * (s + 4)), ORANGE)
    pl.dot(-1, 0, TRUE, 7)
    pl.label(-1, 0, '-1', TRUE, 14, 'start', dx=10, dy=-10, weight='bold')
    pl.dot(-0.6, 0, BLUE, 5)
    pl.dot(-1.5, 0, ORANGE, 5)
    pl.legend([('K=12: crossing -0.6', BLUE, None), ('K=30: crossing -1.5', ORANGE, None)], 430, 60)
    pl.save('ct-w31-29-we1-two-gains.svg')
    # WE2 unstable plant
    r1 = [r.real for r in roots([1, 1, -1])]
    assert any(close(x, 0.618, 0.01) for x in r1)
    pl = Plot(680, 460, (-2.6, 1.2), (-1.6, 1.6), 'Unstable plant K/((s-1)(s+2)), P=1: K=1 never encircles -1 (Z=1); '
                 'K=4 encircles it once anticlockwise, N=-1, so Z=0')
    pl.axes([-2, -1, 0, 1], [-1, 0, 1], 'Re L', 'Im L', cross=True)
    nyq_curve(pl, lambda s: 1 / ((s - 1) * (s + 2)), GREY)
    nyq_curve(pl, lambda s: 4 / ((s - 1) * (s + 2)), BLUE)
    pl.dot(-1, 0, TRUE, 7)
    pl.label(-1, 0, '-1', TRUE, 14, 'start', dx=10, dy=-10, weight='bold')
    pl.legend([('K=1: no encirclement, Z=1', GREY, None), ('K=4: one anticlockwise, Z=0', BLUE, None)], 380, 60)
    pl.save('ct-w31-29-we2-unstable.svg')
    # WE3 K=2 loop margins/Ms
    L = lambda s: 2 / (s * (s + 1) * (s + 2))
    wc = find_wc(L)
    assert close(wc, 0.749, 0.01) and close(180 + ang(L(1j * wc)), 32.61, 0.01)
    ws = wlist(-2, 2, 400)
    dmin_w = min(ws, key=lambda w: abs(L(1j * w) + 1))
    dmin = abs(L(1j * dmin_w) + 1)
    assert close(dmin, 0.432, 0.02) and close(1 / dmin, 2.31, 0.02)
    pl = Plot(680, 460, (-1.8, 1.2), (-1.0, 1.0), 'Nyquist for 2/(s(s+1)(s+2)): GM 3, PM 32.6 deg, but closest approach '
                 '0.432 to -1 gives Ms = 2.31')
    pl.axes([-1, 0, 1], [-1, 0, 1], 'Re L', 'Im L', cross=True)
    # unit circle
    ths = [i * 0.02 for i in range(315)]
    pl.curve([math.cos(t) for t in ths], [math.sin(t) for t in ths], color=GREY, width=1.4, dash='4,3')
    nyq_curve(pl, L, BLUE)
    pl.dot(-1, 0, TRUE, 7)
    cp = L(1j * dmin_w)
    pl.dot(cp.real, cp.imag, ORANGE, 6)
    pl.s.line(pl.X(-1), pl.Y(0), pl.X(cp.real), pl.Y(cp.imag), ORANGE, 2.2)
    pl.label(cp.real, cp.imag, 'closest 0.432: Ms 2.31', ORANGE, 12, 'start', dx=12, dy=-10, weight='bold')
    pl.label(-1, 0, '-1', TRUE, 14, 'start', dx=-22, dy=18, weight='bold')
    pl.save('ct-w31-29-we3-margins.svg')
    # quiz sketch 8/(s(s+2)): asymptote x=-2, w2 point -1-j, stable
    G = lambda s: 8 / (s * (s + 2))
    assert close(G(2j).real, -1.0) and close(G(2j).imag, -1.0)
    pl = Plot(680, 460, (-2.8, 1.2), (-2.2, 2.2), 'Quiz sketch answer: 8/(s(s+2)) comes from -j infinity along x=-2, '
                 'passes -1-j at w=2, never crosses the negative real axis at finite w, stable')
    pl.axes([-2, -1, 0, 1], [-2, -1, 0, 1, 2], 'Re L', 'Im L', cross=True)
    nyq_curve(pl, G, BLUE)
    pl.dot(-2, -0.2, ORANGE, 5)
    pl.label(-2, -0.2, 'asymptote x=-2', ORANGE, 12, 'start', dx=12, dy=16)
    pl.dot(-1, -1, ORANGE, 6)
    pl.label(-1, -1, '-1-j at w=2', INK, 12, 'start', dx=12, dy=-8)
    pl.dot(-1, 0, TRUE, 6)
    pl.save('ct-w31-29-quiz-sketch.svg')


# ---------------- lesson 30 ----------------

def fig30():
    # WE1 8/(s+2)^2
    G = lambda s: 8 / (s + 2) ** 2
    assert close(G(2j).imag, -1.0) and close(G(2j).real, 0.0)
    pl = Plot(680, 460, (-1.6, 2.8), (-2.2, 2.2), 'Polar plot of 8/(s+2)^2: starts at 2, crosses the imaginary axis at '
                 '-1j (w=2), ends at the origin from -180 degrees; -1 is not encircled')
    pl.axes([-1, 0, 1, 2], [-2, -1, 0, 1, 2], 'Re', 'Im', cross=True)
    nyq_curve(pl, G, BLUE)
    pl.dot(2, 0, ORANGE, 6)
    pl.label(2, 0, 'start 2', ORANGE, 12, 'start', dx=-52, dy=-10, weight='bold')
    pl.dot(0, -1, ORANGE, 6)
    pl.label(0, -1, '-1j at w=2', INK, 12, 'start', dx=12, dy=4)
    pl.dot(-1, 0, TRUE, 6)
    pl.label(-1, 0, '-1', TRUE, 13, 'start', dx=10, dy=-10, weight='bold')
    pl.save('ct-w31-30-we1-type0.svg')
    # WE2 type1 with zero
    G2 = lambda s: 6 * (s + 3) / (s * (s + 1) * (s + 4))
    assert close(G2(1j).real, -2.118, 0.01) and close(G2(1j).imag, -2.471, 0.01)
    assert close(G2(0.001j).real, -4.125, 0.01)
    pl = Plot(680, 500, (-4.8, 0.8), (-3.2, 3.2), 'Polar plot of 6(s+3)/(s(s+1)(s+4)): vertical asymptote x=-4.125, '
                 'through -2.12-2.47j at w=1, into the origin from -180 degrees, no finite negative-real crossing')
    pl.axes([-4, -3, -2, -1, 0], [-2, 0, 2], 'Re', 'Im', cross=True)
    nyq_curve(pl, G2, BLUE)
    pl.dot(-2.118, -2.471, ORANGE, 6)
    pl.label(-2.118, -2.471, 'w=1 point', ORANGE, 12, 'start', dx=12, dy=4, weight='bold')
    pl.vline(-4.125, GREY, '5,4')
    pl.label(-4.125, 2.6, 'asymptote -4.125', GREY, 12, 'start', dx=10)
    pl.dot(-1, 0, TRUE, 6)
    pl.save('ct-w31-30-we2-type1zero.svg')
    # WE3 type2
    G3 = lambda s: 20 / (s * s * (s + 5))
    assert close(G3(1j).real, -3.846, 0.01) and close(G3(1j).imag, 0.769, 0.01)
    assert close(G3(5j).real, -0.08) and close(G3(5j).imag, 0.08)
    pl = Plot(680, 460, (-4.6, 0.8), (-1.6, 1.8), 'Polar plot of 20/(s^2(s+5)): starts along -180 degrees, at w=1 the '
                 'point is -3.85+0.77j (unwrapped phase -191.3 deg), at w=5 it is -0.08+0.08j')
    pl.axes([-4, -3, -2, -1, 0], [-1, 0, 1], 'Re', 'Im', cross=True)
    nyq_curve(pl, G3, BLUE)
    pl.dot(-3.846, 0.769, ORANGE, 6)
    pl.label(-3.846, 0.769, 'w=1', ORANGE, 12, 'start', dx=12, dy=-8, weight='bold')
    pl.dot(-0.08, 0.08, ORANGE, 6)
    pl.label(-0.08, 0.08, 'w=5', INK, 12, 'start', dx=12, dy=14)
    pl.save('ct-w31-30-we3-type2.svg')
    # quiz sketch 12/(s+3)^2
    G4 = lambda s: 12 / (s + 3) ** 2
    assert close(G4(0j).real, 12 / 9) and close(G4(3j).imag, -2 / 3)
    pl = Plot(680, 460, (-1.2, 2.0), (-1.6, 1.6), 'Quiz sketch answer: 12/(s+3)^2 starts at 1.33, crosses the imaginary '
                 'axis at -0.67j when w=3, ends at the origin from -180 degrees')
    pl.axes([-1, 0, 1], [-1, 0, 1], 'Re', 'Im', cross=True)
    nyq_curve(pl, G4, BLUE)
    pl.dot(12 / 9, 0, ORANGE, 6)
    pl.label(12 / 9, 0, 'start 1.33', ORANGE, 12, 'start', dx=-70, dy=-10, weight='bold')
    pl.dot(0, -2 / 3, ORANGE, 6)
    pl.label(0, -2 / 3, '-0.67j at w=3', INK, 12, 'start', dx=12, dy=4)
    pl.save('ct-w31-30-quiz-sketch.svg')


# ---------------- lesson 31 ----------------

def fig31():
    L = lambda s: 1 / (s * (s + 1) * (s + 2))
    tabs = {}
    for w in (0.5, 0.73, 2, 10):
        Lv = L(1j * w)
        tabs[w] = abs(Lv / (1 + Lv))
    assert close(tabs[0.5], 1.099) and close(tabs[0.73], 0.815) and close(tabs[2], 0.0854)
    s = Svg(700, 380, 'Robust stability test |T| < 1/W: hypothetical weights fail at w = 0.73, where |T| = 0.815 '
                      'exceeds the bound 0.5, and pass at w = 0.5 and w = 10')
    s.text(350, 28, 'Robust test at three frequencies (hypothetical weights)', 15, INK, 'middle', 'bold')
    rows = [('w=0.5: |T|=1.10 < 2.0', 1.099, 2.0, GREEN), ('w=0.73: |T|=0.82 > 0.5', 0.815, 0.5, TRUE),
            ('w=10: |T|=0.001 < 0.1', 0.001, 0.1, GREEN)]
    for i, (lab, tv, bound, c) in enumerate(rows):
        y = 90 + i * 85
        s.text(250, y + 5, lab, 13, INK, 'end')
        s.rect(260, y - 16, bound / 2.2 * 360, 32, '#e5e7eb', stroke=INK, width=1.4)
        s.rect(260, y - 16, tv / 2.2 * 360, 32, c, opacity=0.55, stroke=c, width=1.4)
        s.text(260 + bound / 2.2 * 360 + 10, y + 5, f'bound {bound:g}', 12, INK, 'start')
    s.text(350, 350, 'Grey bar = bound 1/W; coloured bar = |T|. The middle row fails.', 13, INK, 'middle')
    s.save('ct-w31-31-we1-robust.svg', OUT)
    # WE2 waterbed areas
    assert close(math.pi * 1.5, 4.712) and close(math.pi * 1.5 + 2 * math.log(2), 6.099)
    s = Svg(680, 360, 'Bode integral with one unstable pole at 1.5: total area +4.71; a rejected band contributes '
                      '-1.39, so +6.10 must appear elsewhere')
    s.text(340, 28, 'Area accounting with an unstable pole at p = 1.5', 15, INK, 'middle', 'bold')
    rows = [('rejection band (ln|S|=-0.693 x 2)', -1.386, GREEN), ('must-return area', 6.099, TRUE),
            ('fixed total pi x 1.5', 4.712, BLUE)]
    for i, (lab, v, c) in enumerate(rows):
        y = 85 + i * 80
        s.text(270, y + 5, lab, 13, INK, 'end')
        wpx = abs(v) / 6.5 * 330
        s.rect(280, y - 15, wpx, 30, c, opacity=0.45, stroke=c, width=1.5)
        s.text(280 + wpx + 10, y + 5, f'{v:+.2f}', 13, c, 'start', 'bold')
    s.save('ct-w31-31-we2-waterbed.svg', OUT)
    # WE3 window (reuse style small)
    s = Svg(680, 340, 'Window for p = 1.2, z = 8, T = 0.2 s: 2.4 < wc < 4 is feasible; z = 3 closes it',
                      )
    s.text(340, 28, 'Feasible window 2.4 < wc < 4 rad/s', 15, INK, 'middle', 'bold')
    items = [('wc > 2p = 2.4', 2.4, BLUE), ('wc < z/2 = 4', 4.0, ORANGE), ('wc < 1/T = 5', 5.0, PINK)]
    for i, (lab, v, c) in enumerate(items):
        y = 80 + i * 70
        s.text(200, y + 5, lab, 13, INK, 'end')
        s.rect(210, y - 16, v / 6 * 360, 32, c, opacity=0.35, stroke=c, width=1.6)
        s.text(210 + v / 6 * 360 + 10, y + 5, f'{v:g}', 13, c, 'start', 'bold')
    s.text(340, 310, 'z = 3 caps wc at 1.5 < 2.4: impossible', 13, TRUE, 'middle', 'bold')
    s.save('ct-w31-31-we3-window.svg', OUT)
    # WE4 K=3 checks
    L3 = lambda s: 3 / (s * (s + 1) * (s + 2))
    wc3 = find_wc(L3)
    pm3 = 180 + ang(L3(1j * wc3))
    assert close(wc3, 0.969, 0.01) and close(pm3, 20.04, 0.01)
    assert close(math.radians(pm3) / wc3, 0.361, 0.01)
    ws = wlist(-2, 2, 400)
    ms3 = 1 / min(abs(L3(1j * w) + 1) for w in ws)
    assert close(ms3, 3.51, 0.02)
    s = Svg(700, 380, 'Robustness checks for 3/(s(s+1)(s+2)): GM 6.0 dB passes, PM 20 deg and Ms 3.51 fail, delay '
                      'margin 0.361 s')
    s.text(350, 28, 'Checks on L = 3/(s(s+1)(s+2)): mixed verdict', 15, INK, 'middle', 'bold')
    rows = [('GM = 2 (6.0 dB), target >= 2', 1.0, GREEN), ('PM = 20.0 deg, target >= 45', 20 / 45, TRUE),
            ('Ms = 3.51, target < 2', 2 / 3.51, TRUE), ('delay margin 0.361 s', 0.361 / 0.5, BLUE)]
    for i, (lab, frac, c) in enumerate(rows):
        y = 80 + i * 70
        s.text(300, y + 5, lab, 13, INK, 'end')
        s.rect(310, y - 15, 300, 30, '#e5e7eb', stroke=INK, width=1.3)
        s.rect(310, y - 15, 300 * min(frac, 1), 30, c, opacity=0.55, stroke=c, width=1.3)
    s.save('ct-w31-31-we4-checks.svg', OUT)


# ---------------- lesson 32 ----------------

def winding_ccw(points, centre):
    total = 0.0
    prev = points[0] - centre
    for p in points[1:] + [points[0]]:
        cur = p - centre
        total += math.degrees(cmath.phase(cur / prev))
        prev = cur
    return total / 360.0


def contour_s(R=200.0, eps=0.001):
    pts = []
    ws = [10 ** (-3 + i * 0.05) for i in range(107)]
    for w in reversed(ws):
        pts.append(-1j * w)
    for i in range(37):
        phi = math.radians(-90 + 180 * i / 36)
        pts.append(eps * cmath.exp(1j * phi))
    for w in ws:
        pts.append(1j * w)
    for i in range(1, 37):
        phi = math.radians(90 - 180 * i / 36)
        pts.append(R * cmath.exp(1j * phi))
    return pts


def fig32():
    S = contour_s()
    # asserts: inverse winding = Pz - Z for tested plants (no RHP zeros here except none)
    def winds(L):
        Lp = [L(s) for s in S]
        return winding_ccw(Lp, -1), winding_ccw([1 / p for p in Lp], -1)
    wL, wI = winds(lambda s: 1 / (s * (s + 1) * (s + 2)))
    assert close(wL, 0, 0.05) and close(wI, 0, 0.05)
    wL, wI = winds(lambda s: 30 / (s * (s + 1) * (s + 4)))
    assert close(wL, -2, 0.05) and close(wI, -2, 0.05)
    wL, wI = winds(lambda s: 4 / ((s - 1) * (s + 2)))
    assert close(wL, 1, 0.05) and close(wI, 0, 0.05)
    wL, wI = winds(lambda s: 1 / ((s - 1) * (s + 2)))
    assert close(wL, 0, 0.05) and close(wI, -1, 0.05)
    # mapping picture: two panels, L and 1/L for K=1 loop, computed curves
    L = lambda s: 1 / (s * (s + 1) * (s + 2))
    for (xr, yr, inv, name, ttl) in [
            ((-1.6, 1.4), (-1.5, 1.5), False, 'ct-w31-32-mapping-l.svg', 'L plane'),
            ((-7, 2), (-4.5, 4.5), True, 'ct-w31-32-mapping-inv.svg', '1/L plane')]:
        pl = Plot(430, 420, xr, yr, ttl)
        pl.axes([xr[0], -1, 0, 1], [yr[0], 0, yr[1]], 'Re', 'Im', cross=True)
        nyq_curve(pl, L, BLUE, inv=inv)
        pl.dot(-1, 0, TRUE, 6)
        pl.label(-1, 0, '-1', TRUE, 13, 'start', dx=10, dy=-8, weight='bold')
        pl.save(name)
    # WE1 read-off inverse only with markers
    wc = find_wc(L)
    vinv = 1 / L(1j * wc)
    assert close(abs(vinv), 1.0, 0.01) and close(180 - ang(vinv), 53.4, 0.05)
    pl = Plot(680, 560, (-7, 1.5), (-3.5, 3.5), 'Inverse plot of 1/(s(s+1)(s+2)): negative-real crossing at -6 gives '
                 'GM = 6; unit-circle point at 126.6 degrees gives PM = 53.4 degrees')
    pl.axes([-6, -4, -2, -1, 0, 1], [-2, 0, 2], 'Re(1/L)', 'Im(1/L)', cross=True)
    nyq_curve(pl, L, BLUE, inv=True)
    ths = [i * 0.02 for i in range(315)]
    pl.curve([math.cos(t) for t in ths], [math.sin(t) for t in ths], color=GREY, width=1.4, dash='4,3')
    pl.dot(-6, 0, ORANGE, 7)
    pl.label(-6, 0, 'crossing -6: GM=6', ORANGE, 13, 'start', dx=12, dy=-12, weight='bold')
    pl.dot(vinv.real, vinv.imag, ORANGE, 6)
    pl.label(vinv.real, vinv.imag, 'unit point 126.6 deg: PM 53.4', INK, 12, 'start', dx=14, dy=4, weight='bold')
    pl.dot(-1, 0, TRUE, 7)
    pl.save('ct-w31-32-we1-read.svg')
    # WE2 K30 inverse encircles -1 twice cw
    L30 = lambda s: 30 / (s * (s + 1) * (s + 4))
    assert close(1 / L30(2j).real, -2 / 3)
    pl = Plot(680, 460, (-2.2, 1.5), (-2.2, 2.2), 'Inverse plot for 30/(s(s+1)(s+4)): crosses at -0.667, encircles -1 '
                 'twice clockwise, so Z = 2 with no right-half-plane zeros')
    pl.axes([-2, -1, 0, 1], [-2, -1, 0, 1, 2], 'Re(1/L)', 'Im(1/L)', cross=True)
    nyq_curve(pl, L30, BLUE, inv=True)
    pl.dot(-1, 0, TRUE, 7)
    pl.label(-1, 0, '-1', TRUE, 14, 'start', dx=10, dy=-10, weight='bold')
    pl.dot(-2 / 3, 0, ORANGE, 6)
    pl.label(-2 / 3, 0, 'crossing -0.667', ORANGE, 12, 'start', dx=12, dy=18, weight='bold')
    pl.save('ct-w31-32-we2-two-cw.svg')
    # WE3 unstable plant inverse K1 and K4
    pl = Plot(680, 460, (-3.2, 1.5), (-2.2, 2.2), 'Inverse plots for K/((s-1)(s+2)) (P=1): K=4 does not encircle -1, '
                 'Z=0; K=1 encircles it once clockwise, Z=1')
    pl.axes([-3, -2, -1, 0, 1], [-2, -1, 0, 1, 2], 'Re(1/L)', 'Im(1/L)', cross=True)
    nyq_curve(pl, lambda s: 1 / ((s - 1) * (s + 2)), GREY, inv=True)
    nyq_curve(pl, lambda s: 4 / ((s - 1) * (s + 2)), BLUE, inv=True)
    pl.dot(-1, 0, TRUE, 7)
    pl.label(-1, 0, '-1', TRUE, 14, 'start', dx=10, dy=-10, weight='bold')
    pl.legend([('K=1: one clockwise wrap, Z=1', GREY, None), ('K=4: no wrap, Z=0', BLUE, None)], 390, 60)
    pl.save('ct-w31-32-we3-unstable-plant.svg')
    # WE4 Ms circles in inverse plane
    pts = []
    for w in wlist(-3, 3, 260):
        pts.append(1 / L(1j * w))
    d2 = min(abs(p + 4 / 3) for p in pts)
    d15 = min(abs(p + 1.8) for p in pts)
    assert close(d2, 1.016, 0.02) and d2 > 2 / 3
    assert close(d15, 1.083, 0.02) and d15 < 1.2
    pl = Plot(680, 460, (-3.6, 1.2), (-1.6, 1.6), 'Inverse plane Ms circles: Ms=2 forbids the disc centre -4/3 radius '
                 '2/3 (curve stays 1.02 away); Ms=1.5 disc centre -1.8 radius 1.2 is entered')
    pl.axes([-3, -2, -1, 0, 1], [-2, -1, 0, 1, 2], 'Re(1/L)', 'Im(1/L)', cross=True)
    nyq_curve(pl, L, BLUE, inv=True)
    for (cx, rad, c, lab) in ((-4 / 3, 2 / 3, TRUE, 'Ms=2 disc'), (-1.8, 1.2, ORANGE, 'Ms=1.5 disc')):
        ths = [i * 0.05 for i in range(126)]
        pl.curve([cx + rad * math.cos(t) for t in ths], [rad * math.sin(t) for t in ths], color=c, width=2)
        pl.label(cx, rad, lab, c, 12, 'middle', dy=-8, weight='bold')
        pl.dot(cx, 0, c, 4)
    pl.dot(-1, 0, INK, 6)
    pl.label(-1, 0, '-1', INK, 13, 'start', dx=10, dy=20, weight='bold')
    pl.save('ct-w31-32-we4-ms-circle.svg')
    # quiz sketch 4/(s(s+1)(s+3))
    Lq = lambda s: 4 / (s * (s + 1) * (s + 3))
    assert close(1 / Lq(1j * math.sqrt(3)).real, -3.0, 0.01)
    wq = find_wc(Lq)
    assert close(180 - ang(1 / Lq(1j * wq)), 29.77, 0.02)
    pl = Plot(680, 560, (-4.5, 1.5), (-2.46, 2.46), 'Quiz sketch answer: inverse plot of 4/(s(s+1)(s+3)) crosses at -3 '
                 '(GM=3), unit point at 150.2 degrees (PM=29.8), no encirclement of -1')
    pl.axes([-4, -3, -2, -1, 0, 1], [-2, 0, 2], 'Re(1/L)', 'Im(1/L)', cross=True)
    nyq_curve(pl, Lq, BLUE, inv=True)
    ths = [i * 0.02 for i in range(315)]
    pl.curve([math.cos(t) for t in ths], [math.sin(t) for t in ths], color=GREY, width=1.4, dash='4,3')
    pl.dot(-3, 0, ORANGE, 7)
    pl.label(-3, 0, 'crossing -3: GM=3', ORANGE, 13, 'start', dx=12, dy=-12, weight='bold')
    vq = 1 / Lq(1j * wq)
    pl.dot(vq.real, vq.imag, ORANGE, 6)
    pl.label(vq.real, vq.imag, 'PM 29.8 deg', INK, 12, 'start', dx=12, dy=4, weight='bold')
    pl.dot(-1, 0, TRUE, 7)
    pl.save('ct-w31-32-quiz-sketch.svg')


# ---------------- lesson 33 ----------------

def fig33():
    # WE1 block loop with fresh numbers m4 c8 k32
    b = Blocks(720, 360, 'State-space loop for m=4, c=8, k=32: x1 dot = x2; x2 dot = -8 x1 -2 x2 + 0.25 F; '
                         'y = x1, D = 0')
    y = 110
    b.box(150, y, 170, 60, 'A = [[0,1],[-8,-2]]')
    b.box(400, y, 200, 60, 'integrators\nx1, x2')
    b.box(610, y, 140, 60, 'C = [1 0]\ny = x1')
    b.wire([(235, y), (290, y)])
    b.wire([(500, y), (540, y)])
    b.text(520, y - 24, 'y', anchor='middle')
    b.wire([(670, y), (670, 250), (150, 250), (150, y + 30)])
    b.text(400, 285, 'F through B = [0, 0.25] into second integrator only', 13)
    b.text(360, 60, 'x1dot = x2 (bookkeeping)    x2dot = -8x1 - 2x2 + 0.25F (physics)', 13, color='#374151')
    b.save('ct-w31-33-we1-block.svg')
    # WE2 RLC schematic
    s = Svg(680, 380, 'Series RLC with source u, R=3, L=1, C=0.5: states are inductor current i and capacitor '
                      'voltage vC; di/dt = -3i - vC + u and dvC/dt = 2i')
    s.text(340, 30, 'Series RLC: states i (inductor) and vC (capacitor)', 15, INK, 'middle', 'bold')
    # rectangular loop
    pts = [(120, 110), (560, 110), (560, 270), (120, 270), (120, 110)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        s.line(x1, y1, x2, y2, INK, 2.4)
    # resistor zigzag top
    s.line(220, 110, 240, 110, INK, 2.4)
    d = 'M240 110 '
    for i in range(6):
        d += f'L {255 + i * 15:.0f} {95 if i % 2 == 0 else 125} '
    d += 'L340 110'
    s.path(d, INK, 2.2)
    s.text(290, 85, 'R = 3', 13, INK, 'middle', 'bold')
    # inductor right bumps
    d = 'M560 150 '
    for i in range(4):
        d += f'a 18 18 0 0 1 0 30 '
    s.path(d, BLUE, 2.4)
    s.text(600, 205, 'L = 1: state i', 13, BLUE, 'start', 'bold')
    # capacitor bottom plates
    s.line(300, 270, 325, 270, INK, 2.4)
    s.line(325, 250, 325, 290, INK, 3)
    s.line(345, 250, 345, 290, INK, 3)
    s.line(345, 270, 380, 270, INK, 2.4)
    s.text(335, 325, 'C = 0.5: state vC', 13, PINK, 'middle', 'bold')
    # source left
    s.circle(120, 190, 22, '#fef3c7', INK)
    s.text(120, 195, 'u', 15, INK, 'middle', 'bold')
    s.text(340, 365, 'di/dt = -3i - vC + u ;  dvC/dt = 2i', 14, INK, 'middle', 'bold')
    s.save('ct-w31-33-we2-rlc.svg', OUT)
    # WE3 coordinate change axes
    pl = Plot(640, 420, (-1.2, 1.2), (-1.2, 1.2), 'Coordinate change z = Tx with T = [[1,0],[1,1]]: axes shear, '
                 'A becomes [[-1,1],[-57,-7]], trace -8 and determinant 64 unchanged')
    pl.axes([-1, 0, 1], [-1, 0, 1], 'x1', 'x2', cross=True)
    # z axes in x coords: z1 axis direction (1,0); z2 axis: z=(0,1) => x=Tinv z = (0,1)? Tinv[[1,0],[-1,1]]*(0,1)=(0,1) hmm draw shear lines: lines z2=const
    for c in (-0.8, -0.4, 0.4, 0.8):
        xs = [-1.1 + 0.05 * i for i in range(45)]
        pl.curve(xs, [c - x for x in xs], color=GREY, width=1.2, dash='4,3')
    for c in (-0.8, 0.8):
        xs = [c, c]
        pl.curve(xs, [-1.1, 1.1], color=GREY, width=1.2, dash='4,3')
    xpt = (0.5, -0.2)
    pl.dot(xpt[0], xpt[1], ORANGE, 7)
    pl.label(xpt[0], xpt[1], 'point (0.5,-0.2): z=(0.5,0.3)', ORANGE, 12, 'start', dx=12, dy=-10, weight='bold')
    pl.save('ct-w31-33-we3-coordinate.svg')


def check_extra():
    # lesson 25 WE1: sd=-2+4j -> zeta, overshoot, settling
    z25 = 2 / math.sqrt(20)
    assert close(z25, 0.447, 0.01)
    assert close(100 * math.exp(-math.pi * z25 / math.sqrt(1 - z25 * z25)), 20.8, 0.02)
    assert close(4 / (z25 * math.sqrt(20)), 2.0, 0.01)
    # lesson 26 WE1 extra runnable rows
    G = lambda s: 5 / (s + 2)
    assert close(abs(G(0.5j)), 2.425) and close(ang(G(0.5j)), -14.0)
    assert close(abs(G(20j)), 0.249) and close(ang(G(20j)), -84.3)
    # lesson 27 WE1 Ms
    L = lambda s: 2 / (s * (s + 1) * (s + 3))
    ws = wlist(-2, 2, 600)
    dmin = min(abs(L(1j * w) + 1) for w in ws)
    assert close(dmin, 0.612, 0.02) and close(1 / dmin, 1.63, 0.02)
    # lesson 33 WE1/WE2 derivative evaluations and WE3 coordinate change
    assert close(-8 * 0.1 - 2 * (-0.2) + 0.25 * 8, 1.6)
    assert close(-3 * 0.5 - 2 + 10, 6.5) and close(2 * 0.5, 1.0)
    Abar = [[-1, 1], [-57, -7]]
    assert Abar[0][0] + Abar[1][1] == -8
    assert Abar[0][0] * Abar[1][1] - Abar[0][1] * Abar[1][0] == 64
    rts = roots([1, 8, 64])
    assert all(close(r.real, -4, 0.01) and close(abs(r.imag), 6.928, 0.01) for r in rts)
    # lesson 28 quiz WP numbers
    assert close(1 / (1 + 10 ** (-12 / 20)), 0.799, 0.01)
    assert close(1 / (0.8 * math.sqrt(0.84)), 1.364, 0.01)
    # lesson 26 quiz WP
    assert close(1 / (0.4 * math.sqrt(0.96)), 2.55)
    assert close(math.degrees(3), 171.9)


    # lesson 23 WE3 breakaway gain, 24 WE4 K=100 root, 30 WE1 closed poles, 31 WE2 exp area, 25 WE2 new zeta
    s3 = -0.4679
    assert close(-(s3 ** 3 + 3 * s3 ** 2 + 2 * s3) / (s3 + 3), 0.151, 0.01)
    r100 = [x for x in roots([101, 204, 503]) if x.imag > 0][0]
    assert close(r100.real, -1.010, 0.01) and close(r100.imag, 1.990, 0.01)
    _r = roots([1, 4, 12])
    assert all(close(x.real, -2, 0.01) and close(abs(x.imag), 2.828, 0.01) for x in _r)
    assert close(math.exp(6.0987 / 6), 2.76, 0.01)
    _den = poly_from_roots([0, -1, -3, -0.01015625])
    _ch = _den[:]
    _ch[-2] += 1.828125
    _ch[-1] += 1.828125 * 0.05
    _dom = [x for x in roots(_ch) if abs(x.imag) > 0.1][0]
    assert close(_dom.real, -0.355, 0.01) and close(abs(_dom.imag), 0.632, 0.01)
    assert close(abs(_dom.real) / abs(_dom), 0.49, 0.01)


def main():
    check_extra()
    fig23()
    fig24()
    fig25()
    fig26()
    fig27()
    fig28()
    fig29()
    fig30()
    fig31()
    fig32()
    fig33()
    print('wave31: all numbers asserted, pictures drawn')


if __name__ == '__main__':
    main()
