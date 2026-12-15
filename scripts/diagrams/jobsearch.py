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
    where = [('1. Research companies', 'part 4, lessons 11 to 13'), ('2. Find the right contact', 'part 5, lessons 15 and 16'),
             ('3. Understand their needs', 'lesson 14'), ('4. Craft and send outreach', 'part 6, lessons 17 to 21'),
             ('5. Repeat and improve', 'part 7, lessons 22 to 24')]
    assert [a for a, _ in where] == [n for n, _, _ in steps]
    w, h = 700, 60 + len(where) * 44
    s = Svg(w, h, 'Where each of the five steps is taught: research in part 4, contacts in part 5, needs in lesson 14, '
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
    s.text(w / 2, 232, 'created openings: companies with no advert that you pitch anyway (lesson 12)', size=12, color=GREY)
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
