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
    where = [('1. Research companies', 'part 4, lessons 11 to 15'), ('2. Find the right contact', 'part 5, lessons 18 and 19'),
             ('3. Understand their needs', 'lessons 16 and 17'), ('4. Craft and send outreach', 'part 6, lessons 20 to 25'),
             ('5. Repeat and improve', 'part 7, lessons 26 to 28')]
    assert [a for a, _ in where] == [n for n, _, _ in steps]
    w, h = 700, 60 + len(where) * 44
    s = Svg(w, h, 'Where each of the five steps is taught: research in part 4, contacts in part 5, needs in lessons 16 and 17, '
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
    s.text(w / 2, 232, 'created openings: companies with no advert that you pitch anyway (lessons 11 and 14)', size=12, color=GREY)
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


def lesson07():
    """07: the three rules for every profile; the parts of a LinkedIn profile; the about section's three parts."""
    rules = [('1. The plan is the blueprint', 'keep your job search plan open', 'while you edit'),
             ('2. Ask what they need to see', 'it picks your skills, projects', 'and the words you use'),
             ('3. One story everywhere', 'LinkedIn, CV and portfolio', 'say the same thing')]
    assert len(rules) == 3
    w, h = 900, 170
    s = Svg(w, h, 'Three rules for every profile: the job search plan is the blueprint, ask what your ideal employer '
                  'needs to see, and tell one consistent story across LinkedIn, CV and portfolio')
    s.text(w / 2, 28, 'Three rules for LinkedIn, CV and portfolio', size=16, weight='bold')
    for i, (name, a, b) in enumerate(rules):
        x = 20 + i * 293
        s.rect(x, 48, 275, 36, TINT[BLUE], stroke=BLUE)
        s.text(x + 137, 72, name, size=14, weight='bold')
        s.rect(x, 90, 275, 60, TINT[GREY], stroke=GREY)
        s.text(x + 137, 115, a, size=12)
        s.text(x + 137, 135, b, size=12)
    s.save('js-profile-rules.svg', OUT)

    parts = [('Name', 'the name you want to be called'),
             ('Photo', 'plain head shot, looking at the camera'),
             ('Banner', 'calm; plain or about your field'),
             ('Headline', 'what you do, plus your focus'),
             ('About', 'who you are, what you bring, next step'),
             ('Featured', 'one to three items: portfolio first')]
    assert len(parts) == 6
    w, h = 760, 60 + len(parts) * 44
    s = Svg(w, h, 'The top of a LinkedIn profile, part by part: name, photo, banner, headline, about and featured, '
                  'with what each one should do')
    s.text(w / 2, 28, 'The top of your profile: what each part should do', size=16, weight='bold')
    for i, (name, job) in enumerate(parts):
        y = 46 + i * 44
        s.rect(30, y, 150, 34, TINT[BLUE], stroke=BLUE)
        s.text(105, y + 22, name, size=14, weight='bold')
        s.text(200, y + 22, job, size=13, anchor='start')
    s.save('js-linkedin-top.svg', OUT)

    about = [('Who you are', 'role, years, where you work', BLUE),
             ('What you bring', 'industries, tools, projects, results', GREEN),
             ('Next step', 'what you are open to, how to reach you', ORANGE)]
    assert len(about) == 3
    w, h = 900, 150
    s = Svg(w, h, 'An about section in three parts: who you are, what you bring, and a next step')
    s.text(w / 2, 28, 'The about section, in three parts', size=16, weight='bold')
    for i, (name, inside, col) in enumerate(about):
        x = 20 + i * 293
        s.rect(x, 50, 260, 80, TINT[col], stroke=col)
        s.text(x + 130, 82, name, size=14, weight='bold')
        s.text(x + 130, 108, inside, size=12)
        if i < 2:
            s.line(x + 262, 90, x + 291, 90, INK, 2)
    s.save('js-about-three-parts.svg', OUT)


def months(y, m):
    return y * 12 + (m - 1)


def lesson08():
    """08: an overlap on a timeline (example); a duty rewritten as an outcome with a number (example)."""
    # Example timeline: (label, start (y, m), end (y, m)); an end month may equal the next start month.
    clean = [('Sales assistant', (2021, 3), (2022, 8)),
             ('Junior analyst', (2022, 8), (2024, 5)),
             ('Data analyst', (2024, 6), (2026, 12))]
    clash = [('Junior analyst', (2026, 1), (2026, 2)),
             ('Graduate programme', (2026, 1), (2026, 12))]

    def overlaps(jobs):
        out = []
        for a in range(len(jobs)):
            for b in range(a + 1, len(jobs)):
                s1, e1 = months(*jobs[a][1]), months(*jobs[a][2])
                s2, e2 = months(*jobs[b][1]), months(*jobs[b][2])
                if max(s1, s2) < min(e1, e2):   # sharing only an end/start month is fine
                    out.append((jobs[a][0], jobs[b][0]))
        return out
    assert overlaps(clean) == []
    assert overlaps(clash) == [('Junior analyst', 'Graduate programme')]
    assert months(2026, 2) - months(2026, 1) + 1 == 2   # the two-month stint

    w, h = 900, 300
    s = Svg(w, h, 'Two work histories on a timeline. Top: three jobs one after another, no overlap. Bottom: a two-month '
                  'job and a graduate programme both starting January 2026, an overlap a reviewer will ask about')
    s.text(w / 2, 26, 'Overlaps: one job after another, or two at once?', size=16, weight='bold')
    x0, x1 = 200, 870
    lo, hi = months(2021, 1), months(2027, 1)

    def xm(v):
        return x0 + (v - lo) / (hi - lo) * (x1 - x0)
    for yr in range(2021, 2028):
        x = xm(months(yr, 1))
        s.line(x, 44, x, 280, GREY, 0.6, dash='3 3')
        s.text(x, 292, str(yr), size=11, color=GREY)
    s.text(20, 62, 'No overlap', size=13, anchor='start', weight='bold', color=GREEN)
    for i, (lab, a, b) in enumerate(clean):
        y = 72 + i * 30
        s.rect(xm(months(*a)), y, xm(months(*b)) - xm(months(*a)), 22, TINT[GREEN], stroke=GREEN)
        s.text(20, y + 16, lab, size=12, anchor='start')
    s.text(20, 192, 'Overlap', size=13, anchor='start', weight='bold', color=RED)
    for i, (lab, a, b) in enumerate(clash):
        y = 202 + i * 30
        s.rect(xm(months(*a)), y, xm(months(*b)) - xm(months(*a)), 22, TINT[RED], stroke=RED)
        s.text(20, y + 16, lab, size=12, anchor='start')
    s.text(xm(months(2026, 1)) - 8, 192, 'both start Jan 2026', size=12, anchor='end', color=RED)
    s.save('js-overlap-timeline.svg', OUT)

    # Example: a duty, the same line as an outcome, then with a number.
    before, after = 18, 31   # reply rate, per cent (example)
    assert after > before and after - before == 13
    rows = [('Duty', 'Sent follow-up emails to customers.', RED),
            ('Outcome', 'Rewrote the follow-up emails, so more customers replied.', ORANGE),
            ('With a number', f'Rewrote the follow-up emails; replies rose from {before}% to {after}%.', GREEN)]
    w, h = 900, 60 + len(rows) * 50
    s = Svg(w, h, f'One line of work history, three ways: a duty, an outcome, and an outcome with a number '
                  f'(replies rose from {before} to {after} per cent)')
    s.text(w / 2, 28, 'From duty to outcome to number', size=16, weight='bold')
    for i, (lab, line, col) in enumerate(rows):
        y = 46 + i * 50
        s.rect(30, y, 150, 38, TINT[col], stroke=col)
        s.text(105, y + 24, lab, size=14, weight='bold')
        s.text(200, y + 24, line, size=13, anchor='start')
    s.save('js-duty-to-outcome.svg', OUT)


def lesson09():
    """09: what goes on the CV and what stays off; the monthly arithmetic of tailored applications (his figures)."""
    keep = ['professional email, checked contact details', 'outcomes with numbers', 'only relevant work',
            'keywords from the adverts you target', 'links to LinkedIn and portfolio', 'one page, proofread']
    cut = ['jokey email address', 'duties copied from the job description', 'unrelated jobs',
           'buzzwords: "strong team player"', 'a photo', 'secondary school, once you have a degree']
    assert len(keep) == len(cut) == 6
    w, h = 900, 80 + len(keep) * 30
    s = Svg(w, h, 'What goes on your CV and what stays off: six of each, from a professional email and outcomes with '
                  'numbers to leaving off photos and buzzwords')
    s.text(w / 2, 28, 'Your CV: keep and cut', size=16, weight='bold')
    for col, (head, items, c) in enumerate([('Keep', keep, GREEN), ('Cut', cut, RED)]):
        x = 20 + col * 440
        s.rect(x, 44, 420, 30, TINT[c], stroke=c)
        s.text(x + 210, 64, head, size=14, weight='bold')
        for j, it in enumerate(items):
            s.text(x + 14, 98 + j * 30, f'- {it}', size=13, anchor='start')
    s.save('js-cv-keep-cut.svg', OUT)

    per_day, days = 5, 20   # his "three to five a day"; 20 working days in a month (example)
    assert per_day * days == 100
    w, h = 820, 200
    s = Svg(w, h, 'Five tailored applications a day on 20 working days makes 100 in a month')
    s.text(w / 2, 28, 'Five a day, every working day: 100 in a month', size=16, weight='bold')
    for d in range(days):
        x = 40 + (d % 10) * 74
        y = 52 + (d // 10) * 60
        s.rect(x, y, 66, 46, TINT[BLUE], stroke=BLUE)
        s.text(x + 33, y + 20, f'day {d + 1}', size=11, color=GREY)
        s.text(x + 33, y + 38, f'{per_day}', size=14, weight='bold')
    s.text(w / 2, 188, f'{per_day} x {days} = {per_day * days} tailored applications', size=13, weight='bold')
    s.save('js-five-a-day.svg', OUT)


def lesson10():
    """10: what a portfolio page holds, top to bottom; case file 3 (his claims)."""
    blocks = [('Who you are', 'one line: what you build, for whom'),
              ('Tools', 'your stack, near the top'),
              ('Best work', 'two to four strong projects, each with its outcome'),
              ('Proof', 'live demo, short video walk-through, code or screenshots'),
              ('Work history', 'short; matches LinkedIn and CV'),
              ('Contact', 'email, LinkedIn, and one clear next step')]
    assert len(blocks) == 6
    w, h = 760, 60 + len(blocks) * 44
    s = Svg(w, h, 'A portfolio page, top to bottom: who you are, tools, best work, proof, work history and contact')
    s.text(w / 2, 28, 'A portfolio page, top to bottom', size=16, weight='bold')
    for i, (name, job) in enumerate(blocks):
        y = 46 + i * 44
        col = GREEN if name in ('Best work', 'Proof') else BLUE
        s.rect(30, y, 150, 34, TINT[col], stroke=col)
        s.text(105, y + 22, name, size=14, weight='bold')
        s.text(200, y + 22, job, size=13, anchor='start')
    s.save('js-portfolio-page.svg', OUT)

    cases = [('Automation engineer 1', 'live app + case study', 'placed'),
             ('Automation engineer 2', 'projects + how they work', 'placed'),
             ('Go-to-market engineer', 'video walk-throughs + real stats', 'strong'),
             ('Product designer', 'case studies, spread over pages', 'mixed')]
    assert sum(1 for c in cases if c[2] == 'placed') == 2
    w, h = 820, 60 + len(cases) * 44
    s = Svg(w, h, 'Case file 3: four portfolios. Two engineers placed in remote roles, a go-to-market engineer with videos '
                  'and real stats, and a product designer whose work is spread over several pages')
    s.text(w / 2, 28, 'Case file 3: four portfolios', size=16, weight='bold')
    colour = {'placed': GREEN, 'strong': BLUE, 'mixed': ORANGE}
    for i, (who, what, verdict) in enumerate(cases):
        y = 46 + i * 44
        s.rect(30, y, 220, 34, TINT[GREY], stroke=GREY)
        s.text(140, y + 22, who, size=13, weight='bold')
        s.text(270, y + 22, what, size=13, anchor='start')
        s.rect(640, y, 150, 34, TINT[colour[verdict]], stroke=colour[verdict])
        s.text(715, y + 22, verdict, size=13, weight='bold')
    s.save('js-case-file-3.svg', OUT)


def rows_picture(name, title, heading, rows, label_w=190, w=860, colour=BLUE):
    """A simple two-column picture: a coloured label box and a line of text per row."""
    h = 60 + len(rows) * 44
    s = Svg(w, h, title)
    s.text(w / 2, 28, heading, size=16, weight='bold')
    for i, row in enumerate(rows):
        lab, text = row[0], row[1]
        col = row[2] if len(row) > 2 else colour
        y = 46 + i * 44
        s.rect(30, y, label_w, 34, TINT[col], stroke=col)
        s.text(30 + label_w / 2, y + 22, lab, size=13, weight='bold')
        s.text(50 + label_w, y + 22, text, size=13, anchor='start')
    s.save(name, OUT)


def lesson11():
    """11: the two ways to find opportunities; their trade-offs."""
    w, h = 900, 250
    s = Svg(w, h, 'Two ways to find opportunities. Advertised: career pages, LinkedIn Jobs, job boards, hiring posts. '
                  'Created: companies that often need your skill, companies in a field you know, companies you would love to join')
    s.text(w / 2, 28, 'Two ways to find opportunities', size=16, weight='bold')
    sides = [('Advertised: they posted a role', BLUE, ['company career pages', 'LinkedIn Jobs', 'job boards',
                                                        'hiring posts on LinkedIn or X']),
             ('Created: no role posted yet', GREEN, ['companies that often need your skill (skill fit)',
                                                     'companies in a field you know (mission fit)',
                                                     'companies you would love to join'])]
    for i, (head, col, items) in enumerate(sides):
        x = 20 + i * 440
        s.rect(x, 48, 420, 34, TINT[col], stroke=col)
        s.text(x + 210, 71, head, size=14, weight='bold')
        for j, it in enumerate(items):
            s.text(x + 16, 110 + j * 30, f'- {it}', size=13, anchor='start')
    s.save('js-two-ways.svg', OUT)

    rows = [('Timing', 'right: they need someone now', 'may be wrong: no budget, not a priority yet'),
            ('What they want', 'written in the advert', 'you work it out from research'),
            ('Competition', 'high: many applicants', 'low: often just you'),
            ('Flexibility', 'fixed role and fixed process', 'you can shape the role; shorter process'),
            ('Choice', 'only companies with openings', 'any company you choose')]
    w, h = 900, 80 + len(rows) * 40
    s = Svg(w, h, 'Advertised and created opportunities compared on timing, what they want, competition, flexibility '
                  'and choice')
    s.text(w / 2, 28, 'Advertised or created: the trade-offs', size=16, weight='bold')
    s.text(345, 60, 'Advertised', size=14, weight='bold', color=BLUE)
    s.text(690, 60, 'Created', size=14, weight='bold', color=GREEN)
    for i, (lab, adv, cre) in enumerate(rows):
        y = 72 + i * 40
        s.rect(20, y, 150, 32, TINT[GREY], stroke=GREY)
        s.text(95, y + 21, lab, size=13, weight='bold')
        s.text(190, y + 21, adv, size=12, anchor='start')
        s.text(530, y + 21, cre, size=12, anchor='start')
    s.save('js-ways-tradeoffs.svg', OUT)


def lesson12():
    """12: search operators on a set of example adverts; start narrow, then widen (example counts)."""
    adverts = {
        1: 'content writer, software company',
        2: 'content marketer, software company',
        3: 'content writer, internship',
        4: 'content writer, property company',
        5: 'video editor, software company',
    }

    def has(i, word):
        return word in adverts[i]
    every = set(adverts)
    writer = {i for i in every if has(i, 'content writer')}
    marketer = {i for i in every if has(i, 'content marketer')}
    software = {i for i in every if has(i, 'software')}
    intern = {i for i in every if has(i, 'intern')}
    either = writer | marketer
    both = writer & software
    grouped = (either & software) - intern
    assert writer == {1, 3, 4} and either == {1, 2, 3, 4} and both == {1} and grouped == {1, 2}
    rows = [('"content writer"', 'adverts 1, 3, 4', 'exact words'),
            ('... OR "content marketer"', 'adverts 1, 2, 3, 4', 'either: widens'),
            ('"content writer" AND software', 'advert 1', 'both: narrows'),
            ('(writer OR marketer) AND software NOT intern', 'adverts 1, 2', 'group, then exclude')]
    assert [len(writer), len(either), len(both), len(grouped)] == [3, 4, 1, 2]
    w, h = 900, 230 + len(rows) * 40
    s = Svg(w, h, 'Search operators on five example adverts: quotes find exact words, OR widens, AND narrows, NOT '
                  'excludes, and brackets group')
    s.text(w / 2, 28, 'Search operators on five example adverts', size=16, weight='bold')
    for j, (i, text) in enumerate(adverts.items()):
        s.text(40, 62 + j * 26, f'advert {i}: {text}', size=13, anchor='start')
    for k, (query, result, note) in enumerate(rows):
        y = 210 + k * 40
        s.rect(20, y, 420, 32, TINT[BLUE], stroke=BLUE)
        s.text(30, y + 21, query, size=12, anchor='start', weight='bold')
        s.text(460, y + 21, result, size=13, anchor='start')
        s.text(640, y + 21, note, size=12, anchor='start', color=GREY)
    s.save('js-search-operators.svg', OUT)

    steps = [('past 24 hours + under 10 applicants', 6), ('past 24 hours', 18), ('past week + under 10 applicants', 25),
             ('past week', 70)]   # example counts
    assert all(a[1] < b[1] for a, b in zip(steps, steps[1:]))
    w, h = 820, 60 + len(steps) * 44
    s = Svg(w, h, 'Start with tight filters and widen them step by step: 6, then 18, then 25, then 70 example adverts')
    s.text(w / 2, 28, 'Start narrow, then widen (example counts)', size=16, weight='bold')
    for i, (lab, n) in enumerate(steps):
        y = 46 + i * 44
        s.text(30, y + 22, lab, size=13, anchor='start')
        s.rect(330, y + 4, n * 6, 26, TINT[BLUE], stroke=BLUE)
        s.text(340 + n * 6, y + 22, f'{n} adverts', size=13, anchor='start', weight='bold')
    s.save('js-start-narrow.svg', OUT)


def lesson13():
    """13: the three checks for an advert; clues about hiring abroad."""
    rows_picture('js-three-checks.svg',
                 'Three checks before applying to an advert: you can do the job, they are open to hiring from abroad, '
                 'and it was posted recently',
                 'Is this advert worth applying to? Three checks',
                 [('1. Skill fit', 'read the full advert on their careers page; apply only if you can do it'),
                  ('2. Open to abroad', 'look for clues; check where their people already work'),
                  ('3. Recent', 'posted in the past week, ideally; old adverts are often nearly filled')], label_w=180)
    rows_picture('js-abroad-clues.svg',
                 'Clues that a company may or may not hire from abroad: three good signs and three warning signs',
                 'Will they hire from abroad? Clues',
                 [('good sign', 'staff already working in other countries (People tab)', GREEN),
                  ('good sign', '"available on Slack from 9 to 5 Central European Time"', GREEN),
                  ('good sign', 'pay pitched for offshore hires, or "distributed global team"', GREEN),
                  ('warning', 'very high local pay for the level', RED),
                  ('warning', 'local-only benefits: pension, local health insurance', RED),
                  ('warning', 'their other adverts say on-site or hybrid; everyone in one country', RED)],
                 label_w=130)


def lesson14():
    """14: plan to company type to constraints to a list; each constraint shrinks the list (example counts)."""
    rows_picture('js-plan-to-list.svg',
                 'From job search plan to a company list: plan, company type, constraints, then a list from Sales '
                 'Navigator, AI research or directories',
                 'From your plan to a list of companies',
                 [('Your plan', '"data analyst; I like online retail"'),
                  ('Company type', 'data analytics consultancies'),
                  ('Constraints', '5 to 30 staff, based in the UK, serve online shops'),
                  ('Find them', 'Sales Navigator, AI deep research, directories'),
                  ('Your list', 'company names in your tracker, ready to qualify')], label_w=170)
    steps = [('data analytics consultancies', 2000), ('+ based in the UK', 600), ('+ 5 to 30 staff', 150),
             ('+ serve online shops', 40), ('+ use one niche tool + founded this year', 3)]   # example counts
    assert all(a[1] > b[1] for a, b in zip(steps, steps[1:]))
    w, h = 900, 80 + len(steps) * 44
    s = Svg(w, h, 'Each constraint shrinks the list: 2,000, then 600, 150, 40, and finally 3 example companies, '
                  'which is too few')
    s.text(w / 2, 28, 'Each constraint shrinks the list (example counts)', size=16, weight='bold')
    for i, (lab, n) in enumerate(steps):
        y = 46 + i * 44
        col = RED if n < 10 else GREEN
        s.text(30, y + 22, lab, size=13, anchor='start')
        bw = max(4, n / 2000 * 420)
        s.rect(380, y + 4, bw, 26, TINT[col], stroke=col)
        s.text(390 + bw, y + 22, f'{n:,}', size=13, anchor='start', weight='bold')
    s.text(w / 2, h - 16, 'three companies is too few: drop a constraint, or widen once you have tried them',
           size=12, color=RED)
    s.save('js-constraints-shrink.svg', OUT)
    rows_picture('js-three-finders.svg',
                 'Where to find companies: Sales Navigator when the constraints are filters, AI deep research when '
                 'they are not, and directories always first',
                 'Where to find the companies',
                 [('Directories', 'check first, whatever you want: ready-made lists'),
                  ('Sales Navigator', 'constraints you can filter: size, place, industry, keywords'),
                  ('AI deep research', 'constraints you cannot filter: what they sell, who they serve, how')],
                 label_w=180)


def lesson15():
    """15: Sales Navigator's two searches; the peer search (his counts); qualifying a company."""
    peers_na, peers_both = 99, 128   # his on-screen counts
    assert peers_both > peers_na
    rows_picture('js-salesnav-two-searches.svg',
                 'Sales Navigator has two searches: accounts finds companies, leads finds people such as founders',
                 'Sales Navigator: two searches',
                 [('Accounts', 'companies: headcount, location, industry, growth, keywords'),
                  ('Leads', 'people: job title, location, company size, years in the company'),
                  ('Peer search', f'people like you, at firms abroad: {peers_na} at North American firms, '
                                  f'{peers_both} with Europe added')], label_w=150)
    rows_picture('js-qualify-company.svg',
                 'Five checks on a company before reaching out: you can help, they hire from abroad, they work '
                 'remotely, they need more people like you, and size and place',
                 'Qualifying a company: five checks',
                 [('1. You can help', 'you can say what problem you would solve'),
                  ('2. Hire abroad?', 'People tab; under 15 staff, try anyway'),
                  ('3. Remote?', 'all on-site in one city: skip'),
                  ('4. Need more of you?', 'they sell your skill, or that team is growing'),
                  ('5. Size and place', 'small firms decide faster; busy hubs get more applicants')], label_w=200)


def lesson16():
    """16: effort by priority; the four questions map onto the message; the outcome behind a task."""
    rows = [('Research', 'deeper: founder posts, news, podcasts', 'focused: the advert and the website'),
            ('Message', 'written for this company, maybe a video', 'targeted, adapted from a reusable one'),
            ('Proof', 'made for them, e.g. a sample', 'your best existing work')]
    w, h = 900, 80 + len(rows) * 40
    s = Svg(w, h, 'Effort by priority: priority 1 gets deeper research, a message written for them and proof made '
                  'for them; priority 2 gets focused research, an adapted message and existing proof')
    s.text(w / 2, 28, 'Match effort to conviction', size=16, weight='bold')
    s.text(345, 60, 'Priority 1: strong fit', size=14, weight='bold', color=GREEN)
    s.text(690, 60, 'Priority 2: other good fits', size=14, weight='bold', color=BLUE)
    for i, (lab, p1, p2) in enumerate(rows):
        y = 72 + i * 40
        s.rect(20, y, 150, 32, TINT[GREY], stroke=GREY)
        s.text(95, y + 21, lab, size=13, weight='bold')
        s.text(190, y + 21, p1, size=12, anchor='start')
        s.text(530, y + 21, p2, size=12, anchor='start')
    s.save('js-effort-by-priority.svg', OUT)

    pairs = [('What problem might they need help with?', 'your reason for reaching out'),
             ('Why are you a fit?', 'what you say about yourself'),
             ('How could you help?', 'your offer'),
             ('What proof can you show?', 'the work or results you attach')]
    assert len(pairs) == 4
    w, h = 900, 60 + len(pairs) * 48
    s = Svg(w, h, 'The four research questions map one to one onto the message: problem to reason, fit to what you '
                  'say about yourself, help to offer, proof to evidence')
    s.text(w / 2, 28, 'Your research becomes your message, one to one', size=16, weight='bold')
    for i, (q, m) in enumerate(pairs):
        y = 46 + i * 48
        s.rect(20, y, 380, 36, TINT[BLUE], stroke=BLUE)
        s.text(210, y + 23, q, size=13, weight='bold')
        s.line(402, y + 18, 478, y + 18, INK, 2)
        s.path(f'M470 {y + 12} L480 {y + 18} L470 {y + 24}', INK, 2)
        s.rect(482, y, 398, 36, TINT[GREEN], stroke=GREEN)
        s.text(681, y + 23, m, size=13)
    s.save('js-four-questions.svg', OUT)

    rows_picture('js-outcome-behind.svg',
                 'The outcome behind the task: product tutorials help customers use the product and stay; sales '
                 'dashboards show where to focus; booking calls gives sales more conversations',
                 'The task in the advert, and the outcome behind it',
                 [('Write tutorials', 'customers understand new features, use them, and stay'),
                  ('Build dashboards', 'the team sees performance gaps and decides where to focus'),
                  ('Book calls', 'sales gets more conversations with buyers, so more revenue')], label_w=180)


def lesson17():
    """17: the four answers for the worked advert; case file 4's board."""
    rows_picture('js-worked-sdr.svg',
                 'The four questions answered for a sales development role at an AI stock-planning company for '
                 'fashion retailers',
                 'Worked example: a sales development role, four answers',
                 [('Problem', 'more revenue: more meetings for account executives with fashion retailers'),
                  ('Fit', 'cold-calling software buyers; serious AI tool use; HubSpot, Sales Navigator'),
                  ('Help', 'build lists, call buyers showing interest, follow up by email and LinkedIn'),
                  ('Proof', 'a video of past results: meetings booked, conversion, pipeline')], label_w=110)
    stages = ['not started', 'in progress', 'outreach', 'follow-up 1', 'call', 'follow-up 2']
    assert len(stages) == 6
    w, h = 900, 230
    s = Svg(w, h, 'Case file 4: a board with six stages, from not started to follow-up 2, and for each company '
                  'the criteria, the problems found, how she could help, and the proof she would send')
    s.text(w / 2, 28, 'Case file 4: one board, one card per company', size=16, weight='bold')
    for i, st in enumerate(stages):
        x = 20 + i * 145
        s.rect(x, 48, 135, 32, TINT[BLUE], stroke=BLUE)
        s.text(x + 67, 69, st, size=12, weight='bold')
    card = ['criteria: 2 to 10 staff, funded in the last 24 months, remote team',
            'problems: no welcome emails, no re-engagement emails',
            'help: set up lifecycle emails',
            'proof: a short video of the gap, a plan, and a test email']
    s.rect(165, 96, 600, 118, TINT[GREY], stroke=GREY)
    for j, line in enumerate(card):
        s.text(180, 122 + j * 26, line, size=13, anchor='start')
    s.save('js-case-file-4.svg', OUT)


def lesson18():
    """18: founder or hiring manager by size; hiring-manager titles; where the clues are."""
    small_max = 50   # his "about 50 or fewer" (the lesson's number)
    w, h = 900, 200
    s = Svg(w, h, 'Who to contact: at a company with about 50 staff or fewer, the founder or CEO; at a larger '
                  'company, the hiring manager, the person you would report to')
    s.text(w / 2, 28, 'Who to write to depends on company size', size=16, weight='bold')
    s.rect(330, 48, 240, 40, TINT[GREY], stroke=GREY)
    s.text(450, 73, 'How many staff?', size=14, weight='bold')
    for x, label, who, why, col in [
            (60, f'about {small_max} or fewer', 'the founder or CEO', 'signs off every hire', GREEN),
            (500, f'more than about {small_max}', 'the hiring manager', 'the person you would report to', BLUE)]:
        s.line(450, 88, x + 170, 120, INK, 1.5)
        s.text(x + 170, 112, label, size=12, color=GREY)
        s.rect(x, 122, 340, 56, TINT[col], stroke=col)
        s.text(x + 170, 145, who, size=14, weight='bold')
        s.text(x + 170, 166, why, size=12)
    s.save('js-who-to-contact.svg', OUT)

    titles = [('Marketing', 'head of growth, marketing director, VP of marketing'),
              ('Engineering', 'engineering manager, technical lead, director of engineering'),
              ('Product', 'head of product, VP of product'),
              ('Sales', 'sales manager, head of sales, business development director, chief revenue officer'),
              ('HR or people', 'HR manager, head of people, HR director')]
    assert len(titles) == 5
    rows_picture('js-titles-by-department.svg',
                 'Hiring-manager titles by department: marketing, engineering, product, sales, and HR or people, '
                 'each with the titles to search for',
                 'Titles to search for: the head of your department', titles, label_w=150, w=900)

    clues = [('1. Hiring team', 'who posted the advert: often a recruiter, worth copying in'),
             ('2. Advert text', '"you\'ll report to…", "questions to…", who runs the last interview'),
             ('3. People tab', 'search the company\'s staff by department or title'),
             ('4. Website', 'a team or about page, when few staff use LinkedIn'),
             ('5. AI research', 'give it the LinkedIn page and website; check who it names')]
    assert [c[0][0] for c in clues] == ['1', '2', '3', '4', '5']
    rows_picture('js-contact-clues.svg',
                 'Where to look for the right person, in order: the advert\'s hiring team, the advert\'s text, the '
                 'company\'s people tab, the company website, and AI research',
                 'Where the clues are: look in this order, stop when sure', clues, label_w=170, w=900)


def email_formats(first, last, domain):
    """The four common formats lesson 19 teaches, in its order."""
    f, l = first.lower(), last.lower()
    return [f'{f}@{domain}', f'{f}.{l}@{domain}', f'{f[0]}{l}@{domain}', f'{f}{l}@{domain}']


def lesson19():
    """19: find then verify; free credits; email formats."""
    src = f'''digraph {{ rankdir=LR; bgcolor="white"; pad=0.25; nodesep=0.4;
      node [fontname="{FONT}", fontsize=13, shape=box, style="rounded,filled", color="{INK}", fillcolor="{TINT[BLUE]}"];
      edge [fontname="{FONT}", fontsize=11, color="{INK}"];
      find [label="1. find\\n(email finder)"]; verify [label="2. verify\\n(email verifier)"];
      ok [label="deliverable:\\ninto your tracker", fillcolor="{TINT[GREEN]}"];
      find -> verify; verify -> ok [label="  yes"];
      verify -> find [label="  not deliverable:\\n  another tool or format", constraint=false, color="{RED}"]; }}'''
    save_dot(src, 'js-find-then-verify.svg',
             'Find, then verify, then send: an email finder gives an address, a verifier checks it, and only a '
             'deliverable address goes into your tracker; an invalid one sends you back to find another', OUT)

    salesql_month, contactout_day, days, bouncer_once = 50, 5, 30, 100   # his figures; 30-day month is ours
    contactout_month = contactout_day * days
    assert contactout_month == 150 and salesql_month + contactout_month == 200
    bars = [('SalesQL', salesql_month, 'finds a month', BLUE),
            ('ContactOut', contactout_month, f'finds ({contactout_day} a day × {days} days)', BLUE),
            ('Bouncer', bouncer_once, 'checks, once, at sign-up', GREEN)]
    w, h = 860, 60 + len(bars) * 46
    s = Svg(w, h, 'Free credits a month at the time of the video: SalesQL 50 email finds, ContactOut about 5 a day '
                  'so about 150 in a 30-day month, and Bouncer 100 checks once, when you sign up')
    s.text(w / 2, 28, 'Free credits (his figures at the time of the video)', size=16, weight='bold')
    scale = 2.4
    for i, (name, n, unit, col) in enumerate(bars):
        y = 46 + i * 46
        s.text(130, y + 22, name, size=13, anchor='end', weight='bold')
        s.rect(145, y, n * scale, 32, TINT[col], stroke=col)
        s.text(155 + n * scale, y + 22, f'{n} {unit}', size=13, anchor='start')
    s.save('js-free-credits.svg', OUT)

    formats = email_formats('Ada', 'Obi', 'palmledger.com')
    assert formats == ['ada@palmledger.com', 'ada.obi@palmledger.com', 'aobi@palmledger.com',
                       'adaobi@palmledger.com']
    assert email_formats('Musa', 'Danjuma', 'sahelsolar.com')[2] == 'mdanjuma@sahelsolar.com'   # quiz answer
    names = ['First name', 'First dot last', 'Initial and last', 'First and last joined']
    rows_picture('js-email-guesses.svg',
                 'Common email formats for a made-up person, Ada Obi at palmledger.com: first name, first dot last, '
                 'first initial plus last, and first and last joined',
                 'Guessing formats for Ada Obi at palmledger.com (made up); verify each',
                 [(n, f) for n, f in zip(names, formats)], label_w=200, w=640)


def flow_boxes(name, title, heading, boxes, colour=BLUE, w=900, box_h=64):
    """A left-to-right row of boxes joined by arrows; each box has a bold label and a smaller line."""
    n = len(boxes)
    gap = 30
    bw = (w - 40 - gap * (n - 1)) / n
    h = 60 + box_h + 20
    s = Svg(w, h, title)
    s.text(w / 2, 28, heading, size=16, weight='bold')
    for i, (lab, sub) in enumerate(boxes):
        x = 20 + i * (bw + gap)
        s.rect(x, 50, bw, box_h, TINT[colour], stroke=colour)
        s.text(x + bw / 2, 76, lab, size=14, weight='bold')
        s.text(x + bw / 2, 98, sub, size=12)
        if i < n - 1:
            ax = x + bw
            s.line(ax + 2, 82, ax + gap - 4, 82, INK, 2)
            s.path(f'M{ax + gap - 10} 76 L{ax + gap - 2} 82 L{ax + gap - 10} 88', INK, 2)
    s.save(name, OUT)


def lesson20():
    """20: the four parts; where to find an opening."""
    parts = [('1. Opening', 'gets it read'), ('2. Intro video', 'shows how you talk'),
             ('3. Proof', 'shows you can do it'), ('4. Closing', 'asks for a next step')]
    assert len(parts) == 4
    flow_boxes('js-four-parts.svg',
               'The four parts of an outreach message: an opening that gets it read, an intro video that shows how '
               'you communicate, proof that you can do the work, and a closing that asks for a next step',
               'The four parts of an outreach message', parts)
    rows_picture('js-opener-sources.svg',
                 'Where to find an opening: their LinkedIn activity, company news and blog, interviews, podcasts and '
                 'articles, and their personal website',
                 'Where to find something to open with',
                 [('LinkedIn activity', 'recent posts, comments, shared articles, milestones, opinions'),
                  ('Company news', 'announcements, launches, projects, the company blog'),
                  ('Interviews', 'podcasts, articles by or about them: their story and priorities'),
                  ('Personal website', 'often more detail than LinkedIn')], label_w=180)


def lesson21():
    """21: the five parts on a timeline (his 57-second run; the split is ours); recording without memorising."""
    parts = [('opening', 9), ('the problem', 10), ('who you are', 13), ('how you\'d help', 13), ('proof', 12)]
    total = sum(sec for _, sec in parts)
    assert total == 57 and total <= 90   # his timed run: about 57 seconds, inside the 90-second limit
    w, h, x0, scale = 900, 170, 30, 9.0
    s = Svg(w, h, 'The five parts of an intro video on a timeline: opening, the problem, who you are, how you\'d '
                  'help, and proof, adding up to about 57 seconds in his timed run')
    s.text(w / 2, 28, 'Five parts in under 90 seconds (his run: about 57)', size=16, weight='bold')
    cols = [BLUE, ORANGE, GREEN, BLUE, ORANGE]
    x = x0
    for (lab, sec), col in zip(parts, cols):
        s.rect(x, 50, sec * scale, 50, TINT[col], stroke=col)
        s.text(x + sec * scale / 2, 72, lab, size=12, weight='bold')
        s.text(x + sec * scale / 2, 90, f'{sec} s', size=12)
        x += sec * scale
    s.line(x0, 120, x0 + 90 * scale, 120, GREY, 1.5)
    for mark in (0, 30, 60, 90):
        s.line(x0 + mark * scale, 115, x0 + mark * scale, 125, GREY, 1.5)
        s.text(x0 + mark * scale, 142, f'{mark} s', size=12, color=GREY)
    s.rect(x0 + 60 * scale, 104, 30 * scale, 8, TINT[GREEN], stroke=GREEN)
    s.text(x0 + 75 * scale, 160, 'aim: 60 to 90 seconds', size=12, color=GREEN)
    s.save('js-video-five-parts.svg', OUT)

    steps = [('1. Read the script', 'into your webcam'), ('2. Add slides', 'behind you, in an editor'),
             ('3. Add captions', 'for muted viewers'), ('4. Upload', 'anyone with the link can view')]
    flow_boxes('js-split-recording.svg',
               'Record without memorising: read the script from your laptop screen into the webcam, then in an editing '
               'app put slide pictures behind your video, switch them at each point, add captions, and upload',
               'Record without memorising', steps, colour=GREEN)


def lesson22():
    """22: three kinds of proof by effort; research mapped onto the message."""
    proofs = [('Past work', 'already done: a case study or sample', 1),
              ('A walk-through', 'how you\'d tackle their task, recorded', 2),
              ('Made for them', 'a sample built for their need', 3)]
    assert [p[2] for p in proofs] == sorted(p[2] for p in proofs)
    w, h = 860, 220
    s = Svg(w, h, 'Three kinds of proof, from least to most effort: past work you\'ve already done, a walk-through of '
                  'how you\'d approach their task, and something made for them')
    s.text(w / 2, 28, 'Three kinds of proof, by effort', size=16, weight='bold')
    for i, (lab, sub, level) in enumerate(proofs):
        x, bh = 40 + i * 270, 40 + level * 35
        y = 200 - bh
        col = BLUE if level == 1 else GREEN
        s.rect(x, y, 240, bh, TINT[col], stroke=col)
        s.text(x + 120, y + 26, lab, size=14, weight='bold')
        s.text(x + 120, y + 48, sub, size=12)
    s.text(160, 214, 'priority 2', size=12, color=BLUE)
    s.text(560, 214, 'priority 1', size=12, color=GREEN)
    s.save('js-three-proofs.svg', OUT)

    pairs = [('Problem', 'opening and reason for writing'), ('Fit', 'who you are'), ('Help', 'how you\'d help'),
             ('Proof', 'the proof you attach'), ('(new)', 'closing: ask for a short call')]
    assert len(pairs) == 5
    w, h = 820, 60 + len(pairs) * 44
    s = Svg(w, h, 'Your research mapped onto the message: the problem becomes the opening and the reason, fit becomes '
                  'who you are, help becomes how you\'d help, proof becomes the proof you attach, and the closing asks '
                  'for a next step')
    s.text(w / 2, 28, 'Your research, mapped onto the message', size=16, weight='bold')
    for i, (q, m) in enumerate(pairs):
        y = 46 + i * 44
        s.rect(40, y, 220, 34, TINT[BLUE], stroke=BLUE)
        s.text(150, y + 22, q, size=13, weight='bold')
        s.line(262, y + 17, 338, y + 17, INK, 2)
        s.path(f'M330 {y + 11} L340 {y + 17} L330 {y + 23}', INK, 2)
        s.rect(342, y, 440, 34, TINT[GREEN], stroke=GREEN)
        s.text(562, y + 22, m, size=13)
    s.save('js-research-to-message.svg', OUT)


def lesson23():
    """23: personalised against reusable, part by part; kits by group."""
    rows = [('Opening', 'deeper research, real common ground', 'template, or straight to the point'),
            ('Video', 'recorded for them: name, logo', 'recorded once for the group'),
            ('Proof', 'made for them, or a walk-through', 'past work: case study, portfolio'),
            ('Closing', 'one clear next step', 'one clear next step')]
    assert rows[-1][1] == rows[-1][2]   # the closing is the same for both
    w, h = 900, 80 + len(rows) * 40
    s = Svg(w, h, 'Personalised against targeted reusable outreach, part by part: opening, video, proof and closing, '
                  'with what each kind does')
    s.text(w / 2, 28, 'Personalised (priority 1) against targeted reusable (priority 2)', size=16, weight='bold')
    s.text(345, 60, 'Personalised', size=14, weight='bold', color=GREEN)
    s.text(690, 60, 'Targeted reusable', size=14, weight='bold', color=BLUE)
    for i, (lab, p1, p2) in enumerate(rows):
        y = 72 + i * 40
        s.rect(20, y, 150, 32, TINT[GREY], stroke=GREY)
        s.text(95, y + 21, lab, size=13, weight='bold')
        s.text(190, y + 21, p1, size=12, anchor='start')
        s.text(530, y + 21, p2, size=12, anchor='start')
    s.save('js-personal-vs-reusable.svg', OUT)

    rows_picture('js-kits-by-group.svg',
                 'Reusable kits by group: a media buyer has one kit for B2B companies and one for B2C companies; a '
                 'backend developer has one kit per stack',
                 'One reusable kit per group of similar need',
                 [('Media buyer: B2B', 'a video and case study about Meta ads for business buyers'),
                  ('Media buyer: B2C', 'a video and case study about Meta ads for shoppers'),
                  ('Backend: Node.js', 'a video and a project in the Node.js stack', GREEN),
                  ('Backend: Java', 'a video and a project in the Java stack', GREEN)], label_w=200)


def lesson24():
    """24: the two emails mapped onto their parts; the two-column script."""
    rows_picture('js-email-1-parts.svg',
                 'Message 1 mapped onto the four parts: a straight-to-the-point opening, who he is with a pipeline '
                 'figure, a walk-through video as proof, and a closing question',
                 'Message 1 (SDR advert), part by part',
                 [('Opening', 'hiring an SDR to work alongside Femi; I\'ve applied, writing here too'),
                  ('Who he is', '3 years at B2B SaaS companies, over 1 million dollars in pipeline'),
                  ('Proof', 'a walk-through video of his AI workflow and results (no separate intro video)', GREEN),
                  ('Closing', 'would you have some time next week to chat?', ORANGE)], label_w=140)
    script = [('"Hey Bisi, Tolu here."', 'their logo'),
              ('"I saw you\'re hiring an SDR…"', 'the advert'),
              ('"Over the past 3 years…"', 'his experience section'),
              ('"…tools like HubSpot, Sales Navigator, Clay."', 'the tools\' logos'),
              ('"So I put together a video…"', 'the walk-through'),
              ('"…75 qualified meetings in one month…"', 'the numbers, large'),
              ('"Looking forward to hearing from you."', 'a closing slide')]
    assert len(script) == 7
    w, h = 900, 80 + len(script) * 36
    s = Svg(w, h, 'A video script in two columns: each line he says beside the slide shown, from the company logo and '
                  'the advert to his experience, the tools, the walk-through video, his numbers, and a closing slide')
    s.text(w / 2, 28, 'A video script in two columns', size=16, weight='bold')
    s.text(280, 58, 'What he says', size=14, weight='bold', color=BLUE)
    s.text(720, 58, 'On the slide', size=14, weight='bold', color=GREEN)
    for i, (say, slide) in enumerate(script):
        y = 70 + i * 36
        s.rect(20, y, 540, 30, TINT[BLUE], stroke=BLUE)
        s.text(32, y + 20, say, size=12, anchor='start')
        s.rect(580, y, 300, 30, TINT[GREEN], stroke=GREEN)
        s.text(730, y + 20, slide, size=12)
    s.save('js-script-two-columns.svg', OUT)

    rows_picture('js-email-2-parts.svg',
                 'Message 2 mapped onto the parts: a personal opening about her networking and joining the waitlist, '
                 'the reason and who he is, a document made for them, a closing tied to her goal, and a PS with a number',
                 'Message 2 (no advert), part by part',
                 [('Opening', 'your networking to get the word out; I\'ve joined the waitlist'),
                  ('Reason + who', 'you want more sign-ups; 3 years as a mental health content marketer'),
                  ('Proof', 'a doc made for them: blog strategy + the email sequence he wished for', GREEN),
                  ('Closing', 'looking for roles; chat about her goal, in her words', ORANGE),
                  ('PS', 'the one result: over 700 sign-ups in two weeks', ORANGE)], label_w=140)


def lesson25():
    """25: the follow-up cadence; reading open tracking."""
    gaps = [2, 3]                       # his sample: 2 days, then 3 more
    days = [0, gaps[0], gaps[0] + gaps[1]]
    assert days == [0, 2, 5]
    labels = ['original message', 'first follow-up', 'final follow-up']
    w, h, x0, scale = 860, 170, 80, 130
    s = Svg(w, h, 'A follow-up cadence on a timeline: the original message on day 0, the first follow-up 2 days later '
                  'on day 2, and the final follow-up 3 days after that on day 5')
    s.text(w / 2, 28, 'A follow-up cadence: day 0, day 2, day 5', size=16, weight='bold')
    s.line(x0, 100, x0 + 5.6 * scale, 100, GREY, 2)
    for d in range(6):
        s.line(x0 + d * scale, 95, x0 + d * scale, 105, GREY, 1.5)
        s.text(x0 + d * scale, 125, f'day {d}', size=12, color=GREY)
    for d, lab, col in zip(days, labels, [BLUE, GREEN, ORANGE]):
        s.rect(x0 + d * scale - 70, 52, 140, 32, TINT[col], stroke=col)
        s.text(x0 + d * scale, 73, lab, size=12, weight='bold')
    for a, b, g in zip(days, days[1:], gaps):
        s.text(x0 + (a + b) / 2 * scale, 150, f'+{g} days', size=12)
    s.save('js-follow-up-cadence.svg', OUT)

    rows_picture('js-opened-or-not.svg',
                 'Reading open tracking: if neither the original nor the first follow-up was opened, the address may be '
                 'wrong or the email in spam, so try LinkedIn; if they opened it but didn\'t reply, send the final '
                 'follow-up by email or on LinkedIn',
                 'What the open tracking tells you',
                 [('Not opened, twice', 'wrong address, or in spam: move to LinkedIn', RED),
                  ('Opened, no reply', 'they\'ve seen it: send the final follow-up, email or LinkedIn', GREEN),
                  ('Almost none opened', 'across many emails: check your sending account', ORANGE)], label_w=200)


def lesson26():
    """26: the loop you repeat; his sample week; how long 100 qualified opportunities take."""
    loop = [('1. Find', 'advert or company'), ('2. Qualify', 'is it a fit?'), ('3. Person', 'who decides'),
            ('4. Email', 'find and verify'), ('5. Research', 'four questions'), ('6. Send', 'then follow up')]
    assert len(loop) == 6
    flow_boxes('js-the-loop.svg',
               'The loop you repeat for every opportunity: find it, qualify it, find the right person, find and verify '
               'their email, research the four questions, then send and follow up',
               'The loop you repeat for every opportunity', loop, w=960)

    find_weekend, send_per_day, weekdays = 15, 3, 5
    assert send_per_day * weekdays == find_weekend      # what you find at the weekend is what you send in the week
    days = [('Sat', 'find', GREEN), ('Sun', 'find', GREEN)] + [(d, 'send', BLUE) for d in ('Mon', 'Tue', 'Wed', 'Thu', 'Fri')]
    w, h, bw = 880, 190, 110
    s = Svg(w, h, 'His sample week: on Saturday and Sunday, find and qualify 15 opportunities; on each weekday, '
                  'Monday to Friday, research, apply and reach out to 3 of them, which uses up the 15')
    s.text(w / 2, 28, 'His sample week: find 15 at the weekend, send 3 every weekday', size=16, weight='bold')
    for i, (d, job, col) in enumerate(days):
        x = 30 + i * (bw + 8)
        s.rect(x, 50, bw, 70, TINT[col], stroke=col)
        s.text(x + bw / 2, 78, d, size=14, weight='bold')
        s.text(x + bw / 2, 102, job, size=12)
    s.text(30 + bw + 4, 150, 'find and qualify 15', size=13, weight='bold', color=GREEN)
    s.text(30 + 2 * (bw + 8) + (5 * bw + 32) / 2, 150, '3 a day × 5 days = 15 sent', size=13, weight='bold', color=BLUE)
    s.text(w / 2, 178, 'If you have no job right now, raise both numbers.', size=12, color=GREY)
    s.save('js-sample-week.svg', OUT)

    target, per_week = 100, send_per_day * weekdays
    weeks = -(-target // per_week)                       # round up
    totals = [per_week * k for k in range(1, weeks + 1)]
    assert weeks == 7 and totals[-2] < target <= totals[-1]
    w, h, x0, y0, scale = 860, 260, 70, 210, 1.5
    s = Svg(w, h, 'Reaching 100 qualified opportunities at 15 a week: 15 after week 1, 30, 45, 60, 75, 90, and 105 '
                  'after week 7, so the target is passed in week 7, a little under two months')
    s.text(w / 2, 28, '100 qualified opportunities at 15 a week: 7 weeks', size=16, weight='bold')
    s.line(x0, y0 - target * scale, x0 + weeks * 100, y0 - target * scale, RED, 1.5, dash='6 4')
    s.text(x0 + weeks * 100 + 10, y0 - target * scale + 5, 'target 100', size=12, anchor='start', color=RED)
    for k, t in enumerate(totals):
        x = x0 + 20 + k * 100
        col = GREEN if t >= target else BLUE
        s.rect(x, y0 - t * scale, 60, t * scale, TINT[col], stroke=col)
        s.text(x + 30, y0 - t * scale + 18, str(t), size=12, weight='bold')
        s.text(x + 30, y0 + 20, f'week {k + 1}', size=12, color=GREY)
    s.line(x0, y0, x0 + weeks * 100, y0, GREY, 1.5)
    s.save('js-hundred-target.svg', OUT)


def lesson27():
    """27: five kinds of reply and what to do; a vague against a specific feedback question."""
    rows_picture('js-reply-situations.svg',
                 'What to do with each kind of reply: not hiring now, ask when and record a date; copied into the '
                 'thread with someone else, thank them and carry on with that person; given a name, write to them and '
                 'say who sent you; not interested, ask one specific feedback question; no reply, finish the follow-ups '
                 'and move on',
                 'Five kinds of reply, and what you do next',
                 [('Not hiring now', 'thank them, ask when, record a check-back date', BLUE),
                  ('Copied in a colleague', 'thank them, carry on with the new person in the thread', GREEN),
                  ('Gave you a name', 'write to them, say who sent you, give the context again', GREEN),
                  ('Not interested', 'ask one specific, easy feedback question', ORANGE),
                  ('No reply', 'finish your follow-ups, record it, move on', RED)], label_w=220, w=900)

    w, h = 900, 200
    s = Svg(w, h, 'A vague feedback question against a specific one: "Do you have any feedback for me?" makes them think '
                  'and write a lot; "Was it mainly my experience, or a different skill set?" gives them two answers to '
                  'pick from, so they are more likely to reply')
    s.text(w / 2, 28, 'Asking for feedback: vague against specific', size=16, weight='bold')
    for x, col, head, line1, line2 in [
            (20, RED, 'Vague: hard to answer', '"Thanks for letting me know.', 'Do you have any feedback for me?"'),
            (460, GREEN, 'Specific: easy to answer', '"Thanks for letting me know. Was it mainly',
             'my experience, or a different skill set?"')]:
        s.rect(x, 50, 420, 110, TINT[col], stroke=col)
        s.text(x + 210, 78, head, size=14, weight='bold', color=col)
        s.text(x + 210, 108, line1, size=13)
        s.text(x + 210, 130, line2, size=13)
    s.text(w / 2, 186, 'Give them something to pick from, and they are more likely to answer.', size=12, color=GREY)
    s.save('js-vague-vs-specific.svg', OUT)


def lesson28():
    """28: enough data per category; where it's stuck and what to fix; the spam test."""
    minimum = 20
    counts = [('Advertised', 24), ('No opening', 9), ('Personalised', 11), ('Reusable', 22)]   # example
    ready = [c for c, n in counts if n >= minimum]
    assert ready == ['Advertised', 'Reusable']
    w, h, x0, y0, scale = 860, 280, 60, 220, 6
    s = Svg(w, h, 'An example tracker after four weeks, counted by category: advertised roles 24, no opening 9, '
                  'personalised 11, reusable 22. Only advertised and reusable have reached 20, so only those two are '
                  'ready to judge')
    s.text(w / 2, 28, 'At least 20 in a category before you judge it (example tracker)', size=16, weight='bold')
    s.line(x0, y0 - minimum * scale, x0 + 4 * 190, y0 - minimum * scale, RED, 1.5, dash='6 4')
    s.text(w - 6, y0 - minimum * scale + 18, 'at least 20', size=12, anchor='end', color=RED)
    for i, (cat, n) in enumerate(counts):
        x = x0 + 40 + i * 190
        col = GREEN if n >= minimum else GREY
        s.rect(x, y0 - n * scale, 110, n * scale, TINT[col], stroke=col)
        s.text(x + 55, y0 - n * scale - 8, str(n), size=13, weight='bold')
        s.text(x + 55, y0 + 20, cat, size=13)
        s.text(x + 55, y0 + 40, 'ready' if n >= minimum else 'too early', size=12, color=col)
    s.line(x0, y0, x0 + 4 * 190, y0, GREY, 1.5)
    s.save('js-enough-data.svg', OUT)

    rows = [('Can\'t find any', 'criteria too narrow: widen titles, sources, search terms', ORANGE),
            ('Not sending enough', 'too slow or too perfect: set a daily target, less per message', ORANGE),
            ('Sent, not opened', 'delivery: verify emails, run the spam test', RED),
            ('Opened, no replies', 'the message or the fit: rework the message', RED),
            ('Replies, no interest', 'ask specific feedback, look for a pattern', BLUE),
            ('Interviews, no offers', 'interview skills (beyond this subject), and keep volume up', BLUE)]
    assert len(rows) == 6
    rows_picture('js-where-its-stuck.svg',
                 'Where your search is stuck, and what to fix, stage by stage: can\'t find opportunities, widen the '
                 'criteria; not sending enough, set a daily target; sent but not opened, check delivery; opened but no '
                 'replies, rework the message; replies but no interest, ask for feedback and look for a pattern; '
                 'interviews but no offers, work on interviews and keep the volume up',
                 'Where it\'s stuck, and what to fix', rows, label_w=220, w=900)

    steps = [('1. Write', 'from your sending address'), ('2. Send', 'to a friend never emailed'),
             ('3. Check', 'inbox or spam?'), ('4. If spam', 'send from a new address')]
    flow_boxes('js-spam-test.svg',
               'The spam test: write from the address you send outreach from, send it to a friend\'s address you have '
               'never emailed, check whether it landed in the inbox or in spam, and if it landed in spam, send from a '
               'new address',
               'The spam test', steps, colour=ORANGE)

    # Worked examples in the lesson: open rate = opened / sent.
    assert round(4 / 30 * 100) == 13 and round(26 / 30 * 100) == 87
    assert 8 / 40 == 0.2 and round(3 / 25 * 100) == 12          # quiz answers


if __name__ == '__main__':
    intro()
    lesson01()
    lesson02()
    lesson03()
    lesson04()
    lesson05()
    lesson06()
    lesson07()
    lesson08()
    lesson09()
    lesson10()
    lesson11()
    lesson12()
    lesson13()
    lesson14()
    lesson15()
    lesson16()
    lesson17()
    lesson18()
    lesson19()
    lesson20()
    lesson21()
    lesson22()
    lesson23()
    lesson24()
    lesson25()
    lesson26()
    lesson27()
    lesson28()
