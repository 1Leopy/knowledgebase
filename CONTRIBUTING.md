# Contributing your course materials

**This page shows you how to turn your course materials into lessons in this vault. Claude Code reads your materials, compares them with the lessons that already exist, and writes whatever is missing to the vault's standard.**

The vault is organised by **subject**, not by course. A course such as LAG-SSG 465 is a page that lists its topics and links each one to the lessons that teach it. Those lessons sit in subject folders like `systems-simulation/` or `mathematics/`. You don't write course pages. You fill the subjects, and the course page links to them.

## What you need

1. A fork of this repo, cloned to your laptop.
2. Claude Code, installed and signed in.
3. Your course materials for **one** course: slides, notes, handouts, past questions, assignments, lab sheets.

## Step 1: put your materials in one folder

Make this folder inside your clone (swap in your level and course code):

```
workspace/course-materials/<level>l/<course-code>/
```

For example `workspace/course-materials/300l/ssg-305/`.

Put two things in it:

1. **Every file** you have for the course (PDFs, slides, photos of notes, past papers).
2. **One compiled document** called `<course-code>-compiled.md` (or `.pdf` / `.docx`). It lists the course outline in order, topic by topic, with what the lecturer covered under each one, plus any past questions and assignments. This is the map Claude Code follows. The other files are the detail.

`workspace/` is gitignored, so your materials stay on your laptop and are never pushed. Only the lessons Claude Code writes get pushed.

## Step 2: start every session with the same prompt

Fill in the blanks once, save the prompt somewhere, and paste the same text at the start of **every** Claude Code session for this course. Open Claude Code in the root of your clone first.

```
Level: ___ (e.g. 300 Level)
Course: ___ (code and title, e.g. LAG-SSG 305: Engineering Mathematics III)
Materials folder: workspace/course-materials/___l/___/
Compiled document: workspace/course-materials/___l/___/___-compiled.___

Read CONTRIBUTING.md and COURSE-STANDARD.md, then follow "What Claude Code does" for this course.
- If there is no gap-report.md in the materials folder yet, write it and stop there until I say go.
- If there is one, open it, work on the topic its Next line names (that topic only), run the checks, update the report, and tell me what to commit.
```

## Step 3: check the gap report, then say go

The first session only writes the gap report. It lists every topic in your course and whether the vault already teaches it fully, partly or not at all. Read the report and tell Claude Code if any topic is wrong, missing or in the wrong order. Then say **go**.

Big courses take many sessions, at one topic per session. The gap report keeps track of where you are, so each new session starts on the next topic. Between topics, commit, close the session (or type `/clear`), and paste the same prompt again.

## Step 4: send it back

When a topic is done, commit it on a branch named after the course (for example `ssg-305`) and open a pull request to `main`. Paste the gap report's summary into the pull request description.

---

## What Claude Code does

This part is for Claude Code. Follow it in order.

### 1. Read the rules first

1. `COURSE-STANDARD.md`, all of it. It is the standard every lesson meets: lesson shape, bites, pictures, maths formatting, worked examples, exercises, quizzes, question banks. When this page and the standard disagree, the standard wins.
2. The course's page in `unilag-ccmas-systems-engineering/<level>l/` (current curriculum) or `old-unilag-systems-engineering/` (old curriculum). Use whichever one the course is on. If it is on both, use the CCMAS one and say so.
3. The course's entry in `scripts/ccmas-guide.py` (or `scripts/old-unilag-guide.py`). Each topic is mapped to lesson paths, or to `NW` ("not written yet").
4. The compiled document, then every file in the materials folder. For a scanned PDF with no text layer, run OCR (`tesseract`) first. Tell the contributor which files you could not read.

### 2. Write the gap report, then stop

Save it as `gap-report.md` in the materials folder. For each topic in the course, in learning order:

1. The topic, as the course names it.
2. Its home subject: the subject folder it belongs in. A topic lives in one home subject only. Maths is taught in `mathematics/` and other subjects link to it. Search the vault before deciding a topic is missing (`grep -ril "<key term>" --include=*.md .`), because it may already be taught under another name or in another subject.
3. Its status:
   - **Covered**: an existing lesson teaches it to the depth the materials do. Give the path.
   - **Partly covered**: a lesson exists but misses something the materials have (a method, a derivation, a type of worked example, a past-question style). Give the path and list exactly what is missing.
   - **Missing**: nothing teaches it. Give the subject and the lesson number and title you would add, placed so the subject stays in building order (no lesson uses an idea before it is taught).
4. Past questions and assignments from the materials, and which lesson each one belongs in.

End with a short summary (counts of covered, partly covered and missing; lessons to add; lessons to extend), and a **Next** line naming the first topic to work on. Then stop and wait for the contributor to say go.

### 3. Fill the gaps, one topic at a time

1. **Partly covered**: extend the existing lesson. Don't rewrite what is already there, and keep every existing `##` heading's wording unless the standard forces a change (headings carry ids that store learners' progress).
2. **Missing**: write a new lesson in the home subject, in the shape `COURSE-STANDARD.md` sets out. If the subject doesn't exist yet, stop and ask before creating it.
3. Teach it in your own words. Never copy the materials' text, slides or diagrams. Use fresh examples and fresh numbers. Past questions can be quoted in the subject's question bank, tagged with the course code and session, as `COURSE-STANDARD.md` shows.
4. Never mention the lecturer, "your notes", "the slides" or "the handout" in a lesson. State the fact. Sources go only in the lesson's About section.
5. No personal details anywhere: no lecturer or student names, emails, phone numbers or matric numbers.
6. Code labs and live runs: write them, don't run them. Add a "Not run yet" line, as the standard describes.
7. Datasets go in `<subject>/data/`.

After each topic, run these on the subject and fix everything they report:

```
python3 scripts/bite-count.py <subject>
python3 scripts/long-bites.py <subject>
python3 scripts/missing-pictures.py <subject>
python3 scripts/plain-maths.py <subject>
python3 scripts/lesson-order.py . <subject>
```

Then update `gap-report.md`: mark the topic done, and set the **Next** line.

### 4. Link the course page

1. In `scripts/ccmas-guide.py` (or `scripts/old-unilag-guide.py`), map each finished topic to its lesson paths, replacing `NW`. Edit the script, never the generated pages.
2. Run the script, then `python3 scripts/lesson-ids.py --assign`, then `python3 scripts/lesson-ids.py` to check.

### 5. Hand back

Tell the contributor what you added and changed, which checks pass, and anything you weren't sure about. Give them the exact commands to commit, in conventional-commit style, for example:

```
git switch -c ssg-305
git add mathematics/ scripts/ccmas-guide.py unilag-ccmas-systems-engineering/ lesson-ids.json
git commit -m "feat(mathematics): add Laplace transform lessons for SSG 305"
```

Never stage anything in `workspace/`.
