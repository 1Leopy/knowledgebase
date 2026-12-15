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


def lesson04():
    """04: the five steps, each with what you leave it holding."""
    steps = [
        ('1. Research companies', 'a shortlist of', 'qualified companies'),
        ('2. Find the right contact', 'a person and their', 'contact details'),
        ('3. Understand their needs', 'a clear reason,', 'backed by evidence'),
        ('4. Craft and send outreach', 'a message sent to', 'the right person'),
        ('5. Repeat and improve', 'follow-ups, replies', 'and your numbers'),
    ]
    assert len(steps) == 5
    w, h = 900, 250
    s = Svg(w, h, 'The five steps for every opportunity: research companies, find the right contact, understand their '
                  'needs, craft and send outreach, then repeat and improve. Under each step is what you leave it holding')
    s.text(w / 2, 28, 'The five steps, and what each one leaves you holding', size=16, weight='bold')
    bw, gap = 170, 7
    for i, (name, a, b) in enumerate(steps):
        x = 20 + i * (bw + gap)
        s.rect(x, 50, bw, 50, TINT[BLUE], stroke=BLUE)
        s.text(x + bw / 2, 80, name, size=11.5, weight='bold')
        s.rect(x, 120, bw, 56, TINT[GREEN], stroke=GREEN)
        s.text(x + bw / 2, 143, a, size=12)
        s.text(x + bw / 2, 162, b, size=12)
        s.line(x + bw / 2, 100, x + bw / 2, 120, GREY, 1.5)
        if i < 4:
            s.line(x + bw, 75, x + bw + gap, 75, BLUE, 2)
    # loop back from step 5 to step 1
    s.path(f'M{20 + 4 * (bw + gap) + bw / 2} 176 L{20 + 4 * (bw + gap) + bw / 2} 215 L100 215 L100 176', ORANGE, 2, dash='6 4')
    s.path('M94 186 L100 176 L106 186', ORANGE, 2)
    s.text(w / 2, 235, 'step 5 sends you back to step 1 with better numbers', size=13, color=GREY)
    s.save('js-five-steps.svg', OUT)

    # Where each step is taught in this subject.
    where = [('1. Research companies', 'part 4, lessons 10 to 12'), ('2. Find the right contact', 'part 5, lessons 14 and 15'),
             ('3. Understand their needs', 'lesson 13'), ('4. Craft and send outreach', 'part 6, lessons 16 to 20'),
             ('5. Repeat and improve', 'part 7, lessons 21 to 23')]
    assert [a for a, _ in where] == [n for n, _, _ in steps]
    w, h = 700, 60 + len(where) * 44
    s = Svg(w, h, 'Where each of the five steps is taught: research in part 4, contacts in part 5, needs in lesson 13, '
                  'outreach in part 6, and repeating and improving in part 7')
    s.text(w / 2, 28, 'Where this subject teaches each step', size=16, weight='bold')
    for i, (st, at) in enumerate(where):
        y = 46 + i * 44
        s.rect(30, y, 280, 34, TINT[BLUE], stroke=BLUE)
        s.text(46, y + 22, st, size=13, anchor='start', weight='bold')
        s.line(310, y + 17, 370, y + 17, GREY, 1.5)
        s.rect(370, y, 300, 34, TINT[GREY], stroke=GREY)
        s.text(386, y + 22, at, size=13, anchor='start')
    s.save('js-five-steps-where.svg', OUT)


def lesson05():
    """05: the plan's four sections; the three labels."""
    sections = [
        ('Role', ['job titles', 'what the role involves', 'seniority', 'day-to-day work']),
        ('Work environment', ['company size', 'full-time, contract, freelance', 'industries and company types']),
        ('Skills', ['strengths you bring', 'skills to learn in 12 to 18 months']),
        ('Pay', ['your range', 'when you would take less']),
    ]
    assert len(sections) == 4
    w, h = 900, 230
    s = Svg(w, h, 'A job search plan has four sections: role, work environment, skills, and pay, each with a few questions')
    s.text(w / 2, 28, 'The four sections of a job search plan', size=16, weight='bold')
    bw = 205
    for i, (name, qs) in enumerate(sections):
        x = 20 + i * (bw + 15)
        s.rect(x, 50, bw, 36, TINT[BLUE], stroke=BLUE)
        s.text(x + bw / 2, 74, name, size=14, weight='bold')
        s.rect(x, 92, bw, 120, TINT[GREY], stroke=GREY)
        for j, q in enumerate(qs):
            s.text(x + 12, 118 + j * 26, f'- {q}', size=12, anchor='start')
    s.save('js-plan-sections.svg', OUT)

    labels = [('Non-negotiable', RED, 'must have; you say no without it', '"midsize or bigger only, 50+ staff"'),
              ('Preferred', ORANGE, 'what you would pick first', '"small business, 5 to 30 staff"'),
              ('Open', GREEN, 'anything is fine', '"full-time, contract or freelance"')]
    w, h = 820, 60 + len(labels) * 56
    s = Svg(w, h, 'Three labels for every answer in the plan: non-negotiable, preferred, and open, each with an example')
    s.text(w / 2, 28, 'Label every answer: how firm is it?', size=16, weight='bold')
    for i, (lab, col, means, ex) in enumerate(labels):
        y = 46 + i * 56
        s.rect(30, y, 170, 42, TINT[col], stroke=col)
        s.text(115, y + 27, lab, size=14, weight='bold')
        s.text(220, y + 18, means, size=13, anchor='start')
        s.text(220, y + 36, f'example: {ex}', size=12, anchor='start', color=GREY)
    s.save('js-plan-labels.svg', OUT)


def lesson06():
    """06: how specific the plan is decides where you look; case file 2."""
    w, h = 860, 250
    s = Svg(w, h, 'How specific your plan is decides where you look: an open plan leans on job adverts, a very specific '
                  'plan leans on companies without an advert, and most plans are a mix')
    s.text(w / 2, 28, 'How specific the plan is decides where you look', size=16, weight='bold')
    s.line(60, 80, 800, 80, GREY, 2)
    s.path('M790 74 L800 80 L790 86', GREY, 2)
    s.text(60, 66, 'open: "anything, as long as I get in"', size=12, anchor='start')
    s.text(800, 66, 'specific: "5 to 15 staff, mental health"', size=12, anchor='end')
    cols = [(60, BLUE, 'mostly job adverts', 'entry-level data analyst'),
            (320, ORANGE, 'a mix of both', 'product marketing manager'),
            (580, GREEN, 'mostly created openings', 'content writer for health')]
    for x, col, how, who in cols:
        s.rect(x, 110, 220, 90, TINT[col], stroke=col)
        s.text(x + 110, 145, how, size=14, weight='bold')
        s.text(x + 110, 172, f'e.g. {who}', size=12, color=GREY)
    s.text(w / 2, 232, 'created openings: companies with no advert that you pitch anyway (lesson 11)', size=12, color=GREY)
    s.save('js-plan-to-sources.svg', OUT)

    # Case file 2 (his claims): five applications, two roles.
    sent, roles = 5, [('full-time role', 3250), ('part-time project', 1000)]
    assert sum(p for _, p in roles) == 4250 and len(roles) == 2
    w, h = 760, 230
    s = Svg(w, h, 'Case file 2: five high-conviction applications led to two pieces of work: a full-time role paying '
                  '3,250 US dollars and a part-time project of about 1,000 US dollars')
    s.text(w / 2, 28, 'Case file 2: five applications, two pieces of work', size=16, weight='bold')
    for i in range(sent):
        s.rect(40, 50 + i * 34, 200, 26, TINT[BLUE], stroke=BLUE)
        s.text(140, 68 + i * 34, f'application {i + 1}', size=12)
    s.line(240, 63, 420, 80, GREEN, 2)   # the one re-applied to
    s.line(240, 97, 420, 150, GREEN, 2, dash='5 4')
    s.rect(420, 60, 300, 44, TINT[GREEN], stroke=GREEN)
    s.text(570, 87, 'full-time role: 3,250 US dollars', size=13, weight='bold')
    s.rect(420, 128, 300, 44, TINT[GREEN], stroke=GREEN)
    s.text(570, 155, 'later, a project: about 1,000', size=13, weight='bold')
    s.text(570, 200, 'the project came from a "the role is filled" reply', size=12, color=GREY)
    s.save('js-case-file-2.svg', OUT)


if __name__ == '__main__':
    intro()
    lesson01()
    lesson02()
    lesson03()
    lesson04()
    lesson05()
    lesson06()
