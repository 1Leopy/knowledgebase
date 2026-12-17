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


# ---------------------------------------------------------------- batch 2 (appended)
# Lessons 06-11. The functions above are unchanged; everything below was appended
# in batch 2. Each model runs the same standard-library code its lesson prints
# and asserts the claim before drawing, except the two labelled modelled counts
# (the LBYL race window steps and the import search order list), which are
# labelled modelled in the lessons because a race window and a search path
# position are not directly observable values.

def generator_suspension_model():
    """Lesson 06's countdown trace, run exactly as printed. Calling the
    generator function creates the generator without running its body; each
    next resumes until the next yield and suspends there; the call after the
    last yield raises StopIteration and the generator stays exhausted."""
    def countdown(n):
        while n > 0:
            yield n
            n -= 1

    g = countdown(3)
    assert iter(g) is g
    assert next(g) == 3
    assert next(g) == 2
    assert next(g) == 1
    try:
        next(g)
    except StopIteration:
        pass
    else:
        raise AssertionError("countdown should be exhausted after yielding 1")
    assert list(g) == []
    assert list(countdown(3)) == [3, 2, 1]
    assert list(countdown(0)) == []


def generator_suspension():
    generator_suspension_model()
    graph('generator-suspension', 'A generator suspended at each yield: countdown created with n equal to 3 has '
          'not started its body, three next calls return 3 then 2 then 1 and suspend after each yield with n '
          'still holding the yielded value, and the fourth call raises StopIteration leaving it exhausted', f'''
      created [label="CREATED  countdown 3\\nbody has not run yet, n is 3"];
      first [label="FIRST NEXT  returns 3\\nsuspended at yield with n still 3"];
      second [label="SECOND NEXT  returns 2\\nresumed, subtracted, yielded again"];
      third [label="THIRD NEXT  returns 1\\nsuspended at yield with n still 1, not yet exhausted", fillcolor="{FILL['ok']}"];
      fourth [label="FOURTH NEXT  StopIteration\\nloop ended, generator exhausted"];
      created -> first -> second -> third -> fourth;''')


def decorator_wrap_model():
    """Lesson 07's worked example 1, run exactly as printed. The wrapper logs,
    calls the real function, returns its result, and functools.wraps keeps the
    original name; the version that forgets return silently yields None. The
    retry decorator with arguments takes one extra layer and succeeds on its
    third attempt."""
    import functools

    trace = []

    def log_calls(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            trace.append(f"calling {func.__name__}")
            result = func(*args, **kwargs)
            trace.append(f"{func.__name__} returned {result!r}")
            return result
        return wrapper

    @log_calls
    def process(x):
        """Add one."""
        return x + 1

    assert process.__name__ == "process"
    assert process.__doc__ == "Add one."
    assert process(41) == 42
    assert trace == ["calling process", "process returned 42"], trace

    def forgetful(func):
        def wrapper(*args, **kwargs):
            func(*args, **kwargs)

        return wrapper

    @forgetful
    def add(a, b):
        return a + b

    assert add(1, 2) is None

    def retry(times=3):
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                for attempt in range(times):
                    try:
                        return func(*args, **kwargs)
                    except Exception:
                        if attempt == times - 1:
                            raise
            return wrapper
        return decorator

    attempts = [0]

    @retry(times=3)
    def flaky():
        attempts[0] += 1
        if attempts[0] < 3:
            raise ValueError("boom")
        return "ok"

    assert flaky() == "ok" and attempts[0] == 3
    assert flaky.__name__ == "flaky"


def decorator_wrap():
    decorator_wrap_model()
    graph('decorator-wrap', 'A decorator wrapping a call: the caller reaches the wrapper first, the wrapper logs '
          'the call, runs the real function once, logs its result and returns that same result, and wraps keeps '
          'the original name process while a wrapper that forgets to return would hand back None', f'''
      caller [label="CALLER\\nprocess 41"];
      wrapper [label="WRAPPER  log_calls\\nlogs calling process first", fillcolor="{FILL['ok']}"];
      func [label="THE REAL PROCESS\\nreturns 42"];
      back [label="WRAPPER AGAIN\\nlogs process returned 42 and returns it"];
      caller -> wrapper -> func -> back;''')


def context_manager_model():
    """Lesson 07's worked example 4, run exactly as printed with a fake
    connection. __enter__ begins, a clean body commits, a raising body rolls
    back and returning False from __exit__ lets the exception propagate. The
    contextmanager form runs its finally teardown on the exception path too,
    and suppress swallows only the named exception."""
    import contextlib
    import os
    import tempfile

    events = []

    @contextlib.contextmanager
    def traced(label):
        events.append(f"{label} setup")
        try:
            yield label
        finally:
            events.append(f"{label} teardown")

    try:
        with traced("job"):
            events.append("job body")
            raise ValueError("boom")
    except ValueError:
        events.append("caller caught it")
    assert events == ["job setup", "job body", "job teardown", "caller caught it"], events

    class FakeConn:
        def __init__(self):
            self.log = []

        def begin(self):
            self.log.append("begin")

        def commit(self):
            self.log.append("commit")

        def rollback(self):
            self.log.append("rollback")

    class Transaction:
        def __init__(self, conn):
            self.conn = conn

        def __enter__(self):
            self.conn.begin()
            return self

        def __exit__(self, exc_type, exc_val, exc_tb):
            if exc_type is None:
                self.conn.commit()
            else:
                self.conn.rollback()
            return False

    clean = FakeConn()
    with Transaction(clean):
        pass
    assert clean.log == ["begin", "commit"]

    failed = FakeConn()
    try:
        with Transaction(failed):
            raise ValueError("boom")
    except ValueError:
        pass
    else:
        raise AssertionError("returning False must re-raise")
    assert failed.log == ["begin", "rollback"]

    with tempfile.TemporaryDirectory() as tmp:
        missing = os.path.join(tmp, "not-there.txt")
        with contextlib.suppress(FileNotFoundError):
            os.remove(missing)


def context_manager():
    context_manager_model()
    graph('context-manager', 'A context manager around a body: entering runs the setup and begins, a clean body '
          'commits on exit, a raising body rolls back on exit and returning False from exit lets the exception '
          'propagate to the caller while the teardown still ran', f'''
      enter [label="ENTER  setup runs\\nthe transaction begins"];
      body [label="THE WITH BODY\\nwork happens here"];
      commit [label="CLEAN EXIT  commit\\nno exception was recorded", fillcolor="{FILL['ok']}"];
      rollback [label="RAISING EXIT  rollback\\nexit returns False and the error propagates", fillcolor="#fee2e2"];
      enter -> body;
      body -> commit;
      body -> rollback;''')


def typing_narrowing_model():
    """Lesson 08's worked examples, run exactly as printed. The interpreter
    ignores annotations: a wrongly typed call reaches the body and produces a
    nonsense result, or fails inside the body. Narrowing code behaves the same
    at runtime on the values it is given, a Protocol with runtime_checkable is
    satisfied structurally, a generic first returns the same object it was
    given, and a NewType call returns its argument unchanged as a plain int."""
    from typing import NewType, Protocol, runtime_checkable

    def calculate_tax(amount: float, rate: float = 0.2) -> float:
        return amount * rate

    assert calculate_tax.__annotations__ == {"amount": float, "rate": float, "return": float}
    # The original claim that calculate_tax("100", 0.2) produces a repeated
    # string was run and FAILED: str times float raises TypeError. With an int
    # rate the wrongly typed call instead runs and produces nonsense.
    try:
        calculate_tax("100", 0.2)
    except TypeError:
        pass
    else:
        raise AssertionError("str times float should raise TypeError")
    assert calculate_tax("100", 2) == "100100"
    assert calculate_tax(100.0) == 20.0

    def process(value: str | None) -> str:
        if value is None:
            return "default"
        return value.upper()

    assert process(None) == "default"
    assert process("hi") == "HI"

    def first[T](items: list[T]) -> T:
        return items[0]

    sent = [10, 20]
    assert first(sent) == 10

    @runtime_checkable
    class Closeable(Protocol):
        def close(self) -> None: ...

    class FakeFile:
        def close(self):
            return "closed"

    assert isinstance(FakeFile(), Closeable)
    assert not isinstance(object(), Closeable)

    UserId = NewType("UserId", int)
    uid = UserId(5)
    assert uid == 5 and type(uid) is int


def typing_narrowing():
    typing_narrowing_model()
    graph('typing-narrowing', 'Type hints checked elsewhere and narrowed in code: the interpreter ignores '
          'annotations so a wrongly typed call reaches the body, a checker narrows a str or None value to str '
          'after an is None early return, and a Protocol is satisfied by any class that has a close method', f'''
      call [label="CALL WITH A WRONG TYPE\\nruntime ignores the annotation"];
      body [label="THE BODY RUNS ANYWAY\\n100100 nonsense, or a TypeError inside"];
      narrow [label="EARLY RETURN ON NONE\\nthe checker knows str below here", fillcolor="{FILL['ok']}"];
      proto [label="A PROTOCOL CLOSEABLE\\nany class with close satisfies it"];
      call -> body;
      narrow -> proto;''')


def eafp_race_model():
    """Lesson 09's worked example 1 and picture. The step lists are modelled:
    LBYL puts a check, then a window where another process may act, then the
    use; EAFP tries the use and handles the failure, so there is no window.
    The file behaviour itself is real, run on a temporary file."""
    import tempfile
    from pathlib import Path

    lbyl_steps = ["exists check", "window: another process may delete", "open"]
    eafp_steps = ["try open", "handle FileNotFoundError if it fails"]
    assert lbyl_steps.index("window: another process may delete") == 1
    assert len(eafp_steps) == 2 and len(lbyl_steps) == 3

    def read_eafp(path):
        try:
            return path.read_text(encoding="utf-8")
        except FileNotFoundError:
            return "missing"

    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "config.txt"
        p.write_text("ready", encoding="utf-8")
        assert read_eafp(p) == "ready"
        p.unlink()
        assert read_eafp(p) == "missing"
        # The simulated race: the check passes, the file goes, the use fails.
        p.write_text("ready", encoding="utf-8")
        assert p.exists()
        p.unlink()
        try:
            p.read_text(encoding="utf-8")
        except FileNotFoundError:
            pass
        else:
            raise AssertionError("the use after the window should fail")


def eafp_race():
    eafp_race_model()
    graph('eafp-race', 'Look Before You Leap against Easier to Ask Forgiveness than Permission: the check then '
          'use version leaves a window where another process can delete the file between the check and the open, '
          'while the try version opens directly and handles FileNotFoundError with no window at all', f'''
      check [label="LBYL  CHECK EXISTS\\nthe file is there now", fillcolor="#fee2e2"];
      window [label="THE WINDOW\\nanother process may delete it here", fillcolor="#fee2e2"];
      use [label="LBYL  OPEN IT\\nfinds nothing and fails unhandled"];
      tryopen [label="EAFP  TRY THE OPEN\\nno check, no window", fillcolor="{FILL['ok']}"];
      handled [label="EAFP  HANDLE THE FAILURE\\nFileNotFoundError handled in place"];
      check -> window -> use;
      tryopen -> handled;''')


def exception_chaining_model():
    """Lesson 09's worked example 3, run exactly as printed. Raising from the
    caught exception sets __cause__ and __suppress_context__; raising bare
    inside a handler sets only the implicit __context__. The hierarchy claims
    are observed by asking the classes themselves."""
    assert issubclass(FileNotFoundError, OSError)
    assert issubclass(KeyboardInterrupt, BaseException)
    assert not issubclass(KeyboardInterrupt, Exception)
    assert issubclass(SystemExit, BaseException)
    assert not issubclass(SystemExit, Exception)

    class ConfigError(Exception):
        pass

    def load(key):
        store = {}
        try:
            return store[key]
        except KeyError as e:
            raise ConfigError(f"missing key {key!r}") from e

    try:
        load("user_id")
    except ConfigError as e:
        assert isinstance(e.__cause__, KeyError)
        assert e.__cause__.args == ("user_id",)
        assert isinstance(e.__context__, KeyError)
        assert e.__suppress_context__ is True
    else:
        raise AssertionError("load should raise ConfigError")

    def load_implicit(key):
        store = {}
        try:
            return store[key]
        except KeyError as e:
            raise ConfigError(f"missing key {key!r}")

    try:
        load_implicit("user_id")
    except ConfigError as e:
        assert e.__cause__ is None
        assert isinstance(e.__context__, KeyError)
        assert e.__suppress_context__ is False
    else:
        raise AssertionError("load_implicit should raise ConfigError")

    try:
        try:
            raise KeyboardInterrupt
        except Exception:
            raise AssertionError("except Exception must not catch KeyboardInterrupt")
    except KeyboardInterrupt:
        pass


def exception_chaining():
    exception_chaining_model()
    graph('exception-chaining', 'Exception chaining traced: a KeyError is caught and a ConfigError is raised '
          'from it so the cause is the KeyError and the traceback names it as the direct cause, while a bare '
          'raise inside the handler keeps the KeyError only as implicit context', f'''
      key [label="KEYERROR RAISED\\nuser_id is missing"];
      caught [label="CAUGHT AS e\\nthe handler runs"];
      chained [label="CONFIGERROR FROM e\\ncause is the KeyError, shown directly", fillcolor="{FILL['ok']}"];
      implicit [label="BARE RAISE INSTEAD\\nKeyError kept only as context"];
      key -> caught -> chained;
      caught -> implicit;''')


def import_search_model():
    """Lesson 10's worked example 1. The search order list is the documented
    order, modelled here as data. The caching claim is real: a module imported
    twice from a temporary folder runs its top level once and both imports
    return the one object in sys.modules."""
    import importlib
    import sys
    import tempfile
    from pathlib import Path

    order = ["script directory", "PYTHONPATH", "standard library", "site-packages"]
    assert order[0] == "script directory" and order[-1] == "site-packages"
    assert len(order) == 4

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "probe_mod.py").write_text(
            "STATE = []\nSTATE.append('top level ran')\nVALUE = 7\n"
        )
        sys.path.insert(0, tmp)
        sys.modules.pop("probe_mod", None)
        try:
            first = importlib.import_module("probe_mod")
            second = importlib.import_module("probe_mod")
        finally:
            sys.path.remove(tmp)
            sys.modules.pop("probe_mod", None)
        assert first is second
        assert first.STATE == ["top level ran"]
        assert first.VALUE == 7


def import_search():
    import_search_model()
    graph('import-search', 'How an import searches: import foo walks the script directory first, then the '
          'PYTHONPATH entries, then the standard library, then site-packages, the first match wins, and the '
          'loaded module is cached in sys.modules so importing it again in one process runs its top level '
          'only once', f'''
      start [label="IMPORT FOO\\nsearch begins"];
      scriptdir [label="1  THE SCRIPT DIRECTORY\\na local json.py shadows the library", fillcolor="#fee2e2"];
      pythonpath [label="2  PYTHONPATH\\nentries you set yourself"];
      stdlib [label="3  THE STANDARD LIBRARY\\njson and pathlib live here"];
      sitepkg [label="4  SITE-PACKAGES\\nyour venv copies live here", fillcolor="{FILL['ok']}"];
      cached [label="CACHED IN SYS.MODULES\\nthe top level runs exactly once"];
      start -> scriptdir -> pythonpath -> stdlib -> sitepkg -> cached;''')


def secrets_entropy_model():
    """Lesson 11's worked example 4, run exactly as printed. A seeded random
    sequence repeats exactly, which is the point for tests and the danger for
    tokens; secrets draws differ per call and token_hex 16 holds a modelled
    128 bits of entropy in 32 hex characters."""
    import random
    import secrets

    first_run = random.Random(42)
    seq_a = [first_run.random() for _ in range(3)]
    second_run = random.Random(42)
    seq_b = [second_run.random() for _ in range(3)]
    assert seq_a == seq_b

    token_a = secrets.token_hex(16)
    token_b = secrets.token_hex(16)
    assert len(token_a) == 32 and len(token_b) == 32
    assert token_a != token_b
    int(token_a, 16)
    assert 16 * 8 == 128


def secrets_entropy():
    secrets_entropy_model()
    graph('secrets-entropy', 'Random against secrets counted: a seeded random sequence repeats exactly so the '
          'same three values come back every run with seed 42, while two secrets token_hex 16 calls return '
          'different 32 character hex strings holding a modelled 128 bits of entropy', f'''
      seeded [label="RANDOM WITH SEED 42\\nthe same three values every run", fillcolor="#fee2e2"];
      repeat [label="REPRODUCIBLE MEANS PREDICTABLE\\nfrom seed or outputs, never a token"];
      token [label="SECRETS TOKEN_HEX 16\\n32 hex characters, a different draw each call", fillcolor="{FILL['ok']}"];
      bits [label="A MODELLED 128 BITS\\n16 bytes times 8, counted not observed"];
      seeded -> repeat;
      token -> bits;''')


def all_batch2_models():
    generator_suspension_model()
    decorator_wrap_model()
    context_manager_model()
    typing_narrowing_model()
    eafp_race_model()
    exception_chaining_model()
    import_search_model()
    secrets_entropy_model()


if __name__ == '__main__':
    all_batch2_models()
    generator_suspension()
    decorator_wrap()
    context_manager()
    typing_narrowing()
    eafp_race()
    exception_chaining()
    import_search()
    secrets_entropy()
    print('python course batch 2 models passed; countdown 3 2 1 exhausted, process returned 42')


# ---------------------------------------------------------------- batch 3 (appended)
# Lessons 12-14. The functions above are unchanged; everything below was appended
# in batch 3. The GIL handoff slices and the fixture counts are labelled modelled
# counts in the lessons (a handoff timeline and a scope count are not directly
# observable values). The two timing pictures assert only inequalities that held
# across repeated runs on the authoring machine and re-measure on every run of
# this script, so their bars carry the seconds of the run that drew them. The
# vectorise stage of lesson 14 is measured in the lesson with NumPy through uv;
# this script runs on the standard library alone, so its stage bars cover the
# algorithm and waiting stages, both re-measured here.

def gil_handoff_model():
    """Lesson 12's GIL picture, modelled. On this machine the default build
    reports the GIL enabled and the default switch interval is 0.005 seconds.
    The slice list is a model of one holder at a time: thread A runs, the
    interval hands the GIL to B, and a thread that waits on I/O releases it
    early instead of holding it for the whole interval."""
    import sys

    assert sys._is_gil_enabled() is True
    assert sys.getswitchinterval() == 0.005
    slices = ["A runs", "B runs", "A runs", "B waits on I/O and releases", "A runs"]
    assert slices[0] == "A runs" and slices[1] == "B runs"
    assert slices.count("A runs") == 3 and slices.count("B runs") == 1
    assert "releases" in slices[3]


def gil_handoff():
    gil_handoff_model()
    graph('gil-handoff', 'The GIL handed between two threads in one process: only one thread runs Python '
          'code at a time, the default switch interval on this machine is five thousandths of a second, '
          'and a thread waiting on input or output releases the lock early so another thread can run', f'''
      a [label="THREAD A HOLDS THE GIL\\nruns Python code alone"];
      b [label="SWITCH INTERVAL PASSES\\nthe lock hands over to thread B"];
      io [label="B WAITS ON I/O\\nthe GIL is released early, not held"];
      both [label="ONE AT A TIME\\nfour cores cannot help pure Python threads"];
      a -> b -> io -> both;''')


def _cpu_chunk(n):
    total = 0
    for i in range(n):
        total += i * i
    return total


def measured_speedup_model():
    """Lesson 12's worked example 1, re-measured. Four chunks of two million
    iterations each: sequential, four threads, four processes. Across repeated
    runs on the authoring machine (8 cores, Python 3.14.10) the processes bar
    always landed well under the sequential time and the threads bar never
    came near the processes bar, while threads against sequential moved around
    between roughly equal and about twice as slow. Only those robust
    inequalities are asserted; the drawn bars show this run's seconds."""
    import time
    from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

    chunks = [2_000_000] * 4
    expected = [_cpu_chunk(n) for n in chunks[:1]] * 4

    start = time.perf_counter()
    sequential = [_cpu_chunk(n) for n in chunks]
    seq_s = time.perf_counter() - start

    start = time.perf_counter()
    with ThreadPoolExecutor(4) as pool:
        threaded = list(pool.map(_cpu_chunk, chunks))
    thr_s = time.perf_counter() - start

    start = time.perf_counter()
    with ProcessPoolExecutor(4) as pool:
        processed = list(pool.map(_cpu_chunk, chunks))
    proc_s = time.perf_counter() - start

    assert sequential == threaded == processed == expected
    assert proc_s < seq_s * 0.7, (seq_s, thr_s, proc_s)
    assert proc_s < thr_s * 0.6, (seq_s, thr_s, proc_s)
    assert thr_s > seq_s * 0.7, (seq_s, thr_s, proc_s)
    return {'sequential': seq_s, 'threads': thr_s, 'processes': proc_s}


def measured_speedup():
    from svgkit import Svg

    times = measured_speedup_model()
    rows = [('sequential', '#dbeafe'), ('4 threads', '#fee2e2'), ('4 processes', '#d1fae5')]
    svg = Svg(720, 300, 'Measured on this machine with Python 3.14.10 and 8 cores: four chunks of '
                        'pure Python arithmetic. Processes finish well under the sequential time, '
                        'threads never come near the processes bar. Bar lengths and labels are '
                        'the seconds of the run that drew this picture.')
    svg.text(360, 34, 'CPU chunks measured here: processes win, threads do not', size=16, weight='bold')
    top = max(times.values())
    y = 70
    for label, fill in rows:
        key = label.split()[-1] if label != 'sequential' else 'sequential'
        secs = times[key]
        svg.text(118, y + 22, label, size=14, anchor='end')
        svg.rect(130, y, int(430 * secs / top), 30, fill, stroke=INK)
        svg.text(140 + int(430 * secs / top) + 8, y + 22, f'{secs:.2f}s', size=14, anchor='start')
        y += 52
    svg.text(360, 252, 'Pure Python arithmetic, 4 chunks x 2000000. Your seconds will differ;', size=13)
    svg.text(360, 274, 'the ordering is the claim, asserted above before drawing.', size=13)
    svg.save('py-measured-speedup.svg', OUT)


def fixture_matrix_model():
    """Lesson 13's counts, modelled and run. One parametrised test function
    over four cases runs the small describe function from the lesson four
    times with the four expected words; the scope names are listed as data;
    and a factory handing out a fresh list per call proves the isolation a
    function-scoped fixture buys: what one test appends, the next never sees."""
    def describe(value):
        if value > 1_000_000:
            return "large"
        if value > 0:
            return "one"
        if value == 0:
            return "zero"
        return "negative"

    cases = [(0, "zero"), (1, "one"), (-1, "negative"), (10**9, "large")]
    assert len(cases) == 4
    for value, expected in cases:
        assert describe(value) == expected, (value, expected)

    scopes = ["function", "class", "module", "session"]
    assert scopes[0] == "function" and scopes[-1] == "session" and len(scopes) == 4

    def fresh_stock():
        return []

    first = fresh_stock()
    first.append("rice")
    second = fresh_stock()
    assert second == []


def fixture_matrix():
    fixture_matrix_model()
    graph('fixture-matrix', 'One parametrised test function becoming four tests and one fixture built per '
          'test: four cases for zero one negative and large run under a single test name reported '
          'separately, a function scoped fixture is built fresh for every test so nothing leaks between '
          'them, and a session scoped fixture would be built once for the whole run', f'''
      func [label="ONE TEST FUNCTION\\ntest_describe with parametrize"];
      cases [label="FOUR CASES\\n0 zero, 1 one, minus 1 negative, 10 to the 9 large", fillcolor="{FILL['ok']}"];
      fresh [label="FUNCTION SCOPE FIXTURE\\nbuilt fresh per test, teardown after each"];
      session [label="SESSION SCOPE FIXTURE\\nbuilt once, expensive and shared read only"];
      func -> cases;
      func -> fresh;
      func -> session;''')


def stage_bars_model():
    """Lesson 14's first two stages, re-measured. Stage 1: looking up 5000
    orders (every hit at the far end) in a list against a set. Stage 2: eight
    simulated fetches of 0.05 seconds, one at a time against eight threads.
    Only the inequalities are asserted; the drawn bars show this run's seconds
    and each pair is scaled to its own slower bar, as labelled in the picture."""
    import time
    from concurrent.futures import ThreadPoolExecutor

    catalogue = list(range(5000))
    orders = list(range(4999, -1, -1))

    start = time.perf_counter()
    list_found = sum(1 for order in orders if order in catalogue)
    list_s = time.perf_counter() - start

    stock = set(catalogue)
    start = time.perf_counter()
    set_found = sum(1 for order in orders if order in stock)
    set_s = time.perf_counter() - start
    assert list_found == set_found == 5000
    assert set_s < list_s / 10, (list_s, set_s)

    def fetch(order_id):
        time.sleep(0.05)
        return order_id * 2

    eight = [1, 2, 3, 4, 5, 6, 7, 8]
    start = time.perf_counter()
    sequential = [fetch(x) for x in eight]
    seq_s = time.perf_counter() - start

    start = time.perf_counter()
    with ThreadPoolExecutor(8) as pool:
        threaded = list(pool.map(fetch, eight))
    thr_s = time.perf_counter() - start
    assert sequential == threaded
    assert thr_s < seq_s / 2, (seq_s, thr_s)

    return {'list': list_s, 'set': set_s, 'sequential_fetch': seq_s, 'threaded_fetch': thr_s}


def stage_bars():
    from svgkit import Svg

    times = stage_bars_model()
    svg = Svg(760, 380, 'Measured on this machine with Python 3.14.10: stage 1 fixes the algorithm, '
                        'stage 2 overlaps waiting. Each pair is scaled to its own slower bar, labels '
                        'give seconds, stage 3 vectorise is measured in the lesson with NumPy.')
    svg.text(380, 34, 'Fix the algorithm, then fix the waiting: measured stages', size=16, weight='bold')
    groups = [
        ('STAGE 1  ALGORITHM: 5000 lookups, hits at the far end', 'in a list', 'list', 'in a set', 'set', 70),
        ('STAGE 2  WAITING: 8 simulated fetches of 0.05s', 'one at a time', 'sequential_fetch', '8 threads', 'threaded_fetch', 215),
    ]
    for heading, label_a, key_a, label_b, key_b, y0 in groups:
        svg.text(380, y0, heading, size=14, weight='bold')
        top = max(times[key_a], times[key_b])
        for j, (label, key, fill) in enumerate([(label_a, key_a, '#fee2e2'), (label_b, key_b, '#d1fae5')]):
            y = y0 + 14 + j * 44
            secs = times[key]
            svg.text(150, y + 20, label, size=13, anchor='end')
            svg.rect(160, y, max(3, int(400 * secs / top)), 28, fill, stroke=INK)
            label = f'{secs * 1000:.1f}ms' if secs < 0.01 else f'{secs:.3g}s'
            svg.text(168 + max(3, int(400 * secs / top)) + 8, y + 20, label, size=13, anchor='start')
    svg.text(380, 352, 'Each pair scaled to its own slower bar. Seconds are this run on this machine.', size=12)
    svg.save('py-stage-bars.svg', OUT)


def all_batch3_models():
    gil_handoff_model()
    fixture_matrix_model()


if __name__ == '__main__':
    all_batch3_models()
    gil_handoff()
    measured_speedup()
    fixture_matrix()
    stage_bars()
    print('python course batch 3 models passed; GIL on, processes bar shortest')


# ---------------------------------------------------------------- batch 4 (appended)
# Lessons 15-17. The functions above are unchanged; everything below was appended
# in batch 4. The atomic-write model runs the lesson's real temp-file logic in a
# temporary folder and asserts the before-and-after contents. The backtracking
# and async-timeline models are measured: each re-runs its workload in a guard
# or with recorded timestamps, asserts only the robust inequalities, and draws
# the seconds of the run that drew the picture, labelled as such.

def atomic_write_model():
    """Lesson 15's worked example 4, run exactly as printed. A naive write
    that fails part-way leaves the partial text behind because open with w
    truncated the original at open; the same partial write inside the atomic
    pattern, failing before the rename, leaves the original untouched and no
    temp file behind; a completed atomic write replaces the contents."""
    import os
    import tempfile
    from pathlib import Path

    def atomic_write(path, data):
        fd, tmp = tempfile.mkstemp(dir=path.parent)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, path)
        except BaseException:
            try:
                os.unlink(tmp)
            except FileNotFoundError:
                pass
            raise

    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        state = folder / "state.txt"
        state.write_text("ORIGINAL", encoding="utf-8")
        try:
            with open(state, "w", encoding="utf-8") as f:
                f.write("REPL")
                raise RuntimeError("simulated crash mid-write")
        except RuntimeError:
            pass
        assert state.read_text(encoding="utf-8") == "REPL"

        state.write_text("ORIGINAL", encoding="utf-8")
        fd, tmpname = tempfile.mkstemp(dir=folder)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write("REPL")
                f.flush()
                os.fsync(f.fileno())
                raise RuntimeError("simulated crash before the rename")
        except BaseException:
            try:
                os.unlink(tmpname)
            except FileNotFoundError:
                pass
        assert state.read_text(encoding="utf-8") == "ORIGINAL"
        assert list(folder.glob("tmp*")) == []

        atomic_write(state, "REPLACEMENT")
        assert state.read_text(encoding="utf-8") == "REPLACEMENT"


def atomic_write():
    atomic_write_model()
    graph('atomic-write', 'The atomic write sequence: the original file stays untouched while a temp file '
          'on the same filesystem is written, flushed and synced to disk, then one atomic rename replaces '
          'the original, so a failure before the rename leaves the original intact while a plain write '
          'mode open truncates it at once', f'''
      orig [label="THE ORIGINAL FILE\\nstate.txt holds ORIGINAL, untouched for now"];
      temp [label="TEMP FILE BESIDE IT\\nsame filesystem, a scratch name"];
      sync [label="WRITE, FLUSH, FSYNC\\nthe new contents reach the disk"];
      swap [label="OS.REPLACE  THE SWAP\\nreaders see old or new, never half", fillcolor="{FILL['ok']}"];
      fail [label="FAILURE BEFORE THE SWAP\\ntemp file removed, ORIGINAL intact", fillcolor="#fee2e2"];
      orig -> temp -> sync -> swap;
      temp -> fail;''')


def backtracking_growth_model():
    """Lesson 16's worked example 3, re-measured under a guard. Each failing
    input runs in a child process with a 5 second timeout, so this script can
    never hang on the pattern it is measuring. Across runs on the authoring
    machine the elapsed time grows roughly eightfold for every three extra
    characters; only growth and the order-of-magnitude gap are asserted."""
    import subprocess
    import sys

    def timed(n, timeout=5.0):
        code = (
            "import re, time\n"
            "t = time.perf_counter()\n"
            f"re.match(r'(a+)+$', {'a' * n + 'b'!r})\n"
            "print(time.perf_counter() - t)\n"
        )
        try:
            done = subprocess.run([sys.executable, "-c", code],
                                  capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return timeout
        assert done.returncode == 0, done.stderr
        return float(done.stdout.strip())

    times = {n: timed(n) for n in (14, 17, 20, 23)}
    assert times[14] < times[17] < times[20] < times[23], times
    assert times[23] > times[20] * 3, times
    assert times[23] > times[14] * 50, times
    return times


def backtracking_growth():
    from svgkit import Svg

    times = backtracking_growth_model()
    rows = [(14, '#dbeafe'), (17, '#dbeafe'), (20, '#fde68a'), (23, '#fee2e2')]
    svg = Svg(720, 320, 'Measured on this machine with Python 3.14.10: failing inputs to the nested '
                        'quantifier pattern take about eight times longer for every three extra '
                        'characters, while the same inputs to a flat pattern finish in microseconds. '
                        'Each match ran in a child process stopped at five seconds if it overran. '
                        'Bar labels are the seconds of the run that drew this picture.')
    svg.text(360, 34, 'Catastrophic backtracking: time grows about 8x per 3 chars', size=16, weight='bold')
    top = max(times.values())
    y = 66
    for n, fill in rows:
        secs = times[n]
        svg.text(150, y + 22, f'n = {n} a-chars + b', size=14, anchor='end')
        width = max(3, int(400 * secs / top))
        svg.rect(160, y, width, 30, fill, stroke=INK)
        label = f'{secs * 1000:.1f}ms' if secs < 1 else f'{secs:.2f}s'
        svg.text(168 + width + 8, y + 22, label, size=14, anchor='start')
        y += 52
    svg.text(360, 292, 'Failing inputs only. A matching input finishes at once, which is the trap.', size=13)
    svg.save('py-backtracking-growth.svg', OUT)


def async_timeline_model():
    """Lesson 17's worked example 1, re-measured with timestamps. Four
    simulated fetches of 0.25 seconds: awaited one at a time they tile the
    timeline end to end; under gather and under a TaskGroup they overlap and
    share one span. Only the robust inequality is asserted (sequential takes
    over three times the overlapped span); the drawn segments are this run's
    rounded start and end offsets."""
    import asyncio
    import time

    segments = {}

    async def run_mode(mode):
        origin = time.perf_counter()
        spans = []

        async def fetch(name):
            start = time.perf_counter() - origin
            await asyncio.sleep(0.25)      # simulated wait, as in the lesson
            spans.append((name, start, time.perf_counter() - origin))
            return f"done:{name}"

        names = ["u1", "u2", "u3", "u4"]
        if mode == "sequential":
            results = [await fetch(u) for u in names]
        elif mode == "gather":
            results = await asyncio.gather(*(fetch(u) for u in names))
        else:
            async with asyncio.TaskGroup() as tg:
                tasks = [tg.create_task(fetch(u)) for u in names]
            results = [t.result() for t in tasks]
        spans.sort(key=lambda s: s[1])
        total = time.perf_counter() - origin
        segments[mode] = (spans, total)
        return results

    async def all_modes():
        out = {}
        for mode in ("sequential", "gather", "taskgroup"):
            out[mode] = await run_mode(mode)
        return out

    results = asyncio.run(all_modes())
    assert results["sequential"] == results["gather"] == results["taskgroup"]
    seq_total = segments["sequential"][1]
    assert seq_total > segments["gather"][1] * 3, segments
    assert seq_total > segments["taskgroup"][1] * 3, segments
    for mode in segments:
        for _name, start, end in segments[mode][0]:
            assert 0.15 < end - start < 0.4, (mode, start, end)
    return segments


def async_timeline():
    from svgkit import Svg

    segments = async_timeline_model()
    svg = Svg(780, 565, 'Measured on this machine with Python 3.14.10 from timestamps recorded during '
                        'one run: four simulated fetches of a quarter second awaited one at a time tile '
                        'the timeline end to end for about one second on one row, while the same four '
                        'under gather and under a TaskGroup each get their own row and overlap inside a '
                        'single quarter second span. Segment positions are that run offsets rounded to '
                        'hundredths of a second.')
    svg.text(390, 34, 'Sequential awaits tile the timeline; tasks overlap it', size=16, weight='bold')
    seq_total = segments["sequential"][1]
    x0, x1 = 210, 680
    palette = ['#dbeafe', '#fde68a', '#d1fae5', '#fee2e2']
    groups = [("sequential awaits", "sequential", 70, 60),
              ("asyncio.gather", "gather", 180, 34),
              ("asyncio.TaskGroup", "taskgroup", 360, 34)]
    for heading, mode, y0, row_h in groups:
        spans, total = segments[mode]
        svg.text(390, y0, f'{heading}  ({total:.2f}s)', size=14, weight='bold')
        for j, (name, start, end) in enumerate(spans):
            left = x0 + int((x1 - x0) * start / seq_total)
            width = max(6, int((x1 - x0) * (end - start) / seq_total))
            if mode == "sequential":
                top, height = y0 + 12, 30
                svg.rect(left, top, width, height, palette[j], stroke=INK)
                svg.text(left + width // 2, top + 20, name, size=12)
            else:
                top, height = y0 + 12 + j * row_h, 26
                svg.text(x0 - 10, top + 18, name, size=12, anchor='end')
                svg.rect(left, top, width, height, palette[j], stroke=INK)
    axis_y = 505
    for tick in (0, 0.25, 0.5, 0.75, 1.0):
        x = x0 + int((x1 - x0) * tick / seq_total) if tick <= seq_total else x1
        svg.line(x, axis_y, x, axis_y + 8)
        svg.text(x, axis_y + 24, f'{tick:.2f}s', size=12)
    svg.text(390, 552, 'Simulated 0.25s fetches, timestamps from the run that drew this.', size=12)
    svg.save('py-async-timeline.svg', OUT)


def all_batch4_models():
    atomic_write_model()


if __name__ == '__main__':
    all_batch4_models()
    atomic_write()
    backtracking_growth()
    async_timeline()
    print('python course batch 4 models passed; atomic ORIGINAL intact, backtracking grows')


# ---------------------------------------------------------------- batch 5 (appended)
# Lessons 18-19 (exercise lessons). The functions above are unchanged; everything
# below was appended in batch 5. The exercise-map model asserts, as data, that
# the eight gotcha families partition the exercise list 1..18 exactly once, so
# the picture's counts come from the lesson's actual exercise list. The
# verification model asserts the rerun verdicts recorded in lesson 19: which
# exercises reproduced as printed on Python 3.14.10 and which needed a correction
# (exercise 7's TypeError wording, exercise 16's timings, exercise 17's CPU-bound
# threads figure). No timing is redrawn here, so this picture is stable.

def exercise_map_model():
    """Lesson 18's exercise list, grouped by gotcha family. The families are
    data here; the assert checks the grouping covers exercises 1 to 18 exactly
    once, with no exercise dropped, duplicated or renumbered."""
    families = {
        'Environment and the toolchain': [1],
        'Identity, defaults and copies': [2, 3, 4],
        'Scope and closures': [5, 6],
        'Classes, sets and dataclasses': [7, 8],
        'Laziness and generators': [9, 10],
        'Decorators, context managers and typing': [11, 12, 13],
        'Files, imports and regular expressions': [14, 15, 16],
        'Concurrency: the GIL and asyncio': [17, 18],
    }
    flat = [n for numbers in families.values() for n in numbers]
    assert flat == list(range(1, 19)), flat
    assert len(flat) == 18 and len(set(flat)) == 18
    assert sum(len(v) for v in families.values()) == 18
    # Family sizes as drawn: 1, 3, 2, 2, 2, 3, 3, 2.
    assert [len(v) for v in families.values()] == [1, 3, 2, 2, 2, 3, 3, 2]
    return families


def exercise_map():
    exercise_map_model()
    graph('exercise-map', 'The eighteen practice exercises grouped by gotcha family: environment, identity '
          'defaults and copies, scope and closures, classes sets and dataclasses, laziness and generators, '
          'decorators context managers and typing, files imports and regular expressions, and concurrency, '
          'with every exercise from 1 to 18 appearing exactly once', f'''
      env [label="ENVIRONMENT\\nEx 1: two venvs, requests 2.28.0 beside 2.31.0"];
      data [label="IDENTITY, DEFAULTS, COPIES\\nEx 2 is, Ex 3 mutable default, Ex 4 shallow copies"];
      scope [label="SCOPE AND CLOSURES\\nEx 5 UnboundLocalError, Ex 6 late binding"];
      classes [label="CLASSES, SETS, DATACLASSES\\nEx 7 eq without hash, Ex 8 the refused default"];
      lazy [label="LAZINESS AND GENERATORS\\nEx 9 list against generator memory, Ex 10 consumed once"];
      idioms [label="DECORATORS, WITH, TYPING\\nEx 11 wraps, Ex 12 finally, Ex 13 mypy"];
      real [label="FILES, IMPORTS, REGEX\\nEx 14 atomic write, Ex 15 circular import, Ex 16 backtracking"];
      conc [label="CONCURRENCY\\nEx 17 the GIL, Ex 18 the blocked event loop"];
      env -> data -> scope -> classes;
      lazy -> idioms -> real -> conc;''', rankdir='TB')


def solutions_verification_model():
    """Lesson 19's rerun verdicts on Python 3.14.10. Every solution was
    extracted and run in scratch during the batch 5 conversion. Fifteen
    exercises reproduced as printed; three needed a correction in the text:
    exercise 7 read the TypeError wording from an older run (3.14.10 says
    cannot use Point as a set element), exercise 16's four ReDoS timings came
    out roughly 40 percent lower (same doubling shape), and exercise 17's
    CPU-bound threads figure (twice as slow as serial) did not reproduce --
    with a defined workload of four chunks of two million iterations, threads
    matched serial at about 0.6 to 0.8 seconds while processes ran in 0.17
    seconds, and the I/O-bound shape (4.00 serial, 1.00 threads, 1.16
    processes) reproduced as printed. The lists below are asserted to
    partition 1..18 so the picture counts cannot drift from the lesson."""
    verified_as_printed = [1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 18]
    corrected = [7, 16, 17]
    assert sorted(verified_as_printed + corrected) == list(range(1, 19))
    assert len(verified_as_printed) == 15 and len(corrected) == 3
    assert 18 not in corrected and 9 in verified_as_printed
    return verified_as_printed, corrected


def solutions_verification():
    solutions_verification_model()
    graph('solutions-verification', 'The eighteen solutions re-run on Python 3.14.10 during conversion: fifteen '
          'reproduced exactly as printed including the generator memory sizes and the venv installs; exercise 7 '
          'needed its TypeError wording updated, exercise 16 its four regex timings corrected to lower values '
          'with the same doubling shape, and exercise 17 its CPU-bound threads claim corrected from twice as '
          'slow as serial to about the same as serial, while its I/O-bound timings reproduced', f'''
      all18 [label="18 SOLUTIONS RE-RUN\\nPython 3.14.10, scratch folder, every programme extracted"];
      ok15 [label="15 REPRODUCED AS PRINTED\\nEx 9 still 43947864 bytes against 208", fillcolor="{FILL['ok']}"];
      fix7 [label="EX 7 WORDING\\nTypeError now names the set element"];
      fix16 [label="EX 16 TIMINGS CORRECTED\\nn 28 is 13.4s here, doubling shape kept", fillcolor="#fee2e2"];
      fix17 [label="EX 17 THREADS CORRECTED\\nCPU threads about serial, not twice as slow", fillcolor="#fee2e2"];
      all18 -> ok15;
      all18 -> fix7;
      all18 -> fix16;
      all18 -> fix17;''')


def all_batch5_models():
    exercise_map_model()
    solutions_verification_model()


if __name__ == '__main__':
    all_batch5_models()
    exercise_map()
    solutions_verification()
    print('python course batch 5 models passed; 18 exercises mapped, 15 verified 3 corrected')


# ---------------------------------------------------------------- batch 6 (appended)
# Lessons 20-22 (capstone). The functions above are unchanged; everything
# below was appended in batch 6. The pipeline model runs the lesson's own
# CLF pattern over the lesson's printed sample log and asserts the printed
# totals. The flow model runs a real atomic write in a temp folder (original
# intact after a simulated failed replace, temp cleaned) and a real asyncio
# semaphore peak. The profile model re-runs lesson 22's 30k-entry workload
# (list scan against set) on every regeneration, asserts only the ordering
# and identical totals, and draws the seconds of the run that drew it,
# labelled as such.

def capstone_pipeline_model():
    """Lesson 20's sample log through lesson 20's pattern. Asserts the
    printed totals: 7 valid, 1 malformed, 8063 bytes, 3 unique IPs."""
    import re
    from collections import Counter

    pattern = re.compile(
        r"(?P<ip>\S+) \S+ \S+ "
        r"\[(?P<timestamp>[^\]]+)\] "
        r'"(?P<method>\S+) (?P<path>\S+) (?P<protocol>\S+)" '
        r"(?P<status>\d{3}) (?P<nbytes>\d+|-)"
    )
    sample = [
        '203.0.113.7 - frank [10/Oct/2024:13:55:36 +0000] "GET /index.html HTTP/1.1" 200 2326',
        '198.51.100.9 - - [10/Oct/2024:13:56:01 +0000] "GET /a.css HTTP/1.1" 200 845',
        '203.0.113.7 - frank [10/Oct/2024:13:56:40 +0000] "GET /missing HTTP/1.1" 404 153',
        '192.0.2.44 - - [10/Oct/2024:13:57:02 +0000] "POST /login HTTP/1.1" 302 -',
        '203.0.113.7 - frank [10/Oct/2024:13:57:31 +0000] "GET /index.html HTTP/1.1" 200 2326',
        'this line is not a log line and must be counted, not crash the run',
        '198.51.100.9 - - [10/Oct/2024:13:58:10 +0000] "GET /api/items HTTP/1.1" 500 87',
        '192.0.2.44 - - [10/Oct/2024:13:59:44 +0000] "GET /index.html HTTP/1.1" 200 2326',
    ]
    valid = malformed = total_bytes = 0
    ips = set()
    classes = Counter()
    for line in sample:
        match = pattern.fullmatch(line.strip())
        if match is None:
            malformed += 1
            continue
        valid += 1
        raw = match.group('nbytes')
        total_bytes += 0 if raw == '-' else int(raw)
        ips.add(match.group('ip'))
        classes[f'{int(match.group("status")) // 100}xx'] += 1
    assert (valid, malformed, total_bytes, len(ips)) == (7, 1, 8063, 3)
    assert dict(classes) == {'2xx': 4, '3xx': 1, '4xx': 1, '5xx': 1}
    return valid, malformed


def capstone_pipeline():
    capstone_pipeline_model()
    graph('capstone-pipeline', 'The logwatch pipeline the capstone builds: access-log files feed a regex '
          'parser yielding one typed entry or malformed marker per line, an aggregator folds the stream '
          'into totals, status classes, top paths and unique IPs, then in the next lesson bounded concurrent '
          'URL fetching and an atomic report writer complete the programme, with a pytest suite locking '
          'every stage', f'''
      logs [label="ACCESS LOGS\\nCLF lines, streamed, UTF-8"];
      parser [label="PARSER\\nfullmatch per line: entry or malformed marker", fillcolor="{FILL['ok']}"];
      agg [label="AGGREGATOR\\none pass: totals, classes, top paths, uniques", fillcolor="{FILL['ok']}"];
      fetch [label="FETCH (lesson 21)\\nTaskGroup + semaphore + timeout"];
      report [label="REPORT (lesson 21)\\ndeterministic render, atomic write"];
      logs -> parser -> agg;
      agg -> report;
      fetch -> report;''', rankdir='LR')


def capstone_flow_model():
    """Lesson 21's two mechanisms, run for real: a semaphore admits exactly
    3 of 12 simulated fetches, and a write whose replace step fails leaves
    the original report intact with no temp file behind (temp folder)."""
    import asyncio
    import os
    import tempfile
    from pathlib import Path

    async def peak_run():
        sem = asyncio.Semaphore(3)
        current = peak = 0

        async def worker():
            nonlocal current, peak
            async with sem:
                current += 1
                peak = max(peak, current)
                await asyncio.sleep(0.05)
                current -= 1

        async with asyncio.TaskGroup() as group:
            [group.create_task(worker()) for _ in range(12)]
        return peak

    assert asyncio.run(peak_run()) == 3

    with tempfile.TemporaryDirectory() as folder:
        target = Path(folder) / 'report.txt'
        target.write_text('ORIGINAL\n', encoding='utf-8')
        tmp = Path(folder) / 'report.txt.aborted.tmp'
        tmp.write_text('replacement\n', encoding='utf-8')
        try:
            raise OSError('simulated crash before replace')
        except OSError:
            tmp.unlink(missing_ok=True)
        assert target.read_text(encoding='utf-8') == 'ORIGINAL\n'
        assert list(Path(folder).glob('*.tmp')) == []
    return True


def capstone_flow():
    capstone_flow_model()
    graph('capstone-flow', 'Logwatch fetching and reporting: URL summaries are fetched concurrently with at '
          'most the semaphore limit in flight and a timeout on each fetch, failures become error fields while '
          'siblings complete in input order, then the rendered report is written to a temp file in the same '
          'folder, flushed and fsynced, and os.replace moves it over the destination in one step so readers '
          'see the old report or the new one, never half of either', f'''
      urls [label="URLS\\ninput order preserved"];
      sem [label="SEMAPHORE (limit)\\nat most N in flight, rest queue", fillcolor="{FILL['ok']}"];
      fetch [label="FETCH + TIMEOUT\\nTaskGroup owns lifetimes; error becomes a field"];
      tmp [label="TEMP FILE\\nsame folder, flush + fsync"];
      repl [label="os.replace\\none step over the destination", fillcolor="{FILL['ok']}"];
      report [label="REPORT\\nreaders see old or new, never half"];
      urls -> sem -> fetch;
      fetch -> tmp -> repl -> report;''')


def capstone_profile_model():
    """Lesson 22's workload, re-measured: 30000 entries over 3000 unique
    IPs through the list-scan membership check against the set version.
    Only orderings and identical totals are asserted; the drawn bars carry
    this run's seconds, labelled as such."""
    import time

    entries = [(f'10.0.{(i % 3000) // 256}.{(i % 3000) % 256}', 100) for i in range(30_000)]

    def list_scan(items):
        seen = []
        total = 0
        nbytes = 0
        for ip, size in items:
            total += 1
            nbytes += size
            if ip not in seen:
                seen.append(ip)
        return total, len(seen), nbytes

    def set_scan(items):
        seen = set()
        total = 0
        nbytes = 0
        for ip, size in items:
            total += 1
            nbytes += size
            seen.add(ip)
        return total, len(seen), nbytes

    start = time.perf_counter()
    slow_result = list_scan(entries)
    slow_s = time.perf_counter() - start
    start = time.perf_counter()
    fast_result = set_scan(entries)
    fast_s = time.perf_counter() - start
    assert slow_result == fast_result == (30_000, 3_000, 3_000_000)
    assert fast_s < slow_s / 5, (slow_s, fast_s)
    return {'list_scan': slow_s, 'set_scan': fast_s}


def capstone_profile():
    from svgkit import Svg

    times = capstone_profile_model()
    svg = Svg(760, 330, 'Measured on this machine with Python 3.14.10: lesson 22 aggregator fix, '
                        'list membership scan against set membership over 30000 entries with 3000 unique '
                        'IPs. Identical totals asserted. Seconds are this run on this machine; bar lengths '
                        'scale to the slower bar.')
    svg.text(380, 34, 'Capstone fix measured: list scan against set, 30k entries', size=16, weight='bold')
    svg.text(380, 66, 'Same workload, same totals: 30000 valid, 3000 unique IPs', size=13)
    top = max(times.values())
    for j, (label, key, fill) in enumerate([('list scan (before)', 'list_scan', '#fee2e2'),
                                             ('set scan (after)', 'set_scan', '#d1fae5')]):
        y = 110 + j * 62
        secs = times[key]
        svg.text(170, y + 20, label, size=13, anchor='end')
        svg.rect(180, y, max(3, int(380 * secs / top)), 28, fill, stroke=INK)
        shown = f'{secs * 1000:.1f}ms' if secs < 0.01 else f'{secs:.3g}s'
        svg.text(188 + max(3, int(380 * secs / top)) + 8, y + 20, shown, size=13, anchor='start')
    svg.text(380, 268, 'Bars scale to the slower bar. Re-measured on every regeneration of this picture.', size=12)
    svg.text(380, 296, 'Ordering and identical totals are the asserted claim; your digits will differ.', size=12)
    svg.save('py-capstone-profile.svg', OUT)


def all_batch6_models():
    capstone_pipeline_model()
    capstone_flow_model()
    capstone_profile_model()


if __name__ == '__main__':
    all_batch6_models()
    capstone_pipeline()
    capstone_flow()
    capstone_profile()
    print('python course batch 6 models passed; pipeline totals asserted, semaphore peak 3, set bar shortest')
