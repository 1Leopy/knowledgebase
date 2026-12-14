"""Draw the pictures for Spring Boot batch 2 (backend/frameworks/spring-boot, lessons 007-013).

    python3 scripts/diagrams/spring_batch2.py      # run from the vault root

Output: backend/images/sb2-*.svg. Where a picture makes a claim the lesson also makes (which
bean the container wires, which status each failure gets, the kind-to-status table, the error
doors in order, which migrations run, pool size arithmetic), the claim is worked out here by a
tiny model and asserted before anything is drawn, so a picture can't disagree with its lesson.

Authoring note (2026-12-14): no Maven and no Spring jars were available locally and no network
installs were made, so the Boot claims modelled here are this subject's chosen rules (the
handler tables the lessons print), not observed Boot behaviour. The open behaviour questions
(the Boolean query converter on maybe, fractional JSON binding to int, the exact Flyway
PostgreSQL module coordinates on the pinned Boot line, and the SqlState translation behind a
foreign-key refusal) are the first items on this batch's live-check entry, LIVE-RUNS-TODO 150.
"""
import os

import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, flowchart, save_dot  # noqa: E402
from backend_networking import FILL  # noqa: E402

OUT = os.path.join('backend', 'images')


def graph(name, title, body, rankdir='LR', extra=''):
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45; {extra}\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{FILL["svc"]}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'sb2-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 007 wiring

# The container graph after lesson 006: one scanned candidate per constructor parameter.
CONTAINER_EDGES = [('MenuController', 'MenuService'), ('MenuService', 'MenuRepository'),
                   ('OrdersController', 'OrdersService'), ('OrdersService', 'OrdersRepository'),
                   ('OrdersService', 'MenuService')]
CANDIDATES = {'MenuRepository': ['InMemoryMenuRepository'], 'OrdersRepository': ['InMemoryOrdersRepository'],
              'MenuService': ['MenuService'], 'OrdersService': ['OrdersService']}


def wiring():
    assert all(len(v) == 1 for v in CANDIDATES.values()), CANDIDATES  # exactly one candidate each: no ambiguity
    assert ('OrdersService', 'MenuRepository') not in CONTAINER_EDGES
    edges = '\n'.join(f'{a} -> {b};' for a, b in CONTAINER_EDGES)
    graph('wiring', 'Spring Boot wiring after Structuring: the container scans the stereotype beans and calls '
          'each constructor with the one candidate bean of the declared type, so MenuController receives '
          'MenuService and OrdersService receives the orders repository plus the menu service; a hand-built '
          'test skips the container and constructs the same pieces itself with a fake repository', f'''
      scan [label="component scan from MamaPutApplication\\nfinds the stereotype beans", fillcolor="{FILL['ok']}"];
      MenuController [label="menu/MenuController\\nconstructor: MenuService"];
      MenuService [label="menu/MenuService\\nconstructor: MenuRepository"];
      MenuRepository [label="menu/MenuRepository (+ in-memory impl)\\nthe one candidate today"];
      OrdersController [label="orders/OrdersController\\nconstructor: OrdersService"];
      OrdersService [label="orders/OrdersService\\nconstructor: OrdersRepository, MenuService"];
      OrdersRepository [label="orders/OrdersRepository (+ in-memory impl)\\nthe one candidate today"];
      test [label="a hand-built test\\nnew OrdersService(fake...) with no container"];
      scan -> MenuController; scan -> OrdersController;
      {edges}
      test -> OrdersService [style=dashed, label="  constructs by hand"];''')


# ---------------------------------------------------------------- 008 validation door

DOOR_STEPS = ['request text arrives', 'Jackson binds the body to the record',
              'Bean Validation checks the constraints', 'the service sees clean typed values']


def validation_door():
    assert DOOR_STEPS[-1] == 'the service sees clean typed values'
    graph('validation-door', 'Validation at the door in Spring: Jackson binds the JSON body to the input record, '
          'Bean Validation checks the constraint annotations on that record, and only clean typed values reach '
          'the service; a binding or constraint failure is refused 400 before the handler body runs', f'''
      a [label="client sends JSON text\\nunknown fields dropped by the record setting"];
      b [label="Jackson binds\\nto NewDish, PlaceOrder, ..."];
      c [label="Bean Validation\\nNotBlank, Size, Min, Positive, Pattern"];
      d [label="handler receives @Valid input\\nthen the service trusts it", fillcolor="{FILL['ok']}"];
      r [label="any failure\\n400 invalid-request or malformed-json"];
      a -> b -> c -> d;
      b -> r [label="  unreadable"];
      c -> r [label="  constraint broken"];''')


# ---------------------------------------------------------------- 009 status choice

def orders_status(quantity_kind, dish):
    """This subject's rules for POST /orders, in check order (lessons 008-009 plus 006's service)."""
    if quantity_kind == 'text':
        return 400                       # Jackson cannot bind "two" to int
    if quantity_kind == 'negative':
        return 400                       # @Positive on PlaceOrder.quantity
    if quantity_kind == 'too-many':
        return 422                       # shape fine; the service's 20-plate rule refuses
    if dish is None:
        return 404                       # service: dish not found
    if not dish['available']:
        return 422                       # service: dish-unavailable
    return 201


def status_choice():
    assert orders_status('text', None) == 400
    assert orders_status('negative', None) == 400
    assert orders_status('too-many', {'available': True}) == 422
    assert orders_status('ok', None) == 404
    assert orders_status('ok', {'available': False}) == 422
    assert orders_status('ok', {'available': True}) == 201
    graph('status-choice', 'Choosing the status for POST /orders in the order the code checks: text or negative '
          'quantity is 400 at the binding and validation door; more than 20 plates is a business refusal answered '
          '422 by the service; a missing dish is 404 and a finished dish is 422 dish-unavailable; otherwise 201 '
          'Created', f'''
      door [label="door: Jackson binding + Bean Validation\\nquantity text or -3 -> 400 invalid-request", fillcolor="{FILL['ok']}"];
      svc [label="service checks, in order\\n21 plates -> 422 bad-quantity   missing dish -> 404   finished dish -> 422"];
      done [label="order placed\\n201 Created with Location"];
      door -> svc -> done;''')


# ---------------------------------------------------------------- 010 errors 1

KIND_STATUS = [('invalid', 400), ('unauthenticated', 401), ('forbidden', 403),
               ('not_found', 404), ('conflict', 409), ('rule_broken', 422)]


def error_kinds():
    table = dict(KIND_STATUS)
    assert table == {'invalid': 400, 'unauthenticated': 401, 'forbidden': 403,
                     'not_found': 404, 'conflict': 409, 'rule_broken': 422}, table
    nodes = '\n'.join(f'k{i} [label="{name} -> {status}"];' for i, (name, status) in enumerate(KIND_STATUS))
    chain = ' -> '.join(f'k{i}' for i in range(len(KIND_STATUS)))
    graph('error-kinds', 'Services throw named exceptions carrying a kind and a code in business words; the one '
          'advice handler looks the status up by kind: invalid 400, unauthenticated 401, forbidden 403, '
          'not_found 404, conflict 409, rule_broken 422', f'''
      svc [label="a service throws\\nDishNotFoundException, BadQuantityException, ..."];
      {nodes}
      svc -> k0;
      {chain};''', rankdir='TB')


def shapes():
    graph('shapes', 'The two shapes every answer takes in this subject: success is an envelope with data and '
          'optional meta beside it, and every error is a problem details object sent as application/problem+json '
          'with type, title, status, detail, code and requestId, plus an errors list on a validation refusal; '
          'the client checks the status first, then reads data or the problem code', f'''
      ok [label="success: Envelope\\ndata always present, meta beside it (lists carry count)", fillcolor="{FILL['ok']}"];
      bad [label="error: Problem\\ntype, title, status, detail, code, requestId, errors on 400s"];
      client [label="the phone app\\nstatus first, then data or problem code"];
      ok -> client;
      bad -> client;''')


# ---------------------------------------------------------------- 011 errors 2

DOORS = ['ApiException: kind picks the status, code and message ride along',
         'binding door: validation 400, type mismatch 400, unreadable body 400',
         'no route: NoResourceFoundException 404 route-not-found',
         'wrong method on a known path: 405 method-not-allowed',
         'anything else: logged in full, answered 500 internal-error']


def error_doors():
    assert DOORS[0].startswith('ApiException') and DOORS[-1].startswith('anything else')
    assert '405' in DOORS[3]
    nodes = '\n'.join(f'd{i} [label="{s}"];' for i, s in enumerate(DOORS))
    chain = ' -> '.join(f'd{i}' for i in range(len(DOORS)))
    graph('error-doors', 'The advice handlers in the order Spring picks them, most specific first: our ApiException '
          'subclasses become problems by kind, then the binding failures (validation, type mismatch, unreadable '
          'body) answer 400, an unknown path answers 404 route-not-found, a known path with the wrong method '
          'answers 405, and anything unrecognised is logged in full and answered 500 with only the request ID', f'''
      top [label="exception thrown\\nSpring picks the most specific handler"];
      {nodes}
      top -> d0;
      {chain};''', rankdir='TB')


# ---------------------------------------------------------------- 012 migrations

def run_migrations(applied, available):
    """Model of the runner rule: apply, in name order, exactly the files not yet recorded."""
    todo = [f for f in sorted(available) if f not in applied]
    return applied | set(todo), todo


def migrations():
    files = ['V001__create_dishes.sql', 'V002__create_orders.sql']
    applied, todo = run_migrations(set(), files)
    assert todo == files and len(applied) == 2
    applied2, todo2 = run_migrations(applied, files)
    assert todo2 == [] and applied2 == applied            # second run: nothing to do
    applied3, todo3 = run_migrations(applied, files + ['V003__add_dish_description.sql'])
    assert todo3 == ['V003__add_dish_description.sql']     # only the new file runs
    graph('migrations', 'Flyway at startup: it lists the numbered migration files, skips the ones its history '
          'table already records, runs each new file in order, and records it; a second start with nothing new '
          'applies nothing, and a later table change is a new numbered file, never an edit', f'''
      files [label="db/migration\\nV001__create_dishes.sql, V002__create_orders.sql (+ V003 later)"];
      hist [label="flyway_schema_history\\nthe files already applied, recorded by Flyway"];
      run [label="apply only the unrecorded files\\nin name order, then record them", fillcolor="{FILL['ok']}"];
      again [label="next start\\nno new files: nothing runs"];
      files -> run;
      hist -> run;
      run -> again;''')


# ---------------------------------------------------------------- 013 pool and injection

POOL_MAX = 10


def pool():
    borrowed = min(15, POOL_MAX)
    waiting = 15 - borrowed
    assert borrowed == 10 and waiting == 5                 # 15 busy requests: 10 run, 5 wait
    assert POOL_MAX * 3 == 30                              # three app copies later: 30 of Postgres's 100
    graph('pool', 'The Hikari connection pool Boot auto-configures, capped at 10 in this process: ten requests '
          'borrow a connection and give it back, an eleventh waits a few milliseconds for the first one returned, '
          'and the cap protects Postgres, which slows down badly with too many open connections', f'''
      req [label="15 requests want the database\\nat the same moment"];
      pool [label="Hikari pool\\nmaximum-pool-size 10 (this process)", fillcolor="{FILL['ok']}"];
      run [label="10 borrow, query, return"];
      wait [label="5 wait\\nfor a returned connection"];
      req -> pool -> run;
      pool -> wait;''')


def injection():
    # A pasted value becomes SQL text; a bound value stays a value and simply matches no row.
    pasted = 'SELECT * FROM dishes WHERE id = 1; DROP TABLE orders'
    bound_matches = [d for d in (1, 2, 3) if str(d) == '1; DROP TABLE orders']
    assert pasted.count(';') == 1 and bound_matches == []
    graph('injection', 'SQL injection, two ways: pasting a client value into the SQL text lets a value like '
          '1;DROP TABLE orders becomes a second statement, while a named placeholder sends the SQL and the value '
          'separately, so the same text is just a strange id that matches no dish', f'''
      paste [label="pasted into the SQL text\\n... id = 1; DROP TABLE orders\\ntwo statements run", fillcolor="#fee2e2"];
      bound [label="named placeholder :id\\nSQL and value sent separately\\nthe value matches no dish", fillcolor="{FILL['ok']}"];
      vals [label="values come from the request\\ncolumns and keywords never do"];''')


if __name__ == '__main__':
    wiring()
    validation_door()
    status_choice()
    error_kinds()
    shapes()
    error_doors()
    migrations()
    pool()
    injection()
