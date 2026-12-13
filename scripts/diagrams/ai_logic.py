"""Draw the logic diagrams (artificial-intelligence/06-logic-and-knowledge) and assert every value and step.

    python3 scripts/diagrams/ai_logic.py      # run from the vault root

Implements a propositional evaluator (truth tables), a finite first-order model checker,
forward chaining over lifted Horn rules, a resolution step checker, unification with the
occurs check, and a depth-first SLD solver, and runs each on the lessons' own examples.
Every truth value, derived fact, resolvent, substitution and answer the lessons print is
computed here and asserted before anything is drawn. Output: artificial-intelligence/images/lg-*.svg.
"""
import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, ACCENT, FONT, Svg  # noqa: E402
from artificial_intelligence import OUT, ORANGE  # noqa: E402

GREY = '#9ca3af'
BLUE = '#dbeafe'
GREEN = '#d1fae5'
RED = '#fee2e2'

# ---------- propositional logic ----------

def ev(f, env):
    if isinstance(f, str):
        return env[f]
    op = f[0]
    if op == 'not':
        return not ev(f[1], env)
    a, b = ev(f[1], env), ev(f[2], env)
    return {'and': a and b, 'or': a or b, 'imp': (not a) or b, 'iff': a == b}[op]


def tt_rows(f, variables):
    return [(dict(zip(variables, vals)), ev(f, dict(zip(variables, vals))))
            for vals in itertools.product([True, False], repeat=len(variables))]


def show(f):
    if isinstance(f, str):
        return f
    sym = {'not': '¬', 'and': '∧', 'or': '∨', 'imp': '→', 'iff': '↔'}
    if f[0] == 'not':
        return '¬' + show(f[1])
    return f'({show(f[1])} {sym[f[0]]} {show(f[2])})'


P, Q, R = 'P', 'Q', 'R'
F1 = ('imp', ('and', P, ('not', Q)), R)                                  # (P ∧ ¬Q) → R
F2 = ('iff', ('not', ('or', P, Q)), ('and', ('not', P), ('not', Q)))     # De Morgan equivalence
F3 = ('imp', ('and', ('imp', P, Q), ('imp', Q, R)), ('imp', P, R))       # transitivity of →
SKETCH1 = ('and', ('imp', P, Q), ('not', Q))

# ---------- first-order model (lesson 02) ----------

PEOPLE = ['Ana', 'Ben', 'Cy', 'Dee']
TALL = {'Ana', 'Ben'}
LOVES = {('Ana', 'Ben'), ('Ben', 'Ana'), ('Ben', 'Cy'), ('Cy', 'Dee'), ('Dee', 'Dee')}
STUDENT = {'Ana', 'Ben'}
GRADUATE = {'Ana', 'Cy'}
TRANSLATIONS = [
    ('Every student in the class passed.', '∀x (Student(x) → Passed(x))'),
    ('Some bird cannot fly.', '∃x (Bird(x) ∧ ¬CanFly(x))'),
    ('Ana loves Ben.', 'Loves(Ana, Ben)'),
]
PEOPLE3 = ['Ada', 'Bob', 'Cid']
LOVES3 = {('Ada', 'Bob'), ('Bob', 'Cid'), ('Cid', 'Ada')}

# ---------- forward chaining (lesson 03) ----------

def match_pat(pat, atom, subst):
    """Match a rule pattern (vars are strings starting with '?') against a ground atom."""
    if len(pat) != len(atom):
        return None
    out = dict(subst)
    for p, a in zip(pat, atom):
        if isinstance(p, str) and p.startswith('?'):
            if p in out and out[p] != a:
                return None
            out[p] = a
        elif p != a:
            return None
    return out


def subst_atom(pat, subst):
    return tuple(subst.get(p, p) for p in pat)


def fc_rounds(facts, rules):
    """Forward chaining to a fixpoint. Returns (rounds, final facts); rounds[i] is the set derived in round i+1."""
    known = set(facts)
    rounds = []
    while True:
        derived = set()
        for premises, head in rules:
            substs = [{}]
            for prem in premises:
                nxt = []
                for s in substs:
                    for fact in known:
                        m = match_pat(prem, fact, s)
                        if m is not None:
                            nxt.append(m)
                substs = nxt
            for s in substs:
                derived.add(subst_atom(head, s))
        new = derived - known
        if not new:
            return rounds, known
        rounds.append(new)
        known |= new


FC_FACTS = {('Student', 'ana'), ('Student', 'ben'), ('Student', 'cy'),
            ('Enrolled', 'ana', 'cs'), ('Enrolled', 'ben', 'cs'), ('Enrolled', 'cy', 'math'),
            ('GoodGrades', 'ana')}
FC_RULES = [((('Student', '?x'), ('Enrolled', '?x', 'cs')), ('Eligible', '?x')),
            ((('Eligible', '?x'), ('GoodGrades', '?x')), ('Scholarship', '?x'))]
FC_QUIZ_FACTS = {('HasTicket', 'sam'), ('HasTicket', 'pat'), ('Student', 'pat'),
                 ('Student', 'kim'), ('Paid', 'pat')}
FC_QUIZ_RULES = [((('HasTicket', '?x'), ('Student', '?x')), ('Admitted', '?x')),
                 ((('Admitted', '?x'), ('Paid', '?x')), ('Contestant', '?x'))]

# ---------- resolution (lesson 03) ----------

def resolve(c1, c2):
    """Resolve two clauses (frozensets of literals like 'P' / '-P') on their single complementary pair."""
    pairs = [lit for lit in c1 if ('-' + lit if not lit.startswith('-') else lit[1:]) in c2]
    assert len(pairs) == 1, (c1, c2, pairs)
    lit = pairs[0]
    comp = lit[1:] if lit.startswith('-') else '-' + lit
    return frozenset((set(c1) | set(c2)) - {lit, comp})


# ---------- unification and SLD (lesson 04) ----------
# Terms: variables are strings starting with an uppercase letter; constants are lowercase
# strings; a compound term is a tuple (functor, arg1, ...). Atoms use the same shape.

def is_var(t):
    return isinstance(t, str) and t[:1].isupper()


def walk(t, subst):
    while is_var(t) and t in subst:
        t = subst[t]
    return t


def occurs(v, t, subst):
    t = walk(t, subst)
    if t == v:
        return True
    if isinstance(t, tuple):
        return any(occurs(v, a, subst) for a in t[1:])
    return False


def unify(a, b, subst=None):
    subst = {} if subst is None else dict(subst)
    a, b = walk(a, subst), walk(b, subst)
    if a == b:
        return subst
    if is_var(a):
        if occurs(a, b, subst):
            return None
        subst[a] = b
        return subst
    if is_var(b):
        if occurs(b, a, subst):
            return None
        subst[b] = a
        return subst
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and a[0] == b[0]:
        for x, y in zip(a[1:], b[1:]):
            subst = unify(x, y, subst)
            if subst is None:
                return None
        return subst
    return None


def render(t, subst=None):
    t = walk(t, subst or {})
    if isinstance(t, tuple):
        return f"{t[0]}({', '.join(render(a, subst) for a in t[1:])})"
    return str(t)


PARENT_FACTS = [('parent', 'ann', 'ben'), ('parent', 'ann', 'cy'), ('parent', 'ben', 'dee'),
                ('parent', 'ben', 'eli'), ('parent', 'cy', 'fay')]
CLAUSES = [
    ((('ancestor', 'X', 'Y')), (('parent', 'X', 'Y'),)),
    ((('ancestor', 'X', 'Y')), (('parent', 'X', 'Z'), ('ancestor', 'Z', 'Y'))),
] + [(f, ()) for f in PARENT_FACTS]
_counter = [0]


def rename_clause(clause):
    _counter[0] += 1
    sfx = str(_counter[0])

    def ren(t):
        if is_var(t):
            return t + '_' + sfx
        if isinstance(t, tuple):
            return (t[0],) + tuple(ren(a) for a in t[1:])
        return t
    head, body = clause
    return ren(head), tuple(ren(g) for g in body)


def solve(goals, subst=None):
    """Depth-first SLD resolution. Yields substitutions (answer bindings) in Prolog order."""
    subst = {} if subst is None else subst
    if not goals:
        yield subst
        return
    goal, rest = goals[0], goals[1:]
    for clause in CLAUSES:
        head, body = rename_clause(clause)
        s = unify(goal, head, subst)
        if s is not None:
            yield from solve(list(body) + list(rest), s)


def answer_values(query_var, solutions):
    return [render(query_var, s) for s in solutions]


# ---------- drawing helpers ----------

def draw_tt_grid(s, x, y, headers, rows, colw=58, rowh=30):
    """rows: list of lists of (text, is_true) cells. Returns the drawn height."""
    for j, htxt in enumerate(headers):
        s.rect(x + j * colw, y, colw - 4, 34, '#e5e7eb', stroke=INK, width=1.1)
        s.text(x + j * colw + colw / 2 - 2, y + 22, htxt, size=12, weight='bold')
    for i, row in enumerate(rows):
        for j, (txt, truth) in enumerate(row):
            fill = GREEN if txt == 'T' else RED if txt == 'F' else '#ffffff'
            s.rect(x + j * colw, y + 38 + i * rowh, colw - 4, rowh - 4, fill, stroke=INK, width=1)
            s.text(x + j * colw + colw / 2 - 2, y + 38 + i * rowh + 20, txt, size=13)
    return 38 + len(rows) * rowh


def tf(v):
    return ('T' if v else 'F', v)


# ---------- lesson 01 checks and pictures ----------

def check_prop():
    rows1 = tt_rows(F1, [P, Q, R])
    assert ev(F1, {'P': True, 'Q': False, 'R': True}) is True
    assert ev(F1, {'P': True, 'Q': False, 'R': False}) is False
    assert sum(v for _, v in rows1) == 7 and len(rows1) == 8
    rows2 = tt_rows(F2, [P, Q])
    assert len(rows2) == 4 and all(v for _, v in rows2)
    assert all(ev(('not', ('or', P, Q)), e) == ev(('and', ('not', P), ('not', Q)), e) for e, _ in rows2)
    rows3 = tt_rows(F3, [P, Q, R])
    assert len(rows3) == 8 and all(v for _, v in rows3)
    assert [v for _, v in tt_rows(('and', P, ('not', P)), [P])] == [False, False]
    assert sum(v for _, v in tt_rows(('or', P, Q), [P, Q])) == 3
    # quiz answers (lesson 01 worked problems)
    assert ev(('imp', ('or', ('not', P), Q), ('not', R)), {'P': False, 'Q': True, 'R': False}) is True
    assert sum(v for _, v in tt_rows(('and', ('or', P, ('not', Q)), R), [P, Q, R])) == 3
    assert all(v for _, v in tt_rows(('or', ('imp', P, Q), ('imp', ('not', P), Q)), [P, Q]))
    only_true = [e for e, v in tt_rows(SKETCH1, [P, Q]) if v]
    assert only_true == [{'P': False, 'Q': False}]


def draw_truth_tables():
    # F1: (P ∧ ¬Q) → R, with intermediate columns
    sub_notq = ('not', Q)
    sub_and = ('and', P, sub_notq)
    headers = ['P', 'Q', 'R', '¬Q', 'P∧¬Q', 'result']
    rows = []
    for env, _ in tt_rows(F1, [P, Q, R]):
        rows.append([tf(env[P]), tf(env[Q]), tf(env[R]), tf(ev(sub_notq, env)), tf(ev(sub_and, env)), tf(ev(F1, env))])
    s = Svg(720, 380, 'Truth table for (P and not Q) implies R over all 8 assignments to P, Q and R: the last column is true '
                      'in 7 rows and false only when P is true, Q is false and R is false, where the antecedent holds but R fails')
    draw_tt_grid(s, 180, 30, headers, rows, colw=62)
    s.text(360, 352, 'true in 7 of the 8 rows; false only for P true, Q false, R false', size=13, weight='bold')
    s.save('lg-tt-f1.svg', OUT)

    # F2: De Morgan equivalence
    left, right = ('not', ('or', P, Q)), ('and', ('not', P), ('not', Q))
    headers2 = ['P', 'Q', 'P∨Q', '¬(P∨Q)', '¬P', '¬Q', '¬P∧¬Q', 'result']
    rows2 = []
    for env, _ in tt_rows(F2, [P, Q]):
        rows2.append([tf(env[P]), tf(env[Q]), tf(ev(('or', P, Q), env)), tf(ev(left, env)),
                      tf(ev(('not', P), env)), tf(ev(('not', Q), env)), tf(ev(right, env)), tf(ev(F2, env))])
    s = Svg(760, 300, 'Truth table for not (P or Q) if and only if not P and not Q over all 4 assignments: the two sides agree '
                      'in every row, so the biconditional is true in all 4 rows and the formulas are equivalent')
    draw_tt_grid(s, 132, 26, headers2, rows2, colw=62)
    s.text(380, 272, 'both sides match in every row: the formulas are equivalent', size=13, weight='bold')
    s.save('lg-tt-equiv.svg', OUT)

    # F3: transitivity tautology
    imp_pq, imp_qr, imp_pr = ('imp', P, Q), ('imp', Q, R), ('imp', P, R)
    both = ('and', imp_pq, imp_qr)
    headers3 = ['P', 'Q', 'R', 'P→Q', 'Q→R', 'both', 'P→R', 'whole']
    rows3 = []
    for env, _ in tt_rows(F3, [P, Q, R]):
        rows3.append([tf(env[P]), tf(env[Q]), tf(env[R]), tf(ev(imp_pq, env)), tf(ev(imp_qr, env)),
                      tf(ev(both, env)), tf(ev(imp_pr, env)), tf(ev(F3, env))])
    s = Svg(720, 360, 'Truth table for (P implies Q) and (Q implies R) implies (P implies R) over all 8 assignments: the final '
                      'column is true in all 8 rows, so the formula is a tautology')
    draw_tt_grid(s, 130, 26, headers3, rows3, colw=58)
    s.text(360, 332, 'true in all 8 rows: a tautology', size=13, weight='bold')
    s.save('lg-tt-taut.svg', OUT)

    # classification: contradiction and contingency side by side
    s = Svg(720, 300, 'Two classifications: P and not P is false in both of its 2 rows, a contradiction, while P or Q is true in '
                      '3 of its 4 rows and false in 1, a contingency')
    draw_tt_grid(s, 40, 40, ['P', '¬P', 'P∧¬P'], [[tf(True), tf(False), tf(False)], [tf(False), tf(True), tf(False)]], colw=62)
    s.text(150, 176, 'P ∧ ¬P: false in both rows (contradiction)', size=12, weight='bold')
    draw_tt_grid(s, 420, 40, ['P', 'Q', 'P∨Q'],
                 [[tf(env[P]), tf(env[Q]), tf(ev(('or', P, Q), env))] for env, _ in tt_rows(('or', P, Q), [P, Q])], colw=62)
    s.text(560, 236, 'P ∨ Q: true in 3 rows, false in 1 (contingency)', size=12, weight='bold')
    s.save('lg-classify.svg', OUT)

    # sketch answer: (P → Q) ∧ ¬Q
    headers5 = ['P', 'Q', 'P→Q', '¬Q', 'whole']
    rows5 = [[tf(env[P]), tf(env[Q]), tf(ev(('imp', P, Q), env)), tf(ev(('not', Q), env)), tf(ev(SKETCH1, env))]
             for env, _ in tt_rows(SKETCH1, [P, Q])]
    s = Svg(620, 280, 'Answer truth table for (P implies Q) and not Q: true only in the last row, where P is false and Q is false')
    draw_tt_grid(s, 160, 26, headers5, rows5, colw=58)
    s.text(310, 252, 'true only when P is false and Q is false', size=13, weight='bold')
    s.save('lg-tt-sketch.svg', OUT)


# ---------- lesson 02 checks and pictures ----------

def check_model():
    assert all((x in TALL) == (x in {'Ana', 'Ben'}) for x in PEOPLE)
    assert not all(x in TALL for x in PEOPLE)                     # ∀x Tall(x) is false
    assert any(x in TALL for x in PEOPLE)                        # ∃x Tall(x) is true
    assert all(any((x, y) in LOVES for y in PEOPLE) for x in PEOPLE)   # ∀x ∃y Loves(x, y) is true
    assert not any(all((x, y) in LOVES for x in PEOPLE) for y in PEOPLE)  # ∃y ∀x Loves(x, y) is false
    witnesses = {x: [y for y in PEOPLE if (x, y) in LOVES] for x in PEOPLE}
    assert witnesses == {'Ana': ['Ben'], 'Ben': ['Ana', 'Cy'], 'Cy': ['Dee'], 'Dee': ['Dee']}
    assert {y: sum(1 for x in PEOPLE if (x, y) in LOVES) for y in PEOPLE} == {'Ana': 1, 'Ben': 1, 'Cy': 1, 'Dee': 2}
    # ground instances of ∀x (Student(x) → Graduate(x))
    inst = {x: ((x in STUDENT) <= (x in GRADUATE)) for x in PEOPLE}
    assert inst == {'Ana': True, 'Ben': False, 'Cy': True, 'Dee': True}
    # quiz sketch domain: 3-cycle
    assert all(any((x, y) in LOVES3 for y in PEOPLE3) for x in PEOPLE3)
    assert not any(all((x, y) in LOVES3 for x in PEOPLE3) for y in PEOPLE3)
    assert [y for x in PEOPLE3 for y in PEOPLE3 if (x, y) in LOVES3] == ['Bob', 'Cid', 'Ada']


def draw_loves_matrix(s, x0, y0, people, loves, cell=54, highlight_first_per_row=False):
    s.text(x0 + 130, y0 - 14, 'loves →', size=12, color='#374151')
    for j, y in enumerate(people):
        s.text(x0 + 90 + j * cell + cell / 2, y0 + 16, y, size=12, weight='bold')
    for i, x in enumerate(people):
        s.text(x0 + 76, y0 + 44 + i * cell + cell / 2 + 5, x, size=12, weight='bold', anchor='end')
        first = next((y for y in people if (x, y) in loves), None) if highlight_first_per_row else None
        for j, y in enumerate(people):
            cx, cy = x0 + 90 + j * cell, y0 + 24 + i * cell
            hit = (x, y) in loves
            s.rect(cx, cy, cell - 5, cell - 5, ORANGE if hit and y == first else BLUE if hit else '#ffffff',
                   stroke=ORANGE if hit and y == first else INK, width=2.6 if hit and y == first else 1.1)
            if hit:
                s.text(cx + cell / 2, cy + cell / 2 + 4, '♥', size=13, color='#9a3412')


def draw_model_pictures():
    s = Svg(760, 380, 'A small model with four people Ana, Ben, Cy and Dee and the loves relation Ana loves Ben, Ben loves Ana '
                      'and Cy, Cy loves Dee and Dee loves Dee, shown as a grid with a filled cell for each true loves statement '
                      'and a tall badge beside Ana and Ben, who are tall')
    for i, x in enumerate(PEOPLE):
        ry = 36 + 24 + i * 62 + 36
        s.text(150, ry, ('★ tall' if x in TALL else 'not tall'), size=12, weight='bold' if x in TALL else 'normal',
               color='#047857' if x in TALL else GREY, anchor='start')
    draw_loves_matrix(s, 300, 36, PEOPLE, LOVES, cell=62)
    s.text(380, 352, '4 people: Ana and Ben are tall; each filled cell is one true Loves statement', size=12, color='#374151')
    s.save('lg-model-matrix.svg', OUT)

    s = Svg(760, 400, 'Quantifier order in the four-person model: every row has a filled loves cell so everyone loves someone is '
                      'true, with the first witness in each row highlighted, while the counts under the columns are 1, 1, 1 and 2, '
                      'so nobody is loved by all four and someone loved by everyone is false')
    draw_loves_matrix(s, 210, 36, PEOPLE, LOVES, cell=62, highlight_first_per_row=True)
    counts = [sum(1 for x in PEOPLE if (x, y) in LOVES) for y in PEOPLE]
    assert counts == [1, 1, 1, 2]
    for j, c in enumerate(counts):
        s.text(210 + 90 + j * 62 + 28, 36 + 24 + 4 * 62 + 22, f'loved by {c}', size=11, color='#374151')
    s.text(380, 372, 'every row has a witness, but no column reaches 4: the two quantifier orders differ', size=13, weight='bold')
    s.save('lg-quantifier-order.svg', OUT)

    s = Svg(720, 330, 'Three English sentences written in first-order logic: every student in the class passed becomes for all x, '
                      'student of x implies passed of x; some bird cannot fly becomes there exists x with bird of x and not '
                      'can-fly of x; Ana loves Ben stays the ground atom Loves(Ana, Ben)')
    for i, (en, fol) in enumerate(TRANSLATIONS):
        y = 30 + i * 96
        s.rect(30, y, 660, 72, BLUE if i == 2 else '#ffffff', stroke=INK, width=1.2)
        s.text(360, y + 28, f'“{en}”', size=15, weight='bold')
        s.text(360, y + 56, fol, size=15, color='#047857')
    s.save('lg-translations.svg', OUT)

    s = Svg(720, 360, 'Ground instances of every student is a graduate over Ana, Ben, Cy and Dee with Student holding for Ana '
                      'and Ben and Graduate holding for Ana and Cy: the Ben instance is false and the other three are true, the '
                      'Cy and Dee instances vacuously because their antecedent is false')
    headers = ['x', 'Student(x)', 'Graduate(x)', 'Student → Grad']
    rows = []
    for x in PEOPLE:
        rows.append([(x, None), tf(x in STUDENT), tf(x in GRADUATE), tf((x in STUDENT) <= (x in GRADUATE))])
    # widen first column handling: first cell text is the person name
    draw_tt_grid(s, 110, 40, headers, rows, colw=118)
    s.text(360, 330, 'Ben is the false instance; the sentence over this domain is false', size=13, weight='bold')
    s.save('lg-ground-instances.svg', OUT)

    s = Svg(620, 330, 'Answer model for the sketch question with Ada, Bob and Cid in a loves cycle Ada loves Bob, Bob loves Cid '
                      'and Cid loves Ada: every row has a witness so everyone loves someone is true, and no column is full so '
                      'someone loved by everyone is false')
    draw_loves_matrix(s, 170, 36, PEOPLE3, LOVES3, cell=66, highlight_first_per_row=True)
    s.text(310, 300, 'everyone loves someone: true. Someone loved by everyone: false.', size=12, weight='bold')
    s.save('lg-model-sketch.svg', OUT)


# ---------- lesson 03 checks and pictures ----------

def check_reasoning():
    rounds, final = fc_rounds(FC_FACTS, FC_RULES)
    assert rounds == [{('Eligible', 'ana'), ('Eligible', 'ben')}, {('Scholarship', 'ana')}]
    assert len(FC_FACTS) == 7 and len(final) == 10 and ('Scholarship', 'ben') not in final
    qrounds, qfinal = fc_rounds(FC_QUIZ_FACTS, FC_QUIZ_RULES)
    assert qrounds == [{('Admitted', 'pat')}, {('Contestant', 'pat')}]
    assert ('Contestant', 'sam') not in qfinal and ('Admitted', 'kim') not in qfinal
    # resolution steps
    assert resolve(frozenset({'-R'}), frozenset({'-P', 'R'})) == frozenset({'-P'})
    assert resolve(frozenset({'-R'}), frozenset({'-Q', 'R'})) == frozenset({'-Q'})
    assert resolve(frozenset({'P', 'Q'}), frozenset({'-P'})) == frozenset({'Q'})
    assert resolve(frozenset({'Q'}), frozenset({'-Q'})) == frozenset()
    assert resolve(frozenset({'P'}), frozenset({'-P', 'Q'})) == frozenset({'Q'})
    return rounds


def draw_proof_tree(s, labels_tree, cx, top):
    """Simple centred tree: node = (text, [children]). Boxes laid out by leaf order."""
    order = []
    def walk_nodes(n, depth):
        order.append((depth, n[0]))
        for c in n[1]:
            walk_nodes(c, depth + 1)
    walk_nodes(labels_tree, 0)
    maxd = max(d for d, _ in order)
    # leaf-count layout
    counter = [0]
    positions = {}
    def layout(n, depth):
        text, kids = n
        if not kids:
            x = counter[0]
            counter[0] += 1
        else:
            xs = [layout(k, depth + 1) for k in kids]
            x = sum(xs) / len(xs)
        positions[id(n)] = (x, depth, text)
        return x
    layout(labels_tree, 0)
    nleaves = counter[0]
    xgap = 190 if nleaves <= 4 else 150
    xy = {}
    for n_id, (x, d, text) in positions.items():
        px = cx + (x - (nleaves - 1) / 2) * xgap
        py = top + d * 92
        xy[n_id] = (px, py)
    # edges by walking the tree again with object identity
    def edges(n):
        text, kids = n
        for k in kids:
            x1, y1 = xy[id(n)]
            x2, y2 = xy[id(k)]
            s.line(x1, y1 + 20, x2, y2 - 20, color=INK, width=1.6)
            edges(k)
    edges(labels_tree)
    for n_id, (px, py) in xy.items():
        text = positions[n_id][2]
        fill = GREEN if text.startswith('✓') else RED if text.startswith('✗') else BLUE
        s.rect(px - 88, py - 20, 176, 40, fill, stroke=INK, width=1.2)
        s.text(px, py + 5, text, size=12, weight='bold')


def draw_reasoning_pictures():
    rounds, final = fc_rounds(FC_FACTS, FC_RULES)
    s = Svg(760, 380, 'Forward chaining in three rounds from seven starting facts about Ana, Ben and Cy: round 1 derives '
                      'Eligible(Ana) and Eligible(Ben), round 2 derives Scholarship(Ana), and round 3 derives nothing new so '
                      'the process stops with ten facts and no Scholarship(Ben)')
    cols = [('start facts (7)', sorted(render(f) for f in FC_FACTS)),
            ('round 1 derives', sorted(render(f) for f in rounds[0])),
            ('round 2 derives', sorted(render(f) for f in rounds[1])),
            ('round 3', ['nothing new', 'stop: 10 facts'])]
    for i, (head, items) in enumerate(cols):
        x = 16 + i * 192
        s.rect(x, 60, 176, 210, GREEN if i in (1, 2) else BLUE, stroke=INK, width=1.2)
        s.text(x + 88, 44, head, size=13, weight='bold')
        for j, it in enumerate(items):
            s.text(x + 88, 92 + j * 22, it, size=11.5)
        if i < 3:
            s.line(x + 180, 160, x + 190, 160, color=INK, width=2)
    s.text(380, 316, 'Eligible(Cy) never appears: Cy is in Math, not CS, so Scholarship(Cy) is never derived', size=12, color='#374151')
    s.text(380, 342, 'Scholarship(Ben) is not derived either: Ben has no GoodGrades fact', size=12, color='#374151')
    s.save('lg-fc-rounds.svg', OUT)

    s = Svg(720, 300, 'A modus ponens chain as a proof tree: from the facts P and P implies Q derive Q, then with Q implies R '
                      'derive R at the root; every step is one modus ponens application')
    tree = ('✓ R', [('Q', [('✓ P', []), ('P → Q', [])]), ('Q → R', [])])
    draw_proof_tree(s, tree, 360, 44)
    s.text(360, 272, 'read bottom to top: each internal node follows from its children by modus ponens', size=12, color='#374151')
    s.save('lg-mp-chain.svg', OUT)

    s = Svg(720, 330, 'Backward chaining for the query Scholarship(Ana): the goal reduces by the scholarship rule to '
                      'Eligible(Ana) and GoodGrades(Ana), the second is a fact, and Eligible(Ana) reduces by the eligibility '
                      'rule to Student(Ana) and Enrolled(Ana, CS), both facts, so the query succeeds')
    tree2 = ('✓ Scholarship(ana)', [('GoodGrades(ana) ✓', []),
                                     ('Eligible(ana) ✓', [('Student(ana) ✓', []), ('Enrolled(ana, cs) ✓', [])])])
    draw_proof_tree(s, tree2, 360, 44)
    s.text(360, 300, 'goals are proved top-down; leaves marked ✓ are facts in the knowledge base', size=12, color='#374151')
    s.save('lg-backward-proof.svg', OUT)

    s = Svg(720, 410, 'Resolution refutation of P or Q, not P or R, not Q or R together with not R: resolving not R with each '
                      'R clause gives not P and not Q, resolving not P with P or Q gives Q, and Q with not Q gives the empty '
                      'clause, so the four clauses cannot all be true')
    layout_boxes = [
        (90, 36, 150, 40, '{P, Q}'), (285, 36, 150, 40, '{¬P, R}'), (480, 36, 150, 40, '{¬Q, R}'),
        (285, 120, 150, 40, '{¬R}'), (190, 204, 150, 40, '{¬P}'), (390, 204, 150, 40, '{¬Q}'),
        (290, 288, 150, 40, '{Q}'), (290, 340, 170, 40, '{ } empty clause'),
    ]
    # widen canvas use via direct labels instead of boxes list above
    for (x, y, w, h, txt) in layout_boxes:
        fill = RED if 'empty' in txt else BLUE
        s.rect(x, y, w, h, fill, stroke=INK, width=1.3)
        s.text(x + w / 2, y + 26, txt, size=13, weight='bold')
    def edge(x1, y1, x2, y2):
        s.line(x1, y1, x2, y2, color=INK, width=1.6)
    edge(360, 160, 300, 200)   # notR + notP,R -> notP (approx)
    edge(510, 76, 470, 200)
    edge(360, 160, 450, 200)
    edge(165, 76, 240, 200)
    edge(380, 244, 360, 284)
    edge(465, 244, 395, 284)
    edge(365, 328, 368, 336)
    s.text(630, 216, 'resolve on R', size=11, color='#374151')
    s.text(630, 300, 'resolve on P, then Q', size=11, color='#374151')
    s.save('lg-resolution.svg', OUT)

    s = Svg(620, 300, 'Answer resolution for the clauses P, not P or Q, and not Q: resolving P with not P or Q on P gives Q, '
                      'and resolving Q with not Q gives the empty clause, so the three clauses cannot all be true')
    sketch_boxes = [
        (70, 36, 140, 40, '{P}'), (250, 36, 170, 40, '{¬P, Q}'), (460, 36, 130, 40, '{¬Q}'),
        (210, 150, 170, 40, '{Q}'), (210, 230, 190, 40, '{ } empty clause'),
    ]
    for (x, y, w, h, txt) in sketch_boxes:
        s.rect(x, y, w, h, RED if 'empty' in txt else BLUE, stroke=INK, width=1.3)
        s.text(x + w / 2, y + 26, txt, size=13, weight='bold')
    s.line(160, 76, 260, 146, color=INK, width=1.6)
    s.line(320, 76, 320, 146, color=INK, width=1.6)
    s.line(295, 190, 298, 226, color=INK, width=1.6)
    s.line(480, 76, 360, 226, color=INK, width=1.4)
    s.text(310, 282, 'resolve on P, then on Q', size=12, color='#374151')
    s.save('lg-resolution-sketch.svg', OUT)


# ---------- lesson 04 checks and pictures ----------

def check_logic_programming():
    s1 = unify(('parent', 'X', 'Y'), ('parent', 'ann', 'ben'))
    assert s1 == {'X': 'ann', 'Y': 'ben'}
    assert unify(('loves', 'X', 'X'), ('loves', 'ann', 'bob')) is None
    assert unify('X', ('father', 'X')) is None                      # occurs check
    s3 = unify(('parent', 'X', ('parent', 'Y', 'Z')), ('parent', ('father', 'ann'), ('parent', 'bob', 'cy')))
    assert s3 == {'X': ('father', 'ann'), 'Y': 'bob', 'Z': 'cy'}
    assert render(('parent', 'X', ('parent', 'Y', 'Z')), s3) == 'parent(father(ann), parent(bob, cy))'
    # SLD answers, in Prolog (depth-first, clause) order
    q1 = list(solve([('ancestor', 'ann', 'Who')]))
    assert answer_values('Who', q1) == ['ben', 'cy', 'dee', 'eli', 'fay']
    q2 = list(solve([('ancestor', 'Who', 'dee')]))
    assert answer_values('Who', q2) == ['ben', 'ann']
    assert list(solve([('ancestor', 'dee', 'ann')])) == []
    assert list(solve([('ancestor', 'cy', 'dee')])) == []
    assert list(solve([('ancestor', 'ann', 'dee')])) != []
    q3 = list(solve([('ancestor', 'cy', 'Who')]))
    assert answer_values('Who', q3) == ['fay']
    return q1


def draw_logic_programming_pictures():
    s3 = unify(('parent', 'X', ('parent', 'Y', 'Z')), ('parent', ('father', 'ann'), ('parent', 'bob', 'cy')))
    assert s3 == {'X': ('father', 'ann'), 'Y': 'bob', 'Z': 'cy'}
    s = Svg(720, 330, 'Unifying parent(X, parent(Y, Z)) with parent(father(ann), parent(bob, cy)) gives the most general '
                      'substitution X is father(ann), Y is bob and Z is cy, after which both atoms become '
                      'parent(father(ann), parent(bob, cy))')
    s.rect(60, 36, 280, 48, BLUE, stroke=INK, width=1.3)
    s.text(200, 66, 'parent(X, parent(Y, Z))', size=15, weight='bold')
    s.rect(380, 36, 300, 48, BLUE, stroke=INK, width=1.3)
    s.text(530, 66, 'parent(father(ann), parent(bob, cy))', size=14, weight='bold')
    s.line(360, 84, 360, 112, color=INK, width=2)
    subs = [('X', 'father(ann)'), ('Y', 'bob'), ('Z', 'cy')]
    for i, (v, val) in enumerate(subs):
        y = 132 + i * 52
        s.rect(190, y, 340, 40, GREEN, stroke=INK, width=1.2)
        s.text(360, y + 26, f'{v} = {val}', size=15, weight='bold')
    s.text(360, 306, 'apply the substitution to both sides: they become identical', size=12, color='#374151')
    s.save('lg-unify.svg', OUT)

    assert list(solve([('ancestor', 'cy', 'dee')])) == []
    assert len(list(solve([('ancestor', 'ann', 'dee')]))) >= 1
    assert answer_values('Who', list(solve([('ancestor', 'ann', 'Who')]))) == ['ben', 'cy', 'dee', 'eli', 'fay']
    s = Svg(760, 420, 'SLD search tree for the query ancestor(ann, dee): the direct-parent rule fails, the transitive rule binds '
                      'Z to ben and then parent(ben, dee) succeeds, while the branch through Cy reaches no parent of Dee and '
                      'fails, so the query succeeds through Ben')
    tree = ('ancestor(ann, dee) ✓',
            [('rule 1: parent(ann, dee) ✗', []),
             ('rule 2: parent(ann, Z), ancestor(Z, dee)',
              [('Z = ben: ancestor(ben, dee) ✓', [('parent(ben, dee) ✓', [])]),
               ('Z = cy: ancestor(cy, dee) ✗', [('no parent of dee under cy', [])])])])
    # custom centred layout for this wide tree
    labels = [
        (380, 40, 'ancestor(ann, dee) ✓', GREEN),
        (170, 120, 'rule 1: parent(ann, dee) ✗', RED),
        (570, 120, 'rule 2: parent(ann, Z), ancestor(Z, dee)', BLUE),
        (400, 210, 'Z = ben: ancestor(ben, dee) ✓', GREEN),
        (640, 210, 'Z = cy: ancestor(cy, dee) ✗', RED),
        (400, 290, 'parent(ben, dee) ✓', GREEN),
        (640, 290, 'no route to dee', RED),
    ]
    edges = [(380, 62, 220, 102), (380, 62, 540, 102), (570, 142, 430, 186), (570, 142, 630, 186),
             (400, 232, 400, 266), (640, 232, 640, 266)]
    for x1, y1, x2, y2 in edges:
        s.line(x1, y1, x2, y2, color=INK, width=1.6)
    for (x, y, txt, fill) in labels:
        w = 250 if len(txt) > 30 else 200
        s.rect(x - w / 2, y - 20, w, 40, fill, stroke=INK, width=1.2)
        s.text(x, y + 5, txt, size=11.5, weight='bold')
    s.text(380, 356, 'depth-first: the first rule is tried first, backtracking finds rule 2 through Ben', size=12, color='#374151')
    s.text(380, 382, 'the Cy branch fails because nobody under Cy is a parent of Dee', size=12, color='#374151')
    s.save('lg-sld-tree.svg', OUT)

    assert answer_values('Who', list(solve([('ancestor', 'cy', 'Who')]))) == ['fay']
    assert list(solve([('ancestor', 'fay', 'dee')])) == []
    s = Svg(700, 340, 'Answer SLD tree for the sketch query ancestor(cy, Who): the direct rule gives Who is fay from '
                      'parent(cy, fay), and the transitive rule through fay dead-ends because fay is a parent of nobody, so '
                      'fay is the only answer')
    labels2 = [
        (350, 40, 'ancestor(cy, Who)', BLUE),
        (170, 120, 'rule 1: Who = fay ✓', GREEN),
        (510, 120, 'rule 2: parent(cy, Z), ancestor(Z, Who)', BLUE),
        (510, 205, 'Z = fay: ancestor(fay, Who) ✗', RED),
    ]
    for x1, y1, x2, y2 in [(350, 62, 220, 96), (350, 62, 500, 96), (510, 142, 510, 181)]:
        s.line(x1, y1, x2, y2, color=INK, width=1.6)
    for (x, y, txt, fill) in labels2:
        w = 300 if len(txt) > 34 else 210
        s.rect(x - w / 2, y - 20, w, 40, fill, stroke=INK, width=1.2)
        s.text(x, y + 5, txt, size=11.5, weight='bold')
    s.text(350, 268, 'only answer: Who = fay', size=13, weight='bold', color='#047857')
    s.text(350, 294, 'fay is a parent of nobody, so the transitive branch cannot succeed', size=12, color='#374151')
    s.save('lg-sld-sketch.svg', OUT)


def draw_answers_order():
    """Lesson 04: answers to ancestor(ann, Who) in depth-first clause order."""
    answers = answer_values('Who', list(solve([('ancestor', 'ann', 'Who')])))
    assert answers == ['ben', 'cy', 'dee', 'eli', 'fay']
    s = Svg(720, 270, 'Answers to the query ancestor(ann, Who) in the order depth-first search finds them: ben and cy by the '
                      'direct parent rule first, then dee and eli through Ben by the transitive rule, then fay through Cy')
    notes = [('ben', 'direct parent'), ('cy', 'direct parent'), ('dee', 'via ben'),
             ('eli', 'via ben'), ('fay', 'via cy')]
    for i, (ans, via) in enumerate(notes):
        assert ans == answers[i]
        x = 30 + i * 138
        s.rect(x, 70, 122, 64, GREEN, stroke=INK, width=1.3)
        s.text(x + 61, 100, ans, size=17, weight='bold')
        s.text(x + 61, 124, via, size=11, color='#374151')
        if i < 4:
            s.line(x + 126, 102, x + 136, 102, color=INK, width=2)
    s.text(360, 176, 'depth-first, clauses tried in program order: direct answers come before grandchild answers', size=12, color='#374151')
    s.text(360, 204, 'then the transitive rule expands through Ben, then through Cy', size=12, color='#374151')
    s.text(360, 240, 'Who = ben, cy, dee, eli, fay, in that order', size=13, weight='bold')
    s.save('lg-answers-order.svg', OUT)


def draw_mp_rule_and_fc_match():
    """Lesson 03 teaching bites: the modus ponens rule form, and one forward-chaining match."""
    # MP soundness: in every assignment where P and P->Q are both true, Q is true.
    sound_rows = [e for e in ({'P': p, 'Q': q} for p in (True, False) for q in (True, False))
                  if e['P'] and ev(('imp', P, Q), e)]
    assert sound_rows == [{'P': True, 'Q': True}]
    assert all(e['Q'] for e in sound_rows)
    s = Svg(620, 240, 'The modus ponens rule: from the premise P and the implication P implies Q, conclude Q; in the only '
                      'assignment where both premises hold, P true and Q true, the conclusion Q holds as well')
    s.rect(60, 30, 170, 44, BLUE, stroke=INK, width=1.3)
    s.text(145, 58, 'P (fact)', size=14, weight='bold')
    s.rect(390, 30, 170, 44, BLUE, stroke=INK, width=1.3)
    s.text(475, 58, 'P → Q (rule)', size=14, weight='bold')
    s.line(145, 74, 290, 128, color=INK, width=2)
    s.line(475, 74, 330, 128, color=INK, width=2)
    s.rect(225, 132, 170, 44, GREEN, stroke=INK, width=1.4)
    s.text(310, 160, 'Q (conclusion)', size=14, weight='bold')
    s.text(310, 212, 'sound: whenever both premises hold, the conclusion holds', size=12, color='#374151')
    s.save('lg-mp-rule.svg', OUT)

    rounds, final = fc_rounds(FC_FACTS, FC_RULES)
    assert ('Eligible', 'ana') in rounds[0] and ('Student', 'ana') in FC_FACTS and ('Enrolled', 'ana', 'cs') in FC_FACTS
    s = Svg(700, 260, 'One forward chaining match: the facts Student(ana) and Enrolled(ana, cs) match the eligibility rule with '
                      'x bound to ana, deriving Eligible(ana); Cy is enrolled in math instead, so no such fact is derived for Cy')
    s.rect(30, 36, 300, 44, BLUE, stroke=INK, width=1.3)
    s.text(180, 64, 'Student(ana)', size=14, weight='bold')
    s.rect(30, 96, 300, 44, BLUE, stroke=INK, width=1.3)
    s.text(180, 124, 'Enrolled(ana, cs)', size=14, weight='bold')
    s.rect(400, 66, 270, 44, GREEN, stroke=INK, width=1.3)
    s.text(535, 94, 'Eligible(ana)', size=14, weight='bold')
    s.line(330, 88, 395, 84, color=INK, width=2)
    s.text(360, 76, 'x = ana', size=11, color='#374151')
    s.text(350, 196, 'rule: Student(x) ∧ Enrolled(x, cs) → Eligible(x)', size=13, weight='bold')
    s.text(350, 222, 'Cy is enrolled in math, not cs, so Eligible(cy) is never derived', size=12, color='#374151')
    s.save('lg-fc-match.svg', OUT)


def solve_clauses(clauses, goals, subst=None):
    """Goal-directed search over an explicitly given clause set (the lesson-05/06 generalisation of solve())."""
    subst = {} if subst is None else subst
    if not goals:
        yield subst
        return
    goal, rest = goals[0], goals[1:]
    if goal and goal[0] == 'neq':
        a, b = walk(goal[1], subst), walk(goal[2], subst)
        if a != b:
            yield from solve_clauses(clauses, rest, subst)
        return
    counter = [0]

    def rename(clause):
        counter[0] += 1
        sfx = f'_{counter[0]}'

        def ren(t):
            if is_var(t):
                return t + sfx
            if isinstance(t, tuple):
                return (t[0],) + tuple(ren(x) for x in t[1:])
            return t
        head, body = clause
        return ren(head), tuple(ren(g) for g in body)

    for clause in clauses:
        head, body = rename(clause)
        s = unify(goal, head, subst)
        if s is not None:
            yield from solve_clauses(clauses, list(body) + list(rest), s)


# ---------- lesson 06/05 Prolog traces: append and member ----------

def app_trace(a, b):
    """Call sequence of the two append clauses on ground lists a and b. Returns list of (a-part, b) calls."""
    calls = []
    def go(xs):
        calls.append((list(xs), list(b)))
        if not xs:
            return list(b)
        return [xs[0]] + go(xs[1:])
    result = go(a)
    return calls, result


def member_answers(x, lst):
    """Answers of member(X, lst) under the two member clauses, in search order (duplicates kept)."""
    out = []
    def go(xs):
        if not xs:
            return
        if xs[0] == x:
            out.append(xs[0])
        go(xs[1:])
    go(lst)
    return out


def check_prolog_lists():
    calls, result = app_trace([1, 2], [3])
    assert calls == [([1, 2], [3]), ([2], [3]), ([], [3])] and result == [1, 2, 3]
    assert app_trace([], [3, 4])[1] == [3, 4] and app_trace([1], [])[1] == [1]
    assert member_answers('b', ['a', 'b', 'c', 'b']) == ['b', 'b']
    assert member_answers('z', ['a', 'b']) == []
    # ancestor answers reused from lesson 04, asserted against the lesson-05 Prolog clauses
    prolog_family = [
        ((('ancestor', 'X', 'Y')), (('parent', 'X', 'Y'),)),
        ((('ancestor', 'X', 'Y')), (('parent', 'X', 'Z'), ('ancestor', 'Z', 'Y'))),
    ] + [(f, ()) for f in PARENT_FACTS]
    assert answer_values('Who', list(solve_clauses(prolog_family, [('ancestor', 'ann', 'Who')]))) == ['ben', 'cy', 'dee', 'eli', 'fay']
    assert list(solve_clauses(prolog_family, [('ancestor', 'dee', 'ann')])) == []
    assert answer_values('Who', list(solve_clauses(prolog_family, [('ancestor', 'ben', 'Who')]))) == ['dee', 'eli']
    return calls, result


def draw_prolog_pictures():
    assert list(solve([('ancestor', 'cy', 'dee')])) == [] and len(list(solve([('ancestor', 'ann', 'dee')]))) >= 1
    s = Svg(740, 360, 'A Prolog trace for the query ancestor(ann, dee): trying the direct parent rule fails, then the transitive '
                      'rule binds Z to ben and parent(ben, dee) succeeds, so the query answers true')
    labels = [
        (370, 42, '?- ancestor(ann, dee).', BLUE),
        (180, 124, 'rule 1: parent(ann, dee)?  no', RED),
        (560, 124, 'rule 2: parent(ann, Z), Z = ben', BLUE),
        (560, 208, '?- parent(ben, dee).  yes', GREEN),
    ]
    for x1, y1, x2, y2 in [(370, 64, 240, 100), (370, 64, 530, 100), (560, 146, 560, 184)]:
        s.line(x1, y1, x2, y2, color=INK, width=1.6)
    for (x, y, txt, fill) in labels:
        w = 280 if len(txt) > 30 else 220
        s.rect(x - w / 2, y - 20, w, 40, fill, stroke=INK, width=1.2)
        s.text(x, y + 5, txt, size=12, weight='bold')
    s.text(370, 272, 'true — found through ben, exactly as in the Python simulator of lesson 04', size=12, color='#374151')
    s.text(370, 298, '; would ask for the next proof on backtracking', size=12, color='#374151')
    s.save('lg-prolog-trace.svg', OUT)

    calls, result = app_trace([1, 2], [3])
    assert result == [1, 2, 3]
    s = Svg(720, 360, 'The recursion of append([1, 2], [3], R): the recursive clause peels off 1 then 2, the base clause '
                      'returns [3], and the partial results [2, 3] then [1, 2, 3] are built on the way back up')
    steps = [
        '?- append([1, 2], [3], R)',
        'R = [1 | R1], goal append([2], [3], R1)',
        'R1 = [2 | R2], goal append([], [3], R2)',
        'base clause: R2 = [3]',
        'unwind: R1 = [2, 3], then R = [1, 2, 3]',
    ]
    for i, txt in enumerate(steps):
        y = 36 + i * 58
        s.rect(120, y, 480, 40, GREEN if i == len(steps) - 1 else BLUE, stroke=INK, width=1.2)
        s.text(360, y + 26, txt, size=13, weight='bold')
        if i < len(steps) - 1:
            s.line(360, y + 40, 360, y + 58, color=INK, width=1.6)
    s.save('lg-prolog-append.svg', OUT)


# ---------- lesson 06/06 applications: definite-clause grammar and logic database ----------

GRAMMAR = {
    's': [['np', 'vp']],
    'np': [['det', 'n'], ['name']],
    'vp': [['v', 'np'], ['vi']],
    'det': [['the'], ['a']],
    'n': [['cat'], ['dog']],
    'name': [['ana'], ['ben']],
    'v': [['loves']],
    'vi': [['sleeps'], ['runs']],
}


def dcg_parse(words, grammar=GRAMMAR):
    """All parses of words under a small definite-clause grammar. Returns list of parse trees."""
    def parse_cat(cat, ws):
        if cat not in grammar:
            return [((cat, ()), ws[1:])] if ws and ws[0] == cat else []
        out = []
        for prod in grammar[cat]:
            def rec(i, rest, acc):
                if i == len(prod):
                    return [(acc, rest)]
                res = []
                for tree, rest2 in parse_cat(prod[i], rest):
                    res += rec(i + 1, rest2, acc + [tree])
                return res
            for children, rest in rec(0, ws, []):
                out.append(((cat, tuple(children)), rest))
        return out
    return [tree for tree, rest in parse_cat('s', list(words)) if rest == []]


def tree_lines(tree, depth=0):
    cat, kids = tree
    lines = [('  ' * depth + cat, depth)]
    for k in kids:
        if isinstance(k, tuple):
            lines += tree_lines(k, depth + 1)
        else:
            lines.append(('  ' * (depth + 1) + k, depth + 1))
    return lines


DB_CLAUSES = [
    ((('senior', 'M', 'E')), (('manages', 'M', 'E'), ('employee', 'E', 'eng'))),
    ((('colleague', 'X', 'Y')), (('employee', 'X', 'D'), ('employee', 'Y', 'D'), ('neq', 'X', 'Y'))),
] + [(('employee', n, d), ()) for n, d in
     [('ana', 'sales'), ('ben', 'sales'), ('cy', 'eng'), ('dee', 'eng'), ('eli', 'ops')]] + \
    [(('manages', m, e), ()) for m, e in
     [('ana', 'ben'), ('ana', 'cy'), ('cy', 'dee'), ('cy', 'eli')]]


def check_applications():
    p1 = dcg_parse(['the', 'cat', 'sleeps'])
    assert len(p1) == 1 and p1[0] == ('s', (('np', (('det', (('the', ()),)), ('n', (('cat', ()),)))),
                                       ('vp', (('vi', (('sleeps', ()),)),))))
    p2 = dcg_parse(['ana', 'loves', 'ben'])
    assert len(p2) == 1 and [t.strip() for t, _ in tree_lines(p2[0])] == \
        ['s', 'np', 'name', 'ana', 'vp', 'v', 'loves', 'np', 'name', 'ben']
    assert dcg_parse(['the', 'ana', 'sleeps']) == []
    assert len(dcg_parse(['a', 'dog', 'runs'])) == 1
    assert answer_values('Who', list(solve_clauses(DB_CLAUSES, [('employee', 'Who', 'eng')]))) == ['cy', 'dee']
    assert answer_values('Who', list(solve_clauses(DB_CLAUSES, [('manages', 'ana', 'Who')]))) == ['ben', 'cy']
    assert answer_values('Who', list(solve_clauses(DB_CLAUSES, [('senior', 'ana', 'Who')]))) == ['cy']
    assert answer_values('Who', list(solve_clauses(DB_CLAUSES, [('colleague', 'ana', 'Who')]))) == ['ben']
    assert answer_values('Who', list(solve_clauses(DB_CLAUSES, [('colleague', 'cy', 'Who')]))) == ['dee']
    return p1[0], p2[0]


def draw_application_pictures():
    tree, _ = check_applications()
    s = Svg(720, 380, 'A parse tree for the sentence the cat sleeps under the grammar: the sentence splits into a noun phrase '
                      'the cat and a verb phrase sleeps, with each word at a leaf')
    lines = tree_lines(tree)
    for i, (txt, depth) in enumerate(lines):
        y = 36 + i * 34
        x = 120 + depth * 110
        leaf = depth == max(d for _, d in lines)
        s.rect(x, y - 14, 150 if depth == 0 else 130, 28, GREEN if leaf else BLUE, stroke=INK, width=1.1)
        s.text(x + 65, y + 5, txt.strip(), size=13, weight='bold')
        if i > 0:
            pass
    s.text(360, 356, 'the cat sleeps: one parse, no other tree fits', size=13, weight='bold')
    s.save('lg-dcg-parse.svg', OUT)

    s = Svg(760, 360, 'A small logic database: five employees and four manages facts as tables, with the query senior(ana, Who) '
                      'joining manages to engineering employees to give the single answer Who is cy')
    for title, x, rows in [
        ('employee(E, D)', 40, ['ana, sales', 'ben, sales', 'cy, eng', 'dee, eng', 'eli, ops']),
        ('manages(M, E)', 300, ['ana, ben', 'ana, cy', 'cy, dee', 'cy, eli']),
    ]:
        s.rect(x, 44, 220, 196, BLUE, stroke=INK, width=1.2)
        s.text(x + 110, 68, title, size=13, weight='bold')
        for j, r in enumerate(rows):
            s.text(x + 110, 98 + j * 26, r, size=12)
    s.rect(560, 44, 170, 110, GREEN, stroke=INK, width=1.3)
    s.text(645, 72, 'senior(ana, Who)', size=13, weight='bold')
    s.text(645, 100, '?- answer: Who = cy', size=12)
    s.text(645, 126, 'ben is sales, excluded', size=11, color='#374151')
    s.line(520, 120, 556, 104, color=INK, width=1.8)
    s.text(380, 282, 'a join: manages picks ana’s two reports, the eng test keeps only cy', size=12, color='#374151')
    s.text(380, 308, 'the same search as lesson 04, over database-shaped clauses', size=12, color='#374151')
    s.save('lg-logic-db.svg', OUT)


# ---------- lesson 06/07 Lisp subset evaluator ----------

def lisp_tokenize(src):
    import re
    return re.findall(r"\(|\)|'|[^\s()']+", src)


def lisp_parse(tokens):
    import re
    pos = [0]

    def parse_one():
        tok = tokens[pos[0]]
        pos[0] += 1
        if tok == '(':
            out = []
            while tokens[pos[0]] != ')':
                out.append(parse_one())
            pos[0] += 1
            return out
        if tok == "'":
            return ['quote', parse_one()]
        return int(tok) if re.fullmatch(r'-?\d+', tok) else tok
    return parse_one()


def lisp_ev(expr, env):
    if isinstance(expr, int):
        return expr
    if isinstance(expr, str):
        return True if expr == 't' else env[expr]
    if not expr:
        return []
    head = expr[0]
    if head == 'quote':
        return expr[1]
    if head == 'if':
        cond = lisp_ev(expr[1], env)
        truthy = cond is not False and cond != []
        return lisp_ev(expr[2], env) if truthy else (lisp_ev(expr[3], env) if len(expr) > 3 else [])
    if head == 'progn':
        val = []
        for e in expr[1:]:
            val = lisp_ev(e, env)
        return val
    if head == 'lambda':
        return ['closure', expr[1], expr[2], dict(env)]
    if head == 'defun':
        env[expr[1]] = ['closure', expr[2], expr[3], env]
        return expr[1]
    if head == 'cons':
        return [lisp_ev(expr[1], env)] + list(lisp_ev(expr[2], env))
    if head == 'car':
        return lisp_ev(expr[1], env)[0]
    if head == 'cdr':
        return lisp_ev(expr[1], env)[1:]
    if head == 'list':
        return [lisp_ev(e, env) for e in expr[1:]]
    if head == 'null':
        return lisp_ev(expr[1], env) == []
    if head == 'eq':
        return lisp_ev(expr[1], env) == lisp_ev(expr[2], env)
    if head == '+':
        return sum(lisp_ev(e, env) for e in expr[1:])
    if head == 'or':
        for e in expr[1:]:
            v = lisp_ev(e, env)
            if v is not False and v != []:
                return True
        return False
    fn = lisp_ev(head, env) if isinstance(head, list) else env[head]
    params, body, captured = fn[1], fn[2], fn[3]
    call_env = dict(captured)
    for p, a in zip(params, expr[1:]):
        call_env[p] = lisp_ev(a, env)
    return lisp_ev(body, call_env)


def lisp_render(v):
    if v is True:
        return 't'
    if v is False or v == []:
        return '()'
    if isinstance(v, list):
        return '(' + ' '.join(lisp_render(x) for x in v) + ')'
    return str(v)


def lisp_run(src, env):
    return lisp_ev(lisp_parse(lisp_tokenize(src)), env)


def length_trace(xs):
    """Recursive calls of the lesson's my-length on xs: (argument lists in call order, unwind values)."""
    calls = []
    def go(rest):
        calls.append(list(rest))
        if not rest:
            return 0
        return 1 + go(rest[1:])
    total = go(xs)
    return calls, total


def check_lisp():
    env = {}
    assert lisp_run("(cons 0 '(1 2 3))", env) == [0, 1, 2, 3]
    assert lisp_run("(car (cdr '(a b c)))", env) == 'b'
    assert lisp_run("(cdr '(a b c))", env) == ['b', 'c']
    env2 = {}
    lisp_run("(defun my-length (xs) (if (null xs) 0 (+ 1 (my-length (cdr xs)))))", env2)
    assert lisp_run("(my-length '())", env2) == 0
    assert lisp_run("(my-length '(a b c))", env2) == 3
    assert lisp_run("(my-length '(a b c d))", env2) == 4
    assert lisp_run("((lambda (n) (+ n n)) 21)", {}) == 42
    calls, total = length_trace(['a', 'b', 'c'])
    assert calls == [['a', 'b', 'c'], ['b', 'c'], ['c'], []] and total == 3
    lisp_run("(defun my-append (a b) (if (null a) b (cons (car a) (my-append (cdr a) b))))", env2)
    assert lisp_run("(my-append '(1 2) '(3))", env2) == [1, 2, 3]
    assert lisp_run("(my-append '() '(a))", env2) == ['a']
    assert lisp_run("(my-append '(1 2) '(3 4))", env2) == [1, 2, 3, 4]
    lisp_run("(defun my-member (x xs) (if (null xs) () (if (eq x (car xs)) t (my-member x (cdr xs)))))", env2)
    assert lisp_run("(my-member 'b '(a b c))", env2) is True
    assert lisp_run("(my-member 'z '(a b))", env2) == []
    assert lisp_run("((lambda (x) (+ x 1)) 41)", {}) == 42
    assert lisp_run("(progn (defun inc (n) (+ n 1)) (inc (inc 40)))", {}) == 42


def draw_lisp_pictures():
    env = {}
    assert lisp_run("(cons 1 (cons 2 (cons 3 ())))", env) == [1, 2, 3]
    s = Svg(720, 300, 'The list (1 2 3) built by cons: cons cells each hold a first part and a rest pointer, the last rest '
                      'pointing to the empty list, so car takes the first part and cdr takes the rest')
    cells = [('1', 'car = 1'), ('2', 'car = 2'), ('3', 'car = 3'), ('()', 'empty')]
    for i, (val, lab) in enumerate(cells):
        x = 60 + i * 160
        s.rect(x, 90, 120, 64, BLUE if i < 3 else '#e5e7eb', stroke=INK, width=1.3)
        s.line(x + 60, 90, x + 60, 154, color=INK, width=1.2)
        s.text(x + 30, 130, val, size=17, weight='bold')
        s.text(x + 90, 130, '·', size=17)
        s.text(x + 60, 182, lab, size=12, color='#374151')
        if i < 3:
            s.line(x + 120, 122, x + 160, 122, color=INK, width=2)
    s.text(360, 56, '(cons 1 (cons 2 (cons 3 ()))) builds the same list', size=14, weight='bold')
    s.text(360, 232, '(car (cdr (quote (1 2 3)))) takes 1, drops it, then takes the next first part: 2', size=12, color='#374151')
    s.save('lg-lisp-cons.svg', OUT)

    calls, total = length_trace(['a', 'b', 'c'])
    assert total == 3 and calls == [['a', 'b', 'c'], ['b', 'c'], ['c'], []]
    env2 = {}
    lisp_run("(defun my-length (xs) (if (null xs) 0 (+ 1 (my-length (cdr xs)))))", env2)
    assert lisp_run("(my-length '(a b c))", env2) == 3
    s = Svg(720, 380, 'The recursion of my-length on (a b c): each call adds 1 and recurses on the cdr until the empty list '
                      'returns 0, then the additions unwind 1, 2, 3')
    steps = [
        "(my-length '(a b c)) → 1 + (my-length '(b c)) → 1 + (1 + …)",
        "(my-length '(b c)) → 1 + (my-length '(c))",
        "(my-length '(c)) → 1 + (my-length '())",
        "(my-length '()) → 0  (base case)",
        "unwind: 1 + 0 = 1, then 1 + 1 = 2, then 1 + 2 = 3",
    ]
    for i, txt in enumerate(steps):
        y = 40 + i * 58
        s.rect(90, y, 540, 40, GREEN if i == len(steps) - 1 else BLUE, stroke=INK, width=1.2)
        s.text(360, y + 26, txt, size=13, weight='bold')
        if i < len(steps) - 1:
            s.line(360, y + 40, 360, y + 58, color=INK, width=1.6)
    s.save('lg-lisp-length.svg', OUT)

    assert lisp_run("((lambda (x) (+ x 1)) 41)", {}) == 42
    assert lisp_run("(progn (defun inc (n) (+ n 1)) (inc (inc 40)))", {}) == 42
    s = Svg(720, 300, 'Applying a lambda: the call ((lambda (x) (+ x 1)) 41) binds x to 41 in a fresh environment, evaluates '
                      'the body (+ x 1) to 42, and progn runs its forms in order returning the last value')
    s.rect(50, 70, 300, 84, BLUE, stroke=INK, width=1.3)
    s.text(200, 104, '((lambda (x) (+ x 1)) 41)', size=15, weight='bold')
    s.text(200, 132, 'bind x = 41', size=12, color='#374151')
    s.line(355, 112, 395, 112, color=INK, width=2)
    s.rect(400, 70, 260, 84, GREEN, stroke=INK, width=1.3)
    s.text(530, 104, '(+ x 1)', size=15, weight='bold')
    s.text(530, 132, 'evaluates to 42', size=12, color='#374151')
    s.text(360, 214, '(progn (defun inc (n) (+ n 1)) (inc (inc 40))) also gives 42:', size=13)
    s.text(360, 240, 'progn defines inc, then runs the nested calls in order', size=12, color='#374151')
    s.save('lg-lisp-lambda.svg', OUT)


# ---------- lesson 06/08 expert system ----------

EXPERT_FACTS = ["leavesYellow", "blackSpots", "stemsSoft", "rootsBrown", "wilting"]
EXPERT_RULES = [
    ("R1", ("leavesYellow", "blackSpots"), "lateBlight"),
    ("R2", ("stemsSoft", "rootsBrown"), "rootRot"),
    ("R3", ("lateBlight",), "sprayFungicide"),
    ("R4", ("rootRot",), "drainSoil"),
]


def expert_run(facts, rules=EXPERT_RULES):
    known = set(facts)
    just = {}
    rounds = []
    while True:
        derived = {}
        for name, premises, conclusion in rules:
            if conclusion not in known and all(p in known for p in premises):
                derived[conclusion] = (name, premises)
        if not derived:
            return rounds, known, just
        rounds.append(derived)
        just.update(derived)
        known |= set(derived)


def check_expert():
    rounds, known, just = expert_run(EXPERT_FACTS)
    assert rounds == [{'lateBlight': ('R1', ('leavesYellow', 'blackSpots')),
                       'rootRot': ('R2', ('stemsSoft', 'rootsBrown'))},
                      {'sprayFungicide': ('R3', ('lateBlight',)),
                       'drainSoil': ('R4', ('rootRot',))}]
    assert len(known) == 9
    assert just['sprayFungicide'] == ('R3', ('lateBlight',)) and just['lateBlight'] == ('R1', ('leavesYellow', 'blackSpots'))
    _, known_no_wilt, _ = expert_run([f for f in EXPERT_FACTS if f != 'wilting'])
    assert known_no_wilt == known - {'wilting'}          # wilting fires no rule in this knowledge base
    rounds2, known2, _ = expert_run([f for f in EXPERT_FACTS if f != 'blackSpots'])
    assert 'lateBlight' not in known2 and 'sprayFungicide' not in known2 and 'rootRot' in known2
    return rounds


def draw_expert_pictures():
    rounds = check_expert()
    s = Svg(720, 330, 'The plant doctor knowledge base as four rules: leaves yellow and black spots give late blight, soft '
                      'stems and brown roots give root rot, late blight gives spray fungicide, and root rot gives drain the soil')
    for i, (name, premises, conclusion) in enumerate(EXPERT_RULES):
        y = 36 + i * 70
        s.rect(50, y, 620, 52, BLUE, stroke=INK, width=1.2)
        s.text(360, y + 24, f'{name}: {" and ".join(premises)} → {conclusion}', size=14, weight='bold')
    s.save('lg-expert-kb.svg', OUT)

    s = Svg(760, 370, 'Forward chaining rounds for the plant doctor: round 1 derives late blight and root rot, round 2 derives '
                      'spray fungicide and drain soil treatments, and round 3 derives nothing new')
    cols = [('known facts (5)', sorted(EXPERT_FACTS)),
            ('round 1', sorted(rounds[0])),
            ('round 2', sorted(rounds[1])),
            ('round 3', ['nothing new'])]
    for i, (head, items) in enumerate(cols):
        x = 16 + i * 192
        s.rect(x, 60, 176, 190, GREEN if i in (1, 2) else BLUE, stroke=INK, width=1.2)
        s.text(x + 88, 44, head, size=13, weight='bold')
        for j, it in enumerate(items):
            s.text(x + 88, 92 + j * 22, it, size=12)
        if i < 3:
            s.line(x + 180, 150, x + 190, 150, color=INK, width=2)
    s.text(380, 292, 'treatments derived in round 2 rest on diagnoses derived in round 1', size=12, color='#374151')
    s.text(380, 318, 'wilting alone fires no rule: it is recorded but unused by these four rules', size=12, color='#374151')
    s.save('lg-expert-rounds.svg', OUT)

    s = Svg(760, 330, 'The explanation tree for spray fungicide: it was derived by rule R3 from late blight, which rule R1 '
                      'derived from the observed facts leaves yellow and black spots; the drain soil treatment explains the same '
                      'way through root rot')
    tree1 = ('sprayFungicide ✓', [('lateBlight ✓', [('leavesYellow ✓', []), ('blackSpots ✓', [])])])
    tree2 = ('drainSoil ✓', [('rootRot ✓', [('stemsSoft ✓', []), ('rootsBrown ✓', [])])])
    draw_proof_tree(s, tree1, 200, 56)
    draw_proof_tree(s, tree2, 560, 56)
    s.text(200, 300, 'why spray fungicide?', size=12, weight='bold')
    s.text(560, 300, 'why drain the soil?', size=12, weight='bold')
    s.save('lg-expert-explain.svg', OUT)


# ---------- lesson 07/01 planning (blocks world, STRIPS-style operators) ----------

BLOCKS = ['a', 'b', 'c']
PLAN_INIT = frozenset({'On(c,a)', 'OnTable(a)', 'OnTable(b)', 'Clear(b)', 'Clear(c)', 'HandEmpty'})
PLAN_GOAL = frozenset({'On(a,b)', 'On(b,c)'})


def plan_ops():
    ops = []
    for x in BLOCKS:
        ops.append(f'pickup({x})')
        ops.append(f'putdown({x})')
    for x in BLOCKS:
        for y in BLOCKS:
            if y != x:
                ops.append(f'stack({x},{y})')
    for x in BLOCKS:
        for y in BLOCKS + ['table']:
            if y != x:
                ops.append(f'unstack({x},{y})')
    return sorted(ops)


def _parse_op(op):
    name = op[:op.index('(')]
    args = op[op.index('(') + 1:-1].split(',')
    return name, args


def apply_op(state, op):
    name, args = _parse_op(op)
    s = set(state)
    if name == 'pickup':
        (x,) = args
        if {f'Clear({x})', 'HandEmpty'} - s:
            return None
        s -= {f'Clear({x})', 'HandEmpty', f'OnTable({x})'}
        s.add(f'Holding({x})')
    elif name == 'putdown':
        (x,) = args
        if f'Holding({x})' not in s:
            return None
        s -= {f'Holding({x})'}
        s |= {f'OnTable({x})', f'Clear({x})', 'HandEmpty'}
    elif name == 'stack':
        x, y = args
        if {f'Holding({x})', f'Clear({y})'} - s:
            return None
        s -= {f'Holding({x})', f'Clear({y})'}
        s |= {f'On({x},{y})', f'Clear({x})', 'HandEmpty'}
    elif name == 'unstack':
        x, y = args
        if {f'On({x},{y})', f'Clear({x})', 'HandEmpty'} - s:
            return None
        s -= {f'On({x},{y})', f'Clear({x})', 'HandEmpty'}
        s |= {f'Holding({x})', f'Clear({y})'}
    return frozenset(s)


def plan_bfs(init=PLAN_INIT, goal=PLAN_GOAL):
    from collections import deque
    seen = {init: None}
    parent = {}
    q = deque([init])
    expanded = 0
    while q:
        state = q.popleft()
        expanded += 1
        if goal <= state:
            plan, states = [], [state]
            cur = state
            while cur in parent:
                prev, op = parent[cur]
                plan.append(op)
                states.append(prev)
                cur = prev
            return plan[::-1], states[::-1], expanded
        for op in plan_ops():
            nxt = apply_op(state, op)
            if nxt is not None and nxt not in seen:
                seen[nxt] = True
                parent[nxt] = (state, op)
                q.append(nxt)
    return None, [], expanded


def plan_greedy(init=PLAN_INIT, goal=PLAN_GOAL):
    import heapq, itertools
    counter = itertools.count()
    def h(state):
        return len(goal - state)
    frontier = [(h(init), next(counter), init)]
    parent = {init: None}
    expanded = 0
    while frontier:
        _, _, state = heapq.heappop(frontier)
        expanded += 1
        if goal <= state:
            plan, states = [], [state]
            cur = state
            while parent[cur] is not None:
                prev, op = parent[cur]
                plan.append(op)
                states.append(prev)
                cur = prev
            return plan[::-1], states[::-1], expanded
        for op in plan_ops():
            nxt = apply_op(state, op)
            if nxt is not None and nxt not in parent:
                parent[nxt] = (state, op)
                heapq.heappush(frontier, (h(nxt), next(counter), nxt))
    return None, [], expanded


def plan_validate(init, plan):
    state = init
    for i, op in enumerate(plan, 1):
        nxt = apply_op(state, op)
        if nxt is None:
            return False, i, state
        state = nxt
    return True, len(plan) + 1, state


def check_planning():
    ste = apply_op(PLAN_INIT, 'unstack(c,a)')
    assert ste is not None and 'Holding(c)' in ste and 'Clear(a)' in ste and 'On(c,a)' not in ste
    assert apply_op(PLAN_INIT, 'pickup(a)') is None          # a is not clear: c sits on it
    ok, bad_step, _ = plan_validate(PLAN_INIT, ['pickup(b)', 'stack(b,a)'])
    assert not ok and bad_step == 2                            # a is not clear, so b cannot stack on it
    plan, states, exp_bfs = plan_bfs()
    ok2, _, final = plan_validate(PLAN_INIT, plan)
    assert ok2 and PLAN_GOAL <= final and len(states) == len(plan) + 1
    gplan, _, exp_greedy = plan_greedy()
    ok3, _, gfinal = plan_validate(PLAN_INIT, gplan)
    assert ok3 and PLAN_GOAL <= gfinal
    print(f'planning BFS plan ({len(plan)} ops, expanded {exp_bfs}): {plan}')
    print(f'planning greedy plan ({len(gplan)} ops, expanded {exp_greedy}): {gplan}')
    return plan, states, exp_bfs, gplan, exp_greedy


def draw_planning_pictures():
    plan, states, exp_bfs, gplan, exp_greedy = check_planning()
    assert (len(plan), exp_bfs, exp_greedy) == (6, 51, 41) and plan == gplan
    # operator transition
    before = apply_op(PLAN_INIT, 'unstack(c,a)')
    assert before is not None and 'Holding(c)' in before and 'Clear(a)' in before
    s = Svg(720, 320, 'Applying the operator unstack(c, a) to the first blocks state: the preconditions On(c, a), Clear(c) and '
                      'an empty hand hold, so c is lifted off a, leaving a clear and the hand holding c')
    s.rect(30, 60, 260, 150, BLUE, stroke=INK, width=1.3)
    s.text(160, 36, 'before', size=14, weight='bold')
    for j, f in enumerate(sorted(PLAN_INIT)):
        s.text(160, 92 + j * 20, f, size=12)
    s.rect(430, 60, 260, 150, GREEN, stroke=INK, width=1.3)
    s.text(560, 36, 'after unstack(c, a)', size=14, weight='bold')
    for j, f in enumerate(sorted(before)):
        s.text(560, 92 + j * 20, f, size=12)
    s.line(295, 135, 425, 135, color=INK, width=2.2)
    s.text(360, 122, 'unstack(c, a)', size=13, weight='bold')
    s.text(360, 262, 'preconditions held before, effects applied after: On(c, a) gone, Holding(c) and Clear(a) added', size=12, color='#374151')
    s.save('lg-plan-operator.svg', OUT)

    # plan state chain
    s = Svg(720, 560, 'The six-step plan from the first state to the goal, one operator at a time: unstack c from a, put c down, '
                      'pick up b and stack it on c, then pick up a and stack it on b, ending with a on b on c')
    for i, st in enumerate(states):
        y = 24 + i * 76
        s.rect(150, y, 420, 56, GREEN if i == len(states) - 1 else BLUE, stroke=INK, width=1.2)
        s.text(360, y + 20, f'state {i}' + (' (goal)' if i == len(states) - 1 else ''), size=11, weight='bold', color='#374151')
        s.text(360, y + 40, ', '.join(sorted(st)), size=11)
        if i < len(plan):
            s.line(360, y + 56, 360, y + 76, color=INK, width=1.8)
            s.text(372, y + 70, plan[i], size=12, weight='bold', anchor='start')
    s.save('lg-plan-states.svg', OUT)

    ok, bad, _ = plan_validate(PLAN_INIT, ['pickup(b)', 'stack(b,a)'])
    assert not ok and bad == 2
    s = Svg(720, 300, 'Validating a proposed two-step plan: pickup(b) succeeds from the first state, but stack(b, a) fails at '
                      'step 2 because a is not clear while c sits on it, so the plan is rejected at that step')
    s.rect(60, 80, 260, 64, GREEN, stroke=INK, width=1.3)
    s.text(190, 108, 'step 1: pickup(b) ✓', size=14, weight='bold')
    s.text(190, 132, 'Clear(b) and empty hand held', size=11, color='#374151')
    s.line(325, 112, 395, 112, color=INK, width=2)
    s.rect(400, 80, 280, 64, RED, stroke=INK, width=1.3)
    s.text(540, 108, 'step 2: stack(b, a) ✗', size=14, weight='bold')
    s.text(540, 132, 'Clear(a) is false: c is on a', size=11, color='#374151')
    s.text(360, 196, 'a plan is only as good as its weakest step: one failed precondition rejects the whole plan', size=12, color='#374151')
    s.save('lg-plan-validate.svg', OUT)

    s = Svg(720, 300, 'States expanded on the blocks problem: breadth-first search expands 51 states and greedy best-first search '
                      'with the missing-goal-facts heuristic expands 41, both returning the same six-operator plan')
    for i, (lab, v, fill) in enumerate([('breadth-first search', exp_bfs, BLUE), ('greedy best-first (missing goal facts)', exp_greedy, ORANGE)]):
        y = 80 + i * 84
        s.text(300, y + 28, lab, size=13, anchor='end')
        s.rect(310, y, v * 6, 36, fill, stroke=INK, width=1.2)
        s.text(310 + v * 6 + 10, y + 24, f'{v} states', size=13, weight='bold', anchor='start')
    s.text(360, 262, 'same plan, less searching: the heuristic steers the second search towards goal facts', size=12, color='#374151')
    s.save('lg-plan-search.svg', OUT)


def draw_sketch_pictures():
    """Sketch-answer pictures for the wave-25 quizzes, each on fresh data asserted here."""
    calls, result = app_trace([1], [2])
    assert calls == [([1], [2]), ([], [2])] and result == [1, 2]
    s = Svg(640, 300, 'Answer trace for append([1], [2], R): the recursive clause gives R = [1 | R1] with goal '
                      'append([], [2], R1), the base clause gives R1 = [2], so R = [1, 2]')
    steps = ['?- append([1], [2], R)', 'R = [1 | R1], goal append([], [2], R1)', 'base clause: R1 = [2]', 'R = [1, 2]']
    for i, txt in enumerate(steps):
        y = 36 + i * 62
        s.rect(90, y, 460, 40, GREEN if i == len(steps) - 1 else BLUE, stroke=INK, width=1.2)
        s.text(320, y + 26, txt, size=13, weight='bold')
        if i < len(steps) - 1:
            s.line(320, y + 40, 320, y + 62, color=INK, width=1.6)
    s.save('lg-append-sketch.svg', OUT)

    trees = dcg_parse(['a', 'dog', 'runs'])
    assert len(trees) == 1
    s = Svg(640, 380, 'Answer parse tree for the sentence a dog runs: sentence into noun phrase a dog and verb phrase runs, '
                      'with each word at a leaf')
    for i, (txt, depth) in enumerate(tree_lines(trees[0])):
        y = 36 + i * 34
        x = 100 + depth * 110
        leaf = depth == 2
        s.rect(x, y - 14, 130, 28, GREEN if leaf else BLUE, stroke=INK, width=1.1)
        s.text(x + 65, y + 5, txt.strip(), size=13, weight='bold')
    s.save('lg-dcg-sketch.svg', OUT)

    assert lisp_run("(cons 'a (cons 'b ()))", {}) == ['a', 'b']
    s = Svg(640, 260, 'Answer cons cells for (cons a (cons b ())): two cells holding a and b, the second rest pointer '
                      'pointing at the empty list')
    for i, (val, lab) in enumerate([('a', 'car = a'), ('b', 'car = b'), ('()', 'empty')]):
        x = 80 + i * 170
        s.rect(x, 80, 120, 58, BLUE if i < 2 else '#e5e7eb', stroke=INK, width=1.3)
        s.line(x + 60, 80, x + 60, 138, color=INK, width=1.2)
        s.text(x + 30, 116, val, size=17, weight='bold')
        s.text(x + 60, 166, lab, size=12, color='#374151')
        if i < 2:
            s.line(x + 120, 109, x + 170, 109, color=INK, width=2)
    s.text(320, 48, '(cons (quote a) (cons (quote b) (quote ())))', size=13, weight='bold')
    s.save('lg-lisp-sketch.svg', OUT)

    _, known, just = expert_run(EXPERT_FACTS)
    assert just['drainSoil'] == ('R4', ('rootRot',)) and just['rootRot'] == ('R2', ('stemsSoft', 'rootsBrown'))
    assert 'drainSoil' in known
    s = Svg(560, 320, 'Answer explanation tree for drain soil: derived by rule R4 from root rot, which rule R2 derived from '
                      'the observed facts stems soft and roots brown')
    tree = ('drainSoil ✓', [('rootRot ✓', [('stemsSoft ✓', []), ('rootsBrown ✓', [])])])
    draw_proof_tree(s, tree, 280, 52)
    s.text(280, 292, 'why drain the soil? root rot, from soft stems and brown roots', size=12, weight='bold')
    s.save('lg-expert-sketch.svg', OUT)

    s1 = apply_op(PLAN_INIT, 'unstack(c,a)')
    s2 = apply_op(s1, 'unstack(c,a)') if s1 else None
    assert s1 is not None and apply_op(s1, 'putdown(c)') is not None
    s2 = apply_op(s1, 'putdown(c)')
    s = Svg(680, 340, 'Answer state chain for unstack(c, a) then putdown(c) from the first blocks state: c leaves a, then c '
                      'is put on the table, leaving all three blocks clear to move')
    for i, (lab, st) in enumerate([('start', PLAN_INIT), ('after unstack(c,a)', s1), ('after putdown(c)', s2)]):
        y = 30 + i * 100
        s.rect(90, y, 500, 62, GREEN if i == 2 else BLUE, stroke=INK, width=1.2)
        s.text(340, y + 20, lab, size=12, weight='bold', color='#374151')
        s.text(340, y + 42, ', '.join(sorted(st)), size=11)
        if i < 2:
            s.line(340, y + 62, 340, y + 100, color=INK, width=1.8)
            s.text(352, y + 86, ['unstack(c,a)', 'putdown(c)'][i], size=12, weight='bold', anchor='start')
    s.save('lg-plan-sketch.svg', OUT)


def draw_dcg_second_parse():
    """Lesson 06 worked example 2: the parse tree for ana loves ben."""
    trees = dcg_parse(['ana', 'loves', 'ben'])
    assert len(trees) == 1 and [t.strip() for t, _ in tree_lines(trees[0])] == \
        ['s', 'np', 'name', 'ana', 'vp', 'v', 'loves', 'np', 'name', 'ben']
    s = Svg(720, 420, 'The parse tree for ana loves ben: the sentence splits into the name ana as noun phrase and the verb '
                      'phrase loves ben, where the object is again a name noun phrase')
    for i, (txt, depth) in enumerate(tree_lines(trees[0])):
        y = 36 + i * 36
        x = 110 + depth * 105
        leaf = '/' not in txt and txt.strip() in ('ana', 'ben', 'loves')
        s.rect(x, y - 14, 140, 28, GREEN if leaf else BLUE, stroke=INK, width=1.1)
        s.text(x + 70, y + 5, txt.strip(), size=13, weight='bold')
    s.text(360, 398, 'ana loves ben: one parse; the ana sleeps has none, since ana is no determiner-noun phrase', size=12, weight='bold')
    s.save('lg-dcg-parse2.svg', OUT)


def draw_expert_missing():
    """Lesson 08 worked example 4: without blackSpots, late blight (and its treatment) are never derived."""
    _, known, _ = expert_run([f for f in EXPERT_FACTS if f != 'blackSpots'])
    assert 'lateBlight' not in known and 'sprayFungicide' not in known and 'rootRot' in known and 'drainSoil' in known
    s = Svg(720, 320, 'The plant doctor with the black spots observation missing: root rot and drain soil are still derived '
                      'through soft stems and brown roots, but late blight and spray fungicide are never derived because '
                      'rule R1 needs both premises')
    s.rect(50, 60, 300, 150, BLUE, stroke=INK, width=1.3)
    s.text(200, 40, 'observed facts', size=14, weight='bold')
    for j, f in enumerate([f for f in EXPERT_FACTS if f != 'blackSpots']):
        s.text(200, 92 + j * 22, f, size=13)
    s.text(200, 196, 'blackSpots: not observed ✗', size=13, weight='bold', color='#b91c1c')
    s.rect(420, 60, 250, 150, '#ffffff', stroke=INK, width=1.3)
    s.text(545, 40, 'derived', size=14, weight='bold')
    for j, txt in enumerate(['rootRot ✓', 'drainSoil ✓', 'lateBlight ✗ never', 'sprayFungicide ✗ never']):
        s.text(545, 92 + j * 26, txt, size=13, weight='bold', color='#047857' if '✓' in txt else '#b91c1c')
    s.text(360, 262, 'the engine asks for the missing observation instead of guessing', size=12, color='#374151')
    s.save('lg-expert-missing.svg', OUT)


# ---------- lesson 08/01 Bayes ----------

def bayes_posterior(prior, sens, fpr):
    """P(D|+) from prior, sensitivity and false-positive rate, all as Fractions."""
    num = sens * prior
    return num / (num + fpr * (1 - prior))


def check_bayes():
    from fractions import Fraction as F
    # Worked example 1 counts, per 10,000 people: prevalence 1%, sensitivity 99%, FPR 5%
    assert F(99, 100) * 100 == 99 and F(5, 100) * 9900 == 495
    post1 = bayes_posterior(F(1, 100), F(99, 100), F(5, 100))
    assert post1 == F(1, 6) and F(99, 594) == post1
    # Worked example 2 counts, per 100,000: prevalence 0.1%, sensitivity 95%, specificity 98%
    assert F(95, 100) * 100 == 95 and F(2, 100) * 99900 == 1998
    post2 = bayes_posterior(F(1, 1000), F(95, 100), F(2, 100))
    assert post2 == F(95, 2093)
    # Worked example 3: second independent positive test
    post3 = bayes_posterior(post1, F(99, 100), F(5, 100))
    assert post3 == F(99, 124)
    # Joint-table example (per 1,000 days)
    joint = {('rain', 'clouds'): 180, ('rain', 'clear'): 20, ('dry', 'clouds'): 320, ('dry', 'clear'): 480}
    assert sum(joint.values()) == 1000
    assert F(joint[('rain', 'clouds')], joint[('rain', 'clouds')] + joint[('dry', 'clouds')]) == F(9, 25)
    assert F(joint[('rain', 'clouds')], joint[('rain', 'clouds')] + joint[('rain', 'clear')]) == F(9, 10)
    # Quiz and bank numbers
    assert bayes_posterior(F(2, 100), F(90, 100), F(10, 100)) == F(9, 58)
    neg = (F(1, 100) * F(1, 100)) / (F(1, 100) * F(1, 100) + F(95, 100) * F(99, 100))
    assert neg == F(1, 9406)
    assert bayes_posterior(F(1, 5), F(9, 10), F(1, 10)) == F(9, 13)
    assert F(90, 100) * 200 == 180
    sketch = bayes_posterior(F(2, 100), F(90, 100), F(10, 100))
    assert sketch == F(9, 58) and F(18, 116) == sketch
    print(f'bayes posteriors: WE1 {post1} ({float(post1):.3f}), WE2 {post2} ({float(post2):.4f}), WE3 {post3} ({float(post3):.3f})')
    return post1, post2, post3


def draw_bayes_rare():
    """Lesson 08/01 worked example 3: prevalence 0.1% tree per 100,000."""
    from fractions import Fraction as F
    assert bayes_posterior(F(1, 1000), F(95, 100), F(2, 100)) == F(95, 2093)
    s = Svg(720, 360, 'A probability tree per 100000 people for prevalence one in a thousand, sensitivity 95 per cent and '
                      'false-positive rate 2 per cent: 100 diseased give 95 true positives, 99900 healthy give 1998 false '
                      'positives, posterior 95 in 2093, about 4 point 5 per cent')
    s.text(360, 34, 'per 100,000: prevalence 0.1%, sensitivity 95%, false-positive rate 2%', size=13, weight='bold')
    for txt, x, y, fill in [('diseased: 100', 115, 190, BLUE), ('healthy: 99,900', 115, 270, BLUE),
                            ('test + : 95', 520, 120, GREEN), ('test − : 5', 520, 180, RED),
                            ('test + : 1,998', 520, 240, RED), ('test − : 97,902', 520, 300, GREEN)]:
        s.rect(x - 85, y - 18, 180, 36, fill, stroke=INK, width=1.2)
        s.text(x, y + 5, txt, size=12, weight='bold')
    for (x1, y1, x2, y2) in [(200, 190, 435, 120), (200, 190, 435, 180), (200, 270, 435, 240), (200, 270, 435, 300)]:
        s.line(x1, y1, x2, y2, color=INK, width=1.6)
    s.text(360, 344, 'P(disease | +) = 95 / (95 + 1,998) — about 4.5 per cent', size=13, weight='bold')
    s.save('lg-bayes-rare.svg', OUT)


def draw_bayes_pictures():
    from fractions import Fraction as F
    p1, p2, p3 = check_bayes()
    # tree per 10,000
    s = Svg(720, 380, 'A probability tree for the test example out of 10000 people: 100 diseased give 99 true positives and 1 '
                      'false negative, 9900 healthy give 495 false positives and 9405 true negatives, so a positive result is '
                      'a true disease only 99 times in 594')
    s.text(360, 34, 'per 10,000 people: prevalence 1%, sensitivity 99%, false-positive rate 5%', size=13, weight='bold')
    branches = [('diseased: 100', 115, 200, BLUE), ('healthy: 9,900', 115, 280, BLUE)]
    leaves = [('test + : 99', 520, 130, GREEN), ('test − : 1', 520, 190, RED),
              ('test + : 495', 520, 250, RED), ('test − : 9,405', 520, 310, GREEN)]
    for txt, x, y, fill in branches + leaves:
        s.rect(x - 80, y - 18, 170, 36, fill, stroke=INK, width=1.2)
        s.text(x, y + 5, txt, size=12, weight='bold')
    s.line(200, 200, 435, 130, color=INK, width=1.6)
    s.line(200, 200, 435, 190, color=INK, width=1.6)
    s.line(200, 280, 435, 250, color=INK, width=1.6)
    s.line(200, 280, 435, 310, color=INK, width=1.6)
    s.text(360, 360, 'P(disease | +) = 99 / (99 + 495) = 1/6 — about 17 per cent, not 99', size=13, weight='bold')
    s.save('lg-bayes-tree.svg', OUT)

    s = Svg(720, 320, 'Posterior probability bars: the 1 per cent prior, 1/6 after one positive test, and 99/124 after a '
                      'second independent positive test')
    vals = [('prior 1%', F(1, 100)), ('after one +', p1), ('after two +', p3)]
    for i, (lab, v) in enumerate(vals):
        y = 60 + i * 72
        s.text(190, y + 28, lab, size=13, anchor='end')
        s.rect(200, y, float(v) * 560, 38, ORANGE if i else BLUE, stroke=INK, width=1.2)
        s.text(200 + float(v) * 560 + 10, y + 26, f'{float(v):.3f}'.rstrip('0').rstrip('.') if v != p1 else '1/6 ≈ 0.167',
               size=13, weight='bold', anchor='start')
    s.text(360, 292, 'each independent positive test multiplies the odds; the prior is never skipped', size=12, color='#374151')
    s.save('lg-bayes-bars.svg', OUT)

    joint = {('rain', 'clouds'): 180, ('rain', 'clear'): 20, ('dry', 'clouds'): 320, ('dry', 'clear'): 480}
    s = Svg(680, 340, 'A joint frequency table over 1000 days: rain and clouds 180, rain and clear 20, dry and clouds 320, '
                      'dry and clear 480, giving P(rain given clouds) 9/25 and P(clouds given rain) 9/10')
    headers = ['', 'clouds', 'clear sky', 'row total']
    rows = [['rain', '180', '20', '200'], ['dry', '320', '480', '800'], ['column total', '500', '500', '1000']]
    for j, htxt in enumerate(headers):
        s.rect(120 + j * 140, 50, 132, 36, '#e5e7eb', stroke=INK, width=1.1)
        s.text(120 + j * 140 + 66, 73, htxt, size=12, weight='bold')
    for i, row in enumerate(rows):
        for j, txt in enumerate(row):
            fill = GREEN if (i, j) == (0, 1) else '#ffffff'
            s.rect(120 + j * 140, 90 + i * 44, 132, 40, fill, stroke=INK, width=1.1)
            s.text(120 + j * 140 + 66, 115 + i * 44, txt, size=13, weight='bold' if i == 2 or j == 0 else 'normal')
    s.text(340, 252, 'P(rain | clouds) = 180/500 = 9/25, but P(clouds | rain) = 180/200 = 9/10', size=13, weight='bold')
    s.text(340, 280, 'conditioning is not symmetric: the two directions answer different questions', size=12, color='#374151')
    s.save('lg-joint-table.svg', OUT)

    s = Svg(700, 340, 'Answer probability tree per 1000 people for prevalence 2 per cent, sensitivity 90 per cent and '
                      'false-positive rate 10 per cent: 20 diseased give 18 true positives, 980 healthy give 98 false '
                      'positives, posterior 18 in 116')
    branches2 = [('diseased: 20', 115, 180, BLUE), ('healthy: 980', 115, 260, BLUE)]
    leaves2 = [('test + : 18', 520, 110, GREEN), ('test − : 2', 520, 170, RED),
               ('test + : 98', 520, 230, RED), ('test − : 882', 520, 290, GREEN)]
    for txt, x, y, fill in branches2 + leaves2:
        s.rect(x - 80, y - 18, 170, 36, fill, stroke=INK, width=1.2)
        s.text(x, y + 5, txt, size=12, weight='bold')
    for (x1, y1, x2, y2) in [(200, 180, 435, 110), (200, 180, 435, 170), (200, 260, 435, 230), (200, 260, 435, 290)]:
        s.line(x1, y1, x2, y2, color=INK, width=1.6)
    s.text(350, 330, 'P(disease | +) = 18 / 116 = 9/58 — about 16 per cent', size=13, weight='bold')
    s.save('lg-bayes-sketch.svg', OUT)


# ---------- lesson 08/02 certainty factors ----------

def cf_combine(x, y):
    from fractions import Fraction as F
    if x >= 0 and y >= 0:
        return x + y - x * y
    if x <= 0 and y <= 0:
        return x + y + x * y
    return (x + y) / (1 - min(abs(x), abs(y)))


def check_cf():
    from fractions import Fraction as F
    r1_premise = min(F(9, 10), F(7, 10))
    r1 = F(4, 5) * r1_premise
    assert r1_premise == F(7, 10) and r1 == F(14, 25)
    r2 = F(9, 10) * F(8, 10)
    assert r2 == F(18, 25)
    combined = cf_combine(r1, r2)
    assert combined == F(548, 625)
    after_neg = cf_combine(combined, F(-3, 5))
    assert after_neg == F(173, 250)
    # OR / NOT example
    assert max(F(8, 10), F(1, 2)) * F(9, 10) == F(18, 25)
    assert -F(-4, 5) * F(3, 4) == F(3, 5)
    # quiz numbers
    assert cf_combine(F(1, 2), F(1, 2)) == F(3, 4)
    assert cf_combine(F(-4, 10), F(-3, 10)) == F(-29, 50)
    assert cf_combine(F(6, 10), F(-3, 10)) == F(3, 7)
    assert cf_combine(F(7, 10), F(6, 10)) == F(22, 25)   # bank question
    print(f'CF values: R1 {r1} ({float(r1):.4f}), combined {combined} ({float(combined):.4f}), after negative {after_neg} ({float(after_neg):.4f})')
    return r1, r2, combined, after_neg


def draw_cf_pictures():
    from fractions import Fraction as F
    r1, r2, combined, after_neg = check_cf()
    def scale(s, x0, y, label, marks):
        s.line(x0, y, x0 + 520, y, color=INK, width=2.2)
        for v, txt in marks:
            mx = x0 + (float(v) + 1) / 2 * 520
            s.line(mx, y - 8, mx, y + 8, color=INK, width=1.6)
            s.text(mx, y - 14, txt, size=11, color='#374151')
        s.text(x0 - 12, y + 5, label, size=12, weight='bold', anchor='end')
        s.text(x0 + 540, y + 5, '', size=12)
    s = Svg(760, 300, 'A certainty factor scale from minus 1 to plus 1 with the flu conclusion from rule R1 marked at 14/25: '
                      'premise strength 7/10 from the weaker of fever 9/10 and cough 7/10, times rule strength 4/5')
    scale(s, 130, 90, 'CF(flu)', [(F(-1), '-1'), (F(0), '0'), (F(1), '1')])
    mx = 130 + (float(r1) + 1) / 2 * 520
    s.circle(mx, 90, 9, ORANGE, stroke=INK)
    s.text(mx, 66, 'R1: 0.56', size=13, weight='bold', color='#b45309')
    s.text(380, 140, 'AND takes the minimum premise: min(0.9, 0.7) = 0.7, times rule strength 0.8 gives 0.56', size=12)
    s.text(380, 190, 'R2 (lab test): 0.9 × 0.8 = 0.72', size=13, weight='bold')
    s.text(380, 220, 'two rules, one conclusion — combined next', size=12, color='#374151')
    s.save('lg-cf-rule.svg', OUT)

    s = Svg(720, 340, 'Premise combination: AND takes the minimum certainty factor, OR takes the maximum, and NOT negates; '
                      'examples give allergy 0.72 from max(0.8, 0.5) times 0.9 and a rest conclusion 0.6 from not fever')
    rows = [('fever 0.9 AND cough 0.7 → min', F(7, 10), '0.7'),
            ('pollen 0.8 OR dust 0.5 → max', F(4, 5), '0.8'),
            ('NOT fever, CF(fever) = −0.8', F(4, 5), '0.8')]
    for i, (lab, v, txt) in enumerate(rows):
        y = 70 + i * 84
        s.text(330, y + 22, lab, size=12, anchor='end')
        s.rect(340, y, float(v) * 320, 30, ORANGE if i else BLUE, stroke=INK, width=1.2)
        s.text(340 + float(v) * 320 + 10, y + 21, txt, size=13, weight='bold', anchor='start')
    s.text(360, 320, 'AND is only as sure as its weakest premise; OR needs only its strongest', size=12, color='#374151')
    s.save('lg-cf-andor.svg', OUT)

    s = Svg(720, 320, 'Combining two positive certainty factors for flu, 0.56 and 0.72, by x plus y minus x times y gives '
                      '548/625, about 0.88: stronger than either alone, never reaching 1')
    for i, (lab, v, txt) in enumerate([('R1 alone', r1, '0.56'), ('R2 alone', r2, '0.72'), ('combined', combined, '0.8768')]):
        y = 60 + i * 76
        s.text(180, y + 24, lab, size=13, anchor='end')
        s.rect(190, y, float(v) * 480, 34, GREEN if i == 2 else BLUE, stroke=INK, width=1.2)
        s.text(190 + float(v) * 480 + 10, y + 23, txt, size=13, weight='bold', anchor='start')
    s.text(360, 296, 'both positive: x + y − xy — corroboration helps, with diminishing returns', size=12, color='#374151')
    s.save('lg-cf-combine.svg', OUT)

    s = Svg(720, 320, 'Combining a positive certainty factor 548/625 for flu with a negative test at minus 3/5 by the '
                      'opposite-sign rule gives 173/250, about 0.69: the conclusion weakens but does not vanish')
    scale(s, 120, 90, 'CF(flu)', [(F(-1), '-1'), (F(0), '0'), (F(1), '1')])
    for v, lab, col, dx, anch in [(combined, 'before: 0.8768', ORANGE, 12, 'start'), (after_neg, 'after: 0.692', '#059669', -12, 'end')]:
        mx = 120 + (float(v) + 1) / 2 * 520
        s.circle(mx, 90, 9, col, stroke=INK)
        s.text(mx + dx, 66, lab, size=12, weight='bold', color=col, anchor=anch)
    s.text(360, 150, 'opposite signs: (x + y) / (1 − min(|x|, |y|)) — the nearer-to-certain side pulls harder', size=12)
    s.text(360, 200, 'a negative test at −0.6 lowers 0.8768 to 0.692; it does not erase the positive evidence', size=12, color='#374151')
    s.save('lg-cf-opposite.svg', OUT)

    assert cf_combine(F(1, 2), F(1, 2)) == F(3, 4)
    s = Svg(680, 320, 'Answer evidence tree combining two certainty factors 0.5 and 0.5 for the same conclusion by '
                      'x plus y minus x times y, giving 0.75')
    tree = ('combined CF(F) = 0.75', [('evidence A: 0.5', []), ('evidence B: 0.5', [])])
    draw_proof_tree(s, tree, 340, 60)
    s.text(340, 270, '0.5 + 0.5 − 0.5×0.5 = 0.75: two half-strength evidences corroborate', size=12, weight='bold')
    s.save('lg-cf-tree.svg', OUT)


# ---------- lesson 08/03 fuzzy sets ----------

def trimf(x, a, b, c):
    from fractions import Fraction as F
    if x <= a or x >= c:
        return F(0)
    if x <= b:
        return (x - a) / (b - a) if b > a else F(1)
    return (c - x) / (c - b) if c > b else F(1)


def trapmf(x, a, b, c, d):
    from fractions import Fraction as F
    if x <= a or x >= d:
        return F(0)
    if x < b:
        return (x - a) / (b - a)
    if x <= c:
        return F(1)
    return (d - x) / (d - c)


def fuzzy_centroid(values, mus):
    from fractions import Fraction as F
    return sum(v * m for v, m in zip(values, mus)) / sum(mus)


def check_fuzzy():
    from fractions import Fraction as F
    assert trimf(F(35, 2), F(10), F(25), F(40)) == F(1, 2)
    assert trimf(F(28), F(10), F(25), F(40)) == F(4, 5)
    assert trimf(F(25), F(10), F(25), F(40)) == 1 and trimf(F(10), F(10), F(25), F(40)) == 0
    assert trimf(F(20), F(10), F(25), F(40)) == F(2, 3)
    assert trapmf(F(20), F(18), F(22), F(26), F(30)) == F(1, 2)
    assert trapmf(F(24), F(18), F(22), F(26), F(30)) == 1
    assert trapmf(F(28), F(18), F(22), F(26), F(30)) == F(1, 2)
    assert trimf(F(20), F(-10), F(0), F(15)) == 0
    assert min(trimf(F(20), F(10), F(25), F(40)), trimf(F(20), F(-10), F(0), F(15))) == 0
    assert fuzzy_centroid([F(0), F(5), F(10)], [F(1, 2), F(1), F(1, 2)]) == 5
    values = [F(v) for v in (0, 2, 4, 6, 8, 10)]
    high = [trimf(v, F(4), F(8), F(12)) for v in values]
    assert high == [F(0), F(0), F(0), F(1, 2), F(1), F(1, 2)]
    alpha1 = trimf(F(28), F(10), F(25), F(40))
    clipped1 = [min(m, alpha1) for m in high]
    assert clipped1 == [F(0), F(0), F(0), F(1, 2), F(4, 5), F(1, 2)]
    cent1 = fuzzy_centroid(values, clipped1)
    med = [trimf(v, F(0), F(4), F(8)) for v in values]
    assert med == [F(0), F(1, 2), F(1), F(1, 2), F(0), F(0)]
    alpha2 = F(3, 5)
    clipped2 = [min(m, alpha2) for m in med]
    agg = [max(a, b) for a, b in zip(clipped1, clipped2)]
    assert agg == [F(0), F(1, 2), F(3, 5), F(1, 2), F(4, 5), F(1, 2)]
    cent2 = fuzzy_centroid(values, agg)
    assert cent2 == F(178, 29) and fuzzy_centroid(values, clipped1) == 8
    print(f'fuzzy: hot(28)={alpha1}, centroid1={cent1} ({float(cent1):.3f}), aggregated centroid={cent2} ({float(cent2):.3f})')
    return clipped1, agg, cent2


def draw_fuzzy_pictures():
    from fractions import Fraction as F
    clipped1, agg, cent2 = check_fuzzy()
    def curve(s, fn, x0, x1, ybase, ytop, gx0, gx1, color):
        pts = []
        for i in range(61):
            x = gx0 + (gx1 - gx0) * i / 60
            xv = x0 + (x1 - x0) * i / 60
            y = ybase - float(fn(xv)) * (ybase - ytop)
            pts.append(f'{x:.0f} {y:.0f}')
        s.path('M ' + ' L '.join(pts), color, width=2.8)
    # hot triangle
    s = Svg(720, 340, 'The triangular membership function hot with corners at 10, 25 and 40 degrees: membership 0 at 10, '
                      '1 at 25, 0 at 40, one half at 17 point 5 and four fifths at 28')
    gx0, gx1, yb, yt = 90, 660, 280, 60
    def GX(x): return gx0 + (float(x - 0) / 50) * (gx1 - gx0)
    def GY(m): return yb - float(m) * (yb - yt)
    s.line(gx0, yb, gx1, yb, color=INK, width=1.5)
    s.line(gx0, yt - 16, gx0, yb, color='#9ca3af', width=1.2)
    for xv in (10, 25, 40):
        s.line(GX(F(xv)), yb, GX(F(xv)), yb + 8, color=INK, width=1.4)
        s.text(GX(F(xv)), yb + 26, str(xv), size=12)
    curve(s, lambda x: trimf(x, F(10), F(25), F(40)), F(0), F(50), yb, yt, gx0, gx1, ORANGE)
    for xv, mv in [(F(35, 2), F(1, 2)), (F(28), F(4, 5))]:
        s.circle(GX(xv), GY(mv), 5, '#b45309')
    s.text(GX(F(35, 2)) - 10, GY(F(1, 2)) - 12, '17.5 → 0.5', size=12, weight='bold', anchor='end')
    s.text(GX(F(28)) + 12, GY(F(4, 5)) - 4, '28 → 0.8', size=12, weight='bold', color='#b45309', anchor='start')
    s.text(360, 326, 'temperature (°C) against membership in hot', size=12, color='#374151')
    s.save('lg-fuzzy-tri.svg', OUT)

    s = Svg(720, 340, 'The trapezoidal membership function comfortable with corners at 18, 22, 26 and 30 degrees: rising to 1 '
                      'between 22 and 26, one half at 20 and at 28, zero outside 18 to 30')
    curve(s, lambda x: trapmf(x, F(18), F(22), F(26), F(30)), F(0), F(50), yb, yt, gx0, gx1, '#059669')
    s.line(gx0, yb, gx1, yb, color=INK, width=1.5)
    for xv in (18, 22, 26, 30):
        s.line(GX(F(xv)), yb, GX(F(xv)), yb + 8, color=INK, width=1.4)
        s.text(GX(F(xv)), yb + 26, str(xv), size=12)
    s.text(360, 326, 'temperature (°C) against membership in comfortable', size=12, color='#374151')
    s.save('lg-fuzzy-trap.svg', OUT)

    s = Svg(720, 340, 'Fuzzy operators on two membership curves: AND as the pointwise minimum, OR as the pointwise maximum, and '
                      'NOT as one minus membership, shown by their values at the marked temperatures')
    hot = lambda x: trimf(x, F(10), F(25), F(40))
    cold = lambda x: trimf(x, F(-10), F(0), F(15))
    curve(s, hot, F(0), F(50), yb, yt, gx0, gx1, ORANGE)
    curve(s, cold, F(0), F(50), yb, yt, gx0, gx1, BLUE)
    curve(s, lambda x: min(hot(x), cold(x)), F(0), F(50), yb, yt, gx0, gx1, '#059669')
    curve(s, lambda x: max(hot(x), cold(x)), F(0), F(50), yb, yt, gx0, gx1, '#7c3aed')
    s.line(gx0, yb, gx1, yb, color=INK, width=1.5)
    s.text(120, 80, 'hot', size=13, weight='bold', color='#b45309')
    s.text(120, 104, 'cold', size=13, weight='bold', color='#1d4ed8')
    s.text(120, 128, 'AND = min (green)', size=12, weight='bold', color='#047857')
    s.text(120, 152, 'OR = max (purple)', size=12, weight='bold', color='#6d28d9')
    s.text(360, 326, 'temperature (°C); NOT(x) = 1 − membership(x) flips a curve vertically', size=12, color='#374151')
    s.save('lg-fuzzy-ops.svg', OUT)

    s = Svg(760, 380, f'Fuzzy inference on a six-point speed grid: rule 1 clipped at firing strength four fifths, rule 2 clipped '
                      f'at three fifths, aggregated by maximum, with centroid at {cent2}, about {float(cent2):.2f}')
    values = [0, 2, 4, 6, 8, 10]
    for i, v in enumerate(values):
        x = 110 + i * 100
        s.rect(x, 300 - float(clipped1[i]) * 180, 34, float(clipped1[i]) * 180, BLUE, stroke=INK, width=1.1)
        s.rect(x + 40, 300 - float(agg[i]) * 180, 34, float(agg[i]) * 180, ORANGE, stroke=INK, width=1.1)
        s.text(x + 37, 324, str(v), size=12)
    s.line(90, 300, 700, 300, color=INK, width=1.5)
    cx = 110 + float(cent2) / 2 * 100
    s.line(cx, 70, cx, 300, color='#b91c1c', width=2.2, dash='6 4')
    s.text(cx - 10, 56, f'centroid {float(cent2):.2f}', size=13, weight='bold', color='#b91c1c', anchor='end')
    s.rect(430, 24, 14, 14, BLUE, stroke=INK)
    s.text(450, 36, 'rule 1 clipped at 0.8', size=12, anchor='start')
    s.rect(430, 48, 14, 14, ORANGE, stroke=INK)
    s.text(450, 60, 'aggregated (max)', size=12, anchor='start')
    s.text(380, 356, f'fan speed level against membership; the answer is the centroid, about {float(cent2):.2f}', size=12, color='#374151')
    s.save('lg-fuzzy-inference.svg', OUT)

    assert trimf(F(20), F(10), F(25), F(40)) == F(2, 3)
    s = Svg(640, 320, 'Answer membership of 20 degrees in the hot triangle with corners 10, 25 and 40, marked at two thirds '
                      'on the rising side')
    curve(s, lambda x: trimf(x, F(10), F(25), F(40)), F(0), F(50), 260, 50, 80, 600, ORANGE)
    s.line(80, 260, 600, 260, color=INK, width=1.5)
    mx = 80 + float(F(20)) / 50 * 520
    my = 260 - float(F(2, 3)) * 210
    s.circle(mx, my, 6, '#b45309')
    s.line(mx, my, mx, 260, color='#b45309', width=1.4, dash='5 4')
    s.text(mx + 12, my - 8, '20 °C → 2/3', size=13, weight='bold', color='#b45309', anchor='start')
    s.text(320, 298, 'temperature (°C) against membership in hot', size=12, color='#374151')
    s.save('lg-fuzzy-sketch.svg', OUT)


def check_bank_wave26():
    from fractions import Fraction as F
    # section 06 Q1: true-row count of (Q or not P) -> not R
    f = ('imp', ('or', Q, ('not', P)), ('not', R))
    count = sum(v for _, v in tt_rows(f, [P, Q, R]))
    facts = {('P', 'a'), ('Q', 'a'), ('Q', 'b')}
    rules = [((('Q', '?x'),), ('R', '?x')), ((('R', 'a'),), ('S', 'a'))]
    rounds, final = fc_rounds(facts, rules)
    sub = unify(('ancestor', 'X', ('parent', 'Y')), ('ancestor', ('father', 'bob'), ('parent', 'ann')))
    assert sub == {'X': ('father', 'bob'), 'Y': 'ann'}
    plan, _, exp_bfs = plan_bfs(PLAN_INIT, frozenset({'On(a,c)'}))
    ok, bad, _ = plan_validate(PLAN_INIT, ['pickup(a)'])
    assert not ok and bad == 1
    assert bayes_posterior(F(2, 100), F(90, 100), F(10, 100)) == F(9, 58)
    assert cf_combine(F(7, 10), F(6, 10)) == F(22, 25)
    assert trimf(F(20), F(10), F(25), F(40)) == F(2, 3)
    assert min(trimf(F(20), F(10), F(25), F(40)), F(1)) == F(2, 3)
    print(f'bank wave26: Q1 true rows={count}; FC rounds={[sorted(r) for r in rounds]}; unify X={render(sub["X"])}, Y={render(sub["Y"])}')
    print(f'bank section07 plan to On(a,c): {plan} expanded={exp_bfs}')
    return count, plan, exp_bfs


def draw_cond_schematics():
    """Lesson 08/01 teaching bites: conditioning as a restricted pile, and Bayes' rule labelled."""
    from fractions import Fraction as F
    assert F(180, 500) == F(9, 25) and bayes_posterior(F(1, 100), F(99, 100), F(5, 100)) == F(1, 6)
    s = Svg(720, 300, 'Conditioning as restricting the pile: of 1000 days, 500 are cloudy and 180 of those are rainy, so '
                      'P(rain given clouds) is 180 of the 500 cloudy days, 9/25')
    s.rect(60, 60, 300, 150, BLUE, stroke=INK, width=1.3)
    s.text(210, 86, 'all days: 1,000', size=13, weight='bold')
    s.rect(90, 104, 240, 86, GREEN, stroke=INK, width=1.4)
    s.text(210, 132, 'cloudy days: 500', size=13, weight='bold')
    s.text(210, 160, 'rainy and cloudy: 180', size=12, weight='bold', color='#047857')
    s.text(600, 130, 'P(rain | clouds)', size=14, weight='bold')
    s.text(600, 156, '= 180 / 500 = 9/25', size=13, color='#047857')
    s.line(365, 135, 470, 135, color=INK, width=2)
    s.text(360, 252, 'conditioning throws away the clear days, then counts within what remains', size=12, color='#374151')
    s.save('lg-cond-pile.svg', OUT)

    s = Svg(720, 320, 'Bayes rule labelled with the medical test numbers: prior 1/100 times sensitivity 99/100 over the sum of '
                      'true-positive and false-positive terms gives posterior 1/6')
    boxes = [('prior\nP(D) = 1/100', 40), ('sensitivity\nP(+|D) = 99/100', 210),
             ('false positives\nP(+|¬D) = 5/100', 400)]
    for txt, x in boxes:
        s.rect(x, 60, 160, 64, BLUE, stroke=INK, width=1.2)
        for j, ln in enumerate(txt.split('\n')):
            s.text(x + 80, 88 + j * 18, ln, size=12, weight='bold' if j == 0 else 'normal')
    s.text(360, 168, 'posterior = (sensitivity × prior) / (sensitivity × prior + false-positive rate × (1 − prior))', size=13, weight='bold')
    s.rect(200, 196, 320, 54, GREEN, stroke=INK, width=1.4)
    s.text(360, 228, 'P(D | +) = 1/6', size=17, weight='bold')
    s.save('lg-bayes-formula.svg', OUT)


if __name__ == '__main__':
    check_prop()
    check_model()
    rounds = check_reasoning()
    print(f'forward chaining rounds: {[sorted(render(f) for f in r) for r in rounds]}')
    check_logic_programming()
    print('SLD ancestor(ann, Who):', answer_values('Who', list(solve([('ancestor', 'ann', 'Who')]))))
    print('SLD ancestor(Who, dee):', answer_values('Who', list(solve([('ancestor', 'Who', 'dee')]))))
    draw_truth_tables()
    draw_model_pictures()
    draw_reasoning_pictures()
    draw_logic_programming_pictures()
    draw_answers_order()
    draw_mp_rule_and_fc_match()
    check_prolog_lists()
    draw_prolog_pictures()
    check_applications()
    draw_application_pictures()
    check_lisp()
    draw_lisp_pictures()
    check_expert()
    draw_expert_pictures()
    draw_planning_pictures()
    draw_sketch_pictures()
    draw_dcg_second_parse()
    draw_expert_missing()
    check_bayes()
    draw_bayes_pictures()
    draw_bayes_rare()
    draw_cond_schematics()
    check_cf()
    draw_cf_pictures()
    check_fuzzy()
    draw_fuzzy_pictures()
    check_bank_wave26()
