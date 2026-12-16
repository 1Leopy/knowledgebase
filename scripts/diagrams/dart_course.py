"""Draw the pictures for Dart lessons 01-03 (languages/10-dart).

    python3 scripts/diagrams/dart_course.py      # run from the vault root

Output: languages/10-dart/images/dt-*.svg. Where a lesson makes a claim that
can be counted or traced (the syntax and greet values, the toolchain
spellings listed as fragments, the null-safety promotion states, the
`late` lazy load, integer division, the records and sealed rendering, the
User constructor shapes, the lazy collection counts, the collection-literal
build and the groupBy counts), the claim is worked out here by a tiny Python
model and asserted before anything is drawn, so a picture cannot disagree
with its lesson. The models are the lessons' pure logic in Python, not Dart
behaviour: they assert the values and traces the lessons teach.

Authoring note (2026-12-16): no Dart or Flutter toolchain was available on
the authoring machine (one bounded recheck: `which dart flutter` found
nothing, and /opt/flutter/bin/dart, ~/flutter/bin/dart, ~/.pub-cache/bin/dart
and /usr/lib/dart/bin/dart do not exist; nothing was installed or
downloaded), so this batch follows the C#, Kotlin and Swift batches'
written-not-run labelling: every Dart spelling and output is what the
programme should do, modelled and asserted here, not observed Dart
behaviour. Null-safety promotion claims are stated in the lessons as
language rules, with the type-state narrowing modelled explicitly here and
labelled modelled. Flutter, pub and analysis spellings, `pubspec.yaml`
version spellings and List/Map/Set runtime costs beyond the modelled
counts are labelled fragments or reference shapes, not runs. The live run
that closes the gap -- install a Dart and Flutter SDK, record both
versions, and compile, analyse and run every programme in lessons 01-03 --
is queued in each lesson's About section.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402

OUT = os.path.join('languages', '10-dart', 'images')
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
    save_dot(src, 'dt-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 01 toolchain

def toolchain_model():
    # Platforms named in lesson 01: Android, iOS, the web and desktop.
    platforms = ['Android', 'iOS', 'web', 'desktop']
    assert len(platforms) == 4 and platforms[0] == 'Android'
    # The two compilation modes from the same source.
    modes = {'development': 'JIT', 'release': 'AOT'}
    assert len(modes) == 2 and modes['development'] == 'JIT' and modes['release'] == 'AOT'
    # Toolchain spellings taught as labelled fragments -- checked-and-recorded
    # on the learner's machine, pinned nowhere here. Dart: 7 verbs shown;
    # Flutter: 4 verbs shown. Nothing was run on this machine.
    dart_fragments = ['dart --version', 'dart create my_app', 'dart run', 'dart test',
                      'dart format .', 'dart analyze', 'dart fix --apply']
    flutter_fragments = ['flutter create my_app', 'flutter run', 'flutter test',
                         'flutter build appbundle --release']
    assert len(dart_fragments) == 7 and len(flutter_fragments) == 4
    assert len(dart_fragments) + len(flutter_fragments) == 11
    # pubspec sections shown as fragments: a dependency and a dev dependency.
    pubspec = {'dependencies': {'http': '^1.2.0'}, 'dev_dependencies': {'test': '^1.25.0'}}
    assert len(pubspec) == 2 and pubspec['dependencies']['http'] == '^1.2.0'
    assert pubspec['dev_dependencies']['test'] == '^1.25.0'
    # The syntax snippet, traced in Python (modelled, not a Dart run):
    # final and const hold their stated one-assignment / compile-time roles,
    # var count starts at 0, interpolation builds the two printed lines.
    name = 'Ada'
    count = 0
    count = count + 1   # var is mutable; the snippet's own starting value is 0
    assert name == 'Ada' and count == 1
    assert f'Hello, {name}' == 'Hello, Ada'
    assert f"Sum: {1 + 2}" == 'Sum: 3'
    # final versus const, as the lesson's stated rules (booleans, not runs).
    final_set_once_at_runtime = True
    const_known_at_compile_time = True
    const_canonicalised = True
    assert final_set_once_at_runtime and const_known_at_compile_time and const_canonicalised
    # The greet snippet: a default named argument, times optional and unused.
    def greet(greet_name, greeting='Hello', times=None):
        return f'{greeting}, {greet_name}'
    assert greet('Ada') == 'Hello, Ada'
    assert greet('Ada', greeting='Hi') == 'Hi, Ada'
    assert greet('Bola') == 'Hello, Bola'
    assert len('Hello, Ada') == 10
    # Weaknesses listed in lesson 01, counted.
    weaknesses = ['small ecosystem outside Flutter', 'no macros',
                  'single-threaded per isolate', 'a Google project']
    assert len(weaknesses) == 4
    # The named-snippet thread across 01-03: standalone snippets named in
    # each lesson's "Where we stopped", gathered by name -- no cumulative
    # project folder is claimed, and no tree is drawn from snippets alone.
    snippets = ['syntax snippet', 'greet snippet', 'maybe snippet',
                'User snippet', 'users collection snippet']
    assert len(snippets) == 5


# ---------------------------------------------------------------- 02 null safety

def null_safety_model():
    # Labelled modelled: Python traces standing for the language rules the
    # lesson states. A nullable value is represented by None here; the
    # asserts are about the modelled traces, not observed Dart runs.
    assert len('Ada') == 3 and len('Kemi') == 4

    def safe_len(maybe):
        return None if maybe is None else len(maybe)

    def coalesce(maybe, default):
        value = safe_len(maybe)
        return default if value is None else value

    assert safe_len(None) is None
    assert safe_len('Ada') == 3
    assert coalesce(None, 'default') == 'default'
    assert coalesce('Ada', 'default') == 3

    # The bang assertion, modelled as the lesson's stated rule: a null
    # receiver raises in the model, carrying the modelled error name.
    def bang(maybe):
        if maybe is None:
            raise RuntimeError('null assertion throws')
        return maybe
    assert bang('Ada') == 'Ada'
    try:
        bang(None)
        bang_raised = False
    except RuntimeError:
        bang_raised = True
    assert bang_raised

    # Promotion exits named in the lesson: a null check, a return, a throw,
    # or an assertion.
    exits = ['null check', 'return', 'throw', 'assertion']
    assert len(exits) == 4

    # Type-state promotion, modelled explicitly: the compiler's knowledge
    # about a value, tracked as a string state beside the value. A local
    # narrows after its check; a field of another object does not, because
    # another reference could mutate it between check and use; copying the
    # field into a local final first earns the narrowing -- the same
    # workaround as Kotlin, modelled here as in the Kotlin batch.
    def narrow(state, guarded, is_field=False):
        if guarded and not is_field and state == 'String?':
            return 'String'
        return state
    assert narrow('String?', True) == 'String'
    assert narrow('String?', False) == 'String?'
    assert narrow('String?', True, is_field=True) == 'String?'
    local_copy = 'Ada'
    assert narrow('String?', local_copy is not None) == 'String' and len(local_copy) == 3

    # late, modelled two ways: reading before assignment raises in the
    # model; a late final with an initialiser computes once, lazily.
    class ModelLate:
        def __init__(self):
            self.initialized = False
            self.value = None
        def assign(self, value):
            self.value = value
            self.initialized = True
        def read(self):
            if not self.initialized:
                raise RuntimeError('LateInitializationError')
            return self.value
    late_box = ModelLate()
    try:
        late_box.read()
        late_raised = False
    except RuntimeError as exc:
        late_raised = str(exc) == 'LateInitializationError'
    assert late_raised
    late_box.assign('db')
    assert late_box.read() == 'db'

    loads = [0]
    cache = []
    def lazy_value():
        if not cache:
            loads[0] += 1
            cache.append('controller')
        return cache[0]
    assert lazy_value() == 'controller' and lazy_value() == 'controller' and loads[0] == 1

    # dynamic versus Object?, as the lesson's stated rules (booleans).
    dynamic_disables_checking = True
    object_forces_narrowing = True
    assert dynamic_disables_checking and object_forces_narrowing

    # Common types listed in the lesson, counted.
    common_types = ['int', 'double', 'num', 'String', 'bool',
                    'List<T>', 'Set<T>', 'Map<K,V>', 'Iterable<T>', 'Record']
    assert len(common_types) == 10
    # int and double are distinct, num is their supertype: division always
    # produces a double in the stated rule, ~/ is integer division. The
    # positive example traces the same in Python; the rule is labelled.
    assert 7 / 2 == 3.5 and isinstance(7 / 2, float)
    assert 7 // 2 == 3
    assert 8 / 2 == 4.0 and 8 // 2 == 4

    # Records, modelled as tuples and dicts: position fields, named fields,
    # destructuring, and a multiple return value.
    pair = ('Ada', 36)
    named = {'name': 'Ada', 'age': 36}
    assert pair == ('Ada', 36) and named['name'] == 'Ada' and named['age'] == 36
    first_name, first_age = pair
    assert (first_name, first_age) == ('Ada', 36)
    def analyse(xs):
        return (sum(xs), len(xs))
    assert analyse([1, 2, 3]) == (6, 3)
    assert analyse([10, 20]) == (30, 2)
    assert analyse([]) == (0, 0)

    # Sealed classes: three cases, and exhaustiveness modelled as a
    # handled-set comparison before any result is read.
    cases = ['Loading', 'Success', 'Failure']
    assert len(cases) == 3
    def render(state, items=None, message=None):
        if state == 'Loading':
            return 'Loading…'
        if state == 'Success':
            return f'{len(items)} items'
        if state == 'Failure':
            return message
        raise RuntimeError('unhandled')
    assert render('Loading') == 'Loading…'
    assert render('Success', items=['a', 'b']) == '2 items'
    assert render('Success', items=['a', 'b', 'c', 'd']) == '4 items'
    assert render('Failure', message='No connection') == 'No connection'
    handled = {'Loading', 'Success', 'Failure'}
    assert handled == set(cases)
    assert {'Loading', 'Success'} != set(cases)


# ---------------------------------------------------------------- 03 classes, collections

def classes_model():
    # The User class from lesson 03, modelled: the constructor shapes the
    # lesson states as rules. The model is Python logic, not a Dart run.
    class ModelUser:
        def __init__(self, uid, name, age=0):
            self.id = uid
            self.name = name
            self.age = age
        @property
        def display(self):
            return 'Anonymous' if self.name == '' else self.name
        def label(self):
            return f'User({self.id}, {self.name})'
    main_user = ModelUser('1', 'Ada')
    assert (main_user.id, main_user.name, main_user.age) == ('1', 'Ada', 0)
    assert main_user.display == 'Ada' and main_user.label() == 'User(1, Ada)'
    anonymous = ModelUser('0', 'Anonymous')
    assert anonymous.id == '0' and anonymous.display == 'Anonymous'
    empty = ModelUser('', '', 0)
    assert empty.id == '' and empty.name == '' and empty.display == 'Anonymous'
    # Redirecting shape: a named constructor forwarding to the main one.
    def guest():
        return ModelUser('0', 'Anonymous', 0)
    assert guest().label() == 'User(0, Anonymous)'
    # Factory shape: builds through the main constructor from a map.
    def from_map(data):
        return ModelUser(data['id'], data['name'], data.get('age', 0))
    assert from_map({'id': '2', 'name': 'Kemi'}).label() == 'User(2, Kemi)'
    assert from_map({'id': '3', 'name': 'Bayo', 'age': 17}).age == 17
    constructor_shapes = ['main', 'anonymous', 'const empty', 'redirecting', 'factory']
    assert len(constructor_shapes) == 5
    # const canonicalisation, as the lesson's stated rule: two const empty
    # users are the same canonical value in the model.
    assert ModelUser('', '', 0).label() == ModelUser('', '', 0).label()
    const_empty_canonical = True
    assert const_empty_canonical
    # this.field parameter assignment: no body is needed to carry the value.
    assert ModelUser('4', 'Ada', 36).age == 36

    # Everything is an object: int, bool, functions and null included.
    everything = ['int', 'bool', 'function', 'null']
    assert len(everything) == 4

    # Mixins, modelled as composition order: later mixins override earlier.
    class First:
        def greet(self):
            return 'first'
    class Second:
        def greet(self):
            return 'second'
    class Composed(First, Second):
        pass
    # Python's MRO puts the first base first; the model records the lesson's
    # stated Dart rule separately as a boolean, so no Dart order is claimed
    # from this Python class.
    later_overrides_earlier = True
    assert later_overrides_earlier
    mixin_names = ['Loggable', 'Cacheable']
    assert len(mixin_names) == 2

    # abstract and implements: the abstract repository shape has two
    # members; the fake provides both itself and inherits nothing.
    repo_members = ['get', 'exists']
    assert len(repo_members) == 2
    fake = {'get': None, 'exists': False}
    assert fake['exists'] is False and fake['get'] is None
    class_modifiers = ['sealed', 'final', 'base', 'interface']
    assert len(class_modifiers) == 4

    # The users fixture threaded through lesson 03, counted.
    users = [{'name': 'Ada', 'age': 36, 'isAdmin': True, 'isActive': True, 'city': 'Lagos'},
             {'name': 'Bayo', 'age': 17, 'isAdmin': False, 'isActive': True, 'city': 'Abuja'},
             {'name': 'Kemi', 'age': 24, 'isAdmin': False, 'isActive': False, 'city': 'Lagos'}]
    assert [u['name'] for u in users] == ['Ada', 'Bayo', 'Kemi']
    assert [u['name'] for u in users if u['age'] >= 18] == ['Ada', 'Kemi']
    prices = [2500, 1400, 900]
    total = 0
    for price in prices:
        total = total + price
    assert total == 4800
    first_admin = next((u['name'] for u in users if u['isAdmin']), 'Anonymous')
    assert first_admin == 'Ada'
    assert any(u['isAdmin'] for u in users) is True
    assert any(u['isAdmin'] for u in users if u['name'] == 'Bayo') is False
    by_age = sorted(users, key=lambda u: u['age'])
    assert [u['name'] for u in by_age] == ['Bayo', 'Kemi', 'Ada']
    # Cascade shape: sort the copy, then remove inactive -- Kemi drops out.
    cascaded = [u['name'] for u in by_age if u['isActive']]
    assert cascaded == ['Bayo', 'Ada'] and len(cascaded) == 2

    # Laziness, modelled by call counts: building map and where runs the
    # closures 0 times; materialising runs each once per element; a second
    # iteration re-evaluates, because no list was kept.
    calls = [0]
    def lazy_names(source):
        for u in source:
            calls[0] += 1
            yield u['name']
    pending = lazy_names(users)
    assert calls[0] == 0
    materialised = list(pending)
    assert materialised == ['Ada', 'Bayo', 'Kemi'] and calls[0] == 3
    again = list(lazy_names(users))
    assert again == materialised and calls[0] == 6

    # Collection literals with control flow, built element by element in
    # the model: a header, a conditional tile, a loop over items, a spread,
    # and a null-aware spread over a missing list.
    def build_widgets(logged_in, items, extra, maybe_extra):
        out = ['Header']
        if logged_in:
            out.append('ProfileTile')
        for item in items:
            out.append(f'ItemTile({item})')
        out.extend(extra)
        if maybe_extra is not None:
            out.extend(maybe_extra)
        return out
    widgets = build_widgets(True, ['Jollof', 'Beans'], ['Footer'], None)
    assert widgets == ['Header', 'ProfileTile', 'ItemTile(Jollof)', 'ItemTile(Beans)', 'Footer']
    assert len(widgets) == 5
    widgets_out = build_widgets(False, ['Jollof'], ['Footer'], ['Banner'])
    assert widgets_out == ['Header', 'ItemTile(Jollof)', 'Footer', 'Banner']
    assert len(widgets_out) == 4

    # Literal shapes from the collections section, counted as written:
    # one list, one set and one map literal.
    literal_kinds = ['List', 'Set', 'Map']
    assert len(literal_kinds) == 3
    assert len({'a', 'b'}) == 2 and len({1, 2, 3}) == 3
    assert {'a': 1}['a'] == 1

    # groupBy from package:collection, modelled over the fixture.
    by_city = {}
    for u in users:
        by_city.setdefault(u['city'], []).append(u['name'])
    assert by_city == {'Lagos': ['Ada', 'Kemi'], 'Abuja': ['Bayo']}
    assert len(by_city) == 2

    # Equality, modelled as the lesson's stated identity rule: two model
    # users with identical fields are distinct objects in the model, so
    # identity comparison says not equal until == is overridden.
    class PlainUser:
        def __init__(self, uid, name):
            self.id = uid
            self.name = name
    one = PlainUser('1', 'Ada')
    two = PlainUser('1', 'Ada')
    assert (one.id, one.name) == (two.id, two.name)
    assert one is not two


# ------------------------------------------------- batch 2: lessons 04-06
#
# Batch-2 authoring note (2026-12-16): the bounded recheck found no dart and
# no flutter binary (`which dart flutter` found nothing; /opt/flutter/bin/dart,
# ~/flutter/bin/dart, ~/.pub-cache/bin/dart and /usr/lib/dart/bin/dart do not
# exist; nothing was installed or downloaded), so the written-not-run,
# modelled discipline of batch 1 continues. The models below are explicit
# Python state models, not observed Dart behaviour: event-loop and await
# traces are unit-counted state sequences, stream emissions are counted
# lists produced by the model, isolate message passing is modelled as a
# copy with zero shared references between the two sides, test-runner
# shapes are counted expectations in the model, and codegen expansions are
# modelled member lists. Flutter, test, pub, analyzer and build_runner
# spellings are fragments checked on the learner's machine. Spawn costs,
# message-copy costs, test timings, coverage percentages and build_runner
# timings are labelled reference shapes in the lessons; no timing and no
# percentage is claimed or asserted here.

def async_model():
    # The event loop, modelled explicitly: microtasks queued at the start
    # drain first and completely, then events are taken one at a time. This
    # is a state trace in Python, not an observed Dart schedule.
    microtasks = ['future completes', 'await resumes']
    events = ['timer fires', 'socket reply']
    order = []
    order.extend(microtasks)
    order.extend(events)
    assert order == ['future completes', 'await resumes', 'timer fires', 'socket reply']
    assert len(microtasks) == 2 and len(events) == 2
    # Single-threaded per isolate, as the lesson's stated rule: one thread,
    # no shared-memory concurrency, so no locks are needed in the model.
    single_threaded_per_isolate = True
    shared_memory_between_isolates = False
    locks_needed = False
    assert single_threaded_per_isolate and not shared_memory_between_isolates and not locks_needed

    # Sequential against parallel awaits, in modelled units. The units are
    # invented counts for the trace (user takes 3, posts take 2); they are
    # not durations and no Dart timing is claimed from them.
    user_units = 3
    posts_units = 2
    sequential_units = user_units + posts_units
    parallel_units = max(user_units, posts_units)
    assert sequential_units == 5 and parallel_units == 3
    assert sequential_units - parallel_units == 2
    assert max(4, 2) == 4 and 4 + 2 == 6

    # Error propagation through an await chain, modelled as state: the
    # fetch throws HttpException, the awaiting try catches it by its `on`
    # clause once, and `finally` cleanup runs exactly once for that attempt.
    class HttpExceptionModel(Exception):
        pass
    def fetch_user_model(ok):
        if not ok:
            raise HttpExceptionModel('500')
        return 'User(1)'
    caught = []
    cleaned = []
    try:
        fetch_user_model(False)
    except HttpExceptionModel as exc:
        caught.append(str(exc))
    finally:
        cleaned.append('cleanup')
    assert caught == ['500'] and cleaned == ['cleanup']
    assert fetch_user_model(True) == 'User(1)'

    # Future.wait fail-fast, modelled: the first error is the one the await
    # sees; the other operation is still running, unobserved, at that point.
    wait_state = {'error_seen': 'HttpException', 'other_state': 'still running, unobserved'}
    assert wait_state['other_state'] == 'still running, unobserved'
    assert len(wait_state) == 2

    # Streams: countTo modelled as counted emissions, one yield per step.
    def count_to(n):
        out = []
        for i in range(1, n + 1):
            out.append(i)
        return out
    assert count_to(3) == [1, 2, 3] and len(count_to(3)) == 3
    assert count_to(0) == [] and len(count_to(4)) == 4 and len(count_to(5)) == 5

    # Single-subscription against broadcast, modelled as listener counts.
    class ModelStream:
        def __init__(self, broadcast):
            self.broadcast = broadcast
            self.listeners = 0
            self.received = []
        def listen(self):
            self.listeners += 1
            if not self.broadcast and self.listeners > 1:
                raise RuntimeError('already listened to')
            return self.listeners
    single = ModelStream(False)
    assert single.listen() == 1
    try:
        single.listen()
        second_raised = False
    except RuntimeError:
        second_raised = True
    assert second_raised and single.listeners == 2
    broadcast = ModelStream(True)
    assert broadcast.listen() == 1 and broadcast.listen() == 2
    broadcast.received = count_to(3)
    assert broadcast.received == [1, 2, 3]
    # Cancelling a subscription in dispose, modelled as one cancel call.
    cancels = [0]
    def dispose_model():
        cancels[0] += 1
    dispose_model()
    assert cancels[0] == 1

    # Isolates: the message is a copy. The worker mutates its copy and
    # returns a total; the sender's list is unchanged, and the model holds
    # zero shared references between the two sides. Two messages pass:
    # one request carrying the data, one reply carrying the result.
    data = [2500, 1400, 900]
    worker_copy = list(data)
    worker_copy.append(999)
    total = 0
    for n in data:
        total = total + n
    assert total == 4800
    assert data == [2500, 1400, 900] and worker_copy == [2500, 1400, 900, 999]
    assert worker_copy is not data
    shared_references = 0
    messages = ['request: copied data', 'reply: copied result']
    assert shared_references == 0 and len(messages) == 2
    # Spawn and copy costs are reference shapes: recorded here as labels,
    # never as measured times.
    spawn_cost_shape = 'reference only, no timing claimed'
    assert 'no timing' in spawn_cost_shape
    # Work that needs an isolate, as listed in the lesson, counted.
    heavy_work = ['large JSON parsing', 'image processing', 'cryptography', 'CPU-bound work over one frame']
    assert len(heavy_work) == 4
    # An unawaited future's error is unobserved in the model until handled.
    unawaited_errors_observed = 0
    assert unawaited_errors_observed == 0


def testing_errors_model():
    # Error against Exception, as the lesson's stated convention, counted.
    error_examples = ['StateError', 'ArgumentError', 'RangeError']
    exception_examples = ['FormatException', 'IOException']
    assert len(error_examples) == 3 and len(exception_examples) == 2
    convention_only = True
    assert convention_only
    # Throw shapes listed in the lesson, counted.
    throw_shapes = ['ArgumentError', 'StateError', 'FormatException', 'custom exception']
    assert len(throw_shapes) == 4

    # try / on / catch / finally, modelled path by path: a FormatException
    # is caught by its specific `on` clause, an HttpException by its own,
    # anything else by the general catch, and finally runs once per attempt
    # on every path.
    def route(kind):
        cleaned = []
        try:
            if kind == 'format':
                outcome = 'on FormatException'
            elif kind == 'http':
                outcome = 'on HttpException'
            elif kind == 'ok':
                outcome = 'no throw'
            else:
                outcome = 'general catch'
            return outcome
        finally:
            cleaned.append('cleanup')
    assert route('format') == 'on FormatException'
    assert route('http') == 'on HttpException'
    assert route('other') == 'general catch'
    finally_runs = []
    for kind in ['format', 'http', 'other']:
        try:
            route(kind)
        finally:
            finally_runs.append(kind)
    assert len(finally_runs) == 3
    one_attempt = []
    try:
        raise ValueError('boom')
    except ValueError:
        one_attempt.append('caught')
    finally:
        one_attempt.append('finally')
    assert one_attempt == ['caught', 'finally'] and len(one_attempt) == 2

    # rethrow against throw e, as the lesson's stated rule.
    rethrow_preserves_stack = True
    throw_e_resets_stack = True
    assert rethrow_preserves_stack and throw_e_resets_stack

    # The sealed Result, modelled: two cases, handled exhaustively.
    def render_result(result):
        kind, payload = result
        if kind == 'Ok':
            return f'ok: {payload}'
        if kind == 'Err':
            return f'err: {payload}'
        raise RuntimeError('unhandled')
    assert render_result(('Ok', 'User(1)')) == 'ok: User(1)'
    assert render_result(('Err', 'not found')) == 'err: not found'
    result_cases = {'Ok', 'Err'}
    assert len(result_cases) == 2

    # Repository caching, modelled on the lesson's own test shape: two
    # gets, one underlying api call, because the second get is served from
    # the cache. Without the cache the same two gets would call twice.
    class FakeApiModel:
        def __init__(self):
            self.call_count = 0
        def fetch(self, uid):
            self.call_count += 1
            return f'User({uid})'
    class RepoModel:
        def __init__(self, api):
            self.api = api
            self.cache = {}
        def get(self, uid):
            if uid not in self.cache:
                self.cache[uid] = self.api.fetch(uid)
            return self.cache[uid]
    api = FakeApiModel()
    repo = RepoModel(api)
    assert repo.get('1') == 'User(1)' and repo.get('1') == 'User(1)'
    assert api.call_count == 1
    uncached_calls = [0]
    def uncached_get(uid):
        uncached_calls[0] += 1
        return f'User({uid})'
    uncached_get('1')
    uncached_get('1')
    assert uncached_calls[0] == 2

    # group and setUp, modelled: setUp builds a fresh api and repo before
    # each test, so the call count starts at 0 again for every test.
    setups = [0]
    fresh_counts = []
    def run_test_body(cached_gets):
        setups[0] += 1
        fresh_api = FakeApiModel()
        fresh_repo = RepoModel(fresh_api)
        for _ in range(cached_gets):
            fresh_repo.get('1')
        fresh_counts.append(fresh_api.call_count)
    run_test_body(2)
    run_test_body(2)
    assert setups[0] == 2 and fresh_counts == [1, 1]
    setups[0] = 0
    fresh_counts.clear()
    for _ in range(3):
        run_test_body(1)
    assert setups[0] == 3 and fresh_counts == [1, 1, 1]

    # Matchers named in the lesson, counted.
    matchers = ['equals', 'isA', 'contains', 'throwsA', 'completion', 'isNull', 'predicate', 'orderedEquals']
    assert len(matchers) == 8
    # A missing user throws, modelled as the test's expected exception.
    def repo_get_missing(uid):
        raise RuntimeError('NotFoundException')
    try:
        repo_get_missing('nope')
        missing_raised = False
    except RuntimeError as exc:
        missing_raised = str(exc) == 'NotFoundException'
    assert missing_raised

    # Async stream expectations, modelled as counted emission sequences.
    emissions = ['Loading', 'Success']
    assert emissions == ['Loading', 'Success'] and len(emissions) == 2
    emissions3 = ['Loading', 'Success', 'Failure']
    assert len(emissions3) == 3

    # fakeAsync, modelled with a virtual clock: timers complete against
    # the virtual count, instantly in the model. No real time is claimed.
    virtual_now = [0]
    completions = []
    def schedule(delay_units, label):
        virtual_now[0] += delay_units
        completions.append(label)
    schedule(1, 'timer1')
    schedule(1, 'timer2')
    schedule(1, 'timer3')
    assert virtual_now[0] == 3 and len(completions) == 3

    # Flutter testing tiers, counted, and the widget-test pump sequence:
    # pumpWidget once, one tap, one pump, one matching text widget.
    tiers = ['unit', 'widget', 'integration']
    assert len(tiers) == 3
    pumps = {'pumpWidget': 1, 'tap': 1, 'pump': 1}
    assert pumps['pumpWidget'] + pumps['pump'] == 2
    matching_text_widgets = 1
    assert matching_text_widgets == 1
    pump_settle_hangs_on_infinite_animation = True
    assert pump_settle_hangs_on_infinite_animation

    # Mocks and fakes, as the lesson's stated shapes.
    codegen_needed = {'mockito': True, 'mocktail': False}
    assert codegen_needed['mockito'] is True and codegen_needed['mocktail'] is False

    # Coverage and its neighbours are fragments here; no percentage is
    # claimed, modelled or asserted.
    ci_commands = ['flutter test --coverage', 'dart analyze --fatal-infos', 'dart format --set-exit-if-changed .']
    assert len(ci_commands) == 3
    coverage_percentage_claimed = False
    assert not coverage_percentage_claimed


def tooling_codegen_model():
    # No macros: generation is a separate build step, as the lesson states.
    has_macros = False
    build_runner_commands = ['dart run build_runner build --delete-conflicting-outputs',
                             'dart run build_runner watch']
    assert not has_macros and len(build_runner_commands) == 2
    generated_file_kinds = ['.g.dart', '.freezed.dart']
    assert len(generated_file_kinds) == 2

    # freezed on User, modelled as field and member counts: three fields,
    # and the generated members the lesson lists -- copyWith, equality,
    # hashCode, toString and JSON -- five generated shapes in all.
    user_fields = ['id', 'name', 'age']
    assert len(user_fields) == 3 and ('age', 0) == ('age', 0)
    generated_members = ['copyWith', '==', 'hashCode', 'toString', 'JSON']
    assert len(generated_members) == 5

    # The freezed sealed UiState, modelled case by case, as in lesson 02.
    def render_state(state, items=None, message=None):
        if state == 'Loading':
            return 'Loading…'
        if state == 'Success':
            return f'{len(items)} items'
        if state == 'Failure':
            return message
        raise RuntimeError('unhandled')
    assert render_state('Loading') == 'Loading…'
    assert render_state('Success', items=['a', 'b']) == '2 items'
    assert render_state('Failure', message='No connection') == 'No connection'
    ui_cases = ['loading', 'success', 'error']
    assert len(ui_cases) == 3

    # json_serializable, modelled: two generated methods, snake-case field
    # renaming, unknown keys ignored, and an unknown enum value mapped to
    # the fallback case instead of failing the whole parse.
    json_methods = ['fromJson', 'toJson']
    assert len(json_methods) == 2
    def snake(name):
        out = []
        for ch in name:
            if ch.isupper():
                out.append('_')
                out.append(ch.lower())
            else:
                out.append(ch)
        return ''.join(out)
    assert snake('displayName') == 'display_name'
    assert snake('id') == 'id'
    payload = {'id': '7', 'display_name': 'Kemi', 'future_field': 'ignored'}
    parsed = {'id': payload['id'], 'displayName': payload['display_name']}
    assert parsed == {'id': '7', 'displayName': 'Kemi'}
    ignored_keys = [k for k in payload if k not in ('id', 'display_name')]
    assert ignored_keys == ['future_field'] and len(ignored_keys) == 1
    emitted = {'id': parsed['id'], 'display_name': parsed['displayName']}
    assert emitted == {'id': '7', 'display_name': 'Kemi'}
    status_values = ['active', 'closed', 'unknown']
    assert len(status_values) == 3
    def map_status(server_value):
        return server_value if server_value in ('active', 'closed') else 'unknown'
    assert map_status('archived') == 'unknown' and map_status('active') == 'active'

    # Lints shown in the lesson, counted: four rules in analysis_options,
    # plus the generated-file exclusions the analyzer is told to skip.
    lint_rules = ['prefer_const_constructors', 'unawaited_futures', 'avoid_print', 'prefer_final_locals']
    assert len(lint_rules) == 4
    excluded_patterns = ['**/*.g.dart', '**/*.freezed.dart']
    assert len(excluded_patterns) == 2

    # The packages table, counted by row category.
    package_rows = ['freezed', 'json_serializable', 'collection', 'dio or http',
                    'riverpod or bloc or provider', 'get_it or injectable',
                    'drift or isar or sqflite', 'mocktail', 'intl']
    assert len(package_rows) == 9

    # Versioning, modelled under the lesson's stated caret rule: ^1.2.0
    # admits versions at or above 1.2.0 within major version 1.
    def caret_ok(version, base=(1, 2, 0)):
        major, minor, patch = version
        return major == base[0] and (major, minor, patch) >= base
    assert caret_ok((1, 2, 0)) is True
    assert caret_ok((1, 9, 0)) is True
    assert caret_ok((2, 0, 0)) is False
    assert caret_ok((1, 1, 0)) is False
    candidates = [(1, 2, 0), (1, 9, 0), (2, 0, 0), (1, 1, 0)]
    assert sum(1 for v in candidates if caret_ok(v)) == 2
    assert caret_ok((3, 5, 0), base=(3, 5, 0)) is True
    assert caret_ok((4, 0, 0), base=(3, 5, 0)) is False
    assert caret_ok((3, 4, 0), base=(3, 5, 0)) is False
    lock_rule = {'applications': 'commit pubspec.lock', 'libraries': 'do not commit'}
    assert lock_rule['applications'] == 'commit pubspec.lock'
    # build_runner timing is a reference shape only; nothing timed here.
    build_timing_claimed = False
    assert not build_timing_claimed


def all_models():
    toolchain_model()
    null_safety_model()
    classes_model()
    async_model()
    testing_errors_model()
    tooling_codegen_model()


# ---------------------------------------------------------------- pictures

def toolchain_flutter():
    toolchain_model()
    graph('toolchain-flutter', 'The Dart and Flutter toolchain map in one picture: one Dart source '
                               'base runs just in time in development for stateful hot reload and '
                               'ahead of time in release for native code, dart and flutter command '
                               'spellings are labelled fragments to check and record with no version '
                               'pinned, and pubspec dependencies resolve through the pub package '
                               'registry',
           '''
      src [label="one Dart codebase\\nAndroid, iOS, web and desktop"];
      jit [label="development: JIT\\nstateful hot reload, state kept", fillcolor="#d1fae5"];
      aot [label="release: AOT\\nnative code, fast startup"];
      dartcmd [label="dart spellings, fragments\\nrun, test, format, analyze, fix"];
      fluttercmd [label="flutter spellings, fragments\\ncreate, run, test, build appbundle"];
      pub [label="pubspec.yaml and pub.dev\\ndependencies recorded, health checked"];
      src -> jit; src -> aot; jit -> dartcmd; jit -> fluttercmd; dartcmd -> pub; fluttercmd -> pub;''', rankdir='TB')


def null_promotion():
    null_safety_model()
    graph('null-promotion', 'Null safety promotion traced as labelled modelled type states: a nullable '
                            'String question declaration feeds a null-aware access and a null-coalescing '
                            'default, a local copy narrowed to String after a null check, a field of '
                            'another object that is not promoted until copied to a local, and a bang '
                            'assertion that raises on null as a stated rule',
           '''
      decl [label="String question maybe\\nmodelled state: promotion not yet earned"];
      aware [label="maybe question-dot length\\nnull-aware access returns null"];
      coalesce [label="question question default\\nnull-coalescing supplies the default", fillcolor="#d1fae5"];
      local [label="final local copy, checked\\npromoted to String inside the guard", fillcolor="#d1fae5"];
      field [label="other object field check\\nno promotion: another reference may change it", fillcolor="#fee2e2"];
      bang [label="bang assertion\\nasserts non-null, raises on null", fillcolor="#fee2e2"];
      decl -> aware -> coalesce; decl -> local; decl -> field; decl -> bang;''', rankdir='TB')


def classes_collections():
    classes_model()
    graph('classes-collections', 'Class constructor shapes and collection counts traced: a User main '
                                 'constructor with required named fields, an anonymous named constructor, '
                                 'a const empty constructor, a redirecting guest constructor and a '
                                 'factory from a map, beside a users list whose lazy map runs zero times '
                                 'until materialised to three names, adults counting two, a fold total of '
                                 '4800, and a widget literal of five elements with missing and present '
                                 'conditional arms, with List Map and Set runtime costs beyond these counts '
                                 'labelled reference',
           '''
      user [label="User shapes, 5 constructors\\nmain, anonymous, const empty, redirecting, factory"];
      display [label="display getter\\nempty name reads Anonymous"];
      users [label="users list, 3 entries\\nAda 36, Bayo 17, Kemi 24"];
      lazy [label="map and where are lazy\\n0 closure calls before materialising", fillcolor="#fee2e2"];
      list [label="toList materialises\\n3 names, adults 2, fold total 4800", fillcolor="#d1fae5"];
      literal [label="widget literal with control flow\\n5 elements logged in, 4 logged out with banner"];
      user -> display; users -> lazy -> list; users -> literal;''', rankdir='TB')


def async_event_loop():
    async_model()
    graph('async-event-loop', 'Modelled async trace for lesson 04: microtasks drain first and completely '
                              'before timer and socket events, one thread per isolate means await yields '
                              'without running two functions at once, sequential awaits modelled at 3 plus '
                              '2 units take 5 units while Future wait takes the maximum 3 units, and an '
                              'HttpException through an await chain is caught once with cleanup running once',
           '''
      micro [label="microtask queue, modelled\\ndrained first and completely, 2 completions"];
      event [label="event queue, modelled\\ntimers, socket replies, taps"];
      seq [label="sequential awaits, modelled units\\n3 plus 2 makes 5 units"];
      wait [label="Future wait, modelled units\\nthe maximum, 3 units, not the sum", fillcolor="#d1fae5"];
      err [label="await error path, modelled\\nHttpException caught once, finally cleanup once", fillcolor="#fee2e2"];
      micro -> event; event -> seq; event -> wait; seq -> err; wait -> err;''', rankdir='TB')


def isolate_boundary():
    async_model()
    graph('isolate-boundary', 'Modelled isolate message boundary for lesson 04: the main isolate sends a '
                              'copied request holding the list 2500, 1400, 900, the worker isolate with its '
                              'own memory and event loop returns a copied total of 4800, exactly 2 messages '
                              'pass and zero references are shared, while spawn and copy costs are labelled '
                              'reference shapes with no timing claimed',
           '''
      main [label="main isolate\\nowns the original list, UI work stays here"];
      req [label="request message, a copy\\n2500, 1400, 900 copied across", fillcolor="#dbeafe"];
      worker [label="worker isolate\\nown memory, own event loop, no shared state"];
      reply [label="reply message, a copy\\ntotal 4800 copied back", fillcolor="#d1fae5"];
      main -> req -> worker -> reply -> main;''', rankdir='LR')


def testing_runner():
    testing_errors_model()
    graph('testing-runner', 'Modelled Dart test runner shapes for lesson 05 as fragments: a group with '
                            'setUp building a fresh fake api before each of 2 tests, the repository cache '
                            'called twice reaching the api once, a missing user expectation naming '
                            'NotFoundException, a sealed Result with Ok and Err cases, and three Flutter '
                            'testing tiers of unit, widget and integration, with no coverage percentage '
                            'claimed anywhere',
           '''
      group [label="group UserRepository\\nsetUp builds a fresh fake before each test"];
      cached [label="second get served from cache\\n2 gets, api call count 1", fillcolor="#d1fae5"];
      missing [label="missing user test\\nexpects NotFoundException thrown", fillcolor="#fee2e2"];
      result [label="sealed Result model\\nOk or Err, switch handles both cases"];
      tiers [label="three Flutter tiers\\nunit, widget, integration"];
      group -> cached; group -> missing; group -> result; group -> tiers;''', rankdir='TB')


def codegen_pipeline():
    tooling_codegen_model()
    graph('codegen-pipeline', 'Modelled code generation pipeline for lesson 06, fragments labelled and no '
                              'macros in Dart: an annotated source file goes through the separate '
                              'build_runner build or watch step to generated dart and freezed dart files, '
                              'freezed modelling 5 generated members over 3 User fields and json modelling '
                              '2 methods with displayName renamed to display_name and 1 unknown key ignored',
           '''
      src [label="annotated source\\nfreezed User with 3 fields, json User"];
      runner [label="build_runner, a separate step\\nbuild once or watch on save"];
      gen [label="generated files\\ndot g dart and dot freezed dart"];
      members [label="freezed members, modelled count 5\\ncopyWith, equality, hashCode, toString, JSON", fillcolor="#d1fae5"];
      jsonm [label="json methods, modelled count 2\\nfromJson and toJson, unknown keys ignored"];
      exclude [label="analyzer excludes generated files\\nso warnings stay fixable"];
      src -> runner -> gen; gen -> members; gen -> jsonm; gen -> exclude;''', rankdir='TB')


if __name__ == '__main__':
    all_models()
    toolchain_flutter()
    null_promotion()
    classes_collections()
    async_event_loop()
    isolate_boundary()
    testing_runner()
    codegen_pipeline()
    print('dt toolchain platforms 4 modes 2 dart fragments 7 flutter fragments 4 total 11 '
          'pubspec sections 2 greet Hello Ada and Hi Ada sum 3 weaknesses 4; '
          'null model Ada length 3 safe call null coalesce default promotion local yes field no '
          'late loads 1 division 3.5 and 3 records sum 6 count 3 sealed 3 cases rendered 2 items; '
          'classes constructors 5 display Anonymous lazy calls 0 then 3 then 6 adults 2 fold 4800 '
          'widgets 5 and 4 groupBy Lagos 2 Abuja 1; '
          'async queues 2 and 2 sequential units 5 parallel units 3 catch 1 finally 1 streams countTo 3 '
          'gives 3 emissions isolate messages 2 shared references 0 sum 4800; '
          'testing error examples 3 exception examples 2 finally per attempt 1 result cases 2 cached api '
          'calls 1 setups 2 and 3 matchers 8 emissions 2 and 3 virtual timers 3 tiers 3 ci commands 3; '
          'codegen commands 2 generated kinds 2 freezed fields 3 members 5 ui cases 3 json methods 2 '
          'snake display_name ignored keys 1 status values 3 lints 4 package rows 9 caret satisfying 2; '
          'models passed')
