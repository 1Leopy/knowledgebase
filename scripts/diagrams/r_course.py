"""Draw the pictures for R lessons 01-04 (languages/12-r).

    python3 scripts/diagrams/r_course.py      # run from the vault root

Output: languages/12-r/images/r-*.svg. Where a lesson makes a claim that
can be calculated (vector recycling, data-frame subsetting, distribution
probabilities, seeded sampling traces, conditioning, convolutions, the
law-of-large-numbers run, least-squares coefficients and residuals),
the claim is worked out here by a tiny pure-Python model and asserted
before anything is drawn, so a picture cannot disagree with its lesson.

Authoring note (2026-12-16): no R and no Rscript exist on the authoring
machine (one bounded recheck: `which Rscript R` found nothing, and
/usr/lib/R and /opt/R* do not exist; nothing was installed or downloaded).
So this script models R semantics explicitly in pure Python stdlib:
1-based indices, recycling to the longer length (with the non-multiple
warning shape flagged, not recorded), exact distribution probabilities
via fractions/math.comb/math.factorial, normal probabilities via
math.erf, seeded sampling traces via random.Random(fixed_seed), and
least-squares coefficients by the closed form. The seeded traces are
Python's draws, NOT R's: R with a set.seed call uses its own RNG stream,
so these numbers teach the shape of sampling, never R's stream. Every R
programme in lessons 01-04 is labelled written-not-run ("should print"),
and every plot is drawn from computed data and labelled modelled, not an
R plot. The live run that closes the gap -- install a real R, record
`Rscript --version`, and run every programme in lessons 01-04 -- is
queued in each lesson's About section (LIVE-style, first real run first
among the risks).
"""
import math
import os
import random
import sys
from collections import Counter
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, Svg, save_dot  # noqa: F401  (FONT/INK style)

OUT = os.path.join('languages', '12-r', 'images')
OK = '#d1fae5'
AMBER = '#fef3c7'
MAIN = '#dbeafe'


# ------------------------------------------------------------- R helpers
# Vectors are Python lists. Indices in the lessons are 1-based, as in R;
# r_at converts. Recycling extends the shorter vector by repeating it,
# up to the longer length; lengths that are not exact multiples are the
# warning shape (flagged in the model, the warning text itself is a
# fragment, never recorded output).

def r_at(v, i):
    """R 1-based v[i]."""
    return v[i - 1]


def r_recycle(a, b):
    """Pairwise add with R recycling. Returns (result, warned): warned is
    True when the longer length is not an exact multiple of the shorter."""
    n = max(len(a), len(b))
    warned = (n % min(len(a), len(b))) != 0
    out = []
    for i in range(n):
        out.append(a[i % len(a)] + b[i % len(b)])
    return out, warned


def r_seq(start, stop, by=1):
    """R start:stop (by=1) and seq(start, stop, by=by): inclusive while
    not past stop in the step's direction."""
    out = []
    v = start
    if by > 0:
        while v <= stop:
            out.append(v)
            v += by
    elif by < 0:
        while v >= stop:
            out.append(v)
            v += by
    return out


def r_df_filter(rows, pred):
    """Row subsetting keeps matching rows in their stored order."""
    return [row for row in rows if pred(row)]


def bern_pmf(k, p):
    return Fraction(1) - p if k == 0 else p


def binom_pmf(k, n, p):
    return Fraction(math.comb(n, k)) * p ** k * (Fraction(1) - p) ** (n - k)


def geom_pmf(k, p):
    return (Fraction(1) - p) ** k * p


def pois_pmf(k, lam):
    return math.exp(-lam) * lam ** k / math.factorial(k)


def phi(z):
    """Standard normal cumulative probability, computed via math.erf."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def gamma_pdf(x, shape, scale):
    """Gamma density at x via math.lgamma (computed, not an R value)."""
    log_f = ((shape - 1) * math.log(x) - x / scale
             - math.lgamma(shape) - shape * math.log(scale))
    return math.exp(log_f)


def gamma_cdf_int_shape(x, shape, scale):
    """Gamma cumulative probability for integer shape: the Poisson-tail
    identity, computed exactly from exp."""
    t = x / scale
    tail = sum(t ** j / math.factorial(j) for j in range(shape))
    return 1 - math.exp(-t) * tail


def conv_discrete(a, b):
    """Exact discrete convolution of two pmfs as Fractions:
    out[k] sums a[i]*b[k-i] over in-range i."""
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, av in enumerate(a):
        for j, bv in enumerate(b):
            out[i + j] += Fraction(av) * Fraction(bv)
    return out


def least_squares(xs, ys):
    """Closed-form least squares, exact Fractions. Returns
    (intercept, slope, fitted, residuals, sse, sst, r_squared)."""
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    sxx = sum(x * x for x in xs)
    sxy = sum(x * y for x, y in zip(xs, ys))
    slope = Fraction(n * sxy - sx * sy, n * sxx - sx * sx)
    intercept = (Fraction(sy) - slope * sx) / n
    fitted = [intercept + slope * x for x in xs]
    residuals = [Fraction(y) - f for y, f in zip(ys, fitted)]
    sse = sum(r * r for r in residuals)
    ybar = Fraction(sy, n)
    sst = sum((Fraction(y) - ybar) ** 2 for y in ys)
    r2 = 1 - sse / sst
    return intercept, slope, fitted, residuals, sse, sst, r2


# ------------------------------------------------- seeded sampling traces
# Every trace below comes from random.Random(fixed_seed), so it is
# reproducible on any machine. These are PYTHON draws modelling the
# shape of R's rbinom/rgeom/rpois/rnorm/rgamma output; R's own stream
# under set.seed differs, and the lessons say so wherever a trace shows.

def trace_bernoulli(seed, n, p):
    rng = random.Random(seed)
    return [1 if rng.random() < p else 0 for _ in range(n)]


def trace_geometric(seed, n, p):
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        k = 0
        while rng.random() >= p:
            k += 1
        out.append(k)
    return out


def trace_poisson(seed, n, lam):
    # Knuth's algorithm, exact for small lambda: count uniform draws
    # multiplied together until the product falls to exp(-lambda).
    rng = random.Random(seed)
    limit = math.exp(-lam)
    out = []
    for _ in range(n):
        k = 0
        prod = 1.0
        while True:
            k += 1
            prod *= rng.random()
            if prod <= limit:
                break
        out.append(k - 1)
    return out


def trace_gaussian(seed, n, mu, sigma):
    rng = random.Random(seed)
    return [round(rng.gauss(mu, sigma), 2) for _ in range(n)]


def trace_gamma(seed, n, shape, scale):
    rng = random.Random(seed)
    return [round(rng.gammavariate(shape, scale), 2) for _ in range(n)]


def lln_trace(seed, n, p):
    """Running proportion of 1s in Bernoulli(p) draws, seed fixed.
    Returns the checkpoint dict {trials: (successes, proportion)}."""
    rng = random.Random(seed)
    checkpoints = {10, 50, 100, 500, 1000, 5000, 10000, 20000}
    out = {}
    s = 0
    for i in range(1, n + 1):
        s += 1 if rng.random() < p else 0
        if i in checkpoints:
            out[i] = (s, round(s / i, 4))
    return out


# ------------------------------------------------------------- 01 vectors

def intro_model():
    # Vectors: type decided by contents, indices count from 1.
    scores = [12, 18, 15, 9]
    assert r_at(scores, 1) == 12 and r_at(scores, 3) == 15
    assert len(r_seq(1, 9, by=2)) == 5 and r_seq(1, 9, by=2) == [1, 3, 5, 7, 9]
    assert r_seq(10, 2, by=-1) == [10, 9, 8, 7, 6, 5, 4, 3, 2]
    assert len(r_seq(10, 2, by=-1)) == 9
    assert r_at(['Ada', 'Bola', 'Chidi'], 2) == 'Bola'
    assert r_at([True, False, True], 2) is False
    # Recycling: exact multiple repeats quietly; non-multiple is the
    # warning shape, modelled as the flag, never as recorded R text.
    res, warned = r_recycle([1, 2, 3, 4], [10, 20])
    assert res == [11, 22, 13, 24] and not warned
    res2, warned2 = r_recycle([1, 2, 3], [10, 20])
    assert res2 == [11, 22, 13] and warned2
    res3, _ = r_recycle([5, 6, 7], [1, 2])
    assert res3 == [6, 8, 8]
    res4, warned4 = r_recycle([12, 18, 15, 9], [10, 20])
    assert res4 == [22, 38, 25, 29] and not warned4
    # Data frame built column by column; rows subset in stored order.
    rows = [('Ada', 12, True), ('Bola', 18, False), ('Chidi', 15, True)]
    assert len(rows) == 3 and rows[1][1] == 18          # df[2, 2] modelled
    passed = r_df_filter(rows, lambda r: r[2])
    assert passed == [('Ada', 12, True), ('Chidi', 15, True)]
    big = r_df_filter(rows, lambda r: r[1] >= 15)
    assert big == [('Bola', 18, False), ('Chidi', 15, True)]
    # Fresh-number quiz values: lengths and single cells.
    assert len(['a', 'b', 'c']) == 3
    assert len(r_seq(2, 10, by=2)) == 5


# ------------------------------------------------------------- 02 sampling

def sampling_model():
    # Seeded traces, asserted exactly (Python draws, modelled-not-R).
    b = trace_bernoulli(9, 20, 0.4)
    assert b == [0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0]
    assert sum(b) == 9
    g = trace_geometric(12, 15, 0.3)
    assert g == [3, 0, 1, 5, 1, 1, 1, 4, 0, 2, 2, 1, 2, 1, 0]
    pois = trace_poisson(13, 30, 2.5)
    counts = Counter(pois)
    assert [counts.get(k, 0) for k in range(8)] == [2, 7, 8, 7, 3, 2, 0, 1]
    assert len(pois) == 30 and sum(counts.values()) == 30
    gauss = trace_gaussian(14, 10, 10, 2)
    assert gauss == [12.44, 11.94, 7.26, 6.12, 9.8, 11.52, 9.71, 7.08, 9.01, 12.87]
    gamma = trace_gamma(19, 8, 2, 3)
    assert gamma == [9.2, 6.29, 4.67, 3.57, 3.29, 3.96, 1.77, 3.79]
    # Exact probabilities the lessons teach, computed closed-form.
    p = Fraction(2, 5)
    assert bern_pmf(0, p) == Fraction(3, 5) and bern_pmf(1, p) == Fraction(2, 5)
    assert binom_pmf(4, 10, p) == Fraction(489888, 1953125)
    assert abs(float(binom_pmf(4, 10, p)) - 0.250823) < 1e-6
    assert geom_pmf(2, Fraction(3, 10)) == Fraction(147, 1000)
    assert abs(pois_pmf(0, 2.5) - 0.082085) < 1e-6
    assert abs(pois_pmf(2, 2.5) - 0.256516) < 1e-6
    assert abs(pois_pmf(2, 3) - 0.224042) < 1e-6
    assert abs(pois_pmf(2, 2) - 0.270671) < 1e-6
    assert abs(phi(1) - 0.841345) < 1e-6
    assert abs((phi(1) - phi(-1)) - 0.682689) < 1e-6
    assert abs(phi(1.96) - 0.975002) < 1e-6
    assert abs(gamma_pdf(3, 2, 3) - math.exp(-1) / 3) < 1e-12
    assert abs(gamma_cdf_int_shape(3, 2, 3) - (1 - 2 * math.exp(-1))) < 1e-12
    assert abs(gamma_cdf_int_shape(3, 2, 3) - 0.264241) < 1e-6
    # Fresh-number quiz values, asserted so the quiz cannot disagree.
    assert abs(pois_pmf(0, 2.5) - 0.082085) < 1e-6
    assert abs((phi(0.5) - phi(-0.5)) - 0.382925) < 1e-6


# ------------------------------------------------- 03 probability ideas

def probability_model():
    # Conditioning: the denominator restricts to the condition's cases.
    # Rain/cloud table, exact fractions: P(rain|cloud) = 12/19.
    p_rain = Fraction(3, 10)
    p_cloud_given_rain = Fraction(4, 5)
    p_cloud_given_norain = Fraction(1, 5)
    num = p_rain * p_cloud_given_rain
    den = num + (1 - p_rain) * p_cloud_given_norain
    assert num == Fraction(6, 25) and den == Fraction(19, 50)
    assert num / den == Fraction(12, 19)
    # Medical-test Bayes, same shape reversed: P(sick|+) = 2/13.
    num2 = Fraction(1, 100) * Fraction(9, 10)
    den2 = num2 + Fraction(99, 100) * Fraction(5, 100)
    assert num2 / den2 == Fraction(2, 13)
    assert abs(float(num2 / den2) - 0.153846) < 1e-6
    # Convolutions, exact: two Bernoulli(2/5) sum to 9/25, 12/25, 4/25.
    bern = conv_discrete([Fraction(3, 5), Fraction(2, 5)],
                         [Fraction(3, 5), Fraction(2, 5)])
    assert bern == [Fraction(9, 25), Fraction(12, 25), Fraction(4, 25)]
    assert sum(bern) == 1
    # Two dice: numerators over 36, peak 6/36 at sum 7.
    die = [Fraction(1, 6)] * 6
    dice = conv_discrete(die, die)
    assert [v * 36 for v in dice] == [Fraction(v) for v in
                                     [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]]
    assert dice[5] == Fraction(1, 6)          # sum 7 (index 5 above 2)
    assert dice[0] == Fraction(1, 36)         # sum 2
    # Poisson convolution: Pois(2) + Pois(3) is Pois(5), checked at 5.
    p_sum5 = sum(pois_pmf(k, 2) * pois_pmf(5 - k, 3) for k in range(6))
    assert abs(p_sum5 - pois_pmf(5, 5)) < 1e-12
    assert abs(p_sum5 - 0.175467) < 1e-6
    # Law of large numbers on this seed, this machine: the running
    # proportion wanders early, then settles near 0.3.
    trace = lln_trace(99, 20000, 0.3)
    assert trace == {10: (4, 0.4), 50: (14, 0.28), 100: (34, 0.34),
                     500: (160, 0.32), 1000: (323, 0.323),
                     5000: (1519, 0.3038), 10000: (3041, 0.3041),
                     20000: (6055, 0.3028)}
    assert abs(trace[20000][1] - 0.3) < 0.01
    assert abs(trace[1000][1] - 0.3) < abs(trace[10][1] - 0.3)
    # Fresh-number quiz values.
    assert Fraction(1, 36) == dice[0]
    assert abs(float(Fraction(12, 19)) - 0.631579) < 1e-6


# ------------------------------------------------------------- 04 modelling

def modelling_data():
    # Deterministic teaching data with a stated generating rule:
    # y = 5 + 3x + noise, x = 1..8, noise fixed by hand below. The fit
    # is compared against this known rule, never against R output.
    xs = list(range(1, 9))
    noise = [-1, 1, 0, -2, 2, 1, -1, 0]
    ys = [5 + 3 * x + e for x, e in zip(xs, noise)]
    assert ys == [7, 12, 14, 15, 22, 24, 25, 29]
    return xs, ys


def modelling_model():
    xs, ys = modelling_data()
    intercept, slope, fitted, residuals, sse, sst, r2 = least_squares(xs, ys)
    assert slope == Fraction(64, 21) and intercept == Fraction(67, 14)
    assert fitted[0] == Fraction(47, 6) and fitted[7] == Fraction(175, 6)
    assert fitted[3] == Fraction(713, 42)
    assert sum(residuals) == 0
    assert residuals[3] == Fraction(-83, 42)
    assert sse == Fraction(250, 21) and sst == 402
    assert r2 == Fraction(4096, 4221)
    assert intercept + slope * 10 == Fraction(1481, 42)
    # Hand-worked five-point example and the fresh quiz fit, same code.
    i2, s2, _, _, _, _, _ = least_squares([0, 1, 2, 3, 4], [2, 3, 5, 6, 9])
    assert s2 == Fraction(17, 10) and i2 == Fraction(8, 5)
    i3, s3, _, _, _, _, _ = least_squares([1, 2, 3, 4, 5], [3, 4, 8, 9, 12])
    assert s3 == Fraction(23, 10) and i3 == Fraction(3, 10)
    # Residual definition on standalone numbers: 14 - 13.5 = 0.5.
    assert Fraction(14) - Fraction(27, 2) == Fraction(1, 2)


def all_models():
    intro_model()
    sampling_model()
    probability_model()
    modelling_model()


# ---------------------------------------------------------------- pictures

def vectors_picture():
    intro_model()
    svg = Svg(620, 440, 'Vectors and a data frame modelled from computed values, not R output: '
                        'the vector c of 12 18 15 9 indexed from 1 so the third entry is 15, '
                        'a shorter vector recycled pair by pair giving 11 22 13 24, and a three '
                        'row data frame with name score and passed columns where row 2 column 2 '
                        'is the 18 for Bola')
    svg.text(310, 34, 'vectors and a data frame  (modelled, not R output)', size=17, weight='bold')
    # Vector anatomy: one row of cells with 1-based indices.
    vec = [12, 18, 15, 9]
    x0, y0, cw, ch = 150, 60, 80, 52
    svg.text(310, y0 - 12, 'scores = c(12, 18, 15, 9)', size=14, weight='bold')
    for i, v in enumerate(vec):
        x = x0 + i * (cw + 4)
        fill = AMBER if i == 2 else '#ffffff'
        svg.rect(x, y0, cw, ch, fill, stroke=INK, width=2)
        svg.text(x + cw / 2, y0 + 24, str(v), size=20, weight='bold')
        svg.text(x + cw / 2, y0 + 44, f'index {i + 1}', size=12)
    svg.text(310, y0 + ch + 24, 'index 3 is amber: scores[3] should be 15', size=13)
    # Recycling pairing.
    y1 = y0 + ch + 52
    svg.text(310, y1 - 10, 'c(1, 2, 3, 4) + c(10, 20): the short vector repeats', size=14, weight='bold')
    pairs = [(1, 10, 11), (2, 20, 22), (3, 10, 13), (4, 20, 24)]
    for i, (a, b, s) in enumerate(pairs):
        x = x0 + i * (cw + 4)
        svg.rect(x, y1, cw, ch, '#ffffff', stroke=INK, width=1.5)
        svg.text(x + cw / 2, y1 + 20, f'{a} + {b}', size=14)
        svg.text(x + cw / 2, y1 + 42, f'= {s}', size=16, weight='bold')
    # Data frame anatomy.
    y2 = y1 + ch + 50
    svg.text(310, y2 - 12, 'data frame: one column per variable, one row per case', size=14, weight='bold')
    cols = [('name', ['Ada', 'Bola', 'Chidi']), ('score', ['12', '18', '15']),
            ('passed', ['TRUE', 'FALSE', 'TRUE'])]
    dx, dw, dh = 140, 120, 30
    for c, (head, vals) in enumerate(cols):
        x = dx + c * (dw + 4)
        svg.rect(x, y2, dw, dh, MAIN, stroke=INK, width=1.5)
        svg.text(x + dw / 2, y2 + 20, head, size=14, weight='bold')
        for r, v in enumerate(vals):
            fill = OK if (c == 1 and r == 1) else '#ffffff'
            svg.rect(x, y2 + dh * (r + 1), dw, dh, fill, stroke=INK, width=1)
            svg.text(x + dw / 2, y2 + dh * (r + 1) + 20, v, size=13)
    svg.text(310, y2 + 4 * dh + 26, 'green cell: row 2, column 2 is 18 (Bola)', size=13)
    svg.save('r-vectors.svg', OUT)


def sampling_picture():
    sampling_model()
    pois = trace_poisson(13, 30, 2.5)
    counts = Counter(pois)
    bins = list(range(8))
    heights = [counts.get(k, 0) for k in bins]
    svg = Svg(600, 380, 'Histogram of modelled Poisson counts, not an R hist plot: thirty seeded '
                        'Python draws from a Poisson distribution with mean 2.5 fall as 2 at 0, '
                        '7 at 1, 8 at 2, 7 at 3, 3 at 4, 2 at 5, none at 6 and 1 at 7, with '
                        'dashed markers at the expected counts from the exact probabilities')
    svg.text(300, 32, 'Poisson draws, 30 trials (modelled counts, not an R plot)', size=16, weight='bold')
    x0, y0, x1, y1 = 70, 60, 550, 300
    for gy in range(9):
        yy = y1 - gy * (y1 - y0) / 8
        svg.line(x0, yy, x1, yy, color='#e5e7eb', width=1)
        svg.text(x0 - 10, yy + 4, str(gy), size=12, anchor='end')
    svg.line(x0, y0, x0, y1)
    svg.line(x0, y1, x1, y1)
    bw = (x1 - x0) / 8
    for i, (k, h) in enumerate(zip(bins, heights)):
        bx = x0 + i * bw + 6
        bh = h * (y1 - y0) / 8
        svg.rect(bx, y1 - bh, bw - 12, bh, '#93c5fd', stroke=INK, width=1.2)
        svg.text(bx + (bw - 12) / 2, y1 + 20, str(k), size=13)
        svg.text(bx + (bw - 12) / 2, y1 - bh - 8, str(h), size=13, weight='bold')
        # expected count marker from the exact probability
        ey = y1 - 30 * pois_pmf(k, 2.5) * (y1 - y0) / 8
        svg.line(bx, ey, bx + bw - 12, ey, color='#dc2626', width=2, dash='5 4')
    svg.text(300, y1 + 48, 'value drawn  (Poisson, mean 2.5, Python seed 13)', size=14)
    svg.text(415, 86, 'red dashed: expected count', size=13)
    svg.text(415, 106, 'blue bars: modelled counts', size=13)
    svg.save('r-sampling.svg', OUT)


def lln_picture():
    probability_model()
    rng = random.Random(99)
    points = []
    s = 0
    for i in range(1, 20001):
        s += 1 if rng.random() < 0.3 else 0
        if i % 25 == 0 or i in (10, 50, 100, 500, 1000, 5000, 10000, 20000):
            points.append((i, s / i))
    svg = Svg(620, 400, 'Running proportion of ones in Bernoulli draws with probability 0.3, '
                        'modelled in Python with seed 99, not an R plot: the trace starts at 0.4 '
                        'after 10 draws, is 0.34 after 100 and 0.323 after 1000, and settles at '
                        '0.3028 after 20000 draws near the dashed line at 0.3')
    svg.text(310, 32, 'running proportion settles near 0.3  (modelled, not an R plot)', size=16, weight='bold')
    x0, y0, x1, y1 = 80, 60, 560, 310
    lo, hi = 0.15, 0.5

    def px(n):
        # square-root axis: stretches the early wander, compresses the long tail
        return x0 + math.sqrt(n / 20000) * (x1 - x0)

    def py(p):
        return y1 - (p - lo) * (y1 - y0) / (hi - lo)

    for gy in (0.2, 0.3, 0.4, 0.5):
        yy = py(gy)
        svg.line(x0, yy, x1, yy, color='#e5e7eb', width=1)
        svg.text(x0 - 10, yy + 4, f'{gy:.1f}', size=12, anchor='end')
    svg.line(x0, y0, x0, y1)
    svg.line(x0, y1, x1, y1)
    svg.line(x0, py(0.3), x1, py(0.3), color='#dc2626', width=2, dash='7 5')
    d = 'M ' + ' L '.join(f'{px(n):.1f} {py(p):.1f}' for n, p in points)
    svg.path(d, '#2563eb', width=2)
    svg.text(px(10) + 8, py(0.4) - 12, 'n=10: 0.4', size=13, anchor='start')
    svg.text(px(100) + 8, py(0.34) - 16, 'n=100: 0.34', size=13, anchor='start')
    svg.text(x1 - 130, py(0.3028) - 12, 'n=20000: 0.3028', size=13, weight='bold')
    svg.text(310, y1 + 44, 'number of draws so far (Python seed 99, probability 0.3)', size=14)
    svg.save('r-lln.svg', OUT)


def fit_picture():
    modelling_model()
    xs, ys = modelling_data()
    intercept, slope, fitted, residuals, sse, sst, r2 = least_squares(xs, ys)
    svg = Svg(620, 400, 'Modelled data with a least-squares line, not an R plot: eight points '
                        'generated by y equals 5 plus 3x plus fixed noise, fitted line rising from '
                        'about 7.8 at x equals 1 to about 29.2 at x equals 8, slope 64 over 21 and '
                        'intercept 67 over 14 computed by closed form in Python')
    svg.text(310, 32, 'data and fitted line  (modelled data, not an R plot)', size=16, weight='bold')
    x0, y0, x1, y1 = 70, 60, 560, 310
    xlo, xhi, ylo, yhi = 0, 9, 0, 32

    def px(t):
        return x0 + (t - xlo) * (x1 - x0) / (xhi - xlo)

    def py(w):
        return y1 - (w - ylo) * (y1 - y0) / (yhi - ylo)

    for gy in range(0, 33, 8):
        yy = py(gy)
        svg.line(x0, yy, x1, yy, color='#e5e7eb', width=1)
        svg.text(x0 - 10, yy + 4, str(gy), size=12, anchor='end')
    for gx in range(0, 10):
        svg.line(px(gx), y0, px(gx), y1, color='#f3f4f6', width=1)
        svg.text(px(gx), y1 + 20, str(gx), size=12)
    svg.line(x0, y0, x0, y1)
    svg.line(x0, y1, x1, y1)
    svg.line(px(1), py(float(fitted[0])), px(8), py(float(fitted[7])),
             color='#dc2626', width=2.5)
    for xv, yv in zip(xs, ys):
        svg.circle(px(xv), py(yv), 5, '#2563eb')
    svg.text(310, y1 + 50, 'x  (week number, generated teaching data)', size=14)
    svg.text(28, (y0 + y1) / 2, 'y', size=14)
    svg.text(400, 84, 'fitted line (closed form, modelled)', size=13, weight='bold')
    svg.text(400, 104, 'points: generated teaching data', size=13)
    svg.save('r-fit.svg', OUT)

    # Residual stems from the same computed fit.
    svg2 = Svg(620, 320, 'Residuals from the modelled least-squares fit, not an R plot: eight '
                         'value-minus-fitted stems at x equals 1 to 8, the largest below the line '
                         'at x equals 4 with residual minus 83 over 42, the largest above at x '
                         'equals 5, and no long pattern in the order')
    svg2.text(310, 32, 'residuals: observed minus fitted  (modelled, not an R plot)', size=16, weight='bold')
    x0, y0, x1, y1 = 70, 50, 560, 250
    rlo, rhi = -2.5, 2.5

    def px2(t):
        return x0 + (t - 0.5) * (x1 - x0) / 8

    def py2(r):
        return (y0 + y1) / 2 - r * (y1 - y0) / (rhi - rlo)

    for gy in (-2, -1, 0, 1, 2):
        yy = py2(gy)
        svg2.line(x0, yy, x1, yy, color='#e5e7eb' if gy else INK, width=1.5 if gy == 0 else 1)
        svg2.text(x0 - 10, yy + 4, str(gy), size=12, anchor='end')
    for xv, rv in zip(xs, residuals):
        svg2.line(px2(xv), py2(0), px2(xv), py2(float(rv)), color='#2563eb', width=2.5)
        svg2.circle(px2(xv), py2(float(rv)), 4.5, '#2563eb')
        svg2.text(px2(xv), y1 + 20, str(xv), size=12)
    svg2.text(310, y1 + 46, 'x  (week number); stem height is the residual at that x', size=14)
    svg2.save('r-residuals.svg', OUT)


if __name__ == '__main__':
    all_models()
    vectors_picture()
    sampling_picture()
    lln_picture()
    fit_picture()
    trace = lln_trace(99, 20000, 0.3)
    print('01 vectors recycle 11 22 13 24; nonmultiple flagged; df row2 18; sequences len 5 and 9; '
          '02 bern seed9 sum 9/20; geom seed12 first5 3 0 1 5 1; pois seed13 counts 2 7 8 7 3 2 0 1; '
          'gauss seed14 first3 12.44 11.94 7.26; gamma seed19 first3 9.2 6.29 4.67; '
          'binom P4 0.250823; geom P2 0.147; pois P0 0.082085; Phi range 0.682689 Phi1.96 0.975002; '
          'gamma pdf3 0.122626 cdf3 0.264241; '
          f'03 cond 12/19 bayes 2/13 bernconv 9/25 12/25 4/25 dice peak 1/6 poisconv5 {pois_pmf(5,5):.6f} '
          f'lln n10 {trace[10]} n1000 {trace[1000]} n20000 {trace[20000]}; '
          '04 slope 64/21 intercept 67/14 SSE 250/21 SST 402 R2 4096/4221 resid sum 0; '
          'models passed, pure python, modelled-not-run')
