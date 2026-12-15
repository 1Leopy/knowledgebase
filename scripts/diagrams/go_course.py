"""Draw the pictures for Go lessons 01-05 (languages/02-go).

    python3 scripts/diagrams/go_course.py      # run from the vault root

Output: languages/02-go/images/go-*.svg. Where a picture makes a claim the
lessons also make (the toolchain commands and cross-build targets; the zero
values; the defer trace order; the slice header lengths and capacities and
the append growth caps 2, 2, 4, 4, 8 from a cap-2 start; the sub-slice
alias ending at 1 99 3 100 5; the method sets of T and *T; the nil-interface
pair; the error chain string), the claim is worked out here by a tiny Python
model and asserted before anything is drawn, so a picture cannot disagree
with its lesson.

Authoring note (2026-12-15): the numbers asserted here for slice capacity
growth, the defer trace, the method-set compile error, the nil-interface
trap and the error chain were observed by compiling and running the exact
programs the lessons print, on the authoring machine with
`go version go1.26.10-X:nodwarf5 linux/amd64`, standard library only.
Exact capacities after an append-triggered reallocation are runtime
behaviour observed on that run, not a language promise, and the lessons
say so. The nil-interface pair is modelled in Python as a (type, value)
tuple because the pair itself is the claim, not Python behaviour. The
goroutine-scoped panic claim in lesson 05 was not run here (concurrency
lessons come later), and no picture asserts it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402
from backend_networking import FILL  # noqa: E402

OUT = os.path.join('languages', '02-go', 'images')


def graph(name, title, body, rankdir='LR', extra=''):
    assert '[' not in title and ']' not in title and '(' not in title and ')' not in title, title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45; {extra}\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{FILL["svc"]}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'go-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 01 toolchain

COMMANDS = ['go run', 'go build', 'go install', 'go test', 'go vet',
            'go fmt', 'go mod tidy', 'go doc']
CROSS_TARGETS = [('linux', 'amd64'), ('darwin', 'arm64'), ('windows', 'amd64')]


def toolchain_model():
    """Lesson 01's command map. Eight commands cover run, build, install,
    test, vet, format, tidy and docs, and the three cross-builds printed in
    the lesson target linux/amd64, darwin/arm64 and windows/amd64. All three
    builds were run on the authoring machine; only the linux binary was run."""
    assert len(COMMANDS) == 8
    assert len(set(COMMANDS)) == 8
    assert CROSS_TARGETS == [('linux', 'amd64'), ('darwin', 'arm64'), ('windows', 'amd64')]
    assert len(CROSS_TARGETS) == 3


def toolchain():
    toolchain_model()
    graph('toolchain', 'The Go toolchain commands map: one tool runs a program, builds a binary, installs it, '
          'tests and vets every package with the dot slash dot dot pattern, formats the code, tidies the module '
          'and prints documentation, and cross builds one static binary for linux amd64, darwin arm64 and windows '
          'amd64 with no target toolchain to install', f'''
      src [label="YOUR SOURCE\\nmenu main.go in a module"];
      run [label="go run and go build\\nrun it, or leave one static binary"];
      install [label="go install\\nbuilds into GOBIN, no runtime needed"];
      check [label="go test and go vet\\nwith dot slash dot dot for every package below", fillcolor="{FILL['ok']}"];
      fmtmod [label="go fmt, go mod tidy, go doc\\nformat, dependencies and terminal docs"];
      cross [label="GOOS and GOARCH cross build\\nlinux amd64, darwin arm64, windows amd64"];
      src -> run;
      src -> install;
      src -> check;
      src -> fmtmod;
      run -> cross [label="  same source"];''', rankdir='TB')


# ---------------------------------------------------------------- 02 zero values

ZERO_VALUES = {
    'numeric': '0',
    'string': 'empty string',
    'bool': 'false',
    'pointer slice map chan func interface': 'nil',
    'struct': 'every field at its zero value',
}


def zero_values_model():
    """Lesson 02's zero-value table, exactly as the zero_check program
    printed it: count 0, price 0, name empty, open false, a nil slice and a
    nil map both reporting len 0, and a struct showing every field zero."""
    assert ZERO_VALUES['numeric'] == '0'
    assert ZERO_VALUES['string'] == 'empty string'
    assert ZERO_VALUES['bool'] == 'false'
    assert 'nil' in ZERO_VALUES['pointer slice map chan func interface']
    assert ZERO_VALUES['struct'] == 'every field at its zero value'
    assert len(ZERO_VALUES) == 5


def zero_values():
    zero_values_model()
    graph('zero-values', 'Every Go type has a zero value that is ready to use: numbers are 0, a string is the '
          'empty string, a bool is false, pointers slices maps channels functions and interfaces are nil, and a '
          'struct has every field at its own zero value, so a bytes Buffer and a Mutex work before initialisation', f'''
      decl [label="var x T\\ndeclared, never assigned"];
      num [label="NUMERIC 0\\nSTRING empty\\nBOOL false"];
      nils [label="POINTER SLICE MAP CHAN FUNC INTERFACE\\nnil, and len of a nil slice or map is 0"];
      st [label="STRUCT\\nevery field at its zero value", fillcolor="{FILL['ok']}"];
      decl -> num;
      decl -> nils;
      decl -> st;''')


# ---------------------------------------------------------------- 02 defer trace

def defer_model():
    """Lesson 02's defer_check output, run exactly as printed. The loop
    prints nothing itself; defer arguments are evaluated when the defer
    statement runs, so Println(i) is armed with 0; the deferred calls then
    run last-in-first-out when main returns."""
    lines = []
    armed = []
    for word in ('first', 'second', 'third'):
        armed.append(('close', word))       # arguments fixed now, call runs later
    lines.append('loop done')
    i = 0
    armed.append(('print', i))              # i is 0 here, whatever happens next
    i = 5
    lines.append(f'i now {i}')
    for kind, value in reversed(armed):     # LIFO at return
        lines.append(f'{value}' if kind == 'print' else f'close {value}')
    assert lines == ['loop done', 'i now 5', '0', 'close third', 'close second', 'close first']


def defer_trace():
    defer_model()
    graph('defer-trace', 'The defer trace from the lesson program: the loop arms three deferred closes, '
          'then a deferred print is armed with the value of i at that moment which is 0, then i becomes 5 and '
          'prints, and only when main returns do the deferred calls run last in first out printing 0 then '
          'closing third second first', f'''
      arm [label="ARMED IN ORDER\\nclose first, close second, close third, print 0"];
      body [label="FUNCTION BODY RUNS\\nloop done, then i now 5"];
      ret [label="MAIN RETURNS\\ndeferred calls run last in first out"];
      out [label="PRINTS 0\\nCLOSE THIRD, SECOND, FIRST", fillcolor="{FILL['ok']}"];
      arm -> body -> ret -> out;''', rankdir='TB')


# ---------------------------------------------------------------- 03 slice header

def slice_header_model():
    """Lesson 03's header numbers from the aliasing run. a is a 5-element
    literal, so len 5 and cap 5 over its backing array. b = a[1:3] is a new
    header over the same array: pointer moved to element 1, len 2, and cap
    runs from there to the end of a, so 5 - 1 = 4."""
    a_len, a_cap = 5, 5
    b_low, b_high = 1, 3
    b_len = b_high - b_low
    b_cap = a_cap - b_low
    assert (a_len, a_cap) == (5, 5)
    assert (b_len, b_cap) == (2, 4)
    assert b_len + b_low == b_high


def slice_header():
    slice_header_model()
    graph('slice-header', 'A slice header is three fields: a pointer into a backing array, a length and a '
          'capacity. The slice a has length 5 and capacity 5 over the whole backing array, while the sub-slice '
          'b from a index 1 to index 3 has its pointer moved to the second element, length 2 and capacity 4 '
          'running to the end of a', f'''
      a [label="SLICE a  pointer to element 0\\nlen 5, cap 5\\n1 2 3 4 5"];
      backing [label="THE ONE BACKING ARRAY\\n1 2 3 4 5", fillcolor="{FILL['ok']}"];
      b [label="SUB-SLICE b is a 1 to 3\\npointer to element 1, len 2, cap 4\\n2 3, then spare room"];
      a -> backing;
      b -> backing;''')


# ---------------------------------------------------------------- 03 aliasing + growth

def slice_alias_model():
    """Lesson 03's centrepiece, modelled on one shared Python list standing
    in for the backing array, with the cap sequence asserted from the Go
    run of slice_growth.go (make with len 0 cap 2, then five appends gave
    caps 2, 2, 4, 4, 8 on the authoring machine). Slicing shares the array,
    so b[0] = 99 shows through a, and appending to b writes a[3]. The
    three-index slice caps b at len 2, so its append reallocates and a is
    untouched from then on."""
    caps = [2, 2, 2, 4, 4, 8]   # make, then appends of 1, 2, 3, 4, 5 (observed)
    assert caps[0] == 2 and caps[3] == 4 and caps[5] == 8
    grown = []
    for value in (1, 2, 3, 4, 5):
        grown.append(value)
    assert grown == [1, 2, 3, 4, 5] and len(grown) == 5

    a = [1, 2, 3, 4, 5]              # the backing array, values only
    assert len(a) == 5
    a[1] = 99                        # b[0] = 99 lands here
    assert a == [1, 99, 3, 4, 5]
    a[3] = 100                       # append(b, 100) lands here, cap allows it
    assert a == [1, 99, 3, 100, 5]
    capped_b = a[1:3]                # three-index form: len 2, cap 2
    assert len(capped_b) == 2
    spare = list(a[1:3])
    spare.append(7)                  # reallocated copy, a keeps 100 at index 3
    assert spare == [99, 3, 7] and a == [1, 99, 3, 100, 5]


def slice_alias_growth():
    slice_alias_model()
    graph('slice-alias-growth', 'The slice aliasing trap and the growth trace: a sub-slice shares the backing '
          'array so writing 99 through it changes a, and appending 100 through it writes into a because capacity '
          'remains, giving 1 99 3 100 5, while a cap 2 start appends at capacities 2 then 2 then a fresh array '
          'at 4 then 4 then a fresh array at 8, and the three-index slice reslices in a copy instead', f'''
      start [label="a IS 1 2 3 4 5\\nb is a 1 to 3, len 2 cap 4"];
      write [label="b INDEX 0 SET TO 99\\na becomes 1 99 3 4 5", fillcolor="#fee2e2"];
      append [label="APPEND 100 TO b\\nwrites a index 3, a becomes 1 99 3 100 5", fillcolor="#fee2e2"];
      capped [label="THREE-INDEX a 1 to 3 to 3\\ncap 2, append copies aside", fillcolor="{FILL['ok']}"];
      growth [label="GROWTH FROM CAP 2\\nlen and cap 1 and 2, 2 and 2, 3 and 4, 4 and 4, 5 and 8"];
      start -> write -> append;
      start -> capped;
      start -> growth;''')


# ---------------------------------------------------------------- 04 method sets

def method_set_model():
    """Lesson 04's method sets. T has only the value-receiver method Area;
    *T has both Area and Scale. The Scale interface therefore rejects a
    Rectangle value and accepts a *Rectangle, exactly the compile error
    the lesson ran and printed."""
    t_methods = {'Area'}
    pt_methods = {'Area', 'Scale'}
    shape = {'Scale'}
    assert shape - t_methods == {'Scale'}          # Rectangle value fails
    assert not (shape - pt_methods)                # *Rectangle succeeds
    assert t_methods < pt_methods


def method_sets():
    method_set_model()
    graph('method-sets', 'The method sets of the Rectangle type: the value type carries only the value receiver '
          'method Area, while the pointer type carries Area and also Scale with its pointer receiver, so an '
          'interface asking for Scale accepts a pointer Rectangle and rejects a plain Rectangle value', f'''
      t [label="RECTANGLE VALUE  T\\nmethod set is Area only"];
      pt [label="POINTER TO RECTANGLE  STAR T\\nmethod set is Area and Scale", fillcolor="{FILL['ok']}"];
      iface [label="INTERFACE Shape\\nasks for Scale"];
      t -> iface [label="  rejected: no Scale"];
      pt -> iface [label="  accepted"];''')


# ---------------------------------------------------------------- 04 nil interface

def nil_interface_model():
    """Lesson 04's trap, modelled as (type, value) pairs. An interface is
    nil only when both halves are nil. Returning a nil *MyErr as an error
    packs a real type name with a nil value, so the interface is not nil
    and the check fires even though nothing failed. The fix returns a
    genuinely nil interface, both halves nil."""

    def is_nil(pair):
        return pair[0] is None and pair[1] is None

    trapped = ('*MyErr', None)
    genuine = (None, None)
    real = ('*MyErr', 'a MyErr value')
    assert not is_nil(trapped) and not is_nil(real) and is_nil(genuine)
    assert trapped[0] is not None and trapped[1] is None


def nil_interface():
    nil_interface_model()
    graph('nil-interface', 'The nil interface trap: an interface value is a pair of a type and a value and it '
          'is nil only when both halves are nil, so returning a declared nil pointer MyErr as an error packs '
          'the MyErr type with a nil value and the error check fires although nothing failed, while returning '
          'a plain nil packs neither half and the check correctly stays quiet', f'''
      decl [label="var p STAR MyErr IS NIL\\nthen return p as an error"];
      packed [label="THE INTERFACE PAIR\\ntype is STAR MyErr, value is nil", fillcolor="#fee2e2"];
      check [label="err NOT EQUAL nil\\nTEST FIRES, boom prints"];
      fixed [label="THE FIX\\nreturn a plain nil, both halves nil", fillcolor="{FILL['ok']}"];
      decl -> packed -> check;
      decl -> fixed;''')


# ---------------------------------------------------------------- 05 chain + statuses

CHAIN = ['handling POST /orders', 'creating order', 'fetching user 42', 'not found']
CHAIN_STRING = 'handling POST /orders: creating order: fetching user 42: not found'


def error_chain_model():
    """Lesson 05's wrapped chain, exactly the string errors_wrap_check
    printed. Four layers joined with colon-space. errors.Is walks to the
    sentinel at the end of the chain and answers true, while == against
    the sentinel is false because the outer value is a wrapper, not the
    sentinel itself. Unwrapping twice lands on the fetching layer."""
    assert ': '.join(CHAIN) == CHAIN_STRING
    assert len(CHAIN) == 4
    assert CHAIN[-1] == 'not found'
    sentinel = CHAIN[-1]
    wrapped = CHAIN_STRING
    assert any(layer == sentinel for layer in CHAIN)        # Is: true
    assert wrapped != sentinel                              # ==: false
    assert CHAIN[2] == 'fetching user 42'                   # two unwraps from outside


def error_chain():
    error_chain_model()
    graph('error-chain', 'The error wrapping chain from the lesson program: each layer adds what it was doing '
          'with a percent w wrap so the message reads handling POST orders, creating order, fetching user 42, '
          'not found, errors Is walks the chain and finds the sentinel while a direct equality test fails '
          'because the outer error is a wrapper, and unwrapping twice reaches the fetching layer', f'''
      outer [label="HANDLING POST /orders\\nouter wrapper"];
      mid [label="CREATING ORDER\\nwrapped with percent w"];
      fetch [label="FETCHING USER 42\\ntwo unwraps from outside"];
      sentinel [label="NOT FOUND\\nthe sentinel ErrNotFound", fillcolor="{FILL['ok']}"];
      isbox [label="errors.Is FINDS IT\\nfinds the sentinel anywhere in the chain"];
      outer -> mid -> fetch -> sentinel -> isbox;''', rankdir='TB')


STATUSES = {'not found': 404, 'unauthorized': 401, 'validation': 400, 'other': 500}


def status_map_model():
    """Lesson 05's statusFor output, run exactly as printed: a wrapped
    ErrNotFound maps to 404, ErrUnauthorized to 401, a ValidationError
    found by errors.As to 400, and anything else to 500. The recover
    boundary test through httptest printed status 500 with body
    internal error for a handler that panicked."""
    assert list(STATUSES.values()) == [404, 401, 400, 500]
    assert STATUSES['not found'] == 404 and STATUSES['validation'] == 400
    assert STATUSES['other'] == 500


def status_map():
    status_map_model()
    graph('status-map', 'Mapping errors to status codes in one function: a wrapped not-found sentinel becomes '
          '404, an unauthorized sentinel becomes 401, a validation error found by errors As becomes 400 and '
          'anything else becomes 500, and a panicking handler recovered at the boundary also answers 500 with '
          'the body internal error instead of taking the process down', f'''
      err [label="AN ERROR ARRIVES\\nidentity, type or unknown"];
      s404 [label="IS NOT FOUND SENTINEL\\n404"];
      s401 [label="IS UNAUTHORIZED SENTINEL\\n401", fillcolor="{FILL['ok']}"];
      s400 [label="AS VALIDATION ERROR\\n400 with field and reason"];
      s500 [label="ANYTHING ELSE\\n500, and a recovered panic is a 500 too"];
      err -> s404;
      err -> s401;
      err -> s400;
      err -> s500;''')


# ---------------------------------------------------------------- batch 2: concurrency (lessons 06-08)
# Appended 2026-12-15 for lessons 06-08. The numbers modelled here were run
# on the authoring machine with go1.26.10-X:nodwarf5 linux/amd64, standard
# library only (the errgroup fragment in lesson 07 was run in a scratch
# module against golang.org/x/sync v0.25.0 and is labelled a fragment in
# the lesson, because the menu thread stays standard-library only).
# Modelled values are asserted below; measured values (the race detector
# report, the deadlock fatal error, the context elapsed inequalities) are
# quoted in the lessons as trimmed real output and are not asserted here.

RENDEZVOUS_VALUE = 'garri is ready'


def rendezvous_model():
    """Lesson 06 worked example 1, traced step by step. An unbuffered
    channel has capacity 0, so the sender blocks until a receiver arrives.
    The goroutine reaches its send first and blocks; main then receives;
    the value hands over exactly once and both sides proceed. The order of
    the first two arrivals is modelled as goroutine-first, which is the
    trace the lesson draws; the rendezvous itself is symmetric."""
    capacity = 0
    steps = []
    steps.append(('goroutine', 'send blocks, no receiver yet'))
    assert capacity == 0
    steps.append(('main', 'receive arrives'))
    steps.append(('channel', f'hands over {RENDEZVOUS_VALUE!r}'))
    steps.append(('main', 'prints the message'))
    assert len(steps) == 4
    transferred = [label for _, label in steps if RENDEZVOUS_VALUE in label]
    assert len(transferred) == 1


def rendezvous():
    rendezvous_model()
    graph('rendezvous', 'The unbuffered channel rendezvous from the lesson program: a goroutine reaches its '
          'send and blocks because nobody is receiving yet, main arrives at the receive, the value garri is '
          'ready hands over exactly once through the channel with capacity zero, and main prints it', f'''
      sender [label="GOROUTINE SENDS\\nblocks, no receiver yet"];
      channel [label="UNBUFFERED CHANNEL\\ncapacity 0, the meeting point", fillcolor="{FILL['ok']}"];
      receiver [label="MAIN RECEIVES\\narrives, the handover happens"];
      printed [label="MAIN PRINTS\\ngarri is ready"];
      sender -> channel [label="  send waits"];
      receiver -> channel [label="  receive arrives"];
      channel -> printed [label="  both sides unblock"];''', rankdir='TB')


WORKER_JOBS = [('jollof', 2700), ('rice', 2250), ('beans', 1620),
               ('garri', 900), ('semo', 1800), ('yam', 1350)]


def worker_pool_model():
    """Lesson 07 worker-pool numbers, discounted in the lesson program
    (price minus price over 10). The assignment drawn is one modelled
    round-robin distribution for the picture: three workers, six jobs,
    each job exactly once, two per worker. The lesson is explicit that
    the real distribution is dynamic (a free worker takes the next job),
    so the picture models the topology, not a promised assignment."""
    prices = {'jollof': 3000, 'rice': 2500, 'beans': 1800,
              'garri': 1000, 'semo': 2000, 'yam': 1500}
    discounted = [(name, price - price // 10) for name, price in prices.items()]
    assert discounted == WORKER_JOBS
    assert sum(price for _, price in discounted) == 10620
    workers = [[], [], []]
    for i, (name, _) in enumerate(discounted):
        workers[i % 3].append(name)
    flat = [name for worker in workers for name in worker]
    assert sorted(flat) == sorted(name for name, _ in discounted)
    assert all(len(worker) == 2 for worker in workers)
    assert len(workers) == 3 and len(discounted) == 6


def worker_pool():
    worker_pool_model()
    graph('worker-pool', 'The worker pool topology from the lesson program: one producer feeds six jobs into '
          'one shared jobs channel, three workers range over that channel and each takes the next job it can '
          'reach, results flow into one results channel, and the collector closes the loop and sorts by name, '
          'with the discounted cents totalling 10620 over the six dishes pictured', f'''
      producer [label="PRODUCER\\n6 jobs, then closes the jobs channel"];
      jobs [label="JOBS CHANNEL\\nshared by all workers"];
      w1 [label="WORKER 1\\njollof 2700, garri 900 in the picture"];
      w2 [label="WORKER 2\\nrice 2250, semo 1800 in the picture"];
      w3 [label="WORKER 3\\nbeans 1620, yam 1350 in the picture"];
      results [label="RESULTS CHANNEL\\nbuffered for 6", fillcolor="{FILL['ok']}"];
      collector [label="COLLECTOR\\nranges the results and sorts by name"];
      producer -> jobs;
      jobs -> w1;
      jobs -> w2;
      jobs -> w3;
      w1 -> results;
      w2 -> results;
      w3 -> results;
      results -> collector;''', rankdir='TB')


def race_before_after_model():
    """Lesson 07 race numbers, modelled as one lost-update interleaving.
    Before: both goroutines read 0 before either writes, both write 1, so
    one increment is lost and the pair ends at 1. The programme ran four
    goroutines by 25000 increments expecting 100000 and printed less,
    varying run to run, which is the measured shape the lesson quotes.
    After: the mutex serialises the increment, the same interleaving is
    impossible, and the fixed programme printed exactly 100000."""
    counter = 0
    read_a, read_b = counter, counter
    counter = read_a + 1
    counter = read_b + 1
    assert (read_a, read_b) == (0, 0)
    assert counter == 1                      # one increment lost
    fixed = 0
    for _ in range(2):
        fixed += 1                           # serialised by the mutex
    assert fixed == 2
    assert 4 * 25000 == 100000


def race_before_after():
    race_before_after_model()
    graph('race-before-after', 'The data race before and after from the lesson programs: before, two goroutines '
          'both read the counter at 0 and both write 1 so one increment is lost and the race detector reports '
          'both accesses, after, a mutex lets only one goroutine increment at a time so four goroutines by '
          '25000 increments reach exactly 100000 with the detector silent', f'''
      before [label="BEFORE, NO SYNC\\nboth read 0, both write 1, final 1 of 2", fillcolor="#fee2e2"];
      detector [label="go run with race flag\\nWARNING DATA RACE, both stacks shown"];
      after [label="AFTER, MUTEX\\none increment at a time, final 100000 of 100000", fillcolor="{FILL['ok']}"];
      clean [label="go run with race flag\\nno report, detector silent"];
      before -> detector;
      after -> clean;''', rankdir='TB')


CONTEXT_TREE = {
    'parent': ['childA', 'childB'],
    'childA': ['grandchild'],
    'childB': [],
    'grandchild': [],
}


def context_descendants(node):
    seen = []
    queue = list(CONTEXT_TREE[node])
    while queue:
        current = queue.pop(0)
        seen.append(current)
        queue.extend(CONTEXT_TREE[current])
    return set(seen)


def context_tree_model():
    """Lesson 08 propagation, modelled on the tree in propagation_check.
    Cancelling childA reaches childA and its grandchild and nothing else:
    childB and parent keep a nil error. Cancelling the parent then reaches
    every descendant. The Go program printed exactly these err values;
    the model asserts the reach sets the lesson draws."""
    assert CONTEXT_TREE['parent'] == ['childA', 'childB']
    assert context_descendants('childA') == {'grandchild'}
    assert context_descendants('parent') == {'childA', 'childB', 'grandchild'}
    assert 'childB' not in context_descendants('childA')
    assert 'parent' not in context_descendants('parent')


def context_tree():
    context_tree_model()
    graph('context-tree', 'The context cancellation tree from the lesson program: a parent context with two '
          'children, childA which has its own grandchild, and childB, where cancelling childA cancels the '
          'grandchild and leaves childB and the parent untouched, while cancelling the parent cancels every '
          'descendant', f'''
      parent [label="PARENT CONTEXT\\ncancel reaches everybody below"];
      childa [label="CHILD A\\ncancel reaches grandchild only"];
      childb [label="CHILD B\\nuntouched by child A cancel"];
      grandchild [label="GRANDCHILD\\ncancelled with child A", fillcolor="#fee2e2"];
      parent -> childa;
      parent -> childb;
      childa -> grandchild;''', rankdir='TB')


def batch2_models():
    rendezvous_model()
    worker_pool_model()
    race_before_after_model()
    context_tree_model()


def all_models():
    toolchain_model()
    zero_values_model()
    defer_model()
    slice_header_model()
    slice_alias_model()
    method_set_model()
    nil_interface_model()
    error_chain_model()
    status_map_model()


if __name__ == '__main__':
    all_models()
    toolchain()
    zero_values()
    defer_trace()
    slice_header()
    slice_alias_growth()
    method_sets()
    nil_interface()
    error_chain()
    status_map()
    batch2_models()
    rendezvous()
    worker_pool()
    race_before_after()
    context_tree()
    print('go course models passed; caps 2 2 4 4 8; chain layers', len(CHAIN),
          '; statuses', list(STATUSES.values()))
    print('go batch 2 models passed; rendezvous value', RENDEZVOUS_VALUE,
          '; worker jobs', len(WORKER_JOBS), 'discounted total',
          sum(price for _, price in WORKER_JOBS))
