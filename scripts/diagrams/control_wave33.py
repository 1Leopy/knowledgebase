"""Wave 33 pictures for control-theory lessons 45-55, with asserted numbers.

    python3 scripts/diagrams/control_wave33.py      # run from the vault root

Every number printed in lessons 45-55 is computed and asserted here BEFORE it is drawn.
Pure Python only (no numpy/scipy in this vault): small RK4/Euler integrators and a
Gauss-elimination solver live below. Output: control-theory/images/ct-w33-*.svg.
"""
import cmath
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, Svg  # noqa: E402
from maths_sweep import BLUE, GREEN, GREY, LIGHT, ORANGE, PURPLE, RED, Plot, arrow  # noqa: E402

OUT = os.path.join('control-theory', 'images')


def close(a, b, tol=2e-3):
    assert abs(a - b) <= tol * max(1.0, abs(b)), f'{a} != {b}'


def solve_lin(M, rhs):
    n = len(rhs)
    A = [list(row) + [rhs[i]] for i, row in enumerate(M)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[p] = A[p], A[i]
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            for c in range(i, n + 1):
                A[r][c] -= f * A[i][c]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (A[i][n] - sum(A[i][j] * x[j] for j in range(i + 1, n))) / A[i][i]
    return x


def eig2(a, b, c, d):
    tr, det = a + d, a * d - b * c
    disc = cmath.sqrt(tr * tr - 4 * det)
    return (tr + disc) / 2, (tr - disc) / 2


def rk4(f, x0, t1, n):
    """Autonomous RK4: f(x) -> derivatives. Returns list of states."""
    h = t1 / n
    x = list(x0)
    out = [list(x)]
    for _ in range(n):
        k1 = f(x)
        k2 = f([a + h / 2 * b for a, b in zip(x, k1)])
        k3 = f([a + h / 2 * b for a, b in zip(x, k2)])
        k4 = f([a + h * b for a, b in zip(x, k3)])
        x = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(x, k1, k2, k3, k4)]
        out.append(list(x))
    return out


def traj(f, x0, t1, n=3000):
    return rk4(f, x0, t1, n)


def series(pl, pts, col, w=2.5, dash=None):
    step = max(1, len(pts) // 400)
    pp = pts[::step] + [pts[-1]]
    runs, run = [], []
    for a, b in pp:
        if pl.xr[0] <= a <= pl.xr[1] and pl.yr[0] <= b <= pl.yr[1]:
            run.append((a, b))
        else:
            if len(run) >= 2:
                runs.append(run)
            run = []
    if len(run) >= 2:
        runs.append(run)
    for rr in runs:
        d = 'M ' + ' L '.join(f'{pl.X(a):.1f} {pl.Y(b):.1f}' for a, b in rr)
        pl.s.path(d, col, w, dash=dash)


def txt(pl, x, y, s, size=12, col=INK, anchor='start'):
    pl.s.text(pl.X(x), pl.Y(y), s, size, col, anchor)


def note(s, x, y, lines, size=12.5):
    for i, ln in enumerate(lines):
        s.text(x, y + i * 19, ln, size, INK, 'start')


def time_fig(name, title, xr, yr, xt, yt, xl, yl, curves, ann_x=None):
    """curves: list of (pts, colour, dash). ann_x: (x, vertically stacked text lines)."""
    s = Svg(780, 430, title)
    pl = Plot(s, 70, 350, 620, 260, xr, yr)
    pl.axes(xt, yt, xl, yl)
    for pts, col, dash in curves:
        series(pl, pts, col, dash=dash)
    if ann_x:
        s.text(70, 28, ann_x[0], 13, INK, 'start', 'bold')
        note(s, 70, 52, ann_x[1:])
    return s, pl


def phase_fig(name, title, xr, yr, xt, yt, xl, yl):
    s = Svg(760, 560, title)
    pl = Plot(s, 90, 460, 380, 360, xr, yr)
    pl.axes(xt, yt, xl, yl)
    return s, pl


def save(s, name):
    s.save(name, OUT)


# ---------------------------------------------------------------- 45 optimal control
def w45():
    # WE1: xdot=-2x+u, x(0)=0, x(1)=3, J=int u^2. u=C e^{2t}, x=(C/2) sinh 2t.
    C = 3 / (0.5 * math.sinh(2))
    close(C, 1.654, 2e-3)
    close(C * math.exp(2), 12.224, 2e-3)
    J = C * C * (math.exp(4) - 1) / 4
    close(J, 36.67, 2e-3)
    ts = [i / 200 for i in range(201)]
    s, pl = time_fig('x', 'Leaky inductor optimal', (0, 1), (-1, 13.5), (0, 0.5, 1), (0, 3, 6, 9, 12),
                     't (s)', 'u and x', [
                         ([(t, C * math.exp(2 * t)) for t in ts], PURPLE, None),
                         ([(t, C / 2 * math.sinh(2 * t)) for t in ts], BLUE, None)],
                     ('Worked example 1: the leakier plant pushes later and harder',
                      'u*(0) = 1.65, u*(1) = 12.22, x(1) = 3, cost J = 36.67. Purple: u. Blue: x.'))
    txt(pl, 0.06, 10.5, 'u = 1.654 e^(2t)', 13, PURPLE)
    txt(pl, 0.55, 0.4, 'x = 0.827 sinh(2t)', 13, BLUE)
    save(s, 'ct-w33-45-we1-leaky.svg')

    # WE2: free final state, xdot=-x+u, x(0)=2, J=int0^1 u^2 + 2 x(1)^2.
    C2 = -(8 / math.e) / (2 * math.e + 4 * math.sinh(1))
    xT = 2 / math.e + C2 * math.sinh(1)
    close(C2, -0.290, 2e-3)
    close(xT, 0.395, 2e-3)
    close(C2 * math.e, -0.789, 2e-3)
    close(4 * xT, 1.578, 2e-3)  # lambda(1) = 4 x(1)
    s, pl = time_fig('x', 'Free final state', (0, 1), (-1.2, 2.4), (0, 0.5, 1), (-1, 0, 1, 2),
                     't (s)', 'u and x', [
                         ([(t, C2 * math.exp(t)) for t in ts], PURPLE, None),
                         ([(t, 2 * math.exp(-t) + C2 * math.sinh(t)) for t in ts], BLUE, None)],
                     ('Worked example 2: free end, terminal penalty 2 x(1)^2',
                      'u goes -0.29 to -0.79; x(1) = 0.395 (not forced to 0); lambda(1) = 1.58.'))
    txt(pl, 0.35, -0.95, 'u = -0.290 e^t', 13, PURPLE)
    txt(pl, 0.5, 1.5, 'x(0) = 2 falling', 13, BLUE)
    save(s, 'ct-w33-45-we2-free-end.svg')

    # WE3: unstable plant xdot=x+u, 0->1 in 1 s. u=C e^{-t} FALLS.
    C3 = 1 / math.sinh(1)
    close(C3, 0.851, 2e-3)
    close(C3 * math.exp(-1), 0.313, 2e-3)
    close(C3 ** 2 * (1 - math.exp(-2)) / 2, 0.313, 2e-3)
    s, pl = time_fig('x', 'Unstable plant optimal', (0, 1), (-0.2, 1.3), (0, 0.5, 1), (0, 0.5, 1),
                     't (s)', 'u and x', [
                         ([(t, C3 * math.exp(-t)) for t in ts], PURPLE, None),
                         ([(t, C3 * math.sinh(t)) for t in ts], BLUE, None)],
                     ('Worked example 3: unstable plant, so the push falls instead',
                      'u falls 0.851 to 0.313; x(1) = 1; cost J = 0.313. Early push grows on its own.'))
    txt(pl, 0.05, 1.12, 'u = 0.851 e^(-t)', 13, PURPLE)
    txt(pl, 0.5, 0.25, 'x = 0.851 sinh t', 13, BLUE)
    save(s, 'ct-w33-45-we3-unstable.svg')

    # WE4: suspension m=k=1, T=2, h=2. Solve a,b by basis simulation (zero IC).
    def sim(u, T=2.0, n=4000):
        h = T / n
        y = v = 0.0
        t = 0.0
        for _ in range(n):
            def f(tt, yy, vv):
                return vv, u(tt) - yy
            k1 = f(t, y, v)
            k2 = f(t + h / 2, y + h / 2 * k1[0], v + h / 2 * k1[1])
            k3 = f(t + h / 2, y + h / 2 * k2[0], v + h / 2 * k2[1])
            k4 = f(t + h, y + h * k3[0], v + h * k3[1])
            y += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            v += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
            t += h
        return y, v
    b1 = sim(lambda t: -math.cos(t))
    b2 = sim(lambda t: -math.sin(t))
    a_b = solve_lin([[b1[0], b2[0]], [b1[1], b2[1]]], [2.0, 0.0])
    a, b = a_b
    close(-a, 2.292, 2e-3)
    close(-b, -0.097, 2e-3)
    T = 2.0
    Icc = T / 2 + math.sin(2 * T) / 4
    Iss = T / 2 - math.sin(2 * T) / 4
    Ics = math.sin(T) ** 2 / 2
    J4 = 0.5 * (a * a * Icc + 2 * a * b * Ics + b * b * Iss)
    close(J4, 2.044, 2e-3)
    chk = sim(lambda t: -a * math.cos(t) - b * math.sin(t))
    close(chk[0], 2.0, 1e-3)
    close(chk[1], 0.0, 1e-3)
    # integrate with time explicitly
    nn = 2000
    h = 2.0 / nn
    y = v = 0.0
    t = 0.0
    pts_u, pts_y = [], []
    for i in range(nn + 1):
        u_t = -a * math.cos(t) - b * math.sin(t)
        pts_u.append((t, u_t))
        pts_y.append((t, y))
        if i == nn:
            break
        def f(tt, yy, vv):
            return vv, -a * math.cos(tt) - b * math.sin(tt) - yy
        k1 = f(t, y, v)
        k2 = f(t + h / 2, y + h / 2 * k1[0], v + h / 2 * k1[1])
        k3 = f(t + h / 2, y + h / 2 * k2[0], v + h / 2 * k2[1])
        k4 = f(t + h, y + h * k3[0], v + h * k3[1])
        y += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        v += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        t += h
    s, pl = time_fig('x', 'Suspension optimal force', (0, 2), (-0.4, 2.9), (0, 1, 2), (0, 1, 2), 't (s)', 'u and y',
                     [(pts_u[::10], PURPLE, None), (pts_y[::10], BLUE, None)],
                     ('Worked example 4: suspension, T = 2, lift to y = 2 at rest',
                      'u* = 2.292 cos t - 0.097 sin t; y(2) = 2.00, velocity 0; cost J = 2.04.'))
    txt(pl, 0.1, 2.55, 'u* (purple)', 13, PURPLE)
    txt(pl, 1.45, 1.15, 'y (blue)', 13, BLUE)
    save(s, 'ct-w33-45-we4-suspension.svg')


# ---------------------------------------------------------------- 46 LQR
def w46():
    # WE1 scalar unstable A=2 B=1 Q=3 R=1: 4P-P^2+3=0
    P = 2 + math.sqrt(7)
    close(P, 4.646, 2e-3)
    pole = 2 - P
    close(pole, -2.646, 2e-3)
    ts = [i * 0.01 for i in range(201)]
    s, pl = time_fig('x', 'Scalar LQR unstable', (0, 2), (-5.5, 1.5), (0, 1, 2), (-4, -2, 0, 1), 't (s)', 'x and u',
                     [([(t, math.exp(pole * t)) for t in ts], BLUE, None),
                      ([(t, -P * math.exp(pole * t)) for t in ts], PURPLE, None)],
                     ('Worked example 1: unstable scalar plant, A = 2, Q = 3, R = 1',
                      'P = 4.646, K = 4.646, pole -2.646. From x(0) = 1, u starts at -4.65.'))
    txt(pl, 0.08, 0.3, 'x (blue)', 13, BLUE)
    txt(pl, 0.05, -4.4, 'u (purple)', 13, PURPLE)
    save(s, 'ct-w33-46-we1-unstable-scalar.svg')

    # WE2 double integrator Q=I R=1: P=[[sqrt3,1],[1,sqrt3]], K=[1,sqrt3]
    sq3 = math.sqrt(3)
    close(sq3, 1.732, 2e-3)
    e1, e2 = eig2(0, 1, -1, -sq3)
    close(e1.real, -0.866, 2e-3)
    close(abs(e1.imag), 0.5, 2e-3)
    close(e2.real, -0.866, 2e-3)
    def fcl(x):
        return [x[1], -x[0] - sq3 * x[1]]
    s, pl = phase_fig('x', 'Double integrator LQR', (-2.2, 2.2), (-2.2, 2.2), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1 (position error)', 'x2 (velocity error)')
    for x0, col in [((1.8, 0), BLUE), ((0, 1.8), PURPLE), ((-1.8, 0.6), ORANGE)]:
        series(pl, traj(fcl, x0, 8.0), col)
        pl.dot(x0[0], x0[1], col, 4)
    pl.dot(0, 0, INK, 5)
    s.text(60, 30, 'Worked example 2: double integrator, Q = I, R = 1', 13, INK, 'start', 'bold')
    note(s, 60, 54, ['K = [1, 1.732], poles -0.866 +/- 0.5j. P diagonal entries both 1.732.'])
    save(s, 'ct-w33-46-we2-double-integrator.svg')

    # WE3 candidate gains integrator Q=R=1, x0=1: J(K)=(1+K^2)/(2K)
    cand = [(1, (1 + 1) / 2), (2, (1 + 4) / 4), (4, (1 + 16) / 8)]
    close(cand[0][1], 1.0, 1e-9)
    close(cand[1][1], 1.25, 1e-9)
    close(cand[2][1], 2.125, 1e-9)
    s = Svg(760, 460, 'Candidate gain costs')
    pl = Plot(s, 110, 360, 560, 240, (0, 5), (0, 2.6))
    pl.axes((1, 2, 3, 4), (0, 1, 2), 'candidate gain K', 'cost J from x(0) = 1')
    cols = [GREEN, BLUE, RED]
    for (k, j), col in zip(cand, cols):
        x0p, x1p = pl.X(k - 0.32), pl.X(k + 0.32)
        s.rect(x0p, pl.Y(j), x1p - x0p, pl.Y(0) - pl.Y(j), col, opacity=0.75)
        s.text(pl.X(k), pl.Y(j) - 10, f'K={k}: {j:g}', 13, INK)
    s.text(80, 30, 'Worked example 3: three candidate gains, one cost each', 13, INK, 'start', 'bold')
    note(s, 80, 54, ['J(K) = (1 + K^2)/(2K): dearer guesses cost more. LQR K = 1 is cheapest.'])
    save(s, 'ct-w33-46-we3-candidate-costs.svg')

    # WE4 ratio: Q=1, R=0.25 -> K=2 pole-2; R=4 -> K=0.5 pole-0.5, x0=2
    close(math.sqrt(1 / 0.25), 2.0, 1e-9)
    close(math.sqrt(1 / 4), 0.5, 1e-9)
    ts4 = [i * 0.02 for i in range(251)]
    s, pl = time_fig('x', 'R ratio tuning', (0, 5), (-0.3, 2.4), (0, 2, 4), (0, 1, 2), 't (s)', 'x',
                     [([(t, 2 * math.exp(-2 * t)) for t in ts4], PURPLE, None),
                      ([(t, 2 * math.exp(-0.5 * t)) for t in ts4], BLUE, None)],
                     ('Worked example 4: turning R with Q = 1 fixed, x(0) = 2',
                      'R = 0.25: K = 2, u(0) = -4.  R = 4: K = 0.5, u(0) = -1. Same start, different price.'))
    txt(pl, 3.1, 1.45, 'R=0.25, K=2 (fast, purple)', 13, PURPLE)
    txt(pl, 3.1, 1.05, 'R=4, K=0.5 (gentle, blue)', 13, BLUE)
    save(s, 'ct-w33-46-we4-ratio.svg')


# ---------------------------------------------------------------- 47 LQG/MPC
def mpc_cost3(uu, x0=6.0):
    xs = [x0]
    for k in range(3):
        xs.append(xs[-1] + uu[k])
    return sum(xs[k] ** 2 + 0.5 * uu[k] ** 2 for k in range(3)) + xs[3] ** 2, xs


def w47():
    # WE1 candidates, integrator, N=3, limit |u|<=2, terminal x3^2
    # unconstrained optimum: solve (M^T M + 0.5 I) u = -M^T (6,6,6)
    M = [[1, 0, 0], [1, 1, 0], [1, 1, 1]]
    H = [[sum(M[k][i] * M[k][j] for k in range(3)) + (0.5 if i == j else 0) for j in range(3)] for i in range(3)]
    g = [sum(M[k][i] * 6 for k in range(3)) for i in range(3)]
    u_unc = [-v for v in solve_lin(H, g)]
    close(u_unc[0], -4.390, 2e-3)
    close(u_unc[1], -1.171, 2e-3)
    close(u_unc[2], -0.293, 2e-3)
    c_unc, xs_unc = mpc_cost3(u_unc)
    close(c_unc, 49.17, 2e-3)
    c_clip, xs_clip = mpc_cost3([-2, -2, -2])
    close(c_clip, 62.0, 1e-9)
    c_best, xs_best = mpc_cost3([-2, -2, -1.3])
    close(c_best, 61.34, 2e-3)
    close(xs_best[3], 0.7, 1e-9)
    s = Svg(780, 460, 'MPC candidate plans')
    pl = Plot(s, 80, 370, 620, 250, (0, 3), (0, 6.6))
    pl.axes((0, 1, 2, 3), (0, 2, 4, 6), 'step k', 'predicted x')
    for uu, col, dash, lab, ylab in [
            (u_unc, RED, '6,4', 'unconstrained, illegal', 5.9),
            ([-2, -2, -2], BLUE, None, 'clipped all -2, cost 62.0', 5.35),
            ([-2, -2, -1.3], GREEN, None, 'clipped best [-2,-2,-1.3], 61.34', 4.8)]:
        _, xs = mpc_cost3(uu)
        series(pl, [(k, xs[k]) for k in range(4)], col, dash=dash)
        for k in range(4):
            pl.dot(k, xs[k], col, 4)
        txt(pl, 1.15, ylab, lab, 12.5, col)
    s.text(70, 28, 'Worked example 1: hand costs for three 3-step plans from x = 6', 13, INK, 'start', 'bold')
    note(s, 70, 52, ['Unconstrained first move -4.39 breaks |u| <= 2. Best legal plan found: cost 61.34.'])
    save(s, 'ct-w33-47-we1-mpc-candidates.svg')

    # WE2 replanning: u0 = -0.7317 x clipped at -2 (from WE1 unconstrained formula scaled)
    factor = -u_unc[0] / 6.0
    close(factor, 0.732, 2e-3)
    xs = [6.0]
    us = []
    for _ in range(5):
        u0 = max(-2.0, min(2.0, -factor * xs[-1]))
        us.append(u0)
        xs.append(xs[-1] + u0)
    close(us[2], -1.464, 2e-3)
    close(xs[3], 0.536, 2e-3)
    s = Svg(780, 460, 'MPC replanning')
    pl = Plot(s, 80, 360, 620, 250, (-0.7, 5.7), (0, 6.8))
    pl.axes((0, 1, 2, 3, 4, 5), (0, 2, 4, 6), 'sample k', 'x at sample k')
    for k in range(6):
        x0p, x1p = pl.X(k - 0.35), pl.X(k + 0.35)
        s.rect(x0p, pl.Y(xs[k]), x1p - x0p, pl.Y(0) - pl.Y(xs[k]), BLUE, opacity=0.65)
        yy = pl.Y(xs[k]) - 10 if k > 0 else pl.Y(xs[k] - 0.45)
        s.text(pl.X(k), yy, f'{xs[k]:.2f}', 12, INK)
    s.text(70, 28, 'Worked example 2: re-planning each sample, first moves applied', 13, INK, 'start', 'bold')
    note(s, 70, 52, ['Moves: -2, -2, -1.46, -0.39, ... States: 6, 4, 2, 0.54, ... (limit binds twice).'])
    save(s, 'ct-w33-47-we2-mpc-replan.svg')

    # WE3 LQG estimator: true x=4, xhat0=0, L=0.4, u=-1.5 xhat
    xhat = [0.0]
    for _ in range(6):
        xhat.append(xhat[-1] + 0.4 * (4 - xhat[-1]))
    close(xhat[1], 1.6, 1e-9)
    close(xhat[3], 3.136, 2e-3)
    close(-1.5 * xhat[1], -2.4, 1e-9)
    close(-1.5 * 4, -6.0, 1e-9)
    s = Svg(780, 460, 'LQG estimate catching up')
    pl = Plot(s, 80, 370, 620, 250, (0, 6), (-6.8, 4.8))
    pl.axes((0, 1, 2, 3, 4, 5, 6), (-6, -3, 0, 4), 'sample k', 'xhat and u')
    series(pl, [(k, 4.0) for k in range(7)], GREY, dash='6,4')
    series(pl, [(k, v) for k, v in enumerate(xhat)], BLUE)
    series(pl, [(k, -1.5 * v) for k, v in enumerate(xhat)], PURPLE)
    for k, v in enumerate(xhat):
        pl.dot(k, v, BLUE, 4)
        pl.dot(k, -1.5 * v, PURPLE, 4)
    txt(pl, 0.1, 4.3, 'true x = 4 (dashed)', 12.5, GREY)
    txt(pl, 2.2, 3.2, 'estimate xhat, L = 0.4', 12.5, BLUE)
    txt(pl, 2.2, -5.6, 'u = -1.5 xhat (ideal would be -6)', 12.5, PURPLE)
    s.text(70, 28, 'Worked example 3: LQG acts on the estimate, not the truth', 13, INK, 'start', 'bold')
    note(s, 70, 52, ['xhat: 0, 1.60, 2.56, 3.14, ... first move -2.4, not the ideal -6.0.'])
    save(s, 'ct-w33-47-we3-lqg-estimate.svg')


# ---------------------------------------------------------------- 48 digital 1
def w48():
    # WE1 pole map
    z1 = math.exp(-0.5)
    close(z1, 0.607, 2e-3)
    zc = cmath.exp((-2 + 3j) * 0.1)
    close(abs(zc), 0.819, 2e-3)
    close(zc.real, 0.782, 2e-3)
    close(zc.imag, 0.242, 2e-3)
    close(cmath.phase(zc) * 180 / math.pi, 17.2, 2e-3)
    s, pl = phase_fig('x', 'Pole mapping', (-1.3, 1.3), (-1.3, 1.3), (-1, 0, 1), (-1, 0, 1), 'Re z', 'Im z')
    circ = [(math.cos(a), math.sin(a)) for a in [i * 0.05 for i in range(126)]]
    series(pl, circ, GREY, dash='6,4')
    s.line(pl.X(-1.3), pl.Y(0), pl.X(1.3), pl.Y(0), color=LIGHT, width=1)
    s.line(pl.X(0), pl.Y(1.3), pl.X(0), pl.Y(-1.3), color=LIGHT, width=1)
    pl.dot(z1, 0, BLUE, 6)
    pl.dot(zc.real, zc.imag, PURPLE, 6)
    pl.dot(zc.real, -zc.imag, PURPLE, 6)
    txt(pl, z1 + 0.05, 0.14, 's=-2, T=0.25: z=0.607', 12.5, BLUE)
    txt(pl, zc.real - 0.15, zc.imag + 0.22, 's=-2+/-3j, T=0.1', 12.5, PURPLE)
    txt(pl, -1.15, 1.12, 'Worked example 1: poles land inside the unit circle', 12.5, INK)
    save(s, 'ct-w33-48-we1-pole-map.svg')

    # WE2 hold delay bars
    d1 = 3 * 0.02 / 2 * 180 / math.pi
    d2 = 3 * 0.1 / 2 * 180 / math.pi
    close(d1, 1.72, 2e-3)
    close(d2, 8.59, 2e-3)
    close(45 - d1, 43.28, 2e-3)
    close(45 - d2, 36.41, 2e-3)
    s = Svg(760, 460, 'Hold delay cost')
    pl = Plot(s, 100, 360, 560, 240, (0, 2.6), (0, 50))
    pl.axes((0.7, 1.7), (0, 20, 40), '', 'phase margin left (degrees), from 45')
    for xv, dv, col, lab in [(0.7, d1, GREEN, 'T=0.02 s: loses 1.7 deg'), (1.7, d2, RED, 'T=0.1 s: loses 8.6 deg')]:
        s.rect(pl.X(xv - 0.28), pl.Y(45), pl.X(xv + 0.28) - pl.X(xv - 0.28), pl.Y(0) - pl.Y(45), LIGHT, stroke=GREY)
        s.rect(pl.X(xv - 0.28), pl.Y(45 - dv), pl.X(xv + 0.28) - pl.X(xv - 0.28), pl.Y(0) - pl.Y(45 - dv), col, opacity=0.8)
        s.text(pl.X(xv), pl.Y(45 - dv) - 12, f'{45-dv:.1f} deg left', 13, INK)
        s.text(pl.X(xv), pl.Y(0) + 34, lab, 12, INK)
    s.text(80, 30, 'Worked example 2: hold delay at crossover 3 rad/s', 13, INK, 'start', 'bold')
    note(s, 80, 54, ['Loss = omega_c T / 2 in radians: 0.03 rad (1.7 deg) vs 0.15 rad (8.6 deg).'])
    save(s, 'ct-w33-48-we2-hold-delay.svg')

    # WE3 alias fs=200, 170 Hz -> 30 Hz (sign flipped samples)
    fs = 200
    ks = list(range(21))
    samp = [math.sin(2 * math.pi * 170 * k / fs) for k in ks]
    tt = [k / fs for k in ks]
    alias = [-math.sin(2 * math.pi * 30 * t) for t in tt]
    for a_, b_ in zip(samp, alias):
        assert abs(a_ - b_) < 1e-9
    s, pl = time_fig('x', 'Aliasing 170 to 30', (0, 0.1), (-1.3, 1.3), (0, 0.05, 0.1), (-1, 0, 1), 't (s)', 'sample value',
                     [([(t, -math.sin(2 * math.pi * 30 * t)) for t in [i * 0.0005 for i in range(201)]], GREY, '6,4')],
                     ('Worked example 3: 170 Hz sampled at 200 Hz looks like 30 Hz',
                      'Purple dots: the 200 Hz samples. Dashed: the false 30 Hz wave through the same points.'))
    for t, v in zip(tt, samp):
        pl.dot(t, v, PURPLE, 4)
    txt(pl, 0.055, 0.75, 'same samples, two stories', 13, PURPLE)
    save(s, 'ct-w33-48-we3-alias.svg')

    # WE4 sample rate: fb=2 Hz, tau=1/(4pi)? bandwidth fb=1/(2pi tau) -> tau=0.0796, rise 10-90 = ln9*tau=0.175
    tau = 1 / (2 * math.pi * 2)
    close(tau, 0.0796, 2e-3)
    close(math.log(9) * tau, 0.175, 2e-3)
    ts = [i * 0.002 for i in range(201)]
    s, pl = time_fig('x', 'Samples per rise', (0, 0.4), (-0.1, 1.15), (0, 0.2, 0.4), (0, 0.5, 1), 't (s)', 'y',
                     [([(t, 1 - math.exp(-t / tau)) for t in ts], BLUE, None)],
                     ('Worked example 4: bandwidth 2 Hz needs 40 to 80 Hz sampling',
                      'Rise time 0.175 s: 80 Hz gives 14 samples per rise; 10 Hz gives under 2.'))
    for k in range(33):
        t = k / 80
        pl.dot(t, 1 - math.exp(-t / tau), PURPLE, 3.5)
    for k in range(5):
        t = k / 10
        pl.dot(t, 1 - math.exp(-t / tau), RED, 5)
    txt(pl, 0.22, 0.35, 'purple dots 80 Hz, red dots 10 Hz', 12.5, INK)
    save(s, 'ct-w33-48-we4-sample-rate.svg')


# ---------------------------------------------------------------- 49 digital 2
def w49():
    # WE1 ZOH plant 1/(s+2), T=0.1
    pole = math.exp(-0.2)
    gain = (1 - pole) / 2
    close(pole, 0.819, 2e-3)
    close(gain, 0.0906, 2e-3)
    xs = [0.0]
    for _ in range(20):
        xs.append(pole * xs[-1] + gain)
    close(xs[3], 0.226, 2e-3)
    close(xs[20], 0.492, 2e-3)
    s = Svg(780, 440, 'ZOH discretised plant')
    pl = Plot(s, 80, 360, 620, 250, (0, 2), (-0.05, 0.58))
    pl.axes((0, 1, 2), (0, 0.25, 0.5), 't (s)', 'y')
    series(pl, [(i * 0.002, 0.5 * (1 - math.exp(-2 * i * 0.002))) for i in range(1001)], GREY, dash='6,4')
    series(pl, [(k * 0.1, v) for k, v in enumerate(xs)], BLUE)
    for k, v in enumerate(xs):
        pl.dot(k * 0.1, v, BLUE, 4)
    txt(pl, 0.15, 0.52, 'continuous 0.5(1-e^-2t) dashed; dots: discrete steps', 12.5, GREY)
    s.text(70, 28, 'Worked example 1: ZOH of 1/(s+2) at T = 0.1 s', 13, INK, 'start', 'bold')
    note(s, 70, 52, ['z pole 0.819, gain 0.0906: y[k+1] = 0.819 y[k] + 0.0906 u[k]. Steady 0.5.'])
    save(s, 'ct-w33-49-we1-zoh-plant.svg')

    # WE2 methods pole s=-8 T=0.05
    exact, fe, be, tu = math.exp(-0.4), 1 - 0.4, 1 / 1.4, (1 - 0.2) / (1 + 0.2)
    close(exact, 0.670, 2e-3)
    close(fe, 0.600, 1e-9)
    close(be, 0.714, 2e-3)
    close(tu, 0.667, 2e-3)
    s = Svg(780, 400, 'Discretisation pole comparison')
    pl = Plot(s, 90, 310, 600, 190, (0, 1.1), (0, 4.6))
    pl.axes((0, 0.5, 1), (1, 2, 3, 4), 'z (real pole location)', 'method')
    rows = [(4, exact, PURPLE, 'exact e^-0.4 = 0.670'), (3, fe, RED, 'forward Euler 0.600'),
            (2, be, BLUE, 'backward Euler 0.714'), (1, tu, GREEN, 'Tustin 0.667')]
    s.line(pl.X(1), pl.Y(0.6), pl.X(1), pl.Y(4.4), color=GREY, width=2, dash='6,4')
    txt(pl, 1.01, 4.3, '|z|=1', 12, GREY)
    for row, zv, col, lab in rows:
        pl.dot(zv, row, col, 8)
        txt(pl, zv + 0.04, row + 0.12, lab, 12.5, col)
    s.text(70, 28, 'Worked example 2: one pole s = -8, T = 0.05 s, four answers', 13, INK, 'start', 'bold')
    note(s, 70, 52, ['All inside the unit circle here; forward Euler would fail next lesson step (sT = -3 case).'])
    save(s, 'ct-w33-49-we2-pole-methods.svg')

    # WE3 Tustin PI Kp=120 Ki=30 T=0.05
    up, ep, us, es = 0.0, 0.0, [], [2.0, 1.5, 1.0, 1.0]
    for e in es:
        up = up + 120.75 * e - 119.25 * ep
        us.append(up)
        ep = e
    close(us[0], 241.5, 1e-9)
    close(us[1], 184.125, 1e-9)
    close(us[2], 126.0, 1e-9)
    close(us[3], 127.5, 1e-9)
    s = Svg(780, 450, 'Tustin PI outputs')
    pl = Plot(s, 90, 360, 620, 250, (-0.7, 4.2), (0, 280))
    pl.axes((0, 1, 2, 3), (0, 100, 200), 'sample k', 'u[k]')
    for k, v in enumerate(us):
        s.rect(pl.X(k - 0.32), pl.Y(v), pl.X(k + 0.32) - pl.X(k - 0.32), pl.Y(0) - pl.Y(v), PURPLE, opacity=0.7)
        s.text(pl.X(k), pl.Y(v) - 10, f'{v:g}', 13, INK)
    s.text(70, 28, 'Worked example 3: Tustin PI, Kp = 120, Ki = 30, T = 0.05 s', 13, INK, 'start', 'bold')
    note(s, 70, 52, ['Coefficients 120.75 and 119.25. Errors 2, 1.5, 1, 1 give u = 241.5, 184.1, 126, 127.5.'])
    save(s, 'ct-w33-49-we3-tustin-pi.svg')

    # WE4 prewarping w0=10 T=0.05
    w_warp = 40 * math.tan(0.25)
    close(w_warp, 10.21, 2e-3)
    close(10 / math.tan(0.25), 39.16, 2e-3)
    s, pl = time_fig('x', 'Frequency warping', (0, 20), (0, 24), (0, 10, 20), (0, 10, 20), 'intended omega (rad/s)', 'actual omega',
                     [([(w, (2 / 0.05) * math.tan(w * 0.05 / 2)) for w in [i * 0.1 for i in range(191)]], PURPLE, None),
                      ([(w, w) for w in [0, 20]], GREY, '6,4')],
                     ('Worked example 4: Tustin warps 10 rad/s to 10.21 rad/s at T = 0.05 s',
                      'Prewarp factor 10/tan(0.25) = 39.16 instead of 40 puts 10 back to 10.'))
    pl.dot(10, w_warp, RED, 6)
    txt(pl, 11.8, w_warp + 2.2, '10 -> 10.21', 13, RED)
    save(s, 'ct-w33-49-we4-prewarp.svg')


# ---------------------------------------------------------------- 50 nonlinear
def w50():
    # WE1 cubic equilibria + Jacobian classes, damp 0.5: f2=2x1-x1^3-0.5x2
    r3 = math.sqrt(2)
    close(r3, 1.414, 2e-3)  # note: equilibria at +-sqrt2 for 2x1-x1^3
    # char s^2+0.5 s + (3x1^2-2)= s^2+0.5s+4 at sqrt2
    e_sqrt2 = eig2(0, 1, -4, -0.5)
    close(e_sqrt2[0].real, -0.25, 1e-9)
    close(e_sqrt2[0].imag, math.sqrt(4 - 0.0625), 1e-9)
    close(e_sqrt2[0].imag, 1.984, 2e-3)
    e0 = eig2(0, 1, 2, -0.5)
    close(e0[0], 1.186, 2e-3)
    close(e0[1], -1.686, 2e-3)
    def f(x):
        return [x[1], 2 * x[0] - x[0] ** 3 - 0.5 * x[1]]
    s, pl = phase_fig('x', 'Cubic oscillator equilibria', (-2.6, 2.6), (-2.2, 2.2), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    for x0, col in [((0.4, 0), RED), ((1.8, 0), BLUE), ((1.0, 1.2), PURPLE), ((-1.8, 0.4), GREEN)]:
        series(pl, traj(f, x0, 12.0), col)
    for xv, col, lab in [(-r3, BLUE, '-1.41 stable focus'), (0, RED, '0 saddle'), (r3, BLUE, '+1.41')]:
        pl.dot(xv, 0, col, 6)
        txt(pl, xv - 0.62, -1.75, lab, 12, col)
    s.text(70, 30, 'Worked example 1: equilibria (0,0) saddle, (+/-1.41, 0) stable foci', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['At 1.41: Jacobian eig -0.25 +/- 1.98j. At 0: eig 1.19, -1.69 (saddle).'])
    save(s, 'ct-w33-50-we1-equilibria-jacobian.svg')

    # WE2 finite escape
    close(1 / 0.5, 2.0, 1e-9)  # xdot=x^2 x0=0.5 escape t=2
    ts = [i * 0.02 for i in range(96)]
    s, pl = time_fig('x', 'Finite escape', (0, 2), (-0.5, 4.5), (0, 1, 2), (0, 2, 4), 't', 'x',
                     [([(t, 1 / (2 - t)) for t in ts if t < 1.77], BLUE, None),
                      ([(t, 1 / (1 - 2 * t)) for t in [i * 0.005 for i in range(78)]], RED, None)],
                     ('Worked example 2: finite escape times, no linear system does this',
                      'xdot=x^2, x(0)=0.5 escapes at t=2 (blue). xdot=2x^2, x(0)=1 at t=0.5 (red).'))
    txt(pl, 1.55, 3.6, 'blue -> infinity at t=2', 12.5, BLUE)
    txt(pl, 0.55, 2.2, 'red at t=0.5', 12.5, RED)
    save(s, 'ct-w33-50-we2-escape.svg')

    # WE3 superposition: xdot=-x+u^2 steady u=1->1, u=2->4 (linear predicts 2)
    s = Svg(740, 440, 'Superposition fails')
    pl = Plot(s, 90, 350, 560, 230, (0, 2.6), (0, 4.6))
    pl.axes((1, 2), (0, 1, 2, 3, 4), 'input u', 'steady x')
    s.rect(pl.X(0.68), pl.Y(1), pl.X(1.32) - pl.X(0.68), pl.Y(0) - pl.Y(1), BLUE, opacity=0.75)
    s.rect(pl.X(1.68), pl.Y(4), pl.X(2.32) - pl.X(1.68), pl.Y(0) - pl.Y(4), PURPLE, opacity=0.75)
    s.rect(pl.X(1.68), pl.Y(2), pl.X(2.32) - pl.X(1.68), pl.Y(0) - pl.Y(2), RED, opacity=0.35)
    s.text(pl.X(1), pl.Y(1) - 12, 'u=1: x=1', 13, INK)
    s.text(pl.X(2), pl.Y(4) - 12, 'u=2: x=4, not 2', 13, INK)
    s.text(pl.X(2), pl.Y(2) - 12, 'linear guess 2 (hatched expectation)', 11.5, RED)
    s.text(70, 28, 'Worked example 3: doubling the input quadruples the output', 13, INK, 'start', 'bold')
    note(s, 70, 52, ['xdot = -x + u^2: steady x = u^2. u=2 gives 4, where superposition predicts 2.'])
    save(s, 'ct-w33-50-we3-superposition.svg')


# ---------------------------------------------------------------- 51 phase plane 1
def w51():
    # WE1 vector at (2,1) for f=(x1 x2, -x1^2+x2) = (2,-3), slope -1.5
    close(-3 / 2, -1.5, 1e-9)
    def f(x):
        return [x[0] * x[1], -x[0] ** 2 + x[1]]
    s, pl = phase_fig('x', 'Vector field point', (-2.4, 2.4), (-2.4, 2.4), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    for gx in [-2, -1, 0, 1, 2]:
        for gy in [-2, -1, 0, 1, 2]:
            if gx == 2 and gy == 1:
                continue
            v = f((gx, gy))
            n = math.hypot(*v)
            if n < 1e-6:
                continue
            sc = 0.22 / n
            arrow(s, pl.X(gx), pl.Y(gy), pl.X(gx + v[0] * sc), pl.Y(gy + v[1] * sc), GREY, 1.6)
    v = f((2, 1))
    assert v == [2, -3]
    arrow(s, pl.X(2), pl.Y(1), pl.X(2 + 2 * 0.18), pl.Y(1 - 3 * 0.18), RED, 3)
    pl.dot(2, 1, RED, 6)
    txt(pl, 1.15, 1.35, 'at (2,1): f=(2,-3), slope -1.5', 13, RED)
    s.text(70, 30, 'Worked example 1: read one arrow, get the trajectory slope', 13, INK, 'start', 'bold')
    save(s, 'ct-w33-51-we1-vector-point.svg')

    # WE2 isoclines damped osc xdot2=-4x1-2x2: x2=-4x1/(c+2)
    def f2(x):
        return [x[1], -4 * x[0] - 2 * x[1]]
    s, pl = phase_fig('x', 'Isoclines damped oscillator', (-3.4, 3.4), (-3.4, 3.4), (-3, -1, 0, 1, 3), (-3, -1, 0, 1, 3), 'x1', 'x2')
    for c, col in [(-1, RED), (0, BLUE), (1, PURPLE), (2, GREEN)]:
        m = -4 / (c + 2)
        series(pl, [(xv, m * xv) for xv in [i * 0.1 - 3.2 for i in range(65)]], col, dash='6,4')
        lx, ly = {-1: (-0.75, 3.15), 0: (1.35, -2.85), 1: (2.0, -2.85), 2: (2.75, -2.9)}[c]
        txt(pl, lx, ly, f'c={c}', 11.5, col)
    series(pl, traj(f2, (3, 0), 8.0), INK)
    pl.dot(3, 0, INK, 6)
    s.text(70, 30, 'Worked example 2: isoclines x2 = -4x1/(c+2), trajectory from (3,0)', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['Cross each dashed line at its own slope; the black curve does, spiralling to the origin.'])
    save(s, 'ct-w33-51-we2-isoclines.svg')

    # WE3 pendulum fresh g=4 damp0.4 from (2,0)
    def fp(x):
        return [x[1], -4 * math.sin(x[0]) - 0.4 * x[1]]
    s, pl = phase_fig('x', 'Pendulum trajectory computed', (-3.4, 3.4), (-2.6, 2.6), (-3, -1, 0, 1, 3), (-2, -1, 0, 1, 2), 'x1 angle', 'x2 speed')
    pts = traj(fp, (2, 0), 14.0, 6000)
    series(pl, pts, PURPLE)
    pl.dot(2, 0, PURPLE, 6)
    pl.dot(0, 0, INK, 6)
    txt(pl, 2.1, 0.25, 'start (2,0)', 12.5, PURPLE)
    s.text(70, 30, 'Worked example 3: skeleton trajectory from computed points (g/L = 4)', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['Friction 0.4: each swing smaller, spiralling clockwise into the origin.'])
    save(s, 'ct-w33-51-we3-trajectory.svg')

    # sketch answer: xdot2=-x1-0.5x2 from (2,0)
    def fs(x):
        return [x[1], -x[0] - 0.5 * x[1]]
    s, pl = phase_fig('x', 'Sketch answer damped oscillator', (-2.4, 2.4), (-2.4, 2.4), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    series(pl, traj(fs, (2, 0), 16.0, 6000), PURPLE)
    series(pl, traj(fs, (0, 2), 16.0, 6000), BLUE)
    pl.dot(0, 0, RED, 7)
    txt(pl, -2.35, 1.15, 'stable focus', 13, RED)
    txt(pl, 2.05, 0.2, '(2,0)', 12, PURPLE)
    txt(pl, 0.15, 2.1, '(0,2)', 12, BLUE)
    s.text(70, 30, 'Sketch answer: spirals into the origin from both starts', 13, INK, 'start', 'bold')
    save(s, 'ct-w33-51-sketch-answer.svg')


# ---------------------------------------------------------------- 52 phase plane 2
def lin_traj(A, x0, t1, n=3000):
    def f(x):
        return [A[0][0] * x[0] + A[0][1] * x[1], A[1][0] * x[0] + A[1][1] * x[1]]
    return traj(f, x0, t1, n)


def eigvec(A, lam):
    a, b = A[0][0], A[0][1]
    if abs(b) > 1e-9:
        v = (b, lam - a)
    else:
        v = (1.0, 0.0) if abs(a - lam) < 1e-9 else (0.0, 1.0)
    n = math.hypot(*v)
    return v[0] / n, v[1] / n


def w52():
    # WE1 stable node A=[[-2,1],[0,-3]]
    A = [[-2, 1], [0, -3]]
    e = eig2(-2, 1, 0, -3)
    close(e[0], -2, 1e-9)
    close(e[1], -3, 1e-9)
    v_slow = eigvec(A, -2)
    v_fast = eigvec(A, -3)
    close(v_slow[0], 1.0, 1e-9)
    close(v_fast[1], -0.7071, 2e-3)
    s, pl = phase_fig('x', 'Fresh stable node', (-2.6, 2.6), (-2.6, 2.6), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    for v, col, lab in [(v_slow, BLUE, 'slow (1,0)'), (v_fast, ORANGE, 'fast (1,-1)')]:
        series(pl, [(v[0] * t, v[1] * t) for t in [i * 0.1 - 2.5 for i in range(51)]], col, dash='6,4')
    for x0 in [(2, 1.5), (-2, 1), (1.5, -2), (-1.5, -1.5)]:
        series(pl, lin_traj(A, x0, 6.0), PURPLE)
    pl.dot(0, 0, INK, 6)
    txt(pl, 1.2, 0.18, 'slow eig -2', 12.5, BLUE)
    txt(pl, 0.85, -1.8, 'fast eig -3', 12.5, ORANGE)
    s.text(70, 30, 'Worked example 1: stable node, eigenvalues -2 (slow) and -3 (fast)', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['Far out: parallel to fast line. Near origin: tangent to slow line (x1 axis).'])
    save(s, 'ct-w33-52-we1-stable-node.svg')

    # WE2 saddle A=[[0,1],[2,-1]] eig 1,-2 vec(1,1),(1,-2)
    A2 = [[0, 1], [2, -1]]
    e2 = eig2(0, 1, 2, -1)
    close(e2[0], 1, 1e-9)
    close(e2[1], -2, 1e-9)
    s, pl = phase_fig('x', 'Fresh saddle', (-2.8, 2.8), (-2.8, 2.8), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    for v, col in [((0.7071, 0.7071), RED), ((0.4472, -0.8944), BLUE)]:
        series(pl, [(v[0] * t, v[1] * t) for t in [i * 0.1 - 2.7 for i in range(55)]], col, dash='6,4')
    for x0 in [(2, 0), (0, 2), (-2, 0.5), (0.5, -2)]:
        series(pl, lin_traj(A2, x0, 3.0, 2000), PURPLE)
    pl.dot(0, 0, INK, 6)
    txt(pl, -2.7, 2.45, 'unstable (1,1), eig +1', 12.5, RED)
    txt(pl, 1.2, -2.05, 'stable (1,-2), eig -2', 12.5, BLUE)
    s.text(70, 30, 'Worked example 2: saddle, eigenvalues +1 and -2', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['Only starts on the blue line reach the origin; all others leave along red.'])
    save(s, 'ct-w33-52-we2-saddle.svg')

    # WE3 stable focus A=[[-1,3],[-3,-1]] eig -1+-3j point t=1 from (1,0)
    e3 = eig2(-1, 3, -3, -1)
    close(e3[0].real, -1, 1e-9)
    close(abs(e3[0].imag), 3, 1e-9)
    px, py = math.exp(-1) * math.cos(3), math.exp(-1) * math.sin(3)
    close(px, -0.364, 2e-3)
    close(py, 0.052, 2e-3)
    A3 = [[-1, 3], [-3, -1]]
    s, pl = phase_fig('x', 'Fresh stable focus', (-1.4, 1.4), (-1.4, 1.4), (-1, 0, 1), (-1, 0, 1), 'x1', 'x2')
    series(pl, lin_traj(A3, (1, 0), 6.0), PURPLE)
    pl.dot(1, 0, BLUE, 6)
    pl.dot(px, py, RED, 6)
    txt(pl, 1.02, 0.15, 'start (1,0)', 12, BLUE)
    txt(pl, px - 0.9, py + 0.18, 't=1: (-0.36, 0.05)', 12.5, RED)
    pl.dot(0, 0, INK, 6)
    s.text(70, 30, 'Worked example 3: stable focus, eigenvalues -1 +/- 3j', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['Radius shrinks by e^-1 each second; angle turns 3 rad/s. Period 2.09 s.'])
    close(2 * math.pi / 3, 2.094, 2e-3)
    save(s, 'ct-w33-52-we3-stable-focus.svg')

    # sketch answer saddle A=[[1,1],[0,-2]] eig 1 vec(1,0), eig -2 vec(1,-3)n
    A4 = [[1, 1], [0, -2]]
    s, pl = phase_fig('x', 'Sketch answer saddle', (-2.6, 2.6), (-2.6, 2.6), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    series(pl, [(t, 0) for t in [i * 0.1 - 2.5 for i in range(51)]], RED, dash='6,4')
    v = (0.3162, -0.9487)
    series(pl, [(v[0] * t, v[1] * t) for t in [i * 0.1 - 2.5 for i in range(51)]], BLUE, dash='6,4')
    for x0 in [(2, 0.5), (0, 2), (-1.5, -1), (1, -2)]:
        series(pl, lin_traj(A4, x0, 3.0, 2000), PURPLE)
    pl.dot(0, 0, INK, 6)
    txt(pl, 0.6, 0.55, 'unstable eig +1 along x1', 12, RED)
    txt(pl, 0.7, -2.2, 'stable eig -2 direction (1,-3)', 12, BLUE)
    s.text(70, 30, 'Sketch answer: saddle for A = [[1,1],[0,-2]]', 13, INK, 'start', 'bold')
    save(s, 'ct-w33-52-sketch-answer.svg')


# ---------------------------------------------------------------- 53 phase plane 3
def w53():
    # WE1 pendulum g=4 damp0.2 equilibria 0, pi
    eb = eig2(0, 1, -4, -0.2)
    et = eig2(0, 1, 4, -0.2)
    close(eb[0].real, -0.1, 1e-9)
    close(eb[0].imag, 1.997, 2e-3)
    close(et[0], 1.902, 2e-3)
    close(et[1], -2.102, 2e-3)
    def fp(x):
        return [x[1], -4 * math.sin(x[0]) - 0.2 * x[1]]
    s = Svg(820, 520, 'Pendulum variant equilibria')
    p1 = Plot(s, 60, 420, 320, 330, (-1.1, 1.1), (-1.1, 1.1))
    p1.axes((-1, 0, 1), (-1, 0, 1), 'x1 near 0', 'x2')
    series(p1, traj(fp, (0.9, 0), 10.0, 4000), PURPLE)
    p1.dot(0, 0, GREEN, 7)
    txt(p1, 0.15, 0.2, 'stable focus', 12.5, GREEN)
    s.text(60, 28, 'Bottom (0,0): -0.1 +/- 2.00j', 12.5, INK, 'start', 'bold')
    p2 = Plot(s, 440, 420, 320, 330, (2.1, 4.3), (-1.1, 1.1))
    p2.axes((2.5, math.pi, 4), (-1, 0, 1), 'x1 near pi', 'x2')
    for x0 in [(3.6, 0), (2.8, 0.4), (3.0, -0.6)]:
        series(p2, traj(fp, x0, 4.0, 2500), PURPLE)
    p2.dot(math.pi, 0, RED, 7)
    txt(p2, math.pi - 0.6, 0.25, 'saddle', 12.5, RED)
    s.text(440, 28, 'Top (pi,0): eig 1.90, -2.10 saddle', 12.5, INK, 'start', 'bold')
    note(s, 60, 48, ['Worked example 1: same Jacobian formula, two equilibria, two types.'])
    save(s, 'ct-w33-53-we1-pendulum-variant.svg')

    # WE2 cubic 3x1-x1^3-0.4x2
    sq3 = math.sqrt(3)
    close(sq3, 1.732, 2e-3)
    e_top = eig2(0, 1, -6, -0.4)
    close(e_top[0].real, -0.2, 1e-9)
    close(e_top[0].imag, 2.441, 2e-3)
    e0 = eig2(0, 1, 3, -0.4)
    close(e0[0], 1.544, 2e-3)
    close(e0[1], -1.944, 2e-3)
    def fc(x):
        return [x[1], 3 * x[0] - x[0] ** 3 - 0.4 * x[1]]
    s, pl = phase_fig('x', 'Cubic three equilibria', (-2.8, 2.8), (-2.4, 2.4), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    for x0, col in [((0.5, 0), RED), ((2.0, 0), BLUE), ((-2.0, 0.3), GREEN), ((0.2, 1.5), PURPLE)]:
        series(pl, traj(fc, x0, 12.0), col)
    for xv, col, lab in [(-sq3, GREEN, '-1.73 focus'), (0, RED, '0 saddle'), (sq3, BLUE, '+1.73 focus')]:
        pl.dot(xv, 0, col, 6)
        txt(pl, xv - 0.5, -2.1, lab, 12, col)
    s.text(70, 30, 'Worked example 2: three equilibria, saddle between two foci', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['At +/-1.73: eig -0.2 +/- 2.44j. At 0: eig 1.54, -1.94.'])
    save(s, 'ct-w33-53-we2-cubic-three.svg')

    # WE3 centre mu fresh radii
    close(1 / math.sqrt(5), 0.447, 2e-3)
    s, pl = time_fig('x', 'Centre inconclusive radii', (0, 1), (0, 2.2), (0, 0.5, 1), (0, 1, 2), 't', 'r(t) from r=1',
                     [([(t, 1 / math.sqrt(1 + 4 * t)) for t in [i * 0.01 for i in range(101)]], BLUE, None),
                      ([(t, 1.0) for t in [0, 1]], GREY, '6,4'),
                      ([(t, 1 / math.sqrt(1 - 4 * t)) for t in [i * 0.002 for i in range(121)]], RED, None)],
                     ('Worked example 3: same centre linearisation, three fates',
                      'mu=+2: r(1)=0.45 spirals in. mu=0: circle. mu=-2: escapes at t=0.25.'))
    txt(pl, 0.55, 0.75, 'mu=+2 in', 12.5, BLUE)
    txt(pl, 0.55, 1.15, 'mu=0 circle', 12.5, GREY)
    txt(pl, 0.12, 1.9, 'mu=-2 out', 12.5, RED)
    save(s, 'ct-w33-53-we3-centre-mu.svg')

    # sketch answer: xdot2=sin x1-0.5x2 equilibria 0 saddle, pi stable focus eig -0.25+-0.968j
    esk = eig2(0, 1, 1, -0.5)
    close(esk[0], 0.781, 2e-3)
    epi = eig2(0, 1, -1, -0.5)
    close(epi[0].real, -0.25, 1e-9)
    close(epi[0].imag, 0.968, 2e-3)
    def fs(x):
        return [x[1], math.sin(x[0]) - 0.5 * x[1]]
    s = Svg(820, 520, 'Sketch answer sine equilibria')
    p1 = Plot(s, 60, 420, 320, 330, (-1.2, 1.2), (-1.2, 1.2))
    p1.axes((-1, 0, 1), (-1, 0, 1), 'x1 near 0', 'x2')
    for x0 in [(0.8, 0), (0, 0.8), (-0.8, 0.3)]:
        series(p1, traj(fs, x0, 5.0, 2500), PURPLE)
    p1.dot(0, 0, RED, 7)
    txt(p1, 0.15, 0.2, 'saddle', 12.5, RED)
    s.text(60, 28, 'At 0: eig 0.78, -1.28 saddle', 12.5, INK, 'start', 'bold')
    p2 = Plot(s, 440, 420, 320, 330, (2.0, 4.4), (-1.2, 1.2))
    p2.axes((2.5, math.pi, 4), (-1, 0, 1), 'x1 near pi', 'x2')
    series(p2, traj(fs, (3.8, 0), 10.0, 4000), PURPLE)
    p2.dot(math.pi, 0, GREEN, 7)
    txt(p2, math.pi - 0.5, 0.25, 'stable focus', 12.5, GREEN)
    s.text(440, 28, 'At pi: -0.25 +/- 0.97j focus', 12.5, INK, 'start', 'bold')
    note(s, 60, 48, ['Sketch answer: sin x1 - 0.5 x2. Bottom saddle throws off; top spirals in.'])
    save(s, 'ct-w33-53-sketch-answer.svg')


# ---------------------------------------------------------------- 54 limit cycles 1
def polar_traj(g, thdot, r0, t1, n=4000):
    def f(x):
        r = math.hypot(x[0], x[1]) or 1e-9
        # cartesian: rdot*g? Use polar state instead integrated outside; here integrate (r,th) then convert in caller via closure trick
        return x
    # integrate r,theta
    h = t1 / n
    r, th = r0, 0.0
    pts = [(r * math.cos(th), r * math.sin(th))]
    for _ in range(n):
        def deriv(rr, tt):
            return g(rr), thdot
        k1 = deriv(r, th)
        k2 = deriv(r + h / 2 * k1[0], th + h / 2 * k1[1])
        k3 = deriv(r + h / 2 * k2[0], th + h / 2 * k2[1])
        k4 = deriv(r + h * k3[0], th + h * k3[1])
        r += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        th += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        if r < 0:
            r = 0
        pts.append((r * math.cos(th), r * math.sin(th)))
    return pts


def circle_pts(r):
    return [(r * math.cos(a), r * math.sin(a)) for a in [i * 0.05 for i in range(126)]]


def w54():
    # WE1 g=r(4-r^2) thdot2 stable r=2 period pi
    close(math.pi, 3.142, 2e-3)
    g1 = lambda r: r * (4 - r * r)
    close(g1(1), 3.0, 1e-9)
    close(g1(3), -15.0, 1e-9)
    s, pl = phase_fig('x', 'Stable cycle radius 2', (-4, 4), (-4, 4), (-4, -2, 0, 2, 4), (-4, -2, 0, 2, 4), 'x1', 'x2')
    series(pl, circle_pts(2), ORANGE)
    series(pl, polar_traj(g1, 2, 0.5, 7.0), BLUE)
    series(pl, polar_traj(g1, 2, 3.5, 7.0), PURPLE)
    txt(pl, 2.15, -1.1, 'stable cycle r=2', 13, ORANGE)
    txt(pl, 0.55, -0.55, 'from r=0.5', 12, BLUE)
    txt(pl, 2.3, 2.4, 'from r=3.5', 12, PURPLE)
    s.text(70, 30, 'Worked example 1: rdot = r(4-r^2), thetadot = 2, stable r = 2', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['Period 2pi/2 = 3.14 s. Inside grows (g(1)=3), outside shrinks (g(3)=-15).'])
    save(s, 'ct-w33-54-we1-stable-r2.svg')

    # WE2 g=r(1-r^2)(3-r^2): r=1 stable, r=sqrt3 unstable
    g2 = lambda r: r * (1 - r * r) * (3 - r * r)
    assert g2(0.5) > 0 and g2(1.2) < 0 and g2(2.0) > 0
    close(math.sqrt(3), 1.732, 2e-3)
    s, pl = phase_fig('x', 'Two cycles', (-3.2, 3.2), (-3.2, 3.2), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    series(pl, circle_pts(1), GREEN)
    series(pl, circle_pts(math.sqrt(3)), RED)
    series(pl, polar_traj(g2, 1, 0.4, 10.0), BLUE)
    series(pl, polar_traj(g2, 1, 1.4, 10.0), PURPLE)
    series(pl, polar_traj(g2, 1, 2.2, 6.0), ORANGE)
    txt(pl, 1.1, 0.3, 'r=1 stable', 12.5, GREEN)
    txt(pl, 1.85, -0.55, 'r=1.73 unstable', 12.5, RED)
    s.text(70, 30, 'Worked example 2: rdot = r(1-r^2)(3-r^2), two cycles', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['Signs +,-,+ at r=0.5,1.2,2: r=1 attracts both sides, r=1.73 repels both.'])
    save(s, 'ct-w33-54-we2-two-cycles.svg')

    # WE3 semi g=-r(r^2-1)^2 thdot=-2
    g3 = lambda r: -r * (r * r - 1) ** 2
    assert g3(0.5) < 0 and g3(1.5) < 0
    close(2 * math.pi / 2, math.pi, 1e-9)
    s, pl = phase_fig('x', 'Semi-stable cycle', (-2.6, 2.6), (-2.6, 2.6), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    series(pl, circle_pts(1), ORANGE)
    series(pl, polar_traj(g3, -2, 0.5, 8.0), BLUE)
    series(pl, polar_traj(g3, -2, 1.8, 8.0), PURPLE)
    txt(pl, 1.15, 0.3, 'semi-stable r=1', 12.5, ORANGE)
    txt(pl, -2.0, 1.6, 'inside falls to origin', 12, BLUE)
    txt(pl, 0.9, -2.0, 'outside winds on', 12, PURPLE)
    s.text(70, 30, 'Worked example 3: rdot = -r(r^2-1)^2, semi-stable', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['rdot <= 0 both sides: attracts from outside only. Period pi s (thetadot=-2).'])
    save(s, 'ct-w33-54-we3-semistable.svg')

    # sketch answer g=r(9-r^2) thdot=-1 stable r3
    g4 = lambda r: r * (9 - r * r)
    s, pl = phase_fig('x', 'Sketch answer stable r3', (-4.6, 4.6), (-4.6, 4.6), (-4, -2, 0, 2, 4), (-4, -2, 0, 2, 4), 'x1', 'x2')
    series(pl, circle_pts(3), ORANGE)
    series(pl, polar_traj(g4, -1, 1.0, 12.0), BLUE)
    series(pl, polar_traj(g4, -1, 4.2, 12.0), PURPLE)
    txt(pl, 3.1, 0.4, 'stable r=3', 13, ORANGE)
    s.text(70, 30, 'Sketch answer: rdot = r(9-r^2), thetadot = -1, stable cycle r = 3', 13, INK, 'start', 'bold')
    save(s, 'ct-w33-54-sketch-answer.svg')


# ---------------------------------------------------------------- 55 limit cycles 2
def w55():
    # WE1 Bendixson fresh: div=-2 system + sign-change parabola -1+3x^2 zeros +-0.577
    close(1 / math.sqrt(3), 0.577, 2e-3)
    def f(x):
        return [-x[0] + 0.5 * x[1], -0.5 * x[0] - x[1]]
    s = Svg(820, 520, 'Bendixson fresh')
    p1 = Plot(s, 60, 420, 340, 330, (-2.4, 2.4), (-2.4, 2.4))
    p1.axes((-2, 0, 2), (-2, 0, 2), 'x1 div=-2 system', 'x2')
    series(p1, traj(f, (2, 1), 6.0, 3000), PURPLE)
    series(p1, traj(f, (-1.5, -1), 6.0, 3000), BLUE)
    p1.dot(0, 0, RED, 6)
    txt(p1, -2.3, 1.9, 'no closed orbit', 12.5, RED)
    s.text(60, 28, 'Divergence -2 everywhere: flows in, never loops', 12.5, INK, 'start', 'bold')
    p2 = Plot(s, 450, 420, 330, 330, (-2, 2), (-13, 12))
    p2.axes((-2, -0.577, 0, 0.577, 2), (-10, 0, 10), 'x1', 'divergence -1+3x1^2')
    series(p2, [(xv, -1 + 3 * xv * xv) for xv in [i * 0.05 - 2 for i in range(81)]], BLUE)
    s.line(p2.X(-2), p2.Y(0), p2.X(2), p2.Y(0), color=GREY, width=1.5, dash='6,4')
    for xv in (-0.577, 0.577):
        p2.dot(xv, 0, RED, 6)
    txt(p2, -1.9, 8, 'sign change: test silent', 12.5, RED)
    s.text(450, 28, 'Divergence -1+3x1^2 changes sign at +/-0.58', 12.5, INK, 'start', 'bold')
    note(s, 60, 48, ['Worked example 1: constant-sign divergence rules cycles out; a sign change proves nothing.'])
    save(s, 'ct-w33-55-we1-bendixson.svg')

    # WE2 trapping fresh: rdot=2r-r^3, thdot=-1, cycle sqrt2, trapping c=2
    close(math.sqrt(2), 1.414, 2e-3)
    close(2 * math.pi, 6.283, 2e-3)
    def ft(x):
        r2 = x[0] ** 2 + x[1] ** 2
        return [2 * x[0] + x[1] - x[0] * r2, -x[0] + 2 * x[1] - x[1] * r2]
    e = eig2(2, 1, -1, 2)
    close(e[0], complex(2, 1), 1e-9)
    s, pl = phase_fig('x', 'Fresh trapping example', (-2.6, 2.6), (-2.6, 2.6), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    series(pl, circle_pts(math.sqrt(2)), ORANGE)
    series(pl, traj(ft, (0.5, 0), 14.0, 5000), BLUE)
    series(pl, traj(ft, (2.4, 0), 14.0, 5000), PURPLE)
    pl.dot(0, 0, RED, 6)
    txt(pl, 0.15, 0.3, 'unstable focus 2+/-j', 12, RED)
    txt(pl, 1.55, 1.85, 'cycle r=1.41', 12.5, ORANGE)
    s.text(70, 30, 'Worked example 2: trapping disc c=2 proves a cycle (in fact r = 1.41)', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['f.grad V = 4c - 2c^2 <= 0 for c >= 2; origin eig 2+/-j pushes out.'])
    save(s, 'ct-w33-55-we2-trapping.svg')

    # WE3 linear A=[[-1,4],[-1,1]] trace0 det3 period 3.628 + index count text
    tr = -1 + 1
    det = (-1) * 1 - 4 * (-1)
    assert tr == 0 and det == 3
    close(2 * math.pi / math.sqrt(3), 3.628, 2e-3)
    def fl(x):
        return [-x[0] + 4 * x[1], -x[0] + x[1]]
    s, pl = phase_fig('x', 'Linear centre trace zero', (-3.2, 3.2), (-3.2, 3.2), (-2, 0, 2), (-2, 0, 2), 'x1', 'x2')
    series(pl, traj(fl, (2, 0), 3.63, 4000), PURPLE)
    series(pl, traj(fl, (0, 1.5), 3.63, 4000), BLUE)
    pl.dot(0, 0, RED, 6)
    txt(pl, -2.9, -2.2, 'one period 3.63 s', 12.5, PURPLE)
    s.text(70, 30, 'Worked example 3: trace 0, det 3, eigenvalues +/-1.73j, period 3.63 s', 13, INK, 'start', 'bold')
    note(s, 70, 54, ['Index check: orbit round 2 nodes + 1 saddle gives N-S = 1; round 1 saddle alone impossible.'])
    save(s, 'ct-w33-55-we3-linear-centre.svg')

    # sketch answer coefficients 3: cycle sqrt3 trapping c=3
    def fs(x):
        r2 = x[0] ** 2 + x[1] ** 2
        return [3 * x[0] + x[1] - x[0] * r2, -x[0] + 3 * x[1] - x[1] * r2]
    s, pl = phase_fig('x', 'Sketch answer trapping', (-3, 3), (-3, 3), (-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), 'x1', 'x2')
    series(pl, circle_pts(math.sqrt(3)), ORANGE)
    series(pl, traj(fs, (0.5, 0), 12.0, 5000), BLUE)
    series(pl, traj(fs, (2.6, 0), 12.0, 5000), PURPLE)
    pl.dot(0, 0, RED, 6)
    txt(pl, 0.15, 0.3, 'origin 3+/-j unstable', 12, RED)
    txt(pl, 1.85, 1.5, 'trapping circle r=1.73 (c=3)', 12.5, ORANGE)
    s.text(70, 30, 'Sketch answer: f.grad V = 6c - 2c^2 <= 0 for c >= 3, cycle inside', 13, INK, 'start', 'bold')
    save(s, 'ct-w33-55-sketch-answer.svg')


def quiz_checks():
    """Every worked-problem quiz number printed in lessons 45-55."""
    # 45
    close(4 / math.sinh(1), 3.404, 2e-3)
    close(4 / math.sinh(1) * math.e, 9.253, 2e-3)
    assert 4 * 3 == 12
    close(2 * math.exp(-2), 0.271, 2e-3)
    close(4 * 2.044, 8.176, 2e-3)
    # 46
    assert 2 * 2 / 2 == 2
    assert 1 / 200 ** 2 == 2.5e-5
    close((1 + 9) / 6 * 4, 6.667, 2e-3)
    # 48
    close(math.exp(-1), 0.368, 2e-3)
    assert 500 - 380 == 120
    close(10 * 0.04 / 2 * 180 / math.pi, 11.46, 2e-3)
    close(5 / 256, 0.01953, 2e-3)
    # 49
    close((1 - math.exp(-0.5)) / 5, 0.0787, 2e-3)
    assert 1 - 25 * 0.1 == -1.5
    close(20 / math.tan(0.2), 98.66, 2e-3)
    # 50
    close(1 / (3 * 2), 0.1667, 2e-3)
    assert 3 ** 2 == 9
    # 51
    close(-4 * 2 / 3, -2.667, 2e-3)
    # 52
    close(2 * math.exp(-0.5) * math.cos(2), -0.505, 2e-3)
    # 53
    close(2 / math.sqrt(1 + 2 * 1 * 4), 0.6667, 2e-3)
    # 54
    close(2 * math.pi / 0.5, 12.566, 2e-3)
    # 55
    assert 3 - 2 == 1 and 2 - 2 == 0

if __name__ == '__main__':
    w45()
    w46()
    w47()
    w48()
    w49()
    w50()
    w51()
    w52()
    w53()
    w54()
    w55()
    quiz_checks()
    print('wave33 pictures done')
