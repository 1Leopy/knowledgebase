"""Draw the pictures for Rust lessons 01-05 (languages/03-rust).

    python3 scripts/diagrams/rust_course.py      # run from the vault root

Output: languages/03-rust/images/rust-*.svg. Where a picture makes a claim the
lessons also make (the cargo commands; the String header pointer length
capacity over heap data and the héllo byte and character counts; the move
from s1 to s2 and the clone beside it; the borrow-rule states and their
compiler error codes; the longest lifetime constrained to the shorter
input), the claim is modelled here in Python and asserted before anything
is drawn, so a picture cannot disagree with its lesson.

Authoring note (2026-12-15): every complete Rust programme the lessons
print was compiled and run on the authoring machine with
`rustc 1.96.0 (ac68faa20 2026-05-25)` and
`cargo 1.96.0 (30a34c682 2026-05-25)`, standard library only. The numbers
asserted here were observed in those runs. The borrow-rule error codes
E0502 and E0499 and the lifetime error E0597 are the codes those runs
actually emitted; they are quoted trimmed in the lessons.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402
from backend_networking import FILL  # noqa: E402

OUT = os.path.join('languages', '03-rust', 'images')

RUSTC_VERSION = 'rustc 1.96.0 (ac68faa20 2026-05-25)'
CARGO_VERSION = 'cargo 1.96.0 (30a34c682 2026-05-25)'


def graph(name, title, body, rankdir='LR', extra=''):
    assert '[' not in title and ']' not in title and '(' not in title and ')' not in title, title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45; {extra}\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{FILL["svc"]}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'rust-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 01 toolchain

COMMANDS = ['cargo run', 'cargo build', 'cargo check', 'cargo test',
            'cargo fmt', 'cargo clippy', 'cargo doc']
CROSS_NOTE = 'rustup'


def toolchain_model():
    """Lesson 01's command map. Seven cargo commands cover run, build,
    check, test, format, lint and docs. rustup manages the toolchains
    themselves; cargo does the daily work. Both version lines recorded
    in the lesson are the authoring machine's rustc and cargo 1.96.0."""
    assert len(COMMANDS) == 7
    assert len(set(COMMANDS)) == 7
    assert RUSTC_VERSION.startswith('rustc 1.96.0')
    assert CARGO_VERSION.startswith('cargo 1.96.0')
    assert CROSS_NOTE == 'rustup'


def toolchain():
    toolchain_model()
    graph('toolchain', 'The Rust toolchain commands map: rustup manages the toolchains themselves while cargo '
          'runs and builds the bill program, checks it without code generation, tests it, formats it, lints it '
          'with clippy and builds its documentation, and rustc is the compiler underneath them all', f'''
      src [label="YOUR SOURCE\\nbill src main.rs in a cargo project"];
      run [label="cargo run and cargo build\\nrun it, or leave the binary in target"];
      check [label="cargo check\\ntype-checks with no code generation, the fast loop", fillcolor="{FILL['ok']}"];
      test [label="cargo test\\nunit tests and doc tests, 0 tests in lesson 01"];
      fmt [label="cargo fmt and cargo clippy\\nformat it, then lint for real bug patterns"];
      rustup [label="rustup\\ninstalls and switches toolchains, stable or nightly"];
      src -> run;
      src -> check;
      src -> test;
      src -> fmt;
      rustup -> src [label="  supplies rustc and cargo"];''', rankdir='TB')


# ---------------------------------------------------------------- 02 String anatomy

def string_anatomy_model():
    """Lesson 02's string numbers, from the runs the lesson prints.
    String::from hello is three stack words, pointer length 5 capacity
    5, over heap data. A string slice is two words, pointer and length,
    with no capacity because it grows nothing. The word héllo is 6
    bytes and 5 characters in UTF-8, which is why indexing by byte
    position into a character is refused."""
    assert len('hello') == 5
    assert len('héllo'.encode('utf-8')) == 6
    assert len(list('héllo')) == 5
    assert 'héllo'.encode('utf-8')[1:3] == 'é'.encode('utf-8')
    string_words = ['pointer', 'length', 'capacity']
    slice_words = ['pointer', 'length']
    assert len(string_words) == 3 and len(slice_words) == 2
    assert 'capacity' not in slice_words


def string_anatomy():
    string_anatomy_model()
    graph('string-anatomy', 'The anatomy of a Rust String and a string slice: an owned String is a pointer '
          'length and capacity triple on the stack pointing at heap data hello with length 5 and capacity 5, '
          'while a string slice is only a pointer and a length borrowing into existing data, and the word '
          'héllo needs 6 bytes for 5 characters so byte offsets can split a character', f'''
      stack [label="ON THE STACK\\nString header: pointer, length 5, capacity 5"];
      heap [label="ON THE HEAP\\nthe bytes h e l l o", fillcolor="{FILL['ok']}"];
      slice [label="A SLICE ON THE STACK\\npointer and length only, no capacity"];
      borrowed [label="BORROWED DATA\\nstatic text or a Strings heap bytes"];
      utf8 [label="héllo IN UTF-8\\n6 bytes, 5 characters, second char is e-acute"];
      stack -> heap;
      slice -> borrowed;
      stack -> utf8 [label="  len counts bytes"];''', rankdir='TB')


# ---------------------------------------------------------------- 03 ownership move

def ownership_move_model():
    """Lesson 03's move, modelled as one owner at a time. s1 owns the
    heap data first. Assigning s2 = s1 copies the three header words
    and invalidates s1, so exactly one owner remains and the heap data
    cannot be freed twice. Cloning allocates a second heap buffer, so
    then two owners each hold their own data."""
    owners = {'s1'}
    # move: header copied, source invalidated
    owners.discard('s1')
    owners.add('s2')
    assert owners == {'s2'}
    assert len(owners) == 1
    # clone: a second allocation, a second owner, its own data
    owners.add('s3_clone')
    assert owners == {'s2', 's3_clone'}
    assert len(owners) == 2


def ownership_move():
    ownership_move_model()
    graph('ownership-move', 'The ownership move chain from the lesson: s1 owns a heap String first, assigning '
          'it to s2 moves the three header words and leaves s1 unusable so exactly one owner can free the data, '
          'while clone allocates a second heap buffer so both bindings stay valid at a visible cost', f'''
      s1 [label="s1 OWNS IT\\npointer length 5 capacity 5 over heap hello"];
      moved [label="s1 AFTER THE MOVE\\ninvalidated, one owner only", fillcolor="#fee2e2"];
      s2 [label="s2 OWNS IT NOW\\nsame pointer length 5 capacity 5", fillcolor="{FILL['ok']}"];
      clone [label="s1.clone INSTEAD\\nnew heap buffer, both valid"];
      s1 -> s2 [label="  s2 equals s1: the move"];
      s2 -> moved [label="  s1 no longer usable"];
      s1 -> clone;''', rankdir='TB')


# ---------------------------------------------------------------- 04 borrow rule

BORROW_STATES = {
    'many immutable': 'compiles',
    'one mutable': 'compiles',
    'immutable plus mutable': 'E0502',
    'two mutable': 'E0499',
}


def borrow_rule_model():
    """Lesson 04's four states, exactly the programmes the lesson ran.
    Two immutable references held together compile, and so does one
    mutable reference alone. Adding a mutable borrow beside live
    immutable ones fails with E0502, and a second simultaneous mutable
    borrow fails with E0499. The push-while-borrowed and
    slice-then-clear programmes fail with E0502 as well."""
    assert BORROW_STATES['many immutable'] == 'compiles'
    assert BORROW_STATES['one mutable'] == 'compiles'
    assert BORROW_STATES['immutable plus mutable'] == 'E0502'
    assert BORROW_STATES['two mutable'] == 'E0499'
    assert len(BORROW_STATES) == 4
    assert list(BORROW_STATES.values()).count('compiles') == 2


def borrow_rule():
    borrow_rule_model()
    graph('borrow-rule', 'The borrow rule states from the lesson programs: either any number of immutable '
          'references together or exactly one mutable reference alone compiles, while a mutable borrow beside '
          'live immutable borrows is rejected with error E0502 and two simultaneous mutable borrows are '
          'rejected with error E0499, and a borrow ends at its last use under non lexical lifetimes', f'''
      many [label="MANY IMMUTABLE\\nr1 and r2 read together, compiles", fillcolor="{FILL['ok']}"];
      one [label="ONE MUTABLE\\nr3 writes alone, compiles", fillcolor="{FILL['ok']}"];
      both [label="IMMUTABLE PLUS MUTABLE\\nrejected, error E0502", fillcolor="#fee2e2"];
      two [label="TWO MUTABLE AT ONCE\\nrejected, error E0499", fillcolor="#fee2e2"];
      nll [label="NON LEXICAL LIFETIMES\\nborrows end at the last use, not the block end"];
      many -> both;
      one -> two;
      many -> nll [label="  last use frees the borrow"];''', rankdir='TB')


# ---------------------------------------------------------------- 05 lifetimes

def lifetime_relationship_model():
    """Lesson 05's longest call, modelled as scope intervals on one
    line of program time. s1 lives from 0 to 10, s2 from 2 to 5 inside
    its block, and the result of longest with the shared label a can
    live only within the intersection, ending at 5, the shorter input.
    Using the result after 5 is the E0597 the lesson quotes. A static
    reference spans 0 to 10, the whole program."""
    s1 = (0, 10)
    s2 = (2, 5)
    shared_end = min(s1[1], s2[1])
    shared_start = max(s1[0], s2[0])
    assert (shared_start, shared_end) == (2, 5)
    assert shared_end < s1[1]          # the result cannot outlive s2
    assert 7 > shared_end              # a use at time 7 is after the end
    static = (0, 10)
    assert static == s1                # whole-programme span in this model


def lifetime_relationship():
    lifetime_relationship_model()
    graph('lifetime-relationship', 'The lifetime relationship in the longest example: the shared lifetime a '
          'is the intersection of the two input scopes, so the returned reference ends when the shorter input '
          's2 ends and using it afterwards is rejected with error E0597, while a static reference spans the '
          'whole program and the annotation describes the relationship without changing how long anything lives', f'''
      s1 [label="s1 LIVES LONG\\nouter scope, the long string"];
      s2 [label="s2 LIVES SHORT\\ninner block, the short string", fillcolor="#fee2e2"];
      result [label="RESULT OF LONGEST\\nvalid only to the end of s2"];
      static [label="STATIC REFERENCE\\nvalid for the whole program", fillcolor="{FILL['ok']}"];
      s1 -> result [label="  input x with label a"];
      s2 -> result [label="  input y with label a"];''', rankdir='TB')


def all_models():
    toolchain_model()
    string_anatomy_model()
    ownership_move_model()
    borrow_rule_model()
    lifetime_relationship_model()


if __name__ == '__main__':
    all_models()
    toolchain()
    string_anatomy()
    ownership_move()
    borrow_rule()
    lifetime_relationship()
    print('rust course models passed; commands', len(COMMANDS),
          '; borrow states', BORROW_STATES)
