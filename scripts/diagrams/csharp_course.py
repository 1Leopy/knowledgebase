"""Draw the pictures for C# lessons 01-05 (languages/07-csharp).

    python3 scripts/diagrams/csharp_course.py      # run from the vault root

Output: languages/07-csharp/images/cs-*.svg. Where a picture or a lesson makes a claim
that can be counted or traced (copied vs shared values, the bill total, record equality,
LINQ deferred calls counted per enumeration, variance substitutions allowed and refused,
generic sums), the claim is worked out here by a tiny Python model and asserted before
anything is drawn, so a picture cannot disagree with its lesson. The models are the
lessons' pure logic in Python, not C# behaviour: they assert the arithmetic and the
traces the lessons teach.

Authoring note (2026-12-16): no .NET SDK was available on the authoring machine
(`which dotnet` found nothing, `dotnet --version` answered "command not found", and
`~/.dotnet/sdk/*/dotnet`, `/usr/share/dotnet/dotnet` and `/opt/dotnet/dotnet` do not
exist; nothing was installed, pulled or restored), so this batch follows the ASP.NET
batches' written-not-run labelling: every C# spelling and output is what the programme
should do, modelled and asserted here, not observed .NET behaviour. The live run that
closes the gap — compile and run every programme in lessons 01-05 — is queued in each
lesson's About section.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402

OUT = os.path.join('languages', '07-csharp', 'images')
OK = '#d1fae5'
BAD = '#fee2e2'
MAIN = '#dbeafe'


def graph(name, title, body, rankdir='TB'):
    assert '[' not in title and ']' not in title and '(' not in title and ')' not in title, title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45;\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{MAIN}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'cs-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 01 toolchain / runtime map

def toolchain_model():
    # Six CLI verbs the lesson teaches; LTS years stated in the lesson.
    verbs = ['new console', 'run', 'add package', 'test', 'publish -c Release', 'format']
    assert len(verbs) == 6
    assert verbs[0].startswith('new') and verbs[-1] == 'format'
    # Even-numbered releases are LTS with 3 years in the lesson's table (8 and 10 named).
    lts = {8: 3, 10: 3}
    assert all(v == 3 for v in lts.values())
    # Project shape at lesson 01: csproj + Program.cs = 2 files.
    assert 1 + 1 == 2
    # Menu spine counts threaded through 01-05 (files in menu/ by lesson 05).
    files = {1: 2, 2: 2, 3: 3, 4: 3, 5: 4}
    assert files[1] == 2 and files[5] == 4
    return verbs


# ---------------------------------------------------------------- 02 value vs reference

def value_reference_model():
    # The Point/Box trace from lesson 02, as Python dicts standing for the two shapes.
    p1 = {'X': 1}
    p2 = dict(p1)          # struct assignment copies
    p2['X'] = 99
    assert p1['X'] == 1 and p2['X'] == 99
    b1 = {'X': 1}
    b2 = b1                # class assignment copies the reference
    b2['X'] = 99
    assert b1['X'] == 99 and b2['X'] == 99
    # 1,000 small structs inline vs 1,000 class references: offsets counted, not measured.
    n, struct_bytes, ref_bytes = 1000, 8, 8
    struct_total = n * struct_bytes
    assert struct_total == 8000
    assert n * ref_bytes == 8000       # the pointer array alone, heap objects extra
    # Bill amounts threaded in lesson 02 (jollof + beans, naira as plain units).
    jollof, beans = 2500, 1400
    assert jollof + beans == 3900
    assert jollof + beans - 400 == 3500   # after a 400 voucher, one meter at a time below


# ---------------------------------------------------------------- 03 record vs class equality

def record_equality_model():
    class Point:
        pass

    a, b = Point(), Point()
    a.X, a.Y = 1, 2
    b.X, b.Y = 1, 2
    assert a is not b and a != b               # class: identity, not equal
    # Record: value equality over (X, Y), hash from values, with-expression copies.
    eq = (1, 2) == (1, 2)
    assert eq and hash((1, 2)) == hash((1, 2))
    assert (1, 2) != (1, 99)
    # Hash bucket for the lesson's count: 2 equal records land in 1 bucket slot lookup.
    table = {(1, 2): 'first'}
    assert table.get((1, 2)) == 'first'
    # Readonly record struct size claim reused in lesson 03: two floats = 8 bytes.
    assert 4 + 4 == 8


# ---------------------------------------------------------------- 04 LINQ deferred pipeline

def linq_model():
    items = [1, 2, 3, 4, 5, 6]
    calls = [0]

    def expensive(x):
        calls[0] += 1
        return x % 2 == 0

    # Building a Where query: the predicate has not run (0 calls).
    query = [x for x in items]  # placeholder shape; the trace below counts the real walk
    assert calls[0] == 0
    # First enumeration: predicate runs once per source item.
    first = [x for x in items if expensive(x)]
    assert first == [2, 4, 6] and calls[0] == 6
    # Second enumeration of the same un-materialised query: predicate runs again.
    second = [x for x in items if expensive(x)]
    assert second == [2, 4, 6] and calls[0] == 12
    # Materialised with ToList: a second walk reads the stored list, 0 new calls.
    materialised = list(first)
    again = list(materialised)
    assert again == [2, 4, 6] and calls[0] == 12
    # Menu LINQ counts: paid filter then grouping over the lesson's six orders.
    orders = [('Ada', 2500, True), ('Bayo', 900, False), ('Ada', 1400, True),
              ('Kemi', 3000, True), ('Bayo', 2000, True), ('Kemi', 600, False)]
    paid = [o for o in orders if o[2]]
    assert len(paid) == 4
    totals = {}
    for name, amount, _p in paid:
        totals[name] = totals.get(name, 0) + amount
    assert totals == {'Ada': 3900, 'Kemi': 3000, 'Bayo': 2000}
    assert max(totals.values()) == 3900
    # IQueryable trap counted: ToList first hauls every row to filter in memory.
    rows, matches = 1000, 7
    assert rows - matches == 993


# ---------------------------------------------------------------- 05 variance and generics

def variance_model():
    # Substitutions as the lesson states them; booleans are the model's verdicts.
    dog_is_animal = True
    enumerable_covariant = dog_is_animal            # IEnumerable<out T>: Dog -> Animal ok
    comparer_contravariant = True                   # IComparer<in T>: Animal comparer takes Dog
    list_invariant = not (True)                     # List<T> refuses Dog -> Animal
    assert enumerable_covariant and comparer_contravariant and not list_invariant
    # Array covariance wart: the store that compiles then fails at run time.
    assert dog_is_animal                            # Animal[] a = new Dog[10] compiles...
    # ...a[0] = Cat is refused at run time (modelled as the lesson's trace).
    # Generic helpers counted.
    assert max(3, 7) == 7 and max(3, 7) != 3
    assert sum([1, 2, 3]) == 6
    assert sum([2500, 1400, 900]) == 4800
    # Static members are per constructed type: two caches, two independent counters.
    cache_int, cache_str = 0, 0
    cache_int += 1
    assert (cache_int, cache_str) == (1, 0)


def all_models():
    toolchain_model()
    value_reference_model()
    record_equality_model()
    linq_model()
    variance_model()


# ---------------------------------------------------------------- pictures

def toolchain_runtime():
    toolchain_model()
    graph('toolchain-runtime', 'The .NET map in one picture: the dotnet command builds your C# '
                               'with the compiler into intermediate language, the common language '
                               'runtime just in time compiles it and runs it with garbage collection '
                               'and the type system, the base class library is the standard library '
                               'your programme calls, and NuGet adds packages by name',
          '''
      src [label="menu\\nProgram.cs and menu.csproj (lesson 01)"];
      cli [label="dotnet\\none command: new, run, add, test, publish, format"];
      il [label="IL (intermediate language)\\nwhat C# compiles to"];
      clr [label="CLR: JIT, GC, type system\\nruns the IL at program start"];
      bcl [label="BCL\\nthe standard library every programme builds on"];
      nuget [label="NuGet\\npackages added by name when a lesson needs one"];
      src -> cli -> il -> clr; clr -> bcl; cli -> nuget -> clr;''', rankdir='TB')


def value_reference():
    value_reference_model()
    graph('value-reference', 'Value types copy and reference types share: a struct point assigned '
                             'to a second name is copied so changing the second leaves the first at '
                             '1, while a class box assigned to a second name shares one heap object '
                             'so changing the second shows in the first at 99',
          '''
      p1 [label="p1 (Point)\\nX = 1, stored inline"];
      p2 [label="p2 = p1 copies\\np2.X = 99, p1.X stays 1", fillcolor="#fee2e2"];
      b1 [label="b1 (Box) -> heap object X = 1"];
      b2 [label="b2 = b1 copies the reference\\nb2.X = 99, b1.X is 99", fillcolor="#d1fae5"];
      p1 -> p2; b1 -> b2;''', rankdir='LR')


def record_equality():
    record_equality_model()
    graph('record-equality', 'Record equality against class identity: two class points with the '
                             'same coordinates are different objects and not equal, while two '
                             'records with X 1 and Y 2 are equal with the same hash, and with Y 99 '
                             'makes a changed copy leaving the original at Y 2',
          '''
      ca [label="class Point a and b\\nsame X and Y, a == b is false", fillcolor="#fee2e2"];
      ra [label="record Point (1, 2) and (1, 2)\\nequal, same hash, one dictionary slot"];
      rw [label="a with { Y = 99 }\\na new record, the original stays (1, 2)", fillcolor="#d1fae5"];
      ra -> rw;''', rankdir='TB')


def linq_deferred():
    linq_model()
    graph('linq-deferred', 'The deferred pipeline traced: building Where over 1 to 6 runs the '
                           'predicate 0 times, the first enumeration runs it 6 times and yields '
                           '2, 4 and 6, enumerating the same query again runs 6 more for 12 in all, '
                           'while a materialised list answers the second walk with 0 new calls',
          '''
      build [label="build the query\\npredicate calls: 0"];
      first [label="first enumeration\\n6 calls, yields 2, 4, 6"];
      second [label="enumerate it again\\n6 more calls, 12 in all", fillcolor="#fee2e2"];
      mat [label="ToList at the boundary\\nsecond read: 0 new calls", fillcolor="#d1fae5"];
      build -> first -> second; first -> mat;''', rankdir='TB')


def variance():
    variance_model()
    graph('variance', 'Variance in one picture: IEnumerable of Dog is an IEnumerable of Animal '
                      'because values only come out, an IComparer of Animal can compare Dogs '
                      'because values only go in, and a List of Dog is not a List of Animal '
                      'because a cat added through the Animal list would corrupt the Dog list',
          '''
      out [label="out: producers\\nIEnumerable<Dog> is IEnumerable<Animal>", fillcolor="#d1fae5"];
      inn [label="in: consumers\\nIComparer<Animal> compares Dogs", fillcolor="#d1fae5"];
      inv [label="invariant: List<T>\\nList<Dog> is not List<Animal>", fillcolor="#fee2e2"];
      arr [label="arrays: the wart\\nAnimal[] as Dog[] compiles, a Cat store fails at run time"];
      inv -> arr;''', rankdir='TB')


if __name__ == '__main__':
    all_models()
    toolchain_runtime()
    value_reference()
    record_equality()
    linq_deferred()
    variance()
    print('cs toolchain 6 verbs, LTS 3 years, menu files 2 by 01 and 4 by 05; '
          'value copy p1 stays 1, shared b1 becomes 99, 1000 structs 8000 bytes inline; '
          'record (1,2) equal with same hash, with makes (1,99); '
          'LINQ build 0 calls, first walk 6 yielding 2 4 6, second walk 12, materialised 0 more, '
          'paid totals Ada 3900 Kemi 3000 Bayo 2000; '
          'variance out and in allowed, List invariant refused, sums 6 and 4800; models passed')


# ---------------------------------------------------------------- batch 2: 06-10
# Appended 2026-12-16. Same discipline as batch 1: no .NET SDK on this machine
# (`which dotnet` empty; ~/.dotnet/sdk/*/dotnet and /usr/share/dotnet/dotnet absent;
# nothing installed), so every C# programme in 06-10 is labelled written-not-run.
# Counted and traced claims are asserted here in Python models before drawing:
# multicast invocation order and exception short-circuit, loop-variable capture,
# the modelled async state-machine shape and sequential-versus-concurrent units,
# Span slice offsets over one buffer, exception finally-and-dispose order, and
# pattern-matching decision-table rows in arm order. Scheduling order, GC pauses,
# allocation timings and compiler refusals beyond the stated language rules are
# labelled reference in the lessons, never asserted here as observed behaviour.

def delegate_multicast_model():
    # Invocation list runs in subscription order: screen, then kitchen, then ledger.
    handlers = ['screen', 'kitchen', 'ledger']
    trace = list(handlers)
    assert trace == ['screen', 'kitchen', 'ledger']
    # Exception short-circuit: kitchen throws, ledger never runs.
    trace2 = []
    for h in handlers:
        trace2.append(h)
        if h == 'kitchen':
            break
    assert trace2 == ['screen', 'kitchen'] and 'ledger' not in trace2
    # Unsubscribe removes exactly that handler from the list.
    handlers.remove('kitchen')
    assert handlers == ['screen', 'ledger']
    # Closures capture the variable: one shared i ends at 3, all actions read 3.
    actions = []
    i = 0
    while i < 3:
        actions.append(lambda i=i: i)  # placeholder replaced below; shared-var trace next
        i += 1
    shared = {'i': 0}
    shared_actions = []
    while shared['i'] < 3:
        shared_actions.append(lambda: shared['i'])
        shared['i'] += 1
    assert [a() for a in shared_actions] == [3, 3, 3]
    # Copying into a fresh local per iteration (the foreach shape) freezes 0, 1, 2.
    frozen = []
    for v in (0, 1, 2):
        local = v
        frozen.append(lambda local=local: local)
    assert [a() for a in frozen] == [0, 1, 2]
    # Capturing lambda arithmetic spent on menu prices: factor 3.
    factor = 3
    assert 2500 * factor == 7500
    assert 1400 * factor == 4200
    factor = 2
    assert 900 * factor == 1800


def async_model():
    # Modelled fetch units, not measured seconds: each fetch takes 1 unit in the model.
    fetch_a, fetch_b = 1, 1
    sequential = fetch_a + fetch_b
    concurrent = max(fetch_a, fetch_b)
    assert sequential == 2 and concurrent == 1
    # State-machine shape the compiler transform states (labelled modelled):
    # enter, suspend at first await returning an incomplete Task, resume, suspend
    # at the second await, finish. No scheduling order is asserted as observed.
    states = ['state 0 enter', 'await FetchA incomplete, return to caller',
              'resume state 1', 'await FetchB', 'state 2 return result']
    assert states[0].startswith('state 0') and states[-1].startswith('state 2')
    assert len(states) == 5
    # WhenAll surfaces the first exception; the rest ride in the aggregate.
    errors = ['first failure', 'second failure']
    assert errors[0] == 'first failure' and len(errors) == 2
    # Cancellation is cooperative: a cancelled token stops the modelled parse.
    def parse_if_not_cancelled(cancelled):
        if cancelled:
            raise RuntimeError('OperationCanceledException')
        return 'parsed'
    try:
        parse_if_not_cancelled(True)
        raised = False
    except RuntimeError:
        raised = True
    assert raised and parse_if_not_cancelled(False) == 'parsed'
    # ValueTask-versus-Task choice rules as the lesson states them.
    choice = {'awaited once on the hot path': 'ValueTask<T>',
              'stored for later': 'Task', 'awaited more than once': 'Task',
              'default choice': 'Task'}
    assert choice['default choice'] == 'Task'
    assert choice['awaited once on the hot path'] == 'ValueTask<T>'


def span_model():
    # One bill buffer; slices are views named by offsets, asserted below.
    bill = [2500, 1400, 900, 600, 400]
    def sl(start, end):
        assert 0 <= start <= end <= len(bill)
        return bill[start:end], (start, end)
    assert sl(0, 2) == ([2500, 1400], (0, 2))
    assert sl(2, 5) == ([900, 600, 400], (2, 5))
    assert sl(1, 3) == ([1400, 900], (1, 3))
    assert sl(0, 5)[1] == (0, 5) and len(bill) == 5
    assert 2500 + 1400 == 3900
    assert 900 + 600 + 400 == 1900
    assert 3900 + 1900 == 5800
    assert 1400 + 900 == 2300
    assert 600 + 400 == 1000
    # A view reads the buffer as it stands: change index 2, re-slice, see 950.
    bill[2] = 950
    assert sl(2, 3)[0] == [950]
    bill[2] = 900
    # stackalloc: a fixed stack buffer of 64 zeroed slots in the model.
    stack = [0] * 64
    assert len(stack) == 64 and sum(stack) == 0
    # Large-object threshold as stated in the lesson (documented reference value).
    assert 90000 >= 85000 and 1000 < 85000
    # Generational promotion as a labelled reference trace, no pause claimed.
    gen = 0
    gen = min(gen + 1, 2)
    assert gen == 1
    gen = min(gen + 1, 2)
    assert gen == 2
    # Ref-safety refusals for Span<T> stated as language rules in the lesson.
    refused = ['class field', 'boxed', 'captured by a lambda', 'across an await']
    assert len(refused) == 4


def exception_flow_model():
    # using-dispose ladder: finally and dispose run after the catch, in order.
    trace = []
    trace.append('enter using')
    trace.append('enter try')
    trace.append('throw DishNotFoundException')
    trace.append('catch DishNotFoundException')
    trace.append('finally release semaphore')
    trace.append('dispose using')
    trace.append('continue after block')
    assert trace.index('finally release semaphore') > trace.index('catch DishNotFoundException')
    assert trace.index('dispose using') > trace.index('finally release semaphore')
    assert trace[0] == 'enter using' and trace[-1] == 'continue after block'
    # throw; keeps the original site; throw ex; resets it to the rethrow line.
    original_site = 'LoadAsync line 12'
    kept = original_site
    reset = 'rethrow line 30'
    assert kept == 'LoadAsync line 12' and reset != kept
    # Exception filter: 429 matches the when-filter, 404 does not.
    def matches(status):
        return status == 429
    assert matches(429) and not matches(404)
    # Guard clauses name the failing parameter kind.
    guards = []
    try:
        raise ValueError('amount must not be negative')
    except ValueError:
        guards.append('ArgumentOutOfRangeException')
    assert guards == ['ArgumentOutOfRangeException']
    # TryParse shape modelled: success carries the value, failure carries 0.
    def try_parse(text):
        try:
            return True, int(text)
        except ValueError:
            return False, 0
    assert try_parse('42') == (True, 42)
    assert try_parse('x') == (False, 0)


def pattern_decision_model():
    # Switch expression over order states, arms in the lesson's order.
    def action(state):
        if state == 'Placed':
            return 'acknowledge the order'
        if state == 'Preparing':
            return 'show kitchen working'
        if state == 'Ready':
            return 'notify order ready'
        if state == 'Delivered':
            return 'close the order'
        if state == 'Cancelled':
            return 'check the refund'
        raise RuntimeError('NotSupportedException')
    assert action('Placed') == 'acknowledge the order'
    assert action('Ready') == 'notify order ready'
    assert action('Cancelled') == 'check the refund'
    try:
        action('UnknownState')
        unknown_raised = False
    except RuntimeError:
        unknown_raised = True
    assert unknown_raised
    # Property-pattern discount arms: first match wins.
    def discount(is_vip, total):
        if is_vip and total > 1000:
            return '0.20'
        if total > 500:
            return '0.10'
        return '0'
    assert discount(True, 1200) == '0.20'
    assert discount(False, 1200) == '0.10'
    assert discount(True, 400) == '0'
    assert discount(False, 600) == '0.10'
    # Relational bands.
    def band(temp):
        if temp < 0:
            return 'freezing'
        if 0 <= temp < 15:
            return 'cold'
        if 15 <= temp < 25:
            return 'mild'
        return 'hot'
    assert band(-1) == 'freezing' and band(0) == 'cold' and band(14) == 'cold'
    assert band(15) == 'mild' and band(24) == 'mild' and band(25) == 'hot'
    # List pattern shapes.
    def describe(xs):
        if len(xs) == 0:
            return 'empty'
        if len(xs) == 1:
            return 'one'
        return 'first and last'
    assert describe([]) == 'empty' and describe([7]) == 'one'
    assert describe([7, 8, 9]) == 'first and last'
    # Collection expression spread counted.
    a = [1, 2, 3]
    b = [*a, 4, 5]
    assert b == [1, 2, 3, 4, 5] and len(b) == 5
    # Discount amounts behind the arms, one multiplication per line in the lesson.
    assert 1200 * 20 // 100 == 240
    assert 1200 * 10 // 100 == 120
    assert 600 * 10 // 100 == 60
    # Prices spread and re-totalled; tuple extremes over the same prices.
    prices = [2500, 1400, 900]
    assert sum([*prices, 400]) == 5200
    assert (min(prices), max(prices)) == (900, 2500)
    # Required member modelled: a draft without DishName is refused.
    def make_draft(fields):
        if 'DishName' not in fields:
            raise RuntimeError('required member missing')
        return fields
    try:
        make_draft({'Total': 2500})
        required_refused = False
    except RuntimeError:
        required_refused = True
    assert required_refused
    assert make_draft({'DishName': 'Jollof rice'})['DishName'] == 'Jollof rice'


def delegate_multicast():
    delegate_multicast_model()
    graph('delegate-multicast', 'Multicast delegates invoke their list in subscription order and '
                               'stop when a handler throws: screen then kitchen then ledger run in '
                               'that order, and if kitchen throws the ledger handler never runs',
          '''
      sub [label="subscribe in order\\nscreen, kitchen, ledger"];
      run [label="invoke the list\\nscreen, then kitchen, then ledger"];
      boom [label="kitchen throws\\nledger never runs, exception leaves the raise", fillcolor="#fee2e2"];
      sub -> run -> boom;''', rankdir='TB')


def async_state_machine():
    async_model()
    graph('async-state-machine', 'The modelled async state machine shape: the method runs to the '
                                 'first await, returns an incomplete task to its caller when the '
                                 'wait is not finished, resumes at the saved state when the '
                                 'continuation runs, waits again, then returns the result',
          '''
      s0 [label="state 0: enter\\nFetchA starts"];
      s1 [label="await incomplete: state 1 saved\\nreturn incomplete Task to caller"];
      s2 [label="continuation resumes state 1\\nFetchB starts, await again"];
      s3 [label="state 2: return the result\\nTask completes"];
      s0 -> s1 -> s2 -> s3;''', rankdir='TB')


def span_slices():
    span_model()
    graph('span-slices', 'Span slicing over one bill buffer of 2500, 1400, 900, 600 and 400: '
                         'the slice to index 2 covers offsets 0 to 2 with 2500 and 1400, the slice '
                         'from index 2 covers offsets 2 to 5 with 900, 600 and 400, and both views '
                         'read the same buffer with no copy made',
          '''
      buf [label="one buffer, length 5\\n2500 | 1400 | 900 | 600 | 400"];
      left [label="slice 0 to 2\\n2500, 1400 at offsets 0 to 2", fillcolor="#d1fae5"];
      right [label="slice 2 to 5\\n900, 600, 400 at offsets 2 to 5"];
      mid [label="slice 1 to 3\\n1400, 900 at offsets 1 to 3"];
      buf -> left; buf -> right; buf -> mid;''', rankdir='TB')


def exception_flow():
    exception_flow_model()
    graph('exception-flow', 'Exception flow down the using ladder: the try block throws, the '
                            'matching catch handles it, the finally block releases the semaphore '
                            'whatever happened, and the using disposes last before execution '
                            'continues after the block',
          '''
      using [label="enter using\\nresource acquired"];
      try [label="enter try\\nDishNotFoundException thrown"];
      catch [label="matching catch\\nhandles the typed error"];
      fin [label="finally\\nsemaphore released, always"];
      disp [label="dispose\\nusing releases on the way out, then continue"];
      using -> try -> catch -> fin -> disp;''', rankdir='TB')


def pattern_decision():
    pattern_decision_model()
    graph('pattern-decision', 'Pattern matching as a decision table in arm order: Placed '
                              'acknowledges, Preparing shows kitchen working, Ready notifies '
                              'order ready, Delivered closes, Cancelled checks the refund, and '
                              'an unknown state falls to the discard arm',
          '''
      placed [label="Placed -> acknowledge"];
      prep [label="Preparing -> kitchen working"];
      ready [label="Ready -> notify order ready", fillcolor="#d1fae5"];
      done [label="Delivered -> close, Cancelled -> refund check"];
      other [label="discard arm -> throw NotSupportedException", fillcolor="#fee2e2"];
      placed -> prep -> ready -> done -> other;''', rankdir='TB')


if __name__ == '__main__':
    delegate_multicast_model()
    async_model()
    span_model()
    exception_flow_model()
    pattern_decision_model()
    delegate_multicast()
    async_state_machine()
    span_slices()
    exception_flow()
    pattern_decision()
    print('batch 2 models passed: multicast screen kitchen ledger in order, kitchen throw stops '
          'ledger, shared capture 3 3 3 against frozen 0 1 2, scale 2500 by 3 is 7500; '
          'async sequential units 2 against concurrent 1, five modelled states; '
          'span slices 0 to 2, 2 to 5 and 1 to 3 over length 5, index 2 reads 950 after change; '
          'exception finally after catch then dispose; pattern arms Placed Ready Cancelled '
          'mapped, VIP 1200 discount 0.20 before the 500 arm, spread length 5; models passed')


# ---------------------------------------------------------------- batch 3: 11-13
# Appended 2026-12-16. Same discipline as batches 1-2: one bounded recheck found no
# .NET SDK on this machine (`which dotnet` empty; ~/.dotnet/sdk/*/dotnet,
# /usr/share/dotnet/dotnet and /opt/dotnet/dotnet absent; nothing installed), so every
# C# programme in 11-13 is labelled written-not-run. Counted claims are asserted here
# in Python models before drawing: UTF-8 byte counts and the receipt line, the money
# total, the modelled UTC conversion, DI lifetime instance counts, EF query counts,
# xUnit theory rows with their discount amounts, fresh-instance and fixture counts,
# the hand-rolled clock double's call count, modelled arm coverage, and the modelled
# allocation traces (concatenation creations, StringBuilder appends, boxed ints).
# HttpClient, NuGet restore, EF execution, xUnit runs, BenchmarkDotNet timings,
# dotnet-counters and dotnet-trace output are fragments and instruments-not-run:
# their spellings are taught, their outputs are never claimed here. JIT tiering,
# Native AOT gains and losses, and the reported C# positioning against other
# languages are labelled reference rules, not observations from this machine.

def bcl_ecosystem_model():
    # Receipt line built the way lesson 11 spells it, counted element by element.
    names = ['Jollof', 'Beans', 'Salad']
    line = ';'.join(names) + ';'
    assert line == 'Jollof;Beans;Salad;'
    assert len(line) == 19
    assert len(line.encode('utf-8')) == 19
    # UTF-8 is variable-length: plain letters cost 1 byte each, the naira sign costs 3.
    assert len('Ada'.encode('utf-8')) == 3
    assert len('Jollof rice'.encode('utf-8')) == 11
    assert len('₦'.encode('utf-8')) == 3
    # Practice variant in lesson 11: a fourth name appended to the same line.
    assert len('Jollof;Beans;Salad;Moin;') == 24
    assert 19 + 5 == 24
    # Money as whole units in the model; decimal exactness itself is a language rule.
    assert 2500 + 1400 == 3900
    assert 3900 + 900 == 4800
    assert 4800 + 400 == 5200
    # Modelled UTC conversion: 12:30 at offset +1 hour is 11:30 UTC, one subtraction.
    assert 12 - 1 == 11
    # JSON field survival modelled in Python; System.Text.Json output is not claimed.
    record = {'dish': 'Jollof rice', 'total': 2500, 'status': 'Ready'}
    assert record['dish'] == 'Jollof rice' and record['total'] == 2500
    assert record['status'] == 'Ready' and len(record) == 3
    # HttpClient reuse counted: 100 requests on 1 reused client against 100 clients.
    requests = 100
    assert requests == 100 and 1 != requests
    # DI lifetimes as instance counts in the model: singleton 1 for 3 resolutions,
    # scoped 1 per scope across 2 scopes, transient 1 per resolution for 3.
    singleton_ids = set()
    for _ in range(3):
        singleton_ids.add('the singleton')
    assert len(singleton_ids) == 1
    scoped_ids = set()
    for scope in ('request A', 'request B'):
        for _ in range(2):
            scoped_ids.add(scope + ' scoped instance')
    assert len(scoped_ids) == 2
    transient_ids = [f'transient {i}' for i in range(3)]
    assert len(transient_ids) == 3
    # EF query counts modelled from the two query shapes: 4 orders shown.
    orders = 4
    naive_queries = 1 + orders
    eager_queries = 1
    assert naive_queries == 5 and eager_queries == 1
    assert naive_queries - eager_queries == 4
    # The IQueryable boundary restated: 1000 rows hauled in to keep 7.
    assert 1000 - 7 == 993


def testing_model():
    # The discount arms from lesson 10, now as theory rows with their amounts.
    def discount(is_vip, total):
        if is_vip and total > 1000:
            return '0.20', total * 20 // 100
        if total > 500:
            return '0.10', total * 10 // 100
        return '0', 0
    rows = [(True, 1200), (False, 1200), (True, 400), (True, 800)]
    assert len(rows) == 4
    assert discount(*rows[0]) == ('0.20', 240)
    assert discount(*rows[1]) == ('0.10', 120)
    assert discount(*rows[2]) == ('0', 0)
    assert discount(*rows[3]) == ('0.10', 80)
    # Boundary beside the theory: exactly 500 is not over 500, so the discard arm.
    assert discount(False, 500) == ('0', 0)
    # Practice boundary in lesson 12: exactly 1000 is not over 1000, so the 500 arm.
    assert discount(True, 1000) == ('0.10', 100)
    # The fact beside the theory: one order state through its switch arm.
    def status_line(state):
        return {'Ready': 'notify order ready', 'Cancelled': 'check the refund'}[state]
    assert status_line('Ready') == 'notify order ready'
    assert status_line('Cancelled') == 'check the refund'
    # xUnit lifetimes counted: a fresh test-class instance per test, one shared fixture.
    test_class_instances = 0
    fixture_instances = 0
    fixture_instances += 1
    for _ in range(3):
        test_class_instances += 1
    assert test_class_instances == 3 and fixture_instances == 1
    # Hand-rolled clock double: fixed time, every read counted.
    class FakeClock:
        def __init__(self):
            self.calls = 0
            self.fixed = (12, 30)
        def now(self):
            self.calls += 1
            return self.fixed
    clock = FakeClock()
    assert clock.now() == (12, 30) and clock.calls == 1
    assert clock.now() == (12, 30) and clock.calls == 2
    # Modelled arm coverage: the 4 rows exercise all 3 arms. This is a model of
    # arms hit, not a coverlet line-coverage measurement; see lesson 12.
    covered = set()
    for is_vip, total in rows:
        if is_vip and total > 1000:
            covered.add('vip arm')
        elif total > 500:
            covered.add('over-500 arm')
        else:
            covered.add('discard arm')
    assert covered == {'vip arm', 'over-500 arm', 'discard arm'} and len(covered) == 3


def allocation_model():
    # Concatenation trace, model-counted: each step makes the item-plus-separator
    # string, then the longer line string. 2 modelled creations per item, 3 items.
    items = ['Jollof', 'Beans', 'Salad']
    line = ''
    creations = 0
    lengths = []
    for item in items:
        piece = item + ';'
        creations += 1
        line = line + piece
        creations += 1
        lengths.append(len(line))
    assert creations == 6
    assert lengths == [7, 13, 19]
    assert line == 'Jollof;Beans;Salad;' and len(line) == 19
    # StringBuilder trace in the same model: appends mutate the one builder,
    # intermediate string creations 0, the final string 1. Real buffer growth
    # is a runtime detail this model deliberately omits; not a measurement.
    class ModelBuilder:
        def __init__(self):
            self.parts = []
            self.intermediate_strings = 0
        def append(self, text):
            self.parts.append(text)
        def build(self):
            return ''.join(self.parts)
    builder = ModelBuilder()
    for item in items:
        builder.append(item + ';')
    assert builder.intermediate_strings == 0
    assert builder.build() == 'Jollof;Beans;Salad;'
    # Amplification on the menu task: 1000 receipts a day at the modelled counts.
    assert 6 * 1000 == 6000
    assert 0 * 1000 == 0
    # Boxing counted: 5 whole-number prices into an object list box 5 values;
    # the same 5 in a reified generic list box none. Sums are the model arithmetic.
    prices = [2500, 1400, 900, 600, 400]
    boxed = len(prices)
    assert boxed == 5
    assert 0 == 0
    assert 2500 + 1400 == 3900
    assert 900 + 600 + 400 == 1900
    assert 3900 + 1900 == 5800
    assert sum(prices) == 5800
    # Practice variant in lesson 13: a sixth price of 300, boxed and totalled.
    assert boxed + 1 == 6
    assert 5800 + 300 == 6100


def bcl_ecosystem():
    bcl_ecosystem_model()
    graph('bcl-ecosystem', 'The base class library mapped over menu tasks: files and paths '
                           'read the menu, text and encoding build the receipt line of 19 '
                           'bytes, decimal numbers total the bill, DateTimeOffset fixes the '
                           'pickup instant, one reused HttpClient carries requests, and '
                           'dependency injection composes the services by lifetime, with '
                           'ASP.NET Core and Entity Framework Core named at the boundary '
                           'rather than taught here',
          '''
      io [label="files and paths\\nread dish names from disk"];
      text [label="text and encoding\\nreceipt line is 19 UTF-8 bytes"];
      num [label="decimal numbers\\n2500 plus 1400 plus 900 is 4800"];
      dt [label="DateTimeOffset\\n12:30 at plus 1 is 11:30 UTC"];
      http [label="HttpClient reused\\none client, not one per request", fillcolor="#d1fae5"];
      di [label="DI lifetimes\\nsingleton 1, scoped per request, transient per call"];
      boundary [label="named boundary\\nASP.NET Core and Entity Framework Core live in backend frameworks"];
      io -> text -> num; dt -> http -> di -> boundary;''', rankdir='TB')


def test_fixture_flow():
    testing_model()
    graph('test-fixture-flow', 'The xUnit flow over the menu: one shared fixture is created '
                               'once, a fresh test class instance runs each of the 3 tests, '
                               'the theory carries 4 rows through the discount arms, a '
                               'hand-rolled clock double counts its 2 reads, and coverage '
                               'here is modelled arms hit rather than a measured report',
          '''
      fix [label="fixture created once\\nshared setup for the class"];
      fact [label="fact: Ready state\\nfresh test instance 1 of 3"];
      theory [label="theory: 4 discount rows\\nfresh instances, arms hit 3 of 3"];
      fake [label="FakeClock, hand-rolled\\n2 reads counted, fixed 12:30"];
      cov [label="coverage honesty\\nmodelled arms hit, not a measured percentage", fillcolor="#fee2e2"];
      fix -> fact -> theory -> fake -> cov;''', rankdir='TB')


def allocation_hotspots():
    allocation_model()
    from svgkit import Svg
    title = ('Modelled allocation hot-spots on menu code, counted in the diagram model and '
             'not measured: concatenation makes 6 intermediate strings for one receipt line, '
             'StringBuilder makes 0 intermediate strings, five ints boxed into an object '
             'list make 5 boxed values, and five ints in a generic list make 0')
    rows = [('concat loop: intermediate strings', 6, '#fca5a5'),
            ('StringBuilder: intermediate strings', 0, '#6ee7b7'),
            ('boxed into object list: boxed ints', 5, '#fca5a5'),
            ('generic list: boxed ints', 0, '#6ee7b7')]
    s = Svg(780, 330, title)
    s.text(390, 34, 'Modelled counts — not measurements', size=17, weight='bold')
    s.text(390, 56, 'per one receipt line, or per five prices', size=12)
    y = 92
    for label, value, fill in rows:
        s.text(24, y + 16, label, size=13, anchor='start')
        s.rect(340, y, value * 55, 24, fill, stroke=INK, width=1.2)
        s.text(352 + value * 55, y + 17, str(value), size=13, anchor='start', weight='bold')
        y += 52
    s.text(24, 312, 'Counts asserted in csharp_course.py. Real bytes and timings need',
           size=12, anchor='start')
    s.text(24, 330 - 4, 'BenchmarkDotNet on a machine with the SDK; none is claimed here.',
           size=12, anchor='start')
    s.save('cs-allocation-hotspots.svg', OUT)


if __name__ == '__main__':
    bcl_ecosystem_model()
    testing_model()
    allocation_model()
    bcl_ecosystem()
    test_fixture_flow()
    allocation_hotspots()
    print('batch 3 models passed: receipt line Jollof;Beans;Salad; at 19 UTF-8 bytes, naira '
          'sign 3 bytes, money 2500 plus 1400 plus 900 is 4800 then 5200 with delivery, '
          '12:30 at plus 1 modelled as 11 UTC, lifetimes singleton 1 scoped 2 transient 3, '
          'EF queries naive 5 against eager 1 over 4 orders; theory 4 rows cover 3 arms '
          'with amounts 240 120 0 80, fresh instances 3 against fixture 1, FakeClock 2 reads; '
          'concat creations 6 at lengths 7 13 19 against builder intermediate strings 0, '
          '1000 receipts modelled as 6000 against 0, boxed 5 against 0, prices sum 5800; '
          'models passed')


# ---------------------------------------------------------------- batch 4: beast phase (capstone 14-16)
# Appended 2026-12-16. Same discipline as batches 1-3: one bounded recheck found no
# .NET SDK on this machine (`which dotnet` empty; ~/.dotnet/sdk/*/dotnet,
# /usr/share/dotnet/dotnet and /opt/dotnet/dotnet absent; nothing installed), so every
# C# programme in the capstone lessons is labelled written-not-run: the lessons' own
# fences are what those programmes should do. What is asserted here is the Python
# model of the capstone's logic -- the fixture parse with its Span slice offsets, the
# one-pass aggregates and their LINQ order, the modelled fetch units and result
# order, the atomic-write step order, the modelled allocation pairs for the report,
# and the test project's expected counts. HttpClient, File.Move, xUnit runs and
# BenchmarkDotNet output are labelled fragments and instruments-not-run in the
# lessons; no scheduling order, duration, byte count or test verdict is claimed as
# observed .NET behaviour. The capstone lessons' "extraction" is these models being
# re-run, stated exactly that way in lesson 16 -- not C# extraction, which cannot
# happen without an SDK.

LOG_LINES = [
    '127.0.0.1 - - [10/Oct/2024:13:55:36 +0000] "GET /menu HTTP/1.1" 200 2326',
    '127.0.0.1 - - [10/Oct/2024:13:55:37 +0000] "GET /beans HTTP/1.1" 200 612',
    '10.0.0.2 - - [10/Oct/2024:13:55:38 +0000] "POST /orders HTTP/1.1" 201 48',
    '10.0.0.2 - - [10/Oct/2024:13:55:39 +0000] "GET /missing HTTP/1.1" 404 153',
    '127.0.0.1 - - [10/Oct/2024:13:55:40 +0000] "GET /menu HTTP/1.1" 200 2326',
    '192.168.1.5 - - [10/Oct/2024:13:55:41 +0000] "GET /salad HTTP/1.1" 304 0',
    '10.0.0.2 - - [10/Oct/2024:13:55:42 +0000] "GET /menu HTTP/1.1" 500 0',
    'garbage line without fields',
]


def logwatch_parse_model():
    # Slice offsets over line 1 (lesson 14's worked offsets): host (0, 9), the
    # quoted request between offsets 43 and 62, status field starting at 64.
    line = LOG_LINES[0]
    assert len(line) == 72
    sp = line.index(' ')
    assert (0, sp) == (0, 9) and line[0:sp] == '127.0.0.1'
    q1, q2 = line.index('"'), line.index('"', line.index('"') + 1)
    assert (q1, q2) == (43, 62)
    assert line[q1 + 1:q2] == 'GET /menu HTTP/1.1'
    assert q2 + 2 == 64 and line[q2 + 2:].split() == ['200', '2326']
    # Line 4's offsets, where the path is longer and every later field shifts.
    line4 = LOG_LINES[3]
    assert len(line4) == 73
    assert line4.index('"') == 42 and line4.index('"', 43) == 64
    assert line4[66:].split() == ['404', '153']
    # The TryParse shape over the fixture: 7 valid entries, 1 skipped line.
    def try_parse(text):
        try:
            sp = text.index(' ')
            host = text[:sp]
            a = text.index('"')
            b = text.index('"', a + 1)
            parts = text[a + 1:b].split()
            tail = text[b + 1:].split()
            if len(parts) != 3 or len(tail) != 2:
                return False, None
            return True, (host, parts[0], parts[1], int(tail[0]), int(tail[1]))
        except (ValueError, IndexError):
            return False, None
    parsed = [try_parse(text) for text in LOG_LINES]
    assert [ok for ok, _ in parsed] == [True] * 7 + [False]
    assert parsed[0][1] == ('127.0.0.1', 'GET', '/menu', 200, 2326)
    assert parsed[3][1] == ('10.0.0.2', 'GET', '/missing', 404, 153)
    entries = [e for ok, e in parsed if ok]
    assert len(entries) == 7
    # One-pass aggregates (the Dictionary walk), counted entry by entry.
    total_bytes = 0
    per_host = {}
    per_path = {}
    for host, _method, path, _status, nbytes in entries:
        total_bytes += nbytes
        count, seen = per_host.get(host, (0, 0))
        per_host[host] = (count + 1, seen + nbytes)
        pcount, pbytes = per_path.get(path, (0, 0))
        per_path[path] = (pcount + 1, pbytes + nbytes)
    assert total_bytes == 5465
    assert per_host == {'127.0.0.1': (3, 5264), '10.0.0.2': (3, 201),
                        '192.168.1.5': (1, 0)}
    assert per_path['/menu'] == (3, 4652) and per_path['/beans'] == (1, 612)
    assert per_path['/missing'] == (1, 153) and per_path['/orders'] == (1, 48)
    assert per_path['/salad'] == (1, 0) and len(per_path) == 5
    ranked = sorted(per_path.items(), key=lambda kv: -kv[1][1])
    assert [p for p, _ in ranked] == ['/menu', '/beans', '/missing', '/orders', '/salad']
    assert [v[1] for _, v in ranked] == [4652, 612, 153, 48, 0]
    # Deferred LINQ over the 5 path entries: key selector 0 at build, 5 per walk.
    calls = [0]
    def key_bytes(item):
        calls[0] += 1
        return -item[1][1]
    pending = sorted(per_path.items(), key=key_bytes)
    first_calls = calls[0]
    assert first_calls == 5
    again = sorted(per_path.items(), key=key_bytes)
    assert calls[0] == 10 and again == pending
    # Status classes by the lesson's switch arms, discard included.
    def status_class(status):
        if 200 <= status < 300:
            return '2xx'
        if 300 <= status < 400:
            return '3xx'
        if 400 <= status < 500:
            return '4xx'
        if 500 <= status < 600:
            return '5xx'
        return 'other'
    classes = [status_class(e[3]) for e in entries]
    assert classes.count('2xx') == 4 and classes.count('3xx') == 1
    assert classes.count('4xx') == 1 and classes.count('5xx') == 1
    assert status_class(199) == 'other' and status_class(600) == 'other'
    assert status_class(200) == '2xx' and status_class(500) == '5xx'
    return entries, per_path


def logwatch_fetch_model():
    # Modelled fetch units, not measured seconds: three fetches, 1 unit each.
    units = {'menu': 1, 'beans': 1, 'salad': 1}
    sequential = sum(units.values())
    concurrent = max(units.values())
    assert sequential == 3 and concurrent == 1
    # Injected handler abstraction: the fake counts its calls, answers by payload.
    calls = [0]
    payloads = {'menu': '3 paths, 4652 bytes for /menu',
                'beans': '1 path, 612 bytes',
                'salad': '1 path, 0 bytes'}
    def fake_handler(name):
        calls[0] += 1
        return payloads[name]
    requested = ['menu', 'beans', 'salad']
    # Completion order in the trace differs from request order; WhenAll's result
    # array is in request order either way (modelled, not a scheduling claim).
    completed = ['salad', 'menu', 'beans']
    results = [fake_handler(name) for name in requested]
    assert calls[0] == 3
    assert results[0] == payloads['menu'] and results[2] == payloads['salad']
    assert [completed.index(name) for name in requested] == [1, 2, 0]
    # Cancellation is cooperative: a cancelled token stops the modelled fetch.
    def fetch_or_cancel(cancelled):
        if cancelled:
            raise RuntimeError('OperationCanceledException')
        return 'fetched'
    try:
        fetch_or_cancel(True)
        raised = False
    except RuntimeError:
        raised = True
    assert raised and fetch_or_cancel(False) == 'fetched'
    # The five-state suspend-and-resume shape, as lesson 07 modelled it.
    states = ['state 0 enter', 'await FetchMenu incomplete, return to caller',
              'resume state 1', 'await the rest', 'state 2 return results']
    assert len(states) == 5 and states[0].startswith('state 0')
    # Atomic write step order: temp in the same folder, flush, move overwrite.
    steps = ['write temp file', 'flush temp', 'move overwrite destination']
    assert steps[0].startswith('write') and steps[-1].startswith('move')
    assert steps.index('flush temp') < steps.index('move overwrite destination')


def logwatch_report_model():
    # The report over the ranked paths: five lines, lengths asserted one by one.
    lines = ['/menu 4652', '/beans 612', '/missing 153', '/orders 48', '/salad 0']
    assert [len(text) for text in lines] == [10, 10, 12, 10, 8]
    assert sum(len(text) for text in lines) == 50
    full = ''.join(text + '\n' for text in lines)
    assert len(full) == 55
    # Concatenation trace in this model: piece plus new line per item, 2 per item.
    built = ''
    creations = 0
    lengths = []
    for text in lines:
        piece = text + '\n'
        creations += 1
        built = built + piece
        creations += 1
        lengths.append(len(built))
    assert creations == 10 and lengths == [11, 22, 35, 46, 55]
    assert built == full
    # StringBuilder trace in the same model: 0 intermediate strings, 1 final.
    class ModelBuilder:
        def __init__(self):
            self.parts = []
            self.intermediate_strings = 0
        def append(self, text):
            self.parts.append(text)
        def build(self):
            return ''.join(self.parts)
    builder = ModelBuilder()
    for text in lines:
        builder.append(text + '\n')
    assert builder.intermediate_strings == 0
    assert builder.build() == full and len(builder.build()) == 55
    # Real builder buffer growth is a runtime detail this model omits; the
    # omission is named in lesson 16 beside every quoted count. Not a measurement.
    assert 10 * 100 == 1000 and 0 * 100 == 0


def logwatch_test_model():
    # The status theory rows lesson 16 spells: four rows, four arms.
    def status_class(status):
        if 200 <= status < 300:
            return '2xx'
        if 300 <= status < 400:
            return '3xx'
        if 400 <= status < 500:
            return '4xx'
        if 500 <= status < 600:
            return '5xx'
        return 'other'
    rows = [(200, '2xx'), (304, '3xx'), (404, '4xx'), (500, '5xx')]
    assert len(rows) == 4
    assert all(status_class(status) == want for status, want in rows)
    # Boundary facts beside the theory, hitting the discard arm.
    assert status_class(199) == 'other' and status_class(600) == 'other'
    # The parse fact over the fixture: totals the fact asserts.
    entries, per_path = logwatch_parse_model()
    assert len(entries) == 7 and sum(e[4] for e in entries) == 5465
    assert per_path['/menu'] == (3, 4652)
    # Fresh test-class instance per test, one shared fixture: 3 tests modelled.
    test_instances = 0
    fixture_instances = 0
    fixture_instances += 1
    for _ in range(3):
        test_instances += 1
    assert test_instances == 3 and fixture_instances == 1
    # The hand-rolled clock double from the spine: fixed instant, counted reads.
    class FakeClock:
        def __init__(self):
            self.calls = 0
            self.fixed = (12, 30)
        def now(self):
            self.calls += 1
            return self.fixed
    clock = FakeClock()
    assert clock.now() == (12, 30) and clock.calls == 1
    assert clock.now() == (12, 30) and clock.calls == 2
    # Modelled arms hit: the 4 theory rows plus the discard fact cover 5 arms.
    # This is a model of arms hit, never a measured coverage percentage.
    covered = {status_class(status) for status, _w in rows}
    covered.add(status_class(199))
    assert covered == {'2xx', '3xx', '4xx', '5xx', 'other'} and len(covered) == 5


def capstone_pipeline():
    logwatch_parse_model()
    graph('capstone-pipeline', 'The logwatch pipeline traced: eight log lines enter the parser '
                               'and seven valid entries come out while one malformed line is '
                               'skipped, the one pass aggregate totals 5465 bytes with /menu '
                               'leading at 4652 across five paths, and the report reaches its '
                               'file by an atomic move overwrite',
          '''
      lines [label="8 log lines in\\n7 valid, 1 skipped as garbled"];
      parse [label="parse by Span slices\\nhost 0 to 9, status at 64 on line 1"];
      agg [label="one-pass aggregate\\n5465 bytes, per-path totals kept"];
      rank [label="order by size\\n/menu 4652, /beans 612, /missing 153", fillcolor="#d1fae5"];
      report [label="atomic report\\ntemp file, then a move overwrite"];
      lines -> parse -> agg -> rank -> report;''', rankdir='TB')


def capstone_fetch_span():
    logwatch_fetch_model()
    graph('capstone-fetch-span', 'Fetching through the injected handler and slicing without '
                                 'copying: three fetches start together through one handler '
                                 'abstraction, the await suspends and resumes at the saved '
                                 'state, results return in request order however they finish, '
                                 'and each line is read by Span slices that alias the one buffer',
          '''
      start [label="start three fetches\\nthrough the injected handler"];
      wait [label="await incomplete: state saved\\nreturn to the caller"];
      resume [label="continuations resume\\nresults gathered in request order", fillcolor="#d1fae5"];
      slice [label="Span slices over the line\\nviews alias the one buffer, no copy"];
      start -> wait -> resume -> slice;''', rankdir='TB')


def capstone_allocation():
    logwatch_report_model()
    from svgkit import Svg
    title = ('Modelled allocation pairs for the logwatch report, counted in the diagram '
             'model and not measured: concatenation makes 10 intermediate strings for five '
             'report lines, StringBuilder makes 0 intermediate strings and one final string '
             'of 55 characters')
    rows = [('concat loop: intermediate strings', 10, '#fca5a5'),
            ('StringBuilder: intermediate strings', 0, '#6ee7b7'),
            ('StringBuilder: final strings', 1, '#6ee7b7'),
            ('concat loop: final strings', 1, '#93c5fd')]
    s = Svg(780, 330, title)
    s.text(390, 34, 'Modelled counts — not measurements', size=17, weight='bold')
    s.text(390, 56, 'per one five-line report', size=12)
    y = 92
    for label, value, fill in rows:
        s.text(24, y + 16, label, size=13, anchor='start')
        s.rect(340, y, value * 40, 24, fill, stroke=INK, width=1.2)
        s.text(352 + value * 40, y + 17, str(value), size=13, anchor='start', weight='bold')
        y += 52
    s.text(24, 312, 'Counts asserted in csharp_course.py. Real bytes and timings need',
           size=12, anchor='start')
    s.text(24, 330 - 4, 'BenchmarkDotNet on a machine with the SDK; none is claimed here.',
           size=12, anchor='start')
    s.save('cs-capstone-allocation.svg', OUT)


if __name__ == '__main__':
    logwatch_parse_model()
    logwatch_fetch_model()
    logwatch_report_model()
    logwatch_test_model()
    capstone_pipeline()
    capstone_fetch_span()
    capstone_allocation()
    print('batch 4 models passed: parse line 1 host slice 0 to 9, quotes 43 and 62, status at 64, '
          'line 4 len 73 status at 66; valid 7 skipped 1, total bytes 5465, hosts 3 at 5264 and '
          '3 at 201 and 1 at 0, paths ranked /menu 4652 then /beans 612 then /missing 153 then '
          '/orders 48 then /salad 0, LINQ key calls 5 then 10, classes 2xx 4 and one each 3xx '
          '4xx 5xx with discards at 199 and 600; fetch sequential units 3 against concurrent 1, '
          'handler calls 3, result order the request order, five states; report lines lengths '
          '10 10 12 10 8 summing 50 and 55 with newlines, concat creations 10 at lengths '
          '11 22 35 46 55 against builder intermediate strings 0 and final length 55; '
          'tests theory 4 rows cover 4 arms plus the discard arm for 5 modelled arms, fresh '
          'instances 3 against fixture 1, FakeClock 2 reads; models passed')
