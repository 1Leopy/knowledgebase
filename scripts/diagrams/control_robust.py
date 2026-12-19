"""Draw the pictures for control-theory lesson 25a (robust design with the root locus),
asserting every number the lesson prints first.

    python3 scripts/diagrams/control_robust.py      # run from the vault root

Output: control-theory/images/ct-25a-*.svg. Closed-loop poles come from control_theory.roots
(Durand-Kerner) or the quadratic formula; root sensitivity is S = (K/s)(ds/dK), with ds/dK found
by differentiating the characteristic equation. Nothing is hand-placed except the labels.
"""
import cmath
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from control_theory import BLUE, GREY, ORANGE, PURPLE, TRUE, Plot, roots  # noqa: E402

PINK = '#db2777'
GREEN = '#16a34a'


def close(a, b, tol=0.005):
    return abs(a - b) <= tol * max(1.0, abs(b))


def quad(b, c):
    """Upper root of s^2 + b s + c = 0 (the one with Im >= 0, or the slower real root)."""
    d = cmath.sqrt(b * b - 4 * c)
    r1, r2 = (-b + d) / 2, (-b - d) / 2
    if abs(r1.imag) < 1e-12:
        return complex(max(r1.real, r2.real), 0)
    return r1 if r1.imag > 0 else r2


def zeta(s):
    return -s.real / abs(s)


def cubic_poles(K):
    """Closed-loop poles of K/(s(s+2)(s+6)) with unity feedback: s^3 + 8s^2 + 12s + K."""
    return roots([1, 8, 12, K])


def pair(rs):
    return [r for r in rs if r.imag > 1e-6][0]


# ---------- the allowed region ----------

def fig_region():
    zmin, smin = 0.5, 4.0
    th = math.acos(zmin)
    assert close(math.degrees(th), 60.0)
    pl = Plot(640, 420, (-9, 1.5), (-6, 6), 'The allowed region for zeta at least 0.5 and sigma at least 4: '
              'left of the line Re(s) = -4 and inside the 60-degree wedge; every pole must stay in it '
              'for every value the plant can take')
    pl.axes([-8, -6, -4, -2, 0], [-6, -4, -2, 0, 2, 4, 6], 'Re(s)', 'Im(s)', cross=True)
    # wedge edges: Im = +-|Re| tan(60)
    xs = [-9 + 0.05 * i for i in range(181)]
    xs = [x for x in xs if x <= 0]
    pl.curve(xs, [-x * math.tan(th) for x in xs], GREEN, 2.2, dash='6,4')
    pl.curve(xs, [x * math.tan(th) for x in xs], GREEN, 2.2, dash='6,4')
    pl.vline(-smin, GREEN, '6,4', 2.2)
    pl.label(-7.6, 0.6, 'allowed', GREEN, 14, 'start', weight='bold')
    pl.dot(-5, 2, BLUE, 6)
    pl.dot(-6.2, 3.1, BLUE, 6)
    pl.label(-5, 2, 'poles over the plant range', BLUE, 12, 'start', dx=10, dy=4)
    pl.dot(-1.5, 3.8, PINK, 6)
    pl.label(-1.5, 3.8, 'a pole outside: spec lost', PINK, 12, 'start', dx=10, dy=-6)
    pl.label(-smin, -5.4, 'Re(s) = -4', GREEN, 12, 'start', dx=6)
    pl.save('ct-25a-region.svg')


# ---------- worked example 1: gain margin from the locus ----------

def fig_we1():
    Ku = 8 * 12
    assert Ku == 96
    assert close(math.sqrt(12), 3.464)
    gm = Ku / 24
    assert gm == 4 and close(20 * math.log10(gm), 12.04)
    p24, p48 = pair(cubic_poles(24)), pair(cubic_poles(48))
    assert close(p24.real, -0.626) and close(p24.imag, 1.779)
    assert close(p48.real, -0.371) and close(p48.imag, 2.545)
    assert close(zeta(p24), 0.332) and close(zeta(p48), 0.144)
    real24 = [r.real for r in cubic_poles(24) if abs(r.imag) < 1e-6][0]
    assert close(real24, -6.749)
    assert close(20 * math.log10(96 / 48), 6.02)
    pl = Plot(700, 440, (-9, 4.5), (-5, 5), 'K/(s(s+2)(s+6)): the locus crosses the imaginary axis at K = 96, '
              '+-3.46j. At the nominal K = 24 the pair is -0.63+-1.78j; doubled to 48 it is -0.37+-2.54j, '
              'still stable but with zeta 0.14')
    pl.axes([-8, -6, -4, -2, 0], [-4, -2, 0, 2, 4], 'Re(s)', 'Im(s)', cross=True)
    Ks = [10 ** (-1 + 3.3 * i / 159) for i in range(160)]
    for K in Ks:
        for r in cubic_poles(K):
            if -9 <= r.real <= 1.5 and -5 <= r.imag <= 5:
                pl.dot(r.real, r.imag, GREY, 2.4)
    for p in (0, -2, -6):
        pl.cross(p, 0, TRUE, 6)
    pl.dot(p24.real, p24.imag, BLUE, 7)
    pl.label(p24.real, p24.imag, 'K = 24 (nominal)', BLUE, 12, 'end', dx=-10, dy=4, weight='bold')
    pl.dot(p48.real, p48.imag, ORANGE, 7)
    pl.label(p48.real, p48.imag, 'K = 48', ORANGE, 12, 'end', dx=-10, dy=-4, weight='bold')
    pl.dot(0, math.sqrt(12), PINK, 7)
    pl.label(0, math.sqrt(12), 'K = 96: unstable from here', PINK, 12, 'start', dx=10, dy=-6)
    pl.save('ct-25a-we1-margin.svg')


# ---------- worked example 2: a root contour for an uncertain parameter ----------

def fig_we2():
    w = math.sqrt(10)
    a_lo, a_hi = 1.0, 5.0
    s1, s5 = quad(a_lo, 10), quad(a_hi, 10)
    assert close(s1.real, -0.5) and close(s1.imag, 3.122)
    assert close(s5.real, -2.5) and close(s5.imag, 1.936)
    assert close(zeta(s1), 0.158) and close(zeta(s5), 0.791)
    a_need = 2 * 0.4 * w
    assert close(a_need, 2.53)
    assert close(abs(s1), w) and close(abs(s5), w)
    pl = Plot(640, 440, (-4.5, 1.5), (-4, 4), 's^2 + a s + 10 = 0 as a varies: the poles ride a circle of radius '
              '3.16. a = 1 gives -0.5+-3.12j (zeta 0.16), a = 5 gives -2.5+-1.94j (zeta 0.79); zeta 0.4 needs a at '
              'least 2.53')
    pl.axes([-4, -3, -2, -1, 0, 1], [-3, -2, -1, 0, 1, 2, 3], 'Re(s)', 'Im(s)', cross=True)
    a_all = [0.02 * i for i in range(0, 321)]
    for a in a_all:
        s = quad(a, 10)
        col = BLUE if a_lo <= a <= a_hi else GREY
        pl.dot(s.real, s.imag, col, 2.4)
        pl.dot(s.real, -s.imag, col, 2.4)
    pl.cross(0, w, TRUE, 6)
    pl.cross(0, -w, TRUE, 6)
    pl.ring(0, 0, TRUE, 6)
    pl.dot(s1.real, s1.imag, ORANGE, 7)
    pl.label(s1.real, s1.imag, 'a = 1', ORANGE, 12, 'start', dx=10, dy=-6, weight='bold')
    pl.dot(s5.real, s5.imag, ORANGE, 7)
    pl.label(s5.real, s5.imag, 'a = 5', ORANGE, 12, 'end', dx=-10, dy=-6, weight='bold')
    sn = quad(a_need, 10)
    pl.dot(sn.real, sn.imag, PINK, 6)
    pl.label(sn.real, sn.imag, 'a = 2.53, zeta 0.4', PINK, 12, 'start', dx=10, dy=4)
    pl.legend([('the plant range a = 1 to 5', BLUE, None), ('outside the range', GREY, None)], 70, 40)
    pl.save('ct-25a-we2-contour.svg')
    # lesson exercise: 20/(s(s+a)), a from 2 to 6
    assert close(2 / (2 * math.sqrt(20)), 0.224) and close(6 / (2 * math.sqrt(20)), 0.671)
    assert close(math.sqrt(20), 4.472)


# ---------- worked examples 3 and 4: root sensitivity ----------

def sens(K, b=10.0):
    """Root sensitivity of s^2 + b s + K = 0 at gain K (upper pole)."""
    s = quad(b, K)
    dsdK = -1 / (2 * s + b)
    return s, (K / s) * dsdK


def fig_we3_4():
    s50, S50 = sens(50)
    assert close(s50.real, -5) and close(s50.imag, 5)
    assert close(S50.real, 0.5) and close(S50.imag, -0.5) and close(abs(S50), 0.707)
    d50 = S50 * s50 * 0.1
    assert close(d50.real, 0, 1e-6) and close(d50.imag, 0.5)
    e55 = quad(10, 55)
    assert close(e55.imag, 5.477)
    s26, S26 = sens(26)
    assert close(s26.imag, 1.0)
    assert close(S26.real, 0.5) and close(S26.imag, -2.5) and close(abs(S26), 2.550)
    d26 = S26 * s26 * 0.1
    assert close(d26.imag, 1.3)
    e286 = quad(10, 28.6)
    assert close(e286.imag, 1.897)
    assert close(abs(S26) / abs(S50), 3.606)
    # quiz: s^2 + 6s + 18
    s18, S18 = sens(18, 6)
    assert close(abs(S18), 0.707)

    for name, K0, s0, ds, ex, title in (
        ('ct-25a-we3-sensitivity.svg', 50, s50, d50, e55,
         'K/(s(s+10)) at K = 50: the pole -5+5j moves straight up. A 10% rise in K is predicted to move it by '
         '0.5j (to -5+5.5j); the exact pole at K = 55 is -5+5.48j'),
        ('ct-25a-we4-breakaway.svg', 26, s26, d26, e286,
         'The same loop at K = 26, just past the breakaway point at -5: the pole -5+1j is 3.6 times as '
         'sensitive. A 10% rise is predicted to move it by 1.3j; the exact pole at K = 28.6 is -5+1.90j')):
        pl = Plot(620, 420, (-10.5, 1), (-0.5, 7), title)
        pl.axes([-10, -8, -6, -4, -2, 0], [0, 2, 4, 6], 'Re(s)', 'Im(s)', cross=True)
        for i in range(0, 200):
            K = 0.5 * i
            s = quad(10, K)
            pl.dot(s.real, s.imag, GREY, 2.2)
            if abs(s.imag) > 1e-9:
                pl.dot(s.real, -s.imag, GREY, 2.2)
            else:
                lo = (-10 - cmath.sqrt(100 - 4 * K).real) / 2
                pl.dot(lo, 0, GREY, 2.2)
        pl.cross(0, 0, TRUE, 6)
        pl.cross(-10, 0, TRUE, 6)
        pl.dot(s0.real, s0.imag, BLUE, 7)
        pl.label(s0.real, s0.imag, f'K = {K0}', BLUE, 12, 'end', dx=-12, dy=14, weight='bold')
        tip = s0 + ds
        pl.curve([s0.real, tip.real], [s0.imag, tip.imag], ORANGE, 2.6)
        pl.arrow(tip.real, tip.imag, ds.real, ds.imag, ORANGE, 8)
        pl.dot(ex.real, ex.imag, PINK, 5)
        pl.label(ex.real, ex.imag, f'exact -5+{ex.imag:.2f}j', PINK, 12, 'start', dx=12, dy=8)
        pl.label(tip.real, tip.imag, f'predicted -5+{tip.imag:.2f}j', ORANGE, 12, 'end', dx=-12, dy=-4)
        pl.save(name)


# ---------- worked example 5: a nominal gain that keeps the spec over the range ----------

def fig_we5():
    # spec: zeta >= 0.5 and sigma >= 4 for K in [0.5 K0, 1.5 K0] on K/(s(s+10))
    K_hi = (10 / (2 * 0.5)) ** 2
    assert close(K_hi, 100)
    K_lo = 25 - (5 - 4) ** 2
    assert close(K_lo, 24)
    assert close(quad(10, 24).real, -4)
    K0_min, K0_max = K_lo / 0.5, K_hi / 1.5
    assert close(K0_min, 48) and close(K0_max, 66.67)
    K0 = 56
    for K, z in ((28, 0.945), (56, 0.668), (84, 0.546)):
        s = quad(10, K)
        assert close(s.real, -5) and close(zeta(s), z)
    assert close(quad(10, 84).imag, 7.681) and close(quad(10, 28).imag, 1.732)
    # lesson exercise: K/(s(s+8)), zeta >= 0.6, sigma >= 3, plant gain 0.6 to 1.4
    k_hi2 = (8 / (2 * 0.6)) ** 2
    k_lo2 = 16 - (4 - 3) ** 2
    assert close(k_hi2, 44.44) and close(k_lo2, 15)
    assert close(k_lo2 / 0.6, 25) and close(k_hi2 / 1.4, 31.75)
    # quiz: 6/sqrt(K) >= 0.6
    assert close((12 / (2 * 0.6)) ** 2, 100)

    th = math.acos(0.5)
    pl = Plot(640, 440, (-11, 1.5), (-9, 9), 'Nominal gain K0 = 56 on K/(s(s+10)), plant gain 0.5 to 1.5 times: '
              'the poles run from -5+-1.73j (K = 28) to -5+-7.68j (K = 84), all inside zeta >= 0.5 and left '
              'of Re(s) = -4')
    pl.axes([-10, -8, -6, -4, -2, 0], [-8, -4, 0, 4, 8], 'Re(s)', 'Im(s)', cross=True)
    xs = [-11 + 0.05 * i for i in range(221)]
    xs = [x for x in xs if x <= 0]
    pl.curve(xs, [-x * math.tan(th) for x in xs], GREEN, 2.0, dash='6,4')
    pl.curve(xs, [x * math.tan(th) for x in xs], GREEN, 2.0, dash='6,4')
    pl.vline(-4, GREEN, '6,4', 2.0)
    for i in range(0, 300):
        K = 0.5 * i
        s = quad(10, K)
        inside = 0.5 * K0 <= K <= 1.5 * K0
        col = BLUE if inside else GREY
        r = 3.2 if inside else 2.0
        pl.dot(s.real, s.imag, col, r)
        pl.dot(s.real, -s.imag, col, r)
    for K, txt in ((28, 'K = 28'), (56, 'K0 = 56'), (84, 'K = 84')):
        s = quad(10, K)
        pl.dot(s.real, s.imag, ORANGE, 6)
        pl.label(s.real, s.imag, txt, ORANGE, 12, 'start', dx=10, dy=4, weight='bold')
    pl.dot(-5, math.sqrt(75), PINK, 6)
    pl.label(-5, math.sqrt(75), 'K = 100: zeta = 0.5, the edge', PINK, 12, 'end', dx=-10, dy=-4)
    pl.cross(0, 0, TRUE, 6)
    pl.cross(-10, 0, TRUE, 6)
    pl.save('ct-25a-we5-range.svg')


def main():
    fig_region()
    fig_we1()
    fig_we2()
    fig_we3_4()
    fig_we5()
    print('control_robust: all numbers asserted, pictures drawn')


if __name__ == '__main__':
    main()
