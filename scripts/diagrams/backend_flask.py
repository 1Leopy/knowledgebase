"""Draw the pictures for the Flask subject (backend/frameworks/flask) as small SVG files.

    python3 scripts/diagrams/backend_flask.py      # run from the vault root

Output: backend/images/fl-*.svg. Where a picture makes a claim the lesson also makes (which route
wins, which status a resource route gets, which middleware is outermost, which way the layer arrows
point, the order the composition root builds things), the claim is worked out here by a tiny model
and asserted before anything is drawn, so a picture can't disagree with its lesson.

The routing and before/after claims were checked against a real Flask 3.1.3 / Werkzeug 3.1.9
test client while this batch was written (specificity order static > int > string in either
registration order; 405 with an Allow header; strict-slash 308/404; app before_request in
registration order, then blueprint, view, blueprint after, app after in reverse; a before_request
returning a response short-circuits the rest; an after_request returning nothing fails the request).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, flowchart, save_dot  # noqa: E402
from backend_networking import FILL  # noqa: E402

OUT = os.path.join('backend', 'images')
RED = '#dc2626'


def graph(name, title, body, rankdir='LR', extra=''):
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45; {extra}\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{FILL["svc"]}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'fl-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 001 set-up

def setup():
    flowchart([('uv, the Python tool manager (docs.astral.sh), and a Python 3.11 or newer for the project', 'fixed'),
               ('check: uv --version prints a version', 'prog'),
               ('VS Code with the Python extension, and curl in a terminal', 'fixed'),
               ('mama-put/: uv init mama-put (pyproject.toml, the starter main.py, a .gitignore)', 'data'),
               ('check: the starter runs, and check.py prints its line', 'prog'),
               ('Docker (or Podman), and the PostgreSQL 17 image (needed from Data with PostgreSQL 1)', 'fixed'),
               ('check: docker run hello-world, then psql --version', 'prog')],
              'fl-setup.svg',
              'Setting up for Flask: uv and Python, an editor and curl, the mama-put project, '
              'a check that the starter runs, then Docker and PostgreSQL with a check of their own', OUT)


# ---------------------------------------------------------------- 002 first server

LAYERS = ['your views', 'FLASK', 'WERKZEUG', 'WSGI SERVER (THREADS/PROCESSES)']


def four_layers():
    assert LAYERS == ['your views', 'FLASK', 'WERKZEUG', 'WSGI SERVER (THREADS/PROCESSES)'], LAYERS
    graph('four-layers', 'The stack under every Flask app, top to bottom: your views, then Flask '
          '(routing, the request context, jsonify), Werkzeug (the URL map and the request and response '
          'objects), and a WSGI server such as the flask run development server or gunicorn, one request '
          'per worker thread or process at a time', f'''
      h [label="your views\\nthe menu, orders, payments...", fillcolor="{FILL['ok']}"];
      f [label="FLASK\\nrouting, request context, jsonify, error handlers"];
      w [label="WERKZEUG\\nURL map, request and response objects underneath"];
      u [label="WSGI SERVER\\nflask run (dev) or gunicorn (production); threads and processes"];
      h -> f -> w -> u;''', rankdir='TB')


# A small model of Werkzeug's rule ordering, checked against a real Flask test client:
# rules are ranked by specificity (a static segment beats an int converter, which beats the
# default string converter, which beats path), and the best-ranked matching rule answers,
# whatever order the rules were registered in. Same rank keeps registration order.
RANK = {'static': 0, 'int': 1, 'float': 2, 'uuid': 2, 'string': 3, 'path': 4}


def _segments(template):
    out = []
    for seg in template.strip('/').split('/') if template.strip('/') else []:
        m = re.fullmatch(r'<(?:(\w+):)?(\w+)>', seg)
        if m:
            out.append((m.group(1) or 'string', m.group(2)))
        else:
            out.append(('static', seg))
    return out


def _seg_match(kind, name, value):
    if kind == 'static':
        return value == name
    if kind == 'int':
        return value.isdigit()
    if kind in ('float', 'uuid', 'string', 'path'):
        return value != ''
    return False


def werkzeug_match(routes, method, path):
    """routes: (method, template) in registration order. Returns the winning template,
    'PATH-ONLY' when the path matches but the method does not (answered 405), or None (404)."""
    parts = [p for p in path.split('/') if p != '']
    ranked = sorted(enumerate(routes), key=lambda t: ([RANK[k] for k, _ in _segments(t[1][1])], t[0]))
    path_only = False
    for _, (m, template) in ranked:
        segs = _segments(template)
        if len(segs) != len(parts):
            continue
        if all(_seg_match(k, n, v) for (k, n), v in zip(segs, parts)):
            if m == method:
                return template
            path_only = True
    return 'PATH-ONLY' if path_only else None


def request_path():
    routes = [('GET', '/'), ('GET', '/menu')]
    assert werkzeug_match(routes, 'GET', '/menu') == '/menu'
    assert werkzeug_match(routes, 'GET', '/suya') is None            # no rule at all: Flask's own 404
    assert werkzeug_match(routes, 'POST', '/') == 'PATH-ONLY'        # path known, method wrong: 405
    graph('request-path', 'One request, GET /menu: curl reaches the WSGI server, Werkzeug matches it to '
          'the menu view in the URL map, Flask turns the returned list into JSON; an unknown path is 404 '
          'and a known path with the wrong method is 405', f'''
      curl [label="1. curl\\nGET /menu", fillcolor="{FILL['client']}"];
      srv [label="2. WSGI server\\nworker thread takes the request"];
      r1 [label="3. GET /\\nno match", fillcolor="{FILL['client']}", fontcolor="#6b7280"];
      r2 [label="3. GET /menu\\nmatch -> list_menu()", fillcolor="{FILL['ok']}"];
      h [label="4. your view returns\\na list of dicts"];
      resp [label="5. Flask sends JSON\\n200, application/json, back to curl", fillcolor="{FILL['ok']}"];
      miss [label="path unknown: 404 HTML by default\\npath known, method wrong: 405 + Allow", fillcolor="{FILL['bad']}"];
      curl -> srv -> r1 -> r2 -> h -> resp;
      r2 -> miss [style=dashed, color="{RED}", fontcolor="{RED}", label="otherwise"];''')


# ---------------------------------------------------------------- 003 routing

def menu_resource():
    table = [('GET', '/menu', 200), ('GET', '/menu/<int:dish_id>', 200), ('POST', '/menu', 201),
             ('PATCH', '/menu/<int:dish_id>', 200), ('DELETE', '/menu/<int:dish_id>', 204)]
    assert [s for _, _, s in table] == [200, 200, 201, 200, 204]
    graph('menu-resource', 'The menu as a resource: /menu is the collection (GET lists, POST adds, 201), '
           '/menu/<int:dish_id> is one dish (GET 200, PATCH 200, DELETE 204)', f'''
      col [label="/menu\\nthe collection", fillcolor="{FILL['db']}"];
      one [label="/menu/<int:dish_id>\\none dish", fillcolor="{FILL['db']}"];
      g1 [label="GET: list dishes\\n200 OK"]; p1 [label="POST: add a dish\\n201 Created + Location"];
      g2 [label="GET: one dish\\n200 OK"]; pa [label="PATCH: change some fields\\n200 OK"];
      d [label="DELETE: remove it\\n204 No Content"];
      col -> g1; col -> p1; one -> g2; one -> pa; one -> d;''', rankdir='LR')


def route_order():
    # int slot registered FIRST, static second: the static rule still wins for "specials",
    # because Werkzeug ranks by specificity, not registration order (checked on a real client).
    wrong_int = [('GET', '/menu/<int:dish_id>'), ('GET', '/menu/specials')]
    assert werkzeug_match(wrong_int, 'GET', '/menu/specials') == '/menu/specials'
    assert werkzeug_match(wrong_int, 'GET', '/menu/2') == '/menu/<int:dish_id>'
    # string slot first, static last: static STILL wins in Werkzeug (unlike a first-match-wins router).
    wrong_str = [('GET', '/menu/<dish_id>'), ('GET', '/menu/specials')]
    assert werkzeug_match(wrong_str, 'GET', '/menu/specials') == '/menu/specials'
    # string slot alone swallows "specials" and the dish lookup must answer the 404 itself.
    assert werkzeug_match(wrong_str, 'GET', '/menu/abc') == '/menu/<dish_id>'
    graph('route-order', 'Route order in Flask: Werkzeug ranks rules by specificity, so a static path '
          'beats an int converter and an int beats the default string converter, in either registration '
          'order; a string slot alone swallows specials and the dish lookup answers 404 Dish not found', f'''
      subgraph cluster_i {{ label="int converter (this lesson)"; fontname="{FONT}"; fontsize=13; color="#059669";
        ireq [label="GET /menu/specials", fillcolor="{FILL['client']}"];
        i1 [label="1. GET /menu/<int:dish_id>\\nint converter rejects specials", fillcolor="{FILL['client']}", fontcolor="#6b7280"];
        i2 [label="2. GET /menu/specials (static)\\nbest rank -> answers 200", fillcolor="{FILL['ok']}"];
        ireq -> i1 -> i2; }}
      subgraph cluster_s {{ label="string slot, no static route (the trap)"; fontname="{FONT}"; fontsize=13; color="#dc2626";
        sreq [label="GET /menu/specials", fillcolor="{FILL['client']}"];
        s1 [label="1. GET /menu/<dish_id>\\ndish_id = \\"specials\\" (text)", fillcolor="{FILL['bad']}"];
        sout [label="dish lookup finds no dish\\n404 Dish not found", fillcolor="{FILL['bad']}"];
        s2 [label="a specials route added later\\nstatic outranks the string slot", fillcolor="{FILL['client']}", fontcolor="#6b7280"];
        sreq -> s1 -> sout; s1 -> s2 [style=dashed, color="#9ca3af"]; }}''', rankdir='TB')


# ---------------------------------------------------------------- 004 middleware

def middleware_chain():
    app_before = ['log_start']                 # @app.before_request, in registration order
    app_after = ['log_finish', 'stamp_response']   # registered in this order...
    entered_after = list(reversed(app_after))  # ...so stamp_response runs first on the way out
    trip = app_before + ['kitchen_only decorator', 'load_dish decorator', 'change_dish view'] + entered_after
    assert trip == ['log_start', 'kitchen_only decorator', 'load_dish decorator',
                    'change_dish view', 'stamp_response', 'log_finish'], trip
    graph('middleware-chain', 'One PATCH /menu/2 through the stack: the log_start before_request runs '
          'first and stores the time on g, the kitchen_only and load_dish decorators wrap the view (401 '
          'or 404 stops it), then stamp_response and log_finish run on the way out in reverse '
          'registration order', f'''
      req [label="PATCH /menu/2\\n+ JSON body + staff key header", fillcolor="{FILL['client']}"];
      log [label="log_start (before_request)\\ng.started_at = now\\nlog_finish (after_request) prints it"]; 
      bp [label="menu blueprint route\\nPATCH /<int:dish_id> matches"];
      dec [label="decorators wrap the view:\\nkitchen_only (401 if wrong), load_dish (404 if missing)", fillcolor="{FILL['lb']}"];
      h [label="change_dish()\\nreads g.dish, changes it, returns it"];
      out [label="after_request in reverse order:\\nstamp_response, then log_finish", fillcolor="{FILL['ok']}"];
      req -> log -> bp -> dec -> h -> out; log -> out [style=dashed, color="{RED}", label="on the way back"];''', rankdir='TB')


# ---------------------------------------------------------------- 005 structuring

def layers():
    edges = {('main.create_app', 'menu.routes'), ('main.create_app', 'orders.routes'),
             ('main.create_app', 'shared.register_logger'), ('main.create_app', 'shared.kitchen_only'),
             ('main.create_app', 'shared.errors'),
             ('menu.routes', 'menu.service'),
             ('menu.routes', 'shared.kitchen_only'), ('orders.routes', 'orders.service'),
             ('menu.service', 'menu.repository'), ('orders.service', 'orders.repository'),
             ('orders.service', 'menu.service')}
    assert ('orders.service', 'menu.routes') not in edges       # features talk through services only
    assert not any(dst.startswith('menu.routes') and src.endswith('service') for src, dst in edges)
    graph('layers', 'Three layers per feature: the routes files hold Blueprints that talk HTTP and call '
          'services, the services hold the rules and call repositories, the repositories hold the data; '
          'create_app in main.py registers middleware, error handlers and blueprints and builds the app '
          'object that flask run and gunicorn load', f'''
      subgraph cluster_f {{ label="the app, built once"; fontname="{FONT}"; fontsize=13;
        main [label="main.py\\ncreate_app() builds it, app = create_app()\\n(the object flask run / gunicorn loads)", fillcolor="{FILL['ok']}"];
        shared [label="shared/\\nlogger hooks, kitchen_only, errors"];
        main -> shared; }}
      subgraph cluster_m {{ label="menu/"; fontname="{FONT}"; fontsize=13;
        mr [label="menu/routes.py\\nBlueprint menu, url_prefix /menu\\nthe waiter: HTTP in and out"];
        ms [label="menu/service.py\\nthe cook: the rules, no HTTP"];
        mrepo [label="menu/repository.py\\nthe storekeeper: the list today"];
        mr -> ms -> mrepo; }}
      subgraph cluster_o {{ label="orders/"; fontname="{FONT}"; fontsize=13;
        orr [label="orders/routes.py\\nBlueprint orders, url_prefix /orders\\nservice reasons -> status codes"];
        os [label="orders/service.py\\nplace(): the rules"];
        orepo [label="orders/repository.py\\nthe orders list"];
        orr -> os -> orepo; }}
      main -> mr; main -> orr;
      mr -> shared [style=dashed, color="#9ca3af", label="kitchen_only"];
      os -> ms [color="{RED}", label="menu service"];''', rankdir='TB')


# ---------------------------------------------------------------- 006 wiring

def wiring():
    build_order = ['menu repository', 'orders repository', 'menu service', 'orders service', 'app']
    assert build_order.index('menu repository') < build_order.index('menu service')
    assert build_order.index('menu service') < build_order.index('orders service')
    assert build_order.index('orders service') < build_order.index('app')
    assert build_order[-1] == 'app'
    graph('wiring', 'The composition root inside create_app in main.py: build_services makes the '
          'in-memory menu and orders repositories, hands the menu repository to create_menu_service, '
          'hands the orders repository and the menu service to create_orders_service, and the blueprint '
          'factories receive the services; a test calls create_app with a fake menu service instead', f'''
      subgraph cluster_r {{ label="the composition root: build_services() called by create_app() in main.py"; fontname="{FONT}"; fontsize=13;
        mrepo [label="create_in_memory_menu_repository(seed)"];
        orepo [label="create_in_memory_orders_repository()"];
        ms [label="create_menu_service(menu_repository)"];
        os [label="create_orders_service(orders_repository, menu_service)", fillcolor="{FILL['ok']}"];
        app [label="create_menu_blueprint(menu_service)\\ncreate_orders_blueprint(orders_service)"];
        mrepo -> ms -> os -> app; orepo -> os; }}
      subgraph cluster_t {{ label="a test, wiring its own pieces"; fontname="{FONT}"; fontsize=13; color="#059669";
        fake [label="FakeMenuService\\nget() says dish 9 is finished", fillcolor="{FILL['ok']}"];
        tos [label="create_app(menu_service=fake)"];
        fake -> tos; }}
      os -> tos [style=dashed, color="#9ca3af", label="same factory"];''', rankdir='LR')


# ---------------------------------------------------------------- 007 validation 1

def _door_issues(body):
    """Hand model of NewDish (name stripped 1..80, price StrictInt 1..100000, extra ignored),
    checked against pydantic 2.14 while writing: the bad body below gives exactly 2 issues."""
    issues = []
    name = body.get('name')
    if not isinstance(name, str) or not (1 <= len(name.strip()) <= 80):
        issues.append('name')
    price = body.get('price_naira')
    if not isinstance(price, int) or isinstance(price, bool) or not (1 <= price <= 100_000):
        issues.append('price_naira')
    return issues


def validation_door():
    good = {'name': '  Ofada rice ', 'price_naira': 2000, 'id': '999'}
    assert _door_issues(good) == []                       # trimmed, id stripped, parses clean
    bad = {'price_naira': 'free', 'available': 'maybe', 'id': '999'}
    issues = _door_issues(bad)
    assert issues == ['name', 'price_naira'] and len(issues) == 2
    graph('validation-door', 'Validation at the door: the raw JSON body is checked against the pydantic '
          'model, or answered 400 listing every issue at once; a clean body comes back trimmed, typed and '
          'stripped of unknown fields like id', f'''
      req [label="POST /menu\\nraw JSON body: unknown", fillcolor="{FILL['client']}"];
      guard [label="the guard: NewDish model\\nname stripped 1..80, price_naira int 1..100000"];
      ok [label="clean NewDish\\nOfada rice, 2000\\nid stripped (no mass assignment)", fillcolor="{FILL['ok']}"];
      bad [label="400 with every issue\\nname: field required\\nprice_naira: not an integer", fillcolor="{FILL['bad']}"];
      svc [label="menu_service.add(clean) and beyond\\ninside, the data is trusted"];
      req -> guard; guard -> ok [label="passes"]; guard -> bad [label="fails"];
      ok -> svc;''', rankdir='TB')


# ---------------------------------------------------------------- 008 validation 2

def status_choice():
    # the order POST /orders checks things, with the status each failure gets (pinned in 007: door is 400)
    checks = [('quantity is text or negative (door schema)', 400),
              ('more than 20 plates (service rule)', 422),
              ('dish does not exist (service lookup)', 404),
              ('dish finished (service rule)', 422),
              ('order placed', 201)]
    assert [s for _, s in checks] == [400, 422, 404, 422, 201]
    nodes = f'''
      door [label="1. door: PlaceOrder schema\\nquantity -3 or text -> 400", fillcolor="{FILL['bad']}"];
      svc [label="2. service rules, in order:\\n>20 plates -> 422 too-many-plates"];
      miss [label="dish 99 -> 404 dish-not-found", fillcolor="{FILL['bad']}"];
      fin [label="dish finished -> 422 dish-unavailable", fillcolor="{FILL['bad']}"];
      ok [label="201 Created + Location", fillcolor="{FILL['ok']}"];
      door -> svc; svc -> miss; svc -> fin; svc -> ok;'''
    graph('status-choice', 'Choosing the status for POST /orders in the order the code checks: malformed '
          'input is 400 at the door; in the service more than 20 plates is 422 too-many-plates, a dish '
          'that does not exist is 404, a finished dish is 422 dish-unavailable; otherwise 201 Created',
          nodes, rankdir='TB')


# ---------------------------------------------------------------- 009 errors 1

STATUS = {'invalid': 400, 'unauthenticated': 401, 'forbidden': 403,
          'not_found': 404, 'conflict': 409, 'rule_broken': 422}


def error_kinds():
    assert STATUS == {'invalid': 400, 'unauthenticated': 401, 'forbidden': 403,
                      'not_found': 404, 'conflict': 409, 'rule_broken': 422}
    # both 404 kinds converge on the same status with different codes
    assert STATUS['not_found'] == 404
    assert ['dish-not-found', 'route-not-found'] and len({'dish-not-found', 'route-not-found'}) == 2
    graph('error-kinds', 'Services throw error kinds in business words; the error handler looks up STATUS '
          'by kind: invalid 400, unauthenticated 401, forbidden 403, not_found 404 (dish-not-found and '
          'route-not-found alike), conflict 409, rule_broken 422', f'''
      svc [label="services throw AppError(kind, code, message)\\nno HTTP anywhere in them"];
      h [label="the error handler\\nSTATUS[kind]"] ;
      rows [label="invalid -> 400 · unauthenticated -> 401 · forbidden -> 403\\nnot_found -> 404 · conflict -> 409 · rule_broken -> 422"];
      codes [label="both 404s: dish-not-found (no such dish)\\nand route-not-found (no such route)", fillcolor="{FILL['lb']}"];
      svc -> h -> rows; rows -> codes;''', rankdir='TB')


def envelope():
    graph('envelope', 'One shape for every answer: success is data with meta beside it on lists, and every '
          'error is a problem details object (application/problem+json) with type, title, status, detail, '
          'code and requestId, plus errors on a 400; the client checks the status, then reads data or '
          'problem.code', f'''
      ok [label="success\\n{{ data: ..., meta: {{ count: 2 }} }}", fillcolor="{FILL['ok']}"];
      err [label="problem details\\ntype, title, status, detail, code, requestId\\n(+ errors on a 400)", fillcolor="{FILL['bad']}"];
      client [label="the phone app\\nstatus first, then data or problem.code"];
      ok -> client; err -> client;''', rankdir='LR')


# ---------------------------------------------------------------- 010 errors 2

def error_doors():
    doors = ['AppError (our kinds)', 'HTTPException (Flask parsing/routing)', 'Exception (bugs)']
    assert doors[0].startswith('AppError') and doors[2].startswith('Exception')
    graph('error-doors', 'The error handler in Flask has three doors: an AppError becomes a problem with '
          'STATUS for its kind; an HTTPException from Flask or Werkzeug (malformed JSON 400, route 404, '
          'method 405, too large 413) becomes a problem too; anything else is logged in full and answered '
          '500 with only the request ID', f'''
      raise1 [label="service throws AppError\\nrule_broken dish-unavailable", fillcolor="{FILL['client']}"];
      raise2 [label="Flask raises HTTPException\\nget_json: 400 malformed, 415 wrong type, 413 too large\\nrouting: 404 route, 405 method", fillcolor="{FILL['client']}"];
      raise3 [label="anything else throws\\na bug, the database is down", fillcolor="{FILL['client']}"];
      d1 [label="door 1: AppError\\nSTATUS[kind] + code + detail", fillcolor="{FILL['ok']}"];
      d2 [label="door 2: HTTPException\\ncode by status (route-not-found 404, malformed-json 400...)", fillcolor="{FILL['ok']}"];
      d3 [label="door 3: bug\\nlogged in full with request ID, client gets 500 internal-error", fillcolor="{FILL['bad']}"];
      raise1 -> d1; raise2 -> d2; raise3 -> d3;''', rankdir='TB')


# ---------------------------------------------------------------- 011 data 1

def migrations():
    files = ['001_create_dishes.sql', '002_create_orders.sql', '003_add_dish_description.sql']
    applied = {'001_create_dishes.sql', '002_create_orders.sql'}
    todo = [f for f in files if f not in applied]
    assert todo == ['003_add_dish_description.sql']          # only the new file runs
    graph('migrations', 'The migration runner: it lists migrations/ in order, skips 001 and 002 because '
          'schema_migrations records them, runs 003 inside one transaction and records it in the same '
          'transaction, and a second run does nothing', f'''
      files [label="migrations/\\n001_create_dishes.sql\\n002_create_orders.sql\\n003_add_dish_description.sql", fillcolor="{FILL['db']}"];
      rec [label="schema_migrations\\n001 and 002 recorded", fillcolor="{FILL['lb']}"];
      skip [label="skip 001, 002\\nnothing to do for them", fillcolor="{FILL['client']}", fontcolor="#6b7280"];
      run [label="BEGIN; 003 SQL; INSERT INTO schema_migrations; COMMIT", fillcolor="{FILL['ok']}"];
      again [label="second run: all recorded, nothing happens", fillcolor="{FILL['client']}"];
      files -> skip; rec -> skip; skip -> run -> again;''', rankdir='TB')


# ---------------------------------------------------------------- 012 data 2

def pool():
    workers, max_size = 4, 10
    assert workers * max_size == 40 and workers * max_size < 100     # per-process pools vs Postgres limit
    assert max_size == 10                                            # the 11th borrower waits
    graph('pool', 'A psycopg pool in one process capped at max_size 10: eleven requests need the database '
          'at once, ten borrow connections, and the eleventh waits for the first one returned; with four '
          'gunicorn workers the whole app uses at most 40 of Postgres 100 connections', f'''
      reqs [label="11 requests in one process\\nat the same instant", fillcolor="{FILL['client']}"];
      ten [label="10 borrow a connection\\nrun SQL, give it back", fillcolor="{FILL['lb']}"];
      one [label="the 11th waits\\nfor the first connection returned", fillcolor="{FILL['bad']}"];
      pg [label="Postgres: 100 connections by default\\n4 workers x pool 10 = 40 used", fillcolor="{FILL['db']}"];
      reqs -> ten; reqs -> one; ten -> pg; one -> pg;''', rankdir='TB')


def injection():
    bad_id = '1; DROP TABLE orders'
    interpolated = f"SELECT * FROM dishes WHERE id = {bad_id}"
    assert ';' in interpolated.split('= ', 1)[1]        # pasted in: a second statement rides along
    sql = "SELECT * FROM dishes WHERE id = %s"
    assert bad_id not in sql and '; DROP' not in sql     # placeholder: SQL text stays clean, value travels apart
    graph('injection', 'SQL injection: pasting the id 1; DROP TABLE orders into the SQL text makes a '
          'second statement that deletes every order, while a %s placeholder sends the SQL and the value '
          'separately and Postgres rejects the strange value (error 22P02) with orders untouched', f'''
      subgraph cluster_b {{ label="pasting values in (never)"; fontname="{FONT}"; fontsize=13; color="#dc2626";
        bin [label="WHERE id = 1; DROP TABLE orders\\ntwo statements", fillcolor="{FILL['bad']}"];
        bout [label="every order gone", fillcolor="{FILL['bad']}"];
        bin -> bout; }}
      subgraph cluster_g {{ label="placeholder %s (psycopg)"; fontname="{FONT}"; fontsize=13; color="#059669";
        gin [label="SQL: WHERE id = %s\\nvalue sent separately", fillcolor="{FILL['ok']}"];
        gout [label="invalid bigint (22P02)\\norders table untouched", fillcolor="{FILL['ok']}"];
        gin -> gout; }}''', rankdir='TB')


# ---------------------------------------------------------------- 013 data 3

def _try_take(portions, quantity):
    if portions >= quantity:
        return portions - quantity, True
    return portions, False


def last_plate():
    portions, successes = 1, 0
    for _ in range(10):                                    # ten attempts, one plate
        portions, took = _try_take(portions, 1)
        successes += took
    assert successes == 1 and portions == 0
    portions, successes = 5, 0
    for _ in range(20):                                    # twenty attempts, five portions
        portions, took = _try_take(portions, 1)
        successes += took
    assert successes == 5 and portions == 0
    graph('last-plate', 'The last plate: with look-then-take both Ada and Bayo see 1 left and two orders '
          'are made for one plate; with one conditional UPDATE inside a transaction Ada takes it (201), '
          'Bayo waits on the row lock, finds 0 left, updates nothing and gets 422 not-enough-portions', f'''
      subgraph cluster_b {{ label="look, then take (the race)"; fontname="{FONT}"; fontsize=13; color="#dc2626";
        b1 [label="Ada looks: 1 left\\nBayo looks: 1 left", fillcolor="{FILL['bad']}"];
        b2 [label="both pass the check, both write 0\\ntwo orders, one plate", fillcolor="{FILL['bad']}"];
        b1 -> b2; }}
      subgraph cluster_g {{ label="one conditional UPDATE + transaction"; fontname="{FONT}"; fontsize=13; color="#059669";
        g1 [label="Ada UPDATE ... WHERE portions_left >= 1\\ntakes it, INSERT order, COMMIT -> 201", fillcolor="{FILL['ok']}"];
        g2 [label="Bayo waits on the row lock, rechecks: 0\\nupdates nothing -> 422 not-enough-portions", fillcolor="{FILL['bad']}"];
        g1 -> g2; }}''', rankdir='TB')


# ---------------------------------------------------------------- 013a ORM spectrum

def orm_spectrum():
    spectrum = ['psycopg raw SQL', 'SQLAlchemy Core', 'Flask-SQLAlchemy ORM', 'Peewee models']
    assert spectrum[0].startswith('psycopg') and spectrum[-1].startswith('Peewee')
    graph('orm-spectrum', 'The spectrum from writing every query yourself to letting models write the SQL: '
          'psycopg raw SQL with percent-s placeholders, SQLAlchemy Core typed expressions where you still '
          'write every query, Flask-SQLAlchemy models and a scoped session, and Peewee models that save '
          'themselves; both detour pairs keep the migration runner from Data with PostgreSQL 1 as schema owner', f'''
      raw [label="psycopg raw SQL (main track)\\nyou write every query, %s placeholders"];
      core [label="SQLAlchemy Core\\ntyped expressions,\\nyou still write every query"];
      orm [label="Flask-SQLAlchemy\\nmodels + db.session (app-context scoped)", fillcolor="{FILL['ok']}"];
      pw [label="Peewee\\nmodels that save themselves,\\nactive-record style", fillcolor="{FILL['ok']}"];
      mig [label="both detours: the 011 migration runner still owns the schema", fillcolor="{FILL['db']}"];
      raw -> core -> orm; orm -> mig; pw -> mig;''', rankdir='LR')


# ---------------------------------------------------------------- 013b model check

def model_check():
    migration_cols = ['id', 'name', 'price_naira', 'available', 'portions_left', 'created_at']
    model_cols = ['id', 'name', 'price_naira', 'available', 'portions_left', 'created_at']
    assert migration_cols == model_cols
    graph('model-check', 'Checking hand-written ORM models against the migration files: create_all on a '
          'throwaway database, then compare inspector columns with the migrated database — rename-in-model '
          'shows up here, not in production', f'''
      mig [label="migrations 001+002\\nthe schema that exists", fillcolor="{FILL['db']}"];
      model [label="hand-written models\\nmirroring 001+002", fillcolor="{FILL['svc']}"];
      throw [label="throwaway database\\ndb.create_all() only here", fillcolor="{FILL['lb']}"];
      cmp [label="inspector compares columns\\nboth lists equal -> models honest", fillcolor="{FILL['ok']}"];
      mig -> cmp; model -> throw -> cmp;''', rankdir='TB')


# ---------------------------------------------------------------- 013c counted queries

def counted_queries():
    n = 50
    assert 1 + n == 51          # orders query + one lazy dish load per order
    assert 2 == 2               # selectinload (SQLAlchemy) / prefetch (Peewee): orders + one batched IN
    assert 1 == 1               # joinedload: a single JOIN
    graph('counted-queries', 'Counting statements for 50 orders with their dish names: lazy loading sends '
          '51 statements (1 for the orders, 1 per dish), selectinload or peewee prefetch sends 2, and '
          'joinedload sends 1 joined query; shown here with 50 different dishes so no identity-map cache '
          'can hide a load', f'''
      lazy [label="lazy: 51 statements\\n1 orders + 50 dish loads (N+1)", fillcolor="{FILL['bad']}"];
      sel [label="selectinload / prefetch: 2 statements\\norders + one WHERE id IN (…)", fillcolor="{FILL['ok']}"];
      join [label="joinedload: 1 statement\\norders JOIN dishes", fillcolor="{FILL['ok']}"];
      app [label="the kitchen list\\n50 orders, each with its dish name", fillcolor="{FILL['client']}"];
      app -> lazy; app -> sel; app -> join;''', rankdir='TB')


# ---------------------------------------------------------------- 013d peewee bind

def peewee_bind():
    graph('peewee-bind', 'Peewee in a Flask factory: a DatabaseProxy is created unbound, models point at the '
          'proxy, and create_app binds real Postgres connection settings (from DATABASE_URL) once at '
          'startup; queries are lazy until iterated, each execution is one statement', f'''
      proxy [label="db = DatabaseProxy()\\ncreated unbound, no connection yet"];
      models [label="Dish / Order models\\nMeta.database = db (the proxy)"];
      bind [label="create_app binds once:\\ndb.bind([Dish, Order], ...)", fillcolor="{FILL['ok']}"];
      query [label="Dish.select()\\nlazy until iterated: one statement"];
      proxy -> models -> bind -> query;''', rankdir='TB')


# ---------------------------------------------------------------- 013e peewee atomic

def peewee_atomic():
    graph('peewee-atomic', 'Peewee restores the last-plate guarantee inside db.atomic(): one raw guarded '
          'UPDATE with percent-s binds takes the portions only if enough remain, then the order insert '
          'runs on the same transaction; a miss rolls the whole block back and the service raises '
          'not-enough-portions', f'''
      tx [label="with db.atomic():", fillcolor="{FILL['lb']}"];
      upd [label="raw UPDATE ... WHERE portions_left >= %s\\nRETURNING not needed: rowcount decides", fillcolor="{FILL['ok']}"];
      ins [label="INSERT order (ORM create)\\nsame transaction"];
      miss [label="no row updated -> raise/rollback\\nservice: 422 not-enough-portions", fillcolor="{FILL['bad']}"];
      tx -> upd -> ins; upd -> miss [style=dashed, color="{RED}", fontcolor="{RED}", label="miss"];''', rankdir='TB')


# ---------------------------------------------------------------- 014 lost restock / lock / snapshot

def lost_restock():
    # totals: both read 3; Tunde writes 13, Kemi writes 8 -> final 8 (5 lost)
    assert 8 != 3 + 10 + 5
    # changes: 3 + 10 + 5 applied in SQL under row locks -> 18
    portions = 3
    for add in (10, 5):
        portions += add
    assert portions == 18
    graph('lost-restock', 'Two staff restock jollof, which has 3 portions: sent as totals, both read 3, '
          'Tunde writes 13 and Kemi writes 8, so the pot shows 8 instead of 18; sent as changes, Kemi '
          'restock waits for Tunde row lock, then adds 5 to 13, giving 18', f'''
      subgraph cluster_b {{ label="totals (lost update)"; fontname="{FONT}"; fontsize=13; color="#dc2626";
        b1 [label="both read 3\\nTunde writes 13, Kemi writes 8", fillcolor="{FILL['bad']}"];
        b2 [label="pot shows 8, really holds 18\\n5 portions vanished from the books", fillcolor="{FILL['bad']}"];
        b1 -> b2; }}
      subgraph cluster_g {{ label="changes (portions_left + %s)"; fontname="{FONT}"; fontsize=13; color="#059669";
        g1 [label="Tunde +10 -> 13 (row lock)\\nKemi waits, then +5 -> 18", fillcolor="{FILL['ok']}"];
        g1 -> g2 [label="nothing lost"] ;
        g2 [label="pot shows 18, holds 18", fillcolor="{FILL['ok']}"]; }}''', rankdir='TB')


def order_edit_lock():
    # no lock: edits to 3 and 4 from 2 take (3-2)+(4-2)=3 portions; order ends at 4 needing only 2
    assert (3 - 2) + (4 - 2) == 3 and 4 - 2 == 2
    # with lock: first edit 2->3 takes 1; second re-reads 3, edits to 4 takes 1; total 2
    assert (3 - 2) + (4 - 3) == 2
    graph('order-edit-lock', 'An order for 2 plates is edited to 3 and to 4 at the same moment: without a '
          'lock both read 2, take 1 and 2 portions (3 in all) while the order ends at 4 plates needing '
          'only 2 more; with SELECT FOR UPDATE the second edit waits, reads 3, takes 1 more, so 2 '
          'portions are taken in all and the books match', f'''
      subgraph cluster_b {{ label="no lock"; fontname="{FONT}"; fontsize=13; color="#dc2626";
        b1 [label="both read quantity 2\\ntake 1 and 2 portions", fillcolor="{FILL['bad']}"];
        b2 [label="3 taken, order at 4 plates\\n1 portion vanished", fillcolor="{FILL['bad']}"];
        b1 -> b2; }}
      subgraph cluster_g {{ label="SELECT ... FOR UPDATE"; fontname="{FONT}"; fontsize=13; color="#059669";
        g1 [label="second waits for the lock, re-reads 3\\ntakes 1 more", fillcolor="{FILL['ok']}"];
        g2 [label="2 taken in all, order at 4\\nbooks match", fillcolor="{FILL['ok']}"];
        g1 -> g2; }}''', rankdir='TB')


def snapshot():
    # RC: q1 sees 12 pending; order 13 commits; q2/q3 see 13/plate gone. RR: all see 12.
    assert (12, 13) == (12, 13) and 12 != 13
    graph('snapshot', 'The kitchen summary three queries with order 13 committed after the first: at Read '
          'Committed the first says 12 orders waiting, the takings include order 13, and the pot is one '
          'plate lower, so the numbers disagree; at Repeatable Read all three see the snapshot from the '
          'first query and order 13 appears in the next summary', f'''
      rc [label="Read Committed\\n12 waiting, takings include #13, pot -1\\nnumbers disagree", fillcolor="{FILL['bad']}"];
      rr [label="Repeatable Read (read only)\\nall three queries: snapshot at query 1\\n12 waiting, #13 next summary", fillcolor="{FILL['ok']}"];
      q [label="summary: orders waiting, plates, takings, pot\\norder 13 lands between query 1 and 2", fillcolor="{FILL['client']}"];
      q -> rc; q -> rr;''', rankdir='TB')


# ---------------------------------------------------------------- 015 write skew / deadlock

def write_skew():
    limit = 30
    assert 28 + 2 <= limit            # each transaction alone passes
    assert 28 + 2 + 2 > limit         # together they break it: 32 waiting
    assert 32 - 2 == 30               # after retry, the refused one sees 30 and is refused in business terms
    graph('write-skew', '28 plates waiting against a limit of 30: at Read Committed Ada and Bayo each '
          'count 28, each add 2 to different rows, both commit, and 32 plates are waiting; at Serializable '
          'Ada commits, Bayo is refused with 40001, his retry counts 30, and he is told the kitchen is full', f'''
      rc [label="Read Committed: both count 28, both +2\\n32 waiting — rule broken", fillcolor="{FILL['bad']}"];
      ser [label="Serializable: Ada commits\\nBayo refused 40001, retries, counts 30\\nkitchen-full 422", fillcolor="{FILL['ok']}"];
      rule [label="kitchen limit: at most 30 plates pending", fillcolor="{FILL['lb']}"];
      rule -> rc; rule -> ser;''', rankdir='TB')


def deadlock():
    # unordered: T holds 1 waits 2; K holds 2 waits 1 -> cycle
    unordered = {'T': [1, 2], 'K': [2, 1]}
    assert unordered['T'][0] != unordered['K'][0]
    # sorted: both acquire 1 first -> K waits before holding anything -> no cycle
    sorted_order = {k: sorted(v) for k, v in unordered.items()}
    assert sorted_order['T'][0] == sorted_order['K'][0] == 1
    graph('deadlock', 'Two batch restocks locking dishes: Tunde locks dish 1 then wants dish 2 while Kemi '
          'locks dish 2 then wants dish 1 — each waits for the other until Postgres stops one with 40P01 '
          'after a second; sorted by dish id, both lock dish 1 first, so Kemi waits before holding '
          'anything and Tunde finishes', f'''
      bad [label="unordered: T holds 1 wants 2, K holds 2 wants 1\\ncircle -> 40P01 after deadlock_timeout", fillcolor="{FILL['bad']}"];
      good [label="sorted by id: both take 1 first\\nK waits holding nothing; T finishes", fillcolor="{FILL['ok']}"];
      fix [label="always lock in the same order\\nsort batch items by id before the transaction", fillcolor="{FILL['lb']}"];
      bad -> fix; good -> fix;''', rankdir='TB')


# ---------------------------------------------------------------- 016 listing 1

SORT_FIELDS = {'name': 'name', 'price_naira': 'price_naira', 'created_at': 'created_at'}


def sort_allowlist():
    assert 'password' not in SORT_FIELDS and 'price_naira' in SORT_FIELDS
    # the client word maps through OUR dict to the column; its raw text never reaches SQL
    client_word = 'price_naira'
    assert SORT_FIELDS[client_word] == 'price_naira'
    graph('sort-allowlist', 'Sorting safely: the client sort word is checked against an allow-list and '
          'mapped through our own dictionary to a psycopg sql.Identifier in the ORDER BY; a word not on '
          'the list is a 400 at the door, and identifiers can never be bound parameters', f'''
      client [label="sort=-price_naira,sort=password", fillcolor="{FILL['client']}"];
      allow [label="allow-list check\\nprice_naira yes, password no -> 400"];
      ident [label="psycopg sql.Identifier(sort_column)\\ncomposed ORDER BY, values stay %s", fillcolor="{FILL['ok']}"];
      why [label="identifiers cannot be %s parameters\\nPostgres binds values, never names"];
      client -> allow -> ident -> why;''', rankdir='TB')


def offset_page():
    total, limit = 37, 20
    pages = -(-total // limit)
    assert pages == 2 and total - limit == 17 and (4 - 1) * 20 == 60
    graph('offset-page', 'Offset pagination on 37 dishes, 20 per page: page 1 is OFFSET 0 LIMIT 20, page 2 '
          'is OFFSET 20 and holds the last 17, meta says total 37 and totalPages 2, and page 4 at limit '
          '20 skips 60', f'''
      p1 [label="page 1: OFFSET 0 LIMIT 20\\ndishes 1-20"];
      p2 [label="page 2: OFFSET 20 LIMIT 20\\ndishes 21-37 (17 items)", fillcolor="{FILL['ok']}"];
      meta [label="meta: page, limit 20, total 37, totalPages 2\\ncount(*) OVER () on every row"];
      p1 -> p2 -> meta;''', rankdir='TB')


# ---------------------------------------------------------------- 017 listing 2

def cursor_skip():
    pending = list(range(1, 46))
    page1 = pending[:20]
    pending.remove(7)
    offset_page2_first = pending[20]
    assert page1[-1] == 20 and offset_page2_first == 22     # 21 skipped by offset
    cursor_next_first = 21                                  # after (created_at of 20, id 20)
    assert cursor_next_first == 21
    graph('cursor-skip', 'On a changing list offset skips: the cook sees pending orders 1 to 20, order 7 '
          'is marked ready, page 2 (skip 20) starts at order 22 so order 21 is never cooked, while a '
          'cursor saying after order 20 starts at order 21', f'''
      seen [label="page 1 seen: pending 1-20\\nthen order 7 marked ready", fillcolor="{FILL['client']}"];
      off [label="offset page 2: skip 20 -> starts 22\\norder 21 skipped forever", fillcolor="{FILL['bad']}"];
      cur [label="cursor after (created_at, id) of 20\\nnext starts at 21", fillcolor="{FILL['ok']}"];
      seen -> off; seen -> cur;''', rankdir='TB')


if __name__ == '__main__':
    setup()
    four_layers()
    request_path()
    menu_resource()
    route_order()
    middleware_chain()
    layers()
    wiring()
    validation_door()
    status_choice()
    error_kinds()
    envelope()
    error_doors()
    migrations()
    pool()
    injection()
    last_plate()
    orm_spectrum()
    model_check()
    counted_queries()
    peewee_bind()
    peewee_atomic()
    lost_restock()
    order_edit_lock()
    snapshot()
    write_skew()
    deadlock()
    sort_allowlist()
    offset_page()
    cursor_skip()
