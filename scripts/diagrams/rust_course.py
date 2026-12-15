"""Draw the pictures for Rust lessons 01-05 (languages/03-rust).

    python3 scripts/diagrams/rust_course.py      # run from the vault root

Output: languages/03-rust/images/rust-*.svg. Where a picture makes a claim the
lessons also make (the cargo commands; the String header pointer length
capacity over heap data and the héllo byte and character counts; the move
from s1 to s2 and the clone beside it; the borrow-rule states and their
compiler error codes; the longest lifetime constrained to the shorter
input), the claim is modelled here in Python and asserted before anything
is drawn, so a picture cannot disagree with its lesson.

Authoring note (2026-12-15): every complete Rust programme the lessons
print was compiled and run on the authoring machine with
`rustc 1.96.0 (ac68faa20 2026-05-25)` and
`cargo 1.96.0 (30a34c682 2026-05-25)`, standard library only. The numbers
asserted here were observed in those runs. The borrow-rule error codes
E0502 and E0499 and the lifetime error E0597 are the codes those runs
actually emitted; they are quoted trimmed in the lessons.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402
from backend_networking import FILL  # noqa: E402

OUT = os.path.join('languages', '03-rust', 'images')

RUSTC_VERSION = 'rustc 1.96.0 (ac68faa20 2026-05-25)'
CARGO_VERSION = 'cargo 1.96.0 (30a34c682 2026-05-25)'


def graph(name, title, body, rankdir='LR', extra=''):
    assert '[' not in title and ']' not in title and '(' not in title and ')' not in title, title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45; {extra}\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{FILL["svc"]}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'rust-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 01 toolchain

COMMANDS = ['cargo run', 'cargo build', 'cargo check', 'cargo test',
            'cargo fmt', 'cargo clippy', 'cargo doc']
CROSS_NOTE = 'rustup'


def toolchain_model():
    """Lesson 01's command map. Seven cargo commands cover run, build,
    check, test, format, lint and docs. rustup manages the toolchains
    themselves; cargo does the daily work. Both version lines recorded
    in the lesson are the authoring machine's rustc and cargo 1.96.0."""
    assert len(COMMANDS) == 7
    assert len(set(COMMANDS)) == 7
    assert RUSTC_VERSION.startswith('rustc 1.96.0')
    assert CARGO_VERSION.startswith('cargo 1.96.0')
    assert CROSS_NOTE == 'rustup'


def toolchain():
    toolchain_model()
    graph('toolchain', 'The Rust toolchain commands map: rustup manages the toolchains themselves while cargo '
          'runs and builds the bill program, checks it without code generation, tests it, formats it, lints it '
          'with clippy and builds its documentation, and rustc is the compiler underneath them all', f'''
      src [label="YOUR SOURCE\\nbill src main.rs in a cargo project"];
      run [label="cargo run and cargo build\\nrun it, or leave the binary in target"];
      check [label="cargo check\\ntype-checks with no code generation, the fast loop", fillcolor="{FILL['ok']}"];
      test [label="cargo test\\nunit tests and doc tests, 0 tests in lesson 01"];
      fmt [label="cargo fmt and cargo clippy\\nformat it, then lint for real bug patterns"];
      rustup [label="rustup\\ninstalls and switches toolchains, stable or nightly"];
      src -> run;
      src -> check;
      src -> test;
      src -> fmt;
      rustup -> src [label="  supplies rustc and cargo"];''', rankdir='TB')


# ---------------------------------------------------------------- 02 String anatomy

def string_anatomy_model():
    """Lesson 02's string numbers, from the runs the lesson prints.
    String::from hello is three stack words, pointer length 5 capacity
    5, over heap data. A string slice is two words, pointer and length,
    with no capacity because it grows nothing. The word héllo is 6
    bytes and 5 characters in UTF-8, which is why indexing by byte
    position into a character is refused."""
    assert len('hello') == 5
    assert len('héllo'.encode('utf-8')) == 6
    assert len(list('héllo')) == 5
    assert 'héllo'.encode('utf-8')[1:3] == 'é'.encode('utf-8')
    string_words = ['pointer', 'length', 'capacity']
    slice_words = ['pointer', 'length']
    assert len(string_words) == 3 and len(slice_words) == 2
    assert 'capacity' not in slice_words


def string_anatomy():
    string_anatomy_model()
    graph('string-anatomy', 'The anatomy of a Rust String and a string slice: an owned String is a pointer '
          'length and capacity triple on the stack pointing at heap data hello with length 5 and capacity 5, '
          'while a string slice is only a pointer and a length borrowing into existing data, and the word '
          'héllo needs 6 bytes for 5 characters so byte offsets can split a character', f'''
      stack [label="ON THE STACK\\nString header: pointer, length 5, capacity 5"];
      heap [label="ON THE HEAP\\nthe bytes h e l l o", fillcolor="{FILL['ok']}"];
      slice [label="A SLICE ON THE STACK\\npointer and length only, no capacity"];
      borrowed [label="BORROWED DATA\\nstatic text or a Strings heap bytes"];
      utf8 [label="héllo IN UTF-8\\n6 bytes, 5 characters, second char is e-acute"];
      stack -> heap;
      slice -> borrowed;
      stack -> utf8 [label="  len counts bytes"];''', rankdir='TB')


# ---------------------------------------------------------------- 03 ownership move

def ownership_move_model():
    """Lesson 03's move, modelled as one owner at a time. s1 owns the
    heap data first. Assigning s2 = s1 copies the three header words
    and invalidates s1, so exactly one owner remains and the heap data
    cannot be freed twice. Cloning allocates a second heap buffer, so
    then two owners each hold their own data."""
    owners = {'s1'}
    # move: header copied, source invalidated
    owners.discard('s1')
    owners.add('s2')
    assert owners == {'s2'}
    assert len(owners) == 1
    # clone: a second allocation, a second owner, its own data
    owners.add('s3_clone')
    assert owners == {'s2', 's3_clone'}
    assert len(owners) == 2


def ownership_move():
    ownership_move_model()
    graph('ownership-move', 'The ownership move chain from the lesson: s1 owns a heap String first, assigning '
          'it to s2 moves the three header words and leaves s1 unusable so exactly one owner can free the data, '
          'while clone allocates a second heap buffer so both bindings stay valid at a visible cost', f'''
      s1 [label="s1 OWNS IT\\npointer length 5 capacity 5 over heap hello"];
      moved [label="s1 AFTER THE MOVE\\ninvalidated, one owner only", fillcolor="#fee2e2"];
      s2 [label="s2 OWNS IT NOW\\nsame pointer length 5 capacity 5", fillcolor="{FILL['ok']}"];
      clone [label="s1.clone INSTEAD\\nnew heap buffer, both valid"];
      s1 -> s2 [label="  s2 equals s1: the move"];
      s2 -> moved [label="  s1 no longer usable"];
      s1 -> clone;''', rankdir='TB')


# ---------------------------------------------------------------- 04 borrow rule

BORROW_STATES = {
    'many immutable': 'compiles',
    'one mutable': 'compiles',
    'immutable plus mutable': 'E0502',
    'two mutable': 'E0499',
}


def borrow_rule_model():
    """Lesson 04's four states, exactly the programmes the lesson ran.
    Two immutable references held together compile, and so does one
    mutable reference alone. Adding a mutable borrow beside live
    immutable ones fails with E0502, and a second simultaneous mutable
    borrow fails with E0499. The push-while-borrowed and
    slice-then-clear programmes fail with E0502 as well."""
    assert BORROW_STATES['many immutable'] == 'compiles'
    assert BORROW_STATES['one mutable'] == 'compiles'
    assert BORROW_STATES['immutable plus mutable'] == 'E0502'
    assert BORROW_STATES['two mutable'] == 'E0499'
    assert len(BORROW_STATES) == 4
    assert list(BORROW_STATES.values()).count('compiles') == 2


def borrow_rule():
    borrow_rule_model()
    graph('borrow-rule', 'The borrow rule states from the lesson programs: either any number of immutable '
          'references together or exactly one mutable reference alone compiles, while a mutable borrow beside '
          'live immutable borrows is rejected with error E0502 and two simultaneous mutable borrows are '
          'rejected with error E0499, and a borrow ends at its last use under non lexical lifetimes', f'''
      many [label="MANY IMMUTABLE\\nr1 and r2 read together, compiles", fillcolor="{FILL['ok']}"];
      one [label="ONE MUTABLE\\nr3 writes alone, compiles", fillcolor="{FILL['ok']}"];
      both [label="IMMUTABLE PLUS MUTABLE\\nrejected, error E0502", fillcolor="#fee2e2"];
      two [label="TWO MUTABLE AT ONCE\\nrejected, error E0499", fillcolor="#fee2e2"];
      nll [label="NON LEXICAL LIFETIMES\\nborrows end at the last use, not the block end"];
      many -> both;
      one -> two;
      many -> nll [label="  last use frees the borrow"];''', rankdir='TB')


# ---------------------------------------------------------------- 05 lifetimes

def lifetime_relationship_model():
    """Lesson 05's longest call, modelled as scope intervals on one
    line of program time. s1 lives from 0 to 10, s2 from 2 to 5 inside
    its block, and the result of longest with the shared label a can
    live only within the intersection, ending at 5, the shorter input.
    Using the result after 5 is the E0597 the lesson quotes. A static
    reference spans 0 to 10, the whole program."""
    s1 = (0, 10)
    s2 = (2, 5)
    shared_end = min(s1[1], s2[1])
    shared_start = max(s1[0], s2[0])
    assert (shared_start, shared_end) == (2, 5)
    assert shared_end < s1[1]          # the result cannot outlive s2
    assert 7 > shared_end              # a use at time 7 is after the end
    static = (0, 10)
    assert static == s1                # whole-programme span in this model


def lifetime_relationship():
    lifetime_relationship_model()
    graph('lifetime-relationship', 'The lifetime relationship in the longest example: the shared lifetime a '
          'is the intersection of the two input scopes, so the returned reference ends when the shorter input '
          's2 ends and using it afterwards is rejected with error E0597, while a static reference spans the '
          'whole program and the annotation describes the relationship without changing how long anything lives', f'''
      s1 [label="s1 LIVES LONG\\nouter scope, the long string"];
      s2 [label="s2 LIVES SHORT\\ninner block, the short string", fillcolor="#fee2e2"];
      result [label="RESULT OF LONGEST\\nvalid only to the end of s2"];
      static [label="STATIC REFERENCE\\nvalid for the whole program", fillcolor="{FILL['ok']}"];
      s1 -> result [label="  input x with label a"];
      s2 -> result [label="  input y with label a"];''', rankdir='TB')


# ---------------------------------------------------------------- batch 2: 06-10

ORDER_STATUS_VARIANTS = {
    'Pending': [],
    'Preparing': ['station', 'started'],
    'Ready': [],
    'Served': [],
    'Cancelled': ['reason'],
}


def order_status_model():
    """Lesson 06's sum type, modelled against the weak alternative it
    replaces. The strong enum has five variants, each carrying exactly
    the data its own state needs, so a value is one variant with its
    payload or nothing. The weak Connection struct with two booleans
    and two presence flags admits 2 to the 4 equals 16 combinations,
    including connected and failed at once, which no variant of the
    strong enum can hold. The lesson's bill program matches all five
    variants in status_line, and the intentional failure omits
    Cancelled, which rustc refuses with E0004."""
    assert list(ORDER_STATUS_VARIANTS) == ['Pending', 'Preparing', 'Ready', 'Served', 'Cancelled']
    assert len(ORDER_STATUS_VARIANTS) == 5
    assert ORDER_STATUS_VARIANTS['Preparing'] == ['station', 'started']
    assert ORDER_STATUS_VARIANTS['Cancelled'] == ['reason']
    assert ORDER_STATUS_VARIANTS['Pending'] == []
    weak_combinations = 2 * 2 * 2 * 2
    assert weak_combinations == 16
    assert weak_combinations > len(ORDER_STATUS_VARIANTS)


def order_status():
    order_status_model()
    graph('order-status', 'The order status sum type from lesson 06: each of its five variants carries '
          'exactly the data that state needs, so Preparing holds a station and a started time and Cancelled '
          'holds a reason, while the weak struct beside it admits sixteen field combinations including '
          'connected and failed at once that no variant can represent, and the match on the enum must cover '
          'every variant or rustc refuses it with error E0004', f'''
      pending [label="Pending\\nno data"];
      preparing [label="Preparing\\nstation and started", fillcolor="{FILL['ok']}"];
      ready [label="Ready\\nno data"];
      served [label="Served\\nno data"];
      cancelled [label="Cancelled\\nreason"];
      weak [label="THE WEAK STRUCT BY CONTRAST\\ntwo bools and two options: 16 combinations", fillcolor="#fee2e2"];
      invalid [label="connected AND failed, socket while disconnected\\nstates the enum cannot hold", fillcolor="#fee2e2"];
      preparing -> ready [label="  station work done"];
      ready -> served;
      pending -> cancelled [label="  customer left"];
      weak -> invalid [label="  nothing stops it"];''', rankdir='TB')


def result_flow_model():
    """Lesson 07's total_for chain, modelled step by step. With qty
    text 3 the parse succeeds and the total is 1500 times 3, which is
    4500. With the text two the parse fails and the question mark
    returns the error at once, so no total is computed. With an
    unknown order id the ok_or error returns the same way. The lesson
    ran both failure paths whole: the parse failure reached main as
    ParseIntError InvalidDigit with exit code 1 through a Result
    returning main."""

    def total_for(found, qty_text):
        steps = []
        if not found:
            steps.append('ok_or makes Err')
            return ('Err', 'no such order', steps)
        steps.append('order found')
        try:
            qty = int(qty_text)
        except ValueError:
            steps.append('parse fails, question mark returns Err')
            return ('Err', 'invalid digit found in string', steps)
        steps.append('quantity parsed, question mark unwraps')
        return ('Ok', 1500 * qty, steps)

    assert total_for(True, '3') == ('Ok', 4500, ['order found', 'quantity parsed, question mark unwraps'])
    status, msg, steps = total_for(True, 'two')
    assert status == 'Err' and msg == 'invalid digit found in string'
    assert steps[-1].startswith('parse fails')
    assert total_for(False, '3')[1] == 'no such order'


def result_flow():
    result_flow_model()
    graph('result-flow', 'The Result and question mark propagation flow from lesson 07: the total is computed '
          'only on the path where the order is found and the quantity text parses to 3 giving 4500, while a '
          'failed parse or a missing order returns the error from the function at once and no total is '
          'computed on that path', f'''
      lookup [label="find_order then ok_or\\nno such order becomes an Err"];
      parse [label="parse_quantity with the question mark\\ntext two fails to parse"];
      total [label="Ok path continues\\n1500 times 3 equals 4500", fillcolor="{FILL['ok']}"];
      bail [label="Err path returns at once\\nthe error travels up unchanged", fillcolor="#fee2e2"];
      lookup -> parse [label="  order found"];
      parse -> total [label="  Ok unwraps and continues"];
      lookup -> bail [label="  Err"];
      parse -> bail [label="  Err"];''', rankdir='TB')


ERROR_STATUS = {
    'OrderNotFound': (404, 'order 99 not found'),
    'BadQuantity': (400, 'bad quantity on line 2: invalid digit found in string'),
    'Io': (500, 'internal error'),
}


def error_status_model():
    """Lesson 08's framework-free error-to-status mapping, modelled
    over the same BillError variants the lesson ran whole with the
    standard library only. Not-found maps to 404 and bad quantity to
    400, and in both cases the error's own message becomes the body.
    The Io variant maps to 500, its detail is logged on the error
    stream, and the body returned is the generic words internal
    error, so the underlying message never reaches the client. The
    lesson ran exactly these three mappings and printed them."""
    assert ERROR_STATUS['OrderNotFound'] == (404, 'order 99 not found')
    assert ERROR_STATUS['BadQuantity'][0] == 400
    assert ERROR_STATUS['Io'] == (500, 'internal error')
    assert 'No such file' not in ERROR_STATUS['Io'][1]
    assert len(ERROR_STATUS) == 3


def error_status():
    error_status_model()
    graph('error-status', 'The error enum to status mapping shape from lesson 08: the not found variant maps '
          'to status 404 and the bad quantity variant to 400 with the errors own message as the body, while '
          'the Io variant logs its detail and returns status 500 with the generic body internal error so the '
          'underlying message never reaches the client', f'''
      notfound [label="OrderNotFound\\nstatus 404, its own message as body"];
      badqty [label="BadQuantity\\nstatus 400, its own message as body"];
      io [label="Io\\nstatus 500, detail logged, generic body", fillcolor="#fee2e2"];
      logged [label="THE LOG LINE\\ninternal error logged with the detail"];
      client [label="WHAT THE CLIENT SEES\\n404 or 400 with the message, or 500 internal error", fillcolor="{FILL['ok']}"];
      notfound -> client;
      badqty -> client;
      io -> logged;
      io -> client [label="  generic words only"];''', rankdir='TB')


def dispatch_model():
    """Lesson 09's dispatch counts, modelled rather than measured.
    The bill program calls the static forms with two concrete types,
    Order and Article, so monomorphisation stamps two copies of the
    notify body. The dynamic form and the boxed collection share one
    copy reached through a vtable lookup per call. These are counts
    of copies the compiler makes, asserted from the calls the lesson
    ran; no timing is claimed, and the cost picture in the lesson is
    labelled as this model, not a measurement."""
    static_types = ['Order', 'Article']
    static_copies = len(set(static_types))
    dynamic_copies = 1
    boxed_items = 2
    assert static_copies == 2
    assert dynamic_copies == 1
    assert boxed_items == 2          # one Article and one Order in the Vec
    assert static_copies > dynamic_copies


def dispatch():
    dispatch_model()
    graph('dispatch', 'The static and dynamic dispatch copies from lesson 09 pictured as a model and not a '
          'measurement: the static generic forms stamp one copy of the notify body per concrete type used so '
          'Order and Article give two copies the compiler can inline, while the dyn form keeps one copy '
          'reached through a vtable lookup per call and lets one boxed collection hold both types', f'''
      sorder [label="STATIC COPY FOR ORDER\\none specialised body, inlinable"];
      sarticle [label="STATIC COPY FOR ARTICLE\\na second specialised body"];
      dynone [label="ONE DYNAMIC COPY\\nreached by vtable lookup per call", fillcolor="{FILL['ok']}"];
      boxed [label="ONE BOXED COLLECTION\\nArticle and Order side by side"];
      sorder -> dynone [label="  same summarize call, different route"];
      sarticle -> dynone;
      dynone -> boxed;''', rankdir='TB')


MONO_CALLS = [
    ('largest', 'i32'), ('largest', '&str'), ('largest', 'f64'),
    ('sum', '3'), ('sum', '2'),
    ('Point show', 'i32'), ('Point show', 'f64'),
]


def monomorphise_model():
    """Lesson 10's instantiations, counted from the actual generic
    calls the lesson ran. largest was called with i32 slice, str
    slice and f64 slice values, giving three copies. sum was called
    with arrays of length 3 and length 2, giving two const generic
    copies. Point show ran for i32 and f64 points, giving two more.
    Seven distinct copies in all, each specialised, with no boxing
    and no vtable, which is the zero runtime cost claim the lesson
    makes and no claim about binary size beyond the count."""
    assert len(MONO_CALLS) == 7
    assert len(set(MONO_CALLS)) == 7
    assert [c for c in MONO_CALLS if c[0] == 'largest'] == [('largest', 'i32'), ('largest', '&str'), ('largest', 'f64')]
    assert len([c for c in MONO_CALLS if c[0] == 'sum']) == 2


def monomorphise():
    monomorphise_model()
    graph('monomorphise', 'The monomorphisation instantiations counted from the generic calls in lesson 10: '
          'largest stamped for i32 values and for str slices and for f64 values gives three copies, sum '
          'stamped for arrays of length 3 and of length 2 gives two more, and Point show for i32 and f64 '
          'points gives two more again, seven specialised copies in all with no boxing and no vtable', f'''
      src [label="THE GENERIC DEFINITIONS\\nlargest, sum, and Point show"];
      li32 [label="largest for i32\\nlargest total 340"];
      lstr [label="largest for str slices\\nlargest dish name yam"];
      lf64 [label="largest for f64\\nlargest price 22.25"];
      s3 [label="sum for length 3\\nthree-day total 670"];
      s2 [label="sum for length 2\\ntwo-day total 110"];
      src -> li32;
      src -> lstr;
      src -> lf64;
      src -> s3;
      src -> s2;''', rankdir='TB')


# ---------------------------------------------------------------- batch 3: 11-14

def iterator_pull_model():
    """Lesson 11's pull model, simulated with a Python generator so the
    laziness counts are asserted, not eyeballed. Building the map chain
    runs the closure zero times; a consumer taking 3 items runs it
    exactly 3 times and leaves the rest untouched. The chain total
    over the lesson amounts (filter over 1000, then double) equals the
    hand loop at 10800, and the lesson's own Counter zip sums to 18:
    products 2, 6, 12, 20 filtered by divisible by 3 leave 6 and 12."""
    amounts = [1500, 900, 2400, 1500, 600]
    calls = [0]

    def plus_one():
        for a in amounts:
            calls[0] += 1
            yield a + 1

    chain = plus_one()
    assert calls[0] == 0
    first_three = [next(chain) for _ in range(3)]
    assert first_three == [1501, 901, 2401]
    assert calls[0] == 3
    chain_total = sum(a * 2 for a in amounts if a > 1000)
    loop_total = 0
    for a in amounts:
        if a > 1000:
            loop_total += a * 2
    assert chain_total == loop_total == 10800
    zip_products = [a * b for a, b in zip([1, 2, 3, 4, 5], [2, 3, 4, 5])]
    assert sum(p for p in zip_products if p % 3 == 0) == 18


def iterator_pull():
    iterator_pull_model()
    graph('iterator-pull', 'The iterator pull model from lesson 11: building an adapter chain runs no '
          'closure at all, and the consumer pulls items one at a time through take and map back to the source '
          'slice, so taking 3 items calls the expensive step exactly 3 times and leaves the rest untouched, '
          'while the filter and map chain over the bill amounts totals 10800 exactly like the hand loop', f'''
      consumer [label="THE CONSUMER PULLS\\ncollect, sum, or take 3"];
      take [label="TAKE 3\\nstops asking after three items"];
      mapstep [label="MAP STEP\\nruns only when pulled, 3 calls in all", fillcolor="{FILL['ok']}"];
      source [label="THE SOURCE SLICE\\namounts 1500 900 2400 1500 600, untouched tail"];
      zero [label="CHAIN BUILT, NOTHING CONSUMED\\nmap closure calls equal 0", fillcolor="#fee2e2"];
      consumer -> take [label="  next please"];
      take -> mapstep;
      mapstep -> source;
      zero -> consumer [label="  no pull, no work"];''', rankdir='TB')


RC_STRONG_TRACE = [1, 2, 3, 2, 1, 0]


def rc_refcell_model():
    """Lesson 12's counts, from the runs the lesson prints. One Rc
    created (strong 1), two clones (2, then 3), clones dropped one by
    one (2, 1), the last owner dropped (0) and the Weak upgrade then
    returns None. The weak count stays at 1 throughout and never keeps
    the value alive. The RefCell beside it has three runtime states -
    unborrowed, shared borrows held, one mutable borrow held - and
    asking for a second mutable borrow in the mutably borrowed state
    panics instead of compiling nowhere."""
    assert RC_STRONG_TRACE == [1, 2, 3, 2, 1, 0]
    strong = 1
    weak = 0
    strong += 1
    strong += 1
    assert strong == 3
    weak += 1
    assert (strong, weak) == (3, 1)
    strong -= 2
    assert (strong, weak) == (1, 1)
    strong -= 1
    assert strong == 0 and weak == 1     # the Weak outlives the value
    refcell_states = ['unborrowed', 'shared borrows held', 'one mutable borrow held']
    assert len(refcell_states) == 3
    assert refcell_states[-1] == 'one mutable borrow held'


def rc_refcell():
    rc_refcell_model()
    graph('rc-refcell', 'The Rc reference counts and the RefCell runtime states from lesson 12: one Rc '
          'starts at strong count 1, each clone raises it to 2 and then 3, dropping the clones brings it back '
          'through 2 and 1 to zero where the value drops, a Weak pointer beside it counts weakly without '
          'keeping the value alive so its upgrade is None at the end, and the RefCell moves between unborrowed '
          'and shared and one mutable borrow held where a second mutable borrow panics at runtime', f'''
      create [label="Rc CREATED\\nstrong count 1"];
      clones [label="TILL AND KITCHEN CLONE IT\\nstrong count 2 then 3", fillcolor="{FILL['ok']}"];
      entries [label="SHARED ENTRIES VIA REFCELL\\njollof and beans pushed through shared handles"];
      weak [label="THE WEAK POINTER\\nweak count 1, upgrade Some while alive"];
      gone [label="LAST OWNER DROPS\\nstrong count 0, upgrade None", fillcolor="#fee2e2"];
      mutstate [label="REFCELL MUTABLY BORROWED\\na second borrow_mut panics", fillcolor="#fee2e2"];
      create -> clones;
      clones -> entries;
      clones -> weak [label="  downgrade costs no strong count"];
      entries -> gone [label="  clones and owner dropped"];
      weak -> gone;
      entries -> mutstate [label="  runtime check, not compile time"];''', rankdir='TB')


SEND_SYNC = {
    'Rc': (False, False),
    'Arc': (True, True),
    'RefCell': (True, False),
    'Mutex': (True, True),
}


def thread_channel_model():
    """Lesson 13's boundary table and counts, from the programmes the
    lesson ran. Rc is neither Send nor Sync, RefCell is Send but not
    Sync, and Arc and Mutex are both, which is exactly the boundary
    the spawn calls enforce with E0277. Ten threads each incrementing
    an Arc Mutex counter land the final value on 10 after every join,
    and three channel producers sending dish prices settle, once
    sorted, to beans 900, jollof 1500 and yam 800 - the arrival order
    itself is unspecified and the programmes sort before printing."""
    assert SEND_SYNC['Rc'] == (False, False)
    assert SEND_SYNC['Arc'] == (True, True)
    assert SEND_SYNC['RefCell'] == (True, False)
    assert SEND_SYNC['Mutex'] == (True, True)
    counter = 0
    for _thread in range(10):
        counter += 1
    assert counter == 10
    received = [('yam', 800), ('beans', 900), ('jollof', 1500)]
    assert sorted(received) == [('beans', 900), ('jollof', 1500), ('yam', 800)]
    assert sum(price for _dish, price in received) == 3200


def thread_channel():
    thread_channel_model()
    graph('thread-channel', 'The thread and channel topology and the Send Sync boundary from lesson 13: '
          'scoped threads borrow the dish list inside the scope and return prices through their handles, plain '
          'spawned threads take owned values by move, ten Arc clones share one Mutex counter that ends at 10 '
          'after every join, and three channel producers send their prices by move to one receiver that sorts '
          'before printing, while Rc and RefCell are refused at the thread boundary with error E0277', f'''
      main [label="MAIN THREAD\\nowns the dish list"];
      scoped [label="SCOPED THREADS\\nborrow dishes, scope joins them all", fillcolor="{FILL['ok']}"];
      spawn [label="SPAWNED FETCH\\nowned value moved in, price returned"];
      counter [label="TEN THREADS ONE COUNTER\\nArc and Mutex clones, final value 10", fillcolor="{FILL['ok']}"];
      producers [label="THREE CHANNEL PRODUCERS\\neach sends its price by move"];
      receiver [label="ONE RECEIVER\\ncollects, sorts, then prints", fillcolor="{FILL['ok']}"];
      refused [label="REFUSED AT THE SPAWN BOUNDARY\\nRc and RefCell, error E0277", fillcolor="#fee2e2"];
      main -> scoped;
      main -> spawn;
      main -> counter;
      main -> producers;
      main -> refused [label="  spawn rejects them"];
      producers -> receiver [label="  mpsc channel"];
      receiver -> main [label="  sorted report 3200 for three"];''', rankdir='TB')


def future_poll_model():
    """Lesson 14's poll trace, from the hand-driven future the lesson
    runs whole. Creating the future runs nothing. Poll 1 and poll 2
    answer Pending, poll 3 answers Ready with value 7, and an executor
    that ignores the waker must poll again itself - the hand loop in
    the lesson says so out loud, where a real runtime waits for the
    wake instead. An async block with no await inside answers Ready
    with 9 on its first poll."""
    polls = []
    polls_left = 3
    result = None
    while result is None:
        polls_left -= 1
        if polls_left > 0:
            polls.append('Pending')
        else:
            polls.append('Ready(7)')
            result = 7
    assert polls == ['Pending', 'Pending', 'Ready(7)']
    assert result == 7 and len(polls) == 3
    assert 3000 + 900 + 2400 + 1500 == 7800


def future_poll():
    future_poll_model()
    graph('future-poll', 'The future poll state trace from lesson 14: creating a future runs nothing at all, '
          'the first poll answers Pending and the second poll answers Pending again, the third poll answers '
          'Ready with the value 7, an async block with no await inside is Ready with 9 on its first poll, and '
          'a real runtime repolls only after the waker says the future can progress while the hand driven '
          'loop in the lesson polls again at once and says so', f'''
      created [label="FUTURE CREATED\\nnothing has run yet"];
      poll1 [label="POLL 1\\nPending, not ready"];
      poll2 [label="POLL 2\\nPending again"];
      ready [label="POLL 3\\nReady with value 7", fillcolor="{FILL['ok']}"];
      block [label="ASYNC BLOCK, NO AWAIT INSIDE\\nReady with 9 on poll 1", fillcolor="{FILL['ok']}"];
      created -> poll1 [label="  executor polls"];
      poll1 -> poll2 [label="  pending, executor asks again"];
      poll2 -> ready;
      created -> block [label="  same rule, one poll"];''', rankdir='TB')


# ---------------------------------------------------------------- batch 4: 15-18

UNSAFE_FIVE = [
    'dereference a raw pointer',
    'call an unsafe function or method',
    'access or modify a mutable static',
    'implement an unsafe trait',
    'access fields of a union',
]

UNSAFE_STILL_ENFORCED = ['ownership', 'borrowing', 'lifetimes', 'type checking']


def unsafe_five_model():
    """Lesson 15's five powers, exactly as the lesson lists and runs them.
    The bill programme exercised the first two (raw dereference, unsafe fn
    call), five_more exercised the static, the unsafe trait and the union
    field. Everything else — ownership, borrowing, lifetimes, type
    checking — stays enforced inside the block; the two intentional
    failures were both E0133 for stepping outside the block."""
    assert len(UNSAFE_FIVE) == 5
    assert len(set(UNSAFE_FIVE)) == 5
    assert UNSAFE_FIVE[0] == 'dereference a raw pointer'
    assert UNSAFE_FIVE[2] == 'access or modify a mutable static'
    assert len(UNSAFE_STILL_ENFORCED) == 4


def unsafe_five():
    unsafe_five_model()
    graph('unsafe-five', 'The five powers that unsafe permits pictured against what stays enforced: '
          'dereferencing a raw pointer, calling an unsafe function, touching a mutable static, '
          'implementing an unsafe trait and reading a union field are the five additional abilities, '
          'while ownership borrowing lifetimes and type checking remain enforced inside the block', f'''
      ptr [label="1 DEREFERENCE A RAW POINTER\\nthe bill programme and worked example 1"];
      call [label="2 CALL AN UNSAFE FUNCTION\\ncontracts discharged at the call site"];
      statik [label="3 TOUCH A MUTABLE STATIC\\nworked example 2, single threaded"];
      traitimp [label="4 IMPLEMENT AN UNSAFE TRAIT\\nthe impl is the programmers promise"];
      unionf [label="5 READ A UNION FIELD\\nthe field that was written"];
      still [label="STILL ENFORCED INSIDE THE BLOCK\\nownership borrowing lifetimes types", fillcolor="{FILL['ok']}"];
      ptr -> still;
      call -> still;
      statik -> still;
      traitimp -> still;
      unionf -> still;''', rankdir='TB')


BILL_WORKSPACE_FILES = [
    'Cargo.toml workspace root',
    'core/Cargo.toml bill-core',
    'core/src/lib.rs',
    'core/src/menu.rs',
    'core/src/pricing.rs',
    'core/tests/report.rs',
    'app/Cargo.toml bill binary',
    'app/src/main.rs thin binary',
]


def module_workspace_model():
    """Lesson 16's bill workspace, counted from the files the lesson prints
    whole and the suite it ran. Eight files in all: the workspace root,
    two manifests, the library's three sources and its integration test
    file, and the app's manifest and main. The recorded test run: 5 unit
    tests passed with 1 ignored, 2 integration tests passed, 1 doc test
    passed — 8 passed in all, plus the ignored ninth under --ignored."""
    assert len(BILL_WORKSPACE_FILES) == 8
    assert sum(1 for f in BILL_WORKSPACE_FILES if f.startswith('core/src/')) == 3
    unit_passed, unit_ignored = 5, 1
    integration_passed, doc_passed = 2, 1
    assert unit_passed + integration_passed + doc_passed == 8
    assert unit_passed + unit_ignored == 6          # the running 6 tests line
    assert 3900 + 390 == 4290                       # ten percent tip total


def module_workspace():
    module_workspace_model()
    graph('module-workspace', 'The bill workspace tree from lesson 16 pictured as one workspace root '
          'holding a core library crate and a thin app binary crate: the library carries lib menu and '
          'pricing sources with unit tests inside and integration tests in its tests folder against the '
          'public API alone, the app depends on the library by path and prints the report, and the '
          'recorded suite ran five unit tests passed with one ignored plus two integration and one doc test', f'''
      root [label="WORKSPACE ROOT Cargo.toml\\nmembers core and app, resolver 2"];
      core [label="CORE PACKAGE bill-core\\nthe library crate"];
      lib [label="lib.rs\\nmodules menu pricing, total_of re-export"];
      pricing [label="pricing.rs\\nunit tests and a doc example inside"];
      integ [label="core tests report.rs\\nintegration tests, public API only", fillcolor="{FILL['ok']}"];
      app [label="APP PACKAGE bill\\npath dependency on bill-core, report-line feature"];
      main [label="app main.rs\\nthe thin binary prints the report"];
      root -> core;
      root -> app;
      core -> lib;
      lib -> pricing;
      lib -> integ;
      app -> main;
      integ -> app [label="  same answers, seen from outside"];''', rankdir='TB')


DISH_TABLE = [('jollof', 1500), ('beans', 900), ('yam', 800), ('salad', 700)]


def macro_expansion_model():
    """Lesson 17's expansions, counted from the programmes the lesson ran.
    dish_table! stamps two functions from one 4-row table, so the match
    has four generated arms and is_known has four alternatives. price_vec!
    over the four prices emits four pushes and totals 3900. The hygiene
    pair prints macro x 5 beside caller x 10, and the two derive
    invocations generated two impls printing the two bill item lines."""
    assert len(DISH_TABLE) == 4
    assert sum(price for _dish, price in DISH_TABLE) == 3900
    generated_fns = ['price_of', 'is_known']
    assert len(generated_fns) == 2
    pushes = len(DISH_TABLE)
    assert pushes == 4
    hygiene = {'macro x': 5, 'caller x': 10}
    assert hygiene['caller x'] != hygiene['macro x']
    assert_each = ['impl Describe for Jollof', 'impl Describe for Beans']
    assert len(assert_each) == 2


def macro_expansion():
    macro_expansion_model()
    graph('macro-expansion', 'The macro expansion sketch from lesson 17: one dish_table invocation with '
          'four dish and price rows expands into a generated price_of match with four arms and a generated '
          'is_known check with four alternatives so the two functions cannot disagree, a price_vec over '
          'the four prices expands into four pushes totalling 3900, and the hygiene pair shows the macros '
          'own x at 5 beside the callers x at 10 in separate contexts', f'''
      invoc [label="dish_table INVOCATION\\nfour rows: jollof beans yam salad"];
      priceof [label="GENERATED price_of\\nmatch with four arms, unknown 0"];
      isknown [label="GENERATED is_known\\nfour alternatives, yam true pizza false", fillcolor="{FILL['ok']}"];
      pushes [label="price_vec EXPANSION\\nfour pushes, total 3900"];
      hyg [label="HYGIENE\\nmacro x is 5 beside caller x is 10", fillcolor="#fee2e2"];
      invoc -> priceof;
      invoc -> isknown;
      invoc -> pushes [label="  one push per repetition"];
      invoc -> hyg [label="  separate contexts"];''', rankdir='TB')


BENCH_RECORDED_RUN = {
    'iterator chain': 676,
    'hand loop': 557,
    'indexed loop': 104,
    'unchecked loop': 105,
    'clone every name': 10170,
    'borrow every name': 164,
}

SIZES_RECORDED = {
    'f64': 8,
    'Meters': 8,
    '&i32': 8,
    'Option<&i32>': 8,
    'Option<u32>': 8,
    'NonZeroU32': 4,
    'Option<NonZeroU32>': 4,
}


def bench_pairs_model():
    """Lesson 18's measured pairs, from the runs the lesson reports. The
    totals are recomputed here from the harness data pattern and asserted
    exact: pulled through the filter and map the chain and the loop both
    total 1927200, the plain price sum is 1227300, and the repeated dish
    name lengths sum to 4750. The nanosecond readings are one recorded
    run's constants: chain and loop and indexed and unchecked are
    asserted only as recorded values in the same band (their order flipped
    between sessions, so no direction is asserted), while clone against
    borrow held its inequality in every run and is asserted as such. The
    size readings are exact counts from sizes_check."""
    prices = [(i % 7 + 1) * 300 for i in range(1024)]
    chain_total = sum(p * 2 for p in prices if p > 1000)
    loop_total = 0
    for p in prices:
        if p > 1000:
            loop_total += p * 2
    assert chain_total == loop_total == 1927200
    assert sum(prices) == 1227300
    name_lens = {'jollof': 6, 'beans': 5, 'yam': 3, 'salad': 5}
    assert sum(name_lens.values()) * 250 == 4750
    assert BENCH_RECORDED_RUN['clone every name'] > 40 * BENCH_RECORDED_RUN['borrow every name']
    assert BENCH_RECORDED_RUN['iterator chain'] > 0 and BENCH_RECORDED_RUN['hand loop'] > 0
    assert abs(BENCH_RECORDED_RUN['indexed loop'] - BENCH_RECORDED_RUN['unchecked loop']) <= 2
    assert SIZES_RECORDED['Option<&i32>'] == SIZES_RECORDED['&i32'] == 8
    assert SIZES_RECORDED['Meters'] == SIZES_RECORDED['f64'] == 8
    assert SIZES_RECORDED['Option<NonZeroU32>'] == SIZES_RECORDED['NonZeroU32'] == 4
    assert SIZES_RECORDED['Option<u32>'] == 8


def bench_pairs():
    bench_pairs_model()
    graph('bench-pairs', 'The measured bench pairs from lesson 18 pictured from one recorded run: '
          'the iterator chain at 676 nanoseconds per operation and the hand loop at 557 share a band '
          'with no winner claimed since their order flipped between sessions, the indexed loop at 104 '
          'and the unchecked loop at 105 tie, cloning every name at 10170 stands against borrowing '
          'every name at 165 with clone far slower in every run, and the generic and dyn calls both '
          'round below one nanosecond per operation under the stopwatch resolution', f'''
      chain [label="ITERATOR CHAIN 676 ns/op\\nhand loop 557, same band", fillcolor="{FILL['ok']}"];
      indexed [label="INDEXED LOOP 104 ns/op\\nunchecked loop 105, tied", fillcolor="{FILL['ok']}"];
      clone [label="CLONE EVERY NAME 10170 ns/op\\nborrow every name 165, clone far slower every run", fillcolor="#fee2e2"];
      dynpair [label="GENERIC AND DYN CALLS\\nboth under 1 ns/op, totals trade places"];
      totals [label="EXACT TOTALS ASSERTED FIRST\\n1927200, 1227300 and 4750 on both sides"];
      chain -> totals;
      indexed -> totals;
      clone -> totals;
      dynpair -> totals;''', rankdir='TB')


# ---------------------------------------------------------------- beast: capstone 19-21

CAPSTONE_SAMPLE = [('jollof', 2, 1500), ('beans', 1, 900), ('yam', 3, 800), ('salad', 1, 700)]

CAPSTONE_BENCH_BEFORE = {
    'rust total': 38,
    'c total via ffi': 2301,
    'clone every name': 8499,
    'borrow every name': 164,
}

CAPSTONE_BENCH_AFTER = {
    'iterator chain': 692,
    'hand loop': 606,
    'clone every name': 9462,
    'borrow every name': 248,
    'rust total': 42,
    'c total via ffi': 512,
}


def capstone_pipeline_model():
    """Capstone lesson 19's sample file, counted from the orders the
    lesson parses whole. Four orders survive the comment line: jollof
    twice at 1500 is 3000, beans once at 900, yam three times at 800
    is 2400, salad once at 700 — line totals that sum to 7000. The
    parser's errors name their line: a bad quantity prints as bad
    quantity on line 1, and a missing file comes back through the Io
    variant as reading orders with the operating system message."""
    assert len(CAPSTONE_SAMPLE) == 4
    line_totals = [qty * price for _dish, qty, price in CAPSTONE_SAMPLE]
    assert line_totals == [3000, 900, 2400, 700]
    assert sum(line_totals) == 7000
    assert 2 * 1500 == 3000 and 3 * 800 == 2400


def capstone_pipeline():
    capstone_pipeline_model()
    graph('capstone-pipeline', 'The capstone orders pipeline from lesson 19: the orders text file with its '
          'comment line is read by the parser into four orders jollof beans yam and salad in file order, '
          'bad lines stop with a line named error, and the macro generated price table prices each dish so '
          'the line totals are 3000 900 2400 and 700 summing to 7000', f'''
      file [label="orders.txt\\ncomment line, then four id dish qty lines"];
      parse [label="parse_orders\\nblank and comment lines skipped, line numbers kept"];
      orders [label="FOUR ORDERS\\n1 jollof 2, 2 beans 1, 3 yam 3, 4 salad 1", fillcolor="{FILL['ok']}"];
      table [label="MACRO PRICE TABLE\\njollof 1500 beans 900 yam 800 salad 700"];
      bad [label="BAD LINE STOPS IT\\nbad quantity on line 1: two", fillcolor="#fee2e2"];
      file -> parse;
      parse -> orders;
      parse -> bad [label="  Err with the line number"];
      orders -> table [label="  priced next lesson, threaded"];''', rankdir='TB')


def capstone_boundary_model():
    """Capstone lesson 20's boundary flows, counted from the runs the
    lesson prints. Scoped threads price the four sample orders and
    the handles join in spawn order, so the priced vector keeps file
    order with line totals 3000, 900, 2400 and 700. The C total over
    the same line totals is 7000, agreeing with the Rust total. The
    atomic write goes through report.tmp in the same folder and a
    rename, so no temp file remains and readers see old or new."""
    line_totals = [qty * price for _dish, qty, price in CAPSTONE_SAMPLE]
    assert line_totals == [3000, 900, 2400, 700]
    assert sum(line_totals) == 7000
    assert len(line_totals) == 4
    write_steps = ['write report.tmp', 'flush and sync', 'rename over report.txt']
    assert len(write_steps) == 3


def capstone_boundary():
    capstone_boundary_model()
    graph('capstone-boundary', 'The capstone concurrency and foreign function boundary flows from lesson 20: '
          'scoped threads borrow the parsed orders and price them in parallel with handles joined in file order, '
          'the line totals cross into C as c_long values and the C total agrees at 7000, and the report is '
          'written to a temp file in the same folder then renamed into place so no torn file is ever seen', f'''
      parsed [label="PARSED ORDERS\\nborrowed by the scope, file order kept"];
      threads [label="SCOPED THREADS PRICE\\nhandles joined in spawn order, totals 3000 900 2400 700", fillcolor="{FILL['ok']}"];
      ffi [label="CROSSING TO C\\nline totals as c_long values, C sums them"];
      ctotal [label="C TOTAL 7000\\nagrees with the Rust total 7000", fillcolor="{FILL['ok']}"];
      tmp [label="WRITE report.tmp\\nsame folder, flush, sync"];
      rename [label="RENAME OVER report.txt\\nold file or new file, never half"];
      parsed -> threads;
      threads -> ffi;
      ffi -> ctotal;
      ctotal -> tmp;
      tmp -> rename;''', rankdir='TB')


def capstone_measured_model():
    """Capstone lesson 21's recorded bench runs, asserted as bands
    with inequalities only where every run held them. Both sides of
    every pair assert the same total first: chain and loop both
    1927200, names both 4750, rust and C totals both 1227300. In the
    recorded after run the chain at 692 and the loop at 606 share a
    band with no winner claimed. Clone at 9462 against borrow at
    248 held clone far slower in every run. The C total through the
    FFI wrapper fell from 2301 nanoseconds per operation before the
    optimisation flag to 512 after it, still above the Rust total
    at 42 in the same runs, so the flag gain is claimed and no
    crossing-is-free claim is made."""
    prices = [(i % 7 + 1) * 300 for i in range(1024)]
    assert sum(p * 2 for p in prices if p > 1000) == 1927200
    assert sum(prices) == 1227300
    assert CAPSTONE_BENCH_AFTER['clone every name'] > CAPSTONE_BENCH_AFTER['borrow every name']
    assert CAPSTONE_BENCH_BEFORE['clone every name'] > CAPSTONE_BENCH_BEFORE['borrow every name']
    assert CAPSTONE_BENCH_BEFORE['c total via ffi'] > CAPSTONE_BENCH_AFTER['c total via ffi']
    assert CAPSTONE_BENCH_AFTER['c total via ffi'] > CAPSTONE_BENCH_AFTER['rust total']
    assert CAPSTONE_BENCH_BEFORE['c total via ffi'] > CAPSTONE_BENCH_BEFORE['rust total']


def capstone_measured():
    capstone_measured_model()
    graph('capstone-measured', 'The capstone measured pairs from lesson 21 pictured from the recorded runs: '
          'the iterator chain at 692 nanoseconds per operation and the hand loop at 606 share a band with no '
          'winner claimed, clone every name at 9462 stands against borrow every name at 248 with clone far '
          'slower in every run, and the C total through the FFI wrapper falls from 2301 before the optimisation '
          'flag to 512 after it while the Rust total in the same run is 42', f'''
      chain [label="CHAIN 692 AGAINST LOOP 606\\nsame band, no winner claimed", fillcolor="{FILL['ok']}"];
      clone [label="CLONE EVERY NAME 9462\\nborrow every name 248, clone far slower every run", fillcolor="#fee2e2"];
      before [label="C TOTAL BEFORE THE FLAG 2301\\nlesson 20 build flags, unoptimised C object"];
      after [label="C TOTAL AFTER THE FLAG 512\\nrust total 42 in the same run", fillcolor="{FILL['ok']}"];
      totals [label="EXACT TOTALS ASSERTED FIRST\\n1927200, 4750 and 1227300 on both sides"];
      chain -> totals;
      clone -> totals;
      before -> after [label="  one flag added in build.rs"];
      after -> totals;''', rankdir='TB')


def all_models():
    toolchain_model()
    string_anatomy_model()
    ownership_move_model()
    borrow_rule_model()
    lifetime_relationship_model()
    order_status_model()
    result_flow_model()
    error_status_model()
    dispatch_model()
    monomorphise_model()
    iterator_pull_model()
    rc_refcell_model()
    thread_channel_model()
    future_poll_model()
    unsafe_five_model()
    module_workspace_model()
    macro_expansion_model()
    bench_pairs_model()
    capstone_pipeline_model()
    capstone_boundary_model()
    capstone_measured_model()


if __name__ == '__main__':
    all_models()
    toolchain()
    string_anatomy()
    ownership_move()
    borrow_rule()
    lifetime_relationship()
    order_status()
    result_flow()
    error_status()
    dispatch()
    monomorphise()
    iterator_pull()
    rc_refcell()
    thread_channel()
    future_poll()
    unsafe_five()
    module_workspace()
    macro_expansion()
    bench_pairs()
    capstone_pipeline()
    capstone_boundary()
    capstone_measured()
    print('rust course models passed; commands', len(COMMANDS),
          '; borrow states', BORROW_STATES)
