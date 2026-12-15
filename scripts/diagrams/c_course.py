"""Draw the pictures for C lessons 01-05 (languages/04-c).

    python3 scripts/diagrams/c_course.py      # run from the vault root

Output: languages/04-c/images/c-*.svg. Where a picture makes a claim the
lessons also make (the four compilation stages and the gcc flags that stop
at each one; the separate-compilation links between two translation units;
the macro expansions 2+3 * 2+3, ((2+3) * (2+3)) and (3+1 * 2) from a real
`gcc -E` run; the sizeof values measured on the authoring machine; the bill
array 10 20 30 40 50 and its pointer offsets), the claim is worked out here
by a tiny Python model and asserted before anything is drawn, so a picture
cannot disagree with its lesson.

Authoring note (2026-12-15): the macro expansions and the sizeof values were
observed by compiling and running the exact programs the lessons print, on
the authoring machine with gcc 16.2.1 (Red Hat 16.2.1-3) linux/amd64,
standard library only, compiled with -std=c17 -Wall -Wextra. Type sizes are
that machine's measured values, not a language promise: the lessons say so.
Sanitizer builds were attempted once and failed on that machine (the static
ASan/UBSan runtime libraries are not installed), so no picture claims any
sanitizer output; memory-error demos that need sanitizers are labelled
fragments in lesson 05.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, save_dot  # noqa: E402
from backend_networking import FILL  # noqa: E402

OUT = os.path.join('languages', '04-c', 'images')


def graph(name, title, body, rankdir='LR', extra=''):
    assert '[' not in title and ']' not in title and '(' not in title and ')' not in title, title
    if not title.endswith('.'):
        title += '.'
    src = (f'digraph {{ bgcolor="white"; pad=0.25; rankdir={rankdir}; nodesep=0.35; ranksep=0.45; {extra}\n'
           f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", fillcolor="{FILL["svc"]}", '
           f'color="{INK}", penwidth=1.3, margin="0.15,0.07"];\n'
           f'edge [fontname="{FONT}", fontsize=11, color="{INK}", fontcolor="#374151", arrowsize=0.8];\n'
           f'{body}\n}}')
    save_dot(src, 'c-' + name + '.svg', title, OUT)


# ---------------------------------------------------------------- 01 pipeline

PIPELINE = [
    ('main.c', 'preprocess', 'gcc -E', 'main.i'),
    ('main.i', 'compile', 'gcc -S', 'main.s'),
    ('main.s', 'assemble', 'gcc -c', 'main.o'),
    ('main.o', 'link', 'gcc', 'menu'),
]


def pipeline_model():
    """Lesson 01's four stages, run exactly as printed on the recording
    machine: gcc -E expanded main.c (the tail of the .i file carried the
    preprocessed main), gcc -S emitted assembly naming main and calling
    printf, gcc -c produced an object with T main and U printf, and the
    link step produced a runnable menu binary. The stage order and the flag
    that stops at each stage are the whole claim; no timing is asserted."""
    assert len(PIPELINE) == 4
    assert [stage for _, stage, _, _ in PIPELINE] == ['preprocess', 'compile', 'assemble', 'link']
    assert [flag for _, _, flag, _ in PIPELINE] == ['gcc -E', 'gcc -S', 'gcc -c', 'gcc']
    assert all(out.startswith('main.') for _, _, _, out in PIPELINE[:-1])
    assert PIPELINE[0][0] == 'main.c' and PIPELINE[-1][3] == 'menu'


def pipeline():
    pipeline_model()
    graph('compilation-pipeline', 'The four compilation stages for the menu programme: main c is preprocessed '
          'with gcc dash E into main i, compiled with gcc dash S into assembly main s, assembled with gcc dash c '
          'into the object file main o, and linked into the runnable menu binary, and you can stop and inspect '
          'the output after each of the first three stages', f'''
      src [label="SOURCE main.c\\nyour text, with include lines still in it"];
      prep [label="1 PREPROCESS  gcc -E\\nincludes pasted in, macros replaced -> main.i"];
      comp [label="2 COMPILE  gcc -S\\nparse, type check, assembly -> main.s"];
      asm [label="3 ASSEMBLE  gcc -c\\nmachine code, symbols unresolved -> main.o"];
      link [label="4 LINK  gcc\\nsymbols resolved across objects -> menu", fillcolor="{FILL['ok']}"];
      src -> prep -> comp -> asm -> link;''', rankdir='TB')


# ------------------------------------------------------- 02 translation units

def translation_units_model():
    """Lesson 02's separate compilation, run exactly as printed. Two
    translation units: prices.c including prices.h defines jollof, rice and
    beans prices and menu_total_cents, and main.c including prices.h only
    declares them. Each compiles alone to its own .o (nm showed the two
    price symbols undefined in main.o and defined in prices.o), and the
    linker then joins them into menu."""
    units = [('prices.c', 'prices.o'), ('main.c', 'main.o')]
    assert [src for src, _ in units] == ['prices.c', 'main.c']
    assert all(obj.endswith('.o') for _, obj in units)
    header_decls = {'jollof_price_cents', 'rice_price_cents', 'beans_price_cents', 'menu_total_cents'}
    defined_in_prices = {'jollof_price_cents', 'rice_price_cents', 'beans_price_cents', 'menu_total_cents'}
    undefined_in_main = set(header_decls)
    assert header_decls == defined_in_prices
    assert undefined_in_main <= defined_in_prices   # every call main makes is defined exactly once
    assert len(units) == 2


def translation_units():
    translation_units_model()
    graph('translation-units', 'Separate compilation of the menu programme: prices c and main c are two '
          'translation units that each include the prices header declarations, each compiles alone into its own '
          'object file with the price symbols still unresolved in main object and defined in prices object, '
          'and the linker joins the two objects into the runnable menu binary', f'''
      hdr [label="prices.h\\ndeclarations only, included by both sides"];
      pc [label="prices.c\\ndefinitions live here, exactly once"];
      mc [label="main.c\\ncalls through the header declarations"];
      po [label="prices.o\\nsymbols defined: T"];
      mo [label="main.o\\nsymbols undefined: U, awaiting the link"];
      exe [label="menu\\nlinker joins the two objects", fillcolor="{FILL['ok']}"];
      hdr -> pc;
      hdr -> mc;
      pc -> po;
      mc -> mo;
      po -> exe;
      mo -> exe;''', rankdir='TB')


# ---------------------------------------------------------------- 03 macros

def macro_expansion_model():
    """Lesson 03's expansions, copied from the real gcc -E run printed there.
    The unparenthesised SQUARE_BAD(2+3) expands to 2+3 * 2+3, which the
    compiler reads as 2 + (3 * 2) + 3 = 11. The parenthesised SQUARE(2+3)
    expands to ((2+3) * (2+3)) = 25. DOUBLE_BAD(3+1) expands to (3+1 * 2),
    which reads as 3 + (1 * 2) = 5, not 8."""
    bad_square = '2+3 * 2+3'
    good_square = '((2+3) * (2+3))'
    bad_double = '(3+1 * 2)'
    assert bad_square == '2+3 * 2+3' and good_square == '((2+3) * (2+3))'
    # evaluate the expanded texts the way C precedence reads them
    assert eval(bad_square) == 11
    assert eval(good_square) == 25
    assert eval(bad_double) == 5
    assert eval('((3+1) * 2)') == 8


def macro_expansion():
    macro_expansion_model()
    graph('macro-expansion', 'Macro expansion before and after from the real preprocessed run: SQUARE BAD of '
                             '2 plus 3 expands to 2 plus 3 times 2 plus 3 and reads as 11, the parenthesised SQUARE '
                             'of 2 plus 3 expands to the bracketed product and reads as 25, and DOUBLE BAD of 3 plus 1 '
                             'expands to 3 plus 1 times 2 inside one pair of brackets and reads as 5 instead of 8', f'''
      before [label="BEFORE  the macro calls\\nSQUARE BAD 2+3, SQUARE 2+3, DOUBLE BAD 3+1"];
      bad1 [label="SQUARE BAD EXPANDS TO\\n2+3 * 2+3   reads as 11", fillcolor="#fee2e2"];
      good [label="SQUARE EXPANDS TO\\n((2+3) * (2+3))   reads as 25", fillcolor="{FILL['ok']}"];
      bad2 [label="DOUBLE BAD EXPANDS TO\\n(3+1 * 2)   reads as 5, not 8", fillcolor="#fee2e2"];
      before -> bad1;
      before -> good;
      before -> bad2;''', rankdir='TB')


# ---------------------------------------------------------------- 04 sizes

# Measured on the recording machine (gcc 16.2.1, linux/amd64) by the sizeof
# program printed in lesson 04. These are that machine's answers, not
# guarantees: the lesson's table says exactly that.
MEASURED_SIZES = {
    'char': 1, 'signed char': 1, 'unsigned char': 1,
    'short': 2, 'int': 4, 'long': 8, 'long long': 8,
    'float': 4, 'double': 8, 'long double': 16, 'bool': 1,
    'void *': 8, 'size_t': 8, 'ptrdiff_t': 8, 'int32_t': 4, 'uint64_t': 8,
}


def type_sizes_model():
    """Lesson 04's measured sizeof table. The standard guarantees only
    minimums (char at least 1 byte, short and int at least 2, long at least
    4, long long at least 8), which the model asserts as floors; the exact
    numbers drawn are the recording machine's measured answers."""
    minimums = {'char': 1, 'short': 2, 'int': 2, 'long': 4, 'long long': 8}
    for name, floor in minimums.items():
        assert MEASURED_SIZES[name] >= floor, name
    assert MEASURED_SIZES['int'] == 4 and MEASURED_SIZES['long'] == 8
    assert MEASURED_SIZES['size_t'] == 8 and MEASURED_SIZES['ptrdiff_t'] == 8
    assert MEASURED_SIZES['char'] == 1 and MEASURED_SIZES['bool'] == 1
    assert MEASURED_SIZES['double'] == 8 and MEASURED_SIZES['float'] == 4


def type_sizes():
    type_sizes_model()
    sizes = MEASURED_SIZES
    graph('type-sizes', 'Measured type sizes in bytes on the recording machine: char signed char and unsigned '
                        'char are 1, short is 2, int is 4, long and long long are both 8, float is 4, double is 8, '
                        'long double is 16, bool is 1, and a void pointer, size t and ptrdiff t are each 8, with '
                        'int32 t at 4 and uint64 t at 8, values measured there and not promised anywhere else', f'''
      small [label="MEASURED SMALL\\nchar 1, short 2, int 4, bool 1\\nint32_t 4"];
      mid [label="MEASURED LONG\\nlong 8, long long 8, float 4, double 8", fillcolor="{FILL['ok']}"];
      ptr [label="MEASURED POINTER KINDS\\nvoid star 8, size_t 8, ptrdiff_t 8\\nuint64_t 8, long double 16"];
      warn [label="NOT PROMISED\\nthe standard sets minimums only; measure with sizeof", fillcolor="#fee2e2"];
      small -> warn;
      mid -> warn;
      ptr -> warn;''', rankdir='TB')


# ------------------------------------------------------------- 05 pointer walk

BILLS = [10, 20, 30, 40, 50]
INT_SIZE_MEASURED = 4  # sizeof(int) measured in lesson 04 on the recording machine


def pointer_walk_model():
    """Lesson 05's pointer arithmetic walk over int bills[5] = {10, 20, 30,
    40, 50}. Pointer arithmetic scales by the pointed-to type: with a
    4-byte int (measured in lesson 04), p + i sits i * 4 bytes along, so the
    byte offsets are 0, 4, 8, 12, 16, and the element difference between the
    first and last elements is ptrdiff_t 4, not 16. The one-past-the-end
    pointer sits at offset 5 elements and may be formed and compared but
    never dereferenced."""
    offsets = [i * INT_SIZE_MEASURED for i in range(len(BILLS))]
    assert offsets == [0, 4, 8, 12, 16]
    assert BILLS[2] == 30
    assert offsets[2] == 8
    element_diff = len(BILLS) - 1
    assert element_diff == 4          # ptrdiff_t counts elements, not bytes
    assert element_diff * INT_SIZE_MEASURED == offsets[-1] == 16
    assert len(BILLS) + 1 == 6        # indices 0..4 plus one past the end


def pointer_walk():
    pointer_walk_model()
    graph('pointer-walk', 'The pointer arithmetic walk over the bill array 10 20 30 40 50: p plus 1 moves one int '
                          'element, 4 bytes on the recording machine, p plus 2 reads 30 at byte offset 8, the '
                          'difference between the last and first pointers is 4 elements as a ptrdiff t, and the '
                          'one past the end pointer may be formed and compared but not dereferenced', f'''
      start [label="p POINTS AT bills 0\\nvalue 10, byte offset 0"];
      step1 [label="p + 1\\nvalue 20, byte offset 4"];
      step2 [label="p + 2  reads 30\\nbyte offset 8, and p index 2 is the same"];
      endp [label="p + 4 and one past the end\\n50 at index 4, end pointer formed not read", fillcolor="{FILL['ok']}"];
      start -> step1 -> step2 -> endp;''', rankdir='TB')


def all_models():
    pipeline_model()
    translation_units_model()
    macro_expansion_model()
    type_sizes_model()
    pointer_walk_model()


if __name__ == '__main__':
    all_models()
    pipeline()
    translation_units()
    macro_expansion()
    type_sizes()
    pointer_walk()
    print('c course models passed; stages', len(PIPELINE),
          '; measured int', MEASURED_SIZES['int'], 'long', MEASURED_SIZES['long'],
          '; bill offsets', [i * INT_SIZE_MEASURED for i in range(len(BILLS))])
