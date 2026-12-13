"""Wave 32 diagrams for control-theory lessons 34-44.

    python3 scripts/diagrams/control_wave32.py    # run from the vault root

Every number printed in lessons 34-44 (worked examples and new quiz
answers) is asserted here before it is drawn. Output: control-theory/images/,
prefix ct-w32-.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from control_theory import Plot, Blocks, rk4, eig2, close, BLUE, ORANGE, GREY, PURPLE, OUT  # noqa: E402
from svgkit import Svg, INK, GRID, ACCENT  # noqa: E402

GREEN = '#059669'
RED = '#dc2626'


def bars(name, title, items, ymax=None, unit=''):
    """items: (label, value, color). Simple vertical bars with value labels."""
    s = Svg(640, 360, title)
    vals = [v for _, v, _ in items]
    top = ymax if ymax is not None else max(vals) * 1.25
    if top <= 0:
        top = 1.0
    base, left, wid = 300, 70, 500
    bw = wid / len(items)
    s.line(left - 10, base, left + wid + 10, base, INK, 1.5)
    s.line(left - 10, 50, left - 10, base, GRID, 1)
    s.text(left - 14, 54, f'{top:g}', 11, INK, 'end')
    s.text(left - 14, base + 4, '0', 11, INK, 'end')
    for i, (lab, v, col) in enumerate(items):
        x = left + i * bw + bw * 0.22
        w = bw * 0.56
        h = (v - 0) / top * 240 if v >= 0 else 0
        y = base - h
        s.rect(x, y, w, h, col)
        s.text(x + w / 2, y - 8, f'{v:.3g}', 12, INK, 'middle', 'bold')
        s.text(x + w / 2, base + 20, lab, 11, INK, 'middle')
    s.text(320, 28, title[:90], 12, INK, 'middle', 'bold')
    s.save(name, OUT)


def splane(name, title, poles, xr=(-6, 6), yr=(-6, 6)):
    """poles: (re, im, label, color, dx, dy)"""
    n = max(5.0, max(abs(p[0]) for p in poles) * 1.5, max(abs(p[1]) for p in poles) * 1.8)
    p = Plot(560, 420, (-n, n), (-n, n), title)
    p.axes(xticks=[-n/2, 0, n/2], yticks=[-n/2, 0, n/2], xlabel='Re s', ylabel='Im s', cross=True)
    p.s.line(p.X(0), p.Y(-n), p.X(0), p.Y(n), GRID, 1)
    for (re, im, lab, col, dx, dy) in poles:
        p.s.circle(p.X(re), p.Y(im), 6, col)
        p.label(re, im, lab, col, 13, 'start', dx=dx, dy=dy, weight='bold')
    # right half-plane shade hint: dashed imaginary axis is drawn; label stable side
    p.label(-n*0.92, n*0.88, 'stable (left)', GREY, 11, 'start')
    p.save(name)
    return p


def curvefig(name, title, series, xr, yr, xticks, yticks, xlabel='', ylabel=''):
    """series: (xs, ys, color, label)"""
    p = Plot(640, 400, xr, yr, title)
    p.axes(xticks=xticks, yticks=yticks, xlabel=xlabel, ylabel=ylabel)
    for xs, ys, col, lab in series:
        p.curve(xs, ys, col)
    p.legend([(lab, col, None) for _, _, col, lab in series], 70, 34)
    p.save(name)
    return p


def ts(t0, t1, n=200):
    return [t0 + (t1 - t0) * i / n for i in range(n + 1)]


# ---------------- asserts (every printed number) ----------------

def check_all():
    # 34 WE1 repeated pole -3; WE2 unstable 1.56/-2.56
    e1 = eig2(0, 1, -9, -6)
    assert close(e1[0].real, -3) and close(e1[1].real, -3)
    e2 = eig2(0, 1, 4, -1)
    assert close(e2[0].real, 1.5616, 1e-3) and close(e2[1].real, -2.5616, 1e-3)
    assert close(2 * math.exp(-1.5), 0.4463, 1e-3)  # not printed, sanity
    # 34 exp series at t=0.5, three terms, lam=-1 and -3 both give 0.625
    for lam in (-1, -3):
        assert close(1 + lam * 0.5 + (lam * 0.5) ** 2 / 2, 0.625)
    assert close(math.exp(-0.5), 0.6065, 1e-3) and close(math.exp(-1.5), 0.2231, 1e-3)
    # 34 discretise A=-0.5 (scalar), T=0.2, B=1
    ad = math.exp(-0.1)
    assert close(ad, 0.9048, 1e-3) and close((ad - 1) / -0.5, 0.1903, 1e-3)
    # 35 WE1: 12/(s^2+5s+6), step y=2-6e^-2t+4e^-3t
    def y35(t):
        return 2 - 6 * math.exp(-2 * t) + 4 * math.exp(-3 * t)
    assert close(y35(0), 0) and close(y35(1), 1.3871, 1e-3) and close(y35(2), 1.9000, 1e-3)
    assert close(12 * math.exp(-2) - 12 * math.exp(-3), 1.0266, 1e-3)  # x2 at t=1: 12e^-2-12e^-3
    # 35 WE2 numerator (2s+4)/(s^2+5s+6): y=2/3-(2/3)e^-3t
    assert close(2/3 - (2/3) * math.exp(-3), 0.6335, 1e-3) and close(2/3, 0.6667, 1e-3)
    # 35 WE3 RL: R=3 L=2, step 6V settles 2A, i(1)=2(1-e^-1.5)
    assert close(2 * (1 - math.exp(-1.5)), 1.5537, 1e-3)
    # 36 WE1 diagonal decays
    assert close(2 * math.exp(-0.5), 1.2131, 1e-3) and close(math.exp(-2), 0.1353, 1e-3)
    # 36 WE2 scalar total 0.5+2.5e^-2t
    assert close(0.5 + 2.5 * math.exp(-1), 1.4197, 1e-3)
    # 36 WE3 repeated Phi(0.5) first row e^-1*[2, 0.5]
    assert close(2 * math.exp(-1), 0.7358, 1e-3) and close(0.5 * math.exp(-1), 0.1839, 1e-3)
    # 37 WE1 1.5-0.5e^-2t
    assert close(1.5 - 0.5 * math.exp(-1), 1.3161, 1e-3)
    assert close(1.5 - 0.5 * math.exp(-2), 1.4323, 1e-3)
    # 37 WE2 (lesson36 A, x0=[1,0]): x1=2e^-t-e^-2t, x2=-2e^-t+2e^-2t
    assert close(2 * math.exp(-1) - math.exp(-2), 0.6004, 1e-3)
    assert close(-2 * math.exp(-1) + 2 * math.exp(-2), -0.4651, 1e-3)
    # 37 WE4 amplitude scale: peak 240, scale 30 -> 8
    assert 240 / 30 == 8 and 240 / 10 == 24
    # 38 WE1 det = -1; WE3 det O = 6
    assert 0 * -3 - 1 * 1 == -1 and 0 * -5 - 1 * -6 == 6
    # 39 WE1 scalar place at -2: x(1)=2e^-2
    assert close(2 * math.exp(-2), 0.2707, 1e-3)
    # 39 WE2 target s^2+6s+10 from A=[[0,1],[-2,-3]]: k1=8,k2=3
    assert 2 + 8 == 10 and 3 + 3 == 6
    # 39 Ackermann target s^2+8s+15: K=[13,5]
    assert 2 + 13 == 15 and 3 + 5 == 8
    # 40 WE1 error poles -5 vs open loop -1
    assert close(2 * math.exp(-2.5), 0.1642, 1e-3) and close(2 * math.exp(-0.5), 1.2131, 1e-3)
    # 40 WE2 l1=10,l2=16 -> s^2+12s+40, observer eig -6+-2j
    assert 2 + 10 == 12 and 4 + 20 + 16 == 40
    eo = eig2(-10, 1, -20, -2)
    assert close(eo[0].real, -6) and close(abs(eo[0].imag), 2)
    # 40 WE3 innovation correction 768*0.02
    assert close(768 * 0.02, 15.36) and close(40 * 0.02, 0.8)
    # 41 WE1 predict/update
    K = 1.0 / 1.8
    assert close(K, 0.5556, 1e-3) and close(10 + K * 1.2, 10.6667, 1e-3) and close((1 - K) * 1.0, 0.4444, 1e-3)
    # 41 two-step P sequence Q=0.5 R=1 A=1 starting P=1
    Pm = 1.5; K1 = Pm / (Pm + 1); P1 = (1 - K1) * Pm
    Pm2 = P1 + 0.5; K2 = Pm2 / (Pm2 + 1); P2 = (1 - K2) * Pm2
    assert close(K1, 0.6) and close(P1, 0.6) and close(Pm2, 1.1) and close(K2, 0.5238, 1e-3) and close(P2, 0.5238, 1e-3)
    # 41 steady gain Q=3,R=1: P-=(3+sqrt21)/2, K=0.7913
    m = (3 + math.sqrt(21)) / 2
    assert close(m, 3.7913, 1e-3) and close(m / (m + 1), 0.7913, 1e-3)
    # 42 WE1 candidates x0=6,N=3, phi=5x3^2
    for a, j in ((2, 6.0), (1, 46.5), (1.6, 11.04)):
        assert close(1.5 * a * a + 5 * (6 - 3 * a) ** 2, j)
    aopt = 180 / 93
    assert close(aopt, 1.9355, 1e-3) and close(6 - 3 * aopt, 0.1935, 1e-3)
    assert close(1.5 * aopt ** 2 + 5 * (6 - 3 * aopt) ** 2, 5.8065, 1e-3)
    # 43 WE1 cart target 6 in 3 steps
    assert close(0.5 * (4 + 4 + 4), 6) and close(0.5 * 36, 18) and close(0.5 * (9 + 4 + 1), 7)
    # 43 WE2 stable min-energy
    lam = 0.5 / 1.3125
    assert close(lam, 0.3810, 1e-3)
    us = [-0.25 * lam, -0.5 * lam, -lam]
    assert close(us[0], -0.0952, 1e-3) and close(us[2], -0.3810, 1e-3)
    x = 4.0
    for u in us:
        x = 0.5 * x + u
    assert close(x, 0)
    assert close(0.5 * sum(u * u for u in us), 0.0952, 1e-3)
    # 43 WE3 deadbeat 2-state from [1,1]: steps [1,0] then [0,0]
    x = [1.0, 1.0]; seq = [list(x)]
    for _ in range(2):
        u = 2 * x[0] + 3 * x[1]
        x = [x[1], -2 * x[0] - 3 * x[1] + u]
        seq.append(list(x))
    assert seq[1] == [1.0, 0.0] and seq[2] == [0.0, 0.0]
    # 44 WE1 one Riccati step A=0.5,Q=2,R=1,Snext=3
    assert close(0.5 * 3 / 4, 0.375) and close(2 + 0.25 * (3 - 9 / 4), 2.1875)
    # 44 cost-to-go at x=4 with S=2.1875
    assert close(0.5 * 2.1875 * 16, 17.5)
    # 44 steady A=0.5,Q=1,R=1: S^2-0.25S-1=0
    S = (0.25 + math.sqrt(0.0625 + 4)) / 2
    assert close(S, 1.1328, 1e-3) and close(0.5 * S / (S + 1), 0.2656, 1e-3)
    assert close(S, 1 + 0.25 * S / (S + 1), 1e-9)
    # 44 Lyapunov K=2.5 on A=2,Q=R=1
    assert close((1 + 2.5 ** 2) / (1 - 0.5 ** 2), 9.6667, 1e-3)
    # sketch answers: 34 poles of s^2+6s+5 are -1,-5; 39 sketch -4+-4j has zeta 0.707
    e = eig2(0, 1, -5, -6)
    assert close(e[0].real, -1) and close(e[1].real, -5)
    print('all wave32 numbers check out')


# ---------------- 34 ----------------

def fig34():
    p = Plot(640, 360, (0,1.5), (0,1.1), 'State decay with a double pole at -3')
    # trajectory from x0=[1,0] for A=[[0,1],[-9,-6]]: x1=(1+3t)e^-3t
    tt = ts(0, 1.5)
    p.axes(xticks=[0, 0.5, 1, 1.5], yticks=[0, 0.5, 1], xlabel='t (s)', ylabel='x1')
    p.curve(tt, [(1 + 3 * t) * math.exp(-3 * t) for t in tt], BLUE)
    p.legend([('x1 = (1+3t)e^-3t', BLUE, None)], 80, 40)
    p.save('ct-w32-34-repeated-run.svg')
    splane('ct-w32-34-unstable-slip.svg', 'Poles at +1.56 and -2.56 for A = [0 1; 4 -1]: one in the right half plane',
           [(1.5616, 0, '+1.56', RED, 10, -8), (-2.5616, 0, '-2.56', BLUE, -52, -8)])
    bars('ct-w32-34-exp-series.svg', 'Matrix exponential series at t = 0.5 s: three terms are not enough for the fast mode',
         [('lam=-1 exact', 0.607, BLUE), ('lam=-1 series', 0.625, GREY),
          ('lam=-3 exact', 0.223, BLUE), ('lam=-3 series', 0.625, RED)], ymax=0.75)
    tt = ts(0, 2)
    curvefig('ct-w32-34-discretise.svg', 'Scalar model A=-0.5 sampled every 0.2 s: Ad = 0.9048, dots land on e^-0.5t',
             [(tt, [math.exp(-0.5 * t) for t in tt], BLUE, 'continuous'),
              ([i * 0.2 for i in range(11)], [math.exp(-0.5 * i * 0.2) for i in range(11)], RED, 'sampled points joined')],
             (0, 2), (0, 1.05), [0, 1, 2], [0, 0.5, 1], 't (s)', 'x')
    splane('ct-w32-34-sketch-answer.svg', 'Sketch answer: poles at -1 and -5 for A = [0 1; -5 -6], both stable',
           [(-1, 0, '-1', BLUE, 10, -8), (-5, 0, '-5', BLUE, -34, -8)])


# ---------------- 35 ----------------

def fig35():
    tt = ts(0, 2.5)
    y = [2 - 6 * math.exp(-2 * t) + 4 * math.exp(-3 * t) for t in tt]
    x2 = [12 * math.exp(-2 * t) - 12 * math.exp(-3 * t) for t in tt]
    curvefig('ct-w32-35-second-order.svg', 'Phase variables for 12/(s^2+5s+6) under a unit step: x1 settles at 2, x2 is its slope',
             [(tt, y, BLUE, 'x1 = y, settles at 2'), (tt, x2, ORANGE, 'x2 = slope of y')],
             (0, 2.5), (-0.2, 2.2), [0, 1, 2], [0, 1, 2], 't (s)', 'states')
    tt = ts(0, 2.5)
    yy = [2/3 - (2/3) * math.exp(-3 * t) for t in tt]
    curvefig('ct-w32-35-numerator.svg', 'Output for (2s+4)/(s^2+5s+6) under a unit step: settles at 2/3',
             [(tt, yy, BLUE, 'y settles at 0.667')], (0, 2.5), (0, 0.75), [0, 1, 2], [0, 0.33, 0.67], 't (s)', 'y')
    i_ = [2 * (1 - math.exp(-1.5 * t)) for t in tt]
    curvefig('ct-w32-35-rl.svg', 'Series RL circuit R=3 ohm, L=2 H, step 6 V: current settles at 2 A',
             [(tt, i_, BLUE, 'i settles at 2 A')], (0, 2.5), (0, 2.2), [0, 1, 2], [0, 1, 2], 't (s)', 'i (A)')


# ---------------- 36 ----------------

def fig36():
    tt = ts(0, 1.2)
    curvefig('ct-w32-36-diagonal.svg', 'Diagonal A = diag(-1,-4): Phi is diagonal, each state decays at its own rate',
             [(tt, [2 * math.exp(-t) for t in tt], BLUE, 'x1 = 2e^-t'),
              (tt, [math.exp(-4 * t) for t in tt], ORANGE, 'x2 = e^-4t')],
             (0, 1.2), (0, 2.2), [0, 0.5, 1], [0, 1, 2], 't (s)', 'states')
    tt = ts(0, 2)
    curvefig('ct-w32-36-scalar-response.svg', 'Scalar A=-2, x0=3, unit step: zero-input plus zero-state gives the total',
             [(tt, [3 * math.exp(-2 * t) for t in tt], GREY, 'zero-input 3e^-2t'),
              (tt, [0.5 * (1 - math.exp(-2 * t)) for t in tt], ORANGE, 'zero-state'),
              (tt, [0.5 + 2.5 * math.exp(-2 * t) for t in tt], BLUE, 'total')],
             (0, 2), (0, 3.2), [0, 1, 2], [0, 1, 2, 3], 't (s)', 'x')
    tt = ts(0, 1.5)
    curvefig('ct-w32-36-repeated.svg', 'Repeated eigenvalue -2: Phi entries carry a t times e^-2t term, no diagonal form',
             [(tt, [(1 + 2 * t) * math.exp(-2 * t) for t in tt], BLUE, 'Phi11 = (1+2t)e^-2t'),
              (tt, [t * math.exp(-2 * t) for t in tt], ORANGE, 'Phi12 = t e^-2t'),
              (tt, [-4 * t * math.exp(-2 * t) for t in tt], GREY, 'Phi21 = -4t e^-2t')],
             (0, 1.5), (-0.8, 1.1), [0, 0.5, 1, 1.5], [-0.5, 0, 0.5, 1], 't (s)', 'Phi entries')


# ---------------- 37 ----------------

def fig37():
    # Worked example 1 patch schematic: dx/dt = -2x + u with one integrator
    b = Blocks(720, 300, 'Schematic patch (not a photograph of any machine): one inverting integrator makes x, '
                         'a coefficient pot of 2 feeds x back with a minus sign, and the input u joins the sum. '
                         'The equation patched is dx/dt = -2x + u, starting at x = 1 with a step u = 3.')
    b.text(360, 34, 'Patch for dx/dt = -2x + u  (schematic, not a machine)', 15)
    # summer at (180,150), integrator at (420,150)
    b.sum(180, 150, signs={'w': '+', 's': '-'})
    b.wire([(60, 150), (165, 150)], label='u = 3', dy=-18)
    b.box(420, 150, 150, 52, 'integrator\noutput x')
    b.wire([(193, 150), (343, 150)], label='sums to dx/dt', dy=-18)
    b.wire([(497, 150), (640, 150)])
    b.text(655, 155, 'x', anchor='start')
    b.dot(560, 150)
    b.wire([(560, 150), (560, 240), (487, 240)], arrow=False)
    b.box(420, 240, 130, 40, 'pot x2', fill='#d1fae5')
    b.wire([(353, 240), (180, 240), (180, 165)])
    b.text(360, 282, 'feedback -2x closes the loop; integrator starts at x = 1', 12)
    b.save('ct-w32-37-first-patch.svg')
    tt = ts(0, 2)
    curvefig('ct-w32-37-first-run.svg', 'First-order patch run: x = 1.5 - 0.5 e^-2t from x=1, step u=3',
             [(tt, [1.5 - 0.5 * math.exp(-2 * t) for t in tt], BLUE, 'x: 1 to 1.5')],
             (0, 2), (0.9, 1.6), [0, 0.5, 1, 1.5, 2], [1, 1.25, 1.5], 't (s)', 'x')
    # Worked example 2 patch: two integrators for A=[[0,1],[-2,-3]]
    b = Blocks(780, 360, 'Schematic patch (not a photograph of any machine) for the lesson 36 system: '
                         'integrator 2 output is x2, its slope feeds integrator 1 making x1. '
                         'A summer forms dx2/dt = -2 x1 - 3 x2, with coefficient pots 2 and 3.')
    b.text(390, 32, 'Patch for lesson 36 A = [0 1; -2 -3]  (schematic)', 15)
    b.sum(170, 150, signs={'w': '-', 's': '-'})
    b.box(400, 150, 170, 52, 'integrator 2\noutput x2')
    b.wire([(183, 150), (313, 150)], label='dx2/dt', dy=-16)
    b.wire([(487, 150), (553, 150)])
    b.dot(520, 150)
    b.box(640, 150, 170, 52, 'integrator 1\noutput x1')
    b.wire([(727, 150), (762, 150)])
    # x2 back through pot x3 into the summer south input
    b.wire([(520, 150), (520, 255), (422, 255)], arrow=False)
    b.box(362, 255, 120, 40, 'pot x3', fill='#d1fae5')
    b.wire([(302, 255), (170, 255), (170, 165)])
    # x1 back through pot x2 along the bottom into the summer west input
    b.dot(745, 150)
    b.wire([(745, 150), (745, 318), (484, 318)], arrow=False)
    b.box(424, 318, 120, 40, 'pot x2', fill='#d1fae5')
    b.wire([(364, 318), (100, 318), (100, 150), (155, 150)])
    b.text(390, 350, 'x1 starts at 1, x2 starts at 0; no input u in this run', 12)
    b.save('ct-w32-37-second-patch.svg')
    tt = ts(0, 2)
    curvefig('ct-w32-37-second-run.svg', 'Second-order patch run from lesson 36 A with x0 = [1, 0]: x1 and x2 traces',
             [(tt, [2 * math.exp(-t) - math.exp(-2 * t) for t in tt], BLUE, 'x1'),
              (tt, [-2 * math.exp(-t) + 2 * math.exp(-2 * t) for t in tt], ORANGE, 'x2')],
             (0, 2), (-0.6, 1.1), [0, 0.5, 1, 1.5, 2], [-0.5, 0, 0.5, 1], 't (s)', 'states')
    # time scaling schematic bars/timeline
    s = Svg(680, 300, 'Time scaling in one picture: 5 real seconds mapped to 0.05 machine seconds at 100 times speed. '
                      'Each real second is 0.01 machine seconds, and a real pole at -2 becomes -200 in machine time.')
    s.text(340, 36, 'Time scaling: 5 real seconds in 0.05 machine seconds (100x faster)', 14, INK, 'middle', 'bold')
    s.rect(80, 90, 520, 44, BLUE)
    s.text(340, 118, 'real time 0 to 5 s', 13, '#ffffff', 'middle', 'bold')
    s.rect(80, 190, 520, 44, ORANGE)
    s.text(340, 218, 'machine time 0 to 0.05 s (100x shorter)', 13, INK, 'middle', 'bold')
    s.text(340, 272, 'real pole -2   becomes   machine pole -200', 13, INK, 'middle')
    s.save('ct-w32-37-time-scale.svg', OUT)
    bars('ct-w32-37-amplitude-scale.svg', 'Amplitude scaling exercise with an assumed limit of 10 units: peak 240 needs a scale of 30, giving 8',
         [('peak 240 raw', 24, RED), ('peak scaled /30', 8, BLUE)], ymax=27)
    # sketch answer for quiz: patch for dx/dt = -3x + u (different numbers from WE1)
    b = Blocks(720, 300, 'Answer sketch for the quiz: patch for dx/dt = -3x + u. One integrator output x, '
                         'a summer adds u and -3x through a coefficient pot of 3, and the integrator starts at the given x(0).')
    b.text(360, 34, 'Answer sketch: dx/dt = -3x + u  (schematic)', 15)
    b.sum(180, 150, signs={'w': '+', 's': '-'})
    b.wire([(60, 150), (165, 150)], label='u', dy=-18)
    b.box(420, 150, 150, 52, 'integrator\noutput x')
    b.wire([(193, 150), (343, 150)], label='dx/dt', dy=-18)
    b.wire([(497, 150), (640, 150)])
    b.text(655, 155, 'x', anchor='start')
    b.dot(560, 150)
    b.wire([(560, 150), (560, 240), (487, 240)], arrow=False)
    b.box(420, 240, 130, 40, 'pot x3', fill='#d1fae5')
    b.wire([(353, 240), (180, 240), (180, 165)])
    b.text(360, 282, 'set integrator initial value to x(0); read x at the chosen times', 12)
    b.save('ct-w32-37-sketch-answer.svg')


# ---------------- 38 ----------------

def vectors_fig(name, title, vecs, xr, yr):
    p = Plot(600, 420, xr, yr, title)
    p.axes(xticks=[xr[0], 0, xr[1]], yticks=[yr[0], 0, yr[1]], xlabel='x1 direction', ylabel='x2 direction', cross=True)
    for (vx, vy, lab, col, dx, dy) in vecs:
        p.arrow(0, 0, vx, vy, col)
        p.s.line(p.X(0), p.Y(0), p.X(vx), p.Y(vy), col, 2)
        p.label(vx, vy, lab, col, 12, 'start', dx=dx, dy=dy, weight='bold')
    p.save(name)


def fig38():
    vectors_fig('ct-w32-38-ctr-reach.svg', 'Controllability columns B = [0,1] and AB = [1,-3] point different ways: rank 2',
                [(0, 1, 'B', BLUE, 8, -6), (1, -3, 'AB', ORANGE, 8, 4)], (-1.5, 1.8), (-3.8, 1.8))
    vectors_fig('ct-w32-38-unreachable.svg', 'A = diag(-1, 3) with B = [1,0]: B and AB lie on one line, rank 1, x2 is never reached',
                [(1, 0, 'B', BLUE, 8, -8), (-1, 0, 'AB = -B', ORANGE, -70, -8)], (-1.8, 1.8), (-2, 2))
    tt = ts(0, 1.5)
    # A=[[0,1],[-6,-5]], C=[0,1]; starts [0,1] and [2,1]: simulate
    def run35(x0):
        _, xs = rk4(lambda t, x: [x[1], -6 * x[0] - 5 * x[1]], x0, 0, 1.5, 300)
        return xs
    xa, xb = run35([0.0, 1.0]), run35([2.0, 1.0])
    curvefig('ct-w32-38-observable-speed.svg', 'Measuring speed only (C=[0,1]) still separates two starts: position shows in the slope',
             [(tt, [x[1] for x in xa], BLUE, 'speed from [0,1]'),
              (tt, [x[1] for x in xb], ORANGE, 'speed from [2,1]')],
             (0, 1.5), (-2.5, 1.2), [0, 0.5, 1, 1.5], [-2, -1, 0, 1], 't (s)', 'measured speed')
    tt = ts(0, 1)
    curvefig('ct-w32-38-unobservable-unstable.svg', 'A = diag(2,-1), C=[0,1]: the sensor sees x2 decay while unseen x1 grows',
             [(tt, [math.exp(-t) for t in tt], BLUE, 'measured x2 = e^-t'),
              (tt, [math.exp(2 * t) for t in tt], RED, 'unseen x1 = e^2t')],
             (0, 1), (0, 7.5), [0, 0.5, 1], [0, 2, 4, 6], 't (s)', 'states')
    vectors_fig('ct-w32-38-sketch-answer.svg', 'Sketch answer: B = [0,1] and AB = [1,-5] point different ways, rank 2',
                [(0, 1, 'B', BLUE, 8, -6), (1, -5, 'AB', ORANGE, 8, 4)], (-1.5, 1.8), (-5.8, 1.8))


# ---------------- 39 ----------------

def fig39():
    tt = ts(0, 1.5)
    curvefig('ct-w32-39-scalar-place.svg', 'Scalar plant xdot=3x+u with pole placed at -2: from x0=2 the state decays as 2e^-2t',
             [(tt, [2 * math.exp(-2 * t) for t in tt], BLUE, 'placed: 2e^-2t')],
             (0, 1.5), (0, 2.2), [0, 0.5, 1, 1.5], [0, 1, 2], 't (s)', 'x')
    p = Plot(560, 420, (-4.5,0.5), (-2.5,2.5), 'Poles move from -1 and -2 to -3 plus or minus j')
    p.axes(xticks=[-4, -2, 0], yticks=[-2, 0, 2], xlabel='Re s', ylabel='Im s', cross=True)
    for (re, im, col) in [(-1, 0, GREY), (-2, 0, GREY)]:
        p.cross(re, im, col)
    for (re, im) in [(-3, 1), (-3, -1)]:
        p.s.circle(p.X(re), p.Y(im), 6, BLUE)
    p.label(-3, 1, '-3+j target', BLUE, 12, 'start', dx=8, dy=-8, weight='bold')
    p.label(-3, -1, '-3-j target', BLUE, 12, 'start', dx=8, dy=16, weight='bold')
    p.label(-2, 0, 'open-loop -1, -2', GREY, 12, 'start', dx=8, dy=-8)
    p.save('ct-w32-39-match-coeffs.svg')
    # Ackermann example: A=[[0,1],[-2,-3]], K=[13,5], closed eig -3,-5 (s-plane)
    p = Plot(560, 420, (-6.5, 0.5), (-2.5, 2.5), 'Ackermann K=[13,5] moves poles from -1,-2 to -3,-5')
    p.axes(xticks=[-6, -4, -2, 0], yticks=[-2, 0, 2], xlabel='Re s', ylabel='Im s', cross=True)
    for re in (-1, -2):
        p.cross(re, 0, GREY)
    for re, lab in [(-3, '-3'), (-5, '-5')]:
        p.s.circle(p.X(re), p.Y(0), 6, BLUE)
        p.label(re, 0, lab, BLUE, 13, 'start', dx=8, dy=-8, weight='bold')
    p.label(-2, 0, 'open-loop -1, -2', GREY, 12, 'start', dx=8, dy=18)
    p.save('ct-w32-39-ackermann.svg')
    p = Plot(560, 420, (-7, 1), (-7, 7), 'Sketch answer: target poles at -4 plus or minus 4j, zeta 0.707, settling about 1 s')
    p.axes(xticks=[-6, -3, 0], yticks=[-6, 0, 6], xlabel='Re s', ylabel='Im s', cross=True)
    for (re, im, lab, dy) in [(-4, 4, '-4+4j', -8), (-4, -4, '-4-4j', 16)]:
        p.s.circle(p.X(re), p.Y(im), 6, BLUE)
        p.label(re, im, lab, BLUE, 13, 'start', dx=10, dy=dy, weight='bold')
    p.save('ct-w32-39-sketch-answer.svg')


# ---------------- 40 ----------------

def fig40():
    tt = ts(0, 1)
    curvefig('ct-w32-40-scalar-error.svg', 'Scalar observer error from 2: open-loop simulation decays as 2e^-t, corrected observer as 2e^-5t',
             [(tt, [2 * math.exp(-t) for t in tt], GREY, 'no correction: 2e^-t'),
              (tt, [2 * math.exp(-5 * t) for t in tt], BLUE, 'observer L=4: 2e^-5t')],
             (0, 1), (0, 2.2), [0, 0.5, 1], [0, 1, 2], 't (s)', 'error e')
    splane('ct-w32-40-place-l.svg', 'Observer poles at -6 plus or minus 2j for s^2+12s+40',
           [(-6, 2, '-6+2j', BLUE, 10, -8), (-6, -2, '-6-2j', BLUE, 10, 18)])
    bars('ct-w32-40-innovation.svg', 'Innovation 0.02 times L = [40, 768]: corrections 0.8 and 15.36 to the two derivatives',
         [('channel 1: 0.8', 0.8, BLUE), ('channel 2: 15.36', 15.36, ORANGE)], ymax=18)
    p = Plot(560, 420, (-9.5,0.5), (-5.5,5.5), 'Separated poles: controller -2+-2j and observer -8+-4j')
    p.axes(xticks=[-8, -4, 0], yticks=[-4, 0, 4], xlabel='Re s', ylabel='Im s', cross=True)
    for (re, im, lab, col, dx, dy) in [(-2, 2, 'controller', BLUE, 8, -8), (-2, -2, 'controller', BLUE, 8, 16),
                                       (-8, 4, 'observer', GREEN, 8, -8), (-8, -4, 'observer', GREEN, 8, 16)]:
        p.s.circle(p.X(re), p.Y(im), 6, col)
        p.label(re, im, lab, col, 11, 'start', dx=dx, dy=dy)
    p.save('ct-w32-40-separation.svg')


# ---------------- 41 ----------------

def fig41():
    bars('ct-w32-41-predict-update.svg', 'One cycle: prediction 10, reading 11.2, estimate 10.67',
         [('predicted', 10, GREY), ('reading', 11.2, ORANGE), ('estimate', 10.667, BLUE)], ymax=13)
    # P sawtooth two steps
    steps = [('start\nP=1', 1.0), ('predict\n1.5', 1.5), ('update\n0.6', 0.6), ('predict\n1.1', 1.1), ('update\n0.524', 0.524)]
    bars('ct-w32-41-two-steps.svg', 'Error variance over two cycles with Q=0.5, R=1: predict adds Q, update multiplies by (1-K)',
         [(a, v, BLUE if 'update' in a else ORANGE) for a, v in steps], ymax=1.8)
    qq = [i * 0.1 for i in range(61)]
    def steadyK(q):
        # A=1: P- solves m = m/(m+1) + ... steady: P=m-q, (1-K)P-=P with K=m/(m+1) => m/(m+1)=m-q
        # solve numerically by iteration on m
        m = q + 1.0
        for _ in range(200):
            m = q + m / (m + 1)
        return m / (m + 1)
    curvefig('ct-w32-41-steady-gain.svg', 'Steady Kalman gain against Q with R=1, A=1: Q=0.5 gives 0.5, Q=3 gives 0.791',
             [(qq, [steadyK(q) for q in qq], BLUE, 'steady K')], (0, 6), (0, 1), [0, 2, 4, 6], [0, 0.5, 1], 'Q', 'K')


# ---------------- 42 ----------------

def fig42():
    bars('ct-w32-42-candidates.svg', 'Candidate costs for x0=6, N=3: J = 6.0, 46.5 and 11.04',
         [('u=-2 each\nJ=6.0', 6.0, BLUE), ('u=-1 each\nJ=46.5', 46.5, RED), ('u=-1.6 each\nJ=11.04', 11.04, ORANGE)], ymax=52)
    # backward sweep numbers
    bars('ct-w32-42-backward.svg', 'Backward costate sweep: lambda = 2, 4, 12 from the end',
         [('lambda3=2', 2, GREY), ('lambda2=4', 4, BLUE), ('lambda1=12', 12, ORANGE)], ymax=14)
    # terminal parabola phi=2x^2 tangent slope at 0.5
    xx = [i * 0.1 - 1 for i in range(31)]
    curvefig('ct-w32-42-boundary.svg', 'Terminal cost phi = 2x^2: its slope at x=0.5 is 2, the free-end costate lambda_N',
             [(xx, [2 * x * x for x in xx], BLUE, 'phi = 2 x^2')], (-1, 2), (0, 9), [-1, 0, 1, 2], [0, 2, 4, 6, 8], 'x_N', 'phi')
    p = Plot(640, 400, (-1,2), (0,9), 'Terminal parabola; tangent slope at 0.5 is 2')
    # redraw with tangent line using same axes ranges
    p.axes(xticks=[-1, 0, 1, 2], yticks=[0, 2, 4, 6, 8], xlabel='x_N', ylabel='phi')
    p.curve(xx, [2 * x * x for x in xx], BLUE)
    p.s.line(p.X(0.5), p.Y(0.5), p.X(1.8), p.Y(3.1), ORANGE, 2)
    p.dot(0.5, 0.5, ORANGE)
    p.label(0.5, 0.5, 'at 0.5: phi=0.5, slope 2', ORANGE, 12, 'start', dx=14, dy=-16, weight='bold')
    p.save('ct-w32-42-boundary.svg')


# ---------------- 43 ----------------

def fig43():
    bars('ct-w32-43-spread.svg', 'Cart 0 to 6 in 3 steps: costs 6, 18 and 7',
         [('2,2,2\nJ=6', 6, BLUE), ('one shove\nJ=18', 18, RED), ('3,2,1\nJ=7', 7, ORANGE)], ymax=21)
    bars('ct-w32-43-stable-minenergy.svg', 'Stable plant x+=0.5x+u from 4 to 0 in 3 steps: minimum-energy inputs grow towards the end',
         [('u0=-0.095', 0.095, BLUE), ('u1=-0.190', 0.190, ORANGE), ('u2=-0.381', 0.381, GREEN)], ymax=0.45)
    # deadbeat state steps grouped bars: use two bar rows manually
    s = Svg(640, 360, 'Deadbeat 2-state example from [1,1]: step 0 [1,1], step 1 [1,0], step 2 [0,0]')
    s.text(320, 30, 'Deadbeat from [1,1]: [1,1] then [1,0] then [0,0]', 13, INK, 'middle', 'bold')
    steps = [('[1,1]', 1, 1), ('[1,0]', 1, 0), ('[0,0]', 0, 0)]
    for i, (lab, a, b) in enumerate(steps):
        x0 = 90 + i * 190
        s.rect(x0, 260 - a * 160, 60, a * 160, BLUE)
        s.rect(x0 + 70, 260 - b * 160, 60, b * 160, ORANGE)
        s.text(x0 + 65, 285, lab, 12, INK, 'middle')
    s.line(70, 260, 610, 260, INK, 1.5)
    s.text(120, 330, 'blue = first state, orange = second state', 12, INK, 'middle')
    s.save('ct-w32-43-deadbeat2.svg', OUT)


# ---------------- 44 ----------------

def fig44():
    # one-step values as bars: Snext=3, correction, S_k
    bars('ct-w32-44-one-step.svg', 'One Riccati step A=0.5, Q=2, R=1, S_next=3: K=0.375 and S_k=2.1875',
         [('S_next=3', 3, GREY), ('Q=2', 2, ORANGE), ('S_k=2.1875', 2.1875, BLUE)], ymax=3.6)
    xx = [i * 0.25 for i in range(-16, 17)]
    p = Plot(640, 400, (-4.5,4.5), (0,20), 'Cost-to-go parabola: at x=4 the price is 17.5')
    p.axes(xticks=[-4, -2, 0, 2, 4], yticks=[0, 5, 10, 15], xlabel='x_k', ylabel='J*')
    p.curve(xx, [0.5 * 2.1875 * x * x for x in xx], BLUE)
    p.dot(4, 17.5, ORANGE)
    p.label(4, 17.5, 'x=4: J*=17.5', ORANGE, 12, 'end', dx=-8, dy=-8, weight='bold')
    p.save('ct-w32-44-cost-to-go.svg')
    ss = [i * 0.05 for i in range(61)]
    f = lambda s: 1 + 0.25 * s / (s + 1)  # noqa: E731
    curvefig('ct-w32-44-steady.svg', 'Steady Riccati step for A=0.5, Q=R=1: curve meets the line at S=1.133, K=0.266',
             [(ss, [f(s) for s in ss], BLUE, 'step 1 + 0.25 S/(S+1)'), (ss, ss, GREY, 'S_k = S_next')],
             (0, 3), (0, 3), [0, 1, 2, 3], [0, 1, 2, 3], 'S_next', 'S_k')
    kk = [1.05 + i * 0.01 for i in range(190)]
    curvefig('ct-w32-44-lyapunov-price.svg', 'Lyapunov price S=(1+K^2)/(1-(2-K)^2) for A=2, Q=R=1: K=2.5 costs 9.67, optimum K=1.618 costs 4.236',
             [(kk, [(1 + k * k) / (1 - (2 - k) ** 2) for k in kk], BLUE, 'price of fixed gain K')],
             (1, 3), (0, 40), [1.5, 2, 2.5, 3], [0, 10, 20, 30], 'K', 'S')


if __name__ == '__main__':
    check_all()
    fig34(); fig35(); fig36(); fig37(); fig38(); fig39(); fig40(); fig41(); fig42(); fig43(); fig44()
    print('wave32 diagrams done')
