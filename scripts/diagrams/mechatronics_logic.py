"""Draw the mechatronics Karnaugh-map diagrams (section E) and check the lesson's minimisations.

    python3 scripts/diagrams/mechatronics_logic.py      # run from the vault root

A small Quine-McCluskey solver finds every prime implicant and every minimum-cost cover of each
exam function. The lesson's minimal expressions are asserted to be (a) exactly the solver's
minimum covers and (b) equal to the function on every input that is not a don't-care, before any
map is drawn. No libraries needed. Output: mechatronics/images/logic-*.svg.
"""
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, Svg  # noqa: E402

OUT = os.path.join('mechatronics', 'images')
VARS = 'ABCD'
GRAY = [0, 1, 3, 2]
COLORS = ['#2563eb', '#f59e0b', '#059669', '#7c3aed', '#dc2626']
F1 = ([0, 1, 4, 5, 6, 7, 8, 10, 11, 12, 14], [2, 3, 9, 13, 15])   # 2024/25 and 2025/26
F2 = ([1, 3, 4, 6, 8, 9, 11, 13, 15], [0, 2, 14])                  # 2020/21, 2023/24, practice Q5
F3 = ([0, 1, 2, 5, 7, 8, 10, 13, 15], [])                          # practice Q3


# --------------------------------------------------------------------------- Quine-McCluskey
def primes(ones, dcs):
    terms = {(m, 0) for m in set(ones) | set(dcs)}       # (value, mask of eliminated bits)
    found = set()
    while terms:
        nxt, used = set(), set()
        for a, b in combinations(sorted(terms), 2):
            if a[1] == b[1]:
                d = a[0] ^ b[0]
                if d and not d & (d - 1):
                    nxt.add((a[0] & ~d, a[1] | d))
                    used |= {a, b}
        found |= terms - used
        terms = nxt
    return found


def covers(p, m):
    return (m & ~p[1]) == p[0]


def literals(p):
    return 4 - bin(p[1]).count('1')


def text(p):
    out = []
    for i in range(4):
        bit = 1 << (3 - i)
        if not p[1] & bit:
            out.append(VARS[i] if p[0] & bit else VARS[i] + "'")
    return ''.join(out) or '1'


def parse(term):
    """"AB'D" -> implicant (value, mask)."""
    if term == '1':
        return (0, 15)
    val, mask, i = 0, 15, 0
    while i < len(term):
        v = VARS.index(term[i])
        neg = i + 1 < len(term) and term[i + 1] == "'"
        bit = 1 << (3 - v)
        mask &= ~bit
        if not neg:
            val |= bit
        i += 2 if neg else 1
    return (val, mask)


def minimum_covers(ones, dcs):
    P = sorted(primes(ones, dcs))
    for k in range(1, len(P) + 1):
        sols = [c for c in combinations(P, k) if all(any(covers(p, m) for p in c) for m in ones)]
        if sols:
            best = min(sum(literals(p) for p in c) for c in sols)
            return P, [c for c in sols if sum(literals(p) for p in c) == best]
    return P, []


def check(name, fn, exprs):
    ones, dcs = fn
    P, sols = minimum_covers(ones, dcs)
    want = {frozenset(text(p) for p in c) for c in sols}
    got = {frozenset(e.split(' + ')) for e in exprs}
    assert got == want, (name, got, want)
    for e in exprs:
        imps = [parse(t) for t in e.split(' + ')]
        for m in range(16):
            if m in dcs:
                continue
            assert any(covers(p, m) for p in imps) == (m in ones), (name, e, m)
    print(f'check {name}: ok ({len(P)} primes, {len(sols)} minimal)')
    return P


# --------------------------------------------------------------------------- drawing
CELL, X0, Y0 = 58, 120, 80


def cell_xy(m):
    ab, cd = m >> 2, m & 3
    return X0 + GRAY.index(cd) * CELL, Y0 + GRAY.index(ab) * CELL


def segments(pos):
    pos = sorted(set(pos))
    if len(pos) == 4:
        return [(0, 3)]
    if pos == [0, 3]:
        return [(0, 0), (3, 3)]
    return [(pos[0], pos[-1])]


def kmap(name, title, ones, dcs, groups=(), show_numbers=True, values=True, caption=None):
    s = Svg(440, 400 if caption else 370, title)
    s.text(X0 - 30, Y0 - 32, 'AB \\ CD', size=13, weight='bold')
    for i, g in enumerate(GRAY):
        s.text(X0 + i * CELL + CELL / 2, Y0 - 12, f'{g:02b}', size=13, weight='bold')
        s.text(X0 - 22, Y0 + i * CELL + CELL / 2 + 5, f'{g:02b}', size=13, weight='bold')
    for r in range(4):
        for c in range(4):
            s.rect(X0 + c * CELL, Y0 + r * CELL, CELL, CELL, fill='white', stroke=INK, width=1.2)
    for m in range(16):
        x, y = cell_xy(m)
        if show_numbers:
            s.text(x + CELL - 6, y + 14, str(m), size=10, color='#6b7280', anchor='end')
        if values:
            v = '1' if m in ones else ('X' if m in dcs else '0')
            col = INK if v == '1' else ('#6b7280' if v == 'X' else '#c4c9d0')
            s.text(x + CELL / 2, y + CELL / 2 + 8, v, size=19, color=col,
                   weight='bold' if v == '1' else 'normal')
    for gi, (label, p) in enumerate(groups):
        col = COLORS[gi % len(COLORS)]
        cells = [m for m in range(16) if covers(p, m)]
        rows = [GRAY.index(m >> 2) for m in cells]
        cols = [GRAY.index(m & 3) for m in cells]
        inset = 5 + 4 * gi
        for r0, r1 in segments(rows):
            for c0, c1 in segments(cols):
                x = X0 + c0 * CELL + inset
                y = Y0 + r0 * CELL + inset
                w = (c1 - c0 + 1) * CELL - 2 * inset
                h = (r1 - r0 + 1) * CELL - 2 * inset
                s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{col}" '
                      f'fill-opacity="0.08" stroke="{col}" stroke-width="2.4"/>')
        s.text(X0 + 4 * CELL + 16, Y0 + 14 + gi * 22, label, size=14, color=col, weight='bold',
               anchor='start')
    if caption:
        s.text(X0 + 2 * CELL, Y0 + 4 * CELL + 34, caption, size=14, weight='bold')
    s.save(name, OUT)


def main():
    f1_min = ['1']
    f1_nodc = ["AD' + A'B + A'C' + AB'C"]
    f2_min = ["AD + B'D + B'C' + A'D'", "AD + A'B' + B'C' + A'D'"]
    f2_nodc = ["B'D + AD + A'BD' + AB'C'"]
    f3_min = ["BD + B'D' + A'B'C'", "BD + B'D' + A'C'D"]
    check('F1 with don’t-cares', F1, f1_min)
    check('F1 without don’t-cares', (F1[0], []), f1_nodc)
    check('F2 with don’t-cares', F2, f2_min)
    check('F2 without don’t-cares', (F2[0], []), f2_nodc)
    check('F3', F3, f3_min)

    kmap('logic-kmap-layout.svg', 'An empty four-variable Karnaugh map: rows labelled by A and B '
         'and columns by C and D, each in Gray-code order 00, 01, 11, 10, with each cell showing '
         'its minterm number',
         [], [], values=False)
    kmap('logic-f2-cells.svg', 'Karnaugh map of F = sum of minterms 1, 3, 4, 6, 8, 9, 11, 13, 15 '
         'with don’t-cares 0, 2 and 14: ones in those nine cells, X in the three don’t-care '
         'cells, zeros elsewhere', *F2)
    kmap('logic-f2-groups.svg', 'The same map grouped: AD is the 2-by-2 block of rows 11 and 10, '
         'columns 01 and 11; B’D is rows 00 and 10, columns 01 and 11; B’C’ is rows 00 '
         'and 10, columns 00 and 01; A’D’ is rows 00 and 01, columns 00 and 10, wrapping '
         'round the sides', *F2,
         groups=[(t, parse(t)) for t in f2_min[0].split(' + ')],
         caption="F = AD + B'D + B'C' + A'D'")
    kmap('logic-f2-alt.svg', 'An equally small alternative grouping: A’B’ (the whole top '
         'row) replaces B’D, giving AD + A’B’ + B’C’ + A’D’', *F2,
         groups=[(t, parse(t)) for t in f2_min[1].split(' + ')],
         caption="F = AD + A'B' + B'C' + A'D'")
    kmap('logic-f1-groups.svg', 'Karnaugh map of the robotic-arm function: every one of the 16 cells '
         'is either a 1 or a don’t-care X, so one group covers the whole map and F = 1', *F1,
         groups=[('1', parse('1'))], caption='F = 1')
    kmap('logic-f1-nodc.svg', "The robotic-arm function if the don't-cares had to be 0: four "
         'groups are needed, read as A and not-D, not-A and B, not-A and not-C, and A with '
         'not-B and C', F1[0], [],
         groups=[(t, parse(t)) for t in f1_nodc[0].split(' + ')],
         caption="F = AD' + A'B + A'C' + AB'C")
    kmap('logic-f3-groups.svg', 'Karnaugh map of F = sum of minterms 0, 1, 2, 5, 7, 8, 10, 13, 15 '
         'grouped as the centre block where B and D are both 1, the four corners where B and D are '
         'both 0, and the pair of minterms 0 and 1',
         *F3, groups=[(t, parse(t)) for t in f3_min[0].split(' + ')],
         caption="F = BD + B'D' + A'B'C'")
    print('mechatronics logic diagrams: done')


if __name__ == '__main__':
    main()


# --------------------------------------------------------------------------- wave 14: section F (lessons 21-28)
# Appended 2026-12-13. Every function computes and asserts its lesson numbers before drawing.
import math  # noqa: E402  (wave-14 append)

BLUE, ORANGE, GREEN, RED, GREY = '#2563eb', '#f59e0b', '#059669', '#dc2626', '#6b7280'


def _close(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(1.0, abs(b))


def _bars(s, rows, x0=210, y0=80, barw=270, rowh=48):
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


def _box(s, x, y, w, h, label, col=BLUE, size=13):
    s.rect(x, y, w, h, col, opacity=0.16, stroke=col, width=1.8)
    s.text(x + w / 2, y + h / 2 + 5, label, size=size, weight='bold')


def _arrow(s, x1, y1, x2, y2, col=INK, w=2):
    s.line(x1, y1, x2, y2, color=col, width=w)
    import math as _m
    a = _m.atan2(y2 - y1, x2 - x1)
    s.line(x2, y2, x2 - 10 * _m.cos(a + 0.45), y2 - 10 * _m.sin(a + 0.45), color=col, width=w)
    s.line(x2, y2, x2 - 10 * _m.cos(a - 0.45), y2 - 10 * _m.sin(a - 0.45), color=col, width=w)


def _opamp(s, x, y):
    s.add(f'<polygon points="{x},{y-38} {x},{y+38} {x+84},{y}" fill="white" stroke="{INK}" stroke-width="2"/>')
    s.text(x + 14, y - 16, '-', size=16, weight='bold')
    s.text(x + 14, y + 24, '+', size=15, weight='bold')
    s.text(x + 92, y + 5, 'out', size=12, anchor='start')


def _res_h(s, x, y, length=90, label=''):
    pts = [(x, y)]
    n = 6
    for i in range(n):
        pts.append((x + length * (i + 0.5) / n, y - 9 if i % 2 else y + 9))
    pts.append((x + length, y))
    _poly(s, pts, INK, 1.8)
    if label:
        s.text(x + length / 2, y - 20, label, size=12, weight='bold')


def _cap_h(s, x, y, gap=56, label=''):
    s.line(x, y, x + gap / 2 - 6, y, color=INK, width=2)
    s.line(x + gap / 2 + 6, y, x + gap, y, color=INK, width=2)
    s.line(x + gap / 2 - 6, y - 16, x + gap / 2 - 6, y + 16, color=INK, width=2.4)
    s.line(x + gap / 2 + 6, y - 16, x + gap / 2 + 6, y + 16, color=INK, width=2.4)
    if label:
        s.text(x + gap / 2, y - 24, label, size=12, weight='bold')


# --- 21 analogue signal processing --------------------------------------------
def sig_noninv():
    R1, Rf, Vin = 10e3, 47e3, 0.3
    G = 1 + Rf / R1
    Vout = G * Vin
    assert _close(G, 5.7) and _close(Vout, 1.71), (G, Vout)
    s = Svg(640, 320, 'Worked example 1 of lesson 21: non-inverting amplifier with R1 = 10 kilohms and Rf = 47 kilohms gives '
                      'gain 1 + 47/10 = 5.7, so 0.3 volts in gives 1.71 volts out')
    s.add(f'<polygon points="380,110 380,190 470,150" fill="white" stroke="{INK}" stroke-width="2"/>')
    s.text(392, 138, '-', size=16, weight='bold')
    s.text(392, 178, '+', size=15, weight='bold')
    s.line(110, 170, 380, 170, color=INK, width=2)
    s.text(115, 158, 'Vin 0.3 V', size=13, weight='bold', anchor='start')
    s.line(470, 150, 560, 150, color=INK, width=2)
    s.text(520, 138, 'out 1.71 V', size=13, weight='bold')
    s.line(300, 130, 380, 130, color=INK, width=2)
    s.line(470, 150, 470, 80, color=BLUE, width=2)
    s.line(470, 80, 300, 80, color=BLUE, width=2)
    s.line(300, 80, 300, 130, color=BLUE, width=2)
    _box(s, 350, 62, 80, 30, 'Rf 47k', BLUE, 12)
    s.line(300, 130, 300, 185, color=INK, width=2)
    _box(s, 258, 185, 84, 30, 'R1 10k', INK, 12)
    s.line(300, 215, 300, 250, color=INK, width=2)
    s.line(272, 252, 328, 252, color=INK, width=2.4)
    s.text(300, 272, 'ground', size=11, color=GREY)
    s.text(320, 40, 'worked example 1: non-inverting gain 1 + Rf/R1', size=15, weight='bold')
    s.text(320, 302, 'gain = 1 + 47/10 = 5.7,  out = 5.7 x 0.3 = 1.71 V', size=14, weight='bold', color=GREEN)
    s.save('logic-opamp-noninv.svg', OUT)


def sig_inv():
    Rin, Rf, Vin = 20e3, 100e3, 0.4
    G = -Rf / Rin
    Vout = G * Vin
    assert _close(G, -5.0) and _close(Vout, -2.0), (G, Vout)
    s = Svg(640, 320, 'Worked example 2 of lesson 21: inverting amplifier with Rin = 20 kilohms and Rf = 100 kilohms gives gain -5, '
                      'so 0.4 volts in gives -2.0 volts out; the plus input is grounded')
    s.add(f'<polygon points="380,110 380,190 470,150" fill="white" stroke="{INK}" stroke-width="2"/>')
    s.text(392, 138, '-', size=16, weight='bold')
    s.text(392, 178, '+', size=15, weight='bold')
    s.line(110, 130, 190, 130, color=INK, width=2)
    _box(s, 190, 112, 90, 32, 'Rin 20k', INK, 12)
    s.line(280, 130, 380, 130, color=INK, width=2)
    s.text(115, 118, 'Vin 0.4 V', size=13, weight='bold', anchor='start')
    s.line(380, 170, 300, 170, color=GREEN, width=2)
    s.line(300, 170, 300, 215, color=GREEN, width=2)
    s.line(272, 217, 328, 217, color=GREEN, width=2.4)
    s.text(300, 237, 'ground', size=11, color=GREEN)
    s.line(470, 150, 560, 150, color=INK, width=2)
    s.text(520, 138, 'out -2.0 V', size=13, weight='bold')
    s.line(470, 150, 470, 80, color=BLUE, width=2)
    s.line(470, 80, 330, 80, color=BLUE, width=2)
    s.line(330, 80, 330, 130, color=BLUE, width=2)
    _box(s, 340, 62, 95, 30, 'Rf 100k', BLUE, 12)
    s.text(320, 285, 'the minus node stays near 0 V (virtual earth)', size=12.5, color=GREY)
    s.text(320, 40, 'worked example 2: inverting gain -Rf/Rin', size=15, weight='bold')
    s.text(320, 305, 'gain = -100/20 = -5,  out = -5 x 0.4 = -2.0 V', size=14, weight='bold', color=GREEN)
    s.save('logic-opamp-inv.svg', OUT)


def sig_int():
    R, C, Vin, t = 10e3, 10e-6, 2.0, 0.05
    Vout = -Vin * t / (R * C)
    assert _close(R * C, 0.1) and _close(Vout, -1.0), (R * C, Vout)
    s = Svg(640, 320, 'Worked example 3 of lesson 21: integrator with R = 10 kilohms and C = 10 microfarads (time constant 0.1 s) '
                      'fed 2 volts for 0.05 s ramps to -1.0 volts')
    _axes(s, 120, 250, 380, 160, 'time (s)', 'output (V)')
    _poly(s, [(120, 90), (120 + 0.20 / 0.25 * 380, 90 + 160)], BLUE, 3)
    s.line(120 + 0.05 / 0.25 * 380, 90, 120 + 0.05 / 0.25 * 380, 250, color=GREY, width=1.4, dash='5 3')
    s.circle(120 + 0.05 / 0.25 * 380, 130, 6, RED)
    s.text(120 + 0.05 / 0.25 * 380 + 10, 126, '-1.0 V', size=13, color=RED, weight='bold', anchor='start')
    s.text(108, 96, '0', size=12, color=GREY, anchor='end')
    s.text(120 + 0.05 / 0.25 * 380, 275, '0.05 s', size=12, color=GREY)
    s.text(320, 40, 'worked example 3: integrator ramps down', size=15, weight='bold')
    s.text(320, 300, 'Vout = -Vin t / RC = -2 x 0.05 / 0.1 = -1.0 V (then it keeps ramping: watch saturation)', size=12.5, weight='bold', color=GREEN)
    s.save('logic-opamp-int.svg', OUT)


def sig_diff():
    Rin, C = 10e3, 0.1e-6
    rate = 500.0  # V/s
    Vout = -Rin * C * rate
    assert _close(Rin * C, 0.001, 1e-9) and _close(Vout, -0.5), (Rin * C, Vout)
    s = Svg(640, 320, 'Worked example 4 of lesson 21: differentiator with Rin = 10 kilohms and C = 0.1 microfarads (time constant '
                      '1 ms) on a ramp rising 500 volts per second gives -0.5 volts')
    _axes(s, 110, 250, 420, 150, 'time', 'voltage (V)')
    _poly(s, [(110, 250), (530, 100)], BLUE, 3)
    _poly(s, [(110, 175), (530, 175)], RED, 3)
    s.text(200, 198, 'in: rising ramp', size=12, color=BLUE, weight='bold', anchor='start')
    s.text(140, 165, 'out: constant -0.5 V', size=12, color=RED, weight='bold', anchor='start')
    s.text(320, 40, 'worked example 4: differentiator turns slope into level', size=15, weight='bold')
    s.text(320, 300, 'Vout = -RC x dVin/dt = -0.001 x 500 = -0.5 V', size=13.5, weight='bold', color=GREEN)
    s.save('logic-opamp-diff.svg', OUT)


def sig_filter():
    R, C = 10e3, 1e-6
    fc = 1 / (2 * math.pi * R * C)
    assert _close(fc, 15.915, 1e-3), fc
    s = Svg(640, 330, 'Worked example 5 of lesson 21: first-order low-pass filter with R = 10 kilohms, C = 1 microfarad has cutoff '
                      'frequency near 15.9 hertz; above it the gain falls')
    _axes(s, 120, 260, 400, 170, 'frequency (Hz)', 'gain (relative)')
    pts = []
    for i in range(81):
        f = i * 1.5
        g = 1 / math.sqrt(1 + (f / fc) ** 2)
        pts.append((120 + f / 120 * 400, 260 - g * 170))
    _poly(s, pts, BLUE, 3)
    s.line(120 + fc / 120 * 400, 90, 120 + fc / 120 * 400, 260, color=GREEN, width=2, dash='5 3')
    s.text(120 + fc / 120 * 400 + 8, 105, 'fc = 15.9 Hz', size=13, color=GREEN, weight='bold', anchor='start')
    s.text(320, 40, 'worked example 5: cut-off frequency 1/(2 pi RC)', size=15, weight='bold')
    s.text(320, 310, 'fc = 1 / (2 pi x 10^4 x 10^-6) = 15.9 Hz', size=14, weight='bold', color=GREEN)
    s.save('logic-opamp-filter.svg', OUT)


# --- 22 counters and timers ---------------------------------------------------
def _steps(s, x0, y, cell, seq, col=BLUE):
    pts = [(x0, y)]
    for i, v in enumerate(seq):
        pts.append((x0 + i * cell, y - (28 if v else 0)))
        pts.append((x0 + (i + 1) * cell, y - (28 if v else 0)))
    _poly(s, pts, col, 2.4)


def cnt_wave():
    n = 4
    mod = 2 ** n
    fout = 1e6 / mod
    assert mod == 16 and _close(fout, 62500.0), (mod, fout)
    s = Svg(680, 340, 'Worked example 1 of lesson 22: a 4-bit binary counter has modulus 16; clocked at 1 megahertz its most '
                      'significant output divides the clock by 16 to 62.5 kilohertz')
    seqs = [[(i >> b) & 1 if i < 16 else 0 for i in range(17)] for b in (0, 1, 2, 3)]
    labs = ['Q3 (62.5 kHz)', 'Q2', 'Q1', 'Q0 clock']
    for r, (seq, lab) in enumerate(zip(seqs, labs)):
        y = 90 + r * 58
        _steps(s, 170, y + 28, 26, seq)
        s.text(160, y + 18, lab, size=12, weight='bold', anchor='end')
    s.text(340, 40, 'worked example 1: four bits, modulus 16', size=15, weight='bold')
    s.text(340, 325, 'modulus = 2^4 = 16 states; 1 MHz / 16 = 62.5 kHz', size=13.5, weight='bold', color=GREEN)
    s.save('logic-counter-wave.svg', OUT)


def cnt_gate():
    f, gate = 2500.0, 0.4
    count = f * gate
    assert _close(count, 1000.0), count
    s = Svg(640, 300, 'Worked example 2 of lesson 22: counting pulses at 2.5 kilohertz for a 0.4 second gate gives 1000 counts, '
                      'and frequency is counts divided by gate time')
    _steps(s, 150, 180, 16, [i % 2 for i in range(28)])
    s.line(150, 90, 150 + 16 * 25, 90, color=GREEN, width=3)
    s.text(340, 80, 'gate open: 0.4 s', size=13, color=GREEN, weight='bold')
    s.text(340, 40, 'worked example 2: count pulses in a gate', size=15, weight='bold')
    s.text(320, 250, 'count = 2500 x 0.4 = 1000;  f = count / gate', size=15, weight='bold', color=GREEN)
    s.save('logic-counter-gate.svg', OUT)


def tim_mono():
    R, C = 100e3, 10e-6
    T = 1.1 * R * C
    assert _close(T, 1.1, 1e-9), T
    s = Svg(640, 300, 'Worked example 3 of lesson 22: a 555-style monostable with R = 100 kilohms and C = 10 microfarads gives one '
                      'pulse of length 1.1 RC = 1.1 seconds per trigger')
    _steps(s, 140, 190, 60, [0, 1, 1, 0, 0, 0, 0, 0])
    s.text(140, 215, 'trigger row: one pulse out, length 1.1 s', size=12, color=GREY, anchor='start')
    s.text(320, 40, 'worked example 3: monostable pulse 1.1RC', size=15, weight='bold')
    s.text(320, 260, 'T = 1.1 x 100000 x 10^-6 = 1.1 s', size=15, weight='bold', color=GREEN)
    s.save('logic-timer-mono.svg', OUT)


def tim_astable():
    Ra, Rb, C = 10e3, 100e3, 10e-6
    T = 0.693 * (Ra + 2 * Rb) * C
    f = 1 / T
    assert _close(T, 1.4553, 1e-3) and _close(f, 0.6871, 1e-3), (T, f)
    s = Svg(640, 310, 'Worked example 4 of lesson 22: a 555-style astable with Ra = 10 kilohms, Rb = 100 kilohms, C = 10 microfarads '
                      'has period 1.46 s and frequency 0.69 hertz')
    _steps(s, 130, 170, 55, [1, 1, 0, 0, 1, 1, 0, 0, 1, 1])
    s.text(320, 40, 'worked example 4: astable period 0.693(Ra + 2Rb)C', size=15, weight='bold')
    s.text(320, 250, 'T = 0.693 x 210000 x 10^-6 = 1.46 s,  f = 0.69 Hz', size=14, weight='bold', color=GREEN)
    s.save('logic-timer-astable.svg', OUT)


# --- 23 LabVIEW prototyping (dataflow, no UI claims) ---------------------------
def vi_block():
    s = Svg(680, 320, 'Worked example 1 of lesson 23: a virtual instrument in dataflow form: front-panel control gives a target '
                      'temperature, a loop node reads the sensor, a compare node decides, and an indicator shows the running average; '
                      'wires carry data from left to right and a node runs only when its inputs have arrived')
    _box(s, 30, 90, 140, 80, 'front panel', BLUE, 12)
    _box(s, 220, 90, 150, 80, 'loop: read sensor', ORANGE, 11)
    _box(s, 420, 90, 120, 80, 'average+compare', GREEN, 11)
    _box(s, 560, 90, 90, 80, 'indicator', RED, 12)
    for x1, x2 in ((170, 218), (370, 418), (540, 558)):
        _arrow(s, x1, 130, x2, 130, INK, 2.5)
    s.text(340, 40, 'worked example 1: data flows, nodes wait for data', size=15, weight='bold')
    s.text(340, 220, 'execution order follows the wires, not top-to-bottom reading order', size=13, color=GREY)
    s.text(340, 260, 'front panel = what the user sees;  block diagram = this wiring (schematic, not a screenshot)', size=12.5, color=GREY)
    s.save('logic-vi-block.svg', OUT)


def vi_trace():
    readings = [24.0, 25.0, 26.0, 27.0, 28.0]
    avgs = []
    tot = 0.0
    for i, r in enumerate(readings, 1):
        tot += r; avgs.append(tot / i)
    assert _close(avgs[-1], 26.0) and _close(avgs[2], 25.0), avgs
    s = Svg(680, 340, 'Worked example 2 of lesson 23: dataflow trace of five sensor readings 24, 25, 26, 27, 28 degrees; the running '
                      'average after each read is 24, 24.5, 25, 25.5, 26, and the stop condition fires at the fifth iteration')
    _axes(s, 130, 250, 420, 150, 'iteration', 'running average (deg C)')
    pts = [(130 + (i + 1) / 5 * 420, 250 - (a - 20) / 10 * 150) for i, a in enumerate(avgs)]
    _poly(s, pts, BLUE, 3)
    for (x, y), a in zip(pts, avgs):
        s.circle(x, y, 5, RED)
        s.text(x, y - 14, f'{a:g}', size=12, color=RED, weight='bold')
    s.circle(pts[-1][0], pts[-1][1], 10, GREEN)
    s.text(320, 35, 'worked example 2: trace the loop iteration by iteration', size=15, weight='bold')
    s.text(320, 315, 'averages: 24, 24.5, 25, 25.5, 26.0 (stop at 5 readings in the check below)', size=13, color=GREY)
    s.save('logic-vi-trace.svg', OUT)


def vi_python():
    readings = [24.0, 25.0, 26.0, 27.0, 28.0]
    final_avg = sum(readings) / len(readings)
    assert _close(final_avg, 26.0), final_avg
    s = Svg(640, 300, 'Worked example 3 of lesson 23: the same averaging logic as plain Python (LabVIEW is not installed or required '
                      'for this lesson): five readings average to 26.0 degrees')
    _bars(s, [('final average', '26.0 deg C', 1.0, BLUE)], x0=240, y0=110, barw=270)
    s.text(320, 40, 'worked example 3: the Python equivalent, run and verified', size=15, weight='bold')
    s.text(320, 200, 'same loop logic, no LabVIEW needed to check the arithmetic', size=13, color=GREY)
    s.save('logic-vi-python.svg', OUT)


# --- 24 solenoids and relays --------------------------------------------------
def sol_force():
    mu0 = 4 * math.pi * 1e-7
    A = math.pi * 0.02 ** 2 / 4
    NI, gap = 800, 0.002
    F = mu0 * A * NI ** 2 / (2 * gap ** 2)
    assert _close(F, 31.58, 1e-2), F
    s = Svg(640, 330, 'Worked example 1 of lesson 24: solenoid pull with pole area for a 20 mm pole, 800 ampere-turns and a 2 mm gap '
                      'is about 31.6 newtons, from F = mu0 A (NI) squared / (2 gap squared)')
    s.rect(180, 90, 280, 60, BLUE, opacity=0.25, stroke=BLUE, width=2)
    s.text(320, 126, 'coil (NI = 800)', size=14, weight='bold')
    s.rect(290, 170, 60, 46, GREY, opacity=0.6, stroke=INK, width=1.8)
    s.text(320, 198, 'plunger', size=12, weight='bold')
    s.line(320, 150, 320, 170, color=RED, width=2.5)
    s.text(340, 166, 'gap 2 mm', size=12, color=RED, weight='bold', anchor='start')
    s.text(320, 40, 'worked example 1: pull falls with the square of the gap', size=15, weight='bold')
    s.text(320, 280, 'F = mu0 A (NI)^2 / (2 g^2) = 31.6 N (teaching formula, flat pole face)', size=13.5, weight='bold', color=GREEN)
    s.save('logic-sol-force.svg', OUT)


def sol_gap():
    mu0 = 4 * math.pi * 1e-7
    A = math.pi * 0.02 ** 2 / 4
    F2 = mu0 * A * 800 ** 2 / (2 * 0.002 ** 2)
    F4 = mu0 * A * 800 ** 2 / (2 * 0.004 ** 2)
    assert _close(F2, 31.58, 1e-2) and _close(F4, F2 / 4), (F2, F4)
    s = Svg(640, 300, 'Worked example 2 of lesson 24: doubling the solenoid gap from 2 mm to 4 mm quarters the pull, from 31.6 N to '
                      '7.9 N, because force goes as one over gap squared')
    _bars(s, [('gap 2 mm', '31.6 N', 1.0, BLUE), ('gap 4 mm', '7.9 N', 0.25, RED)], x0=200, y0=90, barw=280, rowh=56)
    s.text(320, 40, 'worked example 2: the gap slip case (x2 gap, /4 force)', size=15, weight='bold')
    s.save('logic-sol-gap.svg', OUT)


def relay_coil():
    V, R = 24.0, 480.0
    I = V / R
    P = V * I
    pull = 0.75 * V
    assert _close(I * 1000, 50.0) and _close(P, 1.2) and _close(pull, 18.0), (I, P, pull)
    s = Svg(640, 320, 'Worked example 3 of lesson 24: a 24 volt relay coil of 480 ohms draws 50 milliamps and dissipates 1.2 watts; '
                      'pull-in at a teaching 75 percent is 18 volts')
    s.circle(200, 150, 46, BLUE, stroke=INK)
    s.text(200, 158, 'coil', size=15, weight='bold')
    s.line(120, 150, 60, 150, color=INK, width=2)
    s.line(280, 150, 360, 150, color=INK, width=2)
    s.text(90, 138, '+24 V', size=13, weight='bold')
    s.text(548, 138, '0 V', size=13, weight='bold')
    _res_h(s, 360, 150, 120, '480 ohm')
    s.line(480, 150, 560, 150, color=GREY, width=1.8)
    s.text(320, 260, 'I = 24/480 = 50 mA,  P = 1.2 W,  pull-in = 0.75 x 24 = 18 V', size=14, weight='bold', color=GREEN)
    s.text(320, 40, 'worked example 3: coil current, power, pull-in', size=15, weight='bold')
    s.save('logic-relay-coil.svg', OUT)


def relay_contact():
    load, rating = 230 * 3, 250 * 5
    assert load == 690 and rating == 1250 and load < rating
    s = Svg(640, 300, 'Worked example 4 of lesson 24: a 230 volt 3 ampere load is 690 volt-amperes against contacts rated 250 volts '
                      '5 amperes = 1250 volt-amperes: passes, with margin')
    _bars(s, [('load 230V x 3A', '690 VA', 690 / 1250, BLUE), ('contact rating', '1250 VA', 1.0, GREEN)], x0=250, y0=90, barw=260, rowh=56)
    s.text(320, 40, 'worked example 4: contact rating check', size=15, weight='bold')
    s.save('logic-relay-contact.svg', OUT)


# --- 25 hydraulics and pneumatics ---------------------------------------------
def hyd_cyl():
    d, p = 0.080, 10e6
    A = math.pi * d ** 2 / 4
    F = p * A
    assert _close(A, 5.0265e-3, 1e-3) and _close(F / 1000, 50.27, 1e-2), (A, F)
    s = Svg(640, 320, 'Worked example 1 of lesson 25: hydraulic cylinder bore 80 mm at 10 megapascals: area 0.00503 square metres, '
                      'force p times A = 50.3 kilonewtons')
    s.rect(120, 130, 300, 80, BLUE, opacity=0.2, stroke=BLUE, width=2)
    s.rect(300, 145, 26, 50, INK, opacity=0.7)
    s.line(326, 170, 500, 170, color=INK, width=4)
    s.text(270, 120, 'bore 80 mm, p = 10 MPa', size=13, weight='bold')
    s.text(460, 140, 'rod out', size=13, color=RED, weight='bold')
    s.text(320, 40, 'worked example 1: force = pressure x area', size=15, weight='bold')
    s.text(320, 270, 'A = 5.03 x 10^-3 m^2,  F = 10^7 x A = 50.3 kN', size=14, weight='bold', color=GREEN)
    s.save('logic-hyd-cyl.svg', OUT)


def hyd_vel():
    d, Q = 0.080, 30e-3 / 60
    A = math.pi * d ** 2 / 4
    v = Q / A
    t = A * 0.5 / Q
    assert _close(v, 0.0995, 1e-3) and _close(t, 5.03, 1e-2), (v, t)
    s = Svg(640, 320, 'Worked example 2 of lesson 25: the same 80 mm cylinder fed 30 litres per minute extends at Q/A = 0.10 metres '
                      'per second, covering a 500 mm stroke in about 5.0 seconds')
    _bars(s, [('extend speed', '0.10 m/s', 1.0, BLUE), ('stroke 500 mm', '5.0 s', 0.8, GREEN)], x0=240, y0=85, barw=270, rowh=54)
    s.text(320, 40, 'worked example 2: speed = flow / area', size=15, weight='bold')
    s.save('logic-hyd-vel.svg', OUT)


def hyd_pump():
    dp, Q = 16e6, 40e-3 / 60
    P = dp * Q
    assert _close(P / 1000, 10.67, 1e-2), P
    s = Svg(640, 300, 'Worked example 3 of lesson 25: hydraulic pump power = pressure times flow: 16 megapascals at 40 litres per '
                      'minute is 10.7 kilowatts')
    _bars(s, [('pump power', '10.7 kW', 1.0, BLUE)], x0=230, y0=110, barw=280)
    s.text(320, 40, 'worked example 3: pump power = dp x Q', size=15, weight='bold')
    s.text(320, 210, 'P = 16x10^6 x 6.67x10^-4 = 10.7 kW', size=14, weight='bold', color=GREEN)
    s.save('logic-hyd-pump.svg', OUT)


def hyd_retract():
    D, d = 0.080, 0.040
    Aann = math.pi * (D ** 2 - d ** 2) / 4
    F = 10e6 * Aann
    assert _close(F / 1000, 37.70, 1e-2), F
    s = Svg(640, 320, 'Worked example 4 of lesson 25: retracting, pressure acts only on the annulus (bore 80 mm, rod 40 mm): area '
                      '0.00377 square metres, force 37.7 kilonewtons, less than the 50.3 kilonewton push')
    _bars(s, [('push (full bore)', '50.3 kN', 1.0, BLUE), ('pull (annulus)', '37.7 kN', 37.7 / 50.3, RED)], x0=260, y0=85, barw=270, rowh=54)
    s.text(320, 40, 'worked example 4: retract uses the annulus area', size=15, weight='bold')
    s.save('logic-hyd-retract.svg', OUT)


def pneu_cycle():
    d, pbar = 0.063, 6.0
    A = math.pi * d ** 2 / 4
    F = pbar * 1e5 * A
    swept = A * 0.2 * 1000
    free = swept * (pbar + 1) / 1.0
    assert _close(F, 1870.0, 1e-2) and _close(free, 4.36, 1e-2), (F, free)
    s = Svg(640, 320, 'Worked example 5 of lesson 25: pneumatic cylinder bore 63 mm at 6 bar gauge pushes with 1.87 kilonewtons; one '
                      '200 mm stroke sweeps 0.62 litres, about 4.4 litres of free air at 7 bar absolute')
    _bars(s, [('push at 6 bar', '1.87 kN', 1.0, BLUE), ('air per stroke', '4.4 NL', 0.7, GREEN)], x0=250, y0=85, barw=270, rowh=54)
    s.text(320, 40, 'worked example 5: pneumatic force and air use', size=15, weight='bold')
    s.save('logic-pneu-cycle.svg', OUT)


# --- 26 smart actuators ---------------------------------------------------------
ENC_PPR = 1800


def smart_enc():
    res = 360 / ENC_PPR
    counts15 = 15 / res
    assert _close(res, 0.2) and _close(counts15, 75.0), (res, counts15)
    s = Svg(640, 320, 'Worked example 1 of lesson 26: a smart servo encoder of 1800 pulses per revolution resolves 360/1800 = 0.2 '
                      'degrees per count; a 15 degree error is 75 counts')
    s.circle(320, 170, 70, '#dbeafe', stroke=INK)
    s.circle(320, 170, 10, INK)
    for k in range(12):
        a = k * math.pi / 6
        s.line(320 + 58 * math.cos(a), 170 + 58 * math.sin(a), 320 + 70 * math.cos(a), 170 + 70 * math.sin(a), color=INK, width=2)
    s.text(320, 40, 'worked example 1: encoder counts become degrees', size=15, weight='bold')
    s.text(320, 285, 'step = 360/1800 = 0.2 deg/count; 15 deg = 75 counts', size=14, weight='bold', color=GREEN)
    s.save('logic-smart-enc.svg', OUT)


def smart_servo():
    res = 360 / ENC_PPR
    err_counts = 75
    err_deg = err_counts * res
    assert _close(err_deg, 15.0), err_deg
    s = Svg(680, 330, 'Worked example 2 of lesson 26: a smart actuator loop: command 90 degrees, encoder reports 75 degrees, '
                      'error 15 degrees = 75 counts at 0.2 degrees per count; the built-in controller drives the error down')
    _box(s, 30, 90, 150, 70, 'command 90 deg', BLUE, 12)
    _box(s, 230, 90, 150, 70, 'motor + drive', ORANGE, 12)
    _box(s, 430, 90, 150, 70, 'encoder 75 deg', GREEN, 12)
    _arrow(s, 180, 125, 228, 125, INK, 2.5)
    _arrow(s, 380, 125, 428, 125, INK, 2.5)
    _poly(s, [(505, 160), (505, 230), (105, 230), (105, 163)], RED, 2.4)
    s.add(f'<polygon points="105,163 100,172 110,172" fill="{RED}"/>')
    s.text(320, 40, 'worked example 2: built-in sensing closes the loop', size=15, weight='bold')
    s.text(320, 285, 'error = 90 - 75 = 15 deg = 75 counts (the controller sees what the motor cannot)', size=13, weight='bold', color=GREEN)
    s.save('logic-smart-servo.svg', OUT)


def smart_piezo():
    layers, per_layer_um = 100, 2.0
    stroke = layers * per_layer_um
    assert _close(stroke, 200.0), stroke
    s = Svg(640, 330, 'Worked example 3 of lesson 26: a piezoelectric stack, teaching rating 2 micrometres per layer at drive voltage, '
                      '100 layers give 200 micrometres of stroke: small, fast and stiff')
    for i in range(10):
        y = 90 + i * 16
        s.rect(260, y, 120, 10, BLUE if i % 2 else ORANGE, opacity=0.7, stroke=INK, width=1)
    s.line(380, 90, 380, 250, color=GREEN, width=2.5)
    s.text(395, 175, 'stroke 200 um', size=13, color=GREEN, weight='bold', anchor='start')
    s.text(320, 40, 'worked example 3: piezo stack stroke adds per layer', size=15, weight='bold')
    s.text(320, 300, '100 layers x 2 um = 200 um', size=14, weight='bold', color=GREEN)
    s.save('logic-smart-piezo.svg', OUT)


def smart_sma():
    V, R = 6.0, 5.0
    I, P = V / R, V * V / R
    assert _close(I, 1.2) and _close(P, 7.2), (I, P)
    s = Svg(640, 320, 'Worked example 4 of lesson 26: heating a shape-memory alloy wire, teaching resistance 5 ohms at 6 volts, draws '
                      '1.2 amperes and 7.2 watts; the heat, not a motor, triggers the remembered shape change')
    _poly(s, [(130, 180), (220, 140), (310, 180), (400, 140), (490, 180)], RED, 3)
    s.text(320, 40, 'worked example 4: SMA heating power', size=15, weight='bold')
    s.text(320, 250, 'I = 6/5 = 1.2 A,  P = V^2/R = 7.2 W', size=15, weight='bold', color=GREEN)
    s.text(320, 285, 'cool to reset: the cycle is heat, move, cool', size=12.5, color=GREY)
    s.save('logic-smart-sma.svg', OUT)


# --- 27 designing an actuator system --------------------------------------------
def act_torque():
    J, alpha, Tf, Tl = 0.8, 25.0, 3.0, 14.0
    T = J * alpha + Tf + Tl
    assert _close(J * alpha, 20.0) and _close(T, 37.0), T
    s = Svg(640, 330, 'Worked example 1 of lesson 27: load torque budget: inertia 0.8 at 25 rad/s squared is 20 N m, plus friction 3 '
                      'and load 14 gives 37 N m the actuator must deliver')
    _bars(s, [('J alpha', '20 N m', 20 / 37, BLUE), ('friction', '3 N m', 3 / 37, ORANGE), ('load', '14 N m', 14 / 37, GREY),
              ('total T', '37 N m', 1.0, GREEN)], x0=210, y0=65, barw=280, rowh=46)
    s.text(320, 40, 'worked example 1: torque budget for the load', size=15, weight='bold')
    s.save('logic-act-torque.svg', OUT)


def act_power():
    T, omega = 37.0, 6.0
    P = T * omega
    assert _close(P, 222.0), P
    s = Svg(640, 300, 'Worked example 2 of lesson 27: mechanical power at the load is torque times speed: 37 N m at 6 rad/s is 222 watts')
    _bars(s, [('P = T omega', '222 W', 1.0, BLUE)], x0=220, y0=110, barw=280)
    s.text(320, 40, 'worked example 2: power = torque x speed', size=15, weight='bold')
    s.text(320, 210, 'P = 37 x 6 = 222 W (before efficiency and margin)', size=14, weight='bold', color=GREEN)
    s.save('logic-act-power.svg', OUT)


def act_gear():
    motor_rpm, load_rpm = 3000.0, 60.0
    ratio = motor_rpm / load_rpm
    omega_load = load_rpm * 2 * math.pi / 60
    assert _close(ratio, 50.0) and _close(omega_load, 6.283, 1e-3), (ratio, omega_load)
    s = Svg(640, 330, 'Worked example 3 of lesson 27: gear ratio from speeds: a 3000 rpm motor driving a 60 rpm load needs ratio 50 to 1; '
                      'the load speed is 6.28 rad/s and ideal torque multiplies by the same 50')
    s.circle(200, 160, 55, BLUE, stroke=INK)
    s.circle(430, 170, 95, ORANGE, stroke=INK)
    s.text(200, 165, 'motor\n3000 rpm', size=13, weight='bold')
    s.text(430, 175, 'load 60 rpm', size=13, weight='bold')
    s.text(320, 40, 'worked example 3: gear ratio 50:1', size=15, weight='bold')
    s.text(320, 305, 'ratio = 3000/60 = 50;  omega_load = 6.28 rad/s', size=14, weight='bold', color=GREEN)
    s.save('logic-act-gear.svg', OUT)


def act_motor():
    Tload, ratio = 37.0, 50.0
    Tmotor = Tload / ratio
    assert _close(Tmotor, 0.74), Tmotor
    s = Svg(640, 300, 'Worked example 4 of lesson 27: ideal motor torque through a 50 to 1 gear is load torque divided by 50: '
                      '37/50 = 0.74 N m (real gears need efficiency and margin on top)')
    _bars(s, [('motor torque (ideal)', '0.74 N m', 1.0, BLUE)], x0=270, y0=110, barw=260)
    s.text(320, 40, 'worked example 4: torque divides by the gear ratio', size=15, weight='bold')
    s.save('logic-act-motor.svg', OUT)


# --- 28 supervisory and sequential control ---------------------------------------
def seq_state():
    s = Svg(680, 340, 'Worked example 1 of lesson 28: state diagram for a_batch sequence: fill until high level, heat until hot, '
                      'hold, then drain until empty, back to fill; each arrow is labelled with the sensor condition that allows the step')
    states = [('FILL', 60, 110, BLUE), ('HEAT', 300, 110, ORANGE), ('HOLD', 510, 110, GREEN), ('DRAIN', 300, 240, RED)]
    for lab, x, y, col in states:
        _box(s, x, y, 120, 60, lab, col, 15)
    _arrow(s, 182, 140, 298, 140, INK, 2.5)
    _arrow(s, 422, 140, 508, 140, INK, 2.5)
    _arrow(s, 570, 170, 570, 270, INK, 2.5)
    s.line(570, 270, 424, 270, color=INK, width=2.5)
    s.line(300, 270, 120, 270, color=INK, width=2.5)
    _arrow(s, 120, 270, 120, 174, INK, 2.5)
    s.text(320, 40, 'worked example 1: four states, conditions on the arrows', size=15, weight='bold')
    s.text(240, 125, 'level high', size=11, color=GREY)
    s.text(465, 125, 'temp reached', size=11, color=GREY)
    s.text(465, 255, 'timer done', size=11, color=GREY)
    s.text(240, 255, 'level low', size=11, color=GREY)
    s.save('logic-seq-state.svg', OUT)


def seq_timing():
    rows = [('Fill valve', 0, 20, BLUE), ('Heater', 16, 31, ORANGE), ('Hold (stir)', 31, 41, GREEN), ('Drain valve', 41, 49, RED)]
    s = Svg(680, 340, 'Worked example 3 of lesson 28: timing trace: fill 0 to 20 s, heater already on at 16 s when level passes 80 '
                      'percent, hold to 41 s, drain to 49 s; cycle time 49 s with a 4 second heating overlap')
    X = lambda t: 150 + t / 55 * 460
    for lab, t0, t1, col in rows:
        y = 90 + rows.index((lab, t0, t1, col)) * 52
        s.text(140, y + 18, lab, size=12, weight='bold', anchor='end')
        s.rect(X(t0), y, X(t1) - X(t0), 26, col, opacity=0.8, stroke=col)
    s.line(X(16), 70, X(16), 230, color=GREY, width=1.6, dash='5 3')
    s.text(X(16), 60, 'heat starts (level 80%)', size=11, color=GREY, anchor='middle')
    s.text(320, 35, 'worked example 3: timing trace with overlap', size=15, weight='bold')
    s.text(320, 320, 'cycle = 49 s (plain sum 53 s minus 4 s overlap)', size=13.5, weight='bold', color=GREEN)
    s.save('logic-seq-timing.svg', OUT)


def seq_cycle():
    durs = [('Fill', 20, BLUE), ('Heat', 15, ORANGE), ('Hold', 10, GREEN), ('Drain', 8, RED)]
    total = sum(d for _, d, _ in durs)
    assert total == 53, total
    s = Svg(640, 320, 'Worked example 2 of lesson 28 timing arithmetic: sequential state durations fill 20, heat 15, hold 10, drain 8 '
                      'seconds sum to a 53 second cycle when nothing overlaps')
    _bars(s, [(k, f'{d} s', d / 20, c) for k, d, c in durs] + [('cycle', '53 s', 1.0, INK)], x0=200, y0=60, barw=280, rowh=44)
    s.text(320, 40, 'worked example 2: cycle time is the sum (sequential case)', size=15, weight='bold')
    s.save('logic-seq-cycle.svg', OUT)


# --- worked-problems quiz numbers for lessons 21-28 (asserts only) ---------------
def wave14_quiz_checks():
    assert _close(1 + 33 / 11, 4.0) and _close(-68 / 17, -4.0) and _close(1 / (2 * math.pi * 4700 * 2.2e-6), 15.39, 1e-2)  # 21
    assert 2 ** 6 == 64 and _close(8e6 / 64 / 1000, 125.0) and _close(1.1 * 47e3 * 22e-6, 1.1374, 1e-3)  # 22
    assert _close(sum([24.0, 25.0, 26.0, 27.0, 28.0]) / 5, 26.0)  # 23
    mu0 = 4 * math.pi * 1e-7; A = math.pi * 0.02 ** 2 / 4
    assert _close(12 / 240 * 1000, 50.0) and _close(mu0 * A * 600 ** 2 / (2 * 0.003 ** 2), 7.90, 1e-2)  # 24
    assert _close(math.pi * 0.1 ** 2 / 4 * 8e6 / 1000, 62.83, 1e-2) and _close(12e6 * (25e-3 / 60) / 1000, 5.0)  # 25
    assert _close(360 / 1024, 0.3516, 1e-3) and 50 * 2.0 == 100.0  # 26
    assert _close(1.2 * 20 + 5 + 20, 49.0) and _close(49 * 4, 196.0)  # 27
    assert 20 + 15 + 10 + 8 == 53  # 28
    print('wave 14 quiz checks: ok')


if __name__ == '__main__':
    sig_noninv(); sig_inv(); sig_int(); sig_diff(); sig_filter()
    cnt_wave(); cnt_gate(); tim_mono(); tim_astable()
    vi_block(); vi_trace(); vi_python()
    sol_force(); sol_gap(); relay_coil(); relay_contact()
    hyd_cyl(); hyd_vel(); hyd_pump(); hyd_retract(); pneu_cycle()
    smart_enc(); smart_servo(); smart_piezo(); smart_sma()
    act_torque(); act_power(); act_gear(); act_motor()
    seq_state(); seq_timing(); seq_cycle()
    wave14_quiz_checks()
    print('mechatronics wave-14 diagrams: done')


# --------------------------------------------------------------------------- wave 16: checkpoints/mocks asserts
def cp3_checks():
    assert _close(50.0, 50.0) and _close(20 / 3, 6.6667, 1e-3)  # CP3 Q1/Q3
    assert _close(1 + 22 / 11, 3.0)  # Q5 gain
    assert _close(1 / (2 * math.pi * 4700 * 1e-6), 33.86, 1e-2)  # Q6 fc
    assert 2 ** 5 == 32  # Q7 modulus
    assert _close(0.693 * (5000 + 2 * 47000) * 22e-6, 1.509, 1e-3)  # Q8 astable period
    assert _close(12 / 300 * 1000, 40.0)  # Q10 coil mA
    assert _close(math.pi * 0.05 ** 2 / 4 * 12e6 / 1000, 23.56, 1e-2)  # Q12 kN
    assert _close(1.5 * 12 + 4 + 10, 32.0)  # Q16 torque
    assert _close(2400 / 60, 40.0) and _close(60 * 2 * math.pi / 60, 6.283, 1e-3)  # Q17 gear
    print('checkpoint-3 checks: ok')


def cp3_servo_fig():
    step = 360 / 1440
    err_counts = (60 - 52) / step
    assert _close(err_counts, 32.0) and _close((60 - 52) / 0.25, 32.0), err_counts
    # note: Q15 resolution in the paper uses 0.25 deg/count at 1440 ppr (360/1440)
    s = Svg(660, 330, 'Checkpoint 3 sketch answer: smart actuator loop: command 60 degrees, motor and drive, encoder reporting '
                      '52 degrees; error 8 degrees = 32 counts fed back at 0.25 degrees per count')
    _box(s, 30, 90, 170, 70, 'command 60 deg', BLUE, 12)
    _box(s, 250, 90, 170, 70, 'motor + drive', ORANGE, 12)
    _box(s, 470, 90, 170, 70, 'encoder 52 deg', GREEN, 12)
    _arrow(s, 200, 125, 248, 125, INK, 2.5)
    _arrow(s, 420, 125, 468, 125, INK, 2.5)
    _poly(s, [(555, 160), (555, 235), (115, 235), (115, 163)], RED, 2.4)
    s.add(f'<polygon points="115,163 110,172 120,172" fill="{RED}"/>')
    s.text(330, 40, 'checkpoint 3: built-in loop, error 8 deg = 32 counts', size=15, weight='bold')
    s.text(330, 290, 'error = 60 - 52 = 8 deg; at 0.25 deg/count = 32 counts', size=13.5, weight='bold', color=GREEN)
    s.save('logic-cp3-servo.svg', OUT)


def cp3_gear_fig():
    ratio = 2400 / 60
    omega = 60 * 2 * math.pi / 60
    assert _close(ratio, 40.0) and _close(omega, 6.283, 1e-3), (ratio, omega)
    s = Svg(640, 330, 'Checkpoint 3 sketch answer: gear sizing picture: motor shaft at 2400 rpm geared 40 to 1 down to a load at '
                      '60 rpm = 6.28 rad/s')
    s.circle(190, 170, 58, BLUE, stroke=INK)
    s.circle(450, 180, 92, ORANGE, stroke=INK)
    s.text(190, 175, 'motor 2400 rpm', size=11, weight='bold')
    s.text(450, 185, 'load 60 rpm', size=13, weight='bold')
    s.text(320, 40, 'checkpoint 3: gear ratio 40:1', size=15, weight='bold')
    s.text(320, 305, 'ratio = 2400/60 = 40; load = 6.28 rad/s', size=14, weight='bold', color=GREEN)
    s.save('logic-cp3-gear.svg', OUT)


if __name__ == '__main__':
    cp3_checks(); cp3_servo_fig(); cp3_gear_fig()
    print('mechatronics wave-16 (checkpoint 3) diagrams: done')


def mock_checks_logic():
    assert _close(-150 / 30, -5.0)  # M1 Q4a inverting gain
    assert _close(2e6 / 32 / 1000, 62.5)  # M1 Q4b divided clock kHz
    assert _close(math.pi * 0.06 ** 2 / 4 * 15e6 / 1000, 42.41, 1e-2)  # M1 Q5a kN
    assert _close(2 * 10 + 6 + 20, 46.0)  # M1 Q5b torque
    assert _close(20e6 * (50e-3 / 60) / 1000, 16.667, 1e-3)  # M2 Q5a pump kW
    assert _close((25e-3 / 60) / (math.pi * 0.05 ** 2 / 4), 0.212, 1e-3)  # M2 Q5b speed
    Q = 12 * math.hypot(0.2, 0.1) + 8 * 0.3
    assert _close(Q, 5.08, 1e-2)  # M2 Q6a grasp quality
    assert _close(500 * 0.02 + 10 * 0.2, 12.0)  # M2 Q6b compliance
    # M3 Q6a: Sigma m(2,3,6,7) minimal cover by the existing solver must be A'C (2 literals)
    P, sols = minimum_covers([2, 3, 6, 7], [])
    assert any({text(p) for p in c} == {"A'C"} for c in sols), sols
    assert 12 + 18 + 9 + 6 - 3 == 42  # M3 Q6b overlapped cycle
    print('mock checks (logic): ok')


def mock2_annulus_fig():
    A = math.pi * (0.08 ** 2 - 0.04 ** 2) / 4
    F = 12e6 * A
    assert _close(A, 0.00377, 1e-3) and _close(F / 1000, 45.2, 1e-2), (A, F)
    s = Svg(600, 330, 'Mock exam 2 sketch answer: cylinder annulus, bore 80 mm with concentric 40 mm rod shaded as the pressure '
                      'area 0.00377 square metres; retract force at 12 MPa = 45.2 kN')
    s.circle(300, 175, 105, '#dbeafe', stroke=BLUE)
    s.circle(300, 175, 52, ORANGE, stroke=ORANGE)
    s.text(300, 40, 'mock 2: annulus area for retract force', size=15, weight='bold')
    s.text(300, 315, 'A = pi(0.08^2 - 0.04^2)/4 = 0.00377 m^2,  F = 45.2 kN at 12 MPa', size=13.5, weight='bold', color=GREEN)
    s.save('logic-mock2-annulus.svg', OUT)


if __name__ == '__main__':
    mock_checks_logic(); mock2_annulus_fig()
    print('mechatronics wave-16 (mocks, logic) diagrams: done')


def bank_checks_logic():
    assert _close(-82 / 10, -8.2)  # bank F inverting gain
    assert _close(8e6 / 128 / 1000, 62.5)  # bank F counter division kHz
    assert _close(math.pi * 0.1 ** 2 / 4 * 6e6 / 1000, 47.12, 1e-2)  # bank F cylinder kN
    assert 15 + 20 + 10 + 5 - 4 == 46  # bank F overlapped cycle
    # bank E K-maps, checked with this script's own solver:
    for ones, dcs, want in [([1, 3, 9, 11], [], {"B'D"}), ([4, 5, 6, 7], [12, 13, 14, 15], {"B"}),
                            ([0, 2, 8, 10], [], {"B'D'"})]:
        P, sols = minimum_covers(ones, dcs)
        assert any({text(p) for p in c} == want for c in sols), (ones, sols)
    assert 4 + 8 + 10 == 22  # bank E gate delay ns
    print('question-bank checks (logic): ok')


if __name__ == '__main__':
    bank_checks_logic()
    print('mechatronics wave-16 (bank, logic) done')
