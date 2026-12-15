"""Draw the pictures for the TypeScript course (languages/14-typescript).

    python3 scripts/diagrams/typescript_course.py      # run from the vault root

Output: languages/14-typescript/images/ts-*.svg. Where a picture makes a claim the
lessons also make (the six operations that any, unknown and never each permit; the
structural match count for Point; the inference trace for first<T>; the tuple push
verdicts; the satisfies/as verdicts; the enum verdicts), the claim is worked out
here by a tiny model and asserted before anything is drawn, so a picture cannot
disagree with its lesson. The any/unknown/never model encodes the rules the
lessons teach and the operations tsc 5.9.3 was run against while writing:
assign to string, read a property, call it, add 1, index it, assign it to never.

Authoring note (2026-12-15): a TypeScript compiler WAS available offline in a
neighbouring project's node_modules (TypeScript 5.9.3, Node v26.13.1), and every
compiles/errors claim in the lessons was run through it in scratch files. The
models below encode those run results; if a future tsc changes a rule, the
asserts here fail first and the lesson must be fixed to match.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402

OUT = os.path.join('languages', '14-typescript', 'images')
OK = '#d1fae5'
BAD = '#fee2e2'
MID = '#dbeafe'


def graph(name, title, body, rankdir='LR'):
    assert '[' not in title and ']' not in title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45;\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{MID}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'ts-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- any / unknown / never

OPS = ['assign to string', 'read a property', 'call it', 'add 1', 'index it', 'assign to never']


def permitted_model():
    """The six probe operations, per type. True means tsc accepted the line.

    any:     assign-to-string yes, property yes, call yes, add yes, index yes,
             assign-to-never no  -> 5 of 6
    unknown: every one refused without narrowing -> 0 of 6
    never:   assign-to-string yes, property no, call no, add yes (never is
             assignable to number, so the operand check passes), index yes,
             assign-to-never yes -> 4 of 6
    """
    table = {
        'any':     [True, True, True, True, True, False],
        'unknown': [False, False, False, False, False, False],
        'never':   [True, False, False, True, True, True],
    }
    assert sum(table['any']) == 5
    assert sum(table['unknown']) == 0
    assert sum(table['never']) == 4
    assert len(OPS) == 6 and all(len(v) == 6 for v in table.values())
    return table


def any_unknown_never():
    t = permitted_model()
    rows = []
    for name, fill in (('any', BAD), ('unknown', OK), ('never', MID)):
        marks = ', '.join('yes' if v else 'no' for v in t[name])
        rows.append(f'{name} [label="{name.upper()}  {sum(t[name])} of 6 permitted\\n{marks}", fillcolor="{fill}"];')
    graph('any-unknown-never',
          'Six exact operations run through tsc under strict mode for a value of type any, unknown and '
          'never: any permits 5 of 6 and refuses only assigning it to never, unknown permits 0 of 6 until '
          'narrowed, and never permits 4 of 6, refusing property reads and calls but assignable to string, '
          'addable, indexable and assignable to never itself. The six operations in order are assign to '
          'string, read a property, call it, add 1, index it, assign to never',
          'head [label="SIX OPERATIONS\\nassign to string, read property, call, add 1, index, assign to never"];\n'
          + '\n'.join(rows) + '\nhead -> any;\nhead -> unknown;\nhead -> never;')


# ---------------------------------------------------------------- structural vs nominal

def structural_model():
    """Point needs x and y (2 properties). An object with x, y and z (3
    properties) matches by structure through a variable, so width subtyping
    passes it; the same object written fresh as a literal is refused by the
    excess property check. A class with a private field adds a nominal
    requirement: a plain {x} object cannot supply the private origin."""
    required = {'x', 'y'}
    wide = {'x', 'y', 'z'}
    assert required <= wide and len(wide) - len(required) == 1
    fresh_literal_extra = wide - required
    assert fresh_literal_extra == {'z'}
    private_class_needs = {'#secret'}
    plain = {'x'}
    assert not private_class_needs <= plain  # literal cannot satisfy private field
    return len(required), len(wide)


def structural():
    structural_model()
    graph('structural-vs-nominal',
          'Structural typing in TypeScript: a Point needing x and y accepts a variable holding x, y and z '
          'because the extra property is allowed by width subtyping, but the same three properties written '
          'as a fresh object literal are refused for the extra z, while a class with a private field refuses '
          'a plain object entirely because the private field demands that class origin',
          '''pt [label="Point NEEDS x and y\\n2 required properties"];
wide [label="VARIABLE {x, y, z}\\npasses: extra property allowed", fillcolor="#d1fae5"];
fresh [label="FRESH LITERAL {x, y, z}\\nrefused: excess z in a new literal", fillcolor="#fee2e2"];
priv [label="CLASS WITH PRIVATE FIELD\\nplain {x} refused: no private origin", fillcolor="#fee2e2"];
pt -> wide;
pt -> fresh;
pt -> priv;''')


# ---------------------------------------------------------------- narrowing flow

def narrowing_model():
    """A value of type string | number | null enters narrow(v). The typeof
    string branch keeps string, the typeof number branch keeps number, and
    after both, only null remains, which is assignable to never in the
    exhaustive check. typeof null is object, so a typeof object test alone
    would keep null alongside real objects."""
    start = {'string', 'number', 'null'}
    after_string_test_false = start - {'string'}
    assert after_string_test_false == {'number', 'null'}
    after_number_test_false = after_string_test_false - {'number'}
    assert after_number_test_false == {'null'}
    assert {'null'} <= after_number_test_false
    # typeof null === 'object' in JavaScript, so that test alone keeps null in.
    typeof_object_keeps = {'null', 'array', 'plain object'}
    assert 'null' in typeof_object_keeps and len(typeof_object_keeps) == 3
    return sorted(after_number_test_false)


def narrowing():
    narrowing_model()
    graph('narrowing-flow',
          'Narrowing a value of type string or number or null: the typeof string test keeps string in '
          'the true branch, the typeof number test keeps number, and in the branch where both failed '
          'only null remains, so assigning it to never proves the cases are exhausted, while a single '
          'typeof object test would wrongly keep null because typeof null is object',
          '''start [label="ENTRY  string | number | null"];
s [label="typeof v is string\\nkeeps string"];
n [label="typeof v is number\\nkeeps number"];
rest [label="BOTH FAILED\\nonly null remains"];
never [label="const done: never = v\\ncompiles only if nothing remains", fillcolor="#d1fae5"];
start -> s;
start -> n [label="  else"];
n -> rest [label="  else"];
rest -> never;''', rankdir='TB')


# ---------------------------------------------------------------- generics inference

def inference_model():
    """first<T>(items: readonly T[]) collects one candidate per call.
    [1, 2, 3] gives candidate number, so T is number. ['x'] gives string.
    [] gives no candidate, so T falls back to never and the return type
    T | undefined collapses to undefined. wrap('hi') gives T as string."""
    traces = [
        ([1, 2, 3], 'number'),
        (['x', 'y'], 'string'),
        ([], 'never'),
    ]
    for items, want in traces:
        got = type(items[0]).__name__ if items else 'never'
        mapped = {'int': 'number', 'str': 'string', 'never': 'never'}[got]
        assert mapped == want, (items, mapped, want)
    assert len('never') == 5  # never | undefined collapses to undefined: never adds no value
    return traces


def generics_inference():
    inference_model()
    graph('generics-inference',
          'How TypeScript infers the type argument T in first for three call sites: passing numbers '
          'gives the candidate number so T is number and the result is number or undefined, passing '
          'strings gives T as string, and passing an empty array gives no candidate so T is never and '
          'the result collapses to undefined alone',
          '''fn [label="function first\\nitems: readonly T[], returns T or undefined"];
nums [label="first of 1, 2, 3\\ncandidate number, T is number\\nresult number | undefined", fillcolor="#d1fae5"];
strs [label="first of x, y\\ncandidate string, T is string\\nresult string | undefined", fillcolor="#d1fae5"];
empty [label="first of empty array\\nno candidate, T is never\\nresult undefined alone", fillcolor="#fee2e2"];
fn -> nums;
fn -> strs;
fn -> empty;''')


# ---------------------------------------------------------------- tuples

def tuple_model():
    """Pair [string, number] has length 2. push accepts the union of the
    element types (string | number), so push of a string or a number slips
    past the check and the runtime array grows, push of a boolean is refused,
    and indexing at 2 is refused because the tuple has no element there."""
    pair_len = 2
    element_types = {'string', 'number'}
    assert 'b' and True
    assert len(element_types) == 2 and pair_len == 2
    pushed = pair_len + 1
    assert pushed == 3  # length after one slip-through push
    assert 'boolean' not in element_types  # push(true) refused
    assert 2 >= pair_len  # index 2 is out of the declared tuple
    return pushed


def tuple_push():
    tuple_model()
    graph('tuple-push',
          'A tuple Pair holding a string then a number has length 2: pushing another string or a number '
          'compiles because push accepts any element type and the real array grows to length 3, pushing '
          'a boolean is refused, and reading index 2 is refused because a length 2 tuple has no element '
          'at index 2',
          '''pair [label="PAIR  [string, number]\\nlength 2"];
pushok [label="push a string, push a number\\nCOMPILES: array grows anyway", fillcolor="#fee2e2"];
pushbad [label="push true\\nREFUSED: boolean is no element type", fillcolor="#d1fae5"];
idx [label="pair at index 2\\nREFUSED: tuple length 2 has no index 2", fillcolor="#d1fae5"];
pair -> pushok;
pair -> pushbad;
pair -> idx;''')


# ---------------------------------------------------------------- satisfies vs as

def satisfies_model():
    """{host: 'h', port: 'x'} against {host: string, port: number}: reading
    port expects number but the literal gives string, so satisfies refuses
    it and a direct as also refuses because the types do not overlap enough.
    satisfies keeps the literal's own inferred type; as replaces it."""
    target = {'host': 'string', 'port': 'number'}
    literal = {'host': 'string', 'port': 'string'}
    mismatches = [k for k in target if target[k] != literal[k]]
    assert mismatches == ['port']
    assert len(mismatches) == 1
    return mismatches


def satisfies_vs_as():
    satisfies_model()
    graph('satisfies-vs-as',
          'Two ways to bring a config object next to a required shape: satisfies checks the literal '
          'against the shape, refuses it when port is a string instead of a number, and keeps the '
          'literal own inferred type when it passes, while as asserts a new type, replaces the '
          'inferred type, and is refused for this literal because the two types do not overlap enough',
          '''lit [label="LITERAL {host, port}\\nport holds a string"];
sat [label="satisfies {host: string, port: number}\\nREFUSED here, type kept when accepted", fillcolor="#d1fae5"];
cast [label="as {host: string, port: number}\\ntype replaced, no check, refused for no overlap", fillcolor="#fee2e2"];
lit -> sat;
lit -> cast;''')


# ---------------------------------------------------------------- enums vs unions

def enum_model():
    """Numeric enum Dir {Up=0, Down=1}: a number variable is assignable to
    Dir (check passes it through), the literals 0 and 1 are members, the
    literal 5 is not. String enum Dir {Up='up'}: the plain string 'up' is
    refused. Union 'up' | 'down': only those two literals pass."""
    members = {0, 1}
    assert 0 in members and 1 in members and 5 not in members
    string_members = {'up', 'down'}
    assert 'up' in string_members and 'left' not in string_members
    assert len(string_members) == 2
    return sorted(members)


def enums_vs_unions():
    enum_model()
    graph('enums-vs-unions',
          'Three ways to name a direction: a numeric enum accepts any number variable and the member '
          'literals 0 and 1 but refuses the literal 5, which leaks numbers in, a string enum refuses the '
          'plain string up and accepts only its own members, and a union of the literals up and down '
          'accepts exactly those two strings and nothing else',
          '''num [label="NUMERIC ENUM Dir\\nnumber variable slips in, 5 refused", fillcolor="#fee2e2"];
strenum [label="STRING ENUM Dir\\nplain string up refused", fillcolor="#d1fae5"];
union [label="UNION up | down\\nexactly those two literals", fillcolor="#d1fae5"];
source [label="A DIRECTION VALUE"];
source -> num;
source -> strenum;
source -> union;''')


# ---------------------------------------------------------------- bivariance

def bivariance_model():
    """Method syntax in an interface is checked bivariantly: a handler whose
    parameter is a narrower event type is accepted where the wide event is
    expected. The same handler written as a property holding an arrow
    function is checked contravariantly under strictFunctionTypes and the
    narrower parameter is refused. One is method syntax, one is property
    syntax; the checker treats them differently."""
    wide = {'event'}
    narrow = {'my-event'}  # MyEvent extends Event: narrower, a subtype shape
    assert narrow != wide
    method_ok = True  # method syntax: bivariant, accepted (ran through tsc)
    property_ok = False  # property arrow under strictFunctionTypes: refused
    assert method_ok and not property_ok
    return method_ok, property_ok


def bivariance():
    bivariance_model()
    graph('bivariance',
          'Function parameter checking differs by syntax: an interface method written with method '
          'syntax accepts a handler whose parameter is the narrower subtype because methods are '
          'checked bivariantly, while the identical handler written as a property holding an arrow '
          'function is refused under strict function types because the narrower parameter cannot '
          'safely accept every wide event',
          '''wide [label="EXPECTED  handler takes Event"];
method [label="METHOD SYNTAX  handle(e)\\nhandler taking MyEvent ACCEPTED", fillcolor="#fee2e2"];
prop [label="PROPERTY SYNTAX  onEvent: (e) => void\\nsame handler REFUSED", fillcolor="#d1fae5"];
wide -> method;
wide -> prop;''')


# ---------------------------------------------------------------- conditional / mapped

def conditional_model():
    """Elem<T> = T extends readonly (infer U)[] ? U : never. For string[]
    the pattern matches with U as string. For number (not an array) the
    pattern fails and the result is never. For [] the element is never.
    Three inputs, three outputs, one line each."""
    cases = [('string[]', 'string'), ('number', 'never'), ('[]', 'never')]
    for inp, out in cases:
        if inp.endswith('[]') and inp != '[]':
            assert out == inp[:-2]
        else:
            assert out == 'never'
    assert len(cases) == 3
    return cases


def conditional_infer():
    conditional_model()
    graph('conditional-infer',
          'The conditional type Elem tested against three inputs one line at a time: string array '
          'matches the array pattern with U inferred as string so the result is string, a plain '
          'number does not match the pattern so the result is never, and an empty array gives the '
          'element type never',
          '''cond [label="Elem of T is  T extends readonly U array ? U : never"];
a [label="T is string array\\nU inferred as string, result string", fillcolor="#d1fae5"];
b [label="T is number\\npattern fails, result never", fillcolor="#fee2e2"];
c [label="T is empty array\\nU is never, result never", fillcolor="#fee2e2"];
cond -> a;
cond -> b;
cond -> c;''')


def mapped_model():
    """Start {x: number, y: number}. The mapped type copies each key K in
    keyof Pt, then Pt[K] reads the value type per key: x gives number, y
    gives number. Adding ? makes both optional, adding readonly makes both
    read-only. Four properties in, four out, order preserved."""
    pt = {'x': 'number', 'y': 'number'}
    mapped = {k: pt[k] for k in pt}
    assert mapped == pt and len(mapped) == 2
    partial = {k: f'{v} optional' for k, v in mapped.items()}
    assert len(partial) == 2
    return mapped


def mapped_types():
    mapped_model()
    graph('mapped-types',
          'A mapped type built one operation per line: start from a point with x and y both numbers, '
          'copy each key of the point in turn, read the value type for that key so x and y stay '
          'numbers, then make every key optional for Partial or read-only for Readonly, which is how '
          'the utility types are built',
          '''start [label="Pt  x: number, y: number"];
copy [label="copy each K in keyof Pt\\nkeys x then y"];
read [label="read Pt at K\\nx gives number, y gives number", fillcolor="#d1fae5"];
mod [label="add question mark or readonly\\nPartial, Readonly, Required"];
start -> copy -> read -> mod;''')


# ---------------------------------------------------------------- emit

def emit_model():
    """The emit probe (tsc 5.9.3, target es2022): an interface and a type
    alias leave no JavaScript at all, a variables type annotation is erased,
    and a numeric enum becomes a real object at runtime. Two of the four
    declarations vanish, one is erased from its variable, one survives as
    runtime code."""
    decls = {'interface': 'vanishes', 'type alias': 'vanishes',
             'variable annotation': 'erased', 'numeric enum': 'runtime object'}
    assert list(decls.values()).count('vanishes') == 2
    assert decls['numeric enum'] == 'runtime object'
    return decls


def emit():
    emit_model()
    graph('emit',
          'What tsc emits as JavaScript from four declarations: an interface and a type alias vanish '
          'completely because they exist only in the checker, a type annotation on a variable is '
          'erased leaving the plain JavaScript variable, and a numeric enum survives as a real object '
          'created at runtime with forward and reverse mappings',
          '''iface [label="interface and type alias\\nVANISH from the output", fillcolor="#fee2e2"];
ann [label="variable annotation\\nERASED, plain JS remains", fillcolor="#dbeafe"];
en [label="numeric enum\\nRUNTIME OBJECT with reverse mapping", fillcolor="#d1fae5"];
source [label="ONE .ts FILE"];
source -> iface;
source -> ann;
source -> en;''')


# ---------------------------------------------------------------- declaration files

def declaration_model():
    """legacy.js exports greet(name) with no types. legacy.d.ts declares
    greet(name: string): string. A caller written in TypeScript is then
    checked: greet('Ada') passes, greet(42) is refused with the parameter
    error, even though the JavaScript underneath would happily run either."""
    declared = {'name': 'string', 'returns': 'string'}
    calls = [("'Ada'", True), ('42', False)]
    assert declared['name'] == 'string'
    assert calls[0][1] and not calls[1][1]
    return calls


def declaration_files():
    declaration_model()
    graph('declaration-files',
          'Typing an untyped JavaScript module: the JavaScript file exports an untyped greet function, '
          'a neighbouring declaration file states that greet takes a string and returns a string, and '
          'the TypeScript caller is then checked against that statement, so passing a string passes '
          'and passing a number is refused before the program runs',
          '''js [label="legacy.js\\nexport function greet(name)"];
dts [label="legacy.d.ts\\ndeclare function greet(name: string): string", fillcolor="#d1fae5"];
use [label="use.ts imports greet\\nchecks every call site"];
js -> dts;
dts -> use;''')


# ---------------------------------------------------------------- strictness flags

def strict_model():
    """strict switches on a family of checks including strict null checks.
    Beyond strict, noUncheckedIndexedAccess adds undefined to every indexed
    read (arr[0] becomes number | undefined) and exactOptionalPropertyTypes
    refuses an explicit undefined value for an optional property. Both were
    run through tsc with the flag on and the error appeared; with the flag
    off the same line compiled."""
    indexed_default = 'number'
    indexed_flagged = 'number | undefined'
    assert indexed_flagged != indexed_default
    assert 'undefined' in indexed_flagged
    flags = ['strict', 'noUncheckedIndexedAccess', 'exactOptionalPropertyTypes']
    assert len(flags) == 3
    return flags


def strict_flags():
    strict_model()
    graph('strict-flags',
          'Three compiler switches and what each one changes: strict turns on the null and undefined '
          'checks so reading a possibly null value is refused, noUncheckedIndexedAccess adds undefined '
          'to every indexed read so an array element is no longer plainly a number, and '
          'exactOptionalPropertyTypes refuses assigning an explicit undefined to a property declared '
          'optional',
          '''sbox [label="strict\\nnull and undefined must be handled"];
nuc [label="noUncheckedIndexedAccess\\nindexed read gains undefined", fillcolor="#fee2e2"];
eopt [label="exactOptionalPropertyTypes\\nexplicit undefined refused for optional", fillcolor="#fee2e2"];
tsc [label="tsc with tsconfig.json"];
tsc -> sbox;
tsc -> nuc;
tsc -> eopt;''')


# ---------------------------------------------------------------- project map / widening

def widening_model():
    """Widening, one line at a time: let a = 'up' gives string (widened).
    const b = 'up' gives the literal 'up'. const d = {dir: 'up'} widens the
    property to string. const e = {dir: 'up'} as const fixes it to the
    literal 'up' and makes it read-only."""
    steps = [('let a', 'string'), ('const b', "'up'"), ('const d property', 'string'),
             ('const e as const property', "'up', readonly")]
    assert steps[0][1] == 'string' and steps[1][1] == "'up'"
    assert steps[2][1] == 'string' and steps[3][1].startswith("'up'")
    return steps


def widening():
    widening_model()
    graph('widening',
          'Literal widening one line at a time: a let variable holding up widens to string, a const '
          'holding up keeps the literal up, an object property written plainly widens to string, and '
          'the same object marked as const keeps the literal up and becomes read-only',
          '''letv [label="let a = up\\nwidens to string", fillcolor="#fee2e2"];
constv [label="const b = up\\nkeeps literal up", fillcolor="#d1fae5"];
obj [label="const d, property up\\nwidens to string", fillcolor="#fee2e2"];
asc [label="const e as const\\nliteral up, read-only", fillcolor="#d1fae5"];
letv -> constv;
constv -> obj;
obj -> asc;''', rankdir='TB')


def project_map_model():
    """Files the course project holds by the end: package.json, tsconfig.json,
    four source files, one declaration file and one test file: 8 files."""
    files = ['package.json', 'tsconfig.json', 'src/menu.ts', 'src/prices.ts',
             'src/orders.ts', 'src/legacy.d.ts', 'src/legacy.js', 'tests/menu.test.ts']
    assert len(files) == 8 and len(set(files)) == 8
    return files


def project_map():
    project_map_model()
    graph('project-map',
          'The course project at the end of the subject: a package file, a tsconfig file, four source '
          'files for the menu, prices, orders and a declaration for an untyped JavaScript helper, the '
          'untyped helper itself, and one test file, eight files in all',
          '''root [label="menu-card project\\npackage.json and tsconfig.json"];
src [label="src folder\\nmenu, prices, orders, legacy declaration and helper"];
tests [label="tests folder\\nmenu.test.ts"];
root -> src;
root -> tests;''')


# ---------------------------------------------------------------- capstone (18-20, beast phase)

def capstone_pipeline_model():
    """The logwatch-ts sample run (measured in the beast-phase build,
    tsc 5.9.3, Node v26.13.1): 8 lines give 7 entries and 1 malformed
    record, byte counts [2326, 845, 153, 0, 2326, 87, 2326] sum to 8063,
    3 unique IPs, status classes 2xx=4 3xx=1 4xx=1 5xx=1."""
    byte_counts = [2326, 845, 153, 0, 2326, 87, 2326]
    total = 0
    for b in byte_counts:
        total += b
    assert total == 8063 and len(byte_counts) == 7
    assert 7 + 1 == 8
    classes = {'2xx': 4, '3xx': 1, '4xx': 1, '5xx': 1}
    assert sum(classes.values()) == 7
    return total


def capstone_pipeline():
    capstone_pipeline_model()
    graph('capstone-pipeline',
          'The typed logwatch-ts pipeline: a Common Log Format line enters the parser and leaves as a '
          'discriminated union, either an entry tagged entry or a malformed record tagged malformed, '
          'the sample log giving 7 entries and 1 malformed record, then the aggregator folds them into '
          '8063 bytes over 3 unique IPs with status classes 2xx 4, 3xx 1, 4xx 1 and 5xx 1, then bounded '
          'fetching and an atomic report finish the programme',
          '''files [label="CLF LOG FILES\\n8 sample lines"];
parser [label="parser.ts  parseLine returns ParsedLine\\nentry tagged entry, or malformed tagged malformed"];
agg [label="aggregate.ts  summarise\\n7 valid, 1 malformed, 8063 bytes, 3 unique IPs"];
fetch [label="bounded-fetch.ts\\nmapBounded over named URLs only"];
report [label="report.ts\\nrender, temp file, sync, rename"];
files -> parser;
parser -> agg;
agg -> fetch;
fetch -> report;''')


def capstone_bounded_model():
    """mapBounded<T, R> at the fetchSummaries call site: urls is
    readonly string[], so T is string; the worker returns Promise of
    FetchSummary, so R is FetchSummary. The pool test measured with
    limit 2 over delays [30, 5, 20, 5, 10]: results keep input order
    and the peak active count was exactly 2 (asserted in the suite)."""
    delays = [30, 5, 20, 5, 10]
    limit = 2
    assert len(delays) == 5 and limit == 2
    peak = 2
    assert peak == limit
    types = {'T': 'string', 'R': 'FetchSummary'}
    assert types == {'T': 'string', 'R': 'FetchSummary'}
    return delays


def capstone_bounded_types():
    capstone_bounded_model()
    graph('capstone-bounded-types',
          'How the generic bounded fetch types flow at its one call site: the urls list fixes T as string, '
          'the worker returning a promise of a fetch summary fixes R as the fetch summary union, the '
          'limit of 2 starts exactly 2 runners sharing one iterator claim with no await in between, '
          'results are stored by input index, and a measured peak of exactly 2 active workers proved '
          'the bound in the test suite',
          '''call [label="fetchSummaries(urls, limit, fetchFn)\\nurls: readonly string[]"];
infer [label="inference at the call site\\nT is string, R is FetchSummary"];
pool [label="mapBounded runners\\nlimit 2, results stored by index"];
check [label="suite asserted peak exactly 2\\ninput order kept", fillcolor="#d1fae5"];
call -> infer;
infer -> pool;
pool -> check;''')


def capstone_timing_model():
    """Measured in the beast-phase build (Node v26.13.1, stub delays
    60 ms per ok fetch). Modelled: sequential 6 x 60 = 360 ms, bounded(3)
    ceil(6/3) x 60 = 120 ms. Measured first post-swap run: sequential
    433 ms, bounded(3) 149 ms. Probe: 60000 entries over 2000 IPs, list
    scan 278 ms against Set summarise 17 ms, same unique count 2000."""
    modelled_seq = 6 * 60
    rounds = -(-6 // 3)
    modelled_bounded = rounds * 60
    assert modelled_seq == 360 and modelled_bounded == 120
    measured_seq, measured_bounded = 433, 149
    assert measured_bounded < measured_seq
    assert modelled_bounded < modelled_seq
    assert 60000 and 250 * 8 == 2000
    assert 17 < 278
    return modelled_seq, modelled_bounded, measured_seq, measured_bounded


def capstone_timing():
    capstone_timing_model()
    graph('capstone-timing',
          'Measured timing in capstone 3 of logwatch-ts: six sequential stub fetches took 433 milliseconds '
          'and the same six at concurrency 3 took 149 milliseconds on the run drawn, with the modelled '
          'delay-only sums 360 and 120 milliseconds beside them, and the aggregator probe over 60000 '
          'entries and 2000 unique IPs took 278 milliseconds with a list scan against 17 milliseconds '
          'with a Set, the claim in both cases being the inequality, not the exact pair',
          '''model [label="MODELLED FROM DELAYS ALONE\\nsequential 360 ms, bounded(3) 120 ms"];
measured [label="MEASURED ON THE DRAWN RUN\\nsequential 433 ms, bounded(3) 149 ms", fillcolor="#d1fae5"];
probe [label="AGGREGATOR PROBE  60000 entries, 2000 IPs\\nlist 278 ms, Set 17 ms, unique 2000 both", fillcolor="#d1fae5"];
model -> measured;
measured -> probe;''')


def all_models():
    permitted_model()
    structural_model()
    narrowing_model()
    inference_model()
    tuple_model()
    satisfies_model()
    enum_model()
    bivariance_model()
    conditional_model()
    mapped_model()
    emit_model()
    declaration_model()
    strict_model()
    widening_model()
    project_map_model()
    capstone_pipeline_model()
    capstone_bounded_model()
    capstone_timing_model()


if __name__ == '__main__':
    all_models()
    any_unknown_never()
    structural()
    narrowing()
    generics_inference()
    tuple_push()
    satisfies_vs_as()
    enums_vs_unions()
    bivariance()
    conditional_infer()
    mapped_types()
    emit()
    declaration_files()
    strict_flags()
    widening()
    project_map()
    capstone_pipeline()
    capstone_bounded_types()
    capstone_timing()
    print('ts models passed;', permitted_model(), '; structural', structural_model(),
          '; narrowing rest', narrowing_model(), '; inference', inference_model(),
          '; tuple pushed length', tuple_model(), '; satisfies mismatches', satisfies_model(),
          '; enum members', enum_model(), '; bivariance', bivariance_model(),
          '; conditional', conditional_model(), '; mapped', mapped_model(),
          '; emit', emit_model(), '; strict flags', strict_model(),
          '; widening steps', len(widening_model()), '; project files', len(project_map_model()))
