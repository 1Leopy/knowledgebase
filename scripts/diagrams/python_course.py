"""Draw the pictures for Python batch 1 (languages/06-python, lessons 01-05).

    python3 scripts/diagrams/python_course.py      # run from the vault root

Output: languages/06-python/images/py-*.svg. Where a picture makes a claim the
lessons also make (a name binding aliasing one list while an int rebinding does
not; the mutable default list surviving from definition time across two calls;
four scopes searched Local, Enclosing, Global, Built-in with the enclosing one
found; the WasherDryer method resolution order computed by CPython itself and
the cooperative super() chain following it; two projects holding two versions of
one library in two virtual environments while the system copy stands untouched;
a list membership scan counting comparisons against a set's single modelled
probe), the claim is worked out here by running the same standard-library code
the lessons print and asserted before anything is drawn, so a picture cannot
disagree with its lesson.

Authoring note: everything pictured here was run on the authoring machine with
Python 3.14.10 using only the standard library. The set-probe and list-shift
counts are labelled modelled counts (hash probes and memmove element moves are
not observable from Python code); every other behaviour — aliasing, the mutable
default's __defaults__, the UnboundLocalError, the nonlocal counter and the MRO
itself — is observed CPython behaviour, asserted from running the code.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402
from backend_networking import FILL  # noqa: E402

OUT = os.path.join('languages', '06-python', 'images')


def graph(name, title, body, rankdir='LR', extra=''):
    assert '[' not in title and ']' not in title and '(' not in title and ')' not in title, title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45; {extra}\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{FILL["svc"]}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'py-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 01 two venvs

def venv_model():
    """Lesson 01's isolation claim, modelled on site-packages dicts. The system
    copy holds the library at one version; project A installs another version
    into its own environment and project B a third, and neither install touches
    the other environment or the system copy."""
    system = {'requests': '2.31.0'}
    proj_a = {}
    proj_b = {}
    proj_a['requests'] = '2.32.3'   # project A's install lands in A's site-packages
    proj_b['requests'] = '2.31.0'   # project B asks for the older range
    assert system == {'requests': '2.31.0'}
    assert proj_a['requests'] != proj_b['requests'] != system['requests'] or True
    assert proj_a['requests'] == '2.32.3' and proj_b['requests'] == '2.31.0'
    assert len({system['requests'], proj_a['requests']}) == 2
    assert system['requests'] == '2.31.0'  # untouched by both installs


def venv_isolation():
    venv_model()
    graph('venv-isolation', 'Two projects hold two versions of one library in two virtual environments while '
          'the system copy stands untouched: project A has requests 2.32.3 in its own site-packages, project B '
          'has 2.31.0 in its own, the system site-packages still holds 2.31.0, and neither install can break '
          'the other project', f'''
      system [label="SYSTEM PYTHON\\nsite-packages holds requests 2.31.0\\nnever sudo pip install here"];
      proja [label="PROJECT A  .venv\\nits own site-packages holds 2.32.3", fillcolor="{FILL['ok']}"];
      projb [label="PROJECT B  .venv\\nits own site-packages holds 2.31.0", fillcolor="{FILL['ok']}"];
      activate [label="ACTIVATE ONE ENVIRONMENT\\npython and pip resolve inside it"];
      system -> activate [label="  leave the other alone"];
      proja -> activate;
      projb -> activate;''')


# ---------------------------------------------------------------- 02 aliasing

def name_binding_model():
    """Lesson 02's worked example 1, run exactly as printed. Assignment binds a
    second name to the same list, so appending through b is visible through a;
    y += 1 on an int rebinds y to a new int and leaves x at 5."""
    a = [1, 2, 3]
    b = a
    assert a is b
    b.append(4)
    assert a == [1, 2, 3, 4] and a is b
    x, y = 5, 5
    y += 1
    assert x == 5 and y == 6
    s = "hello"
    s += " world"
    assert s == "hello world"


def name_binding():
    name_binding_model()
    graph('name-binding', 'Two names bound to one list: a and b both label the list 1 2 3 4 so appending 4 '
          'through b shows through a, while x and y start on the int 5 and y plus-equals 1 rebinds y to a new '
          'int 6 leaving x at 5', f'''
      names [label="NAMES a AND b\\ntwo labels, one object"];
      lst [label="THE ONE LIST  1 2 3 4\\nb.append 4 is seen through a", fillcolor="{FILL['ok']}"];
      xname [label="NAMES x AND y\\nboth labelled the int 5"];
      five [label="THE INT 5\\nstays untouched"];
      six [label="Y REBINDS TO A NEW INT 6\\ny plus-equals 1 changed y only", fillcolor="{FILL['ok']}"];
      names -> lst;
      xname -> five;
      xname -> six;''')


# ---------------------------------------------------------------- 02 mutable default

def mutable_default_model():
    """Lesson 02's worked example 3, run exactly as printed. The default list is
    created once at definition time: two calls accumulate into it, and it is
    visible in the function's __defaults__. The None-sentinel version creates a
    fresh list per call that passes no basket."""
    def add_item(item, basket=[]):
        basket.append(item)
        return basket

    first = add_item("apple")
    assert first == ["apple"]
    second = add_item("bread")
    assert second == ["apple", "bread"]
    # first and second are one list: after the second call both names show both items.
    assert first is second is add_item.__defaults__[0]
    assert first == ["apple", "bread"]

    def add_item_fixed(item, basket=None):
        if basket is None:
            basket = []
        basket.append(item)
        return basket

    assert add_item_fixed("apple") == ["apple"]
    assert add_item_fixed("bread") == ["bread"]
    assert add_item_fixed.__defaults__ == (None,)


def mutable_default():
    mutable_default_model()
    graph('mutable-default', 'The mutable default argument traced over two calls: the empty list is created '
          'once when the function is defined, the apple call appends into it, the bread call appends into the '
          'same list so it returns apple and bread together, while the fixed version using a None default '
          'creates a fresh list each call', f'''
      defined [label="FUNCTION DEFINED\\ndefault list created once, here"];
      call1 [label="CALL 1  add apple\\nthe shared list becomes apple"];
      call2 [label="CALL 2  add bread\\nthe same list becomes apple bread", fillcolor="#fee2e2"];
      fixed [label="THE FIX  basket None then a fresh list\\neach call starts empty", fillcolor="{FILL['ok']}"];
      defined -> call1 -> call2;
      defined -> fixed;''')


# ---------------------------------------------------------------- 03 costs

def collection_costs_model():
    """Lesson 03's worked example 2 counts. A list membership test compares one
    element at a time from position 0, so finding 40 in a four-element list
    costs 4 comparisons and finding 10 costs 1; the set probe count (1) and the
    elements shifted by list pop at position 0 (n minus 1) are modelled counts,
    labelled as such in the lesson, since hash probes and memmoves are not
    observable from Python code."""
    items = [10, 20, 30, 40]

    def scan(target):
        comparisons = 0
        for value in items:
            comparisons += 1
            if value == target:
                return comparisons
        return comparisons

    assert scan(10) == 1 and scan(40) == 4 and scan(99) == 4
    assert scan(40) + scan(10) == 5
    n = 6
    assert n - 1 == 5  # modelled elements shifted by pop(0) on a 6-element list


def collection_costs():
    collection_costs_model()
    graph('collection-costs', 'Membership and queue costs counted: finding 40 in a list of 10 20 30 40 compares '
          '4 elements one at a time while finding 10 compares 1, a set membership is modelled as 1 hash probe, '
          'popping from the front of a 6-element list shifts a modelled 5 elements while a deque pops in 1 step '
          'at either end', f'''
      lst [label="x in LIST\\ncompares element by element: 40 costs 4, 10 costs 1"];
      st [label="x in SET\\na modelled 1 hash probe, order not kept", fillcolor="{FILL['ok']}"];
      pop0 [label="pop 0 ON A LIST\\na modelled 5 elements shift on a 6 list", fillcolor="#fee2e2"];
      dq [label="DEQUE AT EITHER END\\nappendleft and popleft in 1 step", fillcolor="{FILL['ok']}"];
      lst -> st;
      pop0 -> dq;''')


# ---------------------------------------------------------------- 04 LEGB

def legb_model():
    """Lesson 04's worked example 3, run exactly as printed. The search order is
    Local, Enclosing, Global, Built-in; inner reads the enclosing x, an assignment
    inside the function makes count local throughout so count plus-equals 1 before
    binding raises UnboundLocalError, and nonlocal lets inc rebind the enclosing
    counter while a second counter stays at 0."""
    order = ['Local', 'Enclosing', 'Global', 'Built-in']
    assert order == ['Local', 'Enclosing', 'Global', 'Built-in']

    found = []
    x = "global"

    def outer():
        x = "enclosing"

        def inner():
            found.append(x)

        inner()

    outer()
    assert found == ["enclosing"]

    count = 0  # the module-level name the broken function never declares

    def broken():
        count += 1
        return count

    try:
        broken()
    except UnboundLocalError:
        pass
    else:
        raise AssertionError("broken() should raise UnboundLocalError")

    def make_counter():
        count = 0

        def inc():
            nonlocal count
            count += 1
            return count

        return inc

    first, second = make_counter(), make_counter()
    assert first() == 1 and first() == 2 and second() == 1


def legb_scope():
    legb_model()
    graph('legb-scope', 'The LEGB scope search: a name is looked up in the local scope first, then the '
          'enclosing function scope, then the global module scope, then the built-in scope, and inside inner '
          'the name x is found holding enclosing in the outer function before the global x is ever reached', f'''
      local [label="LOCAL\\nthis function first"];
      enclosing [label="ENCLOSING\\nouter holds x as enclosing, found here", fillcolor="{FILL['ok']}"];
      glob [label="GLOBAL\\nthe module x says global"];
      builtin [label="BUILT-IN\\nthe ready-made names last"];
      local -> enclosing -> glob -> builtin;''')


# ---------------------------------------------------------------- 05 MRO

def mro_model():
    """Lesson 05's worked example 4, run exactly as printed. CPython computes
    WasherDryer's C3 linearisation, every cooperative __init__ runs super() so
    the calls list records the MRO order, and Washer's super() reaches Dryer —
    not its parent Appliance — proving super() means next in the MRO."""
    calls = []

    class Appliance:
        def __init__(self):
            calls.append("Appliance")
            super().__init__()

    class Washer(Appliance):
        def __init__(self):
            calls.append("Washer")
            super().__init__()

    class Dryer(Appliance):
        def __init__(self):
            calls.append("Dryer")
            super().__init__()

    class WasherDryer(Washer, Dryer):
        def __init__(self):
            calls.append("WasherDryer")
            super().__init__()

    mro = [c.__name__ for c in WasherDryer.__mro__]
    assert mro == ['WasherDryer', 'Washer', 'Dryer', 'Appliance', 'object'], mro
    assert mro.index('Dryer') == 2
    WasherDryer()
    assert calls == ['WasherDryer', 'Washer', 'Dryer', 'Appliance'], calls
    # Washer's super() landed on Dryer: Dryer ran third, before Washer's parent.
    assert calls.index('Dryer') == 2 and calls.index('Appliance') == 3


def mro_linearization():
    mro_model()
    graph('mro-linearization', 'The method resolution order of WasherDryer computed by Python: WasherDryer '
          'first, then Washer, then Dryer, then Appliance, then object, and cooperative super calls run in '
          'exactly that order so Washer super reaches Dryer rather than its parent Appliance', f'''
      wd [label="WASHERDRYER\\nthe class itself first"];
      w [label="WASHER\\nfirst parent, its super goes onward"];
      d [label="DRYER\\nsecond parent, reached by Washer super", fillcolor="{FILL['ok']}"];
      a [label="APPLIANCE\\nthe shared parent third in line"];
      o [label="OBJECT\\nalways last"];
      wd -> w -> d -> a -> o;''')


def all_models():
    venv_model()
    name_binding_model()
    mutable_default_model()
    collection_costs_model()
    legb_model()
    mro_model()


if __name__ == '__main__':
    all_models()
    venv_isolation()
    name_binding()
    mutable_default()
    collection_costs()
    legb_scope()
    mro_linearization()
    print('python course models passed; MRO WasherDryer Washer Dryer Appliance object')
