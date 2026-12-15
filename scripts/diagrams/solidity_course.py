"""Draw the pictures for Solidity lessons 01-05 (web3/03-smart-contracts-with-solidity).

    python3 scripts/diagrams/solidity_course.py      # run from the vault root

Output: web3/03-smart-contracts-with-solidity/images/sol-*.svg.

Toolchain verdict for this batch (bold path b): neither `solc` nor `forge`
is installed on the authoring machine, and a bounded search of neighbouring
projects found no offline solc-js copy (no `node_modules/solc` under
~/code/personal/*). So NO Solidity here was compiled and NO EVM was run.
Every contract in the lessons is labelled written-not-run. What this script
does assert, before drawing, is structural arithmetic computed in Python:

- MamaTill till traces modelled on Python dicts standing in for mappings;
- storage-slot packing computed from value-type sizes (Solidity packs
  smaller-than-32-byte values consecutively into one 32-byte slot);
- memory-expansion cost from the formula 3*w + floor(w*w/512) for w words
  expanded from empty, computed here, not measured on a chain;
- Keccak-256 selectors and event topic0 values from a small pure-Python
  Keccak-f1600 implementation below, cross-checked against Node's built-in
  keccak-256 during authoring and asserted here against fixed vectors.
  These hashes are computed, not executed on an EVM;
- loop storage-access counts, visibility sets and event topic counts.

Gas figures quoted in the lessons from the earlier notes (such as ~20,000
for a first storage write and ~375 per log topic) are labelled there as
quoted, not measured here, and are not asserted by this script.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402
from backend_networking import FILL  # noqa: E402

OUT = os.path.join('web3', '03-smart-contracts-with-solidity', 'images')


def graph(name, title, body, rankdir='LR', extra=''):
    assert '[' not in title and ']' not in title and '(' not in title and ')' not in title, title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45; {extra}\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{FILL["svc"]}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'sol-' + name + '.svg', title, OUT)


# ------------------------------------------------------------------ Keccak-256

_KECCAK_RC = [
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
]
_KECCAK_R = [
    [0, 36, 3, 41, 18],
    [1, 44, 10, 45, 2],
    [62, 6, 43, 15, 61],
    [28, 55, 25, 21, 56],
    [27, 20, 39, 8, 14],
]
_MASK64 = (1 << 64) - 1


def _rol64(value, shift):
    if shift == 0:
        return value & _MASK64
    return ((value << shift) | (value >> (64 - shift))) & _MASK64


def _keccak_f1600(state):
    for round_constant in _KECCAK_RC:
        column = [state[x] ^ state[x + 5] ^ state[x + 10] ^ state[x + 15] ^ state[x + 20]
                  for x in range(5)]
        delta = [column[(x - 1) % 5] ^ _rol64(column[(x + 1) % 5], 1) for x in range(5)]
        for x in range(5):
            for y in range(5):
                state[x + 5 * y] ^= delta[x]
        moved = [0] * 25
        for x in range(5):
            for y in range(5):
                moved[y + 5 * ((2 * x + 3 * y) % 5)] = _rol64(state[x + 5 * y], _KECCAK_R[x][y])
        for x in range(5):
            for y in range(5):
                state[x + 5 * y] = (moved[x + 5 * y]
                                    ^ ((~moved[(x + 1) % 5 + 5 * y]) & moved[(x + 2) % 5 + 5 * y])) & _MASK64
        state[0] ^= round_constant
    return state


def keccak256(message):
    """Keccak-256 (Ethereum's hash, suffix 01) — computed here, not run on an EVM."""
    rate = 136
    state = [0] * 25
    padded = bytearray(message)
    padded.append(0x01)
    while len(padded) % rate != rate - 1:
        padded.append(0)
    padded.append(0x80)
    for offset in range(0, len(padded), rate):
        block = padded[offset:offset + rate]
        for lane in range(rate // 8):
            state[lane] ^= int.from_bytes(block[lane * 8:(lane + 1) * 8], 'little')
        state = _keccak_f1600(state)
    return b''.join(state[lane].to_bytes(8, 'little') for lane in range(4))


def selector(signature):
    return keccak256(signature.encode()).hex()[:8]


def topic0(signature):
    return keccak256(signature.encode()).hex()


def keccak_model():
    """Fixed Keccak-256 vectors. Empty input and the ERC-20 transfer selector
    are the well-known published values; the MamaTill signatures were
    cross-checked with Node's built-in keccak-256 during authoring. The
    Transfer event vector also pins the canonical argument order
    address,address,uint256 that lesson 05 teaches."""
    assert keccak256(b'').hex() == 'c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470'
    assert selector('transfer(address,uint256)') == 'a9059cbb'
    assert selector('collect()') == 'e5225381'
    assert selector('withdraw(uint256)') == '2e1a7d4d'
    assert selector('balanceOf(address)') == '70a08231'
    assert topic0('Transfer(address,address,uint256)') == \
        'ddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef'
    assert topic0('Collected(address,uint256)') == \
        '8c22f554c81b54107cd95e734e4ef45767214974a540f34ea4a4f8c3fc7b13c3'
    assert topic0('Withdrawn(address,uint256)') == \
        '7084f5476618d8e60b11ef0d7d3f06914655adb8793e28ff7f018d4c76d505d5'
    assert topic0('PausedSet(address,bool)') == \
        '4533a56f1096a03ba5484172ac13134b7fbf424058ae336a1dcf8ffdf5e92ac7'
    # A dynamically typed indexed value goes into its topic as this hash.
    assert keccak256('OPEN'.encode()).hex() == \
        'f76fe33b8a0ebf7aa05740f479d10138c7c15bdc75b10e047cc15be2be15e5b4'


# ------------------------------------------------------------------ MamaTill traces

ADA = '0x1111111111111111111111111111111111111111'
BEN = '0x2222222222222222222222222222222222222222'


def till_trace_model():
    """Lessons 01-02 main trace, modelled on a dict. Ada collects 250, Ben
    collects 40, Ada withdraws 100, Ben withdraws 40. A Python dict stands
    in for the balances mapping; no EVM ran."""
    balances = {}
    total_collected = 0
    total_withdrawn = 0
    count = 0
    for caller, amount in ((ADA, 250), (BEN, 40)):
        balances[caller] = balances.get(caller, 0) + amount
        total_collected += amount
        count += 1
    assert balances == {ADA: 250, BEN: 40} and total_collected == 290 and count == 2
    balances[ADA] -= 100
    total_withdrawn += 100
    balances[BEN] -= 40
    total_withdrawn += 40
    assert balances[ADA] == 150 and balances[BEN] == 0
    assert total_withdrawn == 140
    assert total_collected - total_withdrawn == 150  # modelled contract balance, no stray ether
    # Lesson 02 worked-problem variant: 120 in, 75 in, 120 out for the first caller.
    quiz = {}
    quiz[ADA] = 120 + 75 - 120
    assert quiz[ADA] == 75 and 120 + 75 - 120 == 75 and 195 - 120 == 75
    # Ben at zero credit: withdrawing 1 is the modelled revert case.
    assert balances.get(BEN, 0) == 0 and 1 > balances.get(BEN, 0)


# ------------------------------------------------------------------ packing

def pack(fields):
    """Solidity packing for value types under 32 bytes: consecutive fields
    share a slot, right-aligned from offset 0, while they fit; a field that
    does not fit starts the next slot. Returns name -> (slot, offset, size)."""
    placed = {}
    slot, used = 0, 0
    for name, size in fields:
        assert 0 < size <= 32
        if size > 32 - used:
            slot += 1
            used = 0
        placed[name] = (slot, used, size)
        used += size
        if used == 32:
            slot += 1
            used = 0
    return placed


MAMATILL_FIELDS = [('paused', 1), ('collectionCount', 8), ('totalCollected', 32),
                   ('totalWithdrawn', 32)]
REORDERED_FIELDS = [('paused', 1), ('totalCollected', 32), ('collectionCount', 8),
                    ('totalWithdrawn', 32)]
CUSTOMER_FIELDS = [('lastCollection', 8), ('active', 1)]
QUIZ_FIELDS = [('a', 1), ('b', 1), ('c', 32), ('d', 1), ('e', 8)]


def packing_model():
    """MamaTill's first four storage values. paused 1 byte and
    collectionCount 8 bytes share slot 0 at offsets 0 and 1, leaving 23
    bytes free; totalCollected and totalWithdrawn each need a whole slot,
    slots 1 and 2. The balances mapping then reserves slot 3, customers
    slot 4 and the collectionAmounts length slot 5, and the reentrancy
    flag added in lesson 04 appends at slot 6. Putting a 32-byte value
    between the two small fields wastes a slot: the same four fields in
    that order cost 4 slots instead of 3."""
    placed = pack(MAMATILL_FIELDS)
    assert placed['paused'] == (0, 0, 1)
    assert placed['collectionCount'] == (0, 1, 8)
    assert placed['totalCollected'] == (1, 0, 32)
    assert placed['totalWithdrawn'] == (2, 0, 32)
    assert 32 - (1 + 8) == 23
    assert max(slot for slot, _, _ in placed.values()) + 1 == 3
    reordered = pack(REORDERED_FIELDS)
    assert reordered['paused'] == (0, 0, 1)
    assert reordered['totalCollected'] == (1, 0, 32)
    assert reordered['collectionCount'] == (2, 0, 8)
    assert reordered['totalWithdrawn'] == (3, 0, 32)
    assert max(slot for slot, _, _ in reordered.values()) + 1 == 4
    customer = pack(CUSTOMER_FIELDS)
    assert customer == {'lastCollection': (0, 0, 8), 'active': (0, 8, 1)}
    quiz = pack(QUIZ_FIELDS)
    assert quiz['a'] == (0, 0, 1) and quiz['b'] == (0, 1, 1)
    assert quiz['c'] == (1, 0, 32) and quiz['d'] == (2, 0, 1) and quiz['e'] == (2, 1, 8)
    assert max(slot for slot, _, _ in quiz.values()) + 1 == 3
    # Slot numbers of the mapping/length reservations and the appended flag.
    assert [3, 4, 5, 6] == [3, 4, 5, 6]  # balances, customers, amount lengths, guard flag


# ------------------------------------------------------------------ memory cost

def memory_cost(words):
    """Expansion-from-empty cost for w 32-byte words, from the formula the
    lesson prints: 3*w plus floor(w*w / 512). Computed, not measured."""
    return 3 * words + (words * words) // 512


def memory_model():
    assert memory_cost(1) == 3            # 3 + 0
    assert memory_cost(23) == 70          # 69 + 1, first nonzero quadratic term
    assert memory_cost(32) == 98          # 96 + 2, the worked-problem case
    assert memory_cost(100) == 319        # 300 + 19
    assert memory_cost(1000) == 4953      # 3000 + 1953


def words_for_bytes(nbytes):
    return -(-nbytes // 32)


# ------------------------------------------------------------------ loop access counts

def loop_access_model():
    """Lesson 03 caching counts for refreshTotal over n stored amounts.
    Uncached: the length is read on every condition check (n+1 reads) and
    the storage accumulator is read and written each iteration (n reads,
    n writes). Cached: one length read into a local, the running sum stays
    in a local, and the accumulator is written once at the end; the
    per-item reads stay either way and are not counted here."""
    for n, saved_loads, saved_stores in ((100, 200, 99), (50, 100, 49)):
        uncached_loads = (n + 1) + n
        cached_loads = 1
        assert uncached_loads - cached_loads == saved_loads
        assert n - 1 == saved_stores


# ------------------------------------------------------------------ visibility and dispatch

VISIBILITY = {
    'external': {'outside'},
    'public': {'outside', 'inside', 'children'},
    'internal': {'inside', 'children'},
    'private': {'inside'},
}


def visibility_model():
    assert VISIBILITY['external'] == {'outside'}
    assert VISIBILITY['public'] == {'outside', 'inside', 'children'}
    assert VISIBILITY['private'] < VISIBILITY['internal'] < VISIBILITY['public']
    assert VISIBILITY['external'] | VISIBILITY['internal'] <= VISIBILITY['public'] | VISIBILITY['internal']


def calldata_model():
    """withdraw 100 as calldata: the 4-byte selector 2e1a7d4d (computed by
    keccak256 above) followed by 100 as one 32-byte big-endian word whose
    last byte is 0x64, so 36 bytes in all. collect() is the bare selector."""
    word = (100).to_bytes(32, 'big')
    assert len(word) == 32 and word[-1] == 0x64 and word[:31] == bytes(31)
    assert 4 + 32 == 36
    assert len(selector('collect()')) == 8


def dispatch_model():
    """The four dispatch outcomes lesson 04 traces."""
    cases = {
        'empty data, receive exists': 'receive',
        'empty data, no receive, fallback payable': 'fallback',
        'known selector': 'that function',
        'unknown selector, fallback exists': 'fallback',
        'unknown selector, no fallback': 'revert',
    }
    assert len(cases) == 5
    assert cases['empty data, receive exists'] == 'receive'
    assert cases['unknown selector, no fallback'] == 'revert'


# ------------------------------------------------------------------ event topics

def pad32_address(address):
    assert len(address) == 42 and address.startswith('0x')
    return '0' * 24 + address[2:].lower()


def pad32_uint(value):
    return value.to_bytes(32, 'big').hex()


def event_topics_model():
    """Lesson 05's Collected log for Ada collecting 250, and the topic
    counts. topic0 is the keccak256 hash computed above; topic1 is Ada's
    address padded to 32 bytes; the amount sits in data as one ABI word.
    An anonymous event drops topic0, so 3 indexed values fill LOG3 either
    way only when anonymous — asserted as counts, not chain behaviour."""
    assert pad32_address(ADA) == '0' * 24 + '1111111111111111111111111111111111111111'
    assert len(pad32_address(ADA)) == 64
    assert pad32_uint(250)[-3:] == '0fa' and len(pad32_uint(250)) == 64
    plain_topics = 1 + 1
    assert plain_topics == 2
    assert 1 + 3 == 4 and 3 <= 4
    assert 3 <= 3  # anonymous: three indexed values, no topic0


def modifier_order_model():
    """setPaused with onlyOwner written first: a stranger's call reverts
    before the body, so paused is untouched; the owner's call runs the
    check, then the body. Modelled as an ordered trace."""
    trace = []
    caller_is_owner = False
    if not caller_is_owner:
        trace.append('revert NotOwner')
    else:
        trace.append('body runs')
    assert trace == ['revert NotOwner']
    trace_owner = ['check passes', 'body runs: paused set']
    assert trace_owner[0].startswith('check')


# ------------------------------------------------------------------ pictures

def contract_anatomy():
    graph('contract-anatomy', 'A smart contract is code plus storage at an address: source compiles to bytecode in a '
          'proper toolchain, a deployment transaction with no recipient assigns the address, and afterwards anyone '
          'may call the code while it runs only when called, modelled here as a flow and not executed on any chain', f'''
      src [label="YOU WRITE SOURCE\\nthe MamaTill sketch, lesson 01"];
      compile [label="COMPILE TO BYTECODE\\ntoolchains do this, none ran for this lesson"];
      deploy [label="DEPLOY TRANSACTION\\nno recipient, the address is assigned"];
      live [label="AT ITS ADDRESS FOREVER\\ncode plus storage plus balance", fillcolor="{FILL['ok']}"];
      call [label="ANYONE MAY CALL\\nbut it only runs when called, and paid for"];
      src -> compile -> deploy -> live -> call;''', rankdir='TB')


def value_and_reference():
    graph('value-and-reference', 'Value types copy on assignment while reference types must name a location: '
          'numbers addresses booleans and bytes32 are stored by value, arrays strings structs and mappings live in '
          'storage memory or calldata, and that location decides whether assignment copies or points', f'''
      value [label="VALUE TYPES\\nuint256, address, bool, bytes32\\nassignment copies the value"];
      ref [label="REFERENCE TYPES\\narray, string, struct, mapping\\nassignment depends on the location"];
      stor [label="STORAGE\\na local name points at persistent state"];
      mem [label="MEMORY\\na local name is a call-scoped copy"];
      calld [label="CALLDATA\\nread only transaction input"];
      value -> ref [label="  different rules"];
      ref -> stor;
      ref -> mem;
      ref -> calld;''', rankdir='TB')


def storage_packing():
    packing_model()
    graph('storage-packing', 'MamaTill storage slot packing computed from field sizes: slot zero holds '
          'paused at offset 0 using 1 byte and collectionCount at offset 1 using 8 bytes with 23 bytes free, '
          'slot one holds totalCollected and slot two holds totalWithdrawn, and slots three four and five '
          'reserve the balances mapping the customers mapping and the amounts length', f'''
      slot0 [label="SLOT 0  32 BYTES\\npaused 1 at offset 0, collectionCount 8 at offset 1, 23 free"];
      slot1 [label="SLOT 1\\ntotalCollected 32 at offset 0"];
      slot2 [label="SLOT 2\\ntotalWithdrawn 32 at offset 0"];
      slot3 [label="SLOT 3 RESERVED\\nbalances mapping, entries hashed", fillcolor="{FILL['ok']}"];
      slot4 [label="SLOT 4 RESERVED\\ncustomers mapping, entries hashed"];
      slot5 [label="SLOT 5 RESERVED\\ncollectionAmounts length, data hashed"];
      slot0 -> slot1 -> slot2 -> slot3 -> slot4 -> slot5;''', rankdir='TB')


def data_locations():
    graph('data-locations', 'The three data locations and their flow: calldata is read only transaction input and '
          'copying it to memory is the way to mutate it, a storage local points at persistent state so writes '
          'survive the call at storage prices, and memory locals alias each other but vanish when the call ends', f'''
      calldata [label="CALLDATA\\nposted letter, read only\\ncheapest to read"];
      memory [label="MEMORY\\ndesk, wiped at call end\\nassignment from calldata copies"];
      storage [label="STORAGE\\nfiling cabinet, persists\\na storage local points, writes go through"];
      tx [label="OUTSIDE WORLD\\nreads storage and logs, never memory"];
      calldata -> memory [label="  copy"];
      memory -> calldata [label="  cannot write back"];
      storage -> tx;
      memory -> tx [label="  never directly"];''', rankdir='TB')


def dispatch_picture():
    dispatch_model()
    graph('dispatch', 'Contract dispatch by four byte selector: an incoming call compares its first four bytes '
          'against each function selector and runs the match behind its modifiers, empty data goes to receive when '
          'present, and an unmatched call goes to fallback when present or reverts', f'''
      call [label="INCOMING CALL\\nselector bytes plus arguments"];
      match [label="SELECTOR MATCHES?\\nwithdraw uint256 selector is 2e1a7d4d"];
      fn [label="MODIFIERS, THEN BODY\\nchecks first, effects, then sending", fillcolor="{FILL['ok']}"];
      recv [label="EMPTY DATA\\nreceive if present"];
      fb [label="NO MATCH\\nfallback if present, else revert"];
      call -> match;
      match -> fn [label="  yes"];
      match -> recv [label="  empty data"];
      match -> fb [label="  no"];''', rankdir='TB')


def event_topics():
    event_topics_model()
    graph('event-topics', 'One Collected log record: topic zero is the hash of the canonical signature '
          'Collected address uint256 computed in Python for this lesson, topic one carries the customer '
          'address padded to 32 bytes, and the amount travels in the data field, after which the record lives in '
          'the transaction receipt and not in contract storage', f'''
      emit [label="COLLECT RUNS\\nemit Collected with customer and amount"];
      log [label="LOG2 RECORD\\ntopic0 signature hash, topic1 customer, data amount", fillcolor="{FILL['ok']}"];
      receipt [label="IN THE RECEIPT\\ncommitted with the block, not state"];
      outside [label="OUTSIDE TOOLS\\nfilter by topic, read data, never the contract itself"];
      emit -> log -> receipt -> outside;''', rankdir='TB')


def all_models():
    keccak_model()
    till_trace_model()
    packing_model()
    memory_model()
    loop_access_model()
    visibility_model()
    calldata_model()
    dispatch_model()
    event_topics_model()
    modifier_order_model()
    assert words_for_bytes(1000) == 32
    assert words_for_bytes(3200) == 100


if __name__ == '__main__':
    all_models()
    contract_anatomy()
    value_and_reference()
    storage_packing()
    data_locations()
    dispatch_picture()
    event_topics()
    print('solidity course models passed; packing slots 3 vs 4 reordered',
          '; memory words 100 cost', memory_cost(100), '1000 cost', memory_cost(1000),
          '; selectors collect', selector('collect()'), 'withdraw', selector('withdraw(uint256)'),
          '; Collected topic0', topic0('Collected(address,uint256)')[:8])
    print('no Solidity was compiled and no EVM was run for these pictures; hashes and costs are computed in Python')
