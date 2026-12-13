"""Draw the research-and-paper-writing diagrams (research/).

    python3 scripts/diagrams/research.py      # run from the vault root

Output: research/images/rs-*.svg. These pictures carry ideas rather than numbers, so the
checks here are structural: every stage the lessons name appears in the picture, in order.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import INK, FONT, Svg, flowchart, save_dot  # noqa: E402

OUT = os.path.join('research', 'images')
BLUE = '#2563eb'
ORANGE = '#f59e0b'
GREEN = '#059669'
GREY = '#6b7280'
KNOWN = '#dbeafe'

# The lifecycle the lesson lists, in order; the picture is drawn from this list.
LIFECYCLE = ['curiosity', 'a question', 'read the literature', 'a sharp question or hypothesis', 'design a method',
             'run experiments or build', 'analyse honestly', 'write it up', 'peer review', 'publish',
             'others build on it']


def knowledge_edge():
    s = Svg(620, 360, 'Report versus research. The blue region is everything people already know, and its curved edge is '
                      'the limit of what anyone knows. A report (the dot inside) gathers and summarises knowledge that is '
                      'already inside the region. Research pushes the edge out: the small orange bump is a contribution, a '
                      'piece of new knowledge that was not inside before')
    s.add(f'<path d="M 0 360 L 0 120 Q 300 20 620 150 L 620 360 Z" fill="{KNOWN}" stroke="{BLUE}" stroke-width="2.5"/>')
    s.text(130, 300, 'everything people already know', size=14, weight='bold', color=BLUE)
    # the bump: a small region pushed out past the edge around x = 420
    s.add(f'<path d="M 385 87 Q 420 30 455 95 Z" fill="{ORANGE}" fill-opacity="0.85" stroke="{INK}" stroke-width="1.4"/>')
    s.text(470, 40, 'research: a contribution', size=13, weight='bold', color=ORANGE, anchor='start')
    s.text(470, 58, 'pushes the edge out', size=12, color=ORANGE, anchor='start')
    s.line(465, 46, 432, 60, color=ORANGE, width=1.6)
    for x, y in ((150, 220), (260, 190), (210, 250), (330, 240)):
        s.circle(x, y, 4, GREY)
    s.circle(250, 215, 9, GREEN)
    s.text(300, 190, 'a report: gathers what', size=12.5, weight='bold', color=GREEN, anchor='start')
    s.text(300, 206, 'is already known', size=12.5, weight='bold', color=GREEN, anchor='start')
    s.line(296, 200, 262, 213, color=GREEN, width=1.4)
    s.text(24, 150, 'the edge: the limit of what anyone knows', size=12.5, color=BLUE, weight='bold', anchor='start')
    s.save('rs-knowledge-edge.svg', OUT)


def lifecycle():
    assert LIFECYCLE[0] == 'curiosity' and LIFECYCLE[-1] == 'others build on it' and len(LIFECYCLE) == 11
    part = {0: 'A', 1: 'A', 2: 'A', 3: 'A', 4: 'A', 5: 'A', 6: 'A', 7: 'B', 8: 'C', 9: 'C', 10: 'C'}
    fills = {'A': '#dbeafe', 'B': '#d1fae5', 'C': '#fef3c7'}
    lines = ['digraph { bgcolor="white"; pad=0.25; rankdir=TB; nodesep=0.3; ranksep=0.28;',
             f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", color="{INK}", width=3.2];',
             f'edge [fontname="{FONT}", fontsize=11, color="{INK}"];']
    for i, name in enumerate(LIFECYCLE):
        lines.append(f'n{i} [label="{name}", fillcolor="{fills[part[i]]}"];')
    for i in range(len(LIFECYCLE) - 1):
        lines.append(f'n{i} -> n{i + 1};')
    lines.append(f'n{len(LIFECYCLE) - 1} -> n1 [constraint=false, color="{ORANGE}", penwidth=2, label="  new questions"];')
    lines.append('}')
    save_dot('\n'.join(lines), 'rs-lifecycle.svg',
             'The research lifecycle as a loop: curiosity leads to a question; you read the literature and sharpen it into a '
             'question or hypothesis; design a method; run experiments or build; analyse honestly (part A of the course, blue); '
             'write it up (part B, green); go through peer review, publish, and others build on it (part C, yellow), which '
             'raises new questions and starts the loop again', OUT)


PASSES = [('Pass 1: the flyover', '5–10 minutes', 'title, abstract, introduction, headings, conclusion, figures', 100),
          ('Pass 2: the walk-through', 'about an hour', 'the whole paper, skipping proofs; study every figure', 10),
          ('Pass 3: the deep dive', 'several hours', 'rebuild it yourself; challenge every choice', 3)]


def three_pass():
    assert [n for *_, n in PASSES] == [100, 10, 3]
    s = Svg(640, 330, 'The three-pass method as a funnel. Pass 1, the flyover, takes 5 to 10 minutes and reads only the title, '
                      'abstract, introduction, headings, conclusion and figures; you do it for about 100 papers. Pass 2, the '
                      'walk-through, takes about an hour and reads the whole paper but skips the proofs; about 10 papers get it. '
                      'Pass 3, the deep dive, takes several hours and rebuilds the paper yourself; only about 3 papers get it')
    widths = [620, 500, 380]
    fills = ['#dbeafe', '#d1fae5', '#fef3c7']
    for i, ((name, time, what, n), w, fill) in enumerate(zip(PASSES, widths, fills)):
        x, y = 320 - w / 2, 20 + i * 100
        nxt = widths[i + 1] if i + 1 < len(widths) else w - 60
        s.add(f'<polygon points="{x},{y} {x + w},{y} {320 + nxt / 2},{y + 88} {320 - nxt / 2},{y + 88}" fill="{fill}" '
              f'stroke="{INK}" stroke-width="1.4"/>')
        s.text(320, y + 26, f'{name}  ·  {time}', size=14, weight='bold')
        s.text(320, y + 48, what, size=12, color=GREY)
        s.text(320, y + 72, f'about {n} papers', size=13, weight='bold', color=BLUE)
    s.save('rs-three-pass.svg', OUT)


def citation_map():
    s = Svg(640, 340, 'Mapping a field from one survey paper. The survey sits in the middle. Following its references backward '
                      'leads to older papers on the left; the one that almost everything cites is a seminal paper, drawn '
                      'bigger. Following "cited by" forward leads to newer papers on the right, which show where the frontier '
                      'is now. Time runs from left to right')
    s.line(40, 310, 600, 310, color=GREY, width=1.4)
    s.add(f'<polygon points="600,310 590,305 590,315" fill="{GREY}"/>')
    s.text(320, 330, 'older  →  newer', size=12, color=GREY)
    nodes = {'survey': (320, 160, 34, ORANGE, 'the survey'),
             'seminal': (90, 110, 30, BLUE, 'seminal'),
             'old1': (150, 220, 18, BLUE, ''), 'old2': (210, 80, 18, BLUE, ''), 'old3': (230, 250, 16, BLUE, ''),
             'new1': (460, 90, 18, GREEN, ''), 'new2': (520, 190, 18, GREEN, ''), 'new3': (430, 250, 16, GREEN, ''),
             'new4': (580, 120, 16, GREEN, 'frontier')}
    edges = [('survey', 'seminal'), ('survey', 'old1'), ('survey', 'old2'), ('survey', 'old3'), ('old1', 'seminal'),
             ('old2', 'seminal'), ('old3', 'seminal'), ('new1', 'survey'), ('new2', 'survey'), ('new3', 'survey'),
             ('new4', 'new1'), ('new2', 'seminal')]
    for a, b in edges:
        (x1, y1, r1, *_), (x2, y2, r2, *_) = nodes[a], nodes[b]
        d = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        sx, sy, ex, ey = x1 + ux * r1, y1 + uy * r1, x2 - ux * (r2 + 2), y2 - uy * (r2 + 2)
        s.line(sx, sy, ex, ey, color=GREY, width=1.3)
        s.add(f'<polygon points="{ex:.1f},{ey:.1f} {ex - 8 * ux + 4 * uy:.1f},{ey - 8 * uy - 4 * ux:.1f} '
              f'{ex - 8 * ux - 4 * uy:.1f},{ey - 8 * uy + 4 * ux:.1f}" fill="{GREY}"/>')
    for x, y, r, col, lab in nodes.values():
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" fill-opacity="0.85" stroke="{INK}" stroke-width="1.2"/>')
        if lab:
            s.text(x, y + r + 16, lab, size=12, weight='bold', color=col)
    s.text(150, 30, '← backward: what it cites', size=13, weight='bold', color=BLUE)
    s.text(500, 30, 'forward: what cites it →', size=13, weight='bold', color=GREEN)
    s.save('rs-citation-map.svg', OUT)


def good_question_venn():
    s = Svg(580, 430, 'A good research question as three overlapping circles: novel (nobody has answered it), significant (the '
                      'answer matters to someone) and feasible (you can do it with your time, skills and equipment). Only the '
                      'small middle, where all three overlap, is a good question; outside it, a question is already answered, '
                      'or nobody cares, or it is out of reach')
    circles = [(210, 170, BLUE, 'novel', 'nobody has answered it', (80, 40)),
               (350, 170, GREEN, 'significant', 'the answer matters', (480, 40)),
               (280, 280, ORANGE, 'feasible', 'you can actually do it', (470, 400))]
    for cx, cy, col, name, sub, (lx, ly) in circles:
        s.add(f'<circle cx="{cx}" cy="{cy}" r="110" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="2.5"/>')
        s.text(lx, ly, name, size=15, weight='bold', color=col)
        s.text(lx, ly + 18, sub, size=12, color=GREY)
    s.add(f'<circle cx="280" cy="205" r="7" fill="{INK}"/>')
    s.text(280, 232, 'a good question', size=13, weight='bold')
    s.save('rs-good-question.svg', OUT)


def lit_review_shapes():
    s = Svg(660, 330, 'Two ways to write a literature review. Left, a list in date order: Smith 2015 did this, then Okafor 2018, '
                      'then Lee 2020, then Bello 2023, each described on its own; it shows reading but no understanding, and no '
                      'gap. Right, the same papers grouped by theme into two boxes, what the groups show together, and an arrow '
                      'from the themes to the gap: what nobody has done yet, which is what your study does')
    s.text(160, 26, 'a list by date: avoid', size=14, weight='bold', color='#dc2626')
    for i, name in enumerate(['Smith 2015 did …', 'Okafor 2018 did …', 'Lee 2020 did …', 'Bello 2023 did …']):
        s.rect(60, 46 + i * 62, 200, 44, '#f3f4f6', stroke=GREY)
        s.text(160, 73 + i * 62, name, size=12.5, color=GREY)
    s.line(330, 20, 330, 310, color='#d1d5db', width=1)
    s.text(500, 26, 'grouped by theme: do this', size=14, weight='bold', color=GREEN)
    for i, (theme, who) in enumerate([('theme A: what they agree on', 'Smith 2015, Lee 2020'),
                                      ('theme B: where they differ', 'Okafor 2018, Bello 2023')]):
        y = 46 + i * 86
        s.rect(380, y, 240, 66, '#dbeafe', stroke=BLUE)
        s.text(500, y + 28, theme, size=12.5, weight='bold', color=BLUE)
        s.text(500, y + 48, who, size=11.5, color=GREY)
    s.line(500, 200, 500, 236, color=ORANGE, width=2.5)
    s.add(f'<polygon points="500,244 494,232 506,232" fill="{ORANGE}"/>')
    s.rect(380, 248, 240, 54, '#fef3c7', stroke=ORANGE)
    s.text(500, 272, 'the gap: nobody has yet …', size=12.5, weight='bold', color=ORANGE)
    s.text(500, 290, 'which is what your study does', size=11.5, color=GREY)
    s.save('rs-lit-review-shapes.svg', OUT)


def scope_scale():
    s = Svg(660, 230, 'Scoping a research question on a scale from too broad to too narrow, using the weather study. Too broad: '
                      'make weather forecasting accurate, which is a whole career. Just right: how accurate are three free weather '
                      'apps for next-day rain and temperature in Lagos over four weeks, which one person can answer convincingly. '
                      'Too narrow: was one app right about rain on one Tuesday, which nobody would care about')
    s.add(f'<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fecaca"/><stop offset="0.5" '
          f'stop-color="#bbf7d0"/><stop offset="1" stop-color="#fecaca"/></linearGradient></defs>')
    s.rect(30, 70, 600, 26, 'url(#g)', stroke=INK)
    items = [(80, 'too broad', '"Make weather forecasts', 'accurate": a career'),
             (330, 'just right', '"How accurate are 3 free apps', 'for next-day rain in Lagos, 4 weeks?"'),
             (580, 'too narrow', '"Was one app right about', 'rain one Tuesday?": so what?')]
    for x, head, l1, l2 in items:
        col = GREEN if head == 'just right' else '#dc2626'
        s.add(f'<polygon points="{x},{100} {x - 8},{116} {x + 8},{116}" fill="{col}"/>')
        s.text(x, 60, head, size=14, weight='bold', color=col)
        s.text(x, 140, l1, size=12)
        s.text(x, 158, l2, size=12)
    s.text(330, 205, 'aim for one question you can answer convincingly in one focused piece of work', size=12.5, color=GREY)
    s.save('rs-scope-scale.svg', OUT)


# Lesson 04: one worked week of the weather study. The lesson quotes these numbers, so they are asserted here.
WEEK = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
APP_SAYS_RAIN = [True, True, False, True, False, False, True]     # app's chance of rain is 50% or more
GAUGE_RAIN = [True, False, False, True, True, False, True]        # gauge caught 1 mm or more
FORECAST_MAX = [30, 29, 31, 30, 32, 31, 29]                       # app's forecast high, °C
ACTUAL_MAX = [28, 29, 33, 30, 31, 30, 28]                         # measured high, °C
RED = '#dc2626'


def week_numbers():
    hits = sum(a == g for a, g in zip(APP_SAYS_RAIN, GAUGE_RAIN))
    errors = [abs(f - a) for f, a in zip(FORECAST_MAX, ACTUAL_MAX)]
    assert hits == 5 and round(100 * hits / 7) == 71
    assert errors == [2, 0, 2, 0, 1, 1, 1] and sum(errors) / 7 == 1.0
    # the "tomorrow will be like today" guess: Monday's guess is Sunday's rain from the week before (dry)
    persistence = [False] + GAUGE_RAIN[:-1]
    p_hits = sum(p == g for p, g in zip(persistence, GAUGE_RAIN))
    assert persistence == [False, True, False, False, True, True, False] and p_hits == 2
    return hits, errors, p_hits


def question_funnel():
    s = Svg(660, 330, 'The funnel from topic to hypothesis, using the weather study. Top, widest: the topic, weather apps in '
                      'Lagos, which is a direction, not something you can answer. Middle: the question, how often is each free '
                      'app right about tomorrow\'s rain, over four weeks of rainy season, which you can answer. Bottom, '
                      'narrowest: the hypothesis, each app is right about rain more often than simply guessing tomorrow will be '
                      'like today, a predicted answer that could turn out false')
    rows = [('topic', 'weather apps in Lagos', 'a direction: you can\'t answer it', '#dbeafe', 640),
            ('question', 'how often is each app right about tomorrow\'s rain, over 4 weeks?', 'answerable: you know when you\'re done', '#d1fae5', 540),
            ('hypothesis', 'each app beats "tomorrow will be like today"', 'a predicted answer that could be wrong', '#fef3c7', 440)]
    for i, (name, text, note, fill, w) in enumerate(rows):
        x, y = 330 - w / 2, 15 + i * 105
        nxt = rows[i + 1][4] if i + 1 < len(rows) else w - 80
        s.add(f'<polygon points="{x},{y} {x + w},{y} {330 + nxt / 2},{y + 95} {330 - nxt / 2},{y + 95}" fill="{fill}" '
              f'stroke="{INK}" stroke-width="1.4"/>')
        s.text(330, y + 26, name, size=15, weight='bold', color=BLUE)
        s.text(330, y + 50, text, size=12.5, weight='bold')
        s.text(330, y + 72, note, size=12, color=GREY)
    s.save('rs-question-funnel.svg', OUT)


def rain_week():
    hits, _, p_hits = week_numbers()
    s = Svg(660, 300, 'One week of the weather study, scored for rain. For each day, Monday to Sunday, the top row shows whether '
                      'the app said rain (its chance of rain was 50 percent or more) and the second row whether the rain gauge '
                      'caught 1 millimetre or more. The app was right on Monday, Wednesday, Thursday, Saturday and Sunday, five '
                      'days out of seven, a hit rate of 71 percent. On Tuesday it said rain and none fell, a false alarm; on '
                      'Friday it said dry and rain fell, a missed rain')
    s.text(20, 80, 'app said rain?', size=12.5, weight='bold', anchor='start')
    s.text(20, 140, 'gauge: 1 mm+?', size=12.5, weight='bold', anchor='start')
    s.text(20, 200, 'right?', size=12.5, weight='bold', anchor='start')
    for i, (day, a, g) in enumerate(zip(WEEK, APP_SAYS_RAIN, GAUGE_RAIN)):
        x = 150 + i * 70
        s.text(x + 28, 36, day, size=13, weight='bold')
        for y, v in ((55, a), (115, g)):
            s.rect(x, y, 56, 40, '#dbeafe' if v else '#f3f4f6', stroke=GREY)
            s.text(x + 28, y + 26, 'rain' if v else 'dry', size=12.5, color=BLUE if v else GREY, weight='bold' if v else 'normal')
        ok = a == g
        s.rect(x, 175, 56, 40, '#d1fae5' if ok else '#fee2e2', stroke=GREEN if ok else RED)
        s.text(x + 28, 201, 'yes' if ok else 'no', size=13, weight='bold', color=GREEN if ok else RED)
        if not ok:
            s.text(x + 28, 233, 'false alarm' if a else 'missed rain', size=11.5, color=RED)
    s.text(330, 275, f'hit rate = {hits} right ÷ 7 days = {round(100 * hits / 7)}%', size=15, weight='bold', color=GREEN)
    s.save('rs-rain-week.svg', OUT)


def temp_week():
    _, errors, _ = week_numbers()
    s = Svg(660, 330, 'The same week scored for temperature. For each day the blue dot is the app\'s forecast high and the '
                      'orange dot is the measured high, in degrees Celsius, on a scale from 27 to 34. The grey gap between them '
                      'is that day\'s error, ignoring which way it was wrong: 2, 0, 2, 0, 1, 1 and 1 degrees. Their average is 7 '
                      'divided by 7, an average error of 1.0 degree')
    y0, top, lo, hi = 250, 40, 27, 34
    ty = lambda t: y0 - (t - lo) * (y0 - top) / (hi - lo)
    for t in range(lo, hi + 1):
        s.line(70, ty(t), 620, ty(t), color='#e5e7eb', width=1)
        s.text(60, ty(t) + 4, f'{t}°', size=11.5, color=GREY, anchor='end')
    for i, (day, f, a, e) in enumerate(zip(WEEK, FORECAST_MAX, ACTUAL_MAX, errors)):
        x = 110 + i * 78
        if e:
            s.line(x, ty(f), x, ty(a), color=GREY, width=4)
        s.circle(x - (4 if not e else 0), ty(f), 7, BLUE)
        s.circle(x + (4 if not e else 0), ty(a), 7, ORANGE)
        s.text(x, y0 + 22, day, size=12.5, weight='bold')
        s.text(x, y0 + 40, f'off by {e}°', size=11.5, color=GREY)
    s.circle(90, 18, 6, BLUE); s.text(102, 22, 'app forecast high', size=12, anchor='start')
    s.circle(260, 18, 6, ORANGE); s.text(272, 22, 'measured high', size=12, anchor='start')
    s.text(330, 318, f'average error = ({" + ".join(map(str, errors))}) ÷ 7 = {sum(errors) / 7:.1f}°C', size=14.5,
           weight='bold', color=GREEN)
    s.save('rs-temp-week.svg', OUT)


def variables():
    s = Svg(660, 320, 'The four kinds of variable in the weather study. The independent variable, which app, is what you '
                      'change; an arrow runs from it to the dependent variable, the rain hit rate and temperature error, which '
                      'is what you measure. Below, the controlled variables are held the same for every app: the same time of '
                      'reading, the same location setting, the same rain gauge. Above, a confound sneaks in with a dashed '
                      'arrow: if you read app A at 6 pm but app B at 10 pm, app B has seen four more hours of weather, and that, '
                      'not the app, could be why it scores better')
    s.rect(30, 110, 200, 80, '#dbeafe', stroke=BLUE, width=2)
    s.text(130, 140, 'independent', size=14, weight='bold', color=BLUE)
    s.text(130, 162, 'which app: A, B or C', size=12.5)
    s.text(130, 180, 'you change it', size=11.5, color=GREY)
    s.rect(430, 110, 200, 80, '#d1fae5', stroke=GREEN, width=2)
    s.text(530, 140, 'dependent', size=14, weight='bold', color=GREEN)
    s.text(530, 162, 'hit rate, temperature error', size=12.5)
    s.text(530, 180, 'you measure it', size=11.5, color=GREY)
    s.line(232, 150, 420, 150, color=INK, width=2.5)
    s.add(f'<polygon points="428,150 416,144 416,156" fill="{INK}"/>')
    s.text(330, 142, 'does it affect?', size=12, color=GREY)
    s.rect(130, 230, 400, 70, '#f3f4f6', stroke=GREY)
    s.text(330, 254, 'controlled: kept the same for every app', size=13.5, weight='bold')
    s.text(330, 276, 'read at 8 pm · same Lagos location · same rain gauge', size=12.5, color=GREY)
    s.rect(200, 15, 260, 62, '#fee2e2', stroke=RED, width=2)
    s.text(330, 38, 'confound: sneaks in', size=13.5, weight='bold', color=RED)
    s.text(330, 58, 'app A read at 6 pm, app B at 10 pm', size=12, color=RED)
    s.line(390, 79, 470, 106, color=RED, width=2, dash='6 4')
    s.add(f'<polygon points="478,109 465,108 470,98" fill="{RED}"/>')
    s.save('rs-variables.svg', OUT)


# Lesson 05: an example of four weeks' results against the baselines. Made-up numbers, labelled as such in the lesson.
DAYS = 28
RAINY_DAYS = 16
BASELINE_HITS = {'always "rain"': 16, '"like today"': 17, 'app A': 18, 'app B': 22, 'app C': 15}


def same_days_design():
    s = Svg(660, 300, 'Two ways to schedule the weather study over four weeks. Top, unfair: app A is read in week 1, app B in '
                      'week 2 and app C in week 3, so each app faces different weather and a stormy week can make one app look '
                      'bad. Bottom, fair: all three apps are read every evening for all four weeks, in a shuffled order, so '
                      'every app faces exactly the same weather and the only difference left is the app')
    s.text(20, 30, 'unfair: one app per week', size=14, weight='bold', color=RED, anchor='start')
    for w, lab in enumerate(['app A', 'app B', 'app C', '—']):
        s.rect(40 + w * 150, 45, 140, 50, '#fee2e2' if lab != '—' else '#f3f4f6', stroke=GREY)
        s.text(110 + w * 150, 70, f'week {w + 1}: {lab}', size=12.5, weight='bold')
        s.text(110 + w * 150, 87, ['dry spell', 'storms', 'mixed', ''][w], size=11.5, color=GREY)
    s.text(20, 140, 'fair: every app, every day', size=14, weight='bold', color=GREEN, anchor='start')
    for w in range(4):
        for k, lab in enumerate(['A', 'B', 'C']):
            s.rect(40 + w * 150, 155 + k * 30, 140, 26, '#d1fae5', stroke=GREY)
            s.text(110 + w * 150, 173 + k * 30, f'week {w + 1}: app {lab}', size=12)
    s.text(330, 268, 'same weather for all three · read in a shuffled order each evening', size=12.5, color=GREY)
    s.text(330, 288, 'the only thing left that differs is the app', size=13, weight='bold', color=GREEN)
    s.save('rs-same-days.svg', OUT)


def baselines_chart():
    pct = {k: round(100 * v / DAYS) for k, v in BASELINE_HITS.items()}
    assert BASELINE_HITS['always "rain"'] == RAINY_DAYS
    assert pct == {'always "rain"': 57, '"like today"': 61, 'app A': 64, 'app B': 79, 'app C': 54}
    best_simple = max(pct['always "rain"'], pct['"like today"'])
    assert [k for k in ('app A', 'app B', 'app C') if pct[k] <= best_simple] == ['app C']
    s = Svg(660, 330, 'An example of four weeks of results, 28 days, compared with two simple baselines. Always saying rain is '
                      'right on the 16 rainy days, 57 percent. Guessing tomorrow will be like today is right on 17 days, 61 '
                      'percent. App A is right on 18 days, 64 percent, barely above the guesses. App B is right on 22 days, 79 '
                      'percent, clearly better. App C is right on 15 days, 54 percent, worse than simply always saying rain. A '
                      'dashed line marks the best simple guess, 61 percent')
    y0, top = 270, 40
    sy = lambda v: y0 - v / 100 * (y0 - top)
    for v in (0, 25, 50, 75, 100):
        s.line(80, sy(v), 630, sy(v), color='#e5e7eb', width=1)
        s.text(70, sy(v) + 4, f'{v}%', size=11.5, color=GREY, anchor='end')
    s.line(80, sy(best_simple), 630, sy(best_simple), color=ORANGE, width=2, dash='6 4')
    for i, (k, v) in enumerate(BASELINE_HITS.items()):
        x = 110 + i * 105
        simple = not k.startswith('app')
        col = GREY if simple else (RED if pct[k] <= best_simple else BLUE)
        s.rect(x, sy(pct[k]), 70, y0 - sy(pct[k]), col, opacity=0.8)
        s.text(x + 35, sy(pct[k]) + 22, f'{v}/28', size=12.5, weight='bold', color='#ffffff')
        s.text(x + 35, sy(pct[k]) + 40, f'{pct[k]}%', size=12.5, weight='bold', color='#ffffff')
        s.text(x + 35, y0 + 20, k, size=12.5, weight='bold')
        s.text(x + 35, y0 + 37, 'simple guess' if simple else 'forecast app', size=11, color=GREY)
    s.text(632, sy(best_simple) - 6, 'best guess', size=11.5, color=ORANGE, anchor='end', weight='bold')
    s.text(330, 22, 'example: hit rate over 28 rainy-season days', size=14, weight='bold')
    s.save('rs-baselines.svg', OUT)


VALIDITY = [('internal', 'is the difference down to the app?', 'all apps, same days, same time', BLUE),
            ('construct', 'are you measuring what you mean?', 'gauge read at 7 am: 7 hours spill over', GREEN),
            ('external', 'does it hold beyond your setup?', 'one season, one area of Lagos', ORANGE),
            ('statistical', 'is the difference bigger than luck?', '28 days: 2 days\' gap may be chance', '#7c3aed')]


def validity_grid():
    assert [v[0] for v in VALIDITY] == ['internal', 'construct', 'external', 'statistical']
    s = Svg(660, 300, 'The four kinds of validity, each with its question and a threat from the weather study. Internal: is the '
                      'difference down to the app? Guarded by reading all apps on the same days at the same time. Construct: are '
                      'you measuring what you mean? Reading the gauge at 7 am means 7 hours of the next day spill into each '
                      'reading. External: does the result hold beyond your setup? Only one season and one area of Lagos were '
                      'tested. Statistical: is the difference bigger than luck? Over 28 days, a gap of 2 days may be chance')
    for i, (name, q, ex, col) in enumerate(VALIDITY):
        x, y = 20 + (i % 2) * 320, 20 + (i // 2) * 140
        s.rect(x, y, 300, 125, '#ffffff', stroke=col, width=2.5)
        s.text(x + 150, y + 32, f'{name} validity', size=15, weight='bold', color=col)
        s.text(x + 150, y + 60, q, size=12.5, weight='bold')
        s.text(x + 150, y + 90, 'weather study:', size=11.5, color=GREY)
        s.text(x + 150, y + 108, ex, size=12, color=GREY)
    s.save('rs-validity.svg', OUT)


# Lesson 06: app B (22/28) against "tomorrow will be like today" (17/28), from lesson 05's example, split by day.
PAIRED = {'both right': 15, 'only app B right': 7, 'only the guess right': 2, 'both wrong': 4}


def binom_tail(n, k):
    from math import comb
    return sum(comb(n, i) for i in range(k, n + 1)), 2 ** n


def paired_days():
    p = PAIRED
    assert sum(p.values()) == DAYS
    assert p['both right'] + p['only app B right'] == BASELINE_HITS['app B']
    assert p['both right'] + p['only the guess right'] == BASELINE_HITS['"like today"']
    s = Svg(660, 300, 'The 28 days of the example split four ways, comparing app B with the guess that tomorrow will be like '
                      'today. On 15 days both were right and on 4 days both were wrong; those 19 days say nothing about which is '
                      'better, so they are greyed out. On 7 days only app B was right, and on 2 days only the guess was right. '
                      'Only these 9 days where they disagree count: app B won 7 of them')
    cols = {'both right': '#f3f4f6', 'only app B right': BLUE, 'only the guess right': ORANGE, 'both wrong': '#9ca3af'}
    i = 0
    for k, n in p.items():
        for _ in range(n):
            x, y = 40 + (i % 14) * 42, 40 + (i // 14) * 48
            s.rect(x, y, 36, 40, cols[k], stroke=GREY)
            i += 1
    legend = [(40, 'both right: 15', '#9ca3af'), (200, 'only app B right: 7', BLUE), (390, 'only guess right: 2', ORANGE),
              (560, 'both wrong: 4', '#6b7280')]
    for x, t, c in legend:
        s.text(x, 170, t, size=12.5, weight='bold', color=c, anchor='start')
    s.text(330, 215, 'the 19 grey days can\'t tell you which is better: they agreed', size=13, color=GREY)
    s.text(330, 245, 'only the 9 days they disagreed count: app B won 7, the guess won 2', size=14, weight='bold')
    s.text(330, 275, 'question: could 7 out of 9 happen by luck?', size=13.5, weight='bold', color=GREEN)
    s.save('rs-paired-days.svg', OUT)


def coin_flip_test():
    hits4, total4 = binom_tail(9, 7)
    hits8, total8 = binom_tail(18, 14)
    assert (hits4, total4) == (46, 512) and round(hits4 / total4, 2) == 0.09
    assert (hits8, total8) == (4048, 262144) and round(hits8 / total8, 3) == 0.015
    from math import comb
    s = Svg(680, 340, 'The coin-flip test. If app B and the guess were really equally good, each disagreement day would be a '
                      'coin flip. Left, 4 weeks: the bars show how often each number of wins out of 9 would happen by luck; the '
                      'orange bars, 7 or more wins, add up to 46 in 512, about 0.09, so 7 out of 9 happens by luck about 9 times '
                      'in 100. Right, 8 weeks with the same pattern, 14 wins out of 18: the orange tail, 14 or more, adds up to '
                      'about 0.015, under 2 times in 100, so luck is a much poorer explanation')
    panels = [(20, 9, 7, '4 weeks: app B won 7 of 9', hits4 / total4), (350, 18, 14, '8 weeks: app B won 14 of 18', hits8 / total8)]
    for x0, n, k, title, pv in panels:
        w, base, h = 310, 260, 190
        peak = comb(n, n // 2) / 2 ** n
        bw = w / (n + 1)
        s.text(x0 + w / 2, 28, title, size=13.5, weight='bold')
        for i in range(n + 1):
            pr = comb(n, i) / 2 ** n
            bh = pr / peak * h
            s.rect(x0 + i * bw + 1, base - bh, bw - 2, bh, ORANGE if i >= k else '#cbd5e1')
            if n <= 9 or i % 3 == 0:
                s.text(x0 + i * bw + bw / 2, base + 16, str(i), size=11, color=GREY)
        s.text(x0 + w / 2, base + 36, 'wins out of ' + str(n) + ', if it were pure luck', size=11.5, color=GREY)
        s.text(x0 + w / 2, base + 62, f'chance of {k} or more by luck: p ≈ {pv:.2f}' if n == 9 else
               f'chance of {k} or more by luck: p ≈ {pv:.3f}', size=13, weight='bold', color=ORANGE)
    s.save('rs-coin-flip-test.svg', OUT)


# Lesson 07: honest mistake, grey zone, misconduct. Each band's examples come from the weather study.
INTEGRITY = [('honest mistake', 'fix it openly and log it', ['typed 32 for 23, then corrected it', 'with a dated note']),
             ('grey zone', 'questionable practices', ['dropping the storm week "as unusual"', 'trying thresholds until one wins']),
             ('misconduct', 'fabrication, falsification, plagiarism', ['filling a missed gauge reading', 'from memory; copying a review'])]


def integrity_spectrum():
    assert [b[0] for b in INTEGRITY] == ['honest mistake', 'grey zone', 'misconduct']
    s = Svg(660, 250, 'Research integrity as a spectrum, with weather-study examples. Left, green: an honest mistake, such as '
                      'typing 32 for 23 and then correcting it with a dated note, is fixed openly. Middle, amber: the grey zone '
                      'of questionable practices, such as dropping the storm week as unusual or trying thresholds until one '
                      'wins. Right, red: misconduct, which is fabrication, falsification or plagiarism, such as filling in a '
                      'missed gauge reading from memory or copying someone else\'s literature review')
    s.add('<defs><linearGradient id="ig" x1="0" x2="1"><stop offset="0" stop-color="#bbf7d0"/><stop offset="0.5" '
          'stop-color="#fde68a"/><stop offset="1" stop-color="#fecaca"/></linearGradient></defs>')
    s.rect(30, 30, 600, 30, 'url(#ig)', stroke=INK)
    for i, (name, sub, ex) in enumerate(INTEGRITY):
        x = 130 + i * 200
        col = [GREEN, '#b45309', RED][i]
        s.text(x, 90, name, size=15, weight='bold', color=col)
        s.text(x, 110, sub, size=12, color=GREY)
        s.text(x, 150, 'weather study:', size=11.5, color=GREY)
        s.text(x, 170, ex[0], size=12)
        s.text(x, 188, ex[1], size=12)
    s.text(330, 232, 'what keeps you safe across all three: keep the raw data, and report what you actually did', size=12.5,
           weight='bold')
    s.save('rs-integrity-spectrum.svg', OUT)


DATA_TRAIL = ['data-raw.csv: what you wrote down, never edited', 'corrections.md: each fix, dated, with the reason',
              'data.csv: raw data with the logged fixes applied', 'analyse.py', 'results.md']


def data_trail():
    assert DATA_TRAIL[0].startswith('data-raw.csv') and DATA_TRAIL[-1] == 'results.md'
    flowchart([(DATA_TRAIL[0], 'data'), (DATA_TRAIL[1], 'fixed'), (DATA_TRAIL[2], 'data'), (DATA_TRAIL[3], 'prog'),
               (DATA_TRAIL[4], 'fixed')], 'rs-data-trail.svg',
              'The data trail from notebook to results. data-raw.csv holds exactly what you wrote down and is never '
              'edited. corrections.md lists each fix with its date and reason. data.csv is the raw data with only those '
              'logged fixes applied. analyse.py reads data.csv and produces results.md. Anyone can follow every number in '
              'the results back to what was first written down', OUT,
              notes=['', 'apply only the logged fixes', '', 'scores it'])


def ethics_check():
    lines = ['digraph { bgcolor="white"; pad=0.25; rankdir=TB; nodesep=0.35; ranksep=0.3;',
             f'node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", color="{INK}", width=2.6];',
             f'edge [fontname="{FONT}", fontsize=12, color="{INK}"];',
             'q1 [label="Does it involve people or animals?\n(surveys, interviews, tests, photos, their data)", fillcolor="#dbeafe"];',
             'q2 [label="Does it use data someone else owns?\n(a weather service, a website, a dataset)", fillcolor="#dbeafe"];',
             'q3 [label="Do you gain if one answer wins?\n(you work for an app, someone pays you)", fillcolor="#dbeafe"];',
             'a1 [label="Get ethics-committee approval\nand informed consent BEFORE\ncollecting anything", fillcolor="#fee2e2"];',
             'a2 [label="Check its licence or terms;\ncredit it in the paper", fillcolor="#fef3c7"];',
             'a3 [label="Declare it as a\nconflict of interest", fillcolor="#fef3c7"];',
             'ok [label="Write the answers in plan.md\nunder Ethics, and carry on", fillcolor="#d1fae5"];',
             'q1 -> a1 [label="  yes"]; q1 -> q2 [label="  no"]; a1 -> q2;',
             'q2 -> a2 [label="  yes"]; q2 -> q3 [label="  no"]; a2 -> q3;',
             'q3 -> a3 [label="  yes"]; q3 -> ok [label="  no"]; a3 -> ok;',
             '{rank=same; q1; a1} {rank=same; q2; a2} {rank=same; q3; a3}',
             '}']
    save_dot('\n'.join(lines), 'rs-ethics-check.svg',
             'A three-question ethics check for a study. First: does it involve people or animals, through surveys, '
             'interviews, tests, photos or their data? If yes, get ethics-committee approval and informed consent before '
             'collecting anything. Second: does it use data someone else owns, such as a weather service, a website or a '
             'dataset? If yes, check its licence or terms and credit it in the paper. Third: do you gain if one answer '
             'wins, for example because you work for one of the app companies or someone pays you? If yes, declare it as a '
             'conflict of interest. After all three, write the answers in plan.md under Ethics and carry on', OUT)


# Lesson 08: each paper section, the file in the study folder that feeds it, and the order to write it in.
SECTIONS = [('Title', 'written last', 9), ('Abstract', 'the whole paper, shrunk', 8),
            ('Introduction', 'journal.md, lit-review.md (the gap)', 7), ('Related work', 'lit-review.md', 4),
            ('Method', 'plan.md: Method, Ethics', 2), ('Results', 'results.md, analyse.py output', 1),
            ('Discussion', 'results.md: boring explanations, threats', 3), ('Conclusion', 'results.md: the claims', 6),
            ('Acknowledgements', 'credits.md', 5), ('References', 'lit-review.md (checked)', 5)]


def paper_map():
    order = sorted({o for *_, o in SECTIONS})
    assert order == list(range(1, 10)) and [n for n, *_ in SECTIONS][:2] == ['Title', 'Abstract']
    s = Svg(660, 470, 'The sections of a paper, top to bottom, each with the file in your study folder that feeds it and the '
                      'order to write it in. Title: written last, ninth. Abstract: the whole paper shrunk, eighth. Introduction: '
                      'from journal.md and the gap in lit-review.md, seventh. Related work: from lit-review.md, fourth. Method: '
                      'from the Method and Ethics parts of plan.md, second. Results: from results.md and the analysis output, '
                      'first. Discussion: from the boring explanations and threats in results.md, third. Conclusion: from the '
                      'claims in results.md, sixth. Acknowledgements from credits.md and References from the checked '
                      'lit-review.md, both fifth. You read a paper top to bottom but write it from the middle out')
    s.text(40, 26, 'write', size=12.5, weight='bold', color=ORANGE, anchor='middle')
    s.text(190, 26, 'section (reading order)', size=12.5, weight='bold', color=BLUE)
    s.text(480, 26, 'comes from', size=12.5, weight='bold', color=GREEN)
    for i, (name, src, o) in enumerate(SECTIONS):
        y = 40 + i * 42
        s.add(f'<circle cx="40" cy="{y + 17}" r="14" fill="{ORANGE}"/>')
        s.text(40, y + 22, str(o), size=13, weight='bold', color='#ffffff')
        s.rect(80, y, 220, 34, '#dbeafe', stroke=BLUE)
        s.text(190, y + 22, name, size=13.5, weight='bold')
        s.line(302, y + 17, 330, y + 17, color=GREY, width=1.4)
        s.rect(332, y, 300, 34, '#d1fae5' if o < 8 else '#f3f4f6', stroke=GREY)
        s.text(482, y + 22, src, size=12, color=INK)
    s.save('rs-paper-map.svg', OUT)


def hourglass():
    s = Svg(700, 400, 'The hourglass shape of a paper. It starts wide, in the introduction, with the broad problem everyone '
                      'cares about (people plan their day around free weather apps), narrows to the gap (nobody has checked them '
                      'in Lagos) and to this paper\'s contribution. The narrow middle is the method and results: exactly what '
                      'was done and found, three apps, 28 days, one part of Lagos. It widens again in the discussion and '
                      'conclusion: what this means for people choosing an app, what it does not show, and what to study next')
    s.add(f'<polygon points="20,20 300,20 175,170 145,170" fill="#dbeafe" stroke="{BLUE}" stroke-width="2"/>')
    s.add(f'<rect x="145" y="170" width="30" height="60" fill="#fef3c7" stroke="{ORANGE}" stroke-width="2"/>')
    s.add(f'<polygon points="145,230 175,230 300,380 20,380" fill="#d1fae5" stroke="{GREEN}" stroke-width="2"/>')
    rows = [(36, 'introduction: the broad problem', 'people plan their day around free weather apps', BLUE),
            (100, 'the gap', 'nobody has checked them in Lagos', BLUE),
            (152, "this paper's contribution", 'the first such check, with baselines', BLUE),
            (200, 'method and results: the narrow middle', '3 apps · 28 days · one part of Lagos', ORANGE),
            (290, 'discussion', "what it means, and what it doesn't show", GREEN),
            (352, 'conclusion', 'what people choosing an app should know, and what next', GREEN)]
    for y, head, sub, col in rows:
        s.line(310 if y < 170 or y > 230 else 185, y, 335, y, color=col, width=1.2, dash='3 3')
        s.text(342, y, head, size=13, weight='bold', color=col, anchor='start')
        s.text(342, y + 17, sub, size=12, color=GREY, anchor='start')
    s.save('rs-hourglass.svg', OUT)


# Lesson 09: one results paragraph before and after revision. The lesson quotes both, and the word counts.
BEFORE = ('It is worth noting that, due to the fact that the forecasts were collected over a relatively short period of '
          'time, it was not possible for a statistically significant difference to be established between the application '
          'and the guess, although the tool did appear to perform quite well, with the program being correct on 22 of '
          'the 28 days.')
AFTER = ('App B was right about rain on 22 of 28 days, against 17 for the "like today" guess. Over four weeks, this '
         'lead was not statistically significant (p ≈ 0.09), so a longer study is needed.')
FILLER = ['It is worth noting that,', 'due to the fact that', 'relatively', 'it was not possible for', 'quite',
          'did appear to']
NAMES = ['the application', 'the tool', 'the program']


def wrap(text, width):
    lines, cur = [], ''
    for w in text.split():
        if len(cur) + len(w) + 1 > width:
            lines.append(cur)
            cur = w
        else:
            cur = f'{cur} {w}'.strip()
    return lines + [cur]


def before_after():
    nb, na = len(BEFORE.split()), len(AFTER.split())
    assert (nb, na) == (59, 36) and round(100 * (1 - na / nb)) == 39 and all(f in BEFORE for f in FILLER) and all(n in BEFORE for n in NAMES)
    assert '22 of 28' in AFTER and '17' in AFTER and 'p ≈ 0.09' in AFTER
    s = Svg(680, 420, f'One results paragraph before and after revision. Before, {nb} words: it opens with filler (it is worth '
                      'noting that, due to the fact that), hides who did what in the passive, calls app B three different '
                      'names (the application, the tool, the program), and buries the actual result, 22 of 28 days, at the '
                      f'very end without the baseline\'s score. After, {na} words: the result comes first with its baseline '
                      '(22 of 28 days against 17), then the test (p about 0.09), then what follows (a longer study is '
                      'needed). Same facts, about 40 percent fewer words')
    s.text(20, 28, f'before: {nb} words', size=14, weight='bold', color=RED, anchor='start')
    s.rect(20, 38, 640, 160, '#fef2f2', stroke=RED)
    for i, line in enumerate(wrap(BEFORE, 92)):
        s.text(34, 64 + i * 22, line, size=12.5, anchor='start')
    notes = ['filler: "it is worth noting", "due to the fact that", "quite"', 'one thing, three names: application, tool, program',
             'the result comes last, with no baseline score']
    for i, n in enumerate(notes):
        s.text(34, 150 + i * 16, '• ' + n, size=11.5, color=RED, anchor='start')
    s.text(20, 232, f'after: {na} words', size=14, weight='bold', color=GREEN, anchor='start')
    s.rect(20, 242, 640, 140, '#f0fdf4', stroke=GREEN)
    for i, line in enumerate(wrap(AFTER, 92)):
        s.text(34, 268 + i * 22, line, size=12.5, anchor='start')
    for i, n in enumerate(['result first, with its baseline', 'one name: app B', 'then the test, then what follows']):
        s.text(34, 330 + i * 16, '• ' + n, size=11.5, color=GREEN, anchor='start')
    s.text(340, 408, 'same facts, about 40% fewer words', size=13, weight='bold')
    s.save('rs-before-after.svg', OUT)


CHAIN = [('We measured rain with a ', 'straight-sided tin', '.'),
         ('The tin', ' stood in the open, away from ', 'roofs and trees', '.'),
         ('Roofs and trees', ' shelter a gauge, so it ', 'catches less rain', '.'),
         ('Less rain', ' in the gauge would make every app look worse on wet days.')]


def old_new_chain():
    s = Svg(680, 260, 'Old information before new. Four sentences about the rain gauge, each starting with what the previous '
                      'one ended on. Sentence one ends with a straight-sided tin; sentence two starts with the tin and ends '
                      'with roofs and trees; sentence three starts with roofs and trees and ends with catching less rain; '
                      'sentence four starts with less rain. Arrows link each new idea at the end of a sentence to the start of '
                      'the next, which is why the paragraph reads smoothly')
    ys = [40, 95, 150, 205]
    ends = []
    for k, (y, parts) in enumerate(zip(ys, CHAIN)):
        spans, x_end = [], 24
        for j, part in enumerate(parts):
            linked = (j == 0 and k > 0) or (k < len(CHAIN) - 1 and j == len(parts) - 2)
            style = f' font-weight="bold" fill="{BLUE}"' if linked else ''
            spans.append(f'<tspan{style}>{part}</tspan>')
            if linked and j > 0:
                ends.append(x_end + len(part) * 3.6)
            x_end += len(part) * 7.2
        s.add(f'<text x="24" y="{y}" font-family="{FONT}" font-size="13.5" fill="{INK}" xml:space="preserve">'
              + ''.join(spans) + '</text>')
    for (y1, y2), x1 in zip(((40, 95), (95, 150), (150, 205)), ends):
        s.line(x1, y1 + 6, 60, y2 - 16, color=ORANGE, width=1.6, dash='4 3')
        s.add(f'<polygon points="56,{y2 - 13} 66,{y2 - 20} 58,{y2 - 23}" fill="{ORANGE}"/>')
    s.text(340, 248, 'each sentence starts with what the last one ended on: old, then new', size=12.5, weight='bold',
           color=GREY)
    s.save('rs-old-new.svg', OUT)


OUTLINE = [('We measured three free apps against a home gauge for 28 days.', True),
           ('The best app beat a simple guess, but not by more than luck allows.', True),
           ('The gauge was read at 7 am, so some rain landed in the wrong day.', True),
           ('Rain is very important in Lagos for many reasons.', False),
           ('A longer study, across seasons, would settle the question.', True)]


def reverse_outline():
    assert sum(ok for _, ok in OUTLINE) == 4
    s = Svg(680, 285, 'A reverse outline of a discussion section. Each paragraph is reduced to its first sentence, listed in '
                      'order: we measured three apps for 28 days; the best app beat a simple guess but not by more than luck; '
                      'the gauge was read at 7 am so some rain landed on the wrong day; rain is very important in Lagos for '
                      'many reasons; a longer study would settle the question. Four of them form an argument, but the fourth '
                      'is general background that does not move the argument on, so it is marked to cut or rewrite')
    s.text(20, 26, 'first sentence of each paragraph, in order', size=14, weight='bold', anchor='start')
    for i, (t, ok) in enumerate(OUTLINE):
        y = 42 + i * 42
        s.rect(20, y, 640, 34, '#f0fdf4' if ok else '#fef2f2', stroke=GREEN if ok else RED)
        s.text(36, y + 22, f'¶{i + 1}  {t}', size=12.5, anchor='start')
        s.text(648, y + 22, 'moves the argument on' if ok else 'cut or rewrite', size=11.5, weight='bold',
               color=GREEN if ok else RED, anchor='end')
    s.text(340, 272, 'if the first sentences alone don\'t make an argument, fix the structure before the sentences', size=12.5,
           color=GREY)
    s.save('rs-reverse-outline.svg', OUT)


# ---------- 10: figures ----------

HIT_PCT = {'app A': 64, 'app B': 79, 'app C': 54}
TEMP_ERR = {'app A': 1.2, 'app B': 0.7, 'app C': 2.0}     # average error in the forecast high, °C (lesson 06)


def truncated_axis():
    pct = {k: round(100 * BASELINE_HITS[k] / DAYS) for k in HIT_PCT}
    assert pct == HIT_PCT
    honest = HIT_PCT['app B'] / HIT_PCT['app C']
    cut = (HIT_PCT['app B'] - 50) / (HIT_PCT['app C'] - 50)
    assert round(honest, 2) == 1.46 and round(cut, 2) == 7.25
    s = Svg(680, 330, 'The same three hit rates drawn twice. Left, honest: the axis starts at 0, and app A 64 percent, app B '
                      '79 percent and app C 54 percent look like what they are, app B about one and a half times app C. Right, '
                      'misleading: the axis starts at 50 percent, so app B\'s bar is about seven times as tall as app C\'s, '
                      'although the numbers have not changed')
    for panel, (x0, lo, title, col) in enumerate([(60, 0, 'axis from 0: honest', BLUE), (390, 50, 'axis from 50: misleading', RED)]):
        y0, top = 260, 60
        sy = lambda v: y0 - (v - lo) / (100 - lo) * (y0 - top)
        for v in range(lo, 101, 25 if lo == 0 else 10):
            s.line(x0, sy(v), x0 + 230, sy(v), color='#e5e7eb', width=1)
            s.text(x0 - 8, sy(v) + 4, f'{v}%', size=11, color=GREY, anchor='end')
        for i, (k, v) in enumerate(HIT_PCT.items()):
            x = x0 + 20 + i * 72
            s.rect(x, sy(v), 50, y0 - sy(v), col, opacity=0.85)
            s.text(x + 25, sy(v) - 6, f'{v}%', size=12, weight='bold')
            s.text(x + 25, y0 + 18, k, size=12)
        s.text(x0 + 115, 36, title, size=14, weight='bold', color=col)
    s.text(175, 312, f'B is {honest:.1f} times C', size=13, weight='bold', color=BLUE)
    s.text(505, 312, f'B looks {cut:.1f} times C', size=13, weight='bold', color=RED)
    s.save('rs-truncated-axis.svg', OUT)


def figure_anatomy():
    assert min(TEMP_ERR, key=TEMP_ERR.get) == 'app B' and max(TEMP_ERR, key=TEMP_ERR.get) == 'app C'
    s = Svg(700, 380, 'The anatomy of a good results figure, using the average error in each app\'s forecast high: app A 1.2, '
                      'app B 0.7 and app C 2.0 degrees Celsius. Labels point to five parts: the axis says what is measured and in '
                      'what unit; the axis starts at zero; each bar carries its own value, so no legend is needed; one colour '
                      'means one thing; and the caption underneath says what to see, so the figure stands on its own')
    x0, y0, top = 110, 250, 70
    sy = lambda v: y0 - v / 2.5 * (y0 - top)
    for v in (0, 0.5, 1.0, 1.5, 2.0, 2.5):
        s.line(x0, sy(v), x0 + 270, sy(v), color='#e5e7eb', width=1)
        s.text(x0 - 8, sy(v) + 4, f'{v:.1f}', size=11, color=GREY, anchor='end')
    tops = {}
    for i, (k, v) in enumerate(TEMP_ERR.items()):
        x = x0 + 30 + i * 85
        s.rect(x, sy(v), 55, y0 - sy(v), BLUE, opacity=0.85)
        s.text(x + 27, sy(v) - 6, f'{v} °C', size=12, weight='bold')
        s.text(x + 27, y0 + 18, k, size=12)
        tops[k] = (x, sy(v))
    s.text(x0 - 30, 52, 'error in forecast high (°C)', size=12, weight='bold', anchor='start')
    s.text(240, 300, 'Figure 2. App B\'s daily high was closest: 0.7 °C off on an', size=12)
    s.text(240, 318, 'average day, against 2.0 °C for app C (28 days, Yaba).', size=12)
    cx, cy = tops['app C']
    notes = [((x0 + 130, 48), 70, 'axis: what, and in what unit'), ((cx + 50, cy - 10), 120, 'values on the bars: no legend'),
             ((cx + 55, cy + 60), 170, 'one colour, one meaning'), ((x0 + 272, y0), 254, 'the axis starts at zero'),
             ((400, 310), 300, 'caption says what to see')]
    for (tx, ty), y, t in notes:
        s.line(tx, ty, 500, y - 4, color=ORANGE, width=1.5)
        s.circle(tx, ty, 3.5, ORANGE)
        s.text(508, y, t, size=12.5, weight='bold', color='#b45309', anchor='start')
    s.text(240, 24, 'a figure a skimmer understands in 10 seconds', size=14, weight='bold')
    s.save('rs-figure-anatomy.svg', OUT)


# ---------- 11: paper types ----------

PAPER_TYPES = [('empirical', 'experiments and results', 'Results'),
               ('systems', 'a thing you built, measured', 'Design and Evaluation'),
               ('theory', 'definitions, theorems, proofs', 'the proofs'),
               ('hardware and robotics', 'a device tested in the real world', 'Experiments, often with a video'),
               ('survey', 'a map of a whole field', 'the taxonomy'),
               ('position', 'an argument for a direction', 'the argument'),
               ('short or workshop', 'one crisp idea, early evidence', 'a single result'),
               ('reproduction', 'someone else\'s result, checked', 'what matched and what did not')]


def paper_types():
    assert len(PAPER_TYPES) == 8
    s = Svg(700, 400, 'Eight kinds of paper, each with what its contribution is and the part of the paper that grows to carry '
                      'it: empirical, experiments, the Results; systems, a thing you built and measured, the design and '
                      'evaluation; theory, definitions and proofs; hardware and robotics, a device tested in the real world; '
                      'survey, a map of a field, the taxonomy; position, an argument; short or workshop, one crisp idea; '
                      'reproduction, someone else\'s result checked. The weather study is empirical, and short')
    s.text(30, 30, 'type', size=13, weight='bold', anchor='start')
    s.text(230, 30, 'the contribution is…', size=13, weight='bold', anchor='start')
    s.text(480, 30, 'the part that grows', size=13, weight='bold', anchor='start')
    for i, (t, c, part) in enumerate(PAPER_TYPES):
        y = 60 + i * 42
        ours = t in ('empirical', 'short or workshop')
        s.rect(20, y - 18, 660, 34, KNOWN if ours else '#f9fafb', stroke='#e5e7eb')
        s.text(30, y + 4, t, size=13, weight='bold', color=BLUE if ours else INK, anchor='start')
        s.text(230, y + 4, c, size=12.5, anchor='start')
        s.text(480, y + 4, part, size=12.5, color=GREY, anchor='start')
    s.text(350, 392, 'shaded: the weather study is an empirical paper, written as a short one', size=12.5, color=BLUE, weight='bold')
    s.save('rs-paper-types.svg', OUT)


# ---------- 12: citations ----------

MURPHY = dict(author='A. H. Murphy', year='1993', title='What is a good forecast? An essay on the nature of goodness in '
              'weather forecasting', journal='Weather and Forecasting', vol='8', issue='2', pages='281–293')
IEEE = '[1] A. H. Murphy, "What is a good forecast? An essay on the nature of goodness in weather forecasting," ' \
       'Weather and Forecasting, vol. 8, no. 2, pp. 281–293, 1993.'
APA = 'Murphy, A. H. (1993). What is a good forecast? An essay on the nature of goodness in weather forecasting. ' \
      'Weather and Forecasting, 8(2), 281–293.'


def two_styles():
    for ref in (IEEE, APA):
        for k in ('year', 'title', 'journal', 'pages'):
            assert MURPHY[k] in ref, (k, ref)
    assert 'Murphy, A. H.' in APA and 'A. H. Murphy' in IEEE
    s = Svg(700, 330, 'One source, Murphy 1993, What is a good forecast?, in two citation styles. IEEE, numeric: the text says '
                      '[1], and the reference list is numbered in order of first citation, with the initials first, the title in '
                      'quotation marks, and the year at the end. APA, author-year: the text says (Murphy, 1993), the list is '
                      'alphabetical by surname, and the year comes straight after the name. The facts are the same; only the order '
                      'and punctuation change, which is why a reference manager should do it for you')
    for y, name, intext, ref, col in [(40, 'IEEE (numeric)', 'in the text: "…as Murphy argued [1]."', IEEE, BLUE),
                                      (180, 'APA (author-year)', 'in the text: "…as Murphy (1993) argued."', APA, GREEN)]:
        s.text(30, y, name, size=14, weight='bold', color=col, anchor='start')
        s.text(30, y + 24, intext, size=12.5, anchor='start')
        for j, line in enumerate(wrap(ref, 92)):
            s.text(30, y + 56 + j * 18, line, size=12, color=INK, anchor='start')
    s.text(350, 318, 'same facts, different order and punctuation: let the tool format it', size=13, weight='bold', color=GREY)
    s.save('rs-two-styles.svg', OUT)


CITE_PIPE = [('lit-review.md: the sources you checked', 'data'), ('Zotero: one record per source', 'prog'),
             ('refs.bib: exported from Zotero', 'prog'), ('paper.md: [@murphy1993] where you cite', 'prog'),
             ('pandoc --citeproc --csl ieee.csl', 'prog'), ('paper.docx: numbered citations and reference list', 'fixed')]


def citation_pipeline():
    assert CITE_PIPE[0][0].startswith('lit-review.md') and CITE_PIPE[-1][0].startswith('paper.docx')
    flowchart(CITE_PIPE, 'rs-citation-pipeline.svg',
              'How references get into the paper: the sources checked in lit-review.md go into Zotero, one record each; Zotero '
              'exports refs.bib; paper.md cites them with keys like [@murphy1993]; pandoc with citeproc and the IEEE style file '
              'turns the keys into numbered citations and builds the reference list in paper.docx', OUT)


# ---------- 13: authoring tools ----------

HEADINGS = ['1. Introduction', '2. Related work', '3. Method', '4. Results', '5. Discussion', '6. Conclusion', 'References']


def styles_vs_direct():
    n = len(HEADINGS)
    assert n == 7
    s = Svg(700, 340, 'Direct formatting against styles. Left, direct formatting: each of the seven headings was made bold and '
                      '14 point by hand, two of them came out slightly different, and changing the heading font means seven '
                      'separate edits. Right, styles: every heading has the style Heading 1, defined once; changing that one '
                      'definition changes all seven, and the table of contents and numbering come for free')
    for x0, title, col, odd in [(30, 'direct formatting: 7 edits to change', RED, {2: '13 pt', 5: 'not bold'}),
                                (370, 'style "Heading 1": 1 edit to change', GREEN, {})]:
        s.text(x0 + 150, 30, title, size=13.5, weight='bold', color=col)
        for i, h in enumerate(HEADINGS):
            y = 64 + i * 36
            s.rect(x0, y - 18, 300, 28, '#f9fafb', stroke='#e5e7eb')
            s.text(x0 + 12, y + 1, h, size=13 if i not in odd else 12, weight='normal' if i in odd else 'bold', anchor='start')
            tag = odd.get(i, 'bold, 14 pt' if x0 < 300 else 'Heading 1')
            s.text(x0 + 290, y + 1, tag, size=11, color=RED if i in odd else GREY, anchor='end')
    s.text(350, 330, 'styles: change one definition, and every heading, the contents and the numbering follow', size=12.5,
           weight='bold', color=GREEN)
    s.save('rs-styles-vs-direct.svg', OUT)


# ---------- 14: venues ----------

PIPELINE = [('Choose the venue: fit, deadline, page limit, legitimacy', 'data'),
            ('Format to its template; anonymise if review is double-blind', 'prog'),
            ('Submit (and, if allowed, post a preprint)', 'prog'),
            ('Review: weeks for a conference, months for a journal', 'prog'),
            ('Decision: accept, revise, or reject', 'prog'),
            ('Camera-ready: final fixes, copyright form, published', 'fixed')]


def submission_pipeline():
    assert PIPELINE[0][0].startswith('Choose') and PIPELINE[-1][0].startswith('Camera-ready')
    flowchart(PIPELINE, 'rs-submission-pipeline.svg',
              'The path from finished paper to published paper: choose the venue for fit, deadline, page limit and legitimacy; '
              'format to its template and anonymise if review is double-blind; submit, posting a preprint if allowed; wait for '
              'review, weeks for a conference and months for a journal; get a decision, accept, revise or reject; then the '
              'camera-ready version is published',
              OUT)


# ---------- 15: peer review ----------

RESPONSES = [('R1: "28 days at one site can\'t support \'the most accurate app in Lagos\'."',
              'Agreed: the claim was too broad.', 'Abstract and Conclusion now say "at one site in Yaba, June 2026".'),
             ('R2: "Three apps were tested with no correction for multiple tests."',
              'Agreed, and it doesn\'t change the conclusion.', 'Results: Bonferroni line 0.05 / 3 ≈ 0.017; p ≈ 0.09 stays not significant.'),
             ('R5: "The authors should build a neural network to predict rain."',
              'Respectfully, out of scope: we evaluate apps, not build one.', 'No change; Conclusion names it as future work.')]


def response_letter():
    assert all(len(r) == 3 and all(r) for r in RESPONSES)
    assert round(0.05 / 3, 3) == 0.017
    s = Svg(720, 400, 'How a response letter is laid out, with three rows from the practice reviews of the weather paper. Each row '
                      'has the reviewer\'s comment quoted, your reply, and the exact change made to the paper. Reviewer 1 says 28 '
                      'days at one site cannot support the most accurate app in Lagos; the reply agrees and the abstract and '
                      'conclusion now name the site and month. Reviewer 2 says there was no correction for three tests; the reply '
                      'agrees and adds the Bonferroni line, 0.05 divided by 3, about 0.017, which leaves p about 0.09 not '
                      'significant. Reviewer 5 asks for a neural network; the reply politely says it is out of scope and names it '
                      'as future work')
    heads = [(20, 'the reviewer said (quoted)', GREY), (260, 'your reply', BLUE), (480, 'the change, and where', GREEN)]
    for x, t, c in heads:
        s.text(x, 30, t, size=13, weight='bold', color=c, anchor='start')
    for i, (said, reply, change) in enumerate(RESPONSES):
        y = 52 + i * 112
        s.rect(12, y, 696, 100, '#f9fafb', stroke='#e5e7eb')
        for x, txt, w, c in [(20, said, 30, INK), (260, reply, 26, BLUE), (480, change, 28, GREEN)]:
            for j, line in enumerate(wrap(txt, w)):
                s.text(x, y + 24 + j * 18, line, size=12, color=c, anchor='start')
    s.text(360, 392, 'every comment gets a reply, and every reply points to a change or a reason', size=13, weight='bold')
    s.save('rs-response-letter.svg', OUT)


# ---------- 16: presenting ----------

TALK = [('hook', 30, 'Which free app should a Lagos commuter trust?'), ('problem', 45, 'nobody checks the apps'),
        ('what we did', 60, '3 apps, home gauge, 28 days'), ('key result', 105, 'Figure 1: app B 79% vs guess 61%'),
        ('limits', 30, 'one site, one month, p ≈ 0.09'), ('takeaway', 30, 'check before you trust')]


def talk_budget():
    total = sum(t for _, t, _ in TALK)
    assert total == 300 and len(TALK) == 6
    key = dict((n, t) for n, t, _ in TALK)['key result']
    assert key == max(t for _, t, _ in TALK) and round(100 * key / total) == 35
    s = Svg(720, 250, 'A five-minute talk as a time budget of 300 seconds and six slides: hook 30 seconds, which free app should a '
                      'Lagos commuter trust; problem 45, nobody checks the apps; what we did 60, three apps, a home gauge, 28 days; '
                      'the key result 105, the biggest share at 35 percent, Figure 1 with app B at 79 percent against the guess at '
                      '61; limits 30, one site, one month, p about 0.09; takeaway 30, check before you trust')
    x, scale = 20, 680 / total
    cols = [GREY, GREY, BLUE, ORANGE, GREY, GREEN]
    for (name, t, line), c in zip(TALK, cols):
        w = t * scale
        s.rect(x, 50, w - 3, 60, c, opacity=0.85)
        s.text(x + w / 2, 76, name, size=12, weight='bold', color='#ffffff')
        s.text(x + w / 2, 96, f'{t} s', size=12, color='#ffffff')
        x += w
    y = 140
    for i, (name, t, line) in enumerate(TALK):
        s.text(20 + (i % 2) * 350, y + (i // 2) * 24, f'slide {i + 1}, {name}: {line}', size=12, anchor='start')
    s.text(360, 30, '5 minutes = 300 seconds, 6 slides: the key result gets the most time', size=14, weight='bold')
    s.save('rs-talk-budget.svg', OUT)


# ---------- 17-21: reports ----------

FRONT = ['title page', 'declaration or certification', 'dedication (optional)', 'acknowledgements',
         'abstract or executive summary', 'table of contents', 'lists of figures and tables']
BODY = ['introduction', 'the main chapters or sections', 'conclusion and recommendations']
BACK = ['references', 'appendices']


def report_anatomy():
    assert len(FRONT) == 7 and BACK == ['references', 'appendices']
    s = Svg(700, 360, 'The three parts of a report. Front matter, numbered in small Roman numerals i, ii, iii: title page, '
                      'declaration or certification, an optional dedication, acknowledgements, abstract or executive summary, '
                      'table of contents, and lists of figures and tables. The body, numbered 1, 2, 3 from the first page of the '
                      'introduction: introduction, the main chapters or sections, conclusion and recommendations. Back matter: '
                      'references and appendices')
    cols = [('front matter', 'pages i, ii, iii…', FRONT, GREY, 20), ('body', 'pages 1, 2, 3…', BODY, BLUE, 250),
            ('back matter', 'continues 1, 2, 3', BACK, GREEN, 480)]
    for title, num, items, col, x in cols:
        s.text(x + 100, 32, title, size=14, weight='bold', color=col)
        s.text(x + 100, 52, num, size=12, color=GREY)
        for i, it in enumerate(items):
            y = 70 + i * 38
            s.rect(x, y, 200, 30, col, opacity=0.15, stroke=col)
            s.text(x + 100, y + 20, it, size=12)
    s.text(350, 350, 'readers find things by these parts: an examiner turns straight to the abstract and the contents',
           size=12.5, weight='bold', color=GREY)
    s.save('rs-report-anatomy.svg', OUT)


TIN_D_CM = 10.0
VOLUMES_ML = [100, 200, 300, 400, 500]
MEASURED_MM = [12.5, 25.0, 37.5, 50.0, 62.5]


def gauge_calibration():
    area = math.pi * (TIN_D_CM / 2) ** 2
    assert round(area, 2) == 78.54
    theory = [10 * v / area for v in VOLUMES_ML]
    assert [round(t, 2) for t in theory] == [12.73, 25.46, 38.2, 50.93, 63.66]
    ratio = sum(m * t for m, t in zip(MEASURED_MM, theory)) / sum(t * t for t in theory)
    assert round(ratio, 4) == 0.9817 and round(100 * (ratio - 1), 1) == -1.8
    assert round(100 * 0.5 / 12.5, 1) == 4.0 and round(100 * 0.5 / 62.5, 1) == 0.8
    d_implied = TIN_D_CM / math.sqrt(ratio)
    assert round(d_implied, 2) == 10.09
    assert round(200 * 0.1 / TIN_D_CM, 1) == 2.0          # ±0.1 cm on the diameter is ±2% on the area
    assert abs(d_implied - TIN_D_CM) <= 0.1               # the 1.8% gap fits inside that
    assert round(100 * 5 / 100) == 5 and round(100 * 5 / 500) == 1   # jug ±5 mL
    assert round(10 * 80 / (math.pi * 4.0 ** 2), 2) == 15.92 and round(200 * 0.16 / 8.0) == 4   # lesson 18 quiz
    s = Svg(660, 360, 'Calibrating the tin rain gauge: water depth against volume poured. The straight line is the theory for a '
                      'tin 10.0 cm across, whose base is 78.54 square centimetres: 100 mL should stand 12.73 mm deep, 500 mL 63.66 '
                      'mm. The five measured depths, 12.5, 25.0, 37.5, 50.0 and 62.5 mm, sit just below the line, all about 1.8 '
                      'percent low. Error bars of plus or minus 0.5 mm show the ruler\'s reading uncertainty, which is 4 percent of '
                      'the smallest reading but under 1 percent of the largest')
    x0, y0, w, h = 80, 300, 520, 250
    sx = lambda v: x0 + v / 550 * w
    sy = lambda d: y0 - d / 70 * h
    for d in range(0, 71, 10):
        s.line(x0, sy(d), x0 + w, sy(d), color='#e5e7eb', width=1)
        s.text(x0 - 8, sy(d) + 4, str(d), size=11, color=GREY, anchor='end')
    for v in VOLUMES_ML:
        s.text(sx(v), y0 + 18, str(v), size=11, color=GREY)
    s.line(sx(0), sy(0), sx(550), sy(10 * 550 / area), color=BLUE, width=2)
    s.text(sx(470), sy(10 * 550 / area) - 6, 'theory: depth = volume / 78.54 cm²', size=12, color=BLUE, anchor='end')
    for v, m in zip(VOLUMES_ML, MEASURED_MM):
        s.line(sx(v), sy(m - 0.5), sx(v), sy(m + 0.5), color=ORANGE, width=2)
        s.circle(sx(v), sy(m), 5, ORANGE)
        s.text(sx(v) + 10, sy(m) + 16, f'{m}', size=11.5, color='#b45309', anchor='start')
    s.text(x0 + w / 2, y0 + 40, 'volume poured (mL)', size=12.5, weight='bold')
    s.text(x0 - 50, 36, 'depth (mm)', size=12.5, weight='bold', anchor='start')
    s.text(x0 + w / 2, 30, f'measured depths average {100 * (1 - ratio):.1f}% below theory', size=14, weight='bold')
    s.save('rs-gauge-calibration.svg', OUT)


PAPER_ORDER = ['Abstract', 'Introduction', 'Method', 'Results', 'Discussion', 'Conclusion']
TECH_ORDER = ['Executive summary (with the answer)', 'Recommendations', 'Background', 'Options compared',
              'Findings', 'Appendices: method and data']


def report_vs_paper():
    assert len(PAPER_ORDER) == len(TECH_ORDER) == 6
    s = Svg(680, 340, 'A research paper against a technical report, top to bottom. The paper builds up to its answer: abstract, '
                      'introduction, method, results, discussion, and the conclusion last. The technical report gives the answer '
                      'first: an executive summary that contains the answer, then the recommendations, then background, the '
                      'options compared, the findings, and the method and data moved to appendices. An arrow shows the conclusion '
                      'moving from the end of the paper to the front of the report')
    for x, title, items, col in [(40, 'research paper: builds to the answer', PAPER_ORDER, GREY),
                                 (380, 'technical report: answer first', TECH_ORDER, BLUE)]:
        s.text(x + 130, 30, title, size=13.5, weight='bold', color=col)
        for i, it in enumerate(items):
            y = 50 + i * 44
            hi = (x < 300 and it == 'Conclusion') or (x > 300 and i < 2)
            s.rect(x, y, 260, 34, ORANGE if hi else col, opacity=0.2 if not hi else 0.35, stroke=ORANGE if hi else col)
            s.text(x + 130, y + 22, it, size=12.5, weight='bold' if hi else 'normal')
    s.path(f'M 300 {50 + 5 * 44 + 17} C 340 {50 + 5 * 44 + 17}, 340 67, 380 67', ORANGE, width=2.5)
    s.text(340, 330, 'a manager may read only the first page, so the answer goes there', size=12.5, weight='bold', color=GREY)
    s.save('rs-report-vs-paper.svg', OUT)


SIWES_CHAPTERS = [('Chapter 1: Introduction', 'SIWES, its aims, your placement'),
                  ('Chapter 2: The organisation', 'history, structure, what it does'),
                  ('Chapter 3: Work and experience', 'the logbook weeks, grouped by theme'),
                  ('Chapter 4: Problems and recommendations', 'what got in the way, what would help'),
                  ('Chapter 5: Conclusion', 'what you learned, in a page')]


def logbook_to_report():
    assert len(SIWES_CHAPTERS) == 5
    s = Svg(700, 330, 'How a SIWES logbook becomes the report. On the left, weekly logbook entries, week 1 to week 24. Arrows '
                      'group them by theme into Chapter 3, work and experience, which is the heart of the report. The other '
                      'chapters come from elsewhere: Chapter 1 introduces SIWES, its aims and your placement; Chapter 2 describes '
                      'the organisation; Chapter 4 the problems and recommendations; Chapter 5 concludes')
    for i, wk in enumerate(['week 1', 'week 2', 'week 3', '…', 'week 23', 'week 24']):
        y = 50 + i * 42
        s.rect(20, y, 120, 30, '#f3f4f6', stroke=GREY)
        s.text(80, y + 20, wk, size=12)
        if wk != '…':
            s.line(140, y + 15, 300, 50 + 2 * 54 + 17, color=GREY, width=1)
    s.text(80, 34, 'logbook', size=13.5, weight='bold')
    for i, (ch, what) in enumerate(SIWES_CHAPTERS):
        y = 50 + i * 54
        main = ch.startswith('Chapter 3')
        s.rect(300, y, 380, 40, BLUE if main else '#f9fafb', opacity=0.2 if main else 1, stroke=BLUE if main else '#e5e7eb')
        s.text(312, y + 17, ch, size=12.5, weight='bold', anchor='start')
        s.text(312, y + 33, what, size=11.5, color=GREY, anchor='start')
    s.text(490, 34, 'the report', size=13.5, weight='bold')
    s.save('rs-logbook-to-report.svg', OUT)


CHAPTERS = [('Chapter 1: Introduction', ['Introduction']), ('Chapter 2: Literature review', ['Related work']),
            ('Chapter 3: Methodology', ['Method']), ('Chapter 4: Results and discussion', ['Results', 'Discussion']),
            ('Chapter 5: Conclusion and recommendations', ['Conclusion'])]
PAPER_SECTIONS = ['Introduction', 'Related work', 'Method', 'Results', 'Discussion', 'Conclusion']


def paper_to_chapters():
    mapped = [sec for _, secs in CHAPTERS for sec in secs]
    assert mapped == PAPER_SECTIONS
    s = Svg(700, 360, 'How the sections of a short paper grow into the five chapters of a final-year project report. Introduction '
                      'becomes Chapter 1, with background, problem statement, aim and objectives, scope and significance. Related '
                      'work becomes Chapter 2, the literature review. Method becomes Chapter 3, methodology, in full detail. Results '
                      'and Discussion together become Chapter 4. Conclusion becomes Chapter 5, conclusion and recommendations. Each '
                      'chapter is several times longer than the section it came from')
    ys = {}
    for i, sec in enumerate(PAPER_SECTIONS):
        y = 50 + i * 48
        ys[sec] = y + 15
        s.rect(20, y, 160, 30, '#f3f4f6', stroke=GREY)
        s.text(100, y + 20, sec, size=12.5)
    s.text(100, 34, 'paper section', size=13.5, weight='bold')
    s.text(470, 34, 'report chapter', size=13.5, weight='bold')
    for i, (ch, secs) in enumerate(CHAPTERS):
        y = 50 + i * 58
        s.rect(300, y, 380, 40, BLUE, opacity=0.15, stroke=BLUE)
        s.text(490, y + 25, ch, size=12.5, weight='bold')
        for sec in secs:
            s.line(180, ys[sec], 300, y + 20, color=BLUE, width=1.5)
    s.text(350, 350, 'same study, more room: each chapter is several times its section', size=12.5, weight='bold', color=GREY)
    s.save('rs-paper-to-chapters.svg', OUT)


MATRIX = {'app A': {'rain': 3, 'temp': 3, 'data': 4, 'ads': 3},
          'app B': {'rain': 5, 'temp': 5, 'data': 3, 'ads': 2},
          'app C': {'rain': 1, 'temp': 1, 'data': 5, 'ads': 4}}
WEIGHTS = {'rain': 0.5, 'temp': 0.2, 'data': 0.15, 'ads': 0.15}
WEIGHTS_ALT = {'rain': 0.3, 'temp': 0.2, 'data': 0.35, 'ads': 0.15}


def decision_matrix():
    for w in (WEIGHTS, WEIGHTS_ALT):
        assert round(sum(w.values()), 2) == 1.0
    tot = {a: round(sum(WEIGHTS[k] * v for k, v in sc.items()), 2) for a, sc in MATRIX.items()}
    alt = {a: round(sum(WEIGHTS_ALT[k] * v for k, v in sc.items()), 2) for a, sc in MATRIX.items()}
    assert tot == {'app A': 3.15, 'app B': 4.25, 'app C': 2.05}
    assert alt == {'app A': 3.35, 'app B': 3.85, 'app C': 2.85}
    assert max(tot, key=tot.get) == max(alt, key=alt.get) == 'app B'


# Wave 27 split pictures: part-2 lessons that would otherwise carry no picture.
READABLE_BAD = (('#dc2626', 'red'), ('#059669', 'green'))
READABLE_GOOD = ((BLUE, 'blue', 'circle', 'solid'), (ORANGE, 'orange', 'triangle', 'dashed'))


def readable_figures():
    assert [name for _, name in READABLE_BAD] == ['red', 'green']
    assert [name for _, name, _, _ in READABLE_GOOD] == ['blue', 'orange']
    assert len({c for c, *_ in READABLE_GOOD}) == 2
    assert {m for *_, m, _ls in [(c, n, m, d) for c, n, m, d in READABLE_GOOD]} == {'circle', 'triangle'}
    assert [d for *_, d in READABLE_GOOD] == ['solid', 'dashed']
    s = Svg(660, 340, 'Two lines drawn two ways. Left, bad: red and green lines differ only by colour, and the greyscale '
                      'copies underneath are the same grey. Right, good: a blue line with circle markers and an orange '
                      'dashed line with triangle markers stay tell-apart in greyscale as dark and light grey, and blue '
                      'against orange is colour-blind safe')
    # left panel: red/green only-colour lines at y=90/130, greyscale copies at y=210/250, both #9ca3af
    s.text(185, 40, 'only colour differs: red / green', size=13, weight='bold', color='#dc2626')
    s.line(60, 90, 310, 90, color='#dc2626', width=4)
    s.line(60, 130, 310, 130, color='#059669', width=4)
    s.text(185, 180, 'in greyscale: the same grey', size=12.5, color=GREY)
    s.line(60, 210, 310, 210, color='#9ca3af', width=4)
    s.line(60, 250, 310, 250, color='#9ca3af', width=4)
    # right panel: blue solid + circles at y=90, orange dashed + triangles at y=130; greyscale dark/light at y=210/250
    s.text(495, 40, 'colour + marker + dash: blue / orange', size=13, weight='bold', color=BLUE)
    s.line(370, 90, 620, 90, color=BLUE, width=4)
    for x in (410, 470, 530, 590):
        s.circle(x, 90, 7, BLUE)
    s.line(370, 130, 620, 130, color=ORANGE, width=4, dash='10 6')
    for x in (410, 470, 530, 590):
        s.add(f'<polygon points="{x},120 {x - 8},136 {x + 8},136" fill="{ORANGE}"/>')
    s.text(495, 180, 'in greyscale: dark and light, still apart', size=12.5, color=GREY)
    s.line(370, 210, 620, 210, color='#374151', width=4)
    for x in (410, 470, 530, 590):
        s.circle(x, 210, 7, '#374151')
    s.line(370, 250, 620, 250, color='#9ca3af', width=4, dash='10 6')
    for x in (410, 470, 530, 590):
        s.add(f'<polygon points="{x},240 {x - 8},256 {x + 8},256" fill="#9ca3af"/>')
    s.text(330, 305, 'never let colour be the only difference', size=13, weight='bold', color=GREEN)
    s.save('rs-readable-figures.svg', OUT)


def effect_size_gap():
    pct = {k: round(100 * v / DAYS) for k, v in BASELINE_HITS.items()}
    assert pct['app B'] == 79 and pct['"like today"'] == 61
    gap = pct['app B'] - pct['"like today"']
    assert gap == 18 and round(DAYS * gap / 100) == 5
    assert round(90 * 1 / 100) == 1
    s = Svg(660, 330, 'Effect size in plain units. App B was right on 79 percent of days and the tomorrow-will-be-like-today '
                      'guess on 61 percent: a gap of 18 percentage points, about five more right days in 28. A gap of 1 '
                      'percentage point is about one day in three months, even if a huge sample made it significant')
    y0, top = 260, 50
    sy = lambda v: y0 - v / 100 * (y0 - top)
    for v in (0, 25, 50, 75, 100):
        s.line(110, sy(v), 560, sy(v), color='#e5e7eb', width=1)
        s.text(100, sy(v) + 4, f'{v}%', size=11.5, color=GREY, anchor='end')
    bars = [(200, pct['"like today"'], GREY, '"like today": 61%'),
            (400, pct['app B'], BLUE, 'app B: 79%')]
    for x, v, col, lab in bars:
        s.rect(x - 35, sy(v), 70, y0 - sy(v), col, opacity=0.85)
        s.text(x, sy(v) - 10, lab, size=13, weight='bold')
    s.line(445, sy(79), 445, sy(61), color=ORANGE, width=3)
    s.text(455, (sy(79) + sy(61)) / 2 + 4, 'gap: 18 points', size=13, weight='bold', color=ORANGE, anchor='start')
    s.text(330, 295, 'about five more right days in 28; 1 point is about one day in three months', size=12.5, color=GREY)
    s.text(330, 25, 'how big is the difference, in plain units?', size=14, weight='bold')
    s.save('rs-effect-size-gap.svg', OUT)



# ---------- Wave 28: testing layer checks and sketch pictures ----------
def wave28_bank_checks():
    from math import comb
    assert round(100 * 9 / 12) == 75
    errs = [1, 1, 0, 3]
    assert round(sum(errs) / len(errs), 2) == 1.25
    tail = sum(comb(11, k) for k in range(8, 12))
    assert tail == 232 and round(tail / 2 ** 11, 3) == 0.113
    assert (72 - 40) / (48 - 40) == 4.0 and round(72 / 48, 2) == 1.5
    assert round(0.05 / 4, 4) == 0.0125
    cites = sorted([14, 9, 8, 4, 2, 1], reverse=True)
    h = max(i + 1 for i, c in enumerate(cites) if c >= i + 1)
    assert h == 4 and round(240 / 48, 1) == 5.0
    area8 = math.pi * 4.0 ** 2
    assert round(area8, 2) == 50.27 and round(10 * 120 / area8, 2) == 23.87
    assert round(2 * 100 * 0.24 / 12.0, 1) == 4.0
    w = [0.40, 0.30, 0.20, 0.10]
    tot = lambda s: round(sum(wi * si for wi, si in zip(w, s)), 2)
    assert [tot(s) for s in ([4, 3, 5, 2], [5, 4, 3, 3], [2, 2, 4, 5])] == [3.7, 4.1, 2.7]
    w2 = [0.25, 0.25, 0.35, 0.15]
    tot2 = lambda s: round(sum(wi * si for wi, si in zip(w2, s)), 2)
    assert [tot2(s) for s in ([4, 3, 5, 2], [5, 4, 3, 3], [2, 2, 4, 5])] == [3.8, 3.75, 3.15]
    assert sum([6, 12, 12, 15, 4]) == 49 and sum([8, 15, 15, 18, 5]) == 61
    assert 8 + 15 + 15 + 18 + 4 == 60
    assert 20 + 40 + 60 + 120 + 40 + 20 == 300 and round(120 / 300 * 100) == 40


def wave28_cp_checks():
    from math import comb
    assert round(100 * 13 / 20) == 65
    assert round((2 + 1 + 2 + 2) / 4, 2) == 1.75
    assert round(100 * 18 / 30) == 60
    tail = sum(comb(12, k) for k in range(9, 13))
    assert tail == 299 and round(tail / 2 ** 12, 3) == 0.073
    assert round((85 - 50) / (65 - 50), 2) == 2.33 and round(85 / 65, 2) == 1.31
    assert round(100 * 34 / 40) == 85 and round(100 * 26 / 40) == 65 and round(100 * 22 / 40) == 55
    assert round(0.05 / 5, 3) == 0.01
    cites = sorted([12, 10, 6, 6, 5, 2], reverse=True)
    assert max(i + 1 for i, c in enumerate(cites) if c >= i + 1) == 5
    assert round((66 - 45) / (54 - 45), 2) == 2.33 and round(66 / 54, 2) == 1.22


def wave28_mock_checks():
    from math import comb
    t1 = sum(comb(10, k) for k in range(8, 11))
    assert t1 == 56 and round(t1 / 2 ** 10, 3) == 0.055
    t2 = sum(comb(14, k) for k in range(10, 15))
    assert t2 == 1471 and round(t2 / 2 ** 14, 3) == 0.09
    t3 = sum(comb(16, k) for k in range(11, 17))
    assert t3 == 6885 and round(t3 / 2 ** 16, 3) == 0.105
    assert round(0.05 / 8, 5) == 0.00625
    assert 70 - 55 == 15 and round(40 * 0.15) == 6
    assert round(100 * 38 / 50) == 76 and round(100 * 41 / 50) == 82
    cites = sorted([20, 15, 11, 9, 9, 4, 4, 2], reverse=True)
    assert max(i + 1 for i, c in enumerate(cites) if c >= i + 1) == 5
    w = [0.45, 0.25, 0.20, 0.10]
    tot = lambda s: round(sum(wi * si for wi, si in zip(w, s)), 2)
    assert [tot(s) for s in ([4, 3, 4, 3], [5, 4, 2, 4], [1, 2, 5, 1])] == [3.65, 4.05, 2.05]
    w2 = [0.30, 0.20, 0.35, 0.15]
    tot2 = lambda s: round(sum(wi * si for wi, si in zip(w2, s)), 2)
    assert [tot2(s) for s in ([4, 3, 4, 3], [5, 4, 2, 4], [1, 2, 5, 1])] == [3.65, 3.6, 2.6]
    area12 = math.pi * 6.0 ** 2
    assert round(area12, 2) == 113.1 and round(10 * 250 / area12, 2) == 22.1
    assert round(100 * 22.6 / 22.1, 1) == 102.3
    assert 6 + 12 + 12 + 15 + 3 == 48
    assert 6 + 42 == 48
    assert 2 + 3 + 1 + 4 + 3 == 13 and 13 - 1 == 12
    assert 60 + 120 + 180 + 360 + 120 + 60 == 900
    assert 15 + 15 + 25 + 10 + 25 + 10 == 100
    assert (88 - 60) / (64 - 60) == 7.0 and round(88 / 64, 3) == 1.375
    assert round(0.05 / 3, 4) == 0.0167


def gauge_theory():
    area = math.pi * (TIN_D_CM / 2) ** 2
    assert round(area, 2) == 78.54 and round(10 * 100 / area, 2) == 12.73
    s = Svg(660, 340, 'Seeing the gauge theory: a straight-sided tin 10.0 cm across has a base area of 78.54 square centimetres, '
                      'so 100 mL of water (100 cubic centimetres) stands 12.73 mm deep in it: depth equals volume divided by '
                      'base area. The water depth in the drawing is exaggerated; with every symbol defined, the same equation '
                      'gives the theory depth for every volume poured')
    s.rect(180, 70, 300, 200, '#ffffff', stroke=INK, width=2.5)
    s.rect(190, 238, 280, 22, '#bfdbfe', stroke=BLUE)
    s.line(180, 60, 480, 60, color=INK, width=2)
    s.add('<polygon points="180,60 192,54 192,66"/>')
    s.add('<polygon points="480,60 468,54 468,66"/>')
    s.text(330, 48, 'inside diameter d = 10.0 cm', size=13, weight='bold')
    s.text(330, 140, 'straight-sided tin', size=13, color=GREY)
    s.text(555, 150, 'V = volume poured', size=12.5, anchor='start')
    s.line(480, 150, 545, 150, color=BLUE, width=1.5)
    s.text(555, 235, 'h = 12.73 mm for V = 100 mL', size=12.5, weight='bold', anchor='start', color=BLUE)
    s.line(492, 238, 545, 238, color=BLUE, width=1.5)
    s.text(330, 295, 'A = pi (d/2)^2 = 78.54 cm2   |   h = V / A', size=12.5, weight='bold')
    s.text(330, 318, 'water drawn deeper than the 12.73 mm it really is', size=11.5, color=GREY)
    s.save('rs-gauge-theory.svg', OUT)


def cp1_variables():
    assert True
    s = Svg(660, 330, 'Variables in a solar cooker study. The independent variable, which cooker (box or panel), is what you change; '
                      'an arrow runs from it to the dependent variable, minutes to cook the rice and the temperature reached, which '
                      'you measure. Below, the controlled variables are held the same: same rice amount, same pot, same start time. '
                      'Above, a confound sneaks in with a dashed arrow: if the box cooker is always tried at noon and the panel at '
                      '3 pm, the sun, not the cooker, could explain a difference')
    s.rect(30, 110, 200, 80, '#dbeafe', stroke=BLUE, width=2)
    s.text(130, 140, 'independent', size=14, weight='bold', color=BLUE)
    s.text(130, 162, 'box or panel cooker', size=12.5)
    s.rect(430, 110, 200, 80, '#d1fae5', stroke=GREEN, width=2)
    s.text(530, 140, 'dependent', size=14, weight='bold', color=GREEN)
    s.text(530, 162, 'minutes to cook rice', size=12.5)
    s.line(232, 150, 420, 150, color=INK, width=2.5)
    s.rect(130, 230, 400, 70, '#f3f4f6', stroke=GREY)
    s.text(330, 254, 'controlled: same for every cook', size=13.5, weight='bold')
    s.text(330, 276, 'same rice and pot · same start time', size=12.5, color=GREY)
    s.rect(200, 15, 260, 62, '#fee2e2', stroke=RED, width=2)
    s.text(330, 38, 'confound: sun by start time', size=13.5, weight='bold', color=RED)
    s.text(330, 58, 'box at noon, panel at 3 pm', size=12, color=RED)
    s.line(390, 79, 470, 106, color=RED, width=2, dash='6 4')
    s.save('rs-cp1-variables.svg', OUT)


def cp2_honest_bars():
    vals = [('method X', 85), ('method Y', 65), ('best guess', 55)]
    assert [v for _, v in vals] == [85, 65, 55]
    s = Svg(660, 340, 'The honest chart: method X right on 85 percent of days, method Y on 65 percent, and the best simple guess '
                      'on 55 percent, drawn as bars from a zero axis with each value labelled on its bar, so the differences look '
                      'the size they are')
    y0, top = 270, 50
    sy = lambda v: y0 - v / 100 * (y0 - top)
    for v in (0, 25, 50, 75, 100):
        s.line(90, sy(v), 600, sy(v), color='#e5e7eb', width=1)
        s.text(80, sy(v) + 4, f'{v}%', size=11.5, color=GREY, anchor='end')
    for i, (lab, v) in enumerate(vals):
        x = 170 + i * 160
        col = BLUE if i == 0 else (ORANGE if i == 1 else GREY)
        s.rect(x - 35, sy(v), 70, y0 - sy(v), col, opacity=0.85)
        s.text(x, sy(v) - 10, f'{v}%', size=13, weight='bold')
        s.text(x, y0 + 20, lab, size=12.5)
    s.text(330, 25, 'days right (%, n = 40): the axis starts at zero', size=14, weight='bold')
    s.save('rs-cp2-honest-bars.svg', OUT)


def cp3_chart_critique():
    assert round((66 - 45) / (54 - 45), 2) == 2.33 and round(66 / 54, 2) == 1.22
    s = Svg(680, 330, 'The same two scores drawn twice. Left, misleading: the axis starts at 45 percent, so 66 percent looks about '
                      '2.3 times 54 percent. Right, honest: the axis starts at zero, so one bar is about 1.2 times the other, as '
                      'the numbers say')
    for panel, (x0, lo, title) in enumerate([(60, 45, 'axis from 45: misleading'), (390, 0, 'axis from 0: honest')]):
        y0, top = 260, 60
        sy = lambda v: y0 - (v - lo) / (100 - lo) * (y0 - top)
        for v in range(lo, 101, 15 if lo == 0 else 10):
            s.line(x0, sy(v), x0 + 220, sy(v), color='#e5e7eb', width=1)
            s.text(x0 - 8, sy(v) + 4, f'{v}%', size=11, color=GREY, anchor='end')
        for i, v in enumerate([66, 54]):
            x = x0 + 40 + i * 100
            s.rect(x, sy(v), 55, y0 - sy(v), BLUE if panel else '#dc2626', opacity=0.85)
            s.text(x + 27, sy(v) - 8, f'{v}%', size=12, weight='bold')
        s.text(x0 + 110, 38, title, size=13, weight='bold', color='#dc2626' if panel == 0 else BLUE)
    s.save('rs-cp3-chart-critique.svg', OUT)


def mock1_chart_critique():
    assert (88 - 60) / (64 - 60) == 7.0 and round(88 / 64, 3) == 1.375
    s = Svg(680, 330, 'Critique of a draft chart of two scores, 88 percent and 64 percent. Left, the draft: the axis starts at 60 '
                      'percent, so the taller bar looks seven times the shorter. Right, redrawn honestly from zero: one bar is '
                      '1.375 times the other, which is what the numbers say')
    for panel, (x0, lo, title) in enumerate([(60, 60, 'draft: axis from 60'), (390, 0, 'redrawn: axis from 0')]):
        y0, top = 260, 60
        sy = lambda v: y0 - (v - lo) / (100 - lo) * (y0 - top)
        for v in range(lo, 101, 20 if lo == 0 else 10):
            s.line(x0, sy(v), x0 + 220, sy(v), color='#e5e7eb', width=1)
            s.text(x0 - 8, sy(v) + 4, f'{v}%', size=11, color=GREY, anchor='end')
        for i, v in enumerate([88, 64]):
            x = x0 + 40 + i * 100
            s.rect(x, sy(v), 55, y0 - sy(v), BLUE if panel else '#dc2626', opacity=0.85)
            s.text(x + 27, sy(v) - 8, f'{v}%', size=12, weight='bold')
        s.text(x0 + 110, 38, title, size=13, weight='bold', color='#dc2626' if panel == 0 else BLUE)
    s.save('rs-m1-chart-critique.svg', OUT)


def mock2_schedule():
    assert 4 * 3 == 12
    s = Svg(660, 320, 'A fair schedule for three dryers over four weeks. Every dryer is read every day, so each faces exactly the '
                      'same weather, and the reading order is shuffled each day, so no dryer is favoured by always being read first')
    s.text(330, 30, 'every dryer, every day, in a shuffled order', size=14, weight='bold')
    for w in range(4):
        x = 90 + w * 140
        s.text(x + 60, 75, f'week {w + 1}', size=12, weight='bold', color=GREY)
        for k, lab in enumerate(['dryer A', 'dryer B', 'dryer C']):
            y = 90 + k * 45
            s.rect(x, y, 120, 30, '#d1fae5', stroke=GREY)
            s.text(x + 60, y + 20, lab, size=12)
    s.text(330, 260, 'same weather for all three · only the dryer differs', size=13, weight='bold', color=GREEN)
    s.text(330, 285, 'read all three every day, in an order shuffled that day', size=12, color=GREY)
    s.save('rs-m2-fair-schedule.svg', OUT)


def mock3_stove_matrix():
    w = [0.45, 0.25, 0.20, 0.10]
    scores = {'improved clay': [4, 3, 4, 3], 'metal stove': [5, 4, 2, 4], 'three-stone fire': [1, 2, 5, 1]}
    tot = {k: round(sum(wi * si for wi, si in zip(w, v)), 2) for k, v in scores.items()}
    assert tot == {'improved clay': 3.65, 'metal stove': 4.05, 'three-stone fire': 2.05}
    s = Svg(660, 320, 'Weighted totals for three stoves. The metal stove scores 4.05, the improved clay stove 3.65, and the '
                      'three-stone baseline 2.05, on criteria weighted fuel saving 0.45, cooking time 0.25, cost 0.20 and smoke 0.10')
    y0 = 60
    for i, (lab, v) in enumerate(tot.items()):
        y = y0 + i * 70
        s.text(170, y + 18, lab, size=13, anchor='end')
        s.rect(185, y, v * 80, 30, BLUE if v == max(tot.values()) else GREY, opacity=0.85)
        s.text(185 + v * 80 + 10, y + 20, f'{v:.2f}', size=13, weight='bold', anchor='start')
    s.text(330, 290, 'weighted score (weights sum to 1.00): metal stove wins on these weights', size=12.5, color=GREY)
    s.save('rs-m3-stove-matrix.svg', OUT)



def wave28_mock23_checks():
    assert round(100 * 17 / 25) == 68
    assert round((2 + 0 + 1 + 4 + 1) / 5, 1) == 1.6
    assert round(315 / 45, 1) == 7.0


if __name__ == '__main__':
    knowledge_edge()
    lifecycle()
    three_pass()
    citation_map()
    good_question_venn()
    lit_review_shapes()
    scope_scale()
    question_funnel()
    rain_week()
    temp_week()
    variables()
    same_days_design()
    baselines_chart()
    validity_grid()
    paired_days()
    coin_flip_test()
    integrity_spectrum()
    data_trail()
    ethics_check()
    paper_map()
    hourglass()
    before_after()
    old_new_chain()
    reverse_outline()
    truncated_axis()
    figure_anatomy()
    paper_types()
    two_styles()
    citation_pipeline()
    styles_vs_direct()
    submission_pipeline()
    response_letter()
    talk_budget()
    report_anatomy()
    gauge_calibration()
    report_vs_paper()
    logbook_to_report()
    paper_to_chapters()
    decision_matrix()
    readable_figures()
    effect_size_gap()
    wave28_bank_checks()
    wave28_cp_checks()
    wave28_mock_checks()
    gauge_theory()
    cp1_variables()
    cp2_honest_bars()
    cp3_chart_critique()
    mock1_chart_critique()
    mock2_schedule()
    mock3_stove_matrix()
    wave28_mock23_checks()
    print('research diagrams: done')
