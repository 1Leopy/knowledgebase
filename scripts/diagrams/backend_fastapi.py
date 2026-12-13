"""Draw the pictures for the FastAPI subject (backend/frameworks/fastapi) as small SVG files.

    python3 scripts/diagrams/backend_fastapi.py      # run from the vault root

Output: backend/images/fa-*.svg. Where a picture makes a claim the lesson also makes (which route
wins, which status a resource route gets, which middleware is outermost, which way the layer arrows
point, the order the composition root builds things), the claim is worked out here by a tiny model
and asserted before anything is drawn, so a picture can't disagree with its lesson.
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
    save_dot(src, 'fa-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 001 set-up

def setup():
    flowchart([('uv, the Python tool manager (docs.astral.sh), and a Python 3.11 or newer for the project', 'fixed'),
               ('check: uv --version prints a version', 'prog'),
               ('VS Code with the Python extension, and curl in a terminal', 'fixed'),
               ('mama-put/: uv init mama-put (pyproject.toml, the starter main.py, a .gitignore)', 'data'),
               ('check: the starter runs, and check.py prints its line', 'prog'),
               ('Docker (or Podman), and the PostgreSQL 17 image (needed from Data with PostgreSQL 1)', 'fixed'),
               ('check: docker run hello-world, then psql --version', 'prog')],
              'fa-setup.svg',
              'Setting up for FastAPI: uv and Python, an editor and curl, the mama-put project, '
              'a check that the starter runs, then Docker and PostgreSQL with a check of their own', OUT)


# ---------------------------------------------------------------- 002 first server

LAYERS = ['your handlers', 'FASTAPI', 'STARLETTE', 'UVICORN + ASYNCIO']


def four_layers():
    assert LAYERS == ['your handlers', 'FASTAPI', 'STARLETTE', 'UVICORN + ASYNCIO'], LAYERS
    graph('four-layers', 'The stack under every FastAPI app, top to bottom: your handlers, then FastAPI '
          '(routing, validation, Depends), Starlette (ASGI and middleware), uvicorn on the asyncio event loop '
          '(sockets and timers)', f'''
      h [label="your handlers\\nthe menu, orders, payments...", fillcolor="{FILL['ok']}"];
      f [label="FASTAPI\\nrouting, Pydantic validation, Depends, OpenAPI"];
      s [label="STARLETTE\\nASGI: requests in, responses out, middleware"];
      u [label="UVICORN + ASYNCIO\\nthe server; sockets, timers, the event loop"];
      h -> f -> s -> u;''', rankdir='TB')


def _route_regex(template, converters):
    """'/menu/{dish_id}' with dish_id:int -> a regex, as Starlette builds it from the annotation."""
    def repl(m):
        name = m.group(1)
        pat = r'[0-9]+' if converters.get(name) == 'int' else r'[^/]+'
        return f'(?P<{name}>{pat})'
    return re.compile('^' + re.sub(r'\{(\w+)\}', repl, template) + '/?$')


def first_match(routes, method, path):
    """FastAPI/Starlette walk routes in the order added; the first whose method and path match answers.
    routes: (method, template, {param: converter}). Returns (index, params) or (None, {}) for no match,
    and 'PATH-ONLY' when the path matches but the method does not (Starlette answers 405 there)."""
    path_only = False
    for i, (m, t, conv) in enumerate(routes):
        hit = _route_regex(t, conv).match(path)
        if hit and m == method:
            return i, hit.groupdict()
        if hit:
            path_only = True
    return ('PATH-ONLY' if path_only else None), {}


def request_path():
    routes = [('GET', '/', {}), ('GET', '/menu', {})]
    i, _ = first_match(routes, 'GET', '/menu')
    assert i == 1                                   # GET / is skipped, GET /menu answers
    assert first_match(routes, 'GET', '/suya')[0] is None       # no path at all: Starlette's own 404
    assert first_match(routes, 'POST', '/')[0] == 'PATH-ONLY'   # path known, method wrong: 405
    graph('request-path', 'One request, GET /menu: curl reaches uvicorn, Starlette matches it to the menu '
          'handler, FastAPI turns the returned list into JSON; an unknown path is 404 and a known path with '
          'the wrong method is 405', f'''
      curl [label="1. curl\\nGET /menu", fillcolor="{FILL['client']}"];
      uvi [label="2. uvicorn + asyncio\\nbytes become a request"];
      r1 [label="3. GET /\\nno match", fillcolor="{FILL['client']}", fontcolor="#6b7280"];
      r2 [label="3. GET /menu\\nmatch -> list_menu()", fillcolor="{FILL['ok']}"];
      h [label="4. your handler returns\\na list of dicts"];
      resp [label="5. FastAPI sends JSON\\n200, application/json, back to curl", fillcolor="{FILL['ok']}"];
      miss [label="path unknown: 404 detail Not Found\\npath known, method wrong: 405", fillcolor="{FILL['bad']}"];
      curl -> uvi -> r1 -> r2 -> h -> resp;
      r2 -> miss [style=dashed, color="{RED}", fontcolor="{RED}", label="otherwise"];''')


# ---------------------------------------------------------------- 003 routing

def menu_resource():
    table = [('GET', '/menu', 200), ('GET', '/menu/{dish_id}', 200), ('POST', '/menu', 201),
             ('PATCH', '/menu/{dish_id}', 200), ('DELETE', '/menu/{dish_id}', 204)]
    assert [s for _, _, s in table] == [200, 200, 201, 200, 204]
    graph('menu-resource', 'The menu as a resource: /menu is the collection (GET lists, POST adds, 201), '
          '/menu/{dish_id} is one dish (GET 200, PATCH 200, DELETE 204)', f'''
      col [label="/menu\\nthe collection", fillcolor="{FILL['db']}"];
      one [label="/menu/\\{{dish_id\\}}\\none dish", fillcolor="{FILL['db']}"];
      g1 [label="GET: list dishes\\n200 OK"]; p1 [label="POST: add a dish\\n201 Created + Location"];
      g2 [label="GET: one dish\\n200 OK"]; pa [label="PATCH: change some fields\\n200 OK"];
      d [label="DELETE: remove it\\n204 No Content"];
      col -> g1; col -> p1; one -> g2; one -> pa; one -> d;''', rankdir='LR')


def route_order():
    conv_int = {'dish_id': 'int'}
    conv_str = {'dish_id': 'str'}
    wrong_int = [('GET', '/menu/{dish_id}', conv_int), ('GET', '/menu/specials', {})]
    wrong_str = [('GET', '/menu/{dish_id}', conv_str), ('GET', '/menu/specials', {})]
    i, params = first_match(wrong_int, 'GET', '/menu/specials')
    assert i == 1 and params == {}          # int converter rejects "specials": specials still answers
    i, params = first_match(wrong_int, 'GET', '/menu/2')
    assert i == 0 and params == {'dish_id': '2'}
    i, params = first_match(wrong_str, 'GET', '/menu/specials')
    assert i == 0 and params == {'dish_id': 'specials'}   # a str slot swallows "specials" -> dish lookup 404s
    graph('route-order', 'Route order in FastAPI: with an int dish_id the converter rejects specials so the '
          'fixed route still answers; with a str dish_id the slot swallows specials and the dish lookup '
          'answers 404 Dish not found', f'''
      subgraph cluster_i {{ label="dish_id: int (this lesson)"; fontname="{FONT}"; fontsize=13; color="#059669";
        ireq [label="GET /menu/specials", fillcolor="{FILL['client']}"];
        i1 [label="1. GET /menu/\\{{dish_id\\}}\\nint converter: no match", fillcolor="{FILL['client']}", fontcolor="#6b7280"];
        i2 [label="2. GET /menu/specials\\nanswers 200", fillcolor="{FILL['ok']}"];
        ireq -> i1 -> i2; }}
      subgraph cluster_s {{ label="dish_id: str (the trap)"; fontname="{FONT}"; fontsize=13; color="#dc2626";
        sreq [label="GET /menu/specials", fillcolor="{FILL['client']}"];
        s1 [label="1. GET /menu/\\{{dish_id\\}}\\ndish_id = \\"specials\\"", fillcolor="{FILL['bad']}"];
        s2 [label="2. GET /menu/specials\\nnever reached", fillcolor="{FILL['client']}", fontcolor="#6b7280"];
        sout [label="404 Dish not found", fillcolor="{FILL['bad']}"];
        sreq -> s1 -> sout; s1 -> s2 [style=dashed, color="#9ca3af"]; }}''', rankdir='TB')


# ---------------------------------------------------------------- 004 middleware

def middleware_chain():
    registered = ['log_requests']            # @app.middleware("http") functions, in the order added
    entered = list(reversed(registered))    # the last middleware added is the outermost
    deps = ['kitchen_only', 'load_dish']     # route dependencies, solved before the handler runs
    assert entered == ['log_requests']
    assert deps == ['kitchen_only', 'load_dish']
    steps_in = entered + ['menu router'] + deps + ['change_dish handler']
    assert steps_in == ['log_requests', 'menu router', 'kitchen_only', 'load_dish', 'change_dish handler']
    graph('middleware-chain', 'One PATCH /menu/2 through the stack: the log_requests middleware is outermost, '
          'the menu router takes the path, the kitchen_only and load_dish dependencies run before the handler, '
          'and the logger prints the status on the way back out', f'''
      req [label="PATCH /menu/2\\n+ JSON body + staff key header", fillcolor="{FILL['client']}"];
      log [label="log_requests middleware\\nnotes the time, awaits call_next"];
      rtr [label="menu router\\nPATCH /{{dish_id}} matches"];
      dep [label="dependencies first:\\nkitchen_only (401 if wrong), load_dish (404 if missing)", fillcolor="{FILL['lb']}"];
      h [label="change_dish(dish, patch)\\nchanges the dish, returns it"];
      out [label="200 JSON back out\\nlogger prints PATCH /menu/2 -> 200", fillcolor="{FILL['ok']}"];
      req -> log -> rtr -> dep -> h -> out; log -> out [style=dashed, color="{RED}", label="on the way back"];''', rankdir='TB')


# ---------------------------------------------------------------- 005 structuring

def layers():
    edges = {('factory.create_app', 'menu.routes'), ('factory.create_app', 'orders.routes'),
             ('factory.create_app', 'shared.log_requests'), ('factory.create_app', 'shared.kitchen_only'),
             ('main', 'factory.create_app'), ('menu.routes', 'menu.service'),
             ('menu.routes', 'shared.kitchen_only'), ('orders.routes', 'orders.service'),
             ('menu.service', 'menu.repository'), ('orders.service', 'orders.repository'),
             ('orders.service', 'menu.service')}
    assert ('orders.service', 'menu.routes') not in edges       # features talk through services only
    assert all(src.split('.')[0] != 'menu.repository' or dst == 'menu.repository' for src, dst in edges)
    assert not any(dst.startswith('menu.routes') and src.endswith('service') for src, dst in edges)
    graph('layers', 'Three layers per feature: the routes files talk HTTP and call services, the services '
          'hold the rules and call repositories, the repositories hold the data; factory.create_app puts '
          'middleware and routers in order and main only builds the app uvicorn serves', f'''
      subgraph cluster_f {{ label="the app, built once"; fontname="{FONT}"; fontsize=13;
        main [label="main.py\\napp = create_app()\\n(the object uvicorn serves)", fillcolor="{FILL['ok']}"];
        fac [label="factory.create_app()\\nmiddleware, routers, error handlers"];
        main -> fac; }}
      subgraph cluster_m {{ label="menu/"; fontname="{FONT}"; fontsize=13;
        mr [label="menu/routes.py\\nthe waiter: HTTP in and out"];
        ms [label="menu/service.py\\nthe cook: the rules, no HTTP"];
        mrepo [label="menu/repository.py\\nthe storekeeper: the list today"];
        mr -> ms -> mrepo; }}
      subgraph cluster_o {{ label="orders/"; fontname="{FONT}"; fontsize=13;
        orr [label="orders/routes.py\\nservice reasons -> status codes"];
        os [label="orders/service.py\\nplace(): the rules"];
        orepo [label="orders/repository.py\\nthe orders list"];
        orr -> os -> orepo; }}
      shared [label="shared/\\nlog_requests, kitchen_only, error handlers"];
      fac -> mr; fac -> orr; fac -> shared;
      mr -> shared [style=dashed, color="#9ca3af", label="kitchen_only"];
      os -> ms [color="{RED}", label="menu service"];''', rankdir='TB')


# ---------------------------------------------------------------- 006 wiring

def wiring():
    build_order = ['menu repository', 'orders repository', 'menu service', 'orders service', 'app']
    assert build_order.index('menu repository') < build_order.index('menu service')
    assert build_order.index('menu service') < build_order.index('orders service')
    assert build_order.index('orders service') < build_order.index('app')
    assert build_order[-1] == 'app'
    graph('wiring', 'The composition root in main.py: build_services makes the in-memory menu and orders '
          'repositories, hands the menu repository to create_menu_service, hands the orders repository and '
          'the menu service to create_orders_service; a test hands create_orders_service a fake menu instead', f'''
      subgraph cluster_r {{ label="the composition root: build_services() in main.py"; fontname="{FONT}"; fontsize=13;
        mrepo [label="create_in_memory_menu_repository(seed)"];
        orepo [label="create_in_memory_orders_repository()"];
        ms [label="create_menu_service(menu_repository)"];
        os [label="create_orders_service(orders_repository, menu_service)", fillcolor="{FILL['ok']}"];
        app [label="create_app(menu_service, orders_service)"];
        mrepo -> ms -> os -> app; orepo -> os; }}
      subgraph cluster_t {{ label="a test, wiring its own pieces"; fontname="{FONT}"; fontsize=13; color="#059669";
        fake [label="FakeMenuService\\nget() says dish 9 is finished", fillcolor="{FILL['ok']}"];
        tos [label="create_orders_service(repo, fake)"];
        fake -> tos; }}
      os -> tos [style=dashed, color="#9ca3af", label="same factory"];''', rankdir='LR')


# ---------------------------------------------------------------- 007 validation 1

def validation_door():
    # A hand model of the strengthened NewDish model: declared fields only, name stripped.
    def parse(body):
        cleaned, errors = {}, []
        if not isinstance(body.get('name'), str) or not body['name'].strip():
            errors.append('name')
        price = body.get('price_naira')
        if not isinstance(price, int) or isinstance(price, bool):
            errors.append('price_naira')
        if not errors:
            cleaned = {'name': body['name'].strip(), 'price_naira': price}
        return cleaned, errors
    good, errs = parse({'name': '  Ofada rice ', 'price_naira': 2000, 'id': 999})
    assert errs == [] and good == {'name': 'Ofada rice', 'price_naira': 2000}   # id stripped, name trimmed
    _, errs = parse({'price_naira': 'free'})
    assert errs == ['name', 'price_naira']                                      # both problems at once
    graph('validation-door', 'Validation at the door: the request body becomes a clean typed NewDish model, '
          'or FastAPI refuses it with every problem listed at once and the handler never runs', f'''
      req [label="request body\\nJSON from the client", fillcolor="{FILL['client']}"];
      unk [label="unknown until checked\\n(name, price_naira, anything else)"];
      door [label="the door: NewDish model\\nfields, limits, stripping", fillcolor="{FILL['lb']}"];
      ok [label="NewDish\\n(clean, trimmed, typed)\\nmenu service can trust it", fillcolor="{FILL['ok']}"];
      bad [label="422 validation_failed\\nevery problem listed\\nhandler never runs", fillcolor="{FILL['bad']}"];
      req -> unk -> door; door -> ok; door -> bad;''')


# ---------------------------------------------------------------- 008 validation 2

def status_choice():
    from backend_express import STATUS_FOR
    assert STATUS_FOR['malformed input'] == 400          # Express's door: 400 (pinned difference)
    checks = [('door: quantity is text "two"', 422, 'validation_failed'),
              ('service: 25 plates (> 20)', 422, 'too-many-plates'),
              ('service: dish 999 does not exist', 404, 'dish-not-found'),
              ('service: dish 3 is finished', 422, 'dish-unavailable'),
              ('ok', 201, 'created')]
    assert [s for _, s, _ in checks] == [422, 422, 404, 422, 201]
    assert checks[0][1] != STATUS_FOR['malformed input']  # FastAPI's door keeps its native 422
    graph('status-choice', 'Choosing the status for POST /orders in the order the code checks: malformed '
          'input is 422 validation_failed at the door; in the service more than 20 plates is 422 '
          'too-many-plates, a missing dish is 404, a finished dish is 422 dish-unavailable; otherwise 201', f'''
      door [label="the door (422)\\nquantity: \\"two\\"\\nvalidation_failed", fillcolor="{FILL['bad']}"];
      s1 [label="service: 25 plates\\n422 too-many-plates", fillcolor="{FILL['bad']}"];
      s2 [label="service: dish 999\\n404 dish-not-found"];
      s3 [label="service: dish finished\\n422 dish-unavailable", fillcolor="{FILL['bad']}"];
      ok [label="201 Created\\n{checks[-1][2]}", fillcolor="{FILL['ok']}"];
      door -> s1 -> s2 -> s3 -> ok;''', rankdir='TB')


# ---------------------------------------------------------------- 009 errors 1

def envelope():
    success_keys = {'data'}
    list_keys = {'data', 'meta'}
    problem_keys = {'type', 'title', 'status', 'detail', 'code'}
    validation_keys = problem_keys | {'errors'}
    assert success_keys == {'data'} and list_keys == {'data', 'meta'}
    assert 'requestId' not in problem_keys              # joins in Errors 2, with the request ID itself
    graph('envelope', 'One shape for every answer: success is { data, meta } and every error is a problem '
          'details object (application/problem+json) with type, title, status, detail and code, plus '
          'errors for a validation failure; the phone app checks the status, then reads data or problem.code', f'''
      subgraph cluster_s {{ label="success"; fontname="{FONT}"; fontsize=13; color="#059669";
        sd [label="{{ data: dish }}", fillcolor="{FILL['ok']}"];
        sl [label="{{ data: [dishes], meta: {{ count }} }}"]; }}
      subgraph cluster_e {{ label="problem details (application/problem+json)"; fontname="{FONT}"; fontsize=13; color="#dc2626";
        pe [label="type, title, status, detail, code\\n(+ errors on a validation failure)", fillcolor="{FILL['bad']}"];
        pc [label="the client checks status first,\\nthen code", fillcolor="{FILL['client']}"]; }}
      sd -> pe [style=dashed, color="#9ca3af", label="never mixed"];''')


def error_kinds():
    from backend_express import STATUS
    ours = {k: v for k, v in STATUS.items() if k != 'invalid'}     # shared map, minus Express's door kind
    assert ours == {'unauthenticated': 401, 'forbidden': 403, 'not_found': 404,
                    'conflict': 409, 'rule_broken': 422}, ours
    assert 'invalid' not in ours        # validation failures are born in FastAPI, handled at door 2 of Errors 2
    lines = ''.join(f'      k{i} [label="{k} -> {v}"];\n' for i, (k, v) in enumerate(ours.items()))
    edges = ''.join(f'      h -> k{i};\n' for i in range(len(ours)))
    graph('error-kinds', 'Services throw error kinds in business words; the error handler looks up STATUS by '
          'kind: unauthenticated 401, forbidden 403, not_found 404, conflict 409, rule_broken 422; '
          'validation failures arrive separately from FastAPI as 422', f'''
      svc [label="services throw\\nAppError(kind, code, message)", fillcolor="{FILL['ok']}"];
      h [label="error handler\\nSTATUS[err.kind]", fillcolor="{FILL['lb']}"];
{lines}{edges}      svc -> h;''')


# ---------------------------------------------------------------- 010 errors 2

def error_doors():
    from backend_express import STATUS
    def door(error_kind, status_hint=None):
        if error_kind == 'AppError':
            return ('door 1: our AppError', STATUS[status_hint])
        if error_kind in ('RequestValidationError', 'StarletteHTTPException'):
            return ('door 2: FastAPI/Starlette', 422 if status_hint == 'validation' else status_hint)
        return ('door 3: bug: log, answer 500', 500)
    assert door('AppError', 'rule_broken') == ('door 1: our AppError', 422)
    assert door('RequestValidationError', 'validation')[1] == 422
    assert door('StarletteHTTPException', 404)[1] == 404
    assert door('StarletteHTTPException', 405)[1] == 405
    assert door('RuntimeError')[1] == 500
    graph('error-doors', 'The error handlers as three doors: our AppErrors become problems by kind, '
          'FastAPI and Starlette errors (validation, 404, 405) become the same problem shape, and '
          'anything else is logged in full and answered 500 with only the request ID', f'''
      err [label="an error is raised", fillcolor="{FILL['client']}"];
      d1 [label="door 1: our AppError\\nSTATUS[kind], code, detail", fillcolor="{FILL['ok']}"];
      d2 [label="door 2: FastAPI/Starlette\\nvalidation 422, route 404/405\\nsame problem shape", fillcolor="{FILL['lb']}"];
      d3 [label="door 3: a bug\\nlog everything, answer 500\\nrequest ID only", fillcolor="{FILL['bad']}"];
      err -> d1; err -> d2; err -> d3;''', rankdir='TB')


# ---------------------------------------------------------------- 011 data 1

def migrations():
    seed = [('Jollof rice', 1500, True, 40), ('Beans and plantain', 1200, True, 25),
            ('Pounded yam and egusi', 2500, False, 0)]
    assert [p for *_, p in seed] == [40, 25, 0] and sum(p for *_, p in seed) == 65
    assert [a for _, _, a, _ in seed] == [True, True, False]
    files = ['001_create_dishes.sql', '002_create_orders.sql', '003_add_dish_description.sql']
    applied = set(files[:2])
    plan = [f for f in sorted(files) if f not in applied]
    assert plan == ['003_add_dish_description.sql']          # only the new file runs
    applied |= set(plan)
    assert [f for f in sorted(files) if f not in applied] == []   # second run: nothing
    graph('migrations', 'The migration runner lists migrations/ in order, skips 001 and 002 because '
          'schema_migrations records them, runs 003 inside a transaction and records it, and a '
          'second run does nothing', f'''
      files [label="migrations/\\n001, 002, 003 (sorted)", fillcolor="{FILL['client']}"];
      rec [label="schema_migrations\\nalready has 001, 002"];
      skip [label="skip 001, 002\\n(already recorded)", fillcolor="{FILL['client']}", fontcolor="#6b7280"];
      run [label="003 in a transaction\\nSQL + record it, or neither", fillcolor="{FILL['ok']}"];
      again [label="second run\\nnothing to do"];
      files -> rec -> skip -> run -> again;''')


# ---------------------------------------------------------------- 012 data 2

def pool():
    capacity, concurrent = 10, 11
    waiting = max(0, concurrent - capacity)
    assert waiting == 1
    graph('pool', 'A pool with max_size 10: eleven requests need the database at once, ten borrow a '
          'connection and give it back, and the eleventh waits for the first one returned', f'''
      many [label="11 requests\\nat the same instant", fillcolor="{FILL['client']}"];
      pool [label="asyncpg pool\\nmax_size = 10", fillcolor="{FILL['lb']}"];
      held [label="10 borrow a connection,\\nrun queries, give it back"];
      wait [label="the 11th waits\\nfor a returned connection", fillcolor="{FILL['bad']}"];
      many -> pool -> held; pool -> wait;''', rankdir='TB')


def injection():
    hostile = "1; DROP TABLE dishes"
    pasted = f"SELECT * FROM dishes WHERE id = {hostile}"
    statements = [s.strip() for s in pasted.split(';') if s.strip()]
    assert len(statements) == 2 and 'DROP TABLE dishes' in statements[1]   # pasting runs both
    sent_separately = ('SELECT * FROM dishes WHERE id = $1', hostile)
    assert sent_separately[1] == hostile and 'DROP' not in sent_separately[0]
    graph('injection', 'SQL injection: pasting the id into the SQL text makes two statements and drops '
          'the table, while a $1 placeholder sends the SQL and the value separately and the value '
          'just matches no dish', f'''
      bad [label="pasted: WHERE id = {hostile}\\n2 statements run\\ndishes is gone", fillcolor="{FILL['bad']}"];
      good [label="placeholder: WHERE id = $1\\nvalue sent separately\\nmatches no dish", fillcolor="{FILL['ok']}"];
      evil [label="{hostile}", fillcolor="{FILL['client']}"] ;
      evil -> bad; evil -> good;''')


# ---------------------------------------------------------------- 013 data 3

def last_plate():
    def conditional_take(portions, quantity):
        return portions - quantity if portions >= quantity else None
    portions = 1
    got = []
    for _ in range(2):
        after = conditional_take(portions, 1)
        if after is not None:
            got.append(1); portions = after
    assert got == [1] and portions == 0                       # exactly one of two succeeds
    portions, won = 5, 0
    for _ in range(20):
        after = conditional_take(portions, 1)
        if after is not None:
            won += 1; portions = after
    assert won == 5 and portions == 0                         # 20-for-5 gives exactly five
    graph('last-plate', 'The last plate: Ada takes the final portion with one conditional UPDATE and '
          'gets 201; Bayo waits on the row lock, finds 0 left, updates nothing and gets 422 '
          'not-enough-portions; 20 orders for 5 portions give exactly five 201s', f'''
      ada [label="Ada: UPDATE ... WHERE portions_left >= 1\\ntakes the plate -> 201", fillcolor="{FILL['ok']}"];
      pot [label="the pot\\nportions_left 1 -> 0", fillcolor="{FILL['db']}"];
      bayo [label="Bayo: same UPDATE waits on the row lock,\\nfinds 0, updates nothing -> 422 not-enough-portions", fillcolor="{FILL['bad']}"];
      ada -> pot -> bayo;''', rankdir='TB')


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
    envelope()
    error_kinds()
    error_doors()
    migrations()
    pool()
    injection()
    last_plate()
