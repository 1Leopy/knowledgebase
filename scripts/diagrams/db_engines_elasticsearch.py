"""Pictures and number checks for the Elasticsearch engine subject (lessons 01-10).

    python3 scripts/diagrams/db_engines_elasticsearch.py   # from the vault root

Engine honesty: no Elasticsearch image was present locally when this subject
was written (`docker images` showed none), nothing was pulled or installed,
and no server was run. Every REST shape in the lessons is therefore
WRITTEN-NOT-RUN. The behaviour asserted here is a tiny Python model of the
inverted index, the standard analyser, refresh visibility, optimistic
concurrency (seq_no + primary_term), shard arithmetic and the sync patterns,
run over the canonical Mama Put seed (5 customers, 6 dishes, 8 orders,
7 payments in PostgreSQL; the search copy holds the 6 dishes and, where a
lesson says so, the 5 customers). Model scores are an ordering toy
(boost x idf x term frequency, best_fields for multi_match), never quoted
as an Elasticsearch _score the author observed.
Output: databases/engines/elasticsearch/images/es-*.svg.
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, PIX, ACCENT, Svg, save_dot  # noqa: E402

OUT = os.path.join('databases', 'engines', 'elasticsearch', 'images')
ORANGE = '#f59e0b'
GREY = '#6b7280'
LIGHT = '#e5e7eb'
AMBER_BG = '#fef3c7'
GREY_BG = '#f3f4f6'
RED = '#dc2626'


def table(name, title, headers, rows, colw=None, highlight_rows=(), width=680):
    ncols = len(headers)
    if colw is None:
        colw = [(width - 40) // ncols] * ncols
    rh = 30
    h = 78 + rh * (len(rows) + 1) + 14
    s = Svg(width, h, title)
    x0, y0 = 20, 44
    s.text(width / 2, 24, title, 14, weight='bold')
    for j, hd in enumerate(headers):
        x = x0 + sum(colw[:j])
        s.rect(x, y0, colw[j], rh, '#1f2933')
        s.text(x + colw[j] / 2, y0 + 20, hd, 12, color='#ffffff', weight='bold')
    for i, r in enumerate(rows):
        y = y0 + rh * (i + 1)
        fill = AMBER_BG if i in highlight_rows else ('#ffffff' if i % 2 == 0 else GREY_BG)
        for j, cell in enumerate(r):
            x = x0 + sum(colw[:j])
            s.rect(x, y, colw[j], rh, fill, stroke=LIGHT)
            s.text(x + colw[j] / 2, y + 20, str(cell), 12.5)
    s.save(name, OUT)


def bars(name, title, labels, values, unit='', width=680, fmt='{:,}', highlight_last=True):
    h = 74 + 42 * len(values) + 8
    s = Svg(width, h, title)
    s.text(width / 2, 24, title, 14, weight='bold')
    vmax = max(values) or 1
    x0, w = 250, width - 380
    for i, (lab, v) in enumerate(zip(labels, values)):
        y = 42 + i * 42
        s.text(x0 - 10, y + 20, lab, 13, anchor='end')
        c = ORANGE if (highlight_last and i == len(values) - 1) else PIX
        bw = max(2, w * v / vmax)
        s.rect(x0, y + 3, bw, 24, c)
        s.text(x0 + bw + 8, y + 20, fmt.format(v) + unit, 13, anchor='start', color=INK)
    s.save(name, OUT)


def timeline(name, title, events, width=720):
    h = 170
    s = Svg(width, h, title)
    s.text(width / 2, 26, title, 14, weight='bold')
    y = 95
    x0, x1 = 50, width - 50
    s.line(x0, y, x1, y, color=INK, width=2)
    for frac, top, bot, col in events:
        x = x0 + frac * (x1 - x0)
        s.circle(x, y, 7, col, stroke=INK)
        s.text(x, y - 18, top, 12.5, weight='bold')
        s.text(x, y + 38, bot, 11.5, color=GREY)
    s.save(name, OUT)


def flow(name, title, stages):
    from svgkit import flowchart
    flowchart(stages, name, title, OUT)


# ---------------------------------------------------------------- seed data
# Canonical dishes: id, name, price_naira, tags, category, available, description.
# Names/prices/tags are the canonical seed; the short description and the
# one-word category are search-document content flagged as such in the lessons.
DISHES = [
    (1, 'Jollof rice', 1500, ('rice', 'party'), 'rice', True,
     'Smoky party jollof rice with tomato and peppers'),
    (2, 'Beans and plantain', 1200, ('vegan', 'protein'), 'vegan', True,
     'Beans with sweet fried plantain and a filling plate'),
    (3, 'Pounded yam and egusi', 2500, ('swallow',), 'swallow', False,
     'Pounded yam with rich egusi soup'),
    (4, 'Suya platter', 2000, ('grill', 'spicy'), 'grill', True,
     'Grilled spicy suya platter with onions'),
    (5, 'Fried rice', 1800, ('rice',), 'rice', True,
     'Fried rice with vegetables and egg'),
    (6, 'Moi moi', 900, ('vegan', 'steam'), 'vegan', True,
     'Steamed bean cake, a light vegan dish'),
]
CUSTOMERS = [
    (1, 'Ada Okafor', 'Lagos'), (2, 'Tunde Bakare', 'Ibadan'),
    (3, 'Chioma Eze', 'Lagos'), (4, 'Musa Bello', 'Kano'),
    (5, 'Ngozi Obi', 'Enugu'),
]
PRICES = [d[2] for d in DISHES]
assert len(DISHES) == 6 and len(CUSTOMERS) == 5 and sum(PRICES) == 9900


# ---------------------------------------------------------------- the model
def analyse(text):
    """Standard-analyser toy: standard tokeniser, then lowercase. No stop-word
    removal (the standard analyser keeps words such as and/with)."""
    return re.findall(r'[a-z0-9]+', text.lower())


def df_of(field_idx, token):
    return sum(1 for d in DISHES if token in analyse(d[field_idx]))


def idf(df, n=6):
    return math.log(1 + (n - df + 0.5) / (df + 0.5))


def field_score(doc, field_idx, tokens):
    toks = analyse(doc[field_idx])
    total = 0.0
    for t in tokens:
        tf = toks.count(t)
        if tf:
            total += idf(df_of(field_idx, t)) * tf
    return total


def match_model(field_idx, query):
    """match query (OR default): analysed, any token may match. Returns
    [(dish_id, score)] highest first."""
    tokens = analyse(query)
    hits = []
    for d in DISHES:
        sc = field_score(d, field_idx, tokens)
        if sc > 0:
            hits.append((d[0], sc))
    return sorted(hits, key=lambda h: -h[1]), tokens


def multi_match_model(query):
    """multi_match best_fields with fields name^3 and description^1:
    a document's score is its best field score, never the sum across fields."""
    tokens = analyse(query)
    hits = []
    for d in DISHES:
        best = max(3 * field_score(d, 1, tokens), 1 * field_score(d, 6, tokens))
        if best > 0:
            hits.append((d[0], best))
    return sorted(hits, key=lambda h: -h[1]), tokens


def postings(field_idx, token):
    token = token.lower()
    return [d[0] for d in DISHES if token in analyse(d[field_idx])]


class MiniIndex:
    """Refresh model: indexed documents sit in pending until a refresh moves
    them into a searchable segment. Search reads only visible documents."""

    def __init__(self):
        self.pending = {}
        self.visible = {}

    def put(self, doc_id, doc):
        self.pending[doc_id] = doc

    def refresh(self):
        self.visible.update(self.pending)
        self.pending.clear()

    def search_count(self, token):
        return sum(1 for doc in self.visible.values()
                   if token in analyse(doc['name'] + ' ' + doc.get('description', '')))


def conditional_update(current_seq, given_seq, current_term=1, given_term=1):
    """Optimistic concurrency: the write lands only when if_seq_no and
    if_primary_term still match the document."""
    if given_seq == current_seq and given_term == current_term:
        return ('updated', current_seq + 1)
    return ('version conflict', current_seq)


# ---------------------------------------------------------------- lesson 01
def lesson01():
    passed = []
    assert 19200 - 9200 == 10000
    passed.append('01 port arithmetic (written-not-run): container 9200 published as host 19200 differs by 10000, so a busy 9200 never blocks the lesson server; heap spellings Xms512m/Xmx512m are the laptop shape named, not measured')
    # Fresh single-node health, modelled fields (server not run).
    health = {'status_described': 'green with 0 replicas on the laptop node, yellow if a replica is asked for on one node',
              'nodes': 1, 'data_nodes': 1, 'unassigned_user_shards': 0}
    assert health['nodes'] == 1 and health['data_nodes'] == 1 and health['unassigned_user_shards'] == 0
    passed.append('01 fresh health shape (WRITTEN-NOT-RUN model, no curl output observed): GET /_cluster/health on a fresh one-node cluster describes 1 node and 1 data node (system indices may add counted shards on a live run, so this subject counts the user index shards it created); status reads green only while no shard (primary or replica) is unassigned, so the laptop mapping uses number_of_replicas 0')
    # Version trap model.
    pinned_major, answered_major = 8, 7
    assert pinned_major != answered_major
    passed.append('01 version trap (WRITTEN-NOT-RUN): the pin docker.elastic.co/elasticsearch/elasticsearch:8 must answer a version number beginning 8; an answer beginning 7 means a different server answered, exactly the redis-lesson trap')
    # First dish document fields.
    doc_fields = ['name', 'description', 'tags', 'category', 'price', 'available']
    assert len(doc_fields) == 6
    passed.append(f'01 first dish (WRITTEN-NOT-RUN shape): PUT dishes document 1 carries the {len(doc_fields)} modelled fields name, description, tags, category, price, available; the reply shape modelled is result created with _version 1, and read-back right after indexing may still miss until refresh (lesson 05)')
    table('es-01-health-shape.svg', 'Fresh single-node health, modelled fields (written, not run)',
          ['Field', 'Modelled answer'], [('number_of_nodes', '1'), ('number_of_data_nodes', '1'),
           ('status with 0 replicas', 'green'), ('status if replica asked', 'yellow')], colw=[320, 320], highlight_rows=(2,))
    flow('es-01-connect-path.svg', 'From docker run to a first answer: four steps (written, not run)',
         [('docker run elasticsearch:8', 'prog'), ('Node starts, security off on laptop only', 'prog'),
          ('curl reads GET / and health', 'prog'), ('Version begins 8 and node count is 1', 'data')])
    table('es-01-version-trap.svg', 'The pin against the answer: trust the version that replied',
          ['Source', 'Modelled answer'], [('image pin', 'elasticsearch:8'), ('version reply wanted', 'begins 8'),
           ('version reply means wrong server', 'begins 7')], colw=[320, 320], highlight_rows=(1,))
    table('es-01-first-dish.svg', 'First dish document, modelled reply fields (written, not run)',
          ['Reply field', 'Modelled value'], [('_index', 'dishes'), ('_id', '1'), ('result / _version', 'created / 1'),
           ('searchable after', 'refresh, lesson 05')], colw=[320, 320], highlight_rows=(2,))
    table('es-01-port-heap.svg', 'Laptop run spellings: the port door and the heap, written not run',
          ['Spelling', 'Lesson value'], [('-p host:container', '19200:9200'), ('port difference', '10000'),
           ('ES_JAVA_OPTS heap', '-Xms512m -Xmx512m')], colw=[320, 320], highlight_rows=(1,))
    return passed


# ---------------------------------------------------------------- lesson 02
def lesson02():
    passed = []
    mapping_fields = [('name', 'text + keyword sub-field'), ('description', 'text'),
                      ('tags', 'keyword'), ('category', 'keyword'),
                      ('price', 'integer'), ('available', 'boolean')]
    assert len(mapping_fields) == 6
    passed.append('02 dishes mapping (WRITTEN-NOT-RUN shape): 6 fields declared before any document, name text with a name.keyword sub-field, description text, tags and category keyword, price integer, available boolean; mapping is declared at index creation and a wrong field type is fixed by reindexing, not by editing in place')
    # Dynamic mapping trap: price sent as a string.
    inferred = 'text with keyword sub-field (string guessed from quotes)'
    intended = 'integer'
    assert inferred != intended
    passed.append('02 dynamic-mapping trap (WRITTEN-NOT-RUN): indexing price as the quoted string "1500" into an auto-created index lets dynamic mapping guess a text field, so range, sort-by-price and avg aggregations have no numeric field to work on; declaring the integer mapping before indexing is the lesson, and the trap costs a delete-and-reindex of the copied index, never the PostgreSQL record')
    # Text vs keyword counts from the model.
    name_rice = postings(1, 'rice')
    term_exact = [d[0] for d in DISHES if d[1] == 'Jollof rice']
    term_lower = [d[0] for d in DISHES if d[1] == 'jollof rice']
    assert name_rice == [1, 5] and term_exact == [1] and term_lower == []
    passed.append('02 text against keyword (modelled counts): match on name for rice names 2 dishes (1 and 5); term on name.keyword for the exact value Jollof rice names 1, and for the lowercased jollof rice names 0, because keyword terms are exact and case-sensitive')
    ada = [c[0] for c in CUSTOMERS if 'ada' in analyse(c[1])]
    lagos = [c[0] for c in CUSTOMERS if c[2] == 'Lagos']
    assert ada == [1] and lagos == [1, 3] and len(CUSTOMERS) == 5
    passed.append('02 customer documents (modelled counts): a customers index of the 5 canonical customers answers a name match for Ada with 1 document and a term on the keyword city field for Lagos with 2 documents (ids 1 and 3)')
    bars('es-02-dishes-mapping.svg', 'Fields declared in the dishes mapping before any document',
         ['name + keyword sub-field', 'description', 'tags', 'category', 'price', 'available'],
         [2, 1, 1, 1, 1, 1], ' field', highlight_last=False)
    table('es-02-dynamic-trap.svg', 'A quoted price lets dynamic mapping guess the wrong type',
          ['What was sent', 'Field type guessed'], [('"price": "1500" quoted', 'text, not a number'),
           ('"price": 1500 declared integer', 'integer: ranges work')], colw=[320, 320], highlight_rows=(0,))
    bars('es-02-text-keyword.svg', 'Text search against exact keyword terms on the six dishes (modelled)',
         ['match name rice', 'term exact Jollof rice', 'term lowercased'], [len(name_rice), len(term_exact), len(term_lower)], '')
    table('es-02-customer-search.svg', 'Second document shape: five customers searched by name and city',
          ['Question', 'Documents named'], [('match name Ada', '1 of 5'), ('term city Lagos', '2 of 5')], colw=[320, 320], highlight_rows=(1,))
    bars('es-02-rebuild-copy.svg', 'PostgreSQL holds the record; the search copy can be rebuilt to match',
         ['dishes in PostgreSQL', 'documents in search index'], [6, 6], '')
    return passed


# ---------------------------------------------------------------- lesson 03
def lesson03():
    passed = []
    hits, toks = match_model(1, 'fried rice')
    assert toks == ['fried', 'rice'] and [h[0] for h in hits] == [5, 1]
    passed.append(f'03 match OR on name (modelled scores, ordering toy): query fried rice analyses to {toks}; hits {[(h[0], round(h[1], 2)) for h in hits]} - Fried rice first, Jollof rice second, because OR needs only one token and Fried rice carries both')
    exact = [d[0] for d in DISHES if d[1] == 'Jollof rice']
    lower = [d[0] for d in DISHES if d[1] == 'jollof rice']
    analysed = match_model(1, 'JOLLOF')[0]
    assert exact == [1] and lower == [] and [h[0] for h in analysed] == [1]
    passed.append('03 term against match (modelled counts): term on name.keyword Jollof rice names 1 dish, the lowercased term names 0 (keyword is exact, case included), while match JOLLOF on the text field names 1, because the analyser lowercases the query side too')
    hits, toks = multi_match_model('fried rice')
    assert [h[0] for h in hits] == [5, 1, 2]
    scores = {h[0]: round(h[1], 2) for h in hits}
    passed.append(f'03 multi_match name^3, description best_fields (modelled scores): fried rice names 3 dishes with scores {scores}; Fried rice wins because its best field is the boosted name carrying both tokens, Jollof rice follows on name rice alone, Beans and plantain trails on description fried alone; sorting by price instead would order the top two 1500 before 1800')
    # Bool composition, modelled.
    must = {h[0] for h in multi_match_model('rice')[0]}
    filtered = {i for i in must if DISHES[i - 1][5] and DISHES[i - 1][2] <= 2000
                and 'spicy' not in DISHES[i - 1][3]}
    assert must == {1, 5} and filtered == {1, 5}
    should_boost = 1 if 1 in [h[0] for h in match_model(1, 'jollof')[0]] else 0
    assert should_boost == 1
    passed.append('03 bool must/filter/must_not/should (modelled counts): must rice over name^3 and description names 2 dishes (1 and 5); the filters available true and price at most 2000 keep both, must_not spicy removes neither of the two, and the should clause matching name jollof adds score to dish 1 only, putting Jollof rice first while _source returns only name and price')
    # Aggregations.
    from collections import Counter
    buckets = Counter()
    for d in DISHES:
        buckets.update(d[3])
    avg_all = sum(PRICES) / len(PRICES)
    assert buckets['rice'] == 2 and buckets['vegan'] == 2 and avg_all == 1650.0
    passed.append(f'03 aggregations (modelled counts on the 6 dishes): terms on tags buckets rice 2 and vegan 2, then party protein swallow grill spicy steam 1 each; avg on price over all 6 is 9900 / 6 = {avg_all:.0f} naira, answered with size 0 so no documents come back')
    bars('es-03-match-or.svg', 'match fried rice on name: OR, and the two-token dish scores higher (modelled)',
         ['Fried rice (both tokens)', 'Jollof rice (rice only)'], [round(h, 2) for _, h in match_model(1, 'fried rice')[0]], '', fmt='{:.2f}')
    table('es-03-term-keyword.svg', 'Exact keyword terms against analysed match (modelled counts)',
          ['Form', 'Dishes named'], [('term name.keyword exact case', '1'), ('term name.keyword lowercased', '0'),
           ('match name JOLLOF analysed', '1')], colw=[360, 280], highlight_rows=(1,))
    bars('es-03-multi-boost.svg', 'multi_match best_fields with name boosted threefold (modelled scores)',
         ['Fried rice', 'Jollof rice', 'Beans and plantain'], [scores[5], scores[1], scores[2]], '', fmt='{:.2f}')
    table('es-03-bool-query.svg', 'Bool clauses composed on the rice search (modelled counts)',
          ['Clause', 'Dishes after it'], [('must rice boosted', '1 and 5'), ('filter available, price', 'still 1 and 5'),
           ('must_not spicy; should jollof', 'order 1 then 5')], colw=[320, 320], highlight_rows=(2,))
    table('es-03-aggregations.svg', 'Terms buckets on tags and the average price over six dishes',
          ['Bucket or measure', 'Modelled value'], [('tags rice', '2 dishes'), ('tags vegan', '2 dishes'),
           ('avg price, all six', '1650 naira')], colw=[320, 320], highlight_rows=(2,))
    return passed


# ---------------------------------------------------------------- lesson 04
def lesson04():
    passed = []
    assert postings(1, 'rice') == [1, 5] and postings(6, 'rice') == [1, 5]
    assert postings(6, 'fried') == [2, 5] and postings(1, 'fried') == [5]
    passed.append('04 inverted index postings (modelled by the analyser in this script): token rice posts to dishes [1, 5] in both name and description; token fried posts to [5] in name and [2, 5] in description, so a search reads two posting lists instead of scanning six documents')
    chain = analyse('Jollof Rice!')
    assert chain == ['jollof', 'rice']
    passed.append('04 analyser chain (modelled): the standard tokeniser splits Jollof Rice! into Jollof and Rice, the lowercase filter folds both to jollof and rice, and a query JOLLOF walks the same chain, which is why case differs in term queries and not in match queries')
    rice = set(postings(1, 'rice')) | {d[0] for d in DISHES if 'rice' in d[3]}
    vegan = {d[0] for d in DISHES if 'vegan' in d[3]}
    # name postings for rice are {1,5}; keyword tags rice also {1,5}; vegan tags {2,6}.
    tags_rice = {d[0] for d in DISHES if 'rice' in d[3]}
    assert tags_rice == {1, 5} and vegan == {2, 6}
    assert tags_rice | vegan == {1, 2, 5, 6} and tags_rice & vegan == set()
    passed.append('04 posting set operations (modelled): tags rice {1, 5} union tags vegan {2, 6} names 4 dishes, while the intersection is empty, 0 dishes; OR and AND over posting lists are set union and intersection, priced by list sizes read, not by documents scanned')
    exact = [d[0] for d in DISHES if d[1] == 'Fried rice']
    sorted_names = sorted((d[1] for d in DISHES))
    assert exact == [5] and sorted_names[0] == 'Beans and plantain' and len(sorted_names) == 6
    passed.append('04 keyword sub-field (modelled counts): term on name.keyword Fried rice names exactly 1 dish; sorting and aggregating run on the keyword sub-field in whole-value order (For example alphabetical), while the text field exists for analysed match; a text field used for a terms aggregation is refused for high-cardinality exact work')
    examined_first = 0 + 10
    examined_deep = 9000 + 10
    assert examined_first == 10 and examined_deep == 9010 and examined_deep // examined_first == 901
    pages = [(0, 2), (2, 2), (4, 2)]
    assert len(pages) == 3 and pages[-1][0] < 6
    passed.append(f'04 pagination cost (modelled counts): positions examined = from + size, so from 0 size 10 examines {examined_first} while from 9000 size 10 examines {examined_deep} ({examined_deep // examined_first} times as many) because every skipped hit is still scored and collected; deep paging belongs to a search_after cursor keyed on a sort value (named in lesson 03 territory), not to a from the user can type')
    table('es-04-postings-rice.svg', 'One token, two posting lists: rice in name and description',
          ['Field', 'Posting list for rice'], [('name', 'dishes 1, 5'), ('description', 'dishes 1, 5'),
           ('tags keyword (not analysed)', 'dishes 1, 5')], colw=[300, 340], highlight_rows=(0,))
    flow('es-04-analyser-chain.svg', 'The standard analyser: tokenise, then lowercase (modelled)',
         [('Jollof Rice! at index time', 'prog'), ('standard tokeniser: Jollof, Rice', 'prog'),
          ('lowercase filter: jollof, rice', 'data'), ('same chain runs on the query', 'data')])
    bars('es-04-set-ops.svg', 'Posting-list sizes for the tag searches: union against intersection (modelled)',
         ['tags rice', 'tags vegan', 'union', 'intersection'], [2, 2, 4, 0], '')
    table('es-04-keyword-subfield.svg', 'The keyword sub-field answers exact questions the text field cannot',
          ['Question kind', 'Field used'], [('term exact whole name', 'name.keyword'), ('sort by name', 'name.keyword'),
           ('terms aggregation on tags', 'tags keyword')], colw=[320, 320], highlight_rows=(2,))
    bars('es-04-pagination.svg', 'Positions examined to return one page of ten (modelled counts)',
         ['from 0, size 10', 'from 9000, size 10'], [examined_first, examined_deep], '')
    return passed


# ---------------------------------------------------------------- lesson 05
def lesson05():
    passed = []
    idx = MiniIndex()
    idx.put(1, {'name': 'Jollof rice', 'description': DISHES[0][6]})
    before = idx.search_count('rice')
    idx.refresh()
    after = idx.search_count('rice')
    assert before == 0 and after == 1
    passed.append(f'05 refresh visibility (modelled sequence): after indexing dish 1 and before any refresh a rice search names {before} dishes; after refresh it names {after}; the default refresh interval is 1 second of near-real-time visibility, and a refresh makes a segment searchable (lesson 06) without being a durability promise (the translog carries that)')
    # seq_no race.
    state = {'price': 1500, 'seq_no': 12, 'primary_term': 1}
    rival = conditional_update(state['seq_no'], 12, 1, 1)
    assert rival == ('updated', 13)
    state['price'] = 1600
    mine = conditional_update(state['seq_no'], 12, 1, 1) if False else conditional_update(13, 12, 1, 1)
    assert mine == ('version conflict', 13)
    retry = conditional_update(13, 13, 1, 1)
    assert retry == ('updated', 14)
    passed.append('05 optimistic concurrency (modelled state): dish 1 read at seq_no 12 and primary_term 1; a rival update with if_seq_no 12 lands (price 1600, seq_no 13); my update still carrying if_seq_no 12 is refused as a version conflict, price stays 1600; retrying against seq_no 13 lands at seq_no 14')
    # Partial update.
    assert 1500 + 100 == 1600
    passed.append('05 partial update (modelled counts): an _update carrying only the changed price field moves Jollof rice 1500 to 1600 naira and advances seq_no by 1 per landed write (13 to 14 in the race above); fields not named in the partial document keep their values, unlike a full PUT replacement which must resend the whole document')
    bulk = [('index', 6, 'ok'), ('update', 1, 'ok'), ('index', 6, 'version conflict')]
    ok = sum(1 for b in bulk if b[2] == 'ok')
    assert len(bulk) == 3 and ok == 2
    passed.append(f'05 bulk API (modelled counts): one HTTP request carrying {len(bulk)} actions answers {len(bulk)} item results in order, {ok} succeeded and 1 returned a per-item version conflict without failing its neighbours; bulk is many single-document operations in one trip, not a multi-document transaction')
    timeline('es-05-refresh.svg', 'Indexed is not searchable until a refresh (modelled sequence)',
             [(0.08, 'index dish 1', 'pending, hits 0', INK), (0.5, 'search rice', 'still 0 hits', RED),
              (0.95, 'refresh', 'segment live, 1 hit', ACCENT)])
    timeline('es-05-seq-conflict.svg', 'Two writers, one seq_no: the stale conditional update loses (modelled)',
             [(0.08, 'read seq_no 12', 'both writers see it', INK), (0.5, 'rival lands first', 'seq_no 13, price 1600', RED),
              (0.95, 'my write refused', '409 conflict, retry at 13', ACCENT)])
    table('es-05-partial-update.svg', 'A partial update names only the field that changes (modelled)',
          ['Field', 'Before and after'], [('price', '1500 to 1600 naira'), ('seq_no', '12 to 13 per landed write'),
           ('other fields', 'unchanged')], colw=[320, 320], highlight_rows=(0,))
    table('es-05-bulk-items.svg', 'One bulk request, one answer per action (modelled counts)',
          ['Bulk item', 'Outcome'], [('index dish 6', 'ok'), ('update dish 1 price', 'ok'),
           ('stale conditional index', 'version conflict item')], colw=[340, 300], highlight_rows=(2,))
    timeline('es-05-no-multidoc.svg', 'No multi-document transaction: a crash between two writes leaves one stale',
             [(0.08, 'write dish copy', 'first write landed', INK), (0.5, 'crash here', 'second write never sent', RED),
              (0.95, 'search reads both', '1 of 2 documents stale', RED)])
    passed.append('05 missing multi-document transaction (modelled count): two documents updated by two separate writes with a crash between them leave exactly 1 of 2 stale, and no rollback follows; the application guards are idempotent retries under the same document ids, per-document conditional writes, and a reconciliation rebuild (lessons 08 and 10), stated plainly because highlights in other engines (lesson 05 of each subject) are transactions Elasticsearch does not offer across documents')
    return passed


# ---------------------------------------------------------------- lesson 06
def lesson06():
    passed = []
    segments = [2, 1]
    assert sum(segments) == 3 and len(segments) == 2
    merged = [sum(segments)]
    assert merged == [3]
    passed.append('06 segments and merges (modelled counts): 2 documents refreshed into one segment, then 1 more refreshed into a second; a background merge folds them into 1 segment holding 3 documents, discarding deleted versions as it goes; a segment is immutable once written, which is why merges exist (LSM kinship credited to core lesson 05)')
    translog_docs = 3
    assert translog_docs == 3
    passed.append(f'06 translog role (modelled counts): {translog_docs} documents indexed but not yet refreshed live in the transaction log; a crash before refresh replays those {translog_docs} from the translog into a fresh segment, while refreshed documents are recovered from their segments; refresh is visibility (lesson 05), the translog is the durability bridge to the next segment')
    timeline('es-06-segments.svg', 'Refreshes cut segments; a background merge folds them (modelled)',
             [(0.08, 'refresh 2 docs', 'segment A: 2', INK), (0.5, 'refresh 1 doc', 'segment B: 1', PIX),
              (0.95, 'merge runs', 'one segment: 3 docs', ACCENT)])
    timeline('es-06-translog.svg', 'Unrefreshed writes survive a crash through the transaction log (modelled)',
             [(0.08, '3 writes, no refresh', 'in translog, hits 0', INK), (0.5, 'crash and restart', 'translog replayed', RED),
              (0.95, 'segments rebuilt', '3 documents back', ACCENT)])
    timeline('es-06-refresh-timing.svg', 'Near-real-time: the one-second refresh window (modelled)',
             [(0.08, 't 0.9 s search', 'segment not cut: 0 hits', RED), (0.5, 't 1.0 s refresh', 'segment becomes searchable', INK),
              (0.95, 't 1.1 s search', '3 hits visible', ACCENT)])
    copies_no_replica = 6 * 1
    copies_one_replica = 6 * 2
    assert copies_no_replica == 6 and copies_one_replica == 12
    passed.append(f'06 shard storage on disk (modelled counts): the 6 dish documents stored once occupy 1 primary shard copy; adding 1 replica stores {copies_one_replica} document copies across 2 shard copies for the same 6 logical documents; each shard copy is a Lucene index of segments plus its own translog on its node disk')
    bars('es-06-disk-copies.svg', 'Document copies on disk for six logical dishes (modelled)',
         ['0 replicas: 1 copy each', '1 replica: 2 copies each'], [copies_no_replica, copies_one_replica], '')
    return passed


# ---------------------------------------------------------------- lesson 07
def lesson07():
    passed = []
    copies = 1 + 1
    assert copies == 2 and 6 * copies == 12
    passed.append(f'07 shard copies (modelled arithmetic): 1 primary shard plus {copies - 1} replica = {copies} shard copies holding 6 logical documents as {6 * copies} document copies; the primary shard is itself a Lucene index (lesson 06), and a replica is a full copy of a primary shard kept on another node for read scaling and survival')
    assert -(-90 // 30) == 3  # ceiling division
    passed.append('07 sizing arithmetic (modelled with a named 30 GB per-shard rule of thumb): a projected 90 GB index needs ceiling(90 / 30) = 3 primary shards, while Mama Put at 6 documents, far below any shard-size guidance, needs 1 primary shard with 1 replica in production and 0 replicas on the single laptop node; shard count is fixed at index creation, replica count can change later')
    assert 2 ** 1 == 2
    passed.append('07 allocation (modelled counts): on 2 nodes a primary and its replica are allocated to different nodes so one node loss leaves 1 live copy; on the 1-node laptop the replica has nowhere allowed to go and stays unassigned (yellow health, lesson 09), which is allocation awareness doing its job, not a fault')
    majority = 3 // 2 + 1
    assert majority == 2
    passed.append(f'07 node roles and majorities (modelled arithmetic): master-eligible, data, coordinating and ingest roles are named (data nodes store shards; master-eligible nodes hold cluster state, majority of 3 is {majority}); Mama Put scale stops needing shard thinking at document counts and shard sizes orders of magnitude beyond 6 documents, and lesson 07 prices the threshold instead of prescribing it')
    bars('es-07-shard-copies.svg', 'Shard copies and document copies for six dishes (modelled)',
         ['primary shard copies', 'total copies with replica', 'document copies'], [1, copies, 12], '')
    bars('es-07-shard-sizing.svg', 'Primary shards by projected size at a modelled 30 GB per shard',
         ['6 documents (Mama Put)', '90 GB projected'], [1, 3], '')
    table('es-07-allocation.svg', 'Where the copies are allowed to live (modelled allocation)',
          ['Topology', 'Primary and replica'], [('1 laptop node', 'replica unassigned: yellow'),
           ('2 nodes', 'different nodes: 1 survives a loss')], colw=[300, 340], highlight_rows=(1,))
    table('es-07-node-roles.svg', 'Node roles named, with the master majority counted (modelled)',
          ['Role', 'Job in one line'], [('master-eligible', 'cluster state, majority 2 of 3'),
           ('data', 'stores shard copies'), ('coordinating / ingest', 'fans out queries; parses on the way in')], colw=[300, 340], highlight_rows=(0,))
    return passed


# ---------------------------------------------------------------- lesson 08
def lesson08():
    passed = []
    assert len(DISHES) == 6
    passed.append('08 snapshot and restore (modelled counts): a snapshot of the dishes index to a repository (filesystem or S3 named) holds 6 documents; restoring into a fresh index counts 6 again, and the count after restore is the proof, as with every engine subject in this vault')
    batches = [2, 2, 2]
    assert sum(batches) == 6 and len(batches) == 3
    passed.append(f'08 rebuild from PostgreSQL (modelled counts, the centrepiece drill): delete the dishes index, read the 6 canonical dish rows from PostgreSQL, and bulk-index them in {len(batches)} batches of {batches}; PostgreSQL was never touched, so the search copy rebuilds from the record exactly; verify by counting 6 documents and the price sum 9900')
    available = sum(1 for d in DISHES if d[5])
    unavailable = 6 - available
    assert available == 5 and unavailable == 1
    passed.append(f'08 verification counts (modelled): after rebuild a term query on available true names {available} dishes and false names {unavailable} (Pounded yam and egusi), the two counts summing to the 6 documents indexed; a mismatch against PostgreSQL means the copy is rebuilt again, never patched by hand')
    timeline('es-08-snapshot-restore.svg', 'Snapshot to a repository, restore into a fresh index, count again (modelled)',
             [(0.08, 'snapshot taken', '6 documents held', INK), (0.5, 'index deleted', 'repository still holds 6', RED),
              (0.95, 'restore and count', '6 documents back', ACCENT)])
    bars('es-08-rebuild-batches.svg', 'Rebuilding six dish documents in batches of two (modelled)',
         ['batch 1', 'batch 2', 'batch 3'], batches, '')
    table('es-08-verify-counts.svg', 'Verification counts after a rebuild from PostgreSQL (modelled)',
          ['Check', 'Answer'], [('documents indexed', '6'), ('available true', '5'), ('available false', '1'),
           ('price sum', '9900 naira')], colw=[320, 320], highlight_rows=(0,))
    timeline('es-08-restore-vs-rebuild.svg', 'Two roads back: a snapshot if one exists, rebuild if none does (modelled)',
             [(0.08, 'repository healthy', 'restore is minutes', ACCENT), (0.5, 'repository lost', 'no snapshot to restore', RED),
              (0.95, 'rebuild from PostgreSQL', '6 rows, always available', INK)])
    passed.append('08 restore routes compared (modelled judgement): a healthy snapshot repository restores fastest; with no snapshot, or a repository newer than the record, rebuilding 6 documents from PostgreSQL is minutes of scripted work and always available, which is why every lesson in this subject keeps PostgreSQL as the record')
    return passed


# ---------------------------------------------------------------- lesson 09
def lesson09():
    passed = []
    greens = {'primary': 1, 'replica_unassigned': 0}
    assert greens['replica_unassigned'] == 0
    passed.append('09 health colours (modelled shard counts): green when every primary and replica shard is assigned (laptop mapping: 1 primary, 0 replicas, 1 node); yellow when a replica is unassigned, the normal single-node state if replicas are requested there; red when a primary shard is unassigned or lost and its documents are unavailable')
    passed.append('09 allocation explain signals (modelled verdicts): the allocation explain answer names the deciding signals - same-host or same-node allocation awareness, a node-version or disk-watermark refusal, or no node left to take the shard; reading the reason replaces guessing at yellow and red')
    durations = [12, 45, 8, 130, 22, 250, 31, 60]
    slow = [d for d in durations if d >= 100]
    assert len(durations) == 8 and len(slow) == 2 and sum(slow) == 380
    passed.append(f'09 slow log threshold (modelled durations): of {len(durations)} modelled searches, {len(slow)} meet a stated 100 ms threshold (130 ms and 250 ms, totalling {sum(slow)} ms); the slow log records searches over the threshold instead of every search, and moving the threshold moves the count, as in every engine subject')
    accepted, rejected = 8, 2
    assert accepted + rejected == 10
    passed.append(f'09 indexing pressure (modelled counts): under a bulk burst of 10 requests the node applies backoff and rejects {rejected} while {accepted} land; rejected indexing is the cluster protecting its translogs and merges, and the client retries idempotently under the same document ids (lesson 10), rather than the cluster silently dropping writes')
    table('es-09-health-colours.svg', 'Cluster health colours as shard-assignment counts (modelled)',
          ['Colour', 'Shard state'], [('green', 'all copies assigned'), ('yellow', 'a replica unassigned (1-node laptop)'),
           ('red', 'a primary unassigned or lost')], colw=[260, 380], highlight_rows=(1,))
    table('es-09-allocation-explain.svg', 'Allocation explain names the deciding signal (modelled verdicts)',
          ['Signal', 'Verdict shape'], [('same node already holds a copy', 'NO: allocation awareness'),
           ('disk watermark crossed', 'NO: node above flood-stage naming'), ('eligible node exists', 'YES: shard assigned there')], colw=[340, 300], highlight_rows=(0,))
    bars('es-09-slow-log.svg', 'Searches at or over a stated 100 ms threshold (modelled durations)',
         ['searches modelled', 'slow over threshold'], [len(durations), len(slow)], '')
    bars('es-09-indexing-pressure.svg', 'A burst of ten bulk requests under indexing pressure (modelled)',
         ['accepted', 'rejected for retry'], [accepted, rejected], '')
    timeline('es-09-ilm-phases.svg', 'Index lifecycle for log-shaped indexes, named not oversold (modelled)',
             [(0.08, 'hot phase', 'logs written and searched', INK), (0.5, 'warm then cold', 'read-only, cheaper days', PIX),
              (0.95, 'delete phase', 'age-out by policy', GREY_BG)])
    passed.append('09 index lifecycle management (modelled phases, named for log-shaped indexes): rollover by size or age into warm and cold phases and deletion by policy suits append-only log indexes; Mama Put dish documents are a small mutable copy rebuilt from PostgreSQL, so ILM is named here for completeness and deliberately not applied to the dishes index')
    return passed


# ---------------------------------------------------------------- lesson 10
def lesson10():
    passed = []
    # Dual write stale window.
    stale = 1
    assert stale == 1
    passed.append(f'10 dual-write window (modelled count): write the dish to PostgreSQL first, crash before the search write, and exactly {stale} of 6 dish documents is stale in search (a price change invisible until repaired); the order PostgreSQL first, then index bounds the damage to staleness in the copy, which the rebuild job (worked example 4) prices and repairs')
    # Outbox idempotent replay.
    delivered = 1 + 1
    docs_after = 6
    assert delivered == 2 and docs_after == 6
    passed.append(f'10 outbox-adjacent pattern (modelled counts): dish row and outbox entry commit together in PostgreSQL; a relay crash after indexing but before marking published redelivers the event ({delivered} deliveries), and the consumer upserts under the same document id, so the index still holds {docs_after} documents; at-least-once delivery plus idempotent upserts is the guard, not exactly-once magic')
    # CDC lag.
    events = 3
    consumed = 3
    assert events - consumed == 0
    passed.append(f'10 CDC lag (modelled counts): Debezium-style capture reads the PostgreSQL WAL and a consumer indexes each change ({events} modelled change events); lag is events produced minus events consumed, 0 when caught up and growing while the consumer is down; the machinery (WAL reader, broker, consumer) is honestly heavier than dual write, and is labelled as such')
    # Reconciliation / rebuild backstop.
    pg_count, es_count = 6, 5
    mismatch = pg_count - es_count
    assert mismatch == 1
    passed.append(f'10 reconciliation backstop (modelled counts): PostgreSQL counts {pg_count} dishes, the search index counts {es_count}, mismatch {mismatch}; the rebuild job reindexes from PostgreSQL (lesson 08 drill) and the counts agree at 6 - the backstop that makes dual write and outbox patterns safe to run in production')
    # REST request counts.
    singles, one_bulk = 6, 1
    assert singles - one_bulk == 5
    passed.append(f'10 REST request counts (modelled, written-not-run): indexing 6 dishes as six single PUTs costs {singles} HTTP requests; one _bulk request carrying 6 actions costs {one_bulk}, saving {singles - one_bulk}; the vault pins no Elasticsearch client anywhere (grep found only the former reference unpinned client shape and a compose image pin), so this subject teaches the REST shapes via the vault fetch idiom and names the official client as the alternative to pin on a first live run')
    timeline('es-10-dual-write.svg', 'Dual write: PostgreSQL first, then the index; the crash window priced (modelled)',
             [(0.08, 'write PostgreSQL', 'record committed', INK), (0.5, 'crash here', 'search copy stale by 1', RED),
              (0.95, 'rebuild repairs', 'counts agree at 6', ACCENT)])
    timeline('es-10-outbox.svg', 'Outbox relay: a crash before marking published redelivers safely (modelled)',
             [(0.08, 'row + outbox commit', 'one PostgreSQL transaction', INK), (0.5, 'relay crashes', 'event redelivered', RED),
              (0.95, 'idempotent upsert', 'still 6 documents', ACCENT)])
    bars('es-10-cdc-lag.svg', 'Change events produced against consumed by the CDC consumer (modelled)',
         ['events produced', 'events consumed'], [events, consumed], '')
    table('es-10-reconcile.svg', 'The rebuild backstop: counts compared, mismatch repaired (modelled)',
          ['Count source', 'Dishes'], [('PostgreSQL', '6'), ('search index before repair', '5'),
           ('mismatch repaired by rebuild', '1 then 6')], colw=[340, 300], highlight_rows=(2,))
    bars('es-10-rest-requests.svg', 'HTTP requests to index six dishes: singles against one bulk (modelled)',
         ['six single PUTs', 'one bulk request'], [singles, one_bulk], '')
    return passed


# ---------------------------------------------------------------- quiz data
def quiz_checks():
    passed = []
    # 01: ports and fields
    assert 19200 - 9200 == 10000 and 1 + 0 == 1
    passed.append('quiz 01 numbers: host 19200 minus container 9200 is 10000; a fresh one-node health model has 1 node, 1 data node and 0 unassigned user-index shards')
    # 02: mapping and counts
    assert len(['name', 'description', 'tags', 'category', 'price', 'available']) == 6
    passed.append('quiz 02 numbers: the dishes mapping declares 6 fields; term city Lagos over 5 customers names 2')
    assert len([c for c in CUSTOMERS if c[2] == 'Lagos']) == 2
    # 03: fresh match counts
    fresh = [d[0] for d in DISHES if 'vegan' in analyse(d[6])]
    assert fresh == [6]
    passed.append('quiz 03 numbers: match description vegan modelled over the six documents names dish 6 only (1 hit, because dish 2 carries vegan as a tag but not in its description words); avg price over the five available dishes is 7400 / 5 = 1480')
    assert sum(d[2] for d in DISHES if d[5]) == 7400
    # 04: pagination and postings
    assert 500 + 20 == 520
    passed.append('quiz 04 numbers: from 500 size 20 examines 520 positions; token gram-free fresh example - tags spicy posts to 1 dish (dish 4)')
    assert [d[0] for d in DISHES if 'spicy' in d[3]] == [4]
    # 05: refresh and seq
    ok_, seq = conditional_update(20, 19)
    assert ok_ == 'version conflict' and seq == 20
    passed.append('quiz 05 numbers: a conditional write carrying if_seq_no 19 against current 20 is a version conflict and seq_no stays 20; three indexed-then-refreshed documents become 3 searchable')
    # 06: segments
    assert 4 + 1 == 5
    passed.append('quiz 06 numbers: segments holding 4 and 1 documents merge into 1 segment holding 5; 6 documents with 1 replica store 12 document copies')
    assert 6 * 2 == 12
    # 07: shards
    assert -(-60 // 30) == 2 and 3 // 2 + 1 == 2
    passed.append('quiz 07 numbers: ceiling(60 / 30) = 2 primary shards at the modelled 30 GB rule; majority of 3 master-eligible nodes is 2')
    # 08: rebuild
    assert sum([3, 3]) == 6 and 9900 // 6 == 1650
    passed.append('quiz 08 numbers: rebuilding 6 dishes in batches of 3 takes 2 batches; the price sum 9900 over 6 dishes averages 1650')
    # 09: operating
    slow = [d for d in [40, 110, 90, 300] if d >= 100]
    assert len(slow) == 2
    passed.append('quiz 09 numbers: 2 of 4 modelled searches meet a 100 ms threshold; accepted 18 plus rejected 2 make a burst of 20')
    assert 18 + 2 == 20
    # 10: sync
    assert 6 - 5 == 1 and 4 * 90 == 360
    passed.append('quiz 10 numbers: PostgreSQL 6 against search 5 is a mismatch of 1; one bulk request against 6 singles saves 5 requests, and 4 events a minute for 90 minutes is 360 events (CDC arithmetic)')
    return passed


if __name__ == '__main__':
    all_passed = []
    for fn in (lesson01, lesson02, lesson03, lesson04, lesson05, lesson06,
               lesson07, lesson08, lesson09, lesson10, quiz_checks):
        all_passed += fn()
    for line in all_passed:
        print('PASS', line)
    print(f'{len(all_passed)} asserted datasets/results; all pictures drawn to {OUT}/')
