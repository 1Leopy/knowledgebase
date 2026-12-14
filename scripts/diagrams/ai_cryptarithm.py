"""Draw the cryptarithm diagrams (.05-constraint-satisfaction lessons 02-03) and assert every solution.

    python3 scripts/diagrams/ai_cryptarithm.py      # run from the vault root

The solver works column by column from the right, branching only on the digit
assignments a column still needs, so a dead column is abandoned at once instead of
after trying every assignment of every letter. Every solution, uniqueness count and
quiz answer printed in the two lessons is computed here and asserted before anything
is drawn. Output: artificial-intelligence/images/ca-*.svg.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, ACCENT, FONT, Svg  # noqa: E402
from artificial_intelligence import OUT, ORANGE  # noqa: E402

BLUE = '#dbeafe'
GREEN = '#d1fae5'
YELLOW = '#fde68a'
GREY = '#9ca3af'
ORANGE_DARK = '#b45309'


# ---------- solver: two addends, one result, column by column ----------

def solve(a, b, c, cap=1000):
    """All assignments (distinct digits, no leading zero) with value(a)+value(b)=value(c)."""
    words = [a, b, c]
    leading = {w[0] for w in words}
    maxlen = max(len(w) for w in words)
    cols = []
    for i in range(maxlen):
        cols.append(tuple(w[-1 - i] if i < len(w) else None for w in words))
    sols, assign, used = [], {}, set()

    def rec(col_i, carry):
        if len(sols) >= cap:
            return
        if col_i == maxlen:
            if carry == 0:
                sols.append(dict(assign))
            return
        la, lb, lc = cols[col_i]
        col_letters = []
        for ch in (la, lb, lc):
            if ch is not None and ch not in assign and ch not in col_letters:
                col_letters.append(ch)

        def assign_rec(k):
            if len(sols) >= cap:
                return
            if k == len(col_letters):
                da = assign.get(la, 0) if la else 0
                db = assign.get(lb, 0) if lb else 0
                dc = assign.get(lc, 0) if lc else 0
                total = da + db + carry
                if total % 10 == dc:
                    rec(col_i + 1, total // 10)
                return
            ch = col_letters[k]
            for d in range(1 if ch in leading else 0, 10):
                if d in used:
                    continue
                assign[ch] = d
                used.add(d)
                assign_rec(k + 1)
                del assign[ch]
                used.remove(d)

        assign_rec(0)

    rec(0, 0)
    return sols


def value(word, mapping):
    v = 0
    for ch in word:
        v = v * 10 + mapping[ch]
    return v


def carries_into(a, b, c, mapping):
    """Carry into each column, indexed from the right (index 0 is the units column)."""
    words = [a, b, c]
    maxlen = max(len(w) for w in words)
    out, carry = [], 0
    for i in range(maxlen):
        out.append(carry)
        digits = [mapping[w[-1 - i]] if i < len(w) else 0 for w in words[:2]]
        carry = (digits[0] + digits[1] + carry) // 10
    assert carry == 0
    return out


def expect_unique(a, b, c, mapping, nums):
    sols = solve(a, b, c)
    assert len(sols) == 1, (a, b, c, len(sols))
    assert sols[0] == mapping, (a, b, c, sols[0], mapping)
    got = (value(a, mapping), value(b, mapping), value(c, mapping))
    assert got == nums and nums[0] + nums[1] == nums[2], (a, b, c, got, nums)
    return sols[0]


# ---------- checks: the exam puzzles, the worked examples, the quiz ----------

def check_all():
    assert math.perm(10, 8) == 1814400            # SEND blind assignments in lesson 02
    assert 9 + 9 + 1 == 19                        # largest column total, two addends
    # Lesson 02 worked example and quiz (existing and new).
    expect_unique('SEND', 'MORE', 'MONEY',
                  {'S': 9, 'E': 5, 'N': 6, 'D': 7, 'M': 1, 'O': 0, 'R': 8, 'Y': 2},
                  (9567, 1085, 10652))
    expect_unique('TO', 'GO', 'OUT', {'T': 2, 'O': 1, 'G': 8, 'U': 0}, (21, 81, 102))
    expect_unique('DAM', 'BAD', 'BOMB',
                  {'D': 8, 'A': 6, 'M': 3, 'B': 1, 'O': 0}, (863, 168, 1031))
    expect_unique('APE', 'PIE', 'HEAP',
                  {'A': 5, 'P': 8, 'E': 4, 'I': 7, 'H': 1}, (584, 874, 1458))
    expect_unique('RAY', 'RYE', 'BEER',
                  {'R': 8, 'A': 4, 'Y': 2, 'B': 1, 'E': 6}, (842, 826, 1668))
    expect_unique('AGE', 'GET', 'BETA',
                  {'A': 8, 'G': 4, 'E': 2, 'T': 6, 'B': 1}, (842, 426, 1268))
    # Lesson 03 worked examples, practice puzzle and quiz (existing and new).
    expect_unique('BASE', 'BALL', 'GAMES',
                  {'B': 7, 'A': 4, 'S': 8, 'E': 3, 'L': 5, 'M': 9, 'G': 1},
                  (7483, 7455, 14938))
    expect_unique('RED', 'ROE', 'DEER',
                  {'R': 9, 'E': 8, 'D': 1, 'O': 0}, (981, 908, 1889))
    expect_unique('CROSS', 'ROADS', 'DANGER',
                  {'C': 9, 'R': 6, 'O': 2, 'S': 3, 'A': 5, 'N': 8, 'G': 7, 'E': 4, 'D': 1},
                  (96233, 62513, 158746))
    expect_unique('EAT', 'THAT', 'APPLE',
                  {'E': 8, 'A': 1, 'T': 9, 'H': 2, 'P': 0, 'L': 3}, (819, 9219, 10038))
    expect_unique('PAW', 'PEA', 'WERE',
                  {'P': 8, 'A': 6, 'W': 1, 'E': 7, 'R': 3}, (861, 876, 1737))
    expect_unique('HOW', 'EWE', 'ECHO',
                  {'H': 9, 'O': 5, 'W': 4, 'E': 1, 'C': 0}, (954, 141, 1095))
    expect_unique('BAR', 'CAR', 'CURB',
                  {'B': 8, 'A': 7, 'R': 4, 'C': 1, 'U': 0}, (874, 174, 1048))
    expect_unique('ADD', 'AID', 'ODOR',
                  {'A': 8, 'D': 7, 'I': 3, 'O': 1, 'R': 4}, (877, 837, 1714))
    # Count-the-solutions quiz puzzles.
    two = solve('TWO', 'TWO', 'FOUR')
    assert len(two) == 7 and all(m['F'] == 1 for m in two)
    assert {(value('TWO', m), value('FOUR', m)) for m in two} == {
        (734, 1468), (765, 1530), (836, 1672), (846, 1692),
        (867, 1734), (928, 1856), (938, 1876)}
    sun = solve('SUN', 'SUN', 'MOON')
    assert len(sun) == 3 and all(m['M'] == 1 for m in sun)
    assert {(value('SUN', m), value('MOON', m)) for m in sun} == {
        (720, 1440), (830, 1660), (940, 1880)}
    abba = solve('AB', 'BA', 'CDC')
    assert len(abba) == 6 and all(m['C'] == 1 and m['D'] == 2 for m in abba)
    assert {(value('AB', m), value('BA', m)) for m in abba} == {
        (83, 38), (74, 47), (65, 56), (56, 65), (47, 74), (38, 83)}
    assert 98 + 89 == 187 and 987 + 987 == 1974   # the spot-the-contradiction bounds
    # Sketch fragments: the live carry path in each solution.
    ray = {'R': 8, 'A': 4, 'Y': 2, 'B': 1, 'E': 6}
    assert carries_into('RAY', 'RYE', 'BEER', ray)[:3] == [0, 0, 0]
    bar = {'B': 8, 'A': 7, 'R': 4, 'C': 1, 'U': 0}
    assert carries_into('BAR', 'CAR', 'CURB', bar)[:3] == [0, 0, 1]


# ---------- column-sum pictures ----------

def draw_column_sum(a, b, c, mapping, filename, title):
    sols = solve(a, b, c)
    assert len(sols) == 1 and sols[0] == mapping
    words = [a, b, c]
    cols = max(len(w) for w in words)
    carry_in = carries_into(a, b, c, mapping)      # by column from the right
    step, cellw, cellh = 90, 72, 46
    total = cols * step - (step - cellw)
    width = total + 280
    s = Svg(width, 360, title)
    x0 = (width - total) / 2
    row_y = [74, 128, 198]
    # Carry into each column (named by the column it comes out of), above the column.
    for pos in range(cols):
        from_right = cols - 1 - pos
        if from_right == 0:
            continue
        cx = x0 + pos * step + cellw / 2
        s.text(cx, 52, f'c{from_right} = {carry_in[from_right]}', size=13,
               color=ORANGE_DARK, weight='bold')
        s.line(cx, 64, cx, 70, color=GREY, width=1)
    s.text(x0 - 52, 52, 'carry into', size=12, color='#374151')
    for r, word in enumerate(words):
        offset = cols - len(word)
        for j, ch in enumerate(word):
            x = x0 + (offset + j) * step
            y = row_y[r]
            fill = GREEN if r == 2 else '#ffffff'
            s.rect(x, y, cellw, cellh, fill, stroke=INK, width=1.2)
            s.text(x + cellw / 2, y + 22, ch, size=19, weight='bold')
            s.text(x + cellw / 2, y + 40, mapping[ch], size=11, color=ORANGE_DARK)
        if r == 1:
            s.text(x0 + offset * step - 34, y + 30, '+', size=22, weight='bold')
    s.line(x0 - 44, row_y[1] + cellh + 12, x0 + total + 44, row_y[1] + cellh + 12,
           color=INK, width=2.5)
    # Column checks from the right, over the columns the addends reach.
    checks = []
    for i in range(max(len(a), len(b))):
        parts = []
        for w in (a, b):
            if i < len(w):
                parts.append(str(mapping[w[-1 - i]]))
        if carry_in[i]:
            parts.append(str(carry_in[i]))
        checks.append(f"{' + '.join(parts)} = {sum(int(p) for p in parts)}")
    s.text(width / 2, 282, 'column checks, from the right: ' + ', '.join(checks), size=13)
    s.text(width / 2, 306, f'{value(a, mapping)} + {value(b, mapping)} = {value(c, mapping)}',
           size=15, color='#047857', weight='bold')
    s.text(width / 2, 330, 'each letter keeps the same digit in every row, and no digit is used twice',
           size=12, color='#374151')
    s.save(filename, OUT)


# ---------- search-tree fragment pictures (sketch answers) ----------

def draw_box(s, cx, cy, w, h, lines, fill):
    s.rect(cx - w / 2, cy - h / 2, w, h, fill, stroke=INK, width=1.2)
    y = cy - (len(lines) - 1) * 10 + 4
    for i, line in enumerate(lines):
        s.text(cx, y + i * 20, line, size=12 if w > 200 else 11,
               weight='bold' if i == 0 else 'normal')


def draw_tree_fragment(filename, title, root, level1, level2, captions):
    s = Svg(780, 430, title)
    root_c = (390, 48)
    l1 = [(195, 155), (585, 155)]
    l2 = [(102, 300), (292, 300)]
    s.line(root_c[0], root_c[1] + 32, l1[0][0], l1[0][1] - 42, color=INK, width=1.6)
    s.line(root_c[0], root_c[1] + 32, l1[1][0], l1[1][1] - 42, color=INK, width=1.6)
    s.line(l1[0][0], l1[0][1] + 42, l2[0][0], l2[0][1] - 42, color=INK, width=1.6)
    s.line(l1[0][0], l1[0][1] + 42, l2[1][0], l2[1][1] - 42, color=INK, width=1.6)
    draw_box(s, root_c[0], root_c[1], 310, 64, root, YELLOW)
    for (cx, cy), lines in zip(l1, level1):
        draw_box(s, cx, cy, 310, 84, lines, BLUE)
    for (cx, cy), lines in zip(l2, level2):
        draw_box(s, cx, cy, 185, 84, lines, BLUE)
    s.text(390, 392, captions[0], size=13, weight='bold')
    s.text(390, 416, captions[1], size=13, color='#047857', weight='bold')
    s.save(filename, OUT)


def draw_pictures():
    draw_column_sum('DAM', 'BAD', 'BOMB', {'D': 8, 'A': 6, 'M': 3, 'B': 1, 'O': 0},
                    'ca-dam-bomb.svg',
                    'The solved sum DAM plus BAD equals BOMB as 863 plus 168 equals 1031, '
                    'with each letter paired with its digit and the carry into each column '
                    'written above it.')
    draw_column_sum('EAT', 'THAT', 'APPLE',
                    {'E': 8, 'A': 1, 'T': 9, 'H': 2, 'P': 0, 'L': 3},
                    'ca-eat-that-apple.svg',
                    'The solved sum EAT plus THAT equals APPLE as 819 plus 9219 equals 10038, '
                    'with each letter paired with its digit and the carry into each column '
                    'written above it.')
    draw_tree_fragment(
        'ca-ray-beer-sketch.svg',
        'Answer sketch for the carry-branching tree fragment for RAY plus RYE equals BEER: '
        'the root gives B equals 1, the units branches give R equals Y plus E with no carry '
        'and Y plus E at least 10 with a carry, and the tens branches under no units carry '
        'give E equals A plus Y with no carry and A plus Y at least 10 with a carry.',
        ['RAY + RYE = BEER', 'B = 1, the final carry'],
        [['units, no carry (c1 = 0)', 'Y + E = R', 'so R = Y + E'],
         ['units, carry (c1 = 1)', 'Y + E = R + 10', 'so Y + E is at least 10']],
        [['tens, no carry (c2 = 0)', 'A + Y = E', 'so E = A + Y'],
         ['tens, carry (c2 = 1)', 'A + Y = E + 10', 'so A + Y is at least 10']],
        ['the true path is c1 = 0 then c2 = 0, giving R = Y + E and E = A + Y',
         'full solution: Y = 2, E = 6, A = 4, R = 8, B = 1, so 842 + 826 = 1668'])
    draw_tree_fragment(
        'ca-bar-curb-sketch.svg',
        'Answer sketch for the carry-branching tree fragment for BAR plus CAR equals CURB: '
        'the root gives C equals 1, the units branches give B equals twice R with no carry '
        'and R at least 5 with a carry, and the tens branches under no units carry give '
        'R equals twice A with no carry and A at least 5 with a carry.',
        ['BAR + CAR = CURB', 'C = 1, the final carry'],
        [['units, no carry (c1 = 0)', 'R + R = B', 'so B = 2R'],
         ['units, carry (c1 = 1)', 'R + R = B + 10', 'so R is at least 5']],
        [['tens, no carry (c2 = 0)', 'A + A = R', 'so R = 2A'],
         ['tens, carry (c2 = 1)', 'A + A = R + 10', 'so A is at least 5']],
        ['the true path is c1 = 0 then c2 = 1, giving B = 2R and R = 2A - 10',
         'full solution: R = 4, B = 8, A = 7, C = 1, U = 0, so 874 + 174 = 1048'])


if __name__ == '__main__':
    check_all()
    draw_pictures()
    print('ai_cryptarithm: all checks passed')
