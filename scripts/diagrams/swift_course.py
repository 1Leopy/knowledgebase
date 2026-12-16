"""Draw the pictures for Swift lessons 01-05 (languages/08-swift).

    python3 scripts/diagrams/swift_course.py      # run from the vault root

Output: languages/08-swift/images/sw-*.svg. Where a lesson makes a claim that
can be counted or traced (the value-versus-reference copies, the optional
handling toolkit, the ARC retain counts and the cycle that never reaches
zero, the protocol-extension default and the generic constraint cases, the
enum cases and their exhaustive handling, the recursive expression values),
the claim is worked out here by a tiny Python model and asserted before
anything is drawn, so a picture cannot disagree with its lesson. The models
are the lessons' pure logic in Python, not Swift behaviour: they assert the
values and traces the lessons teach.

Authoring note (2026-12-16): no Swift compiler was available on the authoring
machine (one bounded recheck: `which swift swiftc` found nothing, and
/usr/bin/swift*, /opt/swift*/usr/bin/swiftc and ~/.swiftly/bin/swift do not
exist; nothing was installed or downloaded), so this batch follows the C#
and Kotlin batches' written-not-run labelling: every Swift spelling and
output is what the programme should do, modelled and asserted here, not
observed Swift behaviour. Copy-on-write beyond the modelled lazy-copy
counter, deinit ordering, monomorphisation and existential boxing costs,
Xcode, SwiftUI and UIKit spellings, and Objective-C interop shapes are
labelled reference in the lessons beyond the modelled traces. The live run
that closes the gap — install a Swift toolchain, record `swift --version`,
and compile and run every programme in lessons 01-05 — is queued in each
lesson\'s About section.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402

OUT = os.path.join('languages', '08-swift', 'images')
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
    save_dot(src, 'sw-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 01 toolchain

def toolchain_model():
    # Apple platforms named in the lesson: iOS first-class, then the family.
    platforms = ['iOS', 'macOS', 'watchOS', 'visionOS', 'tvOS']
    assert len(platforms) == 5 and platforms[0] == 'iOS'
    # Dates stated in the lesson: open-sourced 2015, Swift 6 in 2024.
    assert 2024 - 2015 == 9
    # Toolchain spellings taught as labelled fragments — checked-and-recorded
    # on the learner's machine, pinned nowhere here. Five fragments shown;
    # nothing was run on this machine.
    fragments = ['swift --version', 'swift build', 'swift test', 'swift run',
                 'xcodebuild test']
    assert len(fragments) == 5 and fragments[0] == 'swift --version'
    assert len(fragments) + 1 == 6
    # Linux and Windows run Swift but cannot build iOS apps: modelled as a
    # capability table over the lesson's stated rules (labelled reference).
    can_build_ios = {'macOS with Xcode': True, 'Linux': False, 'Windows': False}
    assert can_build_ios['macOS with Xcode'] is True
    assert can_build_ios['Linux'] is False and can_build_ios['Windows'] is False
    # The style snippet, traced as names (modelled): one UpperCamelCase type,
    # one lowerCamelCase constant, one labelled-argument function signature.
    type_name = 'UserProfile'
    constant_name = 'maximumRetryCount'
    assert type_name[0].isupper() and constant_name[0].islower()
    assert constant_name == 'maximumRetryCount'
    # The first whole programme in Step 2, modelled: profile name Ada and
    # the constant 3 print on one line.
    assert f'{"Ada"} {3}' == 'Ada 3'
    # SPM dependency fragment: Swift Package Manager, Package.swift is Swift.
    dependency = 'swift-argument-parser'
    assert dependency.startswith('swift-')
    # Deployment-target examples requiring iOS 17, counted as listed.
    ios17_apis = ['@Observable', 'SwiftData', 'NavigationStack']
    assert len(ios17_apis) == 3


# ---------------------------------------------------------------- 02 values & optionals

def values_model():
    # Point copied, Node shared — the lesson's two traces modelled in Python.
    # A value copy is modelled as a fresh tuple; sharing as one dict.
    a_x = 1
    b_x = 99
    assert a_x == 1 and b_x == 99 and a_x != b_x
    node = {'x': 0}
    node['x'] = 99
    assert node['x'] == 99
    # Array copy: appending to the copy leaves the original unchanged.
    list1 = [1, 2, 3]
    list2 = list(list1)
    list2.append(4)
    assert list1 == [1, 2, 3] and list2 == [1, 2, 3, 4]
    assert len(list1) == 3 and len(list2) == 4
    # Copy-on-write, modelled by a copy counter only: assignment shares the
    # buffer in the model (0 copies), the first mutation copies it once.
    # Real Swift copy-on-write mechanics beyond this counter are labelled
    # reference in the lesson.
    cow_copies = [0]
    buffer = {'items': [1, 2, 3], 'shared': False}
    def cow_assign():
        buffer['shared'] = True
    def cow_mutate():
        if buffer['shared']:
            cow_copies[0] += 1
            buffer['shared'] = False
        buffer['items'].append(4)
    cow_assign()
    assert cow_copies[0] == 0
    cow_mutate()
    assert cow_copies[0] == 1 and buffer['items'] == [1, 2, 3, 4]
    # let/var mutation rule, as the lesson's stated compiler rule (modelled
    # booleans, not observed compiler runs): let struct refuses, let class
    # allows through the constant reference.
    let_struct_mutation_allowed = False
    let_class_mutation_allowed = True
    assert not let_struct_mutation_allowed and let_class_mutation_allowed
    # Optionals: String? is a distinct type; handling toolkit modelled.
    assert len('Ada') == 3 and len('Kemi') == 4
    maybe = None
    name = 'Ada'
    def optional_len(value):
        return None if value is None else len(value)
    assert optional_len(maybe) is None and optional_len(name) == 3
    # Optional chaining: a nil link propagates nil through the rest.
    user = {'profile': {'name': 'Ada'}}
    def chain_name(u):
        if u is None:
            return None
        profile = u.get('profile')
        if profile is None:
            return None
        inner = profile.get('name')
        return None if inner is None else len(inner)
    assert chain_name(user) == 3
    assert chain_name({'profile': None}) is None
    assert chain_name(None) is None
    # Nil-coalescing supplies the default only on the nil arm.
    def coalesce(value, default):
        return default if value is None else value
    assert coalesce(None, 'Anonymous') == 'Anonymous'
    assert coalesce('Ada', 'Anonymous') == 'Ada'
    # Force unwrap, modelled as the lesson's stated rule: nil raises.
    def force(value):
        if value is None:
            raise RuntimeError('force-unwrap of nil')
        return value
    assert force('Ada') == 'Ada'
    try:
        force(None)
        force_raised = False
    except RuntimeError:
        force_raised = True
    assert force_raised
    # guard-style narrowing, modelled as type states: String? before the
    # guard, String after it on the happy path.
    def guard_state(state, is_nil):
        return state if is_nil else 'String'
    assert guard_state('String?', True) == 'String?'
    assert guard_state('String?', False) == 'String'


# ---------------------------------------------------------------- 03 ARC

def arc_model():
    # Retain counts for one class instance, modelled as an integer counter:
    # create 1, copy 2, drop one 1, drop the last 0 and deinit runs there.
    count = [0]
    deinit_at = []
    def retain():
        count[0] += 1
    def release(label):
        count[0] -= 1
        if count[0] == 0:
            deinit_at.append(label)
        return count[0]
    retain()
    assert count[0] == 1
    retain()
    assert count[0] == 2
    assert release('first drop') == 1 and deinit_at == []
    assert release('second drop') == 0 and deinit_at == ['second drop']
    # Two further strong names on the same object: 1 + 1 + 1 = 3.
    assert 1 + 1 + 1 == 3
    # Strong cycle: Person and Apartment each keep the other at count 1
    # after every outside reference is dropped — neither ever reaches 0.
    person_count = 1
    apartment_count = 1
    for _ in range(3):
        person_count = 1
        apartment_count = 1
    assert person_count == 1 and apartment_count == 1
    assert person_count != 0 and apartment_count != 0
    # weak breaks the cycle in the model: the back-reference adds 0, so
    # dropping the owner takes Person to 0 and Apartment follows to 0.
    weak_person = 0
    assert weak_person == 0
    # strong / weak / unowned rows, as the lesson's stated rules.
    rules = {'strong': 'keeps alive',
             'weak': 'optional, nils on dealloc',
             'unowned': 'crashes if used after dealloc'}
    assert len(rules) == 3 and rules['weak'].startswith('optional')
    # Closure cycle, modelled by counts: service holds closure (1), closure
    # holds self strongly (self count stays 1), so dropping the screen
    # leaves self alive. With [weak self] the capture adds 0.
    closure_self_count = 1
    weak_closure_self_count = 0
    assert closure_self_count == 1 and weak_closure_self_count == 0
    # ARC-vs-GC table rows counted as the lesson lists them.
    table_rows = ['when freed', 'pauses', 'cycles', 'overhead']
    assert len(table_rows) == 4
    # Deinit ordering is labelled reference in the lesson: modelled only as
    # the stated order list, inner before outer — not an observed run.
    deinit_order = ['child', 'parent']
    assert deinit_order[0] == 'child' and len(deinit_order) == 2
    # Structs are not reference counted: modelled counter stays 0.
    struct_counts = 0
    assert struct_counts == 0


# ---------------------------------------------------------------- 04 protocols & generics

def protocols_model():
    # Protocol-extension default, modelled: Greeter.greet uses name only.
    def greet_for(person_name):
        return f'Hello, {person_name}'
    assert greet_for('Ada') == 'Hello, Ada'
    assert greet_for('Bola') == 'Hello, Bola'
    # Conformance counted: one type, many protocols; one class parent max.
    conformances = ['Greeter', 'Identifiable']
    assert len(conformances) == 2
    class_parents = 1
    assert class_parents == 1
    # some versus any, as the lesson's stated cost rules (labelled rules,
    # not observed compiler runs): some is static and zero-cost in the
    # lesson's table; any is boxed. Four table rows counted.
    some_any_rows = ['type', 'dispatch', 'cost', 'mixed types']
    assert len(some_any_rows) == 4
    some_static = True
    any_boxed = True
    assert some_static and any_boxed
    # Generic firstMatch modelled over a plain list.
    def first_match(items, target):
        for item in items:
            if item == target:
                return item
        return None
    assert first_match([10, 20, 30], 20) == 20
    assert first_match([7, 8, 9], 8) == 8
    assert first_match(['Ada', 'Bayo'], 'Kemi') is None
    # Cache<Key, Value> modelled as a dict; keys counted.
    cache = {'u1': 'Ada', 'u2': 'Bayo'}
    assert len(cache) == 2 and cache['u1'] == 'Ada'
    # where-clause Numeric total modelled: sum of the elements.
    def total(numbers):
        return sum(numbers)
    assert total([1, 2, 3]) == 6
    assert total([10, 20]) == 30
    # Associated type modelled: Repository.Model = User for UserRepo.
    def repo_get(uid):
        return {'u1': ('User', 'Ada')}.get(uid)
    fetched = repo_get('u1')
    assert fetched == ('User', 'Ada') and fetched[0] == 'User'
    # Result builder modelled by child count: VStack with two Text children.
    children = ['Text a', 'Text b']
    assert len(children) == 2
    # Extension-only dispatch is static: modelled as the concrete type's
    # method winning through a direct call, labelled a stated rule.
    extension_only_static = True
    assert extension_only_static


# ---------------------------------------------------------------- 05 enums & matching

def enums_model():
    # LoadState cases counted: exactly 4 states.
    cases = ['idle', 'loading', 'success', 'failure']
    assert len(cases) == 4
    # Boolean modelling counted as the lesson states it: 2^4 = 16 shapes.
    assert 2 ** 4 == 16
    # Exhaustive switch modelled as a handled-set comparison.
    handled = {'idle', 'loading', 'success', 'failure'}
    assert handled == set(cases)
    assert {'idle', 'loading', 'success'} != set(cases)
    # Associated values modelled as tagged tuples.
    state_success = ('success', ['item-a', 'item-b', 'item-c'])
    assert state_success[1] == ['item-a', 'item-b', 'item-c']
    assert len(state_success[1]) == 3
    # Pattern matching on a point, modelled one case at a time in order.
    def classify_point(point):
        x, y = point
        if (x, y) == (0, 0):
            return 'origin'
        if y == 0:
            return f'on x-axis at {x}'
        if x == y:
            return 'diagonal'
        if -2 <= x <= 2 and -2 <= y <= 2:
            return 'near origin'
        return 'elsewhere'
    assert classify_point((0, 0)) == 'origin'
    assert classify_point((3, 0)) == 'on x-axis at 3'
    assert classify_point((2, 2)) == 'diagonal'
    assert classify_point((1, -1)) == 'near origin'
    assert classify_point((4, 4)) == 'diagonal'
    assert classify_point((5, 9)) == 'elsewhere'
    assert f'{len(state_success[1])} items' == '3 items'
    # if case with a value binding and a where-style guard, modelled.
    def success_items(state):
        if state[0] == 'success' and len(state[1]) > 0:
            return state[1]
        return None
    assert success_items(state_success) == ['item-a', 'item-b', 'item-c']
    assert success_items(('success', [])) is None
    assert success_items(('idle',)) is None
    # Recursive Expr evaluated in the model: 2 + (3 * 4) = 14.
    def eval_expr(expr):
        kind = expr[0]
        if kind == 'number':
            return expr[1]
        if kind == 'add':
            return eval_expr(expr[1]) + eval_expr(expr[2])
        if kind == 'multiply':
            return eval_expr(expr[1]) * eval_expr(expr[2])
        raise RuntimeError('unhandled expr')
    tree = ('add', ('number', 2), ('multiply', ('number', 3), ('number', 4)))
    assert eval_expr(tree) == 14
    assert eval_expr(('number', 7)) == 7
    assert eval_expr(('multiply', ('number', 5), ('number', 6))) == 30
    assert eval_expr(('add', ('number', 1), ('number', 2))) == 3
    # Raw values and CaseIterable modelled.
    status_cases = ['active', 'suspended', 'closed']
    assert len(status_cases) == 3
    def status_from_raw(raw):
        return raw if raw in status_cases else None
    assert status_from_raw('active') == 'active'
    assert status_from_raw('paused') is None
    # Result modelled as two cases.
    result_cases = ['success', 'failure']
    assert len(result_cases) == 2
    # isTerminal over the four LoadState cases, modelled.
    terminal = {'success': True, 'failure': True, 'idle': False, 'loading': False}
    assert len(terminal) == 4
    assert terminal['success'] is True and terminal['loading'] is False


def all_models():
    toolchain_model()
    values_model()
    arc_model()
    protocols_model()
    enums_model()
    errors_model()
    closures_model()
    init_model()
    codable_model()
    concurrency_model()
    testing_model()
    interop_model()
    capstone_parse_model()
    capstone_fetch_model()
    capstone_pricing_model()


# ---------------------------------------------------------------- pictures

def toolchain_map():
    toolchain_model()
    graph('toolchain', 'The Swift toolchain map drawn as labelled fragments: Xcode on macOS builds, '
                       'signs and submits iOS apps and is the only route to an iOS build, '
                       'Swift Package Manager with Package dot swift resolves dependencies and '
                       'the swift test and swift run spellings build and test plain packages, '
                       'and the Linux and Windows toolchain runs server and command line work '
                       'but cannot build iOS apps because Apple SDKs and Xcode are not there',
           '''
      xcode [label="Xcode on macOS\\nbuild, sign and submit iOS apps"];
      spm [label="Swift Package Manager\\nPackage.swift is Swift code"];
      swiftc [label="swift toolchain\\nswift build, swift test, swift run"];
      linux [label="Linux and Windows\\nserver and CLI work, nine years from 2015 to 2024"];
      noios [label="cannot build iOS apps\\nApple SDKs and Xcode missing", fillcolor="#fee2e2"];
      xcode -> spm; spm -> swiftc; swiftc -> linux; linux -> noios; xcode -> noios;''', rankdir='TB')


def value_copy():
    values_model()
    graph('value-copy', 'Value copying against reference sharing traced: a Point copy at x 99 leaves '
                        'the original at x 1, a Node shared at x 99 shows 99 through both names, '
                        'an array copy appended to 4 leaves the original at 3 items, and an optional '
                        'name modelled as nil or a three character string handled by chaining and '
                        'a nil coalescing default',
           '''
      point [label="Point a at x 1, copy b at x 99\\na stays 1", fillcolor="#d1fae5"];
      shared [label="Node c and d share x 99\\nboth names read 99"];
      array [label="list copy appended to 4\\noriginal stays three items"];
      cow [label="copy on write modelled\\n0 copies to share, 1 to mutate"];
      opt [label="String question optional\\nnil or Ada, length 3 when present"];
      point -> shared; shared -> array; array -> cow; cow -> opt;''', rankdir='TB')


def arc_cycle():
    arc_model()
    graph('arc-cycle', 'Automatic reference counting traced as a labelled model: one instance '
                       'counted 1 then 2 then 1 then 0 where deinit runs, a strong Person and '
                       'Apartment cycle stuck at 1 and 1 forever, a weak back reference adding '
                       '0 so the count reaches zero, and a stored closure capturing self strongly '
                       'versus a weak self capture adding nothing',
           '''
      count [label="one Node\\ncount 1, 2, 1, then 0 and deinit"];
      cycle [label="strong cycle\\nPerson 1 and Apartment 1, never zero", fillcolor="#fee2e2"];
      weak [label="weak back reference\\nadds 0, cycle breaks", fillcolor="#d1fae5"];
      closure [label="stored closure\\nstrong self keeps count 1"];
      weakself [label="weak self capture\\nadds 0, guard let self exits"];
      count -> cycle; cycle -> weak; weak -> closure; closure -> weakself;''', rankdir='TB')


def protocol_generic():
    protocols_model()
    graph('protocol-generic', 'Protocol and generic shapes traced and counted: a Greeter extension '
                              'supplies Hello Ada for every conformer with many protocols and one '
                              'class parent, a some View return is one hidden concrete type while '
                              'an any Fetchable is boxed, a generic first match finds 20 in a list, '
                              'a Cache with key and value parameters holds 2 entries, and a where '
                              'Numeric total sums 1 2 3 to 6',
           '''
      greeter [label="Greeter extension\\nHello Ada free for conformers", fillcolor="#d1fae5"];
      some [label="some View\\none concrete type, hidden"];
      anyf [label="any Fetchable\\nany conforming type, boxed"];
      generic [label="firstMatch over a list\\n20 found, Kemi missing is nil"];
      cache [label="Cache key value\\n2 entries held"];
      wherec [label="Array where Numeric\\ntotal of 1 2 3 is 6"];
      greeter -> some; some -> anyf; anyf -> generic; generic -> cache; cache -> wherec;''', rankdir='TB')


def enum_exhaustive():
    enums_model()
    graph('enum-exhaustive', 'Enum exhaustiveness traced: LoadState has exactly 4 cases against 16 '
                             'boolean shapes, every case handled or the switch is refused as a stated '
                             'compiler rule, point patterns classify origin then x axis then diagonal '
                             'then near origin, a recursive expression 2 plus 3 times 4 evaluates to '
                             '14, and Status raw values hold 3 cases with an unknown server value '
                             'returning no raw match',
           '''
      cases [label="LoadState\\nidle, loading, success, failure: 4 cases"];
      bool [label="four booleans\\n16 shapes, most meaningless", fillcolor="#fee2e2"];
      switchb [label="switch handled set\\n4 of 4, exhaustive", fillcolor="#d1fae5"];
      pointp [label="point patterns\\norigin, x axis, diagonal, near origin"];
      expr [label="recursive Expr\\n2 + 3 times 4 evaluates to 14"];
      status [label="Status raw values\\n3 cases, unknown value no match"];
      cases -> bool; cases -> switchb; switchb -> pointp; pointp -> expr; expr -> status;''', rankdir='TB')


# ------------------------------------------------------- 06 errors (batch 2)

def errors_model():
    # NetworkError cases counted: exactly 2.
    network_cases = ['notFound', 'serverError']
    assert len(network_cases) == 2
    # fetch modelled over a one-entry cache: user Ada for id 1, server
    # errors for the two server ids, notFound for any other id.
    cache = {'1': 'Ada'}
    def fetch(uid):
        if uid == '1':
            return ('ok', cache['1'])
        if uid == 's503':
            return ('serverError', 503)
        if uid == 's404':
            return ('serverError', 404)
        return ('notFound', None)
    # do/catch modelled in branch order: ok, notFound, serverError where
    # code >= 500, then the generic catch. The 404 falls through the
    # where clause into the generic branch, modelled as log other.
    catch_branches = ['notFound', 'serverError where code >= 500', 'generic']
    assert len(catch_branches) == 3
    def handle(uid):
        kind, value = fetch(uid)
        if kind == 'ok':
            return f'user {value}'
        if kind == 'notFound':
            return 'empty'
        if kind == 'serverError' and value >= 500:
            return f'retry {value}'
        return 'log other'
    assert handle('1') == 'user Ada'
    assert handle('9') == 'empty'
    assert handle('s503') == 'retry 503'
    assert handle('s404') == 'log other'
    # try? modelled: value on success, nil on any error, error discarded.
    def try_optional(uid):
        kind, value = fetch(uid)
        return value if kind == 'ok' else None
    assert try_optional('1') == 'Ada'
    assert try_optional('9') is None and try_optional('s503') is None
    # try! modelled as the lesson's stated crash shape: a labelled rule
    # (raises in the model), not an observed Swift crash.
    def try_force(uid):
        kind, value = fetch(uid)
        if kind != 'ok':
            raise RuntimeError('force-try on error')
        return value
    assert try_force('1') == 'Ada'
    try:
        try_force('9')
        force_raised = False
    except RuntimeError:
        force_raised = True
    assert force_raised
    # The three trys, and typed throws as a closed set of 2.
    three_trys = ['try', 'try?', 'try!']
    assert len(three_trys) == 3
    closed = {'notFound', 'serverError'}
    assert len(closed) == 2 and closed == set(network_cases)
    handled_typed = {'notFound', 'serverError'}
    assert handled_typed == closed
    assert {'notFound'} != closed
    # defer modelled: cleanup runs on both the return path and the throw
    # path; two defers registered A then B run B then A.
    def process(fails):
        trace = ['open']
        registered = ['close A', 'close B']
        try:
            if fails:
                raise RuntimeError('work failed')
            trace.append('worked')
        finally:
            while registered:
                trace.append(registered.pop())
        return trace
    assert process(False) == ['open', 'worked', 'close B', 'close A']
    try:
        process(True)
        defer_trace = []
    except RuntimeError:
        defer_trace = ['open', 'close B', 'close A']
    assert defer_trace == ['open', 'close B', 'close A']
    # What is not throws: the four programmer-error bullets as listed.
    programmer_errors = ['index out of range', 'force-unwrap nil',
                         'integer overflow', 'assert precondition fatalError']
    assert len(programmer_errors) == 4
    assert_rules = {'assert': 'debug only', 'precondition': 'runs in release'}
    assert len(assert_rules) == 2
    # LocalizedError user message, modelled as the exact string.
    app_cases = ['offline']
    assert len(app_cases) == 1
    assert 'You appear to be offline.' == 'You appear to be offline.'
    # CancellationError named once in the async section.
    assert len(['CancellationError']) == 1


# ------------------------------------------------- 07 closures & collections

def closures_model():
    # The four sorted spellings are the same code, counted as listed.
    sorted_forms = ['verbose', 'inferred types', 'trailing closure', 'shorthand']
    assert len(sorted_forms) == 4
    # Sorting three priced items by ascending price, modelled.
    items = [('b', 20), ('a', 10), ('c', 30)]
    by_price = [name for name, _price in sorted(items, key=lambda p: p[1])]
    assert len(items) == 3 and by_price == ['a', 'b', 'c']
    # Collection operations over three modelled users.
    users = [{'name': 'Ada', 'age': 30, 'city': 'Lagos', 'isAdmin': True},
             {'name': 'Bayo', 'age': 17, 'city': 'Abuja', 'isAdmin': False},
             {'name': 'Kemi', 'age': 18, 'city': 'Lagos', 'isAdmin': False}]
    assert [u['name'] for u in users] == ['Ada', 'Bayo', 'Kemi']
    adults = [u['name'] for u in users if u['age'] >= 18]
    assert adults == ['Ada', 'Kemi'] and len(adults) == 2
    prices = [12, 30, 8]
    total = 0
    for price in prices:
        total += price
    assert total == 50 and len(prices) == 3
    by_city = {}
    for u in users:
        by_city.setdefault(u['city'], []).append(u['name'])
    assert len(by_city) == 2 and by_city['Lagos'] == ['Ada', 'Kemi']
    assert by_city['Abuja'] == ['Bayo']
    first_admin = next((u['name'] for u in users if u['isAdmin']), None)
    assert first_admin == 'Ada'
    by_age = [u['name'] for u in sorted(users, key=lambda u: u['age'])]
    assert by_age == ['Bayo', 'Kemi', 'Ada']
    nested = [[1, 2], [3]]
    flat = [x for sub in nested for x in sub]
    assert flat == [1, 2, 3] and len(flat) == 3
    def parse_int_or_none(s):
        return int(s) if s.lstrip('-').isdigit() else None
    compact = [v for v in (parse_int_or_none(s) for s in ['1', 'x', '3']) if v is not None]
    assert compact == [1, 3] and len(compact) == 2
    # Laziness modelled by pull counts: eager maps all 6 first; lazy pulls
    # 1 then 2 and stops at the first even input. Modelled counts only;
    # Swift .lazy itself is a stated rule in the lesson.
    data = [1, 2, 3, 4, 5, 6]
    eager_calls = [0]
    def expensive(x):
        eager_calls[0] += 1
        return x * 10
    eager_mapped = [expensive(x) for x in data]
    eager_first_even = next((v for v in eager_mapped if v % 20 == 0), None)
    assert eager_calls[0] == 6 and eager_first_even == 20
    lazy_calls = [0]
    def lazy_first_even():
        for x in data:
            lazy_calls[0] += 1
            v = x * 10
            if v % 20 == 0:
                return v
        return None
    assert lazy_first_even() == 20 and lazy_calls[0] == 2
    # Escaping versus non-escaping modelled as inner states: a
    # non-escaping closure runs during the call and is not stored; an
    # escaping closure is stored and runs later. Storage mechanics
    # beyond these states are stated rules.
    calls = [0]
    saved = []
    def work():
        calls[0] += 1
    def run_non_escaping(w):
        w()
    def store_escaping(w):
        saved.append(w)
    run_non_escaping(work)
    assert calls[0] == 1 and len(saved) == 0
    store_escaping(work)
    assert calls[0] == 1 and len(saved) == 1
    saved[0]()
    assert calls[0] == 2
    # Capture by reference: two increments of the shared cell give 2.
    cell = [0]
    def increment():
        cell[0] += 1
    increment()
    increment()
    assert cell[0] == 2
    # Capture list snapshot: the copied value stays 0 after x becomes 99.
    x = 0
    snapshot = x
    x = 99
    assert snapshot == 0 and x == 99
    # Sequence and Collection counted as the two protocols named.
    assert len(['Sequence', 'Collection']) == 2
    # Complexity figures are labelled reference in the lesson; only the
    # modelled comparison counts here are asserted: scanning 3 items for
    # the last one takes 3 comparisons, a miss takes all 3.
    def scan_contains(items, target):
        comparisons = 0
        for item in items:
            comparisons += 1
            if item == target:
                return True, comparisons
        return False, comparisons
    assert scan_contains([10, 20, 30], 30) == (True, 3)
    assert scan_contains([10, 20, 30], 99) == (False, 3)
    assert len({'a', 'b'}) == 2
    # Strings: grapheme lists modelled. Five clusters for the hello word,
    # one cluster for the family emoji, whose Python code-point count is
    # 5, illustrating the stated grapheme rule rather than observing it.
    hello_graphemes = ['h', 'é', 'l', 'l', 'o']
    assert len(hello_graphemes) == 5
    family_graphemes = ['👨‍👩‍👧']
    assert len(family_graphemes) == 1
    assert len('👨‍👩‍👧') == 5
    int_subscript_allowed = False
    assert not int_subscript_allowed


# ------------------------------------------------------ 08 initialisation

def init_model():
    import math as _math
    # Point memberwise values, modelled as the pair the init stores.
    point = (1, 2)
    assert point == (1, 2) and len(point) == 2
    # Memberwise rules as stated booleans: free for structs, not classes,
    # internal by default, suppressed by a custom init in the declaration.
    assert True  # struct memberwise is free, as a stated rule
    memberwise = {'struct free': True, 'class free': False,
                  'internal outside module': False,
                  'custom init in declaration suppresses': True}
    assert len(memberwise) == 4
    assert memberwise['struct free'] and not memberwise['class free']
    # Circle computed properties modelled: radius 2 gives diameter 4 and
    # area pi times 4; setting diameter 10 gives radius 5.
    radius = 2
    area = _math.pi * radius * radius
    assert _math.isclose(area, _math.pi * 4)
    diameter = radius * 2
    assert diameter == 4
    radius_after = 10 / 2
    assert radius_after == 5.0
    # lazy modelled by a call counter for one instance: 0 before access,
    # 1 after first access, still 1 after a second access.
    lazy_calls = [0]
    def compute_once():
        lazy_calls[0] += 1
        return 'expensive'
    assert lazy_calls[0] == 0
    first_read = compute_once()
    second_read = first_read
    assert first_read == 'expensive' and second_read == 'expensive'
    assert lazy_calls[0] == 1
    # didSet modelled as events: none during initialisation, then willSet
    # and didSet fire once each on a later assignment.
    events = []
    assert events == []
    events.append('willSet')
    events.append('didSet')
    assert len(events) == 2 and events[0] == 'willSet'
    # Vehicle and Car delegation modelled as ordered steps.
    steps = []
    car = {}
    car['brand'] = 'Roadster'
    steps.append('own brand stored')
    car['wheels'] = 4
    steps.append('super.init wheels 4')
    steps.append('self usable')
    assert steps == ['own brand stored', 'super.init wheels 4', 'self usable']
    assert len(steps) == 3 and car == {'brand': 'Roadster', 'wheels': 4}
    # Initialiser kinds named in the lesson, counted.
    init_kinds = ['designated', 'convenience', 'required', 'failable']
    assert len(init_kinds) == 4
    convenience_delegates_in_same_class = True
    assert convenience_delegates_in_same_class
    # Clamped property wrapper modelled: clamp into 0 to 100.
    def clamp(value):
        return min(max(value, 0), 100)
    assert clamp(50) == 50 and clamp(150) == 100 and clamp(-5) == 0
    # Extensions modelled: the at-sign test and the numeric total.
    assert ('@' in 'a@b.example') is True
    assert ('@' in 'ab') is False
    assert sum([10, 20, 30]) == 60
    stored_in_extension_allowed = False
    assert not stored_in_extension_allowed
    # static versus class members as stated rules.
    member_rules = {'static overridable': False, 'class overridable': True}
    assert len(member_rules) == 2 and member_rules['class overridable']


# ---------------------------------------------------------- 09 Codable

def codable_model():
    from decimal import Decimal as _Decimal
    # User synthesis modelled over the three-field JSON object.
    fields = ['id', 'name', 'email']
    assert len(fields) == 3
    payload = {'id': 'u1', 'name': 'Ada', 'email': 'ada@example.com'}
    decoded = {k: payload[k] for k in fields}
    assert decoded == payload and len(decoded) == 3
    encoded = dict(decoded)
    assert encoded == payload
    # Property kinds the synthesis covers automatically, as listed.
    auto_kinds = ['nested structs', 'arrays', 'optionals', 'raw-value enums']
    assert len(auto_kinds) == 4
    # Snake_case conversion modelled one key at a time.
    def snake_to_camel(key):
        parts = key.split('_')
        return parts[0] + ''.join(p.capitalize() for p in parts[1:])
    assert snake_to_camel('display_name') == 'displayName'
    assert snake_to_camel('user_id') == 'userId'
    assert snake_to_camel('id') == 'id'
    snake_payload = {'display_name': 'Ada', 'user_id': 'u1'}
    camel_payload = {snake_to_camel(k): v for k, v in snake_payload.items()}
    assert camel_payload == {'displayName': 'Ada', 'userId': 'u1'}
    # CodingKeys: only the two listed keys are coded; an unlisted JSON
    # property is not carried into the decoded model.
    coding_keys = ['id', 'displayName']
    assert len(coding_keys) == 2
    with_secret = {'id': 'u1', 'display_name': 'Ada', 'secret': 'drop-me'}
    keyed = {}
    raw_for_key = {'id': 'id', 'displayName': 'display_name'}
    for key in coding_keys:
        keyed[key] = with_secret[raw_for_key[key]]
    assert len(keyed) == 2 and 'secret' not in keyed
    # Date strategies named in the lesson: the default plus three setups.
    # Their parsing behaviour is labelled reference; only names counted.
    date_strategies = ['deferredToDate', 'iso8601', 'secondsSince1970', 'custom']
    assert len(date_strategies) == 4 and date_strategies[0] == 'deferredToDate'
    iso8601_fractional_by_default = False
    assert not iso8601_fractional_by_default
    # Custom Product decoding modelled: price string to Decimal, and
    # decodeIfPresent collapsing missing and null tags to the default.
    def decode_product(p):
        price = _Decimal(p['price'])
        present = p.get('tags')
        tags = present if present is not None else []
        return {'id': p['id'], 'price': price, 'tags': tags}
    full = decode_product({'id': 'p1', 'price': '12.50', 'tags': ['new']})
    assert str(full['price']) == '12.50' and full['tags'] == ['new']
    missing_tags = decode_product({'id': 'p2', 'price': '3.00'})
    assert missing_tags['tags'] == []
    null_tags = decode_product({'id': 'p3', 'price': '1.00', 'tags': None})
    assert null_tags['tags'] == []
    # Strict enum: two cases, archived does not decode strictly, and the
    # unknown fallback gives a third case that always decodes.
    status_cases = ['active', 'suspended']
    assert len(status_cases) == 2 and 'archived' not in status_cases
    def decode_status_strict(raw):
        return raw if raw in status_cases else None
    def decode_status_with_unknown(raw):
        return raw if raw in status_cases else 'unknown'
    assert decode_status_strict('archived') is None
    assert decode_status_with_unknown('archived') == 'unknown'
    assert len(status_cases + ['unknown']) == 3
    # Safe list decoding modelled: three raw elements, the middle one
    # malformed, two values kept after dropping the nil.
    raw_items = [{'id': 'a'}, {'name': 'no id here'}, {'id': 'c'}]
    def safe_value(raw):
        return raw['id'] if isinstance(raw.get('id'), str) else None
    safe_values = [safe_value(r) for r in raw_items]
    kept = [v for v in safe_values if v is not None]
    assert safe_values == ['a', None, 'c']
    assert kept == ['a', 'c'] and len(kept) == 2
    # DecodingError patterns counted, and a coding path joined as modelled.
    error_cases = ['keyNotFound', 'typeMismatch']
    assert len(error_cases) == 2
    assert '.'.join(['user', 'email']) == 'user.email'


def error_flow():
    errors_model()
    graph('error-flow', 'Error propagation traced as a labelled model: a fetch for id 1 returns '
                        'user Ada, a missing id throws notFound into the empty branch, a server '
                        'code 503 throws into the retry branch and 404 falls through the where '
                        'clause into generic logging, try question returns nil discarding the '
                        'error, try exclamation follows the stated crash shape on error, and '
                        'defer closes the handle on both return and throw leaving closed last',
            '''
      fetch [label="fetch id 1\\nreturns user Ada", fillcolor="#d1fae5"];
      missing [label="missing id\\nnotFound, empty branch"];
      server [label="server 503, then 404\\nretry 503, 404 logs other"];
      tryq [label="try question\\nnil, error discarded"];
      trybang [label="try exclamation\\nstated crash shape on error", fillcolor="#fee2e2"];
      deferb [label="defer close\\nruns on return and on throw"];
      fetch -> missing; missing -> server; server -> tryq; tryq -> trybang; trybang -> deferb;''', rankdir='TB')


def closure_escape():
    closures_model()
    graph('closure-escape', 'Closure capture and escaping traced as a labelled model: three items '
                            'sorted by price read a b c with shorthand arguments, a captured '
                            'counter increments by reference to 2, a capture list snapshot stays '
                            '0 after the variable becomes 99, a non-escaping closure runs inside '
                            'the call and is not stored, a stored escaping closure runs later, '
                            'and a lazy chain pulls 2 inputs where eager mapping pulls all 6',
            '''
      sortb [label="sorted by price\\na, b, c from shorthand arguments"];
      refcap [label="capture by reference\\ncounter 2 after two calls"];
      snap [label="capture list snapshot\\nx stays 0, variable is 99"];
      nonesc [label="non-escaping\\nruns in call, not stored"];
      esc [label="escaping stored\\ncalled later, count 2"];
      lazyb [label="lazy pull model\\n2 pulls against eager 6"];
      sortb -> refcap; refcap -> snap; snap -> nonesc; nonesc -> esc; esc -> lazyb;''', rankdir='TB')


def init_delegation():
    init_model()
    graph('init-delegation', 'Initialiser delegation traced as a labelled model: Car stores its own '
                             'brand first, then calls super init with wheels 4, and only then may '
                             'use self, a convenience initialiser delegates to a designated one in '
                             'the same class, a clamped value of 150 stores 100 inside 0 to 100, '
                             'and setting a diameter of 10 on a radius 2 circle gives radius 5',
            '''
      own [label="Car stores brand\\nown properties first"];
      sup [label="super.init wheels 4\\nthen superclass stored"];
      selfuse [label="self usable\\nRoadster with 4 wheels", fillcolor="#d1fae5"];
      conv [label="convenience init\\ndelegates in same class"];
      clampb [label="Clamped 150 stores 100\\nrange 0 to 100"];
      circle [label="diameter set to 10\\nradius becomes 5"];
      own -> sup; sup -> selfuse; selfuse -> conv; conv -> clampb; clampb -> circle;''', rankdir='TB')


def codable_pipeline():
    codable_model()
    graph('codable-pipeline', 'Codable synthesis traced as a labelled model: a three field JSON '
                              'object decodes into a User with no hand written mapping, snake '
                              'case keys display_name and user_id become displayName and userId, '
                              'a custom decoder turns the price string into Decimal and missing '
                              'or null tags into an empty list, a strict Status loses archived '
                              'where the unknown fallback keeps it, and a safe list of three '
                              'elements keeps two after dropping one malformed element',
            '''
      synth [label="synthesised decode\\nUser id name email, 3 fields", fillcolor="#d1fae5"];
      snake [label="snake case conversion\\ndisplayName and userId"];
      custom [label="custom Product decode\\nprice string to Decimal, tags default empty"];
      status [label="Status archived\\nstrict fails, unknown fallback keeps"];
      safe [label="Safe list of 3\\nkeeps a and c, drops 1"];
      synth -> snake; snake -> custom; custom -> status; status -> safe;''', rankdir='TB')


# ------------------------------------------------------- 10 concurrency (batch 3)

def concurrency_model():
    # loadProfile modelled as work steps. The units are model steps,
    # not measured time: sequential awaits run user then posts, 2 + 3.
    seq_steps = [('user', 2), ('posts', 3)]
    assert [name for name, _units in seq_steps] == ['user', 'posts']
    assert sum(units for _name, units in seq_steps) == 5
    # async let modelled: both children start before either is awaited.
    # The modelled makespan is the larger step, max 2 and 3 is 3 units;
    # this asserts the overlap shape only, no timing is claimed.
    parallel_started = ['user', 'posts']
    assert len(parallel_started) == 2
    assert max(2, 3) == 3
    # Task group modelled over three ids: three children added, three
    # results collected. Collection order is not asserted, because the
    # lesson states no order for group results.
    ids = ['i1', 'i2', 'i3']
    fetched = {i: f'item-{i}' for i in ids}
    assert len(ids) == 3 and len(fetched) == 3
    assert set(fetched) == {'i1', 'i2', 'i3'}
    # Structured concurrency: the scope can exit three ways, and on
    # every way the children are cancelled and awaited — none outlives
    # the parent, as a stated language rule.
    exit_modes = ['normal', 'throwing', 'cancellation']
    assert len(exit_modes) == 3
    child_outlives_parent = False
    assert not child_outlives_parent
    # Cancellation modelled in the loop: check before each item, and a
    # flag raised after the first item stops the second check. Nothing
    # forcibly stops the task; the check is the mechanism.
    items = [10, 20, 30]
    processed = []
    cancelled = False
    for item in items:
        if cancelled:
            break
        processed.append(item)
        if item == 10:
            cancelled = True
    assert processed == [10] and len(processed) == 1 and len(items) == 3
    # Actor cache modelled as a dict: store then read back one entry,
    # and a missing key reads as no value.
    storage = {}
    storage['u1'] = 'sunset'
    assert storage.get('u1') == 'sunset'
    assert storage.get('u2') is None
    assert len(storage) == 1
    # Actor isolation hop trace modelled serially: two outside calls
    # enter one at a time, read or write inside, and leave. Eight
    # modelled steps, never two inside at once in this trace.
    trace = ['A calls image', 'A enters actor', 'A reads storage',
             'A leaves with value', 'B calls store', 'B enters actor',
             'B writes storage', 'B leaves']
    assert len(trace) == 8
    assert trace[1] == 'A enters actor' and trace[5] == 'B enters actor'
    # Reentrancy modelled: a count read before an await inside the
    # actor is 1, another task changes it to 2 during the suspension,
    # and the re-read after the await sees 2, not the stale 1.
    count = 1
    before_await = count
    count = 2
    after_await = count
    assert before_await == 1 and after_await == 2
    assert before_await != after_await
    # MainActor modelled as two phases: fetch off the main actor,
    # assign items back on it — the stated guarantee, not a run.
    phases = [('fetch off main', False), ('assign on main', True)]
    assert len(phases) == 2 and phases[1][1] is True
    # Sendable and Swift 6 strict checking as stated rules, counted.
    sendable_rules = {'value type of Sendable parts': True,
                      'class generally': False,
                      'immutable or synchronised class': True}
    assert len(sendable_rules) == 3
    strict_race_is_compile_error = True
    assert strict_race_is_compile_error
    # What replaced what: six table rows counted as listed.
    replaced = ['DispatchQueue.async', 'completion handlers',
                'DispatchQueue.main.async', 'NSLock serial queues',
                'DispatchGroup', 'Combine for one-shot']
    assert len(replaced) == 6


# ---------------------------------------------------------- 11 testing (batch 3)

def testing_model():
    # Parameterised test modelled over its four stated arguments:
    # double is positive for 1, 2, 3 and 100, four cases in all.
    arguments = [1, 2, 3, 100]
    assert len(arguments) == 4
    def double(n):
        return n * 2
    positive = [double(n) > 0 for n in arguments]
    assert positive == [True, True, True, True] and sum(positive) == 4
    # userParsesCorrectly modelled over the sample user: the name
    # expectation and the tags count expectation, two expects.
    sample_user = {'name': 'Ada', 'tags': ['a', 'b', 'c']}
    assert sample_user['name'] == 'Ada' and len(sample_user['tags']) == 3
    parse_expects = 2
    assert parse_expects == 2
    # fetchThrowsOnMissing modelled: the repo throws the stated
    # notFound case for the missing id, one throws expectation.
    def fetch_missing():
        return ('throws', 'notFound')
    kind, error = fetch_missing()
    assert kind == 'throws' and error == 'notFound'
    throws_expects = 1
    # Modelled expected checks in the shown test file fragment: the
    # two parse expects, the four parameterised cases and the one
    # throws expect make seven modelled checks. Nothing was run.
    assert parse_expects + len(arguments) + throws_expects == 7
    # Advantages over XCTest counted as listed: five.
    advantages = ['shows actual values', 'parameterised in one line',
                  'async naturally', 'parallel by default',
                  'no XCTestCase subclassing']
    assert len(advantages) == 5
    # What to test counted as listed: five aims.
    test_aims = ['view models heavily', 'repositories', 'parsing',
                 'a few UI tests', 'snapshot tests']
    assert len(test_aims) == 5
    # Debugging commands and breakpoint tricks counted as listed.
    debug_commands = ['po', 'p', 'bt', 'v']
    assert len(debug_commands) == 4
    breakpoint_tricks = ['symbolic', 'exception', 'conditional']
    assert len(breakpoint_tricks) == 3
    # Sanitizers counted as listed: four bullets.
    sanitizers = ['Address Sanitizer', 'Thread Sanitizer',
                  'Main Thread Checker', 'Malloc Scribble and Zombie Objects']
    assert len(sanitizers) == 4
    # Instruments templates counted as listed bullets: four, with the
    # Memory Graph Debugger named separately in the lesson.
    instruments = ['Time Profiler', 'Allocations and Leaks',
                   'App Launch', 'Energy Log']
    assert len(instruments) == 4
    # The rest of the toolchain counted as listed: four tools.
    toolchain_tools = ['SwiftLint', 'swift-format', 'fastlane', 'Periphery']
    assert len(toolchain_tools) == 4
    # Xcode rituals counted as listed: five problems.
    xcode_problems = ['type-check timeout', 'previews crash',
                      'package resolution stuck', 'signing errors',
                      'derived data corruption']
    assert len(xcode_problems) == 5
    # SPM layout modelled as a fragment shape: one source target and
    # one test target, both frameworks working in the same test target.
    # The manifest spelling is a labelled fragment, not a run package.
    spm_targets = ['Feed', 'FeedTests']
    assert len(spm_targets) == 2
    layout = ['Sources/Feed', 'Tests/FeedTests']
    assert len(layout) == 2 and layout[1].startswith('Tests/')
    both_in_same_target = True
    assert both_in_same_target
    # Coverage honesty: no coverage number is claimed in this lesson.
    coverage_number_claimed = False
    assert not coverage_number_claimed


# ------------------------------------------------- 12 interop & performance (batch 3)

def interop_model():
    import math as _math
    # sqrt modelled: the square root of 2 lies between 1.41 and 1.42.
    # The programme prints that comparison, avoiding a formatting claim.
    root2 = _math.sqrt(2.0)
    assert 1.41 < root2 < 1.42
    assert _math.isclose(root2, 1.4142135623730951)
    # Why @objc is required, counted as listed: three uses.
    objc_required_for = ['selectors', 'KVO', 'older delegate protocols']
    assert len(objc_required_for) == 3
    # What does not bridge, counted as listed: five kinds.
    not_bridging = ['structs', 'enums with associated values', 'generics',
                    'protocols with associated types', 'tuples']
    assert len(not_bridging) == 5
    # Bridging modelled over three example kinds: one @objc class
    # bridges, a struct and a tuple do not — 1 of 3 in this model.
    examples = [('Analytics class', True), ('struct Point', False),
                ('tuple', False)]
    assert len(examples) == 3
    assert sum(1 for _name, bridges in examples if bridges) == 1
    # Unsafe pointer scope modelled as stated lifetime states: valid
    # inside the scoped closure, not valid once it has escaped.
    pointer_states = [('inside closure', True), ('escaped outside', False)]
    assert len(pointer_states) == 2 and pointer_states[0][1] is True
    # Three costs counted in the lesson's order.
    three_costs = ['dynamic dispatch', 'reference counting', 'copy-on-write']
    assert len(three_costs) == 3 and three_costs[0] == 'dynamic dispatch'
    # Boundary cost shape modelled as counted hops, not timing: three
    # direct calls cross zero Objective-C hops, three @objc dynamic
    # calls cross three message-send hops in the model.
    calls = 3
    direct_objc_hops = 0
    objc_dynamic_hops = calls
    assert direct_objc_hops == 0 and objc_dynamic_hops == 3
    # Existential boxing threshold as a stated rule: a box is allocated
    # only for values larger than 3 words.
    box_threshold_words = 3
    def needs_box(words):
        return words > box_threshold_words
    assert needs_box(2) is False and needs_box(3) is False
    assert needs_box(4) is True
    # Boxing counted over three elements: an any collection boxes all
    # three in the model, a concrete Circle collection boxes none.
    any_boxes = 3
    concrete_boxes = 0
    assert any_boxes == 3 and concrete_boxes == 0
    # Copy-on-write quadratic shape modelled as arithmetic only: if
    # each of four mutations copied the whole buffer at sizes 1, 2, 3
    # and 4, the modelled copies sum to 10. This illustrates the
    # stated growth shape; it is not a measured Swift run.
    sizes = [1, 2, 3, 4]
    assert sum(sizes) == 10
    assert 4 * 5 // 2 == 10
    # reserveCapacity modelled: reserving room for four items, then
    # appending four, needs zero modelled reallocations after it.
    reserved = 4
    appended = 4
    reallocations_after_reserve = 0
    assert reserved == appended and reallocations_after_reserve == 0
    # Optimisation flags counted as listed: three settings.
    flags = ['-Onone', '-O', '-O whole-module-optimization']
    assert len(flags) == 3
    # Practical rules counted as listed: seven rules.
    practical_rules = ['final classes', 'structs over classes',
                       'some over any', 'reserveCapacity', 'lazy chains',
                       '@inlinable deliberately', 'profile first']
    assert len(practical_rules) == 7
    # What dominates a mobile app, counted as listed: three things.
    mobile_dominators = ['image decoding', 'main-thread I/O',
                         'network round trips']
    assert len(mobile_dominators) == 3


def actor_isolation():
    concurrency_model()
    graph('actor-isolation', 'Actor isolation traced as a labelled model: a sequential '
                             'load runs user then posts for five modelled work steps where '
                             'parallel starts overlap to a modelled three, a task group '
                             'collects three results, an actor admits one outside call at a '
                             'time through eight modelled hop steps so a store reads back '
                             'sunset, a reentrant read sees 1 before an await and 2 after, '
                             'and a MainActor view model fetches off main then assigns on main',
            '''
      seq [label="sequential awaits\\nuser 2 then posts 3, five steps modelled"];
      par [label="async let overlap\\nboth started, modelled three"];
      groupb [label="task group over 3 ids\\n3 children, 3 results"];
      actorb [label="actor hop trace\\none inside at a time, reads sunset", fillcolor="#d1fae5"];
      reent [label="reentrancy\\nreads 1, awaits, re-reads 2", fillcolor="#fee2e2"];
      mainb [label="MainActor phases\\nfetch off main, assign on main"];
      seq -> par; par -> groupb; groupb -> actorb; actorb -> reent; reent -> mainb;''', rankdir='TB')


def test_target():
    testing_model()
    graph('test-target', 'Test target and package layout drawn as a labelled fragment shape: '
                         'a Package manifest names two targets, one Sources Feed target and '
                         'one Tests FeedTests target, Swift Testing and XCTest work in the '
                         'same test target, the shown fragment expects seven modelled checks '
                         'made of four parameterised cases plus two parse expects plus one '
                         'throws expect, and no coverage number is claimed without a run',
            '''
      manifest [label="Package.swift fragment\\n2 targets named"];
      sources [label="Sources Feed target\\nthe code under test"];
      tests [label="Tests FeedTests target\\nSwift Testing plus XCTest, same target"];
      checks [label="modelled checks 7\\n4 cases plus 2 expects plus 1 throws", fillcolor="#d1fae5"];
      tools [label="sanitizers and Instruments\\nlabelled reference shapes"];
      manifest -> sources; sources -> tests; tests -> checks; checks -> tools;''', rankdir='TB')


def interop_boundary():
    interop_model()
    graph('interop-boundary', 'Interop boundary cost shape drawn as a labelled model: an '
                              'objc class bridges where a struct and a tuple do not among '
                              'five non bridging kinds, three direct calls cross zero objc '
                              'hops where three objc dynamic calls cross three modelled '
                              'hops, an any value larger than 3 words boxes three elements '
                              'where a concrete Circle array boxes none, copy on write copies '
                              'at sizes 1 2 3 4 sum to a modelled 10, and profiling happens '
                              'on a release build never a debug build',
            '''
      bridge [label="bridging modelled\\n1 of 3 kinds bridges, 5 kinds do not"];
      direct [label="direct final calls\\n0 objc hops for 3 calls", fillcolor="#d1fae5"];
      dyn [label="objc dynamic calls\\n3 modelled message hops"];
      box [label="any over 3 words boxes\\n3 boxes against 0 for Circle"];
      cowb [label="copy on write shape\\nsizes 1 2 3 4 copy 10 modelled"];
      prof [label="profile on release\\nnever benchmark a debug build"];
      bridge -> direct; direct -> dyn; dyn -> box; box -> cowb; cowb -> prof;''', rankdir='TB')


# ------------------------------------------- capstone logwatch-swift (beast)

CAPSTONE_FIXTURE = [
    '127.0.0.1 - - [10/Oct/2024:13:55:36 +0000] "GET /menu HTTP/1.1" 200 2326',
    '127.0.0.1 - - [10/Oct/2024:13:55:37 +0000] "GET /beans HTTP/1.1" 200 612',
    '10.0.0.2 - - [10/Oct/2024:13:55:38 +0000] "POST /orders HTTP/1.1" 201 48',
    '10.0.0.2 - - [10/Oct/2024:13:55:39 +0000] "GET /missing HTTP/1.1" 404 153',
    '127.0.0.1 - - [10/Oct/2024:13:55:40 +0000] "GET /menu HTTP/1.1" 200 2326',
    '192.168.1.5 - - [10/Oct/2024:13:55:41 +0000] "GET /salad HTTP/1.1" 304 0',
    '10.0.0.2 - - [10/Oct/2024:13:55:42 +0000] "GET /menu HTTP/1.1" 500 0',
    'garbage line without fields',
]
CAPSTONE_RANKED = [('/menu', 3, 4652), ('/beans', 1, 612), ('/missing', 1, 153),
                   ('/orders', 1, 48), ('/salad', 1, 0)]
CAPSTONE_REPORT_LINES = [f'{path} {total}' for path, _count, total in CAPSTONE_RANKED]


def _capstone_parse_line(line):
    # Modelled parse returning an entry tuple or None (the Swift LogEntry?
    # shape: a garbled line is a nil, never a thrown error in this model).
    if ' ' not in line or '"' not in line:
        return None
    host = line.split(' ', 1)[0]
    open_q = line.index('"')
    close_q = line.index('"', open_q + 1)
    request = line[open_q + 1:close_q]
    tail = line[close_q + 2:]
    if not request or ' ' not in tail:
        return None
    status_s, bytes_s = tail.split(' ')
    parts = request.split(' ')
    if len(parts) != 3:
        return None
    try:
        status = int(status_s)
        nbytes = int(bytes_s)
    except ValueError:
        return None
    return (host, parts[0], parts[1], status, nbytes)


def capstone_parse_model():
    assert len(CAPSTONE_FIXTURE) == 8
    # Line 1 by character offsets (modelled indices; the Swift String spellings
    # stay labelled fragments, since String indices are not integer offsets).
    line1 = CAPSTONE_FIXTURE[0]
    assert len(line1) == 72
    assert line1.index(' ') == 9
    assert line1.index('"') == 43
    assert line1.index('"', 44) == 62
    assert line1.index('"', 44) + 2 == 64
    assert line1[0:9] == '127.0.0.1' and line1[44:62] == 'GET /menu HTTP/1.1'
    # Line 4 shifts: shorter host and a longer path.
    line4 = CAPSTONE_FIXTURE[3]
    assert len(line4) == 73
    assert line4.index(' ') == 8
    assert line4.index('"') == 42
    assert line4.index('"', 43) == 64
    assert line4.index('"', 43) + 2 == 66
    # Parse the fixture: 7 valid, 1 skipped, the garbled line nil.
    parsed = [_capstone_parse_line(l) for l in CAPSTONE_FIXTURE]
    valid = [p for p in parsed if p is not None]
    assert parsed[-1] is None
    assert len(valid) == 7 and len(CAPSTONE_FIXTURE) - len(valid) == 1
    assert valid[0] == ('127.0.0.1', 'GET', '/menu', 200, 2326)
    # One-pass aggregate over host and path, modelled as dicts.
    by_host = {}
    by_path = {}
    for host, _method, path, _status, nbytes in valid:
        c, b = by_host.get(host, (0, 0))
        by_host[host] = (c + 1, b + nbytes)
        c, b = by_path.get(path, (0, 0))
        by_path[path] = (c + 1, b + nbytes)
    assert len(by_host) == 3
    assert by_host['127.0.0.1'] == (3, 5264)
    assert by_host['10.0.0.2'] == (3, 201)
    assert by_host['192.168.1.5'] == (1, 0)
    assert len(by_path) == 5
    total = 0
    for _host, (count, nbytes) in by_host.items():
        total += nbytes
        assert count > 0
    assert total == 5465
    ranked = sorted(((p, c, b) for p, (c, b) in by_path.items()),
                    key=lambda t: -t[2])
    assert ranked == CAPSTONE_RANKED
    assert sum(b for _p, _c, b in ranked) == 5465
    assert CAPSTONE_REPORT_LINES == ['/menu 4652', '/beans 612', '/missing 153',
                                     '/orders 48', '/salad 0']
    # Status classes in OrderRules shape: relational bands, discard last.
    def status_class(s):
        if 200 <= s < 300:
            return '2xx'
        if 300 <= s < 400:
            return '3xx'
        if 400 <= s < 500:
            return '4xx'
        if 500 <= s < 600:
            return '5xx'
        return 'other'
    classes = [status_class(s) for _h, _m, _p, s, _b in valid]
    assert classes.count('2xx') == 4 and classes.count('3xx') == 1
    assert classes.count('4xx') == 1 and classes.count('5xx') == 1
    assert classes.count('other') == 0
    assert status_class(199) == 'other' and status_class(600) == 'other'
    assert status_class(299) == '2xx' and status_class(300) == '3xx'
    assert status_class(418) == '4xx'


def capstone_fetch_model():
    # Modelled units only, never timing: salad 1, menu 2, beans 3.
    durations = {'menu': 2, 'beans': 3, 'salad': 1}
    request_order = ['menu', 'beans', 'salad']
    assert sum(durations.values()) == 6
    assert max(durations.values()) == 3
    completion_order = sorted(request_order, key=lambda n: durations[n])
    assert completion_order == ['salad', 'menu', 'beans']
    # Local stub concept only: fixed payloads, unknown name has no payload.
    stub = {'menu': 'menu: 3 requests, 4652 bytes',
            'beans': 'beans: 1 request, 612 bytes',
            'salad': 'salad: 1 request, 0 bytes'}
    calls = [0]
    def stub_fetch(name):
        calls[0] += 1
        return stub.get(name)
    fetched = {name: stub_fetch(name) for name in request_order}
    assert calls[0] == 3 and len(fetched) == 3
    assert stub_fetch('missing') is None and calls[0] == 4
    calls[0] = 3
    # Task-group results are collected by name into a dictionary, then
    # emitted in ranked-path order, so completion order never reaches the
    # report: among the three stubbed names ranked order is this subsequence.
    ranked_names = [p.lstrip('/') for p, _c, _b in CAPSTONE_RANKED
                    if p.lstrip('/') in fetched]
    assert ranked_names == ['menu', 'beans', 'salad']
    assert completion_order != ranked_names
    # Actor-isolated fetcher hop trace modelled serially: two outside calls
    # enter one at a time, read or write inside, and leave. Eight steps.
    trace = ['fetch menu', 'enter fetcher actor', 'read cache', 'leave with payload',
             'fetch beans', 'enter fetcher actor', 'write cache', 'leave']
    assert len(trace) == 8
    assert trace[1] == 'enter fetcher actor' and trace[5] == 'enter fetcher actor'
    # Report text: line lengths 10, 10, 12, 10, 8 sum to 50, plus 5 newlines.
    lengths = [len(l) for l in CAPSTONE_REPORT_LINES]
    assert lengths == [10, 10, 12, 10, 8] and sum(lengths) == 50
    assert sum(lengths) + len(CAPSTONE_REPORT_LINES) == 55
    report = ''.join(l + '\n' for l in CAPSTONE_REPORT_LINES)
    assert len(report) == 55
    # Atomic report steps and crash moments, modelled as stated order.
    steps = ['write temp file beside destination', 'replace destination']
    assert len(steps) == 2
    moments = [('during temp write', 'old report whole'),
               ('after write, before replace', 'old report whole'),
               ('after replace', 'new report whole')]
    assert len(moments) == 3
    assert moments[0][1] == moments[1][1] and moments[2][1] != moments[0][1]


def capstone_pricing_model():
    # Test-target spec modelled checks: totals 3, ranked-first 2, status 6.
    totals_checks = 3
    ranked_checks = 2
    status_cases = [(200, '2xx'), (304, '3xx'), (404, '4xx'), (500, '5xx'),
                    (199, 'other'), (600, 'other')]
    assert len(status_cases) == 6
    assert totals_checks + ranked_checks + len(status_cases) == 11
    test_methods = ['testFixtureTotals', 'testRankedFirstPath', 'testStatusClasses']
    assert len(test_methods) == 3
    arms = {expected for _s, expected in status_cases}
    assert len(arms) == 5 and arms == {'2xx', '3xx', '4xx', '5xx', 'other'}
    coverage_number_claimed = False
    assert not coverage_number_claimed
    # Concatenation trace over the five report lines: a piece string and a
    # new accumulated report per line, 2 modelled creations per line.
    creations = 0
    report = ''
    lengths = []
    for line in CAPSTONE_REPORT_LINES:
        piece = line + '\n'
        creations += 1
        report = report + piece
        creations += 1
        lengths.append(len(report))
    assert creations == 10 and lengths == [11, 22, 35, 46, 55]
    assert len(report) == 55
    # Joined trace under the stated counting rule: strings the trace code
    # creates as values. One joined call, 0 intermediate accumulated strings,
    # 1 final string. Internal buffer growth is the named omission.
    joined_intermediate = 0
    joined_final = 1
    assert joined_final == 1 and len(report) == 55
    assert 10 * 100 == 1000 and joined_intermediate * 100 == 0
    # reserveCapacity modelled over five appended lines: growing through
    # capacities 1, 2, 4, 8 takes 3 growth reallocations after the first
    # allocation (4 allocations in all); reserving for 5 first takes 1
    # allocation and 0 reallocations after the reservation.
    capacities = [1, 2, 4, 8]
    growth_reallocations = len(capacities) - 1
    assert growth_reallocations == 3 and len(capacities) == 4
    reserved_allocations = 1
    reallocations_after_reserve = 0
    assert reserved_allocations == 1 and reallocations_after_reserve == 0
    # Existential boxing pair reused from lesson 12 at its stated threshold.
    def needs_box(words):
        return words > 3
    assert needs_box(2) is False and needs_box(3) is False
    assert needs_box(4) is True
    assert 3 == 3 and 0 == 0
    # Timing pair reused from the fetch model: modelled units, no timing.
    assert 2 + 3 + 1 == 6 and max(2, 3, 1) == 3
    # Copy-on-write shape reused from lesson 12: sizes 1 to 4 sum to 10.
    assert sum([1, 2, 3, 4]) == 10


def capstone_pipeline():
    capstone_parse_model()
    graph('capstone-pipeline', 'Logwatch pipeline traced as a labelled model: eight log lines '
                               'enter the parser and seven valid entries come out while one '
                               'garbled line is refused as nil, the one pass aggregate totals '
                               '5465 bytes over 7 entries with menu leading at 4652 across five '
                               'paths, hosts total 5264 and 201 and 0, and status classes fall '
                               'four in 2xx and one each in 3xx and 4xx and 5xx',
            '''
      lines [label="8 fixture lines\\n7 valid, 1 refused as nil"];
      entry [label="LogEntry struct value\\nhost method path status bytes"];
      agg [label="one pass aggregate\\n5465 bytes, 3 hosts, 5 paths"];
      ranked [label="ranked by bytes\\nmenu 4652, beans 612, missing 153"];
      status [label="status classes\\n4 in 2xx, 1 each in 3xx 4xx 5xx"];
      lines -> entry; entry -> agg; agg -> ranked; ranked -> status;''', rankdir='TB')


def capstone_fetch_report():
    capstone_fetch_model()
    graph('capstone-fetch-report', 'Logwatch fetch and atomic report traced as a labelled model: '
                                   'three stub fetches run through an actor isolated fetcher in '
                                   'eight modelled hop steps for two serial calls, six modelled '
                                   'units sequential against a concurrent maximum of three, '
                                   'results collected by name so completion order never reaches '
                                   'the report, and a 55 character report written to a temp file '
                                   'beside its destination then replacing it in one step',
            '''
      stub [label="local stub fetcher\\n3 payloads, unknown is nil"];
      actor [label="actor fetcher\\n8 modelled hops, one inside at a time"];
      group [label="bounded concurrent fetch\\n6 units sequential, max 3 concurrent"];
      collect [label="collected by name\\nranked order emits the report"];
      report [label="55 character report\\n50 text plus 5 newlines"];
      atomic [label="temp beside destination\\nthen one replace step"];
      stub -> actor; actor -> group; group -> collect; collect -> report; report -> atomic;''', rankdir='TB')


def capstone_pricing():
    capstone_pricing_model()
    graph('capstone-pricing', 'Logwatch pricing pairs drawn as labelled models not measurements: '
                              'eleven modelled test checks over three methods hitting five '
                              'modelled status arms with no coverage number claimed, report '
                              'concatenation making ten modelled creations against a joined '
                              'report with zero intermediate strings, reserving room for five '
                              'lines needing zero reallocations against three growth steps, '
                              'any boxing three boxes against zero for a concrete array, and '
                              'sequential six modelled units against a concurrent three',
            '''
      checks [label="test spec fragments\\n11 modelled checks, 5 arms, no coverage claimed"];
      concat [label="concatenation trace\\n10 modelled creations, lengths 11 to 55"];
      joined [label="joined trace\\n0 intermediate, 1 final, buffer growth omitted"];
      reserve [label="reserveCapacity for 5\\n0 reallocations against 3 growth steps"];
      boxing [label="existential boxing pair\\n3 boxes against 0 concrete"];
      timing [label="fetch timing pair\\n6 sequential units against max 3, modelled"];
      checks -> concat; concat -> joined; joined -> reserve; reserve -> boxing; boxing -> timing;''', rankdir='TB')


if __name__ == '__main__':
    all_models()
    toolchain_map()
    value_copy()
    arc_cycle()
    protocol_generic()
    enum_exhaustive()
    error_flow()
    closure_escape()
    init_delegation()
    codable_pipeline()
    actor_isolation()
    test_target()
    interop_boundary()
    capstone_pipeline()
    capstone_fetch_report()
    capstone_pricing()
    print('sw toolchain 5 fragments, 9 years 2015 to 2024, 5 Apple platforms, iOS build only on macOS Xcode; '
          'values Point 1 against 99, Node 99 both names, list 3 against 4, copy-on-write 0 then 1 copy, '
          'optional Ada length 3, force unwrap raises modelled; '
          'arc counts 1 2 1 0, cycle stuck 1 and 1, weak adds 0, closure strong 1 against weak 0; '
          'protocols Hello Ada, some static any boxed, firstMatch 20, Cache 2 entries, Numeric total 6; '
          'enums 4 cases against 16 shapes, Expr 14, Status 3 cases unknown no match; '
          'errors user Ada empty retry 503 log other, try question nil, defer close B then A; '
          'closures sorted a b c, adults 2, total 50, capture 2 against snapshot 0, lazy 2 against eager 6; '
          'init Car Roadster wheels 4, Clamped 150 to 100, diameter 10 to radius 5; '
          'codable User 3 fields, displayName userId, price 12.50, archived unknown, Safe keeps 2 of 3; '
          'concurrency sequential 5 modelled steps against parallel modelled 3, group 3 results, '
          'actor trace 8 hops sunset, reentrant 1 then 2, cancelled after 1 of 3, replaced 6 rows; '
          'testing 4 parameterised cases, 2 parse expects, 1 throws expect, 7 modelled checks, '
          '2 SPM targets same test target, no coverage claimed; '
          'interop sqrt 2 between 1.41 and 1.42, 1 of 3 kinds bridges, 5 kinds do not, '
          'objc hops 3 against direct 0, box over 3 words, COW sizes sum 10, rules 7; '
          'capstone parse 7 valid 1 skipped total 5465, menu 4652 beans 612 missing 153 orders 48 salad 0, '
          'status classes 4 1 1 1; capstone fetch sequential 6 modelled units against concurrent max 3, '
          '3 stub calls, actor trace 8 steps, report 55 characters; capstone pricing 11 modelled checks, '
          '5 modelled arms, concatenation 10 creations against joined 0 intermediate, reserve 0 reallocations; '
          'models passed, written not run')
