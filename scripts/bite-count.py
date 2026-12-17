"""Count real bites per lesson and list lessons outside the 5–19 bite rule.

    python3 scripts/bite-count.py [folder ...]       # default: whole vault

A bite is a `##` section the app turns into a bite: every `##` heading except
the ones EruditeMe skips (SKIPPED below, from src/content/constants.ts
SKIPPED_BITE_HEADINGS, plus Flashcards), and quiz bites ("Check your understanding…"), which a learner can skip (his rule, 2026-12-17). Only lessons (files with bite markers)
are counted. A lesson with 20 or more bites must be split at a natural break
so each part has 5–19 bites (COURSE-STANDARD, "When a topic is too big").
Prints the lessons at 20+ bites, largest first, and a final count.
"""
import os
import re
import sys

SKIPPED = {'related', 'about this course', 'about this lesson', 'before moving on',
           'before you start', 'further reading', 'sources', 'references',
           'see also', 'next', 'flashcards'}
IGNORE = ('workspace', 'node_modules', 'quartz', 'sources', '.git')
MAX_BITES = 19


def bites(text):
    n = 0
    in_code = False
    for line in text.splitlines():
        if line.startswith('```'):
            in_code = not in_code
        if in_code or not line.startswith('## '):
            continue
        name = re.sub(r'[*_`]', '', line[3:]).strip().lower()
        if name not in SKIPPED and not name.startswith('check your understanding'):
            n += 1
    return n


def main(roots):
    over = []
    lessons = 0
    for root in roots:
        for dirpath, dirnames, files in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in IGNORE]
            for f in files:
                if not f.endswith('.md'):
                    continue
                path = os.path.join(dirpath, f)
                text = open(path, encoding='utf-8', errors='ignore').read()
                if '<!-- bite:' not in text:
                    continue
                lessons += 1
                n = bites(text)
                if n > MAX_BITES:
                    over.append((n, os.path.relpath(path)))
    for n, path in sorted(over, reverse=True):
        print(f'{n:3}  {path}')
    print(f'{len(over)} of {lessons} lessons have more than {MAX_BITES} bites')


if __name__ == '__main__':
    main(sys.argv[1:] or ['.'])
