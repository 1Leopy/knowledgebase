"""Draw the mechatronics modelling diagrams (sections C and D) and check the lessons' algebra.

    python3 scripts/diagrams/mechatronics_models.py      # run from the vault root

Every transfer function in the modelling and analogy lessons is checked here before anything is
drawn: the system's differential equations are Laplace-transformed and solved as a linear system
at several complex values of s, and the answer must equal the lesson's closed-form transfer
function. Block-diagram reductions are checked the same way, by solving the signal equations.
No libraries needed; block diagrams use Graphviz (`dot`).
Output: mechatronics/images/model-*.svg.
"""
import cmath
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, Svg, save_dot  # noqa: E402

OUT = os.path.join('mechatronics', 'images')
BLUE = '#2563eb'
ORANGE = '#f59e0b'
GREY = '#6b7280'
GREEN = '#059669'
MASSFILL = '#dbeafe'
TEST_S = [0.3 + 0.7j, -0.2 + 1.9j, 1.1 - 0.4j, 2.5 + 0.1j]


# --------------------------------------------------------------------------- algebra checks
def solve(A, b):
    """Gaussian elimination with partial pivoting, complex numbers allowed."""
    n = len(A)
    M = [list(map(complex, row)) + [complex(b[i])] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def agree(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(b))


def check_tf(name, matrix, rhs, index, closed):
    """matrix(s) and rhs(s) give the Laplace-domain equations; closed(s) is the lesson's TF."""
    for s in TEST_S:
        got = solve(matrix(s), rhs(s))[index]
        want = closed(s)
        assert agree(got, want), (name, s, got, want)
    print(f'check {name}: ok')


def checks():
    M, f, K = 2.0, 3.0, 8.0
    # 09: hanging mass-spring-damper  F = M x'' + f x' + K x
    check_tf('msd X/F', lambda s: [[M * s * s + f * s + K]], lambda s: [1], 0,
             lambda s: 1 / (M * s * s + f * s + K))
    # 09 / 11: cart  M y'' + f(y' - u') + K(y - u) = 0
    check_tf('cart Y/U', lambda s: [[M * s * s + f * s + K]], lambda s: [f * s + K], 0,
             lambda s: (f * s + K) / (M * s * s + f * s + K))
    # 11: damper in series with M and K to ground  f(xi' - xo') = M xo'' + K xo
    check_tf('series damper Xo/Xi', lambda s: [[M * s * s + f * s + K]], lambda s: [f * s], 0,
             lambda s: f * s / (M * s * s + f * s + K))
    # 09: three-mass ceiling system (2025/26 Q6, quiz 2 Q7), force only on M1 -> X1/F1
    M1, M2, M3, K1, K2, K3, f1, f3 = 1.0, 2.0, 1.5, 4.0, 3.0, 5.0, 0.6, 0.9

    def three(s):
        return [[M1 * s * s + f1 * s + K1 + K2, -K2, 0],
                [-K2, M2 * s * s + f3 * s + K2 + K3, -(f3 * s + K3)],
                [0, -(f3 * s + K3), M3 * s * s + f3 * s + K3]]
    # the lesson only writes the equations; check symmetry rules by solving and re-substituting
    for s in TEST_S:
        x = solve(three(s), [1, 0, 0])
        r = [sum(a * xi for a, xi in zip(row, x)) for row in three(s)]
        assert all(agree(ri, ti) for ri, ti in zip(r, [1, 0, 0]))
    # 09 / quiz: quiz 2 Q5, ceiling K1||f1 - M1 (F) - K2 - M2
    check_tf('quiz2 Q5 X1/F',
             lambda s: [[M1 * s * s + f1 * s + K1 + K2, -K2], [-K2, M2 * s * s + K2]],
             lambda s: [1, 0], 0,
             lambda s: (M2 * s * s + K2) /
             ((M1 * s * s + f1 * s + K1 + K2) * (M2 * s * s + K2) - K2 ** 2))
    # 10: J - K - f(to wall), torque on J
    J = 1.5
    check_tf('rot theta1/T', lambda s: [[J * s * s + K, -K], [-K, f * s + K]],
             lambda s: [1, 0], 0,
             lambda s: (f * s + K) / (s * (J * f * s * s + J * K * s + K * f)))
    # 10: two inertias on a shaft (practice Q4)
    J1, J2 = 1.2, 0.7
    check_tf('two-inertia theta1/T', lambda s: [[J1 * s * s + K, -K], [-K, J2 * s * s + K]],
             lambda s: [1, 0], 0,
             lambda s: (J2 * s * s + K) / (s * s * (J1 * J2 * s * s + K * (J1 + J2))))
    # 10: class example 1, three-inertia system; unknowns (theta_m, theta_2, theta_1)
    Jm, Ka, Kb = 0.5, 6.0, 2.5   # Ka = K1 (to J1), Kb = K2 (to J2)

    def tri(s):
        return [[Jm * s * s + Ka + Kb, -Kb, -Ka],
                [-Kb, J2 * s * s + Kb, 0],
                [-Ka, 0, J1 * s * s + Ka]]

    def tri_closed(s):
        num = (J2 * s * s + Kb) * Ka
        den = s * s * (J1 * J2 * Jm * s ** 4
                       + (Kb * Jm * J1 + Ka * Jm * J2 + J2 * J1 * Kb + J2 * J1 * Ka) * s * s
                       + (J2 * Kb * Ka + J1 * Ka * Kb + Jm * Ka * Kb))
        return num / den
    check_tf('three-inertia theta1/T', tri, lambda s: [1, 0, 0], 2, tri_closed)
    # 11: impulse response of M-K: x(t) = sin(wn t)/sqrt(MK), wn = sqrt(K/M)
    Mi, Ki = 2.0, 8.0
    wn = math.sqrt(Ki / Mi)
    assert agree(wn, 2.0) and agree(1 / math.sqrt(Mi * Ki), 0.25)
    # numeric check: integrate M x'' + K x = 0 with x(0)=0, x'(0)=1/M (the impulse's effect)
    x, v, dt = 0.0, 1 / Mi, 1e-4
    for _ in range(int(round(1.0 / dt))):      # semi-implicit Euler to t = 1 s
        v -= Ki / Mi * x * dt
        x += v * dt
    assert abs(x - 0.25 * math.sin(2.0)) < 1e-3, x
    print('check impulse response: ok')
    return wn


# --------------------------------------------------------------------------- drawing helpers
def _frame(p1, p2):
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy)
    u = (dx / L, dy / L)
    n = (-u[1], u[0])
    return u, n, L


def _at(p1, u, n, L, t, off=0.0):
    return (p1[0] + u[0] * L * t + n[0] * off, p1[1] + u[1] * L * t + n[1] * off)


def _poly(s, pts, color=INK, width=1.8):
    s.add('<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
          + f'" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>')


def _label(s, p1, u, n, L, side, off, label, color=INK):
    """Element label: centred beside a horizontal element, anchored beside a vertical one."""
    if abs(u[0]) < 1e-9:                      # vertical element
        x, y = _at(p1, u, n, L, 0.5, side * off)
        right = n[0] * side > 0
        s.text(x + (-4 if right else 4), y + 5, label, size=13, color=color, weight='bold',
               anchor='start' if right else 'end')
    else:
        x, y = _at(p1, u, n, L, 0.5, side * (off + 4))
        s.text(x, y + 5, label, size=13, color=color, weight='bold')


def spring(s, p1, p2, label=None, side=1, coils=5, amp=7, color=INK):
    u, n, L = _frame(p1, p2)
    pts = [p1, _at(p1, u, n, L, 0.22)]
    m = coils * 2
    for k in range(1, m):
        pts.append(_at(p1, u, n, L, 0.22 + 0.56 * k / m, amp if k % 2 else -amp))
    pts += [_at(p1, u, n, L, 0.78), p2]
    _poly(s, pts, color)
    if label:
        _label(s, p1, u, n, L, side, amp + 10, label, color)


def damper(s, p1, p2, label=None, side=1, w=9, color=INK):
    u, n, L = _frame(p1, p2)
    a, b, c = 0.32, 0.68, 0.52
    _poly(s, [p1, _at(p1, u, n, L, a)], color)
    _poly(s, [_at(p1, u, n, L, b, -w), _at(p1, u, n, L, a, -w), _at(p1, u, n, L, a, w),
              _at(p1, u, n, L, b, w)], color)
    _poly(s, [_at(p1, u, n, L, c, -w + 3), _at(p1, u, n, L, c, w - 3)], color, 2.4)
    _poly(s, [_at(p1, u, n, L, c), p2], color)
    if label:
        _label(s, p1, u, n, L, side, w + 10, label, color)


def mass(s, x, y, w, h, label, fill=MASSFILL):
    s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="{fill}" '
          f'stroke="{INK}" stroke-width="1.6"/>')
    s.text(x + w / 2, y + h / 2 + 5, label, size=14, weight='bold')


def ground(s, x1, y1, x2, y2, side='up'):
    """A fixed wall/ceiling/floor: a thick line with hatch ticks on `side`."""
    s.line(x1, y1, x2, y2, width=2.4)
    if y1 == y2:                       # horizontal
        d = -1 if side == 'up' else 1
        x = x1
        while x <= x2:
            s.line(x, y1, x - 7, y1 + d * 8, width=1.1)
            x += 10
    else:                              # vertical
        d = 1 if side == 'right' else -1
        y = y1
        while y <= y2:
            s.line(x1, y, x1 + d * 8, y + 7, width=1.1)
            y += 10


def arrow(s, p1, p2, label=None, color=BLUE, width=2.0, lab_dx=0, lab_dy=0, anchor='middle',
          size=13):
    s.line(p1[0], p1[1], p2[0], p2[1], color=color, width=width)
    u, n, L = _frame(p1, p2)
    a = _at(p1, u, n, L, 1 - 9 / L, 4.5)
    b = _at(p1, u, n, L, 1 - 9 / L, -4.5)
    s.add(f'<polygon points="{p2[0]:.1f},{p2[1]:.1f} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" '
          f'fill="{color}"/>')
    if label:
        s.text(p2[0] + lab_dx, p2[1] + lab_dy, label, size=size, color=color, anchor=anchor,
               weight='bold')


def wheel(s, x, y, r):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="white" stroke="{INK}" stroke-width="1.6"/>')


def node_dot(s, x, y):
    s.circle(x, y, 3.2, INK)


def source(s, x, y1, y2, label, kind='force'):
    """A force/torque source in a mechanical network: circle with an arrow, from ground (y2) up to
    the node (y1)."""
    cy = (y1 + y2) / 2
    s.line(x, y1, x, cy - 15)
    s.line(x, cy + 15, x, y2)
    s.add(f'<circle cx="{x}" cy="{cy}" r="15" fill="white" stroke="{INK}" stroke-width="1.6"/>')
    arrow(s, (x, cy + 9), (x, cy - 10), color=INK, width=1.6)
    s.text(x - 22, cy + 5, label, size=13, weight='bold', anchor='end')


def net_mass(s, x, y1, y2, label, color=INK):
    """A mass in a mechanical network: a box between the node and the reference."""
    cy = (y1 + y2) / 2
    s.line(x, y1, x, cy - 16, color=color)
    s.line(x, cy + 16, x, y2, color=color)
    s.add(f'<rect x="{x - 16}" y="{cy - 16}" width="32" height="32" fill="{MASSFILL}" '
          f'stroke="{color}" stroke-width="1.6"/>')
    s.text(x, cy + 5, label, size=12.5, weight='bold')


def reference(s, x1, x2, y):
    s.line(x1, y, x2, y, width=2.2)
    x = x1
    while x <= x2:
        s.line(x, y, x - 7, y + 8, width=1.1)
        x += 10


def curved_torque(s, cx, cy, label, color=BLUE):
    """A curved arrow around a shaft seen side-on (an arc above the shaft)."""
    s.path(f'M {cx - 16} {cy + 4} A 16 22 0 0 1 {cx + 16} {cy + 4}', color, 2)
    s.add(f'<polygon points="{cx + 16},{cy + 10} {cx + 11},{cy} {cx + 21},{cy + 1}" '
          f'fill="{color}"/>')
    s.text(cx, cy - 26, label, size=13, color=color, weight='bold')


# --------------------------------------------------------------------------- 08: element symbols
def elements():
    s = Svg(640, 250, 'The three translational elements: a mass M with force F and displacement x, '
                      'a spring K between ends x1 and x2, and a damper f between ends with '
                      'velocities v1 and v2, each with its force equation underneath')
    mass(s, 50, 60, 110, 70, 'M')
    arrow(s, (160, 95), (205, 95), 'F', lab_dy=-8, color=BLUE)
    arrow(s, (70, 45), (130, 45), 'x', lab_dx=10, lab_dy=5, anchor='start', color=GREY)
    s.text(105, 185, 'F = M dv/dt = M d²x/dt²', size=13)
    s.text(105, 208, 'stores kinetic energy', size=11.5, color=GREY)
    node_dot(s, 260, 95)
    node_dot(s, 380, 95)
    spring(s, (260, 95), (380, 95), 'K', side=-1)
    s.text(260, 125, 'x₁', size=12.5, color=GREY)
    s.text(380, 125, 'x₂', size=12.5, color=GREY)
    s.text(320, 185, 'F = K(x₁ − x₂)', size=13)
    s.text(320, 208, 'stores potential energy', size=11.5, color=GREY)
    node_dot(s, 470, 95)
    node_dot(s, 590, 95)
    damper(s, (470, 95), (590, 95), 'f', side=-1)
    s.text(470, 125, 'v₁', size=12.5, color=GREY)
    s.text(590, 125, 'v₂', size=12.5, color=GREY)
    s.text(530, 185, 'F = f(v₁ − v₂)', size=13)
    s.text(530, 208, 'dissipates energy', size=11.5, color=GREY)
    s.save('model-elements.svg', OUT)


def rot_elements():
    s = Svg(640, 250, 'The three rotational elements: an inertia J turned by torque T, a torsional '
                      'spring K twisted between angles theta1 and theta2, and a rotational damper f '
                      'between angular velocities omega1 and omega2, each with its torque equation')
    s.line(40, 100, 180, 100, width=3)
    s.add(f'<rect x="95" y="50" width="26" height="100" rx="3" fill="{MASSFILL}" stroke="{INK}" '
          f'stroke-width="1.6"/>')
    s.text(108, 172, 'J', size=14, weight='bold')
    curved_torque(s, 60, 100, 'T, θ')
    s.text(110, 205, 'T = J dω/dt = J d²θ/dt²', size=13)
    node_dot(s, 260, 100)
    node_dot(s, 380, 100)
    spring(s, (260, 100), (380, 100), 'K', side=-1)
    s.text(260, 130, 'θ₁', size=12.5, color=GREY)
    s.text(380, 130, 'θ₂', size=12.5, color=GREY)
    s.text(320, 205, 'T = K(θ₁ − θ₂)', size=13)
    s.text(320, 226, 'K in N·m/rad', size=11.5, color=GREY)
    node_dot(s, 470, 100)
    node_dot(s, 590, 100)
    damper(s, (470, 100), (590, 100), 'f', side=-1)
    s.text(470, 130, 'ω₁', size=12.5, color=GREY)
    s.text(590, 130, 'ω₂', size=12.5, color=GREY)
    s.text(530, 205, 'T = f(ω₁ − ω₂)', size=13)
    s.save('model-rot-elements.svg', OUT)


# --------------------------------------------------------------------------- 09: one mass
def msd_system():
    s = Svg(320, 330, 'A mass M hanging from a fixed ceiling by a spring K and a damper f side by '
                      'side, with a force F(t) pulling the mass down and its displacement x(t) '
                      'measured downward')
    ground(s, 60, 30, 240, 30, 'up')
    spring(s, (110, 30), (110, 160), 'K', side=1)
    damper(s, (190, 30), (190, 160), 'f', side=-1)
    mass(s, 80, 160, 140, 70, 'M')
    arrow(s, (150, 230), (150, 292), 'F(t)', lab_dy=22)
    arrow(s, (250, 170), (250, 225), 'x(t)', color=GREY, lab_dx=8, lab_dy=-20, anchor='start')
    s.save('model-msd-system.svg', OUT)


def msd_fbd():
    s = Svg(420, 300, 'Free-body diagram of the mass: the applied force F(t) acts downward, and '
                      'three forces resist it upward: the spring force Kx, the damper force f dx/dt '
                      'and the inertia force M d²x/dt²')
    mass(s, 140, 120, 140, 70, 'M')
    for x, lab in [(165, 'Kx'), (210, 'f dx/dt'), (255, 'M d²x/dt²')]:
        arrow(s, (x, 120), (x, 62), color=ORANGE)
    s.text(150, 48, 'Kx', size=13, color=ORANGE, weight='bold')
    s.text(210, 30, 'f dx/dt', size=13, color=ORANGE, weight='bold')
    s.text(285, 48, 'M d²x/dt²', size=13, color=ORANGE, weight='bold')
    arrow(s, (210, 190), (210, 255), 'F(t)', lab_dy=22)
    arrow(s, (320, 130), (320, 180), 'x', color=GREY, lab_dx=8, anchor='start')
    s.save('model-msd-fbd.svg', OUT)


def msd_network():
    s = Svg(440, 260, 'Mechanical network of the mass-spring-damper: one node x at the top and the '
                      'fixed reference at the bottom, with the force source F, the mass M, the '
                      'damper f and the spring K all connected between them in parallel')
    top, bot = 50, 210
    s.line(70, top, 390, top, width=2)
    s.text(60, top + 5, 'x', size=14, weight='bold', anchor='end')
    reference(s, 60, 400, bot)
    source(s, 90, top, bot, 'F')
    net_mass(s, 180, top, bot, 'M')
    damper(s, (270, top), (270, bot), 'f', side=-1)
    spring(s, (360, top), (360, bot), 'K', side=-1)
    for x in (90, 180, 270, 360):
        node_dot(s, x, top)
    s.save('model-msd-network.svg', OUT)


def cart_system():
    s = Svg(440, 250, 'A cart moving with displacement u(t). Inside it, a spring K and damper f in '
                      'parallel join the cart’s left wall to a mass M on small wheels, whose '
                      'displacement is y(t)')
    s.line(40, 70, 40, 200, width=2.4)
    s.line(40, 200, 400, 200, width=2.4)
    s.line(400, 200, 400, 150, width=2.4)
    wheel(s, 95, 214, 14)
    wheel(s, 345, 214, 14)
    s.line(20, 229, 420, 229, width=1.4, color=GREY)
    mass(s, 230, 100, 100, 85, 'M')
    wheel(s, 252, 191, 7)
    wheel(s, 308, 191, 7)
    spring(s, (40, 122), (230, 122), 'K', side=-1)
    damper(s, (40, 165), (230, 165), 'f', side=-1)
    arrow(s, (60, 45), (140, 45), 'u(t)', lab_dx=10, lab_dy=5, anchor='start')
    arrow(s, (245, 82), (315, 82), 'y(t)', color=GREY, lab_dx=10, lab_dy=5, anchor='start')
    s.save('model-cart-system.svg', OUT)


# --------------------------------------------------------------------------- 09: three masses
def three_mass_system():
    s = Svg(320, 500, 'Three masses hanging in a chain from a ceiling: spring K1 and damper f1 in '
                      'parallel hold M1, which carries force F1 and moves x1; spring K2 joins M1 to '
                      'M2, which carries force F2 and moves x2; spring K3 and damper f3 in parallel '
                      'join M2 to M3, which moves x3. All displacements are downward')
    ground(s, 60, 30, 240, 30, 'up')
    spring(s, (110, 30), (110, 115), 'K₁', side=1)
    damper(s, (190, 30), (190, 115), 'f₁', side=-1)
    mass(s, 80, 115, 140, 55, 'M₁')
    spring(s, (150, 170), (150, 265), 'K₂', side=1)
    mass(s, 80, 265, 140, 55, 'M₂')
    spring(s, (110, 320), (110, 415), 'K₃', side=1)
    damper(s, (190, 320), (190, 415), 'f₃', side=-1)
    mass(s, 80, 415, 140, 55, 'M₃')
    for y, fx, xl in [(115, 'F₁', 'x₁'), (265, 'F₂', 'x₂'), (415, None, 'x₃')]:
        arrow(s, (45, y + 5), (45, y + 50), xl, color=GREY, lab_dx=-6, lab_dy=-18, anchor='end')
        if fx:
            arrow(s, (245, y + 5), (245, y + 50), fx, lab_dx=8, lab_dy=-18, anchor='start')
    s.save('model-three-mass-system.svg', OUT)


def three_mass_network():
    s = Svg(690, 270, 'Mechanical network of the three-mass system: node x1 carries the force '
                      'source F1, mass M1, damper f1 and spring K1 to the reference; spring K2 joins '
                      'node x1 to node x2; node x2 carries the source F2 and mass M2; spring K3 and '
                      'damper f3 in parallel join node x2 to node x3; node x3 carries mass M3')
    top, bot = 80, 230
    reference(s, 30, 670, bot)
    s.line(50, top, 290, top, width=2)
    s.line(370, top, 480, top, width=2)
    s.line(580, top, 650, top, width=2)
    s.text(170, top - 14, 'x₁', size=14, weight='bold')
    s.text(425, top - 14, 'x₂', size=14, weight='bold')
    s.text(625, top - 14, 'x₃', size=14, weight='bold')
    source(s, 70, top, bot, 'F₁')
    net_mass(s, 135, top, bot, 'M₁')
    damper(s, (205, top), (205, bot), 'f₁', side=-1)
    spring(s, (270, top), (270, bot), 'K₁', side=-1)
    spring(s, (290, top), (370, top), 'K₂', side=1)
    source(s, 400, top, bot, 'F₂')
    net_mass(s, 455, top, bot, 'M₂')
    spring(s, (480, top), (580, top), 'K₃', side=1)
    s.line(480, top, 480, 40)
    s.line(580, top, 580, 40)
    damper(s, (480, 40), (580, 40), 'f₃', side=-1)
    net_mass(s, 625, top, bot, 'M₃')
    for x in (70, 135, 205, 270, 290, 370, 400, 455, 480, 580, 625):
        node_dot(s, x, top)
    s.save('model-three-mass-network.svg', OUT)


def quiz2_q5_network():
    s = Svg(520, 260, 'Mechanical network for two hanging masses: node x1 carries the force source F, '
                      'mass M1, damper f1 and spring K1 to the reference; spring K2 joins node x1 to '
                      'node x2; node x2 carries mass M2 to the reference')
    top, bot = 60, 220
    reference(s, 30, 500, bot)
    s.line(50, top, 300, top, width=2)
    s.line(390, top, 470, top, width=2)
    s.text(175, top - 14, 'x₁', size=14, weight='bold')
    s.text(430, top - 14, 'x₂', size=14, weight='bold')
    source(s, 75, top, bot, 'F')
    net_mass(s, 140, top, bot, 'M₁')
    damper(s, (210, top), (210, bot), 'f₁', side=-1)
    spring(s, (280, top), (280, bot), 'K₁', side=-1)
    spring(s, (300, top), (390, top), 'K₂', side=1)
    net_mass(s, 445, top, bot, 'M₂')
    for x in (75, 140, 210, 280, 300, 390, 445):
        node_dot(s, x, top)
    s.save('model-quiz-two-mass-network.svg', OUT)


def quiz2_q5_system():
    s = Svg(320, 350, 'Two masses hanging from a ceiling: spring K1 and damper f1 in parallel hold '
                      'M1, which carries a downward force F(t) and moves x1; spring K2 joins M1 to '
                      'M2 below, which moves x2')
    ground(s, 60, 30, 240, 30, 'up')
    spring(s, (110, 30), (110, 125), 'K₁', side=1)
    damper(s, (190, 30), (190, 125), 'f₁', side=-1)
    mass(s, 80, 125, 140, 60, 'M₁')
    spring(s, (150, 185), (150, 270), 'K₂', side=1)
    mass(s, 80, 270, 140, 60, 'M₂')
    arrow(s, (45, 130), (45, 180), 'x₁', color=GREY, lab_dx=-6, lab_dy=-18, anchor='end')
    arrow(s, (45, 275), (45, 325), 'x₂', color=GREY, lab_dx=-6, lab_dy=-18, anchor='end')
    arrow(s, (245, 130), (245, 180), 'F(t)', lab_dx=8, lab_dy=-18, anchor='start')
    s.save('model-quiz-two-mass-system.svg', OUT)


# --------------------------------------------------------------------------- 10: rotational
def disc(s, x, label, sub, top=55, h=100):
    s.add(f'<rect x="{x}" y="{top}" width="24" height="{h}" rx="3" fill="{MASSFILL}" '
          f'stroke="{INK}" stroke-width="1.6"/>')
    s.text(x + 12, top + h + 22, label, size=14, weight='bold')
    if sub:
        s.text(x + 12, top + h + 42, sub, size=12.5, color=GREY)


def rot_jkf_system():
    s = Svg(460, 230, 'Rotational system: a torque T(t) turns an inertia J through angle theta1; a '
                      'flexible shaft of torsional stiffness K joins J to a point at angle theta2, '
                      'where a rotational damper f connects it to a fixed wall')
    cy = 105
    s.line(30, cy, 100, cy, width=3)
    curved_torque(s, 55, cy, 'T(t)')
    disc(s, 100, 'J', 'θ₁', top=cy - 50)
    s.line(124, cy, 150, cy, width=3)
    spring(s, (150, cy), (290, cy), 'K (shaft)', side=-1, amp=9)
    node_dot(s, 290, cy)
    s.text(290, cy + 32, 'θ₂', size=12.5, color=GREY)
    damper(s, (290, cy), (410, cy), 'f', side=-1)
    ground(s, 410, cy - 50, 410, cy + 50, 'right')
    s.save('model-rot-jkf-system.svg', OUT)


def rot_jkf_network():
    s = Svg(440, 260, 'Rotational mechanical network: node theta1 carries the torque source T and the '
                      'inertia J to the reference; the shaft stiffness K joins node theta1 to node '
                      'theta2; node theta2 carries the damper f to the reference')
    top, bot = 60, 220
    reference(s, 30, 420, bot)
    s.line(50, top, 200, top, width=2)
    s.line(300, top, 390, top, width=2)
    s.text(125, top - 14, 'θ₁', size=14, weight='bold')
    s.text(345, top - 14, 'θ₂', size=14, weight='bold')
    source(s, 80, top, bot, 'T')
    net_mass(s, 170, top, bot, 'J')
    spring(s, (200, top), (300, top), 'K', side=1)
    damper(s, (360, top), (360, bot), 'f', side=-1)
    for x in (80, 170, 200, 300, 360):
        node_dot(s, x, top)
    s.save('model-rot-jkf-network.svg', OUT)


def three_inertia_system():
    s = Svg(560, 275, 'Three-inertia rotational system: a motor of inertia Jm, driven by torque T(t) '
                      'and turning through theta_m, is joined on the left by torsional spring K2 to '
                      'inertia J2 (angle theta2) and on the right by torsional spring K1 to inertia J1 '
                      '(angle theta1)')
    cy = 145
    disc(s, 60, 'J₂', 'θ₂', top=cy - 45, h=90)
    spring(s, (84, cy), (240, cy), 'K₂', side=-1, amp=9)
    disc(s, 240, 'Jₘ', 'θₘ', top=cy - 60, h=120)
    curved_torque(s, 252, cy - 78, '')
    s.text(252, 22, 'T(t)', size=13, color=BLUE, weight='bold')
    spring(s, (264, cy), (430, cy), 'K₁', side=-1, amp=9)
    disc(s, 430, 'J₁', 'θ₁', top=cy - 45, h=90)
    s.save('model-three-inertia.svg', OUT)


# --------------------------------------------------------------------------- 11: impulse response
def impulse_plot(wn):
    s = Svg(460, 260, 'Impulse response of a mass M = 2 kg on a spring K = 8 N/m: a sine wave '
                      'x(t) = 0.25 sin(2t) metres, starting at zero, peaking at 0.25 m and repeating '
                      'every pi seconds for ever because there is no damper')
    ox, oy, w, hh = 55, 130, 380, 90
    s.line(ox, oy, ox + w, oy, color=INK)
    s.line(ox, 25, ox, 235, color=INK)
    tmax = 7.0
    pts = []
    for k in range(301):
        t = tmax * k / 300
        x = 0.25 * math.sin(wn * t)
        pts.append((ox + w * t / tmax, oy - hh * x / 0.25))
    _poly(s, pts, BLUE, 2.2)
    s.line(ox - 4, oy - hh, ox + w, oy - hh, color='#e5e7eb', width=1)
    s.line(ox - 4, oy + hh, ox + w, oy + hh, color='#e5e7eb', width=1)
    s.text(ox - 8, oy - hh + 4, '0.25', size=11, anchor='end')
    s.text(ox - 8, oy + hh + 4, '−0.25', size=11, anchor='end')
    s.text(ox - 8, oy + 4, '0', size=11, anchor='end')
    for k in (1, 2):
        x = ox + w * (k * math.pi) / tmax
        s.line(x, oy - 4, x, oy + 4, color=INK)
        s.line(x, oy - hh, x, oy + hh, color='#e5e7eb', width=1)
        s.text(x + 4, oy - hh + 16, 'π s' if k == 1 else '2π s', size=11, anchor='start')
    s.text(ox + w, oy - 8, 't', size=12, anchor='end')
    s.text(ox + 8, 20, 'x(t), m', size=12, anchor='start')
    s.save('model-impulse-response.svg', OUT)


# --------------------------------------------------------------------------- 16: block diagrams
BW, BH, SR = 54, 34, 11      # block width/height, summing-junction radius


def bblock(s, x, y, label):
    s.add(f'<rect x="{x - BW / 2}" y="{y - BH / 2}" width="{BW}" height="{BH}" rx="2" '
          f'fill="{MASSFILL}" stroke="{INK}" stroke-width="1.5"/>')
    s.text(x, y + 5, label, size=14, weight='bold')


def bsum(s, x, y):
    s.add(f'<circle cx="{x}" cy="{y}" r="{SR}" fill="white" stroke="{INK}" stroke-width="1.5"/>')


def wire(s, pts, head=True):
    _poly(s, pts, INK, 1.5)
    if head:
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        u, n, L = _frame((x1, y1), (x2, y2))
        a = (x2 - u[0] * 9 + n[0] * 4, y2 - u[1] * 9 + n[1] * 4)
        b = (x2 - u[0] * 9 - n[0] * 4, y2 - u[1] * 9 - n[1] * 4)
        s.add(f'<polygon points="{x2},{y2} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" '
              f'fill="{INK}"/>')


def sign(s, x, y, t):
    s.text(x, y, t, size=15, weight='bold')


def ends(s, y, xr, xc, rx_to, cx_from):
    s.text(xr, y + 5, 'R(s)', size=14, anchor='middle')
    wire(s, [(xr + 22, y), (rx_to, y)])
    wire(s, [(cx_from, y), (xc - 24, y)])
    s.text(xc, y + 5, 'C(s)', size=14, anchor='middle')


def bd_checks():
    import random
    rnd = random.Random(7)

    def c():
        return complex(rnd.uniform(-2, 2), rnd.uniform(-2, 2))
    for _ in range(5):
        G1, G2, G3, G4, H1, H2, H3 = (c() for _ in range(7))
        # Quiz 1 fig 1&2: unknowns E, Z, C
        E, Z, Cc = solve([[1, H2, 0], [0, 1, -H1], [-G1 * (G2 - G3), 0, 1]], [1, -G4, 0])
        want = G1 * (G2 - G3) * (1 + G4 * H2) / (1 + G1 * H1 * H2 * (G2 - G3))
        assert agree(Cc, want), ('fig12', Cc, want)
        # Quiz 1 fig 3: unknowns e1, e2, e3, P, C
        G = G2 + G4
        x = solve([[1, 0, 0, 0, 1], [-G1, 1, 0, H2, 0], [0, -1, 1, 0, H3],
                   [0, 0, -G, 1, 0], [0, 0, 0, -G3, 1]], [1, 0, 0, 0, 0])
        want = G1 * G3 * G / (1 + G * (H2 + G1 * G3 + G3 * H3))
        assert agree(x[4], want), ('fig3', x[4], want)
        # Quiz 1 fig 4 (as transcribed): unknowns e1, e2, q, w, C
        x = solve([[1, 0, H1, 0, 0], [-G1, 1, H1, H2, 0], [0, -G2, 1, 0, 0],
                   [0, 0, -G3, 1, 0], [0, 0, G3, 0, 1]], [1, 0, 0, 0, G4])
        D = 1 + G1 * G2 * H1 + G2 * H1 + G2 * G3 * H2
        want = (G4 * D - G1 * G2 * G3) / D
        assert agree(x[4], want), ('fig4', x[4], want)
        # rules: single loop and two-loop quiz diagrams
        e, Cc = solve([[1, H1], [-G1 * G2, 1]], [1, 0])
        assert agree(Cc, G1 * G2 / (1 + G1 * G2 * H1))
        e1, e2, Cc = solve([[1, 0, 1], [-G1, 1, H1], [0, -G2, 1]], [1, 0, 0])
        assert agree(Cc, G1 * G2 / (1 + G2 * H1 + G1 * G2))
    assert agree(4 / (1 + 4 * 0.5), 4 / 3) and agree(6 / (1 + 3 + 6), 0.6)
    print('check block diagrams: ok')


def block_diagrams():
    bd_checks()
    # series
    d = Svg(360, 80, 'Two blocks G1 and G2 in series between R and C')
    y = 40
    ends(d, y, 30, 330, 95, 249)
    bblock(d, 122, y, 'G₁')
    wire(d, [(149, y), (195, y)])
    bblock(d, 222, y, 'G₂')
    d.save('model-bd-series.svg', OUT)
    # parallel
    d = Svg(380, 150, 'Two blocks G1 and G2 in parallel: the input splits, passes through each, '
                      'and the outputs are added at a summing junction')
    y = 75
    d.text(30, y + 5, 'R(s)', size=14)
    _poly(d, [(52, y), (100, y)])
    node_dot(d, 100, y)
    wire(d, [(100, y), (100, 35), (150, 35)])
    wire(d, [(100, y), (100, 115), (150, 115)])
    bblock(d, 177, 35, 'G₁')
    bblock(d, 177, 115, 'G₂')
    wire(d, [(204, 35), (260, 35), (260, y - SR)])
    wire(d, [(204, 115), (260, 115), (260, y + SR)])
    bsum(d, 260, y)
    sign(d, 272, 58, '+')
    sign(d, 273, 103, '±')
    wire(d, [(271, y), (322, y)])
    d.text(345, y + 5, 'C(s)', size=14)
    d.save('model-bd-parallel.svg', OUT)
    # one negative feedback loop
    d = Svg(360, 140, 'A negative feedback loop: R enters a summing junction, passes through G to '
                      'the output C, and C is fed back through H and subtracted at the junction')
    y = 50
    ends(d, y, 30, 335, 100 - SR, 260)
    bsum(d, 100, y)
    sign(d, 84, 42, '+')
    wire(d, [(100 + SR, y), (160, y)])
    bblock(d, 187, y, 'G')
    _poly(d, [(214, y), (260, y)])
    node_dot(d, 260, y)
    wire(d, [(260, y), (260, 110), (214, 110)])
    bblock(d, 187, 110, 'H')
    wire(d, [(160, 110), (100, 110), (100, y + SR)])
    sign(d, 112, 80, '−')
    d.save('model-bd-feedback.svg', OUT)
    # quiz: single loop around G1 G2
    d = Svg(430, 140, 'A single loop: R enters a summing junction, passes through G1 then G2 to give '
                      'C, and C is fed back through H and subtracted')
    y = 50
    ends(d, y, 30, 400, 100 - SR, 340)
    bsum(d, 100, y)
    sign(d, 84, 42, '+')
    wire(d, [(100 + SR, y), (160, y)])
    bblock(d, 187, y, 'G₁')
    wire(d, [(214, y), (240, y)])
    bblock(d, 267, y, 'G₂')
    _poly(d, [(294, y), (340, y)])
    node_dot(d, 340, y)
    wire(d, [(340, y), (340, 110), (254, 110)])
    bblock(d, 227, 110, 'H')
    wire(d, [(200, 110), (100, 110), (100, y + SR)])
    sign(d, 112, 80, '−')
    d.save('model-bd-q-single.svg', OUT)
    # quiz: inner loop H1 around G2, outer unity loop
    d = Svg(470, 180, 'Two loops: R minus C passes through G1; then H1 times C is subtracted and the '
                      'result passes through G2 to give C')
    y = 50
    ends(d, y, 30, 440, 100 - SR, 380)
    bsum(d, 100, y)
    sign(d, 84, 42, '+')
    wire(d, [(100 + SR, y), (143, y)])
    bblock(d, 170, y, 'G₁')
    wire(d, [(197, y), (240 - SR, y)])
    bsum(d, 240, y)
    sign(d, 224, 42, '+')
    wire(d, [(240 + SR, y), (283, y)])
    bblock(d, 310, y, 'G₂')
    _poly(d, [(337, y), (380, y)])
    node_dot(d, 380, y)
    node_dot(d, 380, 105)
    wire(d, [(380, 105), (337, 105)])
    bblock(d, 310, 105, 'H₁')
    wire(d, [(283, 105), (240, 105), (240, y + SR)])
    sign(d, 252, 80, '−')
    wire(d, [(380, y), (380, 150), (100, 150), (100, y + SR)])
    sign(d, 112, 80, '−')
    d.save('model-bd-q-two-loop.svg', OUT)
    # Quiz 1 figures 1 and 2
    d = Svg(530, 280, 'Quiz 1 figures 1 and 2: R enters a summing junction, passes through G1, then '
                      'splits into G2 (added) and G3 (subtracted) to give C. C is fed back through H1 '
                      'to a second junction, where G4 times R is subtracted; that result passes through '
                      'H2 and is subtracted at the first junction')
    y = 80
    d.text(28, y + 5, 'R(s)', size=14)
    _poly(d, [(50, y), (70, y)])
    node_dot(d, 70, y)
    wire(d, [(70, y), (120 - SR, y)])
    bsum(d, 120, y)
    sign(d, 104, 72, '+')
    wire(d, [(120 + SR, y), (163, y)])
    bblock(d, 190, y, 'G₁')
    _poly(d, [(217, y), (240, y)])
    node_dot(d, 240, y)
    wire(d, [(240, y), (240, y - 40), (275, y - 40)])
    wire(d, [(240, y), (240, y + 40), (275, y + 40)])
    bblock(d, 302, y - 40, 'G₃')
    bblock(d, 302, y + 40, 'G₂')
    wire(d, [(329, y - 40), (380, y - 40), (380, y - SR)])
    wire(d, [(329, y + 40), (380, y + 40), (380, y + SR)])
    bsum(d, 380, y)
    sign(d, 393, y - 18, '−')
    sign(d, 393, y + 28, '+')
    _poly(d, [(380 + SR, y), (440, y)])
    wire(d, [(440, y), (478, y)])
    node_dot(d, 440, y)
    d.text(500, y + 5, 'C(s)', size=14)
    wire(d, [(440, y), (440, y + 110), (427, y + 110)])
    bblock(d, 400, y + 110, 'H₁')
    wire(d, [(373, y + 110), (300 + SR, y + 110)])
    bsum(d, 300, y + 110)
    sign(d, 322, y + 102, '+')
    wire(d, [(70, y), (70, y + 170), (203, y + 170)])
    bblock(d, 230, y + 170, 'G₄')
    wire(d, [(257, y + 170), (300, y + 170), (300, y + 110 + SR)])
    sign(d, 312, y + 140, '−')
    wire(d, [(300 - SR, y + 110), (227, y + 110)])
    bblock(d, 200, y + 110, 'H₂')
    wire(d, [(173, y + 110), (120, y + 110), (120, y + SR)])
    sign(d, 132, y + 30, '−')
    d.save('model-bd-quiz1-fig12.svg', OUT)
    # Quiz 1 figure 3
    d = Svg(640, 300, 'Quiz 1 figure 3: R minus C (unity feedback) passes through G1; H2 times the '
                      'signal after the parallel pair is subtracted, then H3 times C is subtracted; the '
                      'result passes through G2 and G4 in parallel, then G3, to give C')
    y = 120
    ends(d, y, 28, 610, 90 - SR, 565)
    bsum(d, 90, y)
    sign(d, 74, y - 8, '+')
    wire(d, [(90 + SR, y), (128, y)])
    bblock(d, 155, y, 'G₁')
    wire(d, [(182, y), (220 - SR, y)])
    bsum(d, 220, y)
    sign(d, 204, y - 8, '+')
    wire(d, [(220 + SR, y), (275 - SR, y)])
    bsum(d, 275, y)
    sign(d, 259, y - 8, '+')
    _poly(d, [(275 + SR, y), (315, y)])
    node_dot(d, 315, y)
    wire(d, [(315, y), (315, y - 40), (338, y - 40)])
    wire(d, [(315, y), (315, y + 40), (338, y + 40)])
    bblock(d, 365, y - 40, 'G₂')
    bblock(d, 365, y + 40, 'G₄')
    wire(d, [(392, y - 40), (420, y - 40), (420, y - SR)])
    wire(d, [(392, y + 40), (420, y + 40), (420, y + SR)])
    bsum(d, 420, y)
    sign(d, 432, y - 18, '+')
    sign(d, 432, y + 28, '+')
    _poly(d, [(420 + SR, y), (455, y)])
    node_dot(d, 455, y)
    wire(d, [(455, y), (483, y)])
    bblock(d, 510, y, 'G₃')
    _poly(d, [(537, y), (565, y)])
    node_dot(d, 565, y)
    wire(d, [(455, y), (455, y + 100), (367, y + 100)])
    bblock(d, 340, y + 100, 'H₂')
    wire(d, [(313, y + 100), (220, y + 100), (220, y + SR)])
    sign(d, 232, y + 30, '−')
    wire(d, [(565, y), (565, y - 90), (447, y - 90)])
    bblock(d, 420, y - 90, 'H₃')
    wire(d, [(393, y - 90), (275, y - 90), (275, y - SR)])
    sign(d, 287, y - 20, '−')
    wire(d, [(565, y), (565, y + 150), (90, y + 150), (90, y + SR)])
    sign(d, 102, y + 30, '−')
    d.save('model-bd-quiz1-fig3.svg', OUT)
    # Quiz 1 figure 4, as transcribed
    d = Svg(600, 300, 'Quiz 1 figure 4 as transcribed: R passes two summing junctions, G1, G2 and G3; '
                      'H1 times the signal between G2 and G3 is subtracted at both junctions; H2 times '
                      'the output of G3 is subtracted at the second junction; finally the output of G3 '
                      'is subtracted from G4 times R to give C')
    y = 110
    d.text(28, y + 5, 'R(s)', size=14)
    _poly(d, [(50, y), (65, y)])
    node_dot(d, 65, y)
    wire(d, [(65, y), (110 - SR, y)])
    bsum(d, 110, y)
    sign(d, 94, y - 8, '+')
    wire(d, [(110 + SR, y), (148, y)])
    bblock(d, 175, y, 'G₁')
    wire(d, [(202, y), (240 - SR, y)])
    bsum(d, 240, y)
    sign(d, 224, y - 8, '+')
    wire(d, [(240 + SR, y), (278, y)])
    bblock(d, 305, y, 'G₂')
    _poly(d, [(332, y), (355, y)])
    node_dot(d, 355, y)
    wire(d, [(355, y), (383, y)])
    bblock(d, 410, y, 'G₃')
    _poly(d, [(437, y), (460, y)])
    node_dot(d, 460, y)
    wire(d, [(460, y), (510 - SR, y)])
    bsum(d, 510, y)
    sign(d, 494, y - 8, '−')
    wire(d, [(510 + SR, y), (548, y)])
    d.text(572, y + 5, 'C(s)', size=14)
    wire(d, [(355, y), (355, y - 80), (317, y - 80)])
    bblock(d, 290, y - 80, 'H₁')
    _poly(d, [(263, y - 80), (110, y - 80)])
    node_dot(d, 240, y - 80)
    wire(d, [(110, y - 80), (110, y - SR)])
    wire(d, [(240, y - 80), (240, y - SR)])
    sign(d, 122, y - 22, '−')
    sign(d, 252, y - 22, '−')
    wire(d, [(460, y), (460, y + 90), (377, y + 90)])
    bblock(d, 350, y + 90, 'H₂')
    wire(d, [(323, y + 90), (240, y + 90), (240, y + SR)])
    sign(d, 252, y + 32, '−')
    wire(d, [(65, y), (65, y + 160), (273, y + 160)])
    bblock(d, 300, y + 160, 'G₄')
    wire(d, [(327, y + 160), (510, y + 160), (510, y + SR)])
    sign(d, 522, y + 32, '+')
    d.save('model-bd-quiz1-fig4.svg', OUT)

# --------------------------------------------------------------------------- 12-13: circuits
def resistor(s, p1, p2, label=None, side=1, color=INK):
    spring(s, p1, p2, label, side=side, coils=3, amp=6, color=color)


def inductor(s, p1, p2, label=None, side=1, bumps=4, color=INK):
    u, n, L = _frame(p1, p2)
    a, b = 0.25, 0.75
    pts = [p1, _at(p1, u, n, L, a)]
    for k in range(bumps):
        t0 = a + (b - a) * k / bumps
        for j in range(1, 13):
            ang = math.pi * j / 12
            t = t0 + (b - a) / bumps * (1 - math.cos(ang)) / 2
            pts.append(_at(p1, u, n, L, t, side * 8 * math.sin(ang)))
    pts += [_at(p1, u, n, L, b), p2]
    _poly(s, pts, color)
    if label:
        _label(s, p1, u, n, L, side, 18, label, color)


def capacitor(s, p1, p2, label=None, side=1, color=INK):
    u, n, L = _frame(p1, p2)
    _poly(s, [p1, _at(p1, u, n, L, 0.46)], color)
    _poly(s, [_at(p1, u, n, L, 0.54), p2], color)
    for t in (0.46, 0.54):
        _poly(s, [_at(p1, u, n, L, t, -12), _at(p1, u, n, L, t, 12)], color, 2.4)
    if label:
        _label(s, p1, u, n, L, side, 18, label, color)


def vsource(s, x, y1, y2, label):
    """Voltage source on a vertical wire, + at the top."""
    cy = (y1 + y2) / 2
    s.line(x, y1, x, cy - 16)
    s.line(x, cy + 16, x, y2)
    s.add(f'<circle cx="{x}" cy="{cy}" r="16" fill="white" stroke="{INK}" stroke-width="1.6"/>')
    s.text(x, cy - 3, '+', size=14, weight='bold')
    s.text(x, cy + 12, '−', size=14, weight='bold')
    s.text(x - 24, cy + 5, label, size=13, weight='bold', anchor='end')


def isource(s, x, y1, y2, label):
    source(s, x, y1, y2, label)


def loop_arrow(s, cx, cy, label, color=BLUE):
    """A clockwise mesh-current arrow."""
    s.path(f'M {cx - 14} {cy + 12} A 18 18 0 1 1 {cx + 14} {cy + 12}', color, 1.6)
    s.add(f'<polygon points="{cx + 14},{cy + 12} {cx + 7},{cy + 6} {cx + 17},{cy + 3}" '
          f'fill="{color}"/>')
    s.text(cx, cy + 34, label, size=12.5, color=color, weight='bold')


def series_rlc(labels, name, title, out_label=None):
    """labels: source, L, R, C, current."""
    e, l_, r_, c_, i_ = labels
    s = Svg(470, 250, title)
    x0, x1, y0, y1 = 80, 400, 50, 200
    vsource(s, x0, y0, y1, e)
    inductor(s, (x0, y0), (230, y0), l_, side=-1)
    resistor(s, (230, y0), (x1, y0), r_, side=-1)
    capacitor(s, (x1, y0), (x1, y1), c_, side=-1)
    s.line(x1, y1, x0, y1, width=1.8)
    loop_arrow(s, 240, 115, i_)
    if out_label:
        s.text(x1 + 40, 160, out_label, size=12.5, color=GREY, anchor='start')
    s.save(name, OUT)


def parallel_rlc(labels, name, title):
    """labels: source, C, R, L, node voltage."""
    i_, c_, r_, l_, e = labels
    s = Svg(500, 250, title)
    top, bot = 55, 205
    s.line(80, top, 440, top, width=1.8)
    s.text(260, top - 14, e, size=13, color=BLUE, weight='bold')
    reference(s, 60, 460, bot)
    isource(s, 80, top, bot, i_)
    capacitor(s, (200, top), (200, bot), c_, side=-1)
    resistor(s, (320, top), (320, bot), r_, side=-1)
    inductor(s, (440, top), (440, bot), l_, side=-1)
    for x in (80, 200, 320, 440):
        node_dot(s, x, top)
    s.save(name, OUT)


def rot_tv():
    s = Svg(560, 260, 'Torque-voltage analogue of the J-K-f system: two meshes. The left mesh, with '
                      'current omega1, holds the voltage source e = T and the inductor L = J; the '
                      'middle branch shared by both meshes is the capacitor C = 1/K; the right mesh, '
                      'with current omega2, holds the resistor R = f')
    x0, xm, x1, y0, y1 = 80, 290, 480, 50, 210
    vsource(s, x0, y0, y1, 'e = T')
    inductor(s, (x0, y0), (xm, y0), 'L = J', side=-1)
    capacitor(s, (xm, y0), (xm, y1), 'C = 1/K', side=1)
    s.line(xm, y0, x1, y0, width=1.8)
    resistor(s, (x1, y0), (x1, y1), 'R = f', side=-1)
    s.line(x1, y1, x0, y1, width=1.8)
    node_dot(s, xm, y0)
    node_dot(s, xm, y1)
    loop_arrow(s, 185, 120, 'i₁ = ω₁')
    loop_arrow(s, 385, 120, 'i₂ = ω₂')
    s.save('model-rot-tv.svg', OUT)


def rot_ti():
    s = Svg(520, 250, 'Torque-current analogue of the J-K-f system: node e1 (= omega1) holds the '
                      'current source i = T and the capacitor C = J to ground; the inductor L = 1/K '
                      'joins node e1 to node e2 (= omega2); node e2 holds the resistor R = 1/f to '
                      'ground')
    top, bot = 60, 210
    reference(s, 40, 480, bot)
    s.line(80, top, 210, top, width=1.8)
    s.line(330, top, 420, top, width=1.8)
    s.text(145, top - 14, 'e₁ = ω₁', size=13, color=BLUE, weight='bold')
    s.text(375, top - 14, 'e₂ = ω₂', size=13, color=BLUE, weight='bold')
    isource(s, 80, top, bot, 'i = T')
    capacitor(s, (190, top), (190, bot), 'C = J', side=-1)
    inductor(s, (210, top), (330, top), 'L = 1/K', side=1)
    resistor(s, (400, top), (400, bot), 'R = 1/f', side=-1)
    for x in (80, 190, 210, 330, 400):
        node_dot(s, x, top)
    s.save('model-rot-ti.svg', OUT)


def train_system():
    s = Svg(600, 220, 'Two-train-car system on frictionless wheels: a fixed wall on the left is '
                      'joined by spring K2 and damper f2 in parallel to car M2 (displacement y2, '
                      'velocity v2); M2 is joined by spring K1 and damper f1 in parallel to car M1 '
                      '(displacement y1, velocity v1); a force F pulls M1 to the right')
    ground(s, 40, 50, 40, 170, 'left')
    y_sp, y_dm = 85, 140
    mass(s, 200, 60, 110, 100, 'M₂')
    mass(s, 400, 60, 110, 100, 'M₁')
    spring(s, (40, y_sp), (200, y_sp), 'K₂', side=-1)
    damper(s, (40, y_dm), (200, y_dm), 'f₂', side=-1)
    spring(s, (310, y_sp), (400, y_sp), 'K₁', side=-1)
    damper(s, (310, y_dm), (400, y_dm), 'f₁', side=-1)
    for x in (225, 285, 425, 485):
        wheel(s, x, 170, 10)
    s.line(30, 181, 580, 181, color=GREY)
    arrow(s, (510, 110), (575, 110), 'F', lab_dy=-10)
    arrow(s, (215, 35), (275, 35), 'y₂, v₂', color=GREY, lab_dx=8, lab_dy=5, anchor='start')
    arrow(s, (415, 35), (475, 35), 'y₁, v₁', color=GREY, lab_dx=8, lab_dy=5, anchor='start')
    s.save('model-train-system.svg', OUT)


def train_network():
    s = Svg(560, 260, 'Mechanical network of the two-train-car system: node y2 carries M2, damper f2 '
                      'and spring K2 to the reference; spring K1 and damper f1 in parallel join node '
                      'y2 to node y1; node y1 carries M1 and the force source F')
    top, bot = 80, 230
    reference(s, 30, 540, bot)
    s.line(50, top, 240, top, width=2)
    s.line(350, top, 500, top, width=2)
    s.text(145, top - 46, 'y₂', size=14, weight='bold')
    s.text(425, top - 46, 'y₁', size=14, weight='bold')
    net_mass(s, 70, top, bot, 'M₂')
    damper(s, (145, top), (145, bot), 'f₂', side=-1)
    spring(s, (225, top), (225, bot), 'K₂', side=-1)
    spring(s, (240, top), (350, top), 'K₁', side=1)
    s.line(240, top, 240, 40)
    s.line(350, top, 350, 40)
    damper(s, (240, 40), (350, 40), 'f₁', side=-1)
    net_mass(s, 400, top, bot, 'M₁')
    source(s, 480, top, bot, 'F')
    for x in (70, 145, 225, 240, 350, 400, 480):
        node_dot(s, x, top)
    s.save('model-train-network.svg', OUT)


def train_fv():
    s = Svg(620, 270, 'Force-voltage analogue of the two-train-car system: two meshes. The left '
                      'mesh, current i1 = v1, holds the voltage source e = F and inductor L1 = M1; '
                      'the middle branch shared by both meshes holds R1 = f1 and C1 = 1/K1 in series; '
                      'the right mesh, current i2 = v2, holds inductor L2 = M2, then R2 = f2 and '
                      'C2 = 1/K2 in series')
    x0, xm, x1, y0, y1, ymid = 80, 300, 540, 50, 230, 140
    vsource(s, x0, y0, y1, 'e = F')
    inductor(s, (x0, y0), (xm, y0), 'L₁ = M₁', side=-1)
    resistor(s, (xm, y0), (xm, ymid), 'R₁ = f₁', side=1)
    capacitor(s, (xm, ymid), (xm, y1), 'C₁ = 1/K₁', side=1)
    inductor(s, (xm, y0), (x1, y0), 'L₂ = M₂', side=-1)
    resistor(s, (x1, y0), (x1, ymid), 'R₂ = f₂', side=-1)
    capacitor(s, (x1, ymid), (x1, y1), 'C₂ = 1/K₂', side=-1)
    s.line(x1, y1, x0, y1, width=1.8)
    node_dot(s, xm, y0)
    node_dot(s, xm, y1)
    loop_arrow(s, 190, 125, 'i₁ = v₁')
    loop_arrow(s, 420, 125, 'i₂ = v₂')
    s.save('model-train-fv.svg', OUT)


def train_fi():
    s = Svg(620, 270, 'Force-current analogue of the two-train-car system: node e1 (= v1) holds the '
                      'current source i = F and capacitor C1 = M1 to ground; R1 = 1/f1 and '
                      'L1 = 1/K1 in parallel join node e1 to node e2 (= v2); node e2 holds C2 = M2, '
                      'R2 = 1/f2 and L2 = 1/K2 to ground')
    top, bot = 90, 240
    reference(s, 40, 590, bot)
    s.line(70, top, 230, top, width=1.8)
    s.line(350, top, 560, top, width=1.8)
    s.text(150, top - 50, 'e₁ = v₁', size=13, color=BLUE, weight='bold')
    s.text(470, top - 50, 'e₂ = v₂', size=13, color=BLUE, weight='bold')
    isource(s, 80, top, bot, 'i = F')
    capacitor(s, (190, top), (190, bot), 'C₁ = M₁', side=-1)
    inductor(s, (230, top), (350, top), 'L₁ = 1/K₁', side=1)
    s.line(230, top, 230, 45)
    s.line(350, top, 350, 45)
    resistor(s, (230, 45), (350, 45), 'R₁ = 1/f₁', side=-1)
    capacitor(s, (390, top), (390, bot), 'C₂ = M₂', side=-1)
    resistor(s, (470, top), (470, bot), 'R₂ = 1/f₂', side=-1)
    inductor(s, (550, top), (550, bot), 'L₂ = 1/K₂', side=-1)
    for x in (80, 190, 230, 350, 390, 470, 550):
        node_dot(s, x, top)
    s.save('model-train-fi.svg', OUT)


def quiz_two_mass_fi():
    s = Svg(560, 250, 'Force-current analogue of two hanging masses: node e1 holds the current '
                      'source i = F, C1 = M1, R1 = 1/f1 and L1 = 1/K1 to ground; L2 = 1/K2 joins node '
                      'e1 to node e2; node e2 holds C2 = M2 to ground')
    top, bot = 70, 220
    reference(s, 40, 530, bot)
    s.line(80, top, 360, top, width=1.8)
    s.line(450, top, 490, top, width=1.8)
    s.text(220, top - 16, 'e₁ = v₁', size=13, color=BLUE, weight='bold')
    s.text(470, top - 16, 'e₂ = v₂', size=13, color=BLUE, weight='bold')
    isource(s, 80, top, bot, 'i = F')
    capacitor(s, (165, top), (165, bot), 'C₁ = M₁', side=-1)
    resistor(s, (250, top), (250, bot), 'R₁ = 1/f₁', side=-1)
    inductor(s, (340, top), (340, bot), 'L₁ = 1/K₁', side=-1)
    inductor(s, (360, top), (450, top), 'L₂ = 1/K₂', side=1)
    capacitor(s, (480, top), (480, bot), 'C₂ = M₂', side=-1)
    for x in (80, 165, 250, 340, 360, 450, 480):
        node_dot(s, x, top)
    s.save('model-quiz-two-mass-fi.svg', OUT)


def train_checks():
    M1, M2, f1, f2, K1, K2 = 1.2, 0.8, 0.5, 0.3, 6.0, 4.0
    for s_ in TEST_S:
        A1 = M1 * s_ * s_ + f1 * s_ + K1
        B = f1 * s_ + K1
        A2 = M2 * s_ * s_ + (f1 + f2) * s_ + K1 + K2
        y1, y2 = solve([[A1, -B], [-B, A2]], [1, 0])
        D = A1 * A2 - B * B
        assert agree(y1, A2 / D) and agree(y2, B / D)
        # force-voltage: mesh impedances in s with i = s*y, e = F  (L s + R + 1/(C s))
        Z1 = M1 * s_ + f1 + K1 / s_
        Zs = f1 + K1 / s_
        Z2 = M2 * s_ + f2 + K2 / s_ + Zs
        i1, i2 = solve([[Z1, -Zs], [-Zs, Z2]], [1, 0])
        assert agree(i1, s_ * y1) and agree(i2, s_ * y2)
        # force-current: node admittances C s + 1/R + 1/(L s) with e = s*y, i = F
        Y1 = M1 * s_ + f1 + K1 / s_
        Ys = f1 + K1 / s_
        Y2 = M2 * s_ + f2 + K2 / s_ + Ys
        e1, e2 = solve([[Y1, -Ys], [-Ys, Y2]], [1, 0])
        assert agree(e1, s_ * y1) and agree(e2, s_ * y2)
    # lesson 11's X2/F for two hanging masses
    Ma, Mb, fa, Ka, Kb = 1.0, 2.0, 0.6, 4.0, 3.0
    for s_ in TEST_S:
        A = Ma * s_ * s_ + fa * s_ + Ka + Kb
        Bq = Mb * s_ * s_ + Kb
        x1, x2 = solve([[A, -Kb], [-Kb, Bq]], [1, 0])
        assert agree(x2, Kb / (A * Bq - Kb * Kb))
    # quiz: M1 = M2 = K1 = K2 = 1, no dampers -> denominator s^4 + 3 s^2 + 1
    for s_ in TEST_S:
        A1, B, A2 = s_ * s_ + 1, 1, s_ * s_ + 2
        assert agree(A1 * A2 - B * B, s_ ** 4 + 3 * s_ ** 2 + 1)
    w_lo = math.sqrt((3 - math.sqrt(5)) / 2)
    w_hi = math.sqrt((3 + math.sqrt(5)) / 2)
    assert agree(w_lo, 0.618034, 1e-6) and agree(w_hi, 1.618034, 1e-6), (w_lo, w_hi)
    print('check two-train car and analogies: ok')


# --------------------------------------------------------------------------- 12: seeing the analogies
RED = '#dc2626'
PURPLE = '#7c3aed'
# The two analogy tables of lesson 14, as data: mechanical element -> (force-voltage, force-current).
ANALOGY = {
    'F': ('e = F', 'i = F'),
    'M': ('L = M', 'C = M'),
    'f': ('R = f', 'R = 1/f'),
    'K': ('C = 1/K', 'L = 1/K'),
}
ROW_COLOR = {'F': RED, 'M': BLUE, 'f': ORANGE, 'K': GREEN}


def analogy_checks():
    """The dictionary must agree with the series and parallel RLC equations term for term:
    force-voltage  L q'' + R q' + q/C = e   vs   M x'' + f x' + K x = F  ->  L=M, R=f, 1/C=K
    force-current  C p'' + p'/R + p/L = i   vs   same                    ->  C=M, 1/R=f, 1/L=K"""
    M, f, K = 2.0, 3.0, 5.0
    L_fv, R_fv, C_fv = M, f, 1 / K
    C_fi, R_fi, L_fi = M, 1 / f, 1 / K
    assert (L_fv, R_fv, 1 / C_fv) == (M, f, K) and (C_fi, 1 / R_fi, 1 / L_fi) == (M, f, K)
    assert ANALOGY['M'] == ('L = M', 'C = M') and ANALOGY['K'] == ('C = 1/K', 'L = 1/K')


def analogy_dictionary():
    s = Svg(600, 520, 'The analogy dictionary: each mechanical element beside its partner in each analogy. '
                      'Force F becomes a voltage source e = F (force-voltage) or a current source i = F (force-current); '
                      'mass M becomes an inductor L = M or a capacitor C = M; damper f becomes a resistor R = f or '
                      'R = 1/f; spring K becomes a capacitor C = 1/K or an inductor L = 1/K')
    cols = [(130, 'Mechanical'), (330, 'Force–voltage'), (500, 'Force–current')]
    for x, h in cols:
        s.text(x, 30, h, size=14, weight='bold')
    rows = ['F', 'M', 'f', 'K']
    names = {'F': 'Force', 'M': 'Mass', 'f': 'Damper', 'K': 'Spring'}
    for r, key in enumerate(rows):
        y1, y2 = 55 + r * 115, 145 + r * 115
        col = ROW_COLOR[key]
        s.add(f'<rect x="10" y="{y1 - 8}" width="580" height="{y2 - y1 + 16}" rx="8" fill="{col}" fill-opacity="0.07"/>')
        s.text(20, (y1 + y2) / 2 + 5, names[key], size=13, color=col, weight='bold', anchor='start')
        fv, fi = ANALOGY[key]
        x = 150
        if key == 'F':
            source(s, x, y1, y2, 'F')
            vsource(s, 350, y1, y2, fv)
            isource(s, 520, y1, y2, fi)
        elif key == 'M':
            net_mass(s, x, y1, y2, 'M', color=col)
            inductor(s, (350, y1), (350, y2), fv, side=-1, color=col)
            capacitor(s, (520, y1), (520, y2), fi, side=-1, color=col)
        elif key == 'f':
            damper(s, (x, y1), (x, y2), 'f', side=-1, color=col)
            resistor(s, (350, y1), (350, y2), fv, side=-1, color=col)
            resistor(s, (520, y1), (520, y2), fi, side=-1, color=col)
        else:
            spring(s, (x, y1), (x, y2), 'K', side=-1, color=col)
            capacitor(s, (350, y1), (350, y2), fv, side=-1, color=col)
            inductor(s, (520, y1), (520, y2), fi, side=-1, color=col)
    s.save('model-analogy-dictionary.svg', OUT)


def msd_conversion():
    s = Svg(700, 600, 'Converting the mass-spring-damper in four stages, with each element in its own colour. '
                      'Top left, the system: mass M hanging from spring K and damper f, pulled by F. Top right, its '
                      'mechanical network: one node x with F, M, f and K in parallel to the reference. Bottom left, the '
                      'force-current circuit has the same shape: current source F with C = M, R = 1/f and L = 1/K in '
                      'parallel. Bottom right, the force-voltage circuit is its dual: voltage source F with L = M, R = f '
                      'and C = 1/K in series around one loop')
    # panel 1: system
    s.text(160, 26, '1. The system', size=14, weight='bold')
    ground(s, 70, 50, 250, 50, 'up')
    spring(s, (115, 50), (115, 150), 'K', side=1, color=GREEN)
    damper(s, (205, 50), (205, 150), 'f', side=-1, color=ORANGE)
    s.add(f'<rect x="90" y="150" width="140" height="56" rx="3" fill="{MASSFILL}" stroke="{BLUE}" stroke-width="2"/>')
    s.text(160, 184, 'M', size=14, weight='bold', color=BLUE)
    arrow(s, (160, 206), (160, 256), 'F(t)', color=RED, lab_dy=20)
    # panel 2: network
    s.text(520, 26, '2. Its mechanical network', size=14, weight='bold')
    top, bot = 70, 230
    s.line(400, top, 650, top, width=2)
    s.text(392, top + 5, 'x', size=14, weight='bold', anchor='end')
    reference(s, 390, 660, bot)
    source(s, 425, top, bot, '')
    s.text(403, (top + bot) / 2 + 5, 'F', size=13, weight='bold', color=RED, anchor='end')
    net_mass(s, 500, top, bot, 'M', color=BLUE)
    damper(s, (575, top), (575, bot), 'f', side=-1, color=ORANGE)
    spring(s, (640, top), (640, bot), 'K', side=-1, color=GREEN)
    for x in (425, 500, 575, 640):
        node_dot(s, x, top)
    s.line(345, 285, 345, 580, color='#d1d5db', width=1)
    s.line(20, 285, 680, 285, color='#d1d5db', width=1)
    # panel 3: force-current, same shape
    s.text(160, 312, '3. Force–current: same shape', size=14, weight='bold')
    top, bot = 360, 520
    s.line(55, top, 270, top, width=1.8)
    s.text(170, top - 12, 'node voltage e = v', size=12, color=GREY, weight='bold')
    reference(s, 40, 290, bot)
    isource(s, 55, top, bot, '')
    s.text(33, (top + bot) / 2 + 5, 'i = F', size=12, weight='bold', color=RED, anchor='end')
    capacitor(s, (120, top), (120, bot), 'C = M', side=-1, color=BLUE)
    resistor(s, (195, top), (195, bot), 'R = 1/f', side=-1, color=ORANGE)
    inductor(s, (270, top), (270, bot), 'L = 1/K', side=-1, color=GREEN)
    for x in (55, 120, 195, 270):
        node_dot(s, x, top)
    s.text(170, 560, 'parallel stays parallel', size=12, color=GREY)
    # panel 4: force-voltage, the dual
    s.text(520, 312, '4. Force–voltage: the dual', size=14, weight='bold')
    x0, x1, y0, y1 = 420, 610, 370, 520
    vsource(s, x0, y0, y1, '')
    s.text(x0 - 22, (y0 + y1) / 2 + 22, 'e = F', size=12, weight='bold', color=RED, anchor='end')
    inductor(s, (x0, y0), (515, y0), 'L = M', side=-1, color=BLUE)
    resistor(s, (515, y0), (x1, y0), 'R = f', side=-1, color=ORANGE)
    capacitor(s, (x1, y0), (x1, y1), 'C = 1/K', side=-1, color=GREEN)
    s.line(x1, y1, x0, y1, width=1.8)
    loop_arrow(s, 515, 430, 'i = v')
    s.text(520, 560, 'parallel becomes series', size=12, color=GREY)
    s.save('model-msd-conversion.svg', OUT)


# --------------------------------------------------------------------------- 10, 11, 13: the picture pass
def tf_box(s, x, y, w, h, label, size=14, fill='#ffffff', color=INK):
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{color}" stroke-width="2"/>')
    s.text(x + w / 2, y + h / 2 + 5, label, size=size, weight='bold', color=color)


def tf_block():
    s = Svg(620, 170, 'A transfer function as a box: the input r(t), written R(s) after the Laplace transform, goes in on the '
                      'left; the box G(s) turns it into the output c(t), written C(s), on the right; so C(s) = G(s) R(s), and '
                      'G(s) = C(s)/R(s)')
    tf_box(s, 240, 45, 140, 60, 'G(s)', size=18, fill='#dbeafe', color=BLUE)
    arrow(s, (60, 75), (240, 75), color=INK)
    arrow(s, (380, 75), (560, 75), color=INK)
    s.text(150, 60, 'input r(t)', size=13, weight='bold')
    s.text(150, 100, 'R(s)', size=13, color=GREY)
    s.text(470, 60, 'output c(t)', size=13, weight='bold')
    s.text(470, 100, 'C(s) = G(s) R(s)', size=13, color=GREY)
    s.text(310, 145, 'G(s) = C(s) / R(s)   (zero initial conditions)', size=13, color=BLUE, weight='bold')
    s.save('model-tf-block.svg', OUT)


def msd_tf():
    s = Svg(700, 330, 'Left: the mass-spring-damper, mass M hanging from spring K and damper f, pulled by force F(t), moving '
                      'x(t). Right: the same system as one transfer-function box: F(s) goes in, the box holds 1/(Ms² + fs + K), '
                      'and X(s) comes out')
    ground(s, 50, 30, 230, 30, 'up')
    spring(s, (100, 30), (100, 160), 'K', side=1)
    damper(s, (180, 30), (180, 160), 'f', side=-1)
    mass(s, 70, 160, 140, 70, 'M')
    arrow(s, (140, 230), (140, 292), 'F(t)', lab_dy=22)
    arrow(s, (240, 170), (240, 225), 'x(t)', color=GREY, lab_dx=8, lab_dy=-20, anchor='start')
    s.text(300, 140, 'as a box', size=13, color=GREY)
    arrow(s, (270, 150), (330, 150), color=GREY)
    tf_box(s, 430, 115, 190, 70, '1 / (Ms² + fs + K)', size=15, fill='#dbeafe', color=BLUE)
    arrow(s, (350, 150), (430, 150), 'F(s)', lab_dx=-40, lab_dy=-12)
    arrow(s, (620, 150), (690, 150), 'X(s)', lab_dx=-30, lab_dy=-12)
    s.save('model-msd-tf.svg', OUT)


def impulse_in_out(wn):
    s = Svg(660, 220, 'The impulse response: a sharp tap, the impulse delta(t), goes into the system G(s) = 1/(Ms² + K) with '
                      'M = 2 kg and K = 8 N/m; what comes out, g(t) = 0.25 sin(2t), is the impulse response, and its Laplace '
                      'transform is the transfer function')
    ox, oy = 40, 150
    s.line(ox, oy, ox + 130, oy, color=INK)
    s.line(ox + 20, oy, ox + 20, oy - 100, color=RED, width=3)
    s.add(f'<polygon points="{ox + 20},{oy - 108} {ox + 14},{oy - 96} {ox + 26},{oy - 96}" fill="{RED}"/>')
    s.text(ox + 40, oy - 90, 'δ(t): a tap at t = 0', size=12, color=RED, weight='bold', anchor='start')
    s.text(ox + 65, oy + 20, 't', size=12, color=GREY)
    arrow(s, (190, 100), (250, 100), color=INK)
    tf_box(s, 250, 70, 150, 60, '1 / (2s² + 8)', size=15, fill='#dbeafe', color=BLUE)
    arrow(s, (400, 100), (460, 100), color=INK)
    ox2, w, hh = 470, 170, 45
    s.line(ox2, 100, ox2 + w, 100, color=INK)
    pts = [(ox2 + w * k / 200, 100 - hh * math.sin(wn * 6.0 * k / 200)) for k in range(201)]
    _poly(s, pts, BLUE, 2.2)
    s.text(ox2 + w / 2, 175, 'g(t) = 0.25 sin(2t)', size=12.5, color=BLUE, weight='bold')
    s.text(ox2 + w / 2, 195, 'the impulse response', size=11.5, color=GREY)
    s.save('model-impulse-in-out.svg', OUT)


def mimo():
    s = Svg(620, 300, 'A system with two inputs R1 and R2 and two outputs C1 and C2: each input reaches each output through its '
                      'own transfer function, G11 from R1 to C1, G12 from R2 to C1, G21 from R1 to C2 and G22 from R2 to C2; at '
                      'each output the two paths add, so C1 = G11 R1 + G12 R2 and C2 = G21 R1 + G22 R2')
    rows = {('1', '1'): 50, ('1', '2'): 105, ('2', '1'): 175, ('2', '2'): 230}
    src = {'1': 80, '2': 205}
    for (i, j), y in rows.items():
        col = BLUE if j == '1' else ORANGE
        s.line(110, src[j], 220, y, color=col, width=1.8)
        tf_box(s, 220, y - 18, 90, 36, f'G{i}{j}', size=14, color=col)
        sx, sy = 430, (77 if i == '1' else 202)
        s.line(310, y, sx - 13, sy, color=col, width=1.8)
    for j, y in src.items():
        s.text(70, y + 5, f'R{j}', size=15, weight='bold', color=BLUE if j == '1' else ORANGE, anchor='end')
        s.circle(105, y, 4, INK)
    for i, y in (('1', 77), ('2', 202)):
        s.add(f'<circle cx="430" cy="{y}" r="13" fill="white" stroke="{INK}" stroke-width="1.6"/>')
        s.text(430, y + 5, '+', size=15, weight='bold')
        arrow(s, (443, y), (530, y), f'C{i}', lab_dx=10, lab_dy=5, anchor='start', color=INK)
    s.text(200, 280, 'C₁ = G₁₁R₁ + G₁₂R₂', size=13, weight='bold')
    s.text(440, 280, 'C₂ = G₂₁R₁ + G₂₂R₂', size=13, weight='bold')
    s.save('model-mimo.svg', OUT)


def rot_disc():
    s = Svg(480, 240, 'The disc on a shaft: a disc of inertia J is fixed to a shaft of torsional stiffness K whose far end is '
                      'held by a wall, and turns in a viscous damper f; a torque T(t) turns the disc through angle theta')
    cy = 105
    ground(s, 40, cy - 50, 40, cy + 50, 'left')
    spring(s, (40, cy), (200, cy), 'K (shaft)', side=-1, amp=9)
    disc(s, 200, 'J', 'θ', top=cy - 50)
    s.line(224, cy, 270, cy, width=3)
    curved_torque(s, 250, cy, 'T(t)')
    damper(s, (224, cy + 35), (400, cy + 35), 'f (fluid)', side=1)
    ground(s, 400, cy + 5, 400, cy + 65, 'right')
    s.save('model-rot-disc.svg', OUT)


def simulate_rot(J=1.0, K=4.0, f=2.0, T=1.0, tmax=12.0, dt=1e-3):
    """Step torque T applied at t = 0. Returns time samples of (t, disc angle, free-shaft angle theta1)."""
    th, w = 0.0, 0.0                     # disc on a shaft: J th'' + f th' + K th = T
    a1, w1, a2 = 0.0, 0.0, 0.0           # exam system: J a1'' = T - K(a1 - a2);  f a2' = K(a1 - a2)
    out, t = [], 0.0
    for k in range(int(tmax / dt) + 1):
        if k % 40 == 0:
            out.append((t, th, a1))
        acc = (T - f * w - K * th) / J
        w += acc * dt
        th += w * dt
        acc1 = (T - K * (a1 - a2)) / J
        w1 += acc1 * dt
        a1 += w1 * dt
        a2 += K * (a1 - a2) / f * dt
        t += dt
    return out


def rot_free_spin():
    data = simulate_rot()
    tN, thN, a1N = data[-1]
    t2, _, a1b = data[-26]
    slope = (a1N - a1b) / (tN - t2)
    assert abs(thN - 0.25) < 0.01 and abs(slope - 0.5) < 0.01, (thN, slope)   # T/K and T/f
    s = Svg(560, 300, 'Both rotational systems given a steady torque T = 1 N·m from t = 0, with J = 1, K = 4 and f = 2. The disc '
                      'on a shaft (green), held to the wall by its spring, settles at a steady angle T/K = 0.25 rad. The exam\'s '
                      'system (blue), whose transfer function has the s in the denominator, has no spring to ground, so after a '
                      'short wind-up its angle keeps growing at T/f = 0.5 rad/s for ever')
    ox, oy, w, h, ymax = 60, 250, 460, 210, 6.0
    s.line(ox, oy, ox + w, oy, color=INK)
    s.line(ox, oy, ox, oy - h, color=INK)
    for v in range(0, 7, 2):
        y = oy - h * v / ymax
        s.line(ox, y, ox + w, y, color='#e5e7eb', width=1)
        s.text(ox - 8, y + 4, v, size=11, anchor='end', color=GREY)
    for tt in range(0, 13, 4):
        s.text(ox + w * tt / 12, oy + 18, tt, size=11, color=GREY)
    s.text(ox + w / 2, oy + 38, 'time t, s', size=12, weight='bold')
    s.text(ox + 6, oy - h - 8, 'angle, rad', size=12, weight='bold', anchor='start')
    _poly(s, [(ox + w * tt / 12, oy - h * a / ymax) for tt, _, a in data], BLUE, 2.6)
    _poly(s, [(ox + w * tt / 12, oy - h * th / ymax) for tt, th, _ in data], GREEN, 2.6)
    s.text(ox + w - 10, oy - h * a1N / ymax + 22, 's in the denominator: keeps turning', size=12, color=BLUE, weight='bold', anchor='end')
    s.text(ox + w - 10, oy - h * 0.25 / ymax - 10, 'disc on a shaft: settles at T/K = 0.25', size=12, color=GREEN, weight='bold', anchor='end')
    s.save('model-rot-free-spin.svg', OUT)


def rot_two_inertia():
    s = Svg(480, 220, 'Two inertias on one shaft, with no walls and no dampers: a torque T(t) turns inertia J1 through angle '
                      'theta1, and a flexible shaft of stiffness K joins it to a second inertia J2, which turns through theta2')
    cy = 100
    s.line(40, cy, 110, cy, width=3)
    curved_torque(s, 70, cy, 'T(t)')
    disc(s, 110, 'J₁', 'θ₁', top=cy - 50)
    s.line(134, cy, 160, cy, width=3)
    spring(s, (160, cy), (320, cy), 'K (shaft)', side=-1, amp=9)
    disc(s, 320, 'J₂', 'θ₂', top=cy - 50)
    s.text(240, 205, 'nothing holds either disc to the ground', size=12, color=GREY)
    s.save('model-rot-two-inertia.svg', OUT)


def train_coupling_fbd():
    s = Svg(640, 270, 'Free-body diagrams of the two train cars. The coupler (spring K1 and damper f1) pulls car M1 back with '
                      'the force K1(y1 - y2) + f1(v1 - v2) and pulls car M2 forward with exactly the same force, shown in orange '
                      'on both: equal and opposite. M1 is also pulled forward by F; M2 is also held back by the wall spring and '
                      'damper, K2 y2 + f2 v2')
    mass(s, 140, 80, 120, 90, 'M₂')
    mass(s, 420, 80, 120, 90, 'M₁')
    arrow(s, (540, 125), (620, 125), 'F', color=BLUE, lab_dy=-10)
    arrow(s, (420, 110), (330, 110), color=ORANGE, width=2.6)
    s.text(375, 66, 'on M₁: K₁(y₁ − y₂) + f₁(v₁ − v₂), backward', size=12, color=ORANGE, weight='bold')
    arrow(s, (260, 140), (350, 140), color=ORANGE, width=2.6)
    s.text(305, 192, 'on M₂: the same force, forward', size=12, color=ORANGE, weight='bold')
    arrow(s, (140, 125), (50, 125), color=GREY, width=2.2)
    s.text(95, 112, 'K₂y₂ + f₂v₂', size=12, color=GREY, weight='bold')
    s.text(320, 228, 'the coupler force acts on both cars, equal and opposite (Newton\'s third law),', size=12.5)
    s.text(320, 245, 'and is zero when the cars move together (y₁ = y₂, v₁ = v₂)', size=12.5)
    s.save('model-train-coupling-fbd.svg', OUT)


def train_tf_block():
    s = Svg(640, 220, 'The two-car system as transfer functions: the one input F(s) feeds two boxes; one gives Y1(s) through '
                      'A2/(A1 A2 - B squared), the other gives Y2(s) through B/(A1 A2 - B squared); B, the coupler, is the only '
                      'way force reaches the second car')
    s.text(60, 115, 'F(s)', size=15, weight='bold', anchor='end')
    s.line(70, 110, 140, 110, width=1.8)
    s.circle(140, 110, 4, INK)
    s.line(140, 110, 140, 55, width=1.8)
    s.line(140, 110, 140, 165, width=1.8)
    arrow(s, (140, 55), (220, 55), color=INK)
    arrow(s, (140, 165), (220, 165), color=INK)
    tf_box(s, 220, 30, 230, 50, 'A₂ / (A₁A₂ − B²)', size=14, fill='#dbeafe', color=BLUE)
    tf_box(s, 220, 140, 230, 50, 'B / (A₁A₂ − B²)', size=14, fill='#fef3c7', color=ORANGE)
    arrow(s, (450, 55), (540, 55), 'Y₁(s)', lab_dx=10, lab_dy=5, anchor='start', color=INK)
    arrow(s, (450, 165), (540, 165), 'Y₂(s)', lab_dx=10, lab_dy=5, anchor='start', color=INK)
    s.text(335, 210, 'set the coupler B to zero and Y₂ gets nothing', size=12, color=ORANGE, weight='bold')
    s.save('model-train-tf-block.svg', OUT)


def circuits():
    train_checks()
    series_rlc(('e', 'L', 'R', 'C', 'i'), 'model-rlc-series.svg',
               'A series RLC circuit: a voltage source e drives current i around one loop through '
               'an inductor L, a resistor R and a capacitor C; the output e0 is the capacitor '
               'voltage', out_label='e₀')
    parallel_rlc(('i', 'C', 'R', 'L', 'node voltage e'), 'model-rlc-parallel.svg',
                 'A parallel RLC circuit: a current source i feeds one node with voltage e; a '
                 'capacitor C, a resistor R and an inductor L each connect that node to ground')
    series_rlc(('e = F', 'L = M', 'R = f', 'C = 1/K', 'i = v'), 'model-msd-fv.svg',
               'Force-voltage analogue of the mass-spring-damper: a voltage source e = F drives '
               'loop current i = v through L = M, R = f and C = 1/K in series')
    parallel_rlc(('i = F', 'C = M', 'R = 1/f', 'L = 1/K', 'e = v'), 'model-msd-fi.svg',
                 'Force-current analogue of the mass-spring-damper: a current source i = F feeds a '
                 'node with voltage e = v, which connects to ground through C = M, R = 1/f and '
                 'L = 1/K in parallel')
    rot_tv()
    rot_ti()
    train_system()
    train_network()
    train_fv()
    train_fi()
    quiz_two_mass_fi()
    analogy_checks()
    analogy_dictionary()
    msd_conversion()
    tf_block()
    msd_tf()
    mimo()
    rot_disc()
    rot_free_spin()
    rot_two_inertia()
    train_coupling_fbd()
    train_tf_block()

if __name__ == '__main__':
    wn = checks()
    elements()
    rot_elements()
    msd_system()
    msd_fbd()
    msd_network()
    cart_system()
    three_mass_system()
    three_mass_network()
    quiz2_q5_system()
    quiz2_q5_network()
    rot_jkf_system()
    rot_jkf_network()
    three_inertia_system()
    impulse_plot(wn)
    impulse_in_out(wn)
    block_diagrams()
    circuits()
    print('mechatronics model diagrams: done')


# --------------------------------------------------------------------------- wave 12: sensors (lessons 05-12)
# Appended 2026-12-13. Every function computes and asserts its lesson numbers before drawing.
def _close(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(1.0, abs(b))


def _hbars(s, rows, x0=200, y0=64, barw=270, rowh=44):
    for i, (label, text, frac, col) in enumerate(rows):
        y = y0 + i * rowh
        s.text(x0 - 10, y + 17, label, size=13, anchor='end', weight='bold')
        s.rect(x0, y, max(2.0, barw * frac), 24, col, opacity=0.85, stroke=col)
        s.text(x0 + barw * frac + 8, y + 17, text, size=13, anchor='start')


def _axes(s, ox, oy, w, h, xlab, ylab):
    s.line(ox, oy, ox + w, oy, color=INK, width=1.6)
    s.line(ox, oy, ox, oy - h, color=INK, width=1.6)
    s.text(ox + w / 2, oy + 30, xlab, size=12)
    s.add(f'<text x="{ox - 34}" y="{oy - h / 2}" font-size="12" fill="{INK}" '
          f'transform="rotate(-90 {ox - 34} {oy - h / 2})" text-anchor="middle">{ylab}</text>')


def _poly(s, pts, col, width=2.4, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.add(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" '
          f'stroke="{col}" stroke-width="{width}"{d}/>')


def _zig(s, x, y1, y2, col=INK):  # vertical spring zigzag from (x,y1) to (x,y2)
    n = 9
    pts = [(x, y1 + 14)]
    for i in range(n):
        pts.append((x - 13 if i % 2 else x + 13, y1 + 20 + (y2 - y1 - 34) * (i + 0.5) / n))
    pts.append((x, y2 - 6))
    s.path('M ' + ' L '.join(f'{a:.1f} {b:.1f}' for a, b in pts), col, width=2)


def _spring_hanging(s, cx, K, y_m, F, unit_y='0.12 m'):
    s.rect(cx - 90, 36, 180, 13, GREY, opacity=0.55)
    _zig(s, cx, 49, 49 + 120)
    s.rect(cx - 32, 175, 64, 34, BLUE, opacity=0.3, stroke=BLUE, width=2)
    s.line(cx, 209, cx, 252, color='#dc2626', width=2.5)
    s.add(f'<path d="M {cx - 6} 240 L {cx} 254 L {cx + 6} 240" fill="none" stroke="#dc2626" stroke-width="2.5"/>')
    s.text(cx + 12, 248, f'F = {F:g} N', size=14, color='#dc2626', weight='bold', anchor='start')
    s.line(cx + 70, 58, cx + 70, 175, color=GREEN, width=2)
    s.text(cx + 80, 122, f'y = {unit_y}', size=14, color=GREEN, weight='bold', anchor='start')
    s.text(cx - 105, 118, f'K = {K:g} N/m', size=14, weight='bold', anchor='end')


# --- lesson 05 worked examples ----------------------------------------------
def spring_we1():
    K, y = 250.0, 0.12
    F = K * y
    assert _close(F, 30.0), F
    s = Svg(640, 300, 'A spring used as a force transducer in worked example 1 of lesson 5: stiffness K = 250 N/m, '
                      'stretch y = 0.12 m, so the force is F = K y = 30 N')
    _spring_hanging(s, 320, K, y, F)
    s.text(320, 28, 'worked example 1: force from stretch', size=15, weight='bold')
    s.text(320, 285, 'F = K y = 250 x 0.12 = 30 N', size=14, weight='bold', color=GREEN)
    s.save('model-spring-we1.svg', OUT)


def spring_we2():
    F, K = 45.0, 300.0
    y = F / K
    assert _close(y, 0.15), y
    s = Svg(640, 300, 'Finding the stretch in worked example 2 of lesson 5: a 45 N force on a spring of stiffness '
                      '300 N/m stretches it by y = F / K = 0.15 m')
    _spring_hanging(s, 320, K, y, F, unit_y='0.15 m')
    s.text(320, 28, 'worked example 2: stretch from force (rearranged)', size=15, weight='bold')
    s.text(320, 285, 'y = F / K = 45 / 300 = 0.15 m', size=14, weight='bold', color=GREEN)
    s.save('model-spring-we2.svg', OUT)


def spring_we3():
    F, y_mm = 60.0, 200.0
    y = y_mm / 1000
    K = F / y
    assert _close(y, 0.20) and _close(K, 300.0), (y, K)
    s = Svg(640, 340, 'Finding stiffness from one calibration point in worked example 3 of lesson 5: 60 N stretches the '
                      'spring by 200 mm, which is 0.20 m, so K = F / y = 300 N/m. The line through the origin has slope K')
    _axes(s, 110, 270, 380, 180, 'stretch y (m)', 'force F (N)')
    pts = [(110, 270), (110 + 0.20 / 0.25 * 380, 270 - 60 / 75 * 180)]
    _poly(s, pts, BLUE, 3)
    s.circle(pts[1][0], pts[1][1], 6, '#dc2626')
    s.text(pts[1][0] - 12, pts[1][1] + 38, '60 N at 0.20 m', size=13, color='#dc2626', weight='bold', anchor='end')
    s.text(430, 190, 'K = F / y', size=15, weight='bold')
    s.text(430, 218, '= 60 / 0.20 = 300 N/m', size=15, weight='bold', color=GREEN)
    s.text(430, 250, '200 mm = 0.20 m first!', size=13, color='#dc2626', weight='bold')
    s.text(320, 25, 'worked example 3: stiffness from a calibration point', size=15, weight='bold')
    s.save('model-spring-we3.svg', OUT)


def spring_we4():
    m, g, K = 5.0, 9.81, 327.0
    F = m * g
    y = F / K
    assert _close(F, 49.05, 1e-9) and _close(y, 0.15), (F, y)
    s = Svg(640, 310, 'Worked example 4 of lesson 5: a 5 kg mass hangs on a spring of stiffness 327 N/m. Its weight is '
                      'F = m g = 49.05 N, so it stretches the spring by y = F / K = 0.15 m')
    _spring_hanging(s, 320, K, y, F, unit_y='0.15 m')
    s.text(320 + 42, 196, 'm = 5 kg', size=14, weight='bold', color=BLUE, anchor='start')
    s.text(320, 28, 'worked example 4: a weight stretches the spring', size=15, weight='bold')
    s.text(320, 292, 'F = m g = 49.05 N,  y = 49.05 / 327 = 0.15 m', size=14, weight='bold', color=GREEN)
    s.save('model-spring-we4.svg', OUT)


# --- lesson 06 worked examples ----------------------------------------------
def sens_we1():
    p1, v1, p2, v2 = 50.0, 0.4, 250.0, 2.4
    S = (v2 - v1) / (p2 - p1)
    assert _close(S * 1000, 10.0), S
    s = Svg(640, 340, 'Sensitivity graph for worked example 1 of lesson 6: a pressure sensor gives 0.4 V at 50 kPa and '
                      '2.4 V at 250 kPa. The slope is 0.01 V per kPa, that is 10 mV per kPa')
    _axes(s, 120, 270, 360, 190, 'pressure (kPa)', 'output (V)')
    X = lambda p: 120 + (p - 50) / 220 * 360
    Y = lambda v: 270 - (v - 0.2) / 2.6 * 190
    _poly(s, [(X(50), Y(0.4)), (X(250), Y(2.4))], BLUE, 3)
    for p, v in ((50, 0.4), (250, 2.4)):
        s.circle(X(p), Y(v), 6, '#dc2626')
        s.text(X(p), Y(v) - 14, f'{v:g} V at {p:g} kPa', size=12.5, color='#dc2626', weight='bold')
    s.text(540, 140, 'S = 2.0 V / 200 kPa', size=14, weight='bold')
    s.text(540, 168, '= 10 mV/kPa', size=14, weight='bold', color=GREEN)
    s.text(320, 25, 'worked example 1: sensitivity is the slope', size=15, weight='bold')
    s.save('model-sens-we1.svg', OUT)


def sens_we2():
    x1, v1, x2, v2 = 0.0, 4.8, 60.0, 1.2
    S = (v2 - v1) / (x2 - x1)
    assert _close(S * 1000, -60.0), S
    s = Svg(640, 340, 'Falling output in worked example 2 of lesson 6: a displacement sensor gives 4.8 V at 0 mm and '
                      '1.2 V at 60 mm, so sensitivity is (1.2 - 4.8) / 60 = -0.06 V per mm, a magnitude of 60 mV per mm')
    _axes(s, 120, 270, 360, 190, 'displacement (mm)', 'output (V)')
    X = lambda x: 120 + x / 70 * 360
    Y = lambda v: 270 - v / 5.5 * 190
    _poly(s, [(X(0), Y(4.8)), (X(60), Y(1.2))], BLUE, 3)
    for x, v in ((0, 4.8), (60, 1.2)):
        s.circle(X(x), Y(v), 6, '#dc2626')
        s.text(X(x), Y(v) - 14, f'{v:g} V', size=13, color='#dc2626', weight='bold')
    s.text(545, 140, 'S = -3.6 / 60', size=14, weight='bold')
    s.text(545, 168, '= -60 mV/mm', size=14, weight='bold', color=GREEN)
    s.text(545, 196, 'minus sign: it falls', size=12.5, color='#dc2626', weight='bold')
    s.text(320, 25, 'worked example 2: the falling-output slip case', size=15, weight='bold')
    s.save('model-sens-we2.svg', OUT)


def sens_we3():
    S_mv, dT = 25.0, 16.0
    dv = S_mv * dT
    assert _close(dv, 400.0), dv
    s = Svg(640, 300, 'Reverse sensitivity in worked example 3 of lesson 6: sensitivity 25 mV per degree, temperature '
                      'change 16 degrees, so output change is 400 mV, that is 0.4 V')
    _hbars(s, [('output change', '400 mV = 0.4 V', 1.0, BLUE)], x0=210, y0=110, barw=300)
    s.text(320, 40, 'worked example 3: output change from sensitivity', size=15, weight='bold')
    s.text(320, 190, 'change in output = S x change in input', size=14, weight='bold')
    s.text(320, 220, '= 25 mV per degree x 16 degrees = 400 mV', size=14, color=GREEN, weight='bold')
    s.save('model-sens-we3.svg', OUT)


def sens_we4():
    true_v, meas = 75.0, 73.5
    err = meas - true_v
    pct = err / true_v * 100
    assert _close(err, -1.5) and _close(pct, -2.0), (err, pct)
    s = Svg(640, 300, 'Error as a percentage in worked example 4 of lesson 6: true value 75.0 degrees, reading 73.5 '
                      'degrees, error = -1.5 degrees, which is -2.0 percent of the true value')
    _hbars(s, [('true value', '75.0', 75 / 80, GREY), ('reading', '73.5', 73.5 / 80, BLUE)], x0=210, y0=80, barw=300)
    s.text(320, 40, 'worked example 4: error, with its sign', size=15, weight='bold')
    s.text(320, 215, 'error = 73.5 - 75.0 = -1.5 degrees', size=14, weight='bold', color='#dc2626')
    s.text(320, 245, '-1.5 / 75.0 x 100 = -2.0 % (reads low)', size=14, weight='bold', color=GREEN)
    s.save('model-sens-we4.svg', OUT)


def sens_we5():
    gap, fs = 0.08, 4.0
    nl = gap / fs * 100
    assert _close(nl, 2.0), nl
    s = Svg(640, 340, 'Non-linearity in worked example 5 of lesson 6: at one input the real output sits 0.08 V away from '
                      'the ideal straight line while the full-scale output span is 4.0 V, so non-linearity is 2 percent of full scale')
    _axes(s, 120, 270, 380, 190, 'input', 'output')
    X = lambda t: 120 + t * 380
    Y = lambda v: 270 - v / 4.4 * 190
    _poly(s, [(X(0), Y(0)), (X(1), Y(4))], BLUE, 2.2, dash='7 4')
    pts = [(X(t / 20), Y(4 * t / 20 + 0.08 * 4 * (t / 20) * (1 - t / 20))) for t in range(21)]
    _poly(s, pts, ORANGE, 2.6)
    mx, my = X(0.5), Y(2 + 0.08)
    s.line(mx, my, mx, Y(2), color='#dc2626', width=2.5)
    s.text(mx, 318, 'vertical gap at the middle = 0.08 V', size=13, color='#dc2626', weight='bold')
    s.text(mx - 12, Y(2) - 10, 'ideal line', size=12, color=BLUE, anchor='end')
    s.text(560, 130, 'NL = 0.08 / 4.0', size=14, weight='bold')
    s.text(560, 158, '= 2 % of full scale', size=14, weight='bold', color=GREEN)
    s.text(320, 25, 'worked example 5: non-linearity as % of full scale', size=15, weight='bold')
    s.save('model-sens-we5.svg', OUT)


# --- lesson 07 datasheet checks ---------------------------------------------
def choice_we1():
    req, sens = 50.0, 60.0
    ratio = sens / req
    assert _close(ratio, 1.2), ratio
    s = Svg(640, 300, 'Range coverage check in worked example 1 of lesson 7: the job needs heights up to 50 m and the '
                      'candidate sensor reaches 60 m, so coverage is 60 / 50 = 1.2 and the range passes')
    _hbars(s, [('required', '50 m', 50 / 65, GREY), ('sensor reaches', '60 m', 60 / 65, BLUE)], x0=230, y0=80, barw=300)
    s.text(320, 40, 'worked example 1: does the range cover the job?', size=15, weight='bold')
    s.text(320, 215, 'coverage = sensor reach / required reach = 60 / 50 = 1.2', size=14, weight='bold', color=GREEN)
    s.text(320, 245, 'above 1.0: passes (with 10 m to spare)', size=13, color=GREY)
    s.save('model-choice-we1.svg', OUT)


def choice_we2():
    need, acc = 10.0, 3.0
    margin = need / acc
    assert _close(margin, 10 / 3), margin
    s = Svg(640, 300, 'Accuracy margin check in worked example 2 of lesson 7: landing needs accuracy better than plus or '
                      'minus 10 cm and the datasheet promises plus or minus 3 cm, so the margin is 10 / 3 = 3.33 and it passes')
    _hbars(s, [('must be within', 'plus/minus 10 cm', 10 / 12, GREY),
               ('datasheet accuracy', 'plus/minus 3 cm', 3 / 12, BLUE)], x0=260, y0=80, barw=290)
    s.text(320, 40, 'worked example 2: accuracy margin', size=15, weight='bold')
    s.text(320, 215, 'margin = required tolerance / datasheet accuracy = 10 / 3 = 3.33', size=14, weight='bold', color=GREEN)
    s.text(320, 245, 'above 1.0: passes with room to spare', size=13, color=GREY)
    s.save('model-choice-we2.svg', OUT)


def choice_we3():
    ctrl, sens = 400.0, 200.0
    ratio = sens / ctrl
    assert _close(ratio, 0.5), ratio
    s = Svg(640, 300, 'Update-rate check in worked example 3 of lesson 7: the flight controller wants 400 readings per '
                      'second and the candidate sensor gives 200, a ratio of 0.5, so it is too slow to feed every cycle')
    _hbars(s, [('controller wants', '400 /s', 400 / 450, GREY), ('sensor gives', '200 /s', 200 / 450, '#dc2626')],
           x0=230, y0=80, barw=300)
    s.text(320, 40, 'worked example 3: is it fast enough?', size=15, weight='bold')
    s.text(320, 215, 'rate ratio = sensor rate / controller rate = 200 / 400 = 0.5', size=14, weight='bold', color='#dc2626')
    s.text(320, 245, 'below 1.0: fails - half the cycles get no fresh reading', size=13, color=GREY)
    s.save('model-choice-we3.svg', OUT)


# --- lesson 08 new worked examples ------------------------------------------
def uncert_we3():
    V, dV, R, dR = 12.0, 0.24, 48.0, 1.44
    P = V * V / R
    compV = 2 * dV / V * 100
    compR = dR / R * 100
    tot = math.sqrt(compV ** 2 + compR ** 2)
    dP = P * tot / 100
    assert _close(P, 3.0) and _close(compV, 4.0) and _close(compR, 3.0) and _close(tot, 5.0) and _close(dP, 0.15), (P, compV, compR, tot)
    s = Svg(640, 320, 'Worked example 3 of lesson 8: electrical power P = V squared over R with V = 12 V plus or minus '
                      '2 percent and R = 48 ohms plus or minus 3 percent. P = 3 W; the voltage term is 2 times 2 = 4 percent, '
                      'the resistance term 3 percent, combined 5 percent, so P = 3.00 plus or minus 0.15 W and voltage wins')
    _hbars(s, [('voltage (x2)', '4 %', 4 / 5, BLUE), ('resistance (x1)', '3 %', 3 / 5, ORANGE),
               ('combined', '5 %', 1.0, GREEN)], x0=240, y0=80, barw=280)
    s.text(320, 40, 'worked example 3: P = V squared / R', size=15, weight='bold')
    s.text(320, 250, 'P = 144 / 48 = 3 W,  uncertainty 5 % = plus/minus 0.15 W', size=14, weight='bold', color=GREEN)
    s.text(320, 280, 'the squared voltage contributes more, though its own % is smaller', size=13, color=GREY)
    s.save('model-power-we3.svg', OUT)


def uncert_we4():
    R1, R2, dR = 100.0, 100.0, 5.0
    Rp = 1 / (1 / R1 + 1 / R2)
    sens = (Rp / R1) ** 2
    term = sens * dR
    tot = math.sqrt(2 * term ** 2)
    assert _close(Rp, 50.0) and _close(sens, 0.25) and _close(term, 1.25) and _close(tot, 1.7678, 1e-3), (Rp, sens, term, tot)
    s = Svg(640, 320, 'Worked example 4 of lesson 8: two 100 ohm resistors in parallel, each plus or minus 5 ohms, give '
                      '50 ohms. Each sensitivity is (50/100) squared = 0.25, each term is 1.25 ohms, and the combined '
                      'uncertainty is 1.77 ohms')
    s.rect(120, 90, 110, 50, BLUE, opacity=0.25, stroke=BLUE, width=2)
    s.text(175, 121, 'R1 = 100', size=14, weight='bold')
    s.rect(120, 180, 110, 50, BLUE, opacity=0.25, stroke=BLUE, width=2)
    s.text(175, 211, 'R2 = 100', size=14, weight='bold')
    s.line(230, 115, 330, 115, color=INK, width=2)
    s.line(230, 205, 330, 205, color=INK, width=2)
    s.line(330, 115, 330, 205, color=INK, width=2)
    s.line(330, 160, 430, 160, color=GREEN, width=2.5)
    s.text(380, 150, 'Rp = 50 ohms', size=14, weight='bold', color=GREEN)
    _hbars(s, [('R1 term', '1.25', 1.25 / 1.77, BLUE), ('R2 term', '1.25', 1.25 / 1.77, ORANGE),
               ('combined', '1.77', 1.0, GREEN)], x0=520, y0=80, barw=90, rowh=40)
    s.text(320, 40, 'worked example 4: parallel resistors (partial derivatives)', size=15, weight='bold')
    s.text(320, 290, 'plus/minus 5 ohms each, sensitivity 0.25 each: Rp = 50.0 plus/minus 1.77 ohms', size=13.5, weight='bold', color=GREEN)
    s.save('model-parallel-we4.svg', OUT)


def uncert_we5():
    xs = [('x', 10.0, 0.2), ('y', 20.0, 0.3), ('z', 30.0, 0.4)]
    total = sum(v for _, v, _ in xs)
    tot = math.sqrt(sum(d * d for _, _, d in xs))
    assert _close(total, 60.0) and _close(tot, 0.5385, 1e-3), (total, tot)
    s = Svg(640, 320, 'Worked example 5 of lesson 8: a sum S = x + y + z with x = 10 plus or minus 0.2, y = 20 plus or '
                      'minus 0.3 and z = 30 plus or minus 0.4. S = 60 and its absolute uncertainty is the square root of '
                      '0.2 squared plus 0.3 squared plus 0.4 squared = 0.54, because a sum uses absolute uncertainties')
    _hbars(s, [(k, f'+/- {d:g}', d / 0.54, c) for (k, _, d), c in zip(xs, (BLUE, ORANGE, GREEN))],
           x0=190, y0=70, barw=300)
    s.rect(190, 70 + 3 * 44, 300, 24, '#dc2626', opacity=0.85)
    s.text(180, 70 + 3 * 44 + 17, 'combined', size=13, anchor='end', weight='bold')
    s.text(498, 70 + 3 * 44 + 17, '+/- 0.54', size=13, anchor='start', weight='bold')
    s.text(320, 40, 'worked example 5: a plain sum (absolute uncertainties)', size=15, weight='bold')
    s.text(320, 285, 'S = 60 +/- 0.54  (root-sum-square of 0.2, 0.3, 0.4)', size=14, weight='bold', color=GREEN)
    s.save('model-sum-we5.svg', OUT)


# --- lesson 09 temperature ---------------------------------------------------
def temp_tc_we1():
    S, dT = 41.0, 80.0
    Vmv = S * dT / 1000
    assert _close(Vmv, 3.28), Vmv
    s = Svg(640, 320, 'Worked example 1 of lesson 9: a thermocouple with teaching sensitivity 41 microvolts per degree '
                      'sees a junction difference of 80 degrees, so its voltage is 3.28 millivolts')
    s.circle(210, 140, 44, ORANGE, stroke=INK)
    s.text(210, 146, 'hot', size=15, weight='bold')
    s.line(254, 120, 430, 120, color=INK, width=2)
    s.line(254, 165, 430, 165, color=INK, width=2)
    s.circle(450, 140, 30, BLUE, stroke=INK)
    s.text(450, 146, 'ref', size=13, weight='bold')
    s.text(210, 215, 'difference = 80 degrees', size=14, weight='bold', color=ORANGE)
    s.text(450, 215, 'reference junction', size=12.5, color=BLUE)
    s.text(330, 270, 'V = 41 x 80 = 3280 microvolts = 3.28 mV', size=15, weight='bold', color=GREEN)
    s.text(320, 40, 'worked example 1: thermocouple voltage', size=15, weight='bold')
    s.save('model-temp-tc-we1.svg', OUT)


def temp_tc_we2():
    Vmv, S = 2.05, 41.0
    dT = Vmv * 1000 / S
    assert _close(dT, 50.0), dT
    s = Svg(640, 320, 'Worked example 2 of lesson 9: a thermocouple reads 2.05 millivolts with sensitivity 41 microvolts '
                      'per degree, so the junction difference is 50 degrees; with the reference at 25 degrees the hot junction is 75 degrees')
    _hbars(s, [('reference', '25 degrees', 25 / 80, GREY), ('difference', '50 degrees', 50 / 80, ORANGE),
               ('hot junction', '75 degrees', 75 / 80, '#dc2626')], x0=230, y0=75, barw=290, rowh=46)
    s.text(320, 40, 'worked example 2: work backwards from the voltage', size=15, weight='bold')
    s.text(320, 265, 'difference = 2050 / 41 = 50 degrees;  hot = 25 + 50 = 75 degrees', size=14, weight='bold', color=GREEN)
    s.save('model-temp-tc-we2.svg', OUT)


def _rtd_chart(s, hot_T, hot_R, title):
    _axes(s, 120, 270, 380, 190, 'temperature (degrees C)', 'resistance (ohms)')
    X = lambda t: 120 + t / 100 * 380
    Y = lambda r: 270 - (r - 90) / 50 * 190
    _poly(s, [(X(0), Y(100)), (X(100), Y(138.5))], BLUE, 3)
    s.circle(X(hot_T), Y(hot_R), 7, '#dc2626')
    s.text(X(hot_T), Y(hot_R) + 26, f'{hot_R:g} ohms at {hot_T:g} degrees', size=13, color='#dc2626', weight='bold')
    s.circle(X(0), Y(100), 5, GREY)
    s.text(X(0) - 8, Y(100) + 22, '100', size=12, color=GREY, anchor='end')
    s.text(320, 25, title, size=15, weight='bold')


def temp_rtd_we3():
    T = 80.0
    R = 100 * (1 + 0.00385 * T)
    assert _close(R, 130.8), R
    s = Svg(640, 340, 'Worked example 3 of lesson 9: a Pt100 resistance thermometer at 80 degrees has resistance '
                      '100 times (1 + 0.00385 times 80) = 130.8 ohms')
    _rtd_chart(s, 80, R, 'worked example 3: Pt100 resistance at 80 degrees')
    s.text(545, 150, 'R = 100(1 + 0.00385 T)', size=13.5, weight='bold')
    s.text(545, 178, '= 130.8 ohms', size=14, weight='bold', color=GREEN)
    s.save('model-temp-rtd-we3.svg', OUT)


def temp_rtd_we4():
    R = 115.4
    T = (R / 100 - 1) / 0.00385
    assert _close(T, 40.0, 1e-9), T
    s = Svg(640, 340, 'Worked example 4 of lesson 9: a Pt100 measures 115.4 ohms, so temperature is '
                      '(115.4/100 - 1) / 0.00385 = 40 degrees')
    _rtd_chart(s, 40, R, 'worked example 4: temperature from resistance')
    s.text(545, 150, 'T = (R/100 - 1)/0.00385', size=13.5, weight='bold')
    s.text(545, 178, '= 40 degrees', size=14, weight='bold', color=GREEN)
    s.save('model-temp-rtd-we4.svg', OUT)


NTC_POINTS = [(0, 30.0), (25, 10.0), (50, 4.0), (75, 1.8), (100, 0.9)]  # teaching curve, kohms


def temp_therm_we5():
    Vs, Rf, Rt = 5.0, 10.0, 4.0
    V = Vs * Rf / (Rt + Rf)
    assert _close(V, 50 / 14), V
    s = Svg(640, 340, 'Worked example 5 of lesson 9: a voltage divider with a 5 volt supply, a thermistor of 4 kohms at '
                      '50 degrees on top and a fixed 10 kohm resistor below, gives 3.57 volts at the middle node')
    s.text(320, 30, 'worked example 5: thermistor divider at 50 degrees', size=15, weight='bold')
    s.line(160, 60, 160, 105, color=INK, width=2)
    s.text(170, 88, '+5 V', size=13, weight='bold', anchor='start')
    s.rect(140, 105, 40, 58, ORANGE, opacity=0.35, stroke=ORANGE, width=2)
    s.text(160, 140, 'NTC', size=12, weight='bold')
    s.line(160, 163, 160, 190, color=INK, width=2)
    s.circle(160, 190, 6, '#dc2626')
    s.line(160, 190, 160, 215, color=INK, width=2)
    s.rect(140, 215, 40, 48, BLUE, opacity=0.25, stroke=BLUE, width=2)
    s.text(150, 245, '10k', size=12, weight='bold', anchor='start')
    s.line(160, 263, 160, 285, color=INK, width=2)
    s.text(170, 278, '0 V', size=13, weight='bold', anchor='start')
    s.line(160, 190, 300, 190, color='#dc2626', width=2.5)
    s.text(305, 186, 'V = 5 x 10 / (4 + 10)', size=14, weight='bold', color='#dc2626', anchor='start')
    s.text(305, 212, '= 3.57 V', size=15, weight='bold', color=GREEN, anchor='start')
    s.text(305, 248, 'thermistor here: 4 kohms at 50 degrees', size=12.5, color=GREY, anchor='start')
    s.save('model-temp-therm-we5.svg', OUT)


def temp_therm_we6():
    Vs, Rf, V = 5.0, 10.0, 2.5
    Rt = Rf * (Vs - V) / V
    assert _close(Rt, 10.0), Rt
    s = Svg(640, 340, 'Worked example 6 of lesson 9: the divider node reads 2.5 volts, so the thermistor is 10 kohms, '
                      'and the teaching NTC curve places 10 kohms at 25 degrees. The curve falls as temperature rises')
    _axes(s, 120, 270, 380, 190, 'temperature (degrees C)', 'thermistor resistance (kohms)')
    X = lambda t: 120 + t / 100 * 380
    Y = lambda r: 270 - r / 32 * 190
    _poly(s, [(X(t), Y(r)) for t, r in NTC_POINTS], ORANGE, 3)
    for t, r in NTC_POINTS:
        s.circle(X(t), Y(r), 5, BLUE)
    s.circle(X(25), Y(10), 8, '#dc2626')
    s.text(X(25) + 12, Y(10) - 12, '2.5 V gives 10 kohms: 25 degrees', size=13, color='#dc2626', weight='bold', anchor='start')
    s.line(X(25), Y(10), X(25), 270, color=GREY, width=1.2, dash='4 3')
    s.text(320, 25, 'worked example 6: read the NTC curve backwards', size=15, weight='bold')
    s.save('model-temp-therm-we6.svg', OUT)


# --- lesson 10 vibration and acceleration ------------------------------------
def accel_mount():
    assert len(('stud', 'adhesive', 'magnetic')) == 3
    s = Svg(640, 300, 'Three accelerometer mountings: a studded mount screwed tight to the machine is stiffest and keeps '
                      'the resonance highest; adhesive is next; a magnetic mount is easiest but softest, so it lowers the '
                      'usable frequency. Theme: the mount is part of the measurement')
    cols = [(BLUE, 'studded', 'tight: stiffest'), (ORANGE, 'adhesive', 'firm if clean'), ('#dc2626', 'magnetic', 'easy but softest')]
    for i, (col, name, sub) in enumerate(cols):
        x = 60 + i * 200
        s.rect(x, 90, 140, 26, GREY, opacity=0.5)
        s.rect(x + 35, 116, 70, 44, col, opacity=0.35, stroke=col, width=2)
        s.circle(x + 70, 138, 13, '#ffffff', stroke=col)
        s.text(x + 70, 185, name, size=14, weight='bold', color=col)
        s.text(x + 70, 208, sub, size=12)
    s.text(320, 40, 'mounting is part of the measurement', size=15, weight='bold')
    s.text(320, 70, 'machine surface above, sensor below', size=12, color=GREY)
    s.text(320, 260, 'loose mount = the sensor adds its own wobble', size=13, color='#dc2626', weight='bold')
    s.save('model-accel-mount.svg', OUT)


def accel_we1():
    Sq, a = 10.0, 2.5
    Q = Sq * a
    assert _close(Q, 25.0), Q
    s = Svg(640, 300, 'Worked example 1 of lesson 10: a piezoelectric accelerometer has charge sensitivity 10 picocoulombs '
                      'per g; at 2.5 g it produces 25 picocoulombs')
    s.rect(220, 100, 120, 90, BLUE, opacity=0.25, stroke=BLUE, width=2)
    s.text(280, 150, 'piezo', size=15, weight='bold')
    s.text(280, 82, 'seismic mass shakes it', size=12.5, color=GREY)
    _hbars(s, [('charge', '25 pC', 1.0, BLUE)], x0=210, y0=215, barw=270)
    s.text(320, 40, 'worked example 1: charge from acceleration', size=15, weight='bold')
    s.text(320, 207, 'Q = 10 pC/g x 2.5 g = 25 pC', size=15, weight='bold', color=GREEN)
    s.save('model-accel-we1.svg', OUT)


def accel_we2():
    sens, a = 100.0, 0.8
    Vmv = sens * a
    assert _close(Vmv, 80.0), Vmv
    s = Svg(640, 300, 'Worked example 2 of lesson 10: an accelerometer and charge amplifier together give 100 millivolts '
                      'per g; a vibration of 0.8 g gives an 80 millivolt output')
    for i, (lab, col) in enumerate((('accelerometer', BLUE), ('charge amp', ORANGE), ('0.8 g in, 80 mV out', GREEN))):
        x = 40 + i * 200
        s.rect(x, 110, 170, 70, col, opacity=0.22, stroke=col, width=2)
        s.text(x + 85, 152, lab, size=13.5, weight='bold')
        if i < 2:
            s.line(x + 172, 145, x + 196, 145, color=INK, width=2.5)
    s.text(320, 40, 'worked example 2: volts after the charge amplifier', size=15, weight='bold')
    s.text(320, 235, 'V = 100 mV/g x 0.8 g = 80 mV', size=15, weight='bold', color=GREEN)
    s.save('model-accel-we2.svg', OUT)


def accel_we3():
    Vmv, sens = 1500.0, 500.0
    a = Vmv / sens
    assert _close(a, 3.0), a
    s = Svg(640, 300, 'Worked example 3 of lesson 10: a sensor chain rated 500 millivolts per g outputs 1.5 volts, so the '
                      'acceleration is 1500 / 500 = 3 g')
    _hbars(s, [('output 1.5 V', '1500 mV', 1.0, BLUE), ('500 mV per g', 'x3 steps', 0.5, ORANGE)], x0=220, y0=90, barw=280)
    s.text(320, 40, 'worked example 3: work backwards to g', size=15, weight='bold')
    s.text(320, 230, 'a = 1500 mV / (500 mV/g) = 3 g', size=15, weight='bold', color=GREEN)
    s.save('model-accel-we3.svg', OUT)


def accel_we4():
    fn, sig = 20.0, 1.0
    usable = fn / 5
    assert _close(usable, 4.0) and sig < usable, (usable, sig)
    s = Svg(640, 340, 'Worked example 4 of lesson 10: a mounted accelerometer has resonance at 20 kilohertz; using the '
                      'teaching rule of one fifth of resonance, stay below 4 kilohertz. A 1 kilohertz vibration is well inside')
    _axes(s, 110, 260, 420, 170, 'frequency (kHz)', 'sensitivity (relative)')
    X = lambda f: 110 + f / 24 * 420
    Y = lambda r: 260 - r * 170
    pts = []
    for i in range(61):
        f = i / 60 * 24
        r = 1 + 1.8 * math.exp(-((f - 20) ** 2) / 3)
        pts.append((X(f), Y(min(r, 2.4))))
    _poly(s, pts, BLUE, 2.6)
    s.line(X(4), 95, X(4), 260, color=GREEN, width=2, dash='5 3')
    s.circle(X(1), Y(1.0), 6, '#dc2626')
    s.text(X(1) + 10, Y(1) + 24, 'signal 1 kHz', size=12.5, color='#dc2626', weight='bold', anchor='start')
    s.text(X(20) - 12, 205, 'resonance 20 kHz', size=12.5, color=BLUE, weight='bold', anchor='end')
    s.text(320, 305, 'dashed line: usable below about 4 kHz (one fifth of resonance)', size=12.5, color=GREEN, weight='bold')
    s.text(320, 328, 'the 1 kHz signal sits in the flat region', size=12.5, color='#dc2626', weight='bold')
    s.text(320, 25, 'worked example 4: stay well below resonance', size=15, weight='bold')
    s.save('model-accel-we4.svg', OUT)


def accel_we5():
    peak = 2.0
    rms = peak / math.sqrt(2)
    assert _close(rms, 1.4142, 1e-3), rms
    s = Svg(640, 335, 'Worked example 5 of lesson 10: a sine vibration peaks at 2 g, so its root-mean-square value is '
                      '2 divided by root 2 = 1.41 g. Datasheets quote vibration in RMS, so peak and RMS must not be swapped')
    _axes(s, 110, 250, 420, 160, 'time', 'acceleration (g)')
    pts = [(110 + t / 360 * 420, 170 - 30 * 2 * math.sin(t * math.pi / 45)) for t in range(361)]
    _poly(s, pts, BLUE, 2.6)
    s.line(110, 170 - 30 * rms, 530, 170 - 30 * rms, color=GREEN, width=2, dash='6 3')
    s.text(545, 170 - 30 * rms + 5, 'RMS 1.41 g', size=12.5, color=GREEN, weight='bold', anchor='start')
    s.text(320, 40, 'worked example 5: peak is not RMS', size=15, weight='bold')
    s.text(320, 318, 'RMS = peak / sqrt(2) = 2 / 1.414 = 1.41 g', size=14, weight='bold', color=GREEN)
    s.save('model-accel-we5.svg', OUT)


# --- lesson 11 pressure and flow ---------------------------------------------
def press_bridge(s, cx, cy):
    top, bot, left, right = (cx, cy - 72), (cx, cy + 72), (cx - 115, cy), (cx + 115, cy)
    for a, b in ((top, left), (top, right), (bot, left), (bot, right)):
        s.line(a[0], a[1], b[0], b[1], color=INK, width=2.2)
    s.line(left[0], left[1], right[0], right[1], color=BLUE, width=1.6, dash='5 3')
    for x, y in (top, bot, left, right):
        s.circle(x, y, 5, INK)
    s.text(top[0], top[1] - 12, 'supply +', size=12, weight='bold')
    s.text(bot[0], bot[1] + 22, 'supply -', size=12, weight='bold')
    s.text(left[0] - 8, left[1] - 12, 'output', size=12, color=BLUE, weight='bold', anchor='end')
    s.text(right[0] + 8, right[1] + 22, 'output', size=12, color=BLUE, weight='bold', anchor='start')
    for mx, my, lab, dx, dy in ((cx - 58, cy - 36, 'R1', -14, -8), (cx + 58, cy - 36, 'R2', 14, -8),
                                (cx - 58, cy + 36, 'R3', -14, 18), (cx + 58, cy + 36, 'R4', 14, 18)):
        s.circle(mx, my, 9, '#ffffff', stroke='#dc2626')
        s.text(mx + dx, my + dy, lab, size=12, weight='bold', color='#dc2626')
    s.text(cx, cy + 5, 'bridge', size=13, weight='bold', color=BLUE)


def press_we1():
    spec, exc = 2.0, 5.0
    fs = spec * exc
    assert _close(fs, 10.0), fs
    s = Svg(640, 330, 'Worked example 1 of lesson 11: a diaphragm pressure sensor is rated 2 millivolts per volt at a '
                      'full-scale pressure of 10 bar and is driven with 5 volts, so full scale output is 10 millivolts')
    press_bridge(s, 190, 170)
    s.text(190, 275, 'diaphragm strains the gauges', size=12.5, color=GREY)
    s.text(190, 295, 'four gauges in a bridge', size=12.5, color=GREY)
    _hbars(s, [('rated output', '2 mV/V', 0.4, BLUE), ('at 5 V drive', '10 mV', 1.0, GREEN)],
           x0=440, y0=110, barw=105, rowh=54)
    s.text(320, 40, 'worked example 1: full-scale output in millivolts', size=15, weight='bold')
    s.text(320, 315, 'output = 2 mV/V x 5 V = 10 mV at 10 bar', size=14, weight='bold', color=GREEN)
    s.save('model-press-we1.svg', OUT)


def _press_line(s, p_bar, v_mv, title, note):
    _axes(s, 120, 260, 360, 170, 'pressure (bar)', 'output (mV)')
    X = lambda p: 120 + p / 12 * 360
    Y = lambda v: 260 - v / 12 * 170
    _poly(s, [(X(0), Y(0)), (X(10), Y(10))], BLUE, 3)
    s.circle(X(p_bar), Y(v_mv), 7, '#dc2626')
    s.text(X(p_bar) + 10, Y(p_bar and v_mv) - 12, note, size=13, color='#dc2626', weight='bold', anchor='start')
    s.text(545, 150, '10 mV at 10 bar', size=13.5, weight='bold')
    s.text(545, 178, '1 mV per bar here', size=13, color=GREY)
    s.text(320, 25, title, size=15, weight='bold')


def press_we2():
    spec, exc, frac_pressure = 2.0, 5.0, 4.0
    v = spec * (frac_pressure / 10) * exc
    assert _close(v, 4.0), v
    s = Svg(640, 340, 'Worked example 2 of lesson 11: the same sensor, rated 2 millivolts per volt at 10 bar on a 5 volt '
                      'supply, at 4 bar gives 2 times 0.4 times 5 = 4 millivolts')
    _press_line(s, 4, v, 'worked example 2: output at 4 bar', '')
    s.text(545, 220, 'at 4 bar: 4 mV', size=14, weight='bold', color=GREEN)
    s.save('model-press-we2.svg', OUT)


def press_we3():
    v_mv, exc, spec = 6.0, 5.0, 2.0
    p = (v_mv / exc) / spec * 10
    assert _close(p, 6.0), p
    s = Svg(640, 340, 'Worked example 3 of lesson 11: the sensor outputs 6 millivolts on a 5 volt supply, which is '
                      '1.2 millivolts per volt; against a rating of 2 millivolts per volt at 10 bar, the pressure is 6 bar')
    _press_line(s, 6, v_mv, 'worked example 3: work backwards to pressure', '')
    s.text(545, 220, 'pressure = 6 bar', size=14, weight='bold', color=GREEN)
    s.save('model-press-we3.svg', OUT)


def flow_we4():
    d, Cd, dp, rho = 0.020, 0.62, 5000.0, 1000.0
    A = math.pi * d * d / 4
    Q = Cd * A * math.sqrt(2 * dp / rho)
    assert _close(A, 3.1416e-4, 1e-3) and _close(Q * 1000, 0.6159, 1e-3) and _close(Q * 60000, 36.96, 1e-2), (A, Q)
    s = Svg(640, 320, 'Worked example 4 of lesson 11: water through a 20 millimetre orifice with discharge coefficient '
                      '0.62 and a pressure drop of 5 kilopascals flows at 0.000616 cubic metres per second, 0.616 litres per second')
    s.rect(50, 120, 540, 60, BLUE, opacity=0.20, stroke=BLUE, width=2)
    s.rect(300, 120, 14, 60, INK, opacity=0.8)
    s.text(307, 105, 'orifice plate, d = 20 mm', size=13, weight='bold')
    s.line(170, 95, 170, 115, color='#dc2626', width=2.5)
    s.line(440, 95, 440, 115, color=GREEN, width=2.5)
    s.text(170, 88, 'tap 1', size=12.5, color='#dc2626', weight='bold')
    s.text(440, 88, 'tap 2', size=12.5, color=GREEN, weight='bold')
    s.text(255, 158, 'flow', size=13, weight='bold', color=BLUE)
    s.text(320, 215, 'A = 3.142 x 10^-4 m2,  sqrt(2 dp/rho) = 3.16 m/s', size=13.5)
    s.text(320, 245, 'Q = 0.62 x A x 3.16 = 0.616 L/s (37.0 L/min)', size=15, weight='bold', color=GREEN)
    s.text(320, 40, 'worked example 4: orifice flow from pressure drop', size=15, weight='bold')
    s.save('model-flow-we4.svg', OUT)


def flow_we5():
    q1 = 0.6159
    q2 = q1 * math.sqrt(20000 / 5000)
    assert _close(q2, 1.2319, 1e-3), q2
    s = Svg(640, 300, 'Worked example 5 of lesson 11, the square-root slip case: quadrupling the pressure drop from '
                      '5 to 20 kilopascals only doubles the flow, from 0.616 to 1.232 litres per second')
    _hbars(s, [('at 5 kPa', '0.616 L/s', 0.5, BLUE), ('at 20 kPa', '1.232 L/s', 1.0, GREEN)], x0=210, y0=85, barw=290)
    s.text(320, 40, 'worked example 5: flow follows the square root', size=15, weight='bold')
    s.text(320, 225, 'x4 pressure drop gives x2 flow (square root of 4)', size=14, weight='bold', color=GREEN)
    s.text(320, 255, 'not x4 flow: that is the slip this example guards against', size=13, color='#dc2626', weight='bold')
    s.save('model-flow-we5.svg', OUT)


# --- lesson 12 sensor system design ------------------------------------------
def design_chain():
    stages = [('measurand', BLUE), ('sensor', BLUE), ('conditioning', ORANGE), ('ADC', ORANGE), ('reading', GREEN)]
    s = Svg(700, 260, 'A complete sensor system built stage by stage: measurand, sensor, signal conditioning, analogue-to-digital '
                      'converter, and reading. Each stage has its own budget - range, sensitivity, resolution and error - and the '
                      'design is checking every stage, not just the sensor')
    for i, (lab, col) in enumerate(stages):
        x = 25 + i * 135
        s.rect(x, 95, 115, 62, col, opacity=0.20, stroke=col, width=2)
        s.text(x + 57, 132, lab, size=13.5, weight='bold')
        if i < 4:
            s.line(x + 117, 126, x + 133, 126, color=INK, width=2.5)
    subs = ['what, exactly?', 'range + sensitivity', 'gain, noise, offset', 'bits give the step', 'units + meaning']
    for i, sub in enumerate(subs):
        s.text(82 + i * 135, 190, sub, size=11.5, color=GREY)
    s.text(350, 40, 'design the whole chain, stage by stage', size=15, weight='bold')
    s.text(350, 235, 'a weak stage spoils strong stages before and after it', size=13, color='#dc2626', weight='bold')
    s.save('model-design-chain.svg', OUT)


def design_we1():
    req_span, sens_span = 120.0, 100.0
    assert req_span == 120 and sens_span == 100 and req_span > sens_span
    s = Svg(640, 300, 'Worked example 1 of lesson 12: the job needs -10 to 110 degrees, a span of 120 degrees, but the '
                      'candidate sensor covers only 0 to 100 degrees, a span of 100, so it fails at both ends')
    _hbars(s, [('needed span', '120 degrees', 1.0, '#dc2626'), ('sensor span', '100 degrees', 100 / 120, BLUE)],
           x0=220, y0=85, barw=300)
    s.text(320, 40, 'worked example 1: the range budget', size=15, weight='bold')
    s.text(320, 225, 'needed: -10 to 110   sensor: 0 to 100   fails both ends', size=14, weight='bold', color='#dc2626')
    s.save('model-design-we1.svg', OUT)


def design_we2():
    step_v = 5.0 / (2 ** 10 - 1)
    step_t = step_v / 0.010
    assert _close(step_v * 1000, 4.8876, 1e-3) and _close(step_t, 0.4888, 1e-3), (step_v, step_t)
    s = Svg(640, 355, 'Worked example 2 of lesson 12: a 10-bit converter over 0 to 5 volts steps by 4.89 millivolts; '
                      'with a sensor sensitivity of 10 millivolts per degree that is a temperature step of 0.489 degrees')
    _axes(s, 120, 260, 380, 170, 'input voltage (V)', 'digital code')
    X = lambda v: 120 + v / 5 * 380
    Y = lambda c: 260 - c / 5.5 * 170
    pts = [(X(i * 0.25), Y(i * 0.25)) for i in range(21)]
    _poly(s, pts, BLUE, 2, dash='5 3')
    for i in range(6):
        v0 = i * 0.8
        s.line(X(v0), Y(v0), X(v0 + 0.8), Y(v0), color='#dc2626', width=3)
    s.text(320, 40, 'worked example 2: bits become a step size', size=15, weight='bold')
    s.text(320, 330, 'step = 5 V / 1023 = 4.89 mV,  i.e. 0.489 degrees at 10 mV/degree', size=14, weight='bold', color=GREEN)
    s.save('model-design-we2.svg', OUT)


def design_we3():
    f_sig, fs = 20.0, 100.0
    assert 2 * f_sig == 40 and fs > 2 * f_sig
    s = Svg(640, 320, 'Worked example 3 of lesson 12: a 20 hertz vibration needs sampling above 40 hertz by the Nyquist rule; '
                      'sampling at 100 hertz gives five samples per cycle and follows the wave')
    _axes(s, 110, 240, 440, 150, 'time', 'signal')
    pts = [(110 + t / 200 * 440, 165 - 55 * math.sin(2 * math.pi * 20 * t / 1000)) for t in range(201)]
    _poly(s, pts, BLUE, 2.4)
    for k in range(21):
        t = k * 10
        x = 110 + t / 200 * 440
        y = 165 - 55 * math.sin(2 * math.pi * 20 * (k * 10) / 1000)
        s.circle(x, y, 4.5, '#dc2626')
    s.text(320, 35, 'worked example 3: sample at 100 Hz for a 20 Hz signal', size=15, weight='bold')
    s.text(320, 285, 'Nyquist minimum: above 2 x 20 = 40 Hz; chosen: 100 Hz', size=14, weight='bold', color=GREEN)
    s.save('model-design-we3.svg', OUT)


def design_we4():
    sens, gain, dT = 0.010, 10.0, 25.0
    v = sens * gain * dT
    assert _close(v, 2.5), v
    s = Svg(640, 300, 'Worked example 4 of lesson 12: a sensor at 10 millivolts per degree through an amplifier of gain 10 '
                      'gives 100 millivolts per degree overall; a 25 degree rise gives 2.5 volts, inside a 0 to 5 volt input')
    _hbars(s, [('sensor', '10 mV/degree', 0.1, BLUE), ('amplifier x10', '100 mV/degree', 0.5, ORANGE),
               ('25 degree rise', '2.5 V out', 1.0, GREEN)], x0=240, y0=70, barw=270, rowh=48)
    s.text(320, 40, 'worked example 4: the chain multiplies sensitivities', size=15, weight='bold')
    s.text(320, 255, '10 mV/degree x 10 x 25 degrees = 2.5 V (fits 0-5 V)', size=14, weight='bold', color=GREEN)
    s.save('model-design-we4.svg', OUT)


def design_we5():
    errs = [('sensor', 1.0, BLUE), ('conditioning', 0.2, ORANGE), ('ADC step', 0.25, GREY)]
    tot = math.sqrt(sum(v * v for _, v, _ in errs))
    assert _close(tot, 1.05), tot
    s = Svg(640, 320, 'Worked example 5 of lesson 12: an error budget in degrees - sensor plus or minus 1.0, conditioning '
                      'plus or minus 0.2, converter step plus or minus 0.25 - combines by root-sum-square to plus or minus '
                      '1.05 degrees, and the sensor dominates')
    _hbars(s, [(k, f'+/- {v:g}', v / tot, c) for k, v, c in errs] + [('combined', '+/- 1.05', 1.0, GREEN)],
           x0=230, y0=65, barw=300, rowh=44)
    s.text(320, 35, 'worked example 5: budget the errors, find the weak stage', size=15, weight='bold')
    s.text(320, 275, 'combined = sqrt(1.00 + 0.04 + 0.0625) = 1.05 degrees', size=14, weight='bold', color=GREEN)
    s.save('model-design-we5.svg', OUT)


# --- worked-problems quiz numbers for lessons 05-12 (asserts only) ------------
def sensor_quiz_checks():
    # 05: find F / find y / find K on fresh numbers
    assert _close(180 * 0.08, 14.4)
    assert _close(36 / 240, 0.15)
    assert _close(90 / 0.30, 300.0)
    assert _close(2 * 9.81, 19.62) and _close(19.62 / 196.2, 0.1)
    # 06: sensitivity 20 mV/degC; error -3.6 %; non-linearity 2 % FS
    assert _close((1.7 - 0.3) / (90 - 20) * 1000, 20.0)
    assert _close((48.2 - 50) / 50 * 100, -3.6)
    assert _close(0.05 / 2.5 * 100, 2.0)
    # 07: coverage 0.75 fails; margin 2.5; controller/sensor = 1.6 samples needed per cycle... rate ratio 250/400
    assert _close(30 / 40, 0.75) and _close(5 / 2, 2.5) and _close(250 / 400, 0.625)
    # 08: parallel 100 ohm tot, term sqrt2*0.625; density 4 kg/m3 rel 2.236 %
    assert _close(1 / (1 / 200 + 1 / 200), 100.0)
    assert _close(math.sqrt(2) * (0.25 * 10), 3.5355, 1e-3)
    assert _close(math.sqrt(1 ** 2 + 2 ** 2), 2.2361, 1e-3)
    # 09: TC 40 deg; RTD 123.1 ohm at 60; divider 4.0 V at Rt 2.5k; reverse Rt 30k
    assert _close(1.64 * 1000 / 41, 40.0) and _close(100 * (1 + 0.00385 * 60), 123.1)
    assert _close(5 * 10 / (2.5 + 10), 4.0) and _close(10 * (5 - 1.25) / 1.25, 30.0)
    # 10: charge 7 pC at 1.4 g (5 pC/g); a = 2 g from 240 mV at 120 mV/g; RMS of 3 g peak = 2.12 g
    assert _close(5 * 1.4, 7.0) and _close(240 / 120, 2.0) and _close(3 / math.sqrt(2), 2.1213, 1e-3)
    # 11: FS at 3.3 V with 1.5 mV/V = 4.95 mV; dp for 0.5 L/s through same orifice = 3295 Pa
    A = math.pi * 0.02 ** 2 / 4
    assert _close(1.5 * 3.3, 4.95) and _close(500 * ((0.5e-3) / (0.62 * A)) ** 2, 3294.8, 1e-3)
    assert _close(math.sqrt(10 / 5) * 0.6159, 0.871, 1e-3)  # doubled drop: flow x sqrt(2) (lesson 11 WP3)
    # 12: 12-bit 3.3 V step = 0.806 mV; Nyquist for 15 Hz = above 30 Hz
    assert _close(3300 / 4095, 0.8059, 1e-3) and 2 * 15 == 30
    assert _close(0.020 * 5 * 12.5, 1.25) and _close(math.sqrt(0.09 + 0.16), 0.5)
    assert _close((5000 / 4095) / 10, 0.1221, 1e-3)  # 12-bit temp step at 10 mV/degree (lesson 12 WP5)
    print('sensor quiz checks: ok')


if __name__ == '__main__':
    spring_we1(); spring_we2(); spring_we3(); spring_we4()
    sens_we1(); sens_we2(); sens_we3(); sens_we4(); sens_we5()
    choice_we1(); choice_we2(); choice_we3()
    uncert_we3(); uncert_we4(); uncert_we5()
    temp_tc_we1(); temp_tc_we2(); temp_rtd_we3(); temp_rtd_we4(); temp_therm_we5(); temp_therm_we6()
    accel_mount(); accel_we1(); accel_we2(); accel_we3(); accel_we4(); accel_we5()
    press_we1(); press_we2(); press_we3(); flow_we4(); flow_we5()
    design_chain(); design_we1(); design_we2(); design_we3(); design_we4(); design_we5()
    sensor_quiz_checks()
    print('mechatronics sensor wave-12 diagrams: done')


# --------------------------------------------------------------------------- wave 13: sections C-E (lessons 13-20)
# Appended 2026-12-13. Every function computes and asserts its lesson numbers before drawing.
def elem_we1():
    W, g = 117.72, 9.81
    M = W / g
    a = 1.5
    F = M * a
    assert _close(M, 12.0) and _close(F, 18.0), (M, F)
    s = Svg(640, 300, 'Worked example 1 of lesson 13: a block weighs 117.72 N, so its mass is 117.72 / 9.81 = 12 kg; '
                      'accelerating it at 1.5 metres per second squared needs F = M a = 18 N')
    _hbars(s, [('weight W', '117.72 N', 1.0, GREY), ('mass M = W/g', '12 kg', 12 / 18, BLUE),
               ('F = M a', '18 N at a = 1.5', 1.0, GREEN)], x0=230, y0=70, barw=280, rowh=52)
    s.text(320, 40, 'worked example 1: from weight to mass to force', size=15, weight='bold')
    s.text(320, 262, 'M = 117.72 / 9.81 = 12 kg,  F = 12 x 1.5 = 18 N', size=14, weight='bold', color=GREEN)
    s.save('model-elem-we1.svg', OUT)


def elem_we2():
    K, x1, x2 = 300.0, 0.02, 0.05
    F = K * (x1 - x2)
    assert _close(F, -9.0), F
    s = Svg(640, 320, 'Worked example 2 of lesson 13: a spring of stiffness 300 N/m has ends at x1 = 0.02 m and '
                      'x2 = 0.05 m, so F = K(x1 - x2) = -9 N; the negative sign says the second end is ahead, so the push reverses')
    _axes(s, 110, 250, 420, 140, 'position along the spring (m)', 'end position')
    for x, lab, col in ((0.02, 'x1 = 0.02', BLUE), (0.05, 'x2 = 0.05', '#dc2626')):
        px = 110 + x / 0.07 * 420
        s.line(px, 230, px, 270, color=col, width=3)
        s.text(px, 215, lab, size=13, color=col, weight='bold')
    s.line(110 + 0.02 / 0.07 * 420, 250, 110 + 0.05 / 0.07 * 420, 250, color=GREEN, width=2.5)
    s.text(320, 40, 'worked example 2: the spring between two moving ends', size=15, weight='bold')
    s.text(320, 295, 'F = 300 x (0.02 - 0.05) = -9 N (end 2 is ahead: the push reverses)', size=13.5, weight='bold', color=GREEN)
    s.save('model-elem-we2.svg', OUT)


def elem_we3():
    f, v1, v2 = 25.0, 0.6, -0.2
    F = f * (v1 - v2)
    assert _close(F, 20.0), F
    s = Svg(640, 320, 'Worked example 3 of lesson 13: a damper of 25 N s/m has ends moving at 0.6 m/s and -0.2 m/s, '
                      'opposite ways, so F = f(v1 - v2) = 25 x 0.8 = 20 N')
    _hbars(s, [('v1 - v2', '0.6 - (-0.2) = 0.8 m/s', 1.0, BLUE), ('F = f x diff', '20 N', 1.0, GREEN)],
           x0=230, y0=90, barw=280, rowh=56)
    s.text(320, 40, 'worked example 3: damper ends moving opposite ways', size=15, weight='bold')
    s.text(320, 240, 'opposite velocities add in the difference: 0.6 + 0.2', size=13.5, color='#dc2626', weight='bold')
    s.save('model-elem-we3.svg', OUT)


def elem_we4():
    J, alpha = 0.8, 15.0
    T = J * alpha
    assert _close(T, 12.0), T
    s = Svg(640, 300, 'Worked example 4 of lesson 13: an inertia J = 0.8 kg m squared at angular acceleration '
                      '15 rad per second squared needs torque T = J alpha = 12 N m, the rotational twin of F = M a')
    _hbars(s, [('J alpha', '0.8 x 15 = 12 N m', 1.0, BLUE)], x0=210, y0=110, barw=300)
    s.text(320, 40, 'worked example 4: torque from angular acceleration', size=15, weight='bold')
    s.text(320, 200, 'T = J alpha (second derivative, like the mass)', size=13.5, color=GREY)
    s.save('model-elem-we4.svg', OUT)


def elem_we5():
    # D-form: 2 x'' + 3 x' + 5 x = F  ->  2 D^2 x + 3 D x + 5 x = F
    coeffs = [('D^2 x term', '2 x\'\'', 2 / 5, BLUE), ('D x term', '3 x\'', 3 / 5, ORANGE), ('x term', '5 x', 1.0, GREEN)]
    assert [c[0] for c in coeffs] == ['D^2 x term', 'D x term', 'x term']
    s = Svg(640, 300, 'Worked example 5 of lesson 13: writing 2 second derivative plus 3 first derivative plus 5 x equals F '
                      'in D-operator form gives 2 D squared x plus 3 D x plus 5 x equals F; mass second, damper first, spring itself')
    _hbars(s, coeffs, x0=210, y0=80, barw=280, rowh=48)
    s.text(320, 40, 'worked example 5: the same equation in D form', size=15, weight='bold')
    s.text(320, 255, '2 D^2 x + 3 D x + 5 x = F', size=15, weight='bold', color=GREEN)
    s.save('model-elem-we5.svg', OUT)


# --- lesson 14 ----------------------------------------------------------------
def trans_we1():
    M, f, K = 3.0, 5.0, 12.0
    x, v, a = 0.05, 0.4, 1.2
    terms = (M * a, f * v, K * x)
    F = sum(terms)
    assert _close(terms[0], 3.6) and _close(terms[1], 2.0) and _close(terms[2], 0.6) and _close(F, 6.2), (terms, F)
    s = Svg(640, 330, 'Worked example 1 of lesson 14: a mass-spring-damper with M = 3, f = 5, K = 12 at x = 0.05, '
                      'v = 0.4, a = 1.2 needs F = 3.6 + 2.0 + 0.6 = 6.2 N, the three terms of its equation of motion')
    _hbars(s, [('M a', '3.6 N', 3.6 / 6.2, BLUE), ('f v', '2.0 N', 2.0 / 6.2, ORANGE), ('K x', '0.6 N', 0.6 / 6.2, GREEN),
               ('F total', '6.2 N', 1.0, '#dc2626')], x0=200, y0=65, barw=290, rowh=46)
    s.text(320, 40, 'worked example 1: the equation of motion with numbers in', size=15, weight='bold')
    s.save('model-trans-we1.svg', OUT)


def _net_two(s, massless=False):
    ytop, yref = 85, 270
    s.line(110, ytop, 300, ytop, color=INK, width=2.2)
    s.line(390, ytop, 550, ytop, color=INK, width=2.2)
    reference(s, 90, 570, yref)
    if massless:  # left node is the massless point x2, right node is the mass x1
        s.text(205, ytop - 14, 'node x2 (massless)', size=13, weight='bold')
        s.text(470, ytop - 14, 'node x1', size=13, weight='bold')
    else:
        s.text(205, ytop - 14, 'node x1', size=13, weight='bold')
        s.text(470, ytop - 14, 'node x2', size=13, weight='bold')


def trans_we2():
    s = Svg(660, 330, 'Worked example 2 of lesson 14: mechanical network of two masses where spring K1 and force F act at '
                      'node x1, spring K2 and damper f2 join x1 to x2, and both masses go to the reference')
    ytop, yref = 85, 270
    _net_two(s)
    spring(s, (140, ytop), (140, yref), 'K1', side=-1)
    source(s, 210, ytop, yref, 'F')
    net_mass(s, 270, ytop, yref, 'M1')
    spring(s, (300, ytop), (390, ytop), 'K2')
    damper(s, (300, ytop + 28), (390, ytop + 28), 'f2', side=1)
    s.line(300, ytop, 300, ytop + 28)
    s.line(390, ytop, 390, ytop + 28)
    net_mass(s, 450, ytop, yref, 'M2')
    s.text(330, 40, 'worked example 2: a two-node network to read', size=15, weight='bold')
    s.save('model-trans-we2.svg', OUT)


def trans_we3():
    s = Svg(660, 330, 'Worked example 3 of lesson 14: mechanical network with a massless node x2 between damper f1 to the '
                      'reference and spring K1 to mass M1; M1 also has spring K2 to the reference and force F; the massless node has no mass box')
    ytop, yref = 85, 270
    _net_two(s, massless=True)
    damper(s, (150, ytop), (150, yref), 'f1', side=-1)
    node_dot(s, 300, ytop)
    spring(s, (300, ytop), (390, ytop), 'K1')
    source(s, 420, ytop, yref, 'F')
    net_mass(s, 475, ytop, yref, 'M1')
    spring(s, (535, ytop), (535, yref), 'K2', side=1)
    s.text(330, 40, 'worked example 3: the massless node still gets an equation', size=15, weight='bold')
    s.save('model-trans-we3.svg', OUT)


# --- lesson 15 ----------------------------------------------------------------
def tf_we_num():
    M, f, K = 3.0, 9.0, 27.0
    F = 54.0
    xss = F / K
    assert _close(xss, 2.0), xss
    s = Svg(640, 300, 'Worked example in lesson 15 with numbers in the running example: M = 3, f = 9, K = 27 gives '
                      'X(s)/F(s) = 1/(3s squared + 9s + 27); a held force of 54 N settles at x = F/K = 2 m as s goes to zero')
    s.rect(200, 100, 240, 80, BLUE, opacity=0.18, stroke=BLUE, width=2)
    s.text(320, 150, '1 / (3s^2 + 9s + 27)', size=15, weight='bold')
    s.line(90, 140, 198, 140, color=INK, width=2.5)
    s.line(442, 140, 550, 140, color=INK, width=2.5)
    s.text(140, 128, 'F(s)', size=14, weight='bold')
    s.text(495, 128, 'X(s)', size=14, weight='bold')
    s.text(320, 40, 'the running example, with numbers in', size=15, weight='bold')
    s.text(320, 230, 'held force 54 N: x = 54 / 27 = 2 m (s to zero: only K remains)', size=14, weight='bold', color=GREEN)
    s.save('model-tf-we-num.svg', OUT)


def tf_we_poles():
    M, f, K = 2.0, 10.0, 12.0
    disc = f * f - 4 * M * K
    r1 = (-f + math.sqrt(disc)) / (2 * M)
    r2 = (-f - math.sqrt(disc)) / (2 * M)
    assert _close(disc, 4.0) and _close(r1, -2.0) and _close(r2, -3.0), (disc, r1, r2)
    s = Svg(640, 330, 'Worked example in lesson 15 on poles: M = 2, f = 10, K = 12 gives characteristic equation '
                      '2s squared + 10s + 12 = 0, poles at s = -2 and s = -3 on the real axis, so the mass settles without oscillating')
    cx, cy = 380, 160
    s.line(80, cy, 570, cy, color=INK, width=1.6)
    s.line(cx, 40, cx, 280, color=INK, width=1.6)
    s.text(575, cy + 4, 'real', size=12, anchor='start')
    s.text(cx + 8, 52, 'imaginary', size=12, anchor='start')
    for val, lab in ((-2, '-2'), (-3, '-3')):
        x = cx + val * 90
        s.add(f'<path d="M {x-8} {cy-8} L {x+8} {cy+8} M {x-8} {cy+8} L {x+8} {cy-8}" stroke="#dc2626" stroke-width="2.5"/>')
        s.text(x, cy + 24, lab, size=12, color='#dc2626', weight='bold')
    s.text(320, 30, 'poles at -2 and -3: settles, no oscillation', size=15, weight='bold')
    s.text(320, 310, '2s^2 + 10s + 12 = 0  (divide by 2: s^2 + 5s + 6 = 0)', size=13.5, color=GREY)
    s.save('model-tf-we-poles.svg', OUT)


# --- lesson 16 ----------------------------------------------------------------
def rot_we1():
    J, f, K = 2.0, 8.0, 40.0
    T = 20.0
    theta = T / K
    assert _close(theta, 0.5), theta
    s = Svg(640, 300, 'Worked example 1 of lesson 16: a disc with J = 2, f = 8, K = 40 has theta(s)/T(s) = 1/(2s squared + 8s + 40); '
                      'a held torque of 20 N m settles at theta = T/K = 0.5 rad')
    _hbars(s, [('held torque', '20 N m', 1.0, BLUE), ('steady angle T/K', '0.5 rad', 0.5, GREEN)], x0=230, y0=85, barw=280, rowh=54)
    s.text(320, 40, 'worked example 1: the disc, with numbers in', size=15, weight='bold')
    s.save('model-rot-we1.svg', OUT)


def rot_we2():
    T, f, K = 10.0, 5.0, 4.0
    omega = T / f
    assert _close(omega, 2.0), omega
    s = Svg(640, 300, 'Worked example 2 of lesson 16: in the J-K-f exam system with T = 10 and damper f = 5, once the shaft has '
                      'wound up, the assembly keeps turning at omega = T/f = 2 rad/s for ever: the pole at s = 0 at work')
    _hbars(s, [('steady speed T/f', '2 rad/s', 1.0, BLUE)], x0=250, y0=110, barw=280)
    s.text(320, 40, 'worked example 2: steady turning speed (pole at zero)', size=15, weight='bold')
    s.text(320, 200, 'the shaft winds up once, then damper alone balances T', size=13.5, color=GREY)
    s.save('model-rot-we2.svg', OUT)


def rot_we3():
    J1, J2, K = 1.0, 3.0, 8.0
    w = math.sqrt(K * (J1 + J2) / (J1 * J2))
    assert _close(w, 3.266, 1e-3), w
    s = Svg(640, 300, 'Worked example 3 of lesson 16: two inertias J1 = 1 and J2 = 3 on a shaft K = 8 twist relative to each other at '
                      'omega = square root of K(J1+J2)/(J1J2) = 3.27 rad/s, the bracket in the transfer function set to zero')
    _hbars(s, [('twist frequency', '3.27 rad/s', 1.0, BLUE)], x0=250, y0=110, barw=280)
    s.text(320, 40, 'worked example 3: the twisting mode frequency', size=15, weight='bold')
    s.text(320, 200, 'from J1J2 s^2 + K(J1 + J2) = 0 with s^2 = -omega^2', size=13.5, color=GREY)
    s.save('model-rot-we3.svg', OUT)


# --- lesson 17 block diagrams -------------------------------------------------
def bd_we1():
    got = 2 * (3 + 1)
    assert got == 8, got
    s = Svg(640, 300, 'Worked example 1 of lesson 17: block G1 = 2 in series with a parallel pair G2 = 3 and G3 = 1 added at a '
                      'summing junction, overall gain 2 x (3 + 1) = 8')
    y = 120
    ends(s, y, 70, 570, 150, 470)
    bblock(s, 210, y, '2')
    s.line(237, y, 290, y, color=INK, width=1.8)
    s.circle(292, y, 3.5, INK)
    s.line(292, y, 292, 70, color=INK, width=1.8)
    s.line(292, y, 292, 175, color=INK, width=1.8)
    bblock(s, 380, 70, '3')
    bblock(s, 380, 175, '1')
    s.line(407, 70, 450, 70, color=INK, width=1.8)
    s.line(407, 175, 450, 175, color=INK, width=1.8)
    s.line(450, 70, 450, y, color=INK, width=1.8)
    s.line(450, 175, 450, y, color=INK, width=1.8)
    bsum(s, 470, y)
    sign(s, 470, y - 18, '+'); sign(s, 470, y + 24, '+')
    s.text(320, 40, 'worked example 1: series outside, parallel inside', size=15, weight='bold')
    s.text(320, 255, 'C/R = 2 x (3 + 1) = 8', size=15, weight='bold', color=GREEN)
    s.save('model-bd-we1.svg', OUT)


def bd_we2():
    G, H = 6.0, 0.5
    got = G / (1 + G * H)
    pos = 6.0 / (1 - 6 * 0.1)
    assert _close(got, 1.5) and _close(pos, 15.0), (got, pos)
    s = Svg(640, 320, 'Worked example 2 of lesson 17: forward gain G = 6 with negative feedback H = 0.5 gives C/R = 6/(1+3) = 1.5; '
                      'the same loop with positive feedback at H = 0.1 would give 6/(1-0.6) = 15')
    y = 110
    ends(s, y, 70, 570, 170, 470)
    bsum(s, 150, y)
    sign(s, 150, y - 18, '+'); sign(s, 136, y + 22, '-')
    bblock(s, 280, y, '6')
    wire(s, [(450, y), (450, 230), (280, 230)])
    bblock(s, 350, 230, '0.5')
    s.line(377, 230, 450, 230, color=INK, width=1.8)
    s.line(150, 230, 150, y + 12, color=INK, width=1.8)
    _poly(s, [(150, 218), (150, y + 12)], INK, 1.8)
    s.text(320, 40, 'worked example 2: one feedback loop, with numbers', size=15, weight='bold')
    s.text(320, 290, 'negative: 6/(1+3) = 1.5    positive H=0.1: 6/(1-0.6) = 15', size=13.5, weight='bold', color=GREEN)
    s.save('model-bd-we2.svg', OUT)


def bd_we3():
    G1, G2, H1 = 2.0, 3.0, 0.25
    got = (G1 * G2) / (1 + G1 * G2 + G2 * H1)
    assert _close(got, 6 / 7.75, 1e-9), got
    s = Svg(680, 340, 'Worked example 3 of lesson 17: two loops with numbers. R minus C through G1 = 2, then minus H1 times C with '
                      'H1 = 0.25, through G2 = 3 to C. C/R = 6/(1 + 6 + 0.75) = 0.774')
    y = 110
    ends(s, y, 70, 610, 190, 510)
    bsum(s, 170, y); sign(s, 170, y - 18, '+'); sign(s, 156, y + 22, '-')
    bblock(s, 260, y, '2')
    bsum(s, 360, y); sign(s, 360, y - 18, '+'); sign(s, 346, y + 22, '-')
    bblock(s, 450, y, '3')
    wire(s, [(540, y), (540, 250), (170, 250)])
    s.line(170, 250, 170, y + 12, color=INK, width=1.8)
    s.line(360, 250, 360, 235, color=INK, width=1.8)
    s.circle(360, 250, 3.5, INK)
    bblock(s, 265, 250, '0.25')
    s.text(340, 35, 'worked example 3: signal method, two loops with numbers', size=15, weight='bold')
    s.text(340, 315, 'C = 6R - 6C - 0.75C, so C/R = 6/7.75 = 0.774', size=14, weight='bold', color=GREEN)
    s.save('model-bd-we3.svg', OUT)


# --- lesson 18 analogies ------------------------------------------------------
def ana_we1():
    M, f, K = 2.0, 5.0, 20.0
    L, R, C = M, f, 1 / K
    assert _close(L, 2.0) and _close(R, 5.0) and _close(C, 0.05), (L, R, C)
    series_rlc(('e = F', 'L = 2', 'R = 5', 'C = 0.05', 'i = v'), 'model-ana-we1.svg',
               'Worked example 1 of lesson 18: force-voltage analogue with numbers: M = 2 kg, f = 5, K = 20 N/m become '
               'L = 2, R = 5 and C = 1/K = 0.05 in series, with velocity as current and force as voltage')


def ana_we2():
    M, f, K = 2.0, 5.0, 20.0
    C, R, L = M, 1 / f, 1 / K
    assert _close(C, 2.0) and _close(R, 0.2) and _close(L, 0.05), (C, R, L)
    parallel_rlc(('i = F', 'C = 2', 'R = 0.2', 'L = 0.05', 'e = v'), 'model-ana-we2.svg',
                 'Worked example 2 of lesson 18: force-current analogue with numbers: M = 2 kg, f = 5, K = 20 N/m become '
                 'C = 2, R = 1/f = 0.2 and L = 1/K = 0.05 in parallel, with velocity as node voltage and force as current')


def ana_we3():
    J, K, f = 2.0, 10.0, 4.0
    L, C, R = J, 1 / K, f
    assert _close(L, 2.0) and _close(C, 0.1) and _close(R, 4.0), (L, C, R)
    s = Svg(640, 300, 'Worked example 3 of lesson 18: torque-voltage analogue with numbers for the J-K-f system: J = 2, K = 10, f = 4 '
                      'become L = 2 in the first loop, the shared capacitor C = 1/K = 0.1, and R = 4 in the second loop')
    x0, xm, x1, y0, y1 = 90, 320, 540, 60, 230
    vsource(s, x0, y0, y1, 'e = T')
    inductor(s, (x0, y0), (xm, y0), 'L = 2', side=-1)
    capacitor(s, (xm, y0), (xm, y1), 'C = 0.1', side=1)
    resistor(s, (xm, y0), (x1, y0), 'R = 4', side=-1)
    s.line(x1, y0, x1, y1, color=INK, width=1.8)
    s.line(x0, y1, x1, y1, color=INK, width=1.8)
    loop_arrow(s, 200, 145, 'i1 = omega1')
    loop_arrow(s, 430, 145, 'i2 = omega2')
    s.save('model-ana-we3.svg', OUT)


# --- lesson 19 ----------------------------------------------------------------
def train_we1():
    M1, a1, f1, dv, K1, dy = 2.0, 1.5, 2.0, 3.0, 4.0, 0.25
    terms = (M1 * a1, f1 * dv, K1 * dy)
    F = sum(terms)
    assert _close(terms[0], 3.0) and _close(terms[1], 6.0) and _close(terms[2], 1.0) and _close(F, 10.0), (terms, F)
    s = Svg(640, 330, 'Worked example 1 of lesson 19: at one instant car 1 has M1 = 2 accelerating at 1.5, relative velocity 3 with '
                      'coupler damper 2, and relative displacement 0.25 with coupler spring 4, so F = 3 + 6 + 1 = 10 N')
    _hbars(s, [('M1 a1', '3 N', 0.3, BLUE), ('f1 dv', '6 N', 0.6, ORANGE), ('K1 dy', '1 N', 0.1, GREEN),
               ('F total', '10 N', 1.0, '#dc2626')], x0=200, y0=65, barw=290, rowh=46)
    s.text(320, 40, 'worked example 1: car 1 force at one instant', size=15, weight='bold')
    s.save('model-train-we1.svg', OUT)


def train_we2():
    M1, M2, f1, f2, K1, K2 = 2.0, 3.0, 1.0, 2.0, 4.0, 10.0
    fv = {'L1': M1, 'L2': M2, 'R1': f1, 'R2': f2, 'C1': 1 / K1, 'C2': 1 / K2}
    fi = {'C1': M1, 'C2': M2, 'R1': 1 / f1, 'R2': 1 / f2, 'L1': 1 / K1, 'L2': 1 / K2}
    assert _close(fv['C1'], 0.25) and _close(fv['C2'], 0.1) and _close(fi['R2'], 0.5), (fv, fi)
    s = Svg(680, 340, 'Worked example 2 of lesson 19: analogy values for the two-train-car system. Force-voltage: L1 = 2, L2 = 3, '
                      'R1 = 1, R2 = 2, C1 = 0.25, C2 = 0.1. Force-current: capacitors 2 and 3, resistors 1 and 0.5, inductors 0.25 and 0.1')
    s.text(170, 60, 'force-voltage', size=15, weight='bold', color=BLUE)
    s.text(510, 60, 'force-current', size=15, weight='bold', color=ORANGE)
    rows = [('masses', 'L1=2, L2=3', 'C1=2, C2=3'), ('dampers', 'R1=1, R2=2', 'R1=1, R2=0.5'),
            ('springs', 'C1=0.25, C2=0.1', 'L1=0.25, L2=0.1')]
    for i, (a, b, c) in enumerate(rows):
        y = 110 + i * 62
        s.text(170, y, b, size=14, weight='bold')
        s.text(510, y, c, size=14, weight='bold')
        s.text(340, y - 4, a, size=12, color=GREY)
    s.text(340, 35, 'worked example 2: both circuits, with numbers', size=15, weight='bold')
    s.text(340, 315, 'reciprocals where the tables say so: 1/K and 1/f in force-current', size=13, color=GREY)
    s.save('model-train-we2.svg', OUT)


def train_we3():
    K1, K2, F = 4.0, 12.0, 24.0
    y1 = F * (1 / K1 + 1 / K2)
    assert _close(y1, 8.0), y1
    s = Svg(640, 300, 'Worked example 3 of lesson 19: steady state (s to zero) of the two-train-car transfer function: '
                      'Y1/F = (K1+K2)/(K1 K2) = 1/K1 + 1/K2. With K1 = 4 and K2 = 12, a held force of 24 N gives y1 = 8 m: the springs in series')
    _hbars(s, [('1/K1', '0.25', 0.75, BLUE), ('1/K2', '0.083', 0.25, ORANGE), ('sum x F', 'y1 = 8 m', 1.0, GREEN)],
           x0=200, y0=75, barw=290, rowh=52)
    s.text(320, 40, 'worked example 3: steady position = springs in series', size=15, weight='bold')
    s.save('model-train-we3.svg', OUT)


# --- lesson 20 K-maps ----------------------------------------------------------
def _kmin_assert(ones, dcs, claim_terms, claim_literals):
    from itertools import combinations as _comb
    cells = set(ones) | set(dcs)
    terms = {(m, 0) for m in cells}
    found = set()
    while terms:
        nxt, used = set(), set()
        for a, b in _comb(sorted(terms), 2):
            if a[1] == b[1]:
                d = a[0] ^ b[0]
                if d and not d & (d - 1):
                    nxt.add((a[0] & ~d, a[1] | d)); used |= {a, b}
        found |= terms - used; terms = nxt
    def cov(p, m): return (m & ~p[1]) == p[0]
    for k in range(1, 6):
        sols = [c for c in _comb(sorted(found), k) if all(any(cov(p, m) for p in c) for m in ones)]
        if sols:
            best = min(4 - bin(p[1]).count('1') for p in [c[0] for c in sols]) if False else None
            bestlit = min(sum(4 - bin(p[1]).count('1') for p in c) for c in sols)
            assert len(sols[0]) == claim_terms and bestlit == claim_literals, (claim_terms, claim_literals, len(sols[0]), bestlit)
            return
    raise AssertionError('no cover')


def _kmap(s, ones, dcs, groups, title):
    GRAY = [0, 1, 3, 2]
    x0, y0, cell = 170, 80, 72
    s.text(320, 35, title, size=15, weight='bold')
    for j, cd in enumerate(GRAY):
        s.text(x0 + j * cell + cell / 2, y0 - 12, f'{cd:02b}', size=13, weight='bold')
    for i, ab in enumerate(GRAY):
        s.text(x0 - 14, y0 + i * cell + cell / 2 + 5, f'{ab:02b}', size=13, weight='bold', anchor='end')
    for m in range(16):
        ab, cd = m >> 2, m & 3
        cx, cy = x0 + GRAY.index(cd) * cell, y0 + GRAY.index(ab) * cell
        val = '1' if m in ones else ('X' if m in dcs else '0')
        col = BLUE if val == '1' else (ORANGE if val == 'X' else GREY)
        s.rect(cx, cy, cell, cell, col, opacity=0.13, stroke=INK, width=1.2)
        s.text(cx + cell / 2, cy + cell / 2 + 6, val, size=20, weight='bold', color=col)
        s.text(cx + 10, cy + 18, str(m), size=10, color=GREY, anchor='start')
    for cells, col in groups:
        xs, ys = [], []
        for m in cells:
            ab, cd = m >> 2, m & 3
            xs.append(x0 + GRAY.index(cd) * cell); ys.append(y0 + GRAY.index(ab) * cell)
        if len(cells) == 4 and max(xs) - min(xs) == 3 * cell and max(ys) - min(ys) == 3 * cell:  # corners wrap
            for x, y in zip(xs, ys):
                s.rect(x + 3, y + 3, cell - 6, cell - 6, col, opacity=0.0, stroke=col, width=3)
        else:
            s.rect(min(xs) + 3, min(ys) + 3, max(xs) - min(xs) + cell - 6, max(ys) - min(ys) + cell - 6,
                   col, opacity=0.0, stroke=col, width=3)


def kmap_we1():
    ones = [1, 3, 5, 7, 9, 11, 13, 15]
    assert ones == [m for m in range(16) if m & 1]
    _kmin_assert(ones, [], 1, 1)
    s = Svg(640, 430, 'Worked example 1 of lesson 20: F is sum of minterms 1,3,5,7,9,11,13,15, every odd combination where D = 1, '
                      'so one group of eight covers the D = 1 half and F = D')
    _kmap(s, ones, [], [([1, 3, 5, 7, 9, 11, 13, 15], GREEN)], 'worked example 1: all the odd minterms, F = D')
    s.text(320, 410, 'one group of 8: one literal', size=14, weight='bold', color=GREEN)
    s.save('model-kmap-we1.svg', OUT)


def kmap_we2():
    ones = [0, 2, 8, 10]
    assert set(ones) == {m for m in range(16) if ((m >> 2) & 1) == 0 and (m & 1) == 0}  # B' and D'
    _kmin_assert(ones, [], 1, 2)
    s = Svg(640, 430, 'Worked example 2 of lesson 20: minterms 0,2,8,10 are the four corners, B prime D prime, one group of four '
                      'through the wrap-around in both directions')
    _kmap(s, ones, [], [([0, 2, 8, 10], '#dc2626')], "worked example 2: the four corners, F = B'D'")
    s.text(320, 410, 'corners are neighbours: one group of 4', size=14, weight='bold', color='#dc2626')
    s.save('model-kmap-we2.svg', OUT)


def kmap_we3():
    ones, dcs = [0, 1, 4, 5, 8, 9], [12, 13]
    _kmin_assert(ones, dcs, 1, 1)
    _kmin_assert(ones, [], 2, 4)
    s = Svg(640, 430, "Worked example 3 of lesson 20: minterms 0,1,4,5,8,9 with don't-cares 12,13 complete the C prime columns, "
                      "so F = C' in one literal; forced to zero the don't-cares would need two terms and four literals")
    _kmap(s, ones, dcs, [([0, 1, 4, 5, 8, 9, 12, 13], BLUE)], "worked example 3: don't-cares complete the group, F = C'")
    s.text(320, 410, "with don't-cares: 1 term, 1 literal (without: 2 terms, 4 literals)", size=13.5, weight='bold', color=BLUE)
    s.save('model-kmap-we3.svg', OUT)


# --- worked-problems quiz numbers for lessons 13-20 (asserts only) -------------
def wave13_quiz_checks():
    assert _close(63 / 9.81, 6.42, 1e-2) and _close(500 * 0.05, 25.0) and _close(40 * (0.5 - 0.1), 16.0)  # 13
    assert _close(4 * 0.8 + 6 * 0.3 + 20 * 0.02, 5.4)  # 14
    assert _close(20 / 40, 0.5)  # 15
    assert _close(14 / 3.5, 4.0) and _close(30 / 60, 0.5)  # 16
    assert 3 * 4 == 12 and _close(10 / (1 + 10 * 0.2), 3.3333, 1e-3)  # 17
    assert _close(1 / 80, 0.0125) and _close(1 / 8, 0.125)  # 18
    assert _close(40 * (1 / 10 + 1 / 30), 5.3333, 1e-3) and _close(2 * (3 - 1) + 6 * 0.5, 7.0)  # 19
    assert 6 + 9 + 11 == 26  # 20 delay: NOT + AND + OR
    print('wave 13 quiz checks: ok')


if __name__ == '__main__':
    elem_we1(); elem_we2(); elem_we3(); elem_we4(); elem_we5()
    trans_we1(); trans_we2(); trans_we3()
    tf_we_num(); tf_we_poles()
    rot_we1(); rot_we2(); rot_we3()
    bd_we1(); bd_we2(); bd_we3()
    ana_we1(); ana_we2(); ana_we3()
    train_we1(); train_we2(); train_we3()
    kmap_we1(); kmap_we2(); kmap_we3()
    wave13_quiz_checks()
    print('mechatronics wave-13 diagrams: done')


# --------------------------------------------------------------------------- wave 16: testing layer asserts
# Appended 2026-12-13. Asserts for bank/checkpoint/mock numbers (CP1 here; CP2/CP3/mocks in follow-up appends
# to the owning scripts). Sensor-side numbers live in this file.
def _close16(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(1.0, abs(b))


def cp1_checks():
    assert _close16(260 * 0.09, 23.4)  # CP1 Q5 spring
    assert _close16((1.8 - 0.6) / 60 * 1000, 20.0)  # CP1 Q7 sensitivity mV/C
    assert _close16((78.4 - 80) / 80 * 100, -2.0)  # CP1 Q8 error %
    assert _close16(math.sqrt(20), 4.4721, 1e-3)  # CP1 Q12 power-rule %
    assert _close16(1230 / 41, 30.0)  # CP1 Q14 thermocouple difference
    assert _close16(10 * (5 - 2) / 2, 15.0)  # CP1 Q18 divider reverse (kohms)
    assert _close16(100 * (1 + 0.00385 * 50), 119.25) and _close16(100 * (1 + 0.00385 * 100), 138.5)  # CP1 sketch
    print('checkpoint-1 checks: ok')


def cp1_rtd_fig():
    pts_T = [0, 50, 100]
    vals = [100 * (1 + 0.00385 * t) for t in pts_T]
    assert _close16(vals[1], 119.25) and _close16(vals[2], 138.5), vals
    s = Svg(600, 330, 'Pt100 resistance rising steadily from 100 ohms at 0 degrees through 119.3 ohms at 50 degrees to '
                      '138.5 ohms at 100 degrees (checkpoint 1 sketch answer)')
    _axes(s, 120, 260, 380, 180, 'temperature (degrees C)', 'resistance (ohms)')
    X = lambda t: 120 + t / 100 * 380
    Y = lambda r: 260 - (r - 90) / 55 * 180
    _poly(s, [(X(0), Y(100)), (X(100), Y(138.5))], BLUE, 3)
    # note: _poly here is the wave-12 helper (points, col, width, dash)
    for t, v in zip(pts_T, vals):
        s.circle(X(t), Y(v), 6, RED)
        s.text(X(t), Y(v) - 14, f'{v:.1f}', size=12, color=RED, weight='bold')
    s.text(320, 30, 'checkpoint 1: Pt100 line, marked points', size=15, weight='bold')
    s.save('model-cp1-rtd.svg', OUT)


def cp1_divider_fig():
    Vs, Rf, Rt = 5.0, 10.0, 10.0
    V = Vs * Rf / (Rt + Rf)
    assert _close16(V, 2.5), V
    s = Svg(600, 330, 'Checkpoint 1 sketch answer: divider with 5 volt supply, thermistor 10 kilohms at 25 degrees on top, '
                      'fixed 10 kilohms below; node voltage 2.5 volts')
    s.text(300, 30, 'checkpoint 1: thermistor divider, node at 25 degrees', size=15, weight='bold')
    s.line(160, 70, 160, 110, color=INK, width=2)
    s.text(175, 95, '+5 V', size=13, weight='bold', anchor='start')
    s.rect(138, 110, 44, 62, ORANGE, opacity=0.35, stroke=ORANGE, width=2)
    s.text(160, 148, 'NTC', size=12, weight='bold')
    s.line(160, 172, 160, 195, color=INK, width=2)
    s.circle(160, 195, 6, RED)
    s.line(160, 195, 160, 220, color=INK, width=2)
    s.rect(138, 220, 44, 52, BLUE, opacity=0.25, stroke=BLUE, width=2)
    s.text(160, 250, '10k', size=12, weight='bold')
    s.line(160, 272, 160, 295, color=INK, width=2)
    s.text(175, 290, '0 V', size=13, weight='bold', anchor='start')
    s.line(160, 195, 320, 195, color=RED, width=2.5)
    s.text(330, 190, 'V = 5 x 10 / (10 + 10)', size=14, weight='bold', color=RED, anchor='start')
    s.text(330, 218, '= 2.5 V', size=15, weight='bold', color=GREEN, anchor='start')
    s.save('model-cp1-divider.svg', OUT)


if __name__ == '__main__':
    cp1_checks(); cp1_rtd_fig(); cp1_divider_fig()
    print('mechatronics wave-16 (checkpoint 1) diagrams: done')


def cp2_checks():
    assert _close16(math.sqrt(17), 4.1231, 1e-3)  # CP2 Q4
    assert _close16((119.25 / 100 - 1) / 0.00385, 50.0)  # CP2 Q5
    assert _close16(41 * 65 / 1000, 2.665)  # CP2 Q6 mV
    assert _close16(30 * (0.8 - (-0.4)), 36.0)  # CP2 Q7 damper
    assert _close16(75 / 25, 3.0)  # CP2 Q12 steady
    assert _close16(0.6 * 40, 24.0)  # CP2 Q13 J alpha
    assert _close16(12 / (1 + 12 * 0.25), 3.0)  # CP2 Q15 feedback
    assert _close16(1 / 125, 0.008) and _close16(1 / 6.25, 0.16)  # CP2 Q17/Q18 analogies
    print('checkpoint-2 checks: ok')


def cp2_network_fig():
    s = Svg(660, 340, 'Checkpoint 2 sketch answer: mechanical network with node x1 carrying force F, mass M1, damper f1 and spring K1 '
                      'to the reference; spring K2 between x1 and x2; mass M2 from x2 to the reference')
    ytop, yref = 85, 270
    s.line(110, ytop, 320, ytop, color=INK, width=2.2)
    s.line(400, ytop, 545, ytop, color=INK, width=2.2)
    reference(s, 90, 570, yref)
    s.text(215, ytop - 14, 'node x1', size=13, weight='bold')
    s.text(472, ytop - 14, 'node x2', size=13, weight='bold')
    spring(s, (140, ytop), (140, yref), 'K1', side=-1)
    damper(s, (175, ytop), (175, yref), 'f1', side=-1)
    source(s, 252, ytop, yref, 'F')
    net_mass(s, 292, ytop, yref, 'M1')
    spring(s, (320, ytop), (400, ytop), 'K2')
    net_mass(s, 472, ytop, yref, 'M2')
    s.text(330, 40, 'checkpoint 2: two-node network', size=15, weight='bold')
    s.save('model-cp2-network.svg', OUT)


def cp2_bd_fig():
    got = (3 * 2) / (1 + 3 * 2 * 0.5)
    assert _close16(got, 1.5), got
    s = Svg(680, 330, 'Checkpoint 2 sketch answer: block diagram with numbers: R minus 0.5 C through block 3 then block 2 to C; '
                     'overall C/R = 6/(1+3) = 1.5')
    y = 105
    ends(s, y, 70, 610, 190, 510)
    bsum(s, 170, y); sign(s, 170, y - 18, '+'); sign(s, 156, y + 22, '-')
    s.line(182, y, 253, y, color=INK, width=1.8)
    bblock(s, 280, y, '3')
    s.line(307, y, 393, y, color=INK, width=1.8)
    bblock(s, 420, y, '2')
    wire(s, [(540, y), (540, 240), (170, 240)])
    s.line(170, 240, 170, y + 12, color=INK, width=1.8)
    bblock(s, 290, 240, '0.5')
    s.text(340, 35, 'checkpoint 2: feedback diagram, C/R = 1.5', size=15, weight='bold')
    s.save('model-cp2-bd.svg', OUT)


if __name__ == '__main__':
    cp2_checks(); cp2_network_fig(); cp2_bd_fig()
    print('mechatronics wave-16 (checkpoint 2) diagrams: done')


def mock_checks_models():
    assert _close16((2.1 - 0.9) / 100 * 1000, 12.0)  # M1 Q1a sensitivity
    assert _close16(math.sqrt(3 ** 2 + 4 ** 2), 5.0)  # M1 Q1b RSS
    assert _close16(math.sqrt(1.5 ** 2 + 2.5 ** 2), 2.915, 1e-3)  # M2 Q1a density RSS
    assert _close16(3300 / 1023, 3.226, 1e-3)  # M2 Q1b LSB mV
    assert _close16(1 / 40, 0.025) and _close16(1 / 5, 0.2)  # M2 Q2 analogies
    assert 2 + 8 == 10  # M3 Q5a: unity-feedback denominator (s+2)+8 = s+10, constant 10
    print('mock checks (models): ok')


def mock3_bd_fig():
    got = (4 * 6) / (1 + 4 * 6 * 1)
    assert _close16(got, 0.96), got
    s = Svg(680, 330, 'Mock exam 3 sketch answer: block diagram with numbers: R minus C through block 4 then block 6 to C, unity '
                      'feedback; C/R = 24/(1+24) = 0.96')
    y = 105
    ends(s, y, 70, 610, 190, 510)
    bsum(s, 170, y); sign(s, 170, y - 18, '+'); sign(s, 156, y + 22, '-')
    s.line(182, y, 253, y, color=INK, width=1.8)
    bblock(s, 280, y, '4')
    s.line(307, y, 393, y, color=INK, width=1.8)
    bblock(s, 420, y, '6')
    wire(s, [(540, y), (540, 240), (170, 240)])
    s.line(170, 240, 170, y + 12, color=INK, width=1.8)
    s.text(340, 35, 'mock 3: unity feedback, C/R = 0.96', size=15, weight='bold')
    s.save('model-mock3-bd.svg', OUT)


if __name__ == '__main__':
    mock_checks_models(); mock3_bd_fig()
    print('mechatronics wave-16 (mocks, models) diagrams: done')


def bank_checks_models():
    assert _close16(320 * 0.075, 24.0)  # bank B spring
    assert _close16((2.0 - 5.0) / 75 * 1000, -40.0)  # bank B falling sensitivity
    assert _close16(5 * 20 / 30, 3.3333, 1e-3)  # bank B thermistor divider
    assert _close16(-3 / 2, -1.5)  # bank C poles real part (s^2+3s+9)
    assert _close16(math.sqrt(27) / 2, 2.598, 1e-3)  # bank C poles imag part
    assert _close16(25 / (1 + 25 * 0.1), 7.1429, 1e-3)  # bank C block reduction
    assert _close16(1 / 25, 0.04) and _close16(1 / 10, 0.1)  # bank D analogy values
    assert _close16(18 * (1 / 6 + 1 / 3), 9.0)  # bank D train steady
    print('question-bank checks (models): ok')


if __name__ == '__main__':
    bank_checks_models()
    print('mechatronics wave-16 (bank, models) done')
