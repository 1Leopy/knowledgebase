"""Draw the pictures for MATLAB lessons 01-04 (languages/11-matlab).

    python3 scripts/diagrams/matlab_course.py      # run from the vault root

Output: languages/11-matlab/images/mt-*.svg. Where a lesson makes a claim
that can be calculated (workspace contents after the tour, script and
function return values, matrix indices and operator results, colon ranges,
logical selections, loop traces, curve and surface data), the claim is
worked out here by a tiny pure-Python model and asserted before anything
is drawn, so a picture cannot disagree with its lesson.

Authoring note (2026-12-16): no MATLAB and no Octave exist on the authoring
machine (one bounded recheck: `which matlab octave` found nothing, and
/usr/local/MATLAB and /opt/matlab* do not exist; nothing was installed or
downloaded -- MATLAB is licensed anyway, and Octave downloads were out of
scope). numpy is also absent (`python3 -c "import numpy"` fails), so the
models are pure-Python lists with MATLAB semantics encoded explicitly:
1-based indices, column-major linear indexing, conjugate transpose `.'`
versus `'` kept apart, colon-operator shapes including the empty case,
and the semicolon display-suppression flag. The models assert the values
and traces the lessons teach; they are not observed MATLAB behaviour.
Every MATLAB programme in lessons 01-04 is labelled written-not-run
("should display/return"), and plot commands are labelled fragments whose
data is computed here. The live run that closes the gap -- install a real
MATLAB or Octave, record the version, and run every programme in lessons
01-04 -- is queued in each lesson's About section (LIVE-style, first real
run first among the risks).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, Svg, save_dot  # noqa: E402

OUT = os.path.join('languages', '11-matlab', 'images')
OK = '#d1fae5'
BAD = '#fee2e2'
MAIN = '#dbeafe'
AMBER = '#fef3c7'


def graph(name, title, body, rankdir='TB'):
    assert '[' not in title and ']' not in title and '(' not in title and ')' not in title, title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45;\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{MAIN}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'mt-' + name + '.svg', title, OUT)


# ------------------------------------------------- MATLAB semantics helpers
# Matrices are lists of row lists. Indices in the lessons are 1-based;
# m_at converts. Linear indexing is column-major, as MATLAB reads down
# each column first. These helpers encode that explicitly -- no numpy
# exists on this machine, so nothing is borrowed from a library's rules.

def m_size(a):
    return (len(a), len(a[0]) if a else 0)


def m_at(a, r, c):
    """MATLAB 1-based A(r,c)."""
    return a[r - 1][c - 1]


def m_linear(a):
    """Column-major linear order: down column 1, then column 2, and so on."""
    rows, cols = m_size(a)
    return [a[r][c] for c in range(cols) for r in range(rows)]


def m_end(a):
    """MATLAB end on a single linear index: the last element column-major."""
    return m_linear(a)[-1]


def m_transpose(a, conjugate=False):
    rows, cols = m_size(a)
    out = []
    for c in range(cols):
        row = []
        for r in range(rows):
            v = a[r][c]
            if conjugate and isinstance(v, complex):
                v = v.conjugate()
            row.append(v)
        out.append(row)
    return out


def m_colon(start, step, stop):
    """MATLAB start:step:stop, inclusive while not past stop. Empty if the
    step moves away from stop (1:2:0 is empty, not an error)."""
    out = []
    v = start
    if step > 0:
        while v <= stop:
            out.append(v)
            v = v + step
    elif step < 0:
        while v >= stop:
            out.append(v)
            v = v + step
    return out


def m_matmul(a, b):
    ra, ca = m_size(a)
    rb, cb = m_size(b)
    assert ca == rb, 'inner sizes must agree for matrix *'
    out = []
    for r in range(ra):
        row = []
        for c in range(cb):
            total = 0
            for k in range(ca):
                total = total + a[r][k] * b[k][c]
            row.append(total)
        out.append(row)
    return out


def m_elem(a, b, op):
    """Element-wise .* ./ .^ with MATLAB's same-size rule (a scalar on
    either side is expanded, everything else must match exactly)."""
    ra, ca = m_size(a)
    rb, cb = m_size(b)
    if (ra, ca) != (rb, cb) and not (ra == 1 and ca == 1) and not (rb == 1 and cb == 1):
        raise ValueError('sizes must agree for element-wise operator')
    rows, cols = max(ra, rb), max(ca, cb)
    out = []
    for r in range(rows):
        row = []
        for c in range(cols):
            va = a[r][c] if ra > 1 and ca > 1 else a[0][0]
            vb = b[r][c] if rb > 1 and cb > 1 else b[0][0]
            row.append(op(va, vb))
        out.append(row)
    return out


def m_logical(v, pred):
    """Logical indexing keeps matching elements in their stored order."""
    return [x for x in v if pred(x)]


# ---------------------------------------------------------------- 01 desktop

def environment_model():
    # The command-window tour, traced as explicit state (modelled, not run):
    # each typed line either echoes its result or not. A trailing semicolon
    # sets the echo flag off; ans is created only by a bare expression.
    echo = []
    workspace = {}

    def type_line(value, suppress=False, name=None):
        # suppress=True models the trailing semicolon: value is stored,
        # nothing is displayed. name=None models a bare expression -> ans.
        if name is not None:
            workspace[name] = value
        else:
            workspace['ans'] = value
        echo.append(not suppress)
        return value

    x = type_line(5, name='x')                    # x = 5      (echoes)
    y = type_line(x * 2, name='y')                 # y = x*2    (echoes)
    a = type_line([[1, 2, 3], [4, 5, 6]], suppress=True, name='A')  # A = [...];
    ans_val = type_line(3 * 7)                     # 3*7 bare   (echoes, ans)
    assert echo == [True, True, False, True]
    assert (x, y, ans_val) == (5, 10, 21)
    assert workspace == {'x': 5, 'y': 10, 'A': [[1, 2, 3], [4, 5, 6]], 'ans': 21}
    assert m_size(a) == (2, 3)
    # Clearing: clear removes named variables, clc clears the window only.
    ws_after_clc = dict(workspace)
    ws_after_clear_y = dict(workspace)
    del ws_after_clear_y['y']
    assert 'y' in ws_after_clc and 'y' not in ws_after_clear_y
    assert len(ws_after_clear_y) == 3
    # Desktop panes named in the lesson, counted: 5 places.
    panes = ['Command Window', 'Workspace', 'Current Folder', 'Editor', 'Figure window']
    assert len(panes) == 5
    # Help spellings taught as labelled fragments: 3.
    help_fragments = ['help', 'doc', 'lookfor']
    assert len(help_fragments) == 3
    # Fresh-number quiz value: x = 7, y = x*3 should give 21.
    assert 7 * 3 == 21
    # The named snippet thread across 01-04, gathered by name -- no
    # cumulative project folder is claimed anywhere.
    snippets = ['tour typing', 'build_table script', 'double_row function',
                'analyse_table programme', 'curve_data plot']
    assert len(snippets) == 5


# ---------------------------------------------------------------- 02 m-files

def mfiles_model():
    # The build_table script, modelled: it builds the same 2x3 table.
    a = [[1, 2, 3], [4, 5, 6]]
    assert m_size(a) == (2, 3)
    # double_row function: one input, one output. The function's workspace
    # is its own: doubling a copy of the row leaves the caller's A intact.
    def double_row(r):
        return [2 * v for v in r]
    row = a[0][:]                       # MATLAB passes a copy-in effect here
    doubled = double_row(row)
    assert doubled == [2, 4, 6]
    assert a == [[1, 2, 3], [4, 5, 6]]  # caller's variable unchanged
    assert double_row([10, 20, 15]) == [20, 40, 30]
    # stats2 function: one input, two outputs [s, n], bracket shape.
    def stats2(v):
        return (sum(v), len(v))
    s, n = stats2([10, 20, 15])
    assert (s, n) == (45, 3)
    # Four function I/O shapes taught in the lesson, counted.
    shapes = ['no output, inputs only', 'one input, one output',
              'many inputs, one output', 'one input, many outputs']
    assert len(shapes) == 4
    # Comment forms taught: 2 (line % and block %{ %}).
    comment_forms = ['% line comment', '%{ %} block comment']
    assert len(comment_forms) == 2
    # File organisation rules stated as rules (booleans, not runs): the
    # function name in the file matches the file name, and the file lives
    # on the current folder path to be found by name.
    name_matches_file = True
    on_path = True
    assert name_matches_file and on_path
    # Fresh-number quiz value: triple([5 6]) should return [15 18].
    assert [3 * v for v in [5, 6]] == [15, 18]
    # A script runs in the caller's workspace modelling: script lines set
    # variables the caller still sees afterwards (workspace dict shared).
    script_ws = {}
    script_ws['A'] = [[1, 2, 3], [4, 5, 6]]
    script_ws['row'] = script_ws['A'][0]
    assert script_ws['row'] == [1, 2, 3] and 'A' in script_ws


# ------------------------------------------------------------- 03 programming

def programming_model():
    a = [[1, 2, 3], [4, 5, 6]]
    assert m_size(a) == (2, 3)
    # Indexing, 1-based: A(1,1) is the first element, never A(0,...).
    assert m_at(a, 1, 1) == 1 and m_at(a, 2, 3) == 6 and m_at(a, 1, 2) == 2
    # Column-major linear order and the end keyword.
    assert m_linear(a) == [1, 4, 2, 5, 3, 6]
    assert m_end(a) == 6
    assert m_linear(a)[2] == 2          # A(3) is column 2, row 1
    assert m_at(a, 2, 3) == 6           # A(2,end): end = 3rd column
    assert m_linear(a)[-2] == 3         # A(end-1)
    # Transpose: .' never touches imaginary parts; ' conjugates them.
    assert m_transpose(a) == [[1, 4], [2, 5], [3, 6]]
    assert m_size(m_transpose(a)) == (3, 2)
    z = [[1 + 2j, 3 - 1j]]
    assert m_transpose(z, conjugate=False) == [[1 + 2j], [3 - 1j]]
    assert m_transpose(z, conjugate=True) == [[1 - 2j], [3 + 1j]]
    # Operators: matrix * versus element-wise .*, .^, and scalar expansion.
    b = [[10, 20, 30], [40, 50, 60]]
    assert m_elem(a, b, lambda u, v: u + v) == [[11, 22, 33], [44, 55, 66]]
    assert m_elem(a, [[2]], lambda u, v: u * v) == [[2, 4, 6], [8, 10, 12]]
    assert m_elem(a, [[2]], lambda u, v: u ** v) == [[1, 4, 9], [16, 25, 36]]
    c = [[1, 0], [0, 1], [1, 1]]
    assert m_matmul(a, c) == [[4, 5], [10, 11]]
    # Same-size honesty: a 2 wide row against the 2x3 table is an error.
    try:
        m_elem(a, [[1, 2]], lambda u, v: u * v)
        mismatch_raised = False
    except ValueError:
        mismatch_raised = True
    assert mismatch_raised
    # Colon ranges: unit step, counted step, falling step, empty case.
    assert m_colon(1, 1, 5) == [1, 2, 3, 4, 5]
    assert m_colon(1, 2, 9) == [1, 3, 5, 7, 9]
    assert m_colon(5, -1, 1) == [5, 4, 3, 2, 1]
    assert m_colon(1, 2, 0) == [] and len(m_colon(1, 2, 0)) == 0
    assert m_colon(0, 0.5, 2) == [0, 0.5, 1.0, 1.5, 2.0]
    # Logical indexing: positives keep their stored order.
    v = [-4, 10, 0, 25, 10]
    assert m_logical(v, lambda t: t > 0) == [10, 25, 10]
    assert m_logical(v, lambda t: t >= 10) == [10, 25, 10]
    assert sum(1 for t in v if t > 0) == 3
    # for loop trace: sum v one element at a time.
    total = 0
    for t in v:
        total = total + t
    assert total == 41
    # while loop trace: halve 32 until not above 1: 5 halvings.
    n = 32
    steps = 0
    while n > 1:
        n = n / 2
        steps = steps + 1
    assert steps == 5 and n == 1.0
    # if bands: 73 passes, 40 needs a resit, under the lesson's stated rule.
    def band(score):
        if score >= 50:
            return 'pass'
        return 'resit'
    assert band(73) == 'pass' and band(40) == 'resit' and band(50) == 'pass'
    # Fresh-number quiz values, asserted so the quiz cannot disagree:
    # B(2,1)=1, B(end)=2 column-major, 2:2:10 has 5 entries, w(w>=8)=[8 8].
    bq = [[2, 0, 1], [1, 3, 2]]
    assert m_at(bq, 2, 1) == 1 and m_end(bq) == 2
    assert m_colon(2, 2, 10) == [2, 4, 6, 8, 10] and len(m_colon(2, 2, 10)) == 5
    assert m_logical([3, -1, 8, 8, 0], lambda t: t >= 8) == [8, 8]


# ------------------------------------------------------------- 04 visualisation

def visualisation_model():
    # Curve data computed by the colon and element-wise rules of lesson 03.
    x = m_colon(0, 1, 5)
    y = [t ** 2 for t in x]             # y = x.^2
    assert x == [0, 1, 2, 3, 4, 5] and len(x) == 6
    assert y == [0, 1, 4, 9, 16, 25]
    y2 = [2 * t + 1 for t in x]         # second line for the hold shape
    assert y2 == [1, 3, 5, 7, 9, 11]
    # Data-table points (uneven x) are stored in two matching rows.
    tx = [0, 1, 3, 6]
    ty = [2, 3, 7, 7]
    assert len(tx) == len(ty) == 4
    # Surface data for the surf/contour fragments: Z(r,c) = X + Y on a
    # 3 by 3 grid over 0,1,2 in both directions (rows are the Y values).
    xs = [0, 1, 2]
    ys = [0, 1, 2]
    zsurf = [[xv + yv for xv in xs] for yv in ys]
    assert zsurf == [[0, 1, 2], [1, 2, 3], [2, 3, 4]]
    assert m_size(zsurf) == (3, 3) and zsurf[2][2] == 4 and zsurf[0][0] == 0
    # subplot(2,2,k) panel count and hold line count, as stated rules.
    panels = [1, 2, 3, 4]
    assert len(panels) == 4
    held_lines = [y, y2]
    assert len(held_lines) == 2
    # Fresh-number quiz values: 0:1:4 squared ends at 16; 3x+2 at x=4 is 14.
    assert [t ** 2 for t in m_colon(0, 1, 4)][-1] == 16
    assert 3 * 4 + 2 == 14


def all_models():
    environment_model()
    mfiles_model()
    programming_model()
    visualisation_model()


# ---------------------------------------------------------------- pictures

def desktop_map():
    environment_model()
    graph('desktop', 'The MATLAB desktop map as a labelled modelled schematic: the Command Window '
                      'types one line at a time with a double-greater prompt and a trailing semicolon '
                      'suppressing the echo, the Workspace lists every variable by name and size, the '
                      'Current Folder holds saved m files the path can find, the Editor edits those '
                      'files, and plot commands open a Figure window, with help doc and lookfor '
                      'spellings as fragments',
          '''
      desk [label="MATLAB desktop, 5 panes named\\nwhere work happens"];
      cw [label="Command Window\\ntype a line, >> prompt, semicolon suppresses echo", fillcolor="#d1fae5"];
      ws [label="Workspace\\nx is 5, y is 10, A is 2 by 3, ans is 21", fillcolor="#d1fae5"];
      cf [label="Current Folder\\nsaved m files live here and are found by name"];
      ed [label="Editor\\nbuild_table script and double_row function files"];
      fig [label="Figure window\\nplot commands open it"];
      desk -> cw; desk -> ws; desk -> cf; cf -> ed; cw -> fig;''', rankdir='TB')


def script_function_flow():
    mfiles_model()
    graph('script-function', 'Script and function call flow as labelled modelled shapes: a script '
                              'runs in the caller Workspace and leaves its variables there, a function '
                              'takes copied inputs into its own workspace and returns bracketed outputs '
                              'such as the doubled row 2 4 6 or the pair sum 45 and count 3, so the '
                              'caller table stays 1 2 3 / 4 5 6 untouched',
          '''
      script [label="build_table script\\nruns in your Workspace, leaves A behind", fillcolor="#dbeafe"];
      infile [label="input row copied in\\n1 2 3"];
      func [label="double_row function\\nown workspace, computes 2 times the row"];
      out [label="returned row\\n2 4 6, caller A unchanged", fillcolor="#d1fae5"];
      pair [label="stats2 returns a pair\\nsum 45 and count 3 in brackets"];
      script -> infile -> func -> out; func -> pair;''', rankdir='LR')


def indexing_picture():
    programming_model()
    a = [[1, 2, 3], [4, 5, 6]]
    svg = Svg(560, 330, 'Matrix indexing on the 2 by 3 table 1 2 3 and 4 5 6: '
                        'two-part indices are 1-based so A of row 2 column 3 is 6, '
                        'single linear indices run down the columns first so the '
                        'third linear entry is 2 and end is 6, and end minus 1 is 3')
    x0, y0, cw, ch, gap = 120, 70, 110, 78, 14
    svg.text(280, 38, 'A = [1 2 3; 4 5 6]   (modelled, 1-based)', size=17, weight='bold')
    for r in range(2):
        for c in range(3):
            x = x0 + c * (cw + gap)
            y = y0 + r * (ch + gap)
            fill = '#ffffff'
            if r == 1 and c == 2:
                fill = OK
            elif r == 0 and c == 1:
                fill = AMBER
            svg.rect(x, y, cw, ch, fill, stroke=INK, width=2)
            svg.text(x + cw / 2, y + 34, str(a[r][c]), size=24, weight='bold')
            svg.text(x + cw / 2, y + 62, f'A({r + 1},{c + 1})', size=14)
    svg.text(280, y0 + 2 * ch + 46, 'linear order down the columns: 1, 4, 2, 5, 3, 6', size=15)
    svg.text(280, y0 + 2 * ch + 74, 'A(end) = 6   A(end-1) = 3   A(3) = 2 (the amber cell)', size=15)
    svg.text(280, y0 + 2 * ch + 102, 'green cell: A(2,end) = 6', size=15)
    svg.save('mt-indexing.svg', OUT)


def curve_picture():
    visualisation_model()
    x = m_colon(0, 1, 5)
    y = [t ** 2 for t in x]
    y2 = [2 * t + 1 for t in x]
    svg = Svg(560, 380, 'Labelled modelled plot of computed data, not a MATLAB figure: '
                        'the curve y equals x squared for x from 0 to 5 passes through '
                        '0 0, 1 1, 2 4, 3 9, 4 16 and 5 25, with a second straight modelled '
                        'line 2x plus 1 held on the same axes')
    x0, y0, x1, y1 = 70, 40, 500, 300
    for gy in range(6):
        yy = y1 - gy * (y1 - y0) / 5
        svg.line(x0, yy, x1, yy, color='#e5e7eb', width=1)
        svg.text(x0 - 12, yy + 4, str(gy * 5), size=12, anchor='end')
    for gx in range(6):
        xx = x0 + gx * (x1 - x0) / 5
        svg.line(xx, y0, xx, y1, color='#e5e7eb', width=1)
        svg.text(xx, y1 + 20, str(gx), size=12)
    svg.line(x0, y0, x0, y1)
    svg.line(x0, y1, x1, y1)

    def px(t):
        return x0 + t * (x1 - x0) / 5

    def py(w):
        return y1 - w * (y1 - y0) / 25

    d = 'M ' + ' L '.join(f'{px(t):.1f} {py(w):.1f}' for t, w in zip(x, y))
    svg.path(d, '#dc2626', width=3)
    for t, w in zip(x, y):
        svg.circle(px(t), py(w), 4.5, '#dc2626')
    d2 = 'M ' + ' L '.join(f'{px(t):.1f} {py(w):.1f}' for t, w in zip(x, y2))
    svg.path(d2, '#2563eb', width=2, dash='7 5')
    svg.text((x0 + x1) / 2, y1 + 52, 'x  (0 to 5)', size=14)
    svg.text(24, (y0 + y1) / 2, 'y', size=14)
    svg.text(392, 78, 'y = x.^2  (modelled)', size=14, weight='bold')
    svg.text(392, 100, 'hold line: 2x+1 (modelled)', size=13)
    svg.save('mt-curve.svg', OUT)


if __name__ == '__main__':
    all_models()
    desktop_map()
    script_function_flow()
    indexing_picture()
    curve_picture()
    print('mt desktop panes 5 help fragments 3 tour x 5 y 10 A 2x3 ans 21 echoes T T F T; '
          'mfiles shapes 4 doubled 2 4 6 stats2 45 and 3 comment forms 2 caller A unchanged; '
          'programming A(1,1) 1 A(2,3) 6 linear 1 4 2 5 3 6 end 6 A(3) 2 end-1 3 '
          'transpose 3x2 z conj 1-2i 3+1i adds 11 22 33 matmul 4 5 / 10 11 '
          'colon 1:5 len 5 1:2:9 len 5 5:-1:1 empty len 0 logical 10 25 10 '
          'for sum 41 while halvings 5 band 73 pass; '
          'visualisation x 0..5 y 0 1 4 9 16 25 hold line 1 3 5 7 9 11 '
          'surface 3x3 corner 4 panels 4 held lines 2; models passed, numpy absent, pure python')


# ------------------------------------------------- batch 2 append (05-07)
# Append-only block added 2026-12-16 for lessons 05-07. Batch-1 functions,
# pictures and the first __main__ block above are unchanged. This block
# models, in pure Python only (no numpy, no sympy on this machine): the
# convolution/filter arithmetic behind the Signal Processing shapes, the
# rational transfer evaluations behind the Control shapes, a tiny image
# threshold, a text CSV write/parse round trip with exact Fraction
# decimals, and small polynomial expand/diff/int/solve traces with exact
# rational coefficients. MATLAB semantics are encoded explicitly where
# they matter (1-based sizes kept in lessons; column-major order already
# in the helpers above). Toolbox, external-programme and symbolic-toolbox
# spellings are labelled fragments: the asserted numbers are computed in
# Python, never observed MATLAB output. Symbolic results here used
# fractions.Fraction coefficient lists, so they are exact rational
# arithmetic computed in Python, not MATLAB output.

from fractions import Fraction  # noqa: E402


def _conv_full(s, h):
    """Full convolution, output k (0-based) sums s[i]*h[k-i] over in-range i."""
    out = []
    for k in range(len(s) + len(h) - 1):
        total = Fraction(0)
        for i in range(len(s)):
            j = k - i
            if 0 <= j < len(h):
                total = total + Fraction(s[i]) * Fraction(h[j])
        out.append(total)
    return out


def _poly_mul(a, b):
    """Multiply polynomials stored low-to-high as Fraction-friendly lists."""
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, av in enumerate(a):
        for j, bv in enumerate(b):
            out[i + j] = out[i + j] + Fraction(av) * Fraction(bv)
    return out


def _poly_diff(p):
    return [Fraction(i) * Fraction(p[i]) for i in range(1, len(p))]


def _poly_int(p):
    """Indefinite integral with constant term 0, stored low-to-high."""
    return [Fraction(0)] + [Fraction(p[i]) / Fraction(i + 1) for i in range(len(p))]


def _poly_eval(p, x):
    x = Fraction(x)
    total = Fraction(0)
    power = Fraction(1)
    for coeff in p:
        total = total + Fraction(coeff) * power
        power = power * x
    return total


def _csv_write_rows(rows):
    return ''.join(','.join(str(v) for v in row) + '\n' for row in rows)


def _csv_parse_ints(text):
    return [[int(part) for part in line.split(',')] for line in text.strip().splitlines()]


def toolbox_model():
    # Signal shape: full convolution traced term by term in the lesson.
    y = _conv_full([1, 2, 3, 4], [1, 2, 1])
    assert y == [Fraction(v) for v in [1, 4, 8, 12, 11, 4]]
    assert len(y) == 4 + 3 - 1 == 6
    assert sum(y) == Fraction(40)  # sum(s)=10 times sum(h)=4
    assert sum([1, 2, 3, 4]) * sum([1, 2, 1]) == 40
    # Averaging kernel [1/2, 1/2] over [2, 4, 6], exact fractions.
    y2 = _conv_full([2, 4, 6], [Fraction(1, 2), Fraction(1, 2)])
    assert y2 == [Fraction(v) for v in [1, 3, 5, 3]]
    # Difference kernel [1, -1] over [3, 5, 4, 9]: successive gaps.
    y3 = _conv_full([3, 5, 4, 9], [1, -1])
    assert y3 == [Fraction(v) for v in [3, 2, -1, 5, -9]]
    # Control shape: rational evaluations, exact fractions.
    # G1(s) = 1/(s+2): G1(0)=1/2, G1(1)=1/3, pole at s=-2.
    assert Fraction(1, 0 + 2) == Fraction(1, 2)
    assert Fraction(1, 1 + 2) == Fraction(1, 3)
    # G2(s) = (s+1)/((s+2)(s+3)); denominator expands to s^2+5s+6.
    denom = _poly_mul([2, 1], [3, 1])
    assert denom == [Fraction(v) for v in [6, 5, 1]]
    g2_at0 = Fraction(0 + 1) / _poly_eval(denom, 0)
    g2_at1 = Fraction(1 + 1) / _poly_eval(denom, 1)
    assert g2_at0 == Fraction(1, 6) and g2_at1 == Fraction(1, 6)
    # Poles are the denominator roots: -2 and -3 both evaluate to 0.
    assert _poly_eval(denom, -2) == 0 and _poly_eval(denom, -3) == 0
    # Image shape: threshold a 2 by 2 grey grid at 128 (strictly above).
    img = [[0, 120], [200, 255]]
    bright = [[v > 128 for v in row] for row in img]
    assert bright == [[False, False], [True, True]]
    assert sum(1 for row in bright for v in row if v) == 2
    # Fresh-number quiz values: conv([1,3],[2,1])=[2,7,3]; 1/(s+4) at 0 is 1/4.
    assert _conv_full([1, 3], [2, 1]) == [Fraction(v) for v in [2, 7, 3]]
    assert Fraction(1, 4) == Fraction(1, 4)
    assert [[v > 128 for v in [10, 250]]] == [[False, True]]
    # The four toolbox families named in lesson 05, counted.
    families = ['Control System', 'Signal Processing', 'Image Processing',
                'Symbolic Math (adjacent, lesson 07)']
    assert len(families) == 4
    # Spellings taught only as labelled fragments (no MATLAB to run them).
    fragments = ['conv', 'filter', 'tf', 'imread', 'imshow']
    assert len(fragments) == 5


def external_model():
    # Text interchange round trip: the thread table A written and parsed back.
    a = [[1, 2, 3], [4, 5, 6]]
    text = _csv_write_rows(a)
    assert text == '1,2,3\n4,5,6\n'
    assert _csv_parse_ints(text) == a
    assert m_size(a) == (2, 3)
    # The analyse_table readings row survives the same round trip, total 41.
    v = [-4, 10, 0, 25, 10]
    vtext = _csv_write_rows([v])
    assert vtext == '-4,10,0,25,10\n'
    assert _csv_parse_ints(vtext)[0] == v
    assert sum(_csv_parse_ints(vtext)[0]) == 41
    # Exact decimals: 1/2 and 5/4 written as 0.5 and 1.25 parse back exactly.
    dec = [Fraction(1, 2), Fraction(5, 4)]
    dtext = ','.join(('0.5', '1.25'))
    parsed_dec = [Fraction(part) for part in dtext.split(',')]
    assert parsed_dec == dec
    # Rounding loss: 1/3 written to two decimal places becomes 33/100.
    third = Fraction(1, 3)
    rounded_text = f'{float(third):.2f}'
    assert rounded_text == '0.33'
    rounded = Fraction(rounded_text)
    assert rounded == Fraction(33, 100)
    assert third - rounded == Fraction(1, 300)
    # Fresh-number quiz values: [[7,8],[9,10]] round trip; 2/3 to 2dp is 0.67.
    b = [[7, 8], [9, 10]]
    assert _csv_parse_ints(_csv_write_rows(b)) == b
    assert f'{2 / 3:.2f}' == '0.67'
    assert Fraction(2, 3) - Fraction('0.67') == Fraction(-1, 300)
    # Five interchange shapes named in lesson 06, counted.
    shapes = ['text file interchange', 'binary mat-file shape',
              'process call', 'Python engine call', 'COM automation call']
    assert len(shapes) == 5
    fragments = ['writematrix', 'readmatrix', 'save', 'load', 'system',
                 'pyrun', 'actxserver']
    assert len(fragments) == 7


def symbolic_model():
    # Example 1: (x+1)(x+2) expands to [2,3,1]; diff and int traced exactly.
    p1 = _poly_mul([1, 1], [2, 1])
    assert p1 == [Fraction(v) for v in [2, 3, 1]]
    assert _poly_diff(p1) == [Fraction(v) for v in [3, 2]]
    int1 = _poly_int(p1)
    assert int1 == [Fraction(0), Fraction(2), Fraction(3, 2), Fraction(1, 3)]
    assert _poly_diff(int1) == p1  # differentiating the integral returns p1
    assert _poly_eval(p1, 2) == 12      # numeric substitution, modelled
    assert _poly_eval(p1, -1) == 0 and _poly_eval(p1, -2) == 0  # roots
    assert _poly_eval(p1, 10) == 132
    # Example 2: (x-1)(x+4) expands to [-4,3,1]; roots 1 and -4.
    p2 = _poly_mul([-1, 1], [4, 1])
    assert p2 == [Fraction(v) for v in [-4, 3, 1]]
    assert _poly_diff(p2) == [Fraction(v) for v in [3, 2]]
    assert _poly_eval(p2, 1) == 0 and _poly_eval(p2, -4) == 0
    assert _poly_eval(p2, 0) == -4
    # Example 3: (2x+1)(x+3) expands to [3,7,2]; roots -1/2 and -3.
    p3 = _poly_mul([1, 2], [3, 1])
    assert p3 == [Fraction(v) for v in [3, 7, 2]]
    assert _poly_diff(p3) == [Fraction(v) for v in [7, 4]]
    assert _poly_eval(p3, Fraction(-1, 2)) == 0
    assert _poly_eval(p3, -3) == 0
    # Example 4: (x+1)^2 expands to [1,2,1]; double root -1.
    p4 = _poly_mul([1, 1], [1, 1])
    assert p4 == [Fraction(v) for v in [1, 2, 1]]
    assert _poly_diff(p4) == [Fraction(v) for v in [2, 2]]
    assert _poly_eval(p4, -1) == 0
    # Fresh-number quiz values: (x+3)(x+5)=[15,8,1], roots -3 and -5.
    q = _poly_mul([3, 1], [5, 1])
    assert q == [Fraction(v) for v in [15, 8, 1]]
    assert _poly_diff(q) == [Fraction(v) for v in [8, 2]]
    assert _poly_eval(q, -3) == 0 and _poly_eval(q, -5) == 0
    assert _poly_eval(q, 0) == 15
    # Squaring shape for the lesson table: x^2 at x=3 is 9, modelled.
    assert _poly_eval([0, 0, 1], 3) == 9


def toolbox_map_picture():
    toolbox_model()
    graph('toolbox-map', 'Toolbox capability map as a labelled modelled schematic: '
                         'core MATLAB supplies matrices and plots, the Signal Processing '
                         'shape models convolution of 1 2 3 4 with 1 2 1 giving '
                         '1 4 8 12 11 4, the Control shape models a pole at minus 2 '
                         'with value one half at zero, the Image shape models a '
                         'threshold leaving two bright cells, and the Symbolic Math '
                         'shape is adjacent and taught in lesson 07, with toolbox '
                         'command spellings as labelled fragments and every number '
                         'computed in Python not captured from MATLAB',
          '''
      core [label="core MATLAB\\nmatrices, files and plots from lessons 01-04", fillcolor="#d1fae5"];
      sig [label="Signal Processing shape\\nconv modelled: 1 4 8 12 11 4"];
      ctl [label="Control shape\\npole at -2, value at 0 is 1/2"];
      img [label="Image shape\\nthreshold modelled: 2 bright cells"];
      sym [label="Symbolic Math shape\\nadjacent, taught in lesson 07"];
      core -> sig; core -> ctl; core -> img; core -> sym;''', rankdir='LR')


def external_flow_picture():
    external_model()
    graph('external-flow', 'External data interchange flow as a labelled modelled schematic: '
                           'MATLAB writes the table 1 2 3 and 4 5 6 as comma separated text '
                           '1 comma 2 comma 3 then a new line, another program reads that '
                           'text back and the parsed table equals the original, exact '
                           'decimals 0.5 and 1.25 round trip exactly while one third '
                           'rounded to two places loses one three hundredth, with '
                           'process Python engine and COM spellings as labelled fragments '
                           'and the round trip computed in Python not run in MATLAB',
          '''
      mat [label="MATLAB table\\n1 2 3 / 4 5 6, 2 by 3", fillcolor="#d1fae5"];
      csv [label="text file\\n1,2,3 then 4,5,6"];
      other [label="other program reads text\\nparsed table equals original", fillcolor="#d1fae5"];
      loss [label="rounding warning\\n1/3 to 0.33 loses 1/300"];
      frag [label="fragments only\\nsystem, pyrun, actxserver spellings"];
      mat -> csv -> other; csv -> loss; mat -> frag;''', rankdir='LR')


def symbolic_trace_picture():
    symbolic_model()
    graph('symbolic-trace', 'Symbolic expand differentiate and solve trace as a labelled modelled '
                            'diagram computed in Python not MATLAB output: the product x plus 1 '
                            'times x plus 2 expands to x squared plus 3x plus 2, differentiating '
                            'gives 2x plus 3, integrating term by term gives a cubic with '
                            'coefficients one third and three halves, and solving gives roots '
                            'minus 1 and minus 2 verified by substitution, with syms expand diff '
                            'int and solve spellings as labelled fragments',
          '''
      fac [label="factored form\\n(x+1)(x+2)"];
      expd [label="expand modelled\\nx^2+3x+2", fillcolor="#d1fae5"];
      dif [label="diff modelled\\n2x+3"];
      sol [label="solve modelled\\nroots -1 and -2", fillcolor="#d1fae5"];
      fac -> expd; expd -> dif; expd -> sol;''', rankdir='LR')


if __name__ == '__main__':
    toolbox_model()
    external_model()
    symbolic_model()
    toolbox_map_picture()
    external_flow_picture()
    symbolic_trace_picture()
    print('batch2 toolbox conv 1 4 8 12 11 4 sum 40 avg 1 3 5 3 diff 3 2 -1 5 -9 '
          'G1 1/2 and 1/3 denom 6 5 1 G2 1/6 bright 2 families 4; '
          'external csv 1,2,3 / 4,5,6 roundtrip equal readings sum 41 '
          'decimals exact loss 1/300 shapes 5; '
          'symbolic p1 2 3 1 diff 3 2 int 0 2 3/2 1/3 roots -1 -2 eval2 12 '
          'p2 -4 3 1 roots 1 -4 p3 3 7 2 roots -1/2 -3 p4 1 2 1 root -1; '
          'models passed, pure python Fractions')


# ------------------------------------------------- beast append (08-10, interviews)
# Append-only block added 2026-12-16 for the beast phase: capstone lessons
# 08-10 (logwatch-mt) and the interview bank. Batch-1 and batch-2 functions
# above are unchanged, and this block re-asserts the carried shapes it reuses
# so every number in the beast lessons traces to an assert here. Pure Python
# only (no MATLAB, no Octave, no numpy, no sympy on this machine): log lines
# are split by hand, aggregates are dict walks, interchange is exact
# Fraction text, and the fit solves its normal equations in Fractions.
# Every MATLAB/token spelling in the lessons is a labelled fragment; the
# asserted values are computed in Python, never observed MATLAB output.

def _parse_log_line(line):
    """Modelled logwatch-mt parse: host method path status bytes, or None."""
    parts = line.split()
    if len(parts) != 5:
        return None
    try:
        status = int(parts[3])
        nbytes = int(parts[4])
    except ValueError:
        return None
    return (parts[0], parts[1], parts[2], status, nbytes)


LOG_LINES = [
    'alpha GET /menu 200 120',
    'alpha GET /beans 200 80',
    'beta POST /orders 201 40',
    'beta GET /missing 404 30',
    'alpha GET /menu 200 120',
    'gamma GET /salad 304 0',
    'beta GET /menu 500 10',
    'garbage line without fields',
]

RANKED_PATHS = [('/menu', 3, 250), ('/beans', 1, 80), ('/orders', 1, 40),
                ('/missing', 1, 30), ('/salad', 1, 0)]
RANKED_MATRIX = [[3, 250], [1, 80], [1, 40], [1, 30], [1, 0]]


def beast_logwatch_model():
    assert len(LOG_LINES) == 8
    parsed = [_parse_log_line(line) for line in LOG_LINES]
    assert parsed[7] is None                      # garbled line refused
    valid = [p for p in parsed if p is not None]
    assert len(valid) == 7 and len(LOG_LINES) - len(valid) == 1
    assert valid[0] == ('alpha', 'GET', '/menu', 200, 120)
    assert valid[6] == ('beta', 'GET', '/menu', 500, 10)
    # One-pass aggregate: running byte totals, entry by entry.
    running = []
    total = 0
    for _host, _method, _path, _status, nbytes in valid:
        total = total + nbytes
        running.append(total)
    assert running == [120, 200, 240, 270, 390, 390, 400]
    assert total == 400
    # By path, by host, by status band (hundreds digit via // 100).
    by_path = {}
    by_host = {}
    by_band = {}
    for host, _method, path, status, nbytes in valid:
        c, b = by_path.get(path, (0, 0))
        by_path[path] = (c + 1, b + nbytes)
        c, b = by_host.get(host, (0, 0))
        by_host[host] = (c + 1, b + nbytes)
        band = (status // 100) * 100
        c, b = by_band.get(band, (0, 0))
        by_band[band] = (c + 1, b + nbytes)
    assert by_path == {'/menu': (3, 250), '/beans': (1, 80),
                       '/orders': (1, 40), '/missing': (1, 30),
                       '/salad': (1, 0)}
    assert by_host == {'alpha': (3, 320), 'beta': (3, 80), 'gamma': (1, 0)}
    assert by_band == {200: (4, 360), 300: (1, 0), 400: (1, 30), 500: (1, 10)}
    ranked = sorted(by_path.items(), key=lambda kv: kv[1][1], reverse=True)
    assert [(p, c, b) for p, (c, b) in ranked] == RANKED_PATHS
    # Ranked table as a matrix: rows are paths, columns are [count, bytes].
    assert m_size(RANKED_MATRIX) == (5, 2)
    assert m_linear(RANKED_MATRIX) == [3, 1, 1, 1, 1, 250, 80, 40, 30, 0]
    assert m_at(RANKED_MATRIX, 1, 2) == 250 and m_at(RANKED_MATRIX, 3, 1) == 1
    assert m_end(RANKED_MATRIX) == 0                # last column-major entry
    assert m_linear(RANKED_MATRIX)[-2] == 30        # end-1 in linear order
    assert sum(row[0] for row in RANKED_MATRIX) == 7
    assert sum(row[1] for row in RANKED_MATRIX) == 400
    # Bytes per valid line, and logical selections over it.
    per_line = [p[4] for p in valid]
    assert per_line == [120, 80, 40, 30, 120, 0, 10] and len(per_line) == 7
    assert m_logical(per_line, lambda t: t > 0) == [120, 80, 40, 30, 120, 10]
    assert sum(1 for t in per_line if t > 0) == 6
    assert m_logical(per_line, lambda t: t >= 100) == [120, 120]
    assert sum(1 for t in per_line if t >= 100) == 2
    # Exact shares of the 400 bytes, per ranked path.
    shares = [Fraction(b, 400) for _p, _c, b in RANKED_PATHS]
    assert shares == [Fraction(5, 8), Fraction(1, 5), Fraction(1, 10),
                      Fraction(3, 40), Fraction(0)]
    assert sum(shares) == Fraction(1)
    # Capstone-08 worked-problem hypothetical: one fresh valid line, 60 bytes.
    assert len(valid) + 1 == 8 and total + 60 == 460
    assert 250 > 60  # menu stays first against the fresh path


def beast_capstone_interchange_model():
    # The ranked integer table round-trips as text, entry for entry.
    text = _csv_write_rows(RANKED_MATRIX)
    assert text == '3,250\n1,80\n1,40\n1,30\n1,0\n'
    assert _csv_parse_ints(text) == RANKED_MATRIX
    # Paths plus counts plus bytes round-trip as strings, commas splitting.
    rows = [[p, str(c), str(b)] for p, c, b in RANKED_PATHS]
    ptext = _csv_write_rows(rows)
    assert ptext == ('/menu,3,250\n/beans,1,80\n/orders,1,40\n'
                     '/missing,1,30\n/salad,1,0\n')
    assert [line.split(',') for line in ptext.strip().splitlines()] == rows
    # Shares written exactly (terminating decimals) parse back exactly.
    share_texts = ['0.625', '0.2', '0.1', '0.075', '0']
    assert [Fraction(t) for t in share_texts] == [
        Fraction(5, 8), Fraction(1, 5), Fraction(1, 10),
        Fraction(3, 40), Fraction(0)]
    # Carried rounding losses, plus fresh exact and rounded cases.
    assert Fraction(1, 3) - Fraction('0.33') == Fraction(1, 300)
    assert Fraction(2, 3) - Fraction('0.67') == Fraction(-1, 300)
    assert Fraction(1, 8) - Fraction('0.125') == 0
    assert Fraction(1, 6) - Fraction('0.17') == Fraction(-1, 300)
    assert Fraction(3, 7) - Fraction('0.43') == Fraction(-1, 700)
    assert Fraction(5, 4) - Fraction('1.25') == 0


def beast_capstone_fit_model():
    # Spec-supplied fit points (exercise data, not a recount of the fixture).
    xs = [0, 1, 2, 3]
    ys = [3, 5, 6, 9]
    n = len(xs)
    sx = sum(xs)
    sy = sum(ys)
    sxx = sum(x * x for x in xs)
    sxy = sum(x * y for x, y in zip(xs, ys))
    assert (n, sx, sy, sxx, sxy) == (4, 6, 23, 14, 44)
    det = n * sxx - sx * sx
    assert det == 20
    a = Fraction(n * sxy - sx * sy, det)
    b = (Fraction(sy) - a * sx) / n
    assert a == Fraction(19, 10) and b == Fraction(29, 10)
    # Both normal equations hold with these coefficients, checked exactly.
    assert a * sx + b * n == sy
    assert a * sxx + b * sx == sxy
    preds = [a * x + b for x in xs]
    assert preds == [Fraction(29, 10), Fraction(24, 5),
                     Fraction(67, 10), Fraction(43, 5)]
    residuals = [Fraction(y) - p for y, p in zip(ys, preds)]
    assert residuals == [Fraction(1, 10), Fraction(1, 5),
                         Fraction(-7, 10), Fraction(2, 5)]
    assert sum(residuals) == 0
    assert a * 4 + b == Fraction(21, 2)             # prediction at x = 4
    # The fitted line as a polynomial [constant, slope], evaluated exactly.
    assert _poly_eval([b, a], 0) == Fraction(29, 10)
    assert _poly_eval([b, a], 2) == Fraction(67, 10)


def beast_interview_environment_model():
    # Fresh tour: a = 6, b = a*4, M suppressed, bare 5*6 into ans (= 30).
    echo = []
    ws = {}

    def type_line(value, suppress=False, name=None):
        ws[name if name is not None else 'ans'] = value
        echo.append(not suppress)
        return value

    a = type_line(6, name='a')
    b = type_line(a * 4, name='b')
    m = type_line([[2, 5, 1], [9, 3, 4]], suppress=True, name='M')
    ans_val = type_line(5 * 6)
    assert echo == [True, True, False, True]
    assert (a, b, ans_val) == (6, 24, 30)
    assert ws == {'a': 6, 'b': 24, 'M': [[2, 5, 1], [9, 3, 4]], 'ans': 30}
    assert m_size(m) == (2, 3)
    # ans is overwritten by the next bare expression: 2*9 = 18.
    assert type_line(2 * 9) == 18 and ws['ans'] == 18
    # clc leaves the workspace; clear b removes one name (4 vars -> 3).
    ws_after_clc = dict(ws)
    assert len(ws_after_clc) == 4
    del ws_after_clc['b']
    assert len(ws_after_clc) == 3 and 'b' not in ws_after_clc
    # Script shares the caller desk; a function seals its own copy.
    shared = {}
    shared['scratch'] = 77                          # script line, modelled
    assert shared['scratch'] == 77
    caller_row = [4, 7, 1]
    doubled = [2 * v for v in caller_row]           # double_row shape
    assert doubled == [8, 14, 2] and caller_row == [4, 7, 1]
    assert (sum(caller_row), len(caller_row)) == (12, 3)   # stats2 shape
    assert len(['Command Window', 'Workspace', 'Current Folder',
                'Editor', 'Figure window']) == 5
    assert len(['help', 'doc', 'lookfor']) == 3


def beast_interview_programming_model():
    d = [[7, 2, 9], [4, 11, 3]]
    assert m_size(d) == (2, 3)
    assert m_linear(d) == [7, 4, 2, 11, 9, 3]       # down each column first
    assert m_at(d, 1, 1) == 7 and m_at(d, 2, 3) == 3 and m_at(d, 1, 3) == 9
    assert m_linear(d)[2] == 2                       # D(3), top of column 2
    assert m_end(d) == 3 and m_linear(d)[-2] == 9    # D(end), D(end-1)
    assert m_linear(d)[-3] == 11                     # D(end-2)
    assert m_at(d, 2, 3) == 3 and m_at(d, 1, 3) == 9  # (2,end), (1,end)
    # Colon generation, including the empty shape.
    assert m_colon(3, 3, 15) == [3, 6, 9, 12, 15] and len(m_colon(3, 3, 15)) == 5
    assert m_colon(10, -2, 2) == [10, 8, 6, 4, 2] and len(m_colon(10, -2, 2)) == 5
    assert m_colon(1, 3, 10) == [1, 4, 7, 10] and len(m_colon(1, 3, 10)) == 4
    assert m_colon(2, 4, 1) == [] and len(m_colon(2, 4, 1)) == 0
    # Logical indexing over fresh readings.
    w = [-2, 6, 0, 12, 6]
    assert m_logical(w, lambda t: t > 0) == [6, 12, 6]
    assert m_logical(w, lambda t: t >= 6) == [6, 12, 6]
    assert m_logical(w, lambda t: t < 0) == [-2]
    assert sum(1 for t in w if t > 0) == 3
    # Matrix product, fresh numbers in the batch-1 2 by 2 shape.
    a = [[1, 2, 3], [4, 5, 6]]
    c = [[2, 1], [1, 0], [0, 3]]
    assert m_matmul(a, c) == [[4, 10], [13, 22]]
    assert m_elem(a, [[2]], lambda u, v: u * v) == [[2, 4, 6], [8, 10, 12]]
    assert m_elem(a, [[1, 2, 3], [2, 1, 2]], lambda u, v: u * v) == [[1, 4, 9], [8, 5, 12]]
    # Transpose against conjugate transpose, fresh complex row.
    z = [[2 + 3j, 5 - 4j]]
    assert m_transpose(z, conjugate=False) == [[2 + 3j], [5 - 4j]]
    assert m_transpose(z, conjugate=True) == [[2 - 3j], [5 + 4j]]
    # Control-flow traces, modelled: for-sum 22, six halvings of 48,
    # band rule pass at 50 or above (62 pass, 35 resit).
    total = 0
    for t in w:
        total = total + t
    assert total == 22
    nval = Fraction(48)
    steps = 0
    while nval > 1:
        nval = nval / 2
        steps = steps + 1
    assert steps == 6 and nval == Fraction(3, 4)
    assert (62 >= 50) is True and (35 >= 50) is False
    # Growing in a loop, counted only: lengths after each append.
    grown = []
    lengths = []
    for v in [10, 20, 30, 40]:
        grown.append(v)
        lengths.append(len(grown))
    assert lengths == [1, 2, 3, 4] and grown == [10, 20, 30, 40]
    assert len([0, 0, 0, 0]) == 4                    # preallocated shape, counted


def beast_interview_visual_model():
    # Plot data computed fresh: x 0..4 squared, held line 3x+1.
    x = m_colon(0, 1, 4)
    y = [t ** 2 for t in x]
    line = [3 * t + 1 for t in x]
    assert x == [0, 1, 2, 3, 4] and y == [0, 1, 4, 9, 16]
    assert line == [1, 4, 7, 10, 13]
    assert y[3] < line[3] and y[4] > line[4]         # crossing between 3 and 4
    assert len([1, 2, 3, 4]) == 4                    # subplot 2 by 2 panels
    # Toolbox shapes: batch-2 carried traces plus one fresh convolution.
    assert _conv_full([1, 2, 3, 4], [1, 2, 1]) == [Fraction(v) for v in [1, 4, 8, 12, 11, 4]]
    assert sum(_conv_full([1, 2, 3, 4], [1, 2, 1])) == Fraction(40)
    assert _conv_full([2, 5], [3, 1]) == [Fraction(v) for v in [6, 17, 5]]
    assert sum([2, 5]) * sum([3, 1]) == 28
    assert _conv_full([2, 4, 6], [Fraction(1, 2), Fraction(1, 2)]) == [Fraction(v) for v in [1, 3, 5, 3]]
    assert _conv_full([3, 5, 4, 9], [1, -1]) == [Fraction(v) for v in [3, 2, -1, 5, -9]]
    assert Fraction(1, 0 + 4) == Fraction(1, 4)      # 1/(s+4) at s = 0, pole -4
    assert [[v > 128 for v in [10, 250]]] == [[False, True]]
    # Interchange: carried 1/300 loss, fresh exact and rounded cases.
    assert Fraction(1, 3) - Fraction('0.33') == Fraction(1, 300)
    assert Fraction(1, 8) - Fraction('0.125') == 0
    assert Fraction(1, 6) - Fraction('0.17') == Fraction(-1, 300)
    # Symbolic fresh variants of the batch-2 polynomials, exact Fractions.
    pa = _poly_mul([2, 1], [4, 1])                   # (x+2)(x+4)
    assert pa == [Fraction(v) for v in [8, 6, 1]]
    assert _poly_diff(pa) == [Fraction(v) for v in [6, 2]]
    inta = _poly_int(pa)
    assert inta == [Fraction(0), Fraction(8), Fraction(3), Fraction(1, 3)]
    assert _poly_diff(inta) == pa
    assert _poly_eval(pa, -2) == 0 and _poly_eval(pa, -4) == 0
    assert _poly_eval(pa, 3) == 35 and _poly_eval(pa, 0) == 8
    pb = _poly_mul([-2, 1], [5, 1])                  # (x-2)(x+5)
    assert pb == [Fraction(v) for v in [-10, 3, 1]]
    assert _poly_diff(pb) == [Fraction(v) for v in [3, 2]]
    assert _poly_eval(pb, 2) == 0 and _poly_eval(pb, -5) == 0
    assert _poly_eval(pb, 1) == -6
    pc = _poly_mul([1, 3], [2, 1])                   # (3x+1)(x+2)
    assert pc == [Fraction(v) for v in [2, 7, 3]]
    assert _poly_diff(pc) == [Fraction(v) for v in [7, 6]]
    assert _poly_eval(pc, Fraction(-1, 3)) == 0 and _poly_eval(pc, -2) == 0
    assert _poly_eval(pc, 1) == 12 and _poly_eval(pc, 0) == 2


def capstone_pipeline_picture():
    beast_logwatch_model()
    graph('capstone-pipeline', 'Capstone pipeline as a labelled modelled schematic: eight log lines '
                               'enter a modelled parse giving seven valid entries and one refused '
                               'garbage line, a one pass aggregate totals 400 bytes over five ranked '
                               'paths with menu first at 250 bytes and three entries, hosts alpha 320 '
                               'beta 80 gamma 0, and the ranked table is a 5 by 2 matrix whose '
                               'bytes column sums to 400, with MATLAB string spellings as labelled '
                               'fragments and every number computed in Python not run in MATLAB',
          '''
      lines [label="8 log lines in\\nfixture, text only"];
      parse [label="modelled parse\\n7 valid, 1 refused as garbage"];
      agg [label="one pass aggregate\\ntotal 400 bytes, 5 paths"];
      rank [label="ranked table 5 by 2\\nmenu 3 entries 250 bytes first", fillcolor="#d1fae5"];
      next [label="next lessons\\nreport out, then fit and plot"];
      lines -> parse -> agg -> rank -> next;''', rankdir='LR')


def capstone_interchange_picture():
    beast_capstone_interchange_model()
    graph('capstone-interchange', 'Capstone interchange round trip as a labelled modelled schematic: '
                                  'the ranked 5 by 2 integer table writes as five comma separated '
                                  'lines 3 comma 250 then 1 comma 80 and so on, reading the text back '
                                  'rebuilds the same table entry for entry, terminating shares such '
                                  'as five eighths as 0.625 round trip exactly while one third written '
                                  'as 0.33 loses one three hundredth at the writing step, with '
                                  'writematrix and readmatrix spellings as labelled fragments and '
                                  'the round trip computed in Python not run in MATLAB',
          '''
      table [label="ranked table 5 by 2\\ncounts and bytes, integers", fillcolor="#d1fae5"];
      text [label="comma text\\n3,250 / 1,80 / 1,40 / 1,30 / 1,0"];
      back [label="read back equal\\nentry for entry, size included", fillcolor="#d1fae5"];
      warn [label="rounding warning\\n1/3 to 0.33 loses 1/300"];
      table -> text -> back; text -> warn;''', rankdir='LR')


def capstone_fit_picture():
    beast_capstone_fit_model()
    xs = [0, 1, 2, 3]
    ys = [3, 5, 6, 9]
    a = Fraction(19, 10)
    b = Fraction(29, 10)
    preds = [a * x + b for x in [0, 1, 2, 3, 4]]
    svg = Svg(560, 380, 'Labelled modelled symbolic fit plot computed in Python not a MATLAB figure: '
                        'four modelled points at x 0 1 2 3 with y 3 5 6 9, the least squares fit line '
                        'y equals nineteen tenths x plus twenty nine tenths passes through predicted '
                        'values two point nine and four point eight and six point seven and eight point '
                        'six, extending to ten point five at x equals 4, residuals sum to zero')
    x0, y0, x1, y1 = 70, 60, 500, 300
    for gy in range(11):
        yy = y1 - gy * (y1 - y0) / 10
        svg.line(x0, yy, x1, yy, color='#e5e7eb', width=1)
        svg.text(x0 - 26, yy + 4, str(gy), size=12, anchor='end')
    for gx in range(5):
        xx = x0 + gx * (x1 - x0) / 4
        svg.line(xx, y0, xx, y1, color='#e5e7eb', width=1)
        svg.text(xx, y1 + 20, str(gx), size=12)
    svg.line(x0, y0, x0, y1)
    svg.line(x0, y1, x1, y1)

    def px(t):
        return x0 + t * (x1 - x0) / 4

    def py(w):
        return y1 - float(w) * (y1 - y0) / 11

    d = 'M ' + ' L '.join(f'{px(t):.1f} {py(w):.1f}' for t, w in zip([0, 1, 2, 3, 4], preds))
    svg.path(d, '#2563eb', width=3)
    for t, w in zip(xs, ys):
        svg.circle(px(t), py(w), 5, '#dc2626')
    svg.circle(px(4), py(preds[4]), 5, '#2563eb')
    svg.text((x0 + x1) / 2, y1 + 52, 'x  (0 to 4; points at 0 to 3)', size=14)
    svg.text(24, (y0 + y1) / 2, 'y', size=14)
    svg.text(300, 42, 'fit: y = (19/10)x + 29/10  (modelled, not a MATLAB figure)', size=14, weight='bold')
    svg.text(300, y0 + 18, 'red: modelled points 3 5 6 9   blue: fitted line', size=13)
    svg.save('mt-capstone-fit.svg', OUT)


if __name__ == '__main__':
    beast_logwatch_model()
    beast_capstone_interchange_model()
    beast_capstone_fit_model()
    beast_interview_environment_model()
    beast_interview_programming_model()
    beast_interview_visual_model()
    capstone_pipeline_picture()
    capstone_interchange_picture()
    capstone_fit_picture()
    print('beast logwatch 8 lines 7 valid 1 refused total 400 running 120 200 240 270 390 390 400 '
          'ranked menu 3/250 beans 1/80 orders 1/40 missing 1/30 salad 1/0 hosts 320 80 0 '
          'bands 200:4/360 300:1/0 400:1/30 500:1/10 matrix 5x2 linear 3 1 1 1 1 250 80 40 30 0 '
          'shares 5/8 1/5 1/10 3/40 0; interchange text roundtrip equal share texts exact '
          'losses 1/300 -1/300 0 -1/300 -1/700; fit n4 sx6 sy23 sxx14 sxy44 det20 a19/10 b29/10 '
          'preds 29/10 24/5 67/10 43/5 resid sum 0 pred4 21/2; '
          'interview env a6 b24 M2x3 ans30 then 18 ws4 clear-b 3 doubled 8 14 2 stats 12 3; '
          'programming D linear 7 4 2 11 9 3 colon lens 5 5 4 0 logical 6 12 6 matmul 4 10 / 13 22 '
          'z conj 2-3i 5+4i forsum22 halvings6 grown 1 2 3 4; '
          'visual x0..4 y0 1 4 9 16 line1 4 7 10 13 convfresh 6 17 5 sums40 symbolic '
          'pa 8 6 1 roots -2 -4 eval3 35 pb -10 3 1 roots 2 -5 pc 2 7 3 roots -1/3 -2; '
          'models passed, pure python, labelled modelled not MATLAB')
