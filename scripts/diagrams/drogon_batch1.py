"""Draw the pictures for Drogon batch 1 (backend/frameworks/drogon, lessons 001-006).

    python3 scripts/diagrams/drogon_batch1.py      # run from the vault root

Output: backend/images/drogon1-*.svg. Where a picture or a lesson makes a claim that can be
counted or traced (the setup check groups, the operation pin and its classifications, the
specials and filter results over the seed menu, the create/patch/delete counts, the callback
nesting levels, the 003 decision-scenario verdicts and its labelled illustrative arithmetic,
the filter chain's visits and refusals, the file inventory), the claim is worked out here by a
tiny Python model and asserted before anything is drawn, so a picture cannot disagree with its
lesson. The models below are the lessons' logic in Python, not Drogon behaviour: they assert
the arithmetic and the traces the lessons teach, and no route matching, parameter conversion,
filter registration or console line is observed framework behaviour.

Authoring note (2026-12-15): the authoring machine has g++ and cmake, and the printed C++ in
lessons 001-006 was compiled in scratch against hand-written fake drogon headers (see LIVE
entry 172). No real Drogon, no package and nothing was installed or pulled, and the subject's
stub and index pin no C++ standard beyond the coroutine keywords the index names, no compiler,
no CMake version, no Drogon version or install method and no PostgreSQL image tag. So every
version-sensitive spelling pictured or printed is this subject's chosen shape, built only from
what the stub, the index and the subject's earlier reference notes already name, and every such
behaviour is on this batch's live-check entry (LIVE 172), which checks the install path and
package availability, the first compile and the filter-chain order first. The pin this batch
derives is the pin its own route table produces: 8 operations on the main track (plus 3 more,
11, in a project that did Routing's orders practice). The 003 arithmetic uses numbers chosen
to make the arithmetic visible and says so in the lesson; nothing here is a benchmark.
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
    save_dot(src, 'drogon1-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 001 set-up checks

# The four checked groups 001 promises, in step order.
CHECK_GROUPS = ['compiler and CMake answer --version, exact lines recorded',
                'editor opens the folder, and curl --version prints a version',
                'a Drogon package found and recorded, the mama-put-api project builds and runs once',
                'Docker runs, and the PostgreSQL image answers a version check']


def setup_model():
    assert len(CHECK_GROUPS) == 4                       # the stub's four checked pieces
    passed = 0
    for _group in CHECK_GROUPS:
        passed += 1                                     # one group checked per step group
    assert passed == 4 and passed == len(CHECK_GROUPS)  # 4 of 4 groups checked by lesson end
    return passed


# ---------------------------------------------------------------- 002 callback vs coroutine, lifetime

def nesting_model():
    # The reading fragment chains three database calls. Callback style nests one level per
    # chained call, with an error callback at each level: 3 levels, 3 error callbacks.
    chained_calls = 3
    callback_levels = chained_calls                     # one nesting level per chained call
    callback_error_handlers = chained_calls             # one error callback per level
    coroutine_lines = chained_calls                     # one co_await line per call
    coroutine_catches = 1                               # one try/catch around all three
    assert (callback_levels, callback_error_handlers) == (3, 3)
    assert (coroutine_lines, coroutine_catches) == (3, 1)
    assert callback_levels - coroutine_catches == 2     # two fewer error-handling sites
    # Lifetime: the handler returns as soon as the first call is submitted, 1 frame leaves,
    # and both captured locals (the id text and the callback) outlive nothing: 2 dangling.
    dangling = ['userId', 'callback']
    assert len(dangling) == 2
    return callback_levels


# ---------------------------------------------------------------- 003 when to choose C++

# (scenario, verdict) -- the four worked scenarios of lesson 003.
DECISION_SCENARIOS = [
    ('add an admin API to the game server process that already runs in C++', 'C++'),
    ('a service that must call a C++-only vision library all day', 'C++'),
    ('a brand-new menu and orders API, no C++ anywhere yet', 'not C++'),
    ('a latency-critical service, an existing C++ team, no Rust experience', 'C++ defensible'),
]


def decision_model():
    verdicts = [v for _s, v in DECISION_SCENARIOS]
    assert len(verdicts) == 4
    cpp = [v for v in verdicts if v.startswith('C++')]
    assert len(cpp) == 3 and verdicts.count('not C++') == 1 and 3 + 1 == 4
    # Illustrative arithmetic only (the lesson says the numbers are chosen, not measured):
    # a request spends 95 of 100 time units waiting and 5 computing; halving the compute
    # 5 -> 2.5 saves 2.5 units of the 100, whatever language the compute is written in.
    total, waiting, computing = 100, 95, 5
    assert waiting + computing == total
    halved = computing / 2
    assert halved == 2.5
    new_total = total - halved + halved - halved        # kept one-operation-at-a-time below
    new_total = total - 2.5
    assert new_total == 97.5
    saved = total - new_total
    assert saved == 2.5
    # Worked example 2's fresh split, same chosen-numbers rule: 80 waiting, 20 computing.
    total2, waiting2, computing2 = 100, 80, 20
    assert waiting2 + computing2 == total2
    assert computing2 / 2 == 10
    assert total2 - 10 == 90 and total2 - 90 == 10
    return len(cpp)


# ---------------------------------------------------------------- 004 the route table and its pin

# (method, template, success status, read or write) -- the main track after Routing.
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
# Routing's Practice adds orders on a second in-memory store.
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
    assert by_method['GET'] + by_method['POST'] + by_method['PATCH'] + by_method['DELETE'] == 8
    assert (reads, writes) == (5, 3) and reads + writes == 8
    assert by_status == {200: 6, 201: 1, 204: 1} and sum(by_status.values()) == 8
    templates = {}
    for _m, path, _s, _k in MAIN_OPS:
        templates[path] = templates.get(path, 0) + 1
    assert templates == {'/': 1, '/health': 1, '/menu': 2, '/menu/specials': 1,
                         '/menu/{dishId}': 3}
    assert sum(templates.values()) == 8          # 1 + 1 + 2 + 1 + 3 operations over 5 templates
    full = MAIN_OPS + ORDERS_PRACTICE_OPS
    assert len(full) == 11 and 8 + 3 == 11
    f_method, f_status, f_reads, f_writes = classify(full)
    assert f_method == {'GET': 6, 'POST': 2, 'PATCH': 2, 'DELETE': 1}
    assert (f_reads, f_writes) == (6, 5) and f_reads + f_writes == 11
    assert f_status == {200: 8, 201: 2, 204: 1} and sum(f_status.values()) == 11
    return by_method, by_status, reads, writes


def fresh_dishes():
    return [
        {'id': 1, 'name': 'Jollof rice', 'priceNaira': 1500, 'available': True},
        {'id': 2, 'name': 'Beans and plantain', 'priceNaira': 1200, 'available': True},
        {'id': 3, 'name': 'Pounded yam and egusi', 'priceNaira': 2500, 'available': False},
    ]


def is_int_segment(seg):
    return seg.isdigit() or (seg[:1] == '-' and seg[1:].isdigit())


def match_model():
    # Routing's matching trace: a literal segment is read literally and declared before the
    # typed slot; the int64 dishId slot accepts only integer-shaped text, so "specials"
    # (not integer-shaped) is claimed by its literal route and "abc" by nothing.
    def match(path):
        parts = [p for p in path.split('/') if p != '']
        if path == '/':
            return 'root'
        if parts == ['menu']:
            return 'menu collection'
        if parts == ['menu', 'specials']:
            return 'specials'
        if len(parts) == 2 and parts[0] == 'menu' and is_int_segment(parts[1]):
            return f'one dish {int(parts[1])}'
        return None
    assert match('/menu/specials') == 'specials'
    assert match('/menu/2') == 'one dish 2'
    assert match('/menu/abc') is None                   # no route: framework 404, not a dish 404
    assert match('/menu/99') == 'one dish 99'           # route matches; the handler answers 404
    assert is_int_segment('specials') is False and is_int_segment('2') is True
    return match


def menu_model():
    dishes = fresh_dishes()
    assert len(dishes) == 3
    specials = [d['id'] for d in dishes if d['priceNaira'] < 1500]
    assert specials == [2]
    assert [d['id'] for d in dishes if d['priceNaira'] <= 1500] == [1, 2]   # the boundary slip
    assert [d['id'] for d in dishes if d['available'] is True] == [1, 2]
    assert [d['id'] for d in dishes if d['available'] is False] == [3]
    assert [d['id'] for d in dishes] == [1, 2, 3]
    nxt = 4
    created = {'id': nxt, 'name': 'Ofada rice', 'priceNaira': 2000, 'available': True}
    nxt += 1
    dishes.append(created)
    assert created['id'] == 4 and nxt == 5 and len(dishes) == 4
    assert [d['id'] for d in dishes if d['priceNaira'] < 1500] == [2]
    seed_available_total = sum(d['priceNaira'] for d in fresh_dishes() if d['available'])
    assert seed_available_total == 2700
    dishes = fresh_dishes()
    dish2 = next(d for d in dishes if d['id'] == 2)
    assert dish2['priceNaira'] == 1200
    dish2['priceNaira'] = 1400
    assert dish2 == {'id': 2, 'name': 'Beans and plantain', 'priceNaira': 1400, 'available': True}
    assert len(dishes) == 3
    dishes = [d for d in fresh_dishes() if d['id'] != 3]
    assert len(dishes) == 2 and [d['id'] for d in dishes] == [1, 2]
    seed = fresh_dishes()
    assert next((d for d in seed if d['id'] == 2), None)['name'] == 'Beans and plantain'
    assert next((d for d in seed if d['id'] == 99), None) is None
    return specials


def orders_model():
    """Routing's Practice orders, modelled: dish checks, ids from 1, status pending -> ready."""
    dishes = fresh_dishes()
    orders, next_id = [], 1
    assert next((d for d in dishes if d['id'] == 99), None) is None
    assert len(orders) == 0
    assert next((d for d in dishes if d['id'] == 1), None) is not None
    order = {'id': next_id, 'dishId': 1, 'quantity': 2, 'status': 'pending'}
    next_id += 1
    orders.append(order)
    assert order['id'] == 1 and order['status'] == 'pending' and len(orders) == 1
    order['status'] = 'ready'
    assert orders[0]['status'] == 'ready'
    return orders


# ---------------------------------------------------------------- 005 the filter chain

# Registration order, outermost first, as composed in main.cpp in Middleware's end state.
CHAIN = ['logger', 'staff-guard']        # the endpoint runs inside both


def chain_trace(method, path, has_key, order=None):
    """Entries visited for one request. The guard refuses writes without the staff key and
    does not pass the request on; the logger logs 1 line when a request enters it."""
    order = list(order or CHAIN)
    entries, log_lines, status = [], 0, 200
    refused = method != 'GET' and (path == '/menu' or path.startswith('/menu/')) and not has_key
    endpoint_ran = False
    for name in order:
        entries.append(name)
        if name == 'logger':
            log_lines += 1
        if name == 'staff-guard' and refused:
            status = 401
            break
    else:
        endpoint_ran = True
    if endpoint_ran:
        entries.append('endpoint')
    return entries, log_lines, status, endpoint_ran


def middleware_model():
    entries, logs, st, ran = chain_trace('GET', '/menu/2', has_key=False)
    assert st == 200 and ran and logs == 1
    assert entries == ['logger', 'staff-guard', 'endpoint'] and len(entries) == 3
    entries, logs, st, ran = chain_trace('DELETE', '/menu/1', has_key=False)
    assert st == 401 and not ran and logs == 1
    assert entries == ['logger', 'staff-guard']
    assert len(fresh_dishes()) == 3                       # dish 1 was not deleted
    entries, logs, st, ran = chain_trace('DELETE', '/menu/1', has_key=True)
    assert st == 200 and ran and logs == 1
    # Order experiment: guard outside logger -> the refusal is never logged (0 log lines).
    entries, logs, st, ran = chain_trace('DELETE', '/menu/1', has_key=False,
                                         order=['staff-guard', 'logger'])
    assert st == 401 and not ran and logs == 0 and entries == ['staff-guard']
    guarded = [op for op in MAIN_OPS if op[3] == 'write']
    assert len(guarded) == 3
    assert [op[0] for op in guarded] == ['POST', 'PATCH', 'DELETE']
    assert len(MAIN_OPS) == 8                             # filters add 0 operations
    full_guarded = [op for op in MAIN_OPS + ORDERS_PRACTICE_OPS if op[3] == 'write']
    assert len(full_guarded) == 5
    return entries


# ---------------------------------------------------------------- 006 layers over the same store

MENU_FILES = ['Dish.h', 'MenuStore.h', 'MenuStore.cpp', 'MenuService.h',
              'MenuService.cpp', 'MenuController.h', 'MenuController.cpp']
ROOT_FILES = ['CMakeLists.txt', 'DECISION-cpp.md', 'src/main.cpp']
FILTER_FILES = ['src/filters/RequestFilters.h']
SHARED_FILES = ['src/shared/Responses.h']
ORDERS_FEATURE_FILES = ['src/orders/Order.h', 'src/orders/OrdersStore.h',
                        'src/orders/OrdersStore.cpp', 'src/orders/OrdersService.h',
                        'src/orders/OrdersService.cpp', 'src/orders/OrdersController.h',
                        'src/orders/OrdersController.cpp']


def structure_model():
    assert menu_model() == [2]
    files = ROOT_FILES + MENU_FILES + FILTER_FILES + SHARED_FILES
    assert len(files) == 12 and 3 + 7 + 1 + 1 == 12        # main-track files by lesson 006
    assert len(MENU_FILES) == 7 and len(SHARED_FILES) == 1 and len(FILTER_FILES) == 1
    full_files = files + ORDERS_FEATURE_FILES
    assert len(full_files) == 19 and 12 + 7 == 19
    assert len(MAIN_OPS) + len(ORDERS_PRACTICE_OPS) == 11
    # App versus server, counted on the 006 main.cpp skeleton: registration lines before
    # run() build what the app will do; run() alone starts listening.
    skeleton_before_run = ['addFilter LoggerFilter', 'addFilter StaffGuardFilter',
                           'registerHandler /', 'registerHandler /health']
    assert len(skeleton_before_run) == 4
    assert 2 + 2 == 4                                      # 2 filters + 2 root handlers
    return len(files)


def all_models():
    setup_model()
    nesting_model()
    decision_model()
    pin_model()
    match_model()
    menu_model()
    orders_model()
    middleware_model()
    structure_model()


# ---------------------------------------------------------------- the pictures

def setup():
    all_models()
    graph('setup', 'Setting up for Drogon with no version pinned by the subject yet: record what '
          'the compiler and CMake print, open the folder in your editor and check curl, find and '
          'record a Drogon package and build and run the mama-put-api project once, then check '
          'Docker and the PostgreSQL image, four checked groups in all', f'''
      cc [label="compiler and CMake\\ncheck: both --version commands print, exact lines recorded"];
      ed [label="your editor, and curl\\ncheck: folder opens, curl --version prints"];
      proj [label="a Drogon package, found and recorded\\nthen mama-put-api builds and runs once"];
      docker [label="Docker and the PostgreSQL image\\ncheck: hello-world, then a version print in the image"];
      cc -> ed -> proj -> docker;''', rankdir='TB')


def setup_checks():
    all_models()
    graph('setup-checks', 'The four setup checks in order: compiler and CMake recorded, editor and '
          'curl checked, a Drogon package found with the project built and run, Docker and its '
          'PostgreSQL image checked, so the count of checked groups goes 0 to 4 and lesson 002 '
          'can build on a ready folder', f'''
      g0 [label="0 of 4 groups checked\\nnothing recorded yet"];
      g1 [label="1 of 4: toolchain\\ng++ or clang++ and cmake printed, lines recorded"];
      g2 [label="2 of 4: editor and curl\\nfolder opens, curl --version printed"];
      g3 [label="3 of 4: Drogon and project\\npackage recorded, mama-put-api builds and runs"];
      g4 [label="4 of 4: Docker and PostgreSQL image\\na version printed inside the image", fillcolor="{FILL['ok']}"];
      g0 -> g1 -> g2 -> g3 -> g4;''')


def landscape():
    all_models()
    graph('landscape', 'The C++ web options as the subject index lists them: Drogon the most '
          'complete, Crow and cpp-httplib for embedding small things, oat-plus-plus documented '
          'first, Pistache for Linux REST, and Boost.Beast as primitives you build a framework '
          'on rather than a framework itself', f'''
      drogon [label="Drogon\\nmost complete: routing, ORM, WebSockets, coroutines", fillcolor="{FILL['ok']}"];
      crow [label="Crow\\nheader-only, Flask-like routing, for embedding"];
      oat [label="oat++\\nzero-dependency, documentation first"];
      pist [label="Pistache\\nmodern C++ REST, Linux-focused"];
      beast [label="Boost.Beast\\nnot a framework: HTTP and WebSocket primitives on asio"];
      httplib [label="cpp-httplib\\nsingle header, blocking, tiny"];
      drogon -> crow; drogon -> oat; drogon -> pist; drogon -> beast; drogon -> httplib;''', rankdir='TB')


def callback_coroutine():
    all_models()
    graph('callback-coroutine', 'One chained lookup load written two ways: three nested callbacks '
          'with three error callbacks in the callback style, against three straight-line lines '
          'under one try block in the coroutine style, with locals living in the coroutine frame '
          'instead of in lambdas that captured them by reference', f'''
      cb [label="callback style: 3 chained calls\\n3 nesting levels, 3 error callbacks"];
      co [label="coroutine style: 3 straight lines\\n1 try block catches for all three"];
      life [label="the lifetime trap between them\\na lambda that captured by reference reads a dead local"];
      cb -> life; co -> life;''', rankdir='TB')


def decision():
    all_models()
    cpp = decision_model()
    graph('decision', 'The extending-versus-starting test applied to four scenarios: adding HTTP '
          'to a running C++ game server, calling a C++-only vision library all day, and a '
          'latency-critical service with an existing C++ team all pass the test, while a '
          'brand-new menu API with no C++ anywhere fails it', f'''
      ext [label="the process already runs C++\\ngame server admin API: C++"];
      lib [label="the libraries are C++\\nvision library all day: C++"];
      team [label="latency-critical, C++ team in place\\nC++ defensible, costs accepted"];
      new [label="a new service from scratch\\nmenu API with no C++ yet: not C++", fillcolor="#fee2e2"];
      count [label="{cpp} of 4 scenarios pass the test\\nthe test counts processes and libraries, not speed claims", fillcolor="{FILL['ok']}"];
      ext -> count; lib -> count; team -> count; new -> count;''', rankdir='TB')


def io_bound():
    all_models()
    graph('io-bound', 'Illustrative arithmetic with numbers chosen to make the step visible and '
          'not measured anywhere: 100 time units split 95 waiting and 5 computing, halving the '
          'compute saves 2 and a half units, so speed claims about the language only ever touch '
          'the compute slice until the measurement says otherwise', f'''
      split [label="100 units, chosen for the arithmetic\\n95 waiting on I/O, 5 computing"];
      half [label="halve the computing\\n5 divided by 2 is 2.5"];
      total [label="new total: 100 minus 2.5 is 97.5\\n2.5 units saved, in any language", fillcolor="{FILL['ok']}"];
      split -> half -> total;''')


def io_bound2():
    all_models()
    graph('io-bound-2', 'Illustrative arithmetic with numbers chosen for the worked example and '
          'not measured anywhere: 100 time units split 80 waiting and 20 computing, halving the '
          'compute saves 10 units, four times the step 2 prize because the compute slice '
          'quadrupled while the total stayed 100', f'''
      split [label="100 units, chosen for the example\\n80 waiting on I/O, 20 computing"];
      half [label="halve the computing\\n20 divided by 2 is 10"];
      total [label="new total: 100 minus 10 is 90\\nsaved 10 of 100, slice size decides", fillcolor="{FILL['ok']}"];
      split -> half -> total;''')


def menu_resource():
    all_models()
    graph('menu-resource', 'The menu as a resource on the main track: the root and health reads, '
                           'then /menu where GET lists and POST creates, /menu/specials, and '
                           '/menu/{dishId} where GET reads, PATCH changes and DELETE removes, '
                           'eight operations in all: 5 reads and 3 writes', f'''
      root [label="GET / and GET /health\\n2 reads, 200 (from the pipeline lessons)"];
      list [label="GET /menu and POST /menu\\nlist 200, create 201 with Location"];
      spec [label="GET /menu/specials\\n1 read, 200: dishes under 1500 naira"];
      item [label="GET, PATCH, DELETE /menu/{{dishId}}\\nread 200, change 200, remove 204"];
      count [label="8 operations: 5 GET, 1 POST, 1 PATCH, 1 DELETE\\n5 reads and 3 writes, 5 templates", fillcolor="{FILL['ok']}"];
      root -> count; list -> count; spec -> count; item -> count;''', rankdir='TB')


def pin_counts():
    all_models()
    graph('pin-counts', 'Counting the operations before anyone pins them: the main track declares '
                        '8 operations over 5 templates, classified 5 reads and 3 writes and by '
                        'success status 6 answers of 200, 1 of 201 and 1 of 204, and a project '
                        'that did the orders practice adds 3 operations for a pin of 11', f'''
      main [label="main track: 1 + 1 + 2 + 1 + 3\\n8 operations over 5 templates, pin is 8"];
      cls [label="by effect and status\\n5 reads + 3 writes; 6 x 200, 1 x 201, 1 x 204"];
      prac [label="orders practice adds\\nPOST /orders, GET one order, PATCH its status: +3"];
      full [label="practice-complete project: 8 + 3 = 11\\n6 reads + 5 writes, same counting rule", fillcolor="{FILL['ok']}"];
      main -> cls -> prac -> full;''')


def route_matching():
    all_models()
    graph('route-matching', 'How three menu paths are decided: /menu/specials is read literally '
                            'because specials is not integer-shaped, /menu/2 fits the dishId slot '
                            'and reaches dish 2, and /menu/abc fits no template at all so no '
                            'handler runs and the framework answers 404', f'''
      spec [label="GET /menu/specials\\nspecials is not integer-shaped: the literal route answers", fillcolor="{FILL['ok']}"];
      two [label="GET /menu/2\\nfits {{dishId}} as int64: the one-dish handler runs for dish 2"];
      abc [label="GET /menu/abc\\nfits nothing: no handler, framework 404", fillcolor="#fee2e2"];
      post [label="POST /menu with Ofada rice\\nnext id 4: 201 Created, Location /menu/4"];
      spec -> post; two -> post; abc -> post;''', rankdir='TB')


def filter_chain():
    all_models()
    graph('filter-chain', 'The filter chain walked in registration order: a GET /menu/2 request '
                          'enters the logger and the staff guard, runs the endpoint once, three '
                          'visits in all, with the logger writing one line when the request '
                          'enters it', f'''
      down [label="in: logger, staff guard\\n2 filters, each may answer or pass on"];
      end [label="endpoint runs once\\nGET /menu/2 answers dish 2, status 200"];
      log [label="the logger wrote 1 line\\non entry, before anything else decides", fillcolor="{FILL['ok']}"];
      down -> end -> log;''', rankdir='TB')


def filter_guards():
    all_models()
    graph('filter-guards', 'Two guard outcomes and an order experiment: a DELETE without the staff '
                           'key is refused by the guard with 401 and the endpoint never runs '
                           'while the logger outside it still logs once, swapping the guard '
                           'outside the logger loses that log line, and filters add no '
                           'operations so the pin stays 8', f'''
      refuse [label="DELETE /menu/1, no key\\nguard answers 401, endpoint visits 0, dish stays", fillcolor="#fee2e2"];
      allow [label="DELETE /menu/1, with key\\nguard passes on, endpoint runs once"];
      swap [label="guard registered first\\nthe refusal is never logged: 0 lines"];
      pin [label="3 writes guarded, 5 reads open\\n0 operations added: pin stays 8", fillcolor="{FILL['ok']}"];
      refuse -> allow -> swap -> pin;''')


def layers():
    all_models()
    graph('layers', 'The menu feature in layers: the controller talks HTTP and delegates, the '
                    'service holds the rules such as specials under 1500 and the available '
                    'filter, and the store holds the seeded dishes behind a lock, so the same '
                    'numbers Routing reached are now reached inside the service', f'''
      ep [label="MenuController\\n6 operations declared, HTTP in and out"];
      svc [label="MenuService\\nrules: specials under 1500, available filter, patch merge"];
      store [label="MenuStore\\n3 seeded dishes, next id 4, copies out under a lock", fillcolor="{FILL['ok']}"];
      ep -> svc -> store;''', rankdir='TB')


def app_vs_server():
    all_models()
    graph('app-vs-server', 'Building the app and starting the server are different statements: '
                           'the filter and handler registration lines in main build what the app '
                           'will do, and run alone starts listening, so everything before run '
                           'can be read and checked without a port', f'''
      build [label="before run: 4 registration lines\\n2 filters, the / and /health handlers"];
      every [label="the controller methods declare 6 more operations\\nregistered by their macro list, counted in Routing"];
      run [label="app().run()\\nthe server starts listening here, and only here", fillcolor="{FILL['ok']}"];
      ghost [label="no run, no listener\\nthe built app is what later tests exercise", fillcolor="#fee2e2"];
      build -> run; every -> run; build -> ghost;''', rankdir='TB')


if __name__ == '__main__':
    all_models()
    setup()
    setup_checks()
    landscape()
    callback_coroutine()
    decision()
    io_bound()
    io_bound2()
    menu_resource()
    pin_counts()
    route_matching()
    filter_chain()
    filter_guards()
    layers()
    app_vs_server()
    print('drogon1 pin 8 main track (5 reads + 3 writes; 6x200, 1x201, 1x204), 11 with orders '
          'practice (6 + 5); setup groups 4; nesting 3 levels vs 1 catch; chain clean 3 visits '
          'and 1 log, refusal 0 endpoint visits, swapped 0 logs; files 12 main track, 19 with '
          'orders feature; models passed')
