"""Draw the heuristic-search diagrams (artificial-intelligence/03-heuristic-search) and assert every number.

    python3 scripts/diagrams/ai_heuristic.py      # run from the vault root

Implements generate-and-test, greedy best-first search, A*, beam search, hill climbing,
simulated annealing's acceptance rule and one generation of a genetic algorithm, and runs
each on the lessons' own examples: the Lagos-to-Abuja map with straight-line distances to
Abuja as the heuristic, the small A* graph from the SSG 518 search slides, an 8-puzzle,
a one-dimensional hill landscape, and the classic "maximise x squared" genetic algorithm.
Conventions (stated in the lessons): ties are broken alphabetically; best-first methods
test for the goal when a node is taken off the frontier. Output: artificial-intelligence/images/hs-*.svg.
"""
import heapq
import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, ACCENT, FONT, Svg  # noqa: E402
from artificial_intelligence import ROADS, POS, OUT, ORANGE, NODE_FILL, START_FILL, GOAL_FILL, save_neato, cost  # noqa: E402
from ai_search import graph_from, MAP, ucs  # noqa: E402

GREY = '#9ca3af'

# Straight-line distances to Abuja, km, rounded. Chosen to be close to the real
# geography while staying admissible and consistent for the lesson map.
H = {'Lagos': 525, 'Ibadan': 450, 'Benin': 370, 'Akure': 360, 'Ilorin': 300, 'Lokoja': 165, 'Abuja': 0}

# The A* example from the SSG 518 Introduction to Search slides.
SLIDE_G = graph_from({('S', 'A'): 1, ('S', 'B'): 4, ('A', 'C'): 2, ('B', 'C'): 1, ('C', 'G'): 3, ('B', 'G'): 6})
SLIDE_H = {'S': 5, 'A': 4, 'B': 3, 'C': 2, 'G': 0}


# ---------- best-first family ----------

def best_first(g, h, start, goal, mode):
    """mode 'greedy' (f = h), 'astar' (f = g + h) or 'ucs' (f = g). Goal test on removal.
    Returns path, cost, list of expanded nodes, and a trace of (popped, f, frontier)."""
    def f(gc, n):
        return h[n] if mode == 'greedy' else gc + h[n] if mode == 'astar' else gc
    best, parent, done, expanded, trace = {start: 0}, {start: None}, set(), [], []
    heap = [(f(0, start), start)]
    while heap:
        fv, node = heapq.heappop(heap)
        if node in done or fv > f(best[node], node):
            continue
        done.add(node)
        expanded.append(node)
        if node == goal:
            path = []
            n = node
            while n:
                path.append(n)
                n = parent[n]
            return path[::-1], best[node], expanded, trace
        for child, d in g[node].items():
            nc = best[node] + d
            if child in done:
                continue
            if child not in best or nc < best[child]:
                if mode == 'greedy' and child in best:
                    continue  # greedy keeps the first path it found to a node
                best[child], parent[child] = nc, node
                heapq.heappush(heap, (f(nc, child), child))
        front = sorted((f(best[n], n), n) for n in best if n not in done)
        trace.append((node, fv, front))
    return None, None, expanded, trace


def true_cost_to(goal):
    return {n: ucs(MAP, n, goal)[1] for n in MAP}


def beam(g, h, start, goal, k):
    """Beam search: breadth-first by levels, keeping only the k best (lowest h) new states per level."""
    level, parent, seen, levels = [start], {start: None}, {start}, [[start]]
    while level:
        cand = []
        for node in level:
            for child in g[node]:
                if child not in seen and child not in [c for c, _ in cand]:
                    cand.append((child, node))
        cand.sort(key=lambda cp: (h[cp[0]], cp[0]))
        keep = cand[:k]
        for child, par in keep:
            parent[child] = par
            seen.add(child)
        level = [c for c, _ in keep]
        levels.append(level)
        if goal in level:
            path, n = [], goal
            while n:
                path.append(n)
                n = parent[n]
            return path[::-1], levels
    return None, levels


# ---------- 8-puzzle ----------

GOAL8 = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START8 = (1, 2, 3, 0, 4, 6, 7, 5, 8)   # small example for the heuristic calculation
DEEP8 = (1, 3, 6, 5, 0, 7, 4, 8, 2)    # 12 moves from the goal, for counting expansions


def misplaced(s):
    return sum(1 for i, t in enumerate(s) if t and t != GOAL8[i])


def manhattan(s):
    tot = 0
    for i, t in enumerate(s):
        if t:
            j = GOAL8.index(t)
            tot += abs(i // 3 - j // 3) + abs(i % 3 - j % 3)
    return tot


def moves(s):
    i = s.index(0)
    r, c = divmod(i, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        rr, cc = r + dr, c + dc
        if 0 <= rr < 3 and 0 <= cc < 3:
            j = rr * 3 + cc
            t = list(s)
            t[i], t[j] = t[j], t[i]
            yield tuple(t)


def astar8(start, h):
    counter = itertools.count()
    g = {start: 0}
    heap = [(h(start), next(counter), start)]
    done = set()
    expanded = 0
    while heap:
        f, _, s = heapq.heappop(heap)
        if s in done:
            continue
        done.add(s)
        if s == GOAL8:
            return g[s], expanded
        expanded += 1
        for t in moves(s):
            ng = g[s] + 1
            if t not in g or ng < g[t]:
                g[t] = ng
                heapq.heappush(heap, (ng + h(t), next(counter), t))
    return None, expanded


# ---------- local search ----------

LAND = [2, 4, 6, 5, 4, 4, 4, 7, 9, 11, 10, 8, 6]   # value at x = 0..12


def hill_climb(x):
    path = [x]
    while True:
        nb = [n for n in (x - 1, x + 1) if 0 <= n < len(LAND)]
        best = max(nb, key=lambda n: (LAND[n], -n))
        if LAND[best] <= LAND[x]:
            return path
        x = best
        path.append(x)


def accept_prob(delta, t):
    return 1.0 if delta > 0 else math.exp(delta / t)


def ga_generation():
    pop = ['01101', '11000', '01000', '10011']
    fit = [int(s, 2) ** 2 for s in pop]
    total = sum(fit)
    probs = [f / total for f in fit]
    kids = ['0110' + '0', '1100' + '1', '11' + '011', '10' + '000']   # crossover 1|2 at 4, 2|4 at 2
    kfit = [int(s, 2) ** 2 for s in kids]
    return pop, fit, total, probs, kids, kfit


# ---------- assertions ----------

def check():
    # Lesson 01: h is admissible and consistent on the map.
    real = true_cost_to('Abuja')
    assert real == {'Lagos': 790, 'Ibadan': 660, 'Benin': 500, 'Akure': 450, 'Ilorin': 520, 'Lokoja': 200, 'Abuja': 0}
    assert all(H[n] <= real[n] for n in MAP)
    assert all(H[a] <= d + H[b] for a in MAP for b, d in MAP[a].items())
    # Lesson 02: generate-and-test finds 37 on the 28th test.
    tests = 0
    for n in range(10, 100):
        tests += 1
        a, b = divmod(n, 10)
        if a + b == 10 and a * b == 21:
            break
    assert n == 37 and tests == 28
    assert [n for n in range(10, 100) if sum(divmod(n, 10)) == 10 and math.prod(divmod(n, 10)) == 21] == [37, 73]
    # Lesson 03: greedy on the map and on the slides graph.
    p, c, exp, tr = best_first(MAP, H, 'Lagos', 'Abuja', 'greedy')
    assert p == ['Lagos', 'Benin', 'Lokoja', 'Abuja'] and c == 830 and exp == ['Lagos', 'Benin', 'Lokoja', 'Abuja']
    assert tr[0][2] == [(370, 'Benin'), (450, 'Ibadan')]
    assert tr[1][2] == [(165, 'Lokoja'), (360, 'Akure'), (450, 'Ibadan')]
    p, c, exp, _ = best_first(SLIDE_G, SLIDE_H, 'S', 'G', 'greedy')
    assert p == ['S', 'B', 'G'] and c == 10 and exp == ['S', 'B', 'G']
    qg = graph_from({('S', 'X'): 2, ('S', 'Y'): 9, ('X', 'G'): 4, ('Y', 'G'): 2})
    qh = {'S': 6, 'X': 4, 'Y': 1, 'G': 0}
    assert best_first(qg, qh, 'S', 'G', 'greedy')[1] == 11 and best_first(qg, qh, 'S', 'G', 'astar')[1] == 6
    # Lesson 02 quiz: digits sum 6, product 8 -> 24 on the 15th test.
    assert next(n for n in range(10, 100) if sum(divmod(n, 10)) == 6 and math.prod(divmod(n, 10)) == 8) == 24 and 24 - 10 + 1 == 15
    # Lesson 04: A* and UCS on the slides graph.
    p, c, exp, tr = best_first(SLIDE_G, SLIDE_H, 'S', 'G', 'astar')
    assert p == ['S', 'A', 'C', 'G'] and c == 6 and exp == ['S', 'A', 'C', 'G']
    assert tr[0][2] == [(5, 'A'), (7, 'B')]
    assert tr[1][2] == [(5, 'C'), (7, 'B')]
    assert tr[2][2] == [(6, 'G'), (7, 'B')]
    p, c, exp, _ = best_first(SLIDE_G, SLIDE_H, 'S', 'G', 'ucs')
    assert p == ['S', 'A', 'C', 'G'] and c == 6 and exp == ['S', 'A', 'C', 'B', 'G']
    assert all(SLIDE_H[a] <= d + SLIDE_H[b] for a in SLIDE_G for b, d in SLIDE_G[a].items())
    # Lesson 05: A* on the map.
    p, c, exp, tr = best_first(MAP, H, 'Lagos', 'Abuja', 'astar')
    assert p == ['Lagos', 'Ibadan', 'Akure', 'Lokoja', 'Abuja'] and c == 790
    assert exp == ['Lagos', 'Ibadan', 'Ilorin', 'Akure', 'Benin', 'Lokoja', 'Abuja']
    assert tr[0][2] == [(580, 'Ibadan'), (700, 'Benin')]
    assert tr[1][2] == [(590, 'Ilorin'), (700, 'Akure'), (700, 'Benin')]
    assert tr[2][2] == [(700, 'Akure'), (700, 'Benin'), (810, 'Abuja')]
    assert tr[3][2] == [(700, 'Benin'), (755, 'Lokoja'), (810, 'Abuja')]
    assert tr[4][2] == [(755, 'Lokoja'), (810, 'Abuja')]
    assert tr[5][2] == [(790, 'Abuja')]
    # An inadmissible heuristic misleads A*: Akure overestimated at 700 (true 450).
    bad = dict(H, Akure=700)
    p, c, _, _ = best_first(MAP, bad, 'Lagos', 'Abuja', 'astar')
    assert c == 810 and p == ['Lagos', 'Ibadan', 'Ilorin', 'Abuja']
    _, _, exp, tr = best_first(MAP, bad, 'Lagos', 'Abuja', 'astar')
    assert exp == ['Lagos', 'Ibadan', 'Ilorin', 'Benin', 'Lokoja', 'Abuja']
    assert tr[2][2] == [(700, 'Benin'), (810, 'Abuja'), (1040, 'Akure')] and (795, 'Lokoja') in tr[3][2]
    # Lesson 06: 8-puzzle heuristics.
    assert misplaced(START8) == 3 and manhattan(START8) == 3
    assert misplaced(DEEP8) == 6 and manhattan(DEEP8) == 10
    d0, e0 = astar8(DEEP8, lambda s: 0)
    d1, e1 = astar8(DEEP8, misplaced)
    d2, e2 = astar8(DEEP8, manhattan)
    assert d0 == d1 == d2 == 12 and (e0, e1, e2) == (2327, 119, 36)
    assert all(manhattan(t) >= misplaced(t) for t in [START8, DEEP8, GOAL8])
    q1 = (2, 1, 3, 4, 5, 6, 8, 7, 0)
    assert misplaced(q1) == 4 and manhattan(q1) == 4
    assert manhattan((0, 2, 3, 4, 5, 6, 7, 8, 1)) == 4 and misplaced((0, 2, 3, 4, 5, 6, 7, 8, 1)) == 1
    return d0, e0, e1, e2


def check_local():
    # Lesson 07: hill climbing.
    assert hill_climb(0) == [0, 1, 2]
    assert hill_climb(7) == [7, 8, 9]
    assert hill_climb(5) == [5]
    assert max(LAND) == 11 and LAND.index(11) == 9
    # Lesson 08: beam search on the map.
    p, levels = beam(MAP, H, 'Lagos', 'Abuja', 2)
    assert levels == [['Lagos'], ['Benin', 'Ibadan'], ['Lokoja', 'Ilorin'], ['Abuja', 'Akure']] and p == ['Lagos', 'Benin', 'Lokoja', 'Abuja']
    p1, levels1 = beam(MAP, H, 'Lagos', 'Abuja', 1)
    assert levels1 == [['Lagos'], ['Benin'], ['Lokoja'], ['Abuja']]
    # Lesson 09: simulated annealing acceptance.
    assert round(accept_prob(-1, 10), 3) == 0.905
    assert round(accept_prob(-1, 1), 3) == 0.368
    assert round(accept_prob(-1, 0.1), 6) == 0.000045
    assert round(accept_prob(-3, 10), 3) == 0.741 and round(accept_prob(-3, 1), 3) == 0.050
    # Lesson 10: genetic algorithm generation.
    pop, fit, total, probs, kids, kfit = ga_generation()
    assert fit == [169, 576, 64, 361] and total == 1170
    assert [round(p, 3) for p in probs] == [0.144, 0.492, 0.055, 0.309]
    assert kids == ['01100', '11001', '11011', '10000'] and kfit == [144, 625, 729, 256]
    assert sum(kfit) == 1754 and max(kfit) == 729
    # Section 03 quiz numbers.
    land_q = [1, 3, 5, 8, 6, 9, 2]
    x = 0
    while True:
        nb = [n for n in (x - 1, x + 1) if 0 <= n < len(land_q)]
        b = max(nb, key=lambda n: land_q[n])
        if land_q[b] <= land_q[x]:
            break
        x = b
    assert x == 3                                                    # hill-climbing quiz
    assert round(accept_prob(-2, 4), 2) == 0.61 and round(accept_prob(-2, 1), 2) == 0.14   # annealing quiz
    assert 20 / (10 + 20 + 30 + 40) == 0.2                           # roulette quiz
    assert '10110'[:2] + '01001'[2:] == '10001' and '01001'[:2] + '10110'[2:] == '01110'   # crossover quiz
    assert int('11001', 2) ** 2 == 625


# ---------- drawing ----------

def map_with_h(name, title, highlight=None):
    hl = {frozenset(e) for e in zip(highlight or [], (highlight or [])[1:])}
    lines = ['graph { bgcolor="white"; pad=0.3; splines=line;',
             f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", color="{INK}", penwidth=1.2, margin="0.12,0.06"];',
             f'edge [fontname="{FONT}", fontsize=12, color="{INK}", fontcolor="#374151", penwidth=1.4];']
    for city, (x, y) in POS.items():
        fill = START_FILL if city == 'Lagos' else GOAL_FILL if city == 'Abuja' else NODE_FILL
        lines.append(f'"{city}" [pos="{x * 72:.0f},{y * 72:.0f}!", fillcolor="{fill}", label="{city}\\nh = {H[city]}"];')
    for (a, b), d in ROADS.items():
        st = f', color="{ORANGE}", penwidth=3.5' if frozenset((a, b)) in hl else ''
        lines.append(f'"{a}" -- "{b}" [label=" {d}"{st}];')
    lines.append('}')
    save_neato('\n'.join(lines), name, title)


def slide_graph(name, title, highlight=None):
    pos = {'S': (0, 1.2), 'A': (1.4, 2.2), 'B': (1.4, 0.2), 'C': (2.8, 1.6), 'G': (4.2, 0.8)}
    hl = {frozenset(e) for e in zip(highlight or [], (highlight or [])[1:])}
    lines = ['graph { bgcolor="white"; pad=0.3; splines=line;',
             f'node [fontname="{FONT}", fontsize=13, shape=circle, style=filled, color="{INK}", penwidth=1.2, width=0.75, fixedsize=true];',
             f'edge [fontname="{FONT}", fontsize=13, color="{INK}", fontcolor="#374151", penwidth=1.4];']
    for n, (x, y) in pos.items():
        fill = START_FILL if n == 'S' else GOAL_FILL if n == 'G' else NODE_FILL
        lines.append(f'"{n}" [pos="{x * 80:.0f},{y * 80:.0f}!", fillcolor="{fill}", label="{n}\\nh={SLIDE_H[n]}"];')
    seen = set()
    for a, nb in SLIDE_G.items():
        for b, d in nb.items():
            e = frozenset((a, b))
            if e in seen:
                continue
            seen.add(e)
            st = f', color="{ORANGE}", penwidth=3.5' if e in hl else ''
            lines.append(f'"{a}" -- "{b}" [label="  {d}  "{st}];')
    lines.append('}')
    save_neato('\n'.join(lines), name, title)


def puzzle(name, title, state, labels=None):
    s = Svg(560, 230, title)
    for k, (st, cap) in enumerate([(state, labels[0] if labels else 'Start'), (GOAL8, labels[1] if labels else 'Goal')]):
        x0 = 40 + k * 280
        s.text(x0 + 90, 26, cap, size=14, weight='bold')
        for i, t in enumerate(st):
            r, c = divmod(i, 3)
            x, y = x0 + c * 60, 40 + r * 60
            wrong = k == 0 and t and t != GOAL8[i]
            fill = '#ffffff' if t == 0 else ('#fde68a' if wrong else NODE_FILL)
            s.rect(x, y, 56, 56, fill, stroke=INK, width=1.2)
            if t:
                s.text(x + 28, y + 36, t, size=22, weight='bold')
    s.save(name, OUT)


def landscape(name, title, marks=None):
    w, h = 640, 300
    s = Svg(w, h, title)
    x0, y0, dx, dy = 50, 250, 45, 18
    s.line(x0 - 10, y0, x0 + 12 * dx + 20, y0)
    pts = [(x0 + i * dx, y0 - v * dy) for i, v in enumerate(LAND)]
    s.path('M ' + ' L '.join(f'{x:.0f} {y:.0f}' for x, y in pts), ACCENT, width=3)
    for i, (x, y) in enumerate(pts):
        s.circle(x, y, 5, ACCENT)
        s.text(x, y - 10, LAND[i], size=12)
        s.text(x, y0 + 18, i, size=12, color='#374151')
    s.text(x0 + 6 * dx, y0 + 40, 'state x (neighbours are x − 1 and x + 1); height = value to maximise', size=12, color='#374151')
    for i, text in (marks or []):
        x, y = pts[i]
        s.text(x, y - 28, text, size=12, color='#b45309', weight='bold')
    s.save(name, OUT)


def draw_generate_test():
    """Lesson 03-02: exhaustive generation takes 28 tests to reach 37; a smart generator takes 3."""
    def hit(n):
        a, b = divmod(n, 10)
        return a + b == 10 and a * b == 21
    exhaustive = list(range(10, 38))
    smart = [10 * a + (10 - a) for a in range(1, 10)]
    assert exhaustive[-1] == 37 and len(exhaustive) == 28 and hit(37)
    assert smart[:3] == [19, 28, 37] and hit(37) and not any(hit(n) for n in smart[:2])
    assert [n for n in range(10, 100) if hit(n)] == [37, 73]
    assert divmod(37, 10) == (3, 7) and 3 + 7 == 10 and 3 * 7 == 21

    s = Svg(830, 350, 'Generate and test on two-digit numbers whose digits sum to 10 and multiply to 21: an exhaustive generator '
                      'tests every number from 10 upward and reaches 37 on test 28, while a generator that uses the sum rule '
                      'tests only 19, 28 and then 37, reaching it on test 3')
    # the loop itself
    for i, (lab, fill) in enumerate([('Generate a candidate', '#dbeafe'), ('Test it against the goal', '#dbeafe'),
                                     ('Pass? return it', '#d1fae5')]):
        x = 60 + i * 230
        s.rect(x, 26, 190, 40, fill, stroke=INK, width=1.3)
        s.text(x + 95, 51, lab, size=13, weight='bold')
        if i < 2:
            s.line(x + 196, 46, x + 224, 46, color=INK, width=2)
    s.line(670, 66, 670, 92, color=INK, width=2)
    s.line(155, 92, 670, 92, color=INK, width=2)
    s.line(155, 66, 155, 92, color=INK, width=2)
    s.text(95, 110, 'fail: generate again', size=12, color='#374151')
    # exhaustive and smart tracks
    tracks = [
        (160, [('10 to 18: no', 'no'), ('19: sum 10, product 9', 'no'), ('28: sum 10, product 16', 'no'), ('37: sum 10, product 21', 'YES')]),
        (230, [('19 (test 1)', 'no'), ('28 (test 2)', 'no'), ('37 (test 3)', 'YES')]),
    ]
    side_labels = [('exhaustive:', 'every number', 'from 10 up'), ('smart:', 'only numbers', 'that sum to 10')]
    for ti, (y, boxes) in enumerate(tracks):
        for j, ln in enumerate(side_labels[ti]):
            s.text(24, y + 8 + j * 16, ln, size=12, weight='bold' if j == 0 else 'normal', color='#374151', anchor='start')
        bw = 152
        for i, (lab, verdict) in enumerate(boxes):
            x = 178 + i * (bw + 12)
            fill = '#d1fae5' if verdict == 'YES' else '#ffffff'
            s.rect(x, y, bw, 36, fill, stroke=ORANGE if verdict == 'YES' else INK, width=2 if verdict == 'YES' else 1.2)
            s.text(x + bw / 2, y + 23, lab + (' YES' if verdict == 'YES' else ''), size=11.5)
    s.text(178, 302, 'exhaustive: 28 tests to reach 37', size=13, weight='bold')
    s.text(178, 326, 'smart generator: 3 tests, the same test', size=13, weight='bold', color='#047857')
    s.save('hs-generate-test.svg', OUT)


def draw_beam_levels():
    """Lesson 03-09: beam search with k = 2 on the map drops Akure at level 2 and returns 830 km."""
    p, levels = beam(MAP, H, 'Lagos', 'Abuja', 2)
    assert levels == [['Lagos'], ['Benin', 'Ibadan'], ['Lokoja', 'Ilorin'], ['Abuja', 'Akure']]
    assert p == ['Lagos', 'Benin', 'Lokoja', 'Abuja'] and cost(p) == 830
    cand2 = sorted({c for n in levels[1] for c in MAP[n]} - set().union(*[set(l) for l in levels[:2]]), key=lambda c: (H[c], c))
    assert cand2 == ['Lokoja', 'Ilorin', 'Akure'] and [H[c] for c in cand2] == [165, 300, 360]
    p1, levels1 = beam(MAP, H, 'Lagos', 'Abuja', 1)
    assert levels1 == [['Lagos'], ['Benin'], ['Lokoja'], ['Abuja']]

    s = Svg(760, 370, 'Beam search with beam width 2 on the map: level 1 keeps Benin at 370 and Ibadan at 450; level 2 candidates '
                      'Lokoja at 165 and Ilorin at 300 are kept and Akure at 360 is dropped; level 3 keeps Abuja the goal at 0, '
                      'so the route is Lagos to Benin to Lokoja to Abuja at 830 km and the 790 km route through Akure is lost')
    cols = [('level 0', [('Lagos', 525, True, False)]),
            ('level 1: keep 2', [('Benin', 370, True, False), ('Ibadan', 450, True, False)]),
            ('level 2: keep best 2', [('Lokoja', 165, True, False), ('Ilorin', 300, True, False), ('Akure', 360, False, True)]),
            ('level 3: keep 2', [('Abuja', 0, True, False), ('Akure', 360, True, False)])]
    xs = [24, 212, 400, 588]
    for ci, ((head, boxes), x) in enumerate(zip(cols, xs)):
        s.text(x + 76, 34, head, size=13, weight='bold')
        for j, (city, hv, kept, dropped) in enumerate(boxes):
            y = 58 + j * 62
            fill = GOAL_FILL if city == 'Abuja' else '#d1fae5' if kept else '#f3f4f6'
            s.rect(x, y, 152, 48, fill, stroke='#9ca3af' if dropped else INK, width=1.2)
            s.text(x + 76, y + 21, city, size=13, weight='bold', color='#6b7280' if dropped else INK)
            s.text(x + 76, y + 39, f'h = {hv}' + ('  dropped' if dropped else ''), size=11, color='#b91c1c' if dropped else '#374151')
            if ci < 3 and kept:
                s.line(x + 156, y + 24, xs[ci + 1] - 4, y + 24, color=INK, width=1.6)
    s.text(380, 300, 'route Lagos to Benin to Lokoja to Abuja: 830 km', size=14, weight='bold')
    s.text(380, 326, 'dropping Akure at level 2 threw away the 790 km route through Akure', size=12, color='#b45309')
    s.text(380, 350, 'k = 1 is greedy hill climbing on h; unlimited k is breadth-first search', size=12, color='#374151')
    s.save('hs-beam-levels.svg', OUT)


def draw_annealing_curves():
    """Lesson 03-10: P(accept) = e^(deltaE/T) for drops of 1 and 3, at the lesson's temperatures."""
    assert round(accept_prob(-1, 10), 3) == 0.905
    assert round(accept_prob(-1, 1), 3) == 0.368
    assert round(accept_prob(-1, 0.1), 6) == 0.000045
    assert round(accept_prob(-3, 10), 3) == 0.741 and round(accept_prob(-3, 1), 3) == 0.050

    s = Svg(720, 360, 'Acceptance probability e to the power delta E over T for a worse move: a drop of 1 is accepted with '
                      'probability 0.905 at temperature 10, 0.368 at temperature 1 and almost never at temperature 0.1; '
                      'a drop of 3 is accepted with probability 0.741 at temperature 10 and 0.050 at temperature 1')
    x0, x1, ybase, ytop = 80, 640, 280, 50
    def X(t):
        return x0 + (math.log10(t) + 1) / 2 * (x1 - x0)
    def Y(p):
        return ybase - p * (ybase - ytop)
    for pv in (0, 0.25, 0.5, 0.75, 1.0):
        s.line(x0, Y(pv), x1, Y(pv), color='#e5e7eb', width=1)
        s.text(x0 - 10, Y(pv) + 4, f'{pv:g}', size=11, color='#6b7280', anchor='end')
    s.line(x0, ybase, x1, ybase, color=INK, width=1.5)
    for t in (0.1, 1, 10):
        s.text(X(t), ybase + 20, f'T = {t:g}', size=12)
    ts = [0.1, 0.2, 0.5, 1, 2, 5, 10]
    for delta, color, lab in [(-1, ORANGE, 'drop of 1'), (-3, ACCENT, 'drop of 3')]:
        pts = ' L '.join(f'{X(t):.0f} {Y(accept_prob(delta, t)):.0f}' for t in ts)
        s.path('M ' + pts, color, width=2.8)
        for t in ts:
            s.circle(X(t), Y(accept_prob(delta, t)), 3.5, color)
    s.text(x0 + 8, 72, 'drop of 1', size=13, weight='bold', color=ORANGE, anchor='start')
    s.text(x0 + 8, 96, 'drop of 3', size=13, weight='bold', color=ACCENT, anchor='start')
    ann = [(-1, 10, '0.905', 'end', -8, -12), (-1, 1, '0.368', 'middle', 0, -12), (-3, 10, '0.741', 'end', -8, -12),
           (-3, 1, '0.050', 'middle', 0, -14)]
    for delta, t, lab, anchor, dx, dy in ann:
        s.text(X(t) + dx, Y(accept_prob(delta, t)) + dy, lab, size=12, weight='bold', anchor=anchor)
    s.text(360, 332, 'hotter means more willing to go downhill; a bigger drop is accepted less at the same temperature', size=12, color='#374151')
    s.save('hs-annealing-probs.svg', OUT)


def draw_ga_roulette():
    """Lesson 03-11: roulette-wheel shares from fitness, and the total after one generation."""
    pop, fit, total, probs, kids, kfit = ga_generation()
    assert fit == [169, 576, 64, 361] and total == 1170
    assert [round(p, 3) for p in probs] == [0.144, 0.492, 0.055, 0.309]
    assert kids == ['01100', '11001', '11011', '10000'] and kfit == [144, 625, 729, 256] and sum(kfit) == 1754

    s = Svg(800, 390, 'Roulette-wheel selection for the maximise x squared population: 01101 with fitness 169 has share 0.144, '
                      '11000 with fitness 576 has share 0.492, 01000 with fitness 64 has share 0.055 and 10011 with fitness 361 '
                      'has share 0.309 of the total 1170; after crossover the new total fitness is 1754 and the best is 729')
    cx, cy, r = 185, 190, 125
    fills = ['#93c5fd', ORANGE, '#d1d5db', '#6ee7b7']
    ang = -90.0
    for i, (ind, f, p) in enumerate(zip(pop, fit, probs)):
        a0 = math.radians(ang)
        ang2 = ang + p * 360
        a1 = math.radians(ang2)
        x0p, y0p = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1p, y1p = cx + r * math.cos(a1), cy + r * math.sin(a1)
        large = 1 if p > 0.5 else 0
        s.path(f'M {cx} {cy} L {x0p:.0f} {y0p:.0f} A {r} {r} 0 {large} 1 {x1p:.0f} {y1p:.0f} Z', INK, width=1.2, fill=fills[i])
        mid = math.radians(ang + p * 180)
        lx, ly = cx + (r + 34) * math.cos(mid), cy + (r + 34) * math.sin(mid)
        s.text(lx, ly - 4, ind, size=13, weight='bold')
        s.text(lx, ly + 13, f'{p:.3f}', size=11, color='#374151')
        ang = ang2
    s.circle(cx, cy, 30, '#ffffff', stroke=INK)
    s.text(cx, cy - 2, 'total', size=11)
    s.text(cx, cy + 13, '1170', size=13, weight='bold')
    # fitness bars on the right
    s.text(610, 46, 'fitness = x squared', size=13, weight='bold')
    for i, (ind, f) in enumerate(zip(pop, fit)):
        y = 66 + i * 40
        s.text(430, y + 16, ind, size=13, weight='bold', anchor='start')
        s.rect(505, y, f / 576 * 190, 24, fills[i], stroke=INK, width=1.2)
        s.text(505 + f / 576 * 190 + 10, y + 16, str(f), size=12, anchor='start')
    s.text(610, 248, 'after one generation: total 1754, best 729', size=13, weight='bold', color='#047857')
    s.text(610, 272, 'children 01100, 11001, 11011, 10000', size=12, color='#374151')
    s.text(610, 296, 'the fittest is picked twice; the weakest not at all', size=12, color='#374151')
    s.text(400, 366, 'chance of being picked = fitness divided by total fitness', size=13, color='#374151')
    s.save('hs-ga-roulette.svg', OUT)


def draw_greedy_ranking():
    """Lesson 03-03: greedy ranks by h only, so Benin (h 370) is taken before Ibadan (h 450) even though reaching Benin cost more."""
    p, c, exp, tr = best_first(MAP, H, 'Lagos', 'Abuja', 'greedy')
    assert p == ['Lagos', 'Benin', 'Lokoja', 'Abuja'] and c == 830 and exp == ['Lagos', 'Benin', 'Lokoja', 'Abuja']
    assert tr[0][2] == [(370, 'Benin'), (450, 'Ibadan')]
    g_benin, g_ibadan = ROADS[('Lagos', 'Benin')], ROADS[('Lagos', 'Ibadan')]
    assert (g_benin, H['Benin']) == (330, 370) and (g_ibadan, H['Ibadan']) == (130, 450)

    s = Svg(720, 330, 'Greedy best-first search ranks the frontier by the heuristic alone, so after Lagos it compares Benin with '
                      'heuristic 370 against Ibadan with heuristic 450 and expands Benin first, even though reaching Benin '
                      'already cost 330 km against 130 km to Ibadan')
    s.text(360, 36, 'f(n) = h(n): rank by the estimate to go, ignore the cost already paid', size=14, weight='bold')
    cards = [('Benin', g_benin, H['Benin'], True), ('Ibadan', g_ibadan, H['Ibadan'], False)]
    for i, (city, g, h, picked) in enumerate(cards):
        x = 36 + i * 360
        fill = '#d1fae5' if picked else '#f3f4f6'
        s.rect(x, 64, 324, 190, fill, stroke=ORANGE if picked else INK, width=2.2 if picked else 1.2)
        s.text(x + 162, 98, city, size=17, weight='bold')
        s.text(x + 162, 126, f'g, cost already paid: {g} km', size=13)
        s.text(x + 162, 150, f'h, straight-line estimate to go: {h}', size=13)
        s.rect(x + 42, 176, h / 500 * 240, 26, ORANGE if picked else '#9ca3af', stroke=INK, width=1.2)
        s.text(x + 50, 224, f'h bar: {h}', size=11, color='#374151', anchor='start')
        s.text(x + 162, 240, 'picked next: smallest h' if picked else 'left waiting on the frontier', size=13,
               weight='bold', color='#047857' if picked else '#6b7280')
    s.text(360, 292, 'the road Benin was reached by cost 330 km, Ibadan’s only 130 km, but greedy never looks at g', size=12, color='#374151')
    s.text(360, 314, 'so it expands Benin first because 370 is smaller than 450', size=12, color='#374151')
    s.save('hs-greedy-ranking.svg', OUT)


def draw_astar_f_bars():
    """Lesson 03-04: after expanding S, A has f = 1 + 4 = 5 and B has f = 4 + 3 = 7, so A* expands A."""
    p, c, exp, tr = best_first(SLIDE_G, SLIDE_H, 'S', 'G', 'astar')
    assert p == ['S', 'A', 'C', 'G'] and c == 6 and exp == ['S', 'A', 'C', 'G']
    assert tr[0][2] == [(5, 'A'), (7, 'B')]
    gA, gB = SLIDE_G['S']['A'], SLIDE_G['S']['B']
    assert (gA, SLIDE_H['A'], gA + SLIDE_H['A']) == (1, 4, 5)
    assert (gB, SLIDE_H['B'], gB + SLIDE_H['B']) == (4, 3, 7)

    s = Svg(720, 320, 'A star ranks by f equals g plus h: after expanding S, node A has cost paid 1 plus heuristic 4 giving f 5, '
                      'while node B has cost paid 4 plus heuristic 3 giving f 7, so A is expanded next even though greedy '
                      'search, ranking by h alone, would take B first')
    s.text(360, 36, 'f(n) = g(n) + h(n) on the frontier after S', size=14, weight='bold')
    x0, unit = 170, 52
    for i, (node, g, h) in enumerate([('A', gA, SLIDE_H['A']), ('B', gB, SLIDE_H['B'])]):
        y = 76 + i * 84
        s.text(x0 - 16, y + 30, node, size=17, weight='bold', anchor='end')
        s.rect(x0, y, g * unit, 42, NODE_FILL, stroke=INK, width=1.2)
        s.text(x0 + g * unit / 2, y + 27, f'g = {g}', size=12, weight='bold')
        s.rect(x0 + g * unit, y, h * unit, 42, ORANGE, stroke=INK, width=1.2)
        s.text(x0 + g * unit + h * unit / 2, y + 27, f'h = {h}', size=12, weight='bold')
        s.text(x0 + (g + h) * unit + 12, y + 27, f'f = {g + h}', size=14, weight='bold', anchor='start')
        if node == 'A':
            s.text(x0 + (g + h) * unit / 2, y + 64, 'lowest f: expand A next', size=12, weight='bold', color='#047857')
    s.rect(x0 - 160, 252, 14, 14, NODE_FILL, stroke=INK)
    s.text(x0 - 140, 264, 'g: cost already paid', size=12, anchor='start')
    s.rect(x0 + 60, 252, 14, 14, ORANGE, stroke=INK)
    s.text(x0 + 80, 264, 'h: estimated cost to go', size=12, anchor='start')
    s.text(360, 300, 'greedy search ranks by h alone and would take B (h 3) before A (h 4)', size=12, color='#374151')
    s.save('hs-astar-f-bars.svg', OUT)


def draw_admissible_bars():
    """Lesson 03-05: straight-line h never exceeds the true cheapest road cost h* to Abuja, for every city."""
    real = true_cost_to('Abuja')
    assert real == {'Lagos': 790, 'Ibadan': 660, 'Benin': 500, 'Akure': 450, 'Ilorin': 520, 'Lokoja': 200, 'Abuja': 0}
    assert all(H[n] <= real[n] for n in MAP)
    order = ['Lagos', 'Ibadan', 'Ilorin', 'Benin', 'Akure', 'Lokoja', 'Abuja']

    s = Svg(760, 370, 'Admissibility on the map: for every city the straight-line heuristic is at or below the true cheapest road '
                      'cost to Abuja: Lagos 525 against 790, Ibadan 450 against 660, Ilorin 300 against 520, Benin 370 against '
                      '500, Akure 360 against 450, Lokoja 165 against 200 and Abuja 0 against 0')
    base, top = 300, 70
    def Y(v):
        return base - v / 790 * (base - top)
    s.line(70, base, 730, base, color=INK, width=1.5)
    for i, city in enumerate(order):
        cx = 105 + i * 94
        for j, (v, fill) in enumerate([(real[city], NODE_FILL), (H[city], ORANGE)]):
            x = cx - 26 + j * 28
            s.rect(x, Y(v), 24, base - Y(v), fill, stroke=INK, width=1.1)
            s.text(x + 12, Y(v) - 6, str(v), size=10)
        s.text(cx, base + 20, city, size=12)
    s.rect(470, 24, 14, 14, NODE_FILL, stroke=INK)
    s.text(490, 36, 'true cheapest road cost', size=12, anchor='start')
    s.rect(470, 46, 14, 14, ORANGE, stroke=INK)
    s.text(490, 58, 'straight-line estimate h', size=12, anchor='start')
    s.text(380, 348, 'every orange bar is at or below its blue bar: h never overestimates', size=13, weight='bold')
    s.save('hs-admissible-bars.svg', OUT)


def draw_consistent_triangle():
    """Lesson 03-05: consistency on Ibadan to Ilorin, and on every directed road."""
    assert H['Ibadan'] == 450 and ROADS[('Ibadan', 'Ilorin')] == 160 and H['Ilorin'] == 300
    assert H['Ibadan'] <= 160 + H['Ilorin'] == 460
    checked = [(a, b, d) for a in MAP for b, d in MAP[a].items()]
    assert len(checked) == 18 and all(H[a] <= d + H[b] for a, b, d in checked)

    s = Svg(720, 330, 'Consistency on the road from Ibadan to Ilorin: the estimate from Ibadan is 450, which is at most the road '
                      'cost 160 plus the estimate from Ilorin 300, giving 460, and the same check passes on all 18 directed roads '
                      'of the map')
    x0, unit = 210, 0.62
    y1, y2 = 84, 176
    s.text(x0 - 16, y1 + 24, 'h(Ibadan)', size=13, weight='bold', anchor='end')
    s.rect(x0, y1, H['Ibadan'] * unit, 38, ORANGE, stroke=INK, width=1.2)
    s.text(x0 + H['Ibadan'] * unit + 10, y1 + 25, '450', size=13, weight='bold', anchor='start')
    s.text(x0 - 16, y2 + 24, 'step + h(Ilorin)', size=13, weight='bold', anchor='end')
    s.rect(x0, y2, 160 * unit, 38, NODE_FILL, stroke=INK, width=1.2)
    s.text(x0 + 160 * unit / 2, y2 + 25, 'road 160', size=12, weight='bold')
    s.rect(x0 + 160 * unit, y2, H['Ilorin'] * unit, 38, ORANGE, stroke=INK, width=1.2)
    s.text(x0 + 160 * unit + H['Ilorin'] * unit / 2, y2 + 25, 'h = 300', size=12, weight='bold')
    s.text(x0 + 460 * unit + 10, y2 + 25, '460', size=13, weight='bold', anchor='start')
    s.text(360, 256, '450 is at most 460, on this road', size=14, weight='bold')
    s.text(360, 282, 'checked both ways on all 9 roads (18 directed checks): every one passes', size=12, color='#374151')
    s.text(360, 306, 'a consistent heuristic is always admissible', size=12, color='#374151')
    s.save('hs-consistent-triangle.svg', OUT)


if __name__ == '__main__':
    d0, e0, e1, e2 = check()
    print(f'8-puzzle deep example: depth {d0}; expanded UCS {e0}, misplaced {e1}, manhattan {e2}')
    check_local()
    map_with_h('hs-map-h.svg', 'The road map with each city labelled by its straight-line distance to Abuja: Lagos 525, Ibadan 450, '
               'Benin 370, Akure 360, Ilorin 300, Lokoja 165, Abuja 0')
    map_with_h('hs-greedy-route.svg', 'Greedy best-first search follows the smallest h: Lagos to Benin to Lokoja to Abuja, 830 km, highlighted',
               highlight=['Lagos', 'Benin', 'Lokoja', 'Abuja'])
    map_with_h('hs-astar-route.svg', 'A star returns Lagos to Ibadan to Akure to Lokoja to Abuja, 790 km, highlighted',
               highlight=['Lagos', 'Ibadan', 'Akure', 'Lokoja', 'Abuja'])
    slide_graph('hs-slide-graph.svg', 'The A star example from the course slides: S to A costs 1, S to B 4, A to C 2, B to C 1, C to G 3, '
                'B to G 6; heuristics S 5, A 4, B 3, C 2, G 0')
    slide_graph('hs-slide-astar.svg', 'A star finds S to A to C to G, cost 6, highlighted', highlight=['S', 'A', 'C', 'G'])
    puzzle('hs-8puzzle-small.svg', 'An 8-puzzle start state 1 2 3, blank 4 6, 7 5 8, next to the goal 1 2 3, 4 5 6, 7 8 blank; '
           'tiles 4, 5 and 8 are out of place and shaded', START8)
    puzzle('hs-8puzzle-deep.svg', 'An 8-puzzle start state 1 3 6, 5 blank 7, 4 8 2, twelve moves from the goal 1 2 3, 4 5 6, 7 8 blank; '
           'the six misplaced tiles are shaded', DEEP8)
    landscape('hs-landscape.svg', 'A one-dimensional landscape over states 0 to 12 with values 2, 4, 6, 5, 4, 4, 4, 7, 9, 11, 10, 8, 6: '
              'a local maximum of 6 at state 2, a flat plateau of 4 at states 4 to 6, and the global maximum 11 at state 9',
              marks=[(2, 'local max'), (5, 'plateau'), (9, 'global max')])
    draw_generate_test()
    draw_beam_levels()
    draw_annealing_curves()
    draw_ga_roulette()
    draw_greedy_ranking()
    draw_astar_f_bars()
    draw_admissible_bars()
    draw_consistent_triangle()
