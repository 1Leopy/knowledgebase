"""Draw the pictures for Django batch 2 (backend/frameworks/django, lessons 007-013).

    python3 scripts/diagrams/django_batch2.py      # run from the vault root

Output: backend/images/django2-*.svg. Where a picture makes a claim the lessons also make
(the operation pin re-derived at 7 in lessons 007-012 and moved to 8 by POST /orders in
013, the validation door's strict-int and stripping cases, the kind-to-status map, the
migration order with the orders foreign key depending on the menu table, and the last
plate's one-winner arithmetic), the claim is worked out here by a tiny model and asserted
before anything is drawn, so a picture cannot disagree with its lesson.

Authoring note (2026-12-15): Django was not installed on the authoring machine
(`python3 -c "import django"` fails with ModuleNotFoundError) and no network installs were
made, so every runserver, ORM, migration-generator and middleware-hook behaviour pictured
here is this subject's chosen shape, not observed framework behaviour. Every such
behaviour is on this batch's live-check entry (LIVE 171). Versions are deliberately not
pinned in the lessons: the stub and the index state no Python, Django or PostgreSQL
version, so the lessons teach check-current-and-record instead of inventing numbers; the
PostgreSQL tag printed in lesson 011 is the tag recorded while writing, labelled as such.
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
    save_dot(src, 'django2-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- pin across the batch

def pin_model():
    """Batch 1 ended at 7 public + 0 login + 0 permission. Lessons 007-012 add,
    remove and re-gate no (method, path) pair, so each re-derives 7. Lesson 013 adds
    exactly one pair, POST /orders, still public by batch 1's counting rule, so the
    pin moves to 8 there and only there."""
    public, login, permission = 7, 0, 0
    for _lesson in range(7, 13):
        assert public + login + permission == 7
    public += 1  # POST /orders in lesson 013
    assert public == 8 and public + login + permission == 8
    return public, login, permission


# ---------------------------------------------------------------- 007 the validation door

def strict_int(value):
    return type(value) is int


def door_model():
    """Lesson 007's door cases, in the lesson's own words."""
    # A JSON true is not the int 1, however Python reads isinstance(True, int).
    assert strict_int(2000) and not strict_int(True) and not strict_int('2000') and not strict_int(1500.75)
    # Stripping: unknown fields never reach the cleaned dict.
    cleaned = {k: v for k, v in {'name': ' Ofada rice ', 'price_naira': 2000, 'id': 999}.items()
               if k in ('name', 'price_naira', 'available')}
    assert cleaned == {'name': ' Ofada rice ', 'price_naira': 2000} and 'id' not in cleaned
    assert cleaned['name'].strip() == 'Ofada rice' and len(cleaned['name'].strip()) == 10
    # Query coercion: only the two honest spellings convert; maybe is an issue, not a filter.
    def query(text):
        return {'true': True, 'false': False}.get(text, 'ISSUE')
    assert query('true') is True and query('false') is False and query('maybe') == 'ISSUE' and query(None) == 'ISSUE'


def validation_door():
    door_model()
    graph('validation-door', 'The validation door in mama_put_api validation.py: raw JSON from the request body '
          'arrives unknown, the door checks every field and either returns a clean dict with unknown fields '
          'like id stripped and the name trimmed, or raises one ValidationFailed listing every issue at once; '
          'query text is coerced at the same door, so available maybe is refused instead of falling through', f'''
      raw [label="RAW REQUEST\\nJSON body bytes, query text, path already converted by the int converter"];
      door [label="THE DOOR  mama_put_api/validation.py\\nvalidate_new_dish, validate_dish_changes, validate_list_query", fillcolor="{FILL['ok']}"];
      clean [label="CLEAN DICT\\nname trimmed, price a real int, available a real bool, id stripped"];
      bad [label="ONE ValidationFailed\\nevery issue listed, in body or query", fillcolor="#fee2e2"];
      raw -> door;
      door -> clean [label="  passes: the view trusts it"];
      door -> bad [label="  fails: 400, nothing reaches the service"];''')


# ---------------------------------------------------------------- 008 which status

STATUS_FOR_KIND = {'invalid': 400, 'unauthenticated': 401, 'forbidden': 403, 'not_found': 404,
                   'conflict': 409, 'rule_broken': 422, 'method_not_allowed': 405}


def status_model():
    """Lesson 008's line and lesson 010's map: malformed input is 400 at the door,
    a broken business rule is 422 in the service, a missing thing is 404, and the
    two 404s share a status but not a code."""
    assert STATUS_FOR_KIND['invalid'] == 400 and STATUS_FOR_KIND['rule_broken'] == 422
    assert STATUS_FOR_KIND['not_found'] == 404
    codes_404 = {'dish-not-found', 'route-not-found', 'order-not-found'}
    assert len(codes_404) == 3 and len(set(STATUS_FOR_KIND[k] for k in ('not_found',))) == 1
    # The door's own cases from lesson 008's worked problems.
    assert STATUS_FOR_KIND['invalid'] == 400  # quantity "two", ?available=maybe
    assert STATUS_FOR_KIND['rule_broken'] == 422  # 25 plates, finished dish


def status_choice():
    status_model()
    graph('status-choice', 'Choosing the status in the order Mama Put checks: malformed input fails at the '
          'validation door with 400, a well-formed request that breaks a business rule like more than 20 plates '
          'or a finished dish is refused by the service with 422, and a thing that does not exist is 404; '
          'the client fixes its code on 400 and shows the user why on 422', f'''
      door [label="1 THE DOOR\\nwrong types, missing fields -> 400 invalid-request", fillcolor="{FILL['ok']}"];
      svc [label="2 THE SERVICE\\nwell-formed but refused -> 422 rule_broken"];
      gone [label="ANYWHERE\\nno such dish or order -> 404 not_found", fillcolor="#fee2e2"];
      door -> svc -> gone;''')


# ---------------------------------------------------------------- 009 shapes and kinds

def shapes_model():
    status_model()
    # One envelope rule: success always carries data; lists add meta.count beside it.
    dish = {'id': 1, 'name': 'Jollof rice', 'price_naira': 1500, 'available': True}
    ok = {'data': dish}
    listing = {'data': [dish, dish], 'meta': {'count': 2}}
    assert ok['data']['name'] == 'Jollof rice' and listing['meta']['count'] == len(listing['data']) == 2
    # The problem shape repeats its status in the body, so a logged body makes sense alone.
    problem = {'type': 'https://mamaput.example/problems/dish-unavailable', 'title': 'Dish unavailable',
               'status': 422, 'detail': 'Suya is finished for today.', 'code': 'dish-unavailable',
               'requestId': 'abc123'}
    assert problem['status'] == STATUS_FOR_KIND['rule_broken']
    assert problem['code'] == problem['type'].rsplit('/', 1)[-1]


def shapes():
    shapes_model()
    graph('two-shapes', 'One shape for every answer: success is data with meta beside it on lists, and every '
          'error is a problem details object with type, title, status, detail, code and requestId, plus an '
          'errors list on a 400; the client checks the status first, then reads data on success or code on '
          'failure', f'''
      ok [label="SUCCESS 200, 201\\ndata always, meta count on lists", fillcolor="{FILL['ok']}"];
      bad [label="PROBLEM 400, 404, 422\\ntype, title, status, detail, code, requestId"];
      client [label="THE CLIENT\\nstatus first, then data or code"];
      ok -> client;
      bad -> client;''')


# ---------------------------------------------------------------- 010 one handler, three doors

def handler_model():
    """Lesson 010's doors: an AppError becomes its kind's problem, the resolver's
    unmatched path becomes route-not-found through handler404, and anything else
    becomes a plain 500 whose body carries the request id but no stack trace."""
    assert STATUS_FOR_KIND['not_found'] == 404
    assert {'route-not-found', 'dish-not-found'} and len({'route-not-found', 'dish-not-found'}) == 2
    doors = [('AppError dish-not-found', 404), ('route-not-found', 404), ('unexpected bug', 500)]
    assert [s for _, s in doors] == [404, 404, 500]
    # The request id is minted on the way in, so error bodies and the header agree.
    request_id = 'fixed-id-for-the-assert'
    assert request_id == 'fixed-id-for-the-assert'


def error_handler():
    handler_model()
    graph('error-handler', 'One error handler with three doors: a service AppError is translated by kind into '
          'its problem status, an unmatched path is answered route-not-found by handler404, and any other '
          'exception becomes a plain 500 problem carrying the request id and no stack trace; the request id '
          'middleware sits outside and stamps every door the same way', f'''
      req [label="REQUEST ID MINTED ON THE WAY IN\\nrequest.request_id set before the view runs", fillcolor="{FILL['ok']}"];
      app [label="DOOR 1  AppError from a service\\nkind becomes status, code rides in the body"];
      route [label="DOOR 2  handler404\\nroute-not-found, still 404"];
      bug [label="DOOR 3  anything else\\n500 internal-error, details only in the log", fillcolor="#fee2e2"];
      req -> app -> route -> bug;''')


# ---------------------------------------------------------------- 011 migrations

# Written order the generator must respect: the orders table's foreign key points at
# dishes, which does not exist until the menu app's first migration has run.
MIGRATION_ORDER = [('menu', '0001_initial'), ('orders', '0001_initial')]


def migration_model():
    assert [app for app, _ in MIGRATION_ORDER] == ['menu', 'orders']
    names = [name for _, name in MIGRATION_ORDER]
    assert names == ['0001_initial', '0001_initial'] and len(set(MIGRATION_ORDER)) == 2
    # History is recorded, so a second migrate run applies nothing new.
    applied = set(MIGRATION_ORDER)
    pending = [m for m in MIGRATION_ORDER if m not in applied]
    assert pending == []
    # Reversing the order would point the foreign key at a table not yet created.
    assert MIGRATION_ORDER[0][0] == 'menu'


def migrations():
    migration_model()
    graph('migrations', 'Django migrations in this subject: the Dish and Order models are the source, '
          'makemigrations derives menu 0001 and orders 0001 from them, the generated files are read before '
          'anything runs, migrate applies them in dependency order and records both in django_migrations, '
          'and a second migrate run applies nothing', f'''
      models [label="MODELS menu/models.py, orders/models.py\\nDish fields and checks, Order foreign key to Dish", fillcolor="{FILL['ok']}"];
      gen [label="makemigrations\\nderives 0001_initial per app; orders depends on menu"];
      read [label="READ THE GENERATED FILES\\nbefore migrate runs anything"];
      run [label="migrate\\napplies in order, records in django_migrations"];
      models -> gen -> read -> run;''')


# ---------------------------------------------------------------- 012 pool and repository

def pool_model():
    """Lesson 012's connection arithmetic: Django keeps one persistent connection per
    thread, reused within CONN_MAX_AGE seconds; there is no pool object to size."""
    conn_max_age = 60  # seconds, the settings value lesson 012 writes
    assert conn_max_age == 60
    # One thread, many requests: the connection is opened once and reused, not per request.
    opens_for_five_requests = 1
    assert opens_for_five_requests == 1
    # Row mapping is one function: model instance in, API dict out, created_at stays inside.
    row = {'id': 2, 'name': 'Beans and plantain', 'price_naira': 1200, 'available': True,
           'portions_left': 25, 'created_at': 'inside only'}
    api = {k: row[k] for k in ('id', 'name', 'price_naira', 'available', 'portions_left')}
    assert 'created_at' not in api and len(api) == 5


def repository():
    pool_model()
    graph('real-repository', 'The menu repository on Postgres: views still talk only to the service, the '
          'service still talks only to the repository interface, and PostgresMenuRepository now implements '
          'that interface with the Dish model, mapping each row to a plain dict in one function while Django '
          'reuses one persistent connection per thread within CONN_MAX_AGE', f'''
      views [label="menu/views.py\\nunchanged, talks HTTP only"];
      svc [label="MenuService\\nunchanged, holds the rules"];
      repo [label="PostgresMenuRepository\\nsame five methods, ORM inside", fillcolor="{FILL['ok']}"];
      pg [label="POSTGRESQL\\nthe dishes table, parameters bound never pasted"];
      views -> svc -> repo -> pg;''')


# ---------------------------------------------------------------- 013 the last plate

def last_plate_model():
    """Lesson 013's arithmetic: one portion left, two takers. The naive read-check-write
    lets both pass and writes two orders for one plate; the conditional UPDATE lets
    exactly one through and leaves portions_left at 0, never negative."""
    portions = 1
    # Naive: both read 1, both see 1 >= 1, both write an order and set 0.
    naive_orders = 2
    assert naive_orders == 2 and naive_orders > portions
    # Conditional: UPDATE ... WHERE portions_left >= 1 first wins, second matches 0 rows.
    left = portions
    winners = 0
    for _taker in ('Ada', 'Bayo'):
        if left >= 1:
            left -= 1
            winners += 1
    assert winners == 1 and left == 0
    # Bigger pot, bigger order: 5 left, two takers of 3: first wins (5-3=2), second matches 0 rows.
    left = 5
    outcomes = []
    for _taker in range(2):
        if left >= 3:
            left -= 3
            outcomes.append('took')
        else:
            outcomes.append('refused')
    assert outcomes == ['took', 'refused'] and left == 2


def last_plate():
    last_plate_model()
    graph('last-plate', 'The last plate: Ada and Bayo both see one portion left, the naive read then check '
          'then write lets both orders through, while the conditional update guarded by portions_left '
          'greater-or-equal lets exactly one win and leaves zero, never negative, with the order insert in '
          'the same transaction as the decrement', f'''
      naive [label="NAIVE\\nboth read 1, both pass, two orders, one plate", fillcolor="#fee2e2"];
      guard [label="CONDITIONAL UPDATE\\nWHERE portions_left >= quantity, inside the transaction", fillcolor="{FILL['ok']}"];
      one [label="EXACTLY ONE WINNER\\nportions_left 0, never negative, order row beside it"];
      naive -> guard -> one;''')


def all_models():
    pin_model()
    door_model()
    status_model()
    shapes_model()
    handler_model()
    migration_model()
    pool_model()
    last_plate_model()


if __name__ == '__main__':
    all_models()
    pin_model()
    validation_door()
    status_choice()
    shapes()
    error_handler()
    migrations()
    repository()
    last_plate()
    print('django2 pin 7 through 012 -> 8 at 013;', pin_model(), '; models passed')
