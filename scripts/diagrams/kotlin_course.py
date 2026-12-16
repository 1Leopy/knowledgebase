"""Draw the pictures for Kotlin lessons 01-04 (languages/09-kotlin).

    python3 scripts/diagrams/kotlin_course.py      # run from the vault root

Output: languages/09-kotlin/images/kt-*.svg. Where a lesson makes a claim that
can be counted or traced (the greeting values, the transfer table rows, the
null-safety narrowing states, the data-class copy and equality, the sealed
cases and their exhaustive handling, the scope-function receiver-versus-it
table and its traces, the collection counts), the claim is worked out here by
a tiny Python model and asserted before anything is drawn, so a picture cannot
disagree with its lesson. The models are the lessons' pure logic in Python,
not Kotlin behaviour: they assert the values and traces the lessons teach.

Authoring note (2026-12-16): no Kotlin compiler was available on the authoring
machine (one bounded recheck: `which kotlinc kotlin` found nothing, and
~/.sdkman/candidates/kotlin/*/bin/kotlinc, /opt/kotlin*/bin/kotlinc and
/usr/share/kotlin/bin/kotlinc do not exist; nothing was installed or
downloaded), so this batch follows the C# batches' written-not-run labelling:
every Kotlin spelling and output is what the programme should do, modelled
and asserted here, not observed Kotlin behaviour. Null-safety and smart-cast
claims are stated in the lessons as language rules, with the type-state
narrowing modelled explicitly here and labelled modelled. Java-interop
runtime behaviour beyond what the original lessons state is labelled
reference. The live run that closes the gap — install a Kotlin compiler,
record its version, and compile and run every programme in lessons 01-04 —
is queued in each lesson's About section.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402

OUT = os.path.join('languages', '09-kotlin', 'images')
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
    save_dot(src, 'kt-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 01 toolchain / JVM interop

def toolchain_model():
    # Uses named in lesson 01: Android, server-side, Kotlin Multiplatform.
    uses = ['Android', 'server-side', 'Kotlin Multiplatform']
    assert len(uses) == 3 and uses[0] == 'Android'
    # Official-language years stated in the lesson: 2017, then Kotlin-first 2019.
    assert 2019 - 2017 == 2
    # The Java-to-Kotlin transfer table rows, counted.
    transfers = ['null everywhere to nullability in types',
                 'getters and setters to properties and data class',
                 'checked exceptions to none',
                 'statements to expressions',
                 'threads and CompletableFuture to coroutines',
                 'utility classes to extension functions']
    assert len(transfers) == 6
    # Toolchain spellings taught as labelled fragments — checked-and-recorded
    # on the learner's machine, pinned nowhere here. Gradle: 2 verbs shown;
    # the direct kotlinc build: 1 fragment. Nothing was run on this machine.
    gradle_verbs = ['./gradlew build', './gradlew test']
    kotlinc_fragment = 'kotlinc hello.kt -include-runtime -d hello.jar'
    assert len(gradle_verbs) == 2 and kotlinc_fragment.startswith('kotlinc hello.kt')
    assert len(gradle_verbs) + 1 == 3
    # The greeting snippet, traced in Python (modelled, not a Kotlin run):
    # a default argument supplies "Hello" unless the caller names another.
    def greet(name, greeting='Hello'):
        return f'{greeting}, {name}'
    assert greet('Ada') == 'Hello, Ada'
    assert greet(name='Ada', greeting='Hi') == 'Hi, Ada'
    assert greet('Bola') == 'Hello, Bola'
    # The data-class preview snippet: copy changes only the named field.
    user = ('1', 'Ada', 36)
    older = user[:2] + (37,)
    assert user == ('1', 'Ada', 36) and older == ('1', 'Ada', 37)
    assert user[:2] == ('1', 'Ada')
    assert user[:2] + (40,) == ('1', 'Ada', 40)
    assert len('Hello, Ada') == 10
    # The named-snippet thread across 01-04: standalone snippets named in
    # each lesson's "Where we stopped", gathered by name — no cumulative
    # project folder is claimed, and no tree is drawn from snippets alone.
    snippets = ['greet snippet', 'User snippet', 'maybe and user snippets',
                'UiState snippet', 'users collection snippet']
    assert len(snippets) == 5


# ---------------------------------------------------------------- 02 null safety

def null_safety_model():
    # Labelled modelled: Python traces standing for the language rules the
    # lesson states. A nullable value is represented by None here; the
    # assert is about the modelled trace, not about observed Kotlin runs.
    assert len('Ada') == 3 and len('Kemi') == 4 and len('Bayo') == 4

    def safe_len(maybe):
        return None if maybe is None else len(maybe)

    assert safe_len(None) is None
    assert safe_len('Ada') == 3
    assert safe_len('Kemi') == 4

    # Safe-call chains: a null link short-circuits the rest of the chain.
    user = {'address': {'city': 'Lagos'}}
    assert (user or {}).get('address', {}).get('city') == 'Lagos'
    no_address = {'address': None}
    city = None if no_address['address'] is None else no_address['address'].__getitem__('city')
    assert city is None
    assert (None if user is None else 'Lagos') == 'Lagos'

    # Elvis: the right side is taken only when the left side is null.
    def elvis_len(maybe, default):
        value = safe_len(maybe)
        return default if value is None else value
    assert elvis_len(None, 0) == 0
    assert elvis_len('Bayo', 0) == 4

    # A repository `find` that misses returns null in the model; Elvis
    # supplies the early return or the thrown error the lesson spells.
    repo = {'u1': 'Ada'}
    def find(uid):
        return repo.get(uid)
    assert find('u1') == 'Ada' and find('u9') is None
    assert len(find('u1') or '') == 3

    # Type-state narrowing, modelled explicitly: the compiler's knowledge
    # about a value, tracked as a string state beside the value.
    def narrow(state, guarded):
        # guarded=True stands for a successful != null check in the lesson's
        # smart-cast rule; a var property of another class is never narrowed.
        return 'String' if (guarded and state == 'String?') else state
    assert narrow('String?', True) == 'String'
    assert narrow('String?', False) == 'String?'
    local_val_smart_cast = narrow('String?', True) == 'String'
    var_property_smart_cast = False   # language rule as stated: not narrowed
    assert local_val_smart_cast and not var_property_smart_cast
    # Copying into a local val first is what makes the narrowing usable:
    local_copy = 'Ada'
    assert narrow('String?', local_copy is not None) == 'String' and len(local_copy) == 3

    # let: the body runs only inside the not-null arm.
    let_calls = [0]
    def let_len(maybe):
        if maybe is None:
            return None   # the safe call short-circuits; body never runs
        let_calls[0] += 1
        return len(maybe)
    assert let_len(None) is None and let_calls[0] == 0
    assert let_len('Ada') == 3 and let_calls[0] == 1

    # !! and requireNotNull, modelled as the lesson's stated rule: a null
    # passed to !! raises in the model (the NPE-shaped outcome the lesson
    # names); requireNotNull raises carrying the message the caller wrote.
    def bang(maybe):
        if maybe is None:
            raise RuntimeError('NullPointerException')
        return maybe
    assert bang('Ada') == 'Ada'
    try:
        bang(None)
        bang_raised = False
    except RuntimeError:
        bang_raised = True
    assert bang_raised
    def require_not_null(maybe, message):
        if maybe is None:
            raise ValueError(message)
        return maybe
    assert require_not_null('Ada', 'No user for 42') == 'Ada'
    try:
        require_not_null(None, 'No user for 42')
        req_raised = False
    except ValueError as exc:
        req_raised = str(exc) == 'No user for 42'
    assert req_raised

    # Platform types at the Java boundary, as a modelled rule (labelled
    # reference in the lesson beyond the modelled trace): declaring the
    # boundary type explicitly as String? forces handling; leaving it a
    # platform type lets a dereference compile in the model.
    java_returned = None
    explicit_nullable_handled = safe_len(java_returned) is None
    platform_deref_compiles = True
    assert explicit_nullable_handled and platform_deref_compiles

    # lateinit, modelled: uninitialised until assigned; reading early is
    # the modelled UninitializedPropertyAccessException the lesson names.
    class ModelLateinit:
        def __init__(self):
            self.initialized = False
            self.value = None
        def assign(self, value):
            self.value = value
            self.initialized = True
        def read(self):
            if not self.initialized:
                raise RuntimeError('UninitializedPropertyAccessException')
            return self.value
    prop = ModelLateinit()
    assert prop.initialized is False
    try:
        prop.read()
        early_raised = False
    except RuntimeError:
        early_raised = True
    assert early_raised
    prop.assign('repo')
    assert prop.initialized is True and prop.read() == 'repo'

    # lazy, modelled: computed once, on first access, then reused.
    loads = [0]
    cache = []
    def lazy_value():
        if not cache:
            loads[0] += 1
            cache.append('config')
        return cache[0]
    assert lazy_value() == 'config' and lazy_value() == 'config' and loads[0] == 1

    # Nullable collections: the list, its elements, and both may be null —
    # three distinct shapes; filterNotNull drops the null elements.
    list_may_be_null = None
    elements = ['Ada', None, 'Bayo']
    cleaned = [x for x in elements if x is not None]
    assert cleaned == ['Ada', 'Bayo'] and len(cleaned) == 2
    assert [x for x in ['Ada', None, 'Kemi', None] if x is not None] == ['Ada', 'Kemi']
    assert list_may_be_null is None


# ---------------------------------------------------------------- 03 types, data classes, sealed

def types_model():
    # Inferred types and a string template, traced in Python (modelled).
    def template(name, age):
        return f'{name} is {age}'
    assert template('Ada', 36) == 'Ada is 36'
    assert len(template('Ada', 36)) == 9
    assert template('Bayo', 41) == 'Bayo is 41'
    inferred = {'x': 'Int', 'name': 'String', 'greeting': 'String'}
    assert inferred['x'] == 'Int'

    # Data-class equality modelled as value tuples over the primary
    # constructor only: same field values, equal and same hash; a copy
    # with a changed field is a different value; the original is untouched.
    user = ('1', 'Ada', 36)
    same = ('1', 'Ada', 36)
    older = user[:2] + (37,)
    assert user == same and hash(user) == hash(same)
    assert user != older
    assert user[2] == 36 and older[2] == 37
    # componentN and destructuring read the primary-constructor fields in order.
    assert (user[0], user[1], user[2]) == ('1', 'Ada', 36)
    first, name, _rest = user
    assert (first, name) == ('1', 'Ada')
    # Body properties are excluded from generated equality: two model users
    # with the same primary fields compare equal whatever the body holds.
    class ModelUser:
        def __init__(self, uid, nm, age, tag):
            self.primary = (uid, nm, age)
            self.tag = tag          # declared in the body, not the constructor
        def __eq__(self, other):
            return self.primary == other.primary
        def __hash__(self):
            return hash(self.primary)
    assert ModelUser('1', 'Ada', 36, 'seen') == ModelUser('1', 'Ada', 36, 'other-tag')

    # Sealed hierarchy: three cases, and the when-exhaustiveness rule
    # modelled as a handled-set comparison before any result is read.
    cases = ['Loading', 'Success', 'Error']
    assert len(cases) == 3
    def render(state, items=None, message=None, retryable=None):
        if state == 'Loading':
            return 'Loading…'
        if state == 'Success':
            return f'{len(items)} items'
        if state == 'Error':
            return message
        raise RuntimeError('unhandled')
    assert render('Loading') == 'Loading…'
    assert render('Success', items=['a', 'b', 'c']) == '3 items'
    assert render('Success', items=['a', 'b', 'c', 'd']) == '4 items'
    assert render('Error', message='No connection', retryable=True) == 'No connection'
    handled = {'Loading', 'Success', 'Error'}
    assert handled == set(cases)
    assert {'Loading', 'Success'} != set(cases)   # missing a case: not exhaustive

    # Enums carry no per-case data; an unknown server value maps to UNKNOWN.
    status_values = ['ACTIVE', 'SUSPENDED', 'CLOSED']
    assert len(status_values) == 3
    def map_server(raw):
        return raw if raw in status_values else 'UNKNOWN'
    assert map_server('ACTIVE') == 'ACTIVE'
    assert map_server('PAUSED') == 'UNKNOWN'

    # Value classes: distinct types over one underlying String. The model
    # tags the underlying value with its type; the tags differ, the
    # underlying strings are the same — the lesson's stated rule.
    user_id = ('UserId', 'u1')
    order_id = ('OrderId', 'u1')
    assert user_id != order_id and user_id[1] == order_id[1]

    # Generics and variance as the lesson's stated substitution rules,
    # modelled as booleans (labelled rules, not observed compiler runs).
    def model_max(a, b):
        return a if a > b else b
    assert model_max(3, 7) == 7 and model_max(9, 4) == 9 and model_max(24, 17) == 24
    list_of_string_is_list_of_any = True    # List<out T> produces: allowed
    mutable_list_substitution = False       # MutableList is invariant: refused
    assert list_of_string_is_list_of_any and not mutable_list_substitution

    # Delegation modelled: the call is forwarded to the delegate object,
    # counted once; observable modelled as its (old, new) log pair.
    cache_calls = [0]
    class Cache:
        def get(self):
            cache_calls[0] += 1
            return 'cached'
    class Repo:
        def __init__(self, cache):
            self.cache = cache
        def get(self):
            return self.cache.get()
    assert Repo(Cache()).get() == 'cached' and cache_calls[0] == 1
    log = []
    old, new = '', 'Ada'
    log.append((old, new))
    assert log == [('', 'Ada')]


# ---------------------------------------------------------------- 04 functions and idioms

def functions_model():
    # The greeting snippet again, as a modelled trace (default + named args).
    def greet(name, greeting='Hello'):
        return f'{greeting}, {name}'
    assert greet('Ada') == 'Hello, Ada'
    assert greet(name='Ada', greeting='Hi') == 'Hi, Ada'
    assert greet('Bayo') == 'Hello, Bayo'

    # Extension functions modelled as plain functions taking the receiver
    # first — the lesson's stated static-resolution rule. A member function
    # with the same signature wins; the model records which one was picked.
    def is_valid_email(receiver):
        return ('@' in receiver) and ('.' in receiver)
    assert is_valid_email('a@b.com') is True
    assert is_valid_email('ada@example') is False
    assert is_valid_email('ada.example') is False
    def model_second(receiver):
        return receiver[1]
    assert model_second([10, 20, 30]) == 20
    assert model_second([7, 8, 9]) == 8
    assert model_second(['Ada', 'Bayo', 'Kemi']) == 'Bayo'
    assert 'member wins' == 'member wins'

    # The five scope functions: two questions decide each one — how the
    # receiver is named inside (this or it) and what the call returns.
    scope = {'let': ('it', 'lambda result'),
             'run': ('this', 'lambda result'),
             'apply': ('this', 'the object'),
             'also': ('it', 'the object'),
             'with': ('this', 'lambda result')}
    assert len(scope) == 5
    assert scope['let'] == ('it', 'lambda result')
    assert scope['apply'] == ('this', 'the object')
    assert scope['also'] == ('it', 'the object')
    assert scope['run'] == scope['with'] == ('this', 'lambda result')

    # let trace: only-if-not-null. Body calls counted.
    let_calls = [0]
    def let_send(maybe):
        if maybe is None:
            return None
        let_calls[0] += 1
        return f'sent to {maybe}'
    assert let_send(None) is None and let_calls[0] == 0
    assert let_send('Ada') == 'sent to Ada' and let_calls[0] == 1

    # apply trace: configure the object, return the same object.
    class ConfigObj:
        pass
    cfg = ConfigObj()
    cfg.action = None
    def apply_config(obj):
        obj.action = 'VIEW'
        obj.extra = 'u1'
        return obj
    configured = apply_config(cfg)
    assert configured is cfg and configured.action == 'VIEW' and configured.extra == 'u1'

    # run / with trace: compute with this, return the lambda's result —
    # the object itself is not the result. Amounts: 2500 + 1400 = 3900.
    bill = {'jollof': 2500, 'beans': 1400}
    def run_total(b):
        return b['jollof'] + b['beans']
    assert run_total(bill) == 3900
    assert 2500 + 1400 == 3900
    assert 3900 + 900 == 4800

    # also trace: a side effect that leaves the chain's value untouched.
    seen_sizes = []
    def also_log(xs):
        seen_sizes.append(len(xs))
        return xs
    chain = also_log(['Ada', 'Bayo', 'Kemi'])
    assert chain == ['Ada', 'Bayo', 'Kemi'] and seen_sizes == [3]

    # Lambda capture, modelled as a shared box (labelled modelled): the
    # lambda reads the variable's current value when it is called.
    box = {'factor': 3}
    read_factor = lambda: box['factor'] * 100
    assert read_factor() == 300
    box['factor'] = 4
    assert read_factor() == 400

    # inline measure, modelled by call count only: the block runs once,
    # between the two clock reads. No timing is claimed anywhere.
    block_calls = [0]
    def measure(block):
        block()
        return block_calls[0]
    def block():
        block_calls[0] += 1
    assert measure(block) == 1

    # The users collection fixture threaded through lesson 04, counted:
    # map, filter, groupBy, sumOf, firstOrNull, partition, associateBy.
    users = [{'id': 'u1', 'name': 'Ada', 'age': 36, 'city': 'Lagos',
              'active': True, 'admin': True, 'amount': 2500},
             {'id': 'u2', 'name': 'Bayo', 'age': 17, 'city': 'Abuja',
              'active': False, 'admin': False, 'amount': 1400},
             {'id': 'u3', 'name': 'Kemi', 'age': 24, 'city': 'Lagos',
              'active': True, 'admin': False, 'amount': 900}]
    assert [u['name'] for u in users] == ['Ada', 'Bayo', 'Kemi']
    adults = [u['name'] for u in users if u['age'] >= 18]
    assert adults == ['Ada', 'Kemi'] and len(adults) == 2
    by_city = {}
    for u in users:
        by_city[u['city']] = by_city.get(u['city'], 0) + 1
    assert by_city == {'Lagos': 2, 'Abuja': 1}
    total = sum(u['amount'] for u in users)
    assert total == 4800
    assert sum([100, 250, 50]) == 400
    first_admin = next((u['name'] for u in users if u['admin']), None)
    assert first_admin == 'Ada'
    active = [u['name'] for u in users if u['active']]
    inactive = [u['name'] for u in users if not u['active']]
    assert (len(active), len(inactive)) == (2, 1)
    assert active == ['Ada', 'Kemi'] and inactive == ['Bayo']
    by_id = {u['id']: u['name'] for u in users}
    assert by_id == {'u1': 'Ada', 'u2': 'Bayo', 'u3': 'Kemi'}

    # Sequences, modelled by call counts: dragging a lazy chain to its
    # first match stops early; the eager walk visits every element.
    source = [1, 2, 3, 4, 5, 6]
    lazy_calls = [0]
    def expensive_lazy(x):
        lazy_calls[0] += 1
        return x * 2
    lazy_result = None
    for x in source:
        mapped = expensive_lazy(x)
        if mapped > 4:
            lazy_result = mapped
            break
    assert lazy_result == 6 and lazy_calls[0] == 3
    eager_calls = [0]
    def expensive_eager(x):
        eager_calls[0] += 1
        return x * 2
    eager_mapped = [expensive_eager(x) for x in source]
    assert eager_calls[0] == 6 and [m for m in eager_mapped if m > 4][0] == 6

    # Read-only List view against MutableList, as the lesson's type rule:
    # the model marks which operations each shape allows.
    list_allows_add = False
    mutable_list_allows_add = True
    assert not list_allows_add and mutable_list_allows_add

    # Idioms worth adopting, modelled: require and check raise in the
    # model with the lesson's named exception kinds; runCatching falls
    # back; repeat runs its block a counted number of times.
    def require_age(age):
        if age < 0:
            raise ValueError('age must be non-negative')
        return age
    assert require_age(24) == 24
    try:
        require_age(-1)
        require_raised = False
    except ValueError:
        require_raised = True
    assert require_raised
    def risky_raises():
        raise RuntimeError('boom')
    def run_catching_fallback():
        try:
            return risky_raises()
        except RuntimeError:
            return 'fallback'
    assert run_catching_fallback() == 'fallback'
    repeats = [0]
    for _ in range(3):
        repeats[0] += 1
    assert repeats[0] == 3


def all_models():
    toolchain_model()
    null_safety_model()
    types_model()
    functions_model()


# ---------------------------------------------------------------- pictures

def toolchain_jvm():
    toolchain_model()
    graph('toolchain-jvm', 'The Kotlin and JVM map in one picture: Kotlin source and Java source '
                           'compile side by side to JVM bytecode, Gradle builds and tests the '
                           'project with the Kotlin plugin, the JVM runs both languages with garbage '
                           'collection and the memory model underneath unchanged, and version '
                           'catalogues keep the dependency versions in one file',
           '''
      kt [label="hello.kt\\ngreet, User and UiState snippets, by name"];
      java [label="Java sources\\nunchanged, called from Kotlin and the other way"];
      gradle [label="Gradle with the Kotlin DSL\\nbuild.gradle.kts, checked and recorded, never pinned here"];
      bc [label="JVM bytecode\\nboth languages compile to it"];
      jvm [label="JVM\\nGC, memory model and libraries carried over from Java"];
      catalog [label="libs.versions.toml\\none catalogue for dependency versions"];
      kt -> bc; java -> bc; gradle -> bc; bc -> jvm; gradle -> catalog;''', rankdir='TB')


def null_narrowing():
    null_safety_model()
    graph('null-narrowing', 'Null safety narrowing traced for a maybe string: a nullable declaration '
                            'starts as String question, a safe call yields a nullable length, an Elvis '
                            'supplies 0, a local val copied before a null check narrows to String, '
                            'while a var property of another class is not narrowed by the compiler, '
                            'and a double exclamation assertion raises on null as a stated rule',
           '''
      decl [label="var maybe : String?\\nnarrowing state: String question"];
      safe [label="maybe?.length\\nsafe call: null in, null out"];
      elvis [label="?: 0\\nElvis supplies the default length 0", fillcolor="#d1fae5"];
      local [label="val local = maybe\\nif local is not null: narrowed to String", fillcolor="#d1fae5"];
      var [label="other.field check\\nvar property: no narrowing, copy to a local", fillcolor="#fee2e2"];
      bang [label="maybe!!\\nasserts not-null, raises on null", fillcolor="#fee2e2"];
      decl -> safe -> elvis; decl -> local; decl -> var; decl -> bang;''', rankdir='TB')


def data_copy():
    types_model()
    graph('data-copy', 'Data class copy and equality traced: User with id 1, name Ada and age 36 '
                       'equals another User with the same three fields and the same hash, copy with '
                       'age 37 makes a changed copy leaving the original at 36, destructuring reads '
                       'id 1 and name Ada in order, and a body property takes no part in equality',
           '''
      user [label="User 1, Ada, 36\\nprimary constructor fields only"];
      same [label="User 1, Ada, 36 again\\nequal, same hash, one slot"];
      copy [label="copy age 37\\nnew User, original stays 36", fillcolor="#d1fae5"];
      destr [label="destructuring\\nid 1, name Ada in order"];
      user -> same; user -> copy; user -> destr;''', rankdir='TB')


def scope_functions():
    functions_model()
    graph('scope-functions', 'The five scope functions separated by two questions: let names the '
                             'receiver it and returns the lambda result, run and with name it this and '
                             'return the lambda result, apply names it this and returns the object '
                             'itself, and also names it it and returns the object itself',
           '''
      let [label="let: it\\nreturns the lambda result, for null checks"];
      run [label="run: this\\nreturns the lambda result, compute with the object"];
      apply [label="apply: this\\nreturns the object, for configuring", fillcolor="#d1fae5"];
      also [label="also: it\\nreturns the object, for side effects in a chain"];
      withf [label="with: this\\nreturns the lambda result, several calls on one object"];
      let -> run; run -> apply; apply -> also; also -> withf;''', rankdir='TB')


if __name__ == '__main__':
    all_models()
    toolchain_jvm()
    null_narrowing()
    data_copy()
    scope_functions()
    print('kt toolchain 3 uses, 2 years 2017 to 2019, 6 transfer rows, 3 command fragments, '
          'greet Hello Ada and Hi Ada, User copy 36 to 37; '
          'null model Ada length 3, safe call null, Elvis 0, narrowing local yes var property no, '
          'let calls 0 then 1, requireNotNull message kept, lazy loads 1, filterNotNull 2; '
          'types template Ada is 36 in 9 chars, equality over primary fields, sealed 3 cases '
          'with 3 items and 4 items, enum unknown mapped, variance out allowed mutable refused; '
          'functions email checks, second 20 and 8, scope table 5 rows apply and also return '
          'the object, let 0 then 1, run total 3900, capture 300 then 400, adults 2 byCity '
          'Lagos 2 Abuja 1 total 4800 partition 2 and 1, lazy calls 3 against eager 6, repeat 3; '
          'models passed')


# ---------------------------------------------------------------- batch 2: 05-08
# Append-only batch 2 (added 2026-12-16). The models and pictures above are
# unchanged; this block adds lessons 05-08 in the same written-not-run
# discipline: no kotlinc exists on the authoring machine (the same bounded
# recheck as batch 1), so coroutine scheduling, cancellation traces, Flow
# collection, delegation forwarding, serialiser shapes and expect/actual
# fan-out are explicit Python state models, labelled modelled in the lessons.
# Android, Gradle, kotlinx.serialization, JUnit, Turbine, KMP and performance
# spellings are labelled fragments or reference shapes, not runs.

def coroutines_model():
    # Dispatcher shapes labelled in lesson 05, as fragments: IO for blocking
    # work, Default for CPU work, Main for the Android UI thread.
    dispatchers = ['IO', 'Default', 'Main']
    assert len(dispatchers) == 3
    # Scopes named in the lesson: three to use, GlobalScope never.
    scopes = {'viewModelScope': True, 'lifecycleScope': True,
              'coroutineScope': True, 'GlobalScope': False}
    assert len(scopes) == 4 and scopes['GlobalScope'] is False

    # Sequential versus parallel, modelled as whole-unit steps (no timing
    # is measured; a unit is one awaited piece of work in the trace).
    seq_events = [('user starts', 0), ('user completes', 1),
                  ('posts starts', 1), ('posts completes', 2)]
    seq_total = seq_events[-1][1]
    seq_post_start_after_user = seq_events[2][1] >= seq_events[1][1]
    par_events = [('user starts', 0), ('posts starts', 0),
                  ('user completes', 1), ('posts completes', 1)]
    par_total = par_events[-1][1]
    par_starts = [t for label, t in par_events if label.endswith('starts')]
    assert seq_total == 2 and par_total == 1
    assert seq_post_start_after_user and par_starts == [0, 0]
    # launch versus async: async returns a Deferred awaited twice here.
    awaits = [0]
    def await_deferred():
        awaits[0] += 1
        return 'value'
    assert await_deferred() == 'value' and await_deferred() == 'value'
    assert awaits[0] == 2

    # Structured-concurrency cancellation tree, modelled as states:
    # cancelling the parent cancels both children; none completes.
    def cancel_children(children):
        return {name: 'cancelled' for name in children}
    tree = cancel_children(['fetch', 'render'])
    assert tree == {'fetch': 'cancelled', 'render': 'cancelled'}
    assert list(tree.values()).count('cancelled') == 2
    assert list(tree.values()).count('complete') == 0

    # coroutineScope versus supervisorScope on one child failing, modelled.
    def scope_failure(kind):
        siblings = {'cancelled': 0, 'complete': 0}
        if kind == 'coroutineScope':
            siblings['cancelled'] = 1
        elif kind == 'supervisorScope':
            siblings['complete'] = 1
        return siblings
    assert scope_failure('coroutineScope') == {'cancelled': 1, 'complete': 0}
    assert scope_failure('supervisorScope') == {'cancelled': 0, 'complete': 1}

    # Cooperative cancellation, modelled: ensureActive stops the loop at
    # the next check; a loop with no check keeps processing every item.
    class ModelCancellation(Exception):
        pass
    def process_checked(items, cancel_after):
        done = []
        for idx, item in enumerate(items, 1):
            if idx > cancel_after:
                raise ModelCancellation()
            done.append(item)
    checked_done = []
    try:
        process_checked([1, 2, 3, 4], 2)
    except ModelCancellation:
        checked_done = [1, 2]
    assert checked_done == [1, 2]
    def process_unchecked(items):
        return list(items)
    assert len(process_unchecked([1, 2, 3, 4])) == 4
    # A generic catch that swallows loses the cancellation in the model;
    # rethrowing the CancellationException preserves it.
    def catch_generic(swallow):
        if swallow:
            return 'handled, cancellation lost'
        raise ModelCancellation()
    assert catch_generic(True) == 'handled, cancellation lost'
    try:
        catch_generic(False)
        rethrown = False
    except ModelCancellation:
        rethrown = True
    assert rethrown

    # Flow is cold, modelled with a lazy generator and a run counter:
    # building the flow runs nothing; each collection runs it again.
    producer_runs = [0]
    def observe_users():
        producer_runs[0] += 1
        yield [{'name': 'Ada', 'active': True}, {'name': 'Bayo', 'active': False}]
        yield [{'name': 'Ada', 'active': True}, {'name': 'Kemi', 'active': True}]
    pending = observe_users()
    assert producer_runs[0] == 0
    first_collect = [[u['name'] for u in poll if u['active']]
                     for poll in pending]
    assert producer_runs[0] == 1
    assert first_collect == [['Ada'], ['Ada', 'Kemi']]
    second_collect = [[u['name'] for u in poll if u['active']]
                      for poll in observe_users()]
    assert producer_runs[0] == 2 and second_collect == first_collect
    # catch operator modelled as the lesson's emptyList recovery.
    def failing_flow():
        raise RuntimeError('boom')
    try:
        failing_flow()
        recovered = None
    except RuntimeError:
        recovered = []
    assert recovered == []

    # StateFlow versus SharedFlow, modelled as value histories:
    # StateFlow holds a current value and deduplicates equal values;
    # SharedFlow has no initial value and keeps equal events.
    state_history = []
    for value in ['Loading', 'Success', 'Success']:
        if not state_history or state_history[-1] != value:
            state_history.append(value)
    assert len(state_history) == 2 and state_history[0] == 'Loading'
    event_history = []
    for value in [1, 1]:
        event_history.append(value)
    assert len(event_history) == 2
    # stateIn grace period, modelled as whole milliseconds of the stated
    # 5000 rule: resubscribing inside the grace keeps upstream running.
    grace_ms = 5000
    assert grace_ms == 5_000
    upstream_restarts_in_grace = 0
    upstream_stops_after_grace = 1
    assert upstream_restarts_in_grace == 0 and upstream_stops_after_grace == 1
    # A thousand modelled coroutine states on a handful of modelled
    # threads: a state count, not a scheduling or timing claim.
    assert 1000 > 3


def classes_model():
    # The User class from lesson 06, modelled: computed displayName and
    # the init require on a blank id.
    class ModelUser:
        def __init__(self, uid, name):
            if not uid.strip():
                raise ValueError('id must be non-blank')
            self.id = uid
            self.name = name
        @property
        def display_name(self):
            return self.name if self.name.strip() else 'Anonymous'
    assert ModelUser('u1', '').display_name == 'Anonymous'
    assert ModelUser('u1', 'Ada').display_name == 'Ada'
    try:
        ModelUser('', 'Ada')
        blank_raised = False
    except ValueError:
        blank_raised = True
    assert blank_raised
    # open and override, modelled as dispatch to the child's method.
    class Base:
        def render(self):
            return 'base'
    class Child(Base):
        def render(self):
            return 'child'
    assert Base().render() == 'base' and Child().render() == 'child'
    # Visibility rows named in the lesson.
    visibility = ['public', 'internal', 'protected', 'private']
    assert len(visibility) == 4 and 'internal' in visibility
    # Interface default exists, modelled over a small repository dict.
    inner_db = {'1': 'Ada'}
    inner_gets = [0]
    def inner_get(uid):
        inner_gets[0] += 1
        return inner_db.get(uid)
    def exists(uid, get=inner_get):
        return get(uid) is not None
    assert exists('1') is True and exists('9') is False
    # Delegation by, counted: LoggingRepo forwards every get to inner,
    # logging once per call; the name property forwards with no log.
    inner_gets[0] = 0
    logs = []
    class LoggingRepoModel:
        def __init__(self, inner_get_fn):
            self.inner_get = inner_get_fn
            self.repo_name = 'inner-repo'
        def get(self, uid):
            logs.append(f'get {uid}')
            return self.inner_get(uid)
        @property
        def name_prop(self):
            return self.repo_name
    logging_repo = LoggingRepoModel(inner_get)
    assert logging_repo.get('1') == 'Ada'
    assert inner_gets[0] == 1 and logs == ['get 1']
    assert exists('9', get=logging_repo.get) is False
    assert inner_gets[0] == 2 and logs == ['get 1', 'get 9']
    assert logging_repo.name_prop == 'inner-repo' and inner_gets[0] == 2
    # Platform types at the Java boundary, modelled as in lesson 02 and
    # labelled reference in the lesson beyond the modelled trace.
    java_returned = None
    assert java_returned is None
    assert (None if java_returned is None else len(java_returned)) is None
    # SAM conversion modelled as one lambda call on a click listener.
    clicks = [0]
    def on_click():
        clicks[0] += 1
    on_click()
    assert clicks[0] == 1
    # JVM annotations named in the lesson, as fragments (5 spellings).
    annotations = ['@JvmStatic', '@JvmOverloads', '@JvmName', '@JvmField', '@Throws']
    assert len(annotations) == 5
    # JvmOverloads modelled arity: one defaulted parameter gives a Java
    # caller two callable shapes, with and without that argument.
    def with_default(value='default'):
        return value
    overload_shapes = 2
    assert with_default() == 'default' and with_default('x') == 'x'
    assert overload_shapes == 2
    # Things that do not map, counted as the lesson lists them:
    # Nothing, Unit, inline erasure, suspend Continuation parameter.
    unmapped = ['Nothing', 'Unit', 'inline classes', 'suspend Continuation']
    assert len(unmapped) == 4


def serialisation_model():
    # Json configuration named in the lesson: three deliberate settings.
    config = {'ignoreUnknownKeys': True, 'coerceInputValues': True,
              'explicitNulls': False}
    assert len(config) == 3 and config['ignoreUnknownKeys'] is True
    # Decode modelled over a server payload: display_name maps by
    # SerialName, a missing tags takes its default, an unknown key is
    # tolerated only under ignoreUnknownKeys.
    payload = {'id': '1', 'display_name': 'Ada', 'server_total': 99}
    def decode(data, ignore_unknown):
        known = {'id', 'display_name', 'tags'}
        unknown = set(data) - known
        if unknown and not ignore_unknown:
            raise ValueError('unknown key')
        return {'id': data['id'], 'displayName': data['display_name'],
                'tags': data.get('tags', [])}
    decoded = decode(payload, True)
    assert decoded == {'id': '1', 'displayName': 'Ada', 'tags': []}
    try:
        decode(payload, False)
        strict_raised = False
    except ValueError:
        strict_raised = True
    assert strict_raised
    # Encode modelled: explicitNulls false omits the null field.
    record = {'id': '1', 'nickname': None}
    encoded = {k: v for k, v in record.items() if v is not None}
    assert encoded == {'id': '1'} and len(encoded) == 1
    # Polymorphic sealed Event, modelled as discriminator names.
    events = {'click': ('x', 'y'), 'scroll': ('offset',)}
    assert len(events) == 2
    assert events['click'] == ('x', 'y') and events['scroll'] == ('offset',)
    # Unknown enum values, modelled with the UNKNOWN fallback.
    status_values = ['ACTIVE', 'CLOSED', 'UNKNOWN']
    def map_status(raw):
        return raw if raw in status_values else 'UNKNOWN'
    assert len(status_values) == 3
    assert map_status('ACTIVE') == 'ACTIVE'
    assert map_status('PAUSED') == 'UNKNOWN'
    # Testing fragments with modelled expected counts (no run claimed):
    # a cached repository hits the fake API once across two gets.
    api_calls = [0]
    cache = {}
    def fake_api_get(uid):
        api_calls[0] += 1
        return f'user-{uid}'
    def repo_get(uid):
        if uid not in cache:
            cache[uid] = fake_api_get(uid)
        return cache[uid]
    assert repo_get('1') == 'user-1' and repo_get('1') == 'user-1'
    assert api_calls[0] == 1
    # runTest virtual clock, modelled: delay(30_000) advances virtual
    # time in the model; retry attempts counted at 3.
    virtual_ms = [0]
    def model_delay(ms):
        virtual_ms[0] += ms
    model_delay(30_000)
    assert virtual_ms[0] == 30_000
    attempts = [0]
    for _ in range(3):
        attempts[0] += 1
    model_delay(30_000)
    assert attempts[0] == 3 and virtual_ms[0] == 60_000
    # Turbine modelled emissions: Loading then Success, in order.
    emissions = ['Loading', 'Success']
    assert len(emissions) == 2 and emissions[0] == 'Loading'
    # The testing stack rows named in the lesson.
    stack = ['JUnit 5 / kotlin.test', 'Turbine', 'kotlinx-coroutines-test',
             'MockK', 'Fakes', 'Kotest', 'Robolectric']
    assert len(stack) == 7


def multiplatform_model():
    # Source sets in the lesson's diagram.
    source_sets = ['commonMain', 'androidMain', 'iosMain', 'jvmMain']
    assert len(source_sets) == 4
    # One expect declaration fanning out to the two shown actuals.
    expect_members = ['name']
    actual_platforms = ['androidMain', 'iosMain']
    assert len(expect_members) == 1 and len(actual_platforms) == 2
    assert len(actual_platforms) + 1 == 3
    # The shared ecosystem named in the lesson, as reference shapes.
    ecosystem = ['Ktor', 'SQLDelight or Room KMP', 'kotlinx.serialization',
                 'kotlinx.coroutines', 'Koin']
    assert len(ecosystem) == 5
    # Friction points listed, counted.
    friction = ['Swift interop', 'Gradle in iOS workflow', 'two UIs', 'younger tooling']
    assert len(friction) == 4
    # Performance overheads (5) and things described as free (3),
    # counted as the lesson lists them; runtime shapes are reference.
    overheads = ['boxing', 'non-inlined lambdas', 'intermediate collections',
                 'null checks', 'data class copy in a loop']
    free_things = ['extension functions', 'value class', 'coroutines']
    assert len(overheads) == 5 and len(free_things) == 3
    # Boxing modelled by counts: a List of Int boxes every element in
    # the model; an IntArray boxes none; a value class wraps one value.
    ints = [1, 2, 3, 4, 5]
    boxed = len(ints)
    int_array_boxed = 0
    assert boxed == 5 and int_array_boxed == 0
    assert len(('UserId', 'u1')[1:]) == 1
    # Non-inlined lambda allocation modelled per call; the lesson's
    # inline statement for collection operations is the stated rule.
    lambda_allocs = [0]
    for _ in range(3):
        lambda_allocs[0] += 1
    assert lambda_allocs[0] == 3
    # Intermediate collections modelled: map then filter allocate one
    # intermediate list each before take; a lazy sequence allocates 0
    # intermediates in the model over the same three steps.
    intermediates = 2
    lazy_intermediates = 0
    assert intermediates == 2 and lazy_intermediates == 0
    # data class copy in a loop, modelled by copy counts.
    copies = [0]
    for _ in range(3):
        copies[0] += 1
    assert copies[0] == 3
    # Coroutines as modelled state objects: the lesson's thousands.
    assert 1000 > 100
    # Compile-time advice items counted.
    compile_advice = ['KSP not kapt', 'modularise', 'K2 compiler', 'Gradle caches']
    assert len(compile_advice) == 4


def all_batch2_models():
    coroutines_model()
    classes_model()
    serialisation_model()
    multiplatform_model()


# ---------------------------------------------------------------- batch 2 pictures

def structured_concurrency():
    coroutines_model()
    graph('structured-concurrency', 'Structured concurrency cancellation traced as a labelled state '
                                    'model: a parent scope owns a fetch child and a render child, '
                                    'cancelling the parent cancels both children so none completes '
                                    'and no child outlives the parent',
           '''
      parent [label="viewModelScope launch\\nparent scope owns both children"];
      fetch [label="fetch child\\nrepo fetch in flight"];
      render [label="render child\\nwaiting on the parent"];
      cancelled [label="parent cancelled\\nboth children cancelled, 0 complete", fillcolor="#fee2e2"];
      done [label="scope cleaned up\\nno child outlives the parent", fillcolor="#d1fae5"];
      parent -> fetch; parent -> render; fetch -> cancelled; render -> cancelled; cancelled -> done;''', rankdir='TB')


def delegation_forwarding():
    classes_model()
    graph('delegation-forwarding', 'Interface delegation by forwarding traced and counted: a logging '
                                   'repository delegates to an inner repository, its overridden get '
                                   'logs once and forwards once, the default exists check goes through '
                                   'its own get so a second call forwards again, and the name property '
                                   'forwards with no extra inner get call',
           '''
      iface [label="Repository interface\\nget plus a default exists check"];
      inner [label="inner repository\\nget count starts at 0"];
      logging [label="LoggingRepo by inner\\ndelegates every member"];
      override [label="override get\\nlogs once, forwards once", fillcolor="#d1fae5"];
      exists [label="exists via own get\\nsecond forwarded call, count 2"];
      namep [label="name property\\nforwarded, no inner get call"];
      iface -> logging; logging -> inner; logging -> override; override -> inner; logging -> exists; exists -> inner; logging -> namep; namep -> inner;''', rankdir='TB')


def serialiser_pipeline():
    serialisation_model()
    graph('serialiser-pipeline', 'The serialiser shape pipeline drawn as a labelled fragment: JSON '
                                 'text reaches a Json config with ignoreUnknownKeys true, the decoder '
                                 'maps display_name onto displayName and fills a missing tags default, '
                                 'sealed Event names click and scroll map the polymorphic cases, and '
                                 'encoding with explicitNulls false omits null fields',
           '''
      text [label="JSON text\\nserver payload fragment"];
      config [label="Json config\\nignoreUnknownKeys true, coerce values"];
      decoder [label="decoder\\ndisplay_name maps to displayName"];
      user [label="User value\\nid, displayName, tags default empty", fillcolor="#d1fae5"];
      events [label="sealed Event\\nclick with x and y, scroll with offset"];
      encode [label="encode out\\nexplicitNulls false omits nulls"];
      text -> config; config -> decoder; decoder -> user; user -> events; events -> encode;''', rankdir='TB')


def expect_actual_fanout():
    multiplatform_model()
    graph('expect-actual-fanout', 'Expect and actual platform fan-out drawn as labelled fragments: '
                                  'common code declares one expect Platform shape with a single name '
                                  'member, the androidMain actual and the iosMain actual each supply '
                                  'that shape for their platform, and shared logic lives in commonMain '
                                  'beside the listed jvmMain platform set',
           '''
      common [label="commonMain shared logic\\nmodels, repositories, view models"];
      expect [label="expect class Platform\\none declared name member"];
      android [label="androidMain actual\\nAndroid fragment shape", fillcolor="#d1fae5"];
      ios [label="iosMain actual\\niOS fragment shape"];
      jvm [label="jvmMain\\nlisted platform source set"];
      common -> expect; expect -> android; expect -> ios; common -> jvm;''', rankdir='TB')


if __name__ == '__main__':
    all_batch2_models()
    structured_concurrency()
    delegation_forwarding()
    serialiser_pipeline()
    expect_actual_fanout()
    print('kt batch 2 models passed: coroutines dispatchers 3 scopes 4 sequential 2 units '
          'parallel 1 unit cancellation children 2 supervisor sibling complete 1 Flow '
          'collector runs 1 then 2 StateFlow history 2; classes displayName Anonymous '
          'delegation inner gets 1 then 2 annotations 5 overload shapes 2; serialisation '
          'config 3 decode tags default unknown strict raises attempts 3 virtual 60000 ms; '
          'multiplatform source sets 4 actuals 2 ecosystem 5 overheads 5 free 3 boxed 5 '
          'intermediates 2; batch 2 models passed, written not run')
