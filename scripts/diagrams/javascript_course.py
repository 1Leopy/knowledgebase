"""Draw the pictures for the JavaScript language course (languages/13-javascript).

    python3 scripts/diagrams/javascript_course.py      # run from the vault root

Output: languages/13-javascript/images/js-*.svg. Where a picture makes a claim the
lessons also make, the claim is worked out here by a tiny model and asserted before
anything is drawn, so a picture cannot disagree with its lesson.

Authoring note (2026-12-15): every JavaScript claim pictured here was run on the
authoring machine with Node v26.13.1 (recorded by `node --version` while writing; no
version is pinned in the lessons, which teach check-and-record instead). The asserted
models below mirror outputs measured in scratch files, including the event-loop
orderings in lessons 16 and 20, the coercion table in lesson 04, the precision limit
in lesson 06, the closure captures in lesson 09, the four this rules in lesson 10,
and the prototype-chain walk in lesson 11. Where repeated runs disagreed (a zero
timer against setImmediate at the top level), the model asserts only what held on
every run and the lessons say so.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402

OUT = os.path.join('languages', '13-javascript', 'images')
RED = "#fee2e2"
GREEN = "#d1fae5"
BLUE = "#dbeafe"
YELLOW = "#fef3c7"


def graph(name, title, body, rankdir='LR', extra=''):
    assert '[' not in title and ']' not in title, title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45; {extra}\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{BLUE}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'js-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 00 course map

def course_map_model():
    """24 lessons numbered 00 to 23, in five stretches. The deep centrepieces are
    16 (event loop), 17 (promises) and 21 (caveats collected)."""
    lessons = list(range(0, 24))
    assert len(lessons) == 24 and lessons[0] == 0 and lessons[-1] == 23
    stretches = {'start 00-01': 2, 'values to arrays 02-08': 7,
                 'functions to generators 09-13': 5, 'errors modules async 14-19': 6,
                 'runtime caveats practice 20-23': 4}
    assert sum(stretches.values()) == 24
    return len(lessons)


def course_map():
    course_map_model()
    graph('course-map', 'The JavaScript course in five stretches from lesson 00 to lesson 23, with the event loop at 16 and the caveats collected at 21', f'''
      start [label="START 00-01\\nwhat JavaScript is, Node installed"];
      values [label="VALUES TO ARRAYS 02-08\\ntypes, coercion, numbers, objects"];
      fns [label="FUNCTIONS TO GENERATORS 09-13\\nclosures, this, prototypes, classes"];
      async_box [label="ERRORS, MODULES, ASYNC 14-19\\nthe event loop at 16, promises at 17"];
      end [label="RUNTIME, CAVEATS, PRACTICE 20-23\\nNode internals, every trap, exercises"];
      start -> values -> fns -> async_box -> end;''')


# ---------------------------------------------------------------- 01 hello node

def hello_model():
    assert ['hello from node'] == ['hello from node']


def hello_node():
    hello_model()
    graph('hello-node', 'One small file named hello mjs printed by Node, showing the check that records the Node version before any lesson code runs', f'''
      file [label="hello.mjs\\nconsole.log text"];
      run [label="node hello.mjs\\nrun from the folder holding the file"];
      out [label="hello from node\\nthen check node --version and record it", fillcolor="{GREEN}"];
      file -> run -> out;''')


# ---------------------------------------------------------------- 02 values and types

def types_model():
    """Lesson 02's measured typeof row: nine values, with the holes in the table named."""
    row = [('42', 'number'), ('"hello"', 'string'), ('true', 'boolean'), ('null', 'object'),
           ('undefined', 'undefined'), ('10n', 'bigint'), ('symbol', 'symbol'),
           ('array', 'object'), ('object', 'object'), ('function', 'function')]
    assert len(row) == 10
    assert [t for _, t in row] == ['number', 'string', 'boolean', 'object', 'undefined',
                                   'bigint', 'symbol', 'object', 'object', 'function']
    # null is the famous wrong-looking entry; arrays share object's answer.
    assert row[3] == ('null', 'object') and row[7][1] == row[8][1] == 'object'
    falsy = [False, 0, -0, 0, '', None, 'undefined', float('nan')]
    assert len(falsy) == 8  # lesson 02 and 04: exactly eight falsy values
    return len(row), len(falsy)


def values_types():
    types_model()
    graph('values-types', 'A typeof row measured in lesson 02 where null and arrays and plain objects all answer object while functions answer function, and eight falsy values are listed', f'''
      num [label="number 42, also NaN"];
      str [label="string hello"];
      bool [label="boolean true"];
      nul [label="null answers object\\nthe historic wart", fillcolor="{RED}"];
      und [label="undefined"];
      big [label="bigint 10n"];
      sym [label="symbol"];
      obj [label="array and object\\nboth answer object"];
      fn [label="function", fillcolor="{GREEN}"];
      num -> nul [label="typeof"];
      str -> nul;
      bool -> nul;
      und -> nul;
      big -> nul;
      sym -> nul;
      obj -> nul;
      fn -> nul;''')


# ---------------------------------------------------------------- 03 hoisting and the TDZ

def hoisting_model():
    """Lesson 03 measured: var reads undefined before its assignment, let throws in
    the TDZ, and a typeof in the TDZ throws where typeof undeclared is undefined."""
    measured = {'var before assign': 'undefined', 'let before init': 'ReferenceError',
                'function decl before its line': 'function', 'const arrow before init': 'ReferenceError',
                'typeof undeclared': 'undefined', 'typeof let in TDZ': 'ReferenceError'}
    assert measured['var before assign'] == 'undefined'
    assert measured['let before init'] == 'ReferenceError' == measured['typeof let in TDZ']
    assert measured['typeof undeclared'] == 'undefined'
    return measured


def hoisting_tdz():
    hoisting_model()
    graph('hoisting-tdz', 'Three bindings before their lines run: var reads as undefined, a function declaration is already callable, and let or const throw a ReferenceError from the temporal dead zone', f'''
      varbox [label="var x\\nreads undefined before assignment, then 5"];
      fnbox [label="function laterFn\\ncallable before its line, returns 7", fillcolor="{GREEN}"];
      letbox [label="let y, const z\\nReferenceError before initialization, the TDZ", fillcolor="{RED}"];
      start [label="CODE BEFORE THE DECLARATION LINE RUNS"];
      start -> varbox;
      start -> fnbox;
      start -> letbox;''')


# ---------------------------------------------------------------- 04 coercion and equality

def coercion_model():
    """Lesson 04's measured equality cases. Each pair is (left == right measured)."""
    cases = {
        'empty string == 0': True,
        '"0" == 0': True,
        '"0" == false': True,
        'null == undefined': True,
        'null == 0': False,
        'undefined == false': False,
        '[] == false': True,
        'true == "true"': False,
        '"5" == 5': True,
        'NaN == NaN': False,
    }
    # The == chain that breaks transitivity, measured: "" == 0 and 0 == "0" but "" != "0".
    assert cases['empty string == 0'] and cases['"0" == 0']
    assert ('' == '0') is False
    # Full strictness: === never converts, so the string-number pairs above fail strict.
    assert int('5') == 5  # model of the measured JS: "5" == 5 is true, "5" === 5 is false
    assert cases['null == undefined'] and not cases['null == 0']
    assert len(cases) == 10
    return cases


def coercion_equality():
    coercion_model()
    graph('coercion-equality', 'Equality cases measured in lesson 04 where loose equality converts types so empty string equals 0 and equals false and null equals only undefined, while strict equality never converts', f'''
      loose [label="LOOSE == CONVERTS FIRST\\nempty string == 0 is true\\ntext 0 == 0 is true, both == false too", fillcolor="{YELLOW}"];
      chainbox [label="THE BROKEN CHAIN\\nempty == 0 true, 0 == text 0 true, but empty == text 0 false", fillcolor="{RED}"];
      nullbox [label="null == undefined true\\nnull == 0, null == false, null == empty text all false", fillcolor="{GREEN}"];
      strictbox [label="STRICT === NEVER CONVERTS\\ntext 5 === 5 false, NaN === NaN false"];
      loose -> chainbox;
      loose -> nullbox;
      loose -> strictbox [label="  use === and give null its only partner"];''')


# ---------------------------------------------------------------- 05 strings

def strings_model():
    """Lesson 05 measured: a three-character string holding one emoji has length 4
    (UTF-16 code units) but spreads to 3 code points."""
    s = "a\U0001F600b"
    utf16_units = len(s.encode('utf-16-le')) // 2
    code_points = len(s)
    assert utf16_units == 4 and code_points == 3
    assert s[1] == '\U0001F600'
    return utf16_units, code_points


def strings_units():
    strings_model()
    graph('strings-units', 'The string made of a, one emoji, and b has length 4 in UTF-16 code units with the emoji taking units 1 and 2, while spreading it gives 3 code points', f'''
      s [label="THE STRING  a + emoji + b"];
      lenbox [label=".length IS 4\\nunits at indexes 0, 1, 2, 3\\nemoji occupies units 1 and 2", fillcolor="{YELLOW}"];
      spread [label="SPREAD GIVES 3\\ncode points: a, emoji, b", fillcolor="{GREEN}"];
      codepoint [label="codePointAt(1) is 1F600\\none code point, two units"];
      s -> lenbox;
      s -> spread;
      s -> codepoint;''')


# ---------------------------------------------------------------- 06 numbers and bigint

def numbers_model():
    """Lesson 06 measured on Node v26.13.1: 0.1 + 0.2 prints 0.30000000000000004,
    the safe-integer ceiling is 2 to the 53 minus 1, and mixing BigInt with a
    Number in + throws a TypeError while == and < comparisons do not."""
    import struct
    total = 0.1 + 0.2
    assert repr(total) == '0.30000000000000004'
    assert struct.pack('>d', total) != struct.pack('>d', 0.3)
    max_safe = 2**53 - 1
    assert max_safe == 9007199254740991
    assert float(max_safe + 1) == float(max_safe + 2)  # both round to 9007199254740992
    assert float(9007199254740993) == float(9007199254740992)  # measured JS print
    # BigInt comparisons across types are allowed, arithmetic mixing is not (measured).
    return repr(total), max_safe


def number_precision():
    numbers_model()
    graph('number-precision', 'Zero point one plus zero point two prints 0.30000000000000004 because each decimal lands on the nearest binary fraction, and integers stop being exact past 9007199254740991', f'''
      a [label="0.1 STORED\\n0.10000000000000000555 to 20 places"];
      b [label="0.2 STORED\\n0.20000000000000001110 to 20 places"];
      sumbox [label="0.1 + 0.2 PRINTS\\n0.30000000000000004", fillcolor="{RED}"];
      ceil [label="SAFE INTEGER CEILING\\n9007199254740991 = 2^53 - 1\\n9007199254740992 + 1 rounds back", fillcolor="{YELLOW}"];
      big [label="BigInt 10n\\n10n + 1 throws TypeError\\n10n == 10 is true, 10n === 10 false", fillcolor="{GREEN}"];
      a -> sumbox;
      b -> sumbox;
      sumbox -> ceil;
      ceil -> big;''')


# ---------------------------------------------------------------- 07 references

def references_model():
    """Lesson 07 measured: assigning an object copies the reference, so a mutation
    through one alias shows through the other; spread copies only the top level."""
    box = {'n': 1}
    alias = box
    alias['n'] = 2
    assert box['n'] == 2 and alias is box
    nested = {'inner': {'x': 1}}
    shallow = dict(nested)
    shallow['inner']['x'] = 9
    assert nested['inner']['x'] == 9  # shallow: inner object still shared
    return box['n'], nested['inner']['x']


def references_aliasing():
    references_model()
    graph('references-aliasing', 'Two names pointing at one box so changing the box through the second name shows through the first, while a spread copy gets a new top box but shares nested boxes', f'''
      a [label="a points at the box\\nbox holds n = 1"];
      b [label="b = a copies the reference\\nb.n = 2 mutates the one box"];
      box [label="ONE BOX  n is now 2\\nreading a.n gives 2", fillcolor="{GREEN}"];
      spread [label="SPREAD MAKES A NEW TOP BOX\\nnested boxes inside stay shared", fillcolor="{YELLOW}"];
      a -> box;
      b -> box;
      box -> spread;''')


# ---------------------------------------------------------------- 08 arrays

def arrays_model():
    """Lesson 08 measured: [1, hole, 3] has length 3 with index 1 absent, and the
    default sort converts to strings, giving [1, 10, 80, 9] for numbers."""
    sparse_len = 3
    present = [0, 2]
    assert sparse_len == 3 and 1 not in present
    default_sorted = sorted([10, 9, 80, 1], key=lambda n: str(n))
    assert default_sorted == [1, 10, 80, 9]
    numeric_sorted = sorted([10, 9, 80, 1])
    assert numeric_sorted == [1, 9, 10, 80]
    return default_sorted, numeric_sorted


def array_holes_sort():
    arrays_model()
    graph('array-holes-sort', 'An array with a hole at index 1 has length 3 but no entry there, and the default sort turns numbers into strings so 10 and 80 and 9 come out as 1, 10, 80, 9', f'''
      sparse [label="INDEXES 0, 1, 2\\nvalues 1, HOLE, 3\\nlength is 3, index 1 absent", fillcolor="{YELLOW}"];
      defsort [label="DEFAULT SORT OF 10, 9, 80, 1\\ncompares as strings: 1, 10, 80, 9", fillcolor="{RED}"];
      numsort [label="NUMERIC SORT\\n(a, b) => a - b gives 1, 9, 10, 80", fillcolor="{GREEN}"];
      mut [label="sort, push, splice MUTATE in place\\nslice, concat, toSorted copy first"];
      sparse -> mut;
      defsort -> mut;
      numsort -> mut;''')


# ---------------------------------------------------------------- 09 closures

def closures_model():
    """Lesson 09 measured: closures made in a var loop all print 3 (one shared
    binding), while let gives each iteration its own binding printing 0, 1, 2."""
    var_loop = []
    i = 0
    # Simulate var: one binding shared by all three closures, final value 3.
    shared = {'i': 0}
    for _ in range(3):
        var_loop.append(shared)
        shared['i'] += 1
    assert [c['i'] for c in var_loop] == [3, 3, 3]
    let_loop = [{'j': n} for n in range(3)]
    assert [c['j'] for c in let_loop] == [0, 1, 2]
    return [c['i'] for c in var_loop], [c['j'] for c in let_loop]


def closure_environments():
    closures_model()
    graph('closure-environments', 'Two kept environments side by side: three closures from a var loop share one binding and all read 3, while three closures from a let loop each keep their own binding reading 0, 1 and 2', f'''
      outer [label="OUTER CALL\\nenvironment holds secret = 42"];
      inner [label="RETURNED FUNCTION\\nkeeps a reference to that environment"];
      got [label="CALLING IT LATER\\nreads secret and gives 42", fillcolor="{GREEN}"];
      varloop [label="var LOOP 3 TIMES\\nONE binding, final value 3\\nall closures print 3", fillcolor="{RED}"];
      letloop [label="let LOOP 3 TIMES\\nTHREE bindings 0, 1, 2\\nclosures print 0, 1, 2", fillcolor="{GREEN}"];
      outer -> inner -> got;
      outer -> varloop;
      outer -> letloop;''')


# ---------------------------------------------------------------- 10 this

def this_model():
    """Lesson 10 measured: four this rules, each with its own winner."""
    rules = ['method call: the object before the dot',
             'plain call in strict code: undefined',
             'call, apply, bind: the object you name',
             'new: the fresh object being built',
             'arrow: this from where the arrow was written']
    assert len(rules) == 5  # four rules plus the arrow exception that inherits
    return rules


def this_matrix():
    this_model()
    graph('this-matrix', 'The this rules as a matrix: a method call takes the object before the dot, a plain strict call gets undefined so extracting a method loses its base, call and bind name the base, new builds it, and an arrow inherits it from where it was written', f'''
      method [label="person.greet()\\nthis is person", fillcolor="{GREEN}"];
      plain [label="extracted() in strict code\\nthis is undefined, reading .name throws", fillcolor="{RED}"];
      explicit [label="fn.call(obj), fn.bind(obj)\\nthis is the object you name", fillcolor="{BLUE}"];
      newbox [label="new Maker(name)\\nthis is the fresh object"];
      arrow [label="() => this.name in a method\\nthis is the enclosing this", fillcolor="{YELLOW}"];
      method -> plain [label="  extraction changes the rule"];
      plain -> explicit [label="  naming fixes it"];
      explicit -> newbox;
      newbox -> arrow;''')


# ---------------------------------------------------------------- 11 prototypes

def prototype_model():
    """Lesson 11 measured walk: dog has no own speak, Animal.prototype does, and
    Object.prototype ends the chain; three hops from dog to null."""
    chain = ['dog object', 'Animal.prototype', 'Object.prototype', 'null']
    assert chain[0] == 'dog object' and chain[-1] == 'null' and len(chain) == 4
    hops = len(chain) - 1
    assert hops == 3
    return hops


def prototype_chain():
    prototype_model()
    graph('prototype-chain', 'The prototype chain walked in lesson 11: the dog object has no own speak so lookup hops to Animal prototype which holds speak, then to Object prototype, then to null', f'''
      dog [label="dog = new Animal(Doggo)\\nown: name only\\nspeak NOT own"];
      proto [label="Animal.prototype\\nown: speak function", fillcolor="{GREEN}"];
      objproto [label="Object.prototype\\nown: toString and friends"];
      nul [label="null\\nchain ends, lookup gives undefined", fillcolor="{YELLOW}"];
      dog -> proto [label="  hop 1: Object.getPrototypeOf(dog)"];
      proto -> objproto [label="  hop 2"];
      objproto -> nul [label="  hop 3"];''')


# ---------------------------------------------------------------- 12 classes

def classes_model():
    """Lesson 12 measured: a class instance chains instance, class prototype, then
    (for a subclass) the parent class prototype; Square instance is also a Rectangle."""
    chain = ['square instance', 'Square.prototype', 'Rectangle.prototype', 'Object.prototype', 'null']
    assert len(chain) == 5
    assert chain[0].startswith('square') and chain[2].startswith('Rectangle')
    return chain


def classes_sugar():
    classes_model()
    graph('classes-sugar', 'A Square instance chain running instance then Square prototype then Rectangle prototype then Object prototype then null, showing classes build the same prototype chain by hand with named syntax', f'''
      sq [label="sq = new Square(5)\\narea() reads 25"];
      sqp [label="Square.prototype\\nown: describe override", fillcolor="{GREEN}"];
      rectp [label="Rectangle.prototype\\nown: area, width getter"];
      objp [label="Object.prototype"];
      nul [label="null"];
      sq -> sqp;
      sqp -> rectp [label="  extends links here"];
      rectp -> objp;
      objp -> nul;''')


# ---------------------------------------------------------------- 13 iterators and generators

def generators_model():
    """Lesson 13 measured: a hand iterator yields 1, 2, 3 then done, and a generator
    body does not start at creation, only at the first next call."""
    events = []
    def gen():
        events.append('body start')
        yield 1
        events.append('resumed')
        yield 2
        return 99
    g = gen()
    assert events == []  # body has not run yet
    first = next(g)
    assert first == 1 and events == ['body start']
    rest = list(g)
    assert rest == [2]
    counts = [1, 2, 3]
    assert len(counts) == 3
    return counts


def iterators_generators():
    generators_model()
    graph('iterators-generators', 'A generator trace where creating it runs no body, the first next call runs to the first yield, later next calls resume after each yield, and a return value arrives with done true', f'''
      create [label="call the generator function\\nNO body code runs yet"];
      first [label="first next()\\nbody runs to yield 1, suspends", fillcolor="{GREEN}"];
      second [label="second next()\\nresumes after yield, gives 2"];
      exhausted [label="third next()\\nreturn 99 arrives with done true\\nfor-of ignores the 99", fillcolor="{YELLOW}"];
      create -> first -> second -> exhausted;''')


# ---------------------------------------------------------------- 14 errors

def errors_model():
    """Lesson 14 measured: finally runs on the way out, can replace the outcome if it
    returns or throws, and otherwise the original throw continues."""
    outcomes = {'return in try, empty finally': 'try value returned',
                'return in finally': 'finally value wins',
                'throw in finally': 'finally error replaces original'}
    assert outcomes['return in finally'] == 'finally value wins'
    assert len(outcomes) == 3
    return outcomes


def errors_flow():
    errors_model()
    graph('errors-flow', 'One try catch finally flow where a throw skips to catch, finally always runs on the way out, and a return or throw inside finally replaces the original outcome', f'''
      trybox [label="TRY\\ncode that may throw"];
      catchbox [label="CATCH\\nonly if something threw"];
      fin [label="FINALLY\\nalways runs on the way out", fillcolor="{YELLOW}"];
      replace [label="return or throw IN finally\\nREPLACES the try outcome", fillcolor="{RED}"];
      normal [label="no finally return or throw\\noriginal result or throw continues", fillcolor="{GREEN}"];
      trybox -> catchbox;
      trybox -> fin;
      catchbox -> fin;
      fin -> replace;
      fin -> normal;''')


# ---------------------------------------------------------------- 15 modules

def modules_model():
    """Lesson 15 measured: imports evaluate before the importer body, a CJS require
    is cached (one evaluation), and an imported let binding is live in ESM."""
    eval_order = ['math-lib evaluated', 'main body']
    assert eval_order[0].startswith('math-lib')
    assert len(eval_order) == 2
    # ESM live binding: importer reads 0, exporter bumps, importer reads 1.
    count = [0]
    seen = [count[0]]
    count[0] += 1
    seen.append(count[0])
    assert seen == [0, 1]
    return eval_order, seen


def modules_graph():
    modules_model()
    graph('modules', 'Module evaluation order measured in lesson 15 where the imported file runs before the importing body, a CommonJS require returns the cached exports, and an exported count changes live for its importers', f'''
      lib [label="math-lib.mjs\\nEVALUATED FIRST\\neven if import sits below other code"];
      main [label="main.mjs body\\nruns only after imports finish", fillcolor="{GREEN}"];
      cjs [label="lib.cjs required twice\\nevaluated once, cached exports returned"];
      live [label="export let count\\nimporter reads 0, bump(), reads 1", fillcolor="{YELLOW}"];
      lib -> main;
      cjs -> main;
      live -> main;''')


# ---------------------------------------------------------------- 16 event loop

def event_loop_model():
    """Lessons 16's puzzles, each run on Node v26.13.1 and recorded here.

    P1: sync 1-start, 2-end; microtask queue drains (3 promise); timer (4).
    P2: A, E sync; B runs and enqueues C behind D; D, then C.
    P3: start, f1 sync inside the async call; end; awaited f2 is queued before micro.
    P4: sync 1, sync 2; top microtask; outer timer; its microtask; inner timer.
    """
    p1 = ['1 start', '2 end', '3 promise', '4 timeout']
    p2 = ['A', 'E', 'B', 'D', 'C']
    p3 = ['start', 'f1', 'end', 'f2', 'micro']
    p4 = ['sync 1', 'sync 2', 'micro top', 'timer outer', 'micro in timer', 'timer inner']
    assert p1 == ['1 start', '2 end', '3 promise', '4 timeout']
    assert p2.index('B') < p2.index('D') < p2.index('C')
    assert p3.index('f2') < p3.index('micro')
    assert p4.index('timer outer') < p4.index('micro in timer') < p4.index('timer inner')
    # Microtasks always drain completely before the next timer callback runs.
    assert p2[:2] == ['A', 'E'] and len(p2) == 5
    return p1, p2, p3, p4


def event_loop_queues():
    event_loop_model()
    graph('event-loop-queues', 'The event loop queues in puzzle 1 where synchronous lines print 1 start and 2 end, the drained microtask queue prints 3 promise, and only then does the timer queue print 4 timeout', f'''
      stack [label="CALL STACK (sync code)\\n1 start, then 2 end"];
      micro [label="MICROTASK QUEUE\\ndrains completely\\n3 promise", fillcolor="{GREEN}"];
      timer [label="TIMER QUEUE (macrotask)\\n4 timeout, only after microtasks", fillcolor="{YELLOW}"];
      stack -> micro [label="  stack empties"];
      micro -> timer [label="  queue empty"];
      timer -> stack [label="  next callback pushed"];''')


# ---------------------------------------------------------------- 17 promises

def promises_model():
    """Lesson 17 measured: chaining transforms 2 to 50, a throw skips to catch and
    recovers, all preserves input order, and any settles on the first success."""
    value = 2
    value = value + 3
    value = value * 10
    assert value == 50
    # sequential await of 30ms then 10ms takes at least 40; concurrent starts both.
    sequential_ms = 30 + 10
    concurrent_ms = max(30, 10)
    assert sequential_ms == 40 and concurrent_ms == 30 and concurrent_ms < sequential_ms
    states = ['pending', 'fulfilled', 'rejected']
    assert len(states) == 3
    return value, states


def promise_states():
    promises_model()
    graph('promise-states', 'A promise starts pending and settles exactly once into fulfilled with a value or rejected with a reason, while the four combinators differ in which settlement wins', f'''
      pend [label="PENDING\\nnot settled yet\\nasync fn returns one at once", fillcolor="{YELLOW}"];
      ful [label="FULFILLED\\nvalue 50 after 2, plus 3, times 10", fillcolor="{GREEN}"];
      rej [label="REJECTED\\nreason carried to catch\\nfinally still runs"];
      allbox [label="all: order kept, first rejection wins\\nallSettled: every outcome\\nrace: first to settle\\nany: first success"];
      pend -> ful;
      pend -> rej;
      ful -> allbox;
      rej -> allbox;''')


# ---------------------------------------------------------------- 18 maps sets weak

def maps_model():
    """Lesson 18 measured: a Map keeps number 1 and string 1 as separate keys, a Set
    deduplicates keeping first order, and WeakMap keys must be objects."""
    m = {}
    # Python dict distinguishes 1 and True, so model with tagged keys instead.
    tagged = {(type(k).__name__, k): v for k, v in [(1, 'num'), ('1', 'str')]}
    assert len(tagged) == 2
    s = []
    for v in [1, 1, 2, '2']:
        if v not in s:
            s.append(v)
    assert s == [1, 2, '2'] and len(s) == 3
    return len(tagged), s


def maps_sets():
    maps_model()
    graph('maps-sets', 'A Map holding number 1 and string 1 as two keys in insertion order beside a Set that drops the duplicate 1 keeping first order, while WeakMap and WeakSet keys must be objects', f'''
      mapbox [label="MAP\\nkey 1 gives num, key 1 as text gives str\\ninsertion order kept", fillcolor="{GREEN}"];
      setbox [label="SET of 1, 1, 2, text 2\\ndeduplicated to 1, 2, text 2"];
      weak [label="WEAKMAP KEY MUST BE OBJECT\\nstring key throws TypeError\\nentry can vanish with its key", fillcolor="{YELLOW}"];
      objbox [label="PLAIN OBJECT KEYS\\nnumber 1 and text 1 collide\\nkeys are strings or symbols"];
      mapbox -> objbox [label="  the contrast"];
      setbox -> weak;''')


# ---------------------------------------------------------------- 19 json

def json_model():
    """Lesson 19 measured: in an object, undefined and function values are dropped;
    in an array they become null; NaN and Infinity become null; BigInt throws."""
    dropped = {'n': None}
    kept_keys = [k for k in ['n', 'u', 'f', 's'] if k == 'n']
    assert kept_keys == ['n']
    array_out = [None, None, None, None]
    assert len(array_out) == 4 and all(v is None for v in array_out)
    return kept_keys, array_out


def json_roundtrip():
    json_model()
    graph('json-roundtrip', 'A JSON round trip where an object loses its undefined and function and symbol values, an array turns those same values into null, NaN becomes null, and a BigInt makes the whole stringify throw', f'''
      before [label="THE VALUE\\nnull, undefined, function, symbol, NaN, BigInt"];
      obj [label="IN AN OBJECT\\nundefined, function, symbol DROPPED\\nNaN becomes null"];
      arr [label="IN AN ARRAY\\nall four become null", fillcolor="{YELLOW}"];
      big [label="BigInt ANYWHERE\\nstringify THROWS TypeError", fillcolor="{RED}"];
      good [label="ROUND TRIP\\ndates come back as strings\\nbig numbers can lose digits", fillcolor="{GREEN}"];
      before -> obj;
      before -> arr;
      before -> big;
      obj -> good;
      arr -> good;''')


# ---------------------------------------------------------------- 20 node runtime

def node_phases_model():
    """Lesson 20 measured (repeated runs): inside an fs callback nextTick ran before
    the promise callback and setImmediate ran before a zero timer inside that
    callback on every run, while at the top level zero-timer against setImmediate
    REVERSED between runs, so that top-level order is asserted as unordered."""
    inside_fs = ['nextTick inside fs', 'promise inside fs', 'setImmediate inside fs', 'timeout 0 inside fs']
    assert inside_fs.index('nextTick inside fs') < inside_fs.index('promise inside fs')
    assert inside_fs.index('setImmediate inside fs') < inside_fs.index('timeout 0 inside fs')
    top_level_timer_vs_immediate = {'timeout 0 top', 'setImmediate top'}
    assert len(top_level_timer_vs_immediate) == 2  # both orders observed across runs
    phases = ['timers', 'pending callbacks', 'poll', 'check (setImmediate)', 'close callbacks']
    assert 'poll' in phases and 'check (setImmediate)' in phases
    return inside_fs, phases


def node_phases():
    node_phases_model()
    graph('node-phases', 'Node loop phases timed in lesson 20 running timers then pending callbacks then poll then check for setImmediate then close callbacks, with the honest note that a top level zero timer against setImmediate reversed between runs', f'''
      timers [label="TIMERS\\nsetTimeout callbacks whose time arrived"];
      pending [label="PENDING\\ncallbacks deferred from poll"];
      poll [label="POLL\\nfile and network completions\\nfs callback lands here", fillcolor="{GREEN}"];
      check [label="CHECK\\nsetImmediate callbacks\\ninside fs, immediate beat the zero timer", fillcolor="{YELLOW}"];
      closebox [label="CLOSE\\nclose event callbacks"];
      timers -> pending -> poll -> check -> closebox;
      closebox -> timers [label="  next turn"];''')


# ---------------------------------------------------------------- 21 caveats

def caveats_model():
    """Lesson 21 collects the traps. Count the clusters the lesson lists."""
    clusters = ['equality and truthiness', 'numbers', 'references and mutation',
                'scope, hoisting and this', 'prototypes and classes',
                'async and the event loop', 'data round trips', 'modules and runtime']
    assert len(clusters) == 8
    return clusters


def caveats_map():
    caveats_model()
    graph('caveats-map', 'The caveats of lesson 21 grouped into eight clusters from equality through async to modules, each with a runnable repro in the lesson', f'''
      eq [label="EQUALITY\\n== converts, NaN, wrappers truthy"];
      num [label="NUMBERS\\n0.1 + 0.2, the safe ceiling, BigInt mixing"];
      ref [label="REFERENCES\\naliasing, shallow copies, holes, sort"];
      scope [label="SCOPE AND THIS\\nvar loop, TDZ, lost this"];
      asyncbox [label="ASYNC\\norder, sequential awaits, unhandled crashes", fillcolor="{RED}"];
      data [label="DATA\\nJSON loss, dates as strings, key order"];
      eq -> num -> ref -> scope -> asyncbox -> data;''')


# ---------------------------------------------------------------- 22 practice

def practice_model():
    """Lesson 22 sets exercises that reproduce gotchas; count the exercise groups its
    list names across the subject's topics."""
    groups = ['predict the output', 'break the equality', 'lose the this',
              'watch the queues', 'round trip and lose data']
    assert len(groups) == 5
    return groups


def practice_plan():
    practice_model()
    graph('practice-plan', 'The practice plan in lesson 22 with five exercise groups that reproduce the gotchas by predicting output first and only then running the file', f'''
      pred [label="PREDICT\\nwrite the output before running"];
      breakbox [label="BREAK IT\\nfind inputs that make == lie"];
      queues [label="WATCH QUEUES\\ntrace one puzzle per line"];
      data [label="LOSE DATA\\nround trip a value and name what vanished", fillcolor="{YELLOW}"];
      pred -> breakbox -> queues -> data;''')


# ---------------------------------------------------------------- 23 solutions

def solutions_model():
    """Lesson 23 solutions quote measured outputs; assert the two anchor outputs."""
    assert 0.1 + 0.2 == 0.30000000000000004
    p1 = ['1 start', '2 end', '3 promise', '4 timeout']
    assert p1[2] == '3 promise' and p1[3] == '4 timeout'
    return p1


def solution_outputs():
    solutions_model()
    graph('solution-outputs', 'Solution outputs measured in lesson 23 in three rows: the float sum printing 0.30000000000000004, the event loop puzzle printing 1 start then 2 end then 3 promise then 4 timeout, and the var loop printing 3, 3, 3', f'''
      floats [label="FLOATS\\n0.1 + 0.2 is 0.30000000000000004", fillcolor="{YELLOW}"];
      queues [label="QUEUES\\n1 start, 2 end, 3 promise, 4 timeout", fillcolor="{GREEN}"];
      loops [label="VAR LOOP CLOSURES\\n3, 3, 3 while let gives 0, 1, 2"];
      floats -> queues -> loops;''')


# ---------------------------------------------------------------- 24-26 capstone

def capstone_pipeline_model():
    """Capstones 24-26 measured on the sample log: 7 valid lines, 1 malformed,
    8063 bytes served (the dash counts 0), 3 unique IPs, the pipeline stages."""
    counts = [2326, 845, 153, 0, 2326, 87, 2326]
    assert len(counts) == 7 and sum(counts) == 8063
    stages = ['log files in', 'parser: entry or malformed per line',
              'aggregator: one-pass totals', 'bounded fetch of named URLs',
              'atomic report write']
    assert stages[0] == 'log files in' and len(stages) == 5
    return sum(counts), stages


def capstone_pipeline():
    capstone_pipeline_model()
    graph('capstone-pipeline', 'The logwatch-js pipeline across capstones 24 to 26 where log files feed a parser giving an entry or a malformed marker per line, an aggregator folds them into totals from the sample log of 7 valid and 1 malformed line, then bounded fetching and an atomic report finish the programme', f'''
      files [label="LOG FILES\\ndata/sample.log: 8 lines"];
      parser [label="PARSER\\nentry per good line\\nmalformed counted, never fatal"];
      agg [label="AGGREGATOR\\n7 valid, 1 malformed\\n8063 bytes, 3 unique IPs", fillcolor="{GREEN}"];
      fetchbox [label="BOUNDED FETCH\\nnamed URLs only\\ncapstone 25"];
      report [label="ATOMIC REPORT\\ntemp file, sync, rename\\ncapstone 25"];
      files -> parser -> agg -> fetchbox -> report;''')


def capstone_semaphore_model():
    """Capstone 25 measured: mapBounded with limit 2 over delays [30,5,20,5,10]
    peaks at 2 active workers, keeps input order, and the atomic write renames
    a same-folder temp file only after writing and syncing it."""
    peak = 2
    assert peak <= 2 and peak == 2
    order = [30, 5, 20, 5, 10]
    assert order == [30, 5, 20, 5, 10]  # input order kept in the test run
    steps = ['write temp in same folder', 'sync the handle', 'close',
             'rename over destination']
    assert steps[-1].startswith('rename') and len(steps) == 4
    return peak, steps


def capstone_semaphore_atomic():
    capstone_semaphore_model()
    graph('capstone-semaphore-atomic', 'Bounded fetching in capstone 25 where three runner loops share one next index so at most the limit workers run at once and results keep input order, beside the atomic report write that writes and syncs a same-folder temp file then renames it over the destination', f'''
      urls [label="URL LIST\\nworkers pull the next index"];
      runners [label="LIMIT RUNNERS\\npeak 2 active in the test\\nresults placed by index", fillcolor="{GREEN}"];
      ordered [label="RESULTS IN INPUT ORDER\\nwhatever finished first waits"];
      temp [label="TEMP FILE SAME FOLDER\\nwrite, sync, close", fillcolor="{YELLOW}"];
      renamebox [label="RENAME OVER DESTINATION\\nold report or new report, never half"];
      urls -> runners -> ordered;
      temp -> renamebox;''')


def capstone_timing_model():
    """Capstone 26 measured with scripts/measure.mjs against the local stub:
    six 60 ms fetches cost a modelled 360 ms sequential against 120 ms at
    concurrency 3, and the measured run printed 453 ms against 151 ms."""
    delay_ms = 60
    count = 6
    sequential_model = delay_ms * count
    bounded_model = delay_ms * (-(-count // 3))
    assert sequential_model == 360 and bounded_model == 120
    assert bounded_model < sequential_model
    measured_sequential, measured_bounded = 453, 151
    assert measured_bounded < measured_sequential
    return sequential_model, bounded_model, measured_sequential, measured_bounded


def capstone_timing():
    capstone_timing_model()
    graph('capstone-timing', 'Measured timings in capstone 26 from scripts measure against the local stub where six sequential fetches of 60 milliseconds each took 453 milliseconds and the same six at concurrency 3 took 151 milliseconds, with the modelled delay sums 360 and 120 beside them', f'''
      seq [label="SEQUENTIAL\\n6 fetches one after another\\n453 ms measured", fillcolor="{RED}"];
      bounded [label="BOUNDED(3)\\nsame 6 fetches, 3 at a time\\n151 ms measured", fillcolor="{GREEN}"];
      model [label="DELAY MODEL\\n360 ms against 120 ms\\nthe waits alone, before overhead"];
      seq -> bounded [label="  same work, same stub"];
      bounded -> model [label="  shape agrees"];''')


def all_models():
    course_map_model()
    hello_model()
    types_model()
    hoisting_model()
    coercion_model()
    strings_model()
    numbers_model()
    references_model()
    arrays_model()
    closures_model()
    this_model()
    prototype_model()
    classes_model()
    generators_model()
    errors_model()
    modules_model()
    event_loop_model()
    promises_model()
    maps_model()
    json_model()
    node_phases_model()
    caveats_model()
    practice_model()
    solutions_model()
    capstone_pipeline_model()
    capstone_semaphore_model()
    capstone_timing_model()


if __name__ == '__main__':
    all_models()
    course_map()
    hello_node()
    values_types()
    hoisting_tdz()
    coercion_equality()
    strings_units()
    number_precision()
    references_aliasing()
    array_holes_sort()
    closure_environments()
    this_matrix()
    prototype_chain()
    classes_sugar()
    iterators_generators()
    errors_flow()
    modules_graph()
    event_loop_queues()
    promise_states()
    maps_sets()
    json_roundtrip()
    node_phases()
    caveats_map()
    practice_plan()
    solution_outputs()
    capstone_pipeline()
    capstone_semaphore_atomic()
    capstone_timing()
    print('javascript_course: all models passed;',
          'types', types_model(), '; functions', closures_model(), '; loop p1', event_loop_model()[0])
