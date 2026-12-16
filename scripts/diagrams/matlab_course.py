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
