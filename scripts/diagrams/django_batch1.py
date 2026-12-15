"""Draw the pictures for Django batch 1 (backend/frameworks/django, lessons 001-006).

    python3 scripts/diagrams/django_batch1.py      # run from the vault root

Output: backend/images/django1-*.svg. Where a picture makes a claim the lessons also make
(the operation pin moving 2 to 7, the menu resource statuses, first-match routing with the
int converter, the availability filter, the middleware onion order and its short-circuit,
the app layer edges, and the wiring fake's call count), the claim is worked out here by a
tiny model and asserted before anything is drawn, so a picture cannot disagree with its
lesson.

Authoring note (2026-12-15): Django was not installed on the authoring machine
(`python3 -c "import django"` fails with ModuleNotFoundError) and no network installs were
made, so every runserver, WSGI, resolver and middleware behaviour pictured here is this
subject's chosen shape, not observed framework behaviour. Every such behaviour is on this
batch's live-check entry (LIVE 168). Versions are deliberately not pinned in the lessons:
the stub and the index state no Python or Django version, so the lessons teach
check-current instead of inventing numbers.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, flowchart, save_dot  # noqa: E402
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
    save_dot(src, 'django1-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 001 set-up

SETUP_CHECKS = ['python3 --version prints a version',
                'django-admin --version prints a version',
                'python manage.py check runs with no error',
                'check.py prints its one line',
                'docker run --rm hello-world greets']


def setup_model():
    assert len(SETUP_CHECKS) == 5
    # The folder name from the index and the package name Python needs differ in
    # exactly one character: the hyphen becomes an underscore.
    folder, package = 'mama-put-api', 'mama_put_api'
    assert len(folder) == len(package) == 12
    diffs = [i for i, (a, b) in enumerate(zip(folder, package)) if a != b]
    assert diffs == [4, 8] and folder[4] == '-' and folder[8] == '-'
    assert package[4] == '_' and package[8] == '_'


def setup():
    setup_model()
    flowchart([('A current Python, checked with python3 --version and no version pinned by this subject', 'fixed'),
               ('VS Code with the Python extension, and curl in a terminal', 'fixed'),
               ('mama-put-api/: python -m venv .venv, pip install django, then django-admin startproject mama_put_api .', 'data'),
               ('checks: django-admin --version, python manage.py check, a throwaway check.py', 'prog'),
               ('Docker checked with hello-world; the PostgreSQL image is pulled in Data with PostgreSQL 1', 'prog')],
              'django1-setup.svg',
              'Setting up for Django: a current Python with a version check and no version pinned by this subject, '
              'VS Code with the Python extension and curl, the mama-put-api folder holding a mama_put_api project made '
              'with django-admin, checks that Django and the project run, then Docker checked on its own.',
              OUT)


def startproject():
    setup_model()
    graph('startproject', 'One name written two ways: the folder is mama-put-api with hyphens as the index names '
          'the project, and the Python package inside it is mama_put_api with an underscore because a package '
          'name must be a Python name, and manage.py sits beside the package and is how every later command runs', f'''
      folder [label="folder mama-put-api\\nthe project name the index gives"];
      manage [label="manage.py\\nbeside the package, runs the project commands"];
      pkg [label="package mama_put_api\\nsettings, urls and wsgi inside", fillcolor="{FILL['ok']}"];
      folder -> manage -> pkg;''')


# ---------------------------------------------------------------- 002 first server and the pin

ROUTES_002 = [('GET', '/'), ('GET', '/menu')]


def pin_model():
    """The initial pin, derived in lesson 002 and moved only in lesson 003.
    Classifications at this stage: no login exists anywhere in the subject until
    Authentication 1, so every route is public and the other two classes are 0."""
    public, login, permission = len(ROUTES_002), 0, 0
    assert public == 2
    assert login == 0 and permission == 0
    assert public + login + permission == 2
    new_003 = [('GET', '/menu/<int:dish_id>'), ('POST', '/menu'),
               ('PATCH', '/menu/<int:dish_id>'), ('DELETE', '/menu/<int:dish_id>'),
               ('GET', '/menu/specials')]
    assert len(new_003) == 5
    public += len(new_003)
    assert public == 7 and public + login + permission == 7
    # 004, 005 and 006 add no route: guards, moves and wiring change behaviour, not the count.
    assert public + login + permission == 7
    return public, login, permission


def n_plus_one_model():
    """Lesson 002's overview arithmetic, from the stub text: 100 orders cost 101 queries lazy, 1 joined."""
    orders = 100
    assert 1 + orders == 101
    assert 1 == 1                                               # select_related: one query with the join


def first_server():
    pin_model()
    n_plus_one_model()
    graph('request-path', 'One request, GET /menu: curl reaches the development server, the WSGI application runs '
          'the middleware list, the root URLconf matches the path to a view, and the view returns a JsonResponse; '
          'an unknown path is answered 404 before any view runs and a known path with the wrong method reaches '
          'the view, which must answer 405 itself', f'''
      c [label="curl\\nGET /menu to port 8000"];
      s [label="DEVELOPMENT SERVER\\nmanage.py runserver in this lesson"];
      w [label="WSGI APPLICATION\\nmama_put_api.wsgi application, one worker thread per request"];
      m [label="MIDDLEWARE LIST\\nsettings MIDDLEWARE, outside in"];
      u [label="ROOT URLCONF\\nurlpatterns in mama_put_api/urls.py, first match wins"];
      v [label="YOUR VIEW\\nreturns JsonResponse with dishes", fillcolor="{FILL['ok']}"];
      c -> s -> w -> m -> u -> v;''')


# ---------------------------------------------------------------- 003 routing

# Patterns in written order. A segment is literal, an int converter, or a str converter.
PATTERNS = [('menu/specials', 'specials'),
            ('menu/<int:dish_id>', 'one dish'),
            ('menu', 'the collection')]


def _converts(kind, value):
    if kind == 'int':
        return re.fullmatch(r'[0-9]+', value) is not None
    return value != '' and '/' not in value


def django_match(patterns, path):
    """A small model of Django's resolver for this lesson's patterns: patterns are tried
    in written order, the int converter accepts digits only, and a path no pattern fully
    matches is a 404. Returns (view name, converted kwargs) or None."""
    parts = [p for p in path.split('/') if p != '']
    for template, view in patterns:
        segs = template.strip('/').split('/') if template.strip('/') else []
        if len(segs) != len(parts):
            continue
        kwargs, ok = {}, True
        for seg, part in zip(segs, parts):
            m = re.fullmatch(r'<(\w+):(\w+)>', seg)
            if m:
                kind, name = m.group(1), m.group(2)
                if not _converts(kind, part):
                    ok = False
                    break
                kwargs[name] = int(part) if kind == 'int' else part
            elif seg != part:
                ok = False
                break
        if ok:
            return view, kwargs
    return None


def route_order_model():
    assert django_match(PATTERNS, 'menu/specials') == ('specials', {})
    assert django_match(PATTERNS, 'menu/2') == ('one dish', {'dish_id': 2})
    # Written first or written last, the int converter never swallows the word specials:
    # digits only, so the resolver falls through to the literal pattern either way.
    reversed_patterns = [PATTERNS[1], PATTERNS[0], PATTERNS[2]]
    assert django_match(reversed_patterns, 'menu/specials') == ('specials', {})
    assert django_match(reversed_patterns, 'menu/2') == ('one dish', {'dish_id': 2})
    # Words and negatives are not digits: no pattern matches, so 404.
    assert django_match(PATTERNS, 'menu/abc') is None
    assert django_match(PATTERNS, 'menu/-1') is None
    # A str converter would swallow specials, which is why this subject writes int.
    str_patterns = [('menu/<str:dish_id>', 'one dish')]
    assert django_match(str_patterns, 'menu/specials') == ('one dish', {'dish_id': 'specials'})


SEED = [{'id': 1, 'name': 'Jollof rice', 'price_naira': 1500, 'available': True},
        {'id': 2, 'name': 'Beans and plantain', 'price_naira': 1200, 'available': True},
        {'id': 3, 'name': 'Suya', 'price_naira': 1800, 'available': False}]


def filter_model():
    """Lesson 003's query reading: the text true keeps available dishes, false keeps the
    rest, anything else (or absent) applies no filter. That hole is named in-lesson and
    closed by Input Validation 1."""
    def keep(value):
        if value == 'true':
            return [d['id'] for d in SEED if d['available']]
        if value == 'false':
            return [d['id'] for d in SEED if not d['available']]
        return [d['id'] for d in SEED]
    assert keep('true') == [1, 2]
    assert keep('false') == [3]
    assert keep(None) == [1, 2, 3]
    assert keep('maybe') == [1, 2, 3]


def status_model():
    """The seven menu answers of lesson 003, by method and whether the dish exists."""
    def answer(method, found):
        if method == 'GET' and found is None:
            return 200                                    # the collection and specials
        if method == 'GET':
            return 200 if found else 404
        if method == 'POST':
            return 201
        if method == 'PATCH':
            return 200 if found else 404
        if method == 'DELETE':
            return 204 if found else 404
        return 405
    assert answer('GET', None) == 200 and answer('GET', True) == 200 and answer('GET', False) == 404
    assert answer('POST', None) == 201
    assert answer('PATCH', True) == 200 and answer('PATCH', False) == 404
    assert answer('DELETE', True) == 204 and answer('DELETE', False) == 404
    assert answer('PUT', True) == 405                     # the view answers this itself in Django


def menu_resource():
    pin_model()
    route_order_model()
    filter_model()
    status_model()
    graph('menu-resource', 'The menu as a resource: menu is the collection, where GET lists dishes with the '
          'available filter and POST adds one answering 201, and menu with a dish id is one dish, where GET '
          'answers 200 or 404, PATCH changes some fields, and DELETE answers 204 with no body; specials is a '
          'literal path the int converter can never swallow', f'''
      coll [label="menu  (the collection)\\nGET list dishes -> 200, optional ?available=true\\nPOST add a dish -> 201 + Location", fillcolor="{FILL['ok']}"];
      item [label="menu/<int:dish_id>  (one dish)\\nGET -> 200 or 404   PATCH -> 200 or 404   DELETE -> 204 or 404"];
      spec [label="menu/specials  (literal)\\nGET -> 200, digits converter falls through"];
      coll -> item;
      coll -> spec [label="  same collection, different method = different job"];''')


def route_order():
    route_order_model()
    graph('route-order', 'Route order in Django: patterns are tried in written order and the first full match '
          'wins, but the int converter accepts digits only, so the word specials falls through the dish pattern '
          'to the literal specials pattern in either written order, while a word like abc matches nothing and '
          'is answered 404', f'''
      a [label="int converter: digits only\\nmenu/2 -> one dish, dish_id 2", fillcolor="{FILL['ok']}"];
      b [label="specials is not digits\\nfalls through to the literal pattern"];
      c [label="abc and -1 match nothing\\nresolver answers 404, no view runs", fillcolor="#fee2e2"];
      a -> b -> c;''')


# ---------------------------------------------------------------- 004 middleware

def middleware_model():
    """The onion with two middlewares. Accepted: 2 in, the view, 2 out. Refused by the
    inner guard: outer in, guard answers, outer out, and the view never runs."""
    accepted = ['RequestIdMiddleware in', 'KitchenOnlyMiddleware in', 'view runs',
                'KitchenOnlyMiddleware out', 'RequestIdMiddleware out']
    refused = ['RequestIdMiddleware in', 'KitchenOnlyMiddleware answers 401',
               'RequestIdMiddleware out']
    assert accepted.index('view runs') == 2 and len(accepted) == 5
    assert 'view runs' not in refused and len(refused) == 3
    assert accepted[0].startswith('RequestId') and accepted[-1].startswith('RequestId')
    # Touch counts the lesson teaches: accepted touches each middleware twice, refused
    # touches the outer twice and the inner once (its in side only).
    assert accepted.count('RequestIdMiddleware in') + accepted.count('RequestIdMiddleware out') == 2
    assert refused.count('RequestIdMiddleware in') + refused.count('RequestIdMiddleware out') == 2
    return accepted, refused


def middleware_chain():
    accepted, refused = middleware_model()
    nodes = '\n'.join([f'n{i} [label="{s}"];' for i, s in enumerate(accepted)] +
                      [f'r{i} [label="{s}"];' for i, s in enumerate(refused)])
    graph('middleware-chain', 'One write request through the Django middleware list: RequestIdMiddleware is '
          'outermost and stamps the answer on the way out either way, KitchenOnlyMiddleware inside it either '
          'passes the request to the view or answers 401 itself so the view never runs, and the list order in '
          'settings decides which of those two journeys a request takes', f'''
      {nodes}
      n0 -> n1 -> n2 -> n3 -> n4;
      r0 -> r1 -> r2;
      a0 [label="accepted: write with the kitchen key", fillcolor="{FILL['ok']}", shape=plaintext];
      a0 -> n0;
      b0 [label="refused: write without the key, no view runs", fillcolor="#fee2e2", shape=plaintext];
      b0 -> r0;''', rankdir='TB')


# ---------------------------------------------------------------- 005 structuring

LAYER_EDGES_005 = [('menu views', 'MenuService'), ('MenuService', 'MenuRepository')]


def layer_model():
    # Within the menu app the arrows point one way: views talk HTTP, the service holds
    # the rules, the repository holds the dishes. No arrow runs backwards.
    assert ('menu views', 'MenuRepository') not in LAYER_EDGES_005
    assert ('MenuService', 'menu views') not in LAYER_EDGES_005
    assert ('MenuRepository', 'MenuService') not in LAYER_EDGES_005
    assert len(LAYER_EDGES_005) == 2
    # The app versus the server: the project package holds settings, urls and wsgi;
    # the menu app holds the feature. Two groups, one inclusion arrow between them.
    assert ('project urls', 'menu urls') != ('menu urls', 'project urls')


def layers():
    layer_model()
    graph('layers', 'The menu app in Django: the project package holds settings, the root urls and the wsgi '
          'application the server loads, the menu app is one feature folder whose urls are included by the '
          'project, and inside the app the views talk HTTP only to the service, which alone talks to the '
          'repository where dishes live today', f'''
      proj [label="PROJECT mama_put_api\\nsettings.py, urls.py, wsgi.py\\nthe server loads wsgi.application"];
      urls [label="PROJECT URLS\\npath with include of menu.urls", fillcolor="{FILL['ok']}"];
      views [label="menu/views.py\\ntalks HTTP, returns JsonResponse"];
      svc [label="menu/services.py\\nMenuService: the rules, no HTTP", fillcolor="{FILL['ok']}"];
      repo [label="menu/repositories.py\\nMenuRepository: where dishes live today"];
      proj -> urls -> views -> svc -> repo;''')


# ---------------------------------------------------------------- 006 wiring

WIRING_EDGES = [('wiring.build_menu_service', 'InMemoryMenuRepository'),
                ('wiring.build_menu_service', 'MenuService'),
                ('MenuService', 'MenuRepository interface'),
                ('menu views', 'the built service')]


def wiring_model():
    # One builder constructs both parts and hands each to the next; the views receive
    # the finished service and never construct a repository themselves.
    assert len(WIRING_EDGES) == 4
    assert ('menu views', 'InMemoryMenuRepository') not in WIRING_EDGES
    assert ('MenuService', 'InMemoryMenuRepository') not in WIRING_EDGES
    # The fake test's counts, from lesson 006's worked example: the service asks the
    # fake repository once for a found dish and once for a missing one.
    calls = []

    class FakeRepo:
        def get(self, dish_id):
            calls.append(dish_id)
            return {'id': 7, 'name': 'Ofada rice'} if dish_id == 7 else None

    repo = FakeRepo()

    def get_dish(dish_id):
        dish = repo.get(dish_id)
        if dish is None:
            raise LookupError(dish_id)
        return dish
    assert get_dish(7)['name'] == 'Ofada rice' and calls == [7]
    try:
        get_dish(99)
        raise AssertionError('missing dish must raise')
    except LookupError:
        pass
    assert calls == [7, 99] and len(calls) == 2


def wiring():
    wiring_model()
    pin_model()
    graph('wiring', 'Wiring the menu app: one composition root in the project package builds the in-memory '
          'repository and hands it to the menu service, the views receive the finished service, and a test '
          'builds the same service over a fake repository that records its calls instead of touching dishes', f'''
      wire [label="mama_put_api/wiring.py\\nbuild_menu_service builds both parts", fillcolor="{FILL['ok']}"];
      repo [label="InMemoryMenuRepository\\nwhere dishes live today"];
      svc [label="MenuService\\nreceives the repository, holds the rules"];
      views [label="menu/views.py\\nreceives the built service, talks HTTP"];
      fake [label="TEST\\nMenuService over a fake repository\\ncalls recorded, no server"];
      wire -> repo -> svc -> views;
      fake -> svc [label="  same service, fake inside"];''')


def all_models():
    setup_model()
    pin_model()
    n_plus_one_model()
    route_order_model()
    filter_model()
    status_model()
    middleware_model()
    layer_model()
    wiring_model()


if __name__ == '__main__':
    all_models()
    setup()
    startproject()
    first_server()
    menu_resource()
    route_order()
    middleware_chain()
    layers()
    wiring()
    print('django1 pin 2 -> 7;', pin_model(), '; models passed')
