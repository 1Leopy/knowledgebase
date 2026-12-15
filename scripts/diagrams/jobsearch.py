"""Draw the job-search pictures, and check their numbers.

    python3 scripts/diagrams/jobsearch.py      # run from the vault root

Numbers that come from the source video are the speaker's own claims (see each
lesson's "About this lesson"). Numbers marked "example" are made up for teaching
and asserted here, so a picture can't drift from the text that uses it.
Output: job-search/images/js-*.svg
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import FONT, INK, Svg, save_dot  # noqa: E402

OUT = os.path.join('job-search', 'images')
BLUE, ORANGE, GREEN, RED, GREY = '#2563eb', '#f59e0b', '#059669', '#dc2626', '#6b7280'
TINT = {BLUE: '#dbeafe', ORANGE: '#fef3c7', GREEN: '#d1fae5', RED: '#fee2e2', GREY: '#e5e7eb'}


def intro():
    """00: the route, module by module, with what the project gains at each step."""
    modules = [
        ('1. How hiring works', 'your six principles'),
        ('2. Strategy', 'your job search plan'),
        ('3. Profile', 'LinkedIn, CV, portfolio'),
        ('4. Company research', 'a target list'),
        ('5. Contacts', 'a person at each company'),
        ('6. Outreach', 'messages and proof of work'),
        ('7. Running it', 'a weekly tracker'),
    ]
    assert len(modules) == 7
    w, h = 760, 70 + len(modules) * 48
    s = Svg(w, h, 'The route through Job Search: seven parts, from how hiring works to running the search every week, '
                  'and what your own job search gains in each')
    s.text(w / 2, 30, 'The route, and what your job search gains at each step', size=16, weight='bold')
    for i, (part, gain) in enumerate(modules):
        y = 52 + i * 48
        s.rect(40, y, 300, 36, TINT[BLUE], stroke=BLUE)
        s.text(56, y + 23, part, size=14, anchor='start', weight='bold')
        s.line(340, y + 18, 410, y + 18, GREY, 1.5, dash='4 3')
        s.rect(410, y, 310, 36, TINT[GREEN], stroke=GREEN)
        s.text(426, y + 23, gain, size=14, anchor='start')
    s.save('js-route.svg', OUT)


def lesson01():
    """01: the spray-and-pray loop, the four drop-off points, and the reviewer's arithmetic."""
    src = f'''digraph {{ rankdir=LR; bgcolor="white"; pad=0.25; nodesep=0.4;
      node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", color="{INK}", fillcolor="#fee2e2"];
      edge [fontname="{FONT}", fontsize=11, color="{INK}"];
      see [label="see a job advert"]; apply [label="apply"]; wait [label="wait and hope"];
      see -> apply -> wait; wait -> see [label="  no reply: repeat", constraint=false]; }}'''
    save_dot(src, 'js-spray-and-pray.svg',
             'Spray and pray: see a job advert, apply, wait and hope, and when nothing comes back, repeat the same loop', OUT)

    stages = [
        ('Alignment', 'do your skills fit the role and the company?'),
        ('Positioning', 'does your profile show why you fit?'),
        ('Proof', 'is there evidence you can do the work?'),
        ('Visibility', 'does the decider actually see it?'),
    ]
    w, h = 760, 300
    s = Svg(w, h, 'Four places an application drops out before an interview: alignment, positioning, proof and visibility. '
                  'Each stage lets fewer applications through')
    s.text(w / 2, 28, 'Four places an application can drop out', size=16, weight='bold')
    for i, (name, question) in enumerate(stages):
        y = 48 + i * 58
        bw = 340 - i * 60
        x = 40 + (340 - bw) / 2
        s.rect(x, y, bw, 44, TINT[ORANGE], stroke=ORANGE)
        s.text(40 + 170, y + 27, name, size=14, weight='bold')
        s.text(410, y + 27, question, size=13, anchor='start')
    s.text(210, 290, 'interview', size=13, weight='bold', color=GREEN)
    s.save('js-four-dropoffs.svg', OUT)

    # The reviewer's arithmetic (example numbers in the lesson).
    applications, reviewers = 1000, 3
    each = [334, 333, 333]
    assert sum(each) == applications and len(each) == reviewers
    minutes_each = 1
    hours = each[0] * minutes_each / 60
    assert round(hours, 1) == 5.6
    w, h = 760, 230
    s = Svg(w, h, 'One thousand applications split between three reviewers: about 333 each. At one minute per application, '
                  'each reviewer still needs over five and a half hours')
    s.text(w / 2, 28, '1,000 applications, 3 reviewers (example)', size=16, weight='bold')
    for i, n in enumerate(each):
        x = 60 + i * 230
        s.rect(x, 50, 200, 90, TINT[BLUE], stroke=BLUE)
        s.text(x + 100, 84, f'reviewer {i + 1}', size=13)
        s.text(x + 100, 116, f'{n} applications', size=16, weight='bold')
    s.text(w / 2, 180, f'at {minutes_each} minute each: {each[0]} minutes, about {hours:.1f} hours, on top of their real job',
           size=14)
    s.text(w / 2, 208, 'so most applications get seconds, and one weak detail ends the look', size=13, color=GREY)
    s.save('js-reviewer-split.svg', OUT)


def lesson02():
    """02: principles 1 to 3 as a chain, and the match between a need and your proof."""
    src = f'''digraph {{ rankdir=LR; bgcolor="white"; pad=0.25; nodesep=0.35;
      node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", color="{INK}", width=2.2];
      edge [color="{INK}"];
      p1 [label="1. Be intentional\\nabout where you compete", fillcolor="#dbeafe"];
      p2 [label="2. Be the solution\\nto their problem", fillcolor="#d1fae5"];
      p3 [label="3. Make it easy\\nto decide", fillcolor="#fef3c7"];
      p1 -> p2 [label=" fewer, better\\n targets", fontname="{FONT}", fontsize=11];
      p2 -> p3 [label=" their need,\\n your skill", fontname="{FONT}", fontsize=11]; }}'''
    save_dot(src, 'js-principles-1-3.svg',
             'Principles one to three as a chain: be intentional about where you compete, see yourself as the solution to '
             'their problem, and make it easy for them to decide', OUT)

    rows = [
        ('They need: more blog traffic', 'You show: two posts you grew, with numbers'),
        ('They need: customer stories', 'You show: an interview you wrote up'),
        ('They need: a regular newsletter', 'You show: twelve issues you sent on time'),
    ]
    w, h = 760, 70 + len(rows) * 56
    s = Svg(w, h, 'Making it easy to decide: each thing the company needs is matched by one piece of evidence you show')
    s.text(w / 2, 28, 'Make it easy: one piece of proof for each need (example)', size=16, weight='bold')
    for i, (need, proof) in enumerate(rows):
        y = 50 + i * 56
        s.rect(30, y, 320, 40, TINT[ORANGE], stroke=ORANGE)
        s.text(46, y + 25, need, size=13, anchor='start')
        s.line(350, y + 20, 410, y + 20, GREEN, 2)
        s.path(f'M402 {y + 14} L410 {y + 20} L402 {y + 26}', GREEN, 2)
        s.rect(410, y, 320, 40, TINT[GREEN], stroke=GREEN)
        s.text(426, y + 25, proof, size=13, anchor='start')
    s.save('js-need-proof.svg', OUT)


def lesson03():
    """03: conviction sets effort; a tracked funnel; the case file's proof."""
    w, h = 760, 250
    s = Svg(w, h, 'Let conviction set your effort: for a role you are sure about, go all in with outreach and custom proof; '
                  'for a role you are less sure about, send a solid baseline application')
    s.text(w / 2, 28, 'Conviction sets the effort', size=16, weight='bold')
    s.rect(40, 50, 330, 170, TINT[GREEN], stroke=GREEN)
    s.text(205, 78, 'High conviction: "this was written for me"', size=13, weight='bold')
    for i, t in enumerate(['apply', 'find the decider and reach out', 'make custom proof of work', 'follow up']):
        s.text(60, 110 + i * 28, f'- {t}', size=13, anchor='start')
    s.rect(390, 50, 330, 170, TINT[GREY], stroke=GREY)
    s.text(555, 78, 'Lower conviction: "I could do this"', size=13, weight='bold')
    for i, t in enumerate(['apply, tailored', 'a short note if a contact is easy to find']):
        s.text(410, 110 + i * 28, f'- {t}', size=13, anchor='start')
    s.save('js-conviction-effort.svg', OUT)

    # A tracked week (example numbers in the lesson).
    funnel = [('applications and outreach', 40), ('replies', 8), ('interviews', 3), ('offers', 1)]
    assert funnel[1][1] / funnel[0][1] == 0.2          # 20% reply rate
    assert funnel[2][1] / funnel[1][1] == 0.375        # 3 of 8 replies became interviews
    w, h = 760, 70 + len(funnel) * 52
    s = Svg(w, h, 'A tracked job search as a funnel: 40 applications and messages, 8 replies, 3 interviews, 1 offer. '
                  'The reply rate is 8 out of 40, which is 20 percent')
    s.text(w / 2, 28, 'Tracked, a job search is a funnel (example)', size=16, weight='bold')
    top = funnel[0][1]
    for i, (label, n) in enumerate(funnel):
        y = 48 + i * 52
        bw = 520 * n / top
        s.rect(200, y, max(bw, 6), 36, TINT[BLUE], stroke=BLUE)
        s.text(188, y + 23, label, size=13, anchor='end')
        s.text(210 + max(bw, 6), y + 23, str(n), size=14, anchor='start', weight='bold')
    s.text(w / 2, h - 10, 'reply rate = 8 / 40 = 20%; replies to interviews = 3 / 8 = 37.5%', size=13, color=GREY)
    s.save('js-tracked-funnel.svg', OUT)

    pairs = [
        ('organised and analytical', 'a spreadsheet of real leads'),
        ('tech-savvy', 'a video walking through a no-code app he built'),
        ('excellent written communicator', 'two essays he had published'),
        ('ambitious and self-directed', 'a CV of the start-ups he had tried'),
    ]
    assert len(pairs) == 4
    w, h = 760, 70 + len(pairs) * 54
    s = Svg(w, h, 'The case file: each of the four traits the job advert asked for was answered with one piece of proof '
                  'sent with the email')
    s.text(w / 2, 28, 'Case file: one piece of proof for each trait the advert asked for', size=16, weight='bold')
    for i, (trait, proof) in enumerate(pairs):
        y = 48 + i * 54
        s.rect(30, y, 290, 40, TINT[ORANGE], stroke=ORANGE)
        s.text(46, y + 25, trait, size=13, anchor='start', weight='bold')
        s.line(320, y + 20, 380, y + 20, GREEN, 2)
        s.path(f'M372 {y + 14} L380 {y + 20} L372 {y + 26}', GREEN, 2)
        s.rect(380, y, 350, 40, TINT[GREEN], stroke=GREEN)
        s.text(396, y + 25, proof, size=13, anchor='start')
    s.save('js-case-file-proof.svg', OUT)


if __name__ == '__main__':
    intro()
    lesson01()
    lesson02()
    lesson03()
