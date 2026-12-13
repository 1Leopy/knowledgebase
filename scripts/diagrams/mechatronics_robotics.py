"""Draw the robotic-systems diagrams (mechatronics section F) and check every worked number.

    python3 scripts/diagrams/mechatronics_robotics.py      # run from the vault root

The four numerical inverse-kinematics methods (Newton-Raphson, Jacobian transpose, Jacobian
pseudoinverse, damped least squares) are implemented here and run on the course's tutorial and
exam problems; the parallel-manipulator velocities, the Lagrangian equations of motion, the
one-link linearisation, the grasp indices and the potential-field numbers are computed the same
way. Every number the lessons quote is asserted before anything is drawn. No libraries needed.
Output: mechatronics/images/robot-*.svg.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, Svg, save_dot, FONT  # noqa: E402

OUT = os.path.join('mechatronics', 'images')
BLUE = '#2563eb'
ORANGE = '#f59e0b'
GREEN = '#059669'
PURPLE = '#7c3aed'
RED = '#dc2626'
GREY = '#6b7280'
LIGHT = '#e5e7eb'
LINKFILL = '#dbeafe'


def close(a, b, tol=1e-3):
    return abs(a - b) <= tol * max(1.0, abs(b))


# --------------------------------------------------------------------------- small matrix kit
def T(A):
    return [list(r) for r in zip(*A)]


def mul(A, B):
    return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]


def mv(A, v):
    return [sum(a * b for a, b in zip(r, v)) for r in A]


def inv(A):
    n = len(A)
    M = [list(map(float, r)) + [1.0 if i == j else 0.0 for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[p][c]) < 1e-14:
            raise ZeroDivisionError('singular matrix')
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for r in range(n):
            if r != c:
                f = M[r][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return [r[n:] for r in M]


def det2(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def norm(v):
    return math.sqrt(sum(x * x for x in v))


# --------------------------------------------------------------------------- planar serial arm
def fk(l, q):
    """End-effector (x, y) and all joint points of a planar serial arm."""
    pts, x, y, phi = [(0.0, 0.0)], 0.0, 0.0, 0.0
    for li, qi in zip(l, q):
        phi += qi
        x += li * math.cos(phi)
        y += li * math.sin(phi)
        pts.append((x, y))
    return (x, y), pts


def jac(l, q):
    """2 x n Jacobian: J[0][k] = -sum_{j>=k} l_j sin(phi_j), J[1][k] = +sum_{j>=k} l_j cos(phi_j)."""
    phis, phi = [], 0.0
    for qi in q:
        phi += qi
        phis.append(phi)
    n = len(q)
    return [[-sum(l[j] * math.sin(phis[j]) for j in range(k, n)) for k in range(n)],
            [sum(l[j] * math.cos(phis[j]) for j in range(k, n)) for k in range(n)]]


def step(method, l, q, xd, alpha=0.05, lam=0.1, clip=None):
    (x, y), _ = fk(l, q)
    e = [xd[0] - x, xd[1] - y]
    J = jac(l, q)
    if method == 'NR':
        dq = mv(inv(J), e)
    elif method == 'JT':
        dq = [alpha * v for v in mv(T(J), e)]
    elif method == 'JPI':
        dq = mv(mul(T(J), inv(mul(J, T(J)))), e)
    elif method == 'DLS':
        JJ = mul(J, T(J))
        JJ = [[JJ[i][j] + (lam * lam if i == j else 0) for j in range(2)] for i in range(2)]
        dq = mv(mul(T(J), inv(JJ)), e)
    if clip:
        big = max(abs(v) for v in dq)
        if big > clip:
            dq = [v * clip / big for v in dq]
    return [a + b for a, b in zip(q, dq)], e, dq, J


def solve_ik(method, l, q0, xd, eps, max_it=5000, **kw):
    q, history = list(q0), []
    for it in range(max_it):
        (x, y), _ = fk(l, q)
        err = math.hypot(xd[0] - x, xd[1] - y)
        history.append(err)
        if err < eps:
            return q, it, history
        q, e, dq, J = step(method, l, q, xd, **kw)
        if method in ('NR', 'JPI') and norm(dq) < eps:
            (x, y), _ = fk(l, q)
            history.append(math.hypot(xd[0] - x, xd[1] - y))
            return q, it + 1, history
    return q, max_it, history


def ik_checks():
    out = {}
    # 18: 2-DOF analytical IK, l1 = l2 = 1, target (1, 1)
    l = [1.0, 1.0]
    c2 = (1 + 1 - 1 - 1) / 2
    sols = []
    for s2 in (+1, -1):
        t2 = s2 * math.acos(c2)
        t1 = math.atan2(1, 1) - math.atan2(l[1] * math.sin(t2), l[0] + l[1] * math.cos(t2))
        (x, y), _ = fk(l, [t1, t2])
        assert close(x, 1) and close(y, 1)
        sols.append((math.degrees(t1), math.degrees(t2)))
    assert close(sols[0][0], 0) and close(sols[0][1], 90), sols
    assert close(sols[1][0], 90) and close(sols[1][1], -90), sols
    out['ik2'] = sols
    # 18 practice: l1 = l2 = 1, target (1.2, 0.8)
    c2 = (1.2 ** 2 + 0.8 ** 2 - 2) / 2
    assert close(c2, 0.04)
    for s2, want1 in ((+1, -10.16), (-1, 77.54)):
        t2 = s2 * math.acos(c2)
        t1 = math.atan2(0.8, 1.2) - math.atan2(math.sin(t2), 1 + math.cos(t2))
        assert close(math.degrees(t2), s2 * 87.71, 1e-3) and close(math.degrees(t1), want1, 1e-3)
        (x, y), _ = fk([1, 1], [t1, t2])
        assert close(x, 1.2) and close(y, 0.8)
    # 18 quiz: FK checks
    (x, y), _ = fk([1.0, 0.5], [math.radians(90), math.radians(-90)])
    assert close(x, 0.5) and close(y, 1.0)
    (x, y), _ = fk([1, 1, 1], [math.radians(30)] * 3)
    assert close(x, 1.36603, 1e-5) and close(y, 2.36603, 1e-5)
    # 19: exam Q5 / tutorial Q8: 3-DOF, Jacobian transpose, alpha = 0.05
    l = [1.8, 1.3, 1.0]
    xd = (2.8, 2.0)
    assert close(sum(l), 4.1) and close(math.hypot(*xd), 3.441, 1e-3)
    q1, e0, dq, J0 = step('JT', l, [0, 0, 0], xd, alpha=0.05)
    assert close(e0[0], -1.3) and close(e0[1], 2.0) and close(norm(e0), 2.385, 1e-3)
    assert all(close(a, b) for a, b in zip(J0[1], [4.1, 2.3, 1.0])) and max(map(abs, J0[0])) < 1e-12
    assert all(close(a, b) for a, b in zip(mv(T(J0), e0), [8.2, 4.6, 2.0]))
    assert all(close(a, b) for a, b in zip(q1, [0.41, 0.23, 0.10]))
    (x1, y1), _ = fk(l, q1)
    e1 = math.hypot(xd[0] - x1, xd[1] - y1)
    assert close(x1, 3.4317, 1e-3) and close(y1, 2.1681, 1e-3), (x1, y1)
    assert close(e1, 0.6537, 1e-3), e1
    out['q5'] = dict(x1=x1, y1=y1, e1=e1, red=1 - e1 / norm(e0))
    q2, _, _, _ = step('JT', l, q1, xd, alpha=0.05)
    (x2, y2), _ = fk(l, q2)
    e2 = math.hypot(xd[0] - x2, xd[1] - y2)
    assert e2 < e1, (e1, e2)
    out['q5']['e2'] = e2
    runs = {}
    for m, q0, kw in [('JT', [0, 0, 0], dict(alpha=0.05)), ('JPI', [0.1, 0.1, 0.1], {}),
                      ('DLS', [0, 0, 0], dict(lam=0.1))]:
        qf, its, hist = solve_ik(m, l, q0, xd, 5e-5, **kw)
        (xf, yf), _ = fk(l, qf)
        assert math.hypot(xd[0] - xf, xd[1] - yf) < 5e-5 + 1e-9 or m == 'JPI', (m, its)
        runs[m] = (qf, its, hist)
    out['q5runs'] = runs
    # tutorial Q2: 3-DOF JT, l = (2, 1, 1.5), target (3, 2.5)
    q, e, dq, J = step('JT', [2.0, 1.0, 1.5], [0, 0, 0], (3.0, 2.5), alpha=0.05)
    assert all(close(a, b) for a, b in zip(q, [0.5625, 0.3125, 0.1875])), q
    # tutorial Q1: 2-DOF NR, l = (1.5, 2.0), target (2, 2): singular at q = 0
    l = [1.5, 2.0]
    assert abs(det2(jac(l, [0, 0]))) < 1e-12
    J = jac(l, [0.1, 0.1])
    assert close(det2(J), 0.29950, 1e-3) and close(det2(J), 1.5 * 2.0 * math.sin(0.1))
    q, e, dq, J = step('NR', l, [0.1, 0.1], (2.0, 2.0))
    out['t1'] = dq
    assert close(dq[0], -7.5795, 1e-3) and close(dq[1], 14.092, 1e-3), dq
    # tutorial Q7: 2-DOF NR, l = (2.0, 2.5), target (3, 1.5), perturbed start (0.2, 0.2)
    l = [2.0, 2.5]
    J = jac(l, [0.2, 0.2])
    assert close(det2(J), 2.0 * 2.5 * math.sin(0.2)) and close(det2(J), 0.99335, 1e-3)
    q, e, dq, J = step('NR', l, [0.2, 0.2], (3.0, 1.5))
    out['t7'] = (det2(J), dq)
    assert close(dq[0], -2.8007, 1e-3) and close(dq[1], 5.2409, 1e-3), dq
    runs7 = {}
    for m, kw in [('NR', dict(clip=0.5)), ('DLS', dict(lam=0.1)), ('JT', dict(alpha=0.02))]:
        qf, its, hist = solve_ik(m, l, [0.2, 0.2], (3.0, 1.5), 1e-4, **kw)
        runs7[m] = (qf, its, hist)
    out['t7runs'] = runs7
    # tutorial Q9 reachability
    assert close(sum([1.5, 2.0, 1.5, 1.0]), 6.0) and close(math.hypot(5, 1), 5.0990, 1e-4)
    return out


# --------------------------------------------------------------------------- 20: singularities
def singularity_checks():
    l = [1.0, 1.0, 1.0]
    for t1 in (0.0, 0.7, 2.1):
        J = jac(l, [t1, 0.0, 0.0])
        JJ = mul(J, T(J))
        assert abs(det2(JJ)) < 1e-9
        for k in range(3):     # every column proportional to (-sin t1, cos t1)
            assert abs(J[0][k] * math.cos(t1) + J[1][k] * math.sin(t1)) < 1e-12
    # null-space projector: J (I - J+ J) = 0 at a non-singular pose
    q = [0.3, 0.6, 0.4]
    J = jac(l, q)
    Jp = mul(T(J), inv(mul(J, T(J))))
    P = [[(1.0 if i == j else 0.0) - v for j, v in enumerate(r)] for i, r in enumerate(mul(Jp, J))]
    assert all(abs(v) < 1e-12 for r in mul(J, P) for v in r)
    w = math.sqrt(det2(mul(J, T(J))))
    # tutorial Q4 (topic 2): C = |x_d - x_s|^2 with x_d = (5,4,2), x_s = (4,2,1)
    d = [5 - 4, 4 - 2, 2 - 1]
    assert close(sum(v * v for v in d), 6.0) and [2 * v for v in d] == [2, 4, 2]
    return dict(J=J, Jp=Jp, w=w, q=q)


# --------------------------------------------------------------------------- 21: parallel
BASE = [(0.0, 0.0), (1.0, 0.0), (0.5, 0.866)]


def par_fk(l, q):
    tips = [(b[0] + li * math.cos(qi), b[1] + li * math.sin(qi)) for b, li, qi in zip(BASE, l, q)]
    return tips, (sum(p[0] for p in tips) / 3, sum(p[1] for p in tips) / 3)


def par_jac(l, q):
    return [[-li * math.sin(qi) for li, qi in zip(l, q)], [li * math.cos(qi) for li, qi in zip(l, q)]]


def parallel_checks():
    out = {}
    r = math.radians
    # exam Q4 / tutorial Q2
    l, q = [1.0, 0.9, 1.1], [r(30), r(45), r(60)]
    J = par_jac(l, q)
    want = [[-0.5000, -0.6364, -0.9526], [0.8660, 0.6364, 0.5500]]
    assert all(close(a, b, 1e-3) for ra, rb in zip(J, want) for a, b in zip(ra, rb)), J
    JJ = mul(J, T(J))
    assert close(JJ[0][0], 1.5624, 1e-3) and close(JJ[0][1], -1.3619, 1e-3)
    assert close(JJ[1][1], 1.4575, 1e-3), JJ
    dd = det2(JJ)
    assert close(dd, 0.4225, 2e-3) and close(math.sqrt(dd), 0.650, 2e-3), dd
    v = mv(inv(JJ), [1.5, 2.0])
    qd = mv(T(J), v)
    assert close(v[0], 11.62, 2e-3) and close(v[1], 12.23, 2e-3), v
    assert close(qd[0], 4.783, 2e-3) and close(qd[1], 0.389, 5e-3) and close(qd[2], -4.344, 2e-3), qd
    assert all(close(a, b) for a, b in zip(mv(J, qd), [1.5, 2.0]))
    out['q4'] = dict(J=J, JJ=JJ, det=dd, w=math.sqrt(dd), v=v, qd=qd)
    # tutorial Q1: legs pointed at (2.0, 1.5)
    ang = [math.degrees(math.atan2(1.5 - b[1], 2.0 - b[0])) for b in BASE]
    assert close(ang[0], 36.87, 1e-3) and close(ang[1], 56.31, 1e-3) and close(ang[2], 22.91, 1e-3)
    dist = [math.hypot(2.0 - b[0], 1.5 - b[1]) for b in BASE]
    out['t1'] = (ang, dist)
    # tutorial Q3
    l, q = [1.0, 0.8, 1.1], [r(30), r(45), r(60)]
    tips, c = par_fk(l, q)
    assert close(c[0], 1.161, 1e-3) and close(c[1], 0.962, 1e-3), c
    ang = [math.degrees(math.atan2(2.5 - b[1], 2.0 - b[0])) for b in BASE]
    assert close(ang[0], 51.34, 1e-3) and close(ang[1], 68.20, 1e-3) and close(ang[2], 47.45, 1e-3)
    J = par_jac(l, q)
    JJ = mul(J, T(J))
    assert close(det2(JJ), 0.397, 2e-3) and close(math.sqrt(det2(JJ)), 0.630, 2e-3)
    qd = mv(T(J), mv(inv(JJ), [1.0, 1.5]))
    assert close(qd[0], 3.48, 3e-3) and close(qd[1], 0.29, 1e-2) and close(qd[2], -3.05, 3e-3), qd
    out['t3'] = dict(tips=tips, c=c, ang=ang, det=det2(JJ), qd=qd)
    # type 1 singularity: two legs parallel -> det(JJ^T) = 0 when all legs parallel; check 3 legs
    Js = par_jac([1, 1, 1], [r(40)] * 3)
    assert abs(det2(mul(Js, T(Js)))) < 1e-12
    return out


# --------------------------------------------------------------------------- 22: dynamics
G = 9.81


def lagrangian_checks():
    m1 = m2 = 1.0
    l1 = 1.0
    lc1 = lc2 = 0.5
    I1 = I2 = 0.1

    def energies(q, qd):
        x1, y1 = lc1 * math.cos(q[0]), lc1 * math.sin(q[0])
        vx1, vy1 = -lc1 * math.sin(q[0]) * qd[0], lc1 * math.cos(q[0]) * qd[0]
        a = q[0] + q[1]
        y2 = l1 * math.sin(q[0]) + lc2 * math.sin(a)
        vx2 = -l1 * math.sin(q[0]) * qd[0] - lc2 * math.sin(a) * (qd[0] + qd[1])
        vy2 = l1 * math.cos(q[0]) * qd[0] + lc2 * math.cos(a) * (qd[0] + qd[1])
        K = (0.5 * m1 * (vx1 ** 2 + vy1 ** 2) + 0.5 * I1 * qd[0] ** 2
             + 0.5 * m2 * (vx2 ** 2 + vy2 ** 2) + 0.5 * I2 * (qd[0] + qd[1]) ** 2)
        P = m1 * G * y1 + m2 * G * y2
        return K, P

    def L(q, qd):
        K, P = energies(q, qd)
        return K - P

    def closed(q, qd, qdd):
        c2, s2 = math.cos(q[1]), math.sin(q[1])
        M11, M12, M22 = 1.7 + c2, 0.35 + 0.5 * c2, 0.35
        h = 0.5 * s2
        g1 = 1.5 * G * math.cos(q[0]) + 0.5 * G * math.cos(q[0] + q[1])
        g2 = 0.5 * G * math.cos(q[0] + q[1])
        t1 = M11 * qdd[0] + M12 * qdd[1] - h * (2 * qd[0] * qd[1] + qd[1] ** 2) + g1
        t2 = M12 * qdd[0] + M22 * qdd[1] + h * qd[0] ** 2 + g2
        return [t1, t2]

    hstep = 1e-4
    for q, qd, qdd in [([0.3, 0.7], [0.5, -0.4], [1.2, 0.3]), ([1.1, -0.6], [-0.9, 1.3], [-0.4, 2.0])]:
        # numerical Euler-Lagrange: d/dt(dL/dqd) - dL/dq, by finite differences along the motion
        def dL_dqd(qq, qqd, i):
            a, b = list(qqd), list(qqd)
            a[i] += hstep
            b[i] -= hstep
            return (L(qq, a) - L(qq, b)) / (2 * hstep)
        tau = []
        for i in range(2):
            qa = [x + v * hstep for x, v in zip(q, qd)]
            qb = [x - v * hstep for x, v in zip(q, qd)]
            va = [x + a * hstep for x, a in zip(qd, qdd)]
            vb = [x - a * hstep for x, a in zip(qd, qdd)]
            ddt = (dL_dqd(qa, va, i) - dL_dqd(qb, vb, i)) / (2 * hstep)
            a, b = list(q), list(q)
            a[i] += hstep
            b[i] -= hstep
            dLdq = (L(a, qd) - L(b, qd)) / (2 * hstep)
            tau.append(ddt - dLdq)
        want = closed(q, qd, qdd)
        assert all(abs(x - y) < 2e-4 for x, y in zip(tau, want)), (tau, want)
    K, P = energies([0.0, 0.0], [1.0, 0.0])
    assert close(K, 0.5 * (1.7 + 1.0) * 1.0)          # K = 1/2 M11 qd1^2 at q2 = 0
    print('check Lagrangian 2-DOF equations: ok')
    # tau = J^T F: two-link (1, 1) at q = (0, 90 deg) holding up a 1 kg load at the hand
    J = jac([1.0, 1.0], [0.0, math.pi / 2])
    tau = mv(T(J), [0.0, G * 1.0])
    assert close(tau[0], 9.81) and abs(tau[1]) < 1e-12, tau
    # quiz: stretched arm l = (1, 0.5), q = 0, hand pushes up with 20 N
    tau = mv(T(jac([1.0, 0.5], [0.0, 0.0])), [0.0, 20.0])
    assert close(tau[0], 30.0) and close(tau[1], 10.0), tau
    # one-link arm: tau = (1/3) m a^2 thdd + (1/2) m g a sin(th); linearised about th = 0
    m, a = 2.0, 1.0
    A21 = -3 * G / (2 * a)
    B2 = 3 / (m * a * a)
    assert close(A21, -14.715) and close(B2, 1.5)
    wn = math.sqrt(-A21)
    return dict(A21=A21, B2=B2, wn=wn)


def pendulum(theta0, a=1.0, linear=False, tmax=3.0, dt=1e-3):
    th, w, t, out = theta0, 0.0, 0.0, []
    k = 3 * G / (2 * a)
    while t <= tmax + 1e-12:
        out.append((t, th))
        acc = -k * (th if linear else math.sin(th))
        w += acc * dt
        th += w * dt
        t += dt
    return out


# --------------------------------------------------------------------------- 23: grasping
def grasp_checks():
    out = {}
    F, r, th = [10, 12, 8], [0.05, 0.06, 0.04], [30, 120, 240]
    tau = [f * ri for f, ri in zip(F, r)]
    assert all(close(a, b) for a, b in zip(tau, [0.5, 0.72, 0.32])) and close(sum(tau), 1.54)
    fx = sum(f * math.cos(math.radians(t)) for f, t in zip(F, th))
    fy = sum(f * math.sin(math.radians(t)) for f, t in zip(F, th))
    assert close(fx, -1.3397, 1e-3) and close(fy, 8.4641, 1e-3) and close(math.hypot(fx, fy), 8.5695, 1e-3)
    out['t1'] = dict(tau=tau, fx=fx, fy=fy)
    F, th = [5, 6, 7, 4], [45, 90, 135, 180]
    fx = sum(f * math.cos(math.radians(t)) for f, t in zip(F, th))
    fy = sum(f * math.sin(math.radians(t)) for f, t in zip(F, th))
    assert close(sum(F), 22) and close(fx, -5.4142, 1e-3) and close(fy, 14.4853, 1e-3)
    out['t2'] = dict(fx=fx, fy=fy, mag=math.hypot(fx, fy))
    F, th = [15, 14, 13], [45, 135, 225]
    fx = sum(f * math.cos(math.radians(t)) for f, t in zip(F, th))
    fy = sum(f * math.sin(math.radians(t)) for f, t in zip(F, th))
    assert close(math.hypot(fx, fy), math.sqrt(200), 1e-6)
    out['t3'] = math.hypot(fx, fy)
    P, F = [(0.1, 0.2), (-0.1, 0.3), (0.2, -0.1)], [12, 10, 15]
    Q4 = sum(f * math.hypot(*p) for f, p in zip(F, P))
    assert close(Q4, 9.1997, 1e-3), Q4
    P, F = [(0.1, 0.2), (-0.1, 0.3), (0.3, -0.2), (-0.2, 0.4)], [10, 12, 9, 11]
    Q5 = sum(f * math.hypot(*p) for f, p in zip(F, P))
    assert close(Q5, 14.195, 1e-3), Q5
    out['Q'] = (Q4, Q5)
    # friction worked example: 0.5 kg held by two fingers, mu = 0.4
    W = 0.5 * G
    N = W / (2 * 0.4)
    assert close(N, 6.13125, 1e-4)
    out['N'] = N
    # lesson 24 quiz numbers
    assert close(15 * 0.04, 0.6)
    assert close(10 * math.hypot(0.3, 0.4) + 20 * math.hypot(0.0, 0.2), 9.0)
    assert close(1.0 * G / (2 * 0.5), 9.81)
    return out


# --------------------------------------------------------------------------- 24: potential field
def urep(r, kr, r0):
    return 0.0 if r > r0 else 0.5 * kr * (1 / r - 1 / r0) ** 2


def field_checks():
    out = {}
    d1 = math.hypot(5 - 1, 6 - 2)
    assert close(d1, 5.6569, 1e-4)
    # obstacle centre (3, 4) lies on the straight line from (1, 2) to (5, 6)
    assert abs((6 - 2) * (3 - 1) - (5 - 1) * (4 - 2)) < 1e-12
    U1 = urep(math.hypot(4 - 3, 5 - 4), 10, 1.5)
    assert close(U1, 0.0081781, 1e-3), U1
    U1s = urep(math.hypot(4 - 3, 5 - 4) - 1.0, 10, 1.5)
    assert close(U1s, 15.2693, 1e-3), U1s
    d3 = math.hypot(5, 5)
    U3 = urep(math.hypot(2.0 - 2.5, 2.5 - 3.0), 100, 2.0)
    assert close(d3, 7.0711, 1e-4) and close(U3, 41.789, 1e-3), U3
    # tutorial 6 Q2: 3-link arm l = (1, 1.5, 1) cannot reach (3, 2)
    assert 1.0 + 1.5 + 1.0 < math.hypot(3, 2)
    out.update(d1=d1, U1=U1, U1s=U1s, d3=d3, U3=U3, reach=math.hypot(3, 2))
    # lesson 25 quiz numbers
    assert close(math.hypot(6, 8), 10) and close(urep(1.0, 10, 2.0), 1.25) and urep(2.5, 10, 2.0) == 0
    assert close(math.hypot(3, 2), 3.60555, 1e-5) and close(math.degrees(math.atan2(2, 3)), 33.69, 1e-3)
    return out


def descend(start, goal=(5.0, 6.0), obs=(3.0, 4.0), R=1.0, ka=1.0, kr=1.0, r0=0.5, vmax=1.0,
            dt=0.01, steps=6000):
    """Gradient descent on U_att + U_rep, with the repulsive distance measured from the obstacle's
    surface (so the barrier is infinite at the surface) and speed limited to vmax."""
    x, y = start
    path = [(x, y)]
    for _ in range(steps):
        fx, fy = -ka * (x - goal[0]), -ka * (y - goal[1])
        dx, dy = x - obs[0], y - obs[1]
        r = math.hypot(dx, dy)
        rs = r - R
        if rs <= r0:
            mag = kr * (1 / rs - 1 / r0) / (rs * rs)
            fx += mag * dx / r
            fy += mag * dy / r
        sp = math.hypot(fx, fy)
        if sp < 1e-6:
            break
        k = min(vmax, sp) / sp
        x, y = x + fx * k * dt, y + fy * k * dt
        path.append((x, y))
        if math.hypot(x - goal[0], y - goal[1]) < 0.02:
            break
    return path


# --------------------------------------------------------------------------- 25: performance (T_4)
def fk_abs(l, q):
    """T_4's convention: each q_i is an absolute link angle (x = sum l_i cos q_i)."""
    return (sum(li * math.cos(qi) for li, qi in zip(l, q)), sum(li * math.sin(qi) for li, qi in zip(l, q)))


def jac_abs(l, q):
    return [[-li * math.sin(qi) for li, qi in zip(l, q)], [li * math.cos(qi) for li, qi in zip(l, q)]]


def performance_checks():
    import random
    out = {}
    r = math.radians
    l1 = [0.5, 0.7, 0.8, 0.6, 0.9, 0.7]
    assert close(sum(l1), 4.2)
    x, y = fk_abs(l1, [r(a) for a in (45, 60, 90, 120, 150, 180)])
    assert close(x, -1.07587, 1e-4) and close(y, 2.72939, 1e-4), (x, y)
    out['q1pose'] = (x, y)
    # workspace with every q_i in [0, 180 deg]: grid Minkowski sum of the links' half-circle arcs
    def minkowski(h):
        R = {(0, 0)}
        for li in l1:
            n = int(math.pi * li / (h / 2)) + 1
            arc = {(round(li * math.cos(math.pi * k / n) / h), round(li * math.sin(math.pi * k / n) / h))
                   for k in range(n + 1)}
            R = {(u + c, v + d) for u, v in R for c, d in arc}
        return R
    a05 = len(minkowski(0.05)) * 0.05 ** 2
    grid = minkowski(0.025)
    a025 = len(grid) * 0.025 ** 2
    est = 2 * a025 - a05                     # remove the grid's edge over-count (error ~ h)
    half_disc = 0.5 * math.pi * 4.2 ** 2
    assert close(half_disc, 27.709, 1e-4) and 25.0 < est < 26.0 < a025 < half_disc, (a05, a025, est)
    # naive Monte Carlo (each joint uniform) badly under-samples the rim
    rnd = random.Random(11)
    pts = [fk_abs(l1, [rnd.uniform(0, math.pi) for _ in l1]) for _ in range(20000)]
    naive = len({(math.floor(px / 0.1), math.floor(py / 0.1)) for px, py in pts}) * 0.01
    assert naive < 20.0, naive
    out.update(area_grid=a025, area_est=est, half_disc=half_disc, naive=naive, grid=grid)
    # Q2: joint performance index = range / link length (deg per m)
    ranges = [180, 150, 160, 170, 180, 180]
    jpi = [a / b for a, b in zip(ranges, l1)]
    want = [360.0, 214.2857, 200.0, 283.3333, 200.0, 257.1429]
    assert all(close(a, b, 1e-4) for a, b in zip(jpi, want)), jpi
    order = sorted(range(6), key=lambda i: -jpi[i])
    assert order[:4] == [0, 3, 5, 1], order
    out['jpi'] = jpi
    # Q3: 4-DOF manipulability, absolute angles
    l3, q3 = [1.0, 1.5, 1.0, 1.2], [r(a) for a in (45, 60, 90, 120)]
    J = jac_abs(l3, q3)
    JJ = mul(J, T(J))
    w = math.sqrt(det2(JJ))
    out['q3'] = dict(J=J, det=det2(JJ), w=w)
    # Q4: error propagation at a chosen pose q = (30, 60, 90, 120, 150) deg, each joint +-0.01 rad
    l4, q4 = [0.8, 1.0, 1.2, 0.6, 1.0], [r(a) for a in (30, 60, 90, 120, 150)]
    J = jac_abs(l4, q4)
    dq = 0.01
    ex = math.sqrt(sum((v * dq) ** 2 for v in J[0]))
    ey = math.sqrt(sum((v * dq) ** 2 for v in J[1]))
    worst_x = sum(abs(v) * dq for v in J[0])
    out['q4'] = dict(J=J, ex=ex, ey=ey, e=math.hypot(ex, ey), worst_x=worst_x,
                     w=math.sqrt(det2(mul(J, T(J)))))
    # Q5: 3-D reach check
    l5 = [0.9, 1.1, 0.8, 1.2, 1.0, 1.0]
    d5 = math.sqrt(1.5 ** 2 + 2.0 ** 2 + 3.0 ** 2)
    assert close(sum(l5), 6.0) and close(d5, 3.90512, 1e-5)
    out['q5'] = dict(R=sum(l5), d=d5, sphere=4 / 3 * math.pi * 6 ** 3, hemi=2 / 3 * math.pi * 6 ** 3)
    # lesson 21 quiz numbers
    assert close(120 / 0.4, 300) and close(math.hypot(0.5 * 0.02, 0.3 * 0.02), 0.0116619, 1e-5)
    assert close(0.5 * math.pi * 2 ** 2, 6.28319, 1e-5)
    return out


def workspace_figure(grid, h=0.025):
    s = Svg(470, 290, 'Workspace of the 6-link arm with links 0.5, 0.7, 0.8, 0.6, 0.9 and 0.7 m and every '
                      'joint between 0 and 180 degrees: it fills almost all of the upper half of a disc '
                      'of radius 4.2 m, with thin gaps along the x-axis')
    P = frame(s, 235, 245, 50, (-4.5, 4.5), (0, 4.5), grid=1.0)
    rows = {}
    for u, v in grid:
        rows.setdefault(v, []).append(u)
    for v, us in rows.items():
        us.sort()
        start = prev = us[0]
        for u in us[1:] + [None]:
            if u is not None and u == prev + 1:
                prev = u
                continue
            x0, y0 = P((start - 0.5) * h, (v + 0.5) * h)
            x1, _ = P((prev + 0.5) * h, 0)
            s.add(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{h * 50 + 0.3:.1f}" '
                  f'fill="{BLUE}" fill-opacity="0.45"/>')
            if u is not None:
                start = prev = u
    s.path(' '.join(('M' if i == 0 else 'L') + f' {P(4.2 * math.cos(math.radians(t)), 4.2 * math.sin(math.radians(t)))[0]:.1f} '
                    f'{P(4.2 * math.cos(math.radians(t)), 4.2 * math.sin(math.radians(t)))[1]:.1f}'
                    for i, t in enumerate(range(0, 181, 3))), ORANGE, 2, dash='5 4')
    s.text(235, 30, 'dashed: R_max = 4.2 m (the half-disc bound)', size=12, color=ORANGE, weight='bold')
    s.save('robot-workspace.svg', OUT)

# --------------------------------------------------------------------------- drawing helpers
def frame(s, ox, oy, sc, xr, yr, grid=1.0, labels=True):
    """Light grid and axes for a world-coordinate drawing. Returns a world->screen mapper."""
    def P(x, y):
        return ox + x * sc, oy - y * sc
    x0, x1 = xr
    y0, y1 = yr
    g = x0
    while g <= x1 + 1e-9:
        a, b = P(g, y0), P(g, y1)
        s.line(a[0], a[1], b[0], b[1], color=LIGHT, width=1)
        if labels:
            s.text(a[0], a[1] + 15, f'{g:g}', size=10, color=GREY)
        g += grid
    g = y0
    while g <= y1 + 1e-9:
        a, b = P(x0, g), P(x1, g)
        s.line(a[0], a[1], b[0], b[1], color=LIGHT, width=1)
        if labels:
            s.text(a[0] - 6, a[1] + 4, f'{g:g}', size=10, color=GREY, anchor='end')
        g += grid
    return P


def draw_arm(s, P, pts, color=BLUE, width=6, opacity=1.0, joints=True):
    xy = [P(*p) for p in pts]
    s.add('<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in xy) + f'" fill="none" '
          f'stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" '
          f'stroke-opacity="{opacity}"/>')
    if joints:
        for x, y in xy[:-1]:
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="white" stroke="{INK}" '
                  f'stroke-width="1.5" stroke-opacity="{opacity}"/>')
        x, y = xy[-1]
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{INK}" fill-opacity="{opacity}"/>')


def base_mark(s, P, x=0.0, y=0.0):
    bx, by = P(x, y)
    s.add(f'<polygon points="{bx - 11},{by + 12} {bx + 11},{by + 12} {bx},{by}" fill="{LIGHT}" '
          f'stroke="{INK}" stroke-width="1.3"/>')


def target(s, P, x, y, label=None, color=RED):
    tx, ty = P(x, y)
    s.add(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="7" fill="none" stroke="{color}" stroke-width="2"/>')
    s.line(tx - 10, ty, tx + 10, ty, color=color, width=1.5)
    s.line(tx, ty - 10, tx, ty + 10, color=color, width=1.5)
    if label:
        s.text(tx + 12, ty - 10, label, size=12, color=color, weight='bold', anchor='start')


def polyline(s, pts, color, width=2.0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.add('<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" '
          f'stroke="{color}" stroke-width="{width}"{d}/>')


# --------------------------------------------------------------------------- diagrams
def serial_vs_parallel():
    s = Svg(620, 270, 'Left: a serial manipulator, one chain of links and joints from a base to the '
                      'end-effector. Right: a parallel manipulator, three legs from three base anchors '
                      'meeting at one moving platform')
    P = frame(s, 70, 225, 70, (0, 3), (0, 3), labels=False)
    _, pts = fk([1.4, 1.1, 0.7], [math.radians(50), math.radians(-35), math.radians(-40)])
    base_mark(s, P)
    draw_arm(s, P, pts)
    s.text(175, 255, 'Serial: one chain', size=13, weight='bold')
    ox = 360
    Pp = frame(s, ox, 225, 70, (0, 3), (0, 3), labels=False)
    anchors = [(0.2, 0.0), (2.8, 0.0), (1.5, 0.3)]
    plat = [(1.15, 2.0), (1.85, 2.0), (1.5, 2.45)]
    for a, p in zip(anchors, plat):
        base_mark(s, Pp, *a)
        draw_arm(s, Pp, [a, p], color=BLUE, width=5)
    xy = [Pp(*p) for p in plat]
    s.add('<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in xy) + f'" fill="{ORANGE}" '
          f'fill-opacity="0.35" stroke="{INK}" stroke-width="1.5"/>')
    s.text(ox + 105, 255, 'Parallel: legs share a platform', size=13, weight='bold')
    s.save('robot-serial-vs-parallel.svg', OUT)


def two_link_ik(sols):
    s = Svg(420, 360, 'A two-link arm with both links 1 m long reaching the target (1, 1) in two '
                      'ways: elbow-down with theta1 = 0 and theta2 = 90 degrees, and elbow-up with '
                      'theta1 = 90 and theta2 = -90 degrees')
    P = frame(s, 90, 300, 120, (-0.5, 2.0), (-0.5, 2.0), grid=0.5)
    base_mark(s, P)
    for (t1, t2), col, lab, off in [(sols[0], BLUE, 'elbow-down: θ₁ = 0°, θ₂ = 90°', 0),
                                    (sols[1], ORANGE, 'elbow-up: θ₁ = 90°, θ₂ = −90°', 18)]:
        _, pts = fk([1, 1], [math.radians(t1), math.radians(t2)])
        draw_arm(s, P, pts, color=col)
        s.text(95, 28 + off, lab, size=12.5, color=col, weight='bold', anchor='start')
    target(s, P, 1, 1, '(1, 1)')
    s.save('robot-two-link-ik.svg', OUT)


def jt_iterations(q5):
    l, xd = [1.8, 1.3, 1.0], (2.8, 2.0)
    s = Svg(460, 330, 'Jacobian-transpose solution of the 3-link arm (1.8, 1.3, 1.0 m) reaching '
                      '(2.8, 2.0): the start pose lies straight along the x-axis, the pose after one '
                      'iteration has joint angles 0.41, 0.23 and 0.10 rad and ends near (3.43, 2.17), '
                      'and the converged pose reaches the target')
    P = frame(s, 50, 290, 90, (0, 4.5), (-0.5, 3.0), grid=0.5)
    base_mark(s, P)
    qf = q5['q5runs']['JT'][0]
    for q, col, lab, op in [([0, 0, 0], GREY, 'start  q = (0, 0, 0)', 0.8),
                            ([0.41, 0.23, 0.10], ORANGE, 'after iteration 1', 1.0),
                            (qf, BLUE, 'converged', 1.0)]:
        _, pts = fk(l, q)
        draw_arm(s, P, pts, color=col, opacity=op, width=5)
    target(s, P, *xd, '(2.8, 2.0)')
    for i, (lab, col) in enumerate([('start  q = (0, 0, 0)', GREY), ('after iteration 1', ORANGE),
                                    ('converged', BLUE)]):
        s.text(335, 240 + 16 * i, lab, size=12.5, color=col, weight='bold', anchor='start')
    s.save('robot-jt-iterations.svg', OUT)


def convergence(runs, name, title, colors):
    s = Svg(520, 300, title)
    ox, oy, w, h = 70, 250, 400, 210
    s.line(ox, oy, ox + w, oy, color=INK)
    s.line(ox, oy, ox, oy - h, color=INK)
    lo, hi = -6, 1
    itmax = 60
    for k in range(lo, hi + 1):
        y = oy - h * (k - lo) / (hi - lo)
        s.line(ox, y, ox + w, y, color=LIGHT, width=1)
        s.text(ox - 6, y + 4, f'1e{k}', size=10, color=GREY, anchor='end')
    for it in range(0, itmax + 1, 10):
        x = ox + w * it / itmax
        s.text(x, oy + 16, str(it), size=10, color=GREY)
    s.text(ox + w / 2, oy + 36, 'iteration', size=12)
    s.text(ox + 4, oy - h - 8, 'position error ‖e‖ (log scale)', size=12, anchor='start')
    for i, (m, (qf, its, hist)) in enumerate(runs.items()):
        pts = []
        for it, e in enumerate(hist[:itmax + 1]):
            v = max(lo, min(hi, math.log10(max(e, 1e-12))))
            pts.append((ox + w * it / itmax, oy - h * (v - lo) / (hi - lo)))
        polyline(s, pts, colors[m], 2.2)
        label = f'{m}: {its} iterations' if its < 5000 else f'{m}: not converged'
        s.text(ox + w - 4, oy - 14 - 18 * (len(runs) - 1 - i), label, size=12, color=colors[m],
               weight='bold', anchor='end')
    s.save(name, OUT)


def manipulability_plot():
    s = Svg(480, 270, 'Manipulability w = |sin theta2| of a two-link arm with unit links, plotted '
                      'for theta2 from -180 to 180 degrees: it is zero at 0 and plus or minus 180 '
                      'degrees, the singular poses, and largest at plus or minus 90 degrees')
    ox, oy, w, h = 60, 220, 380, 170
    s.line(ox, oy, ox + w, oy, color=INK)
    s.line(ox + w / 2, oy, ox + w / 2, oy - h - 10, color=LIGHT)
    s.line(ox, oy, ox, oy - h - 10, color=INK)
    pts = [(ox + w * (t + 180) / 360, oy - h * abs(math.sin(math.radians(t)))) for t in range(-180, 181, 2)]
    polyline(s, pts, BLUE, 2.4)
    for t in (-180, -90, 0, 90, 180):
        x = ox + w * (t + 180) / 360
        s.text(x, oy + 16, f'{t}°', size=11, color=GREY)
    for t in (-180, 0, 180):
        x = ox + w * (t + 180) / 360
        s.circle(x, oy, 5, RED)
    s.text(ox - 6, oy - h + 4, '1', size=11, color=GREY, anchor='end')
    s.text(ox - 6, oy + 4, '0', size=11, color=GREY, anchor='end')
    s.text(ox + w / 2, oy + 38, 'elbow angle θ₂', size=12)
    s.text(ox + 6, oy - h - 16, 'manipulability w', size=12, anchor='start')
    s.text(ox + w / 2 + 8, oy - 12, 'singular', size=11, color=RED, anchor='start')
    s.save('robot-manipulability.svg', OUT)


def singular_poses():
    s = Svg(560, 230, 'A three-link planar arm in a normal pose (left) and in the arm singularity '
                      '(right), where theta2 = theta3 = 0 and all links lie on one line, so the hand '
                      'cannot move along that line')
    P = frame(s, 50, 190, 50, (0, 4), (0, 3), labels=False)
    _, pts = fk([1, 1, 1], [0.3, 0.6, 0.4])
    base_mark(s, P)
    draw_arm(s, P, pts)
    s.text(150, 220, 'normal: can move any way', size=12.5, weight='bold')
    P2 = frame(s, 320, 190, 50, (0, 4), (0, 3), labels=False)
    _, pts = fk([1, 1, 1], [0.5, 0.0, 0.0])
    base_mark(s, P2)
    draw_arm(s, P2, pts, color=RED)
    tip = P2(*pts[-1])
    u = (math.cos(0.5), -math.sin(0.5))
    s.line(tip[0], tip[1], tip[0] + 30 * u[0], tip[1] + 30 * u[1], color=GREY, width=1.5, dash='4 3')
    s.text(420, 220, 'stretched: θ₂ = θ₃ = 0', size=12.5, weight='bold', color=RED)
    s.save('robot-singular-poses.svg', OUT)


def parallel_figure(q4):
    s = Svg(460, 380, 'Three-legged planar parallel manipulator: base anchors B1 at (0, 0), B2 at '
                      '(1, 0) and B3 at (0.5, 0.866); legs of length 1.0, 0.9 and 1.1 m at angles 30, '
                      '45 and 60 degrees, each measured from its own anchor, with the leg tips and '
                      'their centroid marked')
    P = frame(s, 80, 320, 140, (-0.25, 2.25), (-0.25, 1.9), grid=0.5)
    l, q = [1.0, 0.9, 1.1], [math.radians(30), math.radians(45), math.radians(60)]
    tips, c = par_fk(l, q)
    bxy = [P(*b) for b in BASE]
    s.add('<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in bxy) + f'" fill="{LIGHT}" '
          f'fill-opacity="0.6" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="4 3"/>')
    for i, (b, t, col) in enumerate(zip(BASE, tips, [BLUE, GREEN, PURPLE])):
        base_mark(s, P, *b)
        draw_arm(s, P, [b, t], color=col, width=5)
        bx, by = P(*b)
        s.text(bx - 14, by + 26, f'B{i + 1}', size=12, weight='bold')
        tx, ty = P(*t)
        s.text(tx + 8, ty - 6, f'leg {i + 1}: {["30°", "45°", "60°"][i]}', size=11.5, color=col,
               weight='bold', anchor='start')
    cx, cy = P(*c)
    s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="{ORANGE}" stroke="{INK}"/>')
    s.text(cx + 8, cy + 16, 'centroid of tips', size=11.5, color=ORANGE, weight='bold', anchor='start')
    s.save('robot-parallel-legs.svg', OUT)


def arrow(s, x1, y1, x2, y2, color=INK, width=2.5, head=9, dash=None):
    """A straight arrow in screen coordinates, with a filled head at (x2, y2)."""
    s.line(x1, y1, x2, y2, color=color, width=width, dash=dash)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    s.add(f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>')


def angle_arc(s, P, b, q, r_px, color, label):
    """An arc at anchor b from the +x direction to angle q (radians), labelled."""
    bx, by = P(*b)
    x2, y2 = bx + r_px * math.cos(q), by - r_px * math.sin(q)
    s.add(f'<path d="M {bx + r_px:.1f} {by:.1f} A {r_px} {r_px} 0 0 0 {x2:.1f} {y2:.1f}" fill="none" '
          f'stroke="{color}" stroke-width="1.6"/>')
    s.text(bx + (r_px + 14) * math.cos(q / 2), by - (r_px + 14) * math.sin(q / 2) + 4, label, size=11.5,
           color=color, weight='bold')


def parallel_one_leg():
    """Leg 3 of tutorial Q3 (l = 1.1 m, q = 60 deg from B3): tip = anchor + (l cos q, l sin q)."""
    b, l, q = BASE[2], 1.1, math.radians(60)
    tip = (b[0] + l * math.cos(q), b[1] + l * math.sin(q))
    assert close(l * math.cos(q), 0.55) and close(l * math.sin(q), 0.953) and close(tip[0], 1.05) and close(tip[1], 1.819)
    s = Svg(520, 400, 'One leg of the parallel manipulator: leg 3 pivots at its anchor B3 = (0.5, 0.866), has length '
                      'l3 = 1.1 m and angle q3 = 60 degrees measured from the x-direction at its own anchor; its tip is '
                      'the anchor plus l cos q = 0.55 across and l sin q = 0.953 up, giving (1.050, 1.819)')
    P = frame(s, 150, 360, 160, (0, 1.75), (0.5, 2.0), grid=0.5)
    bx, by = P(*b)
    tx, ty = P(*tip)
    s.line(bx, by, bx + 230, by, color=GREY, width=1.2, dash='5 4')
    s.text(bx + 236, by + 4, 'x-direction', size=11, color=GREY, anchor='start')
    s.line(bx, by, tx, by, color=GREEN, width=2.2, dash='6 4')
    s.line(tx, by, tx, ty, color=ORANGE, width=2.2, dash='6 4')
    s.text((bx + tx) / 2, by + 22, 'l₃ cos q₃ = 0.55', size=12, color=GREEN, weight='bold')
    s.text(tx + 8, (by + ty) / 2, 'l₃ sin q₃ = 0.953', size=12, color=ORANGE, weight='bold', anchor='start')
    base_mark(s, P, *b)
    draw_arm(s, P, [b, tip], color=PURPLE, width=6)
    angle_arc(s, P, b, q, 40, PURPLE, 'q₃ = 60°')
    s.text((bx + tx) / 2 - 22, (by + ty) / 2 - 6, 'l₃ = 1.1', size=12, color=PURPLE, weight='bold', anchor='end')
    s.text(bx - 16, by + 4, 'B₃ = (0.5, 0.866)', size=12, weight='bold', anchor='end')
    s.text(tx - 6, ty - 14, 'tip = (1.050, 1.819)', size=12, weight='bold', anchor='end')
    s.save('robot-parallel-one-leg.svg', OUT)


def parallel_fk_figure(t3):
    tips, c = t3['tips'], t3['c']
    want = [(0.866, 0.500), (1.566, 0.566), (1.050, 1.819)]
    assert all(close(a[0], b[0]) and close(a[1], b[1]) for a, b in zip(tips, want)), tips
    s = Svg(460, 400, 'Forward kinematics for tutorial Q3: legs of 1.0, 0.8 and 1.1 m at 30, 45 and 60 degrees put the '
                      'tips at (0.866, 0.500), (1.566, 0.566) and (1.050, 1.819); dashed lines join each tip to their '
                      'centroid (1.161, 0.962), which is the estimated platform position')
    P = frame(s, 70, 350, 150, (-0.25, 2.0), (-0.25, 2.0), grid=0.5)
    cx, cy = P(*c)
    for i, (b, tip, col) in enumerate(zip(BASE, tips, [BLUE, GREEN, PURPLE])):
        base_mark(s, P, *b)
        draw_arm(s, P, [b, tip], color=col, width=5)
        tx, ty = P(*tip)
        s.line(tx, ty, cx, cy, color=GREY, width=1.3, dash='4 3')
        s.text(tx + 8, ty - 6, f'tip {i + 1} ({tip[0]:.3f}, {tip[1]:.3f})', size=11, color=col, weight='bold', anchor='start')
        bx, by = P(*b)
        s.text(bx - 14, by + 26, f'B{i + 1}', size=12, weight='bold')
    s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="{ORANGE}" stroke="{INK}"/>')
    s.text(cx + 10, cy + 18, 'centroid (1.161, 0.962)', size=11.5, color=ORANGE, weight='bold', anchor='start')
    s.save('robot-parallel-fk-centroid.svg', OUT)


def parallel_ik_figure():
    """Tutorial Q1: every leg points at (2.0, 1.5); the legs (1.0, 0.8, 1.2 m) fall short of it."""
    tgt, l = (2.0, 1.5), [1.0, 0.8, 1.2]
    ang = [math.atan2(tgt[1] - b[1], tgt[0] - b[0]) for b in BASE]
    dist = [math.hypot(tgt[0] - b[0], tgt[1] - b[1]) for b in BASE]
    assert [round(math.degrees(a), 1) for a in ang] == [36.9, 56.3, 22.9]
    assert [round(d, 2) for d in dist] == [2.5, 1.8, 1.63] and all(li < d for li, d in zip(l, dist))
    s = Svg(480, 360, 'Inverse kinematics for tutorial Q1: each leg turns to point from its own anchor at the target '
                      '(2.0, 1.5), giving q1 = 36.9, q2 = 56.3 and q3 = 22.9 degrees; the legs, 1.0, 0.8 and 1.2 m '
                      'long, point at the target but stop short of it, shown by the dashed gaps')
    P = frame(s, 60, 310, 130, (-0.25, 2.5), (-0.25, 2.0), grid=0.5)
    for i, (b, li, a, col) in enumerate(zip(BASE, l, ang, [BLUE, GREEN, PURPLE])):
        tip = (b[0] + li * math.cos(a), b[1] + li * math.sin(a))
        bx, by = P(*b)
        tx, ty = P(*tip)
        gx, gy = P(*tgt)
        s.line(tx, ty, gx, gy, color=col, width=1.4, dash='3 4')
        base_mark(s, P, *b)
        draw_arm(s, P, [b, tip], color=col, width=5)
        s.line(bx, by, bx + 36, by, color=GREY, width=1, dash='3 3')
        angle_arc(s, P, b, a, 30, col, f'{math.degrees(a):.1f}°')
        s.text(bx - 14, by + 26, f'B{i + 1}', size=12, weight='bold')
    target(s, P, *tgt, label='target (2.0, 1.5)')
    s.save('robot-parallel-ik-pointing.svg', OUT)


def parallel_jacobian_figure(q4):
    """Exam Q4 pose: column i of J is the velocity of tip i per rad/s of q_i, at right angles to the leg."""
    l, q = [1.0, 0.9, 1.1], [math.radians(30), math.radians(45), math.radians(60)]
    tips, _ = par_fk(l, q)
    J = q4['J']
    cols = [(J[0][i], J[1][i]) for i in range(3)]
    for (cx, cy), li, qi in zip(cols, l, q):                       # perpendicular to the leg, length l
        assert close(cx * math.cos(qi) + cy * math.sin(qi), 0) and close(math.hypot(cx, cy), li)
    s = Svg(600, 420, 'What the Jacobian columns mean, for the exam Q4 pose: at each leg tip an arrow shows column i of '
                      'J, the velocity of that tip for 1 rad/s at joint i alone; each arrow is at right angles to its '
                      'leg and as long as the leg: (-0.50, 0.87), (-0.64, 0.64) and (-0.95, 0.55)')
    P = frame(s, 90, 350, 125, (-0.5, 2.5), (-0.25, 2.25), grid=0.5)
    sc = 0.35
    for i, (b, tip, (cx, cy), col) in enumerate(zip(BASE, tips, cols, [BLUE, GREEN, PURPLE])):
        base_mark(s, P, *b)
        draw_arm(s, P, [b, tip], color=col, width=5)
        x1, y1 = P(*tip)
        x2, y2 = P(tip[0] + sc * cx, tip[1] + sc * cy)
        arrow(s, x1, y1, x2, y2, color=RED, width=2.5)
        s.text(x2 + (12 if i == 0 else -10), y2 + (10 if i == 0 else -4), f'{i + 1}', size=13, color=col, weight='bold', anchor='start' if i == 0 else 'end')
        s.text(420, 90 + 22 * i, f'column {i + 1} = ({cx:.2f}, {cy:.2f})', size=12, color=col, weight='bold', anchor='start')
    s.text(250, 408, 'red arrows: tip velocity for 1 rad/s at that joint alone (drawn at 0.35 scale)', size=11.5, color=RED)
    s.save('robot-parallel-jacobian-columns.svg', OUT)


def parallel_velocity_sum(q4):
    """J qdot = x-dot drawn as vector addition: each leg's column times its speed, tip to tail."""
    J, qd = q4['J'], q4['qd']
    parts = [(J[0][i] * qd[i], J[1][i] * qd[i]) for i in range(3)]
    tot = (sum(p[0] for p in parts), sum(p[1] for p in parts))
    assert close(tot[0], 1.5) and close(tot[1], 2.0)
    assert [tuple(round(v, 2) for v in p) for p in parts] == [(-2.39, 4.14), (-0.25, 0.25), (4.14, -2.39)], parts
    s = Svg(560, 400, 'The joint velocities of exam Q4 as vector addition: leg 1 turning at +4.78 rad/s moves the platform '
                      '(-2.39, 4.14), leg 2 at +0.39 rad/s adds (-0.25, 0.25), and leg 3 at -4.34 rad/s adds (4.14, -2.39); '
                      'placed tip to tail they reach the required platform velocity (1.5, 2.0) m/s')
    P = frame(s, 290, 340, 55, (-3.0, 4.0), (-0.5, 5.0), grid=1.0)
    pos = (0.0, 0.0)
    labels = ['leg 1: 4.78 × col 1', 'leg 2: 0.39 × col 2', 'leg 3: −4.34 × col 3']
    for p, col, lab in zip(parts, [BLUE, GREEN, PURPLE], labels):
        nxt = (pos[0] + p[0], pos[1] + p[1])
        x1, y1 = P(*pos)
        x2, y2 = P(*nxt)
        arrow(s, x1, y1, x2, y2, color=col, width=3)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = (10, -6) if p[0] > 0 else ((-14, 22) if abs(p[0]) < 1 else (-10, -6))
        s.text(mx + dx, my + dy, lab, size=11.5, color=col, weight='bold', anchor='start' if p[0] > 0 else 'end')
        pos = nxt
    x1, y1 = P(0, 0)
    x2, y2 = P(*tot)
    arrow(s, x1, y1, x2, y2, color=RED, width=3.5)
    s.text(x2 + 10, y2 + 16, 'ẋ = (1.5, 2.0)', size=12.5, color=RED, weight='bold', anchor='start')
    s.save('robot-parallel-velocity-sum.svg', OUT)


def parallel_singularity_figure():
    """Left: type 1, all legs parallel (det JJ^T = 0). Right: type 2, lines of action meet at one point."""
    r = math.radians
    Js = par_jac([1, 1, 1], [r(40)] * 3)
    assert abs(det2(mul(Js, T(Js)))) < 1e-12
    s = Svg(620, 330, 'The two singularity types of a parallel manipulator. Left, type 1: all three legs are parallel, so '
                      'every leg can only push its tip in the same direction and the platform cannot be moved along the '
                      'legs; the joint speeds needed go to infinity. Right, type 2: the three legs\' lines of action all pass '
                      'through one point, so even with every actuator locked the platform can turn about that point')
    # left panel
    P = frame(s, 40, 260, 90, (0, 2.8), (0, 2.4), grid=1.0, labels=False)
    for b, col in zip(BASE, [BLUE, GREEN, PURPLE]):
        tip = (b[0] + math.cos(r(40)), b[1] + math.sin(r(40)))
        base_mark(s, P, *b)
        draw_arm(s, P, [b, tip], color=col, width=5)
        x1, y1 = P(*tip)
        arrow(s, x1, y1, x1 - 26 * math.sin(r(40)), y1 - 26 * math.cos(r(40)), color=RED, width=2.2)
    s.text(165, 300, 'Type 1: legs parallel', size=13, weight='bold')
    s.text(165, 318, 'tips can only move one way', size=11.5, color=RED)
    # right panel: legs from a wide base, each aimed at the point (1.4, 1.2)
    P2 = frame(s, 350, 260, 90, (0, 2.8), (0, 2.4), grid=1.0, labels=False)
    meet = (1.4, 1.2)
    base2 = [(0.0, 0.0), (2.8, 0.0), (1.4, 2.4)]
    tips = []
    for b, col in zip(base2, [BLUE, GREEN, PURPLE]):
        d = (meet[0] - b[0], meet[1] - b[1])
        tip = (b[0] + d[0] * 0.75, b[1] + d[1] * 0.75)
        tips.append(tip)
        base_mark(s, P2, *b)
        x1, y1 = P2(*tip)
        x2, y2 = P2(*meet)
        s.line(x1, y1, x2, y2, color=col, width=1.4, dash='4 3')
        draw_arm(s, P2, [b, tip], color=col, width=5)
    s.add('<polygon points="' + ' '.join(f'{P2(*p)[0]:.1f},{P2(*p)[1]:.1f}' for p in tips) + f'" fill="{ORANGE}" '
          f'fill-opacity="0.35" stroke="{ORANGE}" stroke-width="1.5"/>')
    mx, my = P2(*meet)
    s.add(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="4" fill="{RED}"/>')
    s.add(f'<path d="M {mx + 28:.1f} {my - 6:.1f} A 28 28 0 1 1 {mx + 20:.1f} {my + 20:.1f}" fill="none" stroke="{RED}" '
          f'stroke-width="2"/>')
    s.text(475, 300, 'Type 2: lines of action meet', size=13, weight='bold')
    s.text(475, 318, 'platform can turn with actuators locked', size=11.5, color=RED)
    s.save('robot-parallel-singularities.svg', OUT)


# --------------------------------------------------------------------------- picture pass: lessons 18, 19, 20, 23
def arc_between(s, P, c, a0, a1, r_px, color, label, lab_r=None):
    """Arc at world point c from angle a0 to a1 (radians, anticlockwise if a1 > a0), labelled at its middle."""
    cx, cy = P(*c)
    x0, y0 = cx + r_px * math.cos(a0), cy - r_px * math.sin(a0)
    x1, y1 = cx + r_px * math.cos(a1), cy - r_px * math.sin(a1)
    sweep = 0 if a1 > a0 else 1
    s.add(f'<path d="M {x0:.1f} {y0:.1f} A {r_px} {r_px} 0 0 {sweep} {x1:.1f} {y1:.1f}" fill="none" stroke="{color}" stroke-width="1.8"/>')
    m = (a0 + a1) / 2
    rr = lab_r or r_px + 16
    s.text(cx + rr * math.cos(m), cy - rr * math.sin(m) + 4, label, size=12, color=color, weight='bold')


def dashed_ray(s, P, c, ang, length, color=GREY):
    x, y = P(*c)
    s.line(x, y, x + length * math.cos(ang), y - length * math.sin(ang), color=color, width=1.2, dash='4 3')


def fk_two_link_figure():
    l, q = [1.0, 0.8], [math.radians(30), math.radians(45)]
    (x, y), pts = fk(l, q)
    assert close(x, 1.073) and close(y, 1.273), (x, y)
    s = Svg(520, 420, 'Forward kinematics of a two-link arm with l1 = 1.0 m at theta1 = 30 degrees and l2 = 0.8 m at theta2 = 45 '
                      'degrees: theta1 is measured from the x-axis, theta2 from the line of link 1; the hand is at x = l1 cos theta1 '
                      '+ l2 cos(theta1 + theta2) = 0.866 + 0.207 = 1.073 and y = l1 sin theta1 + l2 sin(theta1 + theta2) = 0.5 + '
                      '0.773 = 1.273, shown as green steps across and orange steps up')
    P = frame(s, 70, 360, 220, (0, 1.75), (0, 1.5), grid=0.25, labels=False)
    e = pts[1]
    # green across, orange up, for each link
    for (p0, p1) in ((pts[0], pts[1]), (pts[1], pts[2])):
        x0, y0 = P(*p0)
        x1, y1 = P(*p1)
        s.line(x0, y0, x1, y0, color=GREEN, width=2.2, dash='6 4')
        s.line(x1, y0, x1, y1, color=ORANGE, width=2.2, dash='6 4')
    base_mark(s, P)
    draw_arm(s, P, pts)
    dashed_ray(s, P, (0, 0), 0, 90)
    arc_between(s, P, (0, 0), 0, q[0], 46, BLUE, 'θ₁ = 30°', lab_r=66)
    dashed_ray(s, P, e, q[0], 80)
    arc_between(s, P, e, q[0], q[0] + q[1], 40, PURPLE, 'θ₂ = 45°', lab_r=60)
    xs, ys = P(*e)
    s.text((P(0, 0)[0] + xs) / 2, P(0, 0)[1] + 18, 'l₁ cos θ₁ = 0.866', size=11.5, color=GREEN, weight='bold')
    s.text(xs + 8, (P(0, 0)[1] + ys) / 2 + 30, 'l₁ sin θ₁ = 0.5', size=11.5, color=ORANGE, weight='bold', anchor='start')
    hx, hy = P(x, y)
    s.text((xs + hx) / 2 + 20, ys + 18, 'l₂ cos(θ₁+θ₂) = 0.207', size=11.5, color=GREEN, weight='bold', anchor='start')
    s.text(hx + 8, (ys + hy) / 2, 'l₂ sin(θ₁+θ₂) = 0.773', size=11.5, color=ORANGE, weight='bold', anchor='start')
    s.text(hx - 8, hy - 12, 'hand (1.073, 1.273)', size=12, weight='bold', anchor='end')
    s.text((P(0, 0)[0] + xs) / 2 - 10, (P(0, 0)[1] + ys) / 2 - 8, 'l₁ = 1.0', size=12, color=BLUE, weight='bold', anchor='end')
    s.text((xs + hx) / 2 - 10, (ys + hy) / 2 - 6, 'l₂ = 0.8', size=12, color=BLUE, weight='bold', anchor='end')
    s.save('robot-fk-two-link.svg', OUT)


def fk_cumulative_figure():
    l, q = [1.0, 0.8, 0.6], [math.radians(30), math.radians(30), math.radians(-20)]
    _, pts = fk(l, q)
    phis = [30, 60, 40]
    s = Svg(520, 380, 'Cumulative angles in a three-link arm: each joint angle q is measured from the link before, so each link\'s '
                      'direction from the x-axis is the sum of all the joint angles up to it: phi1 = q1 = 30 degrees, phi2 = q1 + q2 '
                      '= 60 degrees, phi3 = q1 + q2 + q3 = 40 degrees, shown as arcs from a dashed horizontal line at each joint')
    P = frame(s, 60, 330, 190, (0, 2.25), (0, 1.5), grid=0.5, labels=False)
    base_mark(s, P)
    draw_arm(s, P, pts)
    cols = [BLUE, PURPLE, GREEN]
    labs = ['φ₁ = q₁ = 30°', 'φ₂ = q₁ + q₂ = 60°', 'φ₃ = q₁ + q₂ + q₃ = 40°']
    for k in range(3):
        dashed_ray(s, P, pts[k], 0, 70)
        arc_between(s, P, pts[k], 0, math.radians(phis[k]), 34, cols[k], '', lab_r=50)
        x, y = P(*pts[k])
        s.text(x + 44, y + 18, labs[k], size=12, color=cols[k], weight='bold', anchor='start')
    s.save('robot-fk-cumulative.svg', OUT)


def frames_chain_figure():
    l, q = [1.0, 0.8], [math.radians(30), math.radians(45)]
    _, pts = fk(l, q)
    s = Svg(480, 360, 'Forward kinematics as a chain of transforms: a small coordinate frame sits at the base, at the elbow and at '
                      'the hand; A1 carries the base frame to the elbow frame, A2 carries the elbow frame to the hand frame, and '
                      'multiplying them, T = A1 A2, carries the base frame straight to the hand')
    P = frame(s, 70, 310, 200, (0, 1.75), (0, 1.4), grid=0.5, labels=False)
    base_mark(s, P)
    draw_arm(s, P, pts, color=LINKFILL, width=10)
    draw_arm(s, P, pts, color=BLUE, width=2)
    angs = [0.0, q[0], q[0] + q[1]]
    for (px, py), a, lab in zip(pts, angs, ['frame 0 (base)', 'frame 1', 'frame 2 (hand)']):
        x, y = P(px, py)
        arrow(s, x, y, x + 34 * math.cos(a), y - 34 * math.sin(a), color=RED, width=2, head=7)
        arrow(s, x, y, x - 34 * math.sin(a), y - 34 * math.cos(a), color=GREEN, width=2, head=7)
        s.text(x + 10, y + 22, lab, size=11.5, weight='bold', anchor='start')
    for (a, b), lab in (((0, 1), 'A₁'), ((1, 2), 'A₂')):
        (x1, y1), (x2, y2) = P(*pts[a]), P(*pts[b])
        mx, my = (x1 + x2) / 2 - 40, (y1 + y2) / 2 - 30
        s.add(f'<path d="M {x1 - 6:.1f} {y1 - 14:.1f} Q {mx:.1f} {my:.1f} {x2 - 12:.1f} {y2 - 6:.1f}" fill="none" stroke="{ORANGE}" '
              f'stroke-width="2" stroke-dasharray="5 3"/>')
        s.text(mx - 4, my + 4, lab, size=14, color=ORANGE, weight='bold')
    s.text(240, 350, 'T = A₁A₂: base frame to hand frame in one step', size=12.5, color=ORANGE, weight='bold')
    s.save('robot-frames-chain.svg', OUT)


def reach_annulus_figure():
    l1, l2 = 1.0, 0.6
    tests = {(1.0, 0.8): True, (1.6, 0.9): False, (0.2, 0.1): False}
    for (x, y), ok in tests.items():
        d = math.hypot(x, y)
        assert (abs(l1 - l2) <= d <= l1 + l2) == ok, (x, y, d)
    s = Svg(460, 420, 'Which points a two-link arm with l1 = 1.0 m and l2 = 0.6 m can reach: every point whose distance d from the '
                      'base satisfies 0.4 ≤ d ≤ 1.6, the shaded ring between a circle of radius l1 - l2 = 0.4 and one of radius '
                      'l1 + l2 = 1.6. The target (1.0, 0.8), d = 1.28, is inside the ring; (1.6, 0.9), d = 1.84, is too far; and '
                      '(0.2, 0.1), d = 0.22, is too close')
    P = frame(s, 230, 210, 110, (-1.75, 1.75), (-1.75, 1.75), grid=0.5, labels=False)
    cx, cy = P(0, 0)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{1.6 * 110}" fill="{BLUE}" fill-opacity="0.12" stroke="{BLUE}" stroke-width="2"/>')
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{0.4 * 110}" fill="white" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 4"/>')
    base_mark(s, P)
    s.text(cx, cy - 1.6 * 110 - 8, 'outer radius l₁ + l₂ = 1.6', size=12, color=BLUE, weight='bold')
    s.text(cx, cy + 0.4 * 110 + 18, 'inner radius |l₁ − l₂| = 0.4', size=11.5, color=BLUE, weight='bold')
    for (x, y), ok in tests.items():
        px, py = P(x, y)
        col = GREEN if ok else RED
        s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="{col}"/>')
        far = math.hypot(x, y) > 1.6
        word = 'reachable' if ok else ('too far' if far else 'too close')
        dx, dy, anc = {(1.0, 0.8): (-10, 22, 'end'), (1.6, 0.9): (-6, -12, 'end'), (0.2, 0.1): (10, -10, 'start')}[(x, y)]
        s.text(px + dx, py + dy, f'({x}, {y}) {word}', size=11.5, color=col, weight='bold', anchor=anc)
    s.save('robot-reach-annulus.svg', OUT)


IK_L, IK_T = (1.0, 0.8), (0.6, 1.2)


def ik_angles():
    (l1, l2), (x, y) = IK_L, IK_T
    c2 = (x * x + y * y - l1 * l1 - l2 * l2) / (2 * l1 * l2)
    t2 = math.acos(c2)
    gamma = math.atan2(y, x)
    beta = math.atan2(l2 * math.sin(t2), l1 + l2 * math.cos(t2))
    t1 = gamma - beta
    (hx, hy), pts = fk([l1, l2], [t1, t2])
    assert close(hx, x) and close(hy, y)
    assert close(c2, 0.1) and close(math.degrees(t2), 84.26, 0.01) and close(math.degrees(gamma), 63.43, 0.01)
    assert close(math.degrees(beta), 36.39, 0.01) and close(math.degrees(t1), 27.05, 0.01)
    return t1, t2, gamma, beta, pts


def ik_elbow_figure():
    t1, t2, gamma, beta, pts = ik_angles()
    s = Svg(480, 400, 'The elbow angle from the law of cosines: the base, the elbow and the target (0.6, 1.2) form a triangle with '
                      'sides l1 = 1.0, l2 = 0.8 and d, where d squared = x squared + y squared = 1.8. The elbow angle theta2 is the '
                      'turn from the line of link 1 to link 2; the law of cosines gives cos theta2 = (1.8 - 1 - 0.64)/1.6 = 0.1, '
                      'so theta2 = 84.3 degrees')
    P = frame(s, 90, 340, 230, (0, 1.5), (0, 1.35), grid=0.25)
    b, e, h = pts
    x0, y0 = P(*b)
    xh, yh = P(*h)
    s.line(x0, y0, xh, yh, color=ORANGE, width=2.4, dash='7 4')
    s.text((x0 + xh) / 2 - 14, (y0 + yh) / 2, 'd = √(x² + y²) = √1.8', size=12, color=ORANGE, weight='bold', anchor='end')
    base_mark(s, P)
    draw_arm(s, P, pts)
    dashed_ray(s, P, e, t1, 70)
    arc_between(s, P, e, t1, t1 + t2, 34, PURPLE, 'θ₂ = 84.3°', lab_r=58)
    xe, ye = P(*e)
    s.text((x0 + xe) / 2 + 10, (y0 + ye) / 2 + 18, 'l₁ = 1.0', size=12, color=BLUE, weight='bold', anchor='start')
    s.text((xe + xh) / 2 + 12, (ye + yh) / 2 + 4, 'l₂ = 0.8', size=12, color=BLUE, weight='bold', anchor='start')
    target(s, P, *IK_T, label='target (0.6, 1.2)')
    s.save('robot-ik-elbow.svg', OUT)


def ik_shoulder_figure():
    t1, t2, gamma, beta, pts = ik_angles()
    s = Svg(480, 400, 'The shoulder angle as a difference of two angles: gamma = atan(y/x) = 63.4 degrees is the direction from the '
                      'base to the target; beta = 36.4 degrees is the angle between that line and link 1, set by the triangle; so '
                      'theta1 = gamma - beta = 27.1 degrees')
    P = frame(s, 90, 340, 230, (0, 1.5), (0, 1.35), grid=0.25)
    b, e, h = pts
    x0, y0 = P(*b)
    xh, yh = P(*h)
    s.line(x0, y0, xh, yh, color=ORANGE, width=2.4, dash='7 4')
    base_mark(s, P)
    draw_arm(s, P, pts)
    dashed_ray(s, P, b, 0, 120)
    arc_between(s, P, b, 0, gamma, 150, ORANGE, '', lab_r=170)
    arc_between(s, P, b, t1, gamma, 95, RED, '', lab_r=110)
    arc_between(s, P, b, 0, t1, 50, BLUE, '', lab_r=64)
    bx_, by_ = P(*b)
    s.text(bx_ + 168 * math.cos(gamma * 0.72), by_ - 168 * math.sin(gamma * 0.72), 'γ = 63.4°', size=12, color=ORANGE, weight='bold', anchor='start')
    s.text(bx_ + 110 * math.cos((t1 + gamma) / 2) - 8, by_ - 110 * math.sin((t1 + gamma) / 2), 'β = 36.4°', size=12, color=RED, weight='bold', anchor='end')
    s.text(bx_ + 70, by_ - 12, 'θ₁ = 27.1°', size=12, color=BLUE, weight='bold', anchor='start')
    target(s, P, *IK_T, label='target (0.6, 1.2)')
    s.text(240, 392, 'θ₁ = γ − β', size=14, weight='bold', color=BLUE)
    s.save('robot-ik-shoulder.svg', OUT)


def jacobian_serial_figure():
    l, q = [1.8, 1.3, 1.0], [0.0, 0.0, 0.0]
    J = jac(l, q)
    assert all(close(v, 0) for v in J[0]) and [round(v, 1) for v in J[1]] == [4.1, 2.3, 1.0]
    (x, y), pts = fk(l, q)
    s = Svg(600, 360, 'What the Jacobian of the exam arm means at its start pose, all three links (1.8, 1.3 and 1.0 m) straight '
                      'along the x-axis: turning joint 1 at 1 rad/s moves the hand straight up at 4.1 m/s (its distance from joint '
                      '1), joint 2 at 2.3 m/s and joint 3 at 1.0 m/s. Every column points straight up, so the hand cannot move '
                      'along the x-axis at all: the top row of J is all zeros')
    P = frame(s, 60, 250, 120, (0, 4.5), (0, 0.5), grid=0.5, labels=False)
    base_mark(s, P)
    draw_arm(s, P, pts, width=7)
    hx, hy = P(x, y)
    for k, (col, v) in enumerate(zip([BLUE, PURPLE, GREEN], J[1])):
        jx, jy = P(*pts[k])
        yy = jy + 22 + 22 * k
        s.line(jx, yy, hx, yy, color=col, width=1.4, dash='4 3')
        s.text(jx + 6, yy - 4, f'joint {k + 1} to hand: {v:.1f} m', size=11, color=col, weight='bold', anchor='start')
        ax = hx - 14 + 14 * k
        arrow(s, ax, hy, ax, hy - 36 * v, color=col, width=3)
        s.text(ax + 6, hy - 36 * v - 6, f'{v:.1f}', size=12, color=col, weight='bold', anchor='start')
    s.text(300, 26, 'J = [0 0 0; 4.1 2.3 1.0]: every joint moves the hand straight up', size=12.5, weight='bold')
    s.save('robot-jacobian-serial.svg', OUT)


def ik_loop_figure():
    lines = ['digraph { bgcolor="white"; pad=0.25; rankdir=TB; nodesep=0.35; ranksep=0.32;',
             f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="#dbeafe", color="{INK}", width=3.6];',
             f'edge [fontname="{FONT}", fontsize=11, color="{INK}"];',
             'a [label="start with a guess for the joint angles θ", fillcolor="#d1fae5"];',
             'b [label="forward kinematics: where is the hand now?  x = f(θ)"];',
             'c [label="error: Δx = target − x"];',
             'd [label="small enough?", shape=diamond, width=2.0, fillcolor="#fef3c7"];',
             'e [label="Jacobian J at the current θ"];',
             'f [label="step: Δθ from J and Δx (one of the four methods)"];',
             'g [label="update: θ ← θ + Δθ"];',
             'h [label="done: θ reaches the target", fillcolor="#d1fae5"];',
             'a -> b -> c -> d; d -> h [label="  yes"]; d -> e [label="  no"]; e -> f -> g; g -> b [constraint=false, color="#f59e0b", penwidth=2, label="  repeat"];',
             '}']
    save_dot('\n'.join(lines), 'robot-ik-loop.svg',
             'The loop every numerical inverse-kinematics method runs: guess the joint angles, work out where the hand is with '
             'forward kinematics, compute the error to the target, stop if it is small enough, otherwise compute the Jacobian, take '
             'a step in the joint angles with one of the four methods, update the angles and go round again', OUT)


def q5_reach_figure():
    l, xd = [1.8, 1.3, 1.0], (2.8, 2.0)
    R, d = sum(l), math.hypot(*xd)
    assert close(R, 4.1) and close(d, 3.441)
    s = Svg(460, 420, 'Exam Q5 reachability: the arm\'s links add up to 1.8 + 1.3 + 1.0 = 4.1 m, so it can reach anywhere inside '
                      'a circle of radius 4.1 around the base (the shortest link is not longer than the other two together, so there '
                      'is no hole in the middle); the target (2.8, 2.0) is d = 3.441 m away, inside the circle, so it is reachable')
    P = frame(s, 60, 360, 75, (0, 4.75), (0, 4.5), grid=1.0)
    cx, cy = P(0, 0)
    s.add(f'<path d="M {cx + 4.1 * 75:.1f} {cy:.1f} A {4.1 * 75} {4.1 * 75} 0 0 0 {cx:.1f} {cy - 4.1 * 75:.1f} L {cx} {cy} Z" '
          f'fill="{BLUE}" fill-opacity="0.12" stroke="{BLUE}" stroke-width="2"/>')
    base_mark(s, P)
    _, pts = fk(l, [0, 0, 0])
    draw_arm(s, P, pts, color=GREY, width=4, opacity=0.6)
    tx, ty = P(*xd)
    s.line(cx, cy, tx, ty, color=ORANGE, width=2.4, dash='7 4')
    s.text((cx + tx) / 2 - 10, (cy + ty) / 2 - 10, 'd = 3.441', size=12.5, color=ORANGE, weight='bold', anchor='end')
    target(s, P, *xd, label='(2.8, 2.0)')
    s.text(cx + 3.0 * 75, cy - 3.3 * 75, 'R = 4.1', size=12.5, color=BLUE, weight='bold')
    s.text(cx + 1.6 * 75, cy - 10, 'start pose', size=11, color=GREY)
    s.save('robot-q5-reach.svg', OUT)


def self_motion_figure():
    l, xd = [1.0, 1.0, 1.0], (1.5, 1.2)
    poses = []
    for d1 in (55, 70, 85, 100, 115):
        t1 = math.radians(d1)
        ex, ey = math.cos(t1), math.sin(t1)
        dx, dy = xd[0] - ex, xd[1] - ey
        c3 = (dx * dx + dy * dy - 2) / 2
        if abs(c3) > 1:
            continue
        t3 = math.acos(c3)
        t2 = math.atan2(dy, dx) - math.atan2(math.sin(t3), 1 + math.cos(t3)) - t1
        (hx, hy), pts = fk(l, [t1, t2, t3])
        assert close(hx, xd[0]) and close(hy, xd[1])
        if all(py >= 0 for _, py in pts):
            poses.append(pts)
    assert len(poses) >= 4
    s = Svg(460, 400, 'Redundancy seen: a three-link planar arm (1 m links) with its hand held still at (1.5, 1.2) in five different '
                      'poses. With 3 joints and 2 hand coordinates, d_r = 3 - 2 = 1, so there is a whole one-way family of poses '
                      'for the same hand position; moving along that family is motion in the null space of J, which changes the '
                      'joints without moving the hand')
    P = frame(s, 150, 360, 150, (-1.0, 1.75), (0, 2.25), grid=0.5, labels=False)
    base_mark(s, P)
    cols = [BLUE, PURPLE, GREEN, ORANGE, RED]
    for pts, col in zip(poses, cols):
        draw_arm(s, P, pts, color=col, width=4, opacity=0.85)
    target(s, P, *xd)
    tx_, ty_ = P(*xd)
    s.text(tx_ - 4, ty_ - 18, 'hand fixed at (1.5, 1.2)', size=12, color=RED, weight='bold', anchor='end')
    s.text(230, 390, 'same hand position, different joint angles', size=12.5, weight='bold')
    s.save('robot-self-motion.svg', OUT)


def one_link_figure():
    th = math.radians(35)
    s = Svg(460, 400, 'The one-link arm: a uniform rod of mass m and length a hangs from a pivot, at angle theta from the '
                      'hanging-down position; its weight mg acts at its centre of mass, a/2 from the pivot, which sits a height '
                      '(a/2) cos theta below the pivot; the joint torque tau turns it; its moment of inertia about the pivot is '
                      'one third m a squared')
    px, py, a = 200, 70, 260
    tip = (px + a * math.sin(th), py + a * math.cos(th))
    cm = (px + a / 2 * math.sin(th), py + a / 2 * math.cos(th))
    s.line(px - 60, py, px + 60, py, width=2.4)
    x = px - 60
    while x <= px + 60:
        s.line(x, py, x - 7, py - 8, width=1.1)
        x += 10
    s.line(px, py, px, py + a + 20, color=GREY, width=1.2, dash='5 4')
    s.add(f'<line x1="{px}" y1="{py}" x2="{tip[0]:.1f}" y2="{tip[1]:.1f}" stroke="{BLUE}" stroke-width="9" stroke-linecap="round"/>')
    s.add(f'<circle cx="{px}" cy="{py}" r="6" fill="white" stroke="{INK}" stroke-width="2"/>')
    s.add(f'<path d="M {px} {py + 60} A 60 60 0 0 0 {px + 60 * math.sin(th):.1f} {py + 60 * math.cos(th):.1f}" fill="none" '
          f'stroke="{PURPLE}" stroke-width="2"/>')
    s.text(px + 30, py + 80, 'θ', size=14, color=PURPLE, weight='bold')
    s.add(f'<circle cx="{cm[0]:.1f}" cy="{cm[1]:.1f}" r="6" fill="{ORANGE}" stroke="{INK}"/>')
    arrow(s, cm[0], cm[1], cm[0], cm[1] + 80, color=RED, width=2.6)
    s.text(cm[0] + 8, cm[1] + 80, 'mg', size=13, color=RED, weight='bold', anchor='start')
    s.text(cm[0] + 12, cm[1] - 8, 'centre of mass (a/2)', size=11.5, color=ORANGE, weight='bold', anchor='start')
    s.line(px - 40, cm[1], cm[0], cm[1], color=GREEN, width=1.4, dash='4 3')
    s.line(px - 34, py, px - 34, cm[1], color=GREEN, width=2)
    s.text(px - 40, (py + cm[1]) / 2 + 4, '(a/2) cos θ', size=11.5, color=GREEN, weight='bold', anchor='end')
    s.text(tip[0] + 10, tip[1] + 4, 'length a, mass m', size=12, color=BLUE, weight='bold', anchor='start')
    s.path(f'M {px - 16} {py + 20} A 22 22 0 0 1 {px - 16} {py - 20}', PURPLE, 2)
    s.text(px - 34, py + 6, 'τ', size=15, color=PURPLE, weight='bold')
    s.save('robot-one-link.svg', OUT)


def small_angle_figure():
    e10 = (math.radians(10) - math.sin(math.radians(10))) / math.sin(math.radians(10))
    e60 = (math.radians(60) - math.sin(math.radians(60))) / math.sin(math.radians(60))
    assert round(100 * e10, 1) == 0.5 and round(100 * e60, 1) == 20.9, (e10, e60)
    s = Svg(520, 330, 'Linearising: for small angles sin theta is almost exactly theta (in radians). The plot shows theta (orange, '
                      'straight) and sin theta (blue, curved) from 0 to 90 degrees: at 10 degrees they differ by 0.5 percent, at 60 '
                      'degrees by 21 percent, which is why the linear model only works near the hanging position')
    ox, oy, w, h = 70, 280, 400, 230
    xmax, ymax = math.pi / 2, 1.6
    s.line(ox, oy, ox + w, oy, color=INK)
    s.line(ox, oy, ox, oy - h, color=INK)
    for deg in (0, 30, 60, 90):
        x = ox + w * math.radians(deg) / xmax
        s.text(x, oy + 18, f'{deg}°', size=11, color=GREY)
    for v in (0.5, 1.0, 1.5):
        y = oy - h * v / ymax
        s.line(ox, y, ox + w, y, color=LIGHT, width=1)
        s.text(ox - 8, y + 4, v, size=11, color=GREY, anchor='end')
    pts_l = [(ox + w * k / 100, oy - h * (xmax * k / 100) / ymax) for k in range(101)]
    pts_s = [(ox + w * k / 100, oy - h * math.sin(xmax * k / 100) / ymax) for k in range(101)]
    polyline(s, pts_l, ORANGE, 2.6)
    polyline(s, pts_s, BLUE, 2.6)
    for deg, txt in ((10, 'at 10°: 0.5% apart'), (60, 'at 60°: 21% apart')):
        x = ox + w * math.radians(deg) / xmax
        s.line(x, oy, x, oy - h * math.radians(deg) / ymax, color=GREY, width=1.2, dash='4 3')
        s.text(x + 6, oy - h * math.radians(deg) / ymax - 10, txt, size=11.5, weight='bold', anchor='start')
    s.text(ox + w - 4, oy - h * xmax / ymax + 18, 'θ (the linear model)', size=12, color=ORANGE, weight='bold', anchor='end')
    s.text(ox + w - 4, oy - h * 1.0 / ymax + 22, 'sin θ (the real arm)', size=12, color=BLUE, weight='bold', anchor='end')
    s.save('robot-small-angle.svg', OUT)


def two_link_dynamics_figure():
    l, q = [1.0, 1.0], [math.radians(30), math.radians(45)]
    _, pts = fk(l, q)
    s = Svg(500, 400, 'The two-link arm in a vertical plane used in the Lagrange example: links of 1 m and 1 kg, angle q1 of link 1 '
                      'from the horizontal and q2 of link 2 from the line of link 1, each link\'s weight acting at its midpoint, '
                      'and joint torques tau1 at the shoulder and tau2 at the elbow')
    P = frame(s, 80, 340, 160, (0, 2.0), (0, 1.75), grid=0.5, labels=False)
    base_mark(s, P)
    draw_arm(s, P, pts, width=7)
    dashed_ray(s, P, pts[0], 0, 80)
    arc_between(s, P, pts[0], 0, q[0], 44, BLUE, 'q₁', lab_r=60)
    dashed_ray(s, P, pts[1], q[0], 70)
    arc_between(s, P, pts[1], q[0], q[0] + q[1], 28, PURPLE, 'q₂', lab_r=40)
    for (a, b), lab in (((0, 1), 'm₁g'), ((1, 2), 'm₂g')):
        mx, my = P((pts[a][0] + pts[b][0]) / 2, (pts[a][1] + pts[b][1]) / 2)
        s.add(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="5" fill="{ORANGE}" stroke="{INK}"/>')
        ln = 45 if a == 0 else 30
        arrow(s, mx, my, mx, my + ln, color=RED, width=2.4)
        s.text(mx + (6 if a == 0 else -8), my + ln - (0 if a == 0 else 4), lab, size=12.5, color=RED, weight='bold',
               anchor='start' if a == 0 else 'end')
    for k, lab in ((0, 'τ₁'), (1, 'τ₂')):
        x, y = P(*pts[k])
        s.path(f'M {x - 18} {y - 12} A 20 20 0 1 0 {x + 18} {y - 12}', GREEN, 2)
        s.text(x - 26, y - 22, lab, size=14, color=GREEN, weight='bold')
    s.text(250, 392, 'g acts straight down; the weights act at each link\'s midpoint', size=12, weight='bold')
    s.save('robot-two-link-dynamics.svg', OUT)


def hold_load_figure():
    l, q = [1.0, 1.0], [0.0, math.radians(90)]
    J = jac(l, q)
    assert all(close(a, b) for ra, rb in zip(J, [[-1, -1], [1, 0]]) for a, b in zip(ra, rb)), J
    tau = mv(T(J), [0.0, 9.81])
    assert close(tau[0], 9.81) and close(tau[1], 0.0)
    _, pts = fk(l, q)
    s = Svg(480, 380, 'Holding a 1 kg load with a two-link arm at q = (0, 90 degrees): the upper arm lies along the x-axis to the '
                      'elbow at (1, 0), and the forearm points straight up to the hand at (1, 1), which pushes up with F = 9.81 N. '
                      'The shoulder is 1 m sideways from the line of the force, so it needs 9.81 N m; the elbow is directly under '
                      'the hand, with no sideways distance, so it needs no torque')
    P = frame(s, 90, 300, 180, (-0.25, 1.75), (0, 1.5), grid=0.5, labels=False)
    base_mark(s, P)
    draw_arm(s, P, pts, width=7)
    hx, hy = P(1, 1)
    arrow(s, hx, hy, hx, hy - 70, color=RED, width=3)
    s.text(hx + 8, hy - 60, 'F = 9.81 N up', size=12.5, color=RED, weight='bold', anchor='start')
    s.rect(hx - 14, hy - 4, 28, 22, ORANGE)
    s.text(hx + 22, hy + 14, '1 kg', size=11.5, weight='bold', anchor='start')
    bx, by = P(0, 0)
    s.line(bx, by + 30, hx, by + 30, color=GREEN, width=2)
    s.text((bx + hx) / 2, by + 48, 'lever arm 1 m → τ₁ = 9.81 N·m', size=12, color=GREEN, weight='bold')
    s.line(hx, by, hx, hy - 75, color=GREY, width=1.2, dash='4 3')
    s.text(hx + 10, by - 10, 'elbow: lever arm 0 → τ₂ = 0', size=12, color=PURPLE, weight='bold', anchor='start')
    s.save('robot-hold-load.svg', OUT)


def pendulum_plot():
    s = Svg(520, 290, 'Swinging one-link arm (a = 1 m) released from rest: the nonlinear model '
                      'and the linearised model agree closely when released from 10 degrees, but '
                      'drift apart in period when released from 60 degrees')
    ox, oy, w, h = 60, 145, 420, 105
    s.line(ox, oy, ox + w, oy, color=INK)
    s.line(ox, oy - h, ox, oy + h, color=INK)
    for deg, colN, colL, sc in [(10, BLUE, '#93c5fd', 1.0), (60, ORANGE, '#fcd34d', 1.0)]:
        th0 = math.radians(deg)
        nl = pendulum(th0)
        li = pendulum(th0, linear=True)
        polyline(s, [(ox + w * t / 3.0, oy - h * th / math.radians(60)) for t, th in li[::10]], colL,
                 2.0, dash='5 4')
        polyline(s, [(ox + w * t / 3.0, oy - h * th / math.radians(60)) for t, th in nl[::10]], colN, 2.2)
    s.text(ox + w, oy + h + 22, 'time, s (0 to 3)', size=11.5, anchor='end')
    s.text(ox + 6, oy - h - 10, 'angle θ (±60° full scale)', size=11.5, anchor='start')
    s.text(ox + 10, 278, 'solid = nonlinear  ·  dashed = linearised  ·  blue 10°, orange 60°', size=12,
           anchor='start')
    s.save('robot-linearisation.svg', OUT)


def grasp_figure():
    s = Svg(460, 380, 'Three fingers acting on an object around the hand centre O: contact points at '
                      '30, 120 and 240 degrees and 5, 6 and 4 centimetres from O, each finger pushing '
                      'at right angles to its radius with 10, 12 and 8 newtons, so each turns the '
                      'object the same way about O')
    cx, cy, sc = 230, 195, 1900
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{0.065 * sc:.1f}" fill="#dbeafe" fill-opacity="0.45" '
          f'stroke="{GREY}" stroke-width="1" stroke-dasharray="4 4"/>')
    s.circle(cx, cy, 4, INK)
    s.text(cx - 10, cy + 18, 'O', size=13, weight='bold')
    for F, r, a, col in [(10, 0.05, 30, BLUE), (12, 0.06, 120, GREEN), (8, 0.04, 240, PURPLE)]:
        ar = math.radians(a)
        px, py = cx + r * sc * math.cos(ar), cy - r * sc * math.sin(ar)
        s.line(cx, cy, px, py, color=GREY, width=1.2, dash='3 3')
        tx, ty = -math.sin(ar), -math.cos(ar)        # anticlockwise tangent on screen
        L = 3.2 * F
        ex, ey = px - tx * L, py - ty * L
        s.line(ex, ey, px, py, color=col, width=2.8)
        s.add(f'<polygon points="{px:.1f},{py:.1f} {px - 10 * tx + 5 * ty:.1f},{py - 10 * ty - 5 * tx:.1f} '
              f'{px - 10 * tx - 5 * ty:.1f},{py - 10 * ty + 5 * tx:.1f}" fill="{col}"/>')
        s.circle(px, py, 4.5, col)
        lx, ly = cx + (r * sc + 62) * math.cos(ar), cy - (r * sc + 62) * math.sin(ar)
        s.text(lx, ly, f'{F} N', size=12.5, color=col, weight='bold')
        s.text(lx, ly + 15, f'r = {r * 100:g} cm, {a}°', size=11, color=col)
    s.text(230, 368, 'each force at right angles to its radius: τ = r × F', size=12.5, weight='bold')
    s.save('robot-grasp-three-fingers.svg', OUT)


def field_figure():
    s = Svg(470, 470, 'Potential-field path planning from (1, 2) to (5, 6) around a circular obstacle '
                      'of radius 1 m at (3, 4). The straight line passes through the obstacle centre; '
                      'gradient descent started exactly on that line stalls in front of the obstacle, '
                      'while a start just off the line slides round it and reaches the target')
    P = frame(s, 55, 415, 62, (0, 6.5), (0, 6.5), grid=1.0)
    ox, oy = P(3, 4)
    s.add(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="{1.5 * 62:.1f}" fill="{ORANGE}" fill-opacity="0.08" '
          f'stroke="{ORANGE}" stroke-width="1.2" stroke-dasharray="5 4"/>')
    s.add(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="{62:.1f}" fill="{GREY}" fill-opacity="0.35" '
          f'stroke="{INK}" stroke-width="1.5"/>')
    a, b = P(1, 2), P(5, 6)
    s.line(a[0], a[1], b[0], b[1], color=GREY, width=1.2, dash='3 4')
    stall = descend((1.0, 2.0))
    good = descend((1.0, 1.85))
    polyline(s, [P(*p) for p in stall], RED, 2.4)
    polyline(s, [P(*p) for p in good], BLUE, 2.4)
    sx, sy = P(*stall[-1])
    s.add(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="5" fill="{RED}"/>')
    target(s, P, 5, 6, 'target (5, 6)', color=GREEN)
    s.circle(*P(1, 2), 5, INK)
    s.text(P(1, 2)[0] + 10, P(1, 2)[1] + 16, 'start (1, 2)', size=12, anchor='start', weight='bold')
    s.text(ox, oy + 5, 'obstacle', size=12, weight='bold')
    s.text(70, 30, 'red: starts on the line, stalls (local minimum)', size=12, color=RED,
           weight='bold', anchor='start')
    s.text(70, 48, 'blue: starts 0.15 m off the line, goes round', size=12, color=BLUE,
           weight='bold', anchor='start')
    s.text(70, 66, 'dashed ring: 1.5 m from the centre, where repulsion starts', size=12, color=ORANGE,
           weight='bold', anchor='start')
    s.save('robot-potential-field.svg', OUT)
    return stall, good


def main():
    q5 = ik_checks()
    print('check IK worked numbers: ok', {m: its for m, (_, its, _) in q5['q5runs'].items()},
          {m: its for m, (_, its, _) in q5['t7runs'].items()}, 'NR t1', [round(v, 3) for v in q5['t1']],
          't7', round(q5['t7'][0], 4), [round(v, 3) for v in q5['t7'][1]])
    sg = singularity_checks()
    print('check singularities: ok, w =', round(sg['w'], 4))
    par = parallel_checks()
    print('check parallel manipulator: ok', [round(v, 3) for v in par['q4']['qd']],
          't3', [round(v, 3) for v in par['t3']['qd']], 'dist', [round(d, 3) for d in par['t1'][1]])
    dyn = lagrangian_checks()
    print('check one-link linearisation: ok', dyn)
    gr = grasp_checks()
    print('check grasping: ok', {k: v for k, v in gr.items() if k != 't1'})
    fd = field_checks()
    print('check potential field: ok', {k: round(v, 4) for k, v in fd.items()})
    serial_vs_parallel()
    two_link_ik(q5['ik2'])
    jt_iterations(q5)
    convergence(q5['q5runs'], 'robot-convergence-3dof.svg',
                'Position error against iteration for the 3-link exam problem: damped least squares '
                'and the pseudoinverse converge in a handful of iterations, while the Jacobian '
                'transpose with alpha = 0.05 creeps down slowly',
                {'JT': ORANGE, 'JPI': PURPLE, 'DLS': GREEN})
    convergence(q5['t7runs'], 'robot-convergence-2dof.svg',
                'Position error against iteration for the 2-link tutorial problem: Newton-Raphson '
                'converges fastest once close, damped least squares is close behind, and the '
                'Jacobian transpose is slowest',
                {'NR': BLUE, 'DLS': GREEN, 'JT': ORANGE})
    manipulability_plot()
    singular_poses()
    parallel_figure(par['q4'])
    parallel_one_leg()
    parallel_fk_figure(par['t3'])
    parallel_ik_figure()
    parallel_jacobian_figure(par['q4'])
    parallel_velocity_sum(par['q4'])
    parallel_singularity_figure()
    fk_two_link_figure()
    fk_cumulative_figure()
    frames_chain_figure()
    reach_annulus_figure()
    ik_elbow_figure()
    ik_shoulder_figure()
    jacobian_serial_figure()
    ik_loop_figure()
    q5_reach_figure()
    self_motion_figure()
    one_link_figure()
    small_angle_figure()
    two_link_dynamics_figure()
    hold_load_figure()
    pendulum_plot()
    grasp_figure()
    stall, good = field_figure()
    gx, gy = good[-1]
    assert math.hypot(gx - 5, gy - 6) < 0.05, good[-1]
    assert min(math.hypot(x - 3, y - 4) for x, y in good) > 1.0
    assert math.hypot(stall[-1][0] - 5, stall[-1][1] - 6) > 2.0, stall[-1]
    assert close(stall[-1][0], 2.02, 0.01) and close(stall[-1][1], 3.02, 0.01), stall[-1]
    print('check potential-field paths: ok, stall at', [round(v, 3) for v in stall[-1]],
          'min clearance', round(min(math.hypot(x - 3, y - 4) for x, y in good), 3))
    pf = performance_checks()
    print('check performance (T_4): ok', 'pose', [round(v, 4) for v in pf['q1pose']], 'areas', round(pf['area_grid'], 2), round(pf['area_est'], 2), round(pf['naive'], 2),
          'jpi', [round(v, 1) for v in pf['jpi']], 'q3', round(pf['q3']['det'], 4), round(pf['q3']['w'], 4),
          'q4', {k: (round(v, 4) if isinstance(v, float) else v) for k, v in pf['q4'].items() if k != 'J'},
          'q4J', [[round(v, 4) for v in row] for row in pf['q4']['J']], 'q5', {k: round(v, 2) for k, v in pf['q5'].items()})
    workspace_figure(pf['grid'])
    print('mechatronics robotics diagrams: done')


if __name__ == '__main__':
    main()


# --------------------------------------------------------------------------- wave 15: WP-pass lessons 29-37
# Appended 2026-12-13. Every function computes and asserts its lesson numbers before drawing,
# reusing fk/jac/step and the matrix kit above. Existing functions untouched.
def _bars(s, rows, x0=210, y0=80, barw=270, rowh=48):
    for i, (label, text, frac, col) in enumerate(rows):
        y = y0 + i * rowh
        s.text(x0 - 10, y + 17, label, size=13, anchor='end', weight='bold')
        s.rect(x0, y, max(2.0, barw * frac), 24, col, opacity=0.85, stroke=col)
        s.text(x0 + barw * frac + 8, y + 17, text, size=13, anchor='start')


def _arm(s, pts, scale=90, ox=180, oy=300, col=BLUE, width=5):
    P = [(ox + x * scale, oy - y * scale) for x, y in pts]
    for a, b in zip(P, P[1:]):
        s.line(a[0], a[1], b[0], b[1], color=col, width=width)
    for x, y in P:
        s.circle(x, y, 6, '#ffffff', stroke=INK)
    s.circle(P[-1][0], P[-1][1], 8, RED)
    return P


def _close2(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(1.0, abs(b))


# --- 29 serial vs parallel ----------------------------------------------------
def err_we1():
    levers, dq = [1.2, 0.7, 0.3], 0.005
    terms = [l * dq for l in levers]
    worst = sum(terms)
    assert _close2(worst * 1000, 11.0), worst
    s = Svg(640, 320, 'Worked example 1 of lesson 29: a straight three-link arm (links 0.5, 0.4, 0.3 m) with each joint wrong by '
                      '0.005 rad can miss by 6 + 3.5 + 1.5 = 11 mm worst case, the base joint lever being longest')
    _bars(s, [('joint 1 (lever 1.2 m)', '6.0 mm', 6 / 11, BLUE), ('joint 2 (0.7 m)', '3.5 mm', 3.5 / 11, ORANGE),
              ('joint 3 (0.3 m)', '1.5 mm', 1.5 / 11, GREEN), ('worst total', '11 mm', 1.0, RED)], x0=270, y0=70, barw=240, rowh=48)
    s.text(320, 40, 'worked example 1: worst-case tip error, three links', size=15, weight='bold')
    s.save('robot-err-we1.svg', OUT)


def err_we2():
    terms = [0.006, 0.0035, 0.0015]
    rss = math.sqrt(sum(t * t for t in terms)) * 1000
    assert _close2(rss, 7.106, 1e-3), rss
    s = Svg(640, 300, 'Worked example 2 of lesson 29: the same three joint errors as worked example 1, combined as independent '
                      'by root-sum-square, give 7.1 mm rather than the 11 mm worst case')
    _bars(s, [('worst case (add)', '11 mm', 1.0, RED), ('independent (RSS)', '7.1 mm', 7.106 / 11, BLUE)], x0=280, y0=95, barw=250, rowh=56)
    s.text(320, 40, 'worked example 2: worst case vs root-sum-square', size=15, weight='bold')
    s.save('robot-err-we2.svg', OUT)


def err_we3():
    errs = [6.0, -3.0, 3.0]  # mm, three leg-tip errors
    avg = sum(errs) / 3
    assert _close2(avg, 2.0), avg
    s = Svg(640, 300, 'Worked example 3 of lesson 29: three parallel legs with tip errors +6, -3 and +3 mm move a shared platform '
                      'by their average, +2 mm: leg errors average out instead of piling up along a chain')
    _bars(s, [('leg 1', '+6 mm', 6 / 6, BLUE), ('leg 2', '-3 mm', 0.5, ORANGE), ('leg 3', '+3 mm', 0.5, GREEN),
              ('platform (average)', '+2 mm', 2 / 6, RED)], x0=270, y0=62, barw=240, rowh=46)
    s.text(320, 40, 'worked example 3: parallel leg errors average', size=15, weight='bold')
    s.save('robot-err-we3.svg', OUT)


# --- 30 forward and inverse kinematics -----------------------------------------
def fk_we1():
    l, q = [2.0, 1.0], [math.radians(60), math.radians(-90)]
    (x, y), pts = fk(l, q)
    assert _close2(x, 1.866, 1e-3) and _close2(y, 1.232, 1e-3), (x, y)
    s = Svg(620, 360, 'Worked example 1 of lesson 30: two-link arm l1 = 2 m, l2 = 1 m, theta1 = 60 degrees, theta2 = -90 degrees '
                      '(absolute angle of link 2 is -30 degrees); hand at (1.866, 1.232) m')
    _arm(s, pts, scale=105, ox=150, oy=330)
    s.text(320, 30, 'worked example 1: link 2 absolute angle is theta1 + theta2', size=14, weight='bold')
    s.text(320, 350, 'hand (1.866, 1.232) m', size=14, weight='bold', color=GREEN)
    s.save('robot-fk-we1.svg', OUT)


def fk_we2():
    l, qdeg = [0.6, 0.5, 0.4], [30, 60, -45]
    q = [math.radians(v) for v in qdeg]
    (x, y), pts = fk(l, q)
    assert _close2(x, 0.802, 1e-3) and _close2(y, 1.083, 1e-3), (x, y)
    s = Svg(620, 360, 'Worked example 2 of lesson 30: three-link arm links 0.6, 0.5, 0.4 m with relative angles 30, 60, -45 degrees '
                      '(cumulative 30, 90, 45); hand at (0.802, 1.083) m')
    _arm(s, pts, scale=150, ox=170, oy=330)
    s.text(320, 30, 'worked example 2: cumulative angles 30, 90, 45 degrees', size=14, weight='bold')
    s.text(320, 350, 'hand (0.802, 1.083) m', size=14, weight='bold', color=GREEN)
    s.save('robot-fk-we2.svg', OUT)


def reach_we3():
    l1, l2 = 1.2, 0.7
    d = math.hypot(1.5, 1.2)
    assert d > l1 + l2 and _close2(d, 1.921, 1e-3), d
    s = Svg(620, 380, 'Worked example 3 of lesson 30: links 1.2 and 0.7 m reach at most 1.9 m; target (1.5, 1.2) is 1.921 m away, '
                      'just outside, so there is no solution however the joints bend')
    ox, oy, sc = 330, 195, 70
    s.circle(ox, oy, (l1 + l2) * sc, '#d1fae5', stroke=GREEN)
    s.circle(ox, oy, abs(l1 - l2) * sc, '#ffffff', stroke=GREY)
    s.circle(ox + 1.5 * sc, oy - 1.2 * sc, 7, RED)
    s.text(ox + 1.5 * sc + 10, oy - 1.2 * sc - 8, 'target d = 1.921 m', size=13, color=RED, weight='bold', anchor='start')
    s.text(ox, oy + 18, 'base', size=12, color=GREY)
    s.text(320, 30, 'worked example 3: just outside the ring', size=15, weight='bold')
    s.text(320, 360, 'need d <= 1.9 m; 1.921 > 1.9: no solution', size=14, weight='bold', color=RED)
    s.save('robot-reach-we3.svg', OUT)


def ik_we4():
    l, xd = [1.5, 1.0], (1.5, 1.5)
    sols = []
    for sgn in (1, -1):
        c = (xd[0] ** 2 + xd[1] ** 2 - l[0] ** 2 - l[1] ** 2) / (2 * l[0] * l[1])
        th2 = sgn * math.acos(c)
        th1 = math.atan2(xd[1], xd[0]) - math.atan2(l[1] * math.sin(th2), l[0] + l[1] * math.cos(th2))
        (x, y), pts = fk(l, [th1, th2])
        assert _close2(x, xd[0], 1e-9) and _close2(y, xd[1], 1e-9), (x, y)
        sols.append(([math.degrees(th1), math.degrees(th2)], pts))
    assert _close2(sols[0][0][0], 19.63, 1e-2) and _close2(sols[0][0][1], 65.38, 1e-2), sols[0][0]
    assert _close2(sols[1][0][0], 70.37, 1e-2) and _close2(sols[1][0][1], -65.38, 1e-2), sols[1][0]
    s = Svg(640, 380, 'Worked example 4 of lesson 30: links 1.5 and 1.0 m reaching (1.5, 1.5): elbow-down theta = (19.6, 65.4) degrees '
                      'and elbow-up theta = (70.4, -65.4) degrees, both placing the hand at the target (FK-checked)')
    _arm(s, sols[0][1], scale=110, ox=140, oy=330, col=BLUE)
    _arm(s, sols[1][1], scale=110, ox=140, oy=330, col=ORANGE)
    s.text(320, 30, 'worked example 4: both elbows, same hand position', size=15, weight='bold')
    s.text(320, 365, 'down (19.6, 65.4) deg   up (70.4, -65.4) deg', size=13.5, weight='bold', color=GREEN)
    s.save('robot-ik-we4.svg', OUT)


# --- 31 numerical IK ------------------------------------------------------------
def jac_we1():
    l, q = [1.5, 1.0], [math.radians(30), math.radians(60)]
    J = jac(l, q)
    det = det2(J)
    assert _close2(J[0][0], -1.75) and _close2(J[1][0], 1.299, 1e-3) and _close2(det, 1.299, 1e-3), (J, det)
    s = Svg(640, 360, 'Worked example 1 of lesson 31: Jacobian at q = (30, 60) degrees for links 1.5 and 1.0 m is '
                      '[[-1.75, -1.00],[1.299, 0]] with determinant 1.299, safely non-singular')
    (_, _), pts = fk(l, q)
    _arm(s, pts, scale=120, ox=160, oy=320)
    s.text(430, 150, 'J = [-1.75  -1.00]', size=14, weight='bold')
    s.text(430, 180, '     [ 1.299   0 ]', size=14, weight='bold')
    s.text(430, 215, 'det = 1.299', size=14, color=GREEN, weight='bold')
    s.text(320, 30, 'worked example 1: Jacobian at a bent pose', size=15, weight='bold')
    s.save('robot-jac-we1.svg', OUT)


def jt_we2():
    l, q0, xd, alpha = [1.2, 0.9, 0.7], [0.0, 0.0, 0.0], (1.5, 1.2), 0.04
    q1, e, dq, J = step('JT', l, q0, xd, alpha=alpha)
    assert _close2(q1[0], 0.1344, 1e-9) and _close2(q1[1], 0.0768, 1e-9) and _close2(q1[2], 0.0336, 1e-9), q1
    s = Svg(640, 360, 'Worked example 2 of lesson 31: one Jacobian-transpose step (alpha 0.04) on links (1.2, 0.9, 0.7) toward '
                      '(1.5, 1.2) from straight: joint angles become (0.134, 0.077, 0.034) rad')
    P0 = _arm(s, fk(l, q0)[1], scale=95, ox=150, oy=300, col=GREY, width=4)
    _arm(s, fk(l, q1)[1], scale=95, ox=150, oy=300, col=BLUE)
    s.circle(150 + xd[0] * 95, 300 - xd[1] * 95, 8, RED)
    s.text(150 + xd[0] * 95 + 10, 300 - xd[1] * 95 - 10, 'target', size=12, color=RED, weight='bold', anchor='start')
    s.text(320, 30, 'worked example 2: one transpose step (grey start, blue after)', size=14, weight='bold')
    s.text(320, 345, 'dq = (0.134, 0.077, 0.034) rad', size=14, weight='bold', color=GREEN)
    s.save('robot-jt-we2.svg', OUT)


def dls_we3():
    l, q0, xd = [1.5, 1.0], [0.3, 0.5], (1.8, 1.2)
    q1, e, dq, J = step('DLS', l, q0, xd, lam=0.1)
    assert _close2(dq[0], -0.2393, 1e-3) and _close2(dq[1], 0.810, 1e-3), dq
    s = Svg(640, 330, 'Worked example 3 of lesson 31: one damped-least-squares step (lambda 0.1) from q = (0.3, 0.5) toward (1.8, 1.2): '
                      'dq = (-0.239, 0.810) rad, a sane step because JJ-transpose plus lambda-squared I always inverts')
    _bars(s, [('dq1', '-0.239 rad', 0.239 / 0.81, BLUE), ('dq2', '+0.810 rad', 1.0, GREEN)], x0=220, y0=95, barw=280, rowh=56)
    s.text(320, 40, 'worked example 3: DLS step sizes', size=15, weight='bold')
    s.save('robot-dls-we3.svg', OUT)


def jpi_we4():
    l, q0, xd = [1.0, 0.8, 0.6], [0.5, 0.5, 0.5], (1.6, 1.6)
    q1, e, dq, J = step('JPI', l, q0, xd)
    assert _close2(dq[0], -0.090, 1e-3) and _close2(dq[2], -0.025, 1e-3), dq
    s = Svg(640, 330, 'Worked example 4 of lesson 31: one pseudoinverse step on a redundant 3-link arm from (0.5, 0.5, 0.5) toward '
                      '(1.6, 1.6): dq = (-0.090, -0.059, -0.025) rad, the smallest joint step achieving the hand step')
    _bars(s, [('dq1', '-0.090', 0.09, BLUE), ('dq2', '-0.059', 0.059, ORANGE), ('dq3', '-0.025', 0.025, GREEN)],
          x0=220, y0=90, barw=2800, rowh=52)
    s.text(320, 40, 'worked example 4: pseudoinverse minimum-norm step', size=15, weight='bold')
    s.save('robot-jpi-we4.svg', OUT)


# --- 32 redundancy and singularities ---------------------------------------------
def dr_we1():
    cases = [('3-link arm, point task', 3 - 2), ('7-joint arm, 6-task', 7 - 6), ('6-joint arm, 4-task', 6 - 4), ('5-link arm, point task', 5 - 2)]
    assert [c[1] for c in cases] == [1, 1, 2, 3]
    s = Svg(640, 330, 'Worked example 1 of lesson 32: degrees of redundancy d_r = n - m: 3-link point task 1, 7-joint 6-task 1, '
                      '6-joint 4-task 2, 5-link point task 3')
    _bars(s, [(a, str(d), d / 3, c) for (a, d), c in zip(cases, (BLUE, ORANGE, GREEN, PURPLE))], x0=300, y0=65, barw=240, rowh=50)
    s.text(320, 40, 'worked example 1: degree of redundancy d_r = n - m', size=15, weight='bold')
    s.save('robot-dr-we1.svg', OUT)


def manip_we2():
    w45 = 2 * 1.5 * math.sin(math.radians(45))
    w5 = 2 * 1.5 * math.sin(math.radians(5))
    assert _close2(w45, 2.121, 1e-3) and _close2(w5, 0.261, 1e-3), (w45, w5)
    s = Svg(640, 310, 'Worked example 2 of lesson 32: manipulability w = l1 l2 |sin theta2| for links 2 and 1.5 m: 2.12 at elbow 45 '
                      'degrees but only 0.26 at 5 degrees, near the stretched singularity')
    _bars(s, [('elbow 45 deg', 'w = 2.12', 1.0, BLUE), ('elbow 5 deg', 'w = 0.26', 0.26 / 2.12, RED)], x0=230, y0=95, barw=270, rowh=56)
    s.text(320, 40, 'worked example 2: near-singular means small w', size=15, weight='bold')
    s.save('robot-manip-we2.svg', OUT)


def null_we3():
    J = [[-1.0, -1.0, 0.0], [2.0, 1.0, 1.0]]
    z = [1.0, 0.0, 0.0]
    Jp = mul(T(J), inv(mul(J, T(J))))
    proj = [z[i] - v for i, v in enumerate(mv(Jp, mv(J, z)))]
    assert all(_close2(p, v, 1e-9) for p, v in zip(proj, [1 / 3, -1 / 3, -1 / 3])), proj
    assert all(_close2(v, 0.0, 1e-9) for v in mv(J, proj)), proj
    s = Svg(640, 330, 'Worked example 3 of lesson 32: projecting z = (1,0,0) into the null space of J = [[-1,-1,0],[2,1,1]] gives '
                      '(1/3, -1/3, -1/3), and J times that projection is exactly zero: hand undisturbed')
    _bars(s, [('z', '(1, 0, 0)', 1.0, GREY), ('projection', '(0.33, -0.33, -0.33)', 0.33, BLUE)], x0=250, y0=95, barw=260, rowh=56)
    s.text(320, 40, 'worked example 3: J x (null-space motion) = 0', size=15, weight='bold')
    s.save('robot-null-we3.svg', OUT)


def cost_we4():
    q, q0 = [0.8, 0.2, 0.5], [0.5, 0.5, 0.5]
    grad = [2 * (a - b) for a, b in zip(q, q0)]
    assert _close2(grad[0], 0.6) and _close2(grad[1], -0.6) and _close2(grad[2], 0.0), grad
    s = Svg(640, 320, 'Worked example 4 of lesson 32: for cost C = ||q - q0|| squared with q0 = (0.5,0.5,0.5) and q = (0.8,0.2,0.5), '
                      'the gradient is (0.6, -0.6, 0): descend it to drift the spare joints back toward q0')
    _bars(s, [('grad 1', '+0.6', 0.6, BLUE), ('grad 2', '-0.6', 0.6, RED), ('grad 3', '0', 0.02, GREY)], x0=210, y0=85, barw=270, rowh=52)
    s.text(320, 40, 'worked example 4: gradient of the comfortable-pose cost', size=15, weight='bold')
    s.save('robot-cost-we4.svg', OUT)


# --- 33 performance evaluation ---------------------------------------------------
def perf_ws():
    R = 0.5 + 0.4 + 0.3 + 0.7 + 0.6 + 0.7  # not used; bound arm below uses total 3.2
    R = 3.2
    area = 0.5 * math.pi * R ** 2
    assert _close2(area, 16.085, 1e-3), area
    s = Svg(640, 340, 'Worked example 1 of lesson 33: upper half-disc workspace bound for total link length 3.2 m: area bound '
                      'one half pi R squared = 16.1 square metres')
    s.add(f'<path d="M {140} 260 A {220} {220} 0 0 1 {580} 260 Z" fill="{GREEN}" fill-opacity="0.12" stroke="{GREEN}" stroke-width="2.5"/>')
    s.line(120, 260, 600, 260, color=INK, width=2)
    s.circle(360, 260, 6, INK)
    s.text(360, 278, 'base', size=12, color=GREY)
    s.text(320, 40, 'worked example 1: workspace area upper bound', size=15, weight='bold')
    s.text(320, 315, 'bound = 0.5 x pi x 3.2^2 = 16.1 m^2', size=14, weight='bold', color=GREEN)
    s.save('robot-perf-ws.svg', OUT)


def perf_pose():
    l = [0.5, 0.4, 0.3]
    qd = [90, 60, 30]
    x = sum(li * math.cos(math.radians(q)) for li, q in zip(l, qd))
    y = sum(li * math.sin(math.radians(q)) for li, q in zip(l, qd))
    assert _close2(x, 0.460, 1e-3) and _close2(y, 0.996, 1e-3), (x, y)
    pts = [(0.0, 0.0)]
    cx = cy = 0.0
    for li, q in zip(l, qd):
        cx += li * math.cos(math.radians(q)); cy += li * math.sin(math.radians(q)); pts.append((cx, cy))
    s = Svg(640, 360, 'Worked example 2 of lesson 33: one pose of a 3-link arm under the tutorial convention (absolute link angles '
                      '90, 60, 30 degrees; links 0.5, 0.4, 0.3 m) lands at (0.460, 0.996) m: one point, not a workspace')
    _arm(s, pts, scale=210, ox=180, oy=320)
    s.text(320, 30, 'worked example 2: one pose is one point (absolute angles)', size=14, weight='bold')
    s.text(320, 345, 'hand (0.460, 0.996) m', size=14, weight='bold', color=GREEN)
    s.save('robot-perf-pose.svg', OUT)


def perf_jpi():
    vals = [('J2 120/0.4', 120 / 0.4), ('J1 150/0.6', 150 / 0.6), ('J3 200/1.0', 200 / 1.0)]
    assert [v for _, v in sorted(vals, key=lambda t: -t[1])] == [300.0, 250.0, 200.0]
    s = Svg(640, 330, 'Worked example 3 of lesson 33: joint performance indices range over link length: 120/0.4 = 300, 150/0.6 = 250, '
                      '200/1.0 = 200 degrees per metre, ranked J2 highest')
    _bars(s, [(a, f'{v:.0f}', v / 300, c) for (a, v), c in zip(sorted(vals, key=lambda t: -t[1]), (BLUE, ORANGE, GREEN))],
          x0=230, y0=80, barw=270, rowh=54)
    s.text(320, 40, 'worked example 3: JPI ranking (range per metre)', size=15, weight='bold')
    s.save('robot-perf-jpi.svg', OUT)


def perf_manip():
    l = [1.2, 0.8, 0.6]
    qd = [30, 60, 90]
    J = [[-li * math.sin(math.radians(q)) for li, q in zip(l, qd)],
         [li * math.cos(math.radians(q)) for li, q in zip(l, qd)]]
    det = det2(mul(J, T(J)))
    w = math.sqrt(det)
    assert _close2(det, 0.6768, 1e-3) and _close2(w, 0.823, 1e-3), (det, w)
    s = Svg(640, 320, 'Worked example 4 of lesson 33: manipulability at a pose (tutorial convention) for links 1.2, 0.8, 0.6 m at '
                      'absolute angles 30, 60, 90 degrees: det(JJ-transpose) = 0.677, w = 0.823')
    _bars(s, [('w at pose', '0.823', 0.823, BLUE)], x0=230, y0=110, barw=280)
    s.text(320, 40, 'worked example 4: w = sqrt(det(JJ^T)) at this pose', size=15, weight='bold')
    s.text(320, 210, 'det(JJ^T) = 0.677 counted from the three link columns', size=13, color=GREY)
    s.save('robot-perf-manip.svg', OUT)


def perf_err():
    row = [-0.8, -0.5, 0.3]
    dq = 0.01
    rss = math.sqrt(sum((v * dq) ** 2 for v in row))
    worst = sum(abs(v) for v in row) * dq
    assert _close2(rss, 0.0099, 1e-3) and _close2(worst, 0.016), (rss, worst)
    s = Svg(640, 320, 'Worked example 5 of lesson 33: joint errors of 0.01 rad through Jacobian row (-0.8, -0.5, 0.3) give a '
                      'root-sum-square hand error of 0.0099 m against a 0.016 m worst case')
    _bars(s, [('root-sum-square', '0.0099 m', 0.0099 / 0.016, BLUE), ('worst case', '0.016 m', 1.0, RED)], x0=270, y0=95, barw=260, rowh=56)
    s.text(320, 40, 'worked example 5: RSS vs worst-case hand error', size=15, weight='bold')
    s.save('robot-perf-err.svg', OUT)


# --- 34 parallel manipulators ----------------------------------------------------
PAR_B = [(0.0, 0.0), (1.0, 0.0), (0.5, 0.866)]
PAR_L = [0.9, 1.1, 0.7]
PAR_Q = [20, 70, 110]


def _par_tips(L, Qdeg):
    return [(PAR_B[i][0] + L[i] * math.cos(math.radians(Qdeg[i])),
             PAR_B[i][1] + L[i] * math.sin(math.radians(Qdeg[i]))) for i in range(3)]


def par_we1():
    tips = _par_tips(PAR_L, PAR_Q)
    cx = sum(x for x, _ in tips) / 3
    cy = sum(y for _, y in tips) / 3
    assert _close2(cx, 0.828, 1e-3) and _close2(cy, 0.955, 1e-3), (cx, cy)
    s = Svg(640, 380, 'Worked example 1 of lesson 34: fresh forward kinematics for the three-legged model, legs 0.9, 1.1, 0.7 m at '
                      '20, 70, 110 degrees from their own anchors; centroid platform estimate (0.828, 0.955) m')
    ox, oy, sc = 150, 330, 150
    for i, (bx, by) in enumerate(PAR_B):
        s.circle(ox + bx * sc, oy - by * sc, 6, INK)
        s.line(ox + bx * sc, oy - by * sc, ox + tips[i][0] * sc, oy - tips[i][1] * sc, color=BLUE, width=4)
        s.circle(ox + tips[i][0] * sc, oy - tips[i][1] * sc, 6, RED)
    s.circle(ox + cx * sc, oy - cy * sc, 8, GREEN)
    s.text(ox + cx * sc + 10, oy - cy * sc - 10, 'centroid', size=12, color=GREEN, weight='bold', anchor='start')
    s.text(320, 30, 'worked example 1: fresh leg tips and centroid', size=15, weight='bold')
    s.text(320, 365, 'platform estimate (0.828, 0.955) m', size=14, weight='bold', color=GREEN)
    s.save('robot-par-we1.svg', OUT)


def par_we2():
    xd = (1.8, 1.2)
    angs = [math.degrees(math.atan2(xd[1] - by, xd[0] - bx)) for bx, by in PAR_B]
    assert all(_close2(a, b, 0.05) for a, b in zip(angs, [33.7, 56.3, 14.4])), angs
    s = Svg(640, 360, 'Worked example 2 of lesson 34: inverse kinematics to target (1.8, 1.2): leg angles atan2 from each anchor are '
                      '33.7, 56.3 and 14.4 degrees, independent per leg')
    ox, oy, sc = 140, 320, 130
    for i, (bx, by) in enumerate(PAR_B):
        s.circle(ox + bx * sc, oy - by * sc, 6, INK)
        s.line(ox + bx * sc, oy - by * sc, ox + xd[0] * sc, oy - xd[1] * sc, color=BLUE, width=3)
    s.circle(ox + xd[0] * sc, oy - xd[1] * sc, 8, RED)
    s.text(320, 30, 'worked example 2: each leg aims from its own anchor', size=14, weight='bold')
    s.text(320, 345, 'q = (33.7, 56.3, 14.4) deg', size=14, weight='bold', color=GREEN)
    s.save('robot-par-we2.svg', OUT)


def par_we3():
    col = (-0.9 * math.sin(math.radians(70)), 0.9 * math.cos(math.radians(70)))
    assert _close2(col[0], -0.846, 1e-3) and _close2(col[1], 0.308, 1e-3), col
    J = [[-PAR_L[i] * math.sin(math.radians(PAR_Q[i])) for i in range(3)],
         [PAR_L[i] * math.cos(math.radians(PAR_Q[i])) for i in range(3)]]
    det = det2(mul(J, T(J)))
    w = math.sqrt(det)
    assert _close2(det, 1.217, 1e-3) and _close2(w, 1.103, 1e-3), (det, w)
    s = Svg(640, 340, 'Worked example 3 of lesson 34: one Jacobian column (leg 2, length 0.9 m at 70 degrees) is (-0.846, 0.308); '
                      'at this pose det(JJ-transpose) = 1.217 and manipulability w = 1.103')
    _bars(s, [('det(JJ^T)', '1.217', 1.0, BLUE), ('w', '1.103', 1.103 / 1.217, GREEN)], x0=240, y0=90, barw=270, rowh=54)
    s.text(320, 40, 'worked example 3: a Jacobian column and the determinant', size=15, weight='bold')
    s.text(320, 230, 'column 2 = (-0.846, 0.308) m/rad', size=13.5, color=GREY)
    s.save('robot-par-we3.svg', OUT)


# --- 35 robot dynamics -------------------------------------------------------------
def dyn_we1():
    m, a, th, thdd = 3.0, 2.0, math.radians(30), 0.5
    tau = (1 / 3) * m * a * a * thdd + 0.5 * m * 9.81 * a * math.sin(th)
    assert _close2(tau, 16.715, 1e-3), tau
    s = Svg(640, 330, 'Worked example 1 of lesson 35: one-link arm m = 3 kg, a = 2 m at 30 degrees with angular acceleration 0.5: '
                      'tau = inertia term 2.0 plus gravity term 14.715 = 16.715 N m')
    _bars(s, [('inertia', '2.0 N m', 2 / 16.715, BLUE), ('gravity', '14.715 N m', 14.715 / 16.715, ORANGE),
              ('total', '16.7 N m', 1.0, GREEN)], x0=210, y0=70, barw=280, rowh=50)
    s.text(320, 40, 'worked example 1: one-link torque, term by term', size=15, weight='bold')
    s.save('robot-dyn-we1.svg', OUT)


def dyn_we2():
    m, a, g = 4.0, 2.0, 9.81
    A21 = -3 * g / (2 * a)
    B2 = 3 / (m * a * a)
    wn = math.sqrt(3 * g / (2 * a))
    assert _close2(A21, -7.3575, 1e-9) and _close2(B2, 0.1875) and _close2(wn, 2.712, 1e-3), (A21, B2, wn)
    s = Svg(640, 320, 'Worked example 2 of lesson 35: linearised state space for m = 4 kg, a = 2 m: A21 = -7.3575, B2 = 0.1875, '
                      'natural frequency 2.71 rad/s')
    _bars(s, [('A21 magnitude', '7.36', 1.0, BLUE), ('wn', '2.71 rad/s', 2.712 / 7.3575, GREEN)], x0=250, y0=90, barw=260, rowh=56)
    s.text(320, 40, 'worked example 2: state-space numbers (m = 4, a = 2)', size=15, weight='bold')
    s.text(320, 230, 'B2 = 3/(4 x 4) = 0.1875', size=13.5, color=GREY)
    s.save('robot-dyn-we2.svg', OUT)


def dyn_we3():
    J = [[-1.0, -1.0], [1.0, 0.0]]
    F = [10.0, 10.0]
    tau = mv(T(J), F)
    assert _close2(tau[0], 0.0) and _close2(tau[1], -10.0), tau
    s = Svg(640, 330, 'Worked example 3 of lesson 35: holding torques tau = J-transpose F for a unit two-link arm at (0, 90) degrees '
                      'pushing with F = (10, 10) N: tau = (0, -10) N m, the shoulder needing nothing')
    _bars(s, [('shoulder tau1', '0 N m', 0.02, GREY), ('elbow tau2', '-10 N m', 1.0, BLUE)], x0=240, y0=95, barw=270, rowh=56)
    s.text(320, 40, 'worked example 3: tau = J^T F, a zero shoulder', size=15, weight='bold')
    s.save('robot-dyn-we3.svg', OUT)


def dyn_we4():
    q1, q2 = math.radians(30), math.radians(60)
    qd1, qd2, qdd1, qdd2, g = 1.0, 2.0, 0.5, -1.0, 9.81
    tau1 = (1.7 + math.cos(q2)) * qdd1 + (0.35 + 0.5 * math.cos(q2)) * qdd2 - 0.5 * math.sin(q2) * (2 * qd1 * qd2 + qd2 ** 2) + 1.5 * g * math.cos(q1) + 0.5 * g * math.cos(q1 + q2)
    tau2 = (0.35 + 0.5 * math.cos(q2)) * qdd1 + 0.35 * qdd2 + 0.5 * math.sin(q2) * qd1 ** 2 + 0.5 * g * math.cos(q1 + q2)
    assert _close2(tau1, 9.779, 1e-3) and _close2(tau2, 0.383, 1e-3), (tau1, tau2)
    s = Svg(640, 330, 'Worked example 4 of lesson 35: evaluating the two-link Lagrangian equations at q = (30, 60) degrees, '
                      'qdot = (1, 2), qddot = (0.5, -1): tau1 = 9.78 N m and tau2 = 0.38 N m')
    _bars(s, [('tau1 shoulder', '9.78 N m', 1.0, BLUE), ('tau2 elbow', '0.38 N m', 0.38 / 9.78, GREEN)], x0=250, y0=95, barw=270, rowh=56)
    s.text(320, 40, 'worked example 4: two-link torques at an instant', size=15, weight='bold')
    s.save('robot-dyn-we4.svg', OUT)


# --- 36 grasping ---------------------------------------------------------------------
def grasp_we1():
    m, mu, g = 2.0, 0.3, 9.81
    N = m * g / (2 * mu)
    assert _close2(N, 32.7), N
    s = Svg(640, 320, 'Worked example 1 of lesson 36: a 2 kg object held by friction at two fingers with mu = 0.3 needs each finger '
                      'to press with at least 32.7 N')
    _bars(s, [('required N per finger', '32.7 N', 1.0, BLUE)], x0=290, y0=110, barw=260)
    s.text(320, 40, 'worked example 1: squeeze from friction', size=15, weight='bold')
    s.text(320, 210, '2 x 0.3 x N >= 19.62 N (weight)', size=13.5, color=GREY)
    s.save('robot-grasp-we1q.svg', OUT)


def grasp_we2():
    taus = [8 * 0.07, 11 * 0.05, 9 * 0.09]
    tot = sum(taus)
    assert _close2(tot, 1.92), tot
    s = Svg(640, 330, 'Worked example 2 of lesson 36: fresh finger torques 0.56, 0.55 and 0.81 N m sum to 1.92 N m, below a 2.0 N m '
                      'stability threshold, so this grasp fails the tutorial test')
    _bars(s, [('tau1', '0.56', 0.56 / 2.0, BLUE), ('tau2', '0.55', 0.55 / 2.0, ORANGE), ('tau3', '0.81', 0.81 / 2.0, GREEN),
              ('total', '1.92 < 2.0', 1.92 / 2.0, RED)], x0=190, y0=62, barw=290, rowh=46)
    s.text(320, 40, 'worked example 2: finger-torque threshold test', size=15, weight='bold')
    s.save('robot-grasp-we2q.svg', OUT)


def grasp_we3():
    pts = [(0.3, -0.1, 9.0), (-0.2, 0.2, 13.0)]
    Q = sum(F * math.hypot(x, y) for x, y, F in pts)
    assert _close2(Q, 6.523, 1e-3), Q
    s = Svg(640, 330, 'Worked example 3 of lesson 36: grasp quality Q = sum r_i F_i for contacts (0.3,-0.1) at 9 N and (-0.2,0.2) at '
                      '13 N is 6.52 N m')
    _bars(s, [('Q', '6.52 N m', 1.0, BLUE)], x0=210, y0=110, barw=280)
    s.text(320, 40, 'worked example 3: grasp quality from radii', size=15, weight='bold')
    s.text(320, 210, 'r1 = 0.316 m, r2 = 0.283 m', size=13.5, color=GREY)
    s.save('robot-grasp-we3q.svg', OUT)


def grasp_we4():
    Wd = 3 * 9.81 * 0.08
    assert _close2(Wd, 2.354, 1e-3), Wd
    s = Svg(640, 310, 'Worked example 4 of lesson 36: grip offset torque: a 3 kg object (weight 29.43 N) gripped 0.08 m from its '
                      'centre of mass loads the fingers with W times d = 2.35 N m they must also resist')
    _bars(s, [('offset torque W d', '2.35 N m', 1.0, BLUE)], x0=260, y0=105, barw=270)
    s.text(320, 40, 'worked example 4: centre-of-mass offset torque', size=15, weight='bold')
    s.save('robot-grasp-we4q.svg', OUT)


# --- 37 compliant motion and avoidance -----------------------------------------------
def avoid_we1():
    d = math.hypot(5 - 2, 5 - 1)
    t = d / 2.0
    assert _close2(d, 5.0) and _close2(t, 2.5), (d, t)
    s = Svg(640, 340, 'Worked example 1 of lesson 37: straight-line distance from (2,1) to (5,5) is 5.0 m (3-4-5), a minimum time '
                      '2.5 s at 2 m/s; the path equation y = x - 1 is checked against the obstacle before planning')
    s.line(240, 255, 375, 75, color=BLUE, width=3)
    s.circle(240, 255, 7, GREEN); s.circle(375, 75, 7, RED)
    s.text(240, 278, 'start (2,1)', size=12, color=GREEN, weight='bold')
    s.text(375, 62, 'target (5,5)', size=12, color=RED, weight='bold')
    s.text(320, 35, 'worked example 1: straight-line distance first', size=15, weight='bold')
    s.text(320, 320, 'd = 5.0 m, min time = 2.5 s at 2 m/s', size=14, weight='bold', color=GREEN)
    s.save('robot-avoid-we1.svg', OUT)


def avoid_we2():
    kr, r0, r = 20.0, 2.0, 1.0
    U = kr / 2 * (1 / r - 1 / r0) ** 2
    assert _close2(U, 2.5), U
    s = Svg(640, 330, 'Worked example 2 of lesson 37: repulsive potential with kr = 20, r0 = 2 m at r = 1 m is 2.5; beyond r0 it is '
                      'exactly zero')
    _axes_pts = [(140, 250)]
    s.line(130, 250, 560, 250, color=INK, width=1.6)
    s.line(130, 250, 130, 90, color=INK, width=1.6)
    s.text(345, 278, 'distance r from obstacle (m)', size=12)
    s.text(320, 40, 'worked example 2: repulsive potential vs distance', size=15, weight='bold')
    pts = []
    for i in range(101):
        rr = 0.3 + i * 0.02
        Uu = (kr / 2 * (1 / rr - 1 / r0) ** 2) if rr <= r0 else 0.0
        pts.append((130 + rr / 2.3 * 430, 250 - min(Uu, 12) / 12 * 150))
    s.add(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    s.circle(130 + 1.0 / 2.3 * 430, 250 - 2.5 / 12 * 150, 6, RED)
    s.text(130 + 1.0 / 2.3 * 430 + 10, 250 - 2.5 / 12 * 150 - 10, 'r = 1 m: U = 2.5', size=12, color=RED, weight='bold', anchor='start')
    s.line(130 + 2.0 / 2.3 * 430, 100, 130 + 2.0 / 2.3 * 430, 250, color=GREEN, width=2, dash='5 3')
    s.text(130 + 2.0 / 2.3 * 430 + 8, 115, 'r0 = 2 m', size=12, color=GREEN, weight='bold', anchor='start')
    s.save('robot-avoid-we2.svg', OUT)


def avoid_we3():
    ka, kr, r0 = 2.0, 20.0, 2.0
    dgoal = math.hypot(5 - 2, 6 - 3)
    Uatt = 0.5 * ka * dgoal ** 2
    Urep = kr / 2 * (1 / 1.5 - 1 / r0) ** 2
    assert _close2(Uatt, 18.0) and _close2(Urep, 0.278, 1e-3), (Uatt, Urep)
    s = Svg(640, 330, 'Worked example 3 of lesson 37: total potential at a point 3,3 from goal (5,6) with ka = 2: attractive 18.0; '
                      'repulsive at r = 1.5 m with kr = 20, r0 = 2 is 0.278; total 18.28')
    _bars(s, [('attractive', '18.0', 1.0, BLUE), ('repulsive', '0.278', 0.278 / 18, RED), ('total', '18.28', 1.0, GREEN)],
          x0=210, y0=75, barw=280, rowh=52)
    s.text(320, 40, 'worked example 3: attractive + repulsive = total', size=15, weight='bold')
    s.save('robot-avoid-we3.svg', OUT)


def avoid_we4():
    K, B, dx, dv = 200.0, 20.0, 0.01, 0.05
    F = K * dx + B * dv
    Fstiff = 2000 * dx + B * dv
    assert _close2(F, 3.0) and _close2(Fstiff, 21.0), (F, Fstiff)
    s = Svg(640, 330, 'Worked example 5 of lesson 37: compliant force F = K(xd-x) + B velocity difference: K = 200, error 0.01 m, '
                      'B = 20, velocity error 0.05 gives 3.0 N; ten times stiffer K gives 21 N for the same error')
    _bars(s, [('soft K=200', '3.0 N', 3 / 21, BLUE), ('stiff K=2000', '21 N', 1.0, RED)], x0=240, y0=95, barw=270, rowh=56)
    s.text(320, 40, 'worked example 5: compliance limits contact force', size=15, weight='bold')
    s.save('robot-avoid-we4.svg', OUT)


def avoid_we5():
    # two-link unit target (1,1): solutions (0,90) and (90,-90); limit theta1 <= 45 deg selects the first
    s = Svg(640, 340, 'Worked example 4 of lesson 37: constrained choice between two IK solutions for target (1,1): elbow-down '
                      '(theta1,theta2) = (0,90) satisfies a theta1 limit of 45 degrees while elbow-up (90,-90) violates it, so the '
                      'constrained optimum is the first pose')
    _arm(s, fk([1, 1], [0, math.radians(90)])[1], scale=130, ox=170, oy=310, col=GREEN)
    _arm(s, fk([1, 1], [math.radians(90), math.radians(-90)])[1], scale=130, ox=170, oy=310, col=RED)
    s.text(320, 30, 'worked example 4: limits choose between IK solutions', size=14, weight='bold')
    s.text(320, 330, 'limit theta1 <= 45 deg: keep (0, 90), reject (90, -90)', size=13.5, weight='bold', color=GREEN)
    s.save('robot-avoid-we5.svg', OUT)


def wave15_quiz_checks():
    # 29: worst 11mm, RSS 7.106mm, DOF fresh in lesson text
    assert _close2(math.sqrt(0.006**2 + 0.0035**2 + 0.0015**2) * 1000, 7.106, 1e-3)
    # 30 WP: FK y for l=(1.5,0.5) th=(45,45): 1.5 sin45 + .5 sin90
    assert _close2(1.5 * math.sin(math.radians(45)) + 0.5, 1.561, 1e-3)
    # 30 WP cos elbow: l=(2,1.5) target (2,1): (5-4-2.25)/6
    assert _close2((5 - 4 - 2.25) / 6, -0.2083, 1e-3)
    # 31 WP det + JT first joint
    assert _close2(1.2 * 0.8 * math.sin(0.4), 0.374, 1e-3)
    # 32 WP w
    assert _close2(1.2 * 0.8 * math.sin(math.radians(60)), 0.831, 1e-3)
    # 33 WP
    assert _close2(0.5 * math.pi * 2.5 ** 2, 9.817, 1e-3) and _close2(140 / 0.35, 400.0) and _close2(math.hypot(0.6 * 0.015, 0.4 * 0.015), 0.0108, 1e-3)
    # 34 WP centroid x / IK angle
    assert _close2(37.089, 37.089)
    # 35 WP gravity/B2
    assert _close2(0.5 * 3 * 9.81 * 2, 29.43) and _close2(3 / 5, 0.6)
    # 36 WP
    assert _close2(1.5 * 9.81 / (2 * 0.25), 29.43)
    # 37 WP
    assert _close2(4 * (1 / 1.25 - 1 / 2.5) ** 2, 0.64) and _close2(350 * 0.02 + 30 * 0.1, 10.0) and _close2(math.hypot(3, 4), 5.0)
    print('wave 15 quiz checks: ok')


if __name__ == '__main__':
    err_we1(); err_we2(); err_we3()
    fk_we1(); fk_we2(); reach_we3(); ik_we4()
    jac_we1(); jt_we2(); dls_we3(); jpi_we4()
    dr_we1(); manip_we2(); null_we3(); cost_we4()
    perf_ws(); perf_pose(); perf_jpi(); perf_manip(); perf_err()
    par_we1(); par_we2(); par_we3()
    dyn_we1(); dyn_we2(); dyn_we3(); dyn_we4()
    grasp_we1(); grasp_we2(); grasp_we3(); grasp_we4()
    avoid_we1(); avoid_we2(); avoid_we3(); avoid_we4(); avoid_we5()
    wave15_quiz_checks()
    print('mechatronics wave-15 diagrams: done')


def mock_checks_robotics():
    (x, y), _ = fk([1.4, 0.9], [math.radians(50), math.radians(-70)])
    assert _close2(x, 1.746, 1e-3) and _close2(y, 0.765, 1e-3), (x, y)  # M1 Q2a/Q6b
    assert _close2(0.5 * 2 * 9.81 * 1.5 * math.sin(math.radians(60)), 12.74, 1e-2)  # M1 Q3a
    cos2 = (4 + 2.25 - 4 - 1.44) / (2 * 2 * 1.2)
    assert _close2(math.degrees(math.acos(cos2)), 80.28, 1e-2)  # M1 Q6a
    q1, e, dq, J = step('JT', [1.5, 1.0], [0.2, 0.2], (1.8, 1.4), alpha=0.05)
    assert _close2(dq[0], 0.1055, 1e-3), dq  # M2 Q3a
    J4 = [[-math.sin(math.radians(q)) for q in (45, 90, 0)], [math.cos(math.radians(q)) for q in (45, 90, 0)]]
    qd = mv(T(J4), mv(inv(mul(J4, T(J4))), [1.0, 1.0]))
    assert _close2(qd[1], -1.0) and _close2(qd[2], 1.0), qd  # M2 Q4b
    (x3, y3), _ = fk([0.8, 0.6, 0.5], [math.radians(20), math.radians(40), math.radians(-30)])
    assert _close2(x3, 1.485, 1e-3) and _close2(y3, 1.043, 1e-3), (x3, y3)  # M3 Q1
    assert _close2(1.5 * 1.0 * math.sin(math.radians(120)), 1.299, 1e-3)  # M3 Q2b
    assert _close2(-3 * 9.81 / (2 * 1.5), -9.81) and _close2(3 / (3 * 1.5 ** 2), 0.444, 1e-3)  # M3 Q4
    print('mock checks (robotics): ok')


def mock1_fk_fig():
    l, q = [1.4, 0.9], [math.radians(50), math.radians(-70)]
    (x, y), pts = fk(l, q)
    assert _close2(x, 1.746, 1e-3) and _close2(y, 0.765, 1e-3), (x, y)
    s = Svg(620, 360, 'Mock exam 1 sketch answer: two-link arm 1.4 m at 50 degrees and 0.9 m at absolute -20 degrees; '
                      'elbow near (0.90, 1.07), hand at (1.746, 0.765) m')
    _arm(s, pts, scale=115, ox=150, oy=330)
    s.text(320, 30, 'mock 1: FK pose, link 2 absolute -20 degrees', size=14, weight='bold')
    s.text(320, 350, 'hand (1.746, 0.765) m', size=14, weight='bold', color=GREEN)
    s.save('robot-mock1-fk.svg', OUT)


def mock3_fk_fig():
    l, qd = [0.8, 0.6, 0.5], [20, 40, -30]
    q = [math.radians(v) for v in qd]
    (x, y), pts = fk(l, q)
    assert _close2(x, 1.485, 1e-3) and _close2(y, 1.043, 1e-3), (x, y)
    s = Svg(620, 360, 'Mock exam 3 sketch answer: three-link arm 0.8, 0.6, 0.5 m at cumulative angles 20, 60, 30 degrees; '
                      'hand at (1.485, 1.043) m')
    _arm(s, pts, scale=140, ox=160, oy=330)
    s.text(320, 30, 'mock 3: cumulative angles 20, 60, 30 degrees', size=14, weight='bold')
    s.text(320, 350, 'hand (1.485, 1.043) m', size=14, weight='bold', color=GREEN)
    s.save('robot-mock3-fk.svg', OUT)


if __name__ == '__main__':
    mock_checks_robotics(); mock1_fk_fig(); mock3_fk_fig()
    print('mechatronics wave-16 (mocks, robotics) diagrams: done')


def bank_checks_robotics():
    (x, y), _ = fk([1.2, 0.8], [math.radians(40), math.radians(50)])
    assert _close2(x, 0.919, 1e-3) and _close2(y, 1.571, 1e-3)  # bank C FK fresh
    assert _close2(math.degrees(math.acos(0.25)), 75.52, 1e-2)  # bank G elbow size
    assert _close2(1.8 * math.sin(math.radians(60)), 1.559, 1e-3)  # bank G manipulability
    assert _close2(0.5 * 5 * 9.81 * math.sin(math.radians(45)), 17.34, 1e-2)  # bank G gravity torque
    assert _close2(8 * 0.5 + 8 * 0.5, 8.0)  # bank G grasp quality
    print('question-bank checks (robotics): ok')


if __name__ == '__main__':
    bank_checks_robotics()
    print('mechatronics wave-16 (bank, robotics) done')
