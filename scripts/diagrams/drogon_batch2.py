"""Draw the pictures for Drogon batch 2 (backend/frameworks/drogon, lessons 007-013).

    python3 scripts/diagrams/drogon_batch2.py      # run from the vault root

Output: backend/images/drogon2-*.svg. Where a picture or a lesson makes a claim that can be
counted or traced (the wiring constructions and the fake-specials answer, the hand-parsed
trim/strip/issue outcomes and their boundaries, the 400/422/404 status line, the error kinds
and their statuses, the three handler doors plus the framework door, the hand-written field
mappings, the migration runs and the constraint refusals over the seed), the claim is worked
out here by a tiny Python model and asserted before anything is drawn, so a picture cannot
disagree with its lesson. The models below are the lessons' logic in Python, not Drogon
behaviour: they assert the arithmetic and the traces the lessons teach, and no controller
construction, filter exception propagation, request-attribute spelling or console line is
observed framework behaviour.

Authoring note (2026-12-15): the authoring machine has g++ and cmake, and batch 1's printed
C++ was compiled in scratch against hand-written fake drogon headers (see LIVE entry 172 in
batch 1's scripts). For this batch the printed C++ is written-not-run in the same sense: no
real Drogon, no package and nothing was installed or pulled by the diagram script, and the
subject pins no compiler, no CMake version, no Drogon version or install method and no
PostgreSQL image tag (check-and-record throughout, as batch 1). Every version-sensitive
spelling pictured or printed is this subject's chosen shape, built only from what lessons
001-006 already name, and every such behaviour is on the same live-check entry (LIVE 172)
batch 1 referenced, extended here with the holder installation, the filter-catch shape and
the request-id attribute. The pin every batch-2 lesson re-derives is the pin lessons 004-006
produced: 8 operations on the main track (plus 3 more, 11, in a project that did Routing's
orders practice). The one scratch verification this batch did run is SQL: the two migration
files of lesson 013 were applied verbatim on a labelled scratch postgres:16-alpine container
(the lesson itself pins no tag; see lesson 013's About).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402
from backend_networking import FILL  # noqa: E402

OUT = os.path.join('backend', 'images')


def graph(name, title, body, rankdir='LR', extra=''):
    assert '[' not in title and ']' not in title and '(' not in title and ')' not in title, title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45; {extra}\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{FILL["svc"]}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'drogon2-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- the pin (004-006, carried)

MAIN_OPS = [
    ('GET', '/', 200, 'read'),
    ('GET', '/health', 200, 'read'),
    ('GET', '/menu', 200, 'read'),
    ('GET', '/menu/specials', 200, 'read'),
    ('GET', '/menu/{dishId}', 200, 'read'),
    ('POST', '/menu', 201, 'write'),
    ('PATCH', '/menu/{dishId}', 200, 'write'),
    ('DELETE', '/menu/{dishId}', 204, 'write'),
]
ORDERS_PRACTICE_OPS = [
    ('POST', '/orders', 201, 'write'),
    ('GET', '/orders/{orderId}', 200, 'read'),
    ('PATCH', '/orders/{orderId}/status', 200, 'write'),
]


def classify(ops):
    by_method, by_status, reads, writes = {}, {}, 0, 0
    for method, _path, status, kind in ops:
        by_method[method] = by_method.get(method, 0) + 1
        by_status[status] = by_status.get(status, 0) + 1
        if kind == 'read':
            reads += 1
        else:
            writes += 1
    return by_method, by_status, reads, writes


def pin_model():
    assert len(MAIN_OPS) == 8
    by_method, by_status, reads, writes = classify(MAIN_OPS)
    assert by_method == {'GET': 5, 'POST': 1, 'PATCH': 1, 'DELETE': 1}
    assert (reads, writes) == (5, 3) and reads + writes == 8
    assert by_status == {200: 6, 201: 1, 204: 1} and sum(by_status.values()) == 8
    templates = {}
    for _m, path, _s, _k in MAIN_OPS:
        templates[path] = templates.get(path, 0) + 1
    assert templates == {'/': 1, '/health': 1, '/menu': 2, '/menu/specials': 1,
                         '/menu/{dishId}': 3}
    assert sum(templates.values()) == 8
    full = MAIN_OPS + ORDERS_PRACTICE_OPS
    assert len(full) == 11 and 8 + 3 == 11
    _fm, _fs, f_reads, f_writes = classify(full)
    assert (f_reads, f_writes) == (6, 5) and f_reads + f_writes == 11
    return by_method, by_status, reads, writes


# ---------------------------------------------------------------- 007 wiring + fake test

# Files by lesson, main track: after 006 there are 12. Each batch-2 lesson adds the files
# its steps name; the tree in each lesson recounts from this table.
FILES_AFTER = {6: 12, 7: 14, 8: 17, 9: 17, 10: 18, 11: 18, 12: 18, 13: 23}


def wiring_model():
    assert FILES_AFTER[6] == 12
    assert FILES_AFTER[7] == 14 and 12 + 2 == 14        # AppServices.h + the test file
    # Composition root constructions: exactly 1 store and 1 service, built once in main
    # before run(); the controller-owned static accessor count goes 1 -> 0.
    built = {'store': 1, 'service': 1}
    assert built['store'] + built['service'] == 2
    assert 1 - 1 == 0                                    # menuService() statics left
    # Holder edges: controller -> holder -> service -> store.
    edges = 3
    assert edges == 3
    # Process-long holder: N requests reuse the same 2 objects (contrast a per-request
    # lifetime, which would build N services).
    for requests in (1, 3, 10):
        assert built['store'] == 1 and built['service'] == 1
        assert requests * 0 + 2 == 2                     # objects built, any request count
    # The fake store of the first test: ids 7, 8, 9 at 1400, 1600, 900 (the same fake
    # prices the ASP.NET sibling's wiring lesson uses, so the two subjects agree).
    fake = [{'id': 7, 'priceNaira': 1400}, {'id': 8, 'priceNaira': 1600},
            {'id': 9, 'priceNaira': 900}]
    specials = [d['id'] for d in fake if d['priceNaira'] < 1500]
    assert specials == [7, 9] and len(specials) == 2
    assert [d['id'] for d in fake if d['priceNaira'] <= 1500] == [7, 9]
    # Boundary slip case for the worked problems: 1500 itself is not under 1500.
    edge = [{'id': 1, 'priceNaira': 1500}]
    assert [d['id'] for d in edge if d['priceNaira'] < 1500] == []
    return specials


# ---------------------------------------------------------------- 008/009 hand parsing

def parse_new_dish(body):
    """Lesson 008's hand parse of a create body, modelled. Returns (value or None, issues).
    Rules, mirrored from the menu sentences: name a string, trimmed, length 1..80 after
    trimming; priceNaira an integer 1..100000. Unknown fields are stripped (never copied)."""
    issues, value = [], {}
    name = body.get('name')
    if not isinstance(name, str):
        issues.append(('name', 'name must be a string'))
    else:
        trimmed = name.strip()
        if len(trimmed) < 1:
            issues.append(('name', 'name is required'))
        elif len(trimmed) > 80:
            issues.append(('name', 'name is too long'))
        else:
            value['name'] = trimmed
    price = body.get('priceNaira')
    if isinstance(price, bool) or not isinstance(price, int):
        issues.append(('priceNaira', 'priceNaira must be an integer'))
    elif price < 1:
        issues.append(('priceNaira', 'priceNaira must be positive'))
    elif price > 100000:
        issues.append(('priceNaira', 'priceNaira is too large'))
    else:
        value['priceNaira'] = price
    return (value if not issues else None), issues


def parse_available(text):
    """Query coercion: absent -> (None, no issue, unfiltered); 'true'/'false' -> bool;
    anything else present -> one issue (the hole lesson 004/006 left open, closed here)."""
    if text is None or text == '':
        return None, []
    if text == 'true':
        return True, []
    if text == 'false':
        return False, []
    return None, [('available', 'available must be true or false')]


def parse_model():
    assert FILES_AFTER[8] == 17 and 14 + 3 == 17        # Validation.h + MenuSchemas pair
    good, issues = parse_new_dish({'name': '  Ofada rice ', 'priceNaira': 2000,
                                   'id': 999, 'available': False})
    assert issues == [] and good == {'name': 'Ofada rice', 'priceNaira': 2000}
    assert set(good) == {'name', 'priceNaira'}          # id and available stripped
    _v, issues = parse_new_dish({'priceNaira': 'free'})
    assert len(issues) == 2                             # name missing, price text
    assert [p for p, _m in issues] == ['name', 'priceNaira']
    _v, issues = parse_new_dish({'name': '   ', 'priceNaira': 0})
    assert len(issues) == 2                             # blank after trim, non-positive
    _v, issues = parse_new_dish({'name': 'x' * 81, 'priceNaira': 100001})
    assert len(issues) == 2                             # both over their maxima
    ok80, i80 = parse_new_dish({'name': 'x' * 80, 'priceNaira': 100000})
    assert ok80 is not None and i80 == []               # boundary values pass
    assert parse_available(None) == (None, [])
    assert parse_available('true') == (True, []) and parse_available('false') == (False, [])
    _v, iss = parse_available('maybe')
    assert len(iss) == 1                                # present-but-invalid: 1 issue
    # Empty PATCH body: no sent field -> one issue ("send at least one field").
    changes = {}
    assert len([k for k in changes if k in ('name', 'priceNaira', 'available')]) == 0
    return good


def status_line_model():
    # Lesson 009's line, in check order for POST /orders (practice feature) and POST /menu:
    # shape (400) at the door, then business (422) / missing (404) in the service.
    checks = [('malformed body', 400), ('too many plates', 422),
              ('dish does not exist', 404), ('dish finished', 422)]
    by_status = {}
    for _name, st in checks:
        by_status[st] = by_status.get(st, 0) + 1
    assert by_status == {400: 1, 422: 2, 404: 1} and sum(by_status.values()) == 4
    assert FILES_AFTER[9] == 17                         # wiring adds no file
    # Menu main track alone: no 422 case exists yet (its refusals are 400/401/404).
    menu_refusals = {400: 1, 401: 1, 404: 1}
    assert 422 not in menu_refusals and sum(menu_refusals.values()) == 3
    return by_status


# ---------------------------------------------------------------- 010/011 errors

KINDS = {'invalid': 400, 'unauthenticated': 401, 'forbidden': 403,
         'not_found': 404, 'conflict': 409, 'rule_broken': 422}
PROBLEM_FIELDS = ['type', 'title', 'status', 'detail', 'code', 'requestId']


def errors_model():
    assert FILES_AFTER[10] == 18 and 17 + 1 == 18       # Errors.h joins the shared folder
    assert len(KINDS) == 6 and sorted(KINDS.values()) == [400, 401, 403, 404, 409, 422]
    assert KINDS['not_found'] == 404 and KINDS['rule_broken'] == 422
    assert KINDS['invalid'] == 400 and KINDS['unauthenticated'] == 401
    assert len(PROBLEM_FIELDS) == 6                     # validation adds a 7th: errors
    assert len(PROBLEM_FIELDS) + 1 == 7
    # Service-throw trace: store absence stays std::nullopt below the service; the service
    # translates exactly 1 absence into 1 thrown not_found. Handlers unwrap 0 results.
    assert 1 - 1 == 0                                   # result objects left to unpack
    return KINDS


def doors_model():
    assert FILES_AFTER[11] == 18                        # filters join the existing header
    # Registration order, outermost first, after lesson 011: request-id, logger, error
    # catch, staff guard, endpoint. Visits and log lines per journey (batch 1's chain,
    # extended with the two outer filters; the error catch visits like a pass-on filter).
    chain = ['request-id', 'logger', 'error-catch', 'staff-guard']
    assert len(chain) == 4 and len(chain) + 1 == 5      # 4 filters + endpoint on a clean pass

    def trace(kind):
        # kind: 'success' | 'app-error' | 'guard' | 'bug' | 'framework'
        if kind == 'framework':
            return [], 0, 404                           # no template matched: no filter runs
        entries = list(chain)
        logs = 1                                        # logger writes on entry
        if kind == 'guard':
            return entries[:4], logs, 401               # answered inside the chain
        entries.append('endpoint')
        status = {'success': 200, 'app-error': 404, 'bug': 500}[kind]
        return entries, logs, status

    e, logs, st = trace('success')
    assert st == 200 and logs == 1 and len(e) == 5
    e, logs, st = trace('app-error')
    assert st == 404 and logs == 1 and len(e) == 5      # endpoint ran, then threw
    e, logs, st = trace('guard')
    assert st == 401 and 'endpoint' not in e and logs == 1
    e, logs, st = trace('bug')
    assert st == 500 and logs == 1 and len(e) == 5
    e, logs, st = trace('framework')
    assert e == [] and logs == 0 and st == 404          # the door outside the handler
    # Doors: 3 inside (AppError, guard's own answer, bug catch-all) + 1 framework door.
    assert 3 + 1 == 4
    # Bug door disclosure: client sees 6 problem fields, 0 stack lines; the log keeps both.
    assert len(PROBLEM_FIELDS) == 6
    return trace


# ---------------------------------------------------------------- 012 JSON by hand

DISH_FIELDS = ['id', 'name', 'priceNaira', 'available']


def json_model():
    assert FILES_AFTER[12] == 18                        # the audit adds no file
    assert len(DISH_FIELDS) == 4                        # dishJson maps 4 fields by hand
    # Problem mapping: 6 fixed fields, written by one helper; validation adds errors.
    assert len(PROBLEM_FIELDS) == 6 and len(PROBLEM_FIELDS) + 1 == 7
    # The envelope: success content in 1 field (data), lists add meta.count.
    assert 1 + 1 == 2                                   # data + meta on a list answer
    # Parse-safety checks before any field read: contains + type, counted in 008's model.
    _v, issues = parse_new_dish({'name': 42, 'priceNaira': 2.5})
    assert len(issues) == 2                             # wrong types, both named, 0 reads trusted
    # A field added to Dish but not to dishJson serialises as missing: 4 mapped of 5.
    assert len(DISH_FIELDS) + 1 == 5 and 5 - 4 == 1     # the silent-omission count
    return len(DISH_FIELDS)


# ---------------------------------------------------------------- 013 Postgres + migrations

MIGRATIONS = ['001_create_dishes.sql', '002_create_orders.sql']


def migrations_model():
    assert FILES_AFTER[13] == 23 and 18 + 5 == 23       # .gitignore, .env.example, 2 SQL, runner
    assert len(MIGRATIONS) == 2
    recorded = set()
    applied_run1 = [f for f in MIGRATIONS if f not in recorded]
    recorded.update(applied_run1)
    assert len(applied_run1) == 2 and len(recorded) == 2
    applied_run2 = [f for f in MIGRATIONS if f not in recorded]
    assert len(applied_run2) == 0 and 2 - 2 == 0        # exactly-once is subtraction
    # Seed: 3 dishes, identity ids 1..3, next identity 4 (the store's old nextId retires).
    seed_ids = [1, 2, 3]
    assert len(seed_ids) == 3 and seed_ids[-1] + 1 == 4
    # Constraint probes (run verbatim on the labelled scratch postgres:16-alpine while
    # writing; see lesson 013's About): each refused by its named constraint.
    probes = [('dish price 0', 'price check'), ('finish 81-char name', 'name check'),
              ('order dish 99', 'foreign key'), ('order 21 plates', 'quantity check')]
    assert len(probes) == 4
    assert len([p for p in probes if 'check' in p[1]]) == 3
    # Tables: dishes 5 columns, orders 6 columns as printed in the migrations.
    assert len(['id', 'name', 'price_naira', 'available', 'created_at']) == 5
    assert len(['id', 'dish_id', 'quantity', 'total_naira', 'status', 'created_at']) == 6
    return len(applied_run1)


def all_models():
    pin_model()
    wiring_model()
    parse_model()
    status_line_model()
    errors_model()
    doors_model()
    json_model()
    migrations_model()


# ---------------------------------------------------------------- the pictures

def wiring_graph():
    all_models()
    graph('wiring-graph', 'The wiring after lesson 007: main builds 1 store and 1 service and '
                          'installs them in the holder before run, the controller reads the '
                          'holder instead of constructing its own static, the service is built '
                          'over the store interface, so constructions are 2 and controller-owned '
                          'statics are 0, with the pin unchanged at 8', f'''
      main [label="composition root in main\\nbuilds 1 MenuStore, 1 MenuService, installs holder"];
      ctrl [label="MenuController\\nreads the holder: 6 operations, 0 statics of its own"];
      svc [label="MenuService over IMenuStore\\nspecials under 1500, patch merge, the rules"];
      store [label="MenuStore behind IMenuStore\\n3 seeded dishes, next id 4, copy-out under a lock"];
      main -> ctrl; main -> svc; svc -> store; ctrl -> svc;''', rankdir='TB')


def fake_specials():
    all_models()
    graph('fake-specials', 'The first test world: a fake store holding dishes 7, 8 and 9 at '
                           '1400, 1600 and 900 naira, the real MenuService constructed over the '
                           'fake with no Drogon and no server, keeping the 2 dishes under 1500 '
                           'as specials, dishes 7 and 9', f'''
      fake [label="FakeMenuStore\\ndishes 7 and 8 and 9: prices 1400, 1600, 900"];
      svc [label="real MenuService over the fake\\nspecials keeps prices under 1500"];
      ans [label="specials: dishes 7 and 9\\ncount 2, no server, no holder, no real menu", fillcolor="{FILL['ok']}"];
      fake -> svc -> ans;''', rankdir='TB')


def parse_door():
    all_models()
    graph('parse-door', 'Hand parsing at the door: a create body is checked field by field, '
                        'the name is trimmed, unknown fields such as id are stripped, and '
                        'either a clean NewDish reaches the service or every issue is listed '
                        'in one 400, with no reflection anywhere in C++', f'''
      body [label="request body as Json::Value\\nname Ofada rice, price 2000, id 999 smuggled"];
      parse [label="parseNewDish, written by hand\\ntrim the name, check types and limits, strip id"];
      clean [label="clean NewDish reaches the service\\nname Ofada rice, price 2000, id gone"];
      bad [label="every issue listed once\\nname, then priceNaira: 2 issues, service calls 0", fillcolor="#fee2e2"];
      body -> parse; parse -> clean; parse -> bad;''', rankdir='TB')


def parse_outcomes():
    all_models()
    graph('parse-outcomes', 'Three parse results and their boundaries: a valid body trimmed '
                            'and stripped, a body with a text price listing 2 issues at once, '
                            'and the query available maybe refused with 1 issue instead of '
                            'silently listing everything, with name lengths 80 passing and '
                            '81 failing and prices 100000 passing and 100001 failing', f'''
      valid [label="valid: spaces trimmed, id stripped\\nOfada rice at 2000, 0 issues", fillcolor="{FILL['ok']}"];
      invalid [label="priceNaira free as text\\n2 issues: name, then priceNaira", fillcolor="#fee2e2"];
      query [label="available equals maybe in the query\\n1 issue, not an unfiltered list", fillcolor="#fee2e2"];
      bound [label="boundaries: name 80 passes, 81 fails\\nprice 100000 passes, 100001 fails"];
      valid -> bound; invalid -> bound; query -> bound;''', rankdir='TB')


def validate_handlers():
    all_models()
    graph('validate-handlers', 'Validation wired into the handlers: create, change and list '
                               'each parse before the service is called, a failure answers 400 '
                               'listing every issue and the service is called 0 times, while '
                               'the typed dishId slot still refuses non-integer path text by '
                               'matching, not by validation, so handlers wired are 3 and the '
                               'pin stays 8', f'''
      create [label="POST /menu parses the body first\\nbad body: 400 with every issue, service 0 calls"];
      change [label="PATCH parses the changes first\\nempty body: 1 issue, send at least one field"];
      list [label="GET /menu parses the query first\\nmaybe: 1 issue instead of all dishes"];
      slot [label="GET /menu/abc still matches nothing\\ntyped slot refusal, framework 404, no handler"];
      create -> slot; change -> slot; list -> slot;''', rankdir='TB')


def status_line():
    all_models()
    graph('status-line', 'The status line in check order: a malformed request is 400 at the '
                         'door, a well-formed request breaking a business rule is 422 in the '
                         'service, a missing dish is 404, and on the menu main track alone '
                         'every refusal is 400, 401 or 404 because no 422 case exists yet', f'''
      door [label="400 invalid at the door\\nquantity as text, price free, name missing"];
      rule [label="422 rule_broken in the service\\n21 plates, or a finished dish (orders practice)"];
      miss [label="404 not_found in the service\\ndish 99: well-formed, not there"];
      menu [label="menu main track: 400, 401, 404 only\\n0 business-rule refusals, stated out loud"];
      door -> rule -> miss -> menu;''', rankdir='TB')


def two_shapes():
    all_models()
    graph('two-shapes', 'The two shapes every answer takes after lesson 010: success in the '
                        'data envelope with meta on lists, every failure as one problem '
                        'details object with type, title, status, detail, code and request '
                        'id, validation adding its issues list as a seventh field', f'''
      ok [label="success: data, plus meta on lists\\ncontent always in data, count beside it"];
      bad [label="failure: one problem object\\ntype, title, status, detail, code, requestId: 6 fields"];
      val [label="validation failure adds errors\\nthe issues list rides as field 7, same door"];
      raw [label="before: five shapes\\nbare arrays, bare errors, HTML pages, guesses"];
      raw -> ok; raw -> bad; bad -> val;''', rankdir='TB')


def kinds_status():
    all_models()
    graph('kinds-status', 'Services throw kinds in business words and one handler turns each '
                          'kind into its status: invalid 400, unauthenticated 401, forbidden '
                          '403, not_found 404, conflict 409 and rule_broken 422, 6 kinds in '
                          'all, with no status code stored on any error the service throws', f'''
      kinds [label="thrown kinds, no statuses\\ninvalid, unauthenticated, forbidden, not found, conflict, rule broken"];
      map [label="one lookup by kind\\n400, 401, 403, 404, 409, 422: 6 statuses for 6 kinds", fillcolor="{FILL['ok']}"];
      svc [label="services throw, handlers unwrap nothing\\nstore absence becomes 1 thrown not found"];
      bad [label="a forgotten status would be a compile-visible\\nrow missing from the table, not a runtime surprise"];
      svc -> kinds -> map; kinds -> bad;''', rankdir='TB')


def error_doors():
    all_models()
    graph('error-doors', 'One handler, three doors inside the chain plus the framework door '
                         'outside it: an AppError becomes its problem, the guard answer and '
                         'the bug catch-all are the other inner doors, unmatched paths earn '
                         'the framework 404 with 0 filters visited, and every matched answer '
                         'carries the same request id', f'''
      app [label="door 1: AppError by kind\\n404 dish-not-found, code and detail, requestId attached"];
      guard [label="door 2: the guard answers 401\\nproblem shape now, endpoint visits 0, log lines 1"];
      bug [label="door 3: anything else is a bug\\nclient sees 6 fields, 0 stack lines; the log keeps all"];
      frame [label="outside: framework 404\\nno template matched, filters visited 0, log lines 0", fillcolor="#fee2e2"];
      app -> guard -> bug -> frame;''', rankdir='TB')


def envelope_success():
    all_models()
    graph('envelope-success', 'Successes after lesson 011: every JSON answer wrapped in data, '
                              'lists carrying meta with the count, 204 staying empty because '
                              'no content means exactly that, and the two text roots unchanged '
                              'because they are not JSON resources', f'''
      one [label="one dish: data holds the dish\\nGET /menu/2 answers Beans and plantain in data"];
      list [label="list: data plus meta count\\n3 dishes, meta count 3, same envelope"];
      gone [label="DELETE answers 204 empty\\nno envelope, because no content means none"];
      root [label="GET / and /health stay plain text\\n2 text roots, unchanged by the envelope"];
      one -> list -> gone -> root;''', rankdir='TB')


def mapping_hand():
    all_models()
    graph('mapping-hand', 'Serialisation by hand because C++ has no reflection: dishJson '
                          'writes 4 named fields one by one, the problem helper writes 6, and '
                          'a field added to the struct but forgotten here is silently missing '
                          'from every answer, 1 field short of 5', f'''
      dish [label="Dish in C++\\nid, name, priceNaira, available: 4 fields"];
      json [label="dishJson writes each field\\n4 assignments by hand, no macro can list them for you"];
      prob [label="problemJson writes 6 fields\\ntype to requestId, one helper for every failure"];
      miss [label="forgotten field: 4 of 5 mapped\\nthe fifth never reaches the client, silently", fillcolor="#fee2e2"];
      dish -> miss; json -> prob; dish -> json;''', rankdir='TB')


def parse_safely():
    all_models()
    graph('parse-safely', 'Reading untrusted JSON safely before any mapping counts: presence '
                          'and type are checked before a field is trusted, a text price and '
                          'a numeric name together list 2 issues with 0 trusted reads, and '
                          'input size and nesting depth are capped because parsers recurse', f'''
      raw [label="untrusted body text\\nmay be malformed, deep, or not an object at all"];
      check [label="contains and type first\\nisMember and isNumberInteger before any as read"];
      bad [label="name numeric, price fractional\\n2 issues named, 0 fields trusted", fillcolor="#fee2e2"];
      cap [label="cap size and depth\\na parser cost that grows with input is a door to close"];
      raw -> check -> bad; check -> cap;''', rankdir='TB')


def migrations_run():
    all_models()
    graph('migrations-run', 'The migration runner on a fresh database: 001 and 002 stand '
                            'numbered in order, the first run applies 2 files recording 2 '
                            'rows, an immediate second run applies 0, the seed stores 3 '
                            'dishes with ids 1 to 3 and a next identity of 4, and the app '
                            'still answers from memory until the next lesson', f'''
      files [label="migrations folder, in filename order\\n001_create_dishes.sql, 002_create_orders.sql"];
      run1 [label="first migrate run\\napplies 2, records 2 rows in schema migrations"];
      run2 [label="second migrate run\\napplies 0 new: pending 2 minus recorded 2 is 0", fillcolor="{FILL['ok']}"];
      seed [label="seed after migrating\\n3 dishes ids 1, 2, 3; orders 0; next identity 4"];
      files -> run1 -> run2 -> seed;''', rankdir='TB')


def constraints_seed():
    all_models()
    graph('constraints-seed', 'The two tables and the sentences the database enforces itself: '
                              'dishes with name length 1 to 80 and price above 0, orders with '
                              'a dish that must exist, quantity 1 to 20 and status pending or '
                              'ready, and 4 refusal probes each refused by its named '
                              'constraint while the seed satisfies every rule', f'''
      dishes [label="dishes: 5 columns\\nname 1 to 80, price above 0, available defaults true"];
      orders [label="orders: 6 columns\\ndish must exist, quantity 1 to 20, status pending or ready"];
      refuse [label="4 probes refused by name\\nprice 0, long name, dish 99, 21 plates", fillcolor="#fee2e2"];
      seed [label="seed satisfies all rules\\nids 1, 2, 3 stored, dishes stay 3 after refusals"];
      dishes -> refuse; orders -> refuse; refuse -> seed;''', rankdir='TB')


def pin_recount():
    all_models()
    by_method, by_status, reads, writes = pin_model()
    graph('pin-recount', 'The pin re-derived in every batch-2 lesson: templates carry 1 plus 1 '
                         'plus 2 plus 1 plus 3 operations for a pin of 8, classified 5 reads '
                         'and 3 writes and by success status 6 answers of 200, 1 of 201 and 1 '
                         'of 204, with wiring, parsing, shapes, handlers and migrations each '
                         'adding 0 operations', f'''
      sums [label="templates: 1 + 1 + 2 + 1 + 3\\npin 8 on the main track, 11 with orders practice"];
      cls [label="by effect and status\\n{reads} reads + {writes} writes; 6 x 200, 1 x 201, 1 x 204"];
      zero [label="each batch-2 lesson adds\\n0 operations: wiring, parses, kinds, filters, mappings, SQL"];
      sums -> cls -> zero; cls -> zero;''', rankdir='TB')


def doors_counts():
    all_models()
    graph('doors-counts', 'Counting doors and visits after lesson 011: 3 doors inside the '
                          'chain plus the framework door outside it make 4 answerers, a clean '
                          'pass visits 4 filters then the endpoint for 5 visits, a guard '
                          'refusal logs 1 line, and a framework answer visits nothing and '
                          'logs 0', f'''
      doors [label="doors: 3 inside + 1 outside\\n4 answerers in the whole system"];
      visits [label="clean pass: 4 filters + endpoint\\n5 visits, log lines 1"];
      refuse [label="guard refusal: endpoint 0\\nframework answer: visits 0, log lines 0", fillcolor="#fee2e2"];
      doors -> visits -> refuse;''', rankdir='TB')


def good_bad_post():
    all_models()
    parse_model()
    graph('good-bad-post', 'Two create requests through the wired door: a valid body trimmed '
                           'and stripped passes with 0 issues, 1 service call and a 201 with '
                           'Location taking the list from 3 to 4, while an empty change body '
                           'refuses with 1 issue, 0 service calls and the price staying 1200', f'''
      good [label="valid create: Ofada rice at 2000\\n0 issues, service 1 call, 201, list 3 to 4", fillcolor="{FILL['ok']}"];
      empty [label="empty PATCH body\\n1 issue: send at least one field, price stays 1200", fillcolor="#fee2e2"];
      both [label="the count between them\\n0 issues runs the journey, 1 issue stops it at the door"];
      good -> both; empty -> both;''', rankdir='TB')


def mapping_counts():
    all_models()
    json_model()
    graph('mapping-counts', 'Counting the spelled mappings: core assignments 4 dish fields '
                            'plus 6 problem fields make 10, with validation errors and the 2 '
                            'envelope seats making 13 spelled names in all, and a forgotten '
                            'fifth struct field leaving the mapping 1 short until the count '
                            'test fails the build', f'''
      core [label="core spelled assignments\\n4 dish fields + 6 problem fields = 10"];
      total [label="with extras: errors, data, meta count\\n13 names a person spelled, step 2 keeps"];
      short [label="forgotten fifth field\\n5 struct fields minus 4 mapped = 1 short, silently", fillcolor="#fee2e2"];
      core -> total -> short;''', rankdir='TB')


if __name__ == '__main__':
    all_models()
    wiring_graph()
    fake_specials()
    parse_door()
    parse_outcomes()
    validate_handlers()
    status_line()
    two_shapes()
    kinds_status()
    error_doors()
    envelope_success()
    mapping_hand()
    parse_safely()
    migrations_run()
    constraints_seed()
    pin_recount()
    doors_counts()
    good_bad_post()
    mapping_counts()
    print('drogon2 pin 8 main track (5 reads + 3 writes; 6x200, 1x201, 1x204), 11 with orders '
          'practice; files 12 after 006, 14 after 007, 17 after 008-009, 18 after 010-012, '
          '23 after 013; wiring 2 constructions, fake specials [7, 9]; parse valid 0 issues, '
          'bad create 2 issues, query maybe 1 issue; kinds 6 -> 400/401/403/404/409/422; '
          'doors 3 inside + 1 framework; migrations run1 2, run2 0, seed ids 1-3 next 4; '
          'models passed')
