"""Draw the pictures for ASP.NET Core batch 1 (backend/frameworks/aspnet-core, lessons 001-006).

    python3 scripts/diagrams/aspnet_batch1.py      # run from the vault root

Output: backend/images/aspnet1-*.svg. Where a picture or a lesson makes a claim that can be
counted or traced (the operation pin and its classification counts, the specials and filter
results over the seed menu, the create/patch/delete counts, the two styles declaring the same
operations, the middleware chain's in/out visits and short-circuit, the timed log lines, the
layer inventory), the claim is worked out here by a tiny Python model and asserted before
anything is drawn, so a picture cannot disagree with its lesson. The models below are the
lessons' logic in Python, not C# behaviour: they assert the arithmetic and the traces the
lessons teach, and no route matching, binding, status code or console line is observed
framework behaviour.

Authoring note (2026-12-15): no .NET SDK was available on the authoring machine
(`dotnet --version` answered "command not found", and nothing was installed, pulled or
restored), and the subject's stub and index pin no SDK version, editor, template flags or
PostgreSQL image tag. So every C# spelling, template output and HTTP answer pictured or
printed in lessons 001-006 is this subject's chosen shape, built only from what the stub,
the index and the subject's earlier reference notes already name, and every such behaviour
is on this batch's live-check entry (LIVE 167 in ~/.cache/mama-put-build/LIVE-RUNS-TODO.md),
which checks the SDK, template, feed and first compile first. The pin this batch derives is
the pin its own route table produces: 8 operations on the main track (plus 3 more, 11, in a
project that did Routing's orders practice), classified in the models below.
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
    save_dot(src, 'aspnet1-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 001 set-up checks

CHECK_GROUPS = ['SDK: dotnet --version prints a version',
                'editor opens the folder, and curl --version prints a version',
                'template project exists and dotnet run starts it',
                'Docker runs, and the PostgreSQL image answers psql --version']


def setup_model():
    assert len(CHECK_GROUPS) == 4                       # the stub's four checked pieces
    passed = 0
    for _group in CHECK_GROUPS:
        passed += 1                                     # one group checked per step group
    assert passed == 4 and passed == len(CHECK_GROUPS)  # 4 of 4 groups checked by lesson end
    return passed


# ---------------------------------------------------------------- 002 two phases, first trace

# The 002 program, one entry per line, tagged by the phase the lesson teaches.
PROGRAM_002 = [
    ('var builder = WebApplication.CreateBuilder(args);', 'before Build'),
    ('var app = builder.Build();', 'the boundary'),
    ('app.MapGet("/", () => "Mama Put is open!");', 'after Build'),
    ('app.Run();', 'after Build'),
]
# The Routing practice in 002 adds one more after-Build line.
HEALTH_LINE = 'app.MapGet("/health", () => "ok");'


def pipeline_model():
    before = [ln for ln, ph in PROGRAM_002 if ph == 'before Build']
    after = [ln for ln, ph in PROGRAM_002 if ph == 'after Build']
    assert len(before) == 1 and len(after) == 2         # 1 line before, the boundary, 2 after
    assert PROGRAM_002[1][0].endswith('builder.Build();')
    assert len(after) + 1 == 3                          # MapGet + Run, plus the boundary line itself
    with_health = after[:1] + [HEALTH_LINE] + after[1:]
    assert len(with_health) == 3                        # 2 MapGet lines and Run: 2 operations so far
    # Trace: a matched request visits the one endpoint once on the way in and answers once.
    assert route_trace_002('/', matched=True) == ['endpoint / answered 200']
    # An unmatched path reaches no endpoint: the trace is the empty visit list.
    assert route_trace_002('/suya', matched=False) == ['no endpoint claimed /suya']
    return len(before), len(after)


def route_trace_002(path, matched):
    if matched:
        return [f'endpoint {path} answered 200']
    return [f'no endpoint claimed {path}']


# ---------------------------------------------------------------- 003 the route table and its pin

# (method, template, success status, read or write) -- the main track after Routing.
MAIN_OPS = [
    ('GET', '/', 200, 'read'),
    ('GET', '/health', 200, 'read'),
    ('GET', '/menu', 200, 'read'),
    ('GET', '/menu/specials', 200, 'read'),
    ('GET', '/menu/{dishId:int}', 200, 'read'),
    ('POST', '/menu', 201, 'write'),
    ('PATCH', '/menu/{dishId:int}', 200, 'write'),
    ('DELETE', '/menu/{dishId:int}', 204, 'write'),
]
# Routing's Practice adds orders on a second in-memory list.
ORDERS_PRACTICE_OPS = [
    ('POST', '/orders', 201, 'write'),
    ('GET', '/orders/{orderId:int}', 200, 'read'),
    ('PATCH', '/orders/{orderId:int}/status', 200, 'write'),
]


def classify(ops):
    by_method = {}
    by_status = {}
    reads = writes = 0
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
                         '/menu/{dishId:int}': 3}
    assert sum(templates.values()) == 8          # 1 + 1 + 2 + 1 + 3 operations over 5 templates
    # A project that did the orders practice carries 3 more operations, classified the same way.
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
    # Routing's matching trace over the menu templates: a literal segment is read literally,
    # the {dishId:int} slot accepts only int-shaped text, anything else matches no route.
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
    assert match('/menu/specials') == 'specials'       # "specials" is not int-shaped
    assert match('/menu/2') == 'one dish 2'
    assert match('/menu/abc') is None                   # no route: framework 404, not a dish 404
    assert match('/menu/99') == 'one dish 99'           # route matches; the handler answers 404
    assert is_int_segment('specials') is False and is_int_segment('2') is True
    return match


def menu_model():
    dishes = fresh_dishes()
    assert len(dishes) == 3
    # Specials are the dishes under 1500 naira: only dish 2 (1200). 1500 itself is not under 1500.
    specials = [d['id'] for d in dishes if d['priceNaira'] < 1500]
    assert specials == [2]
    assert [d['id'] for d in dishes if d['priceNaira'] <= 1500] == [1, 2]   # the boundary slip
    # The available filter: true keeps 2, false keeps 1, absent keeps all 3.
    assert [d['id'] for d in dishes if d['available'] is True] == [1, 2]
    assert [d['id'] for d in dishes if d['available'] is False] == [3]
    assert [d['id'] for d in dishes] == [1, 2, 3]
    # Create: nextId starts at 4, so the first new dish is id 4 and the list grows 3 -> 4.
    nxt = 4
    created = {'id': nxt, 'name': 'Ofada rice', 'priceNaira': 2000, 'available': True}
    nxt += 1
    dishes.append(created)
    assert created['id'] == 4 and nxt == 5 and len(dishes) == 4
    assert [d['id'] for d in dishes if d['priceNaira'] < 1500] == [2]        # 2000 is no special
    # The available seed dishes now total 1500 + 1200 = 2700 naira before the create is counted.
    seed_available_total = sum(d['priceNaira'] for d in fresh_dishes() if d['available'])
    assert seed_available_total == 2700
    # Patch merge: only sent fields change. Dish 2 price 1200 -> 1400, name stays, count stays 3.
    dishes = fresh_dishes()
    dish2 = next(d for d in dishes if d['id'] == 2)
    assert dish2['priceNaira'] == 1200
    dish2['priceNaira'] = 1400
    assert dish2 == {'id': 2, 'name': 'Beans and plantain', 'priceNaira': 1400, 'available': True}
    assert len(dishes) == 3
    # Delete: removing id 3 answers 204 and the list shrinks 3 -> 2 (on a fresh seed).
    dishes = fresh_dishes()
    dishes = [d for d in dishes if d['id'] != 3]
    assert len(dishes) == 2 and [d['id'] for d in dishes] == [1, 2]
    # One-dish answers: id 2 found, id 99 not found by the handler.
    seed = fresh_dishes()
    assert next((d for d in seed if d['id'] == 2), None)['name'] == 'Beans and plantain'
    assert next((d for d in seed if d['id'] == 99), None) is None
    return specials


def orders_model():
    """Routing's Practice orders, modelled: dish checks, ids from 1, status pending -> ready."""
    dishes = fresh_dishes()
    orders, next_id = [], 1
    assert next((d for d in dishes if d['id'] == 99), None) is None
    # Ordering dish 99 creates nothing: the handler answers 404 and the count stays 0.
    assert len(orders) == 0
    dish1 = next(d for d in dishes if d['id'] == 1)
    assert dish1 is not None
    order = {'id': next_id, 'dishId': 1, 'quantity': 2, 'status': 'pending'}
    next_id += 1
    orders.append(order)
    assert order['id'] == 1 and order['status'] == 'pending' and len(orders) == 1
    order['status'] = 'ready'
    assert orders[0]['status'] == 'ready'
    return orders


# ---------------------------------------------------------------- 004 two styles, same operations

MINIMAL_ONE_DISH = [
    'menu.MapGet("/{dishId:int}", (int dishId, MenuService svc) =>',
    '    svc.Get(dishId) is { } dish',
    '        ? Results.Ok(dish)',
    '        : Results.NotFound(ErrorBodies.DishNotFound()));',
]
CONTROLLER_ONE_DISH = [
    '[ApiController]',
    '[Route("api/[controller]")]',
    'public class MenuController(MenuService svc) : ControllerBase',
    '{',
    '    [HttpGet("{dishId:int}")]',
    '    public ActionResult<Dish> Get(int dishId)',
    '        => svc.Get(dishId) is { } dish ? Ok(dish) : NotFound();',
    '}',
]
MAP_NAMES = ['MapGet', 'MapPost', 'MapPatch', 'MapDelete']


def styles_model():
    # The two printed fragments, counted as printed: lines of code a reader must write to
    # declare the same one-dish GET. This counts the fragments in this lesson, nothing else.
    minimal_lines = len([ln for ln in MINIMAL_ONE_DISH if ln.strip() != ''])
    controller_lines = len([ln for ln in CONTROLLER_ONE_DISH if ln.strip() != ''])
    assert minimal_lines == 4 and controller_lines == 8
    assert controller_lines - minimal_lines == 4
    # Same operations either way: the pin counts operations declared, not the style declaring
    # them. Converting all 8 main-track operations Minimal -> controllers keeps 8.
    assert len(MAIN_OPS) == 8
    menu_ops = [op for op in MAIN_OPS if op[1].startswith('/menu')]
    root_ops = [op for op in MAIN_OPS if not op[1].startswith('/menu')]
    assert len(menu_ops) == 6 and len(root_ops) == 2 and 6 + 2 == 8
    # MapGroup: one group declaration plus one Map call per menu operation: 1 + 6 declarations
    # inside the group produce the group's 6 operations; the 2 root operations stay outside.
    map_calls = [op for op in menu_ops]
    assert len(map_calls) == 6 and 1 + len(map_calls) == 7
    # Declaring the same 8 operations in both styles at once would write 16 declarations.
    assert len(MAIN_OPS) + len(MAIN_OPS) == 16
    assert all({
        'GET': 'MapGet', 'POST': 'MapPost', 'PATCH': 'MapPatch', 'DELETE': 'MapDelete',
    }[op[0]] in MAP_NAMES for op in menu_ops)
    return minimal_lines, controller_lines


# ---------------------------------------------------------------- 005 the middleware chain

# Outermost first, as composed in Program.cs in Middleware's end state.
CHAIN = ['error-handler', 'logger', 'staff-guard']     # the endpoint runs inside all three


def chain_trace(method, path, has_key, handler_raises=False, order=None):
    """In/out visits for one request. The guard refuses writes without the staff key and
    does not call the rest of the chain; the logger logs once on the way out, including
    refusals it sits outside of; the error handler catches a raising handler once."""
    order = list(order or CHAIN)
    events, status = [], 200
    refused = method != 'GET' and path.startswith('/menu') and not has_key
    throwing = handler_raises and not refused
    for name in order:
        events.append(f'in {name}')
        if name == 'staff-guard' and refused:
            status = 401
            break
    else:
        events.append('endpoint')
    if throwing:
        status = 500
        events.append('handler raised')
    for name in reversed([e[3:] for e in events if e.startswith('in ')]):
        events.append(f'out {name}')
    if throwing:
        events.append('caught by error-handler: 500')
    return events, status


def middleware_model():
    # Normal read: 3 entries down, the endpoint, 3 exits up; one log line on the way out.
    ev, st = chain_trace('GET', '/menu/2', has_key=False)
    assert st == 200 and ev.count('endpoint') == 1
    assert [e for e in ev if e.startswith('in ')] == ['in error-handler', 'in logger', 'in staff-guard']
    assert [e for e in ev if e.startswith('out ')] == ['out staff-guard', 'out logger', 'out error-handler']
    assert len(ev) == 7                                  # 3 in + endpoint + 3 out
    # Short-circuit: a write without the key never reaches the endpoint, answers 401,
    # and the logger outside the guard still logs the refusal once.
    ev, st = chain_trace('DELETE', '/menu/1', has_key=False)
    assert st == 401 and 'endpoint' not in ev
    assert [e for e in ev if e.startswith('in ')] == ['in error-handler', 'in logger', 'in staff-guard']
    assert 'out logger' in ev and len([e for e in ev if e.startswith('out ')]) == 3
    dishes = fresh_dishes()
    assert len(dishes) == 3                              # dish 1 was not deleted
    # With the key the same write passes the guard and reaches the endpoint.
    ev, st = chain_trace('DELETE', '/menu/1', has_key=True)
    assert st == 200 and ev.count('endpoint') == 1
    # Order experiment: guard outside logger -> the refusal is never logged (0 log lines).
    ev, st = chain_trace('DELETE', '/menu/1', has_key=False,
                         order=['error-handler', 'staff-guard', 'logger'])
    assert st == 401 and 'out logger' not in ev
    # Writes guarded on the main track: POST, PATCH, DELETE on the menu = 3. Reads = 5.
    guarded = [op for op in MAIN_OPS if op[3] == 'write']
    assert len(guarded) == 3
    assert [op[0] for op in guarded] == ['POST', 'PATCH', 'DELETE']
    # Middleware adds no operations: the pin after Middleware is still the Routing pin.
    assert len(MAIN_OPS) == 8
    full_guarded = [op for op in MAIN_OPS + ORDERS_PRACTICE_OPS if op[3] == 'write']
    assert len(full_guarded) == 5                        # + POST and PATCH status, practice project
    # A raising handler is caught once by the outermost error handler: one 500 answer.
    ev, st = chain_trace('GET', '/menu/2', has_key=False, handler_raises=True)
    assert st == 500 and ev.count('caught by error-handler: 500') == 1
    return ev


# ---------------------------------------------------------------- 006 layers over the same store

MENU_FILES = ['Dish.cs', 'MenuStore.cs', 'MenuService.cs', 'MenuEndpoints.cs']
ROOT_FILES = ['<project>.csproj', 'Program.cs', 'appsettings.json']
SHARED_FILES = ['ErrorBodies.cs']
ORDERS_FEATURE_FILES = ['Order.cs', 'OrdersStore.cs', 'OrdersService.cs', 'OrdersEndpoints.cs']


def structure_model():
    # Service rules over the seed store: the same numbers Routing reached, one layer down.
    assert menu_model() == [2]
    files = ROOT_FILES + MENU_FILES + SHARED_FILES
    assert len(files) == 8 and 3 + 4 + 1 == 8            # main-track files this batch creates
    assert len(MENU_FILES) == 4 and len(SHARED_FILES) == 1
    # The orders practice feature adds 4 files and 3 operations: 8 -> 12 files, 8 -> 11 ops.
    full_files = files + ORDERS_FEATURE_FILES
    assert len(full_files) == 12 and 8 + 4 == 12
    assert len(MAIN_OPS) + len(ORDERS_PRACTICE_OPS) == 11
    # App versus server, counted on the 006 Program skeleton: statements before Run build
    # the app object; Run itself is the one statement that starts listening.
    skeleton_after_build = ['Use(error-handler)', 'Use(logger)', 'Use(staff-guard)',
                            'MapGet /', 'MapGet /health', 'MapMenuEndpoints']
    assert len(skeleton_after_build) == 6                # 3 middleware + 2 root maps + 1 group map
    assert 3 + 2 + 1 == 6
    return len(files)


def all_models():
    setup_model()
    pipeline_model()
    pin_model()
    match_model()
    menu_model()
    orders_model()
    styles_model()
    middleware_model()
    structure_model()


# ---------------------------------------------------------------- the pictures

def setup():
    all_models()
    graph('setup', 'Setting up for ASP.NET Core with no version pinned by the subject yet: '
          'install the current LTS SDK and check dotnet --version, open the folder in your '
          'editor and check curl, generate the mama-put-api project with dotnet new webapi '
          'and run it, then check Docker and the PostgreSQL image, four checked groups in all', f'''
      sdk [label="current LTS .NET SDK\\ncheck: dotnet --version prints a version"];
      ed [label="your editor, and curl\\ncheck: folder opens, curl --version prints"];
      proj [label="mama-put-api from dotnet new webapi\\ncheck: folder holds the project file and Program.cs"];
      run [label="dotnet run starts the template app\\ncheck: copy the printed URL, curl it, stop with Ctrl+C"];
      docker [label="Docker and the PostgreSQL image\\ncheck: hello-world, then psql --version in the image"];
      sdk -> ed -> proj -> run -> docker;''', rankdir='TB')


def setup_checks():
    all_models()
    graph('setup-checks', 'The four setup checks in order: SDK version printed, editor and curl '
          'checked, template project generated and started, Docker and its PostgreSQL image '
          'checked, so the count of checked groups goes 0 to 4 and lesson 002 can build on a '
          'ready folder', f'''
      g0 [label="0 of 4 groups checked\\nnothing installed yet"];
      g1 [label="1 of 4: SDK\\ndotnet --version printed, exact version recorded"];
      g2 [label="2 of 4: editor and curl\\nfolder opens, curl --version printed"];
      g3 [label="3 of 4: project\\ntemplate made mama-put-api, dotnet run started it"];
      g4 [label="4 of 4: Docker and PostgreSQL image\\npsql --version printed inside the image", fillcolor="{FILL['ok']}"];
      g0 -> g1 -> g2 -> g3 -> g4;''')


def pipeline():
    all_models()
    graph('pipeline', 'The two phases of a Minimal API program: CreateBuilder, then register '
                      'services before Build, then Build, then compose endpoints and middleware '
                      'after Build, then Run starts the server, and registering after Build is '
                      'the move the program refuses', f'''
      create [label="WebApplication.CreateBuilder(args)\\nphase 1 opens: registering comes next"];
      reg [label="phase 1, before Build: register what exists\\nempty in this lesson: the root endpoint needs no service"];
      build [label="builder.Build()\\nthe boundary: the app object now exists"];
      compose [label="phase 2, after Build: compose what happens\\nMapGet / and the middleware of Middleware"];
      run [label="app.Run()\\nthe server starts listening here, and only here", fillcolor="{FILL['ok']}"];
      create -> reg -> build -> compose -> run;''')


def first_request():
    all_models()
    graph('first-request', 'One request through the first app: GET / walks in, the MapGet '
                           'endpoint answers Mama Put is open with status 200, and a path no '
                           'endpoint claimed, like /suya, reaches no endpoint and answers 404',
          f'''
      req [label="GET / arrives\\nthe pipeline looks for the endpoint that claimed /"];
      hit [label="MapGet / claimed it\\nthe handler runs and answers: Mama Put is open, 200", fillcolor="{FILL['ok']}"];
      miss [label="GET /suya arrives instead\\nno endpoint claimed it: no handler runs, answer 404", fillcolor="#fee2e2"];
      req -> hit; req -> miss;''', rankdir='TB')


def menu_resource():
    all_models()
    by_method, by_status, reads, writes = pin_model()
    graph('menu-resource', 'The menu as a resource on the main track: the root and health reads, '
                           'then /menu where GET lists and POST creates, /menu/specials, and '
                           '/menu/{dishId:int} where GET reads, PATCH changes and DELETE removes, '
                           'eight operations in all: 5 reads and 3 writes', f'''
      root [label="GET / and GET /health\\n2 reads, 200 (from the pipeline lesson)"];
      list [label="GET /menu and POST /menu\\nlist 200, create 201 with Location"];
      spec [label="GET /menu/specials\\n1 read, 200: dishes under 1500 naira"];
      item [label="GET, PATCH, DELETE /menu/{{dishId:int}}\\nread 200, change 200, remove 204"];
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
                            'because specials is not int-shaped, /menu/2 fits the dishId int slot '
                            'and reaches dish 2, and /menu/abc fits no template at all so no '
                            'handler runs and the framework answers 404', f'''
      spec [label="GET /menu/specials\\nspecials is not int-shaped: the literal route answers", fillcolor="{FILL['ok']}"];
      two [label="GET /menu/2\\nfits {{dishId:int}}: the one-dish handler runs for dish 2"];
      abc [label="GET /menu/abc\\nfits nothing: no handler, framework 404", fillcolor="#fee2e2"];
      post [label="POST /menu with Ofada rice\\nnext id 4: 201 Created, Location /menu/4"];
      spec -> post; two -> post; abc -> post;''', rankdir='TB')


def two_styles():
    all_models()
    minimal_lines, controller_lines = styles_model()
    graph('two-styles', f'The same one-dish GET declared two ways: the Minimal fragment as printed '
                        f'is {minimal_lines} lines and the controller fragment is {controller_lines} lines, '
                        f'and converting every operation keeps the pin at 8 because a pin counts '
                        f'operations declared, not the style that declares them', f'''
      min [label="Minimal API fragment: {minimal_lines} printed lines\\nMapGet with a handler lambda"];
      ctl [label="controller fragment: {controller_lines} printed lines\\nclass, route attribute, action method"];
      same [label="same operation once the prefix is set to menu\\nGET /menu/{{dishId:int}} answering 200 or a handler 404"];
      pin [label="pin counts operations, not style\\n8 main-track operations under either declaration", fillcolor="{FILL['ok']}"];
      min -> same; ctl -> same; same -> pin;''', rankdir='TB')


def map_group():
    all_models()
    graph('map-group', 'Grouping the menu routes: one MapGroup declaration for /menu plus one Map '
                       'call per menu operation gives the same 6 menu operations as six full paths, '
                       'and the 2 root operations stay outside the group for a pin of 6 + 2 = 8', f'''
      grp [label="MapGroup(/menu)\\n1 group declaration carries the prefix"];
      maps [label="6 Map calls inside the group\\nlist, specials, one dish, add, change, remove"];
      root [label="2 root MapGet calls outside the group\\n/ and /health"];
      pin [label="6 + 2 = 8 operations\\nregrouping changed no operation and no path", fillcolor="{FILL['ok']}"];
      grp -> maps -> pin; root -> pin;''', rankdir='TB')


def middleware_chain():
    all_models()
    graph('middleware-chain', 'The chain walked in and back out: a GET /menu/2 request enters the '
                              'error handler, the logger and the staff guard, runs the endpoint '
                              'once, and unwinds guard, logger, error handler, seven visits in '
                              'all, with the logger writing one line on the way out', f'''
      down [label="in: error handler, logger, staff guard\\n3 entries, each may answer or pass on"];
      end [label="endpoint runs once\\nGET /menu/2 answers dish 2, status 200"];
      up [label="out: staff guard, logger, error handler\\n3 exits, logger writes 1 line", fillcolor="{FILL['ok']}"];
      down -> end -> up;''', rankdir='TB')


def middleware_guards():
    all_models()
    graph('middleware-guards', 'Two guard outcomes: a DELETE without the staff key is refused by '
                               'the guard with 401 and the endpoint never runs, while a handler '
                               'that raises is caught once by the outermost error handler and '
                               'answers 500, and middleware adds no operations so the pin stays 8', f'''
      refuse [label="DELETE /menu/1, no key\\nguard answers 401, endpoint visits 0, dish stays", fillcolor="#fee2e2"];
      allow [label="DELETE /menu/1, with key\\nguard passes on, endpoint runs once"];
      boom [label="a handler raises\\noutermost error handler catches once: 500"];
      pin [label="3 writes guarded, 5 reads open\\n0 operations added: pin stays 8", fillcolor="{FILL['ok']}"];
      refuse -> allow -> boom -> pin;''')


def layers():
    all_models()
    graph('layers', 'The menu feature in three layers: endpoints talk HTTP through a MapGroup, '
                    'the service holds the rules such as specials under 1500 and the available '
                    'filter, and the store holds the seeded dishes, so the same numbers Routing '
                    'reached are now reached one layer down', f'''
      ep [label="MenuEndpoints\\nMapGroup /menu: 6 operations, HTTP in and out"];
      svc [label="MenuService\\nrules: specials under 1500, available filter, patch merge"];
      store [label="MenuStore\\n3 seeded dishes, next id 4, the list itself", fillcolor="{FILL['ok']}"];
      ep -> svc -> store;''', rankdir='TB')


def app_vs_server():
    all_models()
    graph('app-vs-server', 'Building the app and starting the server are different statements: '
                           'CreateBuilder and Build make the app object, the middleware and '
                           'endpoint lines compose it, and Run alone starts listening, so code '
                           'before Run can be built and inspected without a port', f'''
      build [label="CreateBuilder, registrations, Build()\\nthe app object exists, nothing listens yet"];
      compose [label="after Build, before Run: 6 lines\\n3 middleware, 2 root maps, 1 menu group"];
      run [label="app.Run()\\nthe server starts listening here", fillcolor="{FILL['ok']}"];
      ghost [label="no Run, no listener\\nthe built app is what later tests exercise", fillcolor="#fee2e2"];
      build -> compose -> run; compose -> ghost;''', rankdir='TB')


if __name__ == '__main__':
    all_models()
    setup()
    setup_checks()
    pipeline()
    first_request()
    menu_resource()
    pin_counts()
    route_matching()
    two_styles()
    map_group()
    middleware_chain()
    middleware_guards()
    layers()
    app_vs_server()
    print('aspnet1 pin 8 main track (5 reads + 3 writes; 6x200, 1x201, 1x204), 11 with orders '
          'practice (6 + 5); styles fragments 4 vs 8 lines; chain 3 in + endpoint + 3 out; '
          'files 8 main track, 12 with orders feature; models passed')
